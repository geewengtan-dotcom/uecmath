# -*- coding: utf-8 -*-
import json

PAPER = "2026-chungkwo-I"
qs = []

def mcq(no, page, topic, topicZh, topicEn, en, zh, options, answer, hint, hintEn, sol, status="checked", issue=None, issueEn=None, figure=None):
    q = {
        "no": no, "page": page, "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "en": en, "zh": zh, "options": options, "answer": answer, "status": status,
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": a, "labelEn": b, "text": c, "textEn": d} for a, b, c, d in sol],
    }
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    if figure:
        q["figure"] = figure
    qs.append(q)

def p2(no, label, page, marks, topic, topicZh, topicEn, en, zh, hint, hintEn, sol, parts=None, figure=None):
    q = {
        "no": no, "label": label, "page": page, "section": "p2", "marks": marks,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "en": en, "zh": zh, "status": "checked",
    }
    if parts:
        q["parts"] = [{"label": l, "marks": m, "en": e, "zh": z} for l, m, e, z in parts]
    if figure:
        q["figure"] = figure
    q["hint"] = hint
    q["hintEn"] = hintEn
    q["solution"] = [{"label": a, "labelEn": b, "text": c, "textEn": d} for a, b, c, d in sol]
    qs.append(q)

# ---------------- 试卷一 选择题 ----------------

mcq(1, 1, "quadratic-roots", "二次方程的根", "Roots of a quadratic",
    "If the roots of $ax^{2}-bx-c=0$ are $2$ and $3$, find the roots of $ax^{2}+bx+c=0$.",
    "若方程式 $ax^{2}-bx-c=0$ 的两个根为 $2$ 及 $3$，求 $ax^{2}+bx+c=0$ 的两个根。",
    ["$1,\\ 6$", "$-6,\\ 1$", "$-1,\\ 6$", "$-1,\\ -6$"], 1,
    "先把 $ax^{2}-bx-c=0$ 的和、积分别写出来，再回头看第二个方程式：它的 $x$ 项符号反了、常数项符号也反了，恰好等于把每个根乘 $-1$ 再……动手算比猜快。",
    "Write down the sum and product for the first equation, then note what happens to both when the signs of the $x$ term and the constant are reversed.",
    [("和与积", "Sum and product", "$\\dfrac{b}{a}=5$，$-\\dfrac{c}{a}=6$，故 $\\dfrac{c}{a}=-6$。", "$\\frac{b}{a}=5$, $-\\frac{c}{a}=6$."),
     ("新方程", "New equation", "$ax^{2}+bx+c=0$ 的和 $=-\\dfrac{b}{a}=-5$，积 $=\\dfrac{c}{a}=-6$。", "Sum $=-5$, product $=-6$."),
     ("答案", "Answer", "两根为 $-6$ 及 $1$，即 $\\boxed{\\text{B}}$。", "$-6$ and $1$: $\\boxed{\\text{B}}$.")])

mcq(2, 1, "surds", "根式", "Surds",
    "If $\\sqrt{a+2\\sqrt{24}}=2+\\sqrt{6}$, find the value of $a$.",
    "若 $\\sqrt{a+2\\sqrt{24}}=2+\\sqrt{6}$，求 $a$ 的值。",
    ["$8$", "$10$", "$12$", "$14$"], 1,
    "把右边平方。根号里的 $2\\sqrt{24}$ 形状提示你：平方后应出现一个 $\\sqrt{24}$ 的倍数，两边的「有理部分」和「根号部分」分别对照即可。",
    "Square the right-hand side and compare the rational part and the surd part separately.",
    [("平方", "Square", "$(2+\\sqrt6)^{2}=4+4\\sqrt6+6=10+4\\sqrt6$。", "$=10+4\\sqrt6$."),
     ("对照", "Compare", "$4\\sqrt6=2\\sqrt{24}$，故 $a=10$。", "$4\\sqrt6=2\\sqrt{24}$, so $a=10$."),
     ("答案", "Answer", "$\\boxed{10}$（B）。", "$\\boxed{10}$ (B).")])

mcq(3, 1, "composite-functions", "复合函数", "Composite functions",
    "The functions $f$ and $g$ are defined by $f:x\\mapsto 2-\\sqrt{2}\\sin x$, $0\\le x\\le 2\\pi$, and $g:x\\mapsto \\dfrac{x}{2}$, $0\\le x\\le 2\\pi$. Solve the equation $fg(x)=1$.",
    "若函数 $f$ 及 $g$ 的定义如下：$f:x\\mapsto 2-\\sqrt{2}\\sin x$，$0\\le x\\le 2\\pi$；$g:x\\mapsto \\dfrac{x}{2}$，$0\\le x\\le 2\\pi$。解方程式 $fg(x)=1$。",
    ["$\\dfrac{\\pi}{6}$", "$\\dfrac{\\pi}{4}$", "$\\dfrac{\\pi}{3}$", "$\\dfrac{\\pi}{2}$"], 3,
    "$fg(x)$ 是 $f(g(x))=f\\left(\\dfrac{x}{2}\\right)$，不是相乘。把 $\\dfrac{x}{2}$ 塞进 $\\sin$ 里面，解出 $\\dfrac{x}{2}$ 的两个可能值，再乘 2 回 $x$，最后检查是否都在 $0\\le x\\le 2\\pi$ 内。",
    "$fg(x)$ means $f(g(x))=f\\left(\\frac{x}{2}\\right)$. Solve for $\\frac{x}{2}$ first, then double it and check the range.",
    [("代入", "Substitute", "$2-\\sqrt2\\sin\\dfrac{x}{2}=1\\Rightarrow \\sin\\dfrac{x}{2}=\\dfrac{1}{\\sqrt2}$。", "$\\sin\\frac{x}{2}=\\frac{1}{\\sqrt2}$."),
     ("解", "Solve", "$\\dfrac{x}{2}=45^{\\circ}$ 或 $135^{\\circ}$，即 $x=90^{\\circ}$ 或 $270^{\\circ}$。", "$\\frac{x}{2}=45^\\circ$ or $135^\\circ$, so $x=90^\\circ$ or $270^\\circ$."),
     ("答案", "Answer", "选项中只有 $\\dfrac{\\pi}{2}$，即 $\\boxed{\\text{D}}$。", "Only $\\frac{\\pi}{2}$ is offered: $\\boxed{\\text{D}}$.")],
    issue="方程在 $0\\le x\\le 2\\pi$ 内其实有两个解：$x=\\dfrac{\\pi}{2}$ 及 $x=\\dfrac{3\\pi}{2}$，而选项只列出前者。按选项作答取 $\\dfrac{\\pi}{2}$，原卷疑漏了一个选项。",
    issueEn="There are two solutions in $0\\le x\\le 2\\pi$: $x=\\frac{\\pi}{2}$ and $x=\\frac{3\\pi}{2}$, but only the first is offered. Answering by the options gives $\\frac{\\pi}{2}$; the paper seems to be missing an option.")

mcq(4, 1, "binomial-expansion", "二项式展开", "Binomial expansion",
    "Find the constant term in the expansion of $\\left(4x+\\dfrac{10}{x^{2}}\\right)^{3}$.",
    "求 $\\left(4x+\\dfrac{10}{x^{2}}\\right)^{3}$ 的展开式中的常数项。",
    ["$64$", "$480$", "$1000$", "$1200$"], 1,
    "通项是 $C_{r}^{3}(4x)^{3-r}\\left(\\dfrac{10}{x^{2}}\\right)^{r}$。写出 $x$ 的指数 $3-r-2r$，令它等于 0 定出 $r$，再把系数乘起来。",
    "Write the general term, set the exponent of $x$, namely $3-r-2r$, to zero, then multiply the coefficients.",
    [("通项", "General term", "$x$ 的指数 $=3-3r=0\\Rightarrow r=1$。", "$3-3r=0$, so $r=1$."),
     ("系数", "Coefficient", "$C_{1}^{3}\\cdot 4^{2}\\cdot 10=3\\cdot16\\cdot10=480$。", "$=480$."),
     ("答案", "Answer", "$\\boxed{480}$（B）。", "$\\boxed{480}$ (B).")])

mcq(5, 2, "rational-inequalities", "分式不等式", "Rational inequalities",
    "If the solution of $\\dfrac{(x-a)(x-b)}{x+1}\\ge 0$ is $(-1,2]\\cup[3,\\infty)$, where $a<b$, find the value of $a-b$.",
    "若不等式 $\\dfrac{(x-a)(x-b)}{x+1}\\ge 0$ 的解为 $(-1,2]\\cup[3,\\infty)$，其中 $a<b$，求 $a-b$ 的值。",
    ["$-1$", "$1$", "$2$", "$4$"], 0,
    "解集的三个「边界」$-1$、$2$、$3$ 就是分母零点与 $a$、$b$。分母那端永远取开，所以 $x=-1$ 对应分母；剩下的两个数按大小配对给 $a$、$b$。",
    "The three endpoints $-1,2,3$ are the zero of the denominator and $a,b$; the open end belongs to the denominator, and $a<b$ fixes the rest.",
    [("配对", "Match", "分母零点 $x=-1$，故 $a=2$、$b=3$。", "$a=2$, $b=3$."),
     ("答案", "Answer", "$a-b=\\boxed{-1}$（A）。", "$a-b=-1$ (A).")])

mcq(6, 2, "locus", "轨迹", "Locus",
    "A moving point $P$ is twice as far from the point $(2,-3)$ as it is from the $x$-axis. Find the equation of the locus of $P$.",
    "已知一动点 $P$ 到 $x$ 轴的距离等于它到点 $(2,-3)$ 的距离的两倍，求 $P$ 的轨迹方程式。",
    ["$3x^{2}+4y^{2}-16x+24y+52=0$", "$2x^{2}+y^{2}-8x+12y+26=0$", "$4x^{2}+3y^{2}-16x+24y+52=0$", "$x^{2}+2y^{2}-8x+12y+26=0$"], 2,
    "到 $x$ 轴的距离是 $|y|$，不是 $y$；两边平方后 $y^{2}$ 与 $4y^{2}$ 相减，$x^{2}$ 的系数会比 $y^{2}$ 大——哪个选项符合这一点，可以先筛掉一半。",
    "The distance to the $x$-axis is $|y|$. After squaring, the coefficient of $x^{2}$ must exceed that of $y^{2}$.",
    [("列式", "Set up", "$|y|=2\\sqrt{(x-2)^{2}+(y+3)^{2}}$。", "$|y|=2\\sqrt{(x-2)^{2}+(y+3)^{2}}$."),
     ("平方", "Square", "$y^{2}=4(x^{2}-4x+4)+4(y^{2}+6y+9)$。", "$y^{2}=4x^{2}-16x+16+4y^{2}+24y+36$."),
     ("答案", "Answer", "移项得 $\\boxed{4x^{2}+3y^{2}-16x+24y+52=0}$（C）。", "$\\boxed{4x^{2}+3y^{2}-16x+24y+52=0}$ (C).")])

mcq(7, 2, "trig-signs", "三角函数的符号", "Signs of trigonometric ratios",
    "Given that $\\cos\\theta\\cot\\theta>0$, in which quadrants can $\\theta$ lie?",
    "已知 $\\cos\\theta\\cot\\theta>0$，那么角 $\\theta$ 在哪一个象限？",
    ["Q1 & Q2", "Q2 & Q3", "Q3 & Q4", "Q1 & Q4"], 0,
    "把 $\\cot\\theta$ 写成 $\\dfrac{\\cos\\theta}{\\sin\\theta}$，乘积变成 $\\dfrac{\\cos^{2}\\theta}{\\sin\\theta}$：分子恒正，所以符号只由 $\\sin\\theta$ 决定。",
    "Write $\\cot\\theta=\\frac{\\cos\\theta}{\\sin\\theta}$; the product becomes $\\frac{\\cos^{2}\\theta}{\\sin\\theta}$, so only $\\sin\\theta$ decides the sign.",
    [("化简", "Simplify", "$\\cos\\theta\\cot\\theta=\\dfrac{\\cos^{2}\\theta}{\\sin\\theta}>0$。", "$=\\frac{\\cos^{2}\\theta}{\\sin\\theta}>0$."),
     ("答案", "Answer", "$\\sin\\theta>0$，即第一、二象限，$\\boxed{\\text{A}}$。", "$\\sin\\theta>0$: quadrants I and II, $\\boxed{\\text{A}}$.")])

mcq(8, 2, "transition-probability", "状态转移概率", "Transition probabilities",
    "In a city the weather is either sunny or rainy. If a day is sunny, the next day is sunny with probability $0.7$; if a day is rainy, the next day is rainy with probability $0.8$. If 1 September is sunny with probability $0.4$, find the probability that 3 September is sunny.",
    "某城市每天的天气要么是晴天，要么是雨天。若某天是晴天，则下一天也是晴天的概率为 $0.7$；若某天是雨天，则下一天也是雨天的概率为 $0.8$。若 9 月 1 日是晴天的概率为 $0.4$，求 9 月 3 日是晴天的概率。",
    ["$0.12$", "$0.28$", "$0.40$", "$0.55$"], 2,
    "只问第 3 天，不必画整棵树：先算 9 月 2 日晴、雨各多少，再用「晴→晴」$0.7$ 与「雨→晴」$0.2$ 各乘一次相加。注意「雨→雨是 0.8」意味着「雨→晴是 0.2」。",
    "First get the sunny/rainy split on 2 September, then weight $0.7$ and $0.2$ respectively.",
    [("9 月 2 日", "2 September", "$P(\\text{晴})=0.4(0.7)+0.6(0.2)=0.40$，$P(\\text{雨})=0.60$。", "$P(\\text{sun})=0.28+0.12=0.40$."),
     ("9 月 3 日", "3 September", "$P=0.40(0.7)+0.60(0.2)=0.28+0.12=0.40$。", "$=0.28+0.12=0.40$."),
     ("答案", "Answer", "$\\boxed{0.40}$（C）。", "$\\boxed{0.40}$ (C).")])

mcq(9, 2, "circumradius", "外接圆半径", "Circumradius",
    "The sides of a triangle are $4$ cm, $5$ cm and $6$ cm. Find the radius of its circumscribed circle, in cm.",
    "三角形的三边为 $4$ cm、$5$ cm 及 $6$ cm，求其外接圆的半径（cm）。",
    ["$3.02$", "$5$", "$6.05$", "$7.5$"], 0,
    "两条路：$R=\\dfrac{abc}{4\\Delta}$，或先用余弦定理求一个角再用 $\\dfrac{a}{\\sin A}=2R$。无论哪条，都要先有面积——海伦公式的半周长 $s=7.5$。",
    "Use $R=\\frac{abc}{4\\Delta}$; the area comes from Heron's formula with $s=7.5$.",
    [("面积", "Area", "$s=7.5$，$\\Delta=\\sqrt{7.5\\cdot3.5\\cdot2.5\\cdot1.5}=\\sqrt{98.4375}\\approx9.92$。", "$\\Delta\\approx9.92$."),
     ("半径", "Radius", "$R=\\dfrac{4\\cdot5\\cdot6}{4(9.92)}\\approx3.02$。", "$R=\\frac{120}{39.68}\\approx3.02$."),
     ("答案", "Answer", "$\\boxed{3.02}$（A）。", "$\\boxed{3.02}$ (A).")])

mcq(10, 3, "cuboid-angles", "长方体中的角", "Angles in a cuboid",
    "Figure 1 shows a cuboid with $AB=10$ cm, $\\angle CBG=45^{\\circ}$ and $\\angle CAG=30^{\\circ}$. Find the volume of the cuboid, in cm$^{3}$.",
    "图 1 所示一长方体，$AB=10$ cm，$\\angle CBG=45^{\\circ}$ 及 $\\angle CAG=30^{\\circ}$。求此长方体的体积（cm$^{3}$）。",
    ["$50$", "$100$", "$250$", "$500$"], 3,
    "两个角各藏一个直角三角形：$\\angle CBG$ 在 $\\triangle BCG$（$C$ 处直角），$\\angle CAG$ 在 $\\triangle ACG$（$C$ 处直角）。先由 $45^{\\circ}$ 得到 $CG=BC$，再把 $AC$ 用 $10$ 与 $BC$ 表示，代进 $30^{\\circ}$ 解出 $BC$。",
    "One angle lives in right triangle $BCG$, the other in right triangle $ACG$. The $45^{\\circ}$ gives $CG=BC$; then use $AC$ in the $30^{\\circ}$ triangle.",
    [("高与宽", "Height and width", "$\\tan45^{\\circ}=\\dfrac{CG}{BC}\\Rightarrow CG=BC=h$。", "$CG=BC=h$."),
     ("对角线", "Diagonal", "$\\tan30^{\\circ}=\\dfrac{CG}{AC}\\Rightarrow AC=h\\sqrt3$，而 $AC^{2}=10^{2}+h^{2}$。", "$AC=h\\sqrt3$ and $AC^{2}=100+h^{2}$."),
     ("解", "Solve", "$100+h^{2}=3h^{2}\\Rightarrow h^{2}=50$，体积 $=10\\cdot h\\cdot h=500$。", "$h^{2}=50$, volume $=500$."),
     ("答案", "Answer", "$\\boxed{500}$（D）。", "$\\boxed{500}$ (D).")],
    figure={"src": "fig-q10-1.webp",
            "alt": "长方体 ABCDEFGH，A 在左下前、B 在右下前，AB 标 10cm，虚线 AG、AC、BG，A 处标 30°、B 处标 45°",
            "caption": "原卷图 1：长方体的底 $ABCD$，$AB=10$ cm，$\\angle CBG=45^{\\circ}$、$\\angle CAG=30^{\\circ}$。"})

mcq(11, 3, "tangent-length", "切距", "Length of a tangent",
    "Find the length of the tangent from the point $(1,2)$ to the circle $2x^{2}+2y^{2}-4x+8y+2=0$.",
    "求点 $(1,2)$ 至圆 $2x^{2}+2y^{2}-4x+8y+2=0$ 的切距。",
    ["$2\\sqrt3$", "$2\\sqrt6$", "$12$", "$24$"], 0,
    "先把整条方程除以 2 才看得到圆心与半径。切距 $=\\sqrt{d^{2}-r^{2}}$，其中 $d$ 是点到圆心——别把「$d^{2}-r^{2}$」当成答案，记得还要开方。",
    "Divide by 2 first to read off the centre and radius; the tangent length is $\\sqrt{d^{2}-r^{2}}$.",
    [("化圆", "Circle", "$x^{2}+y^{2}-2x+4y+1=0$，圆心 $(1,-2)$，$r^{2}=4$，$r=2$。", "Centre $(1,-2)$, $r=2$."),
     ("切距", "Tangent", "$d^{2}=(1-1)^{2}+(2+2)^{2}=16$，切距 $=\\sqrt{16-4}=2\\sqrt3$。", "$\\sqrt{16-4}=2\\sqrt3$."),
     ("答案", "Answer", "$\\boxed{2\\sqrt3}$（A）。", "$\\boxed{2\\sqrt3}$ (A).")])

mcq(12, 3, "external-division", "外分点", "External division",
    "Given three points $A(1,h)$, $B(k,5)$ and $C(13,9)$. If $C$ divides $AB$ externally in the ratio $4:1$, find the value of $k-h$.",
    "已知三点 $A(1,h)$、$B(k,5)$ 及 $C(13,9)$。若 $C$ 点外分 $AB$ 成 $4:1$，求 $k-h$ 的值。",
    ["$-17$", "$-3$", "$3$", "$17$"], 3,
    "外分点公式的分母是「相差」：$C=\\dfrac{4B-1A}{3}$（分点在 $B$ 外侧，所以远端系数取正、近端取负）。两个坐标各列一条方程，分别得 $k$ 与 $h$。",
    "For external division $C=\\frac{4B-1A}{4-1}$; use each coordinate to get $k$ and $h$.",
    [("$k$", "$k$", "$\\dfrac{4k-1}{3}=13\\Rightarrow 4k=40\\Rightarrow k=10$。", "$k=10$."),
     ("$h$", "$h$", "$\\dfrac{20-h}{3}=9\\Rightarrow h=-7$。", "$h=-7$."),
     ("答案", "Answer", "$k-h=\\boxed{17}$（D）。", "$k-h=17$ (D).")])

mcq(13, 3, "distance-point-line", "点到直线距离", "Distance from a point to a line",
    "If the distance from the point $(m,-3)$ to the line $5x-12y+6=0$ is $4$, find one possible value of $m$.",
    "若由点 $(m,-3)$ 至直线 $5x-12y+6=0$ 的距离是 $4$，求 $m$ 的其中一个值。",
    ["$-\\dfrac{42}{5}$", "$-4$", "$2$", "$8$"], 2,
    "公式 $\\dfrac{|5m+42|}{13}=4$ 去掉绝对值会得到两条方程，因此 $m$ 有两个值；题目只要「其中一个」，看哪个落在选项里即可。",
    "Removing the modulus gives two equations, so two values of $m$; only one is listed.",
    [("列式", "Set up", "$\\dfrac{|5m-12(-3)+6|}{\\sqrt{5^{2}+12^{2}}}=\\dfrac{|5m+42|}{13}=4$。", "$\\frac{|5m+42|}{13}=4$."),
     ("解", "Solve", "$5m+42=\\pm52\\Rightarrow m=2$ 或 $-\\dfrac{94}{5}$。", "$m=2$ or $-\\frac{94}{5}$."),
     ("答案", "Answer", "选项中只有 $\\boxed{2}$（C）。", "Only $\\boxed{2}$ (C) is offered.")])

mcq(14, 4, "limits", "极限", "Limits",
    "Given that $\\lim\\limits_{x\\to 0}\\dfrac{6x-5x^{2}}{px+4x^{2}}=2$, find the value of $p$.",
    "已知 $\\lim\\limits_{x\\to 0}\\dfrac{6x-5x^{2}}{px+4x^{2}}=2$，求 $p$ 的值。",
    ["$-\\dfrac{7}{2}$", "$\\dfrac{1}{2}$", "$2$", "$3$"], 3,
    "分子分母同除 $x$，把 $0/0$ 消掉，剩下 $\\dfrac{6-5x}{p+4x}$；代 $x=0$ 得 $\\dfrac{6}{p}$。若先代 $x=0$ 会是 $0/0$，所以 $p\\ne0$ 也已隐含。",
    "Divide numerator and denominator by $x$; the limit becomes $\\frac{6}{p}$.",
    [("约分", "Simplify", "$\\lim\\dfrac{6-5x}{p+4x}=\\dfrac{6}{p}$。", "$=\\frac{6}{p}$."),
     ("答案", "Answer", "$\\dfrac{6}{p}=2\\Rightarrow p=\\boxed{3}$（D）。", "$p=3$ (D).")])

mcq(15, 4, "definite-integral-area", "定积分与面积", "Definite integrals and area",
    "Which of the following correctly calculates the shaded area?",
    "下列哪一个选项中阴影面积的计算法是正确的？",
    ["$A_{x}=\\dfrac{1}{2}c(a+b)-\\displaystyle\\int_{0}^{c}f(x)\\,dx$",
     "$A_{x}=\\dfrac{1}{2}ad-\\displaystyle\\int_{b}^{c}f(x)\\,dx$",
     "$A_{x}=\\dfrac{1}{2}ac-\\displaystyle\\int_{0}^{b}f(x)\\,dx$",
     "$A_{x}=ab-\\displaystyle\\int_{0}^{c}f(x)\\,dx$"], 0,
    "阴影的「上边界」是那条直线，「下边界」是曲线，所以面积 $=$ 直线下的面积 $-$ 曲线下的面积。直线下那部分是梯形：上底 $b$、下底 $a$、宽 $c$。",
    "Area = (area under the straight line) − (area under the curve); the line part is a trapezium with parallel sides $a$ and $b$, width $c$.",
    [("上边界", "Upper boundary", "直线由 $(0,a)$ 到 $(c,b)$，其下面积为梯形 $\\dfrac{1}{2}c(a+b)$。", "Trapezium area $\\frac12 c(a+b)$."),
     ("扣除", "Subtract", "减去曲线下的面积 $\\displaystyle\\int_{0}^{c}f(x)\\,dx$。", "Minus $\\int_0^c f$."),
     ("答案", "Answer", "$\\boxed{\\text{A}}$。B、C、D 的梯形或矩形与图中阴影的边界不符。", "$\\boxed{\\text{A}}$.")],
    figure={"src": "fig-q15-1.webp",
            "alt": "四个小图，分别显示直线与曲线围成的阴影区域，并标出 a、b、c 等截距",
            "caption": "原卷图：四个选项各自的阴影区域。A 图中直线过 $(0,a)$ 与 $x=c$ 处的 $b$，阴影夹在直线与 $y=f(x)$ 之间。"})

# ---------------- 试卷二 作答题 ----------------

p2(1, "1", 5, "4%", "log-equation", "对数方程", "Logarithmic equations",
   "Solve the logarithmic equation $\\log_{2}(x+1)-4\\log_{(x+1)}2=3$.",
   "解对数方程式 $\\log_{2}(x+1)-4\\log_{(x+1)}2=3$。",
   "两个对数互为倒数（换底），所以整条方程只含一个量 $u=\\log_{2}(x+1)$，会变成二次式。解出 $u$ 之后要回代，并且检查真数为正、底数不为 1。",
   "The two logarithms are reciprocals, so set $u=\\log_2(x+1)$ and solve a quadratic; then check the domain.",
   [("换元", "Substitute", "令 $u=\\log_{2}(x+1)$，则 $\\log_{(x+1)}2=\\dfrac{1}{u}$，方程成为 $u-\\dfrac{4}{u}=3$。", "$u-\\frac4u=3$."),
    ("二次式", "Quadratic", "$u^{2}-3u-4=0\\Rightarrow (u-4)(u+1)=0\\Rightarrow u=4$ 或 $-1$。", "$u=4$ or $-1$."),
    ("回代", "Back-substitute", "$u=4$：$x+1=16$，$x=15$；$u=-1$：$x+1=\\dfrac{1}{2}$，$x=-\\dfrac{1}{2}$。", "$x=15$ or $x=-\\frac12$."),
    ("检验", "Check", "两值都使 $x+1>0$ 且 $x+1\\ne1$，故 $\\boxed{x=15,\\ x=-\\dfrac{1}{2}}$。", "Both are valid: $\\boxed{x=15,\\ -\\frac12}$.")])

p2(2, "2", 5, "4%", "sine-rule-proof", "正弦定理与面积", "Sine rule and area",
   "Figure 1 shows $\\triangle ABC$ with $AB=\\sqrt{3}$, $\\angle BAC=60^{\\circ}$ and $\\angle ABC=75^{\\circ}$. Given that the area of $\\triangle ABC$ is $\\dfrac{3+\\sqrt{3}}{4}$, prove that $\\sin75^{\\circ}=\\dfrac{\\sqrt{6}+\\sqrt{2}}{6}$.",
   "图 1 显示 $\\triangle ABC$，且 $AB=\\sqrt{3}$，$\\angle BAC=60^{\\circ}$ 及 $\\angle ABC=75^{\\circ}$。若 $\\triangle ABC$ 的面积为 $\\dfrac{3+\\sqrt{3}}{4}$，证明 $\\sin75^{\\circ}=\\dfrac{\\sqrt{6}+\\sqrt{2}}{6}$。",
   "面积公式 $=\\dfrac12\\cdot AB\\cdot AC\\cdot\\sin60^{\\circ}$ 里只有 $AC$ 未知，而 $AC$ 可由正弦定理用 $AB$ 与两个角表示。把 $AC$ 换成含 $\\sin75^{\\circ}$ 的式子，整条方程就只剩 $\\sin75^{\\circ}$。",
   "Only $AC$ is unknown in the area formula; get $AC$ from the sine rule in terms of $\\sin75^\\circ$, then solve.",
   [("第三角", "Third angle", "$\\angle ACB=180^{\\circ}-60^{\\circ}-75^{\\circ}=45^{\\circ}$。", "$\\angle C=45^\\circ$."),
    ("正弦定理", "Sine rule", "$\\dfrac{AC}{\\sin75^{\\circ}}=\\dfrac{AB}{\\sin45^{\\circ}}=\\dfrac{\\sqrt3}{\\frac{\\sqrt2}{2}}=\\sqrt6$，故 $AC=\\sqrt6\\sin75^{\\circ}$。", "$AC=\\sqrt6\\sin75^\\circ$."),
    ("面积", "Area", "$\\dfrac12(\\sqrt3)(\\sqrt6\\sin75^{\\circ})\\sin60^{\\circ}=\\dfrac{3\\sqrt6}{4}\\sin75^{\\circ}$。", "$=\\frac{3\\sqrt6}{4}\\sin75^\\circ$."),
    ("解", "Solve", "$\\dfrac{3\\sqrt6}{4}\\sin75^{\\circ}=\\dfrac{3+\\sqrt3}{4}\\Rightarrow \\sin75^{\\circ}=\\dfrac{3+\\sqrt3}{3\\sqrt6}=\\dfrac{\\sqrt6+\\sqrt2}{6}$。", "$\\sin75^\\circ=\\frac{3+\\sqrt3}{3\\sqrt6}=\\frac{\\sqrt6+\\sqrt2}{6}$.")],
   figure={"src": "fig-p2q2-1.webp",
           "alt": "三角形 ABC，A 在顶端，角 A 标 60°，角 B 标 75°，边 AB 标根号 3",
           "caption": "原卷图 1：$\\triangle ABC$，$AB=\\sqrt3$，$\\angle BAC=60^{\\circ}$，$\\angle ABC=75^{\\circ}$。"})

p2(3, "3", 5, "4%", "collinear-perpendicular", "共线与垂直", "Collinearity and perpendicularity",
   "The coordinates of four points are $A(a,2a+1)$, $B(2a,4a+3)$, $C(3a,6a+5)$ and $D(4a,m)$.",
   "已知四点的坐标为 $A(a,2a+1)$、$B(2a,4a+3)$、$C(3a,6a+5)$ 及 $D(4a,m)$。",
   "先算 $\\overrightarrow{AB}$ 与 $\\overrightarrow{BC}$：它们成比例，说明 $A$、$B$、$C$ 永远共线，于是「四点共线」只要 $\\overrightarrow{CD}$ 与它们平行。垂直那问用点积为零。",
   "$\\overrightarrow{AB}$ and $\\overrightarrow{BC}$ are parallel already, so (a) only needs $\\overrightarrow{CD}$ parallel to them; (b) uses a zero dot product.",
   [("(a) 方向", "(a) Direction", "$\\overrightarrow{AB}=(a,2a+2)$，$\\overrightarrow{CD}=(a,m-6a-5)$。", "$\\overrightarrow{AB}=(a,2a+2)$, $\\overrightarrow{CD}=(a,m-6a-5)$."),
    ("(a) 平行", "(a) Parallel", "$m-6a-5=2a+2\\Rightarrow \\boxed{m=8a+7}$。", "$\\boxed{m=8a+7}$."),
    ("(b) 垂直", "(b) Perpendicular", "$a^{2}+(2a+2)(m-6a-5)=0\\Rightarrow \\boxed{m=6a+5-\\dfrac{a^{2}}{2a+2}}$（$a\\ne-1$）。", "$\\boxed{m=6a+5-\\frac{a^{2}}{2(a+1)}}$, $a\\ne-1$.")],
   parts=[("(a)", "2%", "If $A$, $B$, $C$, $D$ are collinear, express $m$ in terms of $a$.", "若 $A$、$B$、$C$、$D$ 四点共线，求以 $a$ 表示 $m$ 的关系式。"),
          ("(b)", "2%", "If $AB$ is perpendicular to $CD$, express $m$ in terms of $a$.", "若 $AB$ 与 $CD$ 互相垂直，求以 $a$ 表示 $m$ 的关系式。")])

p2(4, "4", 5, "4%", "permutations", "排列", "Permutations",
   "Lingling's family has 7 members, namely Lingling, her sister, her three brothers and her parents, standing in a queue outside a restaurant. Find the number of ways of arranging them in each case below.",
   "琳琳一家共有 7 口人，包括琳琳、她的 1 个姐姐、3 个弟弟以及父母，正在餐厅外排成一队。在下列的情况下，求琳琳与家人排队的排列方式有多少种：",
   "(a) 父母各自占两端：父母内部 $2!$，其余 5 人随便排 $5!$，直接相乘。(b) 中间那个人是弟弟：先把「父—弟—母」捆成一块，块内父母可换位、弟弟有 3 个可选，再与其余 4 人一起当成 5 个单位排。",
   "(a) $2!\\times5!$. (b) Glue parent–brother–parent into one block: $2\\times3$ internal ways, then $5!$ for the five units.",
   [("(a)", "(a)", "$2!\\cdot5!=2\\cdot120=\\boxed{240}$。", "$\\boxed{240}$."),
    ("(b) 块内", "(b) Inside the block", "父母左右互换 $2$ 种，中间那位弟弟有 $3$ 个选法，共 $6$ 种。", "$2\\times3=6$."),
    ("(b) 排", "(b) Arrange", "块与其余 4 人共 5 个单位：$5!=120$，故 $6\\cdot120=\\boxed{720}$。", "$6\\times120=\\boxed{720}$.")],
   parts=[("(a)", "2%", "Her parents stand at the two ends of the queue.", "父母各站在队列的最前面和最后面。"),
          ("(b)", "2%", "The person standing exactly between her parents is one of her brothers.", "恰好夹在父母中间的那个人是其中一位弟弟。")])

p2(5, "5", 5, "4%", "partial-fractions", "部分分式", "Partial fractions",
   "Given that $f(x)=\\dfrac{1}{(x-3)(x-4)}=\\dfrac{A}{x-3}+\\dfrac{B}{x-4}$.",
   "已知 $f(x)=\\dfrac{1}{(x-3)(x-4)}=\\dfrac{A}{x-3}+\\dfrac{B}{x-4}$。",
   "求 $A$ 最快的办法是「盖住法」：两边乘 $(x-3)$ 后令 $x=3$，右边只剩 $A$，同理 $x=4$ 得 $B$。积分时分母是一次式，各自得 $\\ln$。",
   "Cover-up: multiply by $(x-3)$ and put $x=3$; similarly $x=4$. Then integrate term by term to get logs.",
   [("(a)", "(a)", "乘 $(x-3)$ 令 $x=3$：$A=\\dfrac{1}{3-4}=-1$；令 $x=4$：$B=\\dfrac{1}{4-3}=1$，故 $\\boxed{A=-1,\\ B=1}$。", "$\\boxed{A=-1,B=1}$."),
    ("(b) 积分", "(b) Integration", "$\\displaystyle\\int_{5}^{7}\\left(\\dfrac{1}{x-4}-\\dfrac{1}{x-3}\\right)dx=\\left[\\ln\\dfrac{x-4}{x-3}\\right]_{5}^{7}$。", "$\\left[\\ln\\frac{x-4}{x-3}\\right]_5^7$."),
    ("(b) 值", "(b) Value", "$=\\ln\\dfrac31-\\ln\\dfrac21=\\boxed{\\ln\\dfrac32}$（$\\approx0.405$）。", "$=\\boxed{\\ln\\frac32}$.")],
   parts=[("(a)", "1.5%", "Find the values of the constants $A$ and $B$.", "求常数 $A$ 及 $B$ 的值。"),
          ("(b)", "2.5%", "Hence evaluate $\\displaystyle\\int_{5}^{7}f(x)\\,dx$.", "据此，求 $\\displaystyle\\int_{5}^{7}f(x)\\,dx$。")])

p2(6, "6", 6, "6%", "vectors", "向量", "Vectors",
   "Given the vectors $\\underline{a}=\\dbinom{2}{-3}$, $\\underline{b}=\\dbinom{0}{4}$, $\\underline{c}=\\dbinom{8}{5}$ and $\\underline{d}=\\dbinom{2}{k}$.",
   "已知向量 $\\underline{a}=\\dbinom{2}{-3}$、$\\underline{b}=\\dbinom{0}{4}$、$\\underline{c}=\\dbinom{8}{5}$ 及 $\\underline{d}=\\dbinom{2}{k}$。",
   "(a) 单位向量是 $\\dfrac{\\underline{c}}{|\\underline{c}|}$，其中 $|\\underline{c}|=\\sqrt{89}$；把 $m\\underline{a}+n\\underline{b}$ 的两个分量分别等于它，就有两条方程。(b) 垂直即点积为零，一条方程就够。",
   "(a) The unit vector is $\\underline{c}/|\\underline{c}|$ with $|\\underline{c}|=\\sqrt{89}$; equate components. (b) Perpendicular means zero dot product.",
   [("(a) 单位向量", "(a) Unit vector", "$|\\underline c|=\\sqrt{64+25}=\\sqrt{89}$，单位向量 $=\\left(\\dfrac{8}{\\sqrt{89}},\\dfrac{5}{\\sqrt{89}}\\right)$。", "$|\\underline c|=\\sqrt{89}$."),
    ("(a) 比较", "(a) Compare", "$2m=\\dfrac{8}{\\sqrt{89}}\\Rightarrow m=\\dfrac{4}{\\sqrt{89}}$；$-3m+4n=\\dfrac{5}{\\sqrt{89}}\\Rightarrow n=\\dfrac{17}{4\\sqrt{89}}$。", "$m=\\frac{4}{\\sqrt{89}},\\ n=\\frac{17}{4\\sqrt{89}}$."),
    ("(b)", "(b)", "$\\underline a\\cdot\\underline d=4-3k=0\\Rightarrow k=\\boxed{\\dfrac43}$。", "$k=\\frac43$.")],
   parts=[("(a)", "4%", "If $m\\underline{a}+n\\underline{b}$ is a unit vector parallel to $\\underline{c}$, find $m$ and $n$.", "若 $m\\underline{a}+n\\underline{b}$ 是 $\\underline{c}$ 平行的单位向量，求 $m$ 与 $n$ 的值。"),
          ("(b)", "2%", "If $\\underline{a}$ and $\\underline{d}$ are perpendicular, find $k$.", "若 $\\underline{a}$ 与 $\\underline{d}$ 互相垂直，求 $k$ 的值。")])

p2(7, "7", 6, "6%", "inverse-functions", "反函数与实根", "Inverse functions and real roots",
   "Given that $f(x)=3x+2$ and $g(x)=4x-12$.",
   "已知 $f(x)=3x+2$ 及 $g(x)=4x-12$。",
   "(a) $f^{-1}(g(x))$ 是「先 $g$ 再反解」，顺序别弄反：把 $g(x)$ 当 $f$ 的输出代进 $f^{-1}$。两条式子相等，通分后解一次方程即可。(b) 「有实根」用 $\\Delta\\ge0$，另外首项含 $k$，$k=0$ 时方程变成一次式，要说明怎么处理。",
   "(a) $f^{-1}(g(x))$: feed $g(x)$ into $f^{-1}$. (b) $\\Delta\\ge0$, and treat $k=0$ separately.",
   [("(a)", "(a)", "$g^{-1}(x)=\\dfrac{x+12}{4}$，$f^{-1}(g(x))=\\dfrac{4x-14}{3}$。", "$g^{-1}(x)=\\frac{x+12}{4}$."),
    ("(a) 解", "(a) Solve", "$\\dfrac{x+12}{4}=\\dfrac{4x-14}{3}\\Rightarrow 3x+36=16x-56\\Rightarrow x=\\boxed{\\dfrac{92}{13}}$（$\\approx7.08$）。", "$x=\\boxed{\\frac{92}{13}}$."),
    ("(b) 判别式", "(b) Discriminant", "$\\Delta=(2k-1)^{2}-4k(k+3)=-16k+1\\ge0\\Rightarrow k\\le\\dfrac{1}{16}$。", "$-16k+1\\ge0$."),
    ("(b) 端点", "(b) End point", "$k=0$ 时方程退化为 $-x+3=0$，仍有实根，故 $\\boxed{k\\le\\dfrac{1}{16}}$（若规定必须是「二次」方程，则再剔去 $k=0$）。", "$\\boxed{k\\le\\frac1{16}}$, excluding $k=0$ if a genuine quadratic is required.")],
   parts=[("(a)", "4%", "Solve the equation $g^{-1}(x)=f^{-1}g(x)$.", "解方程式 $g^{-1}(x)=f^{-1}g(x)$。"),
          ("(b)", "2%", "If the quadratic equation $kx^{2}+(2k-1)x+k+3=0$ has real roots, where $k$ is real, find the range of values of $k$.", "若一元二次方程式 $kx^{2}+(2k-1)x+k+3=0$ 有实根，且 $k$ 为实数，求 $k$ 的取值范围。")])

p2(8, "8", 6, "6%", "tangent-circle", "圆的切线", "Tangent to a circle",
   "Figure 2 shows a circle with centre $O$ and radius $6$ cm. The line $AB$ touches the circle at $B$; the point $C$ lies on the circle, and $AOC$ is a straight line. Give your answers correct to $0.1$.",
   "图 2 显示一个以点 $O$ 为中心、半径为 $6$ cm 的圆。直线 $AB$ 与圆相切于点 $B$，点 $C$ 是圆上一点，且 $AOC$ 是一条直线。（答案准确至 $0.1$）",
   "$AB$ 是切线，所以 $OB\\perp AB$，$\\triangle AOB$ 是直角三角形，先得 $AO=10$、$AC=16$。阴影的边界是 $AB$、弧 $BC$ 与 $AC$：弧长要用圆心角 $\\angle BOC$（它与 $\\angle AOB$ 互补）；面积则拆成三角形 $ABC$ 加上「弓形」（扇形 $BOC$ 减三角形 $BOC$）。",
   "$OB\\perp AB$ gives $AO=10$, $AC=16$. The boundary is $AB$, arc $BC$ and $AC$; the area splits into $\\triangle ABC$ plus the segment on chord $BC$.",
   [("(a) 求角", "(a) Angle", "$AO=\\sqrt{8^{2}+6^{2}}=10$，$\\angle AOB=\\cos^{-1}\\dfrac{6}{10}=53.13^{\\circ}$，故 $\\angle BOC=126.87^{\\circ}=2.2143$ rad。", "$\\angle BOC=126.87^\\circ=2.2143$ rad."),
    ("(a) 周长", "(a) Perimeter", "弧 $=6(2.2143)=13.29$，周长 $=8+13.29+16=\\boxed{37.3\\ \\text{cm}}$。", "$\\boxed{37.3\\ \\text{cm}}$."),
    ("(b) 三角形", "(b) Triangle", "$\\triangle ABC$：底 $AB=8$，高 $=6+6\\cos53.13^{\\circ}=9.6$，面积 $=38.4$。", "$\\triangle ABC=38.4$."),
    ("(b) 弓形", "(b) Segment", "扇形 $=\\dfrac12(36)(2.2143)=39.86$，$\\triangle BOC=\\dfrac12(36)\\sin126.87^{\\circ}=14.4$，弓形 $=25.46$。", "Segment $=39.86-14.4=25.46$."),
    ("(b) 面积", "(b) Area", "$38.4+25.46=\\boxed{63.9\\ \\text{cm}^{2}}$。", "$\\boxed{63.9\\ \\text{cm}^{2}}$.")],
   parts=[("(a)", "3%", "The perimeter of the shaded region.", "阴影部分的周长。"),
          ("(b)", "3%", "The area of the shaded region.", "阴影部分的面积。")],
   figure={"src": "fig-p2q8-1.webp",
           "alt": "圆 O 半径 6cm，切线 AB 于 B 点相切，AB=8cm，直线 AOC 穿过圆心，阴影为 AB、弧 BC 与 AC 之间的区域",
           "caption": "原卷图 2：圆 $O$ 半径 $6$ cm，$AB$ 切于 $B$，$AB=8$ cm，$AOC$ 为直线。"})

p2(9, "9", 6, "6%", "binomial-probability", "二项分布与期望值", "Binomial probability and expectation",
   "In an \"AI versus human\" painting test there are 6 works, each created by AI or by a human with probability 50% each.",
   "在「AI 与人类画作鉴真测试」中共有 6 幅作品，每幅为 AI 或人类创作的概率各为 50%。",
   "(a) 猜对与否各半，$X\\sim B(6,\\tfrac12)$：「至少猜错 1 幅」用补事件 $1-P(\\text{全对})$；「恰好对 3 幅」用 $C_{3}^{6}(\\tfrac12)^{6}$。(b) 每杯先算「卖出赚多少、卖不掉亏多少」，再乘上各自概率，最后乘 250 杯——不要用 250 乘单杯售价。",
   "(a) $X\\sim B(6,\\frac12)$; use the complement and $C_3^6(\\frac12)^6$. (b) Per cup: gain 8.50 when sold, lose 3.50 when not, then multiply by 250.",
   [("(a)(i)", "(a)(i)", "$1-\\left(\\dfrac12\\right)^{6}=1-\\dfrac{1}{64}=\\boxed{\\dfrac{63}{64}}\\approx0.984$。", "$\\boxed{\\frac{63}{64}}$."),
    ("(a)(ii)", "(a)(ii)", "$C_{3}^{6}\\left(\\dfrac12\\right)^{6}=\\dfrac{20}{64}=\\boxed{\\dfrac{5}{16}}=0.3125$。", "$\\boxed{\\frac{5}{16}}$."),
    ("(b) 单杯", "(b) Per cup", "售出赚 $12.00-3.50=8.50$，卖不掉亏 $3.50$；期望 $=0.57(8.50)-0.43(3.50)=4.845-1.505=3.34$。", "$E=3.34$ per cup."),
    ("(b) 总额", "(b) Total", "$250(3.34)=\\boxed{\\text{RM }835}$（也可写 $250(0.57)(12)-250(3.50)=835$）。", "$\\boxed{\\text{RM }835}$.")],
   parts=[("(a)(i)", "1.5%", "The probability of guessing wrongly at least 1 work.", "至少猜错 1 幅的概率。"),
          ("(a)(ii)", "1.5%", "The probability of guessing exactly 3 works correctly.", "恰好猜对 3 幅的概率。"),
          ("(b)", "3%", "A milk-tea shop makes 250 cups a day at a cost of RM 3.50 each, selling at RM 12.00; unsold cups are thrown away. Records show 57% of the cups are sold on average. Find the expected daily profit.", "某奶茶店每日制作 250 杯，每杯成本 RM 3.50，售价 RM 12.00，当天卖不出即报废。根据记录，平均每日可售出 57%。求每日获利的期望值。")])

p2(10, "10", 6, "6%", "trig-equation", "三角方程与分配", "Trigonometric equations and distribution",
   "This question has two independent parts.",
   "本题分两部分，各自独立。",
   "(a) 把 $\\cos^{2}\\theta$ 换成 $1-\\sin^{2}\\theta$，整条方程只剩 $\\sin\\theta$，是二次式；记得舍去绝对值大于 1 的那个根，再用参考角在两个象限找 $\\theta$。(b) 三个人各拿不同的数量，先把 9 道菜按 2、3、4 分堆，再把人分配到这三种数量上。",
   "(a) Replace $\\cos^2\\theta$ by $1-\\sin^2\\theta$; discard the root with $|\\sin\\theta|>1$. (b) Split into groups of 2, 3, 4, then assign the three people.",
   [("(a) 化简", "(a) Simplify", "$\\sin^{2}\\theta+2-2\\sin^{2}\\theta=4\\sin\\theta+3\\Rightarrow \\sin^{2}\\theta+4\\sin\\theta+1=0$。", "$\\sin^{2}\\theta+4\\sin\\theta+1=0$."),
    ("(a) 解", "(a) Solve", "$\\sin\\theta=-2\\pm\\sqrt3$，舍 $-2-\\sqrt3$，得 $\\sin\\theta=-0.2679$，参考角 $15.5^{\\circ}$。", "$\\sin\\theta=-0.2679$."),
    ("(a) 答案", "(a) Answer", "$\\theta=180^{\\circ}+15.5^{\\circ}$ 或 $360^{\\circ}-15.5^{\\circ}$，即 $\\boxed{195.5^{\\circ},\\ 344.5^{\\circ}}$。", "$\\boxed{195.5^\\circ,\\ 344.5^\\circ}$."),
    ("(b) 分堆", "(b) Split", "$C_{2}^{9}\\,C_{3}^{7}\\,C_{4}^{4}=36\\cdot35=1260$。", "$36\\times35=1260$."),
    ("(b) 分配", "(b) Assign", "三种数量分给三个人 $3!=6$ 种，故 $1260\\cdot6=\\boxed{7560}$。", "$\\boxed{7560}$.")],
   parts=[("(a)", "4%", "Solve $\\sin^{2}\\theta+2\\cos^{2}\\theta=4\\sin\\theta+3$, where $0^{\\circ}\\le\\theta\\le360^{\\circ}$ (answers correct to $0.1^{\\circ}$).", "解 $\\sin^{2}\\theta+2\\cos^{2}\\theta=4\\sin\\theta+3$，其中 $0^{\\circ}\\le\\theta\\le360^{\\circ}$（答案准确至 $0.1^{\\circ}$）。"),
          ("(b)", "2%", "A food festival prepared 9 different dishes and invited three bloggers, Nana, Xiaomei and Jiawei. In how many ways can one blogger taste 2 dishes, one taste 3 and one taste 4?", "某美食节准备了 9 道完全不同的限定招牌菜，并邀请娜娜、小美、嘉伟三位博主前来品鉴。问其中一位博主品鉴 2 道、一位品鉴 3 道、另一位品鉴 4 道，有多少种不同的分配方案？")])

p2(11, "11", 7, "10%", "rate-and-integration", "变化率与积分", "Rates of change and integration",
   "Given that $y=4x^{5}$.",
   "已知 $y=4x^{5}$。",
   "(a) 百分比变化用微分近似：$\\dfrac{dy}{y}=5\\dfrac{dx}{x}$，所以 $y$ 的百分比变化是 $x$ 的 5 倍。(b)(i) 把 $\\dfrac{1}{x^{2}+3}$ 写成 $(x^{2}+3)^{-1}$ 求导，与题给形式对照即得 $h$。(ii) 分子 $5x$ 与 $(x^{2}+3)$ 的导数 $2x$ 只差常数倍，凑微分即可。(c) 先由两段积分拼出 $\\displaystyle\\int_{3}^{9}g$，换元 $u=3x$ 时 $dx=\\dfrac{du}{3}$，别漏这个 $\\dfrac13$。",
   "(a) $\\frac{dy}{y}=5\\frac{dx}{x}$. (b)(i) Differentiate $(x^{2}+3)^{-1}$ and compare. (c) Combine the two integrals, then substitute $u=3x$ with $dx=\\frac{du}{3}$.",
   [("(a)", "(a)", "$\\dfrac{dy}{y}=5\\dfrac{dx}{x}=5(0.1\\%)=\\boxed{0.5\\%}$。", "$\\boxed{0.5\\%}$."),
    ("(b)(i)", "(b)(i)", "$\\dfrac{d}{dx}(x^{2}+3)^{-1}=\\dfrac{-2x}{(x^{2}+3)^{2}}$，故 $\\boxed{h=-2}$。", "$\\boxed{h=-2}$."),
    ("(b)(ii)", "(b)(ii)", "$\\displaystyle\\int\\dfrac{5x}{(2x^{2}+6)^{2}}dx=\\dfrac{5}{4}\\int\\dfrac{x}{(x^{2}+3)^{2}}dx=\\boxed{-\\dfrac{5}{8(x^{2}+3)}+C}$。", "$\\boxed{-\\frac{5}{8(x^{2}+3)}+C}$."),
    ("(c)", "(c)", "$\\displaystyle\\int_{3}^{9}g=3+9=12$；$\\displaystyle\\int_{1}^{3}g(3x)dx=\\dfrac13\\int_{3}^{9}g(u)\\,du=\\boxed{4}$。", "$\\boxed{4}$.")],
   parts=[("(a)", "3%", "If $x$ increases by $0.1\\%$, by about what percentage does $y$ increase?", "若 $x$ 增加了 $0.1\\%$，求 $y$ 大约增加了百分之几。"),
          ("(b)(i)", "2%", "Given $\\dfrac{d}{dx}\\left(\\dfrac{1}{x^{2}+3}\\right)=\\dfrac{hx}{(x^{2}+3)^{2}}$, find $h$.", "已知 $\\dfrac{d}{dx}\\left(\\dfrac{1}{x^{2}+3}\\right)=\\dfrac{hx}{(x^{2}+3)^{2}}$，求 $h$ 的值。"),
          ("(b)(ii)", "2%", "Hence evaluate $\\displaystyle\\int\\dfrac{5x}{(2x^{2}+6)^{2}}\\,dx$.", "据此，求 $\\displaystyle\\int\\dfrac{5x}{(2x^{2}+6)^{2}}\\,dx$。"),
          ("(c)", "3%", "Given $\\displaystyle\\int_{3}^{5}g(x)\\,dx=3$ and $\\displaystyle\\int_{5}^{9}g(x)\\,dx=9$, find $\\displaystyle\\int_{1}^{3}g(3x)\\,dx$.", "已知 $\\displaystyle\\int_{3}^{5}g(x)\\,dx=3$ 及 $\\displaystyle\\int_{5}^{9}g(x)\\,dx=9$，求 $\\displaystyle\\int_{1}^{3}g(3x)\\,dx$。")])

p2(12, "12", 7, "10%", "continuity-implicit-volume", "连续、隐函数与旋转体", "Continuity, implicit differentiation and solids of revolution",
   "A function $f$ is defined by $f(x)=6x^{2}+k$ for $x<2$ and $f(x)=3+kx^{3}$ for $x\\ge2$.",
   "一函数 $f$ 定义成 $f(x)=6x^{2}+k$（$x<2$）、$f(x)=3+kx^{3}$（$x\\ge2$）。",
   "(a) 「极限存在」要求左右极限相等，把 $x=2$ 分别代入两段即可，不必管函数值本身。(b) 两边对 $x$ 求导，$xy^{2}$ 要用积法则，得到含 $y'$ 的方程后把 $y'$ 集中到一边。(c) 绕 $y$ 轴旋转用「水平薄片」：$V=\\pi\\displaystyle\\int x^{2}\\,dy$，而由 $y=x^{2}+2$ 得 $x^{2}=y-2$，界线从 $y=2$ 到 $y=k$。",
   "(a) Equate the one-sided limits at $x=2$. (b) Differentiate implicitly, product rule on $xy^{2}$. (c) $V=\\pi\\int x^{2}dy$ with $x^{2}=y-2$ from $y=2$ to $k$.",
   [("(a)", "(a)", "$24+k=3+8k\\Rightarrow 21=7k\\Rightarrow k=\\boxed{3}$。", "$k=\\boxed3$."),
    ("(b)", "(b)", "$5-2y'=y^{2}+2xyy'\\Rightarrow y'=\\boxed{\\dfrac{5-y^{2}}{2+2xy}}$。", "$y'=\\boxed{\\frac{5-y^{2}}{2+2xy}}$."),
    ("(c) 体积", "(c) Volume", "$V=\\pi\\displaystyle\\int_{2}^{k}(y-2)\\,dy=\\dfrac{\\pi(k-2)^{2}}{2}=\\dfrac{9\\pi}{2}$。", "$V=\\frac{\\pi(k-2)^{2}}{2}=\\frac{9\\pi}{2}$."),
    ("(c) 答案", "(c) Answer", "$(k-2)^{2}=9$，取 $k>2$，得 $\\boxed{k=5}$。", "$\\boxed{k=5}$.")],
   parts=[("(a)", "3%", "If $\\lim\\limits_{x\\to2}f(x)$ exists, find $k$.", "若 $\\lim\\limits_{x\\to2}f(x)$ 存在，求 $k$ 的值。"),
          ("(b)", "3%", "Find $\\dfrac{dy}{dx}$ for the curve $5x-2y=xy^{2}$.", "求曲线 $5x-2y=xy^{2}$ 的 $\\dfrac{dy}{dx}$。"),
          ("(c)", "4%", "The shaded region in Figure 3 is bounded by the curve $y=x^{2}+2$, the line $y=k$ and the $y$-axis. When this region is rotated through $360^{\\circ}$ about the $y$-axis, the volume of the solid formed is $\\dfrac{9}{2}\\pi$ cubic units. Find $k$.", "图 3 的阴影区域是由曲线 $y=x^{2}+2$、直线 $y=k$ 及 $y$ 轴所围成。若阴影区域绕 $y$ 轴旋转 $360^{\\circ}$ 所生成的旋转体体积为 $\\dfrac{9}{2}\\pi$ 立方单位，求 $k$ 的值。")],
   figure={"src": "fig-p2q12-1.webp",
           "alt": "抛物线 y=x²+2 与水平线 y=k，阴影位于 y 轴右侧、两者之间",
           "caption": "原卷图 3：曲线 $y=x^{2}+2$、直线 $y=k$ 与 $y$ 轴围成的阴影区域。"})

data = {
    "paper": PAPER,
    "section": "吉隆坡尊孔独立中学 2026 毕业考 高级数学 I",
    "note": "试卷一 15 题选择题（30%）+ 试卷二 12 题作答题（70%），第 1–5 题各 4%、第 6–10 题各 6%、第 11–12 题各 10%。",
    "questions": qs,
}
with open(f"data/questions-{PAPER}.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("wrote", len(qs), "questions")