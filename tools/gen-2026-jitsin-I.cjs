const fs = require("fs");

const Q = [];

/* ================= 试卷一 · 选择题（20 题） ================= */
Q.push({
  no: 1, page: 2, topic: "composite-function", topicZh: "函数值与换元", topicEn: "Function values",
  en: "Given $f(x-1)=2x^{2}-5x+3$, find $f(3)$.",
  zh: "已知 $f(x-1)=2x^{2}-5x+3$，求 $f(3)$ 的值。",
  options: ["$15$", "$4$", "$6$", "$10$"], answer: 0, status: "checked",
  hint: "要 $f(3)$，就让括号里等于 $3$：$x-1=3$，即 $x=4$，直接代右边。不必先求出 $f(x)$。",
  hintEn: "For $f(3)$ you need the bracket to equal $3$: put $x=4$ on the right. No need to find the formula of $f$ first."
});

Q.push({
  no: 2, page: 2, topic: "vectors-parallel", topicZh: "向量平行", topicEn: "Parallel vectors",
  en: "Given $\\underline{a}=3\\underline{i}+4\\underline{j}$ and $\\underline{b}=-2\\underline{i}+6\\underline{j}$. If $k\\underline{a}+\\underline{b}$ is parallel to $2\\underline{i}+3\\underline{j}$, find $k$.",
  zh: "已知 $\\underline{a}=3\\underline{i}+4\\underline{j}$ 及 $\\underline{b}=-2\\underline{i}+6\\underline{j}$，若向量 $k\\underline{a}+\\underline{b}$ 与 $2\\underline{i}+3\\underline{j}$ 互相平行，求 $k$ 的值。",
  options: ["$-18$", "$18$", "$-16$", "$16$"], answer: 1, status: "checked",
  hint: "先写出 $k\\underline{a}+\\underline{b}=(3k-2,\\;4k+6)$，再用「两个向量平行 ⇒ 分量成比例」列方程，交叉相乘即可。",
  hintEn: "Write $k\\underline{a}+\\underline{b}=(3k-2,4k+6)$; parallel vectors have proportional components, so cross-multiply."
});

Q.push({
  no: 3, page: 2, topic: "remainder-theorem", topicZh: "余式定理", topicEn: "Remainder theorem",
  en: "The polynomial $f(x)$ leaves remainder $2x-1$ when divided by $(x+1)(x-2)$, and $f(3)=5$. Find the remainder when $f(x)$ is divided by $(x+1)(x-3)$.",
  zh: "若多项式 $f(x)$ 除以 $(x+1)(x-2)$ 的余式是 $2x-1$，且 $f(3)=5$，求 $f(x)$ 除以 $(x+1)(x-3)$ 的余式。",
  options: ["$-2x+1$", "$-x+1$", "$2x-1$", "$x-1$"], answer: 2, status: "checked",
  hint: "除以二次式，余式设为 $ax+b$。需要两个条件：$f(-1)$ 可直接由旧余式读出（$2(-1)-1$），$f(3)$ 题目已给。",
  hintEn: "The remainder has the form $ax+b$. Two conditions: $f(-1)$ read off from the old remainder, and the given $f(3)$."
});

Q.push({
  no: 4, page: 2, topic: "roots-quadratic", topicZh: "根与系数", topicEn: "Roots and coefficients",
  en: "The roots of $x^{2}-4x-2=0$ are $\\alpha$ and $\\beta$. Form the quadratic equation whose roots are $\\dfrac{1}{\\alpha^{2}}$ and $\\dfrac{1}{\\beta^{2}}$.",
  zh: "设方程式 $x^{2}-4x-2=0$ 的两根为 $\\alpha$ 与 $\\beta$，求以 $\\dfrac{1}{\\alpha^{2}}$ 与 $\\dfrac{1}{\\beta^{2}}$ 为两根的一元二次方程式。",
  options: ["$2x^{2}-9x+1=0$", "$4x^{2}-9x+1=0$", "$2x^{2}-18x+1=0$", "$4x^{2}-18x+1=0$"],
  answer: null, status: "needs-review",
  issue: "按原卷数据重算，新方程式应为 $4x^{2}-20x+1=0$，四个选项都不符；D $4x^{2}-18x+1=0$ 只对应把 $\\alpha^{2}+\\beta^{2}$ 算成 $16+2$ 的情况（应为 $16+4$）。建议核对原卷题目或选项。",
  issueEn: "Recomputing from the printed data gives $4x^{2}-20x+1=0$, which is not among the options; option D corresponds to taking $\\alpha^{2}+\\beta^{2}=16+2$ instead of $16+4$. The question or its options look misprinted — worth checking the paper.",
  hint: "$\\alpha+\\beta=4$，$\\alpha\\beta=-2$。新两根的和 $=\\dfrac{\\alpha^{2}+\\beta^{2}}{(\\alpha\\beta)^{2}}$，积 $=\\dfrac{1}{(\\alpha\\beta)^{2}}$。注意 $\\alpha^{2}+\\beta^{2}=(\\alpha+\\beta)^{2}-2\\alpha\\beta$，第二项是减不是加。",
  hintEn: "$\\alpha+\\beta=4$, $\\alpha\\beta=-2$. The new sum is $\\dfrac{\\alpha^{2}+\\beta^{2}}{(\\alpha\\beta)^{2}}$ and the new product is $\\dfrac{1}{(\\alpha\\beta)^{2}}$, with $\\alpha^{2}+\\beta^{2}=(\\alpha+\\beta)^{2}-2\\alpha\\beta$ — note the minus."
});

Q.push({
  no: 5, page: 2, topic: "series-sum", topicZh: "级数求和", topicEn: "Summing a series",
  en: "Given $a_{k}=(k+1)(k-1)-2k$, find $\\displaystyle\\sum_{k=11}^{50}a_{k}$.",
  zh: "若 $a_{k}=(k+1)(k-1)-2k$，求 $\\displaystyle\\sum_{k=11}^{50}a_{k}$。",
  options: ["$40060$", "$40139$", "$40325$", "$40605$"], answer: 0, status: "checked",
  hint: "先化简通项：$a_{k}=k^{2}-2k-1$，再用 $\\sum k^{2}$、$\\sum k$ 的标准公式。上限是 $50$、下限是 $11$，别把项数当成 $50$ 项。",
  hintEn: "Simplify first: $a_{k}=k^{2}-2k-1$, then use the standard sums. The range runs from $11$ to $50$ — forty terms, not fifty."
});

Q.push({
  no: 6, page: 2, topic: "determinant", topicZh: "行列式", topicEn: "Determinant",
  en: "If $\\begin{vmatrix}x+1&0&0\\\\ x+1&1&-1\\\\ -1&-x&-1\\end{vmatrix}=-4$, find the possible values of $x$.",
  zh: "若行列式 $\\begin{vmatrix}x+1&0&0\\\\ x+1&1&-1\\\\ -1&-x&-1\\end{vmatrix}=-4$，求 $x$ 的可能值。",
  options: ["$3$ 或 $1$ / $3$ or $1$", "$3$ 或 $-1$ / $3$ or $-1$", "$-3$ 或 $1$ / $-3$ or $1$", "$-3$ 或 $-1$ / $-3$ or $-1$"],
  answer: 2, status: "checked",
  hint: "第一行有两个零，直接按第一行展开，剩下的二阶行列式算出来是一个完全平方。",
  hintEn: "The first row has two zeros, so expand along it; the remaining $2\\times2$ determinant is a perfect square."
});

Q.push({
  no: 7, page: 2, topic: "matrix-inverse", topicZh: "逆矩阵", topicEn: "Inverse matrix",
  en: "Given $\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}X=\\begin{pmatrix}3&13\\\\ 1&8\\end{pmatrix}$, find the matrix $X$.",
  zh: "设 $\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}X=\\begin{pmatrix}3&13\\\\ 1&8\\end{pmatrix}$，求矩阵 $X$。",
  options: [
    "$\\begin{pmatrix}3&-2\\\\ -1&3\\end{pmatrix}$",
    "$\\begin{pmatrix}3&2\\\\ -1&3\\end{pmatrix}$",
    "$\\begin{pmatrix}-4&2\\\\ 1&-3\\end{pmatrix}$",
    "$\\begin{pmatrix}4&-2\\\\ -1&3\\end{pmatrix}$"
  ],
  answer: 1, status: "checked",
  hint: "$\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}$ 的行列式是 $1$，逆矩阵几乎不用算就能写出来（换对角线、变号）。",
  hintEn: "The coefficient matrix has determinant $1$, so its inverse is immediate: swap the diagonal and change the signs of the off-diagonal entries."
});

Q.push({
  no: 8, page: 3, topic: "binomial-term", topicZh: "二项展开特定项", topicEn: "A particular binomial term",
  en: "Find the constant term in the expansion of $\\left(x^{2}-\\dfrac{1}{2x}\\right)^{6}$.",
  zh: "求 $\\left(x^{2}-\\dfrac{1}{2x}\\right)^{6}$ 展开式中的常数项。",
  options: ["$-\\dfrac{15}{4}$", "$\\dfrac{15}{4}$", "$-\\dfrac{15}{16}$", "$\\dfrac{15}{16}$"],
  answer: 3, status: "checked",
  hint: "第 $r+1$ 项的次数是 $12-3r$，令它等于 $0$ 得 $r=4$；系数里别忘了 $\\left(-\\dfrac12\\right)^{4}$ 是正数。",
  hintEn: "The $(r+1)$-th term has degree $12-3r$; setting it to zero gives $r=4$. Remember $\\left(-\\tfrac12\\right)^{4}$ is positive."
});

Q.push({
  no: 9, page: 3, topic: "rational-inequality", topicZh: "分式不等式", topicEn: "Rational inequality",
  en: "Solve the inequality $\\dfrac{15}{x-2}<3x-2$.",
  zh: "解不等式 $\\dfrac{15}{x-2}<3x-2$。",
  options: [
    "$-2<x<1,\\ x>\\dfrac{11}{3}$",
    "$-1<x<2,\\ x>\\dfrac{11}{3}$",
    "$x<-2,\\ 1<x<\\dfrac{11}{3}$",
    "$x<-1,\\ 2<x<\\dfrac{11}{3}$"
  ],
  answer: 1, status: "checked",
  hint: "千万不要直接乘 $x-2$（不知正负）。全部移到一边、通分成一个分式，再列出所有零点与断点画符号表。",
  hintEn: "Do not multiply by $x-2$. Move everything to one side, combine into a single fraction, then use a sign chart with every zero and the pole."
});

Q.push({
  no: 10, page: 3, topic: "logarithms", topicZh: "对数", topicEn: "Logarithms",
  en: "If $\\log_{2}x=a$ and $\\log_{5}x=b$, find $\\log(100x)$.",
  zh: "若 $\\log_{2}x=a$ 及 $\\log_{5}x=b$，求 $\\log(100x)$。",
  options: [
    "$\\dfrac{2(a+b)+ab}{a+b}$",
    "$\\dfrac{2+ab}{a+b}$",
    "$\\dfrac{a+b}{2(a+b)+ab}$",
    "$\\dfrac{2+a+b}{2(a+b)+ab}$"
  ],
  answer: 0, status: "checked",
  hint: "关键是先把 $\\log x$ 用 $a,b$ 表示：由换底得 $\\log 2=\\dfrac{\\log x}{a}$、$\\log 5=\\dfrac{\\log x}{b}$，而 $\\log2+\\log5=1$。最后 $\\log(100x)=2+\\log x$。",
  hintEn: "Express $\\log x$ through $a,b$: $\\log2=\\dfrac{\\log x}{a}$, $\\log5=\\dfrac{\\log x}{b}$, and $\\log2+\\log5=1$. Then $\\log(100x)=2+\\log x$."
});

Q.push({
  no: 11, page: 3, topic: "trig-identities", topicZh: "三角函数", topicEn: "Trigonometric ratios",
  en: "Given $a>0$, $b>0$ and $\\cos 50^{\\circ}=\\dfrac{a}{b}$, find $\\cot 130^{\\circ}$.",
  zh: "若 $a>0$，$b>0$ 且 $\\cos 50^{\\circ}=\\dfrac{a}{b}$，求 $\\cot 130^{\\circ}$。",
  options: [
    "$-\\dfrac{b}{\\sqrt{a^{2}+b^{2}}}$",
    "$\\dfrac{a}{\\sqrt{a^{2}+b^{2}}}$",
    "$-\\dfrac{a}{\\sqrt{b^{2}-a^{2}}}$",
    "$\\dfrac{b}{\\sqrt{b^{2}-a^{2}}}$"
  ],
  answer: 2, status: "checked",
  hint: "两次化简：$\\cot130^{\\circ}=\\cot(180^{\\circ}-50^{\\circ})=-\\cot50^{\\circ}$，再画一个 $50^{\\circ}$ 的直角三角形，把 $\\cos50^{\\circ}=\\dfrac{a}{b}$ 当成邻边比斜边。",
  hintEn: "Two steps: $\\cot130^{\\circ}=-\\cot50^{\\circ}$, then draw a right triangle with adjacent $a$, hypotenuse $b$."
});

Q.push({
  no: 12, page: 3, topic: "composite-trig", topicZh: "复合函数与倍角", topicEn: "Composite functions",
  en: "If $f(\\sin 2x)=\\cos 4x$, find the value of $f\\left(\\cos\\dfrac{\\pi}{3}\\right)$.",
  zh: "若 $f(\\sin 2x)=\\cos 4x$，求 $f\\left(\\cos\\dfrac{\\pi}{3}\\right)$ 的值。",
  options: ["$-\\dfrac{\\sqrt{3}}{2}$", "$\\dfrac{\\sqrt{3}}{2}$", "$-\\dfrac{1}{2}$", "$\\dfrac{1}{2}$"],
  answer: 3, status: "checked",
  hint: "用倍角公式把右边写成只含 $\\sin 2x$ 的形式：$\\cos4x=1-2\\sin^{2}2x$，函数关系就出来了。再注意 $\\cos\\dfrac{\\pi}{3}=\\dfrac12$。",
  hintEn: "Rewrite the right side in terms of $\\sin 2x$: $\\cos4x=1-2\\sin^{2}2x$. Then use $\\cos\\dfrac{\\pi}{3}=\\dfrac12$."
});

Q.push({
  no: 13, page: 3, topic: "cosine-rule", topicZh: "余弦定理", topicEn: "Cosine rule",
  en: "The sides of $\\triangle ABC$ are $16$ cm, $21$ cm and $32$ cm. Find the largest interior angle.",
  zh: "在 $\\triangle ABC$ 中，各边长为 $16\\text{ cm}$、$21\\text{ cm}$、$32\\text{ cm}$，求三角形最大的内角。",
  options: ["$119.12^{\\circ}$", "$120.28^{\\circ}$", "$127.54^{\\circ}$", "$130.38^{\\circ}$"],
  answer: 0, status: "checked",
  hint: "最大角对着最长边。余弦定理算出来的 $\\cos C$ 是负数，说明这个角大于 $90^{\\circ}$，可以先把 $90^{\\circ}$ 以下的选项排除。",
  hintEn: "The largest angle faces the longest side. The cosine comes out negative, so the angle exceeds $90^{\\circ}$ — that removes the smaller options at once."
});

Q.push({
  no: 14, page: 3, topic: "circular-permutation", topicZh: "圆桌排列", topicEn: "Circular arrangements",
  en: "2 men and 4 women sit around a round table. If the two men must be separated, how many different seatings are there?",
  zh: "2 男 4 女围着圆桌而坐，若其中 2 男必须相隔而坐，共有多少种不同的坐法？",
  options: ["$12$", "$72$", "$144$", "$288$"],
  answer: 1, status: "checked",
  hint: "先安排女士：圆桌 $n$ 人的排法是 $(n-1)!$。坐好之后桌上出现 $4$ 个空位，男士进空位就自然不相邻。",
  hintEn: "Seat the women first: $(4-1)!$ circular arrangements. That leaves four gaps, and putting the men into two different gaps keeps them apart.",
  alt: { title: "反面算法", titleEn: "Complement", body: "总排法 $(6-1)!=120$，减去两男相邻（把两男捆成一组再内部排列）$2\\times(5-1)!=48$，得 $72$。", bodyEn: "Total $(6-1)!=120$ minus the $2\\times(5-1)!=48$ seatings where the men are together: $72$." }
});

Q.push({
  no: 15, page: 3, topic: "distance-line", topicZh: "点到直线距离", topicEn: "Distance to a line",
  en: "The distance from the point $(2,k)$ to the line $3x+5=4y$ is $\\dfrac{1}{5}$. Find the value of $k$.",
  zh: "若由点 $(2,k)$ 到直线 $3x+5=4y$ 的距离是 $\\dfrac{1}{5}$，求 $k$ 的值。",
  options: ["$3$ 或 $-\\dfrac{5}{2}$ / $3$ or $-\\dfrac52$", "$-3$ 或 $\\dfrac{5}{2}$ / $-3$ or $\\dfrac52$", "$3$ 或 $\\dfrac{5}{2}$ / $3$ or $\\dfrac52$", "$-3$ 或 $-\\dfrac{5}{2}$ / $-3$ or $-\\dfrac52$"],
  answer: 2, status: "checked",
  hint: "先把直线写成 $3x-4y+5=0$，分母是 $\\sqrt{3^{2}+(-4)^{2}}=5$。绝对值方程要拆成两个，漏一个就少一半答案。",
  hintEn: "Write the line as $3x-4y+5=0$; the denominator is $\\sqrt{3^{2}+4^{2}}=5$. Split the absolute-value equation into two cases."
});

Q.push({
  no: 16, page: 3, topic: "collinear", topicZh: "三点共线", topicEn: "Collinear points",
  en: "Given $A(-8,7)$, $B(-p,p+1)$ and $C(1,1)$ are collinear, find the value of $p$.",
  zh: "已知 $A(-8,7)$、$B(-p,p+1)$ 与 $C(1,1)$ 三点共线，求 $p$ 的值。",
  options: ["$-3$", "$-2$", "$3$", "$2$"], answer: 3, status: "checked",
  hint: "共线就是斜率相等：先算 $AC$ 的斜率（两个坐标都已知），再让 $BC$（或 $AB$）的斜率等于它。",
  hintEn: "Collinear means equal gradients: compute the gradient of $AC$, then equate with that of $BC$."
});

Q.push({
  no: 17, page: 4, topic: "limit-rationalise", topicZh: "有理化求极限", topicEn: "Limits by rationalising",
  en: "Find $\\displaystyle\\lim_{x\\to0}\\frac{\\sqrt{x+16}-4}{x}$.",
  zh: "求 $\\displaystyle\\lim_{x\\to0}\\frac{\\sqrt{x+16}-4}{x}$ 的值。",
  options: ["$1$", "$\\dfrac{1}{2}$", "$\\dfrac{1}{8}$", "$\\dfrac{1}{16}$"],
  answer: 2, status: "checked",
  hint: "分子有理化：上下同乘 $\\sqrt{x+16}+4$，分子变成 $x$，正好和分母约掉。也可用 $\\dfrac{1}{2\\sqrt{16}}$ 这条公式秒杀。",
  hintEn: "Multiply top and bottom by $\\sqrt{x+16}+4$; the numerator becomes $x$ and cancels. Equivalently use $\\dfrac{1}{2\\sqrt{16}}$."
});

Q.push({
  no: 18, page: 4, topic: "trig-integral", topicZh: "三角函数积分", topicEn: "Integrating a product of cosines",
  en: "Find $\\displaystyle\\int 2\\cos 4x\\cos 2x\\,dx$.",
  zh: "求 $\\displaystyle\\int 2\\cos 4x\\cos 2x\\,dx$。",
  options: [
    "$\\dfrac{1}{6}\\sin 6x+\\dfrac{1}{2}\\sin 2x+C$",
    "$\\dfrac{1}{3}\\sin 3x+\\sin x+C$",
    "$-\\dfrac{1}{6}\\sin 6x-\\dfrac{1}{2}\\sin 2x+C$",
    "$-\\dfrac{1}{3}\\sin 3x-\\sin x+C$"
  ],
  answer: 0, status: "checked",
  hint: "积化和差：$2\\cos A\\cos B=\\cos(A+B)+\\cos(A-B)$，把它变成两个单独的余弦再积分，注意每个系数都要除以新的角系数。",
  hintEn: "Product-to-sum: $2\\cos A\\cos B=\\cos(A+B)+\\cos(A-B)$. Integrate the two cosines separately, dividing each by its new angular frequency.",
  alt: { title: "先求导验证", titleEn: "Differentiate back", body: "考场上来不及积，可以对选项求导：只有 $\\dfrac16\\sin6x+\\dfrac12\\sin2x$ 求导后得到 $\\cos6x+\\cos2x$，正好等于被积函数。", bodyEn: "If time is short, differentiate the options: only $\\dfrac16\\sin6x+\\dfrac12\\sin2x$ gives $\\cos6x+\\cos2x$, which is the integrand." }
});

Q.push({
  no: 19, page: 4, topic: "related-rates", topicZh: "相关变化率", topicEn: "Related rates",
  en: "The surface area of a sphere increases at $5\\text{ cm}^{2}\\text{s}^{-1}$. Find the rate of change of its radius when the radius is $5$ cm (in $\\text{cm}\\,\\text{s}^{-1}$).",
  zh: "一圆球体的表面积以 $5\\text{ cm}^{2}\\text{s}^{-1}$ 的速率增加，求半径为 $5\\text{ cm}$ 时该球体的半径的变化率（单位为 $\\text{cm}\\,\\text{s}^{-1}$）。",
  options: ["$\\dfrac{1}{10\\pi}$", "$\\dfrac{1}{8\\pi}$", "$\\dfrac{1}{6\\pi}$", "$\\dfrac{1}{4\\pi}$"],
  answer: 1, status: "checked",
  hint: "$S=4\\pi r^{2}$，两边对时间求导得 $\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}$，再代 $r=5$。",
  hintEn: "Differentiate $S=4\\pi r^{2}$ with respect to time: $\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}$, then substitute $r=5$."
});

Q.push({
  no: 20, page: 4, topic: "definite-integral", topicZh: "定积分换元", topicEn: "Definite integrals",
  en: "Given $\\displaystyle\\int_{0}^{2}f(x)\\,dx=4\\pi$, find $\\displaystyle\\int_{0}^{\\frac{2}{\\pi}}f(\\pi x)\\,dx$.",
  zh: "已知 $\\displaystyle\\int_{0}^{2}f(x)\\,dx=4\\pi$，求 $\\displaystyle\\int_{0}^{\\frac{2}{\\pi}}f(\\pi x)\\,dx$。",
  options: ["$\\dfrac{4}{\\pi}$", "$\\dfrac{2}{\\pi}$", "$2$", "$4$"], answer: 3, status: "checked",
  hint: "令 $u=\\pi x$，则 $dx=\\dfrac{du}{\\pi}$，上限跟着变：$x=\\dfrac{2}{\\pi}$ 对应 $u=2$。别忘了分母那个 $\\pi$ 要进到答案里。",
  hintEn: "Put $u=\\pi x$, so $dx=\\dfrac{du}{\\pi}$ and the limits become $0$ to $2$. The extra $\\pi$ decides between the options."
});

/* ================= 试卷二 · 甲组（必答，5 题） ================= */
Q.push({
  no: 21, label: "1", page: 5, section: "p2a", status: "checked", marks: "4%",
  topic: "cramers-rule", topicZh: "克拉曼法则", topicEn: "Cramer's rule",
  en: "Use Cramer's rule to solve the system $\\begin{cases}x-y+2z=5\\\\ x+2y-z=2\\\\ 3x+y=5\\end{cases}$",
  zh: "试以克拉曼法则解联立方程式 $\\begin{cases}x-y+2z=5\\\\ x+2y-z=2\\\\ 3x+y=5\\end{cases}$",
  hint: "先算系数行列式 $D$，再用常数列分别替换三列得 $D_x,D_y,D_z$，最后 $x=\\dfrac{D_x}{D}$。第三行缺 $z$，那格补 $0$。",
  hintEn: "Compute $D$, then replace each column by the constants to get $D_x,D_y,D_z$ and divide. The third equation has no $z$, so that entry is $0$.",
  solution: [
    { label: "行列式", labelEn: "Determinants", text: "$D=-6$，$D_x=-6$，$D_y=-12$，$D_z=-18$。", textEn: "$D=-6$, $D_x=-6$, $D_y=-12$, $D_z=-18$." },
    { label: "答案", labelEn: "Answer", text: "$x=1$，$y=2$，$z=3$（代回三式均成立）。", textEn: "$x=1$, $y=2$, $z=3$ — substituting back checks out in all three equations." }
  ]
});

Q.push({
  no: 22, label: "2", page: 5, section: "p2a", status: "checked", marks: "4%",
  topic: "half-angle", topicZh: "半角公式", topicEn: "Half-angle formulas",
  en: "Given $\\cos\\alpha=-\\dfrac{3}{5}$ and $\\pi<\\alpha<\\dfrac{3\\pi}{2}$, find the value of $\\cot^{2}\\dfrac{\\alpha}{2}+\\operatorname{cosec}^{2}\\dfrac{\\alpha}{2}$.",
  zh: "设 $\\cos\\alpha=-\\dfrac{3}{5}$，且 $\\pi<\\alpha<\\dfrac{3\\pi}{2}$，求 $\\cot^{2}\\dfrac{\\alpha}{2}+\\operatorname{cosec}^{2}\\dfrac{\\alpha}{2}$ 的值。",
  hint: "把 $\\dfrac{\\alpha}{2}$ 看成一个新角 $t$，先用 $\\cos\\alpha=2\\cos^{2}t-1$ 求 $\\cos t$、$\\sin t$ 的具体值（含正负号！），再代。",
  hintEn: "Let $t=\\dfrac{\\alpha}{2}$; get $\\cos t$ and $\\sin t$ from $\\cos\\alpha=2\\cos^{2}t-1$, watching the signs, then substitute.",
  solution: [
    { label: "角度范围", labelEn: "Range", text: "$\\dfrac{\\pi}{2}<t<\\dfrac{3\\pi}{4}$，故 $\\sin t>0$，$\\cos t<0$。", textEn: "$\\dfrac{\\pi}{2}<t<\\dfrac{3\\pi}{4}$, so $\\sin t>0$ and $\\cos t<0$." },
    { label: "求值", labelEn: "Values", text: "$\\cos^{2}t=\\dfrac{1+\\cos\\alpha}{2}=\\dfrac{1}{5}$，$\\sin^{2}t=\\dfrac{4}{5}$，即 $\\cos t=-\\dfrac{1}{\\sqrt5}$，$\\sin t=\\dfrac{2}{\\sqrt5}$。", textEn: "$\\cos^{2}t=\\dfrac{1}{5}$ and $\\sin^{2}t=\\dfrac{4}{5}$." },
    { label: "答案", labelEn: "Answer", text: "$\\cot^{2}t=\\dfrac{1}{4}$，$\\operatorname{cosec}^{2}t=\\dfrac{5}{4}$，和为 $\\dfrac{3}{2}$。", textEn: "$\\cot^{2}t=\\dfrac14$, $\\operatorname{cosec}^{2}t=\\dfrac54$, sum $=\\dfrac32$." }
  ]
});

Q.push({
  no: 23, label: "3", page: 5, section: "p2a", status: "checked", marks: "4%",
  topic: "factor-theorem", topicZh: "因式定理", topicEn: "Factor theorem",
  en: "Given that $x-1$ divides the polynomial $f(x)=x^{3}+x^{2}+ax+2$ exactly, find $a$; hence solve $f(x)=0$.",
  zh: "已知 $x-1$ 能整除多项式 $f(x)=x^{3}+x^{2}+ax+2$，求 $a$ 之值。据此，解 $f(x)=0$。",
  hint: "整除 ⇒ $f(1)=0$，解出 $a$ 后做长除或对比系数分解，剩下的是二次式，用公式解到底。",
  hintEn: "Exact division means $f(1)=0$, which gives $a$. Then divide out $x-1$ and solve the remaining quadratic.",
  solution: [
    { label: "求 a", labelEn: "Find a", text: "$f(1)=1+1+a+2=0\\Rightarrow a=-4$。", textEn: "$f(1)=4+a=0$, so $a=-4$." },
    { label: "分解", labelEn: "Factorise", text: "$f(x)=(x-1)(x^{2}+2x-2)$。", textEn: "$f(x)=(x-1)(x^{2}+2x-2)$." },
    { label: "答案", labelEn: "Roots", text: "$x=1$ 或 $x=-1\\pm\\sqrt3$。", textEn: "$x=1$ or $x=-1\\pm\\sqrt3$." }
  ]
});

Q.push({
  no: 24, label: "4", page: 5, section: "p2a", status: "checked", marks: "4%",
  topic: "line-equation", topicZh: "直线方程", topicEn: "Equation of a line",
  en: "Find the equation of the line through $P(3,-1)$ that is parallel to the line $2x-y+5=0$.",
  zh: "求通过点 $P(3,-1)$ 且与直线 $2x-y+5=0$ 互相平行的直线方程式。",
  hint: "平行 ⇒ 系数照抄，只改常数项：写成 $2x-y+c=0$，再代点求 $c$。",
  hintEn: "Parallel lines share the coefficients: write $2x-y+c=0$ and fix $c$ with the point."
});

Q.push({
  no: 25, label: "5", page: 5, section: "p2a", status: "checked", marks: "4%",
  topic: "implicit-diff", topicZh: "隐函数求导与法线", topicEn: "Implicit differentiation and normals",
  en: "Find the equation of the normal to the curve $x^{2}-xy+y^{2}=7$ at the point $(-2,-3)$.",
  zh: "试求曲线 $x^{2}-xy+y^{2}=7$ 在点 $(-2,-3)$ 处的法线方程式。",
  hint: "两边对 $x$ 隐函数求导时，$-xy$ 要用乘积法则；解出 $\\dfrac{dy}{dx}$ 后代点得切线斜率，法线斜率取负倒数。",
  hintEn: "Differentiate implicitly — the $-xy$ term needs the product rule. The normal slope is the negative reciprocal of the tangent slope.",
  solution: [
    { label: "求导", labelEn: "Derivative", text: "$2x-y-xy'+2yy'=0\\Rightarrow y'=\\dfrac{y-2x}{2y-x}$，在 $(-2,-3)$ 得 $-\\dfrac14$。", textEn: "$y'=\\dfrac{y-2x}{2y-x}$, which is $-\\dfrac14$ at $(-2,-3)$." },
    { label: "法线", labelEn: "Normal", text: "法线斜率 $4$：$y+3=4(x+2)$，即 $y=4x+5$。", textEn: "Normal slope $4$: $y+3=4(x+2)$, i.e. $y=4x+5$." }
  ]
});

/* ================= 试卷二 · 乙组（七选四） ================= */
Q.push({
  no: 26, label: "6", page: 5, section: "p2b", status: "checked", marks: "10%",
  topic: "surds-exp-log", topicZh: "根式、指数与反函数", topicEn: "Surds, indices and inverse functions",
  en: "Answer all three parts.",
  zh: "回答以下三部分。",
  parts: [
    { label: "(a)", marks: "3%", en: "Show that $\\dfrac{33-19\\sqrt3}{3+\\sqrt3}=26-15\\sqrt3$; hence, without a calculator, find the value of $\\sqrt{\\dfrac{33-19\\sqrt3}{3+\\sqrt3}}$.", zh: "试证明 $\\dfrac{33-19\\sqrt3}{3+\\sqrt3}=26-15\\sqrt3$。据此，不使用计算机，求 $\\sqrt{\\dfrac{33-19\\sqrt3}{3+\\sqrt3}}$ 之值。" },
    { label: "(b)", marks: "4%", en: "Solve the equation $2^{2x+3}-2^{x}=1-2^{x+3}$.", zh: "解方程式 $2^{2x+3}-2^{x}=1-2^{x+3}$。" },
    { label: "(c)", marks: "3%", en: "Given $g\\circ f(x)=\\dfrac{2x-1}{x+3}$, $x\\ne-3$, find $\\left(f^{-1}\\circ g^{-1}\\right)(x)$.", zh: "已知 $g\\circ f(x)=\\dfrac{2x-1}{x+3}$，$x\\ne-3$，求函数 $\\left(f^{-1}\\circ g^{-1}\\right)(x)$。" }
  ],
  hint: "(a) 分母有理化，乘 $3-\\sqrt3$；开方时把 $26-15\\sqrt3$ 凑成 $\\dfrac{(3\\sqrt3-5)^{2}}{2}$。(b) 令 $t=2^{x}$，整个方程变成一元二次。(c) $f^{-1}\\circ g^{-1}=(g\\circ f)^{-1}$，只需把 $g\\circ f$ 反解一次。",
  hintEn: "(a) Rationalise, then write $26-15\\sqrt3=\\dfrac{(3\\sqrt3-5)^{2}}{2}$. (b) Put $t=2^{x}$ and it becomes a quadratic. (c) $f^{-1}\\circ g^{-1}=(g\\circ f)^{-1}$ — just invert the composite once.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "分子分母乘 $3-\\sqrt3$：$\\dfrac{(33-19\\sqrt3)(3-\\sqrt3)}{6}=\\dfrac{156-90\\sqrt3}{6}=26-15\\sqrt3$。又 $26-15\\sqrt3=\\dfrac{(3\\sqrt3-5)^{2}}{2}$，故所求 $=\\dfrac{3\\sqrt3-5}{\\sqrt2}=\\dfrac{3\\sqrt6-5\\sqrt2}{2}\\approx0.139$。", textEn: "Rationalising gives $26-15\\sqrt3=\\dfrac{(3\\sqrt3-5)^{2}}{2}$, so the root is $\\dfrac{3\\sqrt6-5\\sqrt2}{2}\\approx0.139$." },
    { label: "(b)", labelEn: "(b)", text: "令 $t=2^{x}>0$：$8t^{2}-t=1-8t\\Rightarrow 8t^{2}+7t-1=0\\Rightarrow(8t-1)(t+1)=0$，取 $t=\\dfrac18=2^{-3}$，故 $x=-3$。", textEn: "$8t^{2}+7t-1=0$ gives $t=\\dfrac18$, so $x=-3$." },
    { label: "(c)", labelEn: "(c)", text: "令 $y=\\dfrac{2x-1}{x+3}$，反解：$yx+3y=2x-1\\Rightarrow x=\\dfrac{3y+1}{2-y}$。故 $\\left(f^{-1}\\circ g^{-1}\\right)(x)=\\dfrac{3x+1}{2-x}$，$x\\ne2$。", textEn: "Inverting $y=\\dfrac{2x-1}{x+3}$ gives $x=\\dfrac{3y+1}{2-y}$, so the answer is $\\dfrac{3x+1}{2-x}$, $x\\ne2$." }
  ]
});

Q.push({
  no: 27, label: "7", page: 6, section: "p2b", status: "checked", marks: "10%",
  topic: "log-proof-ineq-binomial", topicZh: "对数证明、分式不等式与二项式", topicEn: "Log proof, inequality, binomial",
  en: "Answer all three parts.",
  zh: "回答以下三部分。",
  parts: [
    { label: "(a)", marks: "3%", en: "Given $a^{2}+b^{2}=7ab$, prove that $\\log\\left[\\dfrac{1}{3}(a+b)\\right]=\\dfrac{1}{2}(\\log a+\\log b)$.", zh: "已知 $a^{2}+b^{2}=7ab$，证明 $\\log\\left[\\dfrac{1}{3}(a+b)\\right]=\\dfrac{1}{2}(\\log a+\\log b)$。" },
    { label: "(b)", marks: "4%", en: "Solve the inequality $\\dfrac{(2x+1)^{2}(x^{2}+3x)}{x+1}\\le\\dfrac{10(4x^{2}+4x+1)}{x+1}$.", zh: "解不等式 $\\dfrac{(2x+1)^{2}(x^{2}+3x)}{x+1}\\le\\dfrac{10(4x^{2}+4x+1)}{x+1}$。" },
    { label: "(c)", marks: "3%", en: "If $(1+2x)(1-2x)^{6}=1+ax+bx^{2}+\\cdots$, find $a+b$.", zh: "若 $(1+2x)(1-2x)^{6}=1+ax+bx^{2}+\\cdots$，求 $a+b$ 的值。" }
  ],
  hint: "(a) 由 $a^{2}+b^{2}=7ab$ 推出 $(a+b)^{2}=9ab$，再开根取对数。(b) 先认出 $4x^{2}+4x+1=(2x+1)^{2}$，两边就能约掉，剩下的只是一个「二次除一次」的符号表。(c) 只需 $(1-2x)^{6}$ 的前三项。",
  hintEn: "(a) From $a^{2}+b^{2}=7ab$ get $(a+b)^{2}=9ab$. (b) Note $4x^{2}+4x+1=(2x+1)^{2}$, cancel it, then use a sign chart. (c) Only the first three terms of $(1-2x)^{6}$ matter.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$(a+b)^{2}=a^{2}+2ab+b^{2}=9ab\\Rightarrow a+b=3\\sqrt{ab}\\Rightarrow\\dfrac{a+b}{3}=\\sqrt{ab}$，两边取对数即得。", textEn: "$(a+b)^{2}=9ab$, so $\\dfrac{a+b}{3}=\\sqrt{ab}$; taking logs gives the result." },
    { label: "(b)", labelEn: "(b)", text: "约去 $(2x+1)^{2}$ 得 $\\dfrac{x^{2}+3x-10}{x+1}\\le0$，即 $\\dfrac{(x+5)(x-2)}{x+1}\\le0$，解得 $x\\le-5$ 或 $-1<x\\le2$（$x=-\\dfrac12$ 也满足，已含在内）。", textEn: "Cancelling leaves $\\dfrac{(x+5)(x-2)}{x+1}\\le0$, so $x\\le-5$ or $-1<x\\le2$." },
    { label: "(c)", labelEn: "(c)", text: "$(1-2x)^{6}=1-12x+60x^{2}-\\cdots$，乘上 $(1+2x)$：$a=-12+2=-10$，$b=60-24=36$，故 $a+b=26$。", textEn: "$(1-2x)^{6}=1-12x+60x^{2}-\\cdots$; multiplying gives $a=-10$, $b=36$, so $a+b=26$." }
  ]
});

Q.push({
  no: 28, label: "8", page: 6, section: "p2b", status: "checked", marks: "10%",
  topic: "vectors-circle", topicZh: "向量与圆", topicEn: "Vectors and circles",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)(i)", marks: "3%", en: "With $O$ as origin, $P(-1,2)$ and $Q(2,4)$. Find $\\angle POQ$ (2 decimal places).", zh: "已知 $O$ 为原点，$P$、$Q$ 两点的坐标分别为 $(-1,2)$ 及 $(2,4)$。求 $\\angle POQ$。（答案准确至两位小数）" },
    { label: "(a)(ii)", marks: "3%", en: "If the vector $\\overrightarrow{OP}+k\\overrightarrow{PQ}$ is perpendicular to $\\overrightarrow{PQ}$, find $k$.", zh: "若向量 $\\overrightarrow{OP}+k\\overrightarrow{PQ}$ 与 $\\overrightarrow{PQ}$ 互相垂直，求 $k$ 的值。" },
    { label: "(b)", marks: "4%", en: "Find the equation of the circle passing through $(-1,1)$ and $(1,3)$ whose centre lies on the $x$-axis.", zh: "求过点 $(-1,1)$ 及 $(1,3)$ 且圆心在 $x$ 轴的圆的方程式。" }
  ],
  hint: "(a)(i) 用 $\\cos\\theta=\\dfrac{\\vec u\\cdot\\vec v}{|\\vec u||\\vec v|}$，注意 $|\\overrightarrow{OQ}|=2\\sqrt5$。(ii) 先算出这个向量，再点乘 $\\overrightarrow{PQ}$ 令其为 $0$。(b) 圆心在 $x$ 轴就设 $(h,0)$，两点到圆心等距列一个方程。",
  hintEn: "(a)(i) Use the dot-product formula. (ii) Form the vector, then set its dot product with $\\overrightarrow{PQ}$ to zero. (b) Put the centre at $(h,0)$ and equate the two distances.",
  solution: [
    { label: "(a)(i)", labelEn: "(a)(i)", text: "$\\cos\\angle POQ=\\dfrac{-2+8}{\\sqrt5\\cdot2\\sqrt5}=0.6$，故 $\\angle POQ=53.13^{\\circ}$。", textEn: "$\\cos\\angle POQ=0.6$, so the angle is $53.13^{\\circ}$." },
    { label: "(a)(ii)", labelEn: "(a)(ii)", text: "$\\overrightarrow{PQ}=(3,2)$，$\\overrightarrow{OP}+k\\overrightarrow{PQ}=(-1+3k,2+2k)$；点乘为 $3(-1+3k)+2(2+2k)=1+13k=0\\Rightarrow k=-\\dfrac{1}{13}$。", textEn: "$3(-1+3k)+2(2+2k)=1+13k=0$, so $k=-\\dfrac1{13}$." },
    { label: "(b)", labelEn: "(b)", text: "$(h+1)^{2}+1=(h-1)^{2}+9\\Rightarrow h=2$，$r^{2}=10$，圆为 $(x-2)^{2}+y^{2}=10$。", textEn: "$h=2$ and $r^{2}=10$, giving $(x-2)^{2}+y^{2}=10$." }
  ]
});

Q.push({
  no: 29, label: "9", page: 6, section: "p2b", status: "checked", marks: "10%",
  topic: "trig-proof-equation", topicZh: "三角恒等式与三角方程", topicEn: "Identity proof and trig equations",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "4%", en: "Prove that $\\dfrac{\\cos A+\\sin A}{\\cos A-\\sin A}=\\sec 2A+\\tan 2A$. Hence, without a calculator, find the value of $\\sec2\\theta+\\tan2\\theta$ when $\\tan\\theta=\\dfrac34$ and $\\pi<\\theta<\\dfrac{3\\pi}{2}$.", zh: "证明 $\\dfrac{\\cos A+\\sin A}{\\cos A-\\sin A}=\\sec 2A+\\tan 2A$。据此，不许用计算机，若 $\\tan\\theta=\\dfrac34$ 且 $\\pi<\\theta<\\dfrac{3\\pi}{2}$，求 $\\sec2\\theta+\\tan2\\theta$ 的值。" },
    { label: "(b)", marks: "6%", en: "Given $\\sin^{2}\\theta+\\cos^{2}\\theta=1$, prove $1+\\tan^{2}\\theta=\\sec^{2}\\theta$. Hence solve $4\\sin^{2}\\theta-5\\sin\\theta\\cos\\theta-\\cos^{2}\\theta=1$ for $0^{\\circ}<\\theta<360^{\\circ}$ (2 decimal places).", zh: "已知 $\\sin^{2}\\theta+\\cos^{2}\\theta=1$，证明 $1+\\tan^{2}\\theta=\\sec^{2}\\theta$。据此，解方程式 $4\\sin^{2}\\theta-5\\sin\\theta\\cos\\theta-\\cos^{2}\\theta=1$，式中 $0^{\\circ}<\\theta<360^{\\circ}$。（答案准确至两位小数）" }
  ],
  hint: "(a) 关键是「用已有的左边」，把 $\\theta$ 直接代 $\\dfrac{\\cos\\theta+\\sin\\theta}{\\cos\\theta-\\sin\\theta}$，比从 $\\tan2\\theta$ 绕过去快得多；先按象限定 $\\sin\\theta,\\cos\\theta$ 的符号。(b) 把右边的 $1$ 换成 $\\sin^{2}+\\cos^{2}$，整理成齐次式后同除 $\\cos^{2}\\theta$ 得 $\\tan$ 的二次方程，两个根对应四条解。",
  hintEn: "(a) Substitute $\\theta$ straight into the left side — faster than expanding $\\tan2\\theta$; fix the signs by quadrant first. (b) Replace $1$ by $\\sin^{2}+\\cos^{2}$, divide by $\\cos^{2}\\theta$ to get a quadratic in $\\tan\\theta$, giving four solutions.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "左边上下乘 $\\cos A+\\sin A$：$\\dfrac{1+2\\sin A\\cos A}{\\cos^{2}A-\\sin^{2}A}=\\dfrac{1+\\sin2A}{\\cos2A}=\\sec2A+\\tan2A$。第三象限 $\\sin\\theta=-\\dfrac35$，$\\cos\\theta=-\\dfrac45$，代入左边得 $\\dfrac{-4/5-3/5}{-4/5+3/5}=7$。", textEn: "Multiplying numerator and denominator by $\\cos A+\\sin A$ gives $\\dfrac{1+\\sin2A}{\\cos2A}$. With $\\sin\\theta=-\\dfrac35$, $\\cos\\theta=-\\dfrac45$ the value is $7$." },
    { label: "(b) 证明", labelEn: "(b) Proof", text: "$\\sin^{2}+\\cos^{2}=1$ 两边除 $\\cos^{2}\\theta$，得 $\\tan^{2}\\theta+1=\\sec^{2}\\theta$。", textEn: "Divide $\\sin^{2}+\\cos^{2}=1$ by $\\cos^{2}\\theta$." },
    { label: "(b) 求解", labelEn: "(b) Solve", text: "$4s^{2}-5sc-c^{2}=s^{2}+c^{2}\\Rightarrow3s^{2}-5sc-2c^{2}=0\\Rightarrow(3s+c)(s-2c)=0$。$\\tan\\theta=-\\dfrac13$ 或 $2$，得 $\\theta=161.57^{\\circ},341.57^{\\circ},63.43^{\\circ},243.43^{\\circ}$。", textEn: "$(3\\sin\\theta+\\cos\\theta)(\\sin\\theta-2\\cos\\theta)=0$, so $\\tan\\theta=-\\dfrac13$ or $2$, giving $63.43^{\\circ},161.57^{\\circ},243.43^{\\circ},341.57^{\\circ}$." }
  ]
});

Q.push({
  no: 30, label: "10", page: 6, section: "p2b", status: "checked", marks: "10%",
  topic: "differentiation-application", topicZh: "微分与驻点", topicEn: "Differentiation and stationary points",
  en: "Answer both parts.",
  zh: "回答以下两部分。",
  parts: [
    { label: "(a)", marks: "6%", en: "Given $y=2x^{2}e^{3x}$, find $\\dfrac{dy}{dx}$; hence evaluate $\\displaystyle\\int_{0}^{1}x(3x+2)e^{3x}\\,dx$.", zh: "已知 $y=2x^{2}e^{3x}$，求 $\\dfrac{dy}{dx}$。据此，求 $\\displaystyle\\int_{0}^{1}x(3x+2)e^{3x}\\,dx$ 的值。" },
    { label: "(b)", marks: "4%", en: "Find the stationary point of the curve $y=\\dfrac{x}{\\ln x}$ and determine whether it is a maximum or a minimum.", zh: "求曲线 $y=\\dfrac{x}{\\ln x}$ 的驻点，并判别其为极大值点或极小值点。" }
  ],
  hint: "(a) 先用乘积法则求 $\\dfrac{dy}{dx}$，你会发现它正好是被积函数的两倍——这题不是让你分部积分，而是让你「看出」原函数。(b) 商法则求导，驻点在 $\\ln x=1$；判断极值看导数在 $x=e$ 左右的正负。",
  hintEn: "(a) The product rule gives something exactly twice the integrand — you are meant to spot the antiderivative, not integrate by parts. (b) Quotient rule; the stationary point is at $\\ln x=1$, and the sign of the derivative either side decides max or min.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$\\dfrac{dy}{dx}=4xe^{3x}+6x^{2}e^{3x}=2xe^{3x}(3x+2)=(6x^{2}+4x)e^{3x}$。而 $x(3x+2)e^{3x}=\\dfrac12\\dfrac{dy}{dx}$，故积分 $=\\dfrac12\\left[2x^{2}e^{3x}\\right]_{0}^{1}=e^{3}\\approx20.09$。", textEn: "$\\dfrac{dy}{dx}=2xe^{3x}(3x+2)$, so the integrand is half of it; the integral is $\\dfrac12[2x^{2}e^{3x}]_{0}^{1}=e^{3}\\approx20.09$." },
    { label: "(b)", labelEn: "(b)", text: "$y'=\\dfrac{\\ln x-1}{(\\ln x)^{2}}=0\\Rightarrow x=e$，$y=e$。$x<e$ 时 $y'<0$，$x>e$ 时 $y'>0$，故 $(e,e)$ 为极小值点，极小值 $e$。", textEn: "$y'=\\dfrac{\\ln x-1}{(\\ln x)^{2}}=0$ at $x=e$; the derivative changes from negative to positive, so $(e,e)$ is a minimum with value $e$." }
  ]
});

Q.push({
  no: 31, label: "11", page: 7, section: "p2b", status: "checked", marks: "10%",
  topic: "index-permutation-probability", topicZh: "指数、排列与概率", topicEn: "Index numbers, counting, probability",
  en: "Answer all three parts.",
  zh: "回答以下三部分。",
  parts: [
    { label: "(a)", marks: "5%", en: "Table 1 gives the 2012 and 2013 prices (RM) of five items, with price indices and weights. Using 2012 as base year: A 3.00→4.50, index 150, weight 33; B $x$→0.70, index 175, weight 15; C 2.00→2.75, index $y$, weight 24; D 5.00→$z$, index 120, weight 12; E 4.00→5.00, index 125, weight 30. (i) Find $x$, $y$, $z$; (ii) find the 2013 cost-of-living index (2 decimal places).", zh: "表 1 所示 2012 年及 2013 年的 5 种用品的开支：A 3.00→4.50，价比 150，权数 33；B $x$→0.70，价比 175，权数 15；C 2.00→2.75，价比 $y$，权数 24；D 5.00→$z$，价比 120，权数 12；E 4.00→5.00，价比 125，权数 30。以 2012 年为基期，求 (i) $x$、$y$ 及 $z$ 的值；(ii) 2013 年的生活费指数。（答案准确至两位小数）" },
    { label: "(b)", marks: "3%", en: "How many distinct 4-digit even numbers are there between 4000 and 7000?", zh: "在 4000 和 7000 之间，共有多少个不重复的四位偶数？" },
    { label: "(c)", marks: "2%", en: "The survival rate of a type of seed is 80%. Find the probability that at least 2 of 10 seeds survive (4 decimal places).", zh: "已知某种植物种子的生存率为 80%，求 10 粒种子中至少有 2 粒种子能生存的概率。（答案准确至四位小数）" }
  ],
  hint: "(a) 价比 $=\\dfrac{\\text{当年价}}{\\text{基期价}}\\times100$，三个未知数各用一个式子就能反推；加权指数 $=\\dfrac{\\sum IW}{\\sum W}$。(b) 千位只能是 $4,5,6$，但要分「千位是偶数」和「千位是奇数」两种情况，个位的可选数字个数不同。(c) 「至少 2 粒」用反面：$1-P(0)-P(1)$，比逐项加十次快。",
  hintEn: "(a) Index $=\\dfrac{\\text{price}}{\\text{base price}}\\times100$; the weighted index is $\\dfrac{\\sum IW}{\\sum W}$. (b) The thousands digit is 4, 5 or 6, but even and odd thousands behave differently for the units digit. (c) Use the complement: $1-P(0)-P(1)$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$175=\\dfrac{0.70}{x}\\times100\\Rightarrow x=0.40$；$y=\\dfrac{2.75}{2.00}\\times100=137.5$；$120=\\dfrac{z}{5.00}\\times100\\Rightarrow z=6.00$。指数 $=\\dfrac{150(33)+175(15)+137.5(24)+120(12)+125(30)}{114}=\\dfrac{16065}{114}=140.92$。", textEn: "$x=0.40$, $y=137.5$, $z=6.00$; the weighted index is $\\dfrac{16065}{114}=140.92$." },
    { label: "(b)", labelEn: "(b)", text: "千位 $4$ 或 $6$（偶）：个位剩 $3$ 个偶数，中间两位 $8\\times7$，共 $2\\times3\\times56=336$；千位 $5$（奇）：个位 $5$ 个偶数，共 $5\\times56=280$。合计 $616$。", textEn: "Even thousands give $2\\times3\\times56=336$; the odd thousand gives $5\\times56=280$; total $616$." },
    { label: "(c)", labelEn: "(c)", text: "$P=1-0.2^{10}-\\dbinom{10}{1}(0.8)(0.2)^{9}=1-4.1984\\times10^{-6}\\approx0.99999$（四位小数记作 $1.0000$）。", textEn: "$P=1-0.2^{10}-10(0.8)(0.2)^{9}\\approx0.99999$, i.e. $1.0000$ to 4 d.p." }
  ]
});

Q.push({
  no: 32, label: "12", page: 7, section: "p2b", status: "checked", marks: "10%",
  topic: "area-volume", topicZh: "面积与旋转体体积", topicEn: "Area and volume of revolution",
  figure: { src: "fig-q12-1.webp", alt: "图 1：y=2cosπx 与 y=3x 所围阴影区域", caption: "原卷 图 1" },
  en: "Figure 1 shows the region bounded by the curve $y=2\\cos\\pi x$ and the line $y=3x$.",
  zh: "图 1 所示由曲线 $y=2\\cos\\pi x$ 及直线 $y=3x$ 所围成的面积。",
  parts: [
    { label: "(a)", marks: "2%", en: "Prove that the $x$-coordinate of the point $A$ is $\\dfrac{1}{3}$.", zh: "证明点 $A$ 的 $x$ 坐标为 $\\dfrac{1}{3}$。" },
    { label: "(b)", marks: "3%", en: "Find the area of the shaded region.", zh: "求阴影部分面积。" },
    { label: "(c)", marks: "5%", en: "Find the volume of the solid formed when the shaded region is rotated through $360^{\\circ}$ about the $x$-axis.", zh: "求阴影部分面积绕 $x$ 轴旋转 $360^{\\circ}$ 所形成的立体体积。" }
  ],
  hint: "(a) $A$ 是交点，$x=\\dfrac13$ 时 $2\\cos\\dfrac{\\pi}{3}=1=3\\cdot\\dfrac13$ 正好成立；要「证明」得再说一句唯一性（左边递减、右边递增）。(b) 上减下：$\\displaystyle\\int_{0}^{1/3}(2\\cos\\pi x-3x)\\,dx$。(c) 体积是 $\\pi\\displaystyle\\int_{0}^{1/3}\\left[(2\\cos\\pi x)^{2}-(3x)^{2}\\right]dx$，$(\\cos\\pi x)^{2}$ 要用降次公式才能积。",
  hintEn: "(a) $A$ is an intersection; check $x=\\dfrac13$ and add one line on uniqueness. (b) Upper minus lower. (c) Washer method; you will need to linearise $\\cos^{2}\\pi x$.",
  solution: [
    { label: "(a)", labelEn: "(a)", text: "$x=\\dfrac13$ 时 $2\\cos\\dfrac{\\pi}{3}=1=3\\cdot\\dfrac13$，故 $A$ 在 $x=\\dfrac13$ 处；又在 $\\left[0,\\dfrac13\\right]$ 上 $2\\cos\\pi x$ 递减、$3x$ 递增，交点唯一。", textEn: "At $x=\\dfrac13$, $2\\cos\\dfrac{\\pi}{3}=1=3\\cdot\\dfrac13$; also the cosine decreases and $3x$ increases, so the intersection is unique." },
    { label: "(b)", labelEn: "(b)", text: "$\\displaystyle\\int_{0}^{1/3}(2\\cos\\pi x-3x)dx=\\left[\\dfrac{2}{\\pi}\\sin\\pi x-\\dfrac32x^{2}\\right]_{0}^{1/3}=\\dfrac{\\sqrt3}{\\pi}-\\dfrac16\\approx0.3847$。", textEn: "Area $=\\dfrac{\\sqrt3}{\\pi}-\\dfrac16\\approx0.3847$." },
    { label: "(c)", labelEn: "(c)", text: "$V=\\pi\\displaystyle\\int_{0}^{1/3}(4\\cos^{2}\\pi x-9x^{2})dx=\\pi\\left[2x+\\dfrac{\\sin2\\pi x}{\\pi}-3x^{3}\\right]_{0}^{1/3}=\\dfrac{5\\pi}{9}+\\dfrac{\\sqrt3}{2}\\approx2.611$。", textEn: "$V=\\pi\\left[2x+\\dfrac{\\sin 2\\pi x}{\\pi}-3x^{3}\\right]_{0}^{1/3}=\\dfrac{5\\pi}{9}+\\dfrac{\\sqrt3}{2}\\approx2.611$." }
  ]
});

const data = {
  paper: "2026-jitsin-I",
  section: "",
  note: "2026 年度大山脚日新独立中学高三毕业考 · 高级数学（I）· 试卷一（20 题选择题）与试卷二（甲组 5 题必答 + 乙组 7 题选答 4 题）。原卷为中文命题，英文为本站翻译。",
  questions: Q
};
fs.writeFileSync("data/questions-2026-jitsin-I.json", JSON.stringify(data, null, 2) + "\n");
console.log("questions", Q.length);
