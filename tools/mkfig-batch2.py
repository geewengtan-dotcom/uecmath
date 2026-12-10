# -*- coding: utf-8 -*-
"""第二批题图矢量化：2024-hinhua-II-pre Q10/Q11、2024-hinhua-II Q19/Q21、
2026-chungkwo-I Q2/Q8/Q10。SVG 内文本一律用 Unicode，不能出现 $...$。"""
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


def txt(x, y, s, size=20, anchor="middle", color=INK, italic=True, weight="400"):
    st = 'font-style="italic"' if italic else ''
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" fill="%s" text-anchor="%s" %s '
            'font-weight="%s" stroke="#fff" stroke-width="4" paint-order="stroke" '
            'stroke-linejoin="round">%s</text>' % (x, y, FONT, size, color, anchor, st, weight, s))


def dot(x, y, r=3.4, color=INK):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, y, r, color)


def arrow(x1, y1, x2, y2, color=AXIS, sw=1.8):
    s = path("M%.1f %.1f L%.1f %.1f" % (x1, y1, x2, y2), color, sw)
    ang = math.atan2(y2 - y1, x2 - x1)
    L, W = 11, 4.6
    p1 = (x2 - L * math.cos(ang) + W * math.sin(ang), y2 - L * math.sin(ang) - W * math.cos(ang))
    p2 = (x2 - L * math.cos(ang) - W * math.sin(ang), y2 - L * math.sin(ang) + W * math.cos(ang))
    s += '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], color)
    return s


def save(name, body, w, h):
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(head(w, h) + body + "</svg>")
    print("wrote", p)


# ---------------- 1. 兴华 II 预考 Q10：y = x²+1 与弦 AB ----------------
def fig_parabola_chord():
    S, W, H = 62.0, 640, 470
    OX, OY = 210, 400  # 原点屏幕坐标
    def X(x): return OX + x * S
    def Y(y): return OY - y * S
    o = []
    # 阴影：弦 AB 与曲线之间
    pts = []
    x = -1.0
    while x <= 2.0001:
        pts.append((X(x), Y(x * x + 1)))
        x += 0.05
    d = "M%.1f %.1f L%.1f %.1f " % (X(-1), Y(2), X(-1), Y(2)) + \
        " ".join("L%.1f %.1f" % p for p in pts[1:]) + " L%.1f %.1f Z" % (X(-1), Y(2))
    o.append(path(d, "none", 0, SHADE))
    # 坐标轴
    o.append(arrow(60, OY, W - 40, OY))
    o.append(arrow(OX, H - 40, OX, 40))
    o.append(txt(W - 26, OY - 12, "x", 21))
    o.append(txt(OX + 16, 32, "y", 21))
    # 刻度 1..5（y）、1、2（x）
    for k in range(1, 6):
        o.append(path("M%.1f %.1f L%.1f %.1f" % (OX - 5, Y(k), OX + 5, Y(k)), AXIS, 1.4))
        o.append(txt(OX - 14, Y(k) + 6, str(k), 17, "end", AXIS))
    for k in (1, 2):
        o.append(path("M%.1f %.1f L%.1f %.1f" % (X(k), OY - 5, X(k), OY + 5), AXIS, 1.4))
        o.append(txt(X(k), OY + 26, str(k), 17, "middle", AXIS))
    o.append(txt(OX - 12, OY + 26, "O", 19, "middle", INK))
    # 曲线
    cpts = []
    x = -1.55
    while x <= 2.35:
        cpts.append((X(x), Y(x * x + 1)))
        x += 0.02
    o.append(poly(cpts, INK, 2.6))
    # 弦
    o.append(path("M%.1f %.1f L%.1f %.1f" % (X(-1), Y(2), X(2), Y(5)), INK, 2.2))
    o.append(dot(X(-1), Y(2)))
    o.append(dot(X(2), Y(5)))
    o.append(txt(X(-1) - 16, Y(2) + 8, "A", 21, "end"))
    o.append(txt(X(2) + 16, Y(5) + 2, "B", 21, "start"))
    return o, W, H


# ---------------- 2. 兴华 II 预考 Q11：两圆公共部分 ----------------
def fig_polar_circles():
    S, W, H = 150.0, 900, 620
    OX, OY = 300, 300  # 原点
    ra = 3 ** 0.5 / 2.0          # 0.866
    R2 = 1.5
    def X(x): return OX + x * S
    def Y(y): return OY - y * S
    cA = (X(0), Y(ra))
    cB = (X(R2), Y(0))
    P = (0.75, 3 ** 0.5 * 0.75)
    o = []
    # 公共部分阴影（两圆交集）：圆B弧 180°→120°，圆A弧 30°→−90°
    pts = []
    t = math.radians(180)
    while t >= math.radians(120) - 1e-9:
        pts.append((X(R2 + R2 * math.cos(t)), Y(R2 * math.sin(t))))
        t -= math.radians(0.5)
    t = math.radians(30)
    while t >= math.radians(-90) - 1e-9:
        pts.append((X(ra * math.cos(t)), Y(ra + ra * math.sin(t))))
        t -= math.radians(0.5)
    d = "M" + " L".join("%.1f %.1f" % q for q in pts) + " Z"
    o.append(path(d, "none", 0, SHADE))
    # 坐标轴
    o.append(arrow(40, OY, W - 40, OY))
    o.append(arrow(OX, H - 40, OX, 20))
    o.append(txt(W - 26, OY - 12, "x", 21))
    o.append(txt(OX + 16, 26, "y", 21))
    o.append(txt(OX - 12, OY + 26, "O", 19, "middle", INK))
    # 两圆
    o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="2.4"/>'
             % (cA[0], cA[1], ra * S, INK))
    o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="2.4"/>'
             % (cB[0], cB[1], R2 * S, INK))
    # 交点
    o.append(dot(X(P[0]), Y(P[1]), 3.2))
    # 标注
    o.append(txt(X(-1.05), Y(1.62), "r = √3 sin θ", 21, "end"))
    o.append(txt(X(2.55), Y(1.35), "r = 3cos θ", 21, "start"))
    return o, W, H


# ---------------- 3. 兴华 II Q19：r² = 2 − 4cos4θ 四花瓣 ----------------
def fig_rose():
    S, W, H = 168.0, 980, 930
    OX, OY = 470, 465
    def X(x): return OX + x * S
    def Y(y): return OY - y * S
    o = []
    for k in range(4):
        base = math.radians(90 * k)
        pts = []
        step = math.radians(0.4)
        t = math.radians(15.0)
        end = math.radians(75.0)
        while t <= end + 1e-9:
            r = math.sqrt(max(0.0, 2 - 4 * math.cos(4 * t)))
            th = t + base
            pts.append((X(r * math.cos(th)), Y(r * math.sin(th))))
            t += step
        o.append(poly(pts, INK, 2.5))
    # 两条射线（π/12 与 5π/12），只画到 2.6 单位，标签放在末端外侧
    for ang, lab, L, dx, dy in [(15, "π/12", 2.6, -4, 30), (75, "5π/12", 2.55, 22, 10)]:
        a = math.radians(ang)
        x2, y2 = X(L * math.cos(a)), Y(L * math.sin(a))
        o.append(path("M%.1f %.1f L%.1f %.1f" % (X(0), Y(0), x2, y2), INK, 1.8))
        o.append(txt(x2 + dx, y2 + dy, lab, 21, "start" if dx > 0 else "end"))
    # 坐标轴与刻度
    o.append(arrow(40, OY, W - 30, OY))
    o.append(arrow(OX, H - 30, OX, 20))
    o.append(txt(W - 18, OY - 12, "x", 21))
    o.append(txt(OX + 16, 26, "y", 21))
    for k in range(-2, 3):
        if k == 0:
            continue
        o.append(path("M%.1f %.1f L%.1f %.1f" % (X(k), OY - 6, X(k), OY + 6), AXIS, 1.4))
        o.append(txt(X(k), OY + 28, ("−%d" % -k) if k < 0 else str(k), 17, "middle", AXIS))
        o.append(path("M%.1f %.1f L%.1f %.1f" % (OX - 6, Y(k), OX + 6, Y(k)), AXIS, 1.4))
        o.append(txt(OX - 16, Y(k) + 6, ("−%d" % -k) if k < 0 else str(k), 17, "end", AXIS))
    o.append(txt(OX - 14, OY + 28, "O", 19, "middle", INK))
    return o, W, H


# ---------------- 4. 兴华 II Q21：旗杆 VA 与地面三角形 ----------------
def fig_flagpole():
    W, H = 760, 700
    V = (380, 70)
    A = (380, 400)
    B = (170, 600)
    C = (620, 545)
    o = []
    # 可见棱
    o.append(path("M%.1f %.1f L%.1f %.1f" % (V[0], V[1], B[0], B[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (V[0], V[1], C[0], C[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], C[0], C[1]), INK, 2.5))
    # 隐藏棱
    o.append(path("M%.1f %.1f L%.1f %.1f" % (V[0], V[1], A[0], A[1]), INK, 1.9, dash="9 7"))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], B[0], B[1]), INK, 1.9, dash="9 7"))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], C[0], C[1]), INK, 1.9, dash="9 7"))
    o.append(dot(*V, r=3.0))
    o.append(dot(*A, r=3.0))
    o.append(txt(V[0] + 20, V[1] - 6, "V", 21, "start"))
    o.append(txt(A[0] - 18, A[1] - 6, "A", 21, "end"))
    o.append(txt(B[0] - 16, B[1] + 12, "B", 21, "end"))
    o.append(txt(C[0] + 14, C[1] + 12, "C", 21, "start"))
    # 尺寸标注
    o.append(txt((A[0] + B[0]) / 2 - 26, (A[1] + B[1]) / 2 + 4, "8 m", 20))
    o.append(txt((A[0] + C[0]) / 2 + 22, (A[1] + C[1]) / 2 - 10, "6 m", 20))
    o.append(txt((B[0] + C[0]) / 2 - 4, (B[1] + C[1]) / 2 + 34, "10 m", 20))
    return o, W, H


# ---------------- 5. 中华 I Q2：三角形 ABC ----------------
def fig_triangle():
    W, H = 700, 520
    S = 130.0
    b = 3 ** 0.5                      # AB = √3
    a = (3 + 3 ** 0.5) / 2.0          # BC = √6 sin60°
    pB = (210.0, 440.0)
    pC = (pB[0] + a * S, 440.0)
    pA = (pB[0] + b * S * math.cos(math.radians(75)), 440.0 - b * S * math.sin(math.radians(75)))
    o = []
    o.append(path("M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (pA[0], pA[1], pB[0], pB[1], pC[0], pC[1]), INK, 2.6))

    def angarc(P, Q, R, rr, lab, off):
        a1 = math.atan2(Q[1] - P[1], Q[0] - P[0])
        a2 = math.atan2(R[1] - P[1], R[0] - P[0])
        d = a2 - a1
        while d <= -math.pi:
            d += 2 * math.pi
        while d > math.pi:
            d -= 2 * math.pi
        sweep = 1 if d > 0 else 0
        out = path("M%.1f %.1f A%.1f %.1f 0 0 %d %.1f %.1f" % (
            P[0] + rr * math.cos(a1), P[1] + rr * math.sin(a1), rr, rr, sweep,
            P[0] + rr * math.cos(a2), P[1] + rr * math.sin(a2)), INK, 1.5)
        return out + txt(P[0] + off[0], P[1] + off[1], lab, 20)

    o.append(angarc(pA, pB, pC, 52, "60°", (44, 74)))
    o.append(angarc(pB, pA, pC, 56, "75°", (86, -18)))
    o.append(txt((pA[0] + pB[0]) / 2 - 28, (pA[1] + pB[1]) / 2 + 4, "√3", 21, "middle"))
    o.append(txt(pA[0], pA[1] - 20, "A", 21))
    o.append(txt(pB[0] - 18, pB[1] + 16, "B", 21, "end"))
    o.append(txt(pC[0] + 16, pC[1] + 8, "C", 21, "start"))
    return o, W, H


# ---------------- 6. 中华 I Q8：圆与切线 ----------------
def fig_circle_tangent():
    S, W, H = 27.0, 700, 620
    Bx, By = 300, 505
    Ox, Oy = 300, 505 - 6 * S
    Ax = Bx - 8 * S
    Cx, Cy = Ox + 4.8 * S, Oy - 3.6 * S
    o = []
    # 阴影 A→B→弧 B..C→C→A
    d = ("M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f Z" % (
        Ax, By, Bx, By, 6 * S, 6 * S, Cx, Cy))
    o.append(path(d, "none", 0, SHADE))
    o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="2.6"/>'
             % (Ox, Oy, 6 * S, INK))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (Ax, By, Bx, By), INK, 2.6))          # AB
    o.append(path("M%.1f %.1f L%.1f %.1f" % (Ax, By, Cx, Cy), INK, 2.6))          # AOC
    o.append(dot(Ox, Oy, 3.2))
    o.append(txt(Ox - 16, Oy - 10, "O", 21, "end"))
    o.append(txt(Ax - 16, By + 14, "A", 21, "end"))
    o.append(txt(Bx, By + 34, "B", 21))
    o.append(txt(Cx + 14, Cy - 6, "C", 21, "start"))
    o.append(txt((Ax + Bx) / 2 - 6, By + 32, "8 cm", 20))
    o.append(txt((Ox + Cx) / 2 + 4, (Oy + Cy) / 2 - 14, "6 cm", 20))
    return o, W, H


# ---------------- 7. 中华 I Q10：长方体 ----------------
def fig_cuboid():
    W, H = 740, 620
    A = (300, 480); B = (520, 480)
    dv = (-120, -75)                      # 深度方向：向左上（因此看见右面 BCGF）
    D = (A[0] + dv[0], A[1] + dv[1])
    C = (B[0] + dv[0], B[1] + dv[1])
    hh = 200
    E = (A[0], A[1] - hh); F = (B[0], B[1] - hh)
    G = (C[0], C[1] - hh); Hp = (D[0], D[1] - hh)
    o = []
    # 可见轮廓 A-B-F-G-H-E
    o.append(path("M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (
        A[0], A[1], B[0], B[1], F[0], F[1], G[0], G[1], Hp[0], Hp[1], E[0], E[1]), INK, 2.5))
    # 内部可见棱
    o.append(path("M%.1f %.1f L%.1f %.1f" % (E[0], E[1], F[0], F[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], C[0], C[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (C[0], C[1], G[0], G[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (F[0], F[1], G[0], G[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (E[0], E[1], Hp[0], Hp[1]), INK, 2.5))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (Hp[0], Hp[1], G[0], G[1]), INK, 2.5))
    # 隐藏棱
    for p, q in [(A, D), (D, C), (D, Hp)]:
        o.append(path("M%.1f %.1f L%.1f %.1f" % (p[0], p[1], q[0], q[1]), INK, 1.8, dash="8 6"))
    # 题目所画：AC、AG、BG
    o.append(path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], C[0], C[1]), INK, 1.8, dash="8 6"))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], G[0], G[1]), INK, 1.8, dash="8 6"))
    o.append(path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], G[0], G[1]), INK, 1.8, dash="8 6"))

    def angarc(P, Q, R, rr=56, lab="", off=(0, 0)):
        a1 = math.atan2(Q[1] - P[1], Q[0] - P[0])
        a2 = math.atan2(R[1] - P[1], R[0] - P[0])
        d = a2 - a1
        while d <= -math.pi:
            d += 2 * math.pi
        while d > math.pi:
            d -= 2 * math.pi
        sweep = 1 if d > 0 else 0
        s2 = "M%.1f %.1f A%.1f %.1f 0 0 %d %.1f %.1f" % (
            P[0] + rr * math.cos(a1), P[1] + rr * math.sin(a1), rr, rr, sweep,
            P[0] + rr * math.cos(a2), P[1] + rr * math.sin(a2))
        t = txt(P[0] + off[0], P[1] + off[1], lab, 19) if lab else ""
        return path(s2, INK, 1.5) + t

    o.append(angarc(A, C, G, 62))
    o.append(angarc(B, C, G, 58))
    for P, lab, dx, dy, an in [(A, "A", -16, 22, "end"), (B, "B", 16, 22, "start"),
                               (D, "D", -18, 6, "end"),
                               (E, "E", -14, 4, "end"), (F, "F", 18, 10, "start"),
                               (G, "G", 12, -10, "start"), (Hp, "H", -6, -12, "end")]:
        o.append(txt(P[0] + dx, P[1] + dy, lab, 21, an))
    for P in (A, B, C, D, E, F, G, Hp):
        o.append(dot(P[0], P[1], 2.5))
    o.append(txt(352, 425, "30°", 19))
    o.append(txt(492, 436, "45°", 19))
    o.append(txt(C[0] - 12, C[1] + 26, "C", 21, "middle"))
    o.append(txt((A[0] + B[0]) / 2, A[1] + 42, "10 cm", 20))
    return o, W, H


def main(root):
    global OUT
    jobs = [
        ("2024-hinhua-II-pre", "fig-p2q10-1.svg", fig_parabola_chord),
        ("2024-hinhua-II-pre", "fig-p2q11-1.svg", fig_polar_circles),
        ("2024-hinhua-II", "fig-q19-1.svg", fig_rose),
        ("2024-hinhua-II", "fig-p2q1-1.svg", fig_flagpole),
        ("2026-chungkwo-I", "fig-p2q2-1.svg", fig_triangle),
        ("2026-chungkwo-I", "fig-p2q8-1.svg", fig_circle_tangent),
        ("2026-chungkwo-I", "fig-q10-1.svg", fig_cuboid),
    ]
    for slug, name, fn in jobs:
        OUT = os.path.join(root, "assets", "papers", slug)
        body, w, h = fn()
        save(name, "".join(body), w, h)


if __name__ == "__main__":
    main(r"C:\Users\Owner\.opencode-deepseek\uec-math")