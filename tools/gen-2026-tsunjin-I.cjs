const fs = require("fs");

const Q = [];

/* ================= 试卷一 · 选择题（15 题） ================= */
Q.push({
  no: 1, page: 1, topic: "roots-symmetric", topicZh: "根的对称式", topicEn: "Symmetric functions of roots",
  en: "If $\\alpha$ and $\\beta$ are the two roots of $x^{2}+2x+5=0$, find $\\alpha^{3}+\\beta^{3}$.",
  zh: "若 $\\alpha$ 及 $\\beta$ 是方程式 $x^{2}+2x+5=0$ 的两个根，求 $\\alpha^{3}+\\beta^{3}$ 的值。",
  options: ["$22$", "$2$", "$-18$", "$-38$"], answer: 0, status: "checked",
  hint: "先写 $\\alpha+\\beta=-2$、$\\alpha\\beta=5$，再用 $\\alpha^{3}+\\beta^{3}=(\\alpha+\\beta)^{3}-3\\alpha\\beta(\\alpha+\\beta)$。当心：$\\alpha\\beta>0$ 而 $\\alpha+\\beta<0$，两个 $\\alpha^{3}$ 都是正数。",
  hintEn: "Use $\\alpha+\\beta=-2$, $\\alpha\\beta=5$ and $\\alpha^{3}+\\beta^{3}=(\\alpha+\\beta)^{3}-3\\alpha\\beta(\\alpha+\\beta)$."
});

Q.push({
  no: 2, page: 1, topic: "remainder", topicZh: "余式定理", topicEn: "Remainder theorem",
  en: "The polynomial $f(x)$, when divided by $(x+1)(x+2)$, gives quotient $Q(x)$ and remainder $(3x-2)$. Also, $Q(x)$ divided by $(x-1)$ gives quotient $h(x)$ and remainder $5$. Find the remainder when $f(x)$ is divided by $(x^{2}-1)(x+2)$.",
  zh: "已知多项式 $f(x)$ 除以 $(x+1)(x+2)$ 得商式 $Q(x)$ 及余式 $(3x-2)$。同时，$Q(x)$ 除以 $(x-1)$ 得商式 $h(x)$ 及余式 $5$。求 $f(x)$ 除以 $(x^{2}-1)(x+2)$ 的余式。",
  options: ["$3x+3$", "$x^{2}+2x-4$", "$3x^{2}-5x+2$", "$5x^{2}+18x+8$"], answer: 3, status: "checked",
  hint: "不用求 $f(x)$ 本身：把 $Q(x)=(x-1)h(x)+5$ 代回 $f(x)=(x+1)(x+2)Q(x)+(3x-2)$，展开后凡是含 $(x-1)(x+1)(x+2)$ 的项都是余式以外的部分，剩下的就是答案（二次式）。",
  hintEn: "Substitute $Q(x)=(x-1)h(x)+5$ into $f(x)=(x+1)(x+2)Q(x)+(3x-2)$; everything containing $(x-1)(x+1)(x+2)$ drops out and a quadratic remainder is left."
});

Q.push({
  no: 3, page: 1, topic: "binomial", topicZh: "二项展开", topicEn: "Binomial expansion",
  en: "In the expansion of $\\left(\\dfrac{x}{2}-\\dfrac{1}{\\sqrt[3]{x}}\\right)^{8}$, find the constant term.",
  zh: "在 $\\left(\\dfrac{x}{2}-\\dfrac{1}{\\sqrt[3]{x}}\\right)^{8}$ 的展开式中，求其常数项。",
  options: ["$-28$", "$-7$", "$7$", "$28$"], answer: 2, status: "checked",
  hint: "通项 $\\binom{8}{r}\\left(\\dfrac{x}{2}\\right)^{8-r}\\left(-x^{-1/3}\\right)^{r}$，指数是 $(8-r)-\\dfrac{r}{3}$；令它为零得 $r=6$，别忘了系数里的 $\\dfrac{1}{2^{2}}$ 和 $(-1)^{6}$。",
  hintEn: "General term has $x$-power $(8-r)-\\dfrac{r}{3}$; setting it to zero gives $r=6$, then keep the factors $\\dfrac{1}{2^{2}}$ and $(-1)^{6}$."
});

Q.push({
  no: 4, page: 1, topic: "log-equation", topicZh: "对数方程", topicEn: "Logarithmic equation",
  en: "The logarithmic equation $\\log_{3}x+8\\log_{x}3=6$ has two real roots $3^{s}$ and $3^{t}$. Find $st$.",
  zh: "已知对数方程式 $\\log_{3}x+8\\log_{x}3=6$ 的两个实数根为 $3^{s}$ 及 $3^{t}$，求 $st$ 的值。",
  options: ["$-8$", "$-6$", "$6$", "$8$"], answer: 3, status: "checked",
  hint: "令 $u=\\log_{3}x$，则 $\\log_{x}3=\\dfrac{1}{u}$，方程变成二次式 $u^{2}-6u+8=0$。根是 $u=2,4$，而题目问的是「指数」$s,t$ 的积。",
  hintEn: "Put $u=\\log_{3}x$, then $\\log_{x}3=\\dfrac1u$ and $u^{2}-6u+8=0$, so $u=2,4$ — those exponents are exactly $s$ and $t$."
});

Q.push({
  no: 5, page: 1, topic: "logic", topicZh: "逻辑推理", topicEn: "Logical deduction",
  en: "Given: \"If Xiao Ming goes to Kuala Lumpur, then Xiao Wang goes to Penang.\" and \"Xiao Wang did not go to Penang.\" What can be deduced?",
  zh: "已知：「如果小明去吉隆坡，那么小王去槟城。」「小王没有去槟城。」可以推出：",
  options: ["Xiao Ming went to Kuala Lumpur", "Xiao Ming did not go to Kuala Lumpur", "Xiao Ming went to Penang", "Xiao Wang went to Kuala Lumpur"],
  answer: 1, status: "checked",
  hint: "这是「否定后件」：$p\\Rightarrow q$ 与 $\\lnot q$ 合起来只能推出 $\\lnot p$。反方向（由 $q$ 推 $p$）是常见错误。",
  hintEn: "This is modus tollens: from $p\\Rightarrow q$ and $\\lnot q$ you get $\\lnot p$ — the converse is the usual trap."
});

Q.push({
  no: 6, page: 1, topic: "line-section", topicZh: "内分点与直线方程", topicEn: "Internal division and line equation",
  en: "Line $l$ passes through $P(-4,3)$ and cuts the $x$-axis and $y$-axis at $A$ and $B$ respectively. If $P$ divides $AB$ internally in the ratio $5:3$, find the equation of $l$.",
  zh: "直线 $l$ 经过点 $P(-4,3)$，分别交 $x$、$y$ 轴于 $A$、$B$ 两点，且 $P$ 内分 $AB$ 成 $5:3$，求直线 $l$ 的方程式。",
  options: ["$3x-5y+27=0$", "$5x-3y+29=0$", "$8x-y+35=0$", "$9x-20y+96=0$"], answer: 3, status: "checked",
  hint: "设 $A(a,0)$、$B(0,b)$，内分点公式 $P=\\dfrac{3A+5B}{8}$（离 $A$ 近的那端配大系数），先解出 $a,b$，再用截距式 $\\dfrac{x}{a}+\\dfrac{y}{b}=1$。",
  hintEn: "Write $A(a,0)$, $B(0,b)$ and use $P=\\dfrac{3A+5B}{8}$ to get $a,b$, then $\\dfrac{x}{a}+\\dfrac{y}{b}=1$."
});

Q.push({
  no: 7, page: 1, topic: "circle-distance", topicZh: "圆的最远距离", topicEn: "Farthest point on a circle",
  en: "Find the greatest distance from the point $Q(-7,4)$ to a point on the circle $x^{2}+y^{2}-10x+2y-10=0$.",
  zh: "求点 $Q(-7,4)$ 到圆 $x^{2}+y^{2}-10x+2y-10=0$ 上一点的最远距离。",
  options: ["$7$", "$10$", "$13$", "$19$"], answer: 3, status: "checked",
  hint: "配方得圆心 $(5,-1)$、半径 $6$；最远距离是「$Q$ 到圆心的距离 $+$ 半径」，不是减。选项里的 $13$ 就是只算到圆心的距离。",
  hintEn: "Complete the square: centre $(5,-1)$, radius $6$. The farthest point gives $d+r$, not $d-r$ — $13$ is the trap answer."
});

Q.push({
  no: 8, page: 1, topic: "binomial-dist", topicZh: "二项分布", topicEn: "Binomial distribution",
  en: "A factory produces instrument parts with a defective rate of $0.03$. If $50$ parts are produced, find the probability that at least $3$ are defective.",
  zh: "一工厂生产一仪器配件的损坏率是 $0.03$。现该工厂生产了 $50$ 件此配件，求至少有 $3$ 件损坏的概率。",
  options: ["$0.1264$", "$0.1892$", "$0.2181$", "$0.5927$"], answer: 1, status: "checked",
  hint: "「至少 $3$ 件」用补事件最省：$1-P(X=0)-P(X=1)-P(X=2)$，其中 $X\\sim B(50,0.03)$。",
  hintEn: "Use the complement: $1-P(0)-P(1)-P(2)$ with $X\\sim B(50,0.03)$."
});

Q.push({
  no: 9, page: 1, topic: "counting", topicZh: "计数原理", topicEn: "Counting",
  en: "Nine cards are labelled $0,1,2,\\dots,8$. The card $6$ may also be used as a $9$. Three cards are drawn and arranged to form a three-digit number. How many different three-digit numbers can be formed?",
  zh: "有卡片 $9$ 张，各标上 $0,1,2,\\dots,8$。若 $6$ 可当 $9$ 用，从中任取 $3$ 张排成一个三位数，问可组成多少个不同的三位数？",
  options: ["$602$", "$648$", "$700$", "$720$"], answer: 0, status: "checked",
  hint: "分三类：不用 $6$/$9$；含 $6$ 不含 $9$；含 $9$ 不含 $6$（$6$ 只有一张，所以同一个数里 $6$ 与 $9$ 不能并存）。每类再注意首位不能为 $0$。",
  hintEn: "Split into three cases: no $6$ or $9$; contains $6$ but no $9$; contains $9$ but no $6$ (one card cannot play both). In each case the leading digit must not be $0$."
});

Q.push({
  no: 10, page: 2, topic: "normal", topicZh: "正态分布", topicEn: "Normal distribution",
  en: "Examination scores are normally distributed with mean $70$ and standard deviation $10$. The percentage of students scoring between $60$ and $80$ is about",
  zh: "考试成绩呈常态分布，平均数为 $70$ 分，标准差为 $10$ 分。成绩在 $60$ 分至 $80$ 分之间的学生约占",
  options: ["$34\\%$", "$50\\%$", "$68\\%$", "$95\\%$"], answer: 2, status: "checked",
  hint: "$60$ 与 $80$ 各离平均数一个标准差，即 $P(-1<Z<1)=1-2Q(1)$。附表给的是 $Q(1)=0.1587$，所以是 $68\\%$。",
  hintEn: "Both limits are one standard deviation from the mean: $1-2Q(1)$ with $Q(1)=0.1587$, giving $68\\%$."
});

Q.push({
  no: 11, page: 2, topic: "trig-identity", topicZh: "三角恒等与符号", topicEn: "Trigonometric identity and sign",
  en: "Given $\\sin\\alpha\\cos\\alpha=\\dfrac18$ and $\\dfrac{\\pi}{4}<\\alpha<\\dfrac{\\pi}{2}$, find $\\cos\\alpha-\\sin\\alpha$.",
  zh: "已知 $\\sin\\alpha\\cdot\\cos\\alpha=\\dfrac18$ 且 $\\dfrac{\\pi}{4}<\\alpha<\\dfrac{\\pi}{2}$，求 $\\cos\\alpha-\\sin\\alpha$ 的值。",
  options: ["$\\dfrac{\\sqrt3}{2}$", "$-\\dfrac{\\sqrt3}{2}$", "$\\pm\\dfrac{\\sqrt3}{2}$", "None of the above"],
  answer: 1, status: "checked",
  hint: "先平方：$(\\cos\\alpha-\\sin\\alpha)^{2}=1-2\\sin\\alpha\\cos\\alpha=\\dfrac34$，所以答案是 $\\pm\\dfrac{\\sqrt3}{2}$。再用区间定符号——$\\alpha>\\dfrac{\\pi}{4}$ 时 $\\sin\\alpha>\\cos\\alpha$，差为负。",
  hintEn: "Square first: $(\\cos\\alpha-\\sin\\alpha)^{2}=1-2\\sin\\alpha\\cos\\alpha=\\dfrac34$, then the range $\\alpha>\\dfrac{\\pi}{4}$ fixes the negative sign."
});

Q.push({
  no: 12, page: 2, topic: "line-quadrants", topicZh: "直线与象限", topicEn: "A line avoiding the second quadrant",
  en: "The line $(a-2)y=(3a-1)x-1$ does not pass through the second quadrant. Find the range of $a$.",
  zh: "已知直线 $(a-2)y=(3a-1)x-1$ 不经过第二象限，求 $a$ 的取值范围。",
  options: ["$a<\\dfrac13$ or $a>2$", "$a>2$", "$a<\\dfrac13$ or $a\\ge2$", "$a\\ge2$"],
  answer: 3, status: "checked",
  hint: "把 $a=2$ 单独看（此时是竖直线 $x=\\dfrac15$，只过第一、四象限，合格）。$a\\ne2$ 时写成斜截式，直线不进第二象限 $\\Leftrightarrow$ 斜率非负且 $y$ 截距 $\\le0$。别漏掉 $a=2$ 这个端点。",
  hintEn: "Check $a=2$ separately (vertical line $x=\\dfrac15$, so it works). Otherwise the line misses the second quadrant exactly when slope $\\ge0$ and $y$-intercept $\\le0$."
});

Q.push({
  no: 13, page: 2, topic: "tangent-implicit", topicZh: "隐函数求切线", topicEn: "Tangent by implicit differentiation",
  en: "A curve has equation $x^{2}+xy=2$. Find the equation of the tangent at the point $(2,-1)$.",
  zh: "已知一曲线 $x^{2}+xy=2$。求过点 $(2,-1)$ 的切线方程式。",
  options: ["$x+2y=0$", "$x+y-1=0$", "$2x+y-3=0$", "$3x+2y-4=0$"], answer: 3, status: "checked",
  hint: "两边对 $x$ 求导：$2x+y+xy'=0$，解出 $y'=-\\dfrac{2x+y}{x}$。代 $(2,-1)$ 得斜率 $-\\dfrac32$。",
  hintEn: "Differentiate implicitly: $2x+y+xy'=0$, so $y'=-\\dfrac{2x+y}{x}=-\\dfrac32$ at $(2,-1)$."
});

Q.push({
  no: 14, page: 2, topic: "integration-composite", topicZh: "复合函数积分", topicEn: "Integrating a composite",
  en: "$\\displaystyle\\int\\frac{f'(2x)}{f(2x)}\\,dx=$",
  zh: "$\\displaystyle\\int\\frac{f'(2x)}{f(2x)}\\,dx=$",
  options: ["$\\dfrac12\\ln\\left|f(2x)\\right|+C$", "$\\ln\\left|f(2x)\\right|+C$", "$2\\ln\\left|f(x)\\right|+C$", "$\\ln\\left|2f(x)\\right|+C$"],
  answer: 0, status: "checked",
  hint: "令 $u=f(2x)$，则 $du=2f'(2x)dx$，分子上少一个 $2$，所以要补 $\\dfrac12$——这正是选项 B 的陷阱。",
  hintEn: "With $u=f(2x)$, $du=2f'(2x)dx$, so a factor $\\dfrac12$ is needed — option B is the trap."
});

Q.push({
  no: 15, page: 2, topic: "inflection", topicZh: "拐点", topicEn: "Point of inflexion",
  en: "Find the point of inflexion of $f(x)=\\dfrac{4x^{2}}{x^{2}+1}$.",
  zh: "求 $f(x)=\\dfrac{4x^{2}}{x^{2}+1}$ 的拐点。",
  options: ["$(0,0)$", "$(\\pm1,2)$", "$\\left(\\pm\\dfrac{1}{\\sqrt3},1\\right)$", "$\\left(\\pm\\dfrac12,\\dfrac45\\right)$"],
  answer: 2, status: "checked",
  hint: "先化简求导：$f'(x)=\\dfrac{8x}{(x^{2}+1)^{2}}$，再算 $f''(x)=\\dfrac{8(1-3x^{2})}{(x^{2}+1)^{3}}$，令其为零得 $x=\\pm\\dfrac{1}{\\sqrt3}$；注意 $x=0$ 是极值点不是拐点。",
  hintEn: "$f'(x)=\\dfrac{8x}{(x^{2}+1)^{2}}$ and $f''(x)=\\dfrac{8(1-3x^{2})}{(x^{2}+1)^{3}}$, so $x=\\pm\\dfrac{1}{\\sqrt3}$; $x=0$ is an extremum, not an inflexion point."
});

/* ================= 试卷二 · 作答题（12 题，全必答） ================= */
Q.push({
  no: 16, label: "1", page: 4, section: "p2", status: "checked", marks: "4%",
  topic: "irrational-equation", topicZh: "无理方程式", topicEn: "Irrational equation",
  en: "Solve the irrational equation $\\sqrt{4x-1}-\\sqrt{2x-1}=1$.",
  zh: "解无理方程式 $\\sqrt{4x-1}-\\sqrt{2x-1}=1$。",
  hint: "换元最干净：令 $u=\\sqrt{4x-1}$、$v=\\sqrt{2x-1}$，则 $u-v=1$，而 $u^{2}-2v^{2}=1$（因为 $(4x-1)-2(2x-1)=1$）。解出 $v$ 再回代、最后必须验根。",
  hintEn: "Set $u=\\sqrt{4x-1}$, $v=\\sqrt{2x-1}$: then $u-v=1$ and $u^{2}-2v^{2}=1$. Solve for $v$, back-substitute and check both roots.",
  solution: [
    { label: "换元", labelEn: "Substitute", text: "$u-v=1$，$u^{2}-2v^{2}=[(4x-1)-2(2x-1)]=1$。", textEn: "$u-v=1$ and $u^{2}-2v^{2}=1$." },
    { label: "解", labelEn: "Solve", text: "$u=v+1$ 代入：$(v+1)^{2}-2v^{2}=1\\Rightarrow v^{2}-2v=0\\Rightarrow v=0$ 或 $v=2$。", textEn: "$(v+1)^{2}-2v^{2}=1$ gives $v^{2}-2v=0$, so $v=0$ or $2$." },
    { label: "答案", labelEn: "Answer", text: "$v=0\\Rightarrow x=\\dfrac12$（验：$1-0=1$ ✓）；$v=2\\Rightarrow 2x-1=4\\Rightarrow x=\\dfrac52$（验：$3-2=1$ ✓）。故 $x=\\dfrac12$ 或 $\\dfrac52$。", textEn: "$v=0$ gives $x=\\dfrac12$ and $v=2$ gives $x=\\dfrac52$; both satisfy the equation." }
  ]
});

Q.push({
  no: 17, label: "2", page: 4, section: "p2", status: "checked", marks: "4%",
  topic: "inequality", topicZh: "分式不等式", topicEn: "Rational inequality",
  en: "Solve the inequality $1-\\dfrac{2}{(x-1)^{2}(x-2)}\\ge\\dfrac{x-2}{x-1}$.",
  zh: "解不等式 $1-\\dfrac{2}{(x-1)^{2}(x-2)}\\ge\\dfrac{x-2}{x-1}$。",
  hint: "先搬项通分，不要直接乘分母：$1-\\dfrac{x-2}{x-1}=\\dfrac{1}{x-1}$，于是左边变成 $\\dfrac{1}{x-1}-\\dfrac{2}{(x-1)^{2}(x-2)}$，通分后分子是 $(x-1)(x-2)-2$。再用符号表，注意 $x=1$、$x=2$ 是定义域缺口。",
  hintEn: "Move everything to one side: $1-\\dfrac{x-2}{x-1}=\\dfrac1{x-1}$, combine over $(x-1)^{2}(x-2)$, then use a sign chart, keeping $x=1,2$ out of the domain.",
  solution: [
    { label: "通分", labelEn: "Combine", text: "$\\dfrac{1}{x-1}-\\dfrac{2}{(x-1)^{2}(x-2)}=\\dfrac{(x-1)(x-2)-2}{(x-1)^{2}(x-2)}=\\dfrac{(x-3)(x)}{(x-1)^{2}(x-2)}$。", textEn: "The left side becomes $\\dfrac{x(x-3)}{(x-1)^{2}(x-2)}$." },
    { label: "符号表", labelEn: "Sign chart", text: "零点 $x=0,3$（可取等号），断点 $x=1$（偶次，不变号）、$x=2$（奇次，变号）。逐区间判断得 $0\\le x<1$ 或 $x\\ge3$。", textEn: "Zeros at $0$ and $3$ (included); poles at $1$ (even, no sign change) and $2$ (simple). The solution is $0\\le x<1$ or $x\\ge3$." },
    { label: "答案", labelEn: "Answer", text: "$0\\le x<1$ 或 $x\\ge3$。（可验 $x=\\dfrac12$：左边 $1+\\dfrac{16}{3}=\\dfrac{19}{3}>3$ ✓）", textEn: "$0\\le x<1$ or $x\\ge3$; e.g. $x=\\dfrac12$ gives a true statement." }
  ]
});

Q.push({
  no: 18, label: "3", page: 4, section: "p2", status: "checked", marks: "4%",
  topic: "ap", topicZh: "等差数列", topicEn: "Arithmetic progression",
  en: "The sequence $\\{a_{n}\\}$ is arithmetic and $S_{n}$ is the sum of its first $n$ terms. Given $S_{9}=18$, $a_{n-4}=30$ $(n>9)$ and $S_{n}=240$, find $n$.",
  zh: "已知数列 $\\{a_{n}\\}$ 是等差数列，$S_{n}$ 为首 $n$ 项的和，且 $S_{9}=18$，$a_{n-4}=30$（$n>9$），$S_{n}=240$。求 $n$ 的值。",
  hint: "$S_{9}=18$ 直接给出 $a+4d=2$；$a_{n-4}=30$ 与它相减会把 $a$ 消掉，得到 $d(n-9)=28$。把 $d$ 代进 $S_{n}=\\dfrac n2[2a+(n-1)d]$ 时，$2a+8d$ 与 $(n-9)d$ 正好拼成 $4+28$——这就是设计好的巧合。",
  hintEn: "$S_9=18$ gives $a+4d=2$; subtracting from $a_{n-4}=30$ gives $d(n-9)=28$. Substituting into $S_n=\\dfrac n2[2a+(n-1)d]$ collapses it to $n(4+28)=480$.",
  solution: [
    { label: "条件一", labelEn: "First condition", text: "$S_{9}=\\dfrac92(2a+8d)=18\\Rightarrow a+4d=2$。", textEn: "$a+4d=2$." },
    { label: "条件二", labelEn: "Second condition", text: "$a_{n-4}=a+(n-5)d=30$，减去上式：$d(n-9)=28$。", textEn: "$a+(n-5)d=30$ minus the first gives $d(n-9)=28$." },
    { label: "条件三", labelEn: "Third condition", text: "$240=\\dfrac n2\\left[2a+(n-1)d\\right]=\\dfrac n2\\left[2(2-4d)+(n-1)d\\right]=\\dfrac n2\\left[4+(n-9)d\\right]=\\dfrac n2[4+28]=16n$，故 $n=15$。", textEn: "$240=\\dfrac n2[4+(n-9)d]=16n$, so $n=15$ (then $d=\\dfrac{14}{3}$)." }
  ]
});

Q.push({
  no: 19, label: "4", page: 4, section: "p2", status: "checked", marks: "4%",
  topic: "limit-e", topicZh: "数列极限与 e", topicEn: "Limit giving e",
  en: "Find $\\displaystyle\\lim_{x\\to\\infty}\\left(\\dfrac{x+4}{x+2}\\right)^{x}$.",
  zh: "求 $\\displaystyle\\lim_{x\\to\\infty}\\left(\\dfrac{x+4}{x+2}\\right)^{x}$。",
  hint: "先拆成 $1+\\dfrac{2}{x+2}$，再用标准极限 $\\left(1+\\dfrac{2}{x+2}\\right)^{x+2}\\to e^{2}$，最后只需补一个 $\\left(1+\\dfrac{2}{x+2}\\right)^{-2}\\to1$ 的因子。",
  hintEn: "Write it as $\\left(1+\\dfrac{2}{x+2}\\right)^{x}$; the standard limit along $x+2$ gives $e^{2}$, and the extra factor tends to $1$.",
  solution: [
    { label: "变形", labelEn: "Rewrite", text: "$\\left(1+\\dfrac{2}{x+2}\\right)^{x}=\\left[\\left(1+\\dfrac{2}{x+2}\\right)^{x+2}\\right]^{\\frac{x}{x+2}}$。", textEn: "$\\left(1+\\dfrac{2}{x+2}\\right)^{x}=\\left[\\left(1+\\dfrac{2}{x+2}\\right)^{x+2}\\right]^{\\frac{x}{x+2}}$." },
    { label: "答案", labelEn: "Answer", text: "方括号内 $\\to e^{2}$，指数 $\\dfrac{x}{x+2}\\to1$，故极限为 $e^{2}\\approx7.389$。", textEn: "The bracket tends to $e^{2}$ and the exponent to $1$, so the limit is $e^{2}\\approx7.389$." }
  ]
});

Q.push({
  no: 20, label: "5", page: 4, section: "p2", status: "checked", marks: "4%",
  topic: "trig-proof", topicZh: "三角恒等证明", topicEn: "Trigonometric proof",
  en: "Let $\\alpha$, $\\beta$ be acute angles such that $3\\sin^{2}\\alpha-\\cos2\\beta=0$ and $3\\sin\\alpha\\cos\\alpha-\\sin2\\beta=0$. Prove that $\\alpha+2\\beta=\\dfrac{\\pi}{2}$.",
  zh: "设 $\\alpha$、$\\beta$ 为锐角且 $3\\sin^{2}\\alpha-\\cos2\\beta=0$ 及 $3\\sin\\alpha\\cos\\alpha-\\sin2\\beta=0$，求证 $\\alpha+2\\beta=\\dfrac{\\pi}{2}$。",
  hint: "两式相除：$\\tan2\\beta=\\dfrac{\\sin2\\beta}{\\cos2\\beta}=\\dfrac{3\\sin\\alpha\\cos\\alpha}{3\\sin^{2}\\alpha}=\\cot\\alpha=\\tan\\left(\\dfrac{\\pi}{2}-\\alpha\\right)$。最后别忘用「锐角」锁定唯一解（$\\tan$ 有周期 $\\pi$）。",
  hintEn: "Divide the two equations: $\\tan2\\beta=\\cot\\alpha=\\tan\\left(\\dfrac{\\pi}{2}-\\alpha\\right)$; the acute angles then pin down the unique answer.",
  solution: [
    { label: "第二式", labelEn: "Second equation", text: "$\\sin2\\beta=3\\sin\\alpha\\cos\\alpha=\\dfrac32\\sin2\\alpha$。", textEn: "$\\sin2\\beta=\\dfrac32\\sin2\\alpha$." },
    { label: "第一式", labelEn: "First equation", text: "$\\cos2\\beta=3\\sin^{2}\\alpha$。", textEn: "$\\cos2\\beta=3\\sin^{2}\\alpha$." },
    { label: "相除", labelEn: "Divide", text: "$\\tan2\\beta=\\dfrac{\\frac32\\sin2\\alpha}{3\\sin^{2}\\alpha}=\\dfrac{2\\sin\\alpha\\cos\\alpha}{2\\sin^{2}\\alpha}=\\cot\\alpha=\\tan\\left(\\dfrac{\\pi}{2}-\\alpha\\right)$。", textEn: "$\\tan2\\beta=\\cot\\alpha=\\tan\\left(\\dfrac{\\pi}{2}-\\alpha\\right)$." },
    { label: "定角", labelEn: "Fix the angle", text: "$\\alpha$ 锐角 $\\Rightarrow\\dfrac{\\pi}{2}-\\alpha\\in\\left(0,\\dfrac{\\pi}{2}\\right)$；$\\cos2\\beta=3\\sin^{2}\\alpha>0\\Rightarrow2\\beta\\in\\left(0,\\dfrac{\\pi}{2}\\right)$。两者同区间且正切相等，故 $2\\beta=\\dfrac{\\pi}{2}-\\alpha$，即 $\\alpha+2\\beta=\\dfrac{\\pi}{2}$。", textEn: "Both angles lie in $\\left(0,\\dfrac{\\pi}{2}\\right)$, so $2\\beta=\\dfrac{\\pi}{2}-\\alpha$, i.e. $\\alpha+2\\beta=\\dfrac{\\pi}{2}$." }
  ]
});

Q.push({
  no: 21, label: "6", page: 4, section: "p2", status: "checked", marks: "6%",
  topic: "inverse-function", topicZh: "二次函数的值域与反函数", topicEn: "Range and inverse of a quadratic",
  en: "Given $f:x\\mapsto2x^{2}-4x+7$, $x\\le1$: (a) find the range of $f$; (b) find the inverse function $f^{-1}$.",
  zh: "已知函数 $f:x\\mapsto2x^{2}-4x+7$，$x\\le1$。求 (a) $f$ 的值域；(b) $f$ 的反函数。",
  hint: "配方成 $2(x-1)^{2}+5$：顶点在 $x=1$，而定义域是 $x\\le1$（左半支），所以值域是 $[5,\\infty)$。求反函数时开方要取负号那一支（因为 $x\\le1$），并写上新函数的定义域。",
  hintEn: "Complete the square: $2(x-1)^{2}+5$ with $x\\le1$ (left branch), so the range is $[5,\\infty)$. When inverting, take the minus branch and state the domain.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$f(x)=2(x-1)^{2}+5$。在 $x\\le1$ 上 $f$ 递减，$f(1)=5$，$x\\to-\\infty$ 时 $f\\to\\infty$，故值域为 $[5,\\infty)$。", textEn: "$f(x)=2(x-1)^{2}+5$ decreases on $x\\le1$ from $\\infty$ down to $5$, so the range is $[5,\\infty)$." },
    { label: "(b)", labelEn: "(b)", text: "由 $y=2(x-1)^{2}+5$ 得 $(x-1)^{2}=\\dfrac{y-5}{2}$，因 $x\\le1$ 取 $x=1-\\sqrt{\\dfrac{y-5}{2}}$。故 $f^{-1}(x)=1-\\sqrt{\\dfrac{x-5}{2}}$，$x\\ge5$。", textEn: "$f^{-1}(x)=1-\\sqrt{\\dfrac{x-5}{2}}$ for $x\\ge5$." }
  ]
});

Q.push({
  no: 22, label: "7", page: 4, section: "p2", status: "checked", marks: "6%",
  topic: "sum-of-squares-min", topicZh: "距离平方和的最小值", topicEn: "Minimum sum of squared distances",
  en: "An equilateral triangle $ABC$ has side $a$, with $A$ on the $y$-axis and $B\\left(-\\dfrac a2,0\\right)$, $C\\left(\\dfrac a2,0\\right)$. $P$ is a point inside $\\triangle ABC$. Find the minimum value of $|PA|^{2}+|PB|^{2}+|PC|^{2}$ and the coordinates of $P$ at that minimum.",
  zh: "等边三角形 $ABC$ 的边长为 $a$ 且 $A$ 在 $y$ 轴上，$B$ 和 $C$ 的坐标分别为 $\\left(-\\dfrac a2,0\\right)$ 及 $\\left(\\dfrac a2,0\\right)$。$P$ 是 $\\triangle ABC$ 内一点。求 $|PA|^{2}+|PB|^{2}+|PC|^{2}$ 的最小值，并求出此时 $P$ 点的坐标。",
  hint: "把三个平方和写成 $3|PG|^{2}+\\left(|GA|^{2}+|GB|^{2}+|GC|^{2}\\right)$（$G$ 为重心），于是最小值在 $P=G$ 处取到。先求 $A(0,\\tfrac{\\sqrt3a}{2})$，再用等边三角形「重心到顶点距离 $=\\dfrac{a}{\\sqrt3}$」。",
  hintEn: "Write the sum as $3|PG|^{2}+\\left(|GA|^{2}+|GB|^{2}+|GC|^{2}\\right)$; the minimum is at $P=G$, and for an equilateral triangle each $|GA|=\\dfrac{a}{\\sqrt3}$.",
  solution: [
    { label: "顶点", labelEn: "Vertex", text: "由对称性 $A=\\left(0,\\dfrac{\\sqrt3 a}{2}\\right)$，重心 $G=\\left(0,\\dfrac{\\sqrt3 a}{6}\\right)$。", textEn: "$A=\\left(0,\\dfrac{\\sqrt3a}{2}\\right)$ and the centroid is $G=\\left(0,\\dfrac{\\sqrt3a}{6}\\right)$." },
    { label: "配方", labelEn: "Complete squares", text: "$\\sum|PX|^{2}=3|PG|^{2}+\\left(|GA|^{2}+|GB|^{2}+|GC|^{2}\\right)$，最小值在 $P=G$ 时取到。", textEn: "$\\sum|PX|^{2}=3|PG|^{2}+\\left(|GA|^{2}+|GB|^{2}+|GC|^{2}\\right)$, minimal when $P=G$." },
    { label: "答案", labelEn: "Answer", text: "$|GA|=|GB|=|GC|=\\dfrac{a}{\\sqrt3}$，最小值 $=3\\cdot\\dfrac{a^{2}}{3}=a^{2}$，此时 $P=\\left(0,\\dfrac{\\sqrt3 a}{6}\\right)$。", textEn: "Minimum $=a^{2}$ at $P=\\left(0,\\dfrac{\\sqrt3a}{6}\\right)$." }
  ]
});

Q.push({
  no: 23, label: "8", page: 4, section: "p2", status: "checked", marks: "6%",
  topic: "circle-tangent", topicZh: "圆的方程与相切", topicEn: "Equation of a circle tangent to a line",
  en: "A circle of radius $\\sqrt5$ passes through the point $(3,1)$ and is tangent to the line $x-2y-1=0$. Find the equation of the circle.",
  zh: "一半径为 $\\sqrt5$ 的圆通过点 $(3,1)$ 且与直线 $x-2y-1=0$ 相切。试求此圆的方程式。",
  hint: "设圆心 $(h,k)$：到 $(3,1)$ 的距离是 $\\sqrt5$，到直线的距离也是 $\\sqrt5$。点到直线距离去掉绝对值会出现两个方程，逐个联立——答案有两圆，只给一个会漏解。",
  hintEn: "Let the centre be $(h,k)$: both distances equal $\\sqrt5$. Removing the absolute value in the point–line distance gives two cases, hence two circles.",
  solution: [
    { label: "列式", labelEn: "Set up", text: "$(h-3)^{2}+(k-1)^{2}=5$，且 $\\dfrac{|h-2k-1|}{\\sqrt5}=\\sqrt5\\Rightarrow h-2k-1=\\pm5$。", textEn: "$(h-3)^{2}+(k-1)^{2}=5$ and $h-2k-1=\\pm5$." },
    { label: "情形一", labelEn: "Case 1", text: "$h=2k+6$：$5k^{2}+10k+5=0\\Rightarrow k=-1$，$h=4$，圆为 $(x-4)^{2}+(y+1)^{2}=5$。", textEn: "$k=-1$, $h=4$: $(x-4)^{2}+(y+1)^{2}=5$." },
    { label: "情形二", labelEn: "Case 2", text: "$h=2k-4$：$5k^{2}-30k+45=0\\Rightarrow k=3$，$h=2$，圆为 $(x-2)^{2}+(y-3)^{2}=5$。", textEn: "$k=3$, $h=2$: $(x-2)^{2}+(y-3)^{2}=5$." }
  ]
});

Q.push({
  no: 24, label: "9", page: 4, section: "p2", status: "checked", marks: "6%",
  topic: "correlation", topicZh: "相关系数", topicEn: "Correlation coefficient",
  en: "A property agent's service fees and the value of the properties sold in 6 transactions are given in the table (fees in RM, values in RM 10,000). Find the correlation coefficient between the service fees and the values of the properties sold in these 6 transactions.",
  zh: "一物业经纪在 6 次交易中的服务开销与所销售的产业价值的数据如下（开销以令吉计，产业价值以万令吉计）。求这 6 次交易的服务开销与所销售产业价值的相关系数。",
  hint: "先算 $\\bar x=1775$、$\\bar y=44.517$，再用 $r=\\dfrac{\\sum xy-n\\bar x\\bar y}{\\sqrt{\\left(\\sum x^{2}-n\\bar x^{2}\\right)\\left(\\sum y^{2}-n\\bar y^{2}\\right)}}$。数据都是四位数，先减去 $1775$ 再算能省很多力气；答案要求接近 $1$，若算出负值或很小的数就是算错了。",
  hintEn: "With $\\bar x=1775$, $\\bar y=44.517$, use $r=\\dfrac{S_{xy}}{\\sqrt{S_{xx}S_{yy}}}$. Subtracting the means first saves work; a strongly positive value close to $1$ is expected.",
  solution: [
    { label: "均值", labelEn: "Means", text: "$\\bar x=1775$，$\\bar y=44.517$（万元）。", textEn: "$\\bar x=1775$, $\\bar y=44.517$." },
    { label: "偏差和", labelEn: "Sums", text: "$S_{xy}=2272$，$S_{xx}=56180$，$S_{yy}\\approx95.828$。", textEn: "$S_{xy}=2272$, $S_{xx}=56180$, $S_{yy}\\approx95.828$." },
    { label: "答案", labelEn: "Answer", text: "$r=\\dfrac{2272}{\\sqrt{56180\\times95.828}}=\\dfrac{2272}{2320.3}\\approx0.979$（强正相关）。", textEn: "$r=\\dfrac{2272}{2320.3}\\approx0.979$, a strong positive correlation." }
  ]
});

Q.push({
  no: 25, label: "10", page: 5, section: "p2", status: "needs-review", marks: "6%",
  topic: "3d-angle", topicZh: "立体几何·线面角", topicEn: "Angle between a line and a plane",
  en: "The figure shows a roof. $BCEF$ is a rectangle in the horizontal plane and $\\triangle DEF$ is vertical. Given $DE=6\\text{ cm}$, $EF=10\\text{ cm}$, $FD=8\\text{ cm}$, $AD=15\\text{ cm}$ and $CF=25\\text{ cm}$, find the angle between $AF$ and the plane $BCEF$.",
  zh: "右图为一屋脊，$BCEF$ 为水平面长方形，$\\triangle DEF$ 为垂直面。已知 $DE=6$ cm，$EF=10$ cm，$FD=8$ cm，$AD=15$ cm，$CF=25$ cm。求 $AF$ 与 $BCEF$ 所成的角。",
  answer: null,
  issue: "原卷数据互相矛盾，两处对不上：①若 $D$ 在 $E$ 正上方（图中 $DE$ 画成竖直棱），则 $DE\\perp$ 底面、$DE\\perp EF$，由 $DE=6$、$EF=10$ 得 $DF=\\sqrt{136}\\approx11.7$，与 $FD=8$ 不符。②若按 $6^{2}+8^{2}=10^{2}$ 让 $\\angle EDF=90^{\\circ}$、$EF$ 落在底面，则 $D$ 到 $EF$ 只有 $4.8$ cm 高，而 $A$ 与 $EF$ 的水平距离是 $CF=25$ cm，$AD$ 至少 $25$ cm，不可能是 $15$ cm。本站取读法②继续算：若 $15$ cm 原为 $AD\\approx25$ cm 的笔误，则 $\\theta\\approx10.5^{\\circ}$。建议核对原卷。",
  issueEn: "Two data conflicts on the printed paper: (1) if $D$ is vertically above $E$ (as drawn), then $DE\\perp EF$, so $DF=\\sqrt{6^{2}+10^{2}}\\approx11.7$, not $8$. (2) if instead $6^{2}+8^{2}=10^{2}$ is used with $EF$ in the base plane, $D$ is only $4.8$ cm above $EF$ while $A$ is $CF=25$ cm from it, so $AD\\ge25$ cm, not $15$ cm. Taking reading (2) with the $15$ cm read as $AD\\approx25$ cm gives $\\theta\\approx10.5^{\\circ}$. Worth checking the paper.",
  hint: "这类题只有两步：先找垂足（$A$ 在底面的投影），再在直角三角形里用 $\\tan\\theta=\\dfrac{\\text{高度}}{\\text{水平投影长度}}$。本题的数据对不上，所以先想清楚哪个长度才是高、哪个是水平距离。",
  hintEn: "Two steps: locate the foot of the perpendicular from $A$, then use $\\tan\\theta=\\dfrac{\\text{height}}{\\text{horizontal projection}}$. Here the data do not fit, so first decide which length is the height.",
  figure: {
    src: "fig-q10-1.webp",
    alt: "Roof solid: base rectangle BCEF, vertical triangle DEF, ridge AD",
    caption: "原卷立体图 / Figure from the paper"
  },
  solution: [
    { label: "先定 D", labelEn: "Locate D", text: "按 $6^{2}+8^{2}=10^{2}$，$\\angle EDF=90^{\\circ}$。设 $E(0,0,0)$、$F(10,0,0)$，则 $D=(3.6,\\,0,\\,4.8)$：$D$ 在底面上的投影落在 $EF$ 上，高 $4.8$ cm。", textEn: "From $6^{2}+8^{2}=10^{2}$ we get $\\angle EDF=90^{\\circ}$. With $E(0,0,0)$ and $F(10,0,0)$, $D=(3.6,0,4.8)$ — its projection lies on $EF$ and the height is $4.8$ cm." },
    { label: "矛盾", labelEn: "Conflict", text: "$A$ 与 $EF$ 相距 $CF=25$ cm，故 $AD$ 的水平分量已是 $25$ cm，$AD$ 不可能只有 $15$ cm；同时图中 $DE$ 若为竖直棱，$DF$ 又应为 $\\sqrt{136}$ 而不是 $8$。两处都必须改一个。", textEn: "$A$ is $CF=25$ cm from $EF$, so the horizontal part of $AD$ alone is $25$ cm — impossible for $AD=15$ cm; and if $DE$ were truly vertical, $DF$ would be $\\sqrt{136}$ rather than $8$." },
    { label: "暂按 AD≈25", labelEn: "If $AD\\approx25$", text: "若 $15$ cm 是 $25$ cm 的笔误，取 $A=(3.6,\\,-25,\\,4.8)$，则水平投影 $AF'=\\sqrt{6.4^{2}+25^{2}}\\approx25.81$，$\\tan\\theta=\\dfrac{4.8}{25.81}$，$\\theta\\approx10.5^{\\circ}$。此结果待核对原卷后再定。", textEn: "If $15$ cm is a misprint for $25$ cm, take $A=(3.6,-25,4.8)$: the horizontal projection is $\\approx25.81$ and $\\tan\\theta=\\dfrac{4.8}{25.81}$, giving $\\theta\\approx10.5^{\\circ}$ — pending confirmation." }
  ]
});

Q.push({
  no: 26, label: "11", page: 5, section: "p2", status: "checked", marks: "10%",
  topic: "integration-optimisation", topicZh: "不定积分与最优化", topicEn: "Indefinite integral and optimisation",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "3%", en: "Find the indefinite integral $\\displaystyle\\int\\frac{2x^{4}+x^{2}+2x}{x^{3}+1}\\,dx$.", zh: "求不定积分 $\\displaystyle\\int\\frac{2x^{4}+x^{2}+2x}{x^{3}+1}\\,dx$。" },
    { label: "(b)", marks: "7%", en: "A cuboid frame is made from $14.8$ m of steel rod. If one side of its base is $0.5$ m longer than the other, find the height that gives the largest volume, and the maximum volume.", zh: "用总长为 $14.8$ m 的钢条制作一个长方体容器的支架，如果所制作容器的底面的一边比另一边长 $0.5$ m。那么，高为多少时容器的容积最大？并求出它的最大容积。" }
  ],
  hint: "(a) 它是假分式，先做长除：$\\dfrac{2x^{4}+x^{2}+2x}{x^{3}+1}=2x+\\dfrac{x^{2}}{x^{3}+1}$，第二项正好是 $\\dfrac13\\ln|x^{3}+1|$ 的导数。(b) 长方体 $12$ 条棱：$4(a+b+h)=14.8$，设底边 $a$、$a+0.5$，得 $h=3.2-2a$，再对 $V=a(a+0.5)(3.2-2a)$ 求导。",
  hintEn: "(a) Do the long division first: it splits into $2x+\\dfrac{x^{2}}{x^{3}+1}$. (b) A cuboid has 12 edges: $4(a+b+h)=14.8$, so with $a$ and $a+0.5$ the height is $h=3.2-2a$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$\\dfrac{2x^{4}+x^{2}+2x}{x^{3}+1}=2x+\\dfrac{x^{2}}{x^{3}+1}$，故原式 $=x^{2}+\\dfrac13\\ln\\left|x^{3}+1\\right|+C$。", textEn: "$=x^{2}+\\dfrac13\\ln\\left|x^{3}+1\\right|+C$." },
    { label: "(b) 建模", labelEn: "(b) Model", text: "底边 $a$、$a+0.5$，高 $h$：$4\\left[a+(a+0.5)+h\\right]=14.8\\Rightarrow h=3.2-2a$，$V=a(a+0.5)(3.2-2a)$。", textEn: "With base sides $a$, $a+0.5$: $h=3.2-2a$ and $V=a(a+0.5)(3.2-2a)$." },
    { label: "(b) 求极值", labelEn: "(b) Optimise", text: "$\\dfrac{dV}{da}=-6a^{2}+4.4a+1.6$，令其为零即 $3a^{2}-2.2a-0.8=0$，得 $a=1$（另一根为负，舍）。", textEn: "$-6a^{2}+4.4a+1.6=0$, i.e. $3a^{2}-2.2a-0.8=0$, gives $a=1$ (the other root is negative)." },
    { label: "(b) 答案", labelEn: "(b) Answer", text: "$a=1$，$h=1.2$ m；此时 $V=1\\times1.5\\times1.2=1.8$ m$^{3}$（二阶导 $-4.4-12<0$，确为最大值）。", textEn: "$h=1.2$ m and $V_{\\max}=1.8$ m$^{3}$ (second derivative negative, so it is a maximum)." }
  ]
});

Q.push({
  no: 27, label: "12", page: 5, section: "p2", status: "checked", marks: "10%",
  topic: "area-volume", topicZh: "面积与旋转体体积", topicEn: "Area and volume of revolution",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "5%", en: "Find the area of the region enclosed between the curves $y=\\cos x$ and $y=\\sin x$ on the interval $[0,\\pi]$.", zh: "求在区间 $[0,\\pi]$ 上曲线 $y=\\cos x$ 和 $y=\\sin x$ 之间所围成的图形的面积。" },
    { label: "(b)", marks: "5%", en: "Find the volume of the solid generated when the region enclosed by the ellipse $\\dfrac{x^{2}}{a^{2}}+\\dfrac{y^{2}}{b^{2}}=1$ is rotated through $360^{\\circ}$ about the $y$-axis.", zh: "计算由椭圆 $\\dfrac{x^{2}}{a^{2}}+\\dfrac{y^{2}}{b^{2}}=1$ 所围成的图形绕 $y$ 轴旋转而形成的旋转体的体积。" }
  ],
  hint: "(a) 两曲线在 $x=\\dfrac{\\pi}{4}$ 相交，必须分段：$\\displaystyle\\int_0^{\\pi/4}(\\cos-\\sin)+\\int_{\\pi/4}^{\\pi}(\\sin-\\cos)$。直接把差值积到 $\\pi$ 会得到 $0$。(b) 绕 $y$ 轴用圆盘法：$x^{2}=a^{2}\\left(1-\\dfrac{y^{2}}{b^{2}}\\right)$，积分上下限是 $\\pm b$。",
  hintEn: "(a) Split at $x=\\dfrac{\\pi}{4}$; integrating the signed difference over the whole interval gives $0$, which is the trap. (b) Disks about the $y$-axis with $x^{2}=a^{2}\\left(1-\\dfrac{y^{2}}{b^{2}}\\right)$ from $-b$ to $b$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$\\left[\\sin x+\\cos x\\right]_{0}^{\\pi/4}=\\sqrt2-1$，$\\left[-\\cos x-\\sin x\\right]_{\\pi/4}^{\\pi}=1+\\sqrt2$，合计 $2\\sqrt2\\approx2.828$。", textEn: "The two pieces give $\\sqrt2-1$ and $1+\\sqrt2$, total $2\\sqrt2$." },
    { label: "(b)", labelEn: "(b)", text: "$V=\\pi\\displaystyle\\int_{-b}^{b}a^{2}\\left(1-\\dfrac{y^{2}}{b^{2}}\\right)dy=\\pi a^{2}\\left(2b-\\dfrac{2b}{3}\\right)=\\dfrac{4}{3}\\pi a^{2}b$。", textEn: "$V=\\pi a^{2}\\left(2b-\\dfrac{2b}{3}\\right)=\\dfrac43\\pi a^{2}b$." }
  ]
});

const data = {
  paper: "2026-tsunjin-I",
  section: "",
  note: "2026 年吉隆坡循人中学毕业考 · 高级数学（I）· 试卷一（15 题选择题）与试卷二（12 题作答题，全必答）。原卷第 3 页为标准正态分布表，本站不重复收录。原卷为中文命题，英文为本站翻译。",
  questions: Q
};
fs.writeFileSync("data/questions-2026-tsunjin-I.json", JSON.stringify(data, null, 2) + "\n");
console.log("questions", Q.length);