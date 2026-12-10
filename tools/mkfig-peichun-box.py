# -*- coding: utf-8 -*-
"""重画 2024-pei-chun-II 图 1：长方体 ABCD-EFGH（A 前左下, B 前右下, C 后右下, D 后左下）。"""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-pei-chun-II")
FONT = "KaTeX_Math, 'Times New Roman', serif"
W, H, VB = 640, 520, "138 206 406 280"

A = (170, 450)
xv = (60, 0)
yv = (32, -24)
zv = (0, -70)


def pt(x, y, z):
    return (A[0] + x * xv[0] + y * yv[0] + z * zv[0],
            A[1] + x * xv[1] + y * yv[1] + z * zv[1])


P = {"A": pt(0, 0, 0), "B": pt(4, 0, 0), "C": pt(4, 3, 0), "D": pt(0, 3, 0),
     "E": pt(0, 0, 2), "F": pt(4, 0, 2), "G": pt(4, 3, 2), "H": pt(0, 3, 2)}

b = ['<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]


def seg(p, q, dashed=False):
    if dashed:
        style = ' stroke="#666" stroke-width="1.5" stroke-dasharray="7 5"'
    else:
        style = ' stroke="#111" stroke-width="1.7"'
    b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"%s/>'
             % (P[p][0], P[p][1], P[q][0], P[q][1], style))


for e in [("A", "B"), ("B", "C"), ("C", "G"), ("G", "H"), ("H", "E"), ("E", "A"),
          ("E", "F"), ("F", "G"), ("B", "F")]:
    seg(*e)
for e in [("A", "D"), ("D", "C"), ("D", "H")]:
    seg(*e, dashed=True)

OFF = {"A": (-16, 14), "B": (2, 20), "C": (10, 12), "D": (-6, 18),
       "E": (-18, -2), "F": (13, 11), "G": (10, 2), "H": (-16, -4)}
for k, (dx, dy) in OFF.items():
    b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="16" font-style="italic" '
             'fill="#111">%s</text>' % (P[k][0] + dx, P[k][1] + dy, FONT, k))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="%d" height="%d" '
       'role="img" aria-label="长方体 ABCD-EFGH"><title>长方体 ABCD-EFGH</title>'
       % (VB, W, H) + "".join(b) + "</svg>")
open(os.path.join(OUT, "fig-t1-1.svg"), "w", encoding="utf-8").write(svg)
print("box ok")