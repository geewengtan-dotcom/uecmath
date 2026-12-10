# -*- coding: utf-8 -*-
"""2024 金宝培元独中 高级数学 毕业考：生成 data/questions-2024-peiyuan.json"""
import json, io, os

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
qs = []


def mcq(no, page, topic, topicZh, topicEn, zh, en, options, answer, hint, hintEn, solution):
    q = dict(no=no, page=page, topic=topic, topicZh=topicZh, topicEn=topicEn,
             zh=zh, en=en, options=options, answer=answer, status="checked",
             hint=hint, hintEn=hintEn, solution=solution)
    qs.append(q)
    return q


def S(label, labelEn, text, textEn):
    return dict(label=label, labelEn=labelEn, text=text, textEn=textEn)


def P2(no, page, section, marks, topic, topicZh, topicEn, zh, en, hint, hintEn,
       solution, parts=None, figure=None, table=None, issue=None, issueEn=None):
    q = dict(no=no, label=str(no), page=page, section=section, marks=marks,
             topic=topic, topicZh=topicZh, topicEn=topicEn, zh=zh, en=en)
    if figure:
        q["figure"] = figure
    if table:
        q["table"] = table
    if parts:
        q["parts"] = parts
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn or issue
    q["hint"] = hint
    q["hintEn"] = hintEn
    q["solution"] = solution
    q["status"] = "checked"
    qs.append(q)
    return q


# ============================================================ 试卷一
mcq(1, 2, "composite-function", "复合函数", "Composite function",
    "一函数 $g:\\mathbb{R}\\to\\mathbb{R}$ 定义成 $g(x)=3x+1$，另有一函数 $f$ 使得 $(f\\circ g)(x)=9x^{2}+6x$。求函数 $f$。",
    "A function $g:\\mathbb{R}\\to\\mathbb{R}$ is defined by $g(x)=3x+1$. There is another function $f$ such that $(f\\circ g)(x)=9x^{2}+6x$. Find the function $f$.",
    ["$f(x)=x^{2}+4x-5$", "$f(x)=x^{2}-1$", "$f(x)=x-1$", "$f(x)=x^{2}+3x-6$"], 1,
    "把 $g(x)$ 当作一个整体 $u$：先由 $u=3x+1$ 解出 $x$，再代入 $(f\\circ g)(x)$ 得 $f(u)$，最后把字母换回 $x$。也可以先猜：$9x^{2}+6x=(3x+1)^{2}-1$。",
    "Treat $g(x)$ as a single letter $u$: solve $u=3x+1$ for $x$, substitute into $(f\\circ g)(x)$ to get $f(u)$, then rename $u$ back to $x$. A shortcut: notice $9x^{2}+6x=(3x+1)^{2}-1$.",
    [S("设变元", "Let $u=g(x)$", "令 $u=g(x)=3x+1$，则 $x=\\dfrac{u-1}{3}$。", "Let $u=g(x)=3x+1$, so $x=\\dfrac{u-1}{3}$."),
     S("代入化简", "Substitute and simplify",
       "$f(u)=9\\left(\\dfrac{u-1}{3}\\right)^{2}+6\\left(\\dfrac{u-1}{3}\\right)=(u-1)^{2}+2(u-1)=u^{2}-1$。",
       "$f(u)=9\\left(\\dfrac{u-1}{3}\\right)^{2}+6\\left(\\dfrac{u-1}{3}\\right)=(u-1)^{2}+2(u-1)=u^{2}-1$."),
     S("答案", "Answer", "故 $f(x)=x^{2}-1$，选 B。验算：$f(g(x))=(3x+1)^{2}-1=9x^{2}+6x$ ✓",
       "Hence $f(x)=x^{2}-1$, option B. Check: $f(g(x))=(3x+1)^{2}-1=9x^{2}+6x$ ✓")])

mcq(2, 2, "factor-theorem", "因式定理与待定系数", "Factor theorem and undetermined coefficients",
    "已知 $(x-7)(x+1)$ 为多项式 $2x^{3}-9x^{2}+px-21$ 的因式，求 $p$ 的值。",
    "Given that $(x-7)(x+1)$ is a factor of the polynomial $2x^{3}-9x^{2}+px-21$, find the value of $p$.",
    ["$-32$", "$14$", "$28$", "$32$"], 0,
    "三次式除以二次因式，商必为一次式 $2x+k$。展开后比对常数项定出 $k$，再比对 $x$ 的系数即得 $p$。也可直接用因式定理代 $x=7$、$x=-1$。",
    "Dividing a cubic by this quadratic factor leaves a linear quotient $2x+k$. Expand, match the constant term to get $k$, then match the coefficient of $x$ to get $p$. Alternatively put $x=7$ and $x=-1$ (factor theorem).",
    [S("设商式", "Set up the quotient",
       "$(x-7)(x+1)=x^{2}-6x-7$。设 $2x^{3}-9x^{2}+px-21=(x^{2}-6x-7)(2x+k)$。",
       "$(x-7)(x+1)=x^{2}-6x-7$. Write $2x^{3}-9x^{2}+px-21=(x^{2}-6x-7)(2x+k)$."),
     S("比对常数项", "Match the constant term",
       "常数项 $-7k=-21$，故 $k=3$；此时 $x^{2}$ 系数 $=3-12=-9$ ✓，与题相符。",
       "The constant term gives $-7k=-21$, so $k=3$; then the $x^{2}$ coefficient is $3-12=-9$ ✓, which agrees."),
     S("比对一次项", "Match the coefficient of $x$",
       "$x$ 的系数 $=-6k-14=-18-14=-32$，故 $p=-32$，选 A。",
       "The coefficient of $x$ is $-6k-14=-18-14=-32$, so $p=-32$, option A.")])

mcq(3, 2, "vieta", "韦达定理", "Vieta's formulas",
    "已知方程式 $x^{2}-3x-c=0$ 的根 $\\alpha$ 及 $\\beta$ 满足 $\\alpha^{2}+\\beta^{2}=4$，试求 $2c$ 的值。",
    "The roots $\\alpha$ and $\\beta$ of the equation $x^{2}-3x-c=0$ satisfy $\\alpha^{2}+\\beta^{2}=4$. Find the value of $2c$.",
    ["$-4$", "$-2$", "$2$", "$-5$"], 3,
    "由韦达定理写出 $\\alpha+\\beta$ 与 $\\alpha\\beta$（注意常数项是 $-c$），再用 $\\alpha^{2}+\\beta^{2}=(\\alpha+\\beta)^{2}-2\\alpha\\beta$。",
    "Write $\\alpha+\\beta$ and $\\alpha\\beta$ from Vieta's formulas (note the constant term is $-c$), then use $\\alpha^{2}+\\beta^{2}=(\\alpha+\\beta)^{2}-2\\alpha\\beta$.",
    [S("韦达定理", "Vieta", "$\\alpha+\\beta=3$，$\\alpha\\beta=-c$。",
       "$\\alpha+\\beta=3$ and $\\alpha\\beta=-c$."),
     S("代入条件", "Use the condition",
       "$\\alpha^{2}+\\beta^{2}=9-2(-c)=9+2c=4$，故 $c=-\\dfrac52$。",
       "$\\alpha^{2}+\\beta^{2}=9-2(-c)=9+2c=4$, so $c=-\\dfrac52$."),
     S("答案", "Answer", "$2c=-5$，选 D。", "$2c=-5$, option D.")])

mcq(4, 2, "rational-inequality", "分式不等式", "Rational inequality",
    "解不等式 $\\dfrac{5x-4}{x^{2}+x}\\ge 1$。",
    "Solve the inequality $\\dfrac{5x-4}{x^{2}+x}\\ge 1$.",
    [{"zh": "$x<-1$ 或 $0<x\\le 2$", "en": "$x<-1$ or $0<x\\le 2$"},
     {"zh": "$-1<x<0$ 或 $x=2$", "en": "$-1<x<0$ or $x=2$"},
     {"zh": "$-1>x$ 或 $x>1$", "en": "$x<-1$ or $x>1$"},
     {"zh": "$-1<x<2$ 但 $x\\ne0$", "en": "$-1<x<2$ but $x\\ne0$"}], 1,
    "先移项通分（不要直接乘分母，因为分母符号未知）：$\\dfrac{5x-4-x^{2}-x}{x(x+1)}\\ge0$，分子会化成完全平方。",
    "Move everything to one side and combine (never multiply by the denominator, whose sign is unknown): $\\dfrac{5x-4-x^{2}-x}{x(x+1)}\\ge0$, and the numerator becomes a perfect square.",
    [S("移项通分", "Combine into one fraction",
       "$\\dfrac{5x-4-x^{2}-x}{x^{2}+x}\\ge0$，即 $\\dfrac{-x^{2}+4x-4}{x(x+1)}\\ge0$。",
       "$\\dfrac{5x-4-x^{2}-x}{x^{2}+x}\\ge0$, that is $\\dfrac{-x^{2}+4x-4}{x(x+1)}\\ge0$."),
     S("分子配方", "Complete the square",
       "分子 $=-(x^{2}-4x+4)=-(x-2)^{2}\\le0$。两边乘 $-1$ 并变号：$\\dfrac{(x-2)^{2}}{x(x+1)}\\le0$。",
       "The numerator is $-(x^{2}-4x+4)=-(x-2)^{2}\\le0$. Multiply by $-1$ and reverse the inequality: $\\dfrac{(x-2)^{2}}{x(x+1)}\\le0$."),
     S("分情况", "Split into cases",
       "$(x-2)^{2}\\ge0$，故只要分母为负即可（或分子为 $0$）。分母 $x(x+1)<0\\iff-1<x<0$；另外 $x=2$ 时左边 $=0$，也满足 $\\le0$。",
       "Since $(x-2)^{2}\\ge0$, we only need the denominator negative (or the numerator zero). $x(x+1)<0\\iff-1<x<0$; also $x=2$ makes the left side $0$, which satisfies $\\le0$."),
     S("答案", "Answer", "解集为 $-1<x<0$ 或 $x=2$，选 B。",
       "The solution set is $-1<x<0$ or $x=2$, option B.")])

mcq(5, 2, "inverse-matrix", "逆矩阵", "Inverse matrix",
    "已知矩阵 $A=\\begin{pmatrix}1&2&a\\\\ 2&b&3\\\\ c&0&8\\end{pmatrix}$ 的逆矩阵是 $A^{-1}=\\begin{pmatrix}-40&u&x\\\\ 13&v&y\\\\ 5&w&z\\end{pmatrix}$，求 $b$ 的值。",
    "The inverse of the matrix $A=\\begin{pmatrix}1&2&a\\\\ 2&b&3\\\\ c&0&8\\end{pmatrix}$ is $A^{-1}=\\begin{pmatrix}-40&u&x\\\\ 13&v&y\\\\ 5&w&z\\end{pmatrix}$. Find the value of $b$.",
    ["$5$", "$1$", "$-1$", "$-5$"], 0,
    "用 $AA^{-1}=I$：只要挑一条含 $b$ 的等式即可，例如 $A$ 的第 2 行乘 $A^{-1}$ 的第 1 列 $=0$。",
    "Use $AA^{-1}=I$ and pick one equation containing $b$, for example row 2 of $A$ times column 1 of $A^{-1}$, which equals $0$.",
    [S("取一条等式", "Pick one entry",
       "$A$ 的第 2 行乘 $A^{-1}$ 的第 1 列得 $2(-40)+b(13)+3(5)=0$。",
       "Row 2 of $A$ times column 1 of $A^{-1}$ gives $2(-40)+b(13)+3(5)=0$."),
     S("解出 $b$", "Solve for $b$", "$-80+13b+15=0$，$13b=65$，$b=5$。",
       "$-80+13b+15=0$, so $13b=65$ and $b=5$."),
     S("旁证", "Side check",
       "顺带由第 3 行乘第 1 列得 $-40c+40=0$，$c=1$，与卷面一致。故 $b=5$，选 A。",
       "Similarly row 3 times column 1 gives $-40c+40=0$, so $c=1$. Hence $b=5$, option A.")])

mcq(6, 2, "binomial", "二项式定理", "Binomial theorem",
    "求 $\\left(x^{2}-\\dfrac{1}{x^{3}}\\right)^{10}$ 的展开式中的常数项。",
    "Find the constant term in the expansion of $\\left(x^{2}-\\dfrac{1}{x^{3}}\\right)^{10}$.",
    ["$-252$", "$-210$", "$210$", "$252$"], 2,
    "写通项 $\\binom{10}{k}(x^{2})^{10-k}\\left(-x^{-3}\\right)^{k}$，把 $x$ 的指数并成一条式子，令它为 $0$ 求 $k$。",
    "Write the general term $\\binom{10}{k}(x^{2})^{10-k}\\left(-x^{-3}\\right)^{k}$, combine the powers of $x$ into one exponent, and set it equal to $0$ to find $k$.",
    [S("通项", "General term",
       "$T_{k+1}=\\binom{10}{k}(x^{2})^{10-k}\\left(-x^{-3}\\right)^{k}=\\binom{10}{k}(-1)^{k}x^{20-5k}$。",
       "$T_{k+1}=\\binom{10}{k}(x^{2})^{10-k}\\left(-x^{-3}\\right)^{k}=\\binom{10}{k}(-1)^{k}x^{20-5k}$."),
     S("令指数为零", "Set the exponent to zero",
       "$20-5k=0$，得 $k=4$。", "$20-5k=0$, so $k=4$."),
     S("答案", "Answer",
       "常数项 $=\\binom{10}{4}(-1)^{4}=210$，选 C。",
       "The constant term is $\\binom{10}{4}(-1)^{4}=210$, option C.")])

mcq(7, 2, "series", "数列求和", "Summing a series",
    "求 $\\sum_{k=1}^{50}\\left[(2k+1)(2k-1)\\right]$ 的值。",
    "Find the value of $\\sum_{k=1}^{50}\\left[(2k+1)(2k-1)\\right]$.",
    ["$5050$", "$1704250$", "$171650$", "$6730000$"], 2,
    "先展开成 $4k^{2}-1$，再用 $\\sum k^{2}=\\dfrac{n(n+1)(2n+1)}{6}$。",
    "Expand to $4k^{2}-1$, then use $\\sum k^{2}=\\dfrac{n(n+1)(2n+1)}{6}$.",
    [S("展开", "Expand", "$(2k+1)(2k-1)=4k^{2}-1$。", "$(2k+1)(2k-1)=4k^{2}-1$."),
     S("套公式", "Apply the formula",
       "$\\sum\\limits_{k=1}^{50}k^{2}=\\dfrac{50\\times51\\times101}{6}=42925$，故和为 $4(42925)-50$。",
       "$\\sum\\limits_{k=1}^{50}k^{2}=\\dfrac{50\\times51\\times101}{6}=42925$, so the sum is $4(42925)-50$."),
     S("答案", "Answer", "$=171700-50=171650$，选 C。",
       "$=171700-50=171650$, option C.")])

mcq(8, 2, "combination", "组合", "Combinations",
    "一份试卷分甲、乙两组，每组各有四道题目。若考生须选五道问题回答，其中每组至少要选两道题，有多少种方法？",
    "A paper has two groups, A and B, each containing four questions. A candidate must answer five questions, with at least two taken from each group. How many ways are there?",
    ["$24$", "$48$", "$144$", "$560$"], 1,
    "五题分配只有两种：$2+3$ 或 $3+2$。分别用组合数相乘再相加。",
    "Only two splits are possible: $2+3$ or $3+2$. Multiply the combinations for each split, then add.",
    [S("分类", "Two cases",
       "从甲组取 2、乙组取 3；或从甲组取 3、乙组取 2。",
       "Either 2 from group A and 3 from group B, or 3 from A and 2 from B."),
     S("计算", "Count",
       "$\\binom42\\binom43+\\binom43\\binom42=6\\times4+4\\times6$。",
       "$\\binom42\\binom43+\\binom43\\binom42=6\\times4+4\\times6$."),
     S("答案", "Answer", "$=48$，选 B。", "$=48$, option B.")])

mcq(9, 2, "statistics", "标准差", "Standard deviation",
    "已知一组数据 $x_{1},x_{2},\\dots,x_{6}$ 且 $\\sum_{i=1}^{6}x_{i}=216$，$\\sum_{i=1}^{6}x_{i}^{2}=22776$，求这组数据的标准差。",
    "For the data $x_{1},x_{2},\\dots,x_{6}$ we have $\\sum_{i=1}^{6}x_{i}=216$ and $\\sum_{i=1}^{6}x_{i}^{2}=22776$. Find the standard deviation.",
    ["$25.75$", "$50$", "$63.09$", "$633.06$"], 1,
    "先用 $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar{x}^{2}$ 求方差，再开方。",
    "First find the variance with $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar{x}^{2}$, then take the square root.",
    [S("平均数", "Mean", "$\\bar{x}=\\dfrac{216}{6}=36$。", "$\\bar{x}=\\dfrac{216}{6}=36$."),
     S("方差", "Variance",
       "$\\sigma^{2}=\\dfrac{22776}{6}-36^{2}=3796-1296=2500$。",
       "$\\sigma^{2}=\\dfrac{22776}{6}-36^{2}=3796-1296=2500$."),
     S("答案", "Answer", "$\\sigma=\\sqrt{2500}=50$，选 B。",
       "$\\sigma=\\sqrt{2500}=50$, option B.")])

mcq(10, 3, "normal-distribution", "标准正态分布", "Standard normal distribution",
    "已知 $Z$ 呈标准常态分配且 $P(Z>a)=0.7$，求 $P(Z>-a)$。",
    "It is known that $Z$ follows the standard normal distribution and $P(Z>a)=0.7$. Find $P(Z>-a)$.",
    ["$0.3$", "$0.35$", "$0.5$", "$0.7$"], 0,
    "由 $P(Z>a)=0.7>0.5$ 知 $a<0$；再用对称性 $P(Z>-a)=P(Z<a)=1-P(Z>a)$。",
    "Since $P(Z>a)=0.7>0.5$, we have $a<0$. By symmetry $P(Z>-a)=P(Z<a)=1-P(Z>a)$.",
    [S("判断符号", "Locate $a$", "$P(Z>a)=0.7>0.5$，故 $a$ 在 $0$ 的左侧。",
       "Because $P(Z>a)=0.7>0.5$, $a$ lies to the left of $0$."),
     S("用对称性", "Use symmetry",
       "$P(Z>-a)=P(Z<a)$，而 $P(Z<a)=1-P(Z>a)=1-0.7$。",
       "$P(Z>-a)=P(Z<a)$, and $P(Z<a)=1-P(Z>a)=1-0.7$."),
     S("答案", "Answer", "$P(Z>-a)=0.3$，选 A。", "$P(Z>-a)=0.3$, option A.")])

mcq(11, 3, "sine-cosine-area", "三角形面积与余弦定理", "Triangle area and the cosine rule",
    "在 $\\triangle ABC$ 中，$\\angle B$ 是钝角，$AB=6$，$BC=8$，$\\triangle ABC$ 的面积为 $12\\sqrt3$，求 $AC$ 的长。",
    "In $\\triangle ABC$, $\\angle B$ is obtuse, $AB=6$, $BC=8$ and the area of $\\triangle ABC$ is $12\\sqrt3$. Find the length of $AC$.",
    ["$4.11$", "$7.21$", "$10.53$", "$12.17$"], 3,
    "先用面积公式 $S=\\frac12 AB\\cdot BC\\sin B$ 求 $\\sin B$；因 $B$ 是钝角，取 $B=120^{\\circ}$，再用余弦定理求 $AC$。",
    "First use $S=\\frac12 AB\\cdot BC\\sin B$ to get $\\sin B$; since $B$ is obtuse, take $B=120^{\\circ}$, then apply the cosine rule for $AC$.",
    [S("求 $\\sin B$", "Find $\\sin B$",
       "$\\dfrac12(6)(8)\\sin B=12\\sqrt3$，得 $\\sin B=\\dfrac{\\sqrt3}{2}$。",
       "$\\dfrac12(6)(8)\\sin B=12\\sqrt3$, so $\\sin B=\\dfrac{\\sqrt3}{2}$."),
     S("定角", "Fix the angle",
       "$B=60^{\\circ}$ 或 $120^{\\circ}$；因 $B$ 钝角，取 $B=120^{\\circ}$。",
       "$B=60^{\\circ}$ or $120^{\\circ}$; because $B$ is obtuse, $B=120^{\\circ}$."),
     S("余弦定理", "Cosine rule",
       "$AC^{2}=36+64-2(6)(8)\\cos120^{\\circ}=100+48=148$，$AC=2\\sqrt{37}\\approx12.17$，选 D。",
       "$AC^{2}=36+64-2(6)(8)\\cos120^{\\circ}=100+48=148$, so $AC=2\\sqrt{37}\\approx12.17$, option D.")])

mcq(12, 3, "great-circle", "纬线航程", "Distance along a parallel of latitude",
    "一飞机沿 $35^{\\circ}\\mathrm{N}$ 的纬线从 $K(35^{\\circ}\\mathrm{N},47^{\\circ}\\mathrm{W})$ 向东飞行至 $L(35^{\\circ}\\mathrm{N},33^{\\circ}\\mathrm{E})$。求其飞行距离。",
    "An aeroplane flies due east along the parallel $35^{\\circ}\\mathrm{N}$ from $K(35^{\\circ}\\mathrm{N},47^{\\circ}\\mathrm{W})$ to $L(35^{\\circ}\\mathrm{N},33^{\\circ}\\mathrm{E})$. Find the distance flown.",
    ["$688$ 海里", "$2400$ 海里", "$2753$ 海里", "$3932$ 海里"], 3,
    "同一纬线上的航程 $=$ 经度差（度）$\\times60\\times\\cos(\\text{纬度})$；经度差要跨过本初子午线：$47+33$。",
    "Along a parallel, distance $=$ (difference in longitude in degrees)$\\times60\\times\\cos(\\text{latitude})$; the longitudes straddle the prime meridian, so the difference is $47+33$.",
    [S("经度差", "Longitude difference",
       "两地分居 $0^{\\circ}$ 经线两侧，经度差 $=47^{\\circ}+33^{\\circ}=80^{\\circ}$。",
       "The two places are on opposite sides of the prime meridian, so the difference is $47^{\\circ}+33^{\\circ}=80^{\\circ}$."),
     S("纬线半径", "Radius of the parallel",
       "$35^{\\circ}\\mathrm{N}$ 纬线圈的半径是 $R\\cos35^{\\circ}$，$1'$ 弧长 $=60\\cos35^{\\circ}$ 海里。",
       "The parallel $35^{\\circ}\\mathrm{N}$ has radius $R\\cos35^{\\circ}$, so one minute of arc is $60\\cos35^{\\circ}$ nautical miles."),
     S("答案", "Answer",
       "距离 $=80\\times60\\cos35^{\\circ}\\approx4800\\times0.8192\\approx3932$ 海里，选 D。",
       "Distance $=80\\times60\\cos35^{\\circ}\\approx4800\\times0.8192\\approx3932$ nautical miles, option D.")])

mcq(13, 3, "double-angle", "二倍角", "Double angle",
    "若 $\\cos\\theta+\\sin\\theta=\\dfrac75$，求 $\\cos2\\theta$ 的值。",
    "If $\\cos\\theta+\\sin\\theta=\\dfrac75$, find the value of $\\cos2\\theta$.",
    [{"zh": "$-\\dfrac{7}{25}$ 或 $\\dfrac{7}{25}$", "en": "$-\\dfrac{7}{25}$ or $\\dfrac{7}{25}$"},
     "$\\dfrac{7}{25}$", "$\\dfrac{24}{25}$",
     {"zh": "$-\\dfrac{24}{25}$ 或 $\\dfrac{24}{25}$", "en": "$-\\dfrac{24}{25}$ or $\\dfrac{24}{25}$"}], 0,
    "两边平方得 $1+\\sin2\\theta$，先求 $\\sin2\\theta$，再用 $\\cos^{2}2\\theta=1-\\sin^{2}2\\theta$；开方时要保留正负两个值。",
    "Square both sides to get $1+\\sin2\\theta$, find $\\sin2\\theta$, then use $\\cos^{2}2\\theta=1-\\sin^{2}2\\theta$; keep both signs when taking the square root.",
    [S("平方", "Square",
       "$1+2\\sin\\theta\\cos\\theta=\\dfrac{49}{25}$，即 $1+\\sin2\\theta=\\dfrac{49}{25}$，$\\sin2\\theta=\\dfrac{24}{25}$。",
       "$1+2\\sin\\theta\\cos\\theta=\\dfrac{49}{25}$, i.e. $1+\\sin2\\theta=\\dfrac{49}{25}$, so $\\sin2\\theta=\\dfrac{24}{25}$."),
     S("求 $\\cos2\\theta$", "Find $\\cos2\\theta$",
       "$\\cos^{2}2\\theta=1-\\dfrac{576}{625}=\\dfrac{49}{625}$，故 $\\cos2\\theta=\\pm\\dfrac{7}{25}$。",
       "$\\cos^{2}2\\theta=1-\\dfrac{576}{625}=\\dfrac{49}{625}$, so $\\cos2\\theta=\\pm\\dfrac{7}{25}$."),
     S("舍取", "Choose the sign",
       "由 $\\cos\\theta+\\sin\\theta=\\sqrt2\\sin(\\theta+45^{\\circ})=\\dfrac75$ 只能定出 $\\sin(\\theta+45^{\\circ})$，$\\theta$ 在两象限均可能，两号都要保留，选 A。",
       "From $\\cos\\theta+\\sin\\theta=\\sqrt2\\sin(\\theta+45^{\\circ})=\\dfrac75$ only $\\sin(\\theta+45^{\\circ})$ is fixed, and $\\theta$ may lie in two quadrants, so both signs must be kept. Option A.")])

mcq(14, 3, "circle", "圆的方程", "Equation of a circle",
    "若圆 $x^{2}+y^{2}-6x-4y+k=0$ 与 $x$ 轴相切，求 $k$ 的值。",
    "If the circle $x^{2}+y^{2}-6x-4y+k=0$ is tangent to the $x$-axis, find the value of $k$.",
    ["$8$", "$9$", "$10$", "$11$"], 1,
    "配方得圆心与半径：圆心 $(3,2)$，$r^{2}=13-k$。与 $x$ 轴相切即 $r=|\\text{圆心的纵坐标}|$。",
    "Complete the square: centre $(3,2)$, $r^{2}=13-k$. Tangency to the $x$-axis means $r=|y\\text{-coordinate of the centre}|$.",
    [S("配方", "Complete the square",
       "$(x-3)^{2}+(y-2)^{2}=13-k$，圆心 $(3,2)$，$r=\\sqrt{13-k}$。",
       "$(x-3)^{2}+(y-2)^{2}=13-k$, centre $(3,2)$, $r=\\sqrt{13-k}$."),
     S("相切条件", "Tangency",
       "相切于 $x$ 轴 $\\Rightarrow r=2$，即 $13-k=4$。",
       "Tangent to the $x$-axis $\\Rightarrow r=2$, so $13-k=4$."),
     S("答案", "Answer", "$k=9$，选 B。（此时圆与 $x$ 轴切于 $(3,0)$）",
       "$k=9$, option B. (The circle touches the $x$-axis at $(3,0)$.)")])

mcq(15, 3, "trig-graph", "三角函数的图像", "Graph of a trigonometric function",
    "以下哪个是 $y=2\\sin2x-1$ 的图像？",
    "Which of the following is the graph of $y=2\\sin2x-1$?",
    [{"zh": "图 A", "en": "Graph A"}, {"zh": "图 B", "en": "Graph B"},
     {"zh": "图 C", "en": "Graph C"}, {"zh": "图 D", "en": "Graph D"}], 3,
    "不必描点：只看三个特征——值域 $[-3,1]$、周期 $\\pi$、以及 $x=0$ 时 $y=-1$ 且正在上升。",
    "No plotting needed: check three features only — range $[-3,1]$, period $\\pi$, and at $x=0$ the value is $-1$ and rising.",
    [S("读参数", "Read off the parameters",
       "振幅 $2$、中线 $y=-1$，故值域 $[-3,1]$；$\\sin2x$ 的周期为 $\\pi$。",
       "Amplitude $2$ and midline $y=-1$, so the range is $[-3,1]$; $\\sin2x$ has period $\\pi$."),
     S("筛掉 A、B", "Eliminate A and B",
       "A、B 的图形在 $-1$ 与 $3$ 之间摆动（值域 $[-1,3]$），与 $[-3,1]$ 不符；B 还是先降后升。",
       "Graphs A and B oscillate between $-1$ and $3$ (range $[-1,3]$), which does not match $[-3,1]$; B also starts by falling."),
     S("比较 C、D", "Compare C and D",
       "C、D 的值域都是 $[-3,1]$，但 $C$ 在 $x=0$ 处 $y=-1$ 且向下走（那是 $y=-1-2\\sin2x$），D 在 $x=0$ 处 $y=-1$ 且向上走。",
       "Both C and D have range $[-3,1]$, but at $x=0$ graph C has $y=-1$ and is falling (that is $y=-1-2\\sin2x$), while D has $y=-1$ and is rising."),
     S("答案", "Answer",
       "$y=2\\sin2x-1$ 在 $x=0$ 处为 $-1$ 且斜率为正，峰在 $x=\\dfrac\\pi4$，故为 D。",
       "$y=2\\sin2x-1$ equals $-1$ at $x=0$ with positive slope and peaks at $x=\\dfrac\\pi4$, so the answer is D.")])

mcq(16, 3, "limit", "极限", "Limits",
    "求 $\\lim\\limits_{x\\to\\infty}\\dfrac{4x+3}{x^{2}+2x-1}$。",
    "Find $\\lim\\limits_{x\\to\\infty}\\dfrac{4x+3}{x^{2}+2x-1}$.",
    ["$0$", "$\\dfrac12$", "$1$", "$-1$"], 0,
    "分子最高次是一次，分母最高次是二次；分子分母同除 $x^{2}$ 即见分晓。",
    "The numerator is linear while the denominator is quadratic; divide both by $x^{2}$.",
    [S("同除 $x^{2}$", "Divide by $x^{2}$",
       "$\\dfrac{4x+3}{x^{2}+2x-1}=\\dfrac{\\frac4x+\\frac{3}{x^{2}}}{1+\\frac2x-\\frac{1}{x^{2}}}$。",
       "$\\dfrac{4x+3}{x^{2}+2x-1}=\\dfrac{\\frac4x+\\frac{3}{x^{2}}}{1+\\frac2x-\\frac{1}{x^{2}}}$."),
     S("答案", "Answer", "分子趋于 $0$、分母趋于 $1$，极限为 $0$，选 A。",
       "The numerator tends to $0$ and the denominator to $1$, so the limit is $0$, option A.")])

mcq(17, 3, "implicit-diff", "隐函数求导", "Implicit differentiation",
    "求 $x^{2}-5xy+6y^{3}=0$ 在点 $(2,1)$ 处的切线斜率。",
    "Find the gradient of the tangent to $x^{2}-5xy+6y^{3}=0$ at the point $(2,1)$.",
    ["$-\\dfrac12$", "$-\\dfrac18$", "$\\dfrac18$", "$2$"], 2,
    "两边对 $x$ 求导（$y$ 视为 $y(x)$），把 $(2,1)$ 直接代入解 $y'$，不必先整理出 $y'$ 的公式。",
    "Differentiate both sides with respect to $x$ (treating $y$ as $y(x)$) and substitute $(2,1)$ straight away instead of solving for $y'$ first.",
    [S("求导", "Differentiate",
       "$2x-5\\left(y+xy'\\right)+18y^{2}y'=0$。",
       "$2x-5\\left(y+xy'\\right)+18y^{2}y'=0$."),
     S("代入", "Substitute $(2,1)$",
       "$4-5(1+2y')+18y'=0$，即 $4-5-10y'+18y'=0$。",
       "$4-5(1+2y')+18y'=0$, i.e. $4-5-10y'+18y'=0$."),
     S("答案", "Answer", "$8y'=1$，$y'=\\dfrac18$，选 C。",
       "$8y'=1$, so $y'=\\dfrac18$, option C.")])

mcq(18, 4, "chain-rule", "链式法则", "Chain rule",
    "已知 $y=\\sin^{2}x$，当 $x=\\dfrac{2\\pi}{3}$ 时，求 $\\dfrac{dy}{dx}$ 的值。",
    "Given $y=\\sin^{2}x$, find the value of $\\dfrac{dy}{dx}$ when $x=\\dfrac{2\\pi}{3}$.",
    ["$-\\dfrac{\\sqrt3}{2}$", "$\\dfrac{\\sqrt3}{2}$", "$\\dfrac12$", "$-\\dfrac12$"], 0,
    "$y'=2\\sin x\\cos x=\\sin2x$，再代入 $x=\\dfrac{2\\pi}{3}$（注意 $\\sin\\dfrac{4\\pi}{3}$ 在第三象限，取负）。",
    "$y'=2\\sin x\\cos x=\\sin2x$; substitute $x=\\dfrac{2\\pi}{3}$ (note $\\sin\\dfrac{4\\pi}{3}$ is in the third quadrant, so it is negative).",
    [S("求导", "Differentiate",
       "$\\dfrac{dy}{dx}=2\\sin x\\cos x=\\sin2x$。",
       "$\\dfrac{dy}{dx}=2\\sin x\\cos x=\\sin2x$."),
     S("代入", "Substitute",
       "在 $x=\\dfrac{2\\pi}{3}$ 处 $2x=\\dfrac{4\\pi}{3}$，$\\sin\\dfrac{4\\pi}{3}=-\\dfrac{\\sqrt3}{2}$。",
       "At $x=\\dfrac{2\\pi}{3}$, $2x=\\dfrac{4\\pi}{3}$ and $\\sin\\dfrac{4\\pi}{3}=-\\dfrac{\\sqrt3}{2}$."),
     S("答案", "Answer", "$\\dfrac{dy}{dx}=-\\dfrac{\\sqrt3}{2}$，选 A。",
       "$\\dfrac{dy}{dx}=-\\dfrac{\\sqrt3}{2}$, option A.")])

mcq(19, 4, "related-rates", "相关变化率", "Related rates",
    "一球体的表面积以 $12\\pi\\ \\mathrm{cm}^{2}\\mathrm{s}^{-1}$ 的固定速率增加。当球体的半径为 $\\dfrac34\\ \\mathrm{cm}$ 时，求该球体半径的变率。",
    "The surface area of a sphere increases at a constant rate of $12\\pi\\ \\mathrm{cm}^{2}\\mathrm{s}^{-1}$. When the radius is $\\dfrac34\\ \\mathrm{cm}$, find the rate of change of the radius.",
    ["$1\\ \\mathrm{cm}\\,\\mathrm{s}^{-1}$", "$2\\ \\mathrm{cm}\\,\\mathrm{s}^{-1}$",
     "$3\\ \\mathrm{cm}\\,\\mathrm{s}^{-1}$", "$4\\ \\mathrm{cm}\\,\\mathrm{s}^{-1}$"], 1,
    "$S=4\\pi r^{2}$ 两边对 $t$ 求导得 $\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}$，再代入已知量。",
    "Differentiate $S=4\\pi r^{2}$ with respect to $t$: $\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}$, then substitute the given values.",
    [S("求导", "Differentiate",
       "$S=4\\pi r^{2}\\Rightarrow\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}$。",
       "$S=4\\pi r^{2}\\Rightarrow\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}$."),
     S("代入", "Substitute",
       "$12\\pi=8\\pi\\left(\\dfrac34\\right)\\dfrac{dr}{dt}=6\\pi\\dfrac{dr}{dt}$。",
       "$12\\pi=8\\pi\\left(\\dfrac34\\right)\\dfrac{dr}{dt}=6\\pi\\dfrac{dr}{dt}$."),
     S("答案", "Answer", "$\\dfrac{dr}{dt}=2\\ \\mathrm{cm}\\,\\mathrm{s}^{-1}$，选 B。",
       "$\\dfrac{dr}{dt}=2\\ \\mathrm{cm}\\,\\mathrm{s}^{-1}$, option B.")])

mcq(20, 4, "volume-revolution", "旋转体体积", "Volume of revolution",
    "图 1 中的阴影区域是由 $x$ 轴、直线 $x=a$ 及曲线 $y=\\sqrt{x}$ 所围成。当此区域绕 $x$ 轴旋转 $360^{\\circ}$ 后，所生成的旋转体体积为 $100\\pi$。求 $a$ 的值。",
    "The shaded region in Figure 1 is bounded by the $x$-axis, the line $x=a$ and the curve $y=\\sqrt{x}$. When this region is rotated through $360^{\\circ}$ about the $x$-axis, the solid formed has volume $100\\pi$. Find the value of $a$.",
    ["$10\\sqrt2$", "$10\\sqrt{2\\pi}$", "$10\\sqrt\\pi$", "$5\\sqrt[3]{180}$"], 0,
    "圆盘法：$V=\\pi\\int_0^a y^{2}\\,dx=\\pi\\int_0^a x\\,dx$，是一个很简单的积分。",
    "Disc method: $V=\\pi\\int_0^a y^{2}\\,dx=\\pi\\int_0^a x\\,dx$, a very simple integral.",
    [S("列式", "Set up",
       "$V=\\pi\\int_0^{a}\\left(\\sqrt x\\right)^{2}dx=\\pi\\int_0^{a}x\\,dx$。",
       "$V=\\pi\\int_0^{a}\\left(\\sqrt x\\right)^{2}dx=\\pi\\int_0^{a}x\\,dx$."),
     S("积分", "Integrate",
       "$V=\\pi\\left[\\dfrac{x^{2}}{2}\\right]_0^{a}=\\dfrac{\\pi a^{2}}{2}$。",
       "$V=\\pi\\left[\\dfrac{x^{2}}{2}\\right]_0^{a}=\\dfrac{\\pi a^{2}}{2}$."),
     S("答案", "Answer",
       "$\\dfrac{\\pi a^{2}}{2}=100\\pi\\Rightarrow a^{2}=200\\Rightarrow a=10\\sqrt2$，选 A。",
       "$\\dfrac{\\pi a^{2}}{2}=100\\pi\\Rightarrow a^{2}=200\\Rightarrow a=10\\sqrt2$, option A.")])

# 图
qs[14]["figure"] = {"src": "fig-q15-1.svg",
                    "alt": "四个选项的图像 A、B、C、D，各画出一条周期为 π 的正弦型曲线，刻度为 π/2、π、3π/2、2π",
                    "caption": "Figure: the four graphs A, B, C, D",
                    "captionZh": "图：四个选项的图像 A、B、C、D"}
qs[19]["figure"] = {"src": "fig-q20-1.svg",
                    "alt": "曲线 y=√x 与 x 轴、直线 x=a 围成的阴影区域",
                    "caption": "Figure 1: region bounded by $y=\\sqrt x$, the $x$-axis and $x=a$",
                    "captionZh": "图 1：由 $y=\\sqrt{x}$、$x$ 轴及 $x=a$ 围成的阴影区域"}

print("P1 done", len(qs))
with io.open(os.path.join(ROOT, "data", "_py_p1.json"), "w", encoding="utf-8") as f:
    json.dump(qs, f, ensure_ascii=False, indent=1)