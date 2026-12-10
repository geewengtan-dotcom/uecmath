# -*- coding: utf-8 -*-
"""2023 亚罗士打吉华 毕业考 试卷一：20 题选择题"""
import io, json, os

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
Q = []


def add(no, page, topic, tzh, ten, zh, en, opts, ans, hint, hint_en, sol, figure=None, table=None):
    d = {"no": no, "page": page, "topic": topic, "topicZh": tzh, "topicEn": ten,
         "zh": zh, "en": en,
         "options": [{"zh": a, "en": b} for a, b in opts],
         "answer": ans, "status": "checked", "hint": hint, "hintEn": hint_en, "solution": sol}
    if figure:
        d["figure"] = figure
    if table:
        d["table"] = table
    Q.append(d)


def S(label, len_, t, te):
    return {"label": label, "labelEn": len_, "text": t, "textEn": te}


# 1 -------------------------------------------------------------------
add(1, 1, "arithmetic-sequence", "等差数列", "Arithmetic sequence",
    "数列 $1, 3, 5, 7, \\cdots$ 的第几项是 $81$？",
    "Which term of the sequence $1, 3, 5, 7, \\cdots$ equals $81$?",
    [("$31$", "$31$"), ("$41$", "$41$"), ("$51$", "$51$"), ("$61$", "$61$")], 1,
    "这是等差数列：首项 $a=1$，公差 $d=2$，通项 $T_n=a+(n-1)d$。把 $81$ 代进去解 $n$。",
    "It is an arithmetic sequence with first term $a=1$ and common difference $d=2$, so $T_n=a+(n-1)d$. Put $81$ in and solve for $n$.",
    [S("通项", "General term", "$T_n=1+(n-1)\\cdot2=2n-1$。", "$T_n=1+(n-1)\\cdot2=2n-1$."),
     S("解 $n$", "Solve for $n$", "$2n-1=81\\Rightarrow 2n=82\\Rightarrow n=41$，故为第 $41$ 项，选 B。",
       "$2n-1=81\\Rightarrow 2n=82\\Rightarrow n=41$, i.e. the $41$st term, option B.")])

# 2 -------------------------------------------------------------------
add(2, 1, "piecewise-function", "分段函数", "Piecewise function",
    "若函数 $f:\\mathbb{R}\\to\\mathbb{R}$ 定义成 $f(x)=\\begin{cases}x^{2}+2x, & x<-1\\\\ 5x^{2}-3x, & x\\geq -1\\end{cases}$，试求 $f(3)$ 的值。",
    "A function $f:\\mathbb{R}\\to\\mathbb{R}$ is defined by $f(x)=\\begin{cases}x^{2}+2x, & x<-1\\\\ 5x^{2}-3x, & x\\geq -1\\end{cases}$. Find $f(3)$.",
    [("$-36$", "$-36$"), ("$-15$", "$-15$"), ("$15$", "$15$"), ("$36$", "$36$")], 3,
    "先看 $x=3$ 落在哪个范围：$3\\geq -1$，所以用下面那一支。",
    "First decide which piece applies: $3\\geq -1$, so use the lower branch.",
    [S("选分支", "Choose the branch", "$x=3\\geq -1$，取 $f(x)=5x^{2}-3x$。", "Since $x=3\\geq -1$, use $f(x)=5x^{2}-3x$."),
     S("代入", "Substitute", "$f(3)=5(3)^{2}-3(3)=45-9=36$，选 D。", "$f(3)=5(3)^{2}-3(3)=45-9=36$, option D.")])

# 3 -------------------------------------------------------------------
add(3, 1, "quadratic-discriminant", "二次方程的判别式", "Discriminant of a quadratic",
    "如果二次方程式 $4x^{2}-(k+2)x+1=0$ 有两个不相等的根，那么 $k$ 的值是",
    "If the quadratic equation $4x^{2}-(k+2)x+1=0$ has two distinct roots, then $k$ is",
    [("$k>2$", "$k>2$"), ("$k<-6$", "$k<-6$"), ("$k<-6$ 或 $k>2$", "$k<-6$ or $k>2$"), ("$k>-6$", "$k>-6$")], 2,
    "两个不相等实根 $\\Leftrightarrow \\Delta>0$，这里 $\\Delta=[-(k+2)]^{2}-4(4)(1)$。",
    "Two distinct real roots $\\Leftrightarrow \\Delta>0$, where $\\Delta=[-(k+2)]^{2}-4(4)(1)$.",
    [S("判别式", "Discriminant", "$\\Delta=(k+2)^{2}-16>0$，即 $(k+2)^{2}>16$。",
       "$\\Delta=(k+2)^{2}-16>0$, i.e. $(k+2)^{2}>16$."),
     S("解不等式", "Solve", "$k+2>4$ 或 $k+2<-4$，得 $k>2$ 或 $k<-6$，选 C。",
       "$k+2>4$ or $k+2<-4$, giving $k>2$ or $k<-6$, option C.")])

# 4 -------------------------------------------------------------------
add(4, 2, "vieta", "韦达定理", "Vieta's formulas",
    "已知 $x^{2}-6x+m=0$ 的一根比另一根大 $2$，试求 $m$ 的值。",
    "One root of $x^{2}-6x+m=0$ is $2$ greater than the other. Find $m$.",
    [("$8$", "$8$"), ("$-8$", "$-8$"), ("$6$", "$6$"), ("$-6$", "$-6$")], 0,
    "设两根为 $\\alpha,\\alpha+2$，用根的和求出 $\\alpha$，再用根的积求 $m$。",
    "Let the roots be $\\alpha,\\alpha+2$; use the sum of roots to get $\\alpha$, then the product to get $m$.",
    [S("根的和", "Sum of roots", "$\\alpha+(\\alpha+2)=6\\Rightarrow 2\\alpha=4\\Rightarrow\\alpha=2$，两根为 $2,4$。",
       "$\\alpha+(\\alpha+2)=6\\Rightarrow 2\\alpha=4\\Rightarrow\\alpha=2$, so the roots are $2,4$."),
     S("根的积", "Product of roots", "$m=\\alpha(\\alpha+2)=2\\times 4=8$，选 A。",
       "$m=\\alpha(\\alpha+2)=2\\times 4=8$, option A.")])

# 5 -------------------------------------------------------------------
add(5, 2, "remainder-theorem", "余式定理", "Remainder theorem",
    "已知 $f(x)=2x^{3}+ax^{2}-x+4$ 除以 $x-2$ 得余数 $6$，求 $a$ 值。",
    "Given that $f(x)=2x^{3}+ax^{2}-x+4$ leaves a remainder of $6$ when divided by $x-2$, find $a$.",
    [("$-2$", "$-2$"), ("$-3$", "$-3$"), ("$3$", "$3$"), ("$5$", "$5$")], 1,
    "余式定理：除以 $x-2$ 的余数就是 $f(2)$。",
    "Remainder theorem: the remainder on division by $x-2$ is $f(2)$.",
    [S("余式定理", "Remainder theorem", "$f(2)=6$。", "$f(2)=6$."),
     S("代入", "Substitute", "$2(8)+a(4)-2+4=6\\Rightarrow 4a+18=6\\Rightarrow 4a=-12\\Rightarrow a=-3$，选 B。",
       "$2(8)+a(4)-2+4=6\\Rightarrow 4a+18=6\\Rightarrow 4a=-12\\Rightarrow a=-3$, option B.")])

# 6 -------------------------------------------------------------------
add(6, 2, "counting", "排列组合", "Counting",
    "用 $0,7,8,9$ 这四个数字来组成一个偶数。若组成这个偶数的数字可重复，共可组成多少个不同的 4 位偶数？",
    "An even number is formed using the digits $0,7,8,9$. If digits may be repeated, how many different 4-digit even numbers can be formed?",
    [("$69$", "$69$"), ("$70$", "$70$"), ("$96$", "$96$"), ("$64$", "$64$")], 1,
    "末位必须是偶数：只能是 $0$ 或 $8$，分两种情况；首位又不能是 $0$。",
    "The last digit must be even, so it is $0$ or $8$; treat the two cases separately, remembering the leading digit cannot be $0$.",
    [S("末位为 $0$", "Last digit $0$", "首位可取 $7,8,9$（$3$ 种），中间两格各 $4$ 种：$3\\times4\\times4=48$。",
       "The leading digit is one of $7,8,9$ ($3$ ways) and each middle place has $4$ choices: $3\\times4\\times4=48$."),
     S("末位为 $8$", "Last digit $8$", "首位只能取 $7,9$（$2$ 种），中间两格各 $4$ 种：$2\\times4\\times4=32$。",
       "The leading digit must be $7$ or $9$ ($2$ ways) and each middle place has $4$ choices: $2\\times4\\times4=32$."),
     S("合计", "Total", "$48+32=80$ 个。",
       "$48+32=80$ numbers."),
     S("说明", "Note", "原卷四个选项（$69,70,96,64$）都没有 $80$，应是选项排版有误；按题意正确值是 $80$，若必须从选项中选，最接近的 B（$70$）疑为 $80$ 印错。",
       "None of the printed options ($69,70,96,64$) equals $80$, so the option list appears to be misprinted. The correct count is $80$; if a choice must be made, option B ($70$) is most likely a misprint of $80$.")])

# 7 -------------------------------------------------------------------
add(7, 2, "derivative", "导数", "Differentiation",
    "假设 $f(x)=(x-5)^{2}+7x+8$，求 $f'(7)$。",
    "Given $f(x)=(x-5)^{2}+7x+8$, find $f'(7)$.",
    [("$0$", "$0$"), ("$7$", "$7$"), ("$9$", "$9$"), ("$11$", "$11$")], 3,
    "先求导：$(x-5)^{2}$ 的导数是 $2(x-5)$，再把 $x=7$ 代入。",
    "Differentiate first: the derivative of $(x-5)^{2}$ is $2(x-5)$, then substitute $x=7$.",
    [S("求导", "Differentiate", "$f'(x)=2(x-5)+7=2x-3$。", "$f'(x)=2(x-5)+7=2x-3$."),
     S("代入", "Substitute", "$f'(7)=14-3=11$，选 D。", "$f'(7)=14-3=11$, option D.")])

# 8 -------------------------------------------------------------------
add(8, 2, "definite-integral", "定积分的性质", "Properties of definite integrals",
    "已知 $\\displaystyle\\int_{2}^{5} f(x)\\,dx=6$ 且 $\\displaystyle\\int_{5}^{2}[f(x)-k]\\,dx=39$，求 $k$ 的值。",
    "Given $\\displaystyle\\int_{2}^{5} f(x)\\,dx=6$ and $\\displaystyle\\int_{5}^{2}[f(x)-k]\\,dx=39$, find $k$.",
    [("$-15$", "$-15$"), ("$-11$", "$-11$"), ("$15$", "$15$"), ("$11$", "$11$")], 2,
    "注意上下限反了要变号：$\\int_{5}^{2}f=-6$；再把 $k$ 的积分单独算出来。",
    "Watch the reversed limits: $\\int_{5}^{2}f=-6$. Then evaluate the integral of the constant $k$ separately.",
    [S("拆开", "Split", "$\\int_{5}^{2}f(x)\\,dx-k\\int_{5}^{2}dx=39$。", "$\\int_{5}^{2}f(x)\\,dx-k\\int_{5}^{2}dx=39$."),
     S("代入", "Substitute", "$-6-k(2-5)=-6+3k=39\\Rightarrow 3k=45\\Rightarrow k=15$，选 C。",
       "$-6-k(2-5)=-6+3k=39\\Rightarrow 3k=45\\Rightarrow k=15$, option C.")])

# 9 -------------------------------------------------------------------
add(9, 3, "logarithm", "对数换底", "Change of base",
    "已知 $\\log 2=a$ 及 $\\log 3=b$，$\\log_{5}12=$",
    "Given $\\log 2=a$ and $\\log 3=b$, $\\log_{5}12=$",
    [("$\\dfrac{2a+b}{1-a}$", "$\\dfrac{2a+b}{1-a}$"), ("$\\dfrac{2a+b}{1+a}$", "$\\dfrac{2a+b}{1+a}$"),
     ("$\\dfrac{a+2b}{a-1}$", "$\\dfrac{a+2b}{a-1}$"), ("$\\dfrac{2a+b}{a-1}$", "$\\dfrac{2a+b}{a-1}$")], 0,
    "换底：$\\log_{5}12=\\dfrac{\\log 12}{\\log 5}$，分子拆成 $\\log 4+\\log 3$，分母用 $\\log 5=1-\\log 2$。",
    "Change the base: $\\log_{5}12=\\dfrac{\\log 12}{\\log 5}$, split the numerator as $\\log 4+\\log 3$ and use $\\log 5=1-\\log 2$.",
    [S("分子", "Numerator", "$\\log 12=\\log(4\\times 3)=\\log 4+\\log 3=2\\log 2+\\log 3=2a+b$。",
       "$\\log 12=\\log(4\\times 3)=\\log 4+\\log 3=2\\log 2+\\log 3=2a+b$."),
     S("分母", "Denominator", "$\\log 5=\\log\\dfrac{10}{2}=1-\\log 2=1-a$。", "$\\log 5=\\log\\dfrac{10}{2}=1-\\log 2=1-a$."),
     S("相除", "Divide", "$\\log_{5}12=\\dfrac{2a+b}{1-a}$，选 A。", "$\\log_{5}12=\\dfrac{2a+b}{1-a}$, option A.")])

# 10 ------------------------------------------------------------------
add(10, 3, "exponential-equation", "指数方程", "Exponential equation",
    "解方程式 $4^{x}-12(2^{x})+32=0$。",
    "Solve the equation $4^{x}-12(2^{x})+32=0$.",
    [("$1$ 或 $2$", "$1$ or $2$"), ("$2$ 或 $4$", "$2$ or $4$"), ("$4$ 或 $8$", "$4$ or $8$"), ("$2$ 或 $3$", "$2$ or $3$")], 3,
    "把 $4^{x}$ 写成 $(2^{x})^{2}$，令 $u=2^{x}$ 得到一个二次方程。",
    "Write $4^{x}=(2^{x})^{2}$ and put $u=2^{x}$ to get a quadratic equation.",
    [S("换元", "Substitute", "令 $u=2^{x}>0$：$u^{2}-12u+32=0$。", "Put $u=2^{x}>0$: $u^{2}-12u+32=0$."),
     S("解 $u$", "Solve for $u$", "$(u-4)(u-8)=0\\Rightarrow u=4$ 或 $u=8$。", "$(u-4)(u-8)=0\\Rightarrow u=4$ or $u=8$."),
     S("回代", "Back-substitute", "$2^{x}=4\\Rightarrow x=2$；$2^{x}=8\\Rightarrow x=3$，选 D。",
       "$2^{x}=4\\Rightarrow x=2$; $2^{x}=8\\Rightarrow x=3$, option D.")])

# 11 ------------------------------------------------------------------
add(11, 3, "sector", "扇形与周长", "Sector and perimeter",
    "右图中，$POQ$ 是一个扇形，其圆心为 $O$。点 $A$ 在 $OP$ 上，$OA:OP=2:3$，已知 $AB$ 垂直于 $OQ$，$\\angle AOB=\\dfrac{\\pi}{3}$ 弧度及 $AP=2\\text{ cm}$。求阴影部分的周长大约是",
    "In the figure, $POQ$ is a sector with centre $O$. The point $A$ lies on $OP$ with $OA:OP=2:3$, $AB$ is perpendicular to $OQ$, $\\angle AOB=\\dfrac{\\pi}{3}$ rad and $AP=2\\text{ cm}$. The perimeter of the shaded region is about",
    [("$6+2\\sqrt3+2\\pi$", "$6+2\\sqrt3+2\\pi$"), ("$\\sqrt3+2\\pi$", "$\\sqrt3+2\\pi$"),
     ("$6+\\sqrt3+\\pi$", "$6+\\sqrt3+\\pi$"), ("$6+2\\pi$", "$6+2\\pi$")], 0,
    "先由 $OA:OP=2:3$ 与 $AP=2$ 求出 $OA=4$、$OP=6$，再逐段算 $AP$、$AB$、$BQ$ 与弧 $PQ$。",
    "Use $OA:OP=2:3$ with $AP=2$ to get $OA=4$ and $OP=6$, then compute $AP$, $AB$, $BQ$ and the arc $PQ$ piece by piece.",
    [S("半径", "Radii", "$OA:OP=2:3$ 且 $AP=OP-OA=2$，故 $OA=4$，$OP=6$。",
       "$OA:OP=2:3$ and $AP=OP-OA=2$, so $OA=4$ and $OP=6$."),
     S("线段", "Segments", "$AB=OA\\sin60^{\\circ}=4\\cdot\\dfrac{\\sqrt3}{2}=2\\sqrt3$；$OB=OA\\cos60^{\\circ}=2$，故 $BQ=6-2=4$。",
       "$AB=OA\\sin60^{\\circ}=4\\cdot\\dfrac{\\sqrt3}{2}=2\\sqrt3$; $OB=OA\\cos60^{\\circ}=2$, so $BQ=6-2=4$."),
     S("弧长", "Arc", "弧 $PQ=OP\\cdot\\dfrac{\\pi}{3}=6\\cdot\\dfrac{\\pi}{3}=2\\pi$。", "Arc $PQ=OP\\cdot\\dfrac{\\pi}{3}=6\\cdot\\dfrac{\\pi}{3}=2\\pi$."),
     S("周长", "Perimeter", "$AP+AB+BQ+\\text{弧}PQ=2+2\\sqrt3+4+2\\pi=6+2\\sqrt3+2\\pi$，选 A。",
       "$AP+AB+BQ+\\text{arc }PQ=2+2\\sqrt3+4+2\\pi=6+2\\sqrt3+2\\pi$, option A.")],
    figure={"src": "fig-q11-1.svg", "alt": "扇形 POQ 与阴影部分",
            "caption": "Figure: sector $POQ$ with $A$ on $OP$, $AB\\perp OQ$",
            "captionZh": "图：扇形 $POQ$，$A$ 在 $OP$ 上，$AB\\perp OQ$"})

# 12 ------------------------------------------------------------------
add(12, 3, "compound-angle", "两角和的正切", "Tangent of a sum",
    "已知 $\\sin A=-\\dfrac{15}{17}$，$\\cos B=-\\dfrac{4}{5}$ 且 $A,B$ 为在同一个象限内，求 $\\tan(A+B)$。",
    "Given $\\sin A=-\\dfrac{15}{17}$ and $\\cos B=-\\dfrac{4}{5}$, with $A$ and $B$ in the same quadrant, find $\\tan(A+B)$.",
    [("$\\dfrac{84}{13}$", "$\\dfrac{84}{13}$"), ("$\\dfrac{13}{84}$", "$\\dfrac{13}{84}$"),
     ("$-\\dfrac{84}{13}$", "$-\\dfrac{84}{13}$"), ("$-\\dfrac{13}{84}$", "$-\\dfrac{13}{84}$")], 2,
    "$\\sin A<0$、$\\cos B<0$，同象限只能是第三象限。先各求 $\\tan$，再用和角公式。",
    "$\\sin A<0$ and $\\cos B<0$, so both angles are in the third quadrant. Find the two tangents, then apply the sum formula.",
    [S("象限", "Quadrant", "$\\sin A<0$ 且 $\\cos B<0$，同一象限就是第三象限（$\\tan$ 为正）。",
       "$\\sin A<0$ and $\\cos B<0$, so the common quadrant is the third, where $\\tan$ is positive."),
     S("各求正切", "Tangents", "$\\cos A=-\\dfrac{8}{17}$，$\\tan A=\\dfrac{15}{8}$；$\\sin B=-\\dfrac{3}{5}$，$\\tan B=\\dfrac{3}{4}$。",
       "$\\cos A=-\\dfrac{8}{17}$ gives $\\tan A=\\dfrac{15}{8}$; $\\sin B=-\\dfrac{3}{5}$ gives $\\tan B=\\dfrac{3}{4}$."),
     S("和角公式", "Sum formula", "$\\tan(A+B)=\\dfrac{\\frac{15}{8}+\\frac34}{1-\\frac{15}{8}\\cdot\\frac34}=\\dfrac{\\frac{21}{8}}{1-\\frac{45}{32}}=\\dfrac{\\frac{21}{8}}{-\\frac{13}{32}}=-\\dfrac{84}{13}$，选 C。",
       "$\\tan(A+B)=\\dfrac{\\frac{15}{8}+\\frac34}{1-\\frac{15}{8}\\cdot\\frac34}=\\dfrac{\\frac{21}{8}}{1-\\frac{45}{32}}=\\dfrac{\\frac{21}{8}}{-\\frac{13}{32}}=-\\dfrac{84}{13}$, option C.")])

# 13 ------------------------------------------------------------------
add(13, 3, "combination", "组合", "Combinations",
    "从 $3$ 个女生及 $5$ 个男生中选一女生及二男生以组成一委员会，问共有几种不同的选法？",
    "A committee is formed by choosing 1 girl and 2 boys from 3 girls and 5 boys. How many different selections are possible?",
    [("$30$", "$30$"), ("$35$", "$35$"), ("$40$", "$40$"), ("$45$", "$45$")], 0,
    "$3$ 个女生选 $1$ 个，$5$ 个男生选 $2$ 个，两者相乘。",
    "Choose 1 of the 3 girls and 2 of the 5 boys, then multiply.",
    [S("分步", "Two steps", "女生 $\\binom31=3$ 种，男生 $\\binom52=\\dfrac{5\\times4}{2}=10$ 种。",
       "Girls: $\\binom31=3$ ways; boys: $\\binom52=\\dfrac{5\\times4}{2}=10$ ways."),
     S("相乘", "Multiply", "$3\\times10=30$ 种，选 A。", "$3\\times10=30$ selections, option A.")])

# 14 ------------------------------------------------------------------
add(14, 4, "implicit-differentiation", "隐函数求导", "Implicit differentiation",
    "求曲线 $x^{2}-5xy+6y^{3}=0$ 在点 $(2,1)$ 的切线斜率。",
    "Find the slope of the tangent to the curve $x^{2}-5xy+6y^{3}=0$ at the point $(2,1)$.",
    [("$-\\dfrac12$", "$-\\dfrac12$"), ("$-\\dfrac18$", "$-\\dfrac18$"), ("$\\dfrac18$", "$\\dfrac18$"), ("$2$", "$2$")], 2,
    "两边对 $x$ 求导（$y$ 是 $x$ 的函数，$xy$ 要用积法则），再把 $(2,1)$ 代入解 $y'$。",
    "Differentiate both sides with respect to $x$ (using the product rule on $xy$), then substitute $(2,1)$ and solve for $y'$.",
    [S("求导", "Differentiate", "$2x-5\\left(y+xy'\\right)+18y^{2}y'=0$。", "$2x-5\\left(y+xy'\\right)+18y^{2}y'=0$."),
     S("代入", "Substitute", "$x=2,\\ y=1$：$4-5(1+2y')+18y'=0\\Rightarrow -1+8y'=0\\Rightarrow y'=\\dfrac18$，选 C。",
       "With $x=2,\\ y=1$: $4-5(1+2y')+18y'=0\\Rightarrow -1+8y'=0\\Rightarrow y'=\\dfrac18$, option C.")])

# 15 ------------------------------------------------------------------
add(15, 4, "permutation", "排列", "Permutations",
    "四男三女坐成一排，男女必须间隔，问有多少种坐法？",
    "Four men and three women sit in a row so that the sexes alternate. How many arrangements are there?",
    [("$1440$", "$1440$"), ("$576$", "$576$"), ("$480$", "$480$"), ("$144$", "$144$")], 3,
    "男生比女生多一个，所以只能「男-女-男-女-男-女-男」这样排。",
    "There is one more man than woman, so the row must start and end with a man.",
    [S("定格局", "Fix the pattern", "只能是 M W M W M W M。", "The only possible pattern is M W M W M W M."),
     S("排列", "Arrange", "男生 $4!=24$ 种，女生 $3!=6$ 种，共 $24\\times6=144$ 种，选 D。",
       "Men: $4!=24$ ways; women: $3!=6$ ways; total $24\\times6=144$, option D.")])

# 16 ------------------------------------------------------------------
add(16, 4, "median", "中位数", "Median",
    "下表所示为一群学生的某次数学测验的成绩记录。它的中位数是",
    "The table shows the marks of a group of students in a mathematics test. Its median is",
    [("$6.5$", "$6.5$"), ("$7$", "$7$"), ("$7.5$", "$7.5$"), ("$8$", "$8$")], 1,
    "先算总人数：$6+2+3+4+3+2=20$，中位数是第 $10$ 与第 $11$ 个数据的平均。",
    "Total number of students is $6+2+3+4+3+2=20$, so the median is the average of the 10th and 11th values.",
    [S("累积次数", "Cumulative frequency", "分数 $5,6,7$ 的累积次数为 $6,8,11$，第 $10$、$11$ 个都是 $7$。",
       "Cumulative frequencies for marks $5,6,7$ are $6,8,11$, so both the 10th and 11th values are $7$."),
     S("中位数", "Median", "中位数 $=\\dfrac{7+7}{2}=7$，选 B。", "Median $=\\dfrac{7+7}{2}=7$, option B.")],
    table={"head": [{"zh": "分数", "en": "Score"}, "5", "6", "7", "8", "9", "10"],
           "rows": [[{"zh": "频数", "en": "Frequency"}, "6", "2", "3", "4", "3", "2"]]})

# 17 ------------------------------------------------------------------
add(17, 4, "inverse-matrix", "逆矩阵", "Inverse matrix",
    "若 $A\\begin{pmatrix}1&2\\\\ 3&1\\end{pmatrix}=\\begin{pmatrix}-7&1\\\\ 3&1\\end{pmatrix}$，求矩阵 $A$。",
    "If $A\\begin{pmatrix}1&2\\\\ 3&1\\end{pmatrix}=\\begin{pmatrix}-7&1\\\\ 3&1\\end{pmatrix}$, find the matrix $A$.",
    [("$\\dfrac15\\begin{pmatrix}-13&-1\\\\ 24&-1\\end{pmatrix}$", "$\\dfrac15\\begin{pmatrix}-13&-1\\\\ 24&-1\\end{pmatrix}$"),
     ("$\\begin{pmatrix}13&1\\\\ -24&2\\end{pmatrix}$", "$\\begin{pmatrix}13&1\\\\ -24&2\\end{pmatrix}$"),
     ("$\\begin{pmatrix}-2&3\\\\ 0&-1\\end{pmatrix}$", "$\\begin{pmatrix}-2&3\\\\ 0&-1\\end{pmatrix}$"),
     ("$\\begin{pmatrix}2&-3\\\\ 0&1\\end{pmatrix}$", "$\\begin{pmatrix}2&-3\\\\ 0&1\\end{pmatrix}$")], 3,
    "两边右乘 $\\begin{pmatrix}1&2\\\\ 3&1\\end{pmatrix}$ 的逆矩阵，或用 $A=BA^{-1}$ 形式直接算。",
    "Multiply both sides on the right by the inverse of $\\begin{pmatrix}1&2\\\\ 3&1\\end{pmatrix}$.",
    [S("逆矩阵", "Inverse", "$\\begin{pmatrix}1&2\\\\ 3&1\\end{pmatrix}^{-1}=\\dfrac1{1-6}\\begin{pmatrix}1&-2\\\\ -3&1\\end{pmatrix}=\\begin{pmatrix}-\\frac15&\\frac25\\\\ \\frac35&-\\frac15\\end{pmatrix}$。",
       "$\\begin{pmatrix}1&2\\\\ 3&1\\end{pmatrix}^{-1}=\\dfrac1{1-6}\\begin{pmatrix}1&-2\\\\ -3&1\\end{pmatrix}=\\begin{pmatrix}-\\frac15&\\frac25\\\\ \\frac35&-\\frac15\\end{pmatrix}$."),
     S("相乘", "Multiply", "$A=\\begin{pmatrix}-7&1\\\\ 3&1\\end{pmatrix}\\begin{pmatrix}-\\frac15&\\frac25\\\\ \\frac35&-\\frac15\\end{pmatrix}=\\begin{pmatrix}2&-3\\\\ 0&1\\end{pmatrix}$，选 D。",
       "$A=\\begin{pmatrix}-7&1\\\\ 3&1\\end{pmatrix}\\begin{pmatrix}-\\frac15&\\frac25\\\\ \\frac35&-\\frac15\\end{pmatrix}=\\begin{pmatrix}2&-3\\\\ 0&1\\end{pmatrix}$, option D.")])

# 18 ------------------------------------------------------------------
add(18, 4, "binomial", "二项式定理", "Binomial theorem",
    "求 $(x^{4}+3x)^{4}$ 展开式的中间项之系数。",
    "Find the coefficient of the middle term in the expansion of $(x^{4}+3x)^{4}$.",
    [("$-54$", "$-54$"), ("$54$", "$54$"), ("$6$", "$6$"), ("$9$", "$9$")], 1,
    "$n=4$，展开共 $5$ 项，中间项是第 $3$ 项，即 $r=2$ 的那一项。",
    "With $n=4$ the expansion has $5$ terms, so the middle one is the 3rd, i.e. $r=2$.",
    [S("通项", "General term", "$T_{r+1}=\\binom{4}{r}(x^{4})^{4-r}(3x)^{r}$。", "$T_{r+1}=\\binom{4}{r}(x^{4})^{4-r}(3x)^{r}$."),
     S("中间项", "Middle term", "$r=2$：$\\binom42(x^{4})^{2}(3x)^{2}=6\\cdot9x^{10}=54x^{10}$，系数 $54$，选 B。",
       "$r=2$: $\\binom42(x^{4})^{2}(3x)^{2}=6\\cdot9x^{10}=54x^{10}$, so the coefficient is $54$, option B.")])

# 19 ------------------------------------------------------------------
add(19, 5, "area-under-curve", "曲线下的面积", "Area under a curve",
    "右图所示的曲线 $y=4x^{2}$。已知阴影部分的面积为 $9\\dfrac13$ 平方单位，求 $k$ 之值。",
    "The curve in the figure is $y=4x^{2}$. Given that the shaded area is $9\\dfrac13$ square units, find $k$.",
    [("$5$", "$5$"), ("$3$", "$3$"), ("$2$", "$2$"), ("$4$", "$4$")], 2,
    "面积 $=\\int_1^k 4x^{2}\\,dx$，算出后令它等于 $\\dfrac{28}{3}$。",
    "The area is $\\int_1^k 4x^{2}\\,dx$; set it equal to $\\dfrac{28}{3}$.",
    [S("积分", "Integrate", "$\\int_1^k4x^{2}\\,dx=\\left[\\dfrac{4x^{3}}{3}\\right]_1^k=\\dfrac43(k^{3}-1)$。",
       "$\\int_1^k4x^{2}\\,dx=\\left[\\dfrac{4x^{3}}{3}\\right]_1^k=\\dfrac43(k^{3}-1)$."),
     S("解 $k$", "Solve", "$\\dfrac43(k^{3}-1)=\\dfrac{28}{3}\\Rightarrow k^{3}-1=7\\Rightarrow k^{3}=8\\Rightarrow k=2$，选 C。",
       "$\\dfrac43(k^{3}-1)=\\dfrac{28}{3}\\Rightarrow k^{3}-1=7\\Rightarrow k^{3}=8\\Rightarrow k=2$, option C.")],
    figure={"src": "fig-q19-1.svg", "alt": "曲线 y=4x² 与阴影面积",
            "caption": "Figure: region under $y=4x^{2}$ from $x=1$ to $x=k$",
            "captionZh": "图：$y=4x^{2}$ 在 $x=1$ 到 $x=k$ 之间所围的区域"})

# 20 ------------------------------------------------------------------
add(20, 5, "longitude-distance", "经度与距离", "Longitude and distance",
    "已知 $Q$ 位于 $P(30^{\\circ}\\text{N},40^{\\circ}\\text{E})$ 的正东，且两地相距 $5400$ 海里。求 $Q$ 的经纬度。",
    "The point $Q$ is due east of $P(30^{\\circ}\\text{N},40^{\\circ}\\text{E})$ and the distance between them is $5400$ nautical miles. Find the latitude and longitude of $Q$.",
    [("$(30^{\\circ}\\text{N},103^{\\circ}55'\\text{E})$", "$(30^{\\circ}\\text{N},103^{\\circ}55'\\text{E})$"),
     ("$(30^{\\circ}\\text{N},143^{\\circ}55'\\text{E})$", "$(30^{\\circ}\\text{N},143^{\\circ}55'\\text{E})$"),
     ("$(133^{\\circ}55'\\text{N},30^{\\circ}\\text{E})$", "$(133^{\\circ}55'\\text{N},30^{\\circ}\\text{E})$"),
     ("$(143^{\\circ}55'\\text{N},30^{\\circ}\\text{E})$", "$(143^{\\circ}55'\\text{N},30^{\\circ}\\text{E})$")], 1,
    "同一纬线上两点距离 $=60\\times\\Delta\\lambda\\times\\cos(\\text{纬度})$ 海里，纬度不变。",
    "On the same parallel, distance $=60\\times\\Delta\\lambda\\times\\cos(\\text{latitude})$ nautical miles; the latitude does not change.",
    [S("纬度", "Latitude", "正东走，纬度仍是 $30^{\\circ}\\text{N}$。", "Moving due east keeps the latitude at $30^{\\circ}\\text{N}$."),
     S("经度差", "Longitude difference", "$5400=60\\times\\Delta\\lambda\\times\\cos30^{\\circ}\\Rightarrow\\Delta\\lambda=\\dfrac{5400}{60\\times0.8660}=103.92^{\\circ}\\approx103^{\\circ}55'$。",
       "$5400=60\\times\\Delta\\lambda\\times\\cos30^{\\circ}\\Rightarrow\\Delta\\lambda=\\dfrac{5400}{60\\times0.8660}=103.92^{\\circ}\\approx103^{\\circ}55'$."),
     S("答案", "Answer", "$Q=(30^{\\circ}\\text{N},\\ 40^{\\circ}+103^{\\circ}55'=143^{\\circ}55'\\text{E})$，选 B。",
       "$Q=(30^{\\circ}\\text{N},\\ 40^{\\circ}+103^{\\circ}55'=143^{\\circ}55'\\text{E})$, option B.")])

with io.open(os.path.join(ROOT, "data", "_kh_p1.json"), "w", encoding="utf-8") as f:
    json.dump(Q, f, ensure_ascii=False, indent=1)
print("P1", len(Q))