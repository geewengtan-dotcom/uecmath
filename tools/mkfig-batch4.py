# -*- coding: utf-8 -*-
"""第四批题图矢量化：2026-sinmin Q9/Q29/Q32、2026-tsunjin-I Q10、
2026-tsunjin-II Q5/Q23。SVG 文本一律 Unicode。"""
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


def rightangle(P, A, B, rr=17):
    n1 = math.hypot(A[0] - P[0], A[1] - P[1]); n2 = math.hypot(B[0] - P[0], B[1] - P[1])
    ax, ay = (A[0] - P[0]) / n1, (A[1] - P[1]) / n1
    bx, by = (B[0] - P[0]) / n2, (B[1] - P[1]) / n2
    p1 = (P[0] + rr * ax, P[1] + rr * ay)
    p2 = (P[0] + rr * (ax + bx), P[1] + rr * (ay + by))
    p3 = (P[0] + rr * bx, P[1] + rr * by)
    return poly([p1, p2, p3], INK, 1.5)


def seg(P, Q, sw=2.5, dash=None):
    return path("M%.1f %.1f L%.1f %.1f" % (P[0], P[1], Q[0], Q[1]), INK, sw, dash=dash)


def save(name, body, w, h):
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(head(w, h) + body + "</svg>")
    print("wrote", p)


# ---------- 1. 新民 Q9：TABCD（底面 4 cm 正方形，侧棱 4 cm） ----------
def fig_pyr_square():
    W, H = 720, 660
    A = (150.0, 455.0); C = (600.0, 455.0)
    B = (310.0, 570.0); D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    O = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    V = (O[0], 110.0)
    o = []
    for P in (A, B, C):
        o.append(seg(V, P, 2.5))
    o.append(seg(A, B)); o.append(seg(B, C))
    o.append(seg(V, D, 1.8, "9 7"))
    o.append(seg(A, D, 1.8, "9 7"))
    o.append(seg(D, C, 1.8, "9 7"))
    o.append(seg(V, O, 1.8, "7 6"))
    o.append(rightangle(O, V, C, 15))
    o.append(dot(O[0], O[1], 3.0))
    for P, lab, dx, dy, an in [(V, "T", 0, -16, "middle"), (A, "A", -18, 12, "end"),
                               (B, "B", 0, 30, "middle"), (C, "C", 22, 10, "start"),
                               (D, "D", 6, 32, "middle"), (O, "O", 20, 24, "start")]:
        o.append(txt(P[0] + dx, P[1] + dy, lab, 21, an))
    o.append(txt((A[0] + B[0]) / 2 - 6, B[1] + 34, "4 cm", 19))
    o.append(txt((B[0] + C[0]) / 2 + 36, (B[1] + C[1]) / 2 + 22, "4 cm", 19, "start"))
    o.append(txt((V[0] + C[0]) / 2 + 40, (V[1] + C[1]) / 2 - 2, "4 cm", 19, "start"))
    return o, W, H


# ---------- 2. 新民 Q29：VABCD（底 24×18，VD=17） ----------
def fig_pyr_rect():
    W, H = 940, 720
    B = (220.0, 540.0); C = (690.0, 540.0)
    d = (60.0, -235.0)
    A = (B[0] + d[0], B[1] + d[1]); D = (C[0] + d[0], C[1] + d[1])
    O = ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    V = (O[0], 120.0)
    o = []
    for P in (B, C, D):
        o.append(seg(V, P, 2.5))
    o.append(seg(B, C)); o.append(seg(C, D))
    o.append(seg(V, A, 2.5))
    o.append(seg(B, A, 2.5))
    o.append(seg(A, D, 1.8, "8 6"))
    o.append(seg(B, D, 1.7, "6 6"))
    o.append(seg(A, C, 1.7, "6 6"))
    o.append(seg(V, O, 2.2))
    o.append(rightangle(O, V, C, 15))
    o.append(dot(O[0], O[1], 3.0))
    for P, lab, dx, dy, an in [(V, "V", 0, -16, "middle"), (A, "A", -20, 4, "end"),
                               (B, "B", -20, 14, "end"), (C, "C", 4, 30, "middle"),
                               (D, "D", 22, 10, "start"), (O, "O", -26, 30, "end")]:
        o.append(txt(P[0] + dx, P[1] + dy, lab, 21, an))
    o.append(txt((B[0] + C[0]) / 2, B[1] + 36, "24 cm", 19))
    o.append(txt((C[0] + D[0]) / 2 + 40, (C[1] + D[1]) / 2 + 16, "18 cm", 19, "start"))
    o.append(txt((V[0] + D[0]) / 2 + 26, (V[1] + D[1]) / 2 - 8, "17 cm", 19, "start"))
    return o, W, H


# ---------- 3. 新民 Q32：图 2 与图 3 上下两幅 ----------
def fig_two_areas():
    W, H = 790, 930
    o = []

    def panel(ox, oy, sx, sy, xr, fx, fy, a, b, labels, title, tdir):
        def X(x): return ox + x * sx
        def Y(y): return oy - y * sy
        pts = []
        x = a
        while x <= b + 1e-9:
            pts.append((X(x), Y(fx(x)))); x += 0.01
        x = b
        while x >= a - 1e-9:
            pts.append((X(x), Y(fy(x)))); x -= 0.01
        o.append(poly(pts, "none", 0, SHADE))
        o.append(arrow(ox - 110, oy, ox + 360, oy))
        o.append(arrow(ox, oy + 46, ox, oy - 300))
        o.append(txt(ox + 374, oy - 10, "x", 20))
        o.append(txt(ox + 16, oy - 306, "y", 20))
        o.append(txt(ox - 12, oy + 26, "O", 18, "middle", INK))
        c = []
        x = xr[0]
        while x <= xr[1]:
            c.append((X(x), Y(fx(x)))); x += 0.01
        o.append(poly(c, INK, 2.5))
        L = []
        x = xr[0]
        while x <= xr[1]:
            L.append((X(x), Y(fy(x)))); x += 0.01
        o.append(poly(L, INK, 2.2))
        for (lx, ly, s, an) in labels:
            o.append(txt(X(lx), Y(ly), s, 19, an))
        o.append(txt(ox + tdir, oy + 66, title, 19))

    # 图2：y = -x^2+4x+3 与 y = x+3，交点 x = 0, 3
    panel(200, 400, 60, 30, (-1.0, 5.3),
          lambda x: -x * x + 4 * x + 3, lambda x: x + 3, 0.0, 3.0,
          [(0.9, 7.9, "y = −x² + 4x + 3", "start"), (4.15, 4.1, "y = x + 3", "start")],
          "图 2", 110)
    # 图3：y = 4-x^2 与 y = 4-2x，交点 x = 0, 2
    panel(390, 840, 70, 40, (-2.2, 3.0),
          lambda x: 4 - x * x, lambda x: 4 - 2 * x, 0.0, 2.0,
          [(1.3, 4.5, "y = 4 − x²", "start"), (-2.15, 5.05, "2x + y = 4", "start")],
          "图 3", 40)
    return o, W, H


# ---------- 4. 日新 I Q10：屋脊 ----------
def fig_roof():
    W, H = 900, 760
    B = (190.0, 590.0); C = (400.0, 630.0); E = (430.0, 490.0); F = (640.0, 530.0)
    A = (140.0, 340.0); D = (E[0], E[1] - 260.0)
    o = []
    o.append(seg(B, C)); o.append(seg(C, F))
    o.append(seg(B, E, 1.8, "8 6")); o.append(seg(E, F, 1.8, "8 6"))
    o.append(seg(B, F, 1.6, "6 6")); o.append(seg(C, E, 1.6, "6 6"))
    o.append(seg(D, E)); o.append(seg(D, F))
    o.append(seg(A, D, 2.8))
    o.append(seg(A, B)); o.append(seg(A, C))
    o.append(rightangle(E, D, F, 16))
    for P, lab, dx, dy, an in [(A, "A", -20, 6, "end"), (B, "B", -20, 14, "end"),
                               (C, "C", -8, 30, "middle"), (D, "D", 0, -16, "middle"),
                               (E, "E", -18, 6, "end"), (F, "F", 20, 10, "start")]:
        o.append(txt(P[0] + dx, P[1] + dy, lab, 21, an))
    o.append(txt((A[0] + D[0]) / 2, A[1] - 22, "15 cm", 19))
    o.append(txt((D[0] + F[0]) / 2 + 30, (D[1] + F[1]) / 2 - 2, "8 cm", 19, "start"))
    o.append(txt(D[0] - 26, (D[1] + E[1]) / 2 + 4, "6 cm", 19, "end"))
    o.append(txt((E[0] + F[0]) / 2 + 10, (E[1] + F[1]) / 2 - 16, "10 cm", 19))
    o.append(txt((C[0] + F[0]) / 2 + 6, (C[1] + F[1]) / 2 + 36, "25 cm", 19))
    return o, W, H


# ---------- 5. 日新 II Q5：直三棱柱 ----------
def fig_prism():
    W, H = 820, 700
    C = (430.0, 320.0); A = (170.0, 470.0); B = (315.0, 120.0)
    d = (250.0, 110.0)
    D = (A[0] + d[0], A[1] + d[1])
    E = (B[0] + d[0], B[1] + d[1])
    F = (C[0] + d[0], C[1] + d[1])
    o = []
    o.append(poly([A, B, E, F, D], INK, 2.6))
    o.append(seg(A, D, 2.6))
    for p, q in [(B, C), (C, A), (C, F)]:
        o.append(seg(p, q, 1.7, "8 6"))
    o.append(seg(A, E, 1.7, "6 6"))
    o.append(seg(B, F, 1.7, "6 6"))
    o.append(rightangle(C, A, B, 20))
    for P, lab, dx, dy, an in [(A, "A", -18, 18, "end"), (B, "B", -14, -8, "end"),
                               (C, "C", 14, 34, "start"), (D, "D", 2, 30, "middle"),
                               (E, "E", 16, -10, "start"), (F, "F", 20, 12, "start")]:
        o.append(txt(P[0] + dx, P[1] + dy, lab, 21, an))
    return o, W, H


# ---------- 6. 日新 II Q23：区域 R ----------
def fig_region():
    W, H = 720, 520
    OX, OY = 170.0, 400.0
    SY = 900.0
    SX = 300.0
    def X(x): return OX + x * SX
    def Y(y): return OY - y * SY
    f = lambda x: 1.0 / (x * x + 5 * x + 6)
    o = []
    pts = [(X(0), Y(0))]
    x = 0.0
    while x <= 1.0001:
        pts.append((X(x), Y(f(x)))); x += 0.01
    pts.append((X(1), Y(0)))
    o.append(poly(pts, "none", 0, SHADE))
    o.append(seg((X(0), Y(0)), (X(0), Y(f(0))), 2.2))
    o.append(seg((X(1), Y(0)), (X(1), Y(f(1))), 2.2))
    o.append(arrow(70, OY, W - 40, OY))
    o.append(arrow(OX, H - 30, OX, 60))
    o.append(txt(W - 26, OY - 12, "x", 20))
    o.append(txt(OX + 16, 72, "y", 20))
    o.append(txt(OX - 14, OY + 26, "O", 18, "middle", INK))
    o.append(txt(X(1), OY + 28, "1", 18, "middle", AXIS, italic=False))
    o.append(txt(X(0.5), Y(0.042), "R", 22))
    c = []
    x = -0.25
    while x <= 1.35:
        c.append((X(x), Y(f(x)))); x += 0.01
    o.append(poly(c, INK, 2.5))
    o.append(txt(X(0.42), Y(0.235), "y = 1 / (x² + 5x + 6)", 19, "start"))
    return o, W, H


def main(root):
    global OUT
    jobs = [
        ("2026-sinmin", "fig-p2q9-1.svg", fig_pyr_square),
        ("2026-sinmin", "fig-q9-1.svg", fig_pyr_rect),
        ("2026-sinmin", "fig-p2q12-1.svg", fig_two_areas),
        ("2026-tsunjin-I", "fig-q10-1.svg", fig_roof),
        ("2026-tsunjin-II", "fig-q5-1.svg", fig_prism),
        ("2026-tsunjin-II", "fig-p2q8-1.svg", fig_region),
    ]
    for slug, name, fn in jobs:
        OUT = os.path.join(root, "assets", "papers", slug)
        body, w, h = fn()
        save(name, "".join(body), w, h)


if __name__ == "__main__":
    main(r"C:\Users\Owner\.opencode-deepseek\uec-math")