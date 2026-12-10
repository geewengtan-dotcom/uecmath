# -*- coding: utf-8 -*-
"""2023 霹雳育才 毕业考：5 张题图（SVG 文本只用 Unicode，不写 $...$）"""
import math, os

FONT = "KaTeX_Math, 'Times New Roman', serif"
INK = "#111"
AXIS = "#555"
SHADE = "#c9d6e3"
OUT = r"C:\Users\Owner\.opencode-deepseek\uec-math\assets\papers\2023-yukchoi"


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


# ---------------------------------------------------------------- 甲 2 三角形
def fig_j2():
    W, H = 470, 400
    A = (70.0, 340.0)
    B = (300.0, 340.0)
    C = (186.0, 62.0)          # AC 比 AB 长的示意（真实比例 x : x+2）
    b = []
    b.append(poly([A, B, C, A], INK, 2.4))
    b.append(arc(A[0], A[1], 50, 0, 60))
    b.append(txt(136, 300, "60°", 17, italic=False))
    b.append(txt(A[0] - 14, A[1] + 24, "A", 19))
    b.append(txt(B[0] + 14, B[1] + 24, "B", 19))
    b.append(txt(C[0], C[1] - 18, "C", 19))
    b.append(txt((A[0] + B[0]) / 2, A[1] + 34, "x cm", 17, italic=False))
    # AC 标签：沿 AC 中点向外（左上）偏移
    mx, my = (A[0] + C[0]) / 2, (A[1] + C[1]) / 2
    b.append(txt(mx - 58, my - 18, "(x + 2) cm", 16, italic=False))
    # BC 标签：沿 BC 中点向外（右上）偏移
    nx, ny = (B[0] + C[0]) / 2, (B[1] + C[1]) / 2
    b.append(txt(nx + 62, ny - 16, "2√7 cm", 16, italic=False))
    save("fig-j2-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 甲 5 两曲线
def fig_j5():
    W, H = 540, 420
    ox, oy = 140.0, 310.0
    sx, sy = 145.0, 44.0
    ytop = 4.0                       # 纵轴压缩后的上边界

    def P(x, y):
        return (ox + x * sx, oy - y * sy)

    f = lambda x: math.exp(2 * x - 3) - 1
    g = lambda x: (3 - 2 * x) ** 5
    xg = (3 - ytop ** 0.2) / 2       # 五次曲线冲出上边界的横坐标

    b = []
    # 阴影：y 轴 → 指数曲线 → (3/2,0) → 五次曲线 → 上边界
    xs = [1.5 * i / 60 for i in range(61)]
    up = [P(x, min(g(x), ytop)) for x in reversed(xs)]
    down = [P(x, f(x)) for x in xs]
    b.append(poly([P(0, ytop)] + up + down, "none", 0, fill=SHADE))
    # 坐标轴
    b.append(arrow(45, oy, 520, oy))
    b.append(arrow(ox, 400, ox, 60))
    b.append(txt(516, oy - 12, "x", 18))
    b.append(txt(ox - 16, 68, "y", 18))
    b.append(txt(ox - 16, oy + 20, "O", 17, italic=False))
    # 上边界虚线（纵轴截断）
    b.append(path("M%.1f %.1f L%.1f %.1f" % (ox, oy - ytop * sy, 430, oy - ytop * sy), AXIS, 1.2, dash="6 6"))
    # 指数曲线
    e1 = [P(-0.4 + 2.4 * i / 240, f(-0.4 + 2.4 * i / 240)) for i in range(241)]
    b.append(poly(e1, INK, 2.4))
    # 五次曲线（只画看得见的一段，上端加箭头示意继续上升）
    g1 = [P(xg + (2.0 - xg) * i / 200, g(xg + (2.0 - xg) * i / 200)) for i in range(201)]
    b.append(poly(g1, INK, 2.4))
    b.append(dot(*P(1.5, 0)))
    b.append(txt(P(1.5, 0)[0] + 14, oy + 44, "( 3/2 , 0 )", 15, anchor="start", italic=False))
    b.append(txt(P(1.62, 2.1)[0], P(1.62, 2.1)[1], "y = e^(2x−3) − 1", 15, anchor="start", italic=False))
    b.append(txt(P(1.62, -1.5)[0], P(1.62, -1.5)[1], "y = (3 − 2x)⁵", 15, anchor="start", italic=False))
    b.append(txt(P(0.02, ytop + 0.35)[0], P(0.02, ytop + 0.35)[1], "纵轴已压缩", 13, anchor="start", italic=False, color="#777"))
    save("fig-j5-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 乙 8 地球
def fig_y8():
    W, H = 470, 430
    cx, cy, R = 200.0, 245.0, 148.0
    b = []
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" stroke="%s" stroke-width="2.2"/>' % (cx, cy, R, INK))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (cx, cy - R - 26, cx, cy + R + 26), AXIS, 1.6, dash="7 6"))
    b.append(txt(cx + 14, cy - R - 16, "N", 18, italic=False))
    b.append(txt(cx + 14, cy + R + 26, "S", 18, italic=False))
    # 赤道
    b.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="1.8" stroke-dasharray="7 6"/>'
             % (cx, cy, R, R * 0.26, AXIS))
    # 65°N 纬线及其右端点 Q（OQ 与赤道面成 65°）
    lat = math.radians(65)
    rl = R * math.cos(lat)
    ly = cy - R * math.sin(lat)
    b.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="1.8"/>'
             % (cx, ly, rl, rl * 0.30, INK))
    P = (cx - rl, ly)
    Q = (cx + rl, ly)
    b.append(path("M%.1f %.1f L%.1f %.1f" % (cx, cy, Q[0], Q[1]), INK, 1.6))
    b.append(dot(*P))
    b.append(dot(*Q))
    b.append(txt(P[0] - 18, P[1] - 10, "P", 18))
    b.append(txt(Q[0] + 14, Q[1] - 8, "Q", 18))
    b.append(dot(cx, cy, 2.6))
    b.append(txt(cx - 16, cy - 10, "O", 17, italic=False))
    # R 在赤道、Q 的正下方（同一经线）
    Rq = (cx + R * 0.985, cy - R * 0.26 * 0.17)
    b.append(dot(*Rq))
    b.append(txt(Rq[0] + 14, Rq[1] + 18, "R", 18))
    b.append(txt(Rq[0] - 6, Rq[1] + 46, "105°E", 15, anchor="start", italic=False))
    # 125°：在 65°N 纬线所在平面上，从地轴量到 P、Q 两条经线的夹角（经度差）
    r125 = rl * 0.62
    pts = [(cx + r125 * math.cos(math.radians(t)), ly + 0.30 * r125 * math.sin(math.radians(t)))
           for t in range(180, 361, 4)]
    b.append(poly(pts, INK, 1.5))
    # 两端各点一条虚线连到 P、Q，说明量的是这两条经线
    b.append(path("M%.1f %.1f L%.1f %.1f" % (cx + r125 * math.cos(math.radians(180)), ly, P[0], P[1]), AXIS, 1.0, dash="4 4"))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (cx + r125 * math.cos(math.radians(360)), ly, Q[0], Q[1]), AXIS, 1.0, dash="4 4"))
    b.append(txt(cx + 34, ly + 0.30 * r125 + 20, "125°", 15, italic=False))
    # 65°：OQ 与赤道面所成的角
    b.append(arc(cx, cy, 34, 0, 65, 1.5))
    b.append(txt(cx + 52, cy - 16, "65°", 15, italic=False))
    b.append(txt(cx - R - 14, cy + 56, "赤道", 15, italic=False))
    save("fig-y8-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 乙 10(b) 圆
def fig_y10():
    W, H = 470, 430
    ox, oy = 90.0, 330.0
    s = 34.0                          # 每单位像素
    def P(x, y):
        return (ox + x * s, oy - y * s)

    b = []
    b.append(arrow(40, oy, 440, oy))
    b.append(arrow(ox, 400, ox, 40))
    b.append(txt(438, oy - 12, "x", 17))
    b.append(txt(ox - 16, 50, "y", 17))
    b.append(txt(ox - 14, oy + 20, "O", 16, italic=False))
    # 圆：圆心 (4,3) r=5
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="2.2"/>'
             % (P(4, 3)[0], P(4, 3)[1], 5 * s, INK))
    # 直线 L：4x+3y=25
    ends = [P(-0.6, (25 + 0.6 * 4) / 3), P(9.2, (25 - 9.2 * 4) / 3)]
    b.append(poly(ends, INK, 2.0))
    b.append(txt(ends[0][0] + 26, ends[0][1] - 6, "L", 18))
    # OA 虚线
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, 0) + P(8, 6)), AXIS, 1.5, dash="7 5"))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(0, 0) + P(7, -1)), AXIS, 1.4, dash="5 4"))
    b.append(dot(*P(8, 6)))
    b.append(dot(*P(7, -1)))
    b.append(txt(P(8, 6)[0] + 46, P(8, 6)[1] + 2, "A (8, 6)", 16, italic=False))
    b.append(txt(P(7, -1)[0] + 20, P(7, -1)[1] + 22, "B", 18))
    save("fig-y10-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 乙 12(b) 旋转体
def fig_y12():
    W, H = 480, 400
    ox, oy = 110.0, 300.0
    sx = 230.0                          # π/2 的像素宽度
    sy = 190.0
    def P(x, y):
        return (ox + x / (math.pi / 2) * sx, oy - y * sy)

    f = lambda x: 1 - 2 * math.sin(x)
    b = []
    xs = [math.pi / 2 * i / 80 for i in range(49)]
    reg = [P(0, 0)] + [P(x, f(x)) for x in xs] + [P(math.pi / 6, 0)]
    b.append(poly(reg, "none", 0, fill=SHADE))
    b.append(arrow(50, oy, 440, oy))
    b.append(arrow(ox, 370, ox, 50))
    b.append(txt(436, oy - 12, "x", 17))
    b.append(txt(ox - 16, 60, "y", 17))
    b.append(txt(ox - 16, oy + 20, "0", 16, italic=False))
    curve = [P(x, f(x)) for x in [math.pi / 2 * i / 200 for i in range(0, 101)]]
    b.append(poly(curve, INK, 2.4))
    b.append(poly([P(0, 0), P(0, 1)], INK, 2.2))
    b.append(txt(P(0, 1)[0] - 16, P(0, 1)[1] + 6, "1", 16, italic=False))
    b.append(txt(P(math.pi / 6, 0)[0] - 4, oy + 24, "π/6", 15, italic=False))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P(math.pi / 6, 0) + P(math.pi / 6, f(math.pi / 6))), AXIS, 1.2, dash="5 4"))
    b.append(txt(P(0.62, 0.42)[0], P(0.62, 0.42)[1], "y = 1 − 2 sin x", 16, italic=False))
    save("fig-y12-1.svg", "".join(b), W, H)


fig_j2()
fig_j5()
fig_y8()
fig_y10()
fig_y12()