# -*- coding: utf-8 -*-
"""从 PDF 页裁切指定区域，高倍放大。用法: crop5b.py pdf page l t r b out scale"""
import sys, pymupdf
from PIL import Image

pdf, page, l, t, r, b, out, scale = sys.argv[1], int(sys.argv[2]), *[float(x) for x in sys.argv[3:7]], sys.argv[7], float(sys.argv[8])
doc = pymupdf.open(pdf)
pg = doc[page - 1]
clip = pymupdf.Rect(l, t, r, b)
pix = pg.get_pixmap(clip=clip, matrix=pymupdf.Matrix(scale, scale))
pix.save(out)
print(out, pix.width, pix.height)