# -*- coding: utf-8 -*-
"""生成 2024 巴生滨华中学 高级数学 I 毕业考 的题目 JSON"""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "2024-pinhua-I"

QS = []


def mcq(no, page, topic, topicZh, topicEn, zh, en, opts, ans, hint, hintEn, sol, solEn,
        figure=None, opten=None, issue=None, issueEn=None, table=None):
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
    if table:
        q["table"] = table
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    QS.append(q)


def q2(no, page, section, marks, topic, topicZh, topicEn, parts, hint, hintEn, sol,
       figure=None, issue=None, issueEn=None, zh="", en="", table=None):
    q = {
        "no": no, "label": str(no), "page": page, "section": section, "marks": marks,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "zh": zh, "en": en,
        "hint": hint, "hintEn": hintEn,
        "solution": sol,
        "status": "checked",
        "parts": parts,
    }
    if table:
        q["table"] = table
    if figure:
        q["figure"] = figure
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    QS.append(q)


# ==================== 试卷一 ====================
mcq(1, 5, "functions", "函数的定义域", "Domain of a function",
    "求函数 $f(x)=\\dfrac{\\log\\sqrt{x+3}}{x^{2}-4}$ 的定义域。",
    "Find the domain of the function $f(x)=\\dfrac{\\log\\sqrt{x+3}}{x^{2}-4}$.",
    ["$(-\\infty,3)\\setminus\\{2\\}$", "$(-3,\\infty)\\setminus\\{2,-2\\}$",
     "$(-2,2)\\cup(3,\\infty)$", "$(-3,2)\\cup(2,\\infty)$"], 1,
    "对数内须为正，分母不得为零。",
    "The logarithm requires a positive argument and the denominator must not vanish.",
    "须 $x+3>0$ 且 $x^{2}-4\\ne0$，即 $x>-3$ 且 $x\\ne\\pm2$，故定义域为 $(-3,\\infty)\\setminus\\{2,-2\\}$。故选 B。",
    "We need $x+3>0$ and $x^{2}-4\\ne0$, i.e. $x>-3$ and $x\\ne\\pm2$. The domain is $(-3,\\infty)\\setminus\\{2,-2\\}$. Answer B.")

mcq(2, 5, "sequences", "等差数列求和", "Sum of an arithmetic progression",
    "求可同时被 12 及 15 整除的所有三位数之和。",
    "Find the sum of all three-digit numbers that are divisible by both 12 and 15.",
    ["8100", "8550", "65550", "165150"], 0,
    "先求 $\\text{LCM}(12,15)=60$，再列出三位数中的倍数。",
    "First $\\text{LCM}(12,15)=60$, then list the multiples that are three-digit numbers.",
    "同时被 12 与 15 整除即被 $\\text{LCM}=60$ 整除。三位数中为 $120,180,\\dots,960$，共 $\\dfrac{960-120}{60}+1=15$ 项。和 $=\\dfrac{15(120+960)}{2}=15\\times540=8100$。故选 A。",
    "Divisible by both 12 and 15 means divisible by $\\text{LCM}=60$. The three-digit multiples are $120,180,\\dots,960$, i.e. $\\dfrac{960-120}{60}+1=15$ terms. Sum $=\\dfrac{15(120+960)}{2}=8100$. Answer A.")

mcq(3, 5, "inequalities", "分式不等式", "Fractional inequality",
    "若 $\\dfrac{2x-1}{x+2}>\\dfrac34$，求 $|x|$ 的最小整数值。",
    "If $\\dfrac{2x-1}{x+2}>\\dfrac34$, find the least integral value of $|x|$.",
    ["$-3$", "$-2$", "$2$", "$3$"], 3,
    "移项通分，注意 $x\\ne-2$。",
    "Bring everything to one side, remembering $x\\ne-2$.",
    "移项：$\\dfrac{2x-1}{x+2}-\\dfrac34=\\dfrac{4(2x-1)-3(x+2)}{4(x+2)}=\\dfrac{5x-10}{4(x+2)}>0$，即 $\\dfrac{x-2}{x+2}>0$，解得 $x<-2$ 或 $x>2$。整数解中 $|x|$ 最小者：$x=3$（或 $x=-3$）时 $|x|=3$。故选 D。",
    "Bringing to one side gives $\\dfrac{5x-10}{4(x+2)}>0$, i.e. $\\dfrac{x-2}{x+2}>0$, so $x<-2$ or $x>2$. The smallest $|x|$ among integers is $3$ (at $x=\\pm3$). Answer D.")

mcq(4, 5, "binomial", "二项式定理", "Binomial theorem",
    "若 $\\left(\\dfrac{\\sqrt[3]{x}}{2}+\\dfrac{4}{5x}\\right)^{n}$ 的展开式中有常数项，则 $n$ 必须是 ____ 的倍数。",
    "If the expansion of $\\left(\\dfrac{\\sqrt[3]{x}}{2}+\\dfrac{4}{5x}\\right)^{n}$ contains a constant term, then $n$ must be a multiple of ____.",
    ["$3$", "$4$", "$5$", "$6$"], 1,
    "第 $r+1$ 项中 $x$ 的指数为 $\\dfrac{n-r}{3}-r$，令其为 0。",
    "In the $(r+1)$-th term the index of $x$ is $\\dfrac{n-r}{3}-r$; set it to zero.",
    "第 $r+1$ 项含 $x^{\\frac{n-r}{3}}\\cdot x^{-r}$，指数为 $\\dfrac{n-r}{3}-r=\\dfrac{n-4r}{3}$。常数项要求 $n=4r$，故 $n$ 必为 $4$ 的倍数。故选 B。",
    "The $(r+1)$-th term contains $x^{\\frac{n-r}{3}-r}$, whose index is $\\dfrac{n-4r}{3}$. A constant term needs $n=4r$, so $n$ is a multiple of $4$. Answer B.")

mcq(5, 5, "determinants", "行列式的性质", "Properties of determinants",
    "若 $A=\\begin{vmatrix}a&p&x\\\\b&q&y\\\\c&r&z\\end{vmatrix}$，$B=\\begin{vmatrix}a+2x&b+2y&c+2z\\\\p&q&r\\\\x-3a&y-3b&z-3c\\end{vmatrix}$，则",
    "If $A=\\begin{vmatrix}a&p&x\\\\b&q&y\\\\c&r&z\\end{vmatrix}$ and $B=\\begin{vmatrix}a+2x&b+2y&c+2z\\\\p&q&r\\\\x-3a&y-3b&z-3c\\end{vmatrix}$, then",
    ["$A=3B$", "$A=7B$", "$B=3A$", "$B=7A$"], 3,
    "把 $B$ 的第 1 行减去 $2\\times$第 3 行，再把第 3 行加上 $3\\times$第 1 行（缩放后）。",
    "In $B$ subtract $2\\times$row 3 from row 1, then add $3\\times$row 1 (after scaling) to row 3.",
    "记 $A$ 的三行为 $r_{1},r_{2},r_{3}$。$B$ 的行为 $r_{1}+2r_{3}$、$r_{2}$、$r_{3}-3r_{1}$。把第 1 行减去 $2\\times$第 3 行，得 $7r_{1}$、$r_{2}$、$r_{3}-3r_{1}$（值不变）；再把第 3 行加上 $\\dfrac37\\times$第 1 行，得 $7r_{1}$、$r_{2}$、$r_{3}$（值不变）。故 $B=7A$。故选 D。",
    "Write the rows of $A$ as $r_{1},r_{2},r_{3}$. The rows of $B$ are $r_{1}+2r_{3}$, $r_{2}$, $r_{3}-3r_{1}$. Subtracting $2\\times$row 3 from row 1 gives $7r_{1}$, $r_{2}$, $r_{3}-3r_{1}$ (value unchanged); adding $\\dfrac37\\times$row 1 to row 3 then gives $7r_{1}$, $r_{2}$, $r_{3}$. Hence $B=7A$. Answer D.")

mcq(6, 5, "vectors", "向量的方向角", "Direction angle of a vector",
    "设 $\\overrightarrow{OA}=\\dbinom{5}{-3}$，$\\overrightarrow{OB}=\\dbinom{2}{-1}$，求向量 $\\overrightarrow{AB}$ 与正 $x$ 轴的夹角。",
    "Given $\\overrightarrow{OA}=\\dbinom{5}{-3}$ and $\\overrightarrow{OB}=\\dbinom{2}{-1}$, find the angle between the vector $\\overrightarrow{AB}$ and the positive $x$-axis.",
    ["$33.69^{\\circ}$", "$56.31^{\\circ}$", "$123.69^{\\circ}$", "$146.31^{\\circ}$"], 3,
    "$\\overrightarrow{AB}=\\overrightarrow{OB}-\\overrightarrow{OA}$，左上方向即第二象限。",
    "$\\overrightarrow{AB}=\\overrightarrow{OB}-\\overrightarrow{OA}$ points to the second quadrant.",
    "$\\overrightarrow{AB}=\\dbinom{2}{-1}-\\dbinom{5}{-3}=\\dbinom{-3}{2}$，位于第二象限。$\\tan\\theta=\\dfrac{2}{-3}$，参考角 $\\tan^{-1}\\dfrac23=33.69^{\\circ}$，故夹角 $=180^{\\circ}-33.69^{\\circ}=146.31^{\\circ}$。故选 D。",
    "$\\overrightarrow{AB}=\\dbinom{-3}{2}$, which lies in the second quadrant. With $\\tan\\theta=\\dfrac{2}{-3}$ and reference angle $33.69^{\\circ}$, the angle is $180^{\\circ}-33.69^{\\circ}=146.31^{\\circ}$. Answer D.")

mcq(7, 6, "matrices", "高斯消元法", "Gaussian elimination",
    "利用高斯消元法解方程组 $\\begin{cases}2x+y=5\\\\3x-y=4\\end{cases}$ 的步骤如下：$\\left(\\begin{array}{cc|c}2&1&5\\\\3&-1&4\\end{array}\\right)\\xrightarrow{R_{1}\\to\\frac12R_{1}}\\left(\\begin{array}{cc|c}1&P&Q\\\\3&-1&4\\end{array}\\right)\\xrightarrow{R_{2}\\to-3R_{1}+R_{2}}\\left(\\begin{array}{cc|c}1&P&Q\\\\0&R&S\\end{array}\\right)\\to\\cdots\\to\\left(\\begin{array}{cc|c}1&0&1.8\\\\0&1&1.4\\end{array}\\right)$。求 $P+Q+R+S$ 的值。",
    "Gaussian elimination is applied to the system $\\begin{cases}2x+y=5\\\\3x-y=4\\end{cases}$ as follows: $\\left(\\begin{array}{cc|c}2&1&5\\\\3&-1&4\\end{array}\\right)\\xrightarrow{R_{1}\\to\\frac12R_{1}}\\left(\\begin{array}{cc|c}1&P&Q\\\\3&-1&4\\end{array}\\right)\\xrightarrow{R_{2}\\to-3R_{1}+R_{2}}\\left(\\begin{array}{cc|c}1&P&Q\\\\0&R&S\\end{array}\\right)\\to\\cdots\\to\\left(\\begin{array}{cc|c}1&0&1.8\\\\0&1&1.4\\end{array}\\right)$. Find the value of $P+Q+R+S$.",
    ["$-3$", "$1$", "$2.5$", "$3.5$"], 0,
    "逐步照矩阵的行运算算出 $P,Q,R,S$。",
    "Carry out the row operations step by step to get $P,Q,R,S$.",
    "第一步 $\\dfrac12R_{1}=(1,\\ 0.5\\ |\\ 2.5)$，故 $P=0.5$，$Q=2.5$。第二步 $-3R_{1}+R_{2}=(-3,-1.5\\ |\\ -7.5)+(3,-1\\ |\\ 4)=(0,-2.5\\ |\\ -3.5)$，故 $R=-2.5$，$S=-3.5$。于是 $P+Q+R+S=0.5+2.5-2.5-3.5=-3$。故选 A。",
    "The first step gives $\\dfrac12R_{1}=(1,\\ 0.5\\ |\\ 2.5)$, so $P=0.5$ and $Q=2.5$. The second gives $-3R_{1}+R_{2}=(0,-2.5\\ |\\ -3.5)$, so $R=-2.5$ and $S=-3.5$. Hence $P+Q+R+S=0.5+2.5-2.5-3.5=-3$. Answer A.")

mcq(8, 6, "triangles", "方位角与内切圆", "Bearings and the incircle",
    "若在 $A$ 处测得 $B$ 的方位角是 $40^{\\circ}$，在 $C$ 处测得 $A$ 的方位角是 $300^{\\circ}$，$AB=4$，$AC=6$，求 $\\triangle ABC$ 的内切圆半径。",
    "From $A$ the bearing of $B$ is $40^{\\circ}$, and from $C$ the bearing of $A$ is $300^{\\circ}$. Given $AB=4$ and $AC=6$, find the radius of the incircle of $\\triangle ABC$.",
    ["$1.18$", "$1.25$", "$1.31$", "$1.42$"], 3,
    "由方位角得 $\\angle BAC=80^{\\circ}$，再用 $r=\\dfrac{\\Delta}{s}$。",
    "The bearings give $\\angle BAC=80^{\\circ}$; then use $r=\\dfrac{\\Delta}{s}$.",
    "$C$ 测得 $A$ 的方位角 $300^{\\circ}$ 表示 $C\\to A$ 的方向为 $300^{\\circ}$，故 $A\\to C$ 为 $120^{\\circ}$。于是 $\\angle BAC=120^{\\circ}-40^{\\circ}=80^{\\circ}$。由余弦定理 $BC^{2}=16+36-48\\cos80^{\\circ}=52-8.335=43.665$，$BC\\approx6.608$，周长一半 $s\\approx8.304$。面积 $=\\dfrac12(4)(6)\\sin80^{\\circ}\\approx11.818$，故 $r=\\dfrac{11.818}{8.304}\\approx1.42$。故选 D。",
    "The bearing $300^{\\circ}$ from $C$ to $A$ means $A\\to C$ is $120^{\\circ}$, so $\\angle BAC=80^{\\circ}$. The cosine rule gives $BC^{2}=16+36-48\\cos80^{\\circ}=43.665$, so $BC\\approx6.608$ and $s\\approx8.304$. The area is $\\dfrac12(4)(6)\\sin80^{\\circ}\\approx11.818$, hence $r=\\dfrac{11.818}{8.304}\\approx1.42$. Answer D.")

mcq(9, 6, "trigonometry", "两角和的正切", "Tangent of a sum",
    "设 $\\tan\\alpha$ 与 $\\tan\\beta$ 为方程式 $x^{2}-2x=5$ 的二根，求 $\\tan(\\alpha+\\beta)$。",
    "If $\\tan\\alpha$ and $\\tan\\beta$ are the roots of the equation $x^{2}-2x=5$, find $\\tan(\\alpha+\\beta)$.",
    ["$-3$", "$7$", "$-\\dfrac12$", "$\\dfrac13$"], 3,
    "两根之和为 2，两根之积为 $-5$，代入和角公式。",
    "The sum of the roots is $2$ and the product is $-5$; substitute into the addition formula.",
    "由根与系数的关系，$\\tan\\alpha+\\tan\\beta=2$，$\\tan\\alpha\\tan\\beta=-5$。故 $\\tan(\\alpha+\\beta)=\\dfrac{2}{1-(-5)}=\\dfrac{2}{6}=\\dfrac13$。故选 D。",
    "By the relations between roots and coefficients, $\\tan\\alpha+\\tan\\beta=2$ and $\\tan\\alpha\\tan\\beta=-5$. Hence $\\tan(\\alpha+\\beta)=\\dfrac{2}{1+5}=\\dfrac13$. Answer D.")

mcq(10, 6, "trigonometry", "三角函数的极值", "Extremum of a trigonometric expression",
    "求 $3\\sin x-\\sqrt5\\cos x+7$ 的极大值。",
    "Find the maximum value of $3\\sin x-\\sqrt5\\cos x+7$.",
    ["$8$", "$21$", "$\\sqrt7(\\sqrt7+\\sqrt2)$", "$\\sqrt7(\\sqrt7+\\sqrt3)$"], 2,
    "振幅 $R=\\sqrt{3^{2}+(\\sqrt5)^{2}}=\\sqrt{14}$。",
    "The amplitude is $R=\\sqrt{3^{2}+5}=\\sqrt{14}$.",
    "$3\\sin x-\\sqrt5\\cos x$ 可写成 $R\\sin(x-\\theta)$，其中 $R=\\sqrt{9+5}=\\sqrt{14}$，故其极大值为 $\\sqrt{14}$，整个式子极大值 $=7+\\sqrt{14}$。而 $\\sqrt7(\\sqrt7+\\sqrt2)=7+\\sqrt{14}$。故选 C。",
    "$3\\sin x-\\sqrt5\\cos x$ equals $R\\sin(x-\\theta)$ with $R=\\sqrt{9+5}=\\sqrt{14}$, so the whole expression has maximum $7+\\sqrt{14}$. Since $\\sqrt7(\\sqrt7+\\sqrt2)=7+\\sqrt{14}$, answer C.")

mcq(11, 6, "coordinates", "多边形的面积", "Area of a polygon",
    "求由顶点 $(3,-5)$、$(-1,0)$、$(0,-4)$、$(-2,2)$、$(1,1)$ 所围成的凸多边形面积。",
    "Find the area of the convex polygon with vertices $(3,-5)$, $(-1,0)$, $(0,-4)$, $(-2,2)$ and $(1,1)$.",
    ["$9$", "$15$", "$21$", "$30$"], 1,
    "先按逆时针（或顺时针）顺序排列顶点，再用鞋带公式。",
    "Arrange the vertices in order around the polygon, then use the shoelace formula.",
    "按顺序 $(0,-4)\\to(3,-5)\\to(1,1)\\to(-2,2)\\to(-1,0)$ 使用鞋带公式：$S_{1}=0(-5)+3(1)+1(2)+(-2)(0)+(-1)(-4)=9$；$S_{2}=(-4)(3)+(-5)(1)+1(-2)+2(-1)+0(0)=-21$。面积 $=\\dfrac12|9-(-21)|=15$。故选 B。",
    "Taking the order $(0,-4)\\to(3,-5)\\to(1,1)\\to(-2,2)\\to(-1,0)$, the shoelace formula gives $S_{1}=9$ and $S_{2}=-21$, so the area is $\\dfrac12|9+21|=15$. Answer B.")

mcq(12, 7, "lines", "两直线的夹角", "Angle between two lines",
    "求直线 $\\dfrac x2+\\dfrac y3=1$ 与直线 $x-2y=3$ 的夹角之正切值。",
    "Find the tangent of the angle between the lines $\\dfrac x2+\\dfrac y3=1$ and $x-2y=3$.",
    ["$6$", "$7$", "$8$", "$9$"], 2,
    "两斜率分别为 $-\\dfrac32$ 与 $\\dfrac12$，用 $\\tan\\theta=\\left|\\dfrac{m_{1}-m_{2}}{1+m_{1}m_{2}}\\right|$。",
    "The gradients are $-\\dfrac32$ and $\\dfrac12$; use $\\tan\\theta=\\left|\\dfrac{m_{1}-m_{2}}{1+m_{1}m_{2}}\\right|$.",
    "第一式化为 $y=-\\dfrac32x+3$，$m_{1}=-\\dfrac32$；第二式 $y=\\dfrac12x-\\dfrac32$，$m_{2}=\\dfrac12$。$\\tan\\theta=\\left|\\dfrac{-\\frac32-\\frac12}{1-\\frac34}\\right|=\\dfrac{2}{\\frac14}=8$。故选 C。",
    "The lines have gradients $m_{1}=-\\dfrac32$ and $m_{2}=\\dfrac12$. Then $\\tan\\theta=\\left|\\dfrac{-2}{1-\\frac34}\\right|=8$. Answer C.")

mcq(13, 7, "circles", "点与圆的位置关系", "Position of a point relative to a circle",
    "设圆 $x^{2}+y^{2}-4(x-y)=1$，则 $P(5,2)$ 在 ____，$P$ 到圆的最长距离是 ____。",
    "For the circle $x^{2}+y^{2}-4(x-y)=1$, the point $P(5,2)$ lies ____ the circle, and the greatest distance from $P$ to the circle is ____.",
    [{"zh": "圆内，2", "en": "inside, 2"}, {"zh": "圆内，8", "en": "inside, 8"},
     {"zh": "圆外，2", "en": "outside, 2"}, {"zh": "圆外，8", "en": "outside, 8"}], 3,
    "配方求圆心与半径，比较 $P$ 到圆心的距离。",
    "Complete the square to find the centre and radius, then compare with the distance from $P$.",
    "$x^{2}+y^{2}-4x+4y-1=0\\Rightarrow(x-2)^{2}+(y+2)^{2}=1+4+4=9$，圆心 $(2,-2)$，半径 $3$。$P(5,2)$ 到圆心距离 $=\\sqrt{3^{2}+4^{2}}=5>3$，故 $P$ 在圆外；最长距离 $=5+3=8$。故选 D。",
    "$x^{2}+y^{2}-4x+4y-1=0$ gives $(x-2)^{2}+(y+2)^{2}=9$, so the centre is $(2,-2)$ and the radius is $3$. The distance $\\sqrt{9+16}=5>3$, so $P$ is outside and the greatest distance is $5+3=8$. Answer D.")

mcq(14, 7, "statistics", "中位数", "Median",
    "表一所示为训导处在十月份所统计的学生缺席天数及其对应的人数。根据表一，若中位数是 4 天，求 $x$ 的取值范围。",
    "Table 1 shows the number of days of absence of students in October and the corresponding numbers of students. Given that the median is 4 days, find the range of values of $x$.",
    ["$1\\le x\\le16$", "$2\\le x\\le14$", "$3\\le x\\le12$", "$4\\le x\\le10$"], 1,
    "总人数 $=37+x$，中位数为 4 要求「少于 4 天」的人数小于一半、「不多于 4 天」的人数大于一半。",
    "The total is $37+x$; a median of $4$ requires the count below $4$ to be less than half and the count up to $4$ to exceed half.",
    "总人数 $n=3+8+x+7+10+9=37+x$。少于 4 天者有 $11+x$ 人，不多于 4 天者有 $18+x$ 人。中位数为 4 需 $11+x<\\dfrac{37+x}{2}$ 且 $18+x>\\dfrac{37+x}{2}$。前者给 $x<15$，后者给 $x>1$，故 $2\\le x\\le14$。故选 B。",
    "The total is $n=37+x$. There are $11+x$ students with fewer than 4 days and $18+x$ with at most 4 days. A median of 4 needs $11+x<\\dfrac{37+x}{2}$ and $18+x>\\dfrac{37+x}{2}$, giving $x<15$ and $x>1$, i.e. $2\\le x\\le14$. Answer B.",
    table={"head": [{"zh": "天数", "en": "Days"}, "1", "2", "3", "4", "5", "6"],
           "rows": [[{"zh": "人数", "en": "Number of students"}, "3", "8", "$x$", "7", "10", "9"]]},
    issue="原卷表格标题为「表一」。",
    issueEn="The table is labelled Table 1 in the original paper.")

mcq(15, 7, "permutations", "排列组合", "Permutations and combinations",
    "由 0 至 4 可组成多少个数字不重复且十位数是奇数的四位偶数？",
    "How many four-digit even numbers with no repeated digits and an odd tens digit can be formed using the digits 0 to 4?",
    ["$12$", "$16$", "$28$", "$36$"], 2,
    "按个位数分类：个位为 0、2、4 三种情形分别计数。",
    "Split into cases according to the units digit: 0, 2 or 4.",
    "个位为 0：十位可取 1 或 3（2 种），其余两位由剩 3 个数字排（$3\\times2=6$），共 $2\\times6=12$ 个。个位为 2：十位可取 1 或 3（2 种），剩下含 0 的 3 个数字中千位不能为 0（2 种），百位 2 种，共 $2\\times2\\times2=8$ 个。个位为 4：同理 8 个。合计 $12+8+8=28$。故选 C。",
    "Units digit 0: the tens digit is 1 or 3 (2 ways) and the other two places take the remaining 3 digits in $3\\times2=6$ ways, giving 12 numbers. Units digit 2: tens digit 1 or 3 (2 ways), thousands digit chosen from the remaining three digits excluding 0 (2 ways), hundreds digit 2 ways, giving $2\\times2\\times2=8$. Units digit 4: another 8. Total $12+8+8=28$. Answer C.")

mcq(16, 7, "probability", "期望值", "Expected value",
    "Dragonfly 航空公司欲售卖一项航班保障计划予乘客。当航班延误一个小时或以上时，乘客将获赔 RM250。根据统计，此航空公司航班延误一小时或以上的概率是 2%。已知航空公司大量售卖这项计划，则每份保单的期望利润为 RM3。求该保障计划的保费。",
    "Dragonfly Airlines sells a flight-protection plan. A passenger is compensated RM250 when a flight is delayed by an hour or more, and the probability of such a delay is 2%. When the plan is sold in large numbers the expected profit per policy is RM3. Find the premium of the plan.",
    [{"zh": "RM5", "en": "RM5"}, {"zh": "RM6", "en": "RM6"},
     {"zh": "RM7", "en": "RM7"}, {"zh": "RM8", "en": "RM8"}], 3,
    "期望利润 $=$ 保费 $-$ 期望赔偿。",
    "Expected profit $=$ premium $-$ expected compensation.",
    "设保费为 $x$，每份保单的期望赔偿 $=0.02\\times250=\\text{RM}5$。期望利润 $=x-5=3$，故 $x=\\text{RM}8$。故选 D。",
    "Let the premium be $x$. The expected compensation is $0.02\\times250=\\text{RM}5$, so the expected profit is $x-5=3$, giving $x=\\text{RM}8$. Answer D.")

mcq(17, 8, "limits", "重要极限", "Standard limits",
    "求 $\\lim\\limits_{x\\to0}\\left[\\dfrac{x(1-4x)^{-\\frac2x}}{\\sin3x\\cos5x}\\right]$。",
    "Evaluate $\\lim\\limits_{x\\to0}\\left[\\dfrac{x(1-4x)^{-\\frac2x}}{\\sin3x\\cos5x}\\right]$.",
    ["$\\dfrac{e^{8}}{3}$", "$\\dfrac{e^{4}}{2}$", "$2e^{4}$", "$3e^{8}$"], 0,
    "$(1-4x)^{-2/x}\\to e^{8}$，$\\dfrac{x}{\\sin3x}\\to\\dfrac13$，$\\cos5x\\to1$。",
    "$(1-4x)^{-2/x}\\to e^{8}$, $\\dfrac{x}{\\sin3x}\\to\\dfrac13$ and $\\cos5x\\to1$.",
    "$\\lim(1-4x)^{-2/x}=\\lim\\left[(1+(-4x))^{\\frac{1}{-4x}}\\right]^{8}=e^{8}$；$\\lim\\dfrac{x}{\\sin3x}=\\lim\\dfrac{1}{3}\\cdot\\dfrac{3x}{\\sin3x}=\\dfrac13$；$\\cos5x\\to1$。故原式 $=e^{8}\\cdot\\dfrac13=\\dfrac{e^{8}}{3}$。故选 A。",
    "$\\lim(1-4x)^{-2/x}=e^{8}$, $\\lim\\dfrac{x}{\\sin3x}=\\dfrac13$ and $\\cos5x\\to1$, so the limit is $\\dfrac{e^{8}}{3}$. Answer A.")

mcq(18, 8, "derivatives", "函数的性质", "Properties of a curve",
    "关于函数 $y=x^{2}(x^{2}+2)+1$，下列哪项说明是正确的？",
    "For the function $y=x^{2}(x^{2}+2)+1$, which statement is correct?",
    [{"zh": "此函数有两个驻点", "en": "The curve has two stationary points"},
     {"zh": "此函数有一个拐点", "en": "The curve has one point of inflexion"},
     {"zh": "减函数区间是 $(0,\\infty)$", "en": "The curve is decreasing on $(0,\\infty)$"},
     {"zh": "下凸区间是 $(-\\infty,\\infty)$", "en": "The curve is concave upwards on $(-\\infty,\\infty)$"}], 3,
    "$y=(x^{2}+1)^{2}$，$y'=4x(x^{2}+1)$，$y''=12x^{2}+4$。",
    "$y=(x^{2}+1)^{2}$, so $y'=4x(x^{2}+1)$ and $y''=12x^{2}+4$.",
    "$y=x^{4}+2x^{2}+1=(x^{2}+1)^{2}$。$y'=4x^{3}+4x=4x(x^{2}+1)$，只有 $x=0$ 一个驻点，故 A 错。$y''=12x^{2}+4>0$ 对一切 $x$ 成立，曲线处处下凸（凹向上），且无拐点，故 D 对、B 错。$x<0$ 时 $y'<0$，故 $(0,\\infty)$ 是增区间，C 错。故选 D。",
    "$y=(x^{2}+1)^{2}$, with $y'=4x(x^{2}+1)$ and $y''=12x^{2}+4>0$. There is only one stationary point ($x=0$), so A is wrong; there is no point of inflexion and the curve is concave upwards everywhere, so D is right and B is wrong; $y'<0$ for $x<0$, so the curve increases on $(0,\\infty)$ and C is wrong. Answer D.")

mcq(19, 8, "derivatives", "体积的最大值", "Maximum volume",
    "一个直圆锥的侧长为 $3\\ \\text{cm}$。求圆锥的高，使其体积为最大值。",
    "A right circular cone has slant height $3\\ \\text{cm}$. Find its height so that its volume is a maximum.",
    ["$\\sqrt2$", "$\\sqrt3$", "$\\sqrt5$", "$\\sqrt7$"], 1,
    "设高 $h$，则 $r^{2}=9-h^{2}$，$V=\\dfrac13\\pi(9-h^{2})h$。",
    "With height $h$, $r^{2}=9-h^{2}$ and $V=\\dfrac13\\pi(9-h^{2})h$.",
    "设高为 $h$，半径 $r$ 满足 $r^{2}+h^{2}=9$，故 $V=\\dfrac13\\pi(9-h^{2})h=\\dfrac{\\pi}{3}(9h-h^{3})$。$\\dfrac{dV}{dh}=\\dfrac{\\pi}{3}(9-3h^{2})=0\\Rightarrow h=\\sqrt3$（取正）。$h=\\sqrt3$ 时 $\\dfrac{d^{2}V}{dh^{2}}=-2\\pi h<0$，为极大值。故高为 $\\sqrt3\\ \\text{cm}$。故选 B。",
    "Let the height be $h$; then $r^{2}=9-h^{2}$ and $V=\\dfrac{\\pi}{3}(9h-h^{3})$. Setting $\\dfrac{dV}{dh}=\\dfrac{\\pi}{3}(9-3h^{2})=0$ gives $h=\\sqrt3$, and $\\dfrac{d^{2}V}{dh^{2}}=-2\\pi h<0$ there, so it is a maximum. Answer B.")

mcq(20, 8, "integration", "曲线间的面积", "Area between curves",
    "如图一所示，求由曲线 $y=\\tan x$、曲线 $y=e^{2x-1}$、$y$ 轴与直线 $x=1$ 所围成区域的面积。",
    "As shown in Figure 1, find the area of the region bounded by the curves $y=\\tan x$ and $y=e^{2x-1}$, the $y$-axis and the line $x=1$.",
    ["$\\dfrac e2-\\dfrac{1}{2e}+\\ln\\cos1$", "$\\dfrac e2+\\dfrac{1}{2e}-\\ln\\cos1$",
     "$\\dfrac e2-\\dfrac{1}{2e}+\\ln\\sec1$", "$\\dfrac e2+\\dfrac{1}{2e}-\\ln\\sec1$"], 0,
    "在 $[0,1]$ 上 $e^{2x-1}\\ge\\tan x$，面积 $=\\int_{0}^{1}\\left(e^{2x-1}-\\tan x\\right)dx$。",
    "On $[0,1]$, $e^{2x-1}\\ge\\tan x$, so the area is $\\int_{0}^{1}\\left(e^{2x-1}-\\tan x\\right)dx$.",
    "面积 $=\\displaystyle\\int_{0}^{1}\\left(e^{2x-1}-\\tan x\\right)dx=\\left[\\dfrac{e^{2x-1}}{2}+\\ln\\cos x\\right]_{0}^{1}=\\left(\\dfrac e2+\\ln\\cos1\\right)-\\left(\\dfrac{1}{2e}+0\\right)=\\dfrac e2-\\dfrac{1}{2e}+\\ln\\cos1$。故选 A。",
    "The area is $\\displaystyle\\int_{0}^{1}\\left(e^{2x-1}-\\tan x\\right)dx=\\left[\\dfrac{e^{2x-1}}{2}+\\ln\\cos x\\right]_{0}^{1}=\\dfrac e2-\\dfrac{1}{2e}+\\ln\\cos1$. Answer A.",
    figure={"src": "fig-q20.svg", "alt": "y=tan x 与 y=e^(2x-1) 在 0 到 1 之间围成的区域", "caption": "图一（Q20）", "captionEn": "Figure 1 (Q20)"})

# ==================== 试卷二 甲组 ====================
q2(1, 5, "p2jia", "4%", "quadratics", "抛物线与直线的位置关系", "A parabola and a line",
   [{"label": "", "marks": "4%",
     "zh": "若抛物线 $x^{2}-y=kx-1$ 与直线 $x+y=k$ 不相交，求 $k$ 的可能整数值。",
     "en": "The parabola $x^{2}-y=kx-1$ and the line $x+y=k$ do not intersect. Find the possible integral values of $k$."}],
   "联立消去 $y$，得关于 $x$ 的二次式，令判别式小于零。",
   "Eliminate $y$ and require the discriminant of the resulting quadratic in $x$ to be negative.",
   [{"label": "解", "labelEn": "Solution",
     "text": "由 $x+y=k$ 得 $y=k-x$，又 $y=x^{2}-kx+1$，故 $x^{2}-kx+1=k-x$，即 $x^{2}+(1-k)x+(1-k)=0$。不相交要求判别式 $<0$：$(1-k)^{2}-4(1-k)<0\\Rightarrow(1-k)(-3-k)<0\\Rightarrow(k-1)(k+3)<0$，故 $-3<k<1$。整数 $k=-2,-1,0$。",
     "textEn": "From $x+y=k$, $y=k-x$; also $y=x^{2}-kx+1$. Hence $x^{2}+(1-k)x+(1-k)=0$. No intersection requires the discriminant to be negative: $(1-k)^{2}-4(1-k)<0$, i.e. $(k-1)(k+3)<0$, so $-3<k<1$. The integral values are $k=-2,-1,0$."}])

q2(2, 5, "p2jia", "4%", "trigonometry", "余割恒等式", "A cosecant identity",
   [{"label": "", "marks": "4%",
     "zh": "证明 $\\operatorname{cosec}2\\theta-\\cot2\\theta=\\tan\\theta$。据此，以最简根式表示 $\\cot22\\dfrac12^{\\circ}$ 的值。",
     "en": "Prove that $\\operatorname{cosec}2\\theta-\\cot2\\theta=\\tan\\theta$. Hence express $\\cot22\\dfrac12^{\\circ}$ in simplest surd form."}],
   "把左边通分，再用 $1-\\cos2\\theta=2\\sin^{2}\\theta$ 与 $\\sin2\\theta=2\\sin\\theta\\cos\\theta$；取 $\\theta=22.5^{\\circ}$。",
   "Combine the left side over a common denominator, use $1-\\cos2\\theta=2\\sin^{2}\\theta$ and $\\sin2\\theta=2\\sin\\theta\\cos\\theta$, then put $\\theta=22.5^{\\circ}$.",
   [{"label": "证明", "labelEn": "Proof",
     "text": "$\\operatorname{cosec}2\\theta-\\cot2\\theta=\\dfrac{1}{\\sin2\\theta}-\\dfrac{\\cos2\\theta}{\\sin2\\theta}=\\dfrac{1-\\cos2\\theta}{\\sin2\\theta}=\\dfrac{2\\sin^{2}\\theta}{2\\sin\\theta\\cos\\theta}=\\dfrac{\\sin\\theta}{\\cos\\theta}=\\tan\\theta$。",
     "textEn": "$\\operatorname{cosec}2\\theta-\\cot2\\theta=\\dfrac{1-\\cos2\\theta}{\\sin2\\theta}=\\dfrac{2\\sin^{2}\\theta}{2\\sin\\theta\\cos\\theta}=\\tan\\theta$."},
    {"label": "求值", "labelEn": "Evaluation",
     "text": "取 $\\theta=22.5^{\\circ}$，则 $2\\theta=45^{\\circ}$：$\\operatorname{cosec}45^{\\circ}-\\cot45^{\\circ}=\\tan22.5^{\\circ}$，即 $\\sqrt2-1=\\tan22.5^{\\circ}$。故 $\\cot22.5^{\\circ}=\\dfrac{1}{\\sqrt2-1}=\\sqrt2+1$。",
     "textEn": "Put $\\theta=22.5^{\\circ}$, so $2\\theta=45^{\\circ}$: $\\operatorname{cosec}45^{\\circ}-\\cot45^{\\circ}=\\tan22.5^{\\circ}$, i.e. $\\sqrt2-1=\\tan22.5^{\\circ}$. Hence $\\cot22.5^{\\circ}=\\dfrac{1}{\\sqrt2-1}=\\sqrt2+1$."}])

q2(3, 5, "p2jia", "4%", "circles", "与两轴及一直线相切的圆", "A circle tangent to both axes and a line",
   [{"label": "", "marks": "4%",
     "zh": "一圆与正 $x$ 轴、正 $y$ 轴、及直线 $y=x+2$ 都相切，求与圆心相距 1 的弦之弦长。",
     "en": "A circle is tangent to the positive $x$-axis, the positive $y$-axis and the line $y=x+2$. Find the length of the chord whose distance from the centre is $1$."}],
   "与正两轴相切且在第一象限，圆心为 $(r,r)$；再由到 $x-y+2=0$ 的距离等于 $r$ 定出 $r$。",
   "A circle tangent to both positive axes has centre $(r,r)$; the distance to $x-y+2=0$ equals $r$, which fixes $r$.",
   [{"label": "求圆", "labelEn": "The circle",
     "text": "圆心为 $(r,r)$，半径 $r$。到直线 $x-y+2=0$ 的距离 $=\\dfrac{|r-r+2|}{\\sqrt2}=\\sqrt2=r$，故 $r=\\sqrt2$，圆为 $(x-\\sqrt2)^{2}+(y-\\sqrt2)^{2}=2$。",
     "textEn": "With centre $(r,r)$ and radius $r$, the distance to $x-y+2=0$ is $\\dfrac{|r-r+2|}{\\sqrt2}=\\sqrt2$, so $r=\\sqrt2$ and the circle is $(x-\\sqrt2)^{2}+(y-\\sqrt2)^{2}=2$."},
    {"label": "求弦长", "labelEn": "The chord",
     "text": "半径 $\\sqrt2$，弦心距 $1$，半弦长 $=\\sqrt{(\\sqrt2)^{2}-1^{2}}=1$，故弦长 $=2$。",
     "textEn": "With radius $\\sqrt2$ and distance $1$, half the chord is $\\sqrt{2-1}=1$, so the chord is $2$."}])

q2(4, 5, "p2jia", "4%", "statistics", "综合物价指数与排列", "Composite price index and arrangements",
   [{"label": "(a)", "marks": "2%",
     "zh": "根据表一，问 2020 至 2024 年五种食品的综合物价共上涨了多少？",
     "en": "Using Table 1, by what percentage did the composite price index of the five kinds of food rise from 2020 to 2024?"},
    {"label": "(b)", "marks": "2%",
     "zh": "若超市决定在周一到周五，每天针对表一分类中的其中一类食品进行促销，且每一类皆安排一天进行促销。周一及周五安排蔬果类，而其他类别的食品则安排在周二至周四。问共有几种不同的促销顺序安排？",
     "en": "The supermarket promotes one category of food each day from Monday to Friday, one day per category. Vegetables and fruit are scheduled on Monday and Friday, while the other categories are scheduled from Tuesday to Thursday. How many different promotion schedules are there?"}],
   "(a) 以销售占比为权重求加权平均；(b) 周一、周五排蔬菜与水果，周二至周四排肉类、鱼类、海鲜。",
   "(a) Take the weighted mean with the sales proportions as weights; (b) place vegetables and fruit on Monday and Friday, and meat, fish, seafood from Tuesday to Thursday.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "以销售占比为权重：综合指数 $=0.26(108)+0.22(112)+0.09(135)+0.25(98)+0.18(101)=107.55$，即共上涨 $107.55-100=7.55\\%$。",
     "textEn": "Weighted by the shares of sales, the composite index is $0.26(108)+0.22(112)+0.09(135)+0.25(98)+0.18(101)=107.55$, so prices rose by $7.55\\%$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "周一、周五排蔬菜与水果：$2!=2$ 种；周二至周四排肉类、鱼类、海鲜：$3!=6$ 种。共 $2\\times6=12$ 种。",
     "textEn": "Vegetables and fruit fill Monday and Friday in $2!=2$ ways; meat, fish and seafood fill Tuesday to Thursday in $3!=6$ ways. Total $12$."}],
   table={"head": [{"zh": "食品种类", "en": "Category"}, {"zh": "肉类", "en": "Meat"}, {"zh": "鱼类", "en": "Fish"},
                   {"zh": "海鲜", "en": "Seafood"}, {"zh": "蔬菜", "en": "Vegetables"}, {"zh": "水果", "en": "Fruit"}],
          "rows": [[{"zh": "物价指数", "en": "Price index"}, "108", "112", "135", "98", "101"],
                   [{"zh": "销售占比", "en": "Share of sales"}, "26%", "22%", "9%", "25%", "18%"]]})

q2(5, 5, "p2jia", "4%", "integration", "分段函数的定积分", "Definite integral of a piecewise function",
   [{"label": "", "marks": "4%",
     "zh": "已知 $f(x)=\\begin{cases}2^{x}\\ln2, & -3<x\\le1\\\\ \\dfrac{1}{x\\ln5}, & 1<x<5\\end{cases}$，求 $\\displaystyle\\int_{-3}^{5}f(x)\\,dx$。",
     "en": "Given $f(x)=\\begin{cases}2^{x}\\ln2, & -3<x\\le1\\\\ \\dfrac{1}{x\\ln5}, & 1<x<5\\end{cases}$, find $\\displaystyle\\int_{-3}^{5}f(x)\\,dx$."}],
   "在 $x=1$ 处分段积分：前段是 $2^{x}$ 的导数，后段是 $\\log_{5}x$ 的导数。",
   "Split the integral at $x=1$: the first piece is the derivative of $2^{x}$, the second that of $\\log_{5}x$.",
   [{"label": "解", "labelEn": "Solution",
     "text": "$\\displaystyle\\int_{-3}^{1}2^{x}\\ln2\\,dx=\\left[2^{x}\\right]_{-3}^{1}=2-\\dfrac18=\\dfrac{15}{8}$；$\\displaystyle\\int_{1}^{5}\\dfrac{dx}{x\\ln5}=\\left[\\log_{5}x\\right]_{1}^{5}=1-0=1$。故总和 $=\\dfrac{15}{8}+1=\\dfrac{23}{8}=2.875$。",
     "textEn": "$\\displaystyle\\int_{-3}^{1}2^{x}\\ln2\\,dx=\\left[2^{x}\\right]_{-3}^{1}=2-\\dfrac18=\\dfrac{15}{8}$ and $\\displaystyle\\int_{1}^{5}\\dfrac{dx}{x\\ln5}=\\left[\\log_{5}x\\right]_{1}^{5}=1$. The total is $\\dfrac{15}{8}+1=\\dfrac{23}{8}=2.875$."}])

# ==================== 试卷二 乙组 ====================
q2(6, 6, "p2yi4", "10%", "logarithms", "对数方程与综合除法", "Logarithmic equation and polynomial division",
   [{"label": "(a)", "marks": "3%",
     "zh": "解方程式 $x^{2\\log x-1}=10^{3}$。",
     "en": "Solve the equation $x^{2\\log x-1}=10^{3}$."},
    {"label": "(b)", "marks": "3%",
     "zh": "根据下列已知条件，求一元二次多项式 $f(x)$ 的展开式：① $f\\left(-\\dfrac14\\right)=0$；② $f(x)$ 可被 $(2x-5)$ 整除；③ $f(x)$ 被 $(x+2)$ 除的余数等于 $126$。",
     "en": "Find the expanded form of the quadratic polynomial $f(x)$ which satisfies: (i) $f\\left(-\\dfrac14\\right)=0$; (ii) $f(x)$ is divisible by $(2x-5)$; (iii) the remainder when $f(x)$ is divided by $(x+2)$ is $126$."},
    {"label": "(c)", "marks": "4%",
     "zh": "证明级数 $1\\times4+2\\times5+3\\times6+\\cdots$ 至第 $n$ 项的和为 $\\dfrac{n(n+1)(n+5)}{3}$。",
     "en": "Show that the sum of the series $1\\times4+2\\times5+3\\times6+\\cdots$ to $n$ terms is $\\dfrac{n(n+1)(n+5)}{3}$."}],
   "(a) 两边取对数，令 $L=\\log x$；(b) 设 $f(x)=a\\left(x+\\dfrac14\\right)\\left(x-\\dfrac52\\right)$；(c) 通项 $k(k+3)=k^{2}+3k$，分别求和。",
   "(a) Take logarithms and set $L=\\log x$; (b) write $f(x)=a\\left(x+\\dfrac14\\right)\\left(x-\\dfrac52\\right)$; (c) the $k$-th term is $k(k+3)=k^{2}+3k$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "两边取常用对数：$(2\\log x-1)\\log x=3$。令 $L=\\log x$：$2L^{2}-L-3=0\\Rightarrow(2L-3)(L+1)=0$，故 $L=\\dfrac32$ 或 $L=-1$，即 $x=10\\sqrt{10}$ 或 $x=\\dfrac{1}{10}$。",
     "textEn": "Take logarithms base 10: $(2\\log x-1)\\log x=3$. With $L=\\log x$, $2L^{2}-L-3=0$, i.e. $(2L-3)(L+1)=0$. Hence $L=\\dfrac32$ or $-1$, giving $x=10\\sqrt{10}$ or $x=0.1$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "由 ①、②，$f(x)=a\\left(x+\\dfrac14\\right)\\left(x-\\dfrac52\\right)$。由 ③，$f(-2)=a\\left(-\\dfrac74\\right)\\left(-\\dfrac92\\right)=\\dfrac{63}{8}a=126$，故 $a=16$。于是 $f(x)=16\\left(x+\\dfrac14\\right)\\left(x-\\dfrac52\\right)=16\\left(x^{2}-\\dfrac94x-\\dfrac58\\right)=16x^{2}-36x-10$。检验：$f(-2)=64+72-10=126$。",
     "textEn": "From (i) and (ii), $f(x)=a\\left(x+\\dfrac14\\right)\\left(x-\\dfrac52\\right)$. From (iii), $f(-2)=a\\left(-\\dfrac74\\right)\\left(-\\dfrac92\\right)=\\dfrac{63}{8}a=126$, so $a=16$ and $f(x)=16\\left(x^{2}-\\dfrac94x-\\dfrac58\\right)=16x^{2}-36x-10$. Check: $f(-2)=126$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "第 $k$ 项为 $k(k+3)=k^{2}+3k$，故和 $=\\displaystyle\\sum_{k=1}^{n}k^{2}+3\\sum_{k=1}^{n}k=\\dfrac{n(n+1)(2n+1)}{6}+\\dfrac{3n(n+1)}{2}=\\dfrac{n(n+1)}{6}\\left[(2n+1)+9\\right]=\\dfrac{n(n+1)(2n+10)}{6}=\\dfrac{n(n+1)(n+5)}{3}$。",
     "textEn": "The $k$-th term is $k(k+3)=k^{2}+3k$, so the sum is $\\dfrac{n(n+1)(2n+1)}{6}+\\dfrac{3n(n+1)}{2}=\\dfrac{n(n+1)(2n+10)}{6}=\\dfrac{n(n+1)(n+5)}{3}$."}])

q2(7, 6, "p2yi4", "10%", "functions", "反函数与逆矩阵", "Inverse functions and inverse matrices",
   [{"label": "(a)", "marks": "4%",
     "zh": "已知函数 $f(x)=2x+3$，$x\\in\\mathbf{R}$ 及 $g(x)=x^{2}-1$，$x\\ge0$。求方程式 $f^{-1}(x)=g^{-1}(x)$ 的解（答案以最简根式表示）。",
     "en": "Given $f(x)=2x+3$ for $x\\in\\mathbf{R}$ and $g(x)=x^{2}-1$ for $x\\ge0$, solve the equation $f^{-1}(x)=g^{-1}(x)$, giving the answer in simplest surd form."},
    {"label": "(b)(i)", "marks": "2%",
     "zh": "设矩阵 $A=\\begin{pmatrix}1&-3&2\\\\0&5&-1\\\\-2&4&0\\end{pmatrix}$ 及其逆矩阵 $A^{-1}=\\dfrac1m\\begin{pmatrix}4&n&-7\\\\2&4&1\\\\10&2&5\\end{pmatrix}$，求 $m$ 与 $n$ 的值。",
     "en": "Given $A=\\begin{pmatrix}1&-3&2\\\\0&5&-1\\\\-2&4&0\\end{pmatrix}$ and $A^{-1}=\\dfrac1m\\begin{pmatrix}4&n&-7\\\\2&4&1\\\\10&2&5\\end{pmatrix}$, find $m$ and $n$."},
    {"label": "(b)(ii)", "marks": "2%",
     "zh": "据此，利用 $A^{-1}$ 解方程组 $\\begin{cases}x-3y+2z=20\\\\5y+20=z\\\\x=2y+7\\end{cases}$。",
     "en": "Hence use $A^{-1}$ to solve the system $\\begin{cases}x-3y+2z=20\\\\5y+20=z\\\\x=2y+7\\end{cases}$."},
    {"label": "(b)(iii)", "marks": "2%",
     "zh": "利用克拉姆法则验证题 7b(ii) 方程组中 $y$ 的值是否正确。",
     "en": "Use Cramer's rule to verify the value of $y$ found in 7(b)(ii)."}],
   "(a) $f^{-1}(x)=\\dfrac{x-3}{2}$，$g^{-1}(x)=\\sqrt{x+1}$，平方后须检验；(b) 先求 $\\det A$ 与 $adj(A)$。",
   "(a) $f^{-1}(x)=\\dfrac{x-3}{2}$ and $g^{-1}(x)=\\sqrt{x+1}$; square and check. (b) Find $\\det A$ and $adj(A)$ first.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$f^{-1}(x)=\\dfrac{x-3}{2}$；由 $y=x^{2}-1$（$x\\ge0$）得 $g^{-1}(x)=\\sqrt{x+1}$。方程 $\\dfrac{x-3}{2}=\\sqrt{x+1}$ 要求 $x\\ge3$。平方得 $x^{2}-6x+9=4x+4\\Rightarrow x^{2}-10x+5=0\\Rightarrow x=5\\pm2\\sqrt5$。因 $5-2\\sqrt5\\approx0.53<3$ 不合，故 $x=5+2\\sqrt5$。",
     "textEn": "$f^{-1}(x)=\\dfrac{x-3}{2}$ and, since $x\\ge0$, $g^{-1}(x)=\\sqrt{x+1}$. The equation $\\dfrac{x-3}{2}=\\sqrt{x+1}$ needs $x\\ge3$. Squaring gives $x^{2}-10x+5=0$, so $x=5\\pm2\\sqrt5$. Since $5-2\\sqrt5\\approx0.53<3$, the solution is $x=5+2\\sqrt5$."},
    {"label": "(b)(i)", "labelEn": "(b)(i)",
     "text": "$\\det A=1(0+4)+3(0-2)+2(0+10)=4-6+20=18$，故 $m=18$。比较余子式：$adj(A)$ 的 (1,2) 元素为 $C_{21}=-[(-3)(0)-2(4)]=8$，故 $n=8$。",
     "textEn": "$\\det A=4-6+20=18$, so $m=18$. The $(1,2)$ entry of $adj(A)$ is $C_{21}=-[(-3)(0)-2(4)]=8$, so $n=8$."},
    {"label": "(b)(ii)", "labelEn": "(b)(ii)",
     "text": "方程组写成 $A\\dbinom{x}{y}{z}$ 形式为 $x-3y+2z=20$、$5y-z=-20$、$-2x+4y=-14$，即 $A\\mathbf{x}=\\dbinom{20}{-20}{-14}$。$\\mathbf{x}=A^{-1}\\mathbf{b}=\\dfrac1{18}\\dbinom{80-160+98}{40-80-14}{200-40-70}=\\dfrac1{18}\\dbinom{18}{-54}{90}=\\dbinom{1}{-3}{5}$。检验：$1+9+10=20$，$5(-3)+20=5=z$，$1=2(-3)+7$。",
     "textEn": "The system is $x-3y+2z=20$, $5y-z=-20$, $-2x+4y=-14$, i.e. $A\\mathbf{x}=\\dbinom{20}{-20}{-14}$. Then $\\mathbf{x}=\\dfrac1{18}\\dbinom{18}{-54}{90}=\\dbinom{1}{-3}{5}$, which checks in all three equations."},
    {"label": "(b)(iii)", "labelEn": "(b)(iii)",
     "text": "$D_{y}=\\begin{vmatrix}1&20&2\\\\0&-20&-1\\\\-2&-14&0\\end{vmatrix}=1(0-14)-20(0-2)+2(0-40)=-14+40-80=-54$，故 $y=\\dfrac{D_{y}}{\\det A}=\\dfrac{-54}{18}=-3$，与 (ii) 一致。",
     "textEn": "$D_{y}=-14+40-80=-54$, so $y=\\dfrac{-54}{18}=-3$, in agreement with (ii)."}])

q2(8, 7, "p2yi4", "10%", "trigonometry", "三角恒等式与球面航海", "Trigonometric identity and spherical sailing",
   [{"label": "(a)", "marks": "5%",
     "zh": "证明 $\\cos^{4}\\dfrac x2-\\sin^{4}\\dfrac x2=\\cos x$。据此，解方程式 $\\cos^{4}\\dfrac x2-\\sin^{4}\\dfrac x2=\\sin2x$，其中 $x\\in(-\\pi,\\pi)$。",
     "en": "Prove that $\\cos^{4}\\dfrac x2-\\sin^{4}\\dfrac x2=\\cos x$. Hence solve $\\cos^{4}\\dfrac x2-\\sin^{4}\\dfrac x2=\\sin2x$ for $x\\in(-\\pi,\\pi)$."},
    {"label": "(b)", "marks": "5%",
     "zh": "如图一所示，NGS 为本初子午线，AC 为地球直径，BC 为纬线圈直径。一飞机从 A 飞行至 B，再经过北极飞到 C，然后往西飞行至 D（$100^{\\circ}\\text{W}$）。如果此飞机全程平均速度为每小时 600 海里，并在 2024 年 11 月 11 日晚上 11 时出发，那么它会在 2024 年 11 月 13 日午夜 12 时前抵达目的地。请问此结论是否正确？试证明之。",
     "en": "In Figure 1, NGS is the prime meridian, AC is a diameter of the earth and BC is a diameter of the parallel of latitude. An aeroplane flies from A to B, then over the North Pole to C, and then westwards to D ($100^{\\circ}\\text{W}$). If it flies at an average speed of 600 knots and departs at 11 p.m. on 11 November 2024, it will reach its destination before midnight of 13 November 2024. Is this conclusion correct? Prove your answer."}],
   "(a) 用平方差再降幂；(b) $A$ 在 $30^{\\circ}\\text{S}$、$20^{\\circ}\\text{E}$，则 $C$ 为对径点 $30^{\\circ}\\text{N},160^{\\circ}\\text{W}$，$B$ 为 $30^{\\circ}\\text{N},20^{\\circ}\\text{E}$；三段航程分别算。",
   "(a) Use the difference of squares and double-angle formulae; (b) with $A$ at $30^{\\circ}\\text{S},20^{\\circ}\\text{E}$, the antipode $C$ is $30^{\\circ}\\text{N},160^{\\circ}\\text{W}$ and $B$ is $30^{\\circ}\\text{N},20^{\\circ}\\text{E}$; add the three legs.",
   [{"label": "(a) 恒等式", "labelEn": "(a) The identity",
     "text": "$\\cos^{4}\\dfrac x2-\\sin^{4}\\dfrac x2=\\left(\\cos^{2}\\dfrac x2+\\sin^{2}\\dfrac x2\\right)\\left(\\cos^{2}\\dfrac x2-\\sin^{2}\\dfrac x2\\right)=1\\cdot\\cos x=\\cos x$。",
     "textEn": "$\\cos^{4}\\dfrac x2-\\sin^{4}\\dfrac x2=\\left(\\cos^{2}\\dfrac x2-\\sin^{2}\\dfrac x2\\right)=\\cos x$."},
    {"label": "(a) 解方程", "labelEn": "(a) The equation",
     "text": "方程化为 $\\cos x=\\sin2x=2\\sin x\\cos x$，即 $\\cos x(1-2\\sin x)=0$。故 $\\cos x=0$ 给 $x=-\\dfrac{\\pi}{2},\\dfrac{\\pi}{2}$；$\\sin x=\\dfrac12$ 给 $x=\\dfrac{\\pi}{6},\\dfrac{5\\pi}{6}$。四解为 $x=-\\dfrac{\\pi}{2},\\ \\dfrac{\\pi}{6},\\ \\dfrac{\\pi}{2},\\ \\dfrac{5\\pi}{6}$。",
     "textEn": "The equation becomes $\\cos x=2\\sin x\\cos x$, i.e. $\\cos x(1-2\\sin x)=0$. From $\\cos x=0$ we get $x=\\pm\\dfrac{\\pi}{2}$; from $\\sin x=\\dfrac12$ we get $x=\\dfrac{\\pi}{6},\\dfrac{5\\pi}{6}$. The four solutions are $x=-\\dfrac{\\pi}{2},\\dfrac{\\pi}{6},\\dfrac{\\pi}{2},\\dfrac{5\\pi}{6}$."},
    {"label": "(b) 定坐标", "labelEn": "(b) Coordinates",
     "text": "$G$ 在赤道与本初子午线上，$A$ 与 $G$ 的经度差为 $20^{\\circ}$ 且 $A$ 在赤道以南 $30^{\\circ}$，故 $A(30^{\\circ}\\text{S},20^{\\circ}\\text{E})$。$AC$ 为直径，故 $C$ 是 $A$ 的对径点：$C(30^{\\circ}\\text{N},160^{\\circ}\\text{W})$。$BC$ 为纬线圈直径，故 $B$ 与 $C$ 同纬度、经度相差 $180^{\\circ}$：$B(30^{\\circ}\\text{N},20^{\\circ}\\text{E})$（与 $A$ 同经线）。$D(100^{\\circ}\\text{W})$ 在 $30^{\\circ}\\text{N}$ 纬线上。",
     "textEn": "$A$ is $20^{\\circ}$ east of the prime meridian and $30^{\\circ}$ south of the equator, so $A(30^{\\circ}\\text{S},20^{\\circ}\\text{E})$. As $AC$ is a diameter, $C$ is the antipode, $C(30^{\\circ}\\text{N},160^{\\circ}\\text{W})$. $BC$ is a diameter of the parallel, so $B$ has the latitude of $C$ and is $180^{\\circ}$ away in longitude: $B(30^{\\circ}\\text{N},20^{\\circ}\\text{E})$, on the meridian of $A$. $D$ is on the parallel $30^{\\circ}\\text{N}$ at $100^{\\circ}\\text{W}$."},
    {"label": "(b) 算航程", "labelEn": "(b) Distance",
     "text": "$AB$ 沿经线由 $30^{\\circ}\\text{S}$ 至 $30^{\\circ}\\text{N}$：$60^{\\circ}\\times60=3600$ 海里。$BC$ 经北极：由 $30^{\\circ}\\text{N}$ 至北极 $60^{\\circ}$，再由北极至 $C(30^{\\circ}\\text{N})$ $60^{\\circ}$，共 $120^{\\circ}\\times60=7200$ 海里。$CD$ 沿纬度 $30^{\\circ}\\text{N}$，经度差 $160^{\\circ}\\text{W}-100^{\\circ}\\text{W}=60^{\\circ}$：$60\\times60\\cos30^{\\circ}=3117.7$ 海里。总航程 $\\approx13917.7$ 海里。",
     "textEn": "$AB$ runs along a meridian from $30^{\\circ}\\text{S}$ to $30^{\\circ}\\text{N}$: $60^{\\circ}\\times60=3600$ n mi. $BC$ goes over the pole: $60^{\\circ}$ from $30^{\\circ}\\text{N}$ to the pole plus $60^{\\circ}$ down to $C$, i.e. $7200$ n mi. $CD$ runs along $30^{\\circ}\\text{N}$ through $60^{\\circ}$ of longitude: $60\\times60\\cos30^{\\circ}=3117.7$ n mi. Total $\\approx13917.7$ n mi."},
    {"label": "(b) 结论", "labelEn": "(b) Conclusion",
     "text": "所需时间 $=\\dfrac{13917.7}{600}\\approx23.2$ 小时。由 11 月 11 日 23:00 出发，抵达时刻约为 11 月 12 日 22:12，早于 11 月 13 日午夜 12 时。故原结论正确。",
     "textEn": "The flight takes $\\dfrac{13917.7}{600}\\approx23.2$ hours, so the aircraft arrives about 22:12 on 12 November, before midnight on 13 November. The conclusion is correct."}],
   figure={"src": "fig-sphere.svg", "alt": "地球示意图：NGS 为本初子午线，AC 为直径，BC 为纬线圈直径", "caption": "图一（乙 8）", "captionEn": "Figure 1 (Q8)"})

q2(9, 7, "p2yi4", "10%", "coordinates", "共线与圆", "Collinearity and a circle",
   [{"label": "(a)(i)", "marks": "3%",
     "zh": "设直角坐标系上三点 $P(a,b+c)$、$Q(b,c+a)$、$R(c,a+b)$，证明 $P$、$Q$、$R$ 三点共线，并求直线 $PQR$ 的倾斜角。",
     "en": "The points $P(a,b+c)$, $Q(b,c+a)$ and $R(c,a+b)$ are given. Prove that $P$, $Q$ and $R$ are collinear and find the inclination of the line $PQR$."},
    {"label": "(a)(ii)", "marks": "2%",
     "zh": "若 $Q$ 外分 $PR$ 成 $3:2$，且 $2a-3c=1$，求 $b$ 的值。",
     "en": "If $Q$ divides $PR$ externally in the ratio $3:2$ and $2a-3c=1$, find $b$."},
    {"label": "(b)", "marks": "5%",
     "zh": "化圆方程式 $x^{2}+y^{2}-4kx-2ky=3k^{2}$ 为标准式，并求其圆心 $C$。据此，若此圆与 $y$ 轴相交于 $A$、$B$ 两点，求证 $AC\\perp BC$。",
     "en": "Express the circle $x^{2}+y^{2}-4kx-2ky=3k^{2}$ in standard form and state its centre $C$. Hence, if the circle meets the $y$-axis at $A$ and $B$, prove that $AC\\perp BC$."}],
   "(a) 各对的斜率都是 $-1$；(a)(ii) 外分 $Q=3R-2P$；(b) 配方后令 $x=0$ 求 $A$、$B$。",
   "(a) Every pair has gradient $-1$; (a)(ii) external division gives $Q=3R-2P$; (b) complete the square and put $x=0$.",
   [{"label": "(a)(i)", "labelEn": "(a)(i)",
     "text": "$P$、$Q$、$R$ 的坐标都满足 $x+y=a+b+c$，故三点都在直线 $x+y=a+b+c$ 上，即共线。该直线斜率为 $-1$，倾斜角 $=135^{\\circ}$。",
     "textEn": "All three points satisfy $x+y=a+b+c$, so they lie on the line $x+y=a+b+c$ and are collinear. The gradient is $-1$, so the inclination is $135^{\\circ}$."},
    {"label": "(a)(ii)", "labelEn": "(a)(ii)",
     "text": "外分 $PR$ 成 $3:2$ 且 $Q$ 在 $P$ 之外一侧时 $Q=\\dfrac{3R-2P}{3-2}=3R-2P$。由横坐标 $b=3c-2a=-(2a-3c)=-1$。（与纵坐标 $c+a=3(a+b)-2(b+c)=3a+b-2c$ 一致。）故 $b=-1$。",
     "textEn": "With external division in the ratio $3:2$, $Q=3R-2P$, so $b=3c-2a=-(2a-3c)=-1$. The ordinate gives the same condition. Hence $b=-1$."},
    {"label": "(b) 配方", "labelEn": "(b) Standard form",
     "text": "$x^{2}-4kx+y^{2}-2ky=3k^{2}\\Rightarrow(x-2k)^{2}+(y-k)^{2}=3k^{2}+4k^{2}+k^{2}=8k^{2}$。圆心 $C(2k,k)$，半径 $2\\sqrt2|k|$。",
     "textEn": "$x^{2}-4kx+y^{2}-2ky=3k^{2}$ gives $(x-2k)^{2}+(y-k)^{2}=8k^{2}$, so $C(2k,k)$ with radius $2\\sqrt2|k|$."},
    {"label": "(b) 证明", "labelEn": "(b) Proof",
     "text": "令 $x=0$：$y^{2}-2ky-3k^{2}=0\\Rightarrow(y-3k)(y+k)=0$，故 $A(0,3k)$、$B(0,-k)$。$\\overrightarrow{CA}=(-2k,2k)$，$\\overrightarrow{CB}=(-2k,-2k)$，点积 $=4k^{2}-4k^{2}=0$，故 $AC\\perp BC$。",
     "textEn": "Putting $x=0$: $y^{2}-2ky-3k^{2}=0$, giving $A(0,3k)$ and $B(0,-k)$. Then $\\overrightarrow{CA}=(-2k,2k)$ and $\\overrightarrow{CB}=(-2k,-2k)$ have dot product $4k^{2}-4k^{2}=0$, so $AC\\perp BC$."}])

q2(10, 8, "p2yi4", "10%", "probability", "排列组合与常态分布", "Counting and the normal distribution",
   [{"label": "(a)", "marks": "2%",
     "zh": "训练前，教练让所有队员围成一圈，其中男女队长两名必须站在一起，以便讨论训练模式。问有多少种站法？",
     "en": "Before training the coach asks all the players to stand in a circle, with the two captains (one male, one female) standing together. How many arrangements are there?"},
    {"label": "(b)", "marks": "2%",
     "zh": "接着，教练将所有队员随意平分成两组，问有多少种分法？",
     "en": "The coach then divides all the players at random into two equal groups. In how many ways can this be done?"},
    {"label": "(c)", "marks": "2%",
     "zh": "再来，教练让队员们男女配对进行单打训练，问有多少种配法？",
     "en": "Next the coach pairs each male player with a female player for singles practice. In how many ways can the pairs be formed?"},
    {"label": "(d)(i)", "marks": "2%",
     "zh": "最后，教练让队长统计每位男女队员的体重。经统计发现：队员们的平均体重 70 公斤，标准差 8 公斤。教练认为：超过 80 公斤的队员必须参加体能训练。若考虑体重呈常态分配，求超过 80 公斤的队员所占百分率。",
     "en": "Finally the weights of the players are recorded: the mean is 70 kg and the standard deviation is 8 kg. Players above 80 kg must undergo fitness training. Assuming the weights are normally distributed, find the percentage of players above 80 kg."},
    {"label": "(d)(ii)", "marks": "2%",
     "zh": "求恰有两人必须参加体能训练的概率。",
     "en": "Find the probability that exactly two players must undergo fitness training."}],
   "(a) 把两队长捆成一体作环排；(b) 分成两组要点除 $2!$；(c) 四男四女配对有 $4!$ 种；(d) 用 $Z=\\dfrac{X-70}{8}$ 与二项分布。",
   "(a) Tie the two captains into one block and arrange in a circle; (b) divide by $2!$ for the two groups; (c) four pairs give $4!$ ways; (d) use $Z=\\dfrac{X-70}{8}$ and the binomial distribution.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "共 8 人。把两队长视为一体，与其余 6 人共 7 个单位作环排：$(7-1)!=720$ 种；两队长内部可交换：$2!=2$ 种。共 $720\\times2=1440$ 种。",
     "textEn": "With the two captains as one block there are 7 units in a circle: $(7-1)!=720$ ways, and the captains can be swapped in $2!=2$ ways, giving $1440$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "从 8 人中选 4 人成一组，另一组随之确定，但两组无先后之分：$\\dfrac{C(8,4)}{2!}=\\dfrac{70}{2}=35$ 种。",
     "textEn": "$\\dfrac{C(8,4)}{2!}=\\dfrac{70}{2}=35$ ways, since the two groups are unordered."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "4 位男生依序各选一位女生配对：$4!=24$ 种。",
     "textEn": "The four male players are matched in turn: $4!=24$ ways."},
    {"label": "(d)(i)", "labelEn": "(d)(i)",
     "text": "$Z=\\dfrac{80-70}{8}=1.25$，查表 $Q(1.25)=0.1056$，即 $10.56\\%$ 的队员超过 80 公斤。",
     "textEn": "$Z=\\dfrac{80-70}{8}=1.25$ and $Q(1.25)=0.1056$, so $10.56\\%$ of the players exceed 80 kg."},
    {"label": "(d)(ii)", "labelEn": "(d)(ii)",
     "text": "设 $X$ 为需训练的人数，$X\\sim B(8,0.1056)$。$P(X=2)=C(8,2)(0.1056)^{2}(0.8944)^{6}=28(0.011151)(0.5119)\\approx0.160$。",
     "textEn": "With $X\\sim B(8,0.1056)$, $P(X=2)=28(0.011151)(0.5119)\\approx0.160$."}],
   zh="滨中羽毛球队有男女队员各四名。某日，教练对他们进行分组训练。",
   en="A badminton squad has four male and four female players. One day the coach organises group practice for them.")

q2(11, 8, "p2yi4", "10%", "calculus", "相关变化率与微分近似", "Related rates and small changes",
   [{"label": "(a)", "marks": "3%",
     "zh": "在某个时刻，一圆的面积变率数值是其周长变率数值的 2 倍。求当时的半径长度。",
     "en": "At a certain instant the rate of change of the area of a circle is twice the rate of change of its circumference. Find the radius at that instant."},
    {"label": "(b)", "marks": "3%",
     "zh": "一半球体的直径从 $3\\ \\text{m}$ 减少至 $2.98\\ \\text{m}$，利用微分法，求其体积的近似增量（答案以 $\\pi$ 表示）。",
     "en": "The diameter of a hemisphere decreases from $3\\ \\text{m}$ to $2.98\\ \\text{m}$. Using differentiation, find the approximate change in its volume, in terms of $\\pi$."},
    {"label": "(c)", "marks": "4%",
     "zh": "若 $ye^{2x}=\\cos2x$，证明 $\\dfrac{d^{2}y}{dx^{2}}+4\\dfrac{dy}{dx}+8y=0$。",
     "en": "If $ye^{2x}=\\cos2x$, prove that $\\dfrac{d^{2}y}{dx^{2}}+4\\dfrac{dy}{dx}+8y=0$."}],
   "(a) $A=\\pi r^{2}$、$C=2\\pi r$，都用链式法则；(b) $R=1.5$，$dR=-0.01$；(c) 先写成 $y=e^{-2x}\\cos2x$ 再求导两次。",
   "(a) Use the chain rule on $A=\\pi r^{2}$ and $C=2\\pi r$; (b) $R=1.5$ with $dR=-0.01$; (c) write $y=e^{-2x}\\cos2x$ and differentiate twice.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$\\dfrac{dA}{dt}=2\\pi r\\dfrac{dr}{dt}$，$\\dfrac{dC}{dt}=2\\pi\\dfrac{dr}{dt}$。由 $\\dfrac{dA}{dt}=2\\dfrac{dC}{dt}$ 得 $2\\pi r\\dfrac{dr}{dt}=4\\pi\\dfrac{dr}{dt}$，故 $r=2$。",
     "textEn": "$\\dfrac{dA}{dt}=2\\pi r\\dfrac{dr}{dt}$ and $\\dfrac{dC}{dt}=2\\pi\\dfrac{dr}{dt}$. Setting $\\dfrac{dA}{dt}=2\\dfrac{dC}{dt}$ gives $2\\pi r=4\\pi$, so $r=2$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "$V=\\dfrac23\\pi R^{3}$，$dV=2\\pi R^{2}\\,dR$。$R=1.5$、$dR=-0.01$：$dV=2\\pi(2.25)(-0.01)=-0.045\\pi$。即体积减少 $0.045\\pi\\ \\text{m}^{3}$（增量约为 $-0.141\\ \\text{m}^{3}$）。",
     "textEn": "$V=\\dfrac23\\pi R^{3}$, so $dV=2\\pi R^{2}dR=2\\pi(2.25)(-0.01)=-0.045\\pi$. The volume decreases by $0.045\\pi\\ \\text{m}^{3}$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "$y=e^{-2x}\\cos2x$。$y'=-2e^{-2x}\\cos2x-2e^{-2x}\\sin2x$。$y''=4e^{-2x}\\cos2x+4e^{-2x}\\sin2x+4e^{-2x}\\sin2x-4e^{-2x}\\cos2x=8e^{-2x}\\sin2x$。于是 $y''+4y'+8y=8e^{-2x}\\sin2x-8e^{-2x}\\cos2x-8e^{-2x}\\sin2x+8e^{-2x}\\cos2x=0$。",
     "textEn": "$y=e^{-2x}\\cos2x$, so $y'=-2e^{-2x}(\\cos2x+\\sin2x)$ and $y''=8e^{-2x}\\sin2x$. Then $y''+4y'+8y=8e^{-2x}\\sin2x-8e^{-2x}\\cos2x-8e^{-2x}\\sin2x+8e^{-2x}\\cos2x=0$."}])

q2(12, 9, "p2yi4", "10%", "integration", "定积分与旋转体体积", "Definite integrals and a volume of revolution",
   [{"label": "(a)(i)", "marks": "3%",
     "zh": "求 $\\displaystyle\\int_{4}^{5}\\dfrac{2}{(x-1)(x-3)}\\,dx$。",
     "en": "Evaluate $\\displaystyle\\int_{4}^{5}\\dfrac{2}{(x-1)(x-3)}\\,dx$."},
    {"label": "(a)(ii)", "marks": "3%",
     "zh": "求 $\\displaystyle\\int_{0}^{\\frac{\\pi}{3}}\\sec x\\tan^{3}x\\,dx$。",
     "en": "Evaluate $\\displaystyle\\int_{0}^{\\frac{\\pi}{3}}\\sec x\\tan^{3}x\\,dx$."},
    {"label": "(b)", "marks": "4%",
     "zh": "如图二所示，求 $OA$ 的直线方程式。据此，求高为 $h$、半径为 $r$ 的圆锥体积。",
     "en": "As shown in Figure 2, find the equation of the line $OA$. Hence find the volume of a cone of height $h$ and base radius $r$."}],
   "(a)(i) 部分分式 $\\dfrac{1}{x-3}-\\dfrac{1}{x-1}$；(a)(ii) 令 $u=\\sec x$；(b) 圆锥由 $y=\\dfrac rhx$ 绕 $x$ 轴旋转而成。",
   "(a)(i) Partial fractions $\\dfrac{1}{x-3}-\\dfrac{1}{x-1}$; (a)(ii) put $u=\\sec x$; (b) the cone is generated by rotating $y=\\dfrac rhx$ about the $x$-axis.",
   [{"label": "(a)(i)", "labelEn": "(a)(i)",
     "text": "$\\dfrac{2}{(x-1)(x-3)}=\\dfrac{1}{x-3}-\\dfrac{1}{x-1}$。$\\displaystyle\\int_{4}^{5}=\\left[\\ln\\left|\\dfrac{x-3}{x-1}\\right|\\right]_{4}^{5}=\\ln\\dfrac12-\\ln\\dfrac13=\\ln\\dfrac32\\approx0.405$。",
     "textEn": "$\\dfrac{2}{(x-1)(x-3)}=\\dfrac{1}{x-3}-\\dfrac{1}{x-1}$, so the integral is $\\left[\\ln\\left|\\dfrac{x-3}{x-1}\\right|\\right]_{4}^{5}=\\ln\\dfrac32\\approx0.405$."},
    {"label": "(a)(ii)", "labelEn": "(a)(ii)",
     "text": "令 $u=\\sec x$，$du=\\sec x\\tan x\\,dx$，$\\tan^{2}x=u^{2}-1$。当 $x=0$，$u=1$；$x=\\dfrac{\\pi}{3}$，$u=2$。故积分 $=\\displaystyle\\int_{1}^{2}(u^{2}-1)du=\\left[\\dfrac{u^{3}}{3}-u\\right]_{1}^{2}=\\dfrac23+\\dfrac23=\\dfrac43$。",
     "textEn": "With $u=\\sec x$, $\\tan^{2}x=u^{2}-1$ and the limits $1\\to2$: the integral is $\\displaystyle\\int_{1}^{2}(u^{2}-1)du=\\dfrac43$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "由图，$A$ 的坐标为 $(h,r)$，故 $OA$：$y=\\dfrac rhx$。圆锥体积 $V=\\pi\\displaystyle\\int_{0}^{h}\\left(\\dfrac rhx\\right)^{2}dx=\\pi\\dfrac{r^{2}}{h^{2}}\\left[\\dfrac{x^{3}}{3}\\right]_{0}^{h}=\\dfrac13\\pi r^{2}h$。",
     "textEn": "Since $A$ is $(h,r)$, the line is $y=\\dfrac rhx$. Then $V=\\pi\\displaystyle\\int_{0}^{h}\\dfrac{r^{2}}{h^{2}}x^{2}dx=\\dfrac13\\pi r^{2}h$."}],
   figure={"src": "fig-cone.svg", "alt": "圆锥顶点在原点 O，高 h、半径 r", "caption": "图二（乙 12）", "captionEn": "Figure 2 (Q12)"})

data = {
    "paper": SLUG,
    "section": "巴生滨华中学 2024 高级数学 I 毕业考",
    "note": "源 PDF 共 18 页：第 1 页封面、第 2–4 页数学公式表、第 5–8 页试卷一（20 题选择题，占 40%）、第 9 页试卷二封面、第 10–12 页公式表、第 13–17 页试卷二（甲组 5 题必答占 20%，乙组 7 题选答 4 题占 40%）、第 18 页标准常态分配表。",
    "questions": QS,
}

out = os.path.join(ROOT, "data", "questions-%s.json" % SLUG)
with io.open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(QS), "questions")