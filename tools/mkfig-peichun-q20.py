# -*- coding: utf-8 -*-
import os, math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-pei-chun-II")
W, H, cx, cy, s = 340, 310, 170, 155, 38
FONT = "KaTeX_Math, 'Times New Roman', serif"
b = []
b.append('<line x1="6" y1="%d" x2="%d" y2="%d" stroke="#999" stroke-width="0.9"/>' % (cy, W - 6, cy))
b.append('<line x1="%d" y1="6" x2="%d" y2="%d" stroke="#999" stroke-width="0.9"/>' % (cx, cx, H - 6))
b.append('<path d="M%d,%d l-9,3 l0,-6 z" fill="#999"/>' % (W - 8, cy))
b.append('<path d="M%d,8 l3,9 l-6,0 z" fill="#999"/>' % cx)
for k in (1, 2, 3, 4):
    for sgn in (1, -1):
        x = cx + sgn * k * s
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#999" stroke-width="1"/>'
                 % (x, cy - 3, x, cy + 3))
        if sgn > 0:
            b.append('<text x="%d" y="%d" font-family="%s" font-size="11" text-anchor="middle" fill="#555">%d</text>'
                     % (x, cy + 16, FONT, k))
for j in range(8):
    t0, t1 = j * math.pi / 4, (j + 1) * math.pi / 4
    pts = []
    for i in range(81):
        th = t0 + (t1 - t0) * i / 80
        r = 3 * math.sin(2 * th)
        if r < 0:
            th2, r2 = th + math.pi, -r
        else:
            th2, r2 = th, r
        pts.append("%.1f,%.1f" % (cx + r2 * s * math.cos(th2), cy - r2 * s * math.sin(th2)))
    b.append('<polyline points="%s" fill="none" stroke="#1f6fb2" stroke-width="1.7"/>' % " ".join(pts))
b.append('<text x="%d" y="%d" font-family="%s" font-size="13" fill="#111">r = 3sin2t</text>'
         % (cx + 1.55 * s, cy - 2.3 * s, FONT))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
       'role="img" aria-label="四瓣曲线 r=3sin2theta"><rect width="%d" height="%d" fill="#fff"/>'
       % (W, H, W, H, W, H) + "".join(b) + "</svg>")
open(os.path.join(OUT, "fig-q20-1.svg"), "w", encoding="utf-8").write(svg)
print("ok")