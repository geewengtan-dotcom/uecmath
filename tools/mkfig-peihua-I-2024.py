# -*- coding: utf-8 -*-
"""2024 培华 I 题图：两枚硬币 + 曲线 x=2y^2 面积。"""
import os, math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-peihua-I")
FONT = "KaTeX_Math, 'Times New Roman', serif"


def write(name, W, H, body):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
           '<rect width="%d" height="%d" fill="#fff"/>' % (W, H, W, H, W, H)
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)
    print("wrote", name)


def T(x, y, s, size=12, anchor="middle", italic=False):
    it = ' font-style="italic"' if italic else ""
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" text-anchor="%s"%s fill="#111">%s</text>'
            % (x, y, FONT, size, anchor, it, s))


S = 6.0
OX, OY = 85.0, 150.0


def p(x, y):
    return (OX + S * x, OY - S * y)


A = (0.0, 12.0)
B = (20 * math.cos(math.asin(0.2)), 8.0)
P = (A[0] + 0.6 * (B[0] - A[0]), A[1] + 0.6 * (B[1] - A[1]))
pa, pb, pp = p(*A), p(*B), p(*P)
ta, tb = p(0, 0), p(B[0], 0)
body = []
# 直线 CD
body.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.7"/>'
            % (p(-3, 0)[0], OY, p(24, 0)[0], OY))
pts = ["%.1f,%.1f" % ta, "%.1f,%.1f" % tb, "%.1f,%.1f" % pb, "%.1f,%.1f" % pa]
body.append('<polygon points="%s" fill="#cfd6de" stroke="none"/>' % " ".join(pts))
# 扇形 A（白色）：A 到 T_A 再到 P
aP = math.atan2(pp[1] - pa[1], pp[0] - pa[0])
aT = math.pi / 2
sec = ["%.1f,%.1f" % pa]
for i in range(0, 61):
    a = aT + (aP - aT) * i / 60
    sec.append("%.1f,%.1f" % (pa[0] + 1.03 * 12 * S * math.cos(a), pa[1] + 1.03 * 12 * S * math.sin(a)))
body.append('<polygon points="%s" fill="#ffffff" stroke="#ffffff" stroke-width="2"/>' % " ".join(sec))
# 扇形 B（白色）：B 到 T_B 再到 P
bP = math.atan2(pp[1] - pb[1], pp[0] - pb[0])
bT = math.pi / 2
if bP < bT:
    bP += 2 * math.pi
sec = ["%.1f,%.1f" % pb]
for i in range(0, 61):
    a = bT + (bP - bT) * i / 60
    sec.append("%.1f,%.1f" % (pb[0] + 1.03 * 8 * S * math.cos(a), pb[1] + 1.03 * 8 * S * math.sin(a)))
body.append('<polygon points="%s" fill="#ffffff" stroke="#ffffff" stroke-width="2"/>' % " ".join(sec))
for c, r in ((pa, 12 * S), (pb, 8 * S)):
    body.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#111" stroke-width="1.7"/>'
                % (c[0], c[1], r))
for c in (pa, pb):
    body.append('<circle cx="%.1f" cy="%.1f" r="2.4" fill="#111"/>' % c)
body.append('<circle cx="%.1f" cy="%.1f" r="2.4" fill="#111"/>' % pp)
body.append(T(pa[0] - 6, pa[1] - 8, "A", 13, "end", True))
body.append(T(pb[0] + 6, pb[1] - 10, "B", 13, "start", True))
body.append(T(pa[0] - 8, OY + 16, "C", 13, "end", True))
body.append(T(tb[0] + 4, OY + 16, "D", 13, "start", True))
body.append(T(pa[0] + 6, pa[1] + 26, "12 cm", 11, "start"))
body.append(T(pb[0] + 8, pb[1] + 32, "8 cm", 11, "start"))
write("fig-q7c.svg", 300, 180, body)

# ---------- 图：曲线 x = 2y^2 ----------
SX2, SY2 = 9.0, 40.0
GX, GY = 70.0, 200.0


def g(x, y):
    return (GX + SX2 * x, GY - SY2 * y)


c = 2.0
a = 2 * c * c
b = []
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.2"/>'
         % (g(-0.9, 0)[0], GY, g(10.6, 0)[0], GY))
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.2"/>'
         % (GX, g(0, -0.55)[1], GX, g(0, 2.75)[1]))
pts = []
for i in range(41):
    pts.append("%.1f,%.1f" % g(0, c * i / 40))
for i in range(41):
    y = c - c * i / 40
    pts.append("%.1f,%.1f" % g(2 * y * y, y))
b.append('<polygon points="%s" fill="#cfd6de" stroke="none"/>' % " ".join(pts))
pts = []
for i in range(41):
    y = c * i / 40
    pts.append("%.1f,%.1f" % g(2 * y * y, y))
for i in range(41):
    y = c - c * i / 40
    pts.append("%.1f,%.1f" % g(a, y))
b.append('<polygon points="%s" fill="#eef1f4" stroke="none"/>' % " ".join(pts))
pp = []
for i in range(81):
    y = 2.55 * i / 80
    pp.append("%.1f,%.1f" % g(2 * y * y, y))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1.8"/>' % " ".join(pp))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1" stroke-dasharray="5 3"/>'
         % " ".join("%.1f,%.1f" % g(*q) for q in [(0, 0), (a, 0), (a, c), (0, c), (0, 0)]))
for q in [(0, 0), (a, 0), (a, c), (0, c)]:
    b.append('<circle cx="%.1f" cy="%.1f" r="2.3" fill="#111"/>' % g(*q))
b.append(T(g(0, 0)[0] - 10, GY + 15, "O", 12, "end", True))
b.append(T(g(a, 0)[0], GY + 17, "A", 12, "middle", True))
b.append(T(g(0, c)[0] - 9, g(0, c)[1] + 4, "C", 12, "end", True))
b.append(T(g(a, c)[0] + 12, g(a, c)[1] - 26, "B(a, c)", 11, "start"))
b.append(T(*g(1.3, 1.45), s="P", size=13))
b.append(T(*g(5.4, 0.75), s="Q", size=13))
b.append(T(*g(3.2, -0.62), s="x = 2y&#178;", size=12, anchor="middle"))
b.append(T(g(10.5, 0)[0], GY - 6, "x", 13, "middle", True))
b.append(T(GX - 8, g(0, 2.75)[1] + 8, "y", 13, "middle", True))
write("fig-q12b.svg", 290, 245, b)




