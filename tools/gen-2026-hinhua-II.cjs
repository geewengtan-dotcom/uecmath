const fs = require("fs");

const Q = [];

/* ---------- 试卷一 选择题 ---------- */
Q.push({
  no: 1, page: 2, topic: "odd-even", topicZh: "奇偶函数", topicEn: "Odd/even function",
  en: "Which statement about the function $f(x)=\\log\\left(x+\\sqrt{x^{2}+1}\\right)$ is correct?",
  zh: "下列有关函数 $f(x)=\\log\\left(x+\\sqrt{x^{2}+1}\\right)$ 的叙述，何者正确？",
  options: ["$f(x)$ 是奇函数 / odd", "$f(x)$ 无奇偶性 / neither", "$f(x)$ 是偶函数 / even", "既是奇函数，也是偶函数 / both"],
  answer: 0, status: "checked",
  hint: "代 $-x$ 之后，把 $-x+\\sqrt{x^{2}+1}$ 有理化：它等于 $\\dfrac{1}{x+\\sqrt{x^{2}+1}}$，取对数就出现负号。",
  hintEn: "Substitute $-x$ and rationalise: $-x+\\sqrt{x^{2}+1}=\\dfrac{1}{x+\\sqrt{x^{2}+1}}$, and the logarithm turns that into a minus sign.",
  alt: { title: "代值试探", titleEn: "Test two values", body: "$f(1)=\\log(1+\\sqrt2)\\approx0.881$，$f(-1)=\\log(\\sqrt2-1)\\approx-0.881$。一正一负且互为相反数，偶函数与「两者皆是」立刻排除。", bodyEn: "$f(1)=\\log(1+\\sqrt2)\\approx0.881$ and $f(-1)=\\log(\\sqrt2-1)\\approx-0.881$: opposite values, so even and \"both\" are out at once." }
});

Q.push({
  no: 2, page: 2, topic: "binomial-series", topicZh: "二项级数", topicEn: "Binomial series",
  en: "For $|x|<1$, the coefficient of $x^{n}$ in the expansion of $\\dfrac{1+x}{(1-x)^{2}}$ is",
  zh: "已知分式 $\\dfrac{1+x}{(1-x)^{2}}$，当 $|x|<1$ 时，其展开式中 $x^{n}$ 的系数为下列哪一项？",
  options: ["$n-1$", "$n+1$", "$2n-1$", "$2n+1$"],
  answer: 3, status: "checked",
  hint: "$\\dfrac{1}{(1-x)^{2}}=\\sum_{k\\ge0}(k+1)x^{k}$，再乘上 $(1+x)$：$x^{n}$ 的系数来自两项，$n+1$ 与 $n$。",
  hintEn: "$\\dfrac{1}{(1-x)^{2}}=\\sum_{k\\ge0}(k+1)x^{k}$. Multiplying by $(1+x)$, the $x^{n}$ coefficient collects $n+1$ and $n$."
});

Q.push({
  no: 3, page: 2, topic: "logic", topicZh: "逻辑", topicEn: "Logic",
  en: "Given propositions $p$ and $q$. If both $p\\lor q$ and $\\sim p$ are true, which of the following must be false?",
  zh: "已知命题 $p$ 和 $q$，若命题「$p\\lor q$」及命题「$\\sim p$」都是真命题，则下列哪个命题必为假命题？",
  options: ["$q$", "$\\sim p\\lor\\sim q$", "$p\\land q$", "$\\sim p\\land q$"],
  answer: 2, status: "checked",
  hint: "先把 $p$、$q$ 的真值定死：$\\sim p$ 真说明 $p$ 假；$p\\lor q$ 真、而 $p$ 假，于是 $q$ 必真。之后逐项代入。",
  hintEn: "Pin down the truth values first: $\\sim p$ true means $p$ is false; then $p\\lor q$ true forces $q$ true. Substitute into each option."
});

Q.push({
  no: 4, page: 2, topic: "determinant", topicZh: "行列式", topicEn: "Determinant",
  en: "Find the value of the determinant $\\begin{vmatrix}a-b&b-c&c-a\\\\ b-c&c-a&a-b\\\\ c-a&a-b&b-c\\end{vmatrix}$.",
  zh: "求行列式 $\\begin{vmatrix}a-b&b-c&c-a\\\\ b-c&c-a&a-b\\\\ c-a&a-b&b-c\\end{vmatrix}$ 的值。",
  options: ["$0$", "$1$", "$abc$", "$-1$"],
  answer: 0, status: "checked",
  hint: "每一行的三个元素加起来是多少？$(a-b)+(b-c)+(c-a)=0$。这种「行和为 $0$」的行列式有一个直接结论。",
  hintEn: "What does each row add up to? $(a-b)+(b-c)+(c-a)=0$ — and a matrix whose rows sum to zero has a known consequence.",
  alt: { title: "列变换", titleEn: "Column operation", body: "把第 2、第 3 列都加到第 1 列，第 1 列全变成 $0$，行列式立刻为 $0$。", bodyEn: "Add columns 2 and 3 to column 1; it becomes all zeros, so the determinant is $0$." }
});

Q.push({
  no: 5, page: 2, topic: "trig-periodic", topicZh: "三角函数的周期", topicEn: "Periodicity",
  en: "Given $f(x)=a\\sin(\\pi x+\\alpha)+b\\cos(\\pi x-\\beta)+2$, where $a,b,\\alpha,\\beta$ are non-zero reals. If $f(4)=3$, find $f(7)$.",
  zh: "已知函数 $f(x)=a\\sin(\\pi x+\\alpha)+b\\cos(\\pi x-\\beta)+2$，其中 $a,b,\\alpha,\\beta$ 均为非零实数。若 $f(4)=3$，求 $f(7)$ 的值。",
  options: ["$-1$", "$1$", "$2$", "$3$"],
  answer: 1, status: "checked",
  hint: "$4\\to7$ 差 $3$，而 $\\sin$、$\\cos$ 的角都加了 $3\\pi$——半个周期，两项同时变号。$20$ 秒就能算完，不必求 $a,b,\\alpha,\\beta$。",
  hintEn: "From $4$ to $7$ the angle grows by $3\\pi$ — half a period — so both trig terms flip sign. No need to find $a,b,\\alpha,\\beta$.",
  alt: { title: "整体代换", titleEn: "One substitution", body: "设 $A=a\\sin(4\\pi+\\alpha)+b\\cos(4\\pi-\\beta)$，则 $f(4)=A+2=3$，即 $A=1$；而 $f(7)$ 的两项正好是 $-A$，故 $f(7)=-1+2=1$。", bodyEn: "Let $A=f(4)-2=1$. At $x=7$ both trig terms are exactly negated, so $f(7)=-A+2=1$." }
});

Q.push({
  no: 6, page: 2, topic: "sector-optimise", topicZh: "扇形最值", topicEn: "Optimising a sector",
  en: "The perimeter of a sector is $20\\text{ cm}$. When its area is a maximum, the central angle is",
  zh: "已知一扇形的周长为 $20\\text{ cm}$。当该扇形的面积达到最大值时，求其圆心角的值。",
  options: ["$1$ 弧度 / rad", "$2$ 弧度 / rad", "$3$ 弧度 / rad", "$4$ 弧度 / rad"],
  answer: 1, status: "checked",
  hint: "周长 $=2r+r\\theta=20$，把 $r$ 解成 $\\theta$ 的函数代进面积 $\\dfrac{1}{2}r^{2}\\theta$，面积就只剩一个变量。",
  hintEn: "Perimeter gives $r=\\dfrac{20}{2+\\theta}$; substitute into $\\dfrac{1}{2}r^{2}\\theta$ so the area depends on $\\theta$ alone."
});

Q.push({
  no: 7, page: 2, topic: "vectors", topicZh: "向量叉积", topicEn: "Cross product",
  en: "Given $\\underline{a}=\\begin{pmatrix}2\\\\-1\\\\3\\end{pmatrix}$, $\\underline{b}=\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}$, $\\underline{c}=\\begin{pmatrix}1\\\\x\\\\-2\\end{pmatrix}$. If $\\underline{d}=\\underline{a}\\times\\underline{b}$ and $\\underline{c}\\perp\\underline{d}$, find $x$.",
  zh: "已知向量 $\\underline{a}=\\begin{pmatrix}2\\\\-1\\\\3\\end{pmatrix}$，$\\underline{b}=\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}$，$\\underline{c}=\\begin{pmatrix}1\\\\x\\\\-2\\end{pmatrix}$，设向量 $\\underline{d}=\\underline{a}\\times\\underline{b}$ 且 $\\underline{c}\\perp\\underline{d}$，求 $x$ 的值。",
  options: ["$-3$", "$-1$", "$3$", "$1$"],
  answer: 2, status: "checked",
  hint: "先算叉积 $\\underline{d}=(-5,5,5)$，再用 $\\underline{c}\\cdot\\underline{d}=0$ 解 $x$。",
  hintEn: "Compute $\\underline{d}=(-5,5,5)$ first, then solve $\\underline{c}\\cdot\\underline{d}=0$."
});

Q.push({
  no: 8, page: 2, topic: "3d-geometry", topicZh: "立体几何", topicEn: "Solid geometry",
  en: "Figure 1 shows a cuboid; $M$ is a point on $HG$. Given $BF=3$ cm, $GF=5$ cm, $EF=13$ cm and $GM=4$ cm, find the angle between $AM$ and the plane $ADHE$.",
  zh: "图（一）是一个长方体，$M$ 为边长 $HG$ 上一点。已知 $BF=3\\text{ cm}$，$GF=5\\text{ cm}$，$EF=13\\text{ cm}$，$GM=4\\text{ cm}$，求 $AM$ 与平面 $ADHE$ 所成的角。",
  options: ["$14.33^{\\circ}$", "$32.94^{\\circ}$", "$57.06^{\\circ}$", "$66.04^{\\circ}$"],
  answer: 2, status: "checked",
  figure: { src: "fig-q8-1.webp", alt: "图（一）长方体 ABCD-EFGH，M 在 HG 上", caption: "原卷 图（一）" },
  hint: "建系最省事：以 $A$ 为原点，$AB$、$AD$、$AE$ 分别沿三轴。求出来的是 $AM$ 与平面法向量的夹角余弦，题问的是与平面的夹角，两个角互余。",
  hintEn: "Set up coordinates at $A$ along $AB$, $AD$, $AE$. What the dot product gives is the angle with the normal, so the angle with the plane is its complement."
});

Q.push({
  no: 9, page: 2, topic: "conic-distance", topicZh: "圆锥曲线距离", topicEn: "Distance to a circle",
  en: "The focus $F$ of the parabola $C_{1}:x^{2}=4ay\\ (a>0)$ is at a minimum distance of $6$ from the points on $C_{2}:x^{2}+y^{2}+10y+24=0$. Find $a$.",
  zh: "抛物线 $C_{1}:x^{2}=4ay\\ (a>0)$ 的焦点 $F$ 与另一曲线 $C_{2}:x^{2}+y^{2}+10y+24=0$ 上的点的最小距离为 $6$。求 $a$ 的值。",
  options: ["$5$", "$4$", "$3$", "$2$"],
  answer: 3, status: "checked",
  hint: "先把 $C_{2}$ 配方：它是圆心 $(0,-5)$、半径 $1$ 的圆。点到圆的最小距离 $=$ 到圆心的距离 $-\\ r$。",
  hintEn: "Complete the square: $C_{2}$ is a circle with centre $(0,-5)$ and radius $1$. Minimum distance to a circle is distance-to-centre minus the radius.",
  alt: { title: "先看选项", titleEn: "Check the options", body: "焦点是 $(0,a)$，$a>0$；距离随 $a$ 单调增加，而最小值 $6$ 对应 $a+5-1=6$，直接得 $a=2$，四个选项里只有 D 合理。", bodyEn: "The focus is $(0,a)$ with $a>0$; the distance grows with $a$, and $a+5-1=6$ gives $a=2$ directly." }
});

Q.push({
  no: 10, page: 3, topic: "binomial-probability", topicZh: "二项分布", topicEn: "Binomial probability",
  en: "A couple has 5 children. Assuming boys and girls are equally likely and each birth is independent, find the probability that they have exactly 2 boys and 3 girls.",
  zh: "一对夫妻共育有 5 名孩子，假设生男生女的概率相等，且每胎均为独立事件。求该夫妻刚好有 2 男 3 女的概率。",
  options: ["$\\dfrac{5}{16}$", "$\\dfrac{1}{16}$", "$\\dfrac{1}{8}$", "$\\dfrac{2}{5}$"],
  answer: 0, status: "checked",
  hint: "五个孩子里挑两个是男孩：$\\dbinom{5}{2}\\left(\\dfrac12\\right)^{5}$。",
  hintEn: "Choose which two of the five are boys: $\\dbinom{5}{2}\\left(\\dfrac12\\right)^{5}$."
});

Q.push({
  no: 11, page: 3, topic: "statistics-transform", topicZh: "数据变换", topicEn: "Linear transformation of data",
  en: "A sample $x_{1},x_{2},\\dots,x_{n}$ has mean $\\bar{x}=60$ and standard deviation $\\sigma_{x}=5$. Each value is transformed by $y_{i}=-3x_{i}+185$. Find the mean $\\bar{y}$ and standard deviation $\\sigma_{y}$ of the new data.",
  zh: "已知某组样本数据 $x_{1},x_{2},\\dots,x_{n}$ 的平均数 $\\bar{x}=60$，标准差 $\\sigma_{x}=5$。现各数据按公式 $y_{i}=-3x_{i}+185$ 进行变换，得到新数据 $y_{1},\\dots,y_{n}$。求新数据的平均数 $\\bar{y}$ 与标准差 $\\sigma_{y}$。",
  options: ["$\\bar{y}=5,\\ \\sigma_{y}=-15$", "$\\bar{y}=5,\\ \\sigma_{y}=170$", "$\\bar{y}=-180,\\ \\sigma_{y}=170$", "$\\bar{y}=5,\\ \\sigma_{y}=15$"],
  answer: 3, status: "checked",
  hint: "平均数跟着整条式子变换；标准差只乘斜率的绝对值 $|-3|=3$——标准差不会变成负数，这一条就能排除两个选项。",
  hintEn: "The mean follows the whole formula; the standard deviation is multiplied by $|-3|=3$ only, and can never be negative — that alone removes two options."
});

Q.push({
  no: 12, page: 3, topic: "limit-infinity", topicZh: "无穷极限", topicEn: "Limit at infinity",
  en: "Given $\\displaystyle\\lim_{x\\to\\infty}\\left(\\sqrt{x^{2}-2x+4}+ax-b\\right)=0$, find $a$.",
  zh: "已知 $\\displaystyle\\lim_{x\\to\\infty}\\left(\\sqrt{x^{2}-2x+4}+ax-b\\right)=0$，求 $a$ 的值。",
  options: ["$-2$", "$-1$", "$\\dfrac{1}{2}$", "$\\pm1$"],
  answer: 1, status: "checked",
  hint: "极限是有限数，根号那一项的量级是 $x$，所以 $ax$ 必须正好抵消它：$a=-1$。若 $a=1$，整体趋于 $+\\infty$。",
  hintEn: "The limit is finite while the root grows like $x$, so $ax$ must cancel it: $a=-1$. With $a=1$ the expression diverges."
});

Q.push({
  no: 13, page: 3, topic: "substitution", topicZh: "换元积分", topicEn: "Integration by substitution",
  en: "Given $\\displaystyle\\int_{0}^{\\log_{e}e}f(x)\\,dx=6$, find $\\displaystyle\\int_{1}^{e}\\dfrac{1}{x}f(\\log x)\\,dx$.",
  zh: "已知 $\\displaystyle\\int_{0}^{\\log_{e}e}f(x)\\,dx=6$，求 $\\displaystyle\\int_{1}^{e}\\dfrac{1}{x}f(\\log x)\\,dx$ 的值。",
  options: ["$6\\ln10$", "$6$", "$-\\dfrac{6}{\\ln10}$", "$6\\log e$"],
  answer: 1, status: "needs-review",
  issue: "原卷积分上限印作 $\\log_{e}e$（即 $1$），本站按此理解作答得 $6$。若原意是 $\\ln10$，则所给条件用不上，题目不成立——建议核对原卷。",
  issueEn: "The upper limit is printed as $\\log_{e}e$ (=1) on the original paper; the answer 6 follows that reading. If it was meant to be $\\ln10$, the given condition is unusable — worth checking the paper.",
  hint: "令 $u=\\log x$，则 $\\dfrac{dx}{x}=du$，上限 $x=e$ 对应 $u=1$，下限 $x=1$ 对应 $u=0$。再看题给的 $\\log_{e}e$ 等于多少。",
  hintEn: "Put $u=\\log x$; then $\\dfrac{dx}{x}=du$ and the limits become $0$ to $1$. Note that $\\log_{e}e=1$."
});

Q.push({
  no: 14, page: 3, topic: "differential-equation", topicZh: "一阶微分方程", topicEn: "First-order ODE",
  en: "A curve $y=f(x)$ passes through $(0,-3)$, and at any point $(x,y)$ its tangent gradient is $\\dfrac{dy}{dx}=3y+e^{4x}$. The curve meets the $x$-axis at $(k,0)$; find $k$.",
  zh: "已知一曲线 $y=f(x)$ 过点 $(0,-3)$，且其在任意点 $(x,y)$ 处的切线斜率为 $\\dfrac{dy}{dx}=3y+e^{4x}$。此曲线与 $x$ 轴交于点 $(k,0)$，求 $k$ 的值。",
  options: ["$3$", "$4$", "$\\ln3$", "$\\ln4$"],
  answer: 3, status: "checked",
  hint: "这是一阶线性方程：$y'-3y=e^{4x}$，两边乘积分因子 $e^{-3x}$，左边就变成一个乘积的导数。",
  hintEn: "It is linear: $y'-3y=e^{4x}$. Multiply by the integrating factor $e^{-3x}$ so the left side collapses into a single derivative."
});

Q.push({
  no: 15, page: 3, topic: "quadratic-integral", topicZh: "二次函数与定积分", topicEn: "Quadratic and integrals",
  en: "Let $f(x)=a(x-2)^{2}+b$ with $a<0$, $b\\in\\mathbb{R}$, whose graph passes through $(-4,0)$ and $(8,0)$. Which statement about $f(x)$ is wrong?",
  zh: "设二次函数 $f(x)=a(x-2)^{2}+b$，其中 $a<0$，$b\\in\\mathbb{R}$，其图像过 $(-4,0)$ 与 $(8,0)$ 二点。下列有关 $f(x)$ 的叙述，哪个是错误的？",
  options: [
    "$\\displaystyle\\int_{0}^{2}f(x)\\,dx=\\int_{2}^{4}f(x)\\,dx$",
    "$\\displaystyle\\int_{2}^{8}f(x)\\,dx>\\int_{2}^{9}f(x)\\,dx$",
    "Area enclosed with the $x$-axis $=2\\displaystyle\\int_{-4}^{0}f(x)\\,dx$",
    "Volume from rotating the region about the $x$-axis $=2\\pi\\displaystyle\\int_{2}^{8}[f(x)]^{2}\\,dx$"
  ],
  answer: 2, status: "checked",
  hint: "两根 $-4$ 与 $8$ 关于 $x=2$ 对称，所以整个图形关于 $x=2$ 对称。C 的积分区间 $[-4,0]$ 只覆盖了左半边的**一部分**，不是一半。",
  hintEn: "The roots $-4$ and $8$ are symmetric about $x=2$, so the whole figure is. Option C integrates only over $[-4,0]$, part of the left half, not half the area."
});

/* ---------- 试卷二 作答题 ---------- */
Q.push({
  no: 16, label: "1", page: 5, section: "p2", status: "checked", marks: "4%",
  topic: "inequality-system", topicZh: "不等式组", topicEn: "Inequality system",
  en: "Solve the system of inequalities $\\dfrac{x^{2}}{(x-3)(x+2)}\\le 1$ and $|3-x|\\le 2$.",
  zh: "求不等式组 $\\dfrac{x^{2}}{(x-3)(x+2)}\\le 1$，$|3-x|\\le 2$ 的解。",
  hint: "两条分别解，最后取交集。第一条先移到一边通分，化成「一个分式 $\\le 0$」，再画符号表；注意 $x\\ne3,-2$。",
  hintEn: "Solve each separately, then intersect. For the first, move everything to one side and combine into a single fraction $\\le 0$, then use a sign chart (with $x\\ne 3,-2$).",
  solution: [
    { label: "第二条", labelEn: "Second", text: "$|3-x|\\le2\\Rightarrow|x-3|\\le2\\Rightarrow 1\\le x\\le5$。", textEn: "$|3-x|\\le2\\Rightarrow|x-3|\\le2\\Rightarrow 1\\le x\\le5$." },
    { label: "第一条", labelEn: "First", text: "$\\dfrac{x^{2}-(x-3)(x+2)}{(x-3)(x+2)}\\le0\\Rightarrow\\dfrac{x+6}{(x-3)(x+2)}\\le0$。临界点 $-6,-2,3$，符号表得分式 $\\le0$ 当 $x\\le-6$ 或 $-2<x<3$。", textEn: "$\\dfrac{x^{2}-(x-3)(x+2)}{(x-3)(x+2)}\\le0\\Rightarrow\\dfrac{x+6}{(x-3)(x+2)}\\le0$. Critical points $-6,-2,3$; a sign chart gives $x\\le-6$ or $-2<x<3$." },
    { label: "交集", labelEn: "Intersect", text: "与 $1\\le x\\le5$ 取交集：$1\\le x<3$。", textEn: "Intersecting with $1\\le x\\le5$: $1\\le x<3$." }
  ]
});

Q.push({
  no: 17, label: "2", page: 5, section: "p2", status: "checked", marks: "4%",
  topic: "trig-max-min", topicZh: "三角函数最值", topicEn: "Max/min of a trig expression",
  en: "Find the maximum and minimum values of $y=2\\sin(30^{\\circ}+x)-2\\cos x-5$.",
  zh: "求 $y=2\\sin(30^{\\circ}+x)-2\\cos x-5$ 的最大值与最小值。",
  hint: "先把 $\\sin(30^{\\circ}+x)$ 拆开，$\\cos x$ 的项会互相抵消一部分，剩下的正好是 $R\\sin(x-\\varphi)$ 的形式。",
  hintEn: "Expand $\\sin(30^{\\circ}+x)$; part of the $\\cos x$ cancels, leaving something of the form $R\\sin(x-\\varphi)$.",
  solution: [
    { label: "化简", labelEn: "Simplify", text: "$2\\sin(30^{\\circ}+x)=\\cos x+\\sqrt3\\sin x$，故 $y=\\sqrt3\\sin x-\\cos x-5$。", textEn: "$2\\sin(30^{\\circ}+x)=\\cos x+\\sqrt3\\sin x$, so $y=\\sqrt3\\sin x-\\cos x-5$." },
    { label: "合并", labelEn: "Combine", text: "$\\sqrt3\\sin x-\\cos x=2\\sin(x-30^{\\circ})$，振幅 $2$。", textEn: "$\\sqrt3\\sin x-\\cos x=2\\sin(x-30^{\\circ})$, amplitude $2$." },
    { label: "答案", labelEn: "Answer", text: "最大值 $-5+2=-3$，最小值 $-5-2=-7$。", textEn: "Maximum $-5+2=-3$; minimum $-5-2=-7$." }
  ]
});

Q.push({
  no: 18, label: "3", page: 5, section: "p2", status: "checked", marks: "4%",
  topic: "counting-normal", topicZh: "排列组合与正态分布", topicEn: "Counting and normal distribution",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "2%", en: "9 different picture books and 4 identical notebooks are distributed to 3 students so that each student receives 3 picture books and at least 1 notebook. How many ways are there?", zh: "将 9 本不同的绘本与 4 本相同的笔记本分给 3 名学生，规定每名学生拿到 3 本绘本，以及至少拿到 1 本笔记本。问共有多少种不同的分配方法？" },
    { label: "(b)", marks: "2%", en: "The mass $X$ of a factory's parts is normally distributed with standard deviation $2$ g. If 84.13% of the parts have mass below 52 g, find the mean mass (g).", zh: "某工厂生产的零件质量 $X$ 呈正态分布，其标准差为 $2\\text{ g}$。若已知 84.13% 的零件质量小于 $52\\text{ g}$，求该零件的平均质量（g）。" }
  ],
  hint: "(a) 绘本和笔记本分开算：绘本先按人分堆，笔记本是「相同物品、每人至少 1 个」的整数解个数。(b) $0.8413$ 对应的 $z$ 值是多少？记住 $\\Phi(1)=0.8413$。",
  hintEn: "(a) Treat the two kinds separately: distribute the distinct books by 3, then count positive-integer solutions for 4 identical notebooks. (b) Which $z$ has area $0.8413$? Recall $\\Phi(1)=0.8413$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "绘本：$\\dbinom{9}{3}\\dbinom{6}{3}\\dbinom{3}{3}=1680$。笔记本：$x_{1}+x_{2}+x_{3}=4$ 的正整数解 $\\dbinom{3}{2}=3$。共 $1680\\times3=5040$ 种。", textEn: "Books: $\\dbinom{9}{3}\\dbinom{6}{3}\\dbinom{3}{3}=1680$. Notebooks: positive solutions of $x_{1}+x_{2}+x_{3}=4$, i.e. $\\dbinom{3}{2}=3$. Total $1680\\times3=5040$." },
    { label: "(b)", labelEn: "(b)", text: "$P(X<52)=0.8413\\Rightarrow \\dfrac{52-\\mu}{2}=1\\Rightarrow\\mu=50$ g。", textEn: "$P(X<52)=0.8413\\Rightarrow \\dfrac{52-\\mu}{2}=1\\Rightarrow\\mu=50$ g." }
  ]
});

Q.push({
  no: 19, label: "4", page: 5, section: "p2", status: "checked", marks: "4%",
  topic: "line-circle", topicZh: "直线与圆", topicEn: "Line and circle",
  en: "Show that the line $y=x+2$ meets the circle $x^{2}+y^{2}+2y-8=0$ at two points $A$ and $B$, and find $|AB|$.",
  zh: "证明直线 $y=x+2$ 与圆 $x^{2}+y^{2}+2y-8=0$ 交于 $A,B$ 两个点，并求 $|AB|$。",
  hint: "代入消元后得到关于 $x$ 的二次方程，判别式 $>0$ 即「交于两点」；两点坐标之差就是弦长的两个分量。",
  hintEn: "Substituting gives a quadratic in $x$; $\\Delta>0$ proves two intersections, and the coordinate differences give the chord length.",
  solution: [
    { label: "代入", labelEn: "Substitute", text: "$x^{2}+(x+2)^{2}+2(x+2)-8=0\\Rightarrow 2x^{2}+6x=0\\Rightarrow 2x(x+3)=0$，两个根 $x=0,-3$，$\\Delta>0$，故有两个交点。", textEn: "$x^{2}+(x+2)^{2}+2(x+2)-8=0\\Rightarrow 2x(x+3)=0$, giving $x=0,-3$; two distinct roots, so two intersections." },
    { label: "求长", labelEn: "Length", text: "$A(0,2)$，$B(-3,-1)$，$|AB|=\\sqrt{3^{2}+3^{2}}=3\\sqrt2$。", textEn: "$A(0,2)$, $B(-3,-1)$, so $|AB|=\\sqrt{9+9}=3\\sqrt2$." }
  ]
});

Q.push({
  no: 20, label: "5", page: 5, section: "p2", status: "checked", marks: "4%",
  topic: "continuity", topicZh: "连续性", topicEn: "Continuity",
  en: "Given $f(x)=\\begin{cases}\\dfrac{x^{2}+x-12}{x-3}, & x\\ne3\\\\ 2x-a, & x=3\\end{cases}$ is continuous at $x=3$, find the real number $a$.",
  zh: "已知函数 $f(x)=\\begin{cases}\\dfrac{x^{2}+x-12}{x-3}, & x\\ne3\\\\ 2x-a, & x=3\\end{cases}$ 在 $x=3$ 处连续，求实数 $a$ 的值。",
  hint: "连续就是「极限 = 函数值」：先化简分式求极限，再与 $2x-a$ 在 $x=3$ 的值相等。",
  hintEn: "Continuity means limit = value: factor the quotient, take its limit, and equate to $2x-a$ at $x=3$.",
  solution: [
    { label: "化简", labelEn: "Factor", text: "$\\dfrac{(x+4)(x-3)}{x-3}=x+4\\to7\\ (x\\to3)$。", textEn: "$\\dfrac{(x+4)(x-3)}{x-3}=x+4\\to7$ as $x\\to3$." },
    { label: "答案", labelEn: "Answer", text: "$2(3)-a=7\\Rightarrow a=-1$。", textEn: "$2(3)-a=7\\Rightarrow a=-1$." }
  ]
});

Q.push({
  no: 21, label: "6", page: 5, section: "p2", status: "checked", marks: "6%",
  topic: "complex-matrix", topicZh: "立方虚根与矩阵", topicEn: "Cube root of unity and matrices",
  en: "Let $\\omega=-\\dfrac{1}{2}+\\dfrac{\\sqrt3}{2}i$ be a cube root of unity with $\\omega^{3}=1$, and define $C=\\begin{pmatrix}1&\\omega\\\\ \\omega^{2}&1\\end{pmatrix}$.",
  zh: "设 $\\omega=-\\dfrac{1}{2}+\\dfrac{\\sqrt3}{2}i$ 为 $1$ 的立方虚根，满足 $\\omega^{3}=1$。定义 $2\\times2$ 矩阵 $C=\\begin{pmatrix}1&\\omega\\\\ \\omega^{2}&1\\end{pmatrix}$。",
  parts: [
    { label: "(a)", marks: "2%", en: "Compute $C^{2}$, and express the simplified answer in terms of $C$.", zh: "计算 $C^{2}$，化简后答案以 $C$ 表示。" },
    { label: "(b)", marks: "4%", en: "Use mathematical induction to prove that $C^{n}=2^{n-1}C$ for all positive integers $n$.", zh: "运用数学归纳法证明对所有正整数 $n$，$C^{n}=2^{n-1}C$。" }
  ],
  hint: "关键恒等式：$1+\\omega^{3}=2$、$\\omega+\\omega=2\\omega$，以及 $\\omega^{3}=1$、$\\omega^{4}=\\omega$。归纳那一步用 $C^{k+1}=C^{k}\\cdot C$，再把 $C^{2}=2C$ 代进去。",
  hintEn: "Use $1+\\omega^{3}=2$, $\\omega^{3}=1$, $\\omega^{4}=\\omega$. In the induction step write $C^{k+1}=C^{k}C$ and substitute $C^{2}=2C$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$C^{2}=\\begin{pmatrix}1+\\omega^{3}&\\omega+\\omega\\\\ \\omega^{2}+\\omega^{2}&\\omega^{3}+1\\end{pmatrix}=\\begin{pmatrix}2&2\\omega\\\\ 2\\omega^{2}&2\\end{pmatrix}=2C$。", textEn: "$C^{2}=\\begin{pmatrix}2&2\\omega\\\\ 2\\omega^{2}&2\\end{pmatrix}=2C$." },
    { label: "(b) 奠基", labelEn: "(b) Base", text: "$n=1$：$C^{1}=2^{0}C=C$，成立。", textEn: "$n=1$: $C^{1}=2^{0}C=C$." },
    { label: "(b) 递推", labelEn: "(b) Step", text: "设 $C^{k}=2^{k-1}C$，则 $C^{k+1}=C^{k}C=2^{k-1}C^{2}=2^{k-1}\\cdot2C=2^{k}C$，故对一切正整数成立。", textEn: "Assume $C^{k}=2^{k-1}C$; then $C^{k+1}=C^{k}C=2^{k-1}C^{2}=2^{k}C$." }
  ]
});

Q.push({
  no: 22, label: "7", page: 5, section: "p2", status: "checked", marks: "6%",
  topic: "bearing-trig-equation", topicZh: "方位角与三角方程", topicEn: "Bearings and trig equations",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "3%", en: "From $A$, a building $B$ lies on a bearing of $30^{\\circ}$ and a building $C$ on a bearing of $15^{\\circ}$. After walking $300$ m north to $D$, $B$ is due east of $D$ and $C$ lies on a bearing of $150^{\\circ}$ from $D$. Find the distance $AC$ in metres (2 decimal places).", zh: "某人在点 $A$ 处见建筑物 $B$ 在其方位角 $30^{\\circ}$，另有一建筑物 $C$ 在其方位角 $15^{\\circ}$。某人向北前进 $300\\text{ m}$ 至点 $D$，发现建筑物 $B$ 在其东边，而建筑物 $C$ 在其方位角 $150^{\\circ}$。求点 $A$ 与建筑物 $C$ 的距离（m）。（答案保留小数二位）" },
    { label: "(b)", marks: "3%", en: "Solve the equation $\\cos 5x=\\sin 3x$.", zh: "解方程式 $\\cos 5x=\\sin 3x$。" }
  ],
  hint: "(a) 画图，把方位角换成与正北的夹角；$B$ 在 $D$ 的正东，说明 $B$ 的 $y$ 坐标就是 $300$。(b) 化成同名函数：$\\cos 5x=\\sin(90^{\\circ}-5x)=\\sin3x$，两族解 $\\alpha=\\beta$ 与 $\\alpha=180^{\\circ}-\\beta$。",
  hintEn: "(a) Sketch it and convert bearings to angles from north; $B$ due east of $D$ means $B$ has $y=300$. (b) Turn it into one function: $\\cos 5x=\\sin(90^{\\circ}-5x)=\\sin 3x$, giving two families of solutions.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "设 $A$ 为原点、北为 $y$ 轴。$B=(0.5t,0.866t)$ 且 $y_B=300\\Rightarrow t=346.41$，$B=(173.2,300)$。$C$ 在 $A$ 的方位 $15^{\\circ}$：$C=(0.2588s,0.9659s)$；又在 $D(0,300)$ 的方位 $150^{\\circ}$：$C=(0.5u,300-0.866u)$。联立得 $s\\approx212.13$，即 $AC\\approx212.13$ m。", textEn: "Put $A$ at the origin with north along $y$. $B$ has $y=300$ on bearing $30^{\\circ}$, so $B=(173.2,300)$. $C$ satisfies bearing $15^{\\circ}$ from $A$ and $150^{\\circ}$ from $D(0,300)$; solving gives $AC\\approx212.13$ m." },
    { label: "(b)", labelEn: "(b)", text: "$5x=360^{\\circ}k\\pm(90^{\\circ}-3x)$。取 $+$：$8x=90^{\\circ}+360^{\\circ}k$，$x=11.25^{\\circ}+45^{\\circ}k$；取 $-$：$2x=-90^{\\circ}+360^{\\circ}k$，$x=-45^{\\circ}+180^{\\circ}k$。", textEn: "$5x=360^{\\circ}k\\pm(90^{\\circ}-3x)$: the $+$ case gives $x=11.25^{\\circ}+45^{\\circ}k$; the $-$ case gives $x=-45^{\\circ}+180^{\\circ}k$." }
  ]
});

Q.push({
  no: 23, label: "8", page: 5, section: "p2", status: "checked", marks: "6%",
  topic: "vectors-3d", topicZh: "空间向量", topicEn: "Vectors in space",
  en: "Given the four points $A(-1,3,5)$, $B(-1,2,1)$, $C(-1,0,-7)$, $D(3,2,-1)$.",
  zh: "已知 $A(-1,3,5)$，$B(-1,2,1)$，$C(-1,0,-7)$，$D(3,2,-1)$ 四点。",
  parts: [
    { label: "(i)", marks: "2.5%", en: "Prove that $A$, $B$, $C$ are collinear;", zh: "证明 $A,B,C$ 三点共线；" },
    { label: "(ii)", marks: "3.5%", en: "find the projection of $\\overrightarrow{AB}$ on $\\overrightarrow{AD}$.", zh: "求向量 $\\overrightarrow{AB}$ 在向量 $\\overrightarrow{AD}$ 方向的投影。" }
  ],
  hint: "共线看两个向量是否成比例（$\\overrightarrow{AC}=k\\overrightarrow{AB}$）。投影分两种写法：标量投影 $\\dfrac{\\vec u\\cdot\\vec v}{|\\vec v|}$，向量投影 $\\dfrac{\\vec u\\cdot\\vec v}{|\\vec v|^{2}}\\vec v$——两个都写最安全。",
  hintEn: "Collinear means the vectors are proportional. For the projection give both forms: scalar $\\dfrac{\\vec u\\cdot\\vec v}{|\\vec v|}$ and vector $\\dfrac{\\vec u\\cdot\\vec v}{|\\vec v|^{2}}\\vec v$.",
  solution: [
    { label: "(i)", labelEn: "(i)", text: "$\\overrightarrow{AB}=(0,-1,-4)$，$\\overrightarrow{AC}=(0,-3,-12)=3\\overrightarrow{AB}$，共点 $A$，故三点共线。", textEn: "$\\overrightarrow{AB}=(0,-1,-4)$ and $\\overrightarrow{AC}=3\\overrightarrow{AB}$, sharing $A$, so collinear." },
    { label: "(ii)", labelEn: "(ii)", text: "$\\overrightarrow{AD}=(4,-1,-6)$，$\\overrightarrow{AB}\\cdot\\overrightarrow{AD}=0+1+24=25$，$|\\overrightarrow{AD}|=\\sqrt{53}$。标量投影 $\\dfrac{25}{\\sqrt{53}}\\approx3.43$；向量投影 $\\dfrac{25}{53}(4,-1,-6)=\\left(\\dfrac{100}{53},-\\dfrac{25}{53},-\\dfrac{150}{53}\\right)$。", textEn: "$\\overrightarrow{AD}=(4,-1,-6)$, dot product $25$, $|\\overrightarrow{AD}|=\\sqrt{53}$. Scalar projection $\\dfrac{25}{\\sqrt{53}}$; vector projection $\\dfrac{25}{53}(4,-1,-6)$." }
  ]
});

Q.push({
  no: 24, label: "9", page: 6, section: "p2", status: "checked", marks: "6%",
  topic: "index-numbers", topicZh: "物价指数", topicEn: "Price index numbers",
  en: "The table gives the 2020 and 2026 prices and weights of three household goods $X$, $Y$, $Z$, with 2020 as the base year: $X$: 25 → 37.5, index $a$, weight 10; $Y$: 40 → $b$, index 150, weight $d$; $Z$: $c$ → 75, index 125, weight 3.",
  zh: "下表为三种生活用品 $X,Y,Z$ 在 2020 年与 2026 年的比价及权数资料，其中 2020 年为基期：$X$：25 → 37.5，价比 $a$，权数 10；$Y$：40 → $b$，价比 150，权数 $d$；$Z$：$c$ → 75，价比 125，权数 3。",
  parts: [
    { label: "(i)", marks: "3%", en: "Find the values of $a$, $b$, $c$;", zh: "求 $a,b,c$ 的值；" },
    { label: "(ii)", marks: "3%", en: "Given the price index of the three goods is 145, find $d$.", zh: "已知三种用品的物价指数是 145，求 $d$ 的值。" }
  ],
  hint: "价比（指数）$=\\dfrac{\\text{2026 价}}{\\text{2020 价}}\\times100$。加权指数 $=\\dfrac{\\sum I\\cdot W}{\\sum W}$，代入后是一个关于 $d$ 的一次方程。",
  hintEn: "Index $=\\dfrac{\\text{2026 price}}{\\text{2020 price}}\\times100$. The weighted index is $\\dfrac{\\sum IW}{\\sum W}$, a linear equation in $d$.",
  solution: [
    { label: "(i)", labelEn: "(i)", text: "$a=\\dfrac{37.5}{25}\\times100=150$；$150=\\dfrac{b}{40}\\times100\\Rightarrow b=60$；$125=\\dfrac{75}{c}\\times100\\Rightarrow c=60$。", textEn: "$a=150$; $150=\\dfrac{b}{40}\\times100\\Rightarrow b=60$; $125=\\dfrac{75}{c}\\times100\\Rightarrow c=60$." },
    { label: "(ii)", labelEn: "(ii)", text: "$\\dfrac{150(10)+150d+125(3)}{10+d+3}=145\\Rightarrow1500+150d+375=145d+1885\\Rightarrow5d=10\\Rightarrow d=2$。", textEn: "$\\dfrac{1500+150d+375}{13+d}=145\\Rightarrow 5d=10\\Rightarrow d=2$." }
  ]
});

Q.push({
  no: 25, label: "10", page: 6, section: "p2", status: "checked", marks: "6%",
  topic: "approximation-integration", topicZh: "微分近似与积分", topicEn: "Linear approximation and integration",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "4%", en: "Use differentials to approximate $\\sqrt{36.2}$, and decide from the concavity of the graph whether the approximation is an over- or under-estimate. (Give the answer as a fraction.)", zh: "利用微分近似值法计算 $\\sqrt{36.2}$ 的近似值，并根据函数图像的凸性判断该近似值是高估还是低估。（答案以分数表示）" },
    { label: "(b)", marks: "2%", en: "Find $\\displaystyle\\int\\sin^{2}3x\\cos^{2}3x\\,dx$.", zh: "求 $\\displaystyle\\int\\sin^{2}3x\\cos^{2}3x\\,dx$。" }
  ],
  hint: "(a) 取 $f(x)=\\sqrt x$，$x=36$，$dx=0.2$；凸性看 $f''(x)=-\\dfrac{1}{4}x^{-3/2}<0$，凹向下 ⇒ 切线在曲线上方 ⇒ 高估。(b) 先用 $\\sin 2\\theta=2\\sin\\theta\\cos\\theta$ 把被积函数降次。",
  hintEn: "(a) Take $f(x)=\\sqrt x$ at $x=36$ with $dx=0.2$; since $f''<0$ the curve is concave down, so the tangent lies above it — an over-estimate. (b) Collapse the product with $\\sin2\\theta=2\\sin\\theta\\cos\\theta$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$f'(x)=\\dfrac{1}{2\\sqrt x}=\\dfrac{1}{12}$，$\\sqrt{36.2}\\approx6+\\dfrac{1}{12}(0.2)=6+\\dfrac{1}{60}=\\dfrac{361}{60}\\approx6.0167$。因 $f''<0$（凹向下），切线在上方，故为高估。", textEn: "$f'(36)=\\dfrac{1}{12}$, so $\\sqrt{36.2}\\approx 6+\\dfrac{0.2}{12}=\\dfrac{361}{60}$. Since $f''<0$, the tangent lies above the curve: an over-estimate." },
    { label: "(b)", labelEn: "(b)", text: "$\\sin^{2}3x\\cos^{2}3x=\\dfrac{1}{4}\\sin^{2}6x=\\dfrac{1}{8}(1-\\cos12x)$，积分得 $\\dfrac{x}{8}-\\dfrac{\\sin12x}{96}+C$。", textEn: "$\\sin^{2}3x\\cos^{2}3x=\\dfrac{1}{4}\\sin^{2}6x=\\dfrac{1}{8}(1-\\cos 12x)$, so the integral is $\\dfrac{x}{8}-\\dfrac{\\sin 12x}{96}+C$." }
  ]
});

Q.push({
  no: 26, label: "11", page: 6, section: "p2", status: "checked", marks: "10%",
  topic: "vectors-remainder", topicZh: "向量与余式定理", topicEn: "Vectors and remainder theorem",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "5%", en: "Given $\\underline{a}=\\begin{pmatrix}x-1\\\\6\\end{pmatrix}$, $\\underline{b}=\\begin{pmatrix}3\\\\y\\end{pmatrix}$. If $\\underline{a}\\perp\\underline{b}$, find the minimum value of $4^{x}+16^{y}$.", zh: "已知向量 $\\underline{a}=\\begin{pmatrix}x-1\\\\6\\end{pmatrix}$，$\\underline{b}=\\begin{pmatrix}3\\\\y\\end{pmatrix}$，若 $\\underline{a}\\perp\\underline{b}$，求 $4^{x}+16^{y}$ 的最小值。" },
    { label: "(b)", marks: "5%", en: "The polynomial $f(x)$ leaves remainder $5-3x$ when divided by $(x-2)^{2}$. Find (i) the remainder when $f(x)$ is divided by $x-2$; (ii) the remainder when $f(x)+3x$ is divided by $x-2$; (iii) $f'(2)$.", zh: "已知多项式 $f(x)$ 被 $(x-2)^{2}$ 除时的余式为 $5-3x$。(i) 求 $f(x)$ 被 $(x-2)$ 除时的余式；(ii) 求 $f(x)+3x$ 被 $(x-2)$ 除时的余式；(iii) 求 $f'(2)$ 的值。" }
  ],
  hint: "(a) 垂直给出 $3(x-1)+6y=0$，即 $x=1-2y$；把 $4^{x}+16^{y}$ 写成 $4^{x}+4^{2y}$，再用 $AM\\ge GM$。(b) 余式定理：除 $x-2$ 的余式就是 $f(2)$；而 $f(x)=(x-2)^{2}Q(x)+5-3x$，求导后令 $x=2$。",
  hintEn: "(a) Perpendicularity gives $x=1-2y$, and $4^{x}+16^{y}=4^{x}+4^{2y}$; then AM–GM. (b) Remainder theorem: dividing by $x-2$ leaves $f(2)$; differentiate $f(x)=(x-2)^{2}Q(x)+5-3x$ and set $x=2$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$3(x-1)+6y=0\\Rightarrow x=1-2y$。令 $t=4^{2y}>0$，$4^{x}+16^{y}=\\dfrac{4}{t}+t\\ge2\\sqrt4=4$，等号当 $t=2$，即 $y=\\dfrac14$、$x=\\dfrac12$，最小值 $4$。", textEn: "$x=1-2y$; writing $t=4^{2y}>0$, $4^{x}+16^{y}=\\dfrac{4}{t}+t\\ge4$, with equality at $t=2$. Minimum $4$." },
    { label: "(b)(i)", labelEn: "(b)(i)", text: "$f(2)=5-6=-1$，余式为 $-1$。", textEn: "$f(2)=5-6=-1$, remainder $-1$." },
    { label: "(b)(ii)", labelEn: "(b)(ii)", text: "$(f+3x)(2)=f(2)+6=5$，余式为 $5$。", textEn: "$(f+3x)(2)=f(2)+6=5$, remainder $5$." },
    { label: "(b)(iii)", labelEn: "(b)(iii)", text: "$f'(x)=2(x-2)Q(x)+(x-2)^{2}Q'(x)-3\\Rightarrow f'(2)=-3$。", textEn: "$f'(x)=2(x-2)Q(x)+(x-2)^{2}Q'(x)-3$, so $f'(2)=-3$." }
  ]
});

Q.push({
  no: 27, label: "12", page: 6, section: "p2", status: "checked", marks: "10%",
  topic: "triangle-hyperbola", topicZh: "解三角形与双曲线", topicEn: "Triangles and hyperbolas",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)(i)", marks: "3%", en: "In $\\triangle ABC$, $a,b,c$ are the three sides and $A=\\dfrac{\\pi}{4}$, $b\\sin\\left(\\dfrac{\\pi}{4}+C\\right)-c\\sin\\left(\\dfrac{\\pi}{4}+B\\right)=a$. Prove that $B-C=\\dfrac{\\pi}{2}$;", zh: "在 $\\triangle ABC$ 中，$a,b,c$ 为其三边长。已知 $A=\\dfrac{\\pi}{4}$，$b\\sin\\left(\\dfrac{\\pi}{4}+C\\right)-c\\sin\\left(\\dfrac{\\pi}{4}+B\\right)=a$，(i) 证 $B-C=\\dfrac{\\pi}{2}$；" },
    { label: "(a)(ii)", marks: "1%", en: "if $a=\\sqrt2$, find the side $b$ (2 decimal places).", zh: "(ii) 若 $a=\\sqrt2$，求边长 $b$。（答案保留至小数二位）" },
    { label: "(b)", marks: "6%", en: "The hyperbola $\\dfrac{x^{2}}{4}-\\dfrac{y^{2}}{12}=1$ has foci $F_{1}$ and $F_{2}$. A point $P$ on the right branch satisfies $\\angle F_{1}PF_{2}=60^{\\circ}$. Find the area of $\\triangle F_{1}PF_{2}$.", zh: "已知双曲线方程 $\\dfrac{x^{2}}{4}-\\dfrac{y^{2}}{12}=1$，其焦点分别为 $F_{1}$ 和 $F_{2}$。双曲线的右支上有一点 $P$ 满足 $\\angle F_{1}PF_{2}=60^{\\circ}$。求 $\\triangle F_{1}PF_{2}$ 的面积。" }
  ],
  hint: "(a) 先用正弦定理把 $a,b,c$ 换成 $\\sin A,\\sin B,\\sin C$，展开 $\\sin\\left(\\dfrac{\\pi}{4}+\\theta\\right)$ 后大部分项会互相抵消，只剩 $\\sin(B-C)$。(b) 双曲线用定义：$|PF_{1}|-|PF_{2}|=2a=4$；再在 $\\triangle F_{1}PF_{2}$ 上用余弦定理，焦距 $2c=8$。",
  hintEn: "(a) Convert to sines by the sine rule and expand $\\sin(\\pi/4+\\theta)$; almost everything cancels, leaving $\\sin(B-C)$. (b) Use $|PF_{1}|-|PF_{2}|=2a=4$ and the cosine rule with focal distance $2c=8$.",
  solution: [
    { label: "(a)(i)", labelEn: "(a)(i)", text: "由正弦定理，$b=2R\\sin B$、$c=2R\\sin C$、$a=2R\\sin A$，约去 $2R$：$\\sin B\\sin\\left(\\dfrac{\\pi}{4}+C\\right)-\\sin C\\sin\\left(\\dfrac{\\pi}{4}+B\\right)=\\sin\\dfrac{\\pi}{4}$。展开得 $\\dfrac{\\sqrt2}{2}(\\sin B\\cos C-\\cos B\\sin C)=\\dfrac{\\sqrt2}{2}$，即 $\\sin(B-C)=1$，故 $B-C=\\dfrac{\\pi}{2}$。", textEn: "By the sine rule divide out $2R$: $\\sin B\\sin(\\pi/4+C)-\\sin C\\sin(\\pi/4+B)=\\sin(\\pi/4)$. Expanding leaves $\\dfrac{\\sqrt2}{2}\\sin(B-C)=\\dfrac{\\sqrt2}{2}$, so $B-C=\\dfrac{\\pi}{2}$." },
    { label: "(a)(ii)", labelEn: "(a)(ii)", text: "$B+C=\\dfrac{3\\pi}{4}$，与 $B-C=\\dfrac{\\pi}{2}$ 解得 $B=\\dfrac{5\\pi}{8}$。$b=\\dfrac{a\\sin B}{\\sin A}=\\dfrac{\\sqrt2\\sin112.5^{\\circ}}{\\sqrt2/2}=2\\sin112.5^{\\circ}\\approx1.85$。", textEn: "$B=\\dfrac{5\\pi}{8}$; $b=\\dfrac{a\\sin B}{\\sin A}=2\\sin 112.5^{\\circ}\\approx1.85$." },
    { label: "(b)", labelEn: "(b)", text: "$a=2$，$b=2\\sqrt3$，$c=4$，故 $F_{1}F_{2}=8$。设 $|PF_{1}|=r_{1}$，$|PF_{2}|=r_{2}$，则 $r_{1}-r_{2}=4$。余弦定理：$64=r_{1}^{2}+r_{2}^{2}-r_{1}r_{2}=(r_{1}-r_{2})^{2}+r_{1}r_{2}=16+r_{1}r_{2}$，得 $r_{1}r_{2}=48$。面积 $=\\dfrac12r_{1}r_{2}\\sin60^{\\circ}=12\\sqrt3$。", textEn: "$a=2$, $b=2\\sqrt3$, $c=4$, so $F_{1}F_{2}=8$. With $r_{1}-r_{2}=4$, the cosine rule gives $64=16+r_{1}r_{2}$, i.e. $r_{1}r_{2}=48$. Area $=\\dfrac12(48)\\sin60^{\\circ}=12\\sqrt3$." }
  ]
});

const data = {
  paper: "2026-hinhua-II",
  section: "",
  note: "2026 年度巴生兴华中学高三毕业考 · 高级数学（II）· 试卷一（15 题选择题）与试卷二（12 题作答题）。原卷为中文命题，英文为本站翻译。",
  questions: Q
};
fs.writeFileSync("data/questions-2026-hinhua-II.json", JSON.stringify(data, null, 2) + "\n");
console.log("questions", Q.length);


