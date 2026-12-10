# -*- coding: utf-8 -*-
"""2023 尊孔 题图：长方立体、风筝、三圆、圆柱、椭圆。"""
import os, math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2023-chungkwo")
FONT = "KaTeX_Math, 'Times New Roman', serif"
LAB = "SimSun, 'Songti SC', serif"


def write(name, W, H, body):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
           'role="img"><rect width="%d" height="%d" fill="#fff"/>' % (W, H, W, H, W, H)
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)
    print("wrote", name)


def L(x1, y1, x2, y2, w=1.7, dash=None, color="#111"):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>'
            % (x1, y1, x2, y2, color, w, d))


def T(x, y, s, size=14, anchor="middle", italic=False, lab=False):
    f = LAB if lab else FONT
    it = ' font-style="italic"' if italic else ""
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" text-anchor="%s"%s fill="#111">%s</text>'
            % (x, y, f, size, anchor, it, s))


def path(pts, w=1.7, dash=None, color="#111", fill="none"):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    p = "M" + " L".join("%.1f,%.1f" % q for q in pts)
    return ('<path d="%s" fill="%s" stroke="%s" stroke-width="%.1f"%s stroke-linejoin="round"/>'
            % (p, fill, color, w, d))


# ---------- 图 1：三个长方形构成的立体 ----------
ex, ey, ez = (30.0, -5.5), (13.0, -12.5), (0.0, -7.5)
A = (78.0, 252.0)


def P(x, y, z):
    return (A[0] + x * ex[0] + y * ey[0] + z * ez[0],
            A[1] + x * ex[1] + y * ey[1] + z * ez[1])


pA, pB, pC, pD = P(0, 0, 0), P(3, 0, 0), P(3, 5, 0), P(0, 5, 0)
pE, pF, pG, pH = P(0, 0, 4), P(3, 0, 4), P(3, 5, 8), P(0, 5, 8)
b = []
b.append(path([pA, pB, pC, pD], fill="#f7f9fb"))
b.append(path([pB, pC, pG, pF], fill="#eef2f6"))
b.append(path([pA, pB, pF, pE], fill="#f2f5f8"))
b.append(path([pC, pD, pH, pG], fill="#e9edf2"))
for s, e in [(pA, pB), (pB, pC), (pA, pE), (pB, pF), (pC, pG),
             (pE, pF), (pF, pG), (pG, pH)]:
    b.append(L(s[0], s[1], e[0], e[1]))
for s, e in [(pA, pD), (pD, pC), (pD, pH)]:
    b.append(L(s[0], s[1], e[0], e[1], 1.3, "6 4"))
for p, dx, dy, an in [(pA, -12, 12, "end"), (pB, 0, 16, "middle"), (pC, 12, 8, "start"),
                      (pD, -12, 6, "end"), (pE, -13, -4, "end"), (pF, 6, 12, "middle"),
                      (pG, 12, 0, "start"), (pH, -6, -10, "end")]:
    b.append(T(p[0] + dx, p[1] + dy, {pA: "A", pB: "B", pC: "C", pD: "D",
                                       pE: "E", pF: "F", pG: "G", pH: "H"}[p], 13, an, True))
b.append(T((pA[0] + pB[0]) / 2 - 6, (pA[1] + pB[1]) / 2 + 18, "3 cm", 11))
b.append(T((pA[0] + pE[0]) / 2 - 20, (pA[1] + pE[1]) / 2, "4 cm", 11))
b.append(T((pB[0] + pC[0]) / 2 + 26, (pB[1] + pC[1]) / 2 + 8, "5 cm", 11, "start"))
b.append(T((pC[0] + pG[0]) / 2 + 26, (pC[1] + pG[1]) / 2, "8 cm", 11, "start"))
write("fig-q1.svg", 320, 300, b)

# ---------- 图 2：风筝 PQRS ----------
SX, SY, OX, OY = 24.0, 18.0, 60.0, 320.0


def pt(x, y):
    return (OX + SX * x, OY - SY * y)


b = []
b.append(L(*pt(0, 0), *pt(9.2, 0), 1.2))
b.append(L(*pt(0, 0), *pt(0, 9.6), 1.2))
b.append('<path d="M%.1f,%.1f l-9,4 l0,-8 z" fill="#111"/>' % pt(0, 0))
b.append('<path d="M%.1f,%.1f l4,-9 l-8,0 z" fill="#111"/>' % pt(0, 9.6))
b.append(T(*pt(9.25, -0.55), s="x", size=14, italic=True))
b.append(T(*pt(-0.42, 9.5), s="y", size=14, italic=True))
b.append(T(*pt(-0.35, -0.5), s="O", size=12, lab=True))
Pp, R, Q, S = pt(2, 3), pt(7, 2), pt(4, 0), pt(5.75, 8.75)
M = pt(4.5, 2.5)
b.append(path([Pp, Q, R, S], w=1.8))
b.append(L(*Pp, *R, 1.2, "5 3", "#555"))
b.append(L(*Q, *S, 1.8))
b.append('<circle cx="%.1f" cy="%.1f" r="2.6" fill="#111"/>' % M)
b.append(T(Pp[0] - 8, Pp[1] + 16, "P(2, 3)", 11, "end"))
b.append(T(R[0] + 6, R[1] + 4, "R(7, 2)", 11, "start"))
b.append(T(Q[0] - 4, Q[1] + 18, "Q", 12, "middle", True))
b.append(T(S[0] + 8, S[1] + 4, "S", 12, "start", True))
b.append(T(M[0] + 4, M[1] + 16, "M", 12, "start", True))
for _p in (Pp, Q, R):
    b.append('<circle cx="%.1f" cy="%.1f" r="2.2" fill="#111"/>' % _p)
b.append(T(*pt(6.9, 6.4), s="y = 5x &#8722; 20", size=11))
write("fig-q5.svg", 300, 360, b)

# ---------- 图 3：三圆与三角形（阴影 = 三角形减去三个扇形） ----------
S = 26.0
Ox, Oy = 12 + 4.0 * S, 12 + 7.95 * S


def w(x, y):
    return (Ox + S * x, Oy - S * y)


Bp, Cp, Ap = w(0, 0), w(6, 0), w(5, math.sqrt(24))
rA, rB, rC = 3 * S, 4 * S, 2 * S
Ep = w(5 - 15 / 7.0, math.sqrt(24) * (1 - 3 / 7.0))
Fp = w(5 + 3 * 0.2, math.sqrt(24) * (1 - 0.6))
Gp = w(4, 0)


def inside(p, a, b, c):
    def s(p1, p2, p3):
        return (p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1])
    d1, d2, d3 = s(p, a, b), s(p, b, c), s(p, c, a)
    neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
    pos = (d1 > 0) or (d2 > 0) or (d3 > 0)
    return not (neg and pos)


CIRC = [(Ap, rA), (Bp, rB), (Cp, rC)]


def ok(mid, own):
    if not inside(mid, Ap, Bp, Cp):
        return False
    for (c, r) in CIRC:
        if c is own:
            continue
        if math.hypot(mid[0] - c[0], mid[1] - c[1]) < r - 0.5:
            return False
    return True


def arcpts(c, r, p, q, n=48):
    a0 = math.atan2(p[1] - c[1], p[0] - c[0])
    a1 = math.atan2(q[1] - c[1], q[0] - c[0])
    base = a1 - a0
    while base > math.pi:
        base -= 2 * math.pi
    while base < -math.pi:
        base += 2 * math.pi
    best = None
    for d in (base, base - math.copysign(2 * math.pi, base), base + math.copysign(2 * math.pi, base)):
        mid = a0 + d / 2
        m = (c[0] + r * math.cos(mid), c[1] + r * math.sin(mid))
        if ok(m, c):
            best = d
            break
    if best is None:
        best = base
    print("arc dir", c, round(best, 3))
    return ["%.1f,%.1f" % (c[0] + r * math.cos(a0 + best * i / n),
                           c[1] + r * math.sin(a0 + best * i / n)) for i in range(n + 1)]


b = []
sh = arcpts(Ap, rA, Ep, Fp) + arcpts(Cp, rC, Fp, Gp) + arcpts(Bp, rB, Gp, Ep)
b.append('<polygon points="%s" fill="#cfd6de" stroke="#111" stroke-width="1.2"/>' % " ".join(sh))
b.append(path([Ap, Bp, Cp], w=1.7))
for (c, r) in [(Ap, rA), (Bp, rB), (Cp, rC)]:
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#111" stroke-width="1.6"/>'
             % (c[0], c[1], r))
for p, s, d in [(Ep, "E", (-10, -8)), (Fp, "F", (10, -4)), (Gp, "G", (-6, 18))]:
    b.append('<circle cx="%.1f" cy="%.1f" r="2.4" fill="#111"/>' % (p[0], p[1]))
    b.append(T(p[0] + d[0], p[1] + d[1], s, 12, "end" if d[0] < 0 else "start"))
b.append(T(Ap[0] + 10, Ap[1] - 10, "A", 13, "start", True))
b.append(T(Bp[0] - 12, Bp[1] + 6, "B", 13, "end", True))
b.append(T(Cp[0] + 12, Cp[1] + 8, "C", 13, "start", True))
b.append(T((Bp[0] + Ap[0]) / 2 - 26, (Bp[1] + Ap[1]) / 2 - 4, "7 cm", 10, "end"))
b.append(T((Ap[0] + Cp[0]) / 2 + 26, (Ap[1] + Cp[1]) / 2 - 12, "5 cm", 10, "start"))
b.append(T((Bp[0] + Cp[0]) / 2, Bp[1] + 24, "6 cm", 10))
write("fig-q9.svg", 340, 340, b)

# ---------- 图 4：圆柱水箱 ----------
b = []
cx, top, bot, r = 150.0, 60.0, 190.0, 55.0
b.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="14" fill="none" stroke="#111" stroke-width="1.7"/>'
         % (cx, top, r))
b.append(L(cx - r, top, cx - r, bot))
b.append(L(cx + r, top, cx + r, bot))
b.append('<path d="M%.1f,%.1f A %.1f,14 0 0 0 %.1f,%.1f" fill="none" stroke="#111" stroke-width="1.7"/>'
         % (cx - r, bot, r, cx + r, bot))
b.append('<path d="M%.1f,%.1f A %.1f,14 0 0 1 %.1f,%.1f" fill="none" stroke="#111" stroke-width="1.2" stroke-dasharray="6 4"/>'
         % (cx - r, bot, r, cx + r, bot))
b.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="14" fill="#eef2f6" stroke="#111" stroke-width="1.2"/>'
         % (cx, 120.0, r))
b.append(T(cx, top - 22, "20 cm", 12))
b.append(L(cx + r + 26, top, cx + r + 26, 120.0, 1.2))
b.append('<path d="M%.1f,%.1f l4,8 l-8,0 z" fill="#111"/>' % (cx + r + 26, 120.0))
b.append(L(cx + r + 26, 120.0, cx + r + 26, top, 1.2)); b.append("<path d=\"M%.1f,%.1f l4,8 l-8,0 z\" fill=\"#111\"/>" % (cx + r + 26, top)); b.append(T(cx + r + 38, (top + 120.0) / 2 + 4, "h cm", 12, "start"))
write("fig-q11.svg", 300, 250, b)

# ---------- 图 5：椭圆 ----------
SX, SY, OX, OY = 34.0, 42.0, 175.0, 150.0


def q(x, y):
    return (OX + SX * x, OY - SY * y)


b = []
b.append(L(*q(-4.9, 0), *q(4.9, 0), 1.2))
b.append(L(*q(0, -2.5), *q(0, 2.6), 1.2))
b.append(T(*q(4.55, -0.55), s="x", size=14, italic=True))
b.append(T(*q(-0.45, 2.5), s="y", size=14, italic=True))
b.append(T(*q(-0.3, -0.4), s="O", size=12, lab=True))
pp = []
for i in range(61):
    x = 4 * i / 60
    pp.append("%.1f,%.1f" % q(x, math.sqrt((16 - x * x) / 4)))
pp.append("%.1f,%.1f" % q(0, 0))
b.append('<polygon points="%s" fill="#cfd6de" stroke="none"/>' % " ".join(pp))
b.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="#111" stroke-width="1.8"/>'
         % (OX, OY, 4 * SX, 2 * SY))
b.append(T(*q(1.9, 1.78), s="x&#178; + 4y&#178; = 16", size=12))
b.append(T(*q(4.35, -0.5), s="4", size=11))
b.append(T(*q(-0.3, 2.05), s="2", size=11))
write("fig-q12.svg", 360, 300, b)








