# -*- coding: utf-8 -*-
"""2024 培华 II 题图：甲1(c) 三维示意图（等腰三角形 ABC + 竖立的棍子 PQ）"""
import os

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
OUT = os.path.join(ROOT, "assets", "papers", "2024-peihua-II")
os.makedirs(OUT, exist_ok=True)

W, H = 480, 320
b = []
b.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
b.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')


def txt(x, y, s, size=15, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="KaTeX_Math, \'Times New Roman\', serif" '
            f'font-size="{size}" text-anchor="{anchor}" fill="#111" stroke="#fff" '
            f'stroke-width="4" paint-order="stroke"{st}>{s}</text>')


A = (120, 118)
B = (50, 250)
C = (420, 250)
R = (235, 250)
Q = ((A[0] + R[0]) / 2, (A[1] + R[1]) / 2)
P = (Q[0], 70)

# 平面三角形
b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#eef3f8" stroke="#111" stroke-width="2"/>')
# 平面内的 AR（中线／高）
b.append(f'<line x1="{A[0]}" y1="{A[1]}" x2="{R[0]}" y2="{R[1]}" stroke="#555" stroke-width="1.6"/>')
# 竖直棍子 PQ
b.append(f'<line x1="{P[0]}" y1="{P[1]}" x2="{Q[0]}" y2="{Q[1]}" stroke="#111" stroke-width="2.4"/>')
# 面 PBC 的两条虚线
b.append(f'<line x1="{P[0]}" y1="{P[1]}" x2="{B[0]}" y2="{B[1]}" stroke="#8a97a6" stroke-width="1.4" stroke-dasharray="6 5"/>')
b.append(f'<line x1="{P[0]}" y1="{P[1]}" x2="{C[0]}" y2="{C[1]}" stroke="#8a97a6" stroke-width="1.4" stroke-dasharray="6 5"/>')
# Q 处的直角记号（AR 与 PQ）
b.append(f'<path d="M {Q[0]-12} {Q[1]-2} L {Q[0]-12} {Q[1]-15} L {Q[0]} {Q[1]-15}" fill="none" stroke="#666" stroke-width="1.2"/>')

# 点
for pt in [A, B, C, R, Q, P]:
    b.append(f'<circle cx="{pt[0]}" cy="{pt[1]}" r="3.2" fill="#111"/>')

b.append(txt(A[0] - 16, A[1] - 6, "A", 16, italic=True))
b.append(txt(B[0] - 12, B[1] + 22, "B", 16, italic=True))
b.append(txt(C[0] + 14, C[1] + 22, "C", 16, italic=True))
b.append(txt(R[0] + 4, R[1] + 24, "R", 16, italic=True))
b.append(txt(Q[0] - 22, Q[1] + 8, "Q", 16, italic=True))
b.append(txt(P[0] - 16, P[1] - 8, "P", 16, italic=True))
b.append(txt(P[0] + 17, (P[1] + Q[1]) / 2 - 6, "6√3", 13))
b.append('</svg>')

with open(os.path.join(OUT, "fig-t1-1.svg"), "w", encoding="utf-8") as f:
    f.write("\n".join(b))
print("wrote fig-t1-1.svg")