# -*- coding: utf-8 -*-
"""2025 中华 预考：6 张题图（SVG 文本只用 Unicode）"""
import math, os

FONT = "KaTeX_Math, 'Times New Roman', serif"
INK = "#111"
AXIS = "#555"
SHADE = "#c9d6e3"
OUT = None


def head(w, h):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
            '<rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h))


def path(d, stroke=INK, sw=2.4, fill="none", dash=None, cap="round"):
    s = '<path d="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="%s"' % (
        d, fill, stroke, sw, cap)
    if dash:
        s += ' stroke-dasharray="%s"' % dash
    return s + "/>"


def poly(pts, stroke=INK, sw=2.4, fill="none", dash=None):
    d = "M" + " L".join("%.1f %.1f" % (x, y) for x, y in pts) + (" Z" if fill != "none" else "")
    return path(d, stroke, sw, fill, dash)


def txt(x, y, s, size=20, anchor="middle", color=INK, italic=True):
    st = 'font-style="italic"' if italic else ''
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" fill="%s" text-anchor="%s" %s '
            'stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round">%s</text>'
            % (x, y, FONT, size, color, anchor, st, s))


def dot(x, y, r=3.4):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, y, r, INK)


def arrow(x1, y1, x2, y2, color=AXIS, sw=1.8):
    s = path("M%.1f %.1f L%.1f %.1f" % (x1, y1, x2, y2), color, sw)
    ang = math.atan2(y2 - y1, x2 - x1)
    L, W = 11, 4.6
    p1 = (x2 - L * math.cos(ang) + W * math.sin(ang), y2 - L * math.sin(ang) - W * math.cos(ang))
    p2 = (x2 - L * math.cos(ang) - W * math.sin(ang), y2 - L * math.sin(ang) + W * math.cos(ang))
    s += '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], color)
    return s


def rightangle(P, A, B, rr=18):
    n1 = math.hypot(A[0] - P[0], A[1] - P[1]); n2 = math.hypot(B[0] - P[0], B[1] - P[1])
    ax, ay = (A[0] - P[0]) / n1, (A[1] - P[1]) / n1
    bx, by = (B[0] - P[0]) / n2, (B[1] - P[1]) / n2
    return poly([(P[0] + rr * ax, P[1] + rr * ay),
                 (P[0] + rr * (ax + bx), P[1] + rr * (ay + by)),
                 (P[0] + rr * bx, P[1] + rr * by)], INK, 1.6)


def save(name, body, w, h):
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(head(w, h) + body + "</svg>")
    print("wrote", p)


# ---------- 图 1：标准正态分布（阴影 0 ≤ Z ≤ k） ----------
def fig_normal():
    W, H = 720, 460
    OX, OY = 340.0, 360.0
    SX, SY = 88.0, 175.0

    def X(z): return OX + z * SX

    def Y(f): return OY - f * SY

    bell = lambda z: math.exp(-z * z / 2)
    o = []
    k = 1.2
    pts = [(X(0), OY)]
    z = 0.0
    while z <= k + 1e-9:
        pts.append((X(z), Y(bell(z)))); z += 0.01
    pts.append((X(k), OY))
    o.append(poly(pts, "none", 0, SHADE))
    o.append(arrow(80, OY, W - 40, OY))
    o.append(arrow(OX, OY + 30, OX, 95))
    o.append(txt(W - 24, OY + 28, "z", 20))
    o.append(txt(OX + 16, 112, "f(z)", 19, "start"))
    c = []
    z = -2.9
    while z <= 2.9:
        c.append((X(z), Y(bell(z)))); z += 0.01
    o.append(poly(c, INK, 2.6))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (X(k), OY, X(k), Y(bell(k)) - 26), INK, 1.8, dash="7 5"))
    o.append(txt(OX - 20, OY + 28, "0", 19, "middle", INK, italic=False))
    o.append(txt(X(k), OY + 28, "k", 20))
    return o, W, H


# ---------- 图 2：四等分圆盘 + 箭头 ----------
def fig_disc():
    W, H = 560, 480
    CX, CY, R = 268.0, 240.0, 150.0
    o = ['<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="2.6"/>' % (CX, CY, R, INK)]
    for a in [72.0, -18.0, -108.0, 162.0]:
        x = CX + R * math.cos(math.radians(a))
        y = CY - R * math.sin(math.radians(a))
        o.append(path("M%.1f %.1f L%.1f %.1f" % (CX, CY, x, y), INK, 2.2))
    for s, a in [("1", 27.0), ("2", -63.0), ("3", -153.0), ("4", 117.0)]:
        x = CX + R * 0.60 * math.cos(math.radians(a))
        y = CY - R * 0.60 * math.sin(math.radians(a))
        o.append(txt(x, y + 8, s, 24, "middle", INK, italic=False))
    o.append(arrow(W - 34, CY, CX + R + 26, CY, INK, 3.0))
    return o, W, H


# ---------- 图 3：y=(1/2)^x 与 y=f(x)，0 ≤ x ≤ 2 之间阴影 ----------
def fig_exp():
    W, H = 720, 540
    OX, OY = 230.0, 400.0
    SX, SY = 100.0, 72.0

    def X(x): return OX + x * SX

    def Y(y): return OY - y * SY

    g = lambda x: 0.5 ** x
    f = lambda x: 1.0 + 1.6 * x
    o = []
    pts = [(X(0), Y(f(0)))]
    x = 0.0
    while x <= 2.0001:
        pts.append((X(x), Y(f(x)))); x += 0.02
    x = 2.0
    while x >= -1e-9:
        pts.append((X(x), Y(g(x)))); x -= 0.02
    o.append(poly(pts, "none", 0, SHADE))
    o.append(arrow(70, OY, W - 40, OY))
    o.append(arrow(OX, OY + 40, OX, 70))
    o.append(txt(W - 24, OY + 26, "x", 20))
    o.append(txt(OX + 16, 84, "y", 20))
    o.append(txt(OX - 18, OY + 28, "0", 19, "middle", INK, italic=False))
    c = []
    x = -1.4
    while x <= 2.5:
        c.append((X(x), Y(g(x)))); x += 0.02
    o.append(poly(c, INK, 2.6))
    L = []
    x = 0.0
    while x <= 2.02:
        L.append((X(x), Y(f(x)))); x += 0.02
    o.append(poly(L, INK, 2.6))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (X(2), OY, X(2), Y(f(2)) - 26), INK, 2.0))
    o.append(txt(X(2) + 12, OY + 28, "x = 2", 19, "start"))
    o.append(txt(X(2) + 14, Y(f(2)) - 10, "y = f(x)", 19, "start"))
    o.append(txt(X(-1.4) + 8, Y(g(-1.4)) - 18, "y = (1/2)ˣ", 19, "start"))
    return o, W, H


# ---------- 试卷二 图 1：A(0,-10)、B(-6,a)、C(8,2a) ----------
def fig_triangle():
    W, H = 760, 520
    OX, OY = 380.0, 140.0
    SX, SY = 40.0, 27.0

    def X(x): return OX + x * SX

    def Y(y): return OY - y * SY

    A = (X(0), Y(-10)); B = (X(-6), Y(-2)); C = (X(8), Y(-4))
    o = []
    o.append(arrow(100, OY, W - 40, OY))
    o.append(arrow(OX, H - 40, OX, 80))
    o.append(txt(W - 26, OY - 10, "x", 20))
    o.append(txt(OX + 16, 92, "y", 20))
    o.append(txt(OX - 16, OY - 12, "O", 18, "middle", INK, italic=False))
    o.append(poly([A, B, C], INK, 2.6))
    o.append(rightangle(A, B, C, 20))
    o.append(dot(*A)); o.append(dot(*B)); o.append(dot(*C))
    o.append(txt(A[0] - 16, A[1] + 34, "A(0, −10)", 19, "end"))
    o.append(txt(B[0] + 10, B[1] - 16, "B(−6, a)", 19, "start"))
    o.append(txt(C[0] - 10, C[1] + 32, "C(8, 2a)", 19, "end"))
    return o, W, H


# ---------- 试卷二 图 2：八张卡片 ----------
def fig_cards():
    W, H = 720, 196
    cards = ["S", "A", "B", "C", "3", "4", "5", "7"]
    bw, bh, gap = 62, 78, 20
    total = len(cards) * bw + (len(cards) - 1) * gap
    x0 = (W - total) / 2
    y0 = 58.0
    o = []
    for i, c in enumerate(cards):
        x = x0 + i * (bw + gap)
        o.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="none" stroke="%s" stroke-width="2.6"/>'
                 % (x, y0, bw, bh, INK))
        o.append(txt(x + bw / 2, y0 + bh / 2 + 11, c, 30, "middle", INK, italic=False))
    return o, W, H


# ---------- 试卷二 图 3：y = 1/(2−x)，0 ≤ x ≤ 1 阴影 ----------
def fig_recip():
    W, H = 700, 520
    OX, OY = 250.0, 420.0
    SX, SY = 110.0, 105.0

    def X(x): return OX + x * SX

    def Y(y): return OY - y * SY

    f = lambda x: 1.0 / (2 - x)
    o = []
    pts = [(X(0), OY)]
    x = 0.0
    while x <= 1.0001:
        pts.append((X(x), Y(f(x)))); x += 0.01
    pts.append((X(1), OY))
    o.append(poly(pts, "none", 0, SHADE))
    o.append(arrow(70, OY, W - 40, OY))
    o.append(arrow(OX, OY + 44, OX, 70))
    o.append(txt(W - 24, OY + 26, "x", 20))
    o.append(txt(OX + 16, 84, "y", 20))
    o.append(txt(OX - 18, OY + 28, "0", 19, "middle", INK, italic=False))
    c = []
    x = -1.5
    while x <= 1.55:
        c.append((X(x), Y(f(x)))); x += 0.004
    o.append(poly(c, INK, 2.6))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (X(1), OY, X(1), Y(f(1)) - 18), INK, 2.0))
    o.append(txt(X(1) + 12, OY + 28, "x = 1", 19, "start"))
    o.append(txt(X(1.58), Y(2.35), "y = 1/(2 − x)", 19, "start"))
    return o, W, H


def main(root):
    global OUT
    OUT = os.path.join(root, "assets", "papers", "2025-chung-hwa-pre")
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("fig-p1q10-1.svg", fig_normal), ("fig-p1q11-1.svg", fig_disc),
                     ("fig-p1q20-1.svg", fig_exp), ("fig-p2q8-1.svg", fig_triangle),
                     ("fig-p2q10b-1.svg", fig_cards), ("fig-p2q12c-1.svg", fig_recip)]:
        body, w, h = fn()
        save(name, "".join(body), w, h)


if __name__ == "__main__":
    main(r"C:\Users\Owner\.opencode-deepseek\uec-math")