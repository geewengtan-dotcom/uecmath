# -*- coding: utf-8 -*-
"""生成 2024 崇正 II 的两张题图（SVG）：cuboid 与 y=(x^2-x-1)/(x-2) 草图"""
import os, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "papers", "2024-tshung-tsin-II")
os.makedirs(OUT, exist_ok=True)

SERIF = "KaTeX_Math, 'Times New Roman', serif"

# ---------------- (1) cuboid ----------------
A = (90, 400); B = (310, 400); C = (410, 310); D = (190, 310)
E = (90, 290); F = (310, 290); G = (410, 200); H = (190, 200)

def seg(p, q, extra=""):
    return f'<path d="M{p[0]} {p[1]} L{q[0]} {q[1]}"{extra} />'

parts = []
parts.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 470" width="520" height="470">')
# plane HAC shading
parts.append(f'<path d="M{A[0]} {A[1]} L{C[0]} {C[1]} L{H[0]} {H[1]} Z" fill="#eef3fa" stroke="none" />')
parts.append('<g fill="none" stroke="#111" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">')
for p, q in [(A, B), (B, C), (E, F), (F, G), (G, H), (H, E), (A, E), (B, F), (C, G)]:
    parts.append(seg(p, q))
parts.append('</g>')
parts.append('<g fill="none" stroke="#111" stroke-width="2.2" stroke-dasharray="10 7" stroke-linecap="round">')
for p, q in [(A, D), (D, C), (H, D)]:
    parts.append(seg(p, q))
parts.append('</g>')
# triangle HAC edges on top of the solid lines
parts.append('<g fill="none" stroke="#2b5d8c" stroke-width="2.4" stroke-linecap="round">')
for p, q in [(A, C), (C, H), (H, A)]:
    parts.append(seg(p, q))
parts.append('</g>')

def txt(x, y, s, size=26, italic=True, anchor="start", fill="#111"):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="{SERIF}"{st} font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}">{s}</text>')

parts.append(txt(76, 432, "A"))
parts.append(txt(316, 432, "B"))
parts.append(txt(422, 336, "C"))
parts.append(txt(172, 336, "D"))
parts.append(txt(66, 282, "E"))
parts.append(txt(298, 272, "F"))
parts.append(txt(422, 194, "G"))
parts.append(txt(172, 194, "H"))
parts.append(txt(196, 428, "2", italic=False, size=22, fill="#2b5d8c"))
parts.append(txt(374, 372, "3", italic=False, size=22, fill="#2b5d8c"))
parts.append(txt(58, 352, "1", italic=False, size=22, fill="#2b5d8c"))
parts.append("</svg>")

with open(os.path.join(OUT, "fig-p2q1-1.svg"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(parts) + "\n")

# ---------------- (2) curve sketch ----------------
W, H = 760, 560
x0, x1 = -5.5, 9.5
y0, y1 = -3.5, 11.5

def mx(x):
    return 40 + (x - x0) / (x1 - x0) * (W - 70)

def my(y):
    return 30 + (y1 - y) / (y1 - y0) * (H - 70)

def f(x):
    return (x * x - x - 1) / (x - 2)

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
s.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff" />')
# axes
s.append(f'<path d="M{mx(x0):.1f} {my(0):.1f} L{mx(x1):.1f} {my(0):.1f}" fill="none" stroke="#666" stroke-width="1.6" />')
s.append(f'<path d="M{mx(0):.1f} {my(y0):.1f} L{mx(0):.1f} {my(y1):.1f}" fill="none" stroke="#666" stroke-width="1.6" />')
# asymptotes
s.append(f'<path d="M{mx(2):.1f} {my(y0):.1f} L{mx(2):.1f} {my(y1):.1f}" fill="none" stroke="#c0392b" stroke-width="1.8" stroke-dasharray="9 7" />')
s.append(f'<path d="M{mx(x0):.1f} {my(x0+1):.1f} L{mx(x1):.1f} {my(x1+1):.1f}" fill="none" stroke="#c0392b" stroke-width="1.8" stroke-dasharray="9 7" />')

def branch(a, b, n=400):
    pts = []
    for i in range(n + 1):
        x = a + (b - a) * i / n
        y = f(x)
        if y < y0 - 2 or y > y1 + 2:
            if pts:
                s.append('<path d="M' + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts) + '" fill="none" stroke="#111" stroke-width="2.6" stroke-linejoin="round" />')
                pts = []
            continue
        pts.append((mx(x), my(y)))
    if pts:
        s.append('<path d="M' + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts) + '" fill="none" stroke="#111" stroke-width="2.6" stroke-linejoin="round" />')

branch(x0, 1.97)
branch(2.03, x1)

for (px, py, lab, dx, dy) in [(1, 1, "(1, 1)", -10, -14), (3, 5, "(3, 5)", -46, 30)]:
    s.append(f'<circle cx="{mx(px):.1f}" cy="{my(py):.1f}" r="4.2" fill="#111" />')
    s.append(f'<text x="{mx(px)+dx:.1f}" y="{my(py)+dy:.1f}" font-family="{SERIF}" font-size="21" fill="#111">{lab}</text>')

s.append(f'<text x="{mx(2)+8:.1f}" y="{my(y1)+26:.1f}" font-family="{SERIF}" font-size="21" fill="#c0392b">x = 2</text>')
s.append(f'<text x="{mx(7.2):.1f}" y="{my(8.2)+8:.1f}" font-family="{SERIF}" font-size="21" fill="#c0392b">y = x + 1</text>')
s.append(f'<text x="{mx(x1)-6:.1f}" y="{my(0)-10:.1f}" font-family="{SERIF}" font-style="italic" font-size="22">x</text>')
s.append(f'<text x="{mx(0)+10:.1f}" y="{my(y1)+18:.1f}" font-family="{SERIF}" font-style="italic" font-size="22">y</text>')
s.append(f'<text x="{mx(0)-16:.1f}" y="{my(0)+22:.1f}" font-family="{SERIF}" font-size="20">O</text>')
s.append("</svg>")

with open(os.path.join(OUT, "fig-p2q9-1.svg"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(s) + "\n")

print("ok")
