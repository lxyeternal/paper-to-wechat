#!/usr/bin/env python3
"""给盘点稿里没有题头图的论文补一张白底「论文信息卡」。

用法: fill_header_cards.py <roundup_dir> [--dry]

扫描 article.md：每个 `### 标题` 下一行若是 `作者 | 单位`，且标题前面没有紧挨着的图片，
就生成 assets/headers/card-<slug>.png（白底，标题+作者+单位，仿论文题头排版），
并在 `### ` 前插入 `![<短名> 论文信息](assets/headers/card-<slug>.png)`。
"""
import html
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

TPL = """<html><head><style>
body{margin:0;background:#fff;}
.c{width:1240px;padding:36px 40px 40px;box-sizing:border-box;font-family:'Times New Roman',Georgia,serif;color:#111;}
h1{font-family:'Helvetica Neue',Arial,sans-serif;font-size:44px;line-height:1.22;margin:0 0 26px;font-weight:700;}
.a{font-size:27px;line-height:1.5;color:#1a5fa8;margin-bottom:10px;}
.u{font-size:24px;line-height:1.5;color:#333;font-style:italic;}
</style></head><body><div class="c"><h1>@T@</h1><div class="a">@A@</div><div class="u">@U@</div></div></body></html>"""


def slugify(t):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    return s[:40].rstrip("-")


def short(t):
    return t.split(":")[0].strip()[:40]


def main():
    d = Path(sys.argv[1])
    dry = "--dry" in sys.argv
    md = d / "article.md"
    lines = md.read_text().split("\n")
    out, todo = [], []
    for i, ln in enumerate(lines):
        if ln.startswith("### ") and i + 1 < len(lines) and " | " in lines[i + 1]:
            prev = next((x for x in reversed(out) if x.strip()), "")
            if not prev.startswith("!["):
                title = ln[4:].strip()
                authors, affils = [x.strip() for x in lines[i + 1].split(" | ", 1)]
                slug = "card-" + slugify(title)
                rel = f"assets/headers/{slug}.png"
                todo.append((d / rel, title, authors, affils))
                out.append(f"![{short(title)} 论文信息]({rel})")
                out.append("")
        out.append(ln)
    print(f"{len(todo)} cards")
    for p, t, *_ in todo:
        print(" ", p.name, "<-", t[:70])
    if dry or not todo:
        return
    (d / "assets/headers").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(device_scale_factor=1)
        for p, t, a, u in todo:
            pg.set_content(TPL.replace("@T@", html.escape(t)).replace("@A@", html.escape(a)).replace("@U@", html.escape(u)))
            pg.locator(".c").screenshot(path=str(p))
        b.close()
    md.write_text("\n".join(out))


if __name__ == "__main__":
    main()
