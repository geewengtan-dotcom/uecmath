# -*- coding: utf-8 -*-
"""第三批题图矢量化：2026-peihua Q3/Q9/Q12、2026-pinhua-II Q10、
2026-jitsin-I Q12、2026-payfong Q2/Q12。SVG 文本一律 Unicode。"""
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


def rightangle(P, A, B, rr=20):
    """在顶点 P 处，两条射线指向 A、B，画直角记号。"""
    ax = (A[0] - P[0]) / math.hypot(A[0] - P[0], A[1] - P[1])
    ay = (A[1] - P[1]) / math.hypot(A[0] - P[0], A[1] - P[1])
    bx = (B[0] - P[0]) / math.hypot(B[0] - P[0], B[1] - P[1])
    by = (B[1] - P[1]) / math.hypot(B[0] - P[0], B[1] - P[1])
    p1 = (P[0] + rr * ax, P[1] + rr * ay)
    p2 = (P[0] + rr * (ax + bx), P[1] + rr * (ay + by))
    p3 = (P[0] + rr * bx, P[1] + rr * by)
    return poly([p1, p2, p3], INK, 1.5)


def angarc(P, A, B, rr, lab=None, off=(0, 0), size=19):
    a1 = math.atan2(A[1] - P[1], A[0] - P[0])
    a2 = math.atan2(B[1] - P[1], B[0] - P[0])
    d = a2 - a1
    while d <= -math.pi:
        d += 2 * math.pi
    while d > math.pi:
        d -= 2 * math.pi
    sweep = 1 if d > 0 else 0
    out = path("M%.1f %.1f A%.1f %.1f 0 0 %d %.1f %.1f" % (
        P[0] + rr * math.cos(a1), P[1] + rr * math.sin(a1), rr, rr, sweep,
        P[0] + rr * math.cos(a2), P[1] + rr * math.sin(a2)), INK, 1.5)
    if lab:
        out += txt(P[0] + off[0], P[1] + off[1], lab, size)
    return out


def save(name, body, w, h):
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(head(w, h) + body + "</svg>")
    print("wrote", p)


# ---------- 1. 培华 Q3：TL=7、TF=5、LF=3、FR=y、∠FTR=50°、∠LFT=x ----------
def fig_tri_cevian():
    S, W, H = 80.0, 760, 540
    L = (110.0, 470.0)
    F = (L[0] + 3 * S, 470.0)
    th = math.acos(33.0 / 42.0)                      # ∠TLF
    T = (L[0] + 7 * S * math.cos(th), 470.0 - 7 * S * math.sin(th))
    d = math.atan2(F[1] - T[1], F[0] - T[0]) - math.radians(50)
    tR = (470.0 - T[1]) / math.sin(d)
    R = (T[0] + tR * math.cos(d), 470.0)
    o = []
    o.append(path("M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (L[0], L[1], T[0], T[1], R[0], R[1]), INK, 2.6))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (T[0], T[1], F[0], F[1]), INK, 2.2))
    o.append(angarc(F, L, T, 34, "x", (-6, -44)))
    o.append(angarc(T, F, R, 46, "50°", (46, 44), 19))
    o.append(txt((L[0] + T[0]) / 2 - 26, (L[1] + T[1]) / 2 - 6, "7", 21))
    o.append(txt((T[0] + F[0]) / 2 + 22, (T[1] + F[1]) / 2, "5", 21))
    o.append(txt((L[0] + F[0]) / 2, L[1] + 32, "3", 21))
    o.append(txt((F[0] + R[0]) / 2, L[1] + 32, "y", 21))
    return o, W, H


# ---------- 2. 培华 Q9：梯形 ABCD，A(4,6) B(10,3) C(4,1) D(2,2) ----------
def fig_trapezoid():
    S, W, H = 47.0, 740, 560
    OX, OY = 120.0, 490.0
    def X(x): return OX + x * S
    def Y(y): return OY - y * S
    A = (X(4), Y(6)); B = (X(10), Y(3)); C = (X(4), Y(1)); D = (X(2), Y(2))
    o = []
    o.append(arrow(60, OY, W - 40, OY))
    o.append(arrow(OX, H - 40, OX, 30))
    o.append(txt(W - 26, OY - 12, "x", 21))
    o.append(txt(OX + 16, 42, "y", 21))
    o.append(txt(OX - 14, OY + 26, "0", 19, "middle"))
    # 边 AB 所属直线 x+2y-16=0 稍微延长
    ux, uy = (B[0] - A[0]), (B[1] - A[1])
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    o.append(path("M%.1f %.1f L%.1f %.1f" % (A[0] - 26 * ux, A[1] - 26 * uy, A[0], A[1]), INK, 2.4))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], B[0] + 40 * ux, B[1] + 40 * uy), INK, 2.4))
    o.append(path("M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (
        A[0], A[1], B[0], B[1], C[0], C[1], D[0], D[1]), INK, 2.6))
    o.append(rightangle(A, D, B, 22))
    o.append(rightangle(D, C, A, 22))
    o.append(txt(A[0] - 14, A[1] - 14, "A", 21, "end"))
    o.append(txt(B[0] + 16, B[1] + 6, "B(10, p)", 20, "start"))
    o.append(txt(C[0] + 4, C[1] + 34, "C(4, 1)", 20))
    o.append(txt(D[0] - 16, D[1] + 4, "D(k, 2)", 20, "end"))
    o.append(txt((A[0] + B[0]) / 2 + 8, (A[1] + B[1]) / 2 - 52, "x + 2y − 16 = 0", 19))
    for P in (A, B, C, D):
        o.append(dot(P[0], P[1], 3.0))
    return o, W, H


# ---------- 3. 培华 Q12：y=x 与 y=x(4-x) ----------
def fig_parab_line():
    S, W, H = 62.0, 660, 500
    OX, OY = 130.0, 410.0
    def X(x): return OX + x * S
    def Y(y): return OY - y * S
    o = []
    pts_top = []
    x = 0.0
    while x <= 3.0001:
        pts_top.append((X(x), Y(x * (4 - x))))
        x += 0.03
    d = "M%.1f %.1f L%.1f %.1f " % (X(0), Y(0), X(0), Y(0)) + \
        " ".join("L%.1f %.1f" % q for q in pts_top) + " L%.1f %.1f Z" % (X(0), Y(0))
    o.append(path(d, "none", 0, SHADE))
    o.append(arrow(60, OY, W - 40, OY))
    o.append(arrow(OX, H - 40, OX, 30))
    o.append(txt(W - 26, OY - 12, "x", 21))
    o.append(txt(OX + 16, 42, "y", 21))
    for k in range(1, 5):
        o.append(path("M%.1f %.1f L%.1f %.1f" % (X(k), OY - 5, X(k), OY + 5), AXIS, 1.4))
        o.append(txt(X(k), OY + 28, str(k), 17, "middle", AXIS))
    for k in range(1, 5):
        o.append(path("M%.1f %.1f L%.1f %.1f" % (OX - 5, Y(k), OX + 5, Y(k)), AXIS, 1.4))
        o.append(txt(OX - 14, Y(k) + 6, str(k), 17, "end", AXIS))
    o.append(txt(OX - 12, OY + 28, "0", 18, "middle"))
    cpts = []
    x = -0.25
    while x <= 4.35:
        cpts.append((X(x), Y(x * (4 - x))))
        x += 0.02
    o.append(poly(cpts, INK, 2.6))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (X(-0.2), Y(-0.2), X(3.9), Y(3.9)), INK, 2.2))
    o.append(txt(X(2.45), Y(2.05), "y = x", 20, "end"))
    o.append(txt(X(4.0), Y(1.15), "y = x(4 − x)", 20, "start"))
    return o, W, H


# ---------- 4. 滨华 II Q10：圆上六等分点 ----------
def fig_six_points():
    W, H = 660, 560
    cx, cy, r = 330.0, 280.0, 165.0
    o = []
    o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="2.6"/>'
             % (cx, cy, r, INK))
    names = ["A", "B", "C", "D", "E", "F"]
    angs = [120, 60, 0, -60, -120, 180]
    for nm, a in zip(names, angs):
        t = math.radians(a)
        px, py = cx + r * math.cos(t), cy - r * math.sin(t)
        o.append(dot(px, py, 4.0))
        lx, ly = cx + (r + 26) * math.cos(t), cy - (r + 26) * math.sin(t)
        o.append(txt(lx, ly + 8, nm, 22))
    return o, W, H


# ---------- 5. 日新 I Q12：y=2cos(πx) 与 y=3x ----------
def fig_cos_area():
    SX, SY, W, H = 260.0, 118.0, 640, 430
    OX, OY = 240.0, 350.0
    def X(x): return OX + x * SX
    def Y(y): return OY - y * SY
    # 交点：2cos(πx) = 3x
    lo, hi = 0.3, 0.36
    for _ in range(60):
        mid = (lo + hi) / 2
        if 2 * math.cos(math.pi * mid) - 3 * mid > 0:
            lo = mid
        else:
            hi = mid
    a = (lo + hi) / 2
    o = []
    pts = []
    x = 0.0
    while x <= a + 1e-9:
        pts.append((X(x), Y(2 * math.cos(math.pi * x))))
        x += 0.002
    d = "M%.1f %.1f L%.1f %.1f " % (X(0), Y(0), X(0), Y(2)) + \
        " ".join("L%.1f %.1f" % q for q in pts[1:]) + " Z"
    o.append(path(d, "none", 0, SHADE))
    o.append(arrow(80, OY, W - 40, OY))
    o.append(arrow(OX, H - 30, OX, 40))
    o.append(txt(W - 26, OY - 12, "x", 21))
    o.append(txt(OX + 16, 52, "y", 21))
    o.append(txt(OX - 14, OY + 26, "0", 18, "middle"))
    cpts = []
    x = -0.12
    while x <= 0.72:
        cpts.append((X(x), Y(2 * math.cos(math.pi * x))))
        x += 0.002
    o.append(poly(cpts, INK, 2.6))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (X(-0.05), Y(-0.15), X(0.72), Y(2.16)), INK, 2.2))
    o.append(dot(X(a), Y(3 * a), 3.6))
    o.append(txt(X(a) + 4, Y(3 * a) + 30, "A", 21))
    o.append(txt(X(0.30), Y(2.16), "y = 2cos πx", 20, "start"))
    o.append(txt(X(0.56), Y(1.62), "y = 3x", 20, "start"))
    return o, W, H


# ---------- 6. 培风 Q2：正四棱锥 VABCD ----------
def fig_pyramid():
    W, H = 660, 620
    A = (150.0, 470.0); B = (360.0, 545.0); C = (590.0, 470.0); D = (380.0, 395.0)
    V = (370.0, 105.0)
    O = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    o = []
    # 可见棱
    for P in (A, B, C):
        o.append(path("M%.1f %.1f L%.1f %.1f" % (V[0], V[1], P[0], P[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], B[0], B[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], C[0], C[1]), INK, 2.5))
    # 隐藏棱
    o.append(path("M%.1f %.1f L%.1f %.1f" % (V[0], V[1], D[0], D[1]), INK, 1.8, dash="9 7"))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], D[0], D[1]), INK, 1.8, dash="9 7"))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (D[0], D[1], C[0], C[1]), INK, 1.8, dash="9 7"))
    # 高 VO 与底面对角线
    o.append(path("M%.1f %.1f L%.1f %.1f" % (V[0], V[1], O[0], O[1]), INK, 1.8, dash="7 6"))
    o.append(rightangle(O, V, C, 16))
    o.append(dot(O[0], O[1], 3.2))
    for P, lab, dx, dy, an in [(V, "V", 0, -16, "middle"), (A, "A", -18, 10, "end"),
                               (B, "B", 6, 28, "middle"), (C, "C", 20, 10, "start"),
                               (D, "D", -14, 2, "end"), (O, "O", 16, 26, "start")]:
        o.append(txt(P[0] + dx, P[1] + dy, lab, 21, an))
    return o, W, H


# ---------- 7. 培风 Q12：y²=2x 与 x-y=4 ----------
def fig_parab_line2():
    S, W, H = 56.0, 700, 560
    OX, OY = 110.0, 400.0
    def X(x): return OX + x * S
    def Y(y): return OY - y * S
    o = []
    # 阴影：y 从 -2 到 4，左边界抛物线 x=y²/2，右边界直线 x=y+4
    pts = []
    y = -2.0
    while y <= 4.0001:
        pts.append((X(y * y / 2.0), Y(y)))
        y += 0.02
    y = 4.0
    while y >= -2.0001:
        pts.append((X(y + 4), Y(y)))
        y -= 0.02
    o.append(poly(pts, "none", 0, SHADE))
    o.append(arrow(40, OY, W - 30, OY))
    o.append(arrow(OX, H - 40, OX, 40))
    o.append(txt(W - 18, OY - 12, "x", 21))
    o.append(txt(OX + 16, 52, "y", 21))
    o.append(txt(OX - 12, OY + 26, "0", 18, "middle"))
    # 抛物线
    pp = []
    y = -4.2
    while y <= 4.6:
        pp.append((X(y * y / 2.0), Y(y)))
        y += 0.02
    o.append(poly(pp, INK, 2.5))
    # 直线 y = x - 4
    o.append(path("M%.1f %.1f L%.1f %.1f" % (X(-2.2), Y(-6.2), X(9.6), Y(5.6)), INK, 2.2))
    o.append(dot(X(8), Y(4), 3.2))
    o.append(dot(X(2), Y(-2), 3.2))
    o.append(txt(X(7.4), Y(4.75), "x − y = 4", 20, "end"))
    o.append(txt(X(6.2), Y(-3.35), "y² = 2x", 20, "start"))
    return o, W, H


def main(root):
    global OUT
    jobs = [
        ("2026-peihua", "fig-p2q3-1.svg", fig_tri_cevian),
        ("2026-peihua", "fig-p2q9-1.svg", fig_trapezoid),
        ("2026-peihua", "fig-p2q12-1.svg", fig_parab_line),
        ("2026-pinhua-II", "fig-q10-1.svg", fig_six_points),
        ("2026-jitsin-I", "fig-q12-1.svg", fig_cos_area),
        ("2026-payfong", "fig-q2-1.svg", fig_pyramid),
        ("2026-payfong", "fig-q12-3.svg", fig_parab_line2),
    ]
    for slug, name, fn in jobs:
        OUT = os.path.join(root, "assets", "papers", slug)
        body, w, h = fn()
        save(name, "".join(body), w, h)


if __name__ == "__main__":
    main(r"C:\Users\Owner\.opencode-deepseek\uec-math")