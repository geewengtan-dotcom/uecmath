# -*- coding: utf-8 -*-
"""生成 2023 巴生滨华中学 高级数学 预考 的题目 JSON"""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "2023-pinhua-pre"

QS = []


def mcq(no, page, topic, topicZh, topicEn, zh, en, opts, ans, hint, hintEn, sol, solEn,
        figure=None, opten=None):
    q = {
        "no": no, "label": str(no), "page": page,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "zh": zh, "en": en,
        "options": opten if opten else opts,
        "answer": ans,
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": "解", "labelEn": "Solution", "text": sol, "textEn": solEn}],
        "status": "checked",
    }
    if figure:
        q["figure"] = figure
    QS.append(q)


def q2(no, page, section, marks, topic, topicZh, topicEn, parts, hint, hintEn, sol,
       figure=None, issue=None, issueEn=None, zh="", en=""):
    q = {
        "no": no, "label": str(no), "page": page, "section": section, "marks": marks,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "zh": zh, "en": en,
        "hint": hint, "hintEn": hintEn,
        "solution": sol,
        "status": "checked",
        "parts": parts,
    }
    if figure:
        q["figure"] = figure
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    QS.append(q)


# ==================== 试卷一 ====================
mcq(1, 5, "polynomials", "余式定理", "Remainder theorem",
    "已知多项式 $f(x)=x^{3}+2x^{2}+ax+11$ 除以 $x+2$ 所得的余数是 3，求 $a$ 的值。",
    "The polynomial $f(x)=x^{3}+2x^{2}+ax+11$ leaves a remainder of 3 when divided by $x+2$. Find the value of $a$.",
    ["$2$", "$3$", "$4$", "$5$"], 2,
    "余式定理：$f(-2)=3$。",
    "By the remainder theorem, $f(-2)=3$.",
    "$f(-2)=-8+8-2a+11=3-2a=3\\Rightarrow a=4$。故选 C。",
    "$f(-2)=-8+8-2a+11=3-2a=3$, so $a=4$. Answer C.")

mcq(2, 5, "quadratics", "根与系数的关系", "Relations between roots and coefficients",
    "若 $\\alpha$ 及 $\\beta$ 是方程式 $x^{2}-x-3=0$ 的两个根，求 $\\alpha^{3}+\\beta^{3}$ 的值。",
    "If $\\alpha$ and $\\beta$ are the roots of $x^{2}-x-3=0$, find the value of $\\alpha^{3}+\\beta^{3}$.",
    ["$10$", "$12$", "$18$", "$20$"], 0,
    "$\\alpha^{3}+\\beta^{3}=(\\alpha+\\beta)^{3}-3\\alpha\\beta(\\alpha+\\beta)$。",
    "$\\alpha^{3}+\\beta^{3}=(\\alpha+\\beta)^{3}-3\\alpha\\beta(\\alpha+\\beta)$.",
    "$\\alpha+\\beta=1$，$\\alpha\\beta=-3$，故 $\\alpha^{3}+\\beta^{3}=1^{3}-3(-3)(1)=1+9=10$。故选 A。",
    "$\\alpha+\\beta=1$ and $\\alpha\\beta=-3$, so $\\alpha^{3}+\\beta^{3}=1+9=10$. Answer A.")

mcq(3, 5, "inequalities", "二次不等式", "Quadratic inequalities",
    "解不等式 $(3+x)(1-2x)\\le\\dfrac15(x+3)(x-6)$。",
    "Solve the inequality $(3+x)(1-2x)\\le\\dfrac15(x+3)(x-6)$.",
    ["$-3\\le x\\le1$", "$1\\le x\\le3$", "$x\\le-3$ 或 $x\\ge1$", "$x\\le1$ 或 $x\\ge3$"], 2,
    "两边都有因子 $(x+3)$，须按 $x+3$ 的正负分类讨论。",
    "Both sides contain the factor $(x+3)$, so split into cases by its sign.",
    "当 $x>-3$（即 $x+3>0$）时，同除 $x+3$ 得 $1-2x\\le\\dfrac{x-6}{5}$，即 $5-10x\\le x-6$，$x\\ge1$；故 $x\\ge1$。当 $x<-3$ 时除以负数反向，得 $x\\le1$，故 $x<-3$。又 $x=-3$ 时两边均为 0，成立。故解为 $x\\le-3$ 或 $x\\ge1$。故选 C。",
    "For $x>-3$, dividing by $x+3>0$ gives $5-10x\\le x-6$, so $x\\ge1$. For $x<-3$ the inequality reverses, giving $x\\le1$, i.e. all $x<-3$. At $x=-3$ both sides vanish. Hence $x\\le-3$ or $x\\ge1$. Answer C.")

mcq(4, 5, "logarithms", "换底公式", "Change of base",
    "已知 $\\log_{2}3=a$，$\\log_{3}10=b$，则 $\\log_{3}5=$",
    "Given $\\log_{2}3=a$ and $\\log_{3}10=b$, then $\\log_{3}5=$",
    ["$\\dfrac{b-1}{a}$", "$\\dfrac{a-1}{b}$", "$\\dfrac{ab-1}{a}$", "$\\dfrac{1-ab}{a}$"], 2,
    "$\\log_{3}10=\\log_{3}2+\\log_{3}5$，而 $\\log_{3}2=\\dfrac1a$。",
    "$\\log_{3}10=\\log_{3}2+\\log_{3}5$ with $\\log_{3}2=\\dfrac1a$.",
    "$\\log_{3}2=\\dfrac{1}{\\log_{2}3}=\\dfrac1a$，故 $\\log_{3}5=b-\\dfrac1a=\\dfrac{ab-1}{a}$。故选 C。",
    "$\\log_{3}2=\\dfrac1a$, so $\\log_{3}5=b-\\dfrac1a=\\dfrac{ab-1}{a}$. Answer C.")

mcq(5, 5, "sequences", "前 n 项和", "Sum of the first $n$ terms",
    "一数列 $\\{a_{n}\\}$ 前 $n$ 项的和是 $S_{n}=3n^{2}-4n$，求 $a_{5}+a_{6}$。",
    "The sum of the first $n$ terms of a sequence is $S_{n}=3n^{2}-4n$. Find $a_{5}+a_{6}$.",
    ["$46$", "$48$", "$50$", "$52$"], 3,
    "$a_{5}+a_{6}=S_{6}-S_{4}$。",
    "$a_{5}+a_{6}=S_{6}-S_{4}$.",
    "$S_{6}=3(36)-24=84$，$S_{4}=3(16)-16=32$，故 $a_{5}+a_{6}=84-32=52$。故选 D。",
    "$S_{6}=108-24=84$ and $S_{4}=48-16=32$, so $a_{5}+a_{6}=52$. Answer D.")

mcq(6, 5, "surds", "根式的化简", "Simplifying surds",
    "已知 $\\sqrt{7+\\sqrt{48}}=m+\\sqrt{n}$，其中 $m$，$n$ 为整数，求 $2m+n$ 的值。",
    "Given $\\sqrt{7+\\sqrt{48}}=m+\\sqrt{n}$ where $m$ and $n$ are integers, find the value of $2m+n$.",
    ["$4$", "$5$", "$6$", "$7$"], 3,
    "$48=16\\times3$，凑成 $(a+b)^{2}$。",
    "Write $48=16\\times3$ and match $(a+b)^{2}$.",
    "$\\sqrt{48}=4\\sqrt3$，$7+4\\sqrt3=(2+\\sqrt3)^{2}$，故 $\\sqrt{7+\\sqrt{48}}=2+\\sqrt3$，$m=2$，$n=3$，$2m+n=7$。故选 D。",
    "$\\sqrt{48}=4\\sqrt3$ and $7+4\\sqrt3=(2+\\sqrt3)^{2}$, so $m=2$, $n=3$ and $2m+n=7$. Answer D.")

mcq(7, 5, "combinatorics", "多边形的对角线", "Diagonals of a polygon",
    "凸十边形有多少条对角线？",
    "How many diagonals does a convex decagon have?",
    ["$45$", "$35$", "$25$", "$15$"], 1,
    "每条对角线由一对顶点决定，再减去 10 条边。",
    "Each diagonal is determined by a pair of vertices; subtract the 10 sides.",
    "$C(10,2)-10=45-10=35$ 条。故选 B。",
    "$C(10,2)-10=45-10=35$. Answer B.")

mcq(8, 5, "statistics", "标准差", "Standard deviation",
    "已知数据 $4,5,7,4x$ 的标准差是 $\\sqrt{\\dfrac52}$，求整数 $x$ 的值。",
    "The standard deviation of the data $4,5,7,4x$ is $\\sqrt{\\dfrac52}$. Find the integer value of $x$.",
    ["$2$", "$4$", "$6$", "$8$"], 0,
    "平均数 $=4+x$，方差 $=\\dfrac{\\sum(x_{i}-\\bar x)^{2}}{4}=\\dfrac52$。",
    "The mean is $4+x$; the variance is $\\dfrac{\\sum(x_{i}-\\bar x)^{2}}{4}=\\dfrac52$.",
    "平均数 $\\bar x=\\dfrac{16+4x}{4}=4+x$。$(4-\\bar x)^{2}+(5-\\bar x)^{2}+(7-\\bar x)^{2}+(4x-\\bar x)^{2}=x^{2}+(1-x)^{2}+(3-x)^{2}+(3x-4)^{2}=12x^{2}-32x+26$。由 $\\dfrac{12x^{2}-32x+26}{4}=\\dfrac52$ 得 $3x^{2}-8x+4=0$，即 $(3x-2)(x-2)=0$，$x=2$ 或 $\\dfrac23$。取整数 $x=2$。故选 A。",
    "The mean is $4+x$ and the sum of squared deviations is $12x^{2}-32x+26$. Setting it over 4 equal to $\\dfrac52$ gives $3x^{2}-8x+4=0$, so $x=2$ or $\\dfrac23$; the integer is $x=2$. Answer A.")

mcq(9, 6, "normal", "标准常态分布", "Standard normal distribution",
    "已知 $Z\\sim N(0,1)$，$P(Z>0.3)=0.3821$，$P(Z>1.6)=0.0548$，求 $P(0.3\\le Z\\le1.6)$。",
    "Given $Z\\sim N(0,1)$, $P(Z>0.3)=0.3821$ and $P(Z>1.6)=0.0548$, find $P(0.3\\le Z\\le1.6)$.",
    ["$0.0548$", "$0.3273$", "$0.3821$", "$0.4369$"], 1,
    "$P(0.3\\le Z\\le1.6)=P(Z>0.3)-P(Z>1.6)$。",
    "$P(0.3\\le Z\\le1.6)=P(Z>0.3)-P(Z>1.6)$.",
    "$P(0.3\\le Z\\le1.6)=0.3821-0.0548=0.3273$。故选 B。",
    "$P(0.3\\le Z\\le1.6)=0.3821-0.0548=0.3273$. Answer B.")

mcq(10, 6, "lines", "截距与中点", "Intercepts and midpoints",
    "设直线 $x-3y=12$ 与两坐标轴的交点为 $P$ 及 $Q$，求 $PQ$ 中点的坐标。",
    "The line $x-3y=12$ meets the coordinate axes at $P$ and $Q$. Find the coordinates of the midpoint of $PQ$.",
    ["$(12,-4)$", "$(6,-2)$", "$(3,-1)$", "$(1.5,0.5)$"], 1,
    "分别令 $y=0$、$x=0$ 求两截距。",
    "Put $y=0$ and $x=0$ to find the two intercepts.",
    "$y=0$ 时 $x=12$，得 $(12,0)$；$x=0$ 时 $y=-4$，得 $(0,-4)$。中点 $(6,-2)$。故选 B。",
    "The intercepts are $(12,0)$ and $(0,-4)$, so the midpoint is $(6,-2)$. Answer B.")

mcq(11, 6, "circles", "点与圆的最远距离", "Greatest distance from a point to a circle",
    "求由点 $A(7,5)$ 到圆 $x^{2}+y^{2}-6x-4y+9=0$ 的最长距离。",
    "Find the greatest distance from the point $A(7,5)$ to the circle $x^{2}+y^{2}-6x-4y+9=0$.",
    ["$2$", "$3$", "$5$", "$7$"], 3,
    "配方求圆心与半径，最长距离 $=d+r$。",
    "Complete the square for the centre and radius; the greatest distance is $d+r$.",
    "圆为 $(x-3)^{2}+(y-2)^{2}=4$，圆心 $(3,2)$，$r=2$。$d=\\sqrt{(7-3)^{2}+(5-2)^{2}}=5$，故最长距离 $=5+2=7$。故选 D。",
    "The circle is $(x-3)^{2}+(y-2)^{2}=4$ with centre $(3,2)$ and $r=2$. Here $d=5$, so the greatest distance is $7$. Answer D.")

mcq(12, 6, "trig-equations", "三角方程", "Trigonometric equations",
    "求方程式 $\\tan x=2\\sin x$ 在区间 $(0,2\\pi]$ 内的解的个数。",
    "Find the number of roots of $\\tan x=2\\sin x$ in the interval $(0,2\\pi]$.",
    ["$1$", "$2$", "$3$", "$4$"], 3,
    "化为 $\\sin x\\left(\\dfrac{1}{\\cos x}-2\\right)=0$。",
    "Rewrite as $\\sin x\\left(\\dfrac{1}{\\cos x}-2\\right)=0$.",
    "$\\dfrac{\\sin x}{\\cos x}=2\\sin x\\Rightarrow\\sin x\\left(\\dfrac{1}{\\cos x}-2\\right)=0$，故 $\\sin x=0$ 或 $\\cos x=\\dfrac12$。前者 $x=\\pi,2\\pi$；后者 $x=\\dfrac{\\pi}{3},\\dfrac{5\\pi}{3}$。共 4 个解。故选 D。",
    "$\\sin x\\left(\\dfrac{1}{\\cos x}-2\\right)=0$, so $\\sin x=0$ or $\\cos x=\\dfrac12$. The first gives $x=\\pi,2\\pi$ and the second $x=\\dfrac{\\pi}{3},\\dfrac{5\\pi}{3}$: four roots. Answer D.")

mcq(13, 6, "triangles", "余弦定理", "Cosine rule",
    "在 $\\triangle ABC$ 中，若 $a:b:c=2:3:4$，求 $\\cos A$ 的值。",
    "In $\\triangle ABC$, if $a:b:c=2:3:4$, find the value of $\\cos A$.",
    ["$\\dfrac38$", "$-\\dfrac38$", "$\\dfrac78$", "$-\\dfrac78$"], 2,
    "令 $a=2k$，$b=3k$，$c=4k$，用余弦定理。",
    "Put $a=2k$, $b=3k$, $c=4k$ and use the cosine rule.",
    "$\\cos A=\\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\\dfrac{9k^{2}+16k^{2}-4k^{2}}{2(3k)(4k)}=\\dfrac{21}{24}=\\dfrac78$。故选 C。",
    "$\\cos A=\\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\\dfrac{9+16-4}{24}=\\dfrac78$. Answer C.")

mcq(14, 6, "spherical", "纬线上的距离", "Distance along a parallel",
    "一架飞机沿着纬线从 $K(35^{\\circ}\\text{N},37^{\\circ}\\text{W})$ 向东飞行至 $L(35^{\\circ}\\text{N},33^{\\circ}\\text{E})$，求其飞行距离。",
    "An aeroplane flies east along the parallel from $K(35^{\\circ}\\text{N},37^{\\circ}\\text{W})$ to $L(35^{\\circ}\\text{N},33^{\\circ}\\text{E})$. Find the distance flown.",
    ["$3440$ 海里", "$3354$ 海里", "$3522$ 海里", "$4200$ 海里"], 0,
    "同一纬线上经度差 $1^{\\circ}$ 的距离为 $60\\cos\\varphi$ 海里。",
    "On a parallel, one degree of longitude is $60\\cos\\varphi$ nautical miles.",
    "经度差 $=37^{\\circ}+33^{\\circ}=70^{\\circ}$，距离 $=70\\times60\\cos35^{\\circ}=4200(0.81915)\\approx3440$ 海里。故选 A。",
    "The longitude difference is $70^{\\circ}$, so the distance is $70\\times60\\cos35^{\\circ}=4200(0.81915)\\approx3440$ n mi. Answer A.",
    opten=[{"zh": "3440 海里", "en": "3440 nautical miles"}, {"zh": "3354 海里", "en": "3354 nautical miles"}, {"zh": "3522 海里", "en": "3522 nautical miles"}, {"zh": "4200 海里", "en": "4200 nautical miles"}])

mcq(15, 6, "trig-equations", "半角与二倍角", "Half-angle and double-angle formulae",
    "若 $\\sin x:\\sin\\dfrac{x}{2}=6:5$，求 $\\sin x$ 的值。",
    "If $\\sin x:\\sin\\dfrac{x}{2}=6:5$, find the value of $\\sin x$.",
    ["$\\dfrac35$ 或 $-\\dfrac12$", "$\\dfrac45$ 或 $-\\dfrac13$", "$\\dfrac{12}{25}$ 或 $-\\dfrac25$", "$\\dfrac{24}{25}$ 或 $-\\dfrac45$"], 3,
    "$\\sin x=2\\sin\\dfrac{x}{2}\\cos\\dfrac{x}{2}$，先求 $\\cos\\dfrac{x}{2}$。",
    "$\\sin x=2\\sin\\dfrac{x}{2}\\cos\\dfrac{x}{2}$; find $\\cos\\dfrac{x}{2}$ first.",
    "设 $\\sin\\dfrac{x}{2}=s\\ne0$，则 $\\sin x=\\dfrac65s$。又 $\\sin x=2s\\cos\\dfrac{x}{2}$，故 $2\\cos\\dfrac{x}{2}=\\dfrac65$，$\\cos\\dfrac{x}{2}=\\dfrac35$，$s=\\pm\\dfrac45$。于是 $\\sin x=\\dfrac65\\left(\\pm\\dfrac45\\right)=\\pm\\dfrac{24}{25}$。故选 D。",
    "Let $\\sin\\dfrac{x}{2}=s\\ne0$; then $\\sin x=\\dfrac65s$. As $\\sin x=2s\\cos\\dfrac{x}{2}$, $\\cos\\dfrac{x}{2}=\\dfrac35$ and $s=\\pm\\dfrac45$, so $\\sin x=\\pm\\dfrac{24}{25}$. Answer D.")

mcq(16, 6, "limits", "有理函数的极限", "Limits of rational functions",
    "求 $\\lim\\limits_{x\\to\\infty}\\dfrac{5x^{3}+8}{(x^{2}-1)(x+2)}$。",
    "Evaluate $\\lim\\limits_{x\\to\\infty}\\dfrac{5x^{3}+8}{(x^{2}-1)(x+2)}$.",
    ["$5$", "$4$", "$2$", "$1$"], 0,
    "分子分母同除以 $x^{3}$。",
    "Divide numerator and denominator by $x^{3}$.",
    "分母 $=x^{3}+2x^{2}-x-2$，分子分母同除 $x^{3}$ 得 $\\dfrac{5+\\frac{8}{x^{3}}}{1+\\frac2x-\\frac1{x^{2}}-\\frac2{x^{3}}}\\to5$。故选 A。",
    "The denominator is $x^{3}+2x^{2}-x-2$; dividing by $x^{3}$ gives a limit of $5$. Answer A.")

mcq(17, 7, "derivatives", "极小值", "Minimum value",
    "求函数 $f(x)=x+\\dfrac9x$ 的极小值。",
    "Find the minimum value of $f(x)=x+\\dfrac9x$.",
    ["$3$", "$6$", "$9$", "$12$"], 1,
    "在 $x>0$ 上 $f'(x)=1-\\dfrac{9}{x^{2}}$。",
    "For $x>0$, $f'(x)=1-\\dfrac{9}{x^{2}}$.",
    "$f'(x)=1-\\dfrac{9}{x^{2}}=0\\Rightarrow x=3$（$x>0$）。$f''(x)=\\dfrac{18}{x^{3}}>0$，故为极小值，$f(3)=3+3=6$。故选 B。",
    "$f'(x)=1-\\dfrac{9}{x^{2}}=0$ gives $x=3$ for $x>0$; $f''(x)=\\dfrac{18}{x^{3}}>0$, so $f(3)=6$ is a minimum. Answer B.")

mcq(18, 7, "derivatives", "隐函数求导与法线", "Implicit differentiation and normals",
    "求曲线 $2x^{2}y+xy^{2}=3$ 在点 $(1,1)$ 处的法线斜率。",
    "Find the gradient of the normal to the curve $2x^{2}y+xy^{2}=3$ at the point $(1,1)$.",
    ["$\\dfrac45$", "$-\\dfrac45$", "$\\dfrac54$", "$-\\dfrac54$"], 0,
    "先求 $\\dfrac{dy}{dx}$，法线斜率取其负倒数。",
    "Find $\\dfrac{dy}{dx}$ first; the normal's gradient is its negative reciprocal.",
    "两边对 $x$ 求导：$4xy+2x^{2}y'+y^{2}+2xyy'=0$，故 $y'=\\dfrac{-(4xy+y^{2})}{2x^{2}+2xy}$。在 $(1,1)$：$y'=\\dfrac{-5}{4}$，法线斜率 $=\\dfrac45$。故选 A。",
    "Differentiating gives $4xy+2x^{2}y'+y^{2}+2xyy'=0$, so $y'=\\dfrac{-(4xy+y^{2})}{2x^{2}+2xy}$. At $(1,1)$, $y'=-\\dfrac54$ and the normal's gradient is $\\dfrac45$. Answer A.")

mcq(19, 7, "integration", "定积分的性质", "Properties of definite integrals",
    "已知 $\\int_{1}^{5}f(x)\\,dx=8$，$\\int_{1}^{2}f(x)\\,dx=3$，求 $\\int_{2}^{5}f(x)\\,dx$。",
    "Given $\\int_{1}^{5}f(x)\\,dx=8$ and $\\int_{1}^{2}f(x)\\,dx=3$, find $\\int_{2}^{5}f(x)\\,dx$.",
    ["$3$", "$5$", "$8$", "$11$"], 1,
    "$\\int_{1}^{5}=\\int_{1}^{2}+\\int_{2}^{5}$。",
    "$\\int_{1}^{5}=\\int_{1}^{2}+\\int_{2}^{5}$.",
    "$\\int_{2}^{5}f(x)dx=8-3=5$。故选 B。",
    "$\\int_{2}^{5}f(x)dx=8-3=5$. Answer B.")

mcq(20, 7, "integration", "微积分基本定理", "Fundamental theorem of calculus",
    "已知 $f(x)=\\dfrac{d}{dx}\\left(\\dfrac{\\cos x}{1+\\sin x}\\right)$，求 $\\int_{0}^{\\pi}f(x)\\,dx$。",
    "Given $f(x)=\\dfrac{d}{dx}\\left(\\dfrac{\\cos x}{1+\\sin x}\\right)$, find $\\int_{0}^{\\pi}f(x)\\,dx$.",
    ["$-1$", "$1$", "$-2$", "$2$"], 2,
    "$\\int_{0}^{\\pi}f(x)dx=\\left[\\dfrac{\\cos x}{1+\\sin x}\\right]_{0}^{\\pi}$。",
    "$\\int_{0}^{\\pi}f(x)dx=\\left[\\dfrac{\\cos x}{1+\\sin x}\\right]_{0}^{\\pi}$.",
    "上限 $x=\\pi$：$\\dfrac{-1}{1+0}=-1$；下限 $x=0$：$\\dfrac{1}{1+0}=1$。故积分 $=-1-1=-2$。故选 C。",
    "At $x=\\pi$ the value is $-1$; at $x=0$ it is $1$. The integral is $-1-1=-2$. Answer C.")

# ==================== 试卷二 甲组 ====================
q2(1, 9, "p2jia", "4%", "functions", "反函数", "Inverse functions",
   [{"label": "(a)", "marks": "3%",
     "zh": "已知函数 $f(x)=a+\\dfrac{b}{x+5}$ 且 $f(-4)=-1$，$f(-1)=2$，求 $a$ 及 $b$ 的值。",
     "en": "Given $f(x)=a+\\dfrac{b}{x+5}$ with $f(-4)=-1$ and $f(-1)=2$, find the values of $a$ and $b$."},
    {"label": "(b)", "marks": "1%",
     "zh": "求 $f^{-1}(x)$。",
     "en": "Find $f^{-1}(x)$."}],
   "(a) 代入两点得联立方程；(b) 令 $y=f(x)$ 反解 $x$。",
   "(a) Substitute the two points to get simultaneous equations; (b) let $y=f(x)$ and solve for $x$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$f(-4)=a+b=-1$；$f(-1)=a+\\dfrac b4=2$。两式相减：$\\dfrac{3b}{4}=-3\\Rightarrow b=-4$，故 $a=3$。即 $f(x)=3-\\dfrac{4}{x+5}$。",
     "textEn": "$f(-4)=a+b=-1$ and $f(-1)=a+\\dfrac b4=2$. Subtracting gives $\\dfrac{3b}{4}=-3$, so $b=-4$ and $a=3$, i.e. $f(x)=3-\\dfrac{4}{x+5}$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "令 $y=3-\\dfrac{4}{x+5}$，则 $x+5=\\dfrac{4}{3-y}$，$x=-5+\\dfrac{4}{y-3}$。故 $f^{-1}(x)=-5+\\dfrac{4}{x-3}$（$x\\ne3$）。",
     "textEn": "From $y=3-\\dfrac{4}{x+5}$, $x+5=\\dfrac{4}{3-y}$, so $f^{-1}(x)=-5+\\dfrac{4}{x-3}$ for $x\\ne3$."}])

q2(2, 9, "p2jia", "4%", "trigonometry", "任意角的三角函数", "Trigonometric ratios of any angle",
   [{"label": "(a)", "marks": "4%",
     "zh": "已知 $\\tan43^{\\circ}=\\dfrac ab$，其中 $a,b>0$，试以 $a$ 及 $b$ 表示 $\\sin2023^{\\circ}$。",
     "en": "Given $\\tan43^{\\circ}=\\dfrac ab$ with $a,b>0$, express $\\sin2023^{\\circ}$ in terms of $a$ and $b$."}],
   "$2023^{\\circ}=5\\times360^{\\circ}+223^{\\circ}$，再用 $\\sin223^{\\circ}=-\\sin43^{\\circ}$。",
   "$2023^{\\circ}=5\\times360^{\\circ}+223^{\\circ}$, and $\\sin223^{\\circ}=-\\sin43^{\\circ}$.",
   [{"label": "化简角", "labelEn": "Reduce the angle",
     "text": "$2023^{\\circ}-5(360^{\\circ})=223^{\\circ}$，$\\sin223^{\\circ}=-\\sin43^{\\circ}$。",
     "textEn": "$2023^{\\circ}-5(360^{\\circ})=223^{\\circ}$ and $\\sin223^{\\circ}=-\\sin43^{\\circ}$."},
    {"label": "用 $a,b$ 表示", "labelEn": "In terms of $a,b$",
     "text": "由 $\\tan43^{\\circ}=\\dfrac ab$ 得 $\\sin43^{\\circ}=\\dfrac{a}{\\sqrt{a^{2}+b^{2}}}$，故 $\\sin2023^{\\circ}=-\\dfrac{a}{\\sqrt{a^{2}+b^{2}}}$。",
     "textEn": "From $\\tan43^{\\circ}=\\dfrac ab$, $\\sin43^{\\circ}=\\dfrac{a}{\\sqrt{a^{2}+b^{2}}}$, so $\\sin2023^{\\circ}=-\\dfrac{a}{\\sqrt{a^{2}+b^{2}}}$."}])

q2(3, 9, "p2jia", "4%", "coordinates", "垂足与分点比", "Foot of perpendicular and ratio",
   [{"label": "(a)", "marks": "3%",
     "zh": "求点 $P$ 的坐标，其中点 $P$ 是由点 $A(4,6)$ 到线段 $BC$ 上的垂足，$B(-3,5)$，$C(9,-4)$。",
     "en": "Find the coordinates of $P$, the foot of the perpendicular from $A(4,6)$ to the line segment $BC$ with $B(-3,5)$ and $C(9,-4)$."},
    {"label": "(b)", "marks": "1%",
     "zh": "求 $BP:PC$。",
     "en": "Find the ratio $BP:PC$."}],
   "$\\overrightarrow{BC}=(12,-9)$，设 $P=B+t(4,-3)$，用 $\\overrightarrow{AP}\\cdot\\overrightarrow{BC}=0$。",
   "$\\overrightarrow{BC}=(12,-9)$; write $P=B+t(4,-3)$ and use $\\overrightarrow{AP}\\cdot\\overrightarrow{BC}=0$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$\\overrightarrow{BC}=(12,-9)=3(4,-3)$，取方向 $(4,-3)$，$P=(-3+4t,\\ 5-3t)$。$\\overrightarrow{AP}=(4t-7,\\ -3t-1)$。$\\overrightarrow{AP}\\cdot(4,-3)=4(4t-7)-3(-3t-1)=25t-25=0\\Rightarrow t=1$。故 $P=(1,2)$。",
     "textEn": "$\\overrightarrow{BC}=3(4,-3)$, so take $P=(-3+4t,5-3t)$ and $\\overrightarrow{AP}=(4t-7,-3t-1)$. Then $\\overrightarrow{AP}\\cdot(4,-3)=25t-25=0$, so $t=1$ and $P=(1,2)$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "$t=1$ 而 $C$ 对应 $t=3$，故 $BP:PC=1:2$。",
     "textEn": "Here $t=1$ while $C$ corresponds to $t=3$, so $BP:PC=1:2$."}])

q2(4, 9, "p2jia", "4%", "integration", "积分与换元", "Integration and substitution",
   [{"label": "(a)", "marks": "2%",
     "zh": "已知 $y=\\dfrac{3}{(2x+1)^{2}}$ 且 $\\dfrac{dy}{dx}=-6g(x)$，求 $\\displaystyle\\int_{0}^{1}\\left[2+g(x)\\right]dx$。",
     "en": "Given $y=\\dfrac{3}{(2x+1)^{2}}$ and $\\dfrac{dy}{dx}=-6g(x)$, find $\\displaystyle\\int_{0}^{1}\\left[2+g(x)\\right]dx$."},
    {"label": "(b)", "marks": "2%",
     "zh": "求 $\\displaystyle\\int\\dfrac{8x}{\\sqrt{4x^{2}+3}}\\,dx$。",
     "en": "Find $\\displaystyle\\int\\dfrac{8x}{\\sqrt{4x^{2}+3}}\\,dx$."}],
   "(a) 先由 $y'$ 定出 $g(x)$；(b) 令 $u=4x^{2}+3$。",
   "(a) Obtain $g(x)$ from $y'$; (b) let $u=4x^{2}+3$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$\\dfrac{dy}{dx}=3(-2)(2x+1)^{-3}(2)=-\\dfrac{12}{(2x+1)^{3}}=-6g(x)$，故 $g(x)=\\dfrac{2}{(2x+1)^{3}}$。$\\displaystyle\\int_{0}^{1}\\dfrac{2}{(2x+1)^{3}}dx=\\left[-\\dfrac{1}{2(2x+1)^{2}}\\right]_{0}^{1}=-\\dfrac{1}{18}+\\dfrac12=\\dfrac49$。故原式 $=2+\\dfrac49=\\dfrac{22}{9}\\approx2.44$。",
     "textEn": "$\\dfrac{dy}{dx}=-\\dfrac{12}{(2x+1)^{3}}=-6g(x)$, so $g(x)=\\dfrac{2}{(2x+1)^{3}}$. Then $\\int_{0}^{1}g\\,dx=\\left[-\\dfrac{1}{2(2x+1)^{2}}\\right]_{0}^{1}=\\dfrac49$ and the integral is $2+\\dfrac49=\\dfrac{22}{9}$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "令 $u=4x^{2}+3$，$du=8x\\,dx$：$\\displaystyle\\int u^{-\\frac12}du=2\\sqrt{u}+C=2\\sqrt{4x^{2}+3}+C$。",
     "textEn": "With $u=4x^{2}+3$ and $du=8x\\,dx$, the integral is $2\\sqrt{u}+C=2\\sqrt{4x^{2}+3}+C$."}])

q2(5, 9, "p2jia", "4%", "statistics", "加入新数据后的平均数与方差", "Mean and variance after adding a value",
   [{"label": "(a)", "marks": "4%",
     "zh": "已知九个数的平均数是 5，其平方和为 400。若将 10 加到这组数中，求这十个数的平均数及方差。",
     "en": "Nine numbers have mean 5 and sum of squares 400. If 10 is added to the set, find the mean and variance of the ten numbers."}],
   "原九个数之和 $=45$，平方和 $=400$；加入 10 后平方和 $=500$。",
   "The nine numbers total 45 with sum of squares 400; after adding 10 the sum of squares is 500.",
   [{"label": "平均数", "labelEn": "Mean",
     "text": "原总和 $=9\\times5=45$，加入 10 后总和 $=55$，平均数 $=\\dfrac{55}{10}=5.5$。",
     "textEn": "The original total is $45$; after adding 10 it is $55$, so the mean is $5.5$."},
    {"label": "方差", "labelEn": "Variance",
     "text": "平方和 $=400+10^{2}=500$，方差 $=\\dfrac{500}{10}-5.5^{2}=50-30.25=19.75$。",
     "textEn": "The sum of squares becomes $400+100=500$, so the variance is $\\dfrac{500}{10}-5.5^{2}=19.75$."}])

# ==================== 试卷二 乙组 ====================
q2(6, 10, "p2yi4", "10%", "equations", "无理方程与指数方程", "Equations with surds and indices",
   [{"label": "(a)", "marks": "5%",
     "zh": "解无理方程式 $\\sqrt{2x+8}-\\sqrt{6x+1}=1$。",
     "en": "Solve the irrational equation $\\sqrt{2x+8}-\\sqrt{6x+1}=1$."},
    {"label": "(b)", "marks": "5%",
     "zh": "解指数方程式 $4^{x}-12\\left(2^{x}\\right)+32=0$。",
     "en": "Solve the equation $4^{x}-12\\left(2^{x}\\right)+32=0$."}],
   "(a) 移项后平方两次，最后必须检验；(b) 令 $u=2^{x}$。",
   "(a) Rearrange and square twice, then check; (b) let $u=2^{x}$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$\\sqrt{2x+8}=1+\\sqrt{6x+1}$，平方得 $2x+8=6x+2+2\\sqrt{6x+1}$，即 $3-2x=\\sqrt{6x+1}$（需 $x\\le\\dfrac32$）。再平方：$9-12x+4x^{2}=6x+1\\Rightarrow2x^{2}-9x+4=0\\Rightarrow x=4$ 或 $x=\\dfrac12$。$x=4$ 使 $3-2x<0$，舍去；$x=\\dfrac12$ 检验：$\\sqrt9-\\sqrt4=1$ 成立。故 $x=\\dfrac12$。",
     "textEn": "From $\\sqrt{2x+8}=1+\\sqrt{6x+1}$ we get $3-2x=\\sqrt{6x+1}$ (so $x\\le\\dfrac32$), then $2x^{2}-9x+4=0$, giving $x=4$ or $x=\\dfrac12$. $x=4$ fails the condition; $x=\\dfrac12$ checks: $3-2=1$. Hence $x=\\dfrac12$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "令 $u=2^{x}>0$：$u^{2}-12u+32=0\\Rightarrow(u-4)(u-8)=0$，故 $u=4$ 或 $u=8$，即 $x=2$ 或 $x=3$。",
     "textEn": "Let $u=2^{x}>0$: $u^{2}-12u+32=0$, so $u=4$ or $u=8$, giving $x=2$ or $x=3$."}])

q2(7, 10, "p2yi4", "10%", "binomial", "二项式、对数方程与复合函数", "Binomial expansion, logarithmic equations and composites",
   [{"label": "(a)", "marks": "4%",
     "zh": "求 $\\left(3x^{2}-\\dfrac{1}{\\sqrt x}\\right)^{6}$ 的展开式中 $x^{2}$ 的系数。",
     "en": "Find the coefficient of $x^{2}$ in the expansion of $\\left(3x^{2}-\\dfrac{1}{\\sqrt x}\\right)^{6}$."},
    {"label": "(b)", "marks": "3%",
     "zh": "解对数方程式 $\\log_{4}x+\\log_{x}16=3$。",
     "en": "Solve the logarithmic equation $\\log_{4}x+\\log_{x}16=3$."},
    {"label": "(c)", "marks": "3%",
     "zh": "已知 $f:x\\mapsto x+2$，$g\\circ f:x\\mapsto x^{2}+4x+8$，求函数 $g$。",
     "en": "Given $f:x\\mapsto x+2$ and $g\\circ f:x\\mapsto x^{2}+4x+8$, find the function $g$."}],
   "(a) 通项的指数为 $12-\\dfrac52r$；(b) 令 $t=\\log_{4}x$；(c) 令 $u=x+2$。",
   "(a) The general term has index $12-\\dfrac52r$; (b) let $t=\\log_{4}x$; (c) put $u=x+2$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$T_{r+1}=C(6,r)(3x^{2})^{6-r}\\left(-x^{-\\frac12}\\right)^{r}$，指数为 $12-\\dfrac52r$。令其等于 2 得 $r=4$：系数 $=C(6,4)\\cdot3^{2}\\cdot(-1)^{4}=15\\times9=135$。",
     "textEn": "$T_{r+1}=C(6,r)(3x^{2})^{6-r}\\left(-x^{-\\frac12}\\right)^{r}$ has index $12-\\dfrac52r$; setting it to 2 gives $r=4$ and coefficient $C(6,4)\\cdot9=135$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "令 $t=\\log_{4}x$，则 $\\log_{x}16=\\dfrac{2}{t}$，方程化为 $t+\\dfrac2t=3\\Rightarrow t^{2}-3t+2=0$，$t=1$ 或 $t=2$，故 $x=4$ 或 $x=16$。",
     "textEn": "Let $t=\\log_{4}x$; then $\\log_{x}16=\\dfrac2t$ and $t^{2}-3t+2=0$, so $t=1$ or $2$, giving $x=4$ or $x=16$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "$g(x+2)=x^{2}+4x+8$。令 $u=x+2$，则 $x=u-2$：$g(u)=(u-2)^{2}+4(u-2)+8=u^{2}+4$。故 $g(x)=x^{2}+4$。",
     "textEn": "$g(x+2)=x^{2}+4x+8$. Putting $u=x+2$, $g(u)=(u-2)^{2}+4(u-2)+8=u^{2}+4$, so $g(x)=x^{2}+4$."}])

q2(8, 10, "p2yi4", "10%", "trigonometry", "三角恒等式与立体几何", "Trigonometric identity and solid geometry",
   [{"label": "(a)", "marks": "4%",
     "zh": "证明 $\\dfrac{\\sin\\theta}{1+\\cos\\theta}+\\dfrac{1+\\cos\\theta}{\\sin\\theta}=2\\csc\\theta$。",
     "en": "Prove that $\\dfrac{\\sin\\theta}{1+\\cos\\theta}+\\dfrac{1+\\cos\\theta}{\\sin\\theta}=2\\csc\\theta$."},
    {"label": "(b)", "marks": "6%",
     "zh": "图 1 所示是一个长方体，其中 $AB=8\\ \\text{cm}$，$BC=6\\ \\text{cm}$，$CG=4\\ \\text{cm}$，求 $\\angle AHC$（答案准确至 $0.01^{\\circ}$）。",
     "en": "Figure 1 shows a cuboid with $AB=8\\ \\text{cm}$, $BC=6\\ \\text{cm}$ and $CG=4\\ \\text{cm}$. Find $\\angle AHC$ (correct to $0.01^{\\circ}$)."}],
   "(a) 通分后分子化为 $2(1+\\cos\\theta)$；(b) 用空间坐标求 $AH$、$HC$、$AC$ 再用余弦定理。",
   "(a) Over a common denominator the numerator becomes $2(1+\\cos\\theta)$; (b) use coordinates for $AH$, $HC$, $AC$ and the cosine rule.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "左边 $=\\dfrac{\\sin^{2}\\theta+(1+\\cos\\theta)^{2}}{(1+\\cos\\theta)\\sin\\theta}=\\dfrac{\\sin^{2}\\theta+1+2\\cos\\theta+\\cos^{2}\\theta}{(1+\\cos\\theta)\\sin\\theta}=\\dfrac{2+2\\cos\\theta}{(1+\\cos\\theta)\\sin\\theta}=\\dfrac{2}{\\sin\\theta}=2\\csc\\theta$。",
     "textEn": "LHS $=\\dfrac{\\sin^{2}\\theta+1+2\\cos\\theta+\\cos^{2}\\theta}{(1+\\cos\\theta)\\sin\\theta}=\\dfrac{2+2\\cos\\theta}{(1+\\cos\\theta)\\sin\\theta}=\\dfrac{2}{\\sin\\theta}=2\\csc\\theta$."},
    {"label": "(b) 三边长", "labelEn": "(b) The three lengths",
     "text": "取 $A(0,0,0)$，$B(8,0,0)$，$C(8,6,0)$，$H(0,6,4)$。$AC=\\sqrt{8^{2}+6^{2}}=10$；$AH=\\sqrt{0+36+16}=\\sqrt{52}$；$HC=\\sqrt{8^{2}+0+4^{2}}=\\sqrt{80}$。",
     "textEn": "Take $A(0,0,0)$, $B(8,0,0)$, $C(8,6,0)$, $H(0,6,4)$. Then $AC=10$, $AH=\\sqrt{52}$ and $HC=\\sqrt{80}$."},
    {"label": "(b) 求角", "labelEn": "(b) The angle",
     "text": "$\\cos\\angle AHC=\\dfrac{AH^{2}+HC^{2}-AC^{2}}{2(AH)(HC)}=\\dfrac{52+80-100}{2\\sqrt{52}\\sqrt{80}}=\\dfrac{32}{128.996}\\approx0.2481$，故 $\\angle AHC\\approx75.64^{\\circ}$。",
     "textEn": "$\\cos\\angle AHC=\\dfrac{52+80-100}{2\\sqrt{52}\\sqrt{80}}\\approx0.2481$, so $\\angle AHC\\approx75.64^{\\circ}$."}],
   figure={"src": "fig-box.svg", "alt": "长方体 ABCDEFGH 与 ∠AHC", "caption": "图 1（乙 8）", "captionEn": "Figure 1 (Q8)"})

q2(9, 10, "p2yi4", "10%", "coordinates", "平行线距离与平行四边形", "Distance between parallel lines and a parallelogram",
   [{"label": "(a)", "marks": "4%",
     "zh": "求两条平行线 $8x+6y-5=0$ 与 $16x+12y+65=0$ 之间的距离。",
     "en": "Find the distance between the parallel lines $8x+6y-5=0$ and $16x+12y+65=0$."},
    {"label": "(b)", "marks": "6%",
     "zh": "一个平行四边形 $PQRS$ 的顶点为 $P(0,4)$，$Q(4,2)$，$R(\\alpha,\\beta)$ 及 $S(-2,-2)$。求两对角线的交点 $A$。据此，利用 $\\triangle APQ$ 的面积求 $PQRS$ 的面积。",
     "en": "A parallelogram $PQRS$ has vertices $P(0,4)$, $Q(4,2)$, $R(\\alpha,\\beta)$ and $S(-2,-2)$. Find the intersection $A$ of its diagonals. Hence, using the area of $\\triangle APQ$, find the area of $PQRS$."}],
   "(a) 先把两式化为同系数，再用 $d=\\dfrac{|C_{1}-C_{2}|}{\\sqrt{A^{2}+B^{2}}}$；(b) 对角线互相平分。",
   "(a) Make the coefficients equal, then use $d=\\dfrac{|C_{1}-C_{2}|}{\\sqrt{A^{2}+B^{2}}}$; (b) the diagonals bisect each other.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$16x+12y+65=0$ 两边除以 2 得 $8x+6y+32.5=0$。$d=\\dfrac{|32.5-(-5)|}{\\sqrt{64+36}}=\\dfrac{37.5}{10}=3.75$。",
     "textEn": "Dividing the second equation by 2 gives $8x+6y+32.5=0$, so $d=\\dfrac{|32.5+5|}{10}=3.75$."},
    {"label": "(b) 交点与 $R$", "labelEn": "(b) Intersection and $R$",
     "text": "$A$ 为 $QS$ 的中点：$A=\\left(\\dfrac{4-2}{2},\\dfrac{2-2}{2}\\right)=(1,0)$。又 $A$ 是 $PR$ 的中点，故 $R=2A-P=(2,-4)$，即 $\\alpha=2$，$\\beta=-4$。",
     "textEn": "$A$ is the midpoint of $QS$: $A=(1,0)$. As $A$ is also the midpoint of $PR$, $R=2A-P=(2,-4)$, so $\\alpha=2$, $\\beta=-4$."},
    {"label": "(b) 面积", "labelEn": "(b) Area",
     "text": "$\\triangle APQ$ 的面积 $=\\dfrac12\\left|x_{P}y_{Q}+x_{Q}y_{A}+x_{A}y_{P}-(y_{P}x_{Q}+y_{Q}x_{A}+y_{A}x_{P})\\right|=\\dfrac12\\left|0+0+4-(16+2+0)\\right|=7$。平行四边形被对角线分成 4 个等积三角形，故面积 $=4\\times7=28$ 平方单位。",
     "textEn": "Area of $\\triangle APQ=\\dfrac12\\left|0+0+4-(16+2+0)\\right|=7$. The diagonals split the parallelogram into four equal triangles, so its area is $4\\times7=28$ square units."}])

q2(10, 11, "p2yi4", "10%", "calculus", "函数的增减、极值与法线", "Increasing/decreasing, extrema and normals",
   [{"label": "(a)(i)", "marks": "3%",
     "zh": "求函数 $f(x)=4x^{3}+6x^{2}-5$ 为增函数与减函数的区间。",
     "en": "Find the intervals on which $f(x)=4x^{3}+6x^{2}-5$ is increasing and decreasing."},
    {"label": "(a)(ii)", "marks": "3%",
     "zh": "求函数 $f$ 的极值。",
     "en": "Find the extreme values of $f$."},
    {"label": "(b)", "marks": "4%",
     "zh": "已知一曲线 $x^{2}-xy-y^{2}=1$ 在点 $P$ 的法线斜率是 $\\dfrac47$，求点 $P$ 的坐标。",
     "en": "The normal to the curve $x^{2}-xy-y^{2}=1$ at $P$ has gradient $\\dfrac47$. Find the coordinates of $P$."}],
   "(a) $f'(x)=12x(x+1)$；(b) 法线斜率 $\\dfrac47$ 即切线斜率 $-\\dfrac74$。",
   "(a) $f'(x)=12x(x+1)$; (b) a normal of gradient $\\dfrac47$ means a tangent of gradient $-\\dfrac74$.",
   [{"label": "(a)(i)", "labelEn": "(a)(i)",
     "text": "$f'(x)=12x^{2}+12x=12x(x+1)$。$x<-1$ 或 $x>0$ 时 $f'>0$（递增）；$-1<x<0$ 时 $f'<0$（递减）。",
     "textEn": "$f'(x)=12x(x+1)$: positive for $x<-1$ or $x>0$ (increasing) and negative for $-1<x<0$ (decreasing)."},
    {"label": "(a)(ii)", "labelEn": "(a)(ii)",
     "text": "$x=-1$ 处由增转减，极大值 $f(-1)=-4+6-5=-3$；$x=0$ 处由减转增，极小值 $f(0)=-5$。",
     "textEn": "At $x=-1$ the function turns from increasing to decreasing: local maximum $f(-1)=-3$. At $x=0$ it turns from decreasing to increasing: local minimum $f(0)=-5$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "求导：$2x-y-xy'-2yy'=0\\Rightarrow y'=\\dfrac{2x-y}{x+2y}$。令 $\\dfrac{2x-y}{x+2y}=-\\dfrac74$：$4(2x-y)=-7(x+2y)\\Rightarrow15x+10y=0\\Rightarrow3x+2y=0$，即 $y=-\\dfrac{3x}{2}$。代入曲线：$x^{2}+\\dfrac{3x^{2}}{2}-\\dfrac{9x^{2}}{4}=1\\Rightarrow\\dfrac{x^{2}}{4}=1$，$x=\\pm2$。故 $P=(2,-3)$ 或 $P=(-2,3)$。",
     "textEn": "Differentiating: $y'=\\dfrac{2x-y}{x+2y}$. Setting this equal to $-\\dfrac74$ gives $3x+2y=0$, i.e. $y=-\\dfrac{3x}{2}$. Substituting into the curve gives $\\dfrac{x^{2}}{4}=1$, so $x=\\pm2$ and $P=(2,-3)$ or $(-2,3)$."}])

q2(11, 11, "p2yi4", "10%", "calculus", "二阶导数与面积", "Second derivatives and areas",
   [{"label": "(a)", "marks": "4%",
     "zh": "已知 $f(x)=\\dfrac{x}{\\sqrt{2x^{2}-1}}$，求 $\\displaystyle\\int_{1}^{5}2f''(x)\\,dx$。",
     "en": "Given $f(x)=\\dfrac{x}{\\sqrt{2x^{2}-1}}$, find $\\displaystyle\\int_{1}^{5}2f''(x)\\,dx$."},
    {"label": "(b)", "marks": "6%",
     "zh": "求由曲线 $y=-2x^{2}+5x+12$ 与直线 $3x+y-12=0$ 所围成区域的面积。",
     "en": "Find the area of the region bounded by the curve $y=-2x^{2}+5x+12$ and the line $3x+y-12=0$."}],
   "(a) $\\int 2f''=2\\left[f'(x)\\right]_{1}^{5}$；(b) 直线为 $y=12-3x$，先求交点。",
   "(a) $\\int2f''=2\\left[f'\\right]_{1}^{5}$; (b) the line is $y=12-3x$; find the intersections first.",
   [{"label": "(a) 一阶导", "labelEn": "(a) First derivative",
     "text": "$f'(x)=\\dfrac{\\sqrt{2x^{2}-1}-x\\cdot\\frac{2x}{\\sqrt{2x^{2}-1}}}{2x^{2}-1}=\\dfrac{(2x^{2}-1)-2x^{2}}{(2x^{2}-1)^{3/2}}=\\dfrac{-1}{(2x^{2}-1)^{3/2}}$。",
     "textEn": "$f'(x)=\\dfrac{-1}{(2x^{2}-1)^{3/2}}$ (quotient rule)."},
    {"label": "(a) 答案", "labelEn": "(a) Answer",
     "text": "$f'(5)=-\\dfrac{1}{49^{3/2}}=-\\dfrac{1}{343}$，$f'(1)=-1$。故积分 $=2\\left(-\\dfrac{1}{343}+1\\right)=\\dfrac{684}{343}\\approx1.994$。",
     "textEn": "$f'(5)=-\\dfrac{1}{343}$ and $f'(1)=-1$, so the integral is $2\\left(1-\\dfrac{1}{343}\\right)=\\dfrac{684}{343}\\approx1.994$."},
    {"label": "(b) 交点", "labelEn": "(b) Intersections",
     "text": "直线 $y=12-3x$。令 $-2x^{2}+5x+12=12-3x$：$-2x^{2}+8x=0\\Rightarrow2x(4-x)=0$，$x=0$ 或 $x=4$。在 $(0,4)$ 上抛物线在直线上方。",
     "textEn": "With $y=12-3x$, $-2x^{2}+5x+12=12-3x$ gives $2x(4-x)=0$, so $x=0$ or $x=4$; the parabola is above the line in between."},
    {"label": "(b) 面积", "labelEn": "(b) Area",
     "text": "$A=\\int_{0}^{4}\\left[(-2x^{2}+5x+12)-(12-3x)\\right]dx=\\int_{0}^{4}(-2x^{2}+8x)dx=\\left[-\\dfrac{2x^{3}}{3}+4x^{2}\\right]_{0}^{4}=-\\dfrac{128}{3}+64=\\dfrac{64}{3}\\approx21.33$ 平方单位。",
     "textEn": "$A=\\int_{0}^{4}(-2x^{2}+8x)dx=\\left[-\\dfrac{2x^{3}}{3}+4x^{2}\\right]_{0}^{4}=\\dfrac{64}{3}\\approx21.33$ square units."}])

q2(12, 11, "p2yi4", "10%", "probability", "组合概率与常态分布", "Combinatorial probability and the normal distribution",
   [{"label": "(a)(i)", "marks": "2%",
     "zh": "从 5 男 4 女中随机选出四人组成委员会，求组成两男两女的委员会的概率。",
     "en": "Four members are chosen at random from 5 men and 4 women to form a committee. Find the probability that the committee consists of two men and two women."},
    {"label": "(a)(ii)", "marks": "2%",
     "zh": "承上题，求组成至多三女的委员会的概率。",
     "en": "Hence find the probability that the committee has at most three women."},
    {"label": "(b)(i)", "marks": "3%",
     "zh": "设一饮料生产商所生产的罐装饮料容量呈常态分布，其平均容量为 $300\\ \\text{ml}$，标准差为 $2\\ \\text{ml}$。任意抽取一罐饮料，求饮料容量多于 $305\\ \\text{ml}$ 的概率。",
     "en": "The volume of cans produced by a drinks manufacturer is normally distributed with mean $300\\ \\text{ml}$ and standard deviation $2\\ \\text{ml}$. A can is chosen at random; find the probability that its volume exceeds $305\\ \\text{ml}$."},
    {"label": "(b)(ii)", "marks": "3%",
     "zh": "若一罐容量少于 $295\\ \\text{ml}$ 的饮料将当作不合格，则在每天生产的 10000 罐饮料中，估计有多少罐不合格的饮料？",
     "en": "A can with volume below $295\\ \\text{ml}$ is rejected. Estimate how many of the 10000 cans produced each day are rejected."}],
   "(a) 总数 $C(9,4)=126$；(b) $Z=\\dfrac{X-300}{2}$，用 $Q(2.5)=0.0062$。",
   "(a) There are $C(9,4)=126$ ways in all; (b) $Z=\\dfrac{X-300}{2}$ with $Q(2.5)=0.0062$.",
   [{"label": "(a)(i)", "labelEn": "(a)(i)",
     "text": "总选法 $C(9,4)=126$；两男两女 $C(5,2)C(4,2)=10\\times6=60$。概率 $=\\dfrac{60}{126}=\\dfrac{10}{21}$。",
     "textEn": "$C(9,4)=126$ in all, and $C(5,2)C(4,2)=60$ favourable, so the probability is $\\dfrac{60}{126}=\\dfrac{10}{21}$."},
    {"label": "(a)(ii)", "labelEn": "(a)(ii)",
     "text": "「至多三女」的对立事件是「四女」：$C(4,4)=1$ 种。概率 $=1-\\dfrac{1}{126}=\\dfrac{125}{126}$。",
     "textEn": "The complement of “at most three women” is “four women”, which has $C(4,4)=1$ way, so the probability is $1-\\dfrac{1}{126}=\\dfrac{125}{126}$."},
    {"label": "(b)(i)", "labelEn": "(b)(i)",
     "text": "$Z=\\dfrac{305-300}{2}=2.5$，概率 $=P(Z>2.5)=Q(2.5)=0.0062$。",
     "textEn": "$Z=2.5$, so the probability is $P(Z>2.5)=Q(2.5)=0.0062$."},
    {"label": "(b)(ii)", "labelEn": "(b)(ii)",
     "text": "$Z=\\dfrac{295-300}{2}=-2.5$，$P(Z<-2.5)=Q(2.5)=0.0062$。估计不合格数 $=10000\\times0.0062=62$ 罐。",
     "textEn": "$Z=-2.5$ and $P(Z<-2.5)=0.0062$, so about $10000\\times0.0062=62$ cans are rejected."}])

data = {
    "paper": SLUG,
    "section": "巴生滨华中学 2023 高级数学 预考",
    "note": "源 PDF 共 12 页：第 1 页试卷二封面，第 2–4 页数学公式表，第 5–7 页试卷一（20 题选择题，占 40%），第 8 页试卷二封面，第 9–11 页试卷二（甲组 5 题必答 20%，乙组 7 题选答 4 题 40%），第 12 页标准常态分配表。原卷为高三文商班试卷。",
    "questions": QS,
}

out = os.path.join(ROOT, "data", "questions-%s.json" % SLUG)
with io.open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(QS), "questions")