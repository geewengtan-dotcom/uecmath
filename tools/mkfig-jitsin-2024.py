# -*- coding: utf-8 -*-
"""2024 日新 图生成：Q5 扇形、Q9 饼图、Q12 两曲线阴影。"""
import os
import math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-jitsin")
FONT = "KaTeX_Math, 'Times New Roman', serif"
LAB = "SimSun, 'Songti SC', serif"


def write(name, W, H, body):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
           'role="img"><rect width="%d" height="%d" fill="#fff"/>' % (W, H, W, H, W, H)
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)
    print("wrote", name)


# ---------------- 图 1：扇形 AOB ----------------
W, H = 360, 260
O = (150.0, 215.0)
R = 150.0
th = math.radians(49.1076)
A = (O[0] + R * math.cos(math.radians(72)), O[1] - R * math.sin(math.radians(72)))
B = (O[0] + R * math.cos(math.radians(72 - 49.1076)), O[1] - R * math.sin(math.radians(72 - 49.1076)))
b = []
b.append('<path d="M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 0,1 %.1f,%.1f Z" fill="#eaf1fa" stroke="#111" stroke-width="1.6"/>'
         % (O[0], O[1], A[0], A[1], R, R, B[0], B[1]))
b.append('<circle cx="%.1f" cy="%.1f" r="2.6" fill="#111"/>' % O)
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" font-style="italic">O</text>'
         % (O[0] - 16, O[1] + 6, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" font-style="italic">A</text>'
         % (A[0] + 4, A[1] - 6, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" font-style="italic">B</text>'
         % (B[0] + 8, B[1] + 10, FONT))
mx, my = (O[0] + A[0]) / 2, (O[1] + A[1]) / 2
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="14">35 cm</text>'
         % (mx + 6, my - 6, LAB))
write("fig-q5-1.svg", W, H, b)

# ---------------- 图 2：饼图 ----------------
W, H = 380, 360
C = (185.0, 180.0)
R = 132.0
parts = [("成人", 0, 144, "#dbe7f6"), ("学生", 0, -90, "#e8eef7"),
         ("长辈", 144, 210, "#dbe7f6"), ("小孩", 210, 270, "#e8eef7")]
b = []
for label, s0, s1, fill in parts:
    a0, a1 = math.radians(s0), math.radians(s1)
    p0 = (C[0] + R * math.cos(a0), C[1] - R * math.sin(a0))
    p1 = (C[0] + R * math.cos(a1), C[1] - R * math.sin(a1))
    b.append('<path d="M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 0,%d %.1f,%.1f Z" fill="%s" stroke="#111" stroke-width="1.3"/>'
             % (C[0], C[1], p0[0], p0[1], R, R, 0 if s1 > s0 else 1, p1[0], p1[1], fill))
    mid = math.radians((s0 + s1) / 2)
    lx = C[0] + R * 0.66 * math.cos(mid)
    ly = C[1] - R * 0.66 * math.sin(mid)
    b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="14" text-anchor="middle">%s</text>'
             % (lx, ly, LAB, label))
am = math.radians(72)
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="13" text-anchor="middle">144°</text>'
         % (C[0] + R * 0.42 * math.cos(am) - 4, C[1] - R * 0.42 * math.sin(am) + 5, FONT))
b.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#111" stroke-width="1.1"/>'
         % (C[0] + 24, C[1] + 3, C[0] + 24, C[1] + 26, C[0] + 2, C[1] + 26))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="13">90°</text>'
         % (C[0] + 30, C[1] + 42, FONT))
write("fig-q9-1.svg", W, H, b)

# ---------------- 图 3：两曲线阴影 ----------------
W, H = 400, 370
ox, oy = 80.0, 310.0
ux, uy = 60.0, 30.0


def X(x):
    return ox + ux * x


def Y(y):
    return oy - uy * y


b = []
# 阴影（x 从 0 到 2，上界 -x^2+4x+1，下界 x^2+1）
pts = []
for i in range(41):
    x = 2.0 * i / 40
    pts.append("%.1f,%.1f" % (X(x), Y(-x * x + 4 * x + 1)))
for i in range(41):
    x = 2.0 - 2.0 * i / 40
    pts.append("%.1f,%.1f" % (X(x), Y(x * x + 1)))
b.append('<polygon points="%s" fill="#cfe0f5" stroke="none"/>' % " ".join(pts))
# 坐标轴
b.append('<line x1="14" y1="%.1f" x2="%d" y2="%.1f" stroke="#111" stroke-width="1.3"/>' % (oy, W - 10, oy))
b.append('<path d="M%d,%.1f l-10,4 l0,-8 z" fill="#111"/>' % (W - 8, oy))
b.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="20" stroke="#111" stroke-width="1.3"/>' % (ox, H - 30, ox))
b.append('<path d="M%.1f,20 l4,10 l-8,0 z" fill="#111"/>' % ox)
b.append('<text x="%.1f" y="34" font-family="%s" font-size="15" font-style="italic">y</text>' % (ox + 8, FONT))
b.append('<text x="%d" y="%.1f" font-family="%s" font-size="15" font-style="italic">x</text>' % (W - 24, oy - 10, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="14" text-anchor="end">O</text>' % (ox - 8, oy + 18, FONT))
# 曲线 1：y = x^2 + 1
c1 = []
for i in range(61):
    x = -1.15 + 3.55 * i / 60
    c1.append("%.1f,%.1f" % (X(x), Y(x * x + 1)))
b.append('<polyline points="%s" fill="none" stroke="#1f6fb2" stroke-width="1.8"/>' % " ".join(c1))
# 曲线 2：y = -x^2 + 4x + 1
c2 = []
for i in range(61):
    x = -0.2 + 2.6 * i / 60
    c2.append("%.1f,%.1f" % (X(x), Y(-x * x + 4 * x + 1)))
b.append('<polyline points="%s" fill="none" stroke="#c0392b" stroke-width="1.8"/>' % " ".join(c2))
# 点 A、B
for (x, y, nm, dx, dy) in [(0, 1, "A", -16, 4), (2, 5, "B", 8, -6)]:
    b.append('<circle cx="%.1f" cy="%.1f" r="2.8" fill="#111"/>' % (X(x), Y(y)))
    b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" font-style="italic">%s</text>'
             % (X(x) + dx, Y(y) + dy, FONT, nm))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="13">y = x² + 1</text>'
         % (X(-1.1), Y(3.6), FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="13">y = −x² + 4x + 1</text>'
         % (X(0.35), Y(8.4), FONT))
write("fig-q12-1.svg", W, H, b)
