# -*- coding: utf-8 -*-
"""2023 美里培民 毕业考：4 张题图（SVG 文本只用 Unicode，绝不写 $...$）"""
import math, os

FONT = "KaTeX_Math, 'Times New Roman', serif"
INK = "#111"
AXIS = "#555"
SHADE = "#c9d6e3"
OUT = r"C:\Users\Owner\.opencode-deepseek\uec-math\assets\papers\2023-peimin"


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


def save(name, body, w, h):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(head(w, h) + body + "</svg>")
    print(p)


def arcpts(cx, cy, r, a1, a2, n=60):
    """角度由「自正下方量起、顺时针为正」给定，屏幕坐标 y 向下"""
    out = []
    for i in range(n + 1):
        a = math.radians(a1 + (a2 - a1) * i / n)
        out.append((cx + r * math.sin(a), cy + r * math.cos(a)))
    return out


# ---------------------------------------------------------------- 图1  P1 Q8
def fig_p1q8():
    W, H = 460, 400
    O = (230.0, 60.0)
    R, r = 240.0, 120.0          # 20cm / 10cm
    half = 18.0                  # 半角，共 36°
    b = []
    outer = arcpts(O[0], O[1], R, -half, half)
    inner = arcpts(O[0], O[1], r, half, -half)
    region = outer + inner
    b.append(poly(region, "none", 0, fill=SHADE))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (O + outer[0]), INK, 2.2))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (O + outer[-1]), INK, 2.2))
    b.append(poly(outer, INK, 2.6))
    b.append(poly(inner, INK, 2.6))
    a1 = (O[0] + r * math.sin(math.radians(-half)), O[1] + r * math.cos(math.radians(-half)))
    a2 = (O[0] + r * math.sin(math.radians(half)), O[1] + r * math.cos(math.radians(half)))
    b.append(txt(a1[0] - 16, a1[1] + 6, "C", 20))
    b.append(txt(a2[0] + 16, a2[1] + 6, "D", 20))
    b.append(txt(outer[0][0] - 18, outer[0][1] - 4, "A", 20))
    b.append(txt(outer[-1][0] + 18, outer[-1][1] - 4, "B", 20))
    b.append(txt(O[0], O[1] - 14, "O", 20))
    b.append(txt((a1[0] + outer[0][0]) / 2 - 44, (a1[1] + outer[0][1]) / 2 - 6, "10 cm", 16, italic=False))
    b.append(txt((a2[0] + outer[-1][0]) / 2 + 46, (a2[1] + outer[-1][1]) / 2 - 6, "20 cm", 16, italic=False))
    save("fig-p1q8-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 图2  P1 Q18
def fig_p1q18():
    W, H = 470, 490
    sx, sy = 52.0, 26.0
    ox, oy = 150.0, 250.0
    px = lambda x: ox + sx * x
    py = lambda y: oy - sy * y

    def f(x):
        return -(27.0 / 32.0) * (x - 3) * (x + 1)

    def L(x):
        return 2 * x - 6

    b = []
    # 阴影（曲线与直线之间，x 从 −1 到 3）
    xs = [(-1) + 4.0 * i / 80 for i in range(81)]
    region = [(px(x), py(f(x))) for x in xs] + [(px(x), py(L(x))) for x in reversed(xs)]
    b.append(poly(region, "none", 0, fill=SHADE))
    # 坐标轴
    b.append(arrow(px(-2.1), py(0), px(4.5), py(0)))
    b.append(arrow(px(0), py(-8.9), px(0), py(4.6)))
    b.append(txt(px(-2.1) - 4, py(0) + 20, "x", 18, "end"))
    b.append(txt(px(0) + 22, py(4.6) + 12, "y", 18, "start"))
    # 曲线
    xc = [-1.4 + 5.6 * i / 120 for i in range(121)]
    b.append(poly([(px(x), py(f(x))) for x in xc], INK, 2.6))
    # 直线
    b.append(path("M%.1f %.1f L%.1f %.1f" % (px(-1.25), py(L(-1.25)), px(4.2), py(L(4.2))), INK, 2.2))
    # x = −1 虚线
    b.append(path("M%.1f %.1f L%.1f %.1f" % (px(-1), py(f(-1)), px(-1), py(L(-1))), AXIS, 1.8, dash="6 5"))
    b.append(txt(px(-1) - 8, py(0) - 8, "−1", 17, "end", italic=False))
    b.append(txt(px(3) + 6, py(0) - 8, "3", 17, "start", italic=False))
    b.append(txt(px(3.55), py(L(3.8)) - 6, "2x − y = 6", 16, "start", italic=False))
    b.append(txt(px(1.05), py(f(1.05)) - 12, "y = f(x)", 17, "start"))
    save("fig-p1q18-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 图3  试卷二 甲2
def fig_p2j2():
    W, H = 480, 440
    P = (70.0, 350.0)
    Q = (300.0, 350.0)           # PQ = 5 cm
    d = (118.0, -56.0)           # 3 cm 的深度方向
    S = (P[0] + d[0], P[1] + d[1])
    R = (Q[0] + d[0], Q[1] + d[1])
    hv = (0.0, -186.0)           # 4 cm 的高
    A = (P[0] + hv[0], P[1] + hv[1])
    B = (Q[0] + hv[0], Q[1] + hv[1])
    C = (R[0] + hv[0], R[1] + hv[1])
    D = (S[0] + hv[0], S[1] + hv[1])
    T = (P[0] + 0.4 * (Q[0] - P[0]), P[1])
    b = []
    # 可见棱
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P + Q), INK, 2.2))     # PQ 前下
    b.append(path("M%.1f %.1f L%.1f %.1f" % (Q + R), INK, 2.2))     # QR 右下
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P + A), INK, 2.2))     # PA
    b.append(path("M%.1f %.1f L%.1f %.1f" % (Q + B), INK, 2.2))     # QB
    b.append(path("M%.1f %.1f L%.1f %.1f" % (R + C), INK, 2.2))     # RC
    b.append(poly([A, B, C, D], INK, 2.2))                          # 顶面
    # 隐藏棱（虚线）
    b.append(path("M%.1f %.1f L%.1f %.1f" % (S + R), INK, 1.9, dash="7 5"))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (P + S), INK, 1.9, dash="7 5"))
    b.append(path("M%.1f %.1f L%.1f %.1f" % (S + D), INK, 1.9, dash="7 5"))
    # 体对角线式辅助线 DT
    b.append(path("M%.1f %.1f L%.1f %.1f" % (D + T), INK, 1.9, dash="6 4"))
    b.append(txt(A[0] - 17, A[1] - 4, "A", 19))
    b.append(txt(B[0] - 20, B[1] - 6, "B", 19))
    b.append(txt(C[0] + 12, C[1] - 2, "C", 19))
    b.append(txt(D[0] - 4, D[1] - 12, "D", 19))
    b.append(txt(P[0] - 16, P[1] + 10, "P", 19))
    b.append(txt(Q[0] + 12, Q[1] + 12, "Q", 19))
    b.append(txt(R[0] + 14, R[1] + 14, "R", 19))
    b.append(txt(S[0] - 16, S[1] + 6, "S", 19))
    b.append(txt(T[0], T[1] + 26, "T", 19))
    b.append(dot(*T, 3.0))
    b.append(txt((P[0] + T[0]) / 2, P[1] + 24, "2 cm", 15, italic=False))
    b.append(txt((T[0] + Q[0]) / 2, P[1] + 24, "3 cm", 15, italic=False))
    b.append(txt((Q[0] + R[0]) / 2 + 4, (Q[1] + R[1]) / 2 + 26, "3 cm", 15, italic=False))
    b.append(txt(C[0] + 14, (C[1] + R[1]) / 2 + 4, "4 cm", 15, "start", italic=False))
    save("fig-p2j2-1.svg", "".join(b), W, H)


# ---------------------------------------------------------------- 图4  试卷二 乙8
def fig_p2y8():
    W, H = 470, 420
    A = (120.0, 205.0)

    def place(A0, bearing, dist_px):
        a = math.radians(bearing)
        return (A0[0] + dist_px * math.sin(a), A0[1] - dist_px * math.cos(a))

    Bp = place(A, 120, 172)      # 4 km
    Cp = place(Bp, 340, 212)     # 5 km
    b = []
    # 北向线
    b.append(arrow(A[0], A[1] - 58, A[0], A[1] - 116))
    b.append(txt(A[0], A[1] - 126, "N", 19, italic=False))
    # 三角形
    b.append(poly([A, Bp, Cp], INK, 2.4))
    b.append(dot(*A, 3.2)); b.append(dot(*Bp, 3.2)); b.append(dot(*Cp, 3.2))
    b.append(txt(A[0] - 18, A[1] - 4, "A", 20))
    b.append(txt(Bp[0] + 14, Bp[1] + 16, "B", 20))
    b.append(txt(Cp[0] + 14, Cp[1] - 8, "C", 20))
    b.append(txt((A[0] + Bp[0]) / 2 - 8, (A[1] + Bp[1]) / 2 + 18, "4 km", 16, italic=False))
    b.append(txt((Bp[0] + Cp[0]) / 2 + 26, (Bp[1] + Cp[1]) / 2, "5 km", 16, "start", italic=False))
    # 方位角 120°（自 N 顺时针到 AB）
    pts = [(A[0] + 46 * math.sin(math.radians(t)), A[1] - 46 * math.cos(math.radians(t)))
           for t in range(0, 121, 4)]
    b.append(poly(pts, AXIS, 1.5))
    b.append(txt(A[0] + 52, A[1] + 4, "120°", 15, "start", italic=False))
    # 方位角 340°（N 与 BC 之间的小弧）
    pts = [(Bp[0] + 40 * math.sin(math.radians(t)), Bp[1] - 40 * math.cos(math.radians(t)))
           for t in range(320, 361, 4)]
    b.append(poly(pts, AXIS, 1.5))
    b.append(txt(Bp[0] - 34, Bp[1] - 34, "340°", 15, "end", italic=False))
    save("fig-p2y8-1.svg", "".join(b), W, H)


fig_p1q8()
fig_p1q18()
fig_p2j2()
fig_p2y8()