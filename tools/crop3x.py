# -*- coding: utf-8 -*-
"""放大裁切原卷某区域，用于判读印刷体细节"""
import sys, pymupdf

pdf = sys.argv[1]; page = int(sys.argv[2])
l, t, r, b = [float(v) for v in sys.argv[3:7]]
out = sys.argv[7]; scale = float(sys.argv[8]) if len(sys.argv) > 8 else 3.0
doc = pymupdf.open(pdf)
pg = doc[page - 1]
clip = pymupdf.Rect(l, t, r, b)
pix = pg.get_pixmap(clip=clip, matrix=pymupdf.Matrix(scale, scale))
pix.save(out)
print(out, pix.width, pix.height)