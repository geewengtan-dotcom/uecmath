# -*- coding: utf-8 -*-
"""2024 吉隆坡坤成中学 高级数学 预考（仅试卷一 20 题选择题）"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QS = []


def Q(no, page, topic, zh_t, en_t, en, zh, options, answer, hint, hint_en, sol, status="checked", issue=None, issue_en=None):
    d = {
        "no": no, "page": page, "topic": topic, "topicZh": zh_t, "topicEn": en_t,
        "en": en, "zh": zh, "options": options, "answer": answer, "status": status,
    }
    if issue:
        d["issue"] = issue
        d["issueEn"] = issue_en
    d["hint"] = hint
    d["hintEn"] = hint_en
    d["solution"] = sol
    QS.append(d)


def S(label, label_en, text, text_en):
    return {"label": label, "labelEn": label_en, "text": text, "textEn": text_en}


# ---------------- 第 5 页 ----------------
Q(1, 5, "function-domain", "函数的定义域", "Domain of a function",
  r"Find the domain of $f(x)=\dfrac{\sqrt{x+1}}{x-5}$.",
  r"求 $f(x)=\dfrac{\sqrt{x+1}}{x-5}$ 的定义域。",
  [r"$[-1,\infty)$", r"$[-1,5)\cup(5,\infty)$", r"$(-\infty,-1]\cup(-1,5)$", r"$(-\infty,-1)$"],
  1,
  r"两件事：根号里面的东西不能是负数，分母不能是 0。各列一个不等式，再取交集。",
  r"Two things: what is under the square root cannot be negative, and the denominator cannot be zero. Write one inequality for each, then intersect.",
  [S("根号条件", "Square root", r"$x+1\ge 0\Rightarrow x\ge -1$。",
     r"$x+1\ge 0\Rightarrow x\ge -1$."),
   S("分母条件", "Denominator", r"$x-5\ne 0\Rightarrow x\ne 5$。",
     r"$x-5\ne 0\Rightarrow x\ne 5$."),
   S("取交集", "Intersect", r"$-1\le x<5$ 或 $x>5$，即 $[-1,5)\cup(5,\infty)$，选 $\\boxed{\\text{B}}$。",
     r"$-1\le x<5$ or $x>5$, i.e. $[-1,5)\cup(5,\infty)$: $\\boxed{\\text{B}}$.")],
  )

Q(2, 5, "composite-inverse-function", "复合函数与反函数", "Composite and inverse functions",
  r"Given that $f(x)=\dfrac{3x+1}{2}$ and $g^{-1}f(x)=2x-3$. Find $g(x)$.",
  r"已知 $f(x)=\dfrac{3x+1}{2}$ 及 $g^{-1}f(x)=2x-3$，求 $g(x)$。",
  [r"$\dfrac{3x+11}{4}$", r"$\dfrac{3x-5}{4}$", r"$\dfrac{4x-11}{3}$", r"$\dfrac{4x-5}{3}$"],
  0,
  r"$g^{-1}f(x)$ 是复合 $g^{-1}\big(f(x)\big)$，不是相乘。把它看成「$g$ 的反函数作用在 $f(x)$ 上等于 $2x-3$」，两边同时用 $g$ 作用，就能把 $f(x)$ 写成 $g$ 在某点的值。",
  r"$g^{-1}f(x)$ means the composite $g^{-1}\big(f(x)\big)$, not a product. Read it as “the inverse of $g$ applied to $f(x)$ gives $2x-3$”, apply $g$ to both sides, and $f(x)$ becomes $g$ evaluated somewhere.",
  [S("改写关系", "Rewrite", r"$g^{-1}\big(f(x)\big)=2x-3\Rightarrow f(x)=g(2x-3)$。",
     r"$g^{-1}\big(f(x)\big)=2x-3\Rightarrow f(x)=g(2x-3)$."),
   S("换元", "Substitute", r"令 $t=2x-3$，则 $x=\dfrac{t+3}{2}$，故 $g(t)=f\left(\dfrac{t+3}{2}\right)$。",
     r"Let $t=2x-3$, so $x=\\frac{t+3}{2}$ and $g(t)=f\\left(\\frac{t+3}{2}\\right)$."),
   S("化简", "Simplify", r"$g(t)=\dfrac{3\cdot\frac{t+3}{2}+1}{2}=\dfrac{3t+9+2}{4}=\dfrac{3t+11}{4}$，即 $g(x)=\dfrac{3x+11}{4}$，选 $\\boxed{\\text{A}}$。",
     r"$g(t)=\\frac{3\\cdot\\frac{t+3}{2}+1}{2}=\\frac{3t+9+2}{4}=\\frac{3t+11}{4}$, so $g(x)=\\frac{3x+11}{4}$: $\\boxed{\\text{A}}$.")],
  )

Q(3, 5, "logarithms", "对数运算", "Laws of logarithms",
  r"Given $\log 8=a$ and $\log 7=b$, then $\log_{2}35=?$",
  r"已知 $\log 8=a$、$\log 7=b$，则 $\log_{2}35=?$",
  [r"$\dfrac{3+3b-a}{a-3}$", r"$\dfrac{3-3b+a}{a-3}$", r"$\dfrac{3+3b-a}{a}$", r"$\dfrac{3-3b+a}{a}$"],
  2,
  r"先把 $a$ 换成 $\log 2$：因为 $8=2^{3}$，所以 $a=3\log 2$，于是 $\log 2=\frac{a}{3}$。再写 $\log 35=\log 5+\log 7$，而 $\log 5=1-\log 2$。最后用换底公式除以 $\log 2$。",
  r"First turn $a$ into $\log 2$: since $8=2^{3}$, $a=3\log 2$, so $\log 2=\frac{a}{3}$. Then $\log 35=\log 5+\log 7$ with $\log 5=1-\log 2$. Finally divide by $\log 2$ (change of base).",
  [S("由 $a$ 求 $\\log 2$", "Get $\\log 2$ from $a$",
     r"$a=\log 8=3\log 2\Rightarrow \log 2=\dfrac{a}{3}$。",
     r"$a=\log 8=3\\log 2\\Rightarrow \\log 2=\\frac{a}{3}$."),
   S("拆 $\\log 35$", "Split $\\log 35$",
     r"$\log 35=\log 5+\log 7=\left(1-\log 2\right)+b=1-\dfrac{a}{3}+b=\dfrac{3-a+3b}{3}$。",
     r"$\\log 35=\\log 5+\\log 7=\\left(1-\\log 2\\right)+b=1-\\frac{a}{3}+b=\\frac{3-a+3b}{3}$."),
   S("换底", "Change of base",
     r"$\log_{2}35=\dfrac{\log 35}{\log 2}=\dfrac{\frac{3-a+3b}{3}}{\frac{a}{3}}=\dfrac{3+3b-a}{a}$，选 $\\boxed{\\text{C}}$。",
     r"$\\log_{2}35=\\frac{\\log 35}{\\log 2}=\\frac{\\frac{3-a+3b}{3}}{\\frac{a}{3}}=\\frac{3+3b-a}{a}$: $\\boxed{\\text{C}}$."),
   S("数值验算", "Numerical check",
     r"取 $\log8=0.903,a$、$\log7=0.845$，代入得 $\dfrac{3+2.535-0.903}{0.903}=5.129$，而 $\log_{2}35=5.129$，吻合。",
     r"With $\log 8=0.903$ and $\log 7=0.845$ the expression gives $5.129$, which equals $\log_{2}35=5.129$.")],
  status="checked",
  issue=r"原卷目标对数的底数在扫描件上模糊不清（印成空白）。按四个选项反推，底数为 $2$；若底数为其它值则选项无一成立。",
  issue_en=r"The base of the target logarithm is illegible in the scan (printed blank). The options only work when the base is $2$.",
  )

Q(4, 5, "inequality-absolute", "绝对值不等式", "Inequality with absolute value",
  r"Solve the inequality $\dfrac{3}{|1-x|}-2\ge 5$.",
  r"解不等式 $\dfrac{3}{|1-x|}-2\ge 5$。",
  [r"$-\dfrac{10}{7}\le x\le -\dfrac{4}{7}$",
   r"$\dfrac{4}{7}\le x\le \dfrac{10}{7},\ x\ne 1$",
   {"zh": r"$x\le -\dfrac{10}{7}$ 或 $x\ge -\dfrac{4}{7}$，$x\ne 1$",
    "en": r"$x\le -\dfrac{10}{7}$ or $x\ge -\dfrac{4}{7}$, $x\ne 1$"},
   {"zh": r"$x\le \dfrac{4}{7}$ 或 $x\ge \dfrac{10}{7}$",
    "en": r"$x\le \dfrac{4}{7}$ or $x\ge \dfrac{10}{7}$"}],
  1,
  r"先把常数挪走，得到 $\dfrac{3}{|1-x|}\ge 7$。因为左边恒正，两边取倒数要记得变号：$|1-x|\le \frac{3}{7}$。最后展开绝对值，并记住 $x=1$ 本来就不在定义域内。",
  r"Move the constant first: $\dfrac{3}{|1-x|}\ge 7$. The left side is positive, so taking reciprocals flips the inequality: $|1-x|\le \frac{3}{7}$. Expand the absolute value, and remember $x=1$ was never in the domain.",
  [S("整理", "Rearrange", r"$\dfrac{3}{|1-x|}\ge 7$，两边乘以 $|1-x|>0$ 得 $3\ge 7|1-x|$，即 $|1-x|\le \dfrac{3}{7}$。",
     r"$\\frac{3}{|1-x|}\\ge 7$; multiplying by $|1-x|>0$ gives $3\\ge 7|1-x|$, i.e. $|1-x|\\le \\frac{3}{7}$."),
   S("展开绝对值", "Expand", r"$-\dfrac{3}{7}\le 1-x\le \dfrac{3}{7}\Rightarrow -\dfrac{3}{7}\le x-1\le \dfrac{3}{7}\Rightarrow \dfrac{4}{7}\le x\le \dfrac{10}{7}$。",
     r"$-\\frac{3}{7}\\le 1-x\\le \\frac{3}{7}\\Rightarrow \\frac{4}{7}\\le x\\le \\frac{10}{7}$."),
   S("剔除 $x=1$", "Exclude $x=1$", r"$x=1$ 使分母为 $0$，须除去，故 $\dfrac{4}{7}\le x\le \dfrac{10}{7},\ x\ne 1$，选 $\\boxed{\\text{B}}$。",
     r"$x=1$ makes the denominator zero, so $\\frac{4}{7}\\le x\\le \\frac{10}{7},\\ x\\ne1$: $\\boxed{\\text{B}}$.")],
  )

Q(5, 5, "sigma-sums", "求和符号", "Sigma notation",
  r"Find $\displaystyle\sum_{k=10}^{50}k^{2}(k-2)$.",
  r"求 $\displaystyle\sum_{k=10}^{50}k^{2}(k-2)$。",
  [r"$1537585$", r"$1536310$", r"$1538320$", r"$1537915$"],
  2,
  r"把 $k^{2}(k-2)$ 拆成 $k^{3}-2k^{2}$，然后用 $\sum k^{3}=\left[\frac{n(n+1)}{2}\right]^{2}$、$\sum k^{2}=\frac{n(n+1)(2n+1)}{6}$，从 $1$ 到 $50$ 减掉 $1$ 到 $9$。",
  r"Split $k^{2}(k-2)$ into $k^{3}-2k^{2}$, then use $\sum k^{3}=\left[\frac{n(n+1)}{2}\right]^{2}$ and $\sum k^{2}=\frac{n(n+1)(2n+1)}{6}$ from $1$ to $50$ minus $1$ to $9$.",
  [S("拆项", "Split", r"$k^{2}(k-2)=k^{3}-2k^{2}$，故原式 $=\displaystyle\sum_{k=10}^{50}k^{3}-2\sum_{k=10}^{50}k^{2}$。",
     r"$k^{2}(k-2)=k^{3}-2k^{2}$, so the sum is $\\sum_{k=10}^{50}k^{3}-2\\sum_{k=10}^{50}k^{2}$."),
   S("立方和", "Sum of cubes",
     r"$\displaystyle\sum_{k=10}^{50}k^{3}=\left(\dfrac{50\cdot 51}{2}\right)^{2}-\left(\dfrac{9\cdot 10}{2}\right)^{2}=1275^{2}-45^{2}=1625625-2025=1623600$。",
     r"$\\sum_{k=10}^{50}k^{3}=\\left(\\frac{50\\cdot51}{2}\\right)^{2}-\\left(\\frac{9\\cdot10}{2}\\right)^{2}=1275^{2}-45^{2}=1623600$."),
   S("平方和", "Sum of squares",
     r"$\displaystyle\sum_{k=10}^{50}k^{2}=\dfrac{50\cdot51\cdot101}{6}-\dfrac{9\cdot10\cdot19}{6}=42925-285=42640$。",
     r"$\\sum_{k=10}^{50}k^{2}=\\frac{50\\cdot51\\cdot101}{6}-\\frac{9\\cdot10\\cdot19}{6}=42925-285=42640$."),
   S("合计", "Total", r"$1623600-2(42640)=1623600-85280=1538320$，选 $\\boxed{\\text{C}}$。",
     r"$1623600-2(42640)=1623600-85280=1538320$: $\\boxed{\\text{C}}$.")],
  )

Q(6, 5, "remainder-theorem", "余式定理", "Remainder theorem",
  r"If the polynomial $x^{3}-(m-1)x^{2}+2x-1$ divided by $(x-1)$ gives a remainder of $-1$, find the value of $m$.",
  r"若多项式 $x^{3}-(m-1)x^{2}+2x-1$ 除以 $(x-1)$ 的余式为 $-1$，求 $m$ 的值。",
  [r"$4$", r"$2$", r"$-2$", r"$-3$"],
  0,
  r"余式定理：除以 $x-1$ 的余式就是 $P(1)$。直接把 $x=1$ 代进去，令结果等于 $-1$，解一元一次方程。",
  r"Remainder theorem: the remainder on division by $x-1$ is $P(1)$. Substitute $x=1$, set the result equal to $-1$ and solve.",
  [S("代 $x=1$", "Put $x=1$", r"$P(1)=1-(m-1)+2-1=3-m$。",
     r"By the remainder theorem the remainder equals $P(1)$, so substitute $x=1$ directly: $P(1)=1-(m-1)+2-1=3-m$."),
   S("解方程", "Solve", r"$3-m=-1\Rightarrow m=4$，选 $\\boxed{\\text{A}}$。",
     r"Putting the remainder equal to $-1$ gives $3-m=-1$, hence $m=4$, which is $\\boxed{\\text{A}}$. As a check, $P(x)=x^{3}-3x^{2}+2x-1$ and $P(1)=1-3+2-1=-1$, as required.")],
  )

# ---------------- 第 6 页 ----------------
Q(7, 6, "binomial-coefficient", "二项式系数", "Binomial coefficient",
  r"Find the coefficient of $x^{4}$ in the expansion of $(2x-1)^{15}$.",
  r"求 $(2x-1)^{15}$ 展开式中 $x^{4}$ 的系数。",
  [r"$-11840$", r"$-21840$", r"$21840$", r"$11840$"],
  1,
  r"通项是 $\binom{15}{r}(2x)^{r}(-1)^{15-r}$，取 $r=4$ 就得到 $x^{4}$ 项。注意符号来自 $(-1)^{15-4}=(-1)^{11}$，是负的。",
  r"The general term is $\binom{15}{r}(2x)^{r}(-1)^{15-r}$; take $r=4$. The sign comes from $(-1)^{15-4}=(-1)^{11}$, which is negative.",
  [S("通项", "General term", r"$\binom{15}{r}(2x)^{r}(-1)^{15-r}$，令 $r=4$。",
     r"$\\binom{15}{r}(2x)^{r}(-1)^{15-r}$ with $r=4$."),
   S("算系数", "Compute",
     r"$\binom{15}{4}\cdot 2^{4}\cdot(-1)^{11}=1365\times16\times(-1)=-21840$，选 $\\boxed{\\text{B}}$。",
     r"$\\binom{15}{4}\\cdot2^{4}\\cdot(-1)^{11}=1365\\times16\\times(-1)=-21840$: $\\boxed{\\text{B}}$.")],
  issue=r"原卷指数最后一位被裁掉（印成「$(2x-1)^{1\_}$」），仅 $15$ 能使 $x^{4}$ 系数与选项相符（$\binom{15}{4}\cdot2^{4}=21840$），故按 $15$ 录入。",
  issue_en=r"The last digit of the exponent is cut off in the scan. Only $15$ makes the coefficient match the options ($\binom{15}{4}\cdot2^{4}=21840$), so it is taken as $15$.",
  )

Q(8, 6, "coordinate-area", "坐标面积", "Area by coordinates",
  r"Given that the vertices of a quadrilateral $PQRS$ are $P(0,5)$, $Q(-2,1)$, $R(1,-2)$ and $S(k,1)$, the area of the quadrilateral is $14$, which of the following is a possible value of $k$?",
  r"已知四边形 $PQRS$ 的顶点为 $P(0,5)$、$Q(-2,1)$、$R(1,-2)$、$S(k,1)$，其面积为 $14$，下列何者可能是 $k$ 的值？",
  [r"$-8$", r"$-4$", r"$0$", r"$2$"],
  3,
  r"用鞋带公式（shoelace）：面积 $=\frac12\left|\sum x_iy_{i+1}-\sum y_ix_{i+1}\right|$，按 $P\to Q\to R\to S$ 的顺序算。得到含 $k$ 的一次式后，绝对值等于 $28$，会出两个 $k$，取选项中出现的那个。",
  r"Use the shoelace formula: area $=\frac12\left|\sum x_iy_{i+1}-\sum y_ix_{i+1}\right|$ in the order $P\to Q\to R\to S$. You get a linear expression in $k$; setting its absolute value to $28$ gives two values of $k$ — take the one in the options.",
  [S("鞋带公式", "Shoelace",
     r"$\sum x_iy_{i+1}=0\cdot1+(-2)(-2)+1\cdot1+k\cdot5=5+5k$；$\sum y_ix_{i+1}=5(-2)+1\cdot1+(-2)k+1\cdot0=-9-2k$。",
     r"$\\sum x_iy_{i+1}=0\\cdot1+(-2)(-2)+1\\cdot1+k\\cdot5=5+5k$; $\\sum y_ix_{i+1}=5(-2)+1\\cdot1+(-2)k+1\\cdot0=-9-2k$."),
   S("面积", "Area", r"面积 $=\dfrac12\left|(5+5k)-(-9-2k)\right|=\dfrac12\left|14+7k\right|=14$。",
     r"Area $=\\frac12\\left|(5+5k)-(-9-2k)\\right|=\\frac12\\left|14+7k\\right|=14$."),
   S("解 $k$", "Solve", r"$|14+7k|=28\Rightarrow 14+7k=\pm28\Rightarrow k=2$ 或 $k=-6$，故取 $\\boxed{\\text{D}}$。",
     r"$|14+7k|=28\\Rightarrow k=2$ or $k=-6$; the option is $\\boxed{\\text{D}}$.")],
  )

Q(9, 6, "section-formula", "分点公式", "Section formula",
  r"Three points $A(1,3)$, $B(3,5)$ and $C(2m,8)$ are collinear. If point $C$ divides $AB$ externally with $CB:CA=m:m+2$. Find the value of $m$.",
  r"三点 $A(1,3)$、$B(3,5)$、$C(2m,8)$ 共线。若 $C$ 外分 $AB$ 且 $CB:CA=m:m+2$，求 $m$ 的值。",
  [r"$\dfrac{1}{8}$", r"$\dfrac{1}{4}$", r"$5$", r"$3$"],
  3,
  r"$CB:CA=m:(m+2)$ 意思是 $CA:CB=(m+2):m$，外分点在 $B$ 的另一侧。外分公式：$C=\dfrac{(m+2)B-mA}{(m+2)-m}$，分母刚好是 $2$。代进去后与 $(2m,8)$ 逐坐标比对。",
  r"$CB:CA=m:(m+2)$ means $CA:CB=(m+2):m$, with the dividing point beyond $B$. External division: $C=\dfrac{(m+2)B-mA}{(m+2)-m}$, whose denominator is $2$. Compare coordinates with $(2m,8)$.",
  [S("用外分公式", "External division",
     r"$C=\dfrac{(m+2)(3,5)-m(1,3)}{2}=\left(\dfrac{2m+6}{2},\dfrac{2m+10}{2}\right)=(m+3,\ m+5)$。",
     r"$C=\\frac{(m+2)(3,5)-m(1,3)}{2}=(m+3,\\ m+5)$."),
   S("比对坐标", "Compare", r"$m+5=8\Rightarrow m=3$；再由 $m+3=6=2m$ 亦得 $m=3$，一致。",
     r"$m+5=8\\Rightarrow m=3$; the $x$-coordinate $m+3=6=2m$ agrees."),
   S("答案", "Answer", r"$m=3$，选 $\\boxed{\\text{D}}$。", r"$m=3$: $\\boxed{\\text{D}}$.")],
  )

Q(10, 6, "circle-distance", "圆与直线的距离", "Distance from a circle's centre to a line",
  r"Find the perpendicular distance from the centre of the circle $x^{2}+y^{2}-4x+6y-12=0$ and the line $3x+4y=4$.",
  r"求圆 $x^{2}+y^{2}-4x+6y-12=0$ 的圆心到直线 $3x+4y=4$ 的垂直距离。",
  [r"$10$", r"$5$", r"$2$", {"zh": r"以上皆非", "en": r"none of the above"}],
  2,
  r"圆的一般式 $x^{2}+y^{2}+Dx+Ey+F=0$ 的圆心是 $\left(-\frac D2,-\frac E2\right)$。求出圆心后用点到直线距离公式 $\frac{|ax_0+by_0+c|}{\sqrt{a^{2}+b^{2}}}$，记得把直线先写成 $3x+4y-4=0$。",
  r"The centre of $x^{2}+y^{2}+Dx+Ey+F=0$ is $\left(-\frac D2,-\frac E2\right)$. Then use $\frac{|ax_0+by_0+c|}{\sqrt{a^{2}+b^{2}}}$, writing the line as $3x+4y-4=0$ first.",
  [S("圆心", "Centre", r"$D=-4,\ E=6\Rightarrow$ 圆心 $(2,-3)$（顺带 $r^{2}=4+9+12=25$，$r=5$）。",
     r"$D=-4,\\ E=6\\Rightarrow$ centre $(2,-3)$ (and $r^{2}=25$, $r=5$)."),
   S("距离", "Distance", r"$d=\dfrac{|3(2)+4(-3)-4|}{\sqrt{3^{2}+4^{2}}}=\dfrac{|6-12-4|}{5}=\dfrac{10}{5}=2$。",
     r"$d=\\frac{|3(2)+4(-3)-4|}{\\sqrt{3^{2}+4^{2}}}=\\frac{10}{5}=2$."),
   S("答案", "Answer", r"$d=2$，选 $\\boxed{\\text{C}}$。（距离恰等于半径，说明这条直线与圆相切。）",
     r"$d=2$: $\\boxed{\\text{C}}$. (The distance equals the radius, so the line is tangent to the circle.)")],
  )

Q(11, 6, "statistics-sd", "平均数与标准差", "Mean and standard deviation",
  r"The mean and standard deviation of $1,4,7,8,13,4,a,b$ are $6$ and $\sqrt{12.5}$ respectively. Find the value of $|a-b|$.",
  r"数据 $1,4,7,8,13,4,a,b$ 的平均数为 $6$、标准差为 $\sqrt{12.5}$，求 $|a-b|$ 的值。",
  [r"$3$", r"$4$", r"$5$", r"$6$"],
  2,
  r"平均数给一个方程：$a+b=11$。标准差是 $\sqrt{12.5}$，平方后 $\frac{\sum x^{2}}{8}-6^{2}=12.5$，给第二个方程 $a^{2}+b^{2}=73$。然后用 $(a+b)^{2}=a^{2}+b^{2}+2ab$ 求 $ab$，就知道 $a,b$ 是哪个二次方程的根。",
  r"The mean gives $a+b=11$. Squaring the standard deviation gives $\frac{\sum x^{2}}{8}-6^{2}=12.5$, i.e. $a^{2}+b^{2}=73$. Then use $(a+b)^{2}=a^{2}+b^{2}+2ab$ to get $ab$, which tells you which quadratic has roots $a,b$.",
  [S("平均数", "Mean", r"$\dfrac{37+a+b}{8}=6\Rightarrow a+b=11$。",
     r"$\\frac{37+a+b}{8}=6\\Rightarrow a+b=11$."),
   S("方差", "Variance",
     r"$\dfrac{315+a^{2}+b^{2}}{8}-36=12.5\Rightarrow 315+a^{2}+b^{2}=388\Rightarrow a^{2}+b^{2}=73$。",
     r"$\\frac{315+a^{2}+b^{2}}{8}-36=12.5\\Rightarrow a^{2}+b^{2}=73$."),
   S("求 $ab$", "Get $ab$", r"$121=73+2ab\Rightarrow ab=24$。",
     r"$121=73+2ab\\Rightarrow ab=24$."),
   S("答案", "Answer",
     r"$a,b$ 是 $t^{2}-11t+24=0$ 的根，即 $3$ 与 $8$，故 $|a-b|=5$，选 $\\boxed{\\text{C}}$。",
     r"$a,b$ are roots of $t^{2}-11t+24=0$, i.e. $3$ and $8$, so $|a-b|=5$: $\\boxed{\\text{C}}$.")],
  )

Q(12, 6, "probability-attempts", "独立事件重复试验", "Repeated independent trials",
  r"Lily will take the online test next week. The probability that Lily will pass the online test is $0.7$. Calculate the probability that she passes the online test after $3$ attempts.",
  r"Lily 下周参加线上测验，她通过的概率是 $0.7$。求她在 $3$ 次尝试内通过测验的概率。",
  [r"$0.063$", r"$0.343$", r"$0.189$", r"$0.973$"],
  3,
  r"「3 次内及格」的反面是「3 次全部不及格」。每次不及格的概率是 $1-0.7=0.3$，三次都失败是 $0.3^{3}$，用 $1$ 减掉就行。",
  r"The complement of “passes within 3 attempts” is “fails all 3 times”. Each failure has probability $1-0.7=0.3$, so three failures give $0.3^{3}$; subtract from $1$.",
  [S("反面", "Complement", r"三次都不及格的概率 $=0.3^{3}=0.027$。",
     r"Three failures: $0.3^{3}=0.027$."),
   S("答案", "Answer", r"$1-0.027=0.973$，选 $\\boxed{\\text{D}}$。",
     r"$1-0.027=0.973$: $\\boxed{\\text{D}}$.")],
  )

Q(13, 6, "price-index", "物价指数", "Price index",
  r"The prices for an article in years $2022$ and $2024$ are RM $220$ and RM $275$ respectively. The price index for an article in year $2022$ based on the year $2020$ is $110$. This means that the price of this article in $2024$ compared with $2020$ has \_\_\_\_\_\_.",
  r"某物品在 $2022$ 年与 $2024$ 年的价格分别为 RM $220$ 与 RM $275$。以 $2020$ 年为基期的 $2022$ 年物价指数为 $110$，这表示该物品 $2024$ 年的价格与 $2020$ 年相比 \_\_\_\_\_\_。",
  [{"zh": r"下降 $37.5\%$", "en": r"decreased by $37.5\%$"},
   {"zh": r"上升 $37.5\%$", "en": r"increased by $37.5\%$"},
   {"zh": r"下降 $137.5\%$", "en": r"decreased by $137.5\%$"},
   {"zh": r"上升 $137.5\%$", "en": r"increased by $137.5\%$"}],
  1,
  r"指数 $=$ 当年价格 $\div$ 基年价格 $\times 100$。先用 $2022$ 年的 $110$ 反推出 $2020$ 年的价格，再把 $2024$ 年的价格与它相除，看是涨还是跌、涨跌多少。",
  r"Index $=$ price in that year $\div$ base-year price $\times 100$. Use the 2022 index ($110$) to recover the 2020 price, then divide the 2024 price by it to see the change.",
  [S("求 $2020$ 年价格", "2020 price",
     r"$\dfrac{220}{P_{2020}}\times100=110\Rightarrow P_{2020}=\dfrac{220}{1.1}=200$。",
     r"$\\frac{220}{P_{2020}}\\times100=110\\Rightarrow P_{2020}=\\frac{220}{1.1}=200$."),
   S("比较 $2024$ 与 $2020$", "Compare 2024 with 2020",
     r"$\dfrac{275}{200}=1.375$，即上升 $37.5\%$，选 $\\boxed{\\text{B}}$。",
     r"$\\frac{275}{200}=1.375$, an increase of $37.5\\%$: $\\boxed{\\text{B}}$.")],
  )

# ---------------- 第 7 页 ----------------
Q(14, 7, "trig-half-angle", "半角公式", "Half-angle formula",
  r"Given that $25\cos^{2}\theta+\cos\theta-24=0$, where $270^{\circ}<\theta<360^{\circ}$, find $\cos\dfrac{\theta}{2}$.",
  r"已知 $25\cos^{2}\theta+\cos\theta-24=0$，其中 $270^{\circ}<\theta<360^{\circ}$，求 $\cos\dfrac{\theta}{2}$。",
  [r"$-\dfrac{7\sqrt{2}}{10}$", r"$\dfrac{7\sqrt{2}}{10}$", r"$\dfrac{24}{25}$", r"$-\dfrac{24}{25}$"],
  0,
  r"把 $\cos\theta$ 当未知数解二次式：$(25\cos\theta-24)(\cos\theta+1)=0$。$\theta$ 在第四象限，$\cos\theta>0$，所以舍掉 $-1$。接着 $\frac{\theta}{2}$ 落在 $135^{\circ}$–$180^{\circ}$（第二象限），余弦为负。",
  r"Treat $\cos\theta$ as the unknown: $(25\cos\theta-24)(\cos\theta+1)=0$. In the fourth quadrant $\cos\theta>0$, so discard $-1$. Then $\frac{\theta}{2}$ lies in $135^{\circ}$–$180^{\circ}$ (second quadrant), where cosine is negative.",
  [S("解二次式", "Solve the quadratic",
     r"$25c^{2}+c-24=0\Rightarrow(25c-24)(c+1)=0\Rightarrow c=\dfrac{24}{25}$ 或 $c=-1$。",
     r"$25c^{2}+c-24=0\\Rightarrow c=\\frac{24}{25}$ or $c=-1$."),
   S("取舍", "Choose", r"$270^{\circ}<\theta<360^{\circ}$ 时 $\cos\theta>0$，故 $\cos\theta=\dfrac{24}{25}$（$c=-1$ 对应 $\theta=180^{\circ}$，不合）。",
     r"On $270^{\\circ}<\\theta<360^{\\circ}$, $\\cos\\theta>0$, so $\\cos\\theta=\\frac{24}{25}$."),
   S("半角", "Half angle",
     r"$135^{\circ}<\dfrac{\theta}{2}<180^{\circ}$，取负根：$\cos\dfrac{\theta}{2}=-\sqrt{\dfrac{1+\frac{24}{25}}{2}}=-\sqrt{\dfrac{49}{50}}=-\dfrac{7}{5\sqrt2}=-\dfrac{7\sqrt2}{10}$，选 $\\boxed{\\text{A}}$。",
     r"$135^{\\circ}<\\frac{\\theta}{2}<180^{\\circ}$, take the negative root: $\\cos\\frac{\\theta}{2}=-\\sqrt{\\frac{1+\\frac{24}{25}}{2}}=-\\frac{7\\sqrt2}{10}$: $\\boxed{\\text{A}}$.")],
  )

Q(15, 7, "trig-roots-quadratic", "三角函数的和积", "Sum and product of trigonometric roots",
  r"If $\sin\theta$ and $\cos\theta$ are the roots of the equation $4x^{2}+5x+k=0$, find the value of $k$.",
  r"若 $\sin\theta$ 与 $\cos\theta$ 是方程式 $4x^{2}+5x+k=0$ 的两根，求 $k$ 的值。",
  [r"$\dfrac{9}{8}$", r"$\dfrac{8}{9}$", r"$-\dfrac{9}{8}$", r"$-\dfrac{8}{9}$"],
  0,
  r"根与系数：和 $=-\frac54$、积 $=\frac k4$。再用 $\sin^{2}\theta+\cos^{2}\theta=(\sin\theta+\cos\theta)^{2}-2\sin\theta\cos\theta=1$，把和、积代进去即可。",
  r"Sum $=-\frac54$, product $=\frac k4$. Then use $\sin^{2}\theta+\cos^{2}\theta=(\sin\theta+\cos\theta)^{2}-2\sin\theta\cos\theta=1$.",
  [S("和与积", "Sum and product", r"$\sin\theta+\cos\theta=-\dfrac54$，$\sin\theta\cos\theta=\dfrac k4$。",
     r"$\\sin\\theta+\\cos\\theta=-\\frac54$, $\\sin\\theta\\cos\\theta=\\frac k4$."),
   S("用恒等式", "Use the identity",
     r"$1=\dfrac{25}{16}-2\cdot\dfrac k4=\dfrac{25}{16}-\dfrac k2\Rightarrow\dfrac k2=\dfrac{9}{16}\Rightarrow k=\dfrac98$，选 $\\boxed{\\text{A}}$。",
     r"$1=\\frac{25}{16}-\\frac k2\\Rightarrow k=\\frac98$: $\\boxed{\\text{A}}$."),
   S("检验", "Check", r"$k=\frac98$ 时判别式 $25-4\cdot4\cdot\frac98=25-18=7>0$，两根为实数，合理。",
     r"With $k=\\frac98$ the discriminant is $25-18=7>0$, so both roots are real.")],
  )

Q(16, 7, "trig-addition", "和角公式", "Compound angle formula",
  r"Given that $\sin\alpha=\dfrac35$, $\cos\beta=\dfrac{5}{13}$, $\alpha$ and $\beta$ fall in the second and fourth quadrants respectively, find the value of $\cot(\alpha+\beta)$.",
  r"已知 $\sin\alpha=\dfrac35$、$\cos\beta=\dfrac{5}{13}$，$\alpha$ 与 $\beta$ 分别在第二、第四象限，求 $\cot(\alpha+\beta)$ 的值。",
  [r"$-\dfrac{63}{16}$", r"$-\dfrac{33}{56}$", r"$-\dfrac{16}{63}$", r"$\dfrac{16}{63}$"],
  3,
  r"先把四个值都补齐：第二象限 $\cos\alpha<0$，第四象限 $\sin\beta<0$。再用 $\sin(\alpha+\beta)$、$\cos(\alpha+\beta)$ 展开式，最后 $\cot=\frac{\cos}{\sin}$。",
  r"Complete all four values first: $\cos\alpha<0$ in the second quadrant, $\sin\beta<0$ in the fourth. Then expand $\sin(\alpha+\beta)$, $\cos(\alpha+\beta)$ and take $\cot=\frac{\cos}{\sin}$.",
  [S("补齐", "Complete",
     r"$\cos\alpha=-\dfrac45$，$\sin\beta=-\dfrac{12}{13}$。",
     r"Because $\alpha$ is in the second quadrant, $\cos\alpha<0$, so $\cos\alpha=-\sqrt{1-\frac{9}{25}}=-\frac45$. Because $\beta$ is in the fourth quadrant, $\sin\beta<0$, so $\sin\beta=-\sqrt{1-\frac{25}{169}}=-\frac{12}{13}$."),
   S("展开", "Expand",
     r"$\sin(\alpha+\beta)=\dfrac35\cdot\dfrac5{13}+\left(-\dfrac45\right)\left(-\dfrac{12}{13}\right)=\dfrac{15+48}{65}=\dfrac{63}{65}$；$\cos(\alpha+\beta)=\left(-\dfrac45\right)\dfrac5{13}-\dfrac35\left(-\dfrac{12}{13}\right)=\dfrac{-20+36}{65}=\dfrac{16}{65}$。",
     r"Expand both compound angles: $\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta=\frac{15}{65}+\frac{48}{65}=\frac{63}{65}$, and $\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta=\frac{-20}{65}+\frac{36}{65}=\frac{16}{65}$."),
   S("求余切", "Cotangent", r"$\cot(\alpha+\beta)=\dfrac{\cos}{\sin}=\dfrac{16}{63}$，选 $\\boxed{\\text{D}}$。",
     r"Since $\cot=\frac{\cos}{\sin}$, divide the two results: $\cot(\alpha+\beta)=\frac{16/65}{63/65}=\frac{16}{63}$, so the answer is $\\boxed{\\text{D}}$.")],
  )

Q(17, 7, "limits", "极限", "Limits at infinity",
  r"$\displaystyle\lim_{x\to\infty}\frac{2x^{3}-6}{(x^{2}-1)(x+2)}=?$",
  r"$\displaystyle\lim_{x\to\infty}\frac{2x^{3}-6}{(x^{2}-1)(x+2)}=?$",
  [r"$0$", r"$1$", r"$2$", r"$\infty$"],
  2,
  r"$x\to\infty$ 时只看最高次项。分母展开是 $x^{3}+2x^{2}-x-2$，与分子的 $2x^{3}$ 同为三次，极限就是首项系数之比。",
  r"As $x\to\infty$ only the leading terms matter. The denominator expands to $x^{3}+2x^{2}-x-2$, also cubic, so the limit is the ratio of leading coefficients.",
  [S("展开分母", "Expand", r"$(x^{2}-1)(x+2)=x^{3}+2x^{2}-x-2$。",
     r"$(x^{2}-1)(x+2)=x^{3}+2x^{2}-x-2$."),
   S("比较次数", "Compare degrees",
     r"分子分母同为三次，上下同除 $x^{3}$：$\displaystyle\lim\frac{2-\frac{6}{x^{3}}}{1+\frac2x-\frac{1}{x^{2}}-\frac{2}{x^{3}}}=\dfrac21=2$，选 $\\boxed{\\text{C}}$。",
     r"Same degree; divide by $x^{3}$: the limit is $\\frac21=2$: $\\boxed{\\text{C}}$.")],
  )

Q(18, 7, "log-derivative", "对数函数求导", "Differentiating a logarithm",
  r"Given $y=\ln\left(\sec^{2}3x\right)$, find $\dfrac{dy}{dx}$.",
  r"已知 $y=\ln\left(\sec^{2}3x\right)$，求 $\dfrac{dy}{dx}$。",
  [r"$\cos^{2}3x$", r"$6\cos3x$", r"$2\ln(\sec3x)$", r"$6\tan3x$"],
  3,
  r"两层复合：外层 $\ln u$ 的导数是 $\frac1u u'$，内层 $\sec^{2}3x$ 还要再套链式法则（$\sec$ 的导数是 $\sec\tan$，$3x$ 再乘 $3$）。也可以先用对数律把 $y$ 化简成 $2\ln\sec3x$ 再求导。",
  r"Two layers: $\frac{d}{du}\ln u=\frac1u u'$, and $\sec^{2}3x$ itself needs the chain rule ($\sec'=\sec\tan$, times $3$). Alternatively simplify first: $y=2\ln\sec 3x$.",
  [S("化简", "Simplify", r"$y=\ln\left(\sec^{2}3x\right)=2\ln\left(\sec3x\right)$。",
     r"Use the log law $\ln u^{2}=2\ln u$ to simplify before differentiating: $y=2\ln(\sec 3x)$."),
   S("求导", "Differentiate",
     r"$\dfrac{dy}{dx}=2\cdot\dfrac{1}{\sec3x}\cdot\sec3x\tan3x\cdot3=6\tan3x$，选 $\\boxed{\\text{D}}$。",
     r"Apply the chain rule twice: $\frac{dy}{dx}=2\cdot\frac{1}{\sec 3x}\cdot\sec 3x\tan 3x\cdot 3$. The secant factors cancel and the leftover factor of $3$ multiplies the $2$, leaving $6\tan 3x$, so the answer is $\\boxed{\\text{D}}$.")],
  )

Q(19, 7, "implicit-differentiation", "隐函数求导", "Implicit differentiation",
  r"Given that $3x^{2}-xy-2y^{2}=0$, find the value of $\dfrac{dy}{dx}$ at the point $(2,2)$.",
  r"已知 $3x^{2}-xy-2y^{2}=0$，求在点 $(2,2)$ 处 $\dfrac{dy}{dx}$ 的值。",
  [r"$-1$", r"$0$", r"$1$", r"$2$"],
  2,
  r"两边对 $x$ 求导，$xy$ 那一项要用积的法则，$y^{2}$ 要用链式法则（乘 $y'$）。整理出 $y'$ 的表达式再代点。先确认 $(2,2)$ 确实在曲线上。",
  r"Differentiate both sides with respect to $x$: the $xy$ term needs the product rule, and $y^{2}$ needs the chain rule (times $y'$). Solve for $y'$, then substitute. First check that $(2,2)$ really lies on the curve.",
  [S("验点", "Check the point", r"$3(4)-4-2(4)=12-4-8=0$，点在曲线上。",
     r"$12-4-8=0$, so the point is on the curve."),
   S("隐函数求导", "Differentiate",
     r"$6x-\left(y+xy'\right)-4yy'=0\Rightarrow 6x-y=y'\left(x+4y\right)$。",
     r"$6x-(y+xy')-4yy'=0\\Rightarrow 6x-y=y'(x+4y)$."),
   S("代点", "Substitute",
     r"$y'=\dfrac{6x-y}{x+4y}=\dfrac{12-2}{2+8}=1$，选 $\\boxed{\\text{C}}$。",
     r"$y'=\\frac{6x-y}{x+4y}=\\frac{10}{10}=1$: $\\boxed{\\text{C}}$.")],
  )

Q(20, 7, "definite-integral-substitution", "定积分换元", "Definite integral by substitution",
  r"Evaluate $\displaystyle\int_{3}^{6}x\sqrt{x-2}\ dx$.",
  r"求 $\displaystyle\int_{3}^{6}x\sqrt{x-2}\ dx$。",
  [r"$\dfrac{122}{5}$", r"$\dfrac{126}{5}$", r"$\dfrac{326}{15}$", r"$\dfrac{352}{15}$"],
  2,
  r"令 $u=x-2$，则 $x=u+2$、$dx=du$，上下限同时变：$x=3\to u=1$，$x=6\to u=4$。被积式变成 $(u+2)u^{1/2}=u^{3/2}+2u^{1/2}$，都是幂函数，直接积。",
  r"Let $u=x-2$, so $x=u+2$, $dx=du$, and the limits become $u=1$ to $u=4$. The integrand becomes $(u+2)u^{1/2}=u^{3/2}+2u^{1/2}$ — pure powers, integrate directly.",
  [S("换元", "Substitute",
     r"$u=x-2\Rightarrow x=u+2$；$x=3\to u=1$，$x=6\to u=4$。",
     r"$u=x-2\\Rightarrow x=u+2$; $x=3\\to u=1$, $x=6\\to u=4$."),
   S("积分", "Integrate",
     r"$\displaystyle\int_{1}^{4}\left(u^{3/2}+2u^{1/2}\right)du=\left[\dfrac25u^{5/2}+\dfrac43u^{3/2}\right]_{1}^{4}$。",
     r"$\\int_{1}^{4}\\left(u^{3/2}+2u^{1/2}\\right)du=\\left[\\frac25u^{5/2}+\\frac43u^{3/2}\\right]_{1}^{4}$."),
   S("代入上下限", "Evaluate",
     r"上限：$\dfrac25(32)+\dfrac43(8)=\dfrac{64}{5}+\dfrac{32}{3}$；下限：$\dfrac25+\dfrac43$。相减得 $\dfrac{62}{5}+\dfrac{28}{3}=\dfrac{186+140}{15}=\dfrac{326}{15}$，选 $\\boxed{\\text{C}}$。",
     r"Upper limit gives $\\frac{64}{5}+\\frac{32}{3}$, lower limit $\\frac25+\\frac43$; the difference is $\\frac{62}{5}+\\frac{28}{3}=\\frac{326}{15}$: $\\boxed{\\text{C}}$.")],
  )

# ---------------- 输出 ----------------
for _q in QS:
    _q.setdefault("status", "checked")

data = {
    "paper": "2024-kuen-cheng-pre",
    "section": "吉隆坡坤成中学 2024 预考 高级数学（SE05）",
    "note": "源 PDF 共 7 页：第 1 页封面、第 2–4 页公式表、第 5–7 页为试卷一（20 题选择题，占 40%）。试卷二（作答题，占 60%）未随此扫描件提供，故本页只收录试卷一。",
    "questions": QS,
}
out = os.path.join(ROOT, "data", "questions-2024-kuen-cheng-pre.json")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("wrote", out, len(QS), "questions")