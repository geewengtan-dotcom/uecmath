# -*- coding: utf-8 -*-
"""2024 笨珍培群 II 题图：图1 长方体、图2 指数曲线阴影"""
import os, math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-pei-chun-II")
FONT = "KaTeX_Math, 'Times New Roman', serif"


def txt(x, y, s, size=16, anchor="middle", italic=True):
    st = 'font-style:italic;' if italic else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
            f'text-anchor="{anchor}" style="{st}" stroke="#fff" stroke-width="4" '
            f'paint-order="stroke" fill="#111">{s}</text>')


def line(p, q, w=1.6, dash=None, color="#111"):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
            f'stroke="{color}" stroke-width="{w}"{d} stroke-linecap="round"/>')


def svg(w, h, body, title="", box=None):
    vx, vy, vw, vh = box if box else (0, 0, w, h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx} {vy} {vw} {vh}" '
            f'width="{vw}" height="{vh}" role="img" aria-label="{title}">'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff"/>' + body + '</svg>')


# ---------------- 图1：长方体 ABCD-EFGH ----------------
A = (100, 400)
B = (340, 400)
F = (340, 280)
E = (100, 280)
D = (192, 336)
C = (432, 336)
G = (432, 216)
H = (192, 216)

b = []
for p, q in [(A, D), (D, C), (D, H)]:          # 被遮住的三条棱
    b.append(line(p, q, w=1.2, dash="7 5", color="#8a8a8a"))
for p, q in [(A, B), (B, C), (A, E), (B, F), (C, G), (E, F), (F, G), (G, H), (H, E)]:
    b.append(line(p, q))

b.append(txt(A[0] - 16, A[1] + 8, "A", 17, "end"))
b.append(txt(B[0] + 4, B[1] + 22, "B", 17, "start"))
b.append(txt(C[0] + 14, C[1] + 10, "C", 17, "start"))
b.append(txt(D[0] - 14, D[1] + 20, "D", 17, "end"))
b.append(txt(E[0] - 16, E[1] - 4, "E", 17, "end"))
b.append(txt(F[0] + 10, F[1] + 14, "F", 17, "start"))
b.append(txt(G[0] + 8, G[1] - 6, "G", 17, "start"))
b.append(txt(H[0] - 6, H[1] - 10, "H", 17, "end"))

open(os.path.join(OUT, "fig-t1-1.svg"), "w", encoding="utf-8").write(
    svg(520, 460, "".join(b), "长方体 ABCD-EFGH", box=(58, 186, 402, 252)))
print("fig-t1-1.svg")

# ---------------- 图2：y = 2e^{-x} ----------------
W, H = 520, 420
ox, oy = 235, 355        # 原点
ux, uy = 58, 15          # 每单位像素
YTOP = 17.0

def px(x):
    return ox + x * ux

def py(y):
    return oy - y * uy

b = []
b.append(f'<line x1="{px(-2.9):.1f}" y1="{oy}" x2="{px(2.0):.1f}" y2="{oy}" stroke="#111" stroke-width="1.4"/>')
b.append(f'<line x1="{ox}" y1="{oy + 30}" x2="{ox}" y2="{py(YTOP):.1f}" stroke="#111" stroke-width="1.4"/>')
b.append(f'<path d="M{px(2.0):.1f},{oy} l-14,4 l0,-8 z" fill="#111"/>')
b.append(f'<path d="M{ox},{py(YTOP):.1f} l4,14 l-8,0 z" fill="#111"/>')

# 阴影：x∈[-2,0]，曲线与 x 轴之间
xs = [i / 100.0 for i in range(-200, 1)]
poly = [f"{px(-2):.1f},{oy}"] + [f"{px(x):.1f},{py(2 * math.exp(-x)):.1f}" for x in xs]
b.append(f'<polygon points="{" ".join(poly)}" fill="#c9dcf0" fill-opacity="0.8" stroke="none"/>')

# 曲线 x∈[-2.85, 1.95]
pts = []
for i in range(0, 241):
    x = -2.85 + (1.95 + 2.85) * i / 240
    pts.append(f"{px(x):.1f},{py(2 * math.exp(-x)):.1f}")
b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#111" stroke-width="1.9"/>')

# x = -2 的虚线
b.append(f'<line x1="{px(-2):.1f}" y1="{oy}" x2="{px(-2):.1f}" y2="{py(2 * math.exp(2)):.1f}" stroke="#111" stroke-width="1.2" stroke-dasharray="5 4"/>')

b.append(txt(px(-2) - 14, oy + 24, "-2", 16, "end", False))
b.append(txt(ox - 12, oy + 22, "O", 15, "end", False))
b.append(txt(px(2.0) + 8, oy + 20, "x", 17, "start"))
b.append(txt(ox + 10, py(YTOP) - 2, "y", 17, "start"))
b.append(txt(px(0.62), py(2 * math.exp(-0.62)) - 18, "y = 2e", 15, "middle", False))
b.append(f'<text x="{px(0.62) + 34:.1f}" y="{py(2 * math.exp(-0.62)) - 23:.1f}" font-family="{FONT}" '
         f'font-size="11" text-anchor="start" stroke="#fff" stroke-width="4" paint-order="stroke" fill="#111">-x</text>')

open(os.path.join(OUT, "fig-d12-1.svg"), "w", encoding="utf-8").write(
    svg(W, H, "".join(b), "y=2e^(-x) 与 x 轴、y 轴及 x=-2 围成的阴影", box=(68, 90, 360, 300)))
print("fig-d12-1.svg")
