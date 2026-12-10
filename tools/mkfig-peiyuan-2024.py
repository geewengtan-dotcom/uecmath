# -*- coding: utf-8 -*-
"""2024 金宝培元 毕业考：6 张题图（SVG 文本只用 Unicode，不写 $...$）"""
import math, os

FONT = "KaTeX_Math, 'Times New Roman', serif"
INK = "#111"
AXIS = "#555"
SHADE = "#c9d6e3"
OUT = r"C:\Users\Owner\.opencode-deepseek\uec-math\assets\papers\2024-peiyuan"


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


def arc(cx, cy, r, a1, a2, sw=1.6, color=INK):
    """屏幕角：0° 指向右，逆时针为正"""
    p1 = (cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2)))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    return '<path d="M%.1f %.1f A%.1f %.1f 0 %d %d %.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f"/>' % (
        p1[0], p1[1], r, r, large, sweep, p2[0], p2[1], color, sw)


def arc_between(cx, cy, p1, p2, r=28, sw=1.5):
    """屏幕坐标下，在顶点 (cx,cy) 处画 p1、p2 两个方向之间的短弧（取夹角较小的一侧）"""
    a1 = math.atan2(p1[1] - cy, p1[0] - cx)
    a2 = math.atan2(p2[1] - cy, p2[0] - cx)
    d = a2 - a1
    while d > math.pi:
        d -= 2 * math.pi
    while d < -math.pi:
        d += 2 * math.pi
    pts = [(cx + r * math.cos(a1 + d * i / 16.0), cy + r * math.sin(a1 + d * i / 16.0)) for i in range(17)]
    return path("M" + " L".join("%.1f %.1f" % p for p in pts), INK, sw)


# ---------------------------------------------------------------- Q15 四图选项
def fig_q15():
    PW, PH = 360, 230          # 每个小图
    GX, GY = 395, 255          # 间距
    W, H = GX + PW + 30, GY + PH + 20
    b = []

    def panel(ox, oy):
        """返回局部坐标变换函数：x∈[0,2π] → 像素"""
        sx = (PW - 70) / (2 * math.pi)
        sy = (PH - 60) / 6.0

        def P(x, y):
            return (ox + 55 + x * sx, oy + PH - 30 - (y + 3) * sy)
        return P, sx, sy

    def draw(ox, oy, f, name, ylabels):
        P, sx, sy = panel(ox, oy)
        # 坐标轴
        b.append(arrow(ox + 35, P(0, 0)[1], ox + PW - 8, P(0, 0)[1]))
        b.append(arrow(P(0, 0)[0], oy + PH - 10, P(0, 0)[0], oy + 12))
        b.append(txt(ox + PW - 14, P(0, 0)[1] - 12, "x", 16))
        b.append(txt(P(0, 0)[0] - 16, oy + 22, "y", 16))
        # 曲线
        pts = [P(2 * math.pi * i / 240.0, f(2 * math.pi * i / 240.0)) for i in range(241)]
        b.append(poly(pts, INK, 2.0))
        # x 轴刻度
        for k, lab in [(1, "π/2"), (2, "π"), (3, "3π/2"), (4, "2π")]:
            xx = P(k * math.pi / 2, 0)[0]
            b.append(path("M%.1f %.1f L%.1f %.1f" % (xx, P(0, 0)[1] - 4, xx, P(0, 0)[1] + 4), AXIS, 1.4))
            b.append(txt(xx, P(0, 0)[1] + (20 if k % 2 else 34), lab, 12, italic=False))
        # y 轴刻度
        for yv in ylabels:
            yy = P(0, yv)[1]
            b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, 0)[0] - 4, yy, P(0, 0)[0] + 4, yy), AXIS, 1.4))
            b.append(txt(P(0, 0)[0] - 25, yy + 4, "%d" % yv, 11, italic=False))
        b.append(txt(ox + 12, oy + 20, name, 19, italic=False))

    draw(20, 20, lambda x: 1 + 2 * math.sin(2 * x), "A", [3, 1, -1])
    draw(20 + GX, 20, lambda x: 1 - 2 * math.sin(2 * x), "B", [3, 1, -1])
    draw(20, 20 + GY, lambda x: -1 - 2 * math.sin(2 * x), "C", [1, -1, -3])
    draw(20 + GX, 20 + GY, lambda x: -1 + 2 * math.sin(2 * x), "D", [1, -1, -3])
    save("fig-q15-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- Q20 旋转体
def fig_q20():
    W, H = 420, 330
    ox, oy = 90.0, 250.0
    sx, sy = 100.0, 62.0
    a = 2.4

    def P(x, y):
        return (ox + x * sx, oy - y * sy)

    b = []
    xs = [a * i / 80.0 for i in range(81)]
    region = [P(0, 0)] + [P(x, math.sqrt(x)) for x in xs] + [P(a, 0)]
    b.append(poly(region, "none", 0, fill=SHADE))
    b.append(arrow(40, oy, 400, oy))
    b.append(arrow(ox, 300, ox, 40))
    b.append(txt(394, oy - 12, "x", 18))
    b.append(txt(ox - 16, 48, "y", 18))
    b.append(txt(ox - 13, oy + 20, "O", 16, italic=False))
    # 曲线
    pts = [P(x, math.sqrt(x)) for x in [a * i / 120.0 for i in range(121)]]
    b.append(poly(pts, INK, 2.4))
    b.append(txt(P(1.0, 1.42)[0] + 6, P(1.0, 1.42)[1], "y = √x", 17, italic=False))
    # x = a
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(a, 0)[0], P(a, 0)[1], P(a, math.sqrt(a))[0], P(a, math.sqrt(a))[1] - 8), INK, 2.2))
    b.append(txt(P(a, 0)[0] + 32, P(a, 2.05)[1], "x = a", 17, italic=False))
    save("fig-q20-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 甲 2 长方体
def fig_j2():
    W, H = 470, 390
    P0 = (80.0, 300.0)
    Q0 = (300.0, 300.0)
    A0 = (80.0, 140.0)
    B0 = (300.0, 140.0)
    d = (82.0, -56.0)
    S0 = (P0[0] + d[0], P0[1] + d[1])
    R0 = (Q0[0] + d[0], Q0[1] + d[1])
    C0 = (B0[0] + d[0], B0[1] + d[1])
    D0 = (A0[0] + d[0], A0[1] + d[1])
    T0 = (P0[0] + (Q0[0] - P0[0]) * 2 / 5.0, 300.0)

    b = []
    # 前面
    b.append(poly([P0, Q0, B0, A0, P0], INK, 2.4))
    # 顶面
    b.append(poly([A0, B0, C0, D0, A0], INK, 2.4))
    # 右侧面
    b.append(poly([Q0, R0, C0, B0, Q0], INK, 2.4))
    # 隐藏棱 S
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P0[0], P0[1], S0[0], S0[1]), AXIS, 1.5, dash="6 5"))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (S0[0], S0[1], R0[0], R0[1]), AXIS, 1.5, dash="6 5"))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (S0[0], S0[1], D0[0], D0[1]), AXIS, 1.5, dash="6 5"))
    # DT 对角线
    b.append(path("M%.1f %.1f L%.1f %.1f" % (T0[0], T0[1], D0[0], D0[1]), INK, 1.6, dash="7 5"))
    # 顶点
    for pt in (P0, Q0, R0, S0, A0, B0, C0, D0, T0):
        b.append(dot(pt[0], pt[1], 2.8))
    b.append(txt(P0[0] - 18, P0[1] + 22, "P", 19))
    b.append(txt(T0[0], T0[1] + 24, "T", 19))
    b.append(txt(Q0[0] + 16, Q0[1] + 24, "Q", 19))
    b.append(txt(R0[0] + 18, R0[1] + 8, "R", 19))
    b.append(txt(S0[0] - 4, S0[1] + 22, "S", 19))
    b.append(txt(A0[0] - 18, A0[1] - 6, "A", 19))
    b.append(txt(B0[0] + 16, B0[1] - 6, "B", 19))
    b.append(txt(C0[0] + 18, C0[1] - 4, "C", 19))
    b.append(txt(D0[0] - 18, D0[1] - 4, "D", 19))
    # 尺寸标注
    b.append(txt((P0[0] + T0[0]) / 2, P0[1] + 44, "2 cm", 15, italic=False))
    b.append(txt((T0[0] + Q0[0]) / 2, P0[1] + 44, "3 cm", 15, italic=False))
    b.append(txt(R0[0] + 44, (Q0[1] + R0[1]) / 2, "3 cm", 15, italic=False))
    b.append(txt(C0[0] + 40, (C0[1] + R0[1]) / 2, "4 cm", 15, italic=False))
    save("fig-j2-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 乙 6(c) 线性规划
def fig_y6():
    W, H = 520, 430
    ox, oy = 70.0, 300.0
    sx, sy = 33.0, 28.0

    def P(x, y):
        return (ox + x * sx, oy - y * sy)

    b = []
    verts = [(0, 8), (10, 8), (10, 0), (2.5, 2.5), (1, 4)]
    b.append(poly([P(*v) for v in verts], "none", 0, fill=SHADE))
    b.append(poly([P(*v) for v in verts], INK, 1.8))
    # 各约束线
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, 8)[0], P(0, 8)[1], P(10.4, 8)[0], P(10.4, 8)[1]), INK, 1.6))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(10, 0)[0], P(10, 0)[1], P(10, 8.4)[0], P(10, 8.4)[1]), INK, 1.6))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, 8)[0], P(0, 8)[1], P(2.2, 0)[0], P(2.2, 0)[1]), INK, 1.6))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, 5)[0], P(0, 5)[1], P(5.4, 0)[0], P(5.4, 0)[1]), INK, 1.6))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(10, 0)[0], P(10, 0)[1], P(0, 10 / 3.0)[0], P(0, 10 / 3.0)[1]), INK, 1.6))
    # 轴
    b.append(arrow(40, oy, 500, oy))
    b.append(arrow(ox, 350, ox, 40))
    b.append(txt(494, oy - 12, "x", 18))
    b.append(txt(ox - 16, 48, "y", 18))
    b.append(txt(ox - 13, oy + 20, "O", 16, italic=False))
    for k in range(1, 11):
        xx = P(k, 0)[0]
        b.append(path("M%.1f %.1f L%.1f %.1f" % (xx, oy - 4, xx, oy + 4), AXIS, 1.3))
        b.append(txt(xx, oy + 19, "%d" % k, 12, italic=False))
    for k in range(1, 9):
        yy = P(0, k)[1]
        b.append(path("M%.1f %.1f L%.1f %.1f" % (ox - 4, yy, ox + 4, yy), AXIS, 1.3))
        b.append(txt(ox - 16, yy + 5, "%d" % k, 12, italic=False))
    # 线名：一律横排写在 x 轴下方，用细虚线引到自己那条线上，避免压线
    def tag(xi, yo, s, lx=None):
        """xi = 引线所在的 x 值；yo = 该线上对应 y 值；标签写在轴下"""
        tx = P(xi, 0)[0] if lx is None else lx
        ty = oy + 56
        y_top = P(xi, yo)[1]
        out = path("M%.1f %.1f L%.1f %.1f" % (tx, y_top, tx, ty - 16), "#9aa6ae", 1.1, dash="3 3")
        out += txt(tx, ty, s, 14, italic=False)
        return out

    b.append(txt(P(6.0, 8)[0], P(6.0, 8)[1] - 9, "y = 8", 15, italic=False))
    b.append(txt(P(10, 6.4)[0] + 40, P(10, 6.4)[1], "x = 10", 15, italic=False))
    b.append(tag(2.2, 0, "4x + y = 8"))
    b.append(tag(5.4, 0, "x + y = 5"))
    b.append(tag(9.0, 1 / 3.0, "x + 3y = 10"))
    save("fig-y6-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 乙 8(b) 多边形
def fig_y8():
    W, H = 500, 420
    sx = 32.0
    mx = 2.2

    def P(x, y):
        return (70 + (x + mx) * sx, 55 - y * sx)

    A = P(8, 0)
    B = P(0, 0)
    C = P(-2.2, -1.27)
    D = P(9, -8.66)
    E = P(6, -3.46)
    b = []
    b.append(poly([A, B, C, D, E], INK, 2.3))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], E[0], E[1]), INK, 1.4, dash="6 4"))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (C[0], C[1], E[0], E[1]), INK, 1.4, dash="6 4"))
    for pt in (A, B, C, D, E):
        b.append(dot(pt[0], pt[1], 2.8))
    b.append(txt(A[0] + 16, A[1] - 4, "A", 19))
    b.append(txt(B[0] - 6, B[1] - 14, "B", 19))
    b.append(txt(C[0] - 18, C[1] + 4, "C", 19))
    b.append(txt(D[0] + 14, D[1] + 16, "D", 19))
    b.append(txt(E[0] + 16, E[1] - 8, "E", 19))
    b.append(txt((A[0] + B[0]) / 2, A[1] - 12, "8 cm", 15, italic=False))
    b.append(txt(452, 138, "4 cm", 15, italic=False))
    b.append(txt((E[0] + D[0]) / 2 + 26, (E[1] + D[1]) / 2, "6 cm", 15, italic=False))
    # 角弧：∠BAE、∠CBE、∠BCE
    b.append(arc_between(A[0], A[1], B, E, 32))
    b.append(arc_between(B[0], B[1], C, E, 28))
    b.append(arc_between(C[0], C[1], B, E, 26))
    b.append(txt(352, 96, "60°", 14, italic=False))
    b.append(txt(146, 122, "120°", 14, italic=False))
    b.append(txt(126, 90, "45°", 14, italic=False))
    b.append(txt(300, 335, "18 cm²", 15, italic=False))
    save("fig-y8-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 乙 12(b) 两曲线
def fig_y12():
    W, H = 470, 470
    ox, oy = 90.0, 380.0
    sx, sy = 350.0, 80.0        # x→0.85 铺满，y 拉到 4.5，区域才看得出厚度
    l2 = math.log(2)

    def P(x, y):
        return (ox + x * sx, oy - y * sy)

    b = []
    xs = [l2 * i / 120.0 for i in range(121)]
    region = [P(x, 3 * math.exp(x) - 2) for x in xs] + [P(x, math.exp(2 * x)) for x in reversed(xs)]
    b.append(poly(region, "none", 0, fill=SHADE))
    b.append(arrow(40, oy, 430, oy))
    b.append(arrow(ox, 400, ox, 45))
    b.append(txt(424, oy - 12, "x", 18))
    b.append(txt(ox + 16, 46, "y", 18))
    b.append(txt(ox - 13, oy + 20, "O", 16, italic=False))
    for k in range(1, 5):
        yy = P(0, k)[1]
        b.append(path("M%.1f %.1f L%.1f %.1f" % (ox - 4, yy, ox + 4, yy), AXIS, 1.3))
        b.append(txt(ox - 16, yy + 5, "%d" % k, 13, italic=False))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, 0)[0], P(0, 0)[1], P(0, 4.2)[0], P(0, 4.2)[1]), INK, 2.3))
    xs1 = [0.735 * i / 160.0 for i in range(161)]
    b.append(poly([P(x, math.exp(2 * x)) for x in xs1], INK, 2.3))
    b.append(poly([P(x, 3 * math.exp(x) - 2) for x in xs1], INK, 2.3))
    # 两条线几乎平行，标签用竖虚线引出去
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0.45, 2.705)[0], P(0.45, 2.705)[1], P(0.45, 3.95)[0], P(0.45, 3.95)[1]),
                 "#9aa6ae", 1.1, dash="3 3"))
    b.append(txt(P(0.45, 2.705)[0], P(0.45, 4.38)[1], "y = 3eˣ − 2", 15, italic=False))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0.62, 3.456)[0], P(0.62, 3.456)[1], P(0.62, 1.05)[0], P(0.62, 1.05)[1]),
                 "#9aa6ae", 1.1, dash="3 3"))
    b.append(txt(P(0.62, 3.456)[0], P(0.62, 0.62)[1], "y = e²ˣ", 15, italic=False))
    b.append(txt(P(l2, 4)[0] + 26, P(l2, 4)[1] + 2, "P", 19))
    b.append(dot(P(l2, 4)[0], P(l2, 4)[1], 3.2))
    save("fig-y12-1.svg", "".join(b), W, H)


fig_q15()
fig_q20()
fig_j2()
fig_y6()
fig_y8()
fig_y12()