#!/usr/bin/env python3
"""获奖盘点的白底封面 + 小红书图（都用论文题头截图拼）。

读 <dir>/data/visuals.json：
{
  "conf": "USENIX Security 2026", "label": "杰出论文奖", "count": "9 篇",
  "sub": "一句话副标题（可选）",
  "headers": ["assets/headers/a.png", ...],          // 封面背景用，取前 9 张
  "xhs_title": "小红书第一页顶部大字（可选）",
  "xhs_pages": [[{"img": "assets/headers/a.png", "tag": "网络协议", "cap": "一句话"}, ...], ...]
}
输出 assets/cover.png（1800x766，白底）和 xhs/images/01.png...（1080x1440）。
用法：python scripts/awards_visuals.py roundups/<slug> [--no-cover] [--no-xhs]
"""
import argparse
import base64
import html
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

def uri(p: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()


FONT = "-apple-system,'PingFang SC','Helvetica Neue',sans-serif"


def cover_html(d: Path, v: dict) -> str:
    if v.get("cover_image"):  # 现场/官方幻灯片：白底居中，铺满高度
        return (f'<html><body style="margin:0;width:1800px;height:766px;background:#fff;display:flex;'
                f'align-items:center;justify-content:center"><img src="{uri(d / v["cover_image"])}" '
                f'style="height:766px;max-width:1800px;object-fit:contain"></body></html>')
    imgs = "".join(
        f'<div class="c"><img src="{uri(d / h)}"></div>' for h in v["headers"][:9]
    )
    sub = f'<div class="sub">{html.escape(v["sub"])}</div>' if v.get("sub") else ""
    return f"""<html><head><style>
body{{margin:0;width:1800px;height:766px;background:#fff;font-family:{FONT};overflow:hidden;position:relative}}
.g{{position:absolute;inset:-20px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px;padding:40px;opacity:.28;filter:grayscale(1)}}
.c{{display:flex;align-items:center;justify-content:center;height:210px}}
.c img{{max-width:100%;max-height:100%}}
.card{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:#fff;border-radius:28px;
box-shadow:0 10px 60px rgba(0,0,0,.14);padding:46px 70px;text-align:center;min-width:560px}}
.conf{{font-size:52px;font-weight:800;color:#111;letter-spacing:.5px}}
.lab{{font-size:40px;color:#333;margin-top:14px;font-weight:600}}
.n{{font-size:92px;font-weight:900;color:#d4380d;margin-top:10px;line-height:1}}
.sub{{font-size:28px;color:#555;margin-top:18px}}
</style></head><body><div class="g">{imgs}</div>
<div class="card"><div class="conf">{html.escape(v["conf"])}</div><div class="lab">{html.escape(v["label"])}</div>
<div class="n">{html.escape(v["count"])}</div>{sub}</div></body></html>"""


def xhs_html(d: Path, v: dict, page: list, idx: int, total: int) -> str:
    blocks = ""
    for b in page:
        tag = f'<span class="tag">{html.escape(b["tag"])}</span>' if b.get("tag") else ""
        blocks += f"""<div class="b"><div class="cap">{tag}{html.escape(b.get("cap", ""))}</div>
<div class="im"><img src="{uri(d / b["img"])}"></div></div>"""
    top = v.get("xhs_title") or f'{v["conf"]} {v["label"]}'
    return f"""<html><head><style>
body{{margin:0;width:1080px;height:1440px;background:#fff;font-family:{FONT};overflow:hidden;display:flex;flex-direction:column}}
.hd{{padding:56px 64px 18px;display:flex;justify-content:space-between;align-items:baseline}}
.t{{font-size:46px;font-weight:800;color:#111}}
.p{{font-size:30px;color:#999}}
.bs{{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;padding:0 48px 40px}}
.b{{background:#fafafa;border:2px solid #eee;border-radius:22px;padding:22px 26px}}
.cap{{font-size:34px;font-weight:700;color:#222;margin-bottom:14px;line-height:1.35}}
.tag{{display:inline-block;background:#d4380d;color:#fff;font-size:26px;padding:3px 14px;border-radius:10px;margin-right:14px;vertical-align:3px}}
.im{{background:#fff;border-radius:12px;padding:10px;text-align:center}}
.im img{{max-width:100%;max-height:{ {1:560,2:400,3:250,4:175}.get(len(page),175)}px}}
</style></head><body><div class="hd"><div class="t">{html.escape(top)}</div><div class="p">{idx}/{total}</div></div>
<div class="bs">{blocks}</div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--no-cover", action="store_true")
    ap.add_argument("--no-xhs", action="store_true")
    a = ap.parse_args()
    d = Path(a.dir)
    v = json.loads((d / "data/visuals.json").read_text())
    with sync_playwright() as p:
        br = p.chromium.launch()
        if not a.no_cover:
            pg = br.new_page(viewport={"width": 1800, "height": 766})
            pg.set_content(cover_html(d, v))
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(d / "assets/cover.png"))
            print("cover ->", d / "assets/cover.png")
        if not a.no_xhs and v.get("xhs_pages"):
            out = d / "xhs/images"
            out.mkdir(parents=True, exist_ok=True)
            pages = v["xhs_pages"]
            for i, page in enumerate(pages, 1):
                pg = br.new_page(viewport={"width": 1080, "height": 1440})
                pg.set_content(xhs_html(d, v, page, i, len(pages)))
                pg.wait_for_timeout(300)
                pg.screenshot(path=str(out / f"{i:02d}.png"))
                print("xhs ->", out / f"{i:02d}.png")
        br.close()


if __name__ == "__main__":
    main()
