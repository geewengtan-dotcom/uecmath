# -*- coding: utf-8 -*-
"""2024 滨华 II 图生成：Q2 锐角三角形、Q19 玫瑰线 r=cos3θ。"""
import os
import math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-pinhua-II")
FONT = "KaTeX_Math, 'Times New Roman', serif"
LAB = "SimSun, 'Songti SC', serif"


def write(name, W, H, body):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
           'role="img"><rect width="%d" height="%d" fill="#fff"/>' % (W, H, W, H, W, H)
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)
    print("wrote", name)


# ---------------- 图 1：锐角三角形 ABC ----------------
c = 1.9
S = 120.0
B = (44.0, 240.0)
A = (B[0] + c * S, 240.0)
xc = (c * c + 4 - 1) / (2 * c)
yc = math.sqrt(4 - xc * xc)
C = (B[0] + xc * S, 240.0 - yc * S)
b = []
b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#eef3fb" stroke="#111" stroke-width="1.8"/>'
         % (B[0], B[1], C[0], C[1], A[0], A[1]))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="16" font-style="italic" text-anchor="end">B</text>'
         % (B[0] - 8, B[1] + 6, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="16" font-style="italic">A</text>'
         % (A[0] + 8, A[1] + 6, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="16" font-style="italic">C</text>'
         % (C[0] - 4, C[1] - 10, FONT))
mx, my = (B[0] + C[0]) / 2, (B[1] + C[1]) / 2
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" text-anchor="middle">2</text>'
         % (mx - 14, my - 8, FONT))
mx2, my2 = (A[0] + C[0]) / 2, (A[1] + C[1]) / 2
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15">1</text>'
         % (mx2 + 12, my2 + 2, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" font-style="italic" text-anchor="middle">c</text>'
         % ((B[0] + A[0]) / 2, 264.0, FONT))
write("fig-q2-1.svg", 340, 290, b)

# ---------------- 图 2：玫瑰线 r = cos 3θ ----------------
W, H = 400, 340
O = (200.0, 170.0)
R = 130.0
b = []
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.3"/>'
         % (O[0] - 30, O[1], O[0] + R + 34, O[1]))
b.append('<path d="M%.1f,%.1f l-9,4 l0,-8 z" fill="#111"/>' % (O[0] + R + 34, O[1]))
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.3"/>'
         % (O[0], O[1] + 30, O[0], O[1] - R - 24))
b.append('<path d="M%.1f,%.1f l4,-9 l-8,0 z" fill="#111"/>' % (O[0], O[1] - R - 24))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" font-style="italic">y</text>'
         % (O[0] + 8, O[1] - R - 26, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" font-style="italic">x</text>'
         % (O[0] + R + 26, O[1] - 8, FONT))
# 花瓣填充
pts = []
n = 1200
for i in range(n + 1):
    th = 2 * math.pi * i / n
    r = math.cos(3 * th)
    pts.append((O[0] + R * r * math.cos(th), O[1] - R * r * math.sin(th)))
for k in range(3):
    a0, a1 = k * 2 * math.pi / 3 - math.pi / 6, k * 2 * math.pi / 3 + math.pi / 6
    pp = []
    m = 200
    for i in range(m + 1):
        th = a0 + (a1 - a0) * i / m
        r = math.cos(3 * th)
        pp.append("%.1f,%.1f" % (O[0] + R * r * math.cos(th), O[1] - R * r * math.sin(th)))
    b.append('<polygon points="%s" fill="#dfe7ee" stroke="none"/>' % " ".join(pp))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1.8"/>'
         % " ".join("%.1f,%.1f" % p for p in pts))
# θ=π/6 虚线
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.1" stroke-dasharray="5 4"/>'
         % (O[0], O[1], O[0] + (R + 24) * math.cos(math.pi / 6), O[1] - (R + 24) * math.sin(math.pi / 6)))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="14">&#952; = &#960;/6</text>'
         % (O[0] + (R + 30) * math.cos(math.pi / 6) - 6, O[1] - (R + 30) * math.sin(math.pi / 6) - 6, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="13" font-style="italic">r = cos 3&#952;</text>'
         % (O[0] + 34, O[1] + 44, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="14" text-anchor="end">O</text>'
         % (O[0] - 8, O[1] + 18, LAB))
write("fig-q19-1.svg", W, H, b)