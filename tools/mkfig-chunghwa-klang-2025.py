# -*- coding: utf-8 -*-
"""2025 巴生中华 图生成：Q14 正棱锥、Q18 抛物线与直线、甲 2 棱锥、乙 12(c) 旋转体。"""
import os
import math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2025-chung-hwa-klang")
FONT = "KaTeX_Math, 'Times New Roman', serif"
LAB = "SimSun, 'Songti SC', serif"


def write(name, W, H, body):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
           'role="img"><rect width="%d" height="%d" fill="#fff"/>' % (W, H, W, H, W, H)
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)
    print("wrote", name)


def L(x1, y1, x2, y2, w=1.6, dash=None, color="#111"):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>'
            % (x1, y1, x2, y2, color, w, d))


def T(x, y, s, size=15, anchor="middle", italic=False, lab=False, color="#111"):
    f = LAB if lab else FONT
    it = ' font-style="italic"' if italic else ""
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" text-anchor="%s"%s fill="%s">%s</text>'
            % (x, y, f, size, anchor, it, color, s))


def RA(x, y, dx, dy, s=9):
    """直角符号：以 (x,y) 为角顶，朝 dx,dy 方向张开。"""
    ux, uy = dx, dy
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    px, py = -uy, ux
    p1 = (x + ux * s, y + uy * s)
    p2 = (x + ux * s + px * s, y + uy * s + py * s)
    p3 = (x + px * s, y + py * s)
    return ('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#111" stroke-width="1.1"/>'
            % (p1[0], p1[1], p2[0], p2[1], p3[0], p3[1]))


# ---------------- 图 1（Q14）：正棱锥 V-ABCD，高 17、底边 12 ----------------
s = 6.4
A = (52.0, 196.0)
B = (A[0] + 12 * s, 196.0)
ex, ey = 0.50, -0.32
k = 12 * s / math.hypot(ex, ey)
D = (A[0] + ex * k, A[1] + ey * k)
C = (B[0] + ex * k, B[1] + ey * k)
O = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
V = (O[0], O[1] - 17 * s)
M = ((A[0] + B[0]) / 2, 196.0)
b = []
b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#f4f6f9" stroke="none"/>'
         % (A[0], A[1], B[0], B[1], C[0], C[1], D[0], D[1]))
b.append(L(A[0], A[1], B[0], B[1]))
b.append(L(B[0], B[1], C[0], C[1]))
b.append(L(A[0], A[1], D[0], D[1], 1.3, "6 4"))
b.append(L(D[0], D[1], C[0], C[1], 1.3, "6 4"))
b.append(L(V[0], V[1], A[0], A[1]))
b.append(L(V[0], V[1], B[0], B[1]))
b.append(L(V[0], V[1], C[0], C[1]))
b.append(L(V[0], V[1], D[0], D[1], 1.3, "6 4"))
# 高 VO 与底面中心到边的 OM
b.append(L(V[0], V[1], O[0], O[1], 1.3, "6 4", "#333"))
b.append(L(O[0], O[1], M[0], M[1], 1.2, "4 3", "#333"))
b.append(L(V[0], V[1], M[0], M[1], 1.1, None, "#333"))
b.append(RA(O[0], O[1], 0, -1))
b.append(T(A[0] - 8, A[1] + 6, "A", 15, "end", True))
b.append(T(B[0] + 6, B[1] + 8, "B", 15, "start", True))
b.append(T(C[0] + 6, C[1] + 10, "C", 15, "start", True))
b.append(T(D[0] - 11, D[1] - 7, "D", 15, "middle", True))
b.append(T(V[0] + 4, V[1] - 8, "V", 15, "middle", True))
b.append(T(O[0] + 15, O[1] - 1, "O", 13, "start", True))
b.append(T(M[0] + 2, M[1] + 16, "M", 13, "middle", True))
b.append(T(O[0] + 9, 114, "17", 14, "start"))
b.append(T((O[0] + M[0]) / 2, O[1] + 12, "6", 14, "middle"))
b.append(T((A[0] + B[0]) / 2, 226.0, "12", 14, "middle"))
write("fig-q14-1.svg", 300, 240, b)

# ---------------- 图 2（Q18）：y = x(4-x) 与 y = x ----------------
S, OX, OY = 44.0, 62.0, 250.0


def ax(x, y):
    return (OX + S * x, OY - S * y)


b = []
b.append(T(*ax(4.35, 0.12), s="x", size=15, italic=True))
b.append(T(*ax(0.28, 4.6), s="y", size=15, italic=True))
b.append(T(*ax(-0.22, -0.35), s="O", size=13, lab=True))
b.append('<path d="M%.1f,%.1f l-9,4 l0,-8 z" fill="#111"/>' % ax(-0.85, 0))
b.append('<path d="M%.1f,%.1f l4,-9 l-8,0 z" fill="#111"/>' % ax(0, 4.85))
b.append(L(*ax(-0.9, 0), *ax(4.55, 0), 1.2))
b.append(L(*ax(0, -0.5), *ax(0, 4.8), 1.2))
# 阴影：0..3 之间（曲线在上，直线在下）
pp = []
for i in range(121):
    x = 3.0 * i / 120
    pp.append("%.1f,%.1f" % ax(x, x * (4 - x)))
for i in range(121):
    x = 3.0 - 3.0 * i / 120
    pp.append("%.1f,%.1f" % ax(x, x))
b.append('<polygon points="%s" fill="#d8dee6" stroke="none"/>' % " ".join(pp))
# 曲线
pp = []
for i in range(181):
    x = -0.9 + 5.4 * i / 180
    pp.append("%.1f,%.1f" % ax(x, x * (4 - x)))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1.8"/>' % " ".join(pp))
b.append(L(*ax(-0.9, -0.9), *ax(4.55, 4.55), 1.5))
b.append(T(*ax(3.75, 3.4), s="y = x", size=13))
b.append(T(*ax(4.45, 0.55), s="y = x(4 &#8722; x)", size=12, anchor="start"))
for t in (1, 2, 3):
    b.append(L(*ax(t, 0), *ax(t, -0.12), 1.2))
    b.append(T(*ax(t, -0.42), s=str(t), size=12))
b.append(L(*ax(3, 0), *ax(3, 3), 1.0, "4 4", "#666"))
write("fig-q18-2.svg", 360, 300, b)

# ---------------- 图 1（甲 2）：棱锥，V 在 D 正上方 ----------------
s = 9.0
A = (58.0, 246.0)
B = (A[0] + 7 * s, 246.0)
w = math.sqrt(308.0)
h = math.sqrt(176.0)
ex, ey = 0.55, -0.42
k = s / math.hypot(ex, ey)
D = (A[0] + ex * k * w, A[1] + ey * k * w)
C = (B[0] + ex * k * w, B[1] + ey * k * w)
V = (D[0], D[1] - h * s)
B2 = []
B2.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#f4f6f9" stroke="none"/>'
          % (A[0], A[1], B[0], B[1], C[0], C[1], D[0], D[1]))
B2.append(L(A[0], A[1], B[0], B[1], 1.7))
B2.append(L(B[0], B[1], C[0], C[1], 1.7))
B2.append(L(D[0], D[1], C[0], C[1], 1.7))
B2.append(L(A[0], A[1], D[0], D[1], 1.3, "7 4"))
B2.append(L(V[0], V[1], A[0], A[1], 1.7))
B2.append(L(V[0], V[1], B[0], B[1], 1.7))
B2.append(L(V[0], V[1], C[0], C[1], 1.7))
B2.append(L(V[0], V[1], D[0], D[1], 1.5, "7 4"))
B2.append(RA(D[0], D[1], 0, -1, 8))

B2.append(T(A[0] - 9, A[1] + 4, "A", 15, "end", True))
B2.append(T(B[0] + 2, B[1] + 18, "B", 15, "middle", True))
B2.append(T(C[0] + 8, C[1] + 12, "C", 15, "start", True))
B2.append(T(D[0] + 16, D[1] + 2, "D", 15, "start", True))
B2.append(T(V[0] + 6, V[1] - 6, "V", 15, "middle", True))
B2.append(T((A[0] + B[0]) / 2, A[1] + 20, "7 cm", 13, "middle"))
B2.append(T((A[0] + V[0]) / 2 - 26, (A[1] + V[1]) / 2 - 4, "22 cm", 13, "middle"))
B2.append(T((C[0] + V[0]) / 2 + 28, (C[1] + V[1]) / 2 + 6, "15 cm", 13, "middle"))
write("fig-jia2-1.svg", 300, 290, B2)

# ---------------- 图 2（乙 12c）：y = 4-x^2 与 2x+y = 4 ----------------
S, OX, OY = 40.0, 180.0, 240.0


def ax2(x, y):
    return (OX + S * x, OY - S * y)


b = []
b.append(T(OX + S * 2.85, OY + 20, "x", 15, "middle", True))
b.append(T(OX + 18, OY - S * 5.0, "y", 15, "middle", True))
b.append(T(OX - 20, OY + 18, "O", 13, "middle", lab=True))
b.append('<path d="M%.1f,%.1f l-9,4 l0,-8 z" fill="#111"/>' % ax2(-3.0, 0))
b.append('<path d="M%.1f,%.1f l4,-9 l-8,0 z" fill="#111"/>' % ax2(0, 5.0))
b.append(L(*ax2(-3.05, 0), *ax2(3.05, 0), 1.2))
b.append(L(*ax2(0, -1.7), *ax2(0, 4.95), 1.2))
pp = []
for i in range(121):
    x = 2.0 * i / 120
    pp.append("%.1f,%.1f" % ax2(x, 4 - x * x))
for i in range(121):
    x = 2.0 - 2.0 * i / 120
    pp.append("%.1f,%.1f" % ax2(x, 4 - 2 * x))
b.append('<polygon points="%s" fill="#9aa6b2" fill-opacity="0.5" stroke="none"/>' % " ".join(pp))
pp = []
for i in range(241):
    x = -2.45 + 4.9 * i / 240
    pp.append("%.1f,%.1f" % ax2(x, 4 - x * x))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1.9"/>' % " ".join(pp))
b.append(L(*ax2(0.0, 4.0), *ax2(2.75, -1.5), 1.7))
b.append(T(OX + S * 2.5, OY - S * 2.2, s="y = 4 &#8722; x&#178;", size=13))
b.append(T(OX + S * 3.0, OY + S * 1.5, s="2x + y = 4", size=12, anchor="start"))
b.append(T(OX + S * 2.0, OY + 18, "2", 12, "middle"))
b.append(L(*ax2(2, 0), *ax2(2, -0.12), 1.2))

write("fig-yi12-2.svg", 380, 340, b)






