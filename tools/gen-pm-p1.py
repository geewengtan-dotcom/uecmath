# -*- coding: utf-8 -*-
"""生成 2025 美里培民 毕业考 试卷一（20 题选择题）"""
import json, io

Q = []

def mc(no, page, topic, tz, te, zh, en, opts, ans, hint, hint_en, sol, note=None):
    q = {
        "no": no, "page": page, "topic": topic, "topicZh": tz, "topicEn": te,
        "zh": zh, "en": en,
        "options": [{"zh": a, "en": b} for a, b in opts],
        "answer": ans, "status": "checked",
        "hint": hint, "hintEn": hint_en, "solution": sol,
    }
    if note:
        q["solution"].append({"label": "说明", "labelEn": "Note", "text": note[0], "textEn": note[1]})
    Q.append(q)

def S(label, label_en, text, text_en):
    return {"label": label, "labelEn": label_en, "text": text, "textEn": text_en}

# 1
mc(1, 2, "remainder-theorem", "余式定理", "Remainder theorem",
   "已知多项式 $f(x)=(x^{2}-3x+5)^{n}$ 除以 $(x-2)$ 得余数 $27$，求 $f(x)$ 除以 $(x-1)$ 的余数。",
   "The polynomial $f(x)=(x^{2}-3x+5)^{n}$ leaves a remainder of $27$ when divided by $(x-2)$. Find the remainder when $f(x)$ is divided by $(x-1)$.",
   [("$-18$", "$-18$"), ("$-9$", "$-9$"), ("$18$", "$18$"), ("$27$", "$27$")], 3,
   "余式定理：$f(x)$ 除以 $(x-2)$ 的余数是 $f(2)$，除以 $(x-1)$ 的余数是 $f(1)$。先用 $f(2)=27$ 找出 $n$。",
   "Remainder theorem: the remainder on division by $(x-2)$ is $f(2)$, and the remainder on division by $(x-1)$ is $f(1)$. Use $f(2)=27$ to find $n$ first.",
   [S("余式定理", "Remainder theorem",
      "$f(2)=2^{2}-3(2)+5=4-6+5=3$，故 $f(2)=3^{n}=27\\Rightarrow n=3$。",
      "$f(2)=2^{2}-3(2)+5=4-6+5=3$, so $f(2)=3^{n}=27\\Rightarrow n=3$."),
    S("求 $f(1)$", "Evaluate $f(1)$",
      "$f(1)=1^{2}-3(1)+5=3$，故 $f(1)=3^{3}=27$，选 D。",
      "$f(1)=1^{2}-3(1)+5=3$, hence $f(1)=3^{3}=27$, option D.")])

# 2
mc(2, 2, "discriminant", "判别式", "Discriminant",
   "若曲线 $f(x)=x^{2}-(p-1)x+9$ 与 $x$ 轴相交于两点，求 $p$ 的取值范围。",
   "The curve $f(x)=x^{2}-(p-1)x+9$ cuts the $x$-axis at two points. Find the range of values of $p$.",
   [("$(-5,7)$", "$(-5,7)$"), ("$(-7,-5)$", "$(-7,-5)$"),
    ("$(-\\infty,-5)\\cup(7,\\infty)$", "$(-\\infty,-5)\\cup(7,\\infty)$"),
    ("$(-\\infty,-7)\\cup(5,\\infty)$", "$(-\\infty,-7)\\cup(5,\\infty)$")], 2,
   "与 $x$ 轴交于两点 ⇔ 判别式大于零（且首项系数不为零）。",
   "Cutting the $x$-axis twice means the discriminant is positive (and the leading coefficient is non-zero).",
   [S("判别式", "Discriminant",
      "$\\Delta=(p-1)^{2}-4(1)(9)=(p-1)^{2}-36>0$。",
      "$\\Delta=(p-1)^{2}-4(1)(9)=(p-1)^{2}-36>0$."),
    S("解不等式", "Solve",
      "$(p-1)^{2}>36\\Rightarrow p-1>6$ 或 $p-1<-6$，即 $p>7$ 或 $p<-5$。故 $p\\in(-\\infty,-5)\\cup(7,\\infty)$，选 C。",
      "$(p-1)^{2}>36\\Rightarrow p-1>6$ or $p-1<-6$, i.e. $p>7$ or $p<-5$. Hence $p\\in(-\\infty,-5)\\cup(7,\\infty)$, option C.")])

# 3
mc(3, 2, "geometric-series", "等比数列", "Geometric series",
   "已知一等比数列的首 $n$ 项之和 $S_{n}=2^{n+2}-4$，求此数列的公比。",
   "The sum of the first $n$ terms of a geometric series is $S_{n}=2^{n+2}-4$. Find its common ratio.",
   [("$-\\dfrac{1}{2}$", "$-\\dfrac{1}{2}$"), ("$\\dfrac{1}{2}$", "$\\dfrac{1}{2}$"), ("$2$", "$2$"), ("$4$", "$4$")], 2,
   "用 $a_{1}=S_{1}$、$a_{2}=S_{2}-S_{1}$ 求出前两项，公比就是 $a_{2}\\div a_{1}$。",
   "Use $a_{1}=S_{1}$ and $a_{2}=S_{2}-S_{1}$ to get the first two terms; the common ratio is $a_{2}\\div a_{1}$.",
   [S("求首项", "First term",
      "$a_{1}=S_{1}=2^{3}-4=4$。",
      "$a_{1}=S_{1}=2^{3}-4=4$."),
    S("求第二项", "Second term",
      "$S_{2}=2^{4}-4=12$，$a_{2}=S_{2}-S_{1}=12-4=8$。",
      "$S_{2}=2^{4}-4=12$, so $a_{2}=S_{2}-S_{1}=12-4=8$."),
    S("公比", "Common ratio",
      "$r=\\dfrac{a_{2}}{a_{1}}=\\dfrac{8}{4}=2$，选 C。",
      "$r=\\dfrac{a_{2}}{a_{1}}=\\dfrac{8}{4}=2$, option C.")])

# 4
mc(4, 2, "domain", "函数的定义域", "Domain of a function",
   "已知 $h(x)=\\dfrac{\\log_{5}(1+2x)}{x^{2}-4}$，求 $h(x)$ 的定义域。",
   "Given $h(x)=\\dfrac{\\log_{5}(1+2x)}{x^{2}-4}$, find the domain of $h(x)$.",
   [("$(-2,2)\\cup(2,\\infty)$", "$(-2,2)\\cup(2,\\infty)$"),
    ("$\\left(-\\dfrac{1}{2},-2\\right)\\cup(-2,2)$", "$\\left(-\\dfrac{1}{2},-2\\right)\\cup(-2,2)$"),
    ("$\\left(-\\dfrac{1}{2},2\\right)\\cup(2,\\infty)$", "$\\left(-\\dfrac{1}{2},2\\right)\\cup(2,\\infty)$"),
    ("$\\left(-\\dfrac{1}{2},2\\right)\\cup(2,\\infty)$", "$\\left(-\\dfrac{1}{2},2\\right)\\cup(2,\\infty)$")], 2,
   "两个条件：对数的真数必须为正，分母不能为零。先各自解出，再取交集。",
   "Two conditions: the logarithm's argument must be positive, and the denominator must not be zero. Solve each, then intersect.",
   [S("真数为正", "Positive argument",
      "$1+2x>0\\Rightarrow x>-\\dfrac{1}{2}$。",
      "$1+2x>0\\Rightarrow x>-\\dfrac{1}{2}$."),
    S("分母不为零", "Non-zero denominator",
      "$x^{2}-4\\neq0\\Rightarrow x\\neq2$ 且 $x\\neq-2$。",
      "$x^{2}-4\\neq0\\Rightarrow x\\neq2$ and $x\\neq-2$."),
    S("取交集", "Intersect",
      "把 $x>-\\dfrac{1}{2}$ 与 $x\\neq\\pm2$ 取交集（$x=-2$ 本来就不在 $x>-\\dfrac{1}{2}$ 内），得 $x\\in\\left(-\\dfrac{1}{2},2\\right)\\cup(2,\\infty)$，选 C。",
      "Intersecting $x>-\\dfrac{1}{2}$ with $x\\neq\\pm2$ (the value $x=-2$ already fails $x>-\\dfrac{1}{2}$) gives $x\\in\\left(-\\dfrac{1}{2},2\\right)\\cup(2,\\infty)$, option C.")],
   note=("原卷选项 C 与 D 印刷完全相同，故答 C、D 均对，本页按 C 记录。",
         "Options C and D are printed identically in the original paper, so either answer is acceptable; C is recorded here."))

# 5
mc(5, 2, "roots-coefficients", "根与系数的关系", "Relations between roots and coefficients",
   "已知 $2\\alpha$ 及 $2\\beta$ 为方程式 $x^{2}+4x=4$ 的二根。若 $\\alpha>\\beta$，求以 $\\alpha^{3}$ 及 $-\\beta^{3}$ 为二根的二次方程式。",
   "Given that $2\\alpha$ and $2\\beta$ are the roots of $x^{2}+4x=4$, with $\\alpha>\\beta$, find the quadratic equation whose roots are $\\alpha^{3}$ and $-\\beta^{3}$.",
   [("$x^{2}-10\\sqrt{2}x-1=0$", "$x^{2}-10\\sqrt{2}x-1=0$"),
    ("$x^{2}-10\\sqrt{2}x+1=0$", "$x^{2}-10\\sqrt{2}x+1=0$"),
    ("$x^{2}+10\\sqrt{2}x-1=0$", "$x^{2}+10\\sqrt{2}x-1=0$"),
    ("$x^{2}+10\\sqrt{2}x+1=0$", "$x^{2}+10\\sqrt{2}x+1=0$")], 1,
   "先用根与系数的关系求 $\\alpha+\\beta$、$\\alpha\\beta$，再由 $(\\alpha-\\beta)^{2}=(\\alpha+\\beta)^{2}-4\\alpha\\beta$ 配合 $\\alpha>\\beta$ 定出 $\\alpha$、$\\beta$。",
   "First use the relations between roots and coefficients to get $\\alpha+\\beta$ and $\\alpha\\beta$, then use $(\\alpha-\\beta)^{2}=(\\alpha+\\beta)^{2}-4\\alpha\\beta$ together with $\\alpha>\\beta$ to pin down $\\alpha$ and $\\beta$.",
   [S("改写原式", "Rewrite the given equation",
      "$x^{2}+4x-4=0$，由根与系数的关系：$2\\alpha+2\\beta=-4\\Rightarrow\\alpha+\\beta=-2$；$(2\\alpha)(2\\beta)=-4\\Rightarrow\\alpha\\beta=-1$。",
      "$x^{2}+4x-4=0$; by the relations between roots and coefficients, $2\\alpha+2\\beta=-4\\Rightarrow\\alpha+\\beta=-2$ and $(2\\alpha)(2\\beta)=-4\\Rightarrow\\alpha\\beta=-1$."),
    S("定出两根", "Determine the two roots",
      "$(\\alpha-\\beta)^{2}=(\\alpha+\\beta)^{2}-4\\alpha\\beta=4+4=8$，因 $\\alpha>\\beta$，$\\alpha-\\beta=2\\sqrt{2}$。于是 $\\alpha=-1+\\sqrt{2}$，$\\beta=-1-\\sqrt{2}$。",
      "$(\\alpha-\\beta)^{2}=(\\alpha+\\beta)^{2}-4\\alpha\\beta=4+4=8$; since $\\alpha>\\beta$, $\\alpha-\\beta=2\\sqrt{2}$. Hence $\\alpha=-1+\\sqrt{2}$ and $\\beta=-1-\\sqrt{2}$."),
    S("三次方", "Cube them",
      "$\\alpha^{2}=3-2\\sqrt{2}$，$\\alpha^{3}=(-1+\\sqrt{2})(3-2\\sqrt{2})=-7+5\\sqrt{2}$；同理 $\\beta^{3}=-7-5\\sqrt{2}$，故 $-\\beta^{3}=7+5\\sqrt{2}$。",
      "$\\alpha^{2}=3-2\\sqrt{2}$, so $\\alpha^{3}=(-1+\\sqrt{2})(3-2\\sqrt{2})=-7+5\\sqrt{2}$; similarly $\\beta^{3}=-7-5\\sqrt{2}$, so $-\\beta^{3}=7+5\\sqrt{2}$."),
    S("求方程式", "Form the equation",
      "两根和：$(-7+5\\sqrt{2})+(7+5\\sqrt{2})=10\\sqrt{2}$；两根积：$\\alpha^{3}\\cdot(-\\beta^{3})=-(\\alpha\\beta)^{3}=-(-1)^{3}=1$。故方程式为 $x^{2}-10\\sqrt{2}x+1=0$，选 B。",
      "Sum of roots: $(-7+5\\sqrt{2})+(7+5\\sqrt{2})=10\\sqrt{2}$; product: $\\alpha^{3}\\cdot(-\\beta^{3})=-(\\alpha\\beta)^{3}=-(-1)^{3}=1$. So the equation is $x^{2}-10\\sqrt{2}x+1=0$, option B.")])

# 6
mc(6, 2, "determinant", "行列式", "Determinants",
   "求 $\\begin{vmatrix}3a&3b&3c\\\\[2pt]1&2&3\\\\[2pt]\\frac{1}{3}&\\frac{1}{3}&-\\frac{1}{3}\\end{vmatrix}+\\begin{vmatrix}a&b&c\\\\[2pt]1&2&3\\\\[2pt]0&1&4\\end{vmatrix}$ 的值。",
   "Evaluate $\\begin{vmatrix}3a&3b&3c\\\\[2pt]1&2&3\\\\[2pt]\\frac{1}{3}&\\frac{1}{3}&-\\frac{1}{3}\\end{vmatrix}+\\begin{vmatrix}a&b&c\\\\[2pt]1&2&3\\\\[2pt]0&1&4\\end{vmatrix}$.",
   [("$0$", "$0$"), ("$a+b+c$", "$a+b+c$"), ("$3a+3b+3c$", "$3a+3b+3c$"), ("$-3a+6b-3c$", "$-3a+6b-3c$")], 0,
   "先把第一个行列式第一行的公因子 $3$ 提到行列式外，再把两个行列式都按第一行展开，$a$、$b$、$c$ 的系数会互相抵消。",
   "First take the common factor $3$ out of the first row of the first determinant, then expand both determinants along the first row; the coefficients of $a$, $b$ and $c$ cancel each other.",
   [S("提取公因子", "Factor out",
      "第一行同乘 $3$：$\\begin{vmatrix}3a&3b&3c\\\\1&2&3\\\\\\frac{1}{3}&\\frac{1}{3}&-\\frac{1}{3}\\end{vmatrix}=3\\begin{vmatrix}a&b&c\\\\1&2&3\\\\\\frac{1}{3}&\\frac{1}{3}&-\\frac{1}{3}\\end{vmatrix}$。",
      "The first row is multiplied by $3$: $\\begin{vmatrix}3a&3b&3c\\\\1&2&3\\\\\\frac{1}{3}&\\frac{1}{3}&-\\frac{1}{3}\\end{vmatrix}=3\\begin{vmatrix}a&b&c\\\\1&2&3\\\\\\frac{1}{3}&\\frac{1}{3}&-\\frac{1}{3}\\end{vmatrix}$."),
    S("展开第一个", "Expand the first",
      "按第一行：$a\\left(2\\cdot\\frac{-1}{3}-3\\cdot\\frac{1}{3}\\right)-b\\left(1\\cdot\\frac{-1}{3}-3\\cdot\\frac{1}{3}\\right)+c\\left(1\\cdot\\frac{1}{3}-2\\cdot\\frac{1}{3}\\right)=a\\left(-\\frac{5}{3}\\right)-b\\left(-\\frac{4}{3}\\right)+c\\left(-\\frac{1}{3}\\right)=\\frac{-5a+4b-c}{3}$，乘回 $3$ 得 $-5a+4b-c$。",
      "Along the first row: $a\\left(2\\cdot\\frac{-1}{3}-3\\cdot\\frac{1}{3}\\right)-b\\left(1\\cdot\\frac{-1}{3}-3\\cdot\\frac{1}{3}\\right)+c\\left(1\\cdot\\frac{1}{3}-2\\cdot\\frac{1}{3}\\right)=a\\left(-\\frac{5}{3}\\right)-b\\left(-\\frac{4}{3}\\right)+c\\left(-\\frac{1}{3}\\right)=\\frac{-5a+4b-c}{3}$; multiplying back by $3$ gives $-5a+4b-c$."),
    S("展开第二个", "Expand the second",
      "$a(2\\cdot4-3\\cdot1)-b(1\\cdot4-3\\cdot0)+c(1\\cdot1-2\\cdot0)=5a-4b+c$。",
      "$a(2\\cdot4-3\\cdot1)-b(1\\cdot4-3\\cdot0)+c(1\\cdot1-2\\cdot0)=5a-4b+c$."),
    S("相加", "Add",
      "$(-5a+4b-c)+(5a-4b+c)=0$，选 A。",
      "$(-5a+4b-c)+(5a-4b+c)=0$, option A.")])

# 7
mc(7, 2, "inverse-composite", "反函数与复合函数", "Inverse and composite functions",
   "已知 $f^{-1}:x\\mapsto\\dfrac{2x-1}{x+3}$，$x\\neq-3$，求函数 $f^{2}$。",
   "Given $f^{-1}:x\\mapsto\\dfrac{2x-1}{x+3}$ for $x\\neq-3$, find the function $f^{2}$.",
   [("$f^{2}:x\\mapsto\\dfrac{8x+5}{3-5x}$，$x\\neq\\dfrac{3}{5}$", "$f^{2}:x\\mapsto\\dfrac{8x+5}{3-5x}$, $x\\neq\\dfrac{3}{5}$"),
    ("$f^{2}:x\\mapsto\\dfrac{8x+5}{5x-3}$，$x\\neq\\dfrac{3}{5}$", "$f^{2}:x\\mapsto\\dfrac{8x+5}{5x-3}$, $x\\neq\\dfrac{3}{5}$"),
    ("$f^{2}:x\\mapsto\\dfrac{3x+1}{2-x}$，$x\\neq2$", "$f^{2}:x\\mapsto\\dfrac{3x+1}{2-x}$, $x\\neq2$"),
    ("$f^{2}:x\\mapsto\\dfrac{3x+1}{(1-2x)^{2}}$，$x\\neq2$", "$f^{2}:x\\mapsto\\dfrac{3x+1}{(1-2x)^{2}}$, $x\\neq2$")], 0,
   "先由 $y=f^{-1}(x)$ 反解出 $f(x)$，再令 $f^{2}(x)=f(f(x))$ 化简。",
   "First solve $y=f^{-1}(x)$ for $x$ to get $f(x)$, then simplify $f^{2}(x)=f(f(x))$.",
   [S("求 $f$", "Find $f$",
      "令 $y=\\dfrac{2x-1}{x+3}$，则 $y(x+3)=2x-1\\Rightarrow yx+3y=2x-1\\Rightarrow x(y-2)=-1-3y\\Rightarrow x=\\dfrac{-3y-1}{y-2}$，故 $f(x)=\\dfrac{-3x-1}{x-2}$，$x\\neq2$。",
      "Put $y=\\dfrac{2x-1}{x+3}$; then $y(x+3)=2x-1\\Rightarrow yx+3y=2x-1\\Rightarrow x(y-2)=-1-3y\\Rightarrow x=\\dfrac{-3y-1}{y-2}$, so $f(x)=\\dfrac{-3x-1}{x-2}$, $x\\neq2$."),
    S("求 $f^{2}$", "Find $f^{2}$",
      "$f(f(x))=\\dfrac{-3\\cdot\\frac{-3x-1}{x-2}-1}{\\frac{-3x-1}{x-2}-2}=\\dfrac{(9x+3)-(x-2)}{(-3x-1)-2(x-2)}=\\dfrac{8x+5}{-5x+3}$，故 $f^{2}(x)=\\dfrac{8x+5}{3-5x}$，$x\\neq\\dfrac{3}{5}$（且 $x\\neq2$），选 A。",
      "$f(f(x))=\\dfrac{-3\\cdot\\frac{-3x-1}{x-2}-1}{\\frac{-3x-1}{x-2}-2}=\\dfrac{(9x+3)-(x-2)}{(-3x-1)-2(x-2)}=\\dfrac{8x+5}{-5x+3}$, so $f^{2}(x)=\\dfrac{8x+5}{3-5x}$ with $x\\neq\\dfrac{3}{5}$ (and $x\\neq2$), option A.")])

# 8
mc(8, 3, "binomial-theorem", "二项式定理", "Binomial theorem",
   "若 $\\left(\\sqrt[3]{x}+\\dfrac{a}{x}\\right)^{12}$ 展开式中的常数项是 $-1760$，求 $a$ 的值。",
   "If the constant term in the expansion of $\\left(\\sqrt[3]{x}+\\dfrac{a}{x}\\right)^{12}$ is $-1760$, find the value of $a$.",
   [("$-2$", "$-2$"), ("$-1$", "$-1$"), ("$0$", "$0$"), ("$1$", "$1$")], 0,
   "写出通项 $T_{r+1}=\\binom{12}{r}(\\sqrt[3]{x})^{12-r}\\left(\\dfrac{a}{x}\\right)^{r}$，让 $x$ 的指数等于 $0$ 定出 $r$。",
   "Write the general term $T_{r+1}=\\binom{12}{r}(\\sqrt[3]{x})^{12-r}\\left(\\dfrac{a}{x}\\right)^{r}$ and set the index of $x$ equal to $0$ to determine $r$.",
   [S("通项", "General term",
      "$T_{r+1}=\\binom{12}{r}\\left(x^{\\frac{1}{3}}\\right)^{12-r}(ax^{-1})^{r}=\\binom{12}{r}a^{r}x^{\\frac{12-r}{3}-r}=\\binom{12}{r}a^{r}x^{\\frac{12-4r}{3}}$。",
      "$T_{r+1}=\\binom{12}{r}\\left(x^{\\frac{1}{3}}\\right)^{12-r}(ax^{-1})^{r}=\\binom{12}{r}a^{r}x^{\\frac{12-r}{3}-r}=\\binom{12}{r}a^{r}x^{\\frac{12-4r}{3}}$."),
    S("定 $r$", "Determine $r$",
      "常数项要求 $\\dfrac{12-4r}{3}=0\\Rightarrow r=3$。",
      "For a constant term, $\\dfrac{12-4r}{3}=0\\Rightarrow r=3$."),
    S("求 $a$", "Solve for $a$",
      "$\\binom{12}{3}a^{3}=220a^{3}=-1760\\Rightarrow a^{3}=-8\\Rightarrow a=-2$，选 A。",
      "$\\binom{12}{3}a^{3}=220a^{3}=-1760\\Rightarrow a^{3}=-8\\Rightarrow a=-2$, option A.")])

# 9
mc(9, 3, "rational-inequality", "分式不等式", "Rational inequality",
   "解不等式 $\\dfrac{11}{x-3}\\leq -5x-1$。",
   "Solve the inequality $\\dfrac{11}{x-3}\\leq -5x-1$.",
   [("$x<\\dfrac{4}{5}$ 或 $2<x<3$", "$x<\\dfrac{4}{5}$ or $2<x<3$"),
    ("$x<\\dfrac{4}{5}$ 或 $2\\leq x<3$", "$x<\\dfrac{4}{5}$ or $2\\leq x<3$"),
    ("$x\\leq\\dfrac{4}{5}$ 或 $2<x<3$", "$x\\leq\\dfrac{4}{5}$ or $2<x<3$"),
    ("$x\\leq\\dfrac{4}{5}$ 或 $2\\leq x<3$", "$x\\leq\\dfrac{4}{5}$ or $2\\leq x<3$")], 3,
   "全部移到同一边通分，化成「一个多项式除以 $x-3$」的形式，再画符号表。切记 $x=3$ 不能取。",
   "Move everything to one side and combine into a single fraction over $x-3$, then use a sign chart. Note that $x=3$ is excluded.",
   [S("通分", "Combine",
      "$\\dfrac{11}{x-3}+5x+1\\leq0\\Rightarrow\\dfrac{11+(5x+1)(x-3)}{x-3}\\leq0$，分子 $=5x^{2}-14x+8=(5x-4)(x-2)$。",
      "$\\dfrac{11}{x-3}+5x+1\\leq0\\Rightarrow\\dfrac{11+(5x+1)(x-3)}{x-3}\\leq0$; the numerator is $5x^{2}-14x+8=(5x-4)(x-2)$."),
    S("符号表", "Sign chart",
      "临界点为 $\\dfrac{4}{5}$、$2$、$3$。$x<\\dfrac{4}{5}$ 时三项皆负、取负；$\\dfrac{4}{5}<x<2$ 为正；$2<x<3$ 为负；$x>3$ 为正。",
      "Critical values are $\\dfrac{4}{5}$, $2$ and $3$. For $x<\\dfrac{4}{5}$ all three factors are negative, giving a negative value; it is positive on $\\dfrac{4}{5}<x<2$, negative on $2<x<3$, positive for $x>3$."),
    S("取解", "Read off the solution",
      "要「$\\leq0$」：$x\\leq\\dfrac{4}{5}$（含等号，因 $x=\\frac45$ 时分子为零）或 $2\\leq x<3$（$x=3$ 分母为零，不可取）。选 D。",
      "We need $\\leq0$: $x\\leq\\dfrac{4}{5}$ (equality allowed, the numerator vanishes at $x=\\frac45$) or $2\\leq x<3$ ($x=3$ makes the denominator zero, so it is excluded). Option D.")])

# 10
mc(10, 3, "distance-parallel-lines", "平行线间的距离", "Distance between parallel lines",
   "求两条平行线 $8x+6y-5=0$ 与 $16x+12y-65=0$ 之间的距离。",
   "Find the distance between the parallel lines $8x+6y-5=0$ and $16x+12y-65=0$.",
   [("$\\dfrac{7}{2}$", "$\\dfrac{7}{2}$"), ("$\\dfrac{15}{2}$", "$\\dfrac{15}{2}$"),
    ("$\\dfrac{11}{4}$", "$\\dfrac{11}{4}$"), ("$7$", "$7$")], 2,
   "先把两式的 $x$、$y$ 系数化成一样，再用 $d=\\dfrac{|c_{1}-c_{2}|}{\\sqrt{a^{2}+b^{2}}}$。",
   "First make the coefficients of $x$ and $y$ the same, then use $d=\\dfrac{|c_{1}-c_{2}|}{\\sqrt{a^{2}+b^{2}}}$.",
   [S("化成同系数", "Match the coefficients",
      "第二式除以 $2$：$8x+6y-\\dfrac{65}{2}=0$。",
      "Divide the second equation by $2$: $8x+6y-\\dfrac{65}{2}=0$."),
    S("代入公式", "Apply the formula",
      "$d=\\dfrac{\\left|-5+\\frac{65}{2}\\right|}{\\sqrt{8^{2}+6^{2}}}=\\dfrac{\\frac{55}{2}}{10}=\\dfrac{55}{20}=\\dfrac{11}{4}$，选 C。",
      "$d=\\dfrac{\\left|-5+\\frac{65}{2}\\right|}{\\sqrt{8^{2}+6^{2}}}=\\dfrac{\\frac{55}{2}}{10}=\\dfrac{55}{20}=\\dfrac{11}{4}$, option C.")])

# 11
mc(11, 3, "cone-from-sector", "扇形折成圆锥", "Sector folded into a cone",
   "将一个半径为 $15$ cm、圆心角为 $120^\\circ$ 的扇形，折成一个直圆锥，求此直圆锥的高。",
   "A sector of radius $15$ cm and central angle $120^\\circ$ is folded into a right circular cone. Find the height of the cone.",
   [("$5$ cm", "$5$ cm"), ("$5\\sqrt{2}$ cm", "$5\\sqrt{2}$ cm"), ("$10$ cm", "$10$ cm"), ("$10\\sqrt{2}$ cm", "$10\\sqrt{2}$ cm")], 3,
   "扇形的弧长成为圆锥底圆的周长，扇形的半径成为圆锥的斜高；再用勾股定理求高。",
   "The arc of the sector becomes the circumference of the cone's base and the sector's radius becomes the slant height; then use Pythagoras to get the height.",
   [S("底面半径", "Base radius",
      "弧长 $=\\dfrac{120}{360}\\cdot2\\pi(15)=10\\pi$，令 $2\\pi r=10\\pi$ 得 $r=5$ cm。",
      "Arc length $=\\dfrac{120}{360}\\cdot2\\pi(15)=10\\pi$; setting $2\\pi r=10\\pi$ gives $r=5$ cm."),
    S("求高", "Find the height",
      "斜高 $l=15$ cm，$h=\\sqrt{l^{2}-r^{2}}=\\sqrt{225-25}=\\sqrt{200}=10\\sqrt{2}$ cm，选 D。",
      "Slant height $l=15$ cm, so $h=\\sqrt{l^{2}-r^{2}}=\\sqrt{225-25}=\\sqrt{200}=10\\sqrt{2}$ cm, option D.")])

# 12
mc(12, 3, "latitude-longitude", "经纬度", "Latitude and longitude",
   "已知 $A$ 及 $B$ 两座城市位于同一经线上，它们沿着经线的距离是 $2700$ 海里，且 $B$ 位于 $A$ 的正北方。若 $A$ 的纬度是 $35^\\circ\\text{S}$，求 $B$ 的纬度。",
   "Cities $A$ and $B$ lie on the same meridian, $2700$ nautical miles apart measured along the meridian, and $B$ is due north of $A$. If the latitude of $A$ is $35^\\circ\\text{S}$, find the latitude of $B$.",
   [("$35^\\circ\\text{N}$", "$35^\\circ\\text{N}$"), ("$10^\\circ\\text{N}$", "$10^\\circ\\text{N}$"),
    ("$8^\\circ\\text{N}$", "$8^\\circ\\text{N}$"), ("$10^\\circ\\text{S}$", "$10^\\circ\\text{S}$")], 1,
   "同一经线上 $1'$ 纬度约合 $1$ 海里，先由距离求出纬度差，再往北加。",
   "On the same meridian, $1'$ of latitude is about $1$ nautical mile; find the difference in latitude, then move north.",
   [S("纬度差", "Latitude difference",
      "$\\Delta\\varphi=\\dfrac{2700}{60}=45^\\circ$。",
      "$\\Delta\\varphi=\\dfrac{2700}{60}=45^\\circ$."),
    S("往北加", "Move north",
      "$35^\\circ\\text{S}$ 往北 $45^\\circ$：$35^\\circ-45^\\circ=-10^\\circ$，即 $10^\\circ\\text{N}$，选 B。",
      "$45^\\circ$ north of $35^\\circ\\text{S}$: $35^\\circ-45^\\circ=-10^\\circ$, i.e. $10^\\circ\\text{N}$, option B.")])

# 13
mc(13, 3, "correlation", "相关", "Correlation",
   "下列哪一组的变数最可能是负相关？",
   "Which of the following pairs of variables is most likely to be negatively correlated?",
   [("考生的身高与得分", "The height and the score of a candidate"),
    ("备考的时间与得分", "The revision time and the score obtained"),
    ("人的身高与体重", "The height and the weight of a person"),
    ("海拔高度与温度", "The altitude above sea level and the temperature")], 3,
   "负相关就是「一个变大，另一个倾向变小」。逐个想两个量之间的实际关系。",
   "Negative correlation means that as one grows the other tends to shrink. Think about how each pair behaves in reality.",
   [S("逐个判断", "Check each pair",
      "身高与得分无明显关系；备考时间越多得分越高（正相关）；身高与体重一般同向变化（正相关）；海拔越高气温越低，明显反向。",
      "Height and score show no clear relation; more revision time gives a higher score (positive); taller people tend to weigh more (positive); the higher the altitude the lower the temperature, clearly in opposite directions."),
    S("结论", "Conclusion",
      "只有「海拔高度与温度」是负相关，选 D。",
      "Only altitude and temperature are negatively correlated, option D.")])

# 14
mc(14, 3, "combination", "组合", "Combinations",
   "9 件不同的玩具分成 3 堆，每堆 3 件，有几种分法？",
   "Nine different toys are divided into 3 piles of 3 each. How many ways are there?",
   [("$280$", "$280$"), ("$560$", "$560$"), ("$1680$", "$1680$"), ("$10080$", "$10080$")], 0,
   "先按「有编号的三堆」分（$\\binom{9}{3}\\binom{6}{3}\\binom{3}{3}$），因为三堆没有编号且大小相同，再除以 $3!$。",
   "First count with labelled piles, $\\binom{9}{3}\\binom{6}{3}\\binom{3}{3}$; since the three equal piles are unlabelled, divide by $3!$.",
   [S("有编号的三堆", "Labelled piles",
      "$\\binom{9}{3}\\binom{6}{3}\\binom{3}{3}=84\\times20\\times1=1680$。",
      "$\\binom{9}{3}\\binom{6}{3}\\binom{3}{3}=84\\times20\\times1=1680$."),
    S("去重复", "Remove repeats",
      "三堆大小相同、没有编号，每种分法被算了 $3!=6$ 次：$\\dfrac{1680}{6}=280$，选 A。",
      "The three piles have equal size and no labels, so each division is counted $3!=6$ times: $\\dfrac{1680}{6}=280$, option A.")])

# 15
mc(15, 3, "permutation", "排列", "Permutations",
   "把「ASYMPTOTIC」一字中所有字母作排列，$A$、$I$、$O$ 必排在奇数位有多少种排法？",
   "How many arrangements of the letters in the word ASYMPTOTIC have $A$, $I$ and $O$ in odd-numbered positions?",
   [("$75600$", "$75600$"), ("$151200$", "$151200$"), ("$302400$", "$302400$"), ("$1814400$", "$1814400$")], 1,
   "先把 $A$、$I$、$O$ 安置在 5 个奇数位上（$P(5,3)$），其余 7 个字母（含两个 $T$）排入剩下的 7 个位置，记得除以 $2!$。",
   "Place $A$, $I$, $O$ in 3 of the 5 odd positions ($P(5,3)$), then arrange the remaining 7 letters (with two $T$'s) in the remaining 7 positions, dividing by $2!$.",
   [S("奇数位放 $A,I,O$", "Place $A,I,O$ on odd positions",
      "10 个字母占 10 个位置，奇数位为第 $1,3,5,7,9$ 共 5 个，$A$、$I$、$O$ 占其中 3 个：$P(5,3)=5\\times4\\times3=60$。",
      "The 10 letters fill 10 positions; the odd positions are the $1$st, $3$rd, $5$th, $7$th and $9$th, so 5 of them. $A$, $I$, $O$ take 3: $P(5,3)=5\\times4\\times3=60$."),
    S("其余字母", "Remaining letters",
      "剩下 $S,Y,M,P,T,T,C$ 共 7 个（$T$ 重复两次）排入其余 7 个位置：$\\dfrac{7!}{2!}=2520$。",
      "The remaining letters $S,Y,M,P,T,T,C$ (with $T$ repeated twice) fill the other 7 positions: $\\dfrac{7!}{2!}=2520$."),
    S("相乘", "Multiply",
      "$60\\times2520=151200$，选 B。",
      "$60\\times2520=151200$, option B.")])

# 16
mc(16, 4, "trigonometry", "三角恒等式", "Trigonometric identities",
   "已知 $\\sin A=-\\dfrac{3}{5}$，$\\tan B=\\dfrac{5}{12}$，$A$ 及 $B$ 分别是在第三及第一象限角，求 $\\sec(A-B)$ 的值。",
   "Given $\\sin A=-\\dfrac{3}{5}$ and $\\tan B=\\dfrac{5}{12}$, where $A$ lies in the third quadrant and $B$ in the first quadrant, find $\\sec(A-B)$.",
   [("$-\\dfrac{65}{63}$", "$-\\dfrac{65}{63}$"), ("$-\\dfrac{65}{33}$", "$-\\dfrac{65}{33}$"),
    ("$\\dfrac{39}{14}$", "$\\dfrac{39}{14}$"), ("$\\dfrac{65}{33}$", "$\\dfrac{65}{33}$")], 0,
   "先由象限定出 $\\cos A$、$\\cos B$、$\\sin B$ 的符号，算 $\\cos(A-B)$，最后取倒数得 $\\sec(A-B)$。",
   "Use the quadrants to fix the signs of $\\cos A$, $\\cos B$ and $\\sin B$, compute $\\cos(A-B)$, then take the reciprocal to get $\\sec(A-B)$.",
   [S("求同角三角比", "Find the other ratios",
      "$A$ 在第三象限，$\\sin A=-\\dfrac{3}{5}\\Rightarrow\\cos A=-\\dfrac{4}{5}$；$B$ 在第一象限，$\\tan B=\\dfrac{5}{12}\\Rightarrow\\sin B=\\dfrac{5}{13}$，$\\cos B=\\dfrac{12}{13}$。",
      "$A$ is in the third quadrant, so $\\sin A=-\\dfrac{3}{5}\\Rightarrow\\cos A=-\\dfrac{4}{5}$; $B$ is in the first quadrant, so $\\tan B=\\dfrac{5}{12}\\Rightarrow\\sin B=\\dfrac{5}{13}$ and $\\cos B=\\dfrac{12}{13}$."),
    S("展开", "Expand",
      "$\\cos(A-B)=\\cos A\\cos B+\\sin A\\sin B=\\left(-\\dfrac{4}{5}\\right)\\left(\\dfrac{12}{13}\\right)+\\left(-\\dfrac{3}{5}\\right)\\left(\\dfrac{5}{13}\\right)=\\dfrac{-48-15}{65}=-\\dfrac{63}{65}$。",
      "$\\cos(A-B)=\\cos A\\cos B+\\sin A\\sin B=\\left(-\\dfrac{4}{5}\\right)\\left(\\dfrac{12}{13}\\right)+\\left(-\\dfrac{3}{5}\\right)\\left(\\dfrac{5}{13}\\right)=\\dfrac{-48-15}{65}=-\\dfrac{63}{65}$."),
    S("取倒数", "Reciprocal",
      "$\\sec(A-B)=\\dfrac{1}{\\cos(A-B)}=-\\dfrac{65}{63}$，选 A。",
      "$\\sec(A-B)=\\dfrac{1}{\\cos(A-B)}=-\\dfrac{65}{63}$, option A.")])

# 17
mc(17, 4, "variance", "方差", "Variance",
   "已知 9 个数据的总和及平方和各为 $62$ 和 $438$。若其中的两个数据 $5$ 和 $8$ 删掉，求新的方差。",
   "For 9 data values the sum and the sum of squares are $62$ and $438$ respectively. If the two values $5$ and $8$ are removed, find the variance of the remaining data.",
   [("$0.4012$", "$0.4012$"), ("$0.7891$", "$0.7891$"), ("$0.8571$", "$0.8571$"), ("$0.9258$", "$0.9258$")], 2,
   "先扣除 $5$ 与 $8$ 对总和、平方和的贡献，得新的 $n$、$\\sum x$、$\\sum x^{2}$，再用 $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar{x}^{2}$。",
   "Subtract the contributions of $5$ and $8$ from both totals to get the new $n$, $\\sum x$ and $\\sum x^{2}$, then use $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar{x}^{2}$.",
   [S("新的总和", "New totals",
      "$n=9-2=7$，$\\sum x=62-5-8=49$，$\\sum x^{2}=438-25-64=349$，平均 $\\bar{x}=\\dfrac{49}{7}=7$。",
      "$n=9-2=7$, $\\sum x=62-5-8=49$, $\\sum x^{2}=438-25-64=349$, and the mean is $\\bar{x}=\\dfrac{49}{7}=7$."),
    S("方差", "Variance",
      "$\\sigma^{2}=\\dfrac{349}{7}-7^{2}=49.8571-49=0.8571$，选 C。",
      "$\\sigma^{2}=\\dfrac{349}{7}-7^{2}=49.8571-49=0.8571$, option C.")])

# 18
mc(18, 4, "section-formula", "定比分点", "Section formula",
   "已知 $A$ 是直线 $x-y+2=0$ 的一点，$B$ 的坐标为 $(2,-3)$。若点 $P(p,-11)$ 外分 $AB$ 且 $2AP=3PB$，求 $p$ 的值。",
   "Point $A$ lies on the line $x-y+2=0$ and $B$ is $(2,-3)$. If $P(p,-11)$ divides $AB$ externally with $2AP=3PB$, find $p$.",
   [("$-8$", "$-8$"), ("$-4$", "$-4$"), ("$4$", "$4$"), ("$8$", "$8$")], 3,
   "$2AP=3PB$ 即 $AP:PB=3:2$，外分点时 $P=\\dfrac{3B-2A}{3-2}$；先用 $P$ 的 $y$ 坐标定出 $A$ 的 $y$，再由直线方程得 $A$ 的 $x$。",
   "$2AP=3PB$ means $AP:PB=3:2$; for external division $P=\\dfrac{3B-2A}{3-2}$. Use the $y$-coordinate of $P$ to get the $y$-coordinate of $A$, then the line equation gives its $x$-coordinate.",
   [S("定 $A$", "Locate $A$",
      "由 $-11=\\dfrac{3(-3)-2y_{A}}{1}=-9-2y_{A}$ 得 $y_{A}=1$；代回 $x-y+2=0$ 得 $x_{A}=-1$，即 $A(-1,1)$。",
      "From $-11=\\dfrac{3(-3)-2y_{A}}{1}=-9-2y_{A}$ we get $y_{A}=1$; substituting into $x-y+2=0$ gives $x_{A}=-1$, so $A(-1,1)$."),
    S("求 $p$", "Find $p$",
      "$p=\\dfrac{3(2)-2(-1)}{1}=8$，选 D。",
      "$p=\\dfrac{3(2)-2(-1)}{1}=8$, option D.")])

# 19
mc(19, 4, "related-rates", "变率", "Related rates",
   "一球体的半径以 $0.3\\ \\text{cm}\\,\\text{s}^{-1}$ 的速度增加。当其半径为 $10$ cm 时，求其体积的变率。",
   "The radius of a sphere increases at $0.3\\ \\text{cm}\\,\\text{s}^{-1}$. Find the rate of change of its volume when the radius is $10$ cm.",
   [("$100\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$", "$100\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$"),
    ("$120\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$", "$120\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$"),
    ("$150\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$", "$150\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$"),
    ("$180\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$", "$180\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$")], 1,
   "$V=\\dfrac{4}{3}\\pi r^{3}$，先求 $\\dfrac{dV}{dr}=4\\pi r^{2}$，再用链式法则乘上 $\\dfrac{dr}{dt}$。",
   "With $V=\\dfrac{4}{3}\\pi r^{3}$ first get $\\dfrac{dV}{dr}=4\\pi r^{2}$, then multiply by $\\dfrac{dr}{dt}$ by the chain rule.",
   [S("求导", "Differentiate",
      "$V=\\dfrac{4}{3}\\pi r^{3}\\Rightarrow\\dfrac{dV}{dr}=4\\pi r^{2}$。",
      "$V=\\dfrac{4}{3}\\pi r^{3}\\Rightarrow\\dfrac{dV}{dr}=4\\pi r^{2}$."),
    S("代入", "Substitute",
      "$\\dfrac{dV}{dt}=4\\pi r^{2}\\dfrac{dr}{dt}=4\\pi(10)^{2}(0.3)=120\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$，选 B。",
      "$\\dfrac{dV}{dt}=4\\pi r^{2}\\dfrac{dr}{dt}=4\\pi(10)^{2}(0.3)=120\\pi\\ \\text{cm}^{3}\\text{s}^{-1}$, option B.")])

# 20
mc(20, 4, "definite-integral", "定积分", "Definite integral",
   "计算 $\\displaystyle\\int_{0}^{\\frac{\\sqrt{2}}{2}}\\dfrac{x}{1-x^{4}}\\,dx$。",
   "Evaluate $\\displaystyle\\int_{0}^{\\frac{\\sqrt{2}}{2}}\\dfrac{x}{1-x^{4}}\\,dx$.",
   [("$\\dfrac{1}{8}\\ln3$", "$\\dfrac{1}{8}\\ln3$"), ("$\\dfrac{1}{4}\\ln3$", "$\\dfrac{1}{4}\\ln3$"),
    ("$\\dfrac{1}{2}\\ln3$", "$\\dfrac{1}{2}\\ln3$"), ("$\\ln3$", "$\\ln3$")], 1,
   "令 $u=x^{2}$，则 $du=2x\\,dx$，被积式化成 $\\dfrac{1}{1-u^{2}}$，用 $\\displaystyle\\int\\dfrac{du}{1-u^{2}}=\\dfrac{1}{2}\\ln\\left|\\dfrac{1+u}{1-u}\\right|$。",
   "Let $u=x^{2}$, so $du=2x\\,dx$; the integrand becomes $\\dfrac{1}{1-u^{2}}$ and $\\displaystyle\\int\\dfrac{du}{1-u^{2}}=\\dfrac{1}{2}\\ln\\left|\\dfrac{1+u}{1-u}\\right|$.",
   [S("换元", "Substitute",
      "令 $u=x^{2}$，$du=2x\\,dx$；$x=0\\Rightarrow u=0$，$x=\\dfrac{\\sqrt{2}}{2}\\Rightarrow u=\\dfrac{1}{2}$。",
      "Let $u=x^{2}$, $du=2x\\,dx$; $x=0\\Rightarrow u=0$ and $x=\\dfrac{\\sqrt{2}}{2}\\Rightarrow u=\\dfrac{1}{2}$."),
    S("积分", "Integrate",
      "$\\displaystyle\\int_{0}^{\\frac{\\sqrt{2}}{2}}\\dfrac{x}{1-x^{4}}dx=\\dfrac{1}{2}\\int_{0}^{\\frac{1}{2}}\\dfrac{du}{1-u^{2}}=\\dfrac{1}{2}\\cdot\\dfrac{1}{2}\\left[\\ln\\left|\\dfrac{1+u}{1-u}\\right|\\right]_{0}^{\\frac{1}{2}}=\\dfrac{1}{4}\\ln\\dfrac{\\frac{3}{2}}{\\frac{1}{2}}=\\dfrac{1}{4}\\ln3$，选 B。",
      "$\\displaystyle\\int_{0}^{\\frac{\\sqrt{2}}{2}}\\dfrac{x}{1-x^{4}}dx=\\dfrac{1}{2}\\int_{0}^{\\frac{1}{2}}\\dfrac{du}{1-u^{2}}=\\dfrac{1}{2}\\cdot\\dfrac{1}{2}\\left[\\ln\\left|\\dfrac{1+u}{1-u}\\right|\\right]_{0}^{\\frac{1}{2}}=\\dfrac{1}{4}\\ln\\dfrac{\\frac{3}{2}}{\\frac{1}{2}}=\\dfrac{1}{4}\\ln3$, option B.")])

out = {
    "paper": "2025-peimin",
    "section": "美里培民中学 2025 高级数学 模拟考试",
    "note": "试卷一 20 题选择题（每题 2%，全做 40%）。原卷无答案卷，答案全部自行计算并数值核对。",
    "questions": Q,
}
with io.open("data/_pm_p1.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("P1", len(Q))