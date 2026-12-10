# -*- coding: utf-8 -*-
"""2026 循人 题图：柱体屋脊、纸板剪角、旋转体区域。"""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2026-tsunjin")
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


def T(x, y, s, size=14, anchor="middle", italic=False, lab=False):
    f = LAB if lab else FONT
    it = ' font-style="italic"' if italic else ""
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" text-anchor="%s"%s fill="#111">%s</text>'
            % (x, y, f, size, anchor, it, s))


# ---------- 图 1：底面 24x7、竖边 8、屋脊 12 ----------
ex, ey, ez = (7.6, -2.0), (5.2, -3.2), (0.0, -6.4)
A = (52.0, 264.0)
P = {"A": A}
P["B"] = (A[0] + 24 * ex[0], A[1] + 24 * ex[1])
P["D"] = (A[0] + 7 * ey[0], A[1] + 7 * ey[1])
P["C"] = (P["B"][0] + 7 * ey[0], P["B"][1] + 7 * ey[1])
for k, n in (("A", "F"), ("B", "J"), ("C", "I"), ("D", "E")):
    P[n] = (P[k][0], P[k][1] - 8 * 6.4)
mid_fj = ((P["F"][0] + P["J"][0]) / 2, (P["F"][1] + P["J"][1]) / 2)
mid_ei = ((P["E"][0] + P["I"][0]) / 2, (P["E"][1] + P["I"][1]) / 2)
P["G"] = (mid_fj[0], mid_fj[1] - 4 * 6.4)
P["H"] = (mid_ei[0], mid_ei[1] - 4 * 6.4)

b = []
b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#f7f9fb" stroke="none"/>'
         % (P["A"][0], P["A"][1], P["B"][0], P["B"][1], P["C"][0], P["C"][1], P["D"][0], P["D"][1]))
b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#eef2f6" stroke="none"/>'
         % (P["F"][0], P["F"][1], P["G"][0], P["G"][1], P["H"][0], P["H"][1], P["E"][0], P["E"][1]))
b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#e6ebf1" stroke="none"/>'
         % (P["J"][0], P["J"][1], P["I"][0], P["I"][1], P["H"][0], P["H"][1], P["G"][0], P["G"][1]))
# 底面
b.append(L(*P["A"], *P["B"]))
b.append(L(*P["B"], *P["C"]))
b.append(L(*P["A"], *P["D"], 1.3, "6 4"))
b.append(L(*P["D"], *P["C"], 1.3, "6 4"))
# 竖边
b.append(L(*P["A"], *P["F"]))
b.append(L(*P["B"], *P["J"]))
b.append(L(*P["C"], *P["I"]))
b.append(L(*P["D"], *P["E"], 1.3, "6 4"))
# 上底
b.append(L(*P["F"], *P["J"]))
b.append(L(*P["J"], *P["I"]))
b.append(L(*P["E"], *P["I"], 1.3, "6 4"))
# 屋顶
b.append(L(*P["F"], *P["G"]))
b.append(L(*P["G"], *P["J"]))
b.append(L(*P["G"], *P["H"]))
b.append(L(*P["E"], *P["H"], 1.3, "6 4"))
b.append(L(*P["H"], *P["I"], 1.3, "6 4"))
# 尺寸线
bx = 350.0
yb = P["C"][1] + 8
yr = yb - 12 * 6.4 + 4
b.append(L(bx, yb, bx, yr, 1.0, "3 3", "#666"))
b.append(L(bx - 5, yb, bx + 5, yb, 1.2, None, "#666"))
b.append(L(bx - 5, yr, bx + 5, yr, 1.2, None, "#666"))
b.append(T(bx + 8, (yb + yr) / 2 + 4, "12 m", 12, "start"))
b.append(L(P["C"][0] + 24, P["C"][1], P["C"][0] + 24, P["I"][1], 1.0, "3 3", "#666"))
b.append(T(P["C"][0] + 14, (P["C"][1] + P["I"][1]) / 2 + 4, "8 m", 12))
for k, dx, dy, an in [("A", -13, 8, "end"), ("B", 4, 18, "middle"), ("C", 6, 14, "end"),
                      ("D", -12, 12, "end"), ("E", -12, 2, "end"), ("F", -11, 6, "end"),
                      ("G", -13, -4, "end"), ("H", 0, -10, "middle"), ("I", 13, 2, "start"),
                      ("J", 13, 4, "start")]:
    b.append(T(P[k][0] + dx, P[k][1] + dy, k, 13, an, True))
b.append(T((P["A"][0] + P["B"][0]) / 2 - 14, (P["A"][1] + P["B"][1]) / 2 + 22, "24 m", 12))
b.append(T((P["B"][0] + P["C"][0]) / 2 + 14, (P["B"][1] + P["C"][1]) / 2 + 14, "7 m", 12))
write("fig-q9a-1.svg", 410, 300, b)

# ---------- 图 2：15 x 24 纸板剪角 ----------
W, H, sq = 15 * 5.0, 24 * 5.0, 18.0
b = []
x0, y0 = 60.0, 40.0
b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#f5f7fa" stroke="#111" stroke-width="1.6"/>'
         % (x0, y0, W, H))
for (cx, cy) in [(x0, y0), (x0 + W - sq, y0), (x0, y0 + H - sq), (x0 + W - sq, y0 + H - sq)]:
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#dfe4ea" stroke="#111" stroke-width="1.1" stroke-dasharray="4 3"/>'
             % (cx, cy, sq, sq))
b.append(T(x0 + sq / 2, y0 + sq / 2 + 4, "x", 12, "middle", True))
b.append(T(x0 + W - sq / 2, y0 + sq / 2 + 4, "x", 12, "middle", True))
b.append(T(x0 + sq / 2, y0 + H - sq / 2 + 4, "x", 12, "middle", True))
b.append(T(x0 + W - sq / 2, y0 + H - sq / 2 + 4, "x", 12, "middle", True))
b.append(T(x0 + W / 2, y0 + H + 22, "15 cm", 13))
b.append(T(x0 + W + 24, y0 + H / 2, "24 cm", 13, "start"))
b.append(L(x0 + sq, y0 + sq, x0 + W - sq, y0 + sq, 1.0, "4 3", "#888"))
b.append(L(x0 + sq, y0 + H - sq, x0 + W - sq, y0 + H - sq, 1.0, "4 3", "#888"))
b.append(L(x0 + sq, y0 + sq, x0 + sq, y0 + H - sq, 1.0, "4 3", "#888"))
b.append(L(x0 + W - sq, y0 + sq, x0 + W - sq, y0 + H - sq, 1.0, "4 3", "#888"))
write("fig-q11b-1.svg", 220, 210, b)

# ---------- 图 2b：折成的无盖盒子 ----------
e1, e2, e3 = (1.0, -0.15), (0.50, -0.56), (0.0, -1.0)
A0 = (72.0, 196.0)
b1 = (A0[0] + 118 * e1[0], A0[1] + 118 * e1[1])
d1 = (A0[0] + 66 * e2[0], A0[1] + 66 * e2[1])
c1 = (b1[0] + 66 * e2[0], b1[1] + 66 * e2[1])
hh = 44.0
A1 = (A0[0], A0[1] - hh)
B1 = (b1[0], b1[1] - hh)
C1 = (c1[0], c1[1] - hh)
D1 = (d1[0], d1[1] - hh)
b = []
# 盒壁内壁（示意薄壁）
ins = 7.0
a2 = (A1[0] + ins * 0.9, A1[1] + ins * 0.55)
b2 = (B1[0] - ins * 0.9, B1[1] + ins * 0.55)
c2 = (C1[0] - ins * 0.9, C1[1] + ins * 0.55)
d2 = (D1[0] + ins * 0.9, D1[1] + ins * 0.55)
b.append(L(*A0, *b1))
b.append(L(*b1, *c1))
b.append(L(*A0, *d1, 1.3, "6 4"))
b.append(L(*d1, *c1, 1.3, "6 4"))
b.append(L(*A0, *A1))
b.append(L(*b1, *B1))
b.append(L(*c1, *C1))
b.append(L(*d1, *D1, 1.3, "6 4"))
b.append(L(*A1, *B1))
b.append(L(*B1, *C1))
b.append(L(*A1, *D1))
b.append(L(*D1, *C1))
# 内壁与盒底
u = 0.13


def ins(p, q, r):
    return (p[0] + u * (q[0] - p[0]) + u * (r[0] - p[0]),
            p[1] + u * (q[1] - p[1]) + u * (r[1] - p[1]) - 5)


ai = ins(A0, b1, d1)
bi = ins(b1, c1, A0)
ci = ins(c1, d1, b1)
di = ins(d1, A0, c1)

b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#eef1f5" stroke="#111" stroke-width="1.2"/>'
         % (ai[0], ai[1], bi[0], bi[1], ci[0], ci[1], di[0], di[1]))
b.append(L(*ai, *A1, 0.9))
b.append(L(*bi, *B1, 0.9))
b.append(L(*ci, *C1, 0.9))
b.append(L(*di, *D1, 0.9, "5 3"))
b.append(T((A0[0] + b1[0]) / 2 - 6, (A0[1] + b1[1]) / 2 + 22, "15 &#8722; 2x", 12))
b.append(T((b1[0] + c1[0]) / 2 + 24, (b1[1] + c1[1]) / 2 + 14, "24 &#8722; 2x", 12, "start"))
b.append(T(A0[0] - 14, A0[1] - hh / 2 + 4, "x", 13, "end"))
b.append(L(A0[0] - 8, A0[1], A0[0] - 8, A1[1], 1.0, "2 2", "#666"))
write("fig-q11b-2.svg", 320, 240, b)

# ---------- 图 3：y=4/x^2 与 y=-x+3、x=4 ----------
SX, SY, OX, OY = 58.0, 50.0, 66.0, 258.0


def px(x, y):
    return (OX + SX * x, OY - SY * y)


b = []
b.append(L(*px(0, 0), *px(4.45, 0), 1.3))
b.append(L(*px(0, 0), *px(0, 4.15), 1.3))
b.append('<path d="M%.1f,%.1f l-9,4 l0,-8 z" fill="#111"/>' % px(0, 0))
b.append('<path d="M%.1f,%.1f l4,-9 l-8,0 z" fill="#111"/>' % px(0, 4.15))
b.append(T(OX + SX * 4.62, OY + 21, "x", 15, "middle", True))
b.append(T(OX - 18, OY - SY * 4.2, "y", 15, "middle", True))
b.append(T(OX - 13, OY + 18, "O", 12, "middle", lab=True))
# 阴影
pp = []
for i in range(61):
    x = 2 + i / 60
    pp.append("%.1f,%.1f" % px(x, 4 / (x * x)))
for i in range(61):
    x = 3 - i / 60
    pp.append("%.1f,%.1f" % px(x, 3 - x))
b.append('<polygon points="%s" fill="#d3dae2" stroke="none"/>' % " ".join(pp))
pp = []
for i in range(61):
    x = 3 + i / 60
    pp.append("%.1f,%.1f" % px(x, 4 / (x * x)))
pp.append("%.1f,%.1f" % px(4, 0))
pp.append("%.1f,%.1f" % px(3, 0))
b.append('<polygon points="%s" fill="#d3dae2" stroke="none"/>' % " ".join(pp))
# 曲线
pp = []
for i in range(101):
    x = 1.02 + 3.4 * i / 100
    pp.append("%.1f,%.1f" % px(x, 4 / (x * x)))
b.append('<polyline points="%s" fill="none" stroke="#111" stroke-width="1.9"/>' % " ".join(pp))
# 直线
b.append(L(*px(-0.1, 3.1), *px(3.3, -0.3), 1.7))
# x = 4
b.append(L(*px(4, 0), *px(4, 1.02), 1.4, "6 4", "#555"))
b.append(T(*px(1.62, 3.62), s="y = 4 / x&#178;", size=12))
b.append(T(*px(0.12, 3.36), s="y = &#8722;x + 3", size=12, anchor="start"))
b.append(T(OX + SX * 4.06, OY + 20, "x = 4", 12, "start"))
b.append('<circle cx="%.1f" cy="%.1f" r="2.8" fill="#111"/>' % px(2, 1))
b.append(T(*px(2.38, 1.44), "(2, 1)", 12, anchor="start"))
b.append(L(*px(2, 0), *px(2, -0.14), 1.0))
b.append(T(OX + SX * 2 - 2, OY + 16, "2", 11, "middle"))
write("fig-q12b-1.svg", 380, 310, b)



# ---------- 合成 图 2：纸板 + 折成的盒子 ----------
import re
def inner(p):
    s = open(p, encoding="utf-8").read()
    s = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
    s = re.sub(r'<rect width="\d+" height="\d+" fill="#fff"/>', "", s)
    return s

p1 = os.path.join(OUT, "fig-q11b-1.svg")
p2 = os.path.join(OUT, "fig-q11b-2.svg")
comp = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 8 470 205" width="470" height="205" role="img">'
        '<rect x="20" y="8" width="470" height="205" fill="#fff"/>'
        '<g transform="translate(6,26) scale(0.86)">' + inner(p1) + '</g>'
        '<g transform="translate(196,4) scale(0.93)">' + inner(p2) + '</g>'
        '</svg>')
open(os.path.join(OUT, "fig-q11b.svg"), "w", encoding="utf-8").write(comp)
print("wrote fig-q11b.svg")


