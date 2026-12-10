# -*- coding: utf-8 -*-
"""培民 2026 六张题图重绘为 SVG（矢量）"""
import math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "papers", "2026-peimin")
FONT = "KaTeX_Math, 'Times New Roman', serif"
INK = "#111"
AXIS = "#555"
SHADE = "#c9d6e3"

def head(w, h):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">\n'
            '<rect x="0" y="0" width="%d" height="%d" fill="#fff" />\n' % (w, h, w, h, w, h))

def path(d, stroke=INK, wd=2.6, fill="none", dash=None):
    s = '<path d="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round"' % (d, fill, stroke, wd)
    if dash:
        s += ' stroke-dasharray="%s"' % dash
    return s + " />\n"

def txt(x, y, s, size=22, fill=INK, anchor="start", italic=False):
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>\n'
            % (x, y, FONT, size, fill, anchor, ' font-style="italic"' if italic else "", s))

def dot(x, y, r=4.2):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" />\n' % (x, y, r, INK)

def arrow(x1, y1, x2, y2, stroke=AXIS, wd=2.0):
    ang = math.atan2(y2 - y1, x2 - x1)
    a = 11
    p1 = (x2 - a * math.cos(ang - 0.42), y2 - a * math.sin(ang - 0.42))
    p2 = (x2 - a * math.cos(ang + 0.42), y2 - a * math.sin(ang + 0.42))
    s = path("M%.1f %.1f L%.1f %.1f" % (x1, y1, x2, y2), stroke, wd)
    s += path("M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (p1[0], p1[1], x2, y2, p2[0], p2[1]),
              stroke, 1.2, fill=stroke)
    return s


# ========== 1. 扇形 PQR 与内切圆（P2 Q2） ==========
def fig_sector():
    W, H = 720, 430
    P = (96.0, 215.0)
    s = 40.0                       # 1 单位 40px；扇形半径 6，内切圆 2，PO=4
    R = 6 * s
    r = 2 * s
    O = (P[0] + 4 * s, P[1])
    Q = (P[0] + R * math.cos(math.radians(30)), P[1] - R * math.sin(math.radians(30)))
    Rp = (Q[0], 2 * P[1] - Q[1])
    T = (P[0] + R, P[1])
    d = math.sqrt((4 * s) ** 2 - r ** 2)
    A = (P[0] + d * math.cos(math.radians(30)), P[1] - d * math.sin(math.radians(30)))
    B = (A[0], 2 * P[1] - A[1])

    out = head(W, H)
    up = ("M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f Z"
          % (A[0], A[1], Q[0], Q[1], R, R, T[0], T[1], r, r, A[0], A[1]))
    dn = ("M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f Z"
          % (B[0], B[1], Rp[0], Rp[1], R, R, T[0], T[1], r, r, B[0], B[1]))
    out += path(up, INK, 2.2, fill=SHADE)
    out += path(dn, INK, 2.2, fill=SHADE)
    out += path("M%.1f %.1f L%.1f %.1f" % (P[0], P[1], Q[0], Q[1]), INK, 2.4)
    out += path("M%.1f %.1f L%.1f %.1f" % (P[0], P[1], Rp[0], Rp[1]), INK, 2.4)
    out += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="2.4" />\n' % (O[0], O[1], r, INK)
    # 弧 QR 的另一半（补满扇形外沿，避免缺口）
    out += path("M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" % (Q[0], Q[1], R, R, Rp[0], Rp[1]), INK, 2.4)
    # 角平分线 + 半径虚线
    out += path("M%.1f %.1f L%.1f %.1f" % (P[0], P[1], O[0] + r, O[1]), INK, 1.3, dash="7 6")
    out += path("M%.1f %.1f L%.1f %.1f" % (O[0], O[1], A[0], A[1]), INK, 1.2, dash="5 4")
    # 点与标签
    for p in (A, B, O, T):
        out += dot(p[0], p[1], 3.0)
    out += txt(P[0] - 30, P[1] + 7, "P")
    out += txt(Q[0] + 4, Q[1] - 10, "Q")
    out += txt(Rp[0] + 4, Rp[1] + 22, "R")
    out += txt(O[0] + 8, O[1] + 26, "O")
    out += txt(A[0] - 14, A[1] - 12, "A", anchor="middle")
    out += txt(B[0] - 14, B[1] + 26, "B", anchor="middle")
    # 角度弧与标注（放在楔形外侧，避免压线）
    ax1 = (P[0] + 46 * math.cos(math.radians(30)), P[1] - 46 * math.sin(math.radians(30)))
    ax2 = (ax1[0], 2 * P[1] - ax1[1])
    out += path("M%.1f %.1f A46 46 0 0 1 %.1f %.1f" % (ax1[0], ax1[1], ax2[0], ax2[1]), INK, 1.3)
    out += txt(P[0] - 8, P[1] + 62, "60°", size=18, anchor="end")
    out += txt((O[0] + A[0]) / 2 + 10, (O[1] + A[1]) / 2 - 4, "2", size=17)
    out += "</svg>\n"
    open(os.path.join(OUT, "fig-p2q2-1.svg"), "w", encoding="utf-8").write(out)


# ========== 2. 线性规划可行域 R（P2 Q7(c)） ==========
def fig_feasible():
    W, H = 520, 440
    ox, oy, s = 190.0, 360.0, 66.0
    X = lambda x: ox + x * s
    Y = lambda y: oy - y * s
    out = head(W, H)
    out += arrow(X(-1.7), oy, X(4.3), oy)
    out += arrow(ox, Y(-1.2), ox, Y(3.6))
    # 可行域三角形
    out += path("M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (X(-1), Y(0), X(3), Y(0), X(0), Y(2)),
                INK, 2.2, fill=SHADE)
    # 2x+3y=6（虚线）
    out += path("M%.1f %.1f L%.1f %.1f" % (X(-1.1), Y((6 - 2 * -1.1) / 3), X(3.6), Y((6 - 2 * 3.6) / 3)),
                INK, 2.4, dash="9 7")
    # 2x-y+2=0（实线）
    out += path("M%.1f %.1f L%.1f %.1f" % (X(-1.45), Y(2 * -1.45 + 2), X(1.1), Y(2 * 1.1 + 2)), INK, 2.4)
    for x in (-1, 1, 2, 3, 4):
        out += path("M%.1f %.1f L%.1f %.1f" % (X(x), oy - 5, X(x), oy + 5), AXIS, 1.4)
        out += txt(X(x), oy + 27, str(x), size=17, anchor="middle", fill=AXIS)
    for y in (1, 2, 3):
        out += path("M%.1f %.1f L%.1f %.1f" % (ox - 5, Y(y), ox + 5, Y(y)), AXIS, 1.4)
        out += txt(ox - 13, Y(y) + 6, str(y), size=17, anchor="end", fill=AXIS)
    out += txt(ox - 14, oy + 27, "O", size=19, anchor="end")
    out += txt(X(4.3) - 2, oy - 13, "x", size=21, italic=True)
    out += txt(ox + 12, Y(3.6) + 8, "y", size=21, italic=True)
    # 关键点与标注（避开坐标轴）
    out += dot(X(-1), Y(0), 3.4); out += txt(X(-1) - 4, Y(0) + 40, "(−1, 0)", size=18, anchor="middle")
    out += dot(X(3), Y(0), 3.4); out += txt(X(3) - 4, Y(0) + 46, "(3, 0)", size=18, anchor="middle")
    out += dot(X(0), Y(2), 3.4); out += txt(X(0) + 18, Y(2) - 14, "(0, 2)", size=18)
    out += txt(X(0.95), Y(0.7), "R", size=24, italic=True)
    out += "</svg>\n"
    open(os.path.join(OUT, "fig-p2q7c-1.svg"), "w", encoding="utf-8").write(out)


# ========== 3. 方位角三角形（P2 Q8） ==========
def fig_bearing():
    W, H = 640, 470
    s = 58.0
    A = (180.0, 250.0)
    B = (A[0] + 4 * s * math.sin(math.radians(120)), A[1] - 4 * s * math.cos(math.radians(120)))
    C = (B[0] + 5 * s * math.sin(math.radians(340)), B[1] - 5 * s * math.cos(math.radians(340)))
    out = head(W, H)
    out += arrow(78, 330, 78, 130, INK, 2.0)
    out += txt(78, 118, "N", size=20, anchor="middle")
    out += path("M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (A[0], A[1], B[0], B[1], C[0], C[1]), INK, 2.6)
    for p, lab, dx, dy in [(A, "A", -26, 4), (B, "B", 4, 26), (C, "C", 6, -12)]:
        out += dot(p[0], p[1], 3.4)
        out += txt(p[0] + dx, p[1] + dy, lab)
    mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    out += txt(mx - 54, my + 18, "4 km", size=19)
    mx, my = (B[0] + C[0]) / 2, (B[1] + C[1]) / 2
    out += txt(mx + 12, my + 4, "5 km", size=19)
    out += "</svg>\n"
    open(os.path.join(OUT, "fig-p2q8-1.svg"), "w", encoding="utf-8").write(out)


# ========== 4. 风筝形 ABCD（P2 Q9） ==========
def fig_kite():
    W, H = 500, 520
    ox, oy, s = 62.0, 470.0, 58.0
    X = lambda x: ox + x * s
    Y = lambda y: oy - y * s
    A = (X(6), Y(1)); B = (X(2.7), Y(0)); C = (X(1), Y(3)); D = (X(5.5), Y(7)); M = (X(3.5), Y(2))
    out = head(W, H)
    out += arrow(X(-0.5), oy, X(7.3), oy)
    out += arrow(ox, Y(-0.6), ox, Y(7.8))
    out += path("M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" % (A[0], A[1], B[0], B[1], C[0], C[1], D[0], D[1]),
                INK, 2.5)
    out += path("M%.1f %.1f L%.1f %.1f" % (A[0], A[1], C[0], C[1]), INK, 1.5, dash="7 6")
    out += path("M%.1f %.1f L%.1f %.1f" % (B[0], B[1], D[0], D[1]), INK, 1.5, dash="7 6")
    for p, lab, dx, dy in [(A, "A", 6, 24), (B, "B", -16, 30), (C, "C", -26, 6), (D, "D", 6, -8), (M, "M", -26, -6)]:
        out += txt(p[0] + dx, p[1] + dy, lab, size=21)
    out += dot(M[0], M[1], 3.2)
    out += txt(ox - 16, oy + 26, "O", size=19, anchor="end")
    out += txt(X(7.3) - 2, oy - 12, "x", size=21, italic=True)
    out += txt(ox + 12, Y(7.8) + 8, "y", size=21, italic=True)
    out += "</svg>\n"
    open(os.path.join(OUT, "fig-p2q9-1.svg"), "w", encoding="utf-8").write(out)


# ========== 5. 半球 + 圆柱（P2 Q10） ==========
def fig_solid():
    W, H = 420, 590
    cx = 210.0
    R = 92.0
    ry = 26.0
    top = 200.0
    bot = 510.0
    out = head(W, H)
    out += path("M%.1f %.1f L%.1f %.1f" % (cx - R, top, cx - R, bot), INK, 2.5)
    out += path("M%.1f %.1f L%.1f %.1f" % (cx + R, top, cx + R, bot), INK, 2.5)
    out += path("M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" % (cx - R, bot, R, ry, cx + R, bot), INK, 2.2, dash="9 7")
    out += path("M%.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f" % (cx - R, bot, R, ry, cx + R, bot), INK, 2.5)
    out += path("M%.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f" % (cx - R, top, R, ry, cx + R, top), INK, 1.9, dash="9 7")
    out += path("M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" % (cx - R, top, R, R, cx + R, top), INK, 2.6)
    out += path("M%.1f %.1f L%.1f %.1f" % (cx, top - 8, cx + R - 4, top - 8), INK, 1.5)
    out += txt(cx + R - 44, top - 18, "r", size=22, italic=True)
    out += "</svg>\n"
    open(os.path.join(OUT, "fig-p2q10-1.svg"), "w", encoding="utf-8").write(out)


# ========== 6. y=e^{2x} 与 y=3e^x-2（P2 Q12） ==========
def fig_exp():
    W, H = 540, 500
    ox, oy = 110.0, 440.0
    sx, sy = 250.0, 86.0
    X = lambda x: ox + x * sx
    Y = lambda y: oy - y * sy
    out = head(W, H)
    out += arrow(ox, oy, X(1.42), oy)
    out += arrow(ox, oy, ox, Y(4.85))
    ln2 = math.log(2)
    n = 60
    top = [(X(ln2 * i / n), Y(3 * math.exp(ln2 * i / n) - 2)) for i in range(n + 1)]
    btm = [(X(ln2 * i / n), Y(math.exp(2 * ln2 * i / n))) for i in range(n, -1, -1)]
    out += path("M" + " L".join("%.1f %.1f" % p for p in top + btm) + " Z", INK, 2.0, fill=SHADE)
    for f in (lambda x: 3 * math.exp(x) - 2, lambda x: math.exp(2 * x)):
        pts = [(X(0.0 + 1.30 * i / 90), Y(f(0.0 + 1.30 * i / 90))) for i in range(91)]
        pts = [p for p in pts if p[1] > 16]
        out += path("M" + " L".join("%.1f %.1f" % p for p in pts), INK, 2.6)
    out += dot(X(0), Y(1), 4.0)
    out += dot(X(ln2), Y(4), 4.0)
    out += txt(X(0) - 20, Y(1) + 7, "1", size=19, anchor="end")
    out += txt(X(ln2) + 12, Y(4) + 2, "P", size=21)
    out += txt(X(0.03), Y(2.50), "y = 3eˣ − 2", size=17)
    out += txt(X(0.06), Y(0.68), "y = e²ˣ", size=17)
    out += txt(X(1.42) - 4, oy - 13, "x", size=21, italic=True)
    out += txt(ox + 14, Y(4.85) + 8, "y", size=21, italic=True)
    out += "</svg>\n"
    open(os.path.join(OUT, "fig-p2q12-1.svg"), "w", encoding="utf-8").write(out)


fig_sector()
fig_feasible()
fig_bearing()
fig_kite()
fig_solid()
fig_exp()
print("6 svg written to", OUT)