const fs = require("fs");

const Q = [];

/* ================= 试卷一 · 选择题（15 题） ================= */
Q.push({
  no: 1, page: 1, topic: "complex", topicZh: "复数", topicEn: "Complex numbers",
  en: "If $z=\\dfrac{1-i}{1+i}$, then $z^{20}$ equals",
  zh: "设 $z=\\dfrac{1-i}{1+i}$，则 $z^{20}$ 等于",
  options: ["$-1$", "$1$", "$i$", "$-i$"], answer: 1, status: "checked",
  hint: "先把 $z$ 化成 $a+bi$：分母乘 $1-i$ 即可，结果会落在虚轴上。再算 20 次方时用 $i^{4}=1$。",
  hintEn: "Simplify $z$ first by multiplying by $1-i$; it lands on the imaginary axis. Then use $i^{4}=1$ for the 20th power."
});

Q.push({
  no: 2, page: 1, topic: "vectors-parallel", topicZh: "向量平行", topicEn: "Parallel vectors",
  en: "Given $\\underline{a}=\\begin{pmatrix}k\\\\2\\end{pmatrix}$, $\\underline{b}=\\begin{pmatrix}-1\\\\4\\end{pmatrix}$. If $\\underline{a}\\parallel\\underline{b}$, then $k=$",
  zh: "已知向量 $\\underline{a}=\\begin{pmatrix}k\\\\2\\end{pmatrix}$，$\\underline{b}=\\begin{pmatrix}-1\\\\4\\end{pmatrix}$，若 $\\underline{a}\\parallel\\underline{b}$，则 $k=$",
  options: ["$0.5$", "$2$", "$-2$", "$-0.5$"], answer: 3, status: "checked",
  hint: "平行就是两个分量成同一比例：$\\dfrac{k}{-1}=\\dfrac{2}{4}$。",
  hintEn: "Parallel means the components share one ratio: $\\dfrac{k}{-1}=\\dfrac{2}{4}$."
});

Q.push({
  no: 3, page: 1, topic: "polar", topicZh: "极坐标", topicEn: "Polar coordinates",
  en: "The polar coordinates $(r,\\theta)$, $\\theta\\in(0,2\\pi)$, of the point $(-1,-1)$ are",
  zh: "点 $(-1,-1)$ 对应的极坐标 $(r,\\theta)$（$\\theta\\in(0,2\\pi)$）为",
  options: [
    "$\\left(\\sqrt2,\\ -\\dfrac{5\\pi}{4}\\right)$",
    "$\\left(\\sqrt2,\\ \\dfrac{3\\pi}{4}\\right)$",
    "$\\left(\\sqrt2,\\ \\dfrac{5\\pi}{4}\\right)$",
    "$\\left(\\sqrt2,\\ \\dfrac{7\\pi}{4}\\right)$"
  ],
  answer: 2, status: "checked",
  hint: "先看象限：第三象限，所以 $\\theta$ 在 $\\pi$ 与 $\\dfrac{3\\pi}{2}$ 之间。$(-1,-1)$ 与 $45^{\\circ}$ 的等分线正好相差 $\\pi$。",
  hintEn: "Third quadrant, so $\\theta$ lies between $\\pi$ and $\\dfrac{3\\pi}{2}$: it is $\\pi$ plus $\\dfrac{\\pi}{4}$."
});

Q.push({
  no: 4, page: 1, topic: "translation-axes", topicZh: "坐标轴平移", topicEn: "Translation of axes",
  en: "Translating the origin to $(h,k)$ turns the curve $y^{2}=4x$ into $(y'+1)^{2}=4(x'-2)$. Then $(h,k)=$",
  zh: "将轴平移使原点变为 $(h,k)$，曲线 $y^{2}=4x$ 变为 $(y'+1)^{2}=4(x'-2)$，则 $(h,k)=$",
  options: ["$(2,-1)$", "$(-2,1)$", "$(1,-2)$", "$(-1,2)$"], answer: 1, status: "checked",
  hint: "代换关系是 $x=x'+h$、$y=y'+k$。把新方程里的 $+1$、$-2$ 对照这两个式子就知道 $h,k$ 的正负号——这里最容易写反。",
  hintEn: "Substitute $x=x'+h$, $y=y'+k$ into $y^{2}=4x$ and compare with the given form; the signs of $h,k$ are where most slips happen."
});

Q.push({
  no: 5, page: 1, topic: "chain-rule", topicZh: "链式法则", topicEn: "Chain rule",
  en: "If $y=\\cos\\left(e^{x}\\right)$, then $\\dfrac{dy}{dx}=$",
  zh: "设 $y=\\cos\\left(e^{x}\\right)$，则 $\\dfrac{dy}{dx}=$",
  options: ["$-e^{x}\\sin\\left(e^{x}\\right)$", "$e^{x}\\sin\\left(e^{x}\\right)$", "$-\\sin\\left(e^{x}\\right)$", "$-e^{x}\\cos\\left(e^{x}\\right)$"],
  answer: 0, status: "checked",
  hint: "两层：外层 $\\cos$ 求导出 $-\\sin$，内层 $e^{x}$ 求导还是 $e^{x}$，两个都要乘上。",
  hintEn: "Two layers: the derivative of $\\cos$ gives $-\\sin$, and the inner $e^{x}$ contributes $e^{x}$."
});

Q.push({
  no: 6, page: 1, topic: "derivative-definition", topicZh: "导数定义", topicEn: "Definition of the derivative",
  en: "If $y'(a)=2$, then $\\displaystyle\\lim_{h\\to0}\\frac{f(a+2h)-f(a)}{h}=$",
  zh: "若 $y'(a)=2$，则 $\\displaystyle\\lim_{h\\to0}\\frac{f(a+2h)-f(a)}{h}=$",
  options: ["$4$", "$2$", "$1$", "$0$"], answer: 0, status: "checked",
  hint: "把 $2h$ 看成新的增量：$\\dfrac{f(a+2h)-f(a)}{2h}\\to f'(a)$，但分母还差一个因子 $2$。",
  hintEn: "Treat $2h$ as the increment: the quotient over $2h$ tends to $f'(a)$, and the extra factor $2$ has to be accounted for."
});

Q.push({
  no: 7, page: 1, topic: "integration-by-parts", topicZh: "分部积分", topicEn: "Integration by parts",
  en: "$\\displaystyle\\int\\ln x\\,dx=$",
  zh: "$\\displaystyle\\int\\ln x\\,dx=$",
  options: ["$x\\ln x-x+C$", "$x\\ln x+C$", "$\\dfrac{1}{x}+C$", "$\\dfrac{x^{2}}{2}+C$"],
  answer: 0, status: "checked",
  hint: "分部积分，取 $u=\\ln x$、$dv=dx$；也可以用「求导验证法」直接对四个选项求导筛。",
  hintEn: "Integrate by parts with $u=\\ln x$, $dv=dx$ — or differentiate the four options and see which gives $\\ln x$."
});

Q.push({
  no: 8, page: 1, topic: "area-between", topicZh: "面积", topicEn: "Area between curves",
  en: "The area of the region enclosed by $y=x^{2}$ and $y=x$ in the first quadrant is",
  zh: "曲线 $y=x^{2}$ 与 $y=x$ 在第一象限围成的面积为",
  options: ["$1/6$", "$1/3$", "$1/2$", "$1$"], answer: 0, status: "checked",
  hint: "先求交点（$0$ 与 $1$），在这段上 $x>x^{2}$，所以是 $\\displaystyle\\int_{0}^{1}(x-x^{2})dx$。",
  hintEn: "Intersections at $0$ and $1$, with $x>x^{2}$ there, so integrate $x-x^{2}$."
});

Q.push({
  no: 9, page: 1, topic: "ode-separable", topicZh: "可分离变量微分方程", topicEn: "Separable differential equation",
  en: "The general solution of $\\dfrac{dy}{dx}=\\dfrac{x}{y}$ is",
  zh: "微分方程 $\\dfrac{dy}{dx}=\\dfrac{x}{y}$ 的通解是",
  options: ["$y^{2}-x^{2}=C$", "$y=x+C$", "$y=Cx$", "$y^{2}+x^{2}=C$"],
  answer: 0, status: "checked",
  hint: "分离变量：$y\\,dy=x\\,dx$，两边积分后把常数写成一个即可；注意 $y^{2}-x^{2}$ 与 $x^{2}-y^{2}$ 只差符号，都属于同一族。",
  hintEn: "Separate: $y\\,dy=x\\,dx$, then integrate. Note $y^{2}-x^{2}=C$ and $x^{2}-y^{2}=C$ are the same family up to sign."
});

Q.push({
  no: 10, page: 1, topic: "ode-solution", topicZh: "微分方程的解", topicEn: "Solutions of a differential equation",
  en: "Which function satisfies $y'=-y$?",
  zh: "满足 $y'=-y$ 的函数是",
  options: ["$\\cos x$", "$e^{x}$", "$x^{2}$", "$\\ln x$"],
  answer: null, status: "needs-review",
  issue: "按 $y'=-y$，通解是 $y=Ce^{-x}$，四个选项都不满足：$e^{x}$ 满足的是 $y'=y$，$\\cos x$ 满足的是 $y''=-y$。原卷疑有笔误（可能漏了负号或写成了二阶导），待核对。",
  issueEn: "For $y'=-y$ the general solution is $y=Ce^{-x}$, which is not offered: $e^{x}$ solves $y'=y$ and $\\cos x$ solves $y''=-y$. The question looks misprinted — worth checking the paper.",
  hint: "逐个代进去验：$e^{x}$ 求导还是 $e^{x}$（符号不对），$\\cos x$ 求导是 $-\\sin x$（函数都变了）。四个都不对时，说明题目本身有问题。",
  hintEn: "Test each one: $e^{x}$ differentiates to itself (wrong sign) and $\\cos x$ to $-\\sin x$ (a different function). If none works, the question itself is off."
});

Q.push({
  no: 11, page: 1, topic: "ftc", topicZh: "变上限积分求导", topicEn: "Differentiating an integral",
  en: "$\\dfrac{d}{dx}\\displaystyle\\int_{1}^{x^{2}}\\sin t\\,dt=$",
  zh: "$\\dfrac{d}{dx}\\displaystyle\\int_{1}^{x^{2}}\\sin t\\,dt=$",
  options: ["$2x\\sin\\left(x^{2}\\right)$", "$\\sin\\left(x^{2}\\right)$", "$\\cos\\left(x^{2}\\right)$", "$2x\\cos\\left(x^{2}\\right)$"],
  answer: 0, status: "checked",
  hint: "上限是 $x^{2}$ 不是 $x$，所以除了代进去，还要乘上限的导数 $2x$——这正是最容易漏的一步。",
  hintEn: "The upper limit is $x^{2}$, so besides substituting you must multiply by its derivative $2x$."
});

Q.push({
  no: 12, page: 1, topic: "probability", topicZh: "概率", topicEn: "Probability",
  en: "Two different numbers are picked at random from $1,2,3,4,5$. The probability that their product is even is",
  zh: "从数字 $1,2,3,4,5$ 中随机取两个不同的数，其积为偶数的概率是",
  options: ["$0.7$", "$0.3$", "$0.5$", "$0.6$"], answer: 0, status: "checked",
  hint: "积是奇数只有一种情况：两个都是奇数。算这个的反面比直接数偶数情形快得多。",
  hintEn: "The product is odd only when both numbers are odd — count that complement instead.",
  alt: { title: "反面算", titleEn: "Complement", body: "奇×奇才得奇：奇数有 $1,3,5$，共 $\\dbinom32=3$ 种；总数十 $\\dbinom52=10$。故所求 $1-\\dfrac{3}{10}=0.7$。", bodyEn: "Only odd×odd is odd: $\\dbinom32=3$ of $\\dbinom52=10$, so the answer is $1-0.3=0.7$." }
});

Q.push({
  no: 13, page: 2, topic: "ellipse", topicZh: "椭圆", topicEn: "Ellipse",
  en: "An ellipse has foci $F_{1}(0,-2)$ and $F_{2}(0,2)$, and standard equation $\\dfrac{x^{2}}{a^{2}}+\\dfrac{y^{2}}{b^{2}}=1$ with $a>0$, $b>0$. Which statements are correct? I. $a>b$; II. The equation of the ellipse cannot be determined uniquely; III. For any point $P$ on the ellipse, $|PF_{1}|+|PF_{2}|=4$.",
  zh: "一椭圆的焦点落在 $F_{1}(0,-2)$ 及 $F_{2}(0,2)$，其标准方程式为 $\\dfrac{x^{2}}{a^{2}}+\\dfrac{y^{2}}{b^{2}}=1$，其中 $a>0$，$b>0$。以下关于椭圆的叙述，哪几个是正确的？ I. $a>b$；II. 我们无法唯一确定椭圆的方程式；III. 若 $P$ 为椭圆上一点，则 $|PF_{1}|+|PF_{2}|=4$。",
  options: ["I", "II", "I, III", "II, III"], answer: 1, status: "checked",
  hint: "焦点在 $y$ 轴上，说明长轴是 $y$ 方向，因此 $b$ 才大于 $a$。另外 $|PF_{1}|+|PF_{2}|$ 等于长轴全长 $2b$，而 $4$ 是焦距 $2c$，两者不是一回事。",
  hintEn: "Foci on the $y$-axis means the major axis is vertical, so $b>a$. Also $|PF_{1}|+|PF_{2}|=2b$, while $4=2c$ is the focal distance — not the same thing."
});

Q.push({
  no: 14, page: 2, topic: "conditional-probability", topicZh: "条件概率", topicEn: "Conditional probability",
  en: "Given $P(A)=0.4$, $P(B)=0.5$, and $A$, $B$ are mutually exclusive, then $P(A\\mid B)=$",
  zh: "已知 $P(A)=0.4$，$P(B)=0.5$，且 $A$、$B$ 互斥，则 $P(A\\mid B)=$",
  options: ["$0$", "$0.8$", "$0.2$", "$0.9$"], answer: 0, status: "checked",
  hint: "互斥 ⇒ $P(A\\cap B)=0$。条件概率的分母 $P(B)$ 不为零，所以分子为零就够判定了，别把 $P(A)$、$P(B)$ 拿去相乘。",
  hintEn: "Mutually exclusive means $P(A\\cap B)=0$, and $P(B)\\ne0$, so the conditional probability is $0$."
});

Q.push({
  no: 15, page: 2, topic: "parametric", topicZh: "参数方程求导", topicEn: "Derivatives of parametric curves",
  en: "Given $x=t^{2}$, $y=2t$, then $\\dfrac{dy}{dx}=$",
  zh: "已知 $x=t^{2}$，$y=2t$，则 $\\dfrac{dy}{dx}=$",
  options: ["$\\dfrac{1}{t}$", "$t$", "$\\dfrac{2}{t}$", "$2t$"], answer: 0, status: "checked",
  hint: "$\\dfrac{dy}{dx}=\\dfrac{dy/dt}{dx/dt}$，上下各自对 $t$ 求导再相除，不要直接把 $y$ 除以 $x$。",
  hintEn: "$\\dfrac{dy}{dx}=\\dfrac{dy/dt}{dx/dt}$ — differentiate each with respect to $t$ and divide."
});

/* ================= 试卷二 · 作答题（12 题，全必答） ================= */
Q.push({
  no: 16, label: "1", page: 3, section: "p2", status: "checked", marks: "4%",
  topic: "integration-by-parts", topicZh: "定积分与分部积分", topicEn: "Definite integral by parts",
  en: "Given $f(x)=xe^{2x}$, evaluate the definite integral $\\displaystyle\\int_{0}^{1}f(x)\\,dx$.",
  zh: "已知 $f(x)=xe^{2x}$，计算定积分 $\\displaystyle\\int_{0}^{1}f(x)\\,dx$。",
  hint: "分部积分，取 $u=x$（求导后消失）、$dv=e^{2x}dx$。第二个积分只剩 $e^{2x}$，很快就能算完。",
  hintEn: "Integrate by parts with $u=x$ and $dv=e^{2x}dx$; the remaining integral is a plain exponential.",
  solution: [
    { label: "分部积分", labelEn: "By parts", text: "$\\displaystyle\\int_{0}^{1}xe^{2x}dx=\\left[\\dfrac{xe^{2x}}{2}\\right]_{0}^{1}-\\dfrac12\\int_{0}^{1}e^{2x}dx=\\dfrac{e^{2}}{2}-\\dfrac{e^{2}-1}{4}$。", textEn: "$\\dfrac{e^{2}}{2}-\\dfrac{e^{2}-1}{4}$ after integrating by parts." },
    { label: "答案", labelEn: "Answer", text: "$=\\dfrac{e^{2}+1}{4}\\approx2.097$。", textEn: "$\\dfrac{e^{2}+1}{4}\\approx2.097$." }
  ]
});

Q.push({
  no: 17, label: "2", page: 3, section: "p2", status: "checked", marks: "4%",
  topic: "cross-product", topicZh: "外积", topicEn: "Cross product",
  en: "Given the vectors $\\underline{u}=(1,2,0)$ and $\\underline{v}=(0,1,a)$, compute their cross product, and find $a$ when its magnitude is $\\sqrt5$.",
  zh: "已知向量 $\\underline{u}=(1,2,0)$、$\\underline{v}=(0,1,a)$，计算它们的外积，并求当其大小为 $\\sqrt5$ 时 $a$ 的值。",
  hint: "外积按行列式展开：第一分量配 $\\underline{i}$。算完大小平方，别忘了 $a$ 有正负两个解。",
  hintEn: "Expand the determinant form; after squaring the magnitude remember $a$ has two signs.",
  solution: [
    { label: "外积", labelEn: "Cross product", text: "$\\underline{u}\\times\\underline{v}=(2a,\\,-a,\\,1)$。", textEn: "$\\underline{u}\\times\\underline{v}=(2a,-a,1)$." },
    { label: "求 a", labelEn: "Find a", text: "$|\\underline{u}\\times\\underline{v}|^{2}=5a^{2}+1=5\\Rightarrow a=\\pm\\dfrac{2}{\\sqrt5}\\approx\\pm0.894$。", textEn: "$5a^{2}+1=5$, so $a=\\pm\\dfrac{2}{\\sqrt5}\\approx\\pm0.894$." }
  ]
});

Q.push({
  no: 18, label: "3", page: 3, section: "p2", status: "checked", marks: "4%",
  topic: "inequalities", topicZh: "不等式证明", topicEn: "Proving inequalities",
  en: "If $a$, $b$, $c$ are positive and pairwise distinct, prove that (a) $a^{2}+b^{2}+c^{2}>ab+bc+ca$; (b) $2\\left(a^{3}+b^{3}+c^{3}\\right)>a^{2}b+a^{2}c+b^{2}c+b^{2}a+c^{2}a+c^{2}b$.",
  zh: "如果 $a$、$b$、$c$ 都是正数，且互不相等，试证 (a) $a^{2}+b^{2}+c^{2}>ab+bc+ca$；(b) $2\\left(a^{3}+b^{3}+c^{3}\\right)>a^{2}b+a^{2}c+b^{2}c+b^{2}a+c^{2}a+c^{2}b$。",
  hint: "(a) 把右边移到左边再乘 $2$，正好是三个平方和。(b) 同法：把差写成 $\\sum(a-b)^{2}(a+b)$，每个括号都正，又因为三数互不相等，和一定严格大于 $0$。",
  hintEn: "(a) Move everything to one side and double it: you get a sum of three squares. (b) The difference is $\\sum(a-b)^{2}(a+b)$, positive term by term.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$a^{2}+b^{2}+c^{2}-ab-bc-ca=\\dfrac12\\left[(a-b)^{2}+(b-c)^{2}+(c-a)^{2}\\right]>0$（互不相等，故不全为零）。", textEn: "$\\dfrac12\\left[(a-b)^{2}+(b-c)^{2}+(c-a)^{2}\\right]>0$ since the numbers are distinct." },
    { label: "(b)", labelEn: "(b)", text: "$2\\sum a^{3}-\\sum_{sym}a^{2}b=\\sum_{cyc}(a-b)^{2}(a+b)>0$，各项非负且因互不相等而至少一项严格为正。", textEn: "$2\\sum a^{3}-\\sum_{sym}a^{2}b=\\sum(a-b)^{2}(a+b)>0$, since $a+b>0$." }
  ]
});

Q.push({
  no: 19, label: "4", page: 3, section: "p2", status: "checked", marks: "4%",
  topic: "approximation", topicZh: "微分近似", topicEn: "Linear approximation",
  en: "Use differentials to approximate $\\sqrt{24.9}$, correct to 2 decimal places.",
  zh: "试以微分法，求 $\\sqrt{24.9}$ 的近似值，准确至小数二位。",
  hint: "取「好算的点」$x=25$（$\\sqrt{25}=5$），令 $dx=-0.1$，用 $f(x+dx)\\approx f(x)+f'(x)dx$。",
  hintEn: "Take the convenient point $x=25$ with $dx=-0.1$ and use $f(x+dx)\\approx f(x)+f'(x)dx$.",
  solution: [
    { label: "代入", labelEn: "Substitute", text: "$f'(x)=\\dfrac{1}{2\\sqrt x}$，$f'(25)=\\dfrac{1}{10}=0.1$。", textEn: "$f'(25)=\\dfrac1{10}$." },
    { label: "答案", labelEn: "Answer", text: "$\\sqrt{24.9}\\approx5+0.1(-0.1)=4.99$。", textEn: "$\\sqrt{24.9}\\approx5-0.01=4.99$." }
  ]
});

Q.push({
  no: 20, label: "5", page: 3, section: "p2", status: "checked", marks: "4%",
  topic: "exponential-decay", topicZh: "指数衰减", topicEn: "Exponential decay",
  en: "The half-life of radium is about 1600 years. If there is 0.2 kg of radium now, find the mass remaining after 100 years (to 0.01 kg).",
  zh: "镭的半衰期约为 1600 年，现有 0.2 公斤镭，求 100 年后镭的剩余质量（准至 0.01 公斤）。",
  hint: "半衰期模型 $m=m_{0}\\left(\\dfrac12\\right)^{t/1600}$，指数是 $\\dfrac{100}{1600}$，不是 $\\dfrac{1600}{100}$。",
  hintEn: "Use $m=m_{0}\\left(\\tfrac12\\right)^{t/1600}$ with the exponent $\\dfrac{100}{1600}$.",
  solution: [
    { label: "列式", labelEn: "Model", text: "$m=0.2\\left(\\dfrac12\\right)^{100/1600}=0.2\\cdot2^{-0.0625}$。", textEn: "$m=0.2\\cdot2^{-0.0625}$." },
    { label: "答案", labelEn: "Answer", text: "$=0.2\\times0.95760\\approx0.19$ kg。", textEn: "$\\approx0.19$ kg." }
  ]
});

Q.push({
  no: 21, label: "6", page: 3, section: "p2", status: "checked", marks: "6%",
  topic: "trig-integral", topicZh: "三角积分", topicEn: "Trigonometric integral",
  en: "Find the indefinite integral $\\displaystyle\\int\\left(\\sin^{3}x\\cos^{4}x\\right)dx$.",
  zh: "计算不定积分 $\\displaystyle\\int\\left(\\sin^{3}x\\cos^{4}x\\right)dx$。",
  hint: "把 $\\sin^{3}x$ 拆成 $\\sin x\\cdot\\sin^{2}x$，用 $\\sin^{2}x=1-\\cos^{2}x$ 全部换成 $\\cos x$，再令 $u=\\cos x$（$du=-\\sin x\\,dx$，注意负号）。",
  hintEn: "Split $\\sin^{3}x=\\sin x\\,(1-\\cos^{2}x)$ and substitute $u=\\cos x$, minding the minus sign from $du$.",
  solution: [
    { label: "换元", labelEn: "Substitute", text: "$\\displaystyle\\int(1-\\cos^{2}x)\\cos^{4}x\\sin x\\,dx=-\\int(u^{4}-u^{6})\\,du$。", textEn: "With $u=\\cos x$: $-\\int(u^{4}-u^{6})du$." },
    { label: "答案", labelEn: "Answer", text: "$=\\dfrac{\\cos^{7}x}{7}-\\dfrac{\\cos^{5}x}{5}+C$。", textEn: "$\\dfrac{\\cos^{7}x}{7}-\\dfrac{\\cos^{5}x}{5}+C$." }
  ]
});

Q.push({
  no: 22, label: "7", page: 3, section: "p2", status: "checked", marks: "6%",
  topic: "induction-telescoping", topicZh: "数学归纳与连乘", topicEn: "Induction and telescoping products",
  en: "(a) Prove that $\\left(1+\\dfrac31\\right)\\left(1+\\dfrac54\\right)\\left(1+\\dfrac79\\right)\\cdots\\left(1+\\dfrac{2n+1}{n^{2}}\\right)=(n+1)^{2}$, $n\\in N$. (b) Hence, or otherwise, find the value of $\\left(1+\\dfrac{11}{25}\\right)\\left(1+\\dfrac{13}{36}\\right)\\left(1+\\dfrac{15}{49}\\right)\\cdots\\left(1+\\dfrac{51}{625}\\right)$.",
  zh: "(a) 证明 $\\left(1+\\dfrac31\\right)\\left(1+\\dfrac54\\right)\\left(1+\\dfrac79\\right)\\cdots\\left(1+\\dfrac{2n+1}{n^{2}}\\right)=(n+1)^{2}$，$n\\in N$。(b) 据此，或用其它方法，求 $\\left(1+\\dfrac{11}{25}\\right)\\left(1+\\dfrac{13}{36}\\right)\\left(1+\\dfrac{15}{49}\\right)\\cdots\\left(1+\\dfrac{51}{625}\\right)$ 的值。",
  hint: "$1+\\dfrac{2k+1}{k^{2}}=\\dfrac{(k+1)^{2}}{k^{2}}$，于是连乘是一条「链条」，分母与下一项分子逐个抵消。(b) 认出分母是 $5^{2},6^{2},\\dots,25^{2}$，首项对应 $k=5$。",
  hintEn: "$1+\\dfrac{2k+1}{k^{2}}=\\dfrac{(k+1)^{2}}{k^{2}}$, so the product telescopes. In (b) the denominators are $5^{2}$ to $25^{2}$, so it starts at $k=5$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$1+\\dfrac{2k+1}{k^{2}}=\\dfrac{k^{2}+2k+1}{k^{2}}=\\dfrac{(k+1)^{2}}{k^{2}}$，故连乘 $=\\dfrac{2^{2}}{1^{2}}\\cdot\\dfrac{3^{2}}{2^{2}}\\cdots\\dfrac{(n+1)^{2}}{n^{2}}=(n+1)^{2}$（也可用归纳法写清奠基与递推）。", textEn: "Each factor is $\\dfrac{(k+1)^{2}}{k^{2}}$, so the product collapses to $(n+1)^{2}$." },
    { label: "(b)", labelEn: "(b)", text: "$k$ 从 $5$ 到 $25$：$=\\dfrac{26^{2}}{5^{2}}=\\dfrac{676}{25}=27.04$。", textEn: "$k=5$ to $25$ gives $\\dfrac{26^{2}}{5^{2}}=27.04$." }
  ]
});

Q.push({
  no: 23, label: "8", page: 3, section: "p2", status: "checked", marks: "6%",
  topic: "continuity", topicZh: "极限与连续", topicEn: "Limits and continuity",
  en: "Discuss whether $f(x)=\\begin{cases}\\dfrac{x^{2}-4}{x+2},&x\\ne-2\\\\ -4,&x=-2\\end{cases}$ has a limit at $x=-2$, and decide whether it is continuous there.",
  zh: "讨论分段函数 $f(x)=\\begin{cases}\\dfrac{x^{2}-4}{x+2},&x\\ne-2\\\\ -4,&x=-2\\end{cases}$ 在 $x=-2$ 处的极限是否存在，并判断是否连续。",
  hint: "先因式分解约掉 $x+2$（$x\\ne-2$ 允许约），再看极限值是否等于函数值。",
  hintEn: "Factor and cancel $x+2$ for $x\\ne-2$, then compare the limit with the given value.",
  solution: [
    { label: "极限", labelEn: "Limit", text: "$\\dfrac{(x-2)(x+2)}{x+2}=x-2\\to-4$，故极限存在且为 $-4$。", textEn: "The quotient simplifies to $x-2$, so the limit is $-4$." },
    { label: "连续", labelEn: "Continuity", text: "$f(-2)=-4$ 与极限相等，故在 $x=-2$ 处连续。", textEn: "Since $f(-2)=-4$ equals the limit, $f$ is continuous there." }
  ]
});

Q.push({
  no: 24, label: "9", page: 3, section: "p2", status: "checked", marks: "6%",
  topic: "newton", topicZh: "牛顿法", topicEn: "Newton's method",
  en: "Show that $e^{x}\\cos 2x-1=0$ has a root between $x=0.4$ and $x=0.45$. Taking $x=0.45$ as the first approximation, use Newton's method to find the second approximation (to 3 decimal places).",
  zh: "证明方程式 $e^{x}\\cos2x-1=0$ 在 $x=0.4$ 与 $x=0.45$ 之间有一实根。取 $x=0.45$ 为第一近似根，利用牛顿法求第二近似根。（答案准确至 $0.001$）",
  hint: "先用介值定理：算出 $f(0.4)$ 与 $f(0.45)$ 的符号，一正一负即有一根。牛顿迭代 $x_{1}=x_{0}-\\dfrac{f(x_{0})}{f'(x_{0})}$，$f'(x)=e^{x}(\\cos2x-2\\sin2x)$，注意角度用弧度。",
  hintEn: "Use the intermediate value theorem on the endpoints. Newton's step is $x_{1}=x_{0}-\\dfrac{f(x_0)}{f'(x_0)}$ with $f'(x)=e^{x}(\\cos2x-2\\sin2x)$, in radians.",
  solution: [
    { label: "存在性", labelEn: "Existence", text: "$f(0.4)=e^{0.4}\\cos0.8-1\\approx+0.0392>0$，$f(0.45)=e^{0.45}\\cos0.9-1\\approx-0.0251<0$，异号故在 $(0.4,0.45)$ 内有根。", textEn: "$f(0.4)\\approx+0.0392>0$ and $f(0.45)\\approx-0.0251<0$, so a root lies in between." },
    { label: "牛顿法", labelEn: "Newton step", text: "$f'(x)=e^{x}(\\cos2x-2\\sin2x)$，$f'(0.45)\\approx1.56831(0.62161-1.56664)\\approx-1.4821$。", textEn: "$f'(0.45)\\approx1.56831(0.62161-1.56664)\\approx-1.4821$." },
    { label: "答案", labelEn: "Answer", text: "$x_{1}=0.45-\\dfrac{-0.02510}{-1.4821}=0.45-0.01694\\approx0.433$。", textEn: "$x_{1}=0.45-0.01694\\approx0.433$." }
  ]
});

Q.push({
  no: 25, label: "10", page: 3, section: "p2", status: "checked", marks: "6%",
  topic: "roots-complex", topicZh: "复数根与多项式", topicEn: "Complex roots of polynomials",
  en: "Solve $x^{4}+4x^{3}+5x^{2}+2x-2=0$, given that one root is $-1+i$.",
  zh: "解方程式 $x^{4}+4x^{3}+5x^{2}+2x-2=0$，已知其一根为 $-1+i$。",
  hint: "实系数方程的复根成对出现，所以 $-1-i$ 也是根。把它们对应的二次式乘出来，做一次长除就只剩二次式了。",
  hintEn: "Real coefficients mean the conjugate $-1-i$ is also a root; multiply the two factors and divide out once.",
  solution: [
    { label: "二次因式", labelEn: "Quadratic factor", text: "$(x+1-i)(x+1+i)=(x+1)^{2}+1=x^{2}+2x+2$。", textEn: "$(x+1)^{2}+1=x^{2}+2x+2$." },
    { label: "长除", labelEn: "Division", text: "原式 $=(x^{2}+2x+2)(x^{2}+2x-1)$。", textEn: "The quartic factors as $(x^{2}+2x+2)(x^{2}+2x-1)$." },
    { label: "答案", labelEn: "Answer", text: "$x=-1\\pm i$ 或 $x=-1\\pm\\sqrt2$。", textEn: "$x=-1\\pm i$ or $x=-1\\pm\\sqrt2$." }
  ]
});

Q.push({
  no: 26, label: "11", page: 4, section: "p2", status: "checked", marks: "10%",
  topic: "conics", topicZh: "圆锥曲线", topicEn: "Conic sections",
  en: "Answer all three parts.",
  zh: "回答以下三部分。",
  parts: [
    { label: "(a)", marks: "3%", en: "$F$ is the focus of the parabola $x^{2}=12y$. Find the coordinates of the point $P$ on the parabola with $PF=6$.", zh: "已知 $F$ 为抛物线 $x^{2}=12y$ 的焦点，求此抛物线上使得 $PF=6$ 的点 $P$ 的坐标。" },
    { label: "(b)", marks: "4%", en: "$F_{1}$, $F_{2}$ are the foci of the ellipse $\\dfrac{y^{2}}{25}+\\dfrac{x^{2}}{9}=1$, and $P$ is a point on the ellipse in the first quadrant. If $\\angle F_{1}PF_{2}=90^{\\circ}$, find the coordinates of $P$.", zh: "已知 $F_{1}$、$F_{2}$ 为椭圆 $\\dfrac{y^{2}}{25}+\\dfrac{x^{2}}{9}=1$ 的焦点，点 $P$ 为椭圆在第一象限的点。若角 $F_{1}PF_{2}=90^{\\circ}$，求 $P$ 的坐标。" },
    { label: "(c)", marks: "3%", en: "Find the equation of the hyperbola that has the same asymptotes as $\\dfrac{(x-1)^{2}}{16}-y^{2}=1$ and passes through $(5,2)$.", zh: "求与 $\\dfrac{(x-1)^{2}}{16}-y^{2}=1$ 有相同渐近线且通过 $(5,2)$ 的双曲线方程式。" }
  ],
  hint: "(a) 用定义：到焦点的距离等于到准线的距离，准线是 $y=-3$。(b) 直角说明 $P$ 在以 $F_{1}F_{2}$ 为直径的圆上，$x^{2}+y^{2}=c^{2}$，与椭圆联立。(c) 渐近线相同 ⇒ 方程写成 $\\dfrac{(x-1)^{2}}{16}-y^{2}=k$，代点定 $k$，注意 $k$ 为负时焦点方向会变。",
  hintEn: "(a) Distance to the focus equals distance to the directrix $y=-3$. (b) The right angle puts $P$ on the circle with diameter $F_{1}F_{2}$. (c) Same asymptotes means $\\dfrac{(x-1)^{2}}{16}-y^{2}=k$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$4p=12\\Rightarrow p=3$，焦点 $(0,3)$，准线 $y=-3$。$PF=6\\Rightarrow y_{P}+3=6\\Rightarrow y_{P}=3$，$x^{2}=36$，故 $P=(6,3)$ 或 $(-6,3)$。", textEn: "$y_P=3$, so $x=\\pm6$ and $P=(\\pm6,3)$." },
    { label: "(b)", labelEn: "(b)", text: "$a^{2}=25$，$b^{2}=9$，$c=4$，故 $x^{2}+y^{2}=16$。与椭圆联立：$\\dfrac{y^{2}}{25}+\\dfrac{16-y^{2}}{9}=1\\Rightarrow y^{2}=\\dfrac{175}{16}$，$x^{2}=\\dfrac{81}{16}$。第一象限：$P=\\left(\\dfrac94,\\ \\dfrac{5\\sqrt7}{4}\\right)\\approx(2.25,\\,3.31)$。", textEn: "$x^{2}+y^{2}=16$ with the ellipse gives $P=\\left(\\dfrac94,\\dfrac{5\\sqrt7}{4}\\right)$." },
    { label: "(c)", labelEn: "(c)", text: "$\\dfrac{(x-1)^{2}}{16}-y^{2}=k$，代 $(5,2)$：$1-4=-3$，故 $\\dfrac{(x-1)^{2}}{16}-y^{2}=-3$，即 $\\dfrac{y^{2}}{3}-\\dfrac{(x-1)^{2}}{48}=1$。", textEn: "$k=-3$, so $\\dfrac{y^{2}}{3}-\\dfrac{(x-1)^{2}}{48}=1$." }
  ]
});

Q.push({
  no: 27, label: "12", page: 4, section: "p2", status: "checked", marks: "10%",
  topic: "area-volume-rates", topicZh: "旋转体与相关变化率", topicEn: "Volume of revolution and related rates",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)(i)", marks: "2%", en: "The curve $x=y^{2}$ and the line $x=y$ enclose a region $R$. Sketch $R$ in a simple diagram.", zh: "曲线 $x=y^{2}$ 与直线 $x=y$ 围成区域 $R$，用简图表示区域 $R$。" },
    { label: "(a)(ii)", marks: "5%", en: "Find the volume of the solid obtained by rotating $R$ through $360^{\\circ}$ about the line $y=-1$.", zh: "求区域 $R$ 绕直线 $y=-1$ 旋转 $360^{\\circ}$ 所得的旋转体体积。" },
    { label: "(b)", marks: "3%", en: "A body moves along the curve $y=4x^{2}+5x-7$. Find the point on the curve where the rate of change of $x$ equals the rate of change of $y$.", zh: "物体沿曲线 $y=4x^{2}+5x-7$ 移动，求曲线上的一点，使得物体的 $x$ 变率与 $y$ 变率相等。" }
  ],
  hint: "(a)(ii) 绕水平线 $y=-1$ 旋转，用圆柱壳最省事：壳半径 $y+1$，壳高 $y-y^{2}$。(b) 「变率相等」即 $\\dfrac{dx}{dt}=\\dfrac{dy}{dt}$，由链式法则化为 $\\dfrac{dy}{dx}=1$。",
  hintEn: "(a)(ii) Horizontal axis — cylindrical shells of radius $y+1$ and height $y-y^{2}$ are simplest. (b) Equal rates mean $\\dfrac{dy}{dx}=1$.",
  solution: [
    { label: "(a)(i)", labelEn: "(a)(i)", text: "交点 $y^{2}=y\\Rightarrow y=0,1$，得 $(0,0)$ 与 $(1,1)$；区域在 $0\\le y\\le1$ 之间，左边界 $x=y^{2}$、右边界 $x=y$。", textEn: "Intersections $(0,0)$ and $(1,1)$; for $0\\le y\\le1$ the left boundary is $x=y^{2}$ and the right one is $x=y$." },
    { label: "(a)(ii)", labelEn: "(a)(ii)", text: "$V=\\displaystyle\\int_{0}^{1}2\\pi(y+1)(y-y^{2})\\,dy=2\\pi\\int_{0}^{1}(y-y^{3})\\,dy=2\\pi\\left(\\dfrac12-\\dfrac14\\right)=\\dfrac{\\pi}{2}$。", textEn: "$V=2\\pi\\int_{0}^{1}(y-y^{3})dy=\\dfrac{\\pi}{2}$." },
    { label: "(b)", labelEn: "(b)", text: "$\\dfrac{dy}{dt}=\\dfrac{dy}{dx}\\dfrac{dx}{dt}$，令两变率相等得 $\\dfrac{dy}{dx}=1$，即 $8x+5=1$，$x=-\\dfrac12$，$y=1-\\dfrac52-7=-\\dfrac{17}{2}$。点为 $\\left(-\\dfrac12,-\\dfrac{17}{2}\\right)$。", textEn: "$8x+5=1$ gives $x=-\\dfrac12$ and $y=-\\dfrac{17}{2}$." }
  ]
});

const data = {
  paper: "2026-wongngiesiong-II",
  section: "",
  note: "2026 年诗巫黄乃裳中学第一次模拟考 · 高级数学（II）· 试卷一（15 题选择题）与试卷二（12 题作答题，全必答）。原卷为中文命题，英文为本站翻译。",
  questions: Q
};
fs.writeFileSync("data/questions-2026-wongngiesiong-II.json", JSON.stringify(data, null, 2) + "\n");
console.log("questions", Q.length);