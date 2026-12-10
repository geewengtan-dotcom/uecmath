# -*- coding: utf-8 -*-
"""试卷一 Q7 示意图：倾斜电线杆 + 观测者"""
import math, os

FONT = "KaTeX_Math, 'Times New Roman', serif"
INK = "#111"
AXIS = "#555"


def head(w, h):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
            '<rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h))


def path(d, stroke=INK, sw=2.2, fill="none", dash=None):
    s = '<path d="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"' % (d, fill, stroke, sw)
    if dash:
        s += ' stroke-dasharray="%s"' % dash
    return s + "/>"


def txt(x, y, s, size=19, anchor="middle", color=INK, italic=False):
    st = 'font-style="italic"' if italic else ''
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" fill="%s" text-anchor="%s" %s '
            'stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round">%s</text>'
            % (x, y, FONT, size, color, anchor, st, s))


def arc(cx, cy, r, a1, a2, sw=1.4):
    """a1,a2 以度为单位，数学角（逆时针，0° 指向右）"""
    x1 = cx + r * math.cos(math.radians(a1)); y1 = cy - r * math.sin(math.radians(a1))
    x2 = cx + r * math.cos(math.radians(a2)); y2 = cy - r * math.sin(math.radians(a2))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    return path("M%.1f %.1f A%.1f %.1f 0 %d %d %.1f %.1f" % (x1, y1, r, r, large, sweep, x2, y2), AXIS, sw)


W, H = 560, 430
GY = 360.0
O = (60.0, GY)
F = (172.0, GY)
L = 252.0
car = 80.7  # 杆与地面夹角（示意）
T = (F[0] - L * math.cos(math.radians(car)), F[1] - L * math.sin(math.radians(car)))

o = []
# 地面
o.append(path("M30 %.1f L530 %.1f" % (GY, GY), INK, 2.0))
# 观测者到杆顶的视线
o.append(path("M%.1f %.1f L%.1f %.1f" % (O[0], O[1], T[0], T[1]), AXIS, 1.6))
# 电线杆
o.append(path("M%.1f %.1f L%.1f %.1f" % (F[0], F[1], T[0], T[1]), INK, 3.0))
# 杆脚与观测者标记
o.append(path("M%.1f %.1f L%.1f %.1f" % (O[0] - 5, O[1] - 12, O[0] + 5, O[1] - 12), INK, 2.0))
o.append(path("M%.1f %.1f L%.1f %.1f" % (F[0], O[1] - 12, F[0], O[1] - 2), INK, 2.0))
# 水平虚线（作 α 的参考）
o.append(path("M%.1f %.1f L%.1f %.1f" % (T[0], T[1], T[0] + 150, T[1]), AXIS, 1.3, dash="6 5"))
# 74° 角弧
o.append(arc(O[0], O[1], 52, 0, 74))
o.append(txt(O[0] + 68, O[1] - 14, "74°", 17))
# α 角弧（杆与水平线之间）
o.append(arc(T[0], T[1], 26, 0, car))
o.append(txt(T[0] + 48, T[1] + 20, "α", 19, "middle", INK, italic=True))
# 标注
o.append(txt((O[0] + F[0]) / 2, GY + 26, "8 m", 18, "middle", INK, italic=True))
o.append(txt(T[0] - 26, T[1] + 116, "18 m", 18, "end", INK, italic=True))

out = r"C:\Users\Owner\.opencode-deepseek\uec-math\assets\papers\2025-chung-hwa-pre\fig-p1q7-1.svg"
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(head(W, H) + "".join(o) + "</svg>")
print("wrote", out)