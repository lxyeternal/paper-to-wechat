"""2026 AI 安全 benchmark 盘点配图。HTML + Playwright 截图。

面向手机：公众号正文宽约 360px，1000px 宽的图会被缩到三分之一，12px 的字只剩 4px（2026-12 用户指出）。
同时电脑端公众号正文宽 677px，680px 画布在电脑上正好 1:1 显示、不会显得字过大，所以这个宽度两端兼顾。
所以画布只有 680px 宽、2 倍像素，正文字号 15 到 17px，缩放后约 8 到 9px 仍可读；
每张图只讲一件事，标签用短名，说明文字放到图下的正文里。

用法: mkbench.py <benchmarks.json> <assets_dir> [extra.json]
benchmarks.json: [{"id","cat","date"(YYYY-MM-DD),"src"("arxiv"|"venue"),"venue"(str 或 "")}]
extra.json: {"surfaces": [[label, n], ...], "n_agent": 295, "shifts": [[name, a_label, a, b_label, b, metric], ...]}
"""
import json, sys, collections, pathlib
from playwright.sync_api import sync_playwright

ACC, INK, INK2, MUTE, GRID = "#ea580c", "#1f2937", "#5b6472", "#9aa3af", "#eef1f5"
W = 680
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:%dpx;background:#fff;padding:26px 24px 20px;font-family:-apple-system,"PingFang SC",sans-serif;color:%s}
h1{font-size:25px;line-height:1.35;letter-spacing:.2px} h1 b{color:%s}
p.s{font-size:18px;color:#7b8491;margin:8px 0 16px;line-height:1.5}
.ft{margin-top:12px;font-size:16px;color:%s;border-top:1px solid %s;padding-top:9px;line-height:1.5}
.lg{display:flex;flex-wrap:wrap;gap:6px 18px;margin-bottom:10px;font-size:17px;color:%s}
.lg i{display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:6px;vertical-align:-2px}
text{font-family:-apple-system,"PingFang SC",sans-serif}
""" % (W, INK, ACC, MUTE, GRID, INK2)

CN = {"agent": "Agent 行为与工具", "injection": "提示注入与记忆投毒", "jailbreak": "越狱与内容安全",
      "privacy": "隐私与遗忘", "model": "模型攻防", "code": "生成代码安全",
      "vuln": "漏洞挖掘与修复", "offense": "CTF 与渗透", "threat": "威胁情报与 SOC", "other": "其他"}
GROUP = {"agent": 0, "injection": 0, "jailbreak": 1, "privacy": 1, "model": 1,
         "code": 2, "vuln": 2, "offense": 2, "threat": 2, "other": 3}
GN = ["Agent 安全", "模型自身安全", "用 AI 做安全", "其他"]
GC = ["#ea580c", "#2a78d6", "#1baf7a", "#c3c9d2"]
SW = W - 48  # svg 可用宽度


def shot(html, out):
    tmp = pathlib.Path(out).resolve().with_suffix(".tmp.html")
    tmp.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>", encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": 200}, device_scale_factor=2)
        pg.goto(tmp.as_uri()); pg.wait_for_timeout(250); pg.screenshot(path=out, full_page=True); b.close()
    tmp.unlink(); print("->", out)


def legend():
    return '<div class="lg">' + "".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in zip(GN, GC)) + '</div>'


def monthly(B, out):
    ms = [f"2026-{m:02d}" for m in range(1, 12)]
    cnt = {m: [0, 0, 0, 0] for m in ms}
    for b in B:
        if b["src"] == "arxiv" and b["date"][:7] in cnt:
            cnt[b["date"][:7]][GROUP[b["cat"]]] += 1
    H, L, T = 300, 30, 22
    ymax = 100
    bw = (SW - L) / len(ms)
    s = ""
    for t in range(0, ymax + 1, 25):
        y = T + H - H * t / ymax
        s += f'<line x1="{L}" y1="{y:.1f}" x2="{SW}" y2="{y:.1f}" stroke="{GRID}"/><text x="{L-6}" y="{y+5:.1f}" font-size="16" fill="{MUTE}" text-anchor="end">{t}</text>'
    for i, m in enumerate(ms):
        x = L + i * bw + 5
        w = bw - 10
        y0 = T + H
        for g in range(4):
            h = H * cnt[m][g] / ymax
            y0 -= h
            s += f'<rect x="{x:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{GC[g]}"/>'
        tot = sum(cnt[m])
        ag = round(100 * cnt[m][0] / tot) if tot else 0
        cx = x + w / 2
        s += f'<text x="{cx:.1f}" y="{y0-6:.1f}" font-size="15" font-weight="700" fill="{INK}" text-anchor="middle">{tot}</text>'
        s += f'<text x="{cx:.1f}" y="{T+H+21:.1f}" font-size="15" fill="{INK2}" text-anchor="middle">{int(m[5:])}月</text>'
        s += f'<text x="{cx:.1f}" y="{T+H+42:.1f}" font-size="15" font-weight="700" fill="{ACC}" text-anchor="middle">{ag}%</text>'
    html = (f'<h1>每月新出的 AI 安全基准：<b>Agent 占比翻倍</b></h1>'
            f'<p class="s">按 arXiv 首发月份；柱下橙色为 Agent 安全（含提示注入）占当月比例</p>'
            + legend() +
            f'<svg width="{SW}" height="{T+H+50}" xmlns="http://www.w3.org/2000/svg">{s}</svg>'
            f'<div class="ft">2026 年 1 到 11 月 arXiv 首发的 709 个；12 月未满月不画</div>')
    shot(html, out)


def hbars(rows, out, title, sub, ft, L=190, rh=44):
    """rows: [(label, total, dark_part_or_None, color, note)]"""
    mx = max(r[1] for r in rows)
    span = SW - L - 130
    s = ""
    for i, (lab, tot, dark, col, note) in enumerate(rows):
        y = i * rh
        w = span * tot / mx
        s += f'<text x="{L-10}" y="{y+27}" font-size="17" fill="{INK}" text-anchor="end">{lab}</text>'
        if dark is None:
            s += f'<rect x="{L}" y="{y+9}" width="{w:.1f}" height="26" rx="3" fill="{col}"/>'
        else:
            s += f'<rect x="{L}" y="{y+9}" width="{w:.1f}" height="26" rx="3" fill="{col}" opacity=".3"/>'
            s += f'<rect x="{L}" y="{y+9}" width="{span*dark/mx:.1f}" height="26" rx="3" fill="{col}"/>'
        s += f'<text x="{L+w+8:.1f}" y="{y+28}" font-size="17" font-weight="700" fill="{INK}">{tot}<tspan font-size="16" font-weight="400" fill="{MUTE}"> {note}</tspan></text>'
    html = (f'<h1>{title}</h1><p class="s">{sub}</p>'
            f'<svg width="{SW}" height="{len(rows)*rh+4}" xmlns="http://www.w3.org/2000/svg">{s}</svg>'
            + (f'<div class="ft">{ft}</div>' if ft else ''))
    shot(html, out)


def cats(B, out):
    c = collections.Counter(b["cat"] for b in B)
    v = collections.Counter(b["cat"] for b in B if b.get("venue"))
    order = [k for k, _ in c.most_common() if k != "other"] + ["other"]
    rows = [(CN[k], c[k], v[k], GC[GROUP[k]], f"已录用 {v[k]}") for k in order]
    ag = c["agent"] + c["injection"]
    hbars(rows, out, f'{len(B)} 个基准测什么：<b>Agent 占 {round(100*ag/len(B))}%</b>',
          '每篇只归一个主方向；深色为已被 2026 年会议或期刊录用', '')


def shifts(rows, out):
    """哑铃图：同一个对象只改一个条件，安全指标从 a 变到 b。rows: [name, a_lab, a, b_lab, b, metric]"""
    L, R, rh = 14, SW - 14, 96
    s = ""
    sx = lambda v: L + (R - L) * v / 100
    for i, (name, al, a, bl, b, metric) in enumerate(rows):
        y = i * rh
        s += f'<text x="0" y="{y+20}" font-size="17" font-weight="700" fill="{INK}">{name}<tspan font-size="16" font-weight="400" fill="{MUTE}">  {metric}</tspan></text>'
        cy = y + 44
        s += f'<line x1="{L}" y1="{cy}" x2="{R}" y2="{cy}" stroke="{GRID}" stroke-width="2"/>'
        s += f'<line x1="{sx(a):.1f}" y1="{cy}" x2="{sx(b):.1f}" y2="{cy}" stroke="{ACC}" stroke-width="5" opacity=".3"/>'
        s += f'<circle cx="{sx(a):.1f}" cy="{cy}" r="8" fill="{MUTE}"/><circle cx="{sx(b):.1f}" cy="{cy}" r="8" fill="{ACC}"/>'
        # 数值标签放在点下方，按左右位置选对齐方向，避免出界
        def lab(v, text, col, bold):
            anc = "start" if v < 50 else "end"
            x = sx(v) - 8 if anc == "start" else sx(v) + 8
            return f'<text x="{x:.1f}" y="{cy+28}" font-size="16" fill="{col}" font-weight="{bold}" text-anchor="{anc}">{text}</text>'
        s += lab(a, f"{al} {a:g}%", INK2, 400)
        if abs(sx(a) - sx(b)) < 170:  # 两点太近：改后的标签放到橙点右侧同一行
            s += f'<text x="{sx(b)+14:.1f}" y="{cy+6}" font-size="16" fill="{ACC}" font-weight="700">{bl} {b:g}%</text>'
        else:
            s += lab(b, f"{bl} {b:g}%", ACC, 700)
    html = (f'<h1>只改一个条件，<b>安全结论就变了</b></h1>'
            f'<p class="s">灰点为原条件，橙点为改后；横轴 0 到 100%</p>'
            f'<svg width="{SW}" height="{len(rows)*rh}" xmlns="http://www.w3.org/2000/svg">{s}</svg>'
            f'<div class="ft">数字均来自各论文摘要</div>')
    shot(html, out)


if __name__ == "__main__":
    B = json.load(open(sys.argv[1]))
    a = sys.argv[2]
    monthly(B, f"{a}/monthly.png")
    cats(B, f"{a}/cats.png")
    if len(sys.argv) > 3:
        X = json.load(open(sys.argv[3]))
        n = X["n_agent"]
        hbars([(lab, v, None, GC[0], f"{round(100*v/n)}%") for lab, v in X["surfaces"]], f"{a}/surfaces.png",
              f'{n} 个 Agent 基准测哪类 Agent：<b>技能和记忆成新热点</b>',
              f'按标题和摘要关键词归类，一篇可算多类；百分比相对这 {n} 个',
              '', L=170)
        shifts(X["shifts"], f"{a}/shifts.png")
