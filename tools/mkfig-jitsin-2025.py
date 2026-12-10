# -*- coding: utf-8 -*-
"""2025 大山脚日新 毕业考：甲2 灯塔示意图、乙12(b) 抛物线与直线围成的区域"""
import io, os, math

OUT = r"C:\Users\Owner\.opencode-deepseek\uec-math\assets\papers\2025-jitsin"
os.makedirs(OUT, exist_ok=True)

FONT = "KaTeX_Math, 'Times New Roman', serif"


def svg(w, h, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
            '<rect width="%d" height="%d" fill="#fff"/>%s</svg>' % (w, h, w, h, w, h, body))


def path(d, stroke="#111", width=1.6, fill="none", dash=None, cap="round"):
    s = '<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="%s"'
    s = s % (d, fill, stroke, width, cap)
    if dash:
        s += ' stroke-dasharray="%s"' % dash
    return s + "/>"


def txt(x, y, s, size=15, anchor="middle", italic=False, fill="#111"):
    st = " font-style=\"italic\"" if italic else ""
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" fill="%s" text-anchor="%s"%s '
            'stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round">%s</text>'
            % (x, y, FONT, size, fill, anchor, st, s))


def poly(pts, stroke="#111", width=1.6, fill="none", closed=True):
    d = "M" + " L".join("%.1f %.1f" % p for p in pts) + (" Z" if closed else "")
    return path(d, stroke, width, fill)


def dot(x, y, r=3.2, fill="#111"):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, y, r, fill)


def arrow(x1, y1, x2, y2, stroke="#111", width=1.4):
    ang = math.atan2(y2 - y1, x2 - x1)
    L = 9
    p1 = (x2 - L * math.cos(ang - 0.35), y2 - L * math.sin(ang - 0.35))
    p2 = (x2 - L * math.cos(ang + 0.35), y2 - L * math.sin(ang + 0.35))
    d = "M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f" % (x2, y2, p1[0], p1[1], p1[0], p1[1], x2, y2)
    return path("M%.1f %.1f L%.1f %.1f" % (x1, y1, x2, y2), stroke, width) + \
        '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], stroke)


def save(name, body):
    with io.open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(body)


# ---------------- 甲2：灯塔与两艘船 ----------------
W, H = 440, 320
b = []
ground = 252
b.append(path("M28 %.1f L412 %.1f" % (ground, ground), "#555", 1.8))
# 灯塔
b.append(poly([(66, ground), (108, ground), (100, 96), (74, 96)], "#111", 1.8, "#eef1f5"))
b.append('<rect x="72" y="72" width="30" height="24" fill="#dbe3ec" stroke="#111" stroke-width="1.6"/>')
b.append(poly([(68, 72), (106, 72), (87, 52)], "#111", 1.6, "#dbe3ec"))
b.append(dot(87, 52, 2.6))
b.append(txt(87, 44, "C", 15))
# 船
def boat(x):
    return (poly([(x - 11, ground - 6), (x + 11, ground - 6), (x + 7, ground + 4), (x - 7, ground + 4)], "#111", 1.5, "#fff")
            + poly([(x, ground - 6), (x, ground - 26), (x + 13, ground - 8)], "#111", 1.3, "#fff"))
xA, xB = 352, 258
b.append(boat(xA))
b.append(boat(xB))
b.append(txt(xB, ground + 24, "B", 16))
b.append(txt(xA, ground + 24, "A", 16))
# 视线
b.append(path("M87 52 L%.1f %.1f" % (xB, ground - 12), "#777", 1.3, dash="5 4"))
b.append(path("M87 52 L%.1f %.1f" % (xA, ground - 12), "#777", 1.3, dash="5 4"))
# 高
b.append(path("M87 52 L87 %.1f" % (ground - 2), "#999", 1.2, dash="4 4"))
b.append(txt(76, 150, "h", 15, "end", italic=True))
# 角度
b.append(txt(xB - 26, ground - 34, "80°", 14, "end"))
b.append(txt(xA - 26, ground - 34, "65°", 14, "end"))
# 距离
ym = ground + 44
b.append(arrow(xB, ym, xA, ym, "#111", 1.2))
b.append(arrow(xA, ym, xB, ym, "#111", 1.2))
b.append(txt((xA + xB) / 2, ym - 6, "120 m", 14))
b.append(path("M%.1f %.1f L%.1f %.1f" % (xB, ground + 8, xB, ym + 5), "#999", 1, dash="3 3"))
b.append(path("M%.1f %.1f L%.1f %.1f" % (xA, ground + 8, xA, ym + 5), "#999", 1, dash="3 3"))
b.append(txt(87, ground + 20, "O", 14))
save("fig-j2-1.svg", svg(W, H, "".join(b)))

# ---------------- 乙12(b)：y = x 与 x² = 4y ----------------
W, H = 430, 330
ox, oy, s = 104, 300, 44.0
b = []


def px(x):
    return ox + s * x


def py(y):
    return oy - s * y


b.append(arrow(ox - 30, oy, W - 26, oy, "#555", 1.8))
b.append(arrow(ox, oy + 18, ox, 22, "#555", 1.8))
b.append(txt(W - 16, oy - 10, "x", 16, "middle", True))
b.append(txt(ox - 12, 26, "y", 16, "middle", True))
b.append(txt(ox - 14, oy + 18, "O", 14))

# 阴影区域（0 ≤ x ≤ 4，抛物线到直线）
left, right = 0.0, 4.0
N = 80
para = [(px(left + (right - left) * i / N), py((left + (right - left) * i / N) ** 2 / 4)) for i in range(N + 1)]
line_back = [(px(right - (right - left) * i / N), py(right - (right - left) * i / N)) for i in range(N + 1)]
b.append(poly(para + line_back, "none", 0, "#c9d6e3"))

# 抛物线 x² = 4y
pts = []
for i in range(141):
    x = -1.3 + (5.25 + 1.3) * i / 140
    y = x * x / 4
    if py(y) < 18:
        break
    pts.append((px(x), py(y)))
b.append(path("M" + " L".join("%.1f %.1f" % p for p in pts), "#111", 2.2))
# 直线 y = x
b.append(path("M%.1f %.1f L%.1f %.1f" % (px(-0.55), py(-0.55), px(5.25), py(5.25)), "#111", 1.8))

# 交点 P
b.append(dot(px(4), py(4)))
b.append(txt(px(4) + 16, py(4) - 6, "P", 15))
b.append(path("M%.1f %.1f L%.1f %.1f" % (px(4), py(4), px(4), oy), "#999", 1, dash="3 3"))
b.append(path("M%.1f %.1f L%.1f %.1f" % (px(4), py(4), ox, py(4)), "#999", 1, dash="3 3"))

b.append(txt(px(2.1), py(5.55), "x² = 4y", 14, "middle"))
b.append(txt(px(4.18), py(3.45), "y = x", 14, "start"))
b.append(txt(px(4), oy + 18, "4", 13))
save("fig-y12-1.svg", svg(W, H, "".join(b)))
print("wrote 2 svgs")