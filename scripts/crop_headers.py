#!/usr/bin/env python3
"""批量截论文题头（标题 + 作者 + 单位），给获奖盘点这类多论文文章用。

在第一页（USENIX 带封面页时取第二页）找到 Abstract 所在行，截取它上方的全部文字区，
矢量渲染成 PNG。截不准的可以用 --bbox slug=x0,y0,x1,y1（PDF point）手工指定。

用法：python scripts/crop_headers.py <pdf_dir> <out_dir> [--zoom 3] [--bbox slug=...]
"""
import argparse
import re
from pathlib import Path

import fitz

COVER = re.compile(r"This paper is included in the Proceedings|Open access to the Proceedings", re.I)
ABS = re.compile(r"^\s*[—\-–]?\s*Abstract\b|^\s*A\s*B\s*S\s*T\s*R\s*A\s*C\s*T", re.I)


def header_rect(page):
    blocks = [b for b in page.get_text("blocks") if b[4].strip()]
    abs_y = None
    for b in sorted(blocks, key=lambda b: b[1]):
        if ABS.search(b[4]):
            abs_y = b[1]
            break
    if abs_y is None:  # 退路：取页面上 35%
        abs_y = page.rect.height * 0.35
    above = [b for b in blocks if b[3] <= abs_y + 1 and b[1] > 20]
    # 去掉页眉一类的极小行（会议名、页码）只在最顶端时
    x0 = min(b[0] for b in above)
    x1 = max(b[2] for b in above)
    y0 = min(b[1] for b in above)
    y1 = max(b[3] for b in above)
    pad = 6
    return fitz.Rect(max(0, x0 - pad), max(0, y0 - pad), min(page.rect.width, x1 + pad), y1 + pad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--zoom", type=float, default=3)
    ap.add_argument("--bbox", action="append", default=[])
    ap.add_argument("--page", action="append", default=[], help="slug=页码（从 0 起）")
    a = ap.parse_args()
    manual = {k: [float(v) for v in s.split(",")] for k, s in (x.split("=") for x in a.bbox)}
    pages = {k: int(v) for k, v in (x.split("=") for x in a.page)}
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for pdf in sorted(Path(a.pdf_dir).glob("*.pdf")):
        slug = pdf.stem
        doc = fitz.open(pdf)
        pno = pages.get(slug, 1 if COVER.search(doc[0].get_text()) else 0)
        page = doc[pno]
        r = fitz.Rect(manual[slug]) if slug in manual else header_rect(page)
        pix = page.get_pixmap(clip=r, matrix=fitz.Matrix(a.zoom, a.zoom))
        pix.save(out / f"{slug}.png")
        print(f"{slug}: page {pno} bbox {[round(v) for v in r]} -> {pix.width}x{pix.height}")


if __name__ == "__main__":
    main()
