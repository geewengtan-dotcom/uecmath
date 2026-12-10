# -*- coding: utf-8 -*-
"""2024-pei-chun-II 图 2：y=2e^{-x} 与 x 轴、y 轴、x=-2 围成的阴影（绕 y=-1 旋转）。"""
import os, math

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "papers", "2024-pei-chun-II")
FONT = "KaTeX_Math, 'Times New Roman', serif"
W, H = 440, 480
UX, OX, OY, UY = 100.0, 60.0 - 100.0 * (-2.0), 400.0, 22.0


def X(x):
    return OX + UX * x


def Y(y):
    return OY - UY * y


b = ['<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]

# 阴影区域：曲线下方、x 轴上方、x=-2 到 x=0
pts = []
for i in range(61):
    x = -2 + 2.0 * i / 60
    pts.append("%.1f,%.1f" % (X(x), Y(2 * math.exp(-x))))
pts.append("%.1f,%.1f" % (X(0), Y(0)))
pts.append("%.1f,%.1f" % (X(-2), Y(0)))
b.append('<polygon points="%s" fill="#cfe0f5" stroke="none"/>' % " ".join(pts))

# 坐标轴
b.append('<line x1="20" y1="%.1f" x2="%d" y2="%.1f" stroke="#111" stroke-width="1.4"/>' % (Y(0), W - 12, Y(0)))
b.append('<path d="M%d,%.1f l-10,4 l0,-8 z" fill="#111"/>' % (W - 10, Y(0)))
b.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="26" stroke="#111" stroke-width="1.4"/>' % (X(0), H - 20, X(0)))
b.append('<path d="M%.1f,26 l4,10 l-8,0 z" fill="#111"/>' % X(0))
b.append('<text x="%.1f" y="%d" font-family="%s" font-size="16" font-style="italic">y</text>' % (X(0) + 10, 40, FONT))
b.append('<text x="%d" y="%.1f" font-family="%s" font-size="16" font-style="italic">x</text>' % (W - 22, Y(0) - 10, FONT))

# 旋转轴 y=-1
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#888" stroke-width="1.2" stroke-dasharray="7 5"/>'
         % (X(-2.3), Y(-1), X(0.9), Y(-1)))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="13" fill="#555">y = -1</text>'
         % (X(0.92), Y(-1) + 5, FONT))

# x=-2 虚线
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#555" stroke-width="1.2" stroke-dasharray="6 5"/>'
         % (X(-2), Y(0), X(-2), Y(2 * math.exp(2))))

# 曲线 y=2e^{-x}
cv = []
for i in range(121):
    x = -2 + 3.0 * i / 120
    cv.append("%.1f,%.1f" % (X(x), Y(2 * math.exp(-x))))
b.append('<polyline points="%s" fill="none" stroke="#1f6fb2" stroke-width="2"/>' % " ".join(cv))

# 刻度与标注
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.2"/>'
         % (X(-2), Y(0) - 5, X(-2), Y(0) + 5))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" text-anchor="middle">-2</text>'
         % (X(-2), Y(0) + 24, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" text-anchor="end">O</text>'
         % (X(0) - 8, Y(0) + 22, FONT))
b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#111" stroke-width="1.2"/>'
         % (X(0) - 5, Y(2), X(0) + 5, Y(2)))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="15" text-anchor="end">2</text>'
         % (X(0) - 9, Y(2) + 5, FONT))
b.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="14" fill="#111">y = 2e'
         '<tspan dy="-6" font-size="11">-x</tspan></text>'
         % (X(0.22), Y(13.0), FONT))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
       'role="img" aria-label="y=2e^{-x} 与坐标轴及 x=-2 围成的阴影区域"><title>阴影区域</title>'
       % (W, H, W, H) + "".join(b) + "</svg>")
open(os.path.join(OUT, "fig-d12-1.svg"), "w", encoding="utf-8").write(svg)
print("d12 ok")
