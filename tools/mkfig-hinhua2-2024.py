# -*- coding: utf-8 -*-
"""2024 巴生兴华 高级数学 II 毕业考：甲1(b) 旗杆图、甲2(b) 方位角图、Q19 极坐标玫瑰线"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-hinhua-II")
os.makedirs(OUT, exist_ok=True)

FONT = 'font-family="KaTeX_Math, \'Times New Roman\', serif"'


def txt(x, y, s, size=16, anchor="middle", italic=True, weight="normal"):
    style = "font-style:italic;" if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" '
            f'text-anchor="{anchor}" font-weight="{weight}" style="{style}" '
            f'stroke="#fff" stroke-width="4" paint-order="stroke" fill="#111">{s}</text>')


def line(x1, y1, x2, y2, w=1.6, color="#111", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{w}"{d} stroke-linecap="round"/>')


def dot(x, y, r=3.2, color="#111"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def svg(w, h, body, title="", box=None):
    if box:
        vx, vy, vw, vh = box
    else:
        vx, vy, vw, vh = 0, 0, w, h
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx} {vy} {vw} {vh}" width="{vw}" height="{vh}" '
            f'role="img" aria-label="{title}">'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff"/>' + body + '</svg>')


def right_angle(p, u, v, size=13):
    """在 p 点画直角记号，u、v 为单位向量"""
    ax, ay = p[0] + u[0] * size, p[1] + u[1] * size
    bx, by = p[0] + u[0] * size + v[0] * size, p[1] + u[1] * size + v[1] * size
    cx, cy = p[0] + v[0] * size, p[1] + v[1] * size
    return (f'<path d="M{ax:.1f},{ay:.1f} L{bx:.1f},{by:.1f} L{cx:.1f},{cy:.1f}" '
            f'fill="none" stroke="#111" stroke-width="1.2"/>')


def unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (dx / n, dy / n)


# ---------------------------------------------------------------- 甲1(b) 旗杆
# 1 m = 25 px；A 为直角顶点（AB=8, AC=6, BC=10）
A = (300, 420)
B = (112, 488)
C = (351, 561)
V = (300, 295)
M = (265, 535)

b = []
# 地面三角形
b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#eef4fb" fill-opacity="0.75" stroke="none"/>')
b.append(line(*A, *B))
b.append(line(*A, *C))
b.append(line(*B, *C))
# 旗杆
b.append(line(*A, *V, w=2.2))
# 视线（虚线）
b.append(line(*V, *B, w=1.2, color="#555", dash="6 5"))
b.append(line(*V, *C, w=1.2, color="#555", dash="6 5"))
b.append(line(*V, *M, w=1.2, color="#555", dash="6 5"))
# AM 辅助线
b.append(line(*A, *M, w=1.0, color="#888", dash="3 4"))
# 直角记号
b.append(right_angle(A, unit(A, B), unit(A, C), 16))
b.append(right_angle(M, unit(M, A), unit(M, C), 12))
# 点
for p in (A, B, C, V, M):
    b.append(dot(*p))
# 标注
b.append(txt(302, 288, "V", 17))
b.append(txt(309, 411, "A", 17, anchor="start"))
b.append(txt(100, 500, "B", 17, anchor="end"))
b.append(txt(364, 570, "C", 17, anchor="start"))
b.append(txt(262, 556, "M", 17, anchor="end"))
b.append(txt(313, 356, "5 m", 15, anchor="start", italic=False))
b.append(txt(196, 444, "8 m", 15, anchor="end", italic=False))
b.append(txt(340, 486, "6 m", 15, anchor="start", italic=False))
b.append(txt(214, 512, "10 m", 15, anchor="middle", italic=False))

open(os.path.join(OUT, "fig-t1-1.svg"), "w", encoding="utf-8").write(
    svg(660, 620, "".join(b), "旗杆 AV 与地面三角形 ABC", box=(86, 274, 296, 314)))

# ---------------------------------------------------------------- 甲2(b) 方位角
S = 5.0  # 1 km = 5 px
a0 = (120, 430)
b0 = (a0[0] + 50 * S * math.sin(math.radians(35)), a0[1] - 50 * S * math.cos(math.radians(35)))
c0 = (b0[0] + 60 * S * math.sin(math.radians(145)), b0[1] - 60 * S * math.cos(math.radians(145)))

b = []
# 三角形
b.append(f'<polygon points="{a0[0]},{a0[1]} {b0[0]:.1f},{b0[1]:.1f} {c0[0]:.1f},{c0[1]:.1f}" fill="#eef4fb" fill-opacity="0.75" stroke="none"/>')
b.append(line(*a0, *b0, w=2.0))
b.append(line(*b0, *c0, w=2.0))
b.append(line(*c0, *a0, w=1.4, color="#666", dash="6 5"))
# 指北线
b.append(line(a0[0], a0[1], a0[0], a0[1] - 120, w=1.2, color="#333", dash="5 5"))
b.append(f'<path d="M{a0[0]},{a0[1]-126} l5,14 l-5,-5 l-5,5 z" fill="#333"/>')
b.append(txt(a0[0] - 10, a0[1] - 120, "N", 15, anchor="end", italic=False))
b.append(line(b0[0], b0[1], b0[0], b0[1] - 78, w=1.1, color="#333", dash="4 4"))
b.append(txt(b0[0] - 8, b0[1] - 84, "N", 14, anchor="end", italic=False))

# 35° 弧（A 处，从正北到 AB）
r = 62
ang_start = -90  # 正北在屏幕坐标的角
ang_end = -90 + 35
b.append(f'<path d="M{a0[0]+r*math.cos(math.radians(ang_start)):.1f},{a0[1]+r*math.sin(math.radians(ang_start)):.1f} '
         f'A{r},{r} 0 0 1 {a0[0]+r*math.cos(math.radians(ang_end)):.1f},{a0[1]+r*math.sin(math.radians(ang_end)):.1f}" '
         f'fill="none" stroke="#111" stroke-width="1.1"/>')
b.append(txt(a0[0] + 34, a0[1] - 44, "35°", 14, anchor="start", italic=False))

# 145° 弧（B 处，从正北顺时针到 BC）
r2 = 74
dirN = -90
dirBC = math.degrees(math.atan2(c0[1] - b0[1], c0[0] - b0[0]))
b.append(f'<path d="M{b0[0]+r2*math.cos(math.radians(dirN)):.1f},{b0[1]+r2*math.sin(math.radians(dirN)):.1f} '
         f'A{r2},{r2} 0 0 1 {b0[0]+r2*math.cos(math.radians(dirBC)):.1f},{b0[1]+r2*math.sin(math.radians(dirBC)):.1f}" '
         f'fill="none" stroke="#111" stroke-width="1.1"/>')
b.append(txt(b0[0] + 88, b0[1] - 34, "145°", 14, anchor="start", italic=False))

for p in (a0, b0, c0):
    b.append(dot(*p))
b.append(txt(a0[0] - 14, a0[1] + 22, "A", 17, anchor="end"))
b.append(txt(b0[0] - 12, b0[1] - 6, "B", 17, anchor="end"))
b.append(txt(c0[0] + 14, c0[1] + 6, "C", 17, anchor="start"))
b.append(txt((a0[0] + b0[0]) / 2 - 26, (a0[1] + b0[1]) / 2 + 6, "50 km", 14, anchor="end", italic=False))
b.append(txt((b0[0] + c0[0]) / 2 + 10, (b0[1] + c0[1]) / 2 - 4, "60 km", 14, anchor="start", italic=False))

open(os.path.join(OUT, "fig-t2-1.svg"), "w", encoding="utf-8").write(
    svg(560, 500, "".join(b), "船的航行方位示意图", box=(90, 126, 384, 370)))

# ---------------------------------------------------------------- Q19 玫瑰线
W, H = 330, 300
cx, cy, k = 165, 150, 44


def to_screen(r, th):
    return (cx + k * r * math.cos(th), cy - k * r * math.sin(th))


parts = []
seg = []
N = 3000
for i in range(N + 1):
    th = 2 * math.pi * i / N
    val = 2 - 4 * math.cos(4 * th)
    if val < 1e-9:
        if len(seg) > 1:
            parts.append(seg)
        seg = []
        continue
    seg.append(to_screen(math.sqrt(val), th))
if len(seg) > 1:
    parts.append(seg)

b = []
# 坐标轴
b.append(line(6, cy, W - 6, cy, w=0.9, color="#999"))
b.append(line(cx, 6, cx, H - 6, w=0.9, color="#999"))
for t in (1, 2):
    b.append(txt(cx + k * t, cy + 15, str(t), 11, italic=False))
    b.append(txt(cx - 10, cy - k * t + 4, str(t), 11, italic=False))
# 曲线
d = ""
for seg in parts:
    pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in seg)
    d += f'<polyline points="{pts}" fill="none" stroke="#1f6fb2" stroke-width="1.7"/>'
b.append(d)
b.append(txt(cx - 6, cy + 16, "O", 12, italic=False))

open(os.path.join(OUT, "fig-q19-1.svg"), "w", encoding="utf-8").write(
    svg(W, H, "".join(b), "r=根号(2-4cos4theta) 的图像"))

print("figs written to", OUT)
