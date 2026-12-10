# -*- coding: utf-8 -*-
"""2023 亚罗士打吉华 毕业考：3 张题图（Q11 扇形、乙9 棋盘街道、乙12 抛物线区域）"""
import math, os

FONT = "KaTeX_Math, 'Times New Roman', serif"
INK = "#111"
AXIS = "#555"
SHADE = "#c9d6e3"
OUT = r"C:\Users\Owner\.opencode-deepseek\uec-math\assets\papers\2023-keat-hwa"


def head(w, h):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
            '<rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h))


def path(d, stroke=INK, sw=2.2, fill="none", dash=None, cap="round"):
    s = '<path d="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="%s"' % (
        d, fill, stroke, sw, cap)
    if dash:
        s += ' stroke-dasharray="%s"' % dash
    return s + "/>"


def poly(pts, stroke=INK, sw=2.2, fill="none", dash=None):
    d = "M" + " L".join("%.1f %.1f" % (x, y) for x, y in pts) + (" Z" if fill != "none" else "")
    return path(d, stroke, sw, fill, dash)


def txt(x, y, s, size=19, anchor="middle", color=INK, italic=True, rot=0):
    st = 'font-style="italic"' if italic else ''
    tr = ' transform="rotate(%.1f %.1f %.1f)"' % (rot, x, y) if rot else ''
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" fill="%s" text-anchor="%s" %s%s '
            'stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round">%s</text>'
            % (x, y, FONT, size, color, anchor, st, tr, s))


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


def save(name, body, w, h):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(head(w, h) + body + "</svg>")
    print(p)


def arc_pts(cx, cy, r, a1, a2, n=40):
    return [(cx + r * math.cos(math.radians(a1 + (a2 - a1) * i / n)),
             cy - r * math.sin(math.radians(a1 + (a2 - a1) * i / n))) for i in range(n + 1)]


def right_angle(x, y, dx, dy, s=12):
    """在 (x,y) 处画直角小方块，两条边方向为 (dx,dy) 与垂直方向"""
    ux, uy = dx, dy
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    vx, vy = -uy, ux
    p1 = (x + ux * s, y + uy * s)
    p2 = (x + ux * s + vx * s, y + uy * s + vy * s)
    p3 = (x + vx * s, y + vy * s)
    return path("M%.1f %.1f L%.1f %.1f L%.1f %.1f" % (p1[0], p1[1], p2[0], p2[1], p3[0], p3[1]), INK, 1.4)


# ------------------------------------------------------------------ Q11 扇形
def fig_q11():
    W, H = 420, 330
    ox, oy = 80.0, 280.0
    R = 42.0 * 6      # OP = 6 cm
    r4 = 42.0 * 4     # OA = 4 cm

    def P(d, ang):
        return (ox + d * math.cos(math.radians(ang)), oy - d * math.sin(math.radians(ang)))

    Q = P(R, 0)
    Pc = P(R, 60)
    A = P(r4, 60)
    B = (ox + r4 * math.cos(math.radians(60)), oy)

    b = []
    region = [A] + arc_pts(ox, oy, R, 60, 0) + [B, A]
    b.append(poly(region, "none", 0, fill=SHADE))
    # 边界
    b.append(path("M%.1f %.1f L%.1f %.1f" % (ox, oy, Q[0], Q[1])))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (ox, oy, Pc[0], Pc[1])))
    b.append(poly([A] + arc_pts(ox, oy, R, 60, 0), INK, 2.2))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], B[0], B[1])))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], Q[0], Q[1])))
    b.append(right_angle(B[0], B[1], 0, -1, 11))
    b.append(poly(arc_pts(ox, oy, 38, 0, 60), INK, 1.3))
    b.append(txt(ox + 48, oy - 16, "π/3", 14, italic=False))
    b.append(txt(ox - 14, oy + 20, "O", 18))
    b.append(txt(Q[0] + 12, Q[1] + 20, "Q", 18))
    b.append(txt(Pc[0] + 4, Pc[1] - 12, "P", 18))
    b.append(txt(A[0] - 18, A[1] - 4, "A", 18))
    b.append(txt(B[0] - 2, B[1] + 26, "B", 18))
    b.append(dot(B[0], B[1], 2.6))
    save("fig-q11-1.svg", "".join(b), W, H)


# ------------------------------------------------------------------ 乙 9(a) 棋盘街道
def fig_y9():
    COLS, ROWS, C = 9, 6, 46
    ox, oy = 70.0, 340.0
    W, H = ox + COLS * C + 60, oy + 50

    def P(i, j):
        return (ox + i * C, oy - j * C)

    b = []
    for i in range(COLS + 1):
        b.append(path("M%.1f %.1f L%.1f %.1f" % (P(i, 0)[0], P(i, 0)[1], P(i, ROWS)[0], P(i, ROWS)[1]), INK, 1.5))
    for j in range(ROWS + 1):
        b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, j)[0], P(0, j)[1], P(COLS, j)[0], P(COLS, j)[1]), INK, 1.5))
    pts = {"A": (0, 0), "B": (3, 3), "C": (9, 6), "D": (7, 4)}
    for k, (i, j) in pts.items():
        x, y = P(i, j)
        b.append(dot(x, y, 4.2))
    b.append(txt(P(0, 0)[0] - 20, P(0, 0)[1] + 6, "A", 19))
    b.append(txt(P(3, 3)[0] - 20, P(3, 3)[1] + 6, "B", 19))
    b.append(txt(P(9, 6)[0] + 18, P(9, 6)[1] + 4, "C", 19))
    b.append(txt(P(7, 4)[0] - 20, P(7, 4)[1] + 6, "D", 19))
    save("fig-y9-1.svg", "".join(b), W, H)


# ------------------------------------------------------------------ 乙 12(b) 抛物线
def fig_y12():
    W, H = 420, 330
    ox, oy = 80.0, 290.0
    sx, sy = 62.0, 24.0

    def P(x, y):
        return (ox + x * sx, oy - y * sy)

    b = []
    xs = [1 + 3 * i / 120.0 for i in range(121)]
    region = [P(1, 9), P(4, 9)] + [P(x, (x - 2) ** 2) for x in reversed(xs)]
    b.append(poly(region, "none", 0, fill=SHADE))
    b.append(arrow(ox, oy, ox + 4.9 * sx, oy))
    b.append(arrow(ox, oy + 26, ox, 26))
    b.append(txt(ox + 4.9 * sx + 4, oy - 12, "x", 17))
    b.append(txt(ox - 14, 34, "y", 17))
    b.append(txt(ox - 14, oy + 20, "O", 15, italic=False))
    # y = 9 与 x = 1, x = 4
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0.15, 9)[0], P(0.15, 9)[1], P(4.5, 9)[0], P(4.5, 9)[1]), INK, 1.5))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(1, 0)[0], P(1, 0)[1], P(1, 9)[0], P(1, 9)[1]), INK, 1.5))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(4, 0)[0], P(4, 0)[1], P(4, 9)[0], P(4, 9)[1]), INK, 1.5))
    # 抛物线（整段，含区域外部分）
    xc = [-0.35 + 4.75 * i / 200.0 for i in range(201)]
    b.append(poly([P(x, (x - 2) ** 2) for x in xc if -0.3 <= x <= 4.5], INK, 2.2))
    b.append(txt(P(4.5, 9)[0] - 34, P(0, 9)[1] - 13, "y = 9", 14, italic=False))
    b.append(txt(P(1, 0)[0], P(0, 0)[1] + 20, "x = 1", 13, italic=False))
    b.append(txt(P(4, 0)[0], P(0, 0)[1] + 20, "x = 4", 13, italic=False))
    b.append(txt(P(2, 0)[0], P(0, 0)[1] + 20, "2", 13, italic=False))
    b.append(txt(P(2.30, 7.2)[0], P(2.30, 7.2)[1] - 10, "y = (x − 2)²", 14, italic=False, anchor="start"))
    save("fig-y12-1.svg", "".join(b), W, H)


# ------------------------------------------------------------------ Q19 面积
def fig_q19():
    W, H = 380, 300
    ox, oy = 70.0, 250.0
    sx, sy = 78.0, 9.5

    def P(x, y):
        return (ox + x * sx, oy - y * sy)

    b = []
    kmax = 2.5
    xs = [1 + (kmax - 1) * i / 100.0 for i in range(101)]
    region = [P(1, 0)] + [P(x, 4 * x * x) for x in xs] + [P(kmax, 0)]
    b.append(poly(region, "none", 0, fill=SHADE))
    b.append(arrow(ox, oy, ox + 2.95 * sx, oy))
    b.append(arrow(ox, oy + 22, ox, 26))
    b.append(txt(ox + 2.95 * sx + 4, oy - 12, "x", 16))
    b.append(txt(ox - 14, 34, "y", 16))
    b.append(txt(ox - 16, oy + 20, "O", 14, italic=False))
    xc = [2.75 * i / 200.0 for i in range(201)]
    b.append(poly([P(x, 4 * x * x) for x in xc], INK, 2.2))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(1, 0)[0], P(1, 0)[1], P(1, 4)[0], P(1, 4)[1]), INK, 1.5))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(kmax, 0)[0], P(kmax, 0)[1], P(kmax, 4 * kmax * kmax)[0],
                                            P(kmax, 4 * kmax * kmax)[1]), INK, 1.8))
    b.append(txt(P(1, 0)[0], oy + 20, "1", 14, italic=False))
    b.append(txt(P(kmax, 0)[0], oy + 20, "k", 15))
    b.append(txt(P(0.62, 4 * 0.62 ** 2)[0], P(0.62, 4 * 0.62 ** 2)[1] - 12, "y = 4x²", 14, italic=False))
    save("fig-q19-1.svg", "".join(b), W, H)


fig_q11()
fig_q19()
fig_y9()
fig_y12()