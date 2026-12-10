# -*- coding: utf-8 -*-
"""2025 坤成 I 预考 题图：正四面体 VABC、两指数曲线围成的区域。"""
import os, math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2025-kuen-cheng-I-pre")
FONT = "KaTeX_Math, 'Times New Roman', serif"
LAB = "SimSun, 'Songti SC', serif"


def write(name, W, H, body):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
           'role="img"><rect width="%d" height="%d" fill="#fff"/>' % (W, H, W, H, W, H)
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)
    print("wrote", name)


def L(x1, y1, x2, y2, w=1.7, dash=None, color="#111"):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>'
            % (x1, y1, x2, y2, color, w, d))


def T(x, y, s, size=15, anchor="middle", italic=False, lab=False, color="#111"):
    f = LAB if lab else FONT
    it = ' font-style="italic"' if italic else ""
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" text-anchor="%s"%s fill="%s">%s</text>'
            % (x, y, f, size, anchor, it, color, s))


# ---------------- 图 1：正四面体 VABC ----------------
V = (152.0, 46.0)
A = (52.0, 232.0)
B = (146.0, 262.0)
C = (252.0, 208.0)
b = []
b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#f4f6f9" stroke="none"/>'
         % (A[0], A[1], B[0], B[1], C[0], C[1]))
b.append(L(A[0], A[1], B[0], B[1]))
b.append(L(B[0], B[1], C[0], C[1], 1.3, "6 4"))
b.append(L(A[0], A[1], C[0], C[1]))
b.append(L(V[0], V[1], A[0], A[1]))
b.append(L(V[0], V[1], B[0], B[1]))
b.append(L(V[0], V[1], C[0], C[1]))
# 中点 M 与 AM、CM
M = ((V[0] + B[0]) / 2, (V[1] + B[1]) / 2)
b.append(L(A[0], A[1], M[0], M[1], 1.1, "4 3", "#444"))
b.append(L(C[0], C[1], M[0], M[1], 1.1, "4 3", "#444"))
b.append('<circle cx="%.1f" cy="%.1f" r="2.4" fill="#111"/>' % (M[0], M[1]))
b.append(T(V[0] + 4, V[1] - 8, "V", 15, "middle", True))
b.append(T(A[0] - 9, A[1] + 4, "A", 15, "end", True))
b.append(T(B[0] - 2, B[1] + 20, "B", 15, "middle", True))
b.append(T(C[0] + 9, C[1] + 8, "C", 15, "start", True))
b.append(T(M[0] - 12, M[1], "M", 13, "end"))

write("fig-diagram1.svg", 300, 290, b)

# ---------------- 图 2：y=e^x 与 y=e^(1-x)，x=0 与 x=1 ----------------
OX, OY, SX, SY = 78.0, 232.0, 128.0, 56.0


def px(x, y):
    return (OX + SX * x, OY - SY * y)


b = []
b.append(T(OX + 6, 46, "y", 15, "middle", True))
b.append('<path d="M%.1f,%.1f l4,-9 l-8,0 z" fill="#111"/>' % (OX, 42))
b.append(L(OX, OY + 6, OX, 44, 1.2))
b.append(L(OX - 10, OY, OX + SX + 46, OY, 1.2))
b.append('<path d="M%.1f,%.1f l-9,4 l0,-8 z" fill="#111"/>' % (OX + SX + 46, OY))
# 阴影：0..0.5 之间 e^{1-x} 在上，0.5..1 之间 e^x 在上
pp = []
for i in range(61):
    x = 0.5 * i / 60
    pp.append("%.1f,%.1f" % px(x, math.exp(1 - x)))
for i in range(61):
    x = 0.5 - 0.5 * i / 60
    pp.append("%.1f,%.1f" % px(x, math.exp(x)))
b.append('<polygon points="%s" fill="#d3dae2" stroke="none"/>' % " ".join(pp))
pp = []
for i in range(61):
    x = 0.5 + 0.5 * i / 60
    pp.append("%.1f,%.1f" % px(x, math.exp(x)))
for i in range(61):
    x = 1.0 - 0.5 * i / 60
    pp.append("%.1f,%.1f" % px(x, math.exp(1 - x)))
b.append('<polygon points="%s" fill="#d3dae2" stroke="none"/>' % " ".join(pp))
# 两曲线
pp = []
for i in range(61):
    x = -0.12 + 1.18 * i / 60
    pp.append("%.1f,%.1f" % px(x, math.exp(x)))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1.9"/>' % " ".join(pp))
pp = []
for i in range(61):
    x = -0.12 + 1.18 * i / 60
    pp.append("%.1f,%.1f" % px(x, math.exp(1 - x)))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1.9"/>' % " ".join(pp))
b.append(L(OX + SX, OY, OX + SX, 66, 1.1, "4 4", "#666"))
b.append(T(OX + SX, OY + 22, "x = 1", 13, "middle"))
b.append('<text x="%.1f" y="62" font-family="%s" font-size="13" text-anchor="start" fill="#111">y = e<tspan dy="-5" font-size="10">x</tspan></text>' % (OX + SX + 8, FONT))
b.append('<text x="%.1f" y="192" font-family="%s" font-size="13" text-anchor="start" fill="#111">y = e<tspan dy="-5" font-size="10">1&#8722;x</tspan></text>' % (OX + SX + 8, FONT))
b.append(T(OX + SX + 56, OY + 16, "x", 15, "middle", True))
write("fig-diagram2.svg", 320, 260, b)


