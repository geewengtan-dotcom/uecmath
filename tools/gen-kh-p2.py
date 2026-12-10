# -*- coding: utf-8 -*-
"""2023 亚罗士打吉华 毕业考 试卷二：甲组 5 题 + 乙组 7 题"""
import io, json, os

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
Q = []


def P(label, marks, zh, en):
    return {"label": label, "marks": marks, "zh": zh, "en": en}


def S(label, len_, t, te):
    return {"label": label, "labelEn": len_, "text": t, "textEn": te}


def add(no, page, section, marks, topic, tzh, ten, zh, en, hint, hint_en, sol,
        parts=None, figure=None, table=None):
    d = {"no": no, "label": str(no), "page": page, "section": section, "marks": marks,
         "topic": topic, "topicZh": tzh, "topicEn": ten, "zh": zh, "en": en,
         "hint": hint, "hintEn": hint_en, "solution": sol, "status": "checked"}
    if parts:
        d["parts"] = parts
    if figure:
        d["figure"] = figure
    if table:
        d["table"] = table
    Q.append(d)


# 甲 1 -----------------------------------------------------------------
add(1, 6, "p2jia", "4%", "composite-inverse", "复合函数与反函数", "Composite and inverse functions",
    "设 $f:x\\mapsto 2x+3$ 及 $g:x\\mapsto\\dfrac{x}{x+1}$，式中 $x\\neq -1$。",
    "Let $f:x\\mapsto 2x+3$ and $g:x\\mapsto\\dfrac{x}{x+1}$, where $x\\neq -1$.",
    "(i) $f\\circ g$ 就是把 $g$ 塞进 $f$ 里面化简成一个分式；(ii) 求反函数时把 $y=g(x)$ 写成 $x$ 的式子即可。",
    "(i) Form $f\\circ g$ by substituting $g$ into $f$ and simplify into one fraction; (ii) for the inverse, solve $y=g(x)$ for $x$.",
    [S("(i) 复合", "(i) Composite", "$(f\\circ g)(x)=f\\!\\left(\\dfrac{x}{x+1}\\right)=2\\cdot\\dfrac{x}{x+1}+3=\\dfrac{2x+3(x+1)}{x+1}=\\dfrac{5x+3}{x+1}$，$x\\neq-1$。",
       "$(f\\circ g)(x)=f\\!\\left(\\dfrac{x}{x+1}\\right)=2\\cdot\\dfrac{x}{x+1}+3=\\dfrac{2x+3(x+1)}{x+1}=\\dfrac{5x+3}{x+1}$, $x\\neq-1$."),
     S("(ii) 反函数", "(ii) Inverse", "$y=\\dfrac{x}{x+1}\\Rightarrow y(x+1)=x\\Rightarrow yx+y=x\\Rightarrow x(1-y)=y\\Rightarrow x=\\dfrac{y}{1-y}$，故 $g^{-1}(x)=\\dfrac{x}{1-x}$，$x\\neq1$。",
       "$y=\\dfrac{x}{x+1}\\Rightarrow y(x+1)=x\\Rightarrow yx+y=x\\Rightarrow x(1-y)=y\\Rightarrow x=\\dfrac{y}{1-y}$, so $g^{-1}(x)=\\dfrac{x}{1-x}$, $x\\neq1$.")],
    parts=[P("(i)", "2%", "求 $f\\circ g$；", "find $f\\circ g$;"),
           P("(ii)", "2%", "求 $g^{-1}$。", "find $g^{-1}$.")])

# 甲 2 -----------------------------------------------------------------
add(2, 6, "p2jia", "4%", "differentiation-stationary", "导数与驻点", "Differentiation and stationary points",
    "已知一曲线的方程式是 $y=x^{2}-4x+3$。",
    "The equation of a curve is $y=x^{2}-4x+3$.",
    "$\\dfrac{dy}{dx}=0$ 处即为驻点；再用二阶导数的符号（或配方）判断极大或极小。",
    "Stationary points occur where $\\dfrac{dy}{dx}=0$; use the sign of the second derivative (or completing the square) to classify them.",
    [S("(a) 求导", "(a) Derivatives", "$\\dfrac{dy}{dx}=2x-4$，$\\dfrac{d^{2}y}{dx^{2}}=2$。",
       "$\\dfrac{dy}{dx}=2x-4$ and $\\dfrac{d^{2}y}{dx^{2}}=2$."),
     S("(b) 驻点", "(b) Stationary point", "$2x-4=0\\Rightarrow x=2$，$y=4-8+3=-1$，驻点 $(2,-1)$。",
       "$2x-4=0\\Rightarrow x=2$, $y=4-8+3=-1$, so the stationary point is $(2,-1)$."),
     S("(b) 判断", "(b) Classify", "$\\dfrac{d^{2}y}{dx^{2}}=2>0$，故 $(2,-1)$ 是极小点（也是顶点，$y=(x-2)^{2}-1$）。",
       "Since $\\dfrac{d^{2}y}{dx^{2}}=2>0$, $(2,-1)$ is a minimum point (indeed $y=(x-2)^{2}-1$).")],
    parts=[P("(a)", "2%", "求 $\\dfrac{dy}{dx}$ 及 $\\dfrac{d^{2}y}{dx^{2}}$；", "find $\\dfrac{dy}{dx}$ and $\\dfrac{d^{2}y}{dx^{2}}$;"),
           P("(b)", "2%", "求曲线上的驻点坐标，并判断它是极小点或极大点。", "find the coordinates of the stationary point and determine whether it is a minimum or a maximum.")])

# 甲 3 -----------------------------------------------------------------
add(3, 6, "p2jia", "4%", "coefficient-of-variation", "变异系数", "Coefficient of variation",
    "下表为三个班级的数学成绩。求三班的变异系数，并且判断哪一班的成绩比较稳定？",
    "The table shows the mathematics results of three classes. Find the coefficient of variation of each class and state which class is more consistent.",
    "变异系数 $=\\dfrac{\\text{标准差}}{\\text{平均数}}\\times100\\%$；系数越小越稳定。",
    "Coefficient of variation $=\\dfrac{\\text{standard deviation}}{\\text{mean}}\\times100\\%$; the smaller it is, the more consistent the results.",
    [S("公式", "Formula", "变异系数 $V=\\dfrac{s}{\\bar x}\\times100\\%$。", "Coefficient of variation $V=\\dfrac{s}{\\bar x}\\times100\\%$."),
     S("甲班", "Class A", "$V=\\dfrac{3.6}{70.5}\\times100\\%\\approx5.11\\%$。", "$V=\\dfrac{3.6}{70.5}\\times100\\%\\approx5.11\\%$."),
     S("乙班", "Class B", "$V=\\dfrac{3.3}{68.3}\\times100\\%\\approx4.83\\%$。", "$V=\\dfrac{3.3}{68.3}\\times100\\%\\approx4.83\\%$."),
     S("丙班", "Class C", "$V=\\dfrac{0.33}{63.7}\\times100\\%\\approx0.52\\%$。", "$V=\\dfrac{0.33}{63.7}\\times100\\%\\approx0.52\\%$."),
     S("结论", "Conclusion", "$0.52\\%<4.83\\%<5.11\\%$，丙班的变异系数最小，成绩最稳定。",
       "Since $0.52\\%<4.83\\%<5.11\\%$, class C has the smallest coefficient of variation and is the most consistent.")],
    table={"head": [{"zh": "班级", "en": "Class"}, {"zh": "甲班", "en": "Class A"},
                    {"zh": "乙班", "en": "Class B"}, {"zh": "丙班", "en": "Class C"}],
           "rows": [[{"zh": "平均数", "en": "Mean"}, "70.5", "68.3", "63.7"],
                    [{"zh": "标准差", "en": "Standard deviation"}, "3.6", "3.3", "0.33"]]})

# 甲 4 -----------------------------------------------------------------
add(4, 6, "p2jia", "4%", "collinear-area", "共线与三角形面积", "Collinearity and area of a triangle",
    "设三点 $A(0,-8)$、$B(4,n)$ 及 $C(1,-4)$ 都落在同一条直线上。",
    "The three points $A(0,-8)$, $B(4,n)$ and $C(1,-4)$ lie on the same straight line.",
    "(I) 三点共线则 $m_{AC}=m_{AB}$；(II) 用坐标求面积公式 $\\dfrac12|x_A(y_B-y_O)+x_B(y_O-y_A)+x_O(y_A-y_B)|$。",
    "(I) Collinear points satisfy $m_{AC}=m_{AB}$; (II) use the coordinate area formula.",
    [S("(I) 斜率", "(I) Slope", "$m_{AC}=\\dfrac{-4-(-8)}{1-0}=4$，故直线为 $y=4x-8$。",
       "$m_{AC}=\\dfrac{-4-(-8)}{1-0}=4$, so the line is $y=4x-8$."),
     S("(I) 求 $n$", "(I) Find $n$", "$x=4$ 时 $n=4(4)-8=8$。", "At $x=4$, $n=4(4)-8=8$."),
     S("(II) 面积", "(II) Area", "$O(0,0)$、$A(0,-8)$、$B(4,8)$：底 $OA=8$（在 $y$ 轴上），高为 $B$ 到 $y$ 轴的距离 $4$，面积 $=\\dfrac12\\times8\\times4=16$。",
       "With $O(0,0)$, $A(0,-8)$ and $B(4,8)$: take $OA=8$ on the $y$-axis as the base; the height is the distance of $B$ from the $y$-axis, $4$. Area $=\\dfrac12\\times8\\times4=16$.")],
    parts=[P("(I)", "2%", "求 $n$ 的值；", "find the value of $n$;"),
           P("(II)", "2%", "据此，求 $\\triangle OAB$ 的面积，其中 $O$ 为原点。", "hence find the area of $\\triangle OAB$, where $O$ is the origin.")])

# 甲 5 -----------------------------------------------------------------
add(5, 6, "p2jia", "4%", "definite-integral", "定积分", "Definite integrals",
    "求下列定积分。",
    "Evaluate the following definite integrals.",
    "(i) 令 $u=2x-3$，$\\dfrac{1}{\\sqrt{2x-3}}$ 的原函数是 $\\sqrt{2x-3}$；(ii) 分母是一次式，原函数含 $\\ln$。",
    "(i) With $u=2x-3$ an antiderivative of $\\dfrac{1}{\\sqrt{2x-3}}$ is $\\sqrt{2x-3}$; (ii) the denominator is linear, so the antiderivative involves $\\ln$.",
    [S("(i) 原函数", "(i) Antiderivative", "$\\dfrac{d}{dx}\\sqrt{2x-3}=\\dfrac{1}{\\sqrt{2x-3}}$，故 $\\displaystyle\\int_2^6\\dfrac{dx}{\\sqrt{2x-3}}=\\left[\\sqrt{2x-3}\\right]_2^6=\\sqrt9-\\sqrt1=2$。",
       "Since $\\dfrac{d}{dx}\\sqrt{2x-3}=\\dfrac{1}{\\sqrt{2x-3}}$, $\\displaystyle\\int_2^6\\dfrac{dx}{\\sqrt{2x-3}}=\\left[\\sqrt{2x-3}\\right]_2^6=\\sqrt9-\\sqrt1=2$."),
     S("(ii) 原函数", "(ii) Antiderivative", "$\\displaystyle\\int_2^6\\dfrac{dx}{2x-3}=\\dfrac12\\left[\\ln|2x-3|\\right]_2^6=\\dfrac12(\\ln9-\\ln1)=\\dfrac12\\ln9=\\ln3\\approx1.0986$。",
       "$\\displaystyle\\int_2^6\\dfrac{dx}{2x-3}=\\dfrac12\\left[\\ln|2x-3|\\right]_2^6=\\dfrac12(\\ln9-\\ln1)=\\dfrac12\\ln9=\\ln3\\approx1.0986$.")],
    parts=[P("(i)", "2%", "$\\displaystyle\\int_2^6\\dfrac{1}{\\sqrt{2x-3}}\\,dx$；", "$\\displaystyle\\int_2^6\\dfrac{1}{\\sqrt{2x-3}}\\,dx$;"),
           P("(ii)", "2%", "$\\displaystyle\\int_2^6\\dfrac{1}{2x-3}\\,dx$。", "$\\displaystyle\\int_2^6\\dfrac{1}{2x-3}\\,dx$.")])

# 乙 6 -----------------------------------------------------------------
add(6, 7, "p2yi4", "10%", "matrix-system-inequality", "矩阵、方程组与不等式", "Matrix, linear system and inequality",
    "本题有 (a)、(b)、(c) 三个小题，彼此独立。",
    "Parts (a), (b) and (c) are independent.",
    "(a) 用余子式求伴随矩阵再除以行列式；(b) 方程组的系数矩阵正是 (a) 的 $A$，解为 $A^{-1}\\mathbf b$；(c) 三个根 $-\\dfrac32,\\dfrac13,2$，画数轴定符号。",
    "(a) Find the adjoint from cofactors and divide by the determinant; (b) the coefficient matrix is the $A$ from (a), so solve $A^{-1}\\mathbf b$; (c) the roots are $-\\dfrac32,\\dfrac13,2$ — use a sign chart.",
    [S("(a) 行列式", "(a) Determinant", "$|A|=2(9+2)-2(3-3)+(-1)(-2-9)=22+0+11=33$。",
       "$|A|=2(9+2)-2(3-3)+(-1)(-2-9)=22+0+11=33$."),
     S("(a) 伴随矩阵", "(a) Adjoint", "各余子式：$11,0,-11,-4,9,10,5,-3,4$，转置得 $\\operatorname{adj}A=\\begin{pmatrix}11&-4&5\\\\ 0&9&-3\\\\ -11&10&4\\end{pmatrix}$。",
       "The cofactors are $11,0,-11,-4,9,10,5,-3,4$; transposing gives $\\operatorname{adj}A=\\begin{pmatrix}11&-4&5\\\\ 0&9&-3\\\\ -11&10&4\\end{pmatrix}$."),
     S("(a) 答案", "(a) Answer", "$A^{-1}=\\dfrac1{33}\\begin{pmatrix}11&-4&5\\\\ 0&9&-3\\\\ -11&10&4\\end{pmatrix}$。",
       "$A^{-1}=\\dfrac1{33}\\begin{pmatrix}11&-4&5\\\\ 0&9&-3\\\\ -11&10&4\\end{pmatrix}$."),
     S("(b) 矩阵式", "(b) Matrix form", "$A\\begin{pmatrix}x\\\\ y\\\\ z\\end{pmatrix}=\\begin{pmatrix}-1\\\\ -8\\\\ 9\\end{pmatrix}$。",
       "$A\\begin{pmatrix}x\\\\ y\\\\ z\\end{pmatrix}=\\begin{pmatrix}-1\\\\ -8\\\\ 9\\end{pmatrix}$."),
     S("(b) 相乘", "(b) Multiply", "$x=\\dfrac{11(-1)+(-4)(-8)+5(9)}{33}=\\dfrac{66}{33}=2$；$y=\\dfrac{0+9(-8)+(-3)(9)}{33}=-3$；$z=\\dfrac{-11(-1)+10(-8)+4(9)}{33}=-1$。",
       "$x=\\dfrac{11(-1)+(-4)(-8)+5(9)}{33}=\\dfrac{66}{33}=2$; $y=\\dfrac{0+9(-8)+(-3)(9)}{33}=-3$; $z=\\dfrac{-11(-1)+10(-8)+4(9)}{33}=-1$."),
     S("(b) 检验", "(b) Check", "$2-6+1=-1$ ✓，$2-9-1=-8$ ✓，$6+6-3=9$ ✓，故 $x=2,\\ y=-3,\\ z=-1$。",
       "$2-6+1=-1$ ✓, $2-9-1=-8$ ✓, $6+6-3=9$ ✓, so $x=2,\\ y=-3,\\ z=-1$."),
     S("(c) 根", "(c) Roots", "$(2x+3)(3x-1)(x-2)=0\\Rightarrow x=-\\dfrac32,\\ \\dfrac13,\\ 2$。",
       "$(2x+3)(3x-1)(x-2)=0\\Rightarrow x=-\\dfrac32,\\ \\dfrac13,\\ 2$."),
     S("(c) 符号", "(c) Sign chart", "首项系数为正，符号由右至左为 $+,-,+,-$；要 $<0$ 取负号区间：$x<-\\dfrac32$ 或 $\\dfrac13<x<2$。",
       "The leading coefficient is positive, so the signs from the right are $+,-,+,-$; taking $<0$ gives $x<-\\dfrac32$ or $\\dfrac13<x<2$.")],
    parts=[P("(a)", "4%", "设 $A=\\begin{pmatrix}2&2&-1\\\\ 1&3&1\\\\ 3&-2&3\\end{pmatrix}$，求 $A^{-1}$。",
             "Given $A=\\begin{pmatrix}2&2&-1\\\\ 1&3&1\\\\ 3&-2&3\\end{pmatrix}$, find $A^{-1}$."),
           P("(b)", "3%", "据此，解方程组 $\\begin{cases}2x+2y-z=-1\\\\ x+3y+z=-8\\\\ 3x-2y+3z=9\\end{cases}$。",
             "Hence solve the system $\\begin{cases}2x+2y-z=-1\\\\ x+3y+z=-8\\\\ 3x-2y+3z=9\\end{cases}$."),
           P("(c)", "3%", "解不等式 $(2x+3)(3x-1)(x-2)<0$。", "Solve the inequality $(2x+3)(3x-1)(x-2)<0$.")])

# 乙 7 -----------------------------------------------------------------
add(7, 7, "p2yi4", "10%", "surd-partial-fraction", "根式、部分分式与无理方程", "Surds, partial fractions and a radical equation",
    "本题有 (a)、(b)、(c) 三个小题，彼此独立。",
    "Parts (a), (b) and (c) are independent.",
    "(a) 设 $\\sqrt{44-24\\sqrt2}=a-b\\sqrt2$，平方比对；(b) 设 $\\dfrac{8x-13}{(x-5)(x+4)}=\\dfrac{A}{x-5}+\\dfrac{B}{x+4}$，代 $x=5,-4$；(c) 先平方或令 $u=\\sqrt{x+1}$、$v=\\sqrt{x-1}$ 用 $u^2-v^2=2$。",
    "(a) Put $\\sqrt{44-24\\sqrt2}=a-b\\sqrt2$ and compare squares; (b) write $\\dfrac{8x-13}{(x-5)(x+4)}=\\dfrac{A}{x-5}+\\dfrac{B}{x+4}$ and put $x=5,-4$; (c) set $u=\\sqrt{x+1},v=\\sqrt{x-1}$ and use $u^2-v^2=2$.",
    [S("(a) 设式", "(a) Set up", "$(a-b\\sqrt2)^{2}=a^{2}+2b^{2}-2ab\\sqrt2=44-24\\sqrt2$，故 $ab=12$，$a^{2}+2b^{2}=44$。",
       "$(a-b\\sqrt2)^{2}=a^{2}+2b^{2}-2ab\\sqrt2=44-24\\sqrt2$, so $ab=12$ and $a^{2}+2b^{2}=44$."),
     S("(a) 答案", "(a) Answer", "试 $a=6,b=2$：$36+8=44$ ✓。故 $\\sqrt{44-24\\sqrt2}=6-2\\sqrt2$（取正，因 $6>2\\sqrt2$）。",
       "Try $a=6,b=2$: $36+8=44$ ✓. Hence $\\sqrt{44-24\\sqrt2}=6-2\\sqrt2$ (positive, as $6>2\\sqrt2$)."),
     S("(b) 通分", "(b) Clear denominators", "$8x-13=A(x+4)+B(x-5)$。",
       "$8x-13=A(x+4)+B(x-5)$."),
     S("(b) 求系数", "(b) Coefficients", "$x=5$：$27=9A\\Rightarrow A=3$；$x=-4$：$-45=-9B\\Rightarrow B=5$。故 $=\\dfrac{3}{x-5}+\\dfrac{5}{x+4}$。",
       "$x=5$: $27=9A\\Rightarrow A=3$; $x=-4$: $-45=-9B\\Rightarrow B=5$. So the fraction is $\\dfrac{3}{x-5}+\\dfrac{5}{x+4}$."),
     S("(c) 换元", "(c) Substitution", "令 $u=\\sqrt{x+1}$，$v=\\sqrt{x-1}$：$u+v=2$，$u^{2}-v^{2}=2$，故 $(u-v)\\cdot2=2\\Rightarrow u-v=1$。",
       "Let $u=\\sqrt{x+1}$, $v=\\sqrt{x-1}$: $u+v=2$ and $u^{2}-v^{2}=2$, so $(u-v)\\cdot2=2\\Rightarrow u-v=1$."),
     S("(c) 解", "(c) Solve", "$u=\\dfrac32$，$v=\\dfrac12$；$x+1=\\dfrac94\\Rightarrow x=\\dfrac54$，代回 $x-1=\\dfrac14$ ✓。故 $x=\\dfrac54$。",
       "$u=\\dfrac32$, $v=\\dfrac12$; then $x+1=\\dfrac94\\Rightarrow x=\\dfrac54$, and $x-1=\\dfrac14$ ✓. Hence $x=\\dfrac54$.")],
    parts=[P("(a)", "2%", "化简 $\\sqrt{44-24\\sqrt2}$。", "Simplify $\\sqrt{44-24\\sqrt2}$."),
           P("(b)", "4%", "求部分分式 $\\dfrac{8x-13}{(x-5)(x+4)}$。", "Express $\\dfrac{8x-13}{(x-5)(x+4)}$ in partial fractions."),
           P("(c)", "4%", "解方程式 $\\sqrt{x+1}+\\sqrt{x-1}=2$。", "Solve the equation $\\sqrt{x+1}+\\sqrt{x-1}=2$.")])

# 乙 8 -----------------------------------------------------------------
add(8, 7, "p2yi4", "10%", "circle-trig-identity", "圆、三角方程与恒等式", "Circle, trigonometric equation and identity",
    "本题有 (a)、(b)、(c) 三个小题，彼此独立。",
    "Parts (a), (b) and (c) are independent.",
    "(a) 配方成 $(x-h)^{2}+(y-k)^{2}=r^{2}$；(b) 用 $a\\cos x+b\\sin x=R\\cos(x-\\alpha)$ 合一；(c) 把 $\\tan^{2}x$ 写成 $\\dfrac{\\sin^{2}x}{\\cos^{2}x}$。",
    "(a) Complete the square to $(x-h)^{2}+(y-k)^{2}=r^{2}$; (b) combine with $a\\cos x+b\\sin x=R\\cos(x-\\alpha)$; (c) write $\\tan^{2}x=\\dfrac{\\sin^{2}x}{\\cos^{2}x}$.",
    [S("(a) 配方", "(a) Complete the square", "$(x+2)^{2}-4+(y+3)^{2}-9+9=0\\Rightarrow(x+2)^{2}+(y+3)^{2}=4$，圆心 $(-2,-3)$，半径 $2$。",
       "$(x+2)^{2}-4+(y+3)^{2}-9+9=0\\Rightarrow(x+2)^{2}+(y+3)^{2}=4$: centre $(-2,-3)$, radius $2$."),
     S("(b) 合一", "(b) Combine", "$\\cos x-\\sqrt3\\sin x=2\\left(\\dfrac12\\cos x-\\dfrac{\\sqrt3}{2}\\sin x\\right)=2\\cos(x+60^{\\circ})$。",
       "$\\cos x-\\sqrt3\\sin x=2\\left(\\dfrac12\\cos x-\\dfrac{\\sqrt3}{2}\\sin x\\right)=2\\cos(x+60^{\\circ})$."),
     S("(b) 解", "(b) Solve", "$2\\cos(x+60^{\\circ})=2\\Rightarrow\\cos(x+60^{\\circ})=1\\Rightarrow x+60^{\\circ}=360^{\\circ}$（在 $0^{\\circ}\\leq x\\leq360^{\\circ}$ 内），故 $x=300^{\\circ}$。",
       "$2\\cos(x+60^{\\circ})=2\\Rightarrow\\cos(x+60^{\\circ})=1\\Rightarrow x+60^{\\circ}=360^{\\circ}$ (within $0^{\\circ}\\leq x\\leq360^{\\circ}$), so $x=300^{\\circ}$."),
     S("(c) 证明", "(c) Proof", "$\\cos^{2}x\\tan^{2}x=\\cos^{2}x\\cdot\\dfrac{\\sin^{2}x}{\\cos^{2}x}=\\sin^{2}x$，故左边 $=\\sin^{2}x+\\cos^{2}x=1$。",
       "$\\cos^{2}x\\tan^{2}x=\\cos^{2}x\\cdot\\dfrac{\\sin^{2}x}{\\cos^{2}x}=\\sin^{2}x$, so the left side is $\\sin^{2}x+\\cos^{2}x=1$.")],
    parts=[P("(a)", "2%", "圆方程式为 $x^{2}+y^{2}+4x+6y+9=0$，求圆心、半径。",
             "The equation of a circle is $x^{2}+y^{2}+4x+6y+9=0$. Find its centre and radius."),
           P("(b)", "5%", "若 $0^{\\circ}\\leq x\\leq360^{\\circ}$，解三角方程式 $\\cos x-\\sqrt3\\sin x=2$。",
             "For $0^{\\circ}\\leq x\\leq360^{\\circ}$, solve $\\cos x-\\sqrt3\\sin x=2$."),
           P("(c)", "3%", "证明恒等式 $\\cos^{2}x\\tan^{2}x+\\cos^{2}x=1$。",
             "Prove the identity $\\cos^{2}x\\tan^{2}x+\\cos^{2}x=1$.")])

# 乙 9 -----------------------------------------------------------------
add(9, 8, "p2yi4", "10%", "lattice-paths-normal", "棋盘路径与常态分布", "Lattice paths and normal distribution",
    "本题有 (a)、(b) 两个小题，第 (a) 小题的街道图见图 1。",
    "Parts (a) and (b); the street grid for part (a) is shown in Figure 1.",
    "(a) 最短路线只是把「向右」与「向上」排次序，用 $\\binom{n}{r}$；(ii) 用排容原理：总数 $-$ 经 $B$ $-$ 经 $D$ $+$ 同时经 $B,D$。(b) 化为标准分数 $Z=\\dfrac{x-\\mu}{\\sigma}$ 再查表。",
    "(a) A shortest route is just an ordering of the right and up moves, counted by $\\binom{n}{r}$; (ii) use inclusion–exclusion. (b) Standardise with $Z=\\dfrac{x-\\mu}{\\sigma}$ and read the table.",
    [S("(a)(i) 路线", "(a)(i) Routes", "从 $A$ 到 $C$ 要向右 $9$ 段、向上 $6$ 段，共 $15$ 段：$\\dbinom{15}{6}=5005$ 种。",
       "From $A$ to $C$ there are $9$ right and $6$ up moves, $15$ in all: $\\dbinom{15}{6}=5005$ routes."),
     S("(a)(ii) 分别计数", "(a)(ii) Count separately", "经 $B$：$\\dbinom63\\times\\dbinom93=20\\times84=1680$；经 $D$：$\\dbinom{11}{4}\\times\\dbinom42=330\\times6=1980$。",
       "Through $B$: $\\dbinom63\\times\\dbinom93=20\\times84=1680$; through $D$: $\\dbinom{11}{4}\\times\\dbinom42=330\\times6=1980$."),
     S("(a)(ii) 排容", "(a)(ii) Inclusion–exclusion", "同时经 $B$ 与 $D$：$\\dbinom63\\times\\dbinom51\\times\\dbinom42=20\\times5\\times6=600$。故 $5005-1680-1980+600=1945$ 种。",
       "Through both $B$ and $D$: $\\dbinom63\\times\\dbinom51\\times\\dbinom42=20\\times5\\times6=600$. Hence $5005-1680-1980+600=1945$ routes."),
     S("(b)(i) 标准化", "(b)(i) Standardise", "$Z=\\dfrac{9-10.3}{0.65}=-2$，$P(Z<-2)=0.0228$。",
       "$Z=\\dfrac{9-10.3}{0.65}=-2$, and $P(Z<-2)=0.0228$."),
     S("(b)(ii) 两值", "(b)(ii) Two z-values", "$Z_1=\\dfrac{9.5-10.3}{0.65}=-1.2308$，$Z_2=\\dfrac{10.6-10.3}{0.65}=0.4615$。",
       "$Z_1=\\dfrac{9.5-10.3}{0.65}=-1.2308$, $Z_2=\\dfrac{10.6-10.3}{0.65}=0.4615$."),
     S("(b)(ii) 答案", "(b)(ii) Answer", "$P=0.6779-0.1093=0.5686$，数量 $=0.5686\\times100000\\approx56860$ 束。",
       "$P=0.6779-0.1093=0.5686$, so the number of bundles is $0.5686\\times100000\\approx56860$.")],
    parts=[P("(a)(i)", "1%", "有一人从 $C$ 点到 $A$ 点，若取最短路线，有几种方法？",
             "A person walks from $C$ to $A$ along a shortest route. How many ways are there?"),
           P("(a)(ii)", "3%", "有一人从 $C$ 点到 $A$ 点，不经过 $D$ 点和 $B$ 点，若取最短路线，有几种方法？",
             "How many shortest routes from $C$ to $A$ avoid both $D$ and $B$?"),
           P("(b)(i)", "3%", "假设大马稻米长度呈常态分配，平均长度为 $10.3\\text{ cm}$，标准差为 $0.65\\text{ cm}$，并且每个季节生产十万束。求任意抽取一根稻米低于 $9\\text{ cm}$ 之概率。",
             "The lengths of Malaysian rice grains are normally distributed with mean $10.3\\text{ cm}$ and standard deviation $0.65\\text{ cm}$; $100000$ bundles are produced each season. Find the probability that a grain chosen at random is shorter than $9\\text{ cm}$."),
           P("(b)(ii)", "3%", "求介于 $9.5\\text{ cm}$ 至 $10.6\\text{ cm}$ 之生产数量（束）。",
             "Find the number of bundles (grains) with lengths between $9.5\\text{ cm}$ and $10.6\\text{ cm}$.")],
    figure={"src": "fig-y9-1.svg", "alt": "棋盘形街道图，A、B、C、D 四点",
            "caption": "Figure 1: street grid with $A$, $B$, $C$, $D$",
            "captionZh": "图 1：棋盘形街道，标出 $A$、$B$、$C$、$D$ 四点"})

# 乙 10 ----------------------------------------------------------------
add(10, 8, "p2yi4", "10%", "correlation-price-index", "相关系数与物价指数", "Correlation and price index",
    "本题有 (a)、(b) 两个小题，彼此独立。",
    "Parts (a) and (b) are independent.",
    "(a) 先算 $\\bar x,\\bar y$，再用 $r=\\dfrac{n\\sum xy-\\sum x\\sum y}{\\sqrt{\\left(n\\sum x^{2}-(\\sum x)^{2}\\right)\\left(n\\sum y^{2}-(\\sum y)^{2}\\right)}}$；(b) 价比 $=\\dfrac{\\text{当年价}}{\\text{基期价}}\\times100$，综合指数用加权平均。",
    "(a) Compute the means then use the product-moment formula for $r$; (b) price relative $=\\dfrac{\\text{current price}}{\\text{base price}}\\times100$, and the composite index is the weighted mean.",
    [S("(a) 数据", "(a) Data", "$\\sum x=2+3+1+4+3+5=18$，$\\sum y=9+11+7+13+11+15=66$，$n=6$，故 $\\bar x=3$，$\\bar y=11$。",
       "$\\sum x=2+3+1+4+3+5=18$, $\\sum y=9+11+7+13+11+15=66$, $n=6$, so $\\bar x=3$ and $\\bar y=11$."),
     S("(a) 离差", "(a) Deviations", "$\\sum(x-\\bar x)^{2}=1+0+4+1+0+4=10$；$\\sum(y-\\bar y)^{2}=4+0+16+4+0+16=40$；$\\sum(x-\\bar x)(y-\\bar y)=2+0+8+2+0+8=20$。",
       "$\\sum(x-\\bar x)^{2}=1+0+4+1+0+4=10$; $\\sum(y-\\bar y)^{2}=4+0+16+4+0+16=40$; $\\sum(x-\\bar x)(y-\\bar y)=2+0+8+2+0+8=20$."),
     S("(a) 相关系数", "(a) Coefficient", "$r=\\dfrac{20}{\\sqrt{10\\times40}}=\\dfrac{20}{20}=1$。",
       "$r=\\dfrac{20}{\\sqrt{10\\times40}}=\\dfrac{20}{20}=1$."),
     S("(a) 结论", "(a) Conclusion", "$r=1$ 表示产量与成本呈完全正相关（成本 $=2\\times$产量 $+5$）。",
       "$r=1$ means a perfect positive linear correlation (cost $=2\\times$output $+5$)."),
     S("(b)(i) 价比", "(b)(i) Price relatives", "$A:\\dfrac{9.50}{8.00}\\times100=118.75$；$B:\\dfrac{5.00}{3.00}\\times100=166.67$；$C:\\dfrac{6.80}{6.00}\\times100=113.33$；$D:\\dfrac{2.00}{1.50}\\times100=133.33$。",
       "$A:\\dfrac{9.50}{8.00}\\times100=118.75$; $B:\\dfrac{5.00}{3.00}\\times100=166.67$; $C:\\dfrac{6.80}{6.00}\\times100=113.33$; $D:\\dfrac{2.00}{1.50}\\times100=133.33$."),
     S("(b)(ii) 综合指数", "(b)(ii) Composite index", "$\\dfrac{4(118.75)+2(166.67)+3(113.33)+1(133.33)}{4+2+3+1}=\\dfrac{1281.67}{10}=128.17$。",
       "$\\dfrac{4(118.75)+2(166.67)+3(113.33)+1(133.33)}{4+2+3+1}=\\dfrac{1281.67}{10}=128.17$.")],
    parts=[P("(a)", "5%", "根据上表，求该工厂首六个月产量与成本之相关系数，并判断其相关程度。",
             "From the table above, find the correlation coefficient between output and cost over the first six months, and describe the degree of correlation."),
           P("(b)(i)", "4%", "另四种物品在 $2021$ 年及 $2022$ 年的价格与权数如下：$A$：RM$8.00\\to$RM$9.50$（权数 $4$）；$B$：RM$3.00\\to$RM$5.00$（权数 $2$）；$C$：RM$6.00\\to$RM$6.80$（权数 $3$）；$D$：RM$1.50\\to$RM$2.00$（权数 $1$）。以 $2021$ 年为基期，求各物品的价比。",
             "Another four items have prices and weights as follows: $A$: RM$8.00\\to$RM$9.50$ (weight $4$); $B$: RM$3.00\\to$RM$5.00$ (weight $2$); $C$: RM$6.00\\to$RM$6.80$ (weight $3$); $D$: RM$1.50\\to$RM$2.00$ (weight $1$) for 2021 and 2022 respectively. Taking 2021 as the base year, find the price relative of each item."),
           P("(b)(ii)", "1%", "求此四种物品在 $2022$ 年的综合指数。",
             "Find the composite index of the four items in 2022.")],
    table={"head": [{"zh": "月份", "en": "Month"}, "1", "2", "3", "4", "5", "6"],
           "rows": [[{"zh": "产量（吨）", "en": "Output (tonnes)"}, "2", "3", "1", "4", "3", "5"],
                    [{"zh": "成本（千零吉）", "en": "Cost (RM thousand)"}, "9", "11", "7", "13", "11", "15"]]})

# 乙 11 ----------------------------------------------------------------
add(11, 9, "p2yi4", "10%", "tangent-extremum-rate", "切线、极值与变率", "Tangent, extrema and rate of change",
    "本题有 (a)、(b)、(c) 三个小题，彼此独立。",
    "Parts (a), (b) and (c) are independent.",
    "(a) 隐函数求导后代入点；(b) 先展开再求导，$f'=0$ 找极值、$f''=0$ 找拐点；(c) 球面积 $A=4\\pi r^{2}$，对 $t$ 求导。",
    "(a) Differentiate implicitly and substitute the point; (b) expand first, then use $f'=0$ for extrema and $f''=0$ for the inflection point; (c) $A=4\\pi r^{2}$, differentiate with respect to $t$.",
    [S("(a) 求导", "(a) Differentiate", "$2x+\\left(y+xy'\\right)+2yy'=0$。", "$2x+\\left(y+xy'\\right)+2yy'=0$."),
     S("(a) 切线", "(a) Tangent", "$x=2,y=-2$：$4+(-2+2y')-4y'=0\\Rightarrow 2-2y'=0\\Rightarrow y'=1$；切线 $y+2=x-2$，即 $x-y-4=0$。",
       "At $x=2,y=-2$: $4+(-2+2y')-4y'=0\\Rightarrow 2-2y'=0\\Rightarrow y'=1$; the tangent is $y+2=x-2$, i.e. $x-y-4=0$."),
     S("(b) 展开求导", "(b) Expand and differentiate", "$f(x)=4x^{3}-48x^{2}+144x$，$f'(x)=12(x-2)(x-6)$，$f''(x)=24(x-4)$。",
       "$f(x)=4x^{3}-48x^{2}+144x$, $f'(x)=12(x-2)(x-6)$, $f''(x)=24(x-4)$."),
     S("(b) 极值", "(b) Extrema", "$x=2$：$f=128$，$f''=-48<0$，极大值 $128$；$x=6$：$f=0$，$f''=48>0$，极小值 $0$。",
       "$x=2$: $f=128$, $f''=-48<0$, maximum $128$; $x=6$: $f=0$, $f''=48>0$, minimum $0$."),
     S("(b) 凸向与拐点", "(b) Concavity and inflection", "$x<4$ 时 $f''<0$（向下凹），$x>4$ 时 $f''>0$（向上凹）；拐点 $x=4$，$f(4)=64$，即 $(4,64)$。",
       "For $x<4$, $f''<0$ (concave down); for $x>4$, $f''>0$ (concave up); the inflection point is $(4,64)$ since $f(4)=64$."),
     S("(c) 变率", "(c) Rate", "$A=4\\pi r^{2}\\Rightarrow\\dfrac{dA}{dt}=8\\pi r\\dfrac{dr}{dt}$，代入 $\\dfrac{dA}{dt}=5$、$r=1$：$5=8\\pi\\dfrac{dr}{dt}\\Rightarrow\\dfrac{dr}{dt}=\\dfrac{5}{8\\pi}\\text{ cm/s}$。",
       "$A=4\\pi r^{2}\\Rightarrow\\dfrac{dA}{dt}=8\\pi r\\dfrac{dr}{dt}$; with $\\dfrac{dA}{dt}=5$ and $r=1$: $5=8\\pi\\dfrac{dr}{dt}\\Rightarrow\\dfrac{dr}{dt}=\\dfrac{5}{8\\pi}\\text{ cm/s}$.")],
    parts=[P("(a)", "3%", "试求曲线 $x^{2}+xy+y^{2}=4$ 在点 $(2,-2)$ 的切线方程式。",
             "Find the equation of the tangent to the curve $x^{2}+xy+y^{2}=4$ at the point $(2,-2)$."),
           P("(b)", "3%", "试求函数 $f(x)=x(12-2x)^{2}$ 的极值、凸向区间及拐点坐标。",
             "For $f(x)=x(12-2x)^{2}$, find the extrema, the intervals of concavity and the coordinates of the inflection point."),
           P("(c)", "4%", "一球体受热不断膨胀，其表面积每秒增加 $5\\text{ cm}^{2}$，当半径为 $1\\text{ cm}$ 时，求其半径变率（以 $\\pi$ 表示）。",
             "A sphere expands when heated so that its surface area increases at $5\\text{ cm}^{2}$ per second. When the radius is $1\\text{ cm}$, find the rate of change of the radius (in terms of $\\pi$).")])

# 乙 12 ----------------------------------------------------------------
add(12, 9, "p2yi4", "10%", "integral-area-volume", "定积分、面积与旋转体", "Definite integrals, area and volume of revolution",
    "本题有 (a)、(b) 两个小题，第 (b) 小题的区域见图 2。",
    "Parts (a) and (b); the region for part (b) is shown in Figure 2.",
    "(a) 把 $\\int_0^8 f\\!\\left(\\dfrac x2\\right)dx$ 换元成 $2\\int_0^4 f(u)\\,du$；(b) 面积 $=\\int_1^4\\left[9-(x-2)^{2}\\right]dx$，旋转体用垫圈法 $V=\\pi\\int_1^4\\left[81-(x-2)^{4}\\right]dx$。",
    "(a) Substitute to get $\\int_0^8 f\\!\\left(\\dfrac x2\\right)dx=2\\int_0^4 f(u)\\,du$; (b) area $=\\int_1^4\\left[9-(x-2)^{2}\\right]dx$ and the washer method gives $V=\\pi\\int_1^4\\left[81-(x-2)^{4}\\right]dx$.",
    [S("(a) 已知", "(a) Given", "$\\int_0^3g=4$，$\\int_3^8g=12\\Rightarrow\\int_0^8g=16$。",
       "$\\int_0^3g=4$ and $\\int_3^8g=12$, so $\\int_0^8g=16$."),
     S("(a) 换元", "(a) Substitute", "令 $u=\\dfrac x2$，$dx=2du$：$\\int_0^8f\\!\\left(\\dfrac x2\\right)dx=2\\int_0^4f(u)\\,du=2(2)=4$。",
       "With $u=\\dfrac x2$, $dx=2du$: $\\int_0^8f\\!\\left(\\dfrac x2\\right)dx=2\\int_0^4f(u)\\,du=2(2)=4$."),
     S("(a) 答案", "(a) Answer", "原式 $=4-2(16)=4-32=-28$。", "The integral equals $4-2(16)=4-32=-28$."),
     S("(b)(i) 面积", "(b)(i) Area", "$\\int_1^4\\left[9-(x-2)^{2}\\right]dx=27-\\left[\\dfrac{(x-2)^{3}}{3}\\right]_1^4=27-\\left(\\dfrac83+\\dfrac13\\right)=27-3=24$。",
       "$\\int_1^4\\left[9-(x-2)^{2}\\right]dx=27-\\left[\\dfrac{(x-2)^{3}}{3}\\right]_1^4=27-\\left(\\dfrac83+\\dfrac13\\right)=27-3=24$."),
     S("(b)(ii) 体积", "(b)(ii) Volume", "$V=\\pi\\int_1^4\\left[81-(x-2)^{4}\\right]dx=\\pi\\left[243-\\left(\\dfrac{32}{5}+\\dfrac15\\right)\\right]=\\pi\\left(243-\\dfrac{33}{5}\\right)=\\dfrac{1182\\pi}{5}\\approx742.6$ 立方单位。",
       "$V=\\pi\\int_1^4\\left[81-(x-2)^{4}\\right]dx=\\pi\\left[243-\\left(\\dfrac{32}{5}+\\dfrac15\\right)\\right]=\\pi\\left(243-\\dfrac{33}{5}\\right)=\\dfrac{1182\\pi}{5}\\approx742.6$ cubic units.")],
    parts=[P("(a)", "3%", "已知 $\\displaystyle\\int_0^4f(x)\\,dx=2$、$\\displaystyle\\int_0^3g(x)\\,dx=4$、$\\displaystyle\\int_3^8g(x)\\,dx=12$，求 $\\displaystyle\\int_0^8\\left[f\\!\\left(\\dfrac x2\\right)-2g(x)\\right]dx$ 的值。",
             "Given $\\displaystyle\\int_0^4f(x)\\,dx=2$, $\\displaystyle\\int_0^3g(x)\\,dx=4$ and $\\displaystyle\\int_3^8g(x)\\,dx=12$, evaluate $\\displaystyle\\int_0^8\\left[f\\!\\left(\\dfrac x2\\right)-2g(x)\\right]dx$."),
           P("(b)(i)", "3%", "求阴影面积。", "Find the area of the shaded region."),
           P("(b)(ii)", "4%", "阴影范围绕 $x$ 轴旋转一周，求其体积。",
             "The shaded region is rotated through one complete turn about the $x$-axis; find the volume generated.")],
    figure={"src": "fig-y12-1.svg", "alt": "由 y=(x−2)²、x=1、x=4 及 y=9 围成的区域",
            "caption": "Figure 2: region bounded by $y=(x-2)^{2}$, $x=1$, $x=4$ and $y=9$",
            "captionZh": "图 2：由 $y=(x-2)^{2}$、$x=1$、$x=4$ 及 $y=9$ 所围成的区域"})

with io.open(os.path.join(ROOT, "data", "_kh_p2.json"), "w", encoding="utf-8") as f:
    json.dump(Q, f, ensure_ascii=False, indent=1)
print("P2", len(Q))