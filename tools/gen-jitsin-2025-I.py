# -*- coding: utf-8 -*-
"""2025 大山脚日新（高级数学 I）毕业考：20 选择 + 甲组 5 + 乙组 7"""
import json, io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

Q = []


def mc(no, page, topic, tzh, ten, zh, en, opts, ans, zh_hint, en_hint, sol, issue=None, issue_en=None, fig=None):
    q = {"no": no, "page": page, "topic": topic, "topicZh": tzh, "topicEn": ten,
         "zh": zh, "en": en, "options": opts, "answer": ans,
         "status": "checked" if ans is not None else "review",
         "hint": zh_hint, "hintEn": en_hint}
    if issue:
        q["issue"] = issue
        q["issueEn"] = issue_en
    if fig:
        q["figure"] = fig
    q["solution"] = sol
    Q.append(q)


def S(label, label_en, text, text_en):
    return {"label": label, "labelEn": label_en, "text": text, "textEn": text_en}


# ---------------- 试卷一（20 题） ----------------
mc(1, 2, "quadratic-roots", "根与系数的关系", "Roots and coefficients",
   "已知 $\\alpha$、$\\beta$ 为方程式 $x^{2}+4=7x$ 的两根，且 $\\alpha<\\beta$。求 $\\sqrt{\\alpha}-\\sqrt{\\beta}$。",
   "Given that $\\alpha$ and $\\beta$ are the roots of the equation $x^{2}+4=7x$, and $\\alpha<\\beta$, find $\\sqrt{\\alpha}-\\sqrt{\\beta}$.",
   ["$\\sqrt{3}$", "$-\\sqrt{3}$", "$\\sqrt{7}$", "$-\\sqrt{7}$"], 1,
   "先把方程写成 $x^{2}-7x+4=0$，用根与系数得两根和与积；再算 $(\\sqrt{\\alpha}-\\sqrt{\\beta})^{2}$，正负号由 $\\alpha<\\beta$ 决定。",
   "Write the equation as $x^{2}-7x+4=0$ and use the sum and product of roots; then square $\\sqrt{\\alpha}-\\sqrt{\\beta}$. The sign comes from $\\alpha<\\beta$.",
   [S("根与系数", "Sum and product", "$\\alpha+\\beta=7$，$\\alpha\\beta=4$。", "$\\alpha+\\beta=7$ and $\\alpha\\beta=4$."),
    S("平方", "Square it", "$(\\sqrt{\\alpha}-\\sqrt{\\beta})^{2}=\\alpha+\\beta-2\\sqrt{\\alpha\\beta}=7-4=3$。", "$(\\sqrt{\\alpha}-\\sqrt{\\beta})^{2}=\\alpha+\\beta-2\\sqrt{\\alpha\\beta}=7-4=3$."),
    S("定号", "Choose the sign", "因 $\\alpha<\\beta$，$\\sqrt{\\alpha}-\\sqrt{\\beta}<0$，故 $\\sqrt{\\alpha}-\\sqrt{\\beta}=-\\sqrt{3}$（B）。", "Since $\\alpha<\\beta$, $\\sqrt{\\alpha}-\\sqrt{\\beta}<0$, so $\\sqrt{\\alpha}-\\sqrt{\\beta}=-\\sqrt{3}$ (B).")])

mc(2, 2, "composite-function", "复合函数", "Composite function",
   "已知 $f(x)=-mx+2$，$g(x)=2x-6$。若 $gf(-1)=8$，求 $m$。",
   "Given $f(x)=-mx+2$ and $g(x)=2x-6$. If $gf(-1)=8$, find $m$.",
   ["$5$", "$6$", "$4$", "$8$"], 0,
   "由内至外：先算 $f(-1)$，再把结果代入 $g$。",
   "Work from the inside out: find $f(-1)$, then substitute it into $g$.",
   [S("内层", "Inner value", "$f(-1)=m+2$。", "$f(-1)=m+2$."),
    S("外层", "Outer value", "$g(m+2)=2(m+2)-6=2m-2$。", "$g(m+2)=2(m+2)-6=2m-2$."),
    S("答案", "Answer", "$2m-2=8$，得 $m=5$（A）。", "$2m-2=8$, so $m=5$ (A).")])

mc(3, 2, "surd-simplify", "根式化简", "Simplifying surds",
   "化简 $\\dfrac{\\sqrt[3]{x^{2}\\sqrt{x\\sqrt{x^{2}}}}}{3x^{-1}}$。",
   "Simplify $\\dfrac{\\sqrt[3]{x^{2}\\sqrt{x\\sqrt{x^{2}}}}}{3x^{-1}}$.",
   ["$\\dfrac{1}{3}x^{-2}$", "$3x^{-2}$", "$3x^{2}$", "$\\dfrac{1}{3}x^{2}$"], 3,
   "由最内层的根号一路往外算，把每个根式都写成指数，最后再除分母。",
   "Start from the innermost root and work outwards, writing each root as an index; divide by the denominator last.",
   [S("内层", "Innermost", "$\\sqrt{x^{2}}=x$，故 $x\\sqrt{x^{2}}=x\\cdot x=x^{2}$。", "$\\sqrt{x^{2}}=x$, so $x\\sqrt{x^{2}}=x\\cdot x=x^{2}$."),
    S("中层", "Middle", "$\\sqrt{x^{2}}=x$，故 $x^{2}\\cdot x=x^{3}$。", "$\\sqrt{x^{2}}=x$, so $x^{2}\\cdot x=x^{3}$."),
    S("外层", "Outermost", "$\\sqrt[3]{x^{3}}=x$。", "$\\sqrt[3]{x^{3}}=x$."),
    S("答案", "Answer", "$\\dfrac{x}{3x^{-1}}=\\dfrac{x^{2}}{3}$（D）。", "$\\dfrac{x}{3x^{-1}}=\\dfrac{x^{2}}{3}$ (D).")])

mc(4, 2, "rational-inequality", "分式不等式", "Fractional inequality",
   "解不等式 $\\dfrac{x+5}{(x-1)^{2}}>2$。",
   "Solve the inequality $\\dfrac{x+5}{(x-1)^{2}}>2$.",
   ["$-3<x<-\\dfrac{1}{2}$", "$-\\dfrac{1}{2}\\le x<1$，$1<x\\le3$",
    "$-\\dfrac{1}{2}<x<1$，$1<x<3$", "$-\\dfrac{1}{2}<x<1$，$x>3$"], 2,
   "分母 $(x-1)^{2}$ 恒为正（$x\\ne1$），可以直接乘过去变二次不等式；别忘了 $x\\ne1$。",
   "The denominator $(x-1)^{2}$ is positive for $x\\ne1$, so multiply through; remember to exclude $x=1$.",
   [S("去分母", "Clear denominator", "因 $(x-1)^{2}>0$（$x\\ne1$），乘过去得 $x+5>2(x-1)^{2}$。", "Since $(x-1)^{2}>0$ for $x\\ne1$, multiply by it: $x+5>2(x-1)^{2}$."),
    S("展开", "Expand", "$2x^{2}-4x+2<x+5$，即 $2x^{2}-5x-3<0$。", "$2x^{2}-4x+2<x+5$, i.e. $2x^{2}-5x-3<0$."),
    S("因式分解", "Factorise", "$(2x+1)(x-3)<0$，得 $-\\dfrac{1}{2}<x<3$。", "$(2x+1)(x-3)<0$, so $-\\dfrac{1}{2}<x<3$."),
    S("答案", "Answer", "再扣掉 $x=1$：$-\\dfrac{1}{2}<x<1$ 或 $1<x<3$（C）。", "Removing $x=1$: $-\\dfrac{1}{2}<x<1$ or $1<x<3$ (C).")])

mc(5, 2, "perfect-square", "完全平方式", "Perfect square",
   "若 $2x^{2}-2kx+k+4$ 是完全平方式，求 $k$ 的值。",
   "If $2x^{2}-2kx+k+4$ is a perfect square expression, find the value of $k$.",
   ["$0$", "$-2$，$4$", "$-2$，$2$", "$4$"], 1,
   "二次式是完全平方式，等价于判别式为 $0$。",
   "A quadratic is a perfect square exactly when its discriminant is $0$.",
   [S("判别式", "Discriminant", "$\\Delta=(-2k)^{2}-4(2)(k+4)=4k^{2}-8k-32$。", "$\\Delta=(-2k)^{2}-4(2)(k+4)=4k^{2}-8k-32$."),
    S("令为零", "Set to zero", "$4(k^{2}-2k-8)=0$，即 $(k-4)(k+2)=0$。", "$4(k^{2}-2k-8)=0$, i.e. $(k-4)(k+2)=0$."),
    S("答案", "Answer", "$k=4$ 或 $k=-2$（B）。", "$k=4$ or $k=-2$ (B).")])

mc(6, 2, "binomial-term", "二项式指定项", "A particular term",
   "求 $\\left(3x^{3}-\\dfrac{1}{\\sqrt{x}}\\right)^{7}$ 展开式中的常数项。",
   "Find the constant term in the expansion of $\\left(3x^{3}-\\dfrac{1}{\\sqrt{x}}\\right)^{7}$.",
   ["$-21$", "$27$", "$21$", "$-27$"], 2,
   "写通项，把 $x$ 的指数凑成 $0$ 定出 $r$，再算系数（负号别丢）。",
   "Write the general term, set the index of $x$ to $0$ to find $r$, then compute the coefficient — keep the minus sign.",
   [S("通项", "General term", "$T_{r+1}=\\binom{7}{r}(3x^{3})^{7-r}\\left(-x^{-1/2}\\right)^{r}$。", "$T_{r+1}=\\binom{7}{r}(3x^{3})^{7-r}\\left(-x^{-1/2}\\right)^{r}$."),
    S("指数为零", "Index zero", "$3(7-r)-\\dfrac{r}{2}=0$，即 $21-\\dfrac{7r}{2}=0$，$r=6$。", "$3(7-r)-\\dfrac{r}{2}=0$, i.e. $21-\\dfrac{7r}{2}=0$, so $r=6$."),
    S("答案", "Answer", "系数 $=\\binom{7}{6}\\cdot3^{1}\\cdot(-1)^{6}=21$（C）。", "Coefficient $=\\binom{7}{6}\\cdot3\\cdot(-1)^{6}=21$ (C).")])

mc(7, 2, "vector-modulus", "向量的模", "Modulus of a vector",
   "已知 $\\underline{a}=-3\\underline{i}-4\\underline{j}$，$\\underline{b}=k\\underline{i}+2\\underline{j}$。若 $\\left|3\\underline{a}+\\underline{b}\\right|=\\sqrt{136}$，求 $k$ 的值。",
   "Given $\\underline{a}=-3\\underline{i}-4\\underline{j}$ and $\\underline{b}=k\\underline{i}+2\\underline{j}$. If $\\left|3\\underline{a}+\\underline{b}\\right|=\\sqrt{136}$, find the value of $k$.",
   ["$15$", "$3$，$15$", "$-3$", "$-3$，$-15$"], 1,
   "先算出 $3\\underline{a}+\\underline{b}$ 的分量，再用模长平方列方程（得到 $k$ 的二次式，两根都要留）。",
   "Find the components of $3\\underline{a}+\\underline{b}$, then square the modulus — you get a quadratic in $k$ with two roots.",
   [S("合成", "Combine", "$3\\underline{a}+\\underline{b}=(k-9)\\underline{i}-10\\underline{j}$。", "$3\\underline{a}+\\underline{b}=(k-9)\\underline{i}-10\\underline{j}$."),
    S("平方", "Square", "$(k-9)^{2}+100=136$，即 $(k-9)^{2}=36$。", "$(k-9)^{2}+100=136$, i.e. $(k-9)^{2}=36$."),
    S("答案", "Answer", "$k-9=\\pm6$，得 $k=15$ 或 $3$（B）。", "$k-9=\\pm6$, so $k=15$ or $3$ (B).")])

mc(8, 3, "counting-digits", "无重复数字的倍数", "Multiples without repeated digits",
   "在 $2000$ 与 $5000$ 之间，有多少个 $5$ 的倍数是不含重复数字的？",
   "How many multiples of $5$ between $2000$ and $5000$ do not have repeating digits?",
   ["$336$", "$168$", "$224$", "$448$"], 0,
   "$5$ 的倍数末位只能是 $0$ 或 $5$，按这两种情况分开数；首位只能取 $2$、$3$、$4$。",
   "A multiple of $5$ must end in $0$ or $5$ — count the two cases separately. The leading digit can only be $2$, $3$ or $4$.",
   [S("末位为 0", "Ends in 0", "首位 $3$ 选 $1$，百位剩 $8$ 个，十位剩 $7$ 个：$3\\times8\\times7=168$。", "Leading digit: 3 choices; hundreds: 8 left; tens: 7 left: $3\\times8\\times7=168$."),
    S("末位为 5", "Ends in 5", "同理 $3\\times8\\times7=168$（$5000$ 不在范围内，不需另算）。", "Likewise $3\\times8\\times7=168$; $5000$ itself is out of range."),
    S("答案", "Answer", "$168+168=336$（A）。", "$168+168=336$ (A).")])

mc(9, 3, "determinant", "三阶行列式", "A 3x3 determinant",
   "已知 $\\begin{vmatrix}1&2&x\\\\ x-1&x&-1\\\\ 0&1&2x\\end{vmatrix}=-3$，求 $x$ 的值。",
   "Given $\\begin{vmatrix}1&2&x\\\\ x-1&x&-1\\\\ 0&1&2x\\end{vmatrix}=-3$, find the value of $x$.",
   ["$2$，$-2$", "$0$，$3$", "$4$，$-1$", "$-1$，$3$"], 2,
   "按第一行展开，整理成 $x$ 的二次方程。",
   "Expand along the first row and collect into a quadratic in $x$.",
   [S("展开", "Expand", "$1(2x^{2}+1)-2\\left[2x(x-1)\\right]+x(x-1)=2x^{2}+1-4x^{2}+4x+x^{2}-x$。", "$1(2x^{2}+1)-2\\left[2x(x-1)\\right]+x(x-1)=2x^{2}+1-4x^{2}+4x+x^{2}-x$."),
    S("化简", "Simplify", "$=-x^{2}+3x+1$。", "$=-x^{2}+3x+1$."),
    S("解方程", "Solve", "$-x^{2}+3x+1=-3$，即 $x^{2}-3x-4=0$，$(x-4)(x+1)=0$。", "$-x^{2}+3x+1=-3$, i.e. $x^{2}-3x-4=0$, so $(x-4)(x+1)=0$."),
    S("答案", "Answer", "$x=4$ 或 $-1$（C）。", "$x=4$ or $-1$ (C).")])

mc(10, 3, "normal-distribution", "正态分布", "Normal distribution",
   "设 $Z$ 服从标准正态分布，且 $P(Z>a)=0.65$。求 $P(0<Z<-a)$。",
   "If $Z$ has a standard normal distribution and $P(Z>a)=0.65$, find $P(0<Z<-a)$.",
   ["$0.15$", "$0.35$", "$0.7$", "$0.65$"], 0,
   "由 $P(Z>a)=0.65>0.5$ 知 $a<0$；把概率翻到左半轴，再用对称性。",
   "Since $P(Z>a)=0.65>0.5$, $a<0$; move the probability to the left half and use symmetry.",
   [S("定位", "Locate", "$a<0$，且 $P(Z<a)=0.35$。", "$a<0$ and $P(Z<a)=0.35$."),
    S("对称", "Symmetry", "$P(a<Z<0)=0.5-0.35=0.15$，而 $P(0<Z<-a)$ 与它相等。", "$P(a<Z<0)=0.5-0.35=0.15$, and $P(0<Z<-a)$ equals it."),
    S("答案", "Answer", "$P(0<Z<-a)=0.15$（A）。", "$P(0<Z<-a)=0.15$ (A).")])

mc(11, 3, "circumcircle", "外接圆面积", "Area of the circumcircle",
   "在 $\\triangle ABC$ 中，$\\angle A=65^{\\circ}$，$\\angle B=55^{\\circ}$，$c=10\\text{ cm}$。求 $\\triangle ABC$ 外接圆的面积。",
   "In $\\triangle ABC$, $\\angle A=65^{\\circ}$, $\\angle B=55^{\\circ}$ and $c=10\\text{ cm}$. Find the area of the circumscribed circle of $\\triangle ABC$.",
   ["$\\dfrac{20\\sqrt{3}}{3}\\pi$", "$\\dfrac{400}{3}\\pi$", "$\\dfrac{40\\sqrt{3}}{3}\\pi$", "$\\dfrac{200}{3}\\pi$"],
   None,
   "先用内角和求 $\\angle C$，再由正弦定理 $c=2R\\sin C$ 求外接圆半径 $R$，最后算 $\\pi R^{2}$。",
   "Find $\\angle C$ from the angle sum, get the circumradius $R$ from $c=2R\\sin C$, then compute $\\pi R^{2}$.",
   [S("求角 C", "Find angle C", "$\\angle C=180^{\\circ}-65^{\\circ}-55^{\\circ}=60^{\\circ}$。", "$\\angle C=180^{\\circ}-65^{\\circ}-55^{\\circ}=60^{\\circ}$."),
    S("求半径", "Find R", "$2R=\\dfrac{c}{\\sin C}=\\dfrac{10}{\\sin60^{\\circ}}=\\dfrac{20\\sqrt{3}}{3}$，故 $R=\\dfrac{10\\sqrt{3}}{3}$。", "$2R=\\dfrac{c}{\\sin C}=\\dfrac{10}{\\sin60^{\\circ}}=\\dfrac{20\\sqrt{3}}{3}$, so $R=\\dfrac{10\\sqrt{3}}{3}$."),
    S("求面积", "Find area", "$\\pi R^{2}=\\pi\\cdot\\dfrac{100}{3}=\\dfrac{100\\pi}{3}\\approx104.72\\text{ cm}^{2}$。", "$\\pi R^{2}=\\pi\\cdot\\dfrac{100}{3}=\\dfrac{100\\pi}{3}\\approx104.72\\text{ cm}^{2}$."),
    S("对照选项", "Check options", "四个选项都不是 $\\dfrac{100\\pi}{3}$：A 恰是外接圆周长 $2\\pi R$，D 是它的两倍。故按原卷呈现，答案待核对。", "None of the four options equals $\\dfrac{100\\pi}{3}$: A is exactly the circumference $2\\pi R$ and D is twice the area. Printed as it stands; answer left for checking.")],
   issue="按原卷数据 $c=10\\text{ cm}$、$\\angle C=60^{\\circ}$ 算得外接圆面积 $\\dfrac{100\\pi}{3}\\approx104.7$，四个选项都不符（A 是周长 $\\dfrac{20\\sqrt3}{3}\\pi$，D 是答案的两倍）。原卷疑有误，保留原样，不作改动。",
   issue_en="With $c=10\\text{ cm}$ and $\\angle C=60^{\\circ}$ the circumcircle has area $\\dfrac{100\\pi}{3}\\approx104.7$, which matches none of the options (A is the circumference $\\dfrac{20\\sqrt3}{3}\\pi$ and D is twice the area). Likely a misprint; kept as printed.")

mc(12, 3, "trig-graph", "三角函数的图像", "Graph of a trigonometric function",
   "下列哪一个函数对应图 1 的图像？",
   "Which one of the following is the function shown in Fig. 1?",
   ["$y=\\sin x$", "$y=\\cos x$", "$y=-\\cos x$", "$y=-\\sin x$"], 3,
   "看图上的两个特征：$x=0$ 时 $y=0$；$x=-\\dfrac{\\pi}{2}$ 时取到最大值 $1$。",
   "Use two features of the graph: $y=0$ at $x=0$, and the maximum $1$ at $x=-\\dfrac{\\pi}{2}$.",
   [S("过原点", "Through the origin", "图像在 $x=0$ 处为 $0$，排除 $\\pm\\cos x$。", "The graph passes through $y=0$ at $x=0$, ruling out $\\pm\\cos x$."),
    S("极值位置", "Position of the maximum", "$x=-\\dfrac{\\pi}{2}$ 时 $y=1$：$-\\sin\\left(-\\dfrac{\\pi}{2}\\right)=1$，而 $\\sin\\left(-\\dfrac{\\pi}{2}\\right)=-1$。", "At $x=-\\dfrac{\\pi}{2}$, $y=1$: $-\\sin\\left(-\\dfrac{\\pi}{2}\\right)=1$ while $\\sin\\left(-\\dfrac{\\pi}{2}\\right)=-1$."),
    S("答案", "Answer", "故为 $y=-\\sin x$（D）。", "Hence $y=-\\sin x$ (D).")],
   fig={"src": "fig-q12.svg", "alt": "在 −π 到 π 之间、过原点、在 x=−π/2 取最大值 1、在 x=π/2 取最小值 −1 的正弦型曲线",
        "caption": "图 1：曲线在 $x=-\\pi$ 与 $x=\\pi$ 处为 $0$，在 $x=-\\dfrac{\\pi}{2}$ 取到 $1$，在 $x=\\dfrac{\\pi}{2}$ 取到 $-1$。",
        "captionEn": "Fig. 1: the curve is $0$ at $x=-\\pi$ and $x=\\pi$, reaches $1$ at $x=-\\dfrac{\\pi}{2}$ and $-1$ at $x=\\dfrac{\\pi}{2}$."})

mc(13, 3, "compound-angle", "复合角与象限", "Compound angle and quadrant",
   "已知 $\\theta$ 是第三象限角，且 $\\sin\\theta=a$。求 $\\tan\\left(\\dfrac{3\\pi}{2}+\\theta\\right)$。",
   "Given that $\\theta$ is a third-quadrant angle and $\\sin\\theta=a$, find $\\tan\\left(\\dfrac{3\\pi}{2}+\\theta\\right)$.",
   ["$\\dfrac{a}{\\sqrt{1-a^{2}}}$", "$-\\dfrac{\\sqrt{1-a^{2}}}{a}$",
    "$\\dfrac{\\sqrt{1-a^{2}}}{a}$", "$-\\sqrt{1-a^{2}}$"], 2,
   "先用诱导公式把 $\\tan\\left(\\dfrac{3\\pi}{2}+\\theta\\right)$ 化成 $-\\cot\\theta$，再由第三象限定 $\\cos\\theta$ 的符号。",
   "Reduce $\\tan\\left(\\dfrac{3\\pi}{2}+\\theta\\right)$ to $-\\cot\\theta$, then fix the sign of $\\cos\\theta$ in the third quadrant.",
   [S("化简", "Reduce", "$\\tan\\left(\\dfrac{3\\pi}{2}+\\theta\\right)=-\\cot\\theta=-\\dfrac{\\cos\\theta}{\\sin\\theta}$。", "$\\tan\\left(\\dfrac{3\\pi}{2}+\\theta\\right)=-\\cot\\theta=-\\dfrac{\\cos\\theta}{\\sin\\theta}$."),
    S("定符号", "Sign", "第三象限 $\\cos\\theta<0$，故 $\\cos\\theta=-\\sqrt{1-a^{2}}$。", "In the third quadrant $\\cos\\theta<0$, so $\\cos\\theta=-\\sqrt{1-a^{2}}$."),
    S("答案", "Answer", "$-\\dfrac{-\\sqrt{1-a^{2}}}{a}=\\dfrac{\\sqrt{1-a^{2}}}{a}$（C）。", "$-\\dfrac{-\\sqrt{1-a^{2}}}{a}=\\dfrac{\\sqrt{1-a^{2}}}{a}$ (C).")])

mc(14, 4, "latitude-arc", "纬线圈上的距离", "Distance along a parallel",
   "飞机沿 $40^{\\circ}\\text{S}$ 的纬线由 $A(40^{\\circ}\\text{S},21^{\\circ}\\text{W})$ 向东飞到 $B(40^{\\circ}\\text{S},35^{\\circ}\\text{E})$，求飞行距离。",
   "A plane flew along the parallel $40^{\\circ}\\text{S}$ from $A(40^{\\circ}\\text{S},21^{\\circ}\\text{W})$ due east to $B(40^{\\circ}\\text{S},35^{\\circ}\\text{E})$. Find the distance travelled.",
   ["$2574\\text{ n.m.}$", "$643\\text{ n.m.}$", "$3360\\text{ n.m.}$", "$840\\text{ n.m.}$"], 0,
   "沿纬线的距离 $=$（经度差化成「分」）$\\times\\cos(\\text{纬度})$；经度差先算 $21^{\\circ}+35^{\\circ}$。",
   "Distance along a parallel $=$ (difference in longitude in minutes) $\\times\\cos(\\text{latitude})$. The longitude difference is $21^{\\circ}+35^{\\circ}$.",
   [S("经度差", "Longitude difference", "$21^{\\circ}+35^{\\circ}=56^{\\circ}=3360'$。", "$21^{\\circ}+35^{\\circ}=56^{\\circ}=3360'$."),
    S("乘 cos", "Multiply by cos", "$3360\\times\\cos40^{\\circ}=3360\\times0.7660\\approx2574$。", "$3360\\times\\cos40^{\\circ}=3360\\times0.7660\\approx2574$."),
    S("答案", "Answer", "距离约 $2574\\text{ n.m.}$（A）。", "About $2574\\text{ n.m.}$ (A).")])

mc(15, 4, "angle-between-lines", "两直线夹角", "Angle between two lines",
   "求直线 $x-2y+1=0$ 与 $2x+8y-1=0$ 之间的锐角。",
   "Find the acute angle between the lines $x-2y+1=0$ and $2x+8y-1=0$.",
   ["$50.19^{\\circ}$", "$40.60^{\\circ}$", "$15.34^{\\circ}$", "$115.20^{\\circ}$"], 1,
   "先读出两条直线的斜率，再用 $\\tan\\theta=\\left|\\dfrac{m_{1}-m_{2}}{1+m_{1}m_{2}}\\right|$。",
   "Read off the two gradients, then use $\\tan\\theta=\\left|\\dfrac{m_{1}-m_{2}}{1+m_{1}m_{2}}\\right|$.",
   [S("斜率", "Gradients", "$m_{1}=\\dfrac{1}{2}$，$m_{2}=-\\dfrac{1}{4}$。", "$m_{1}=\\dfrac{1}{2}$ and $m_{2}=-\\dfrac{1}{4}$."),
    S("公式", "Formula", "$\\tan\\theta=\\dfrac{\\frac12+\\frac14}{1-\\frac18}=\\dfrac{0.75}{0.875}=\\dfrac{6}{7}$。", "$\\tan\\theta=\\dfrac{\\frac12+\\frac14}{1-\\frac18}=\\dfrac{0.75}{0.875}=\\dfrac{6}{7}$."),
    S("答案", "Answer", "$\\theta=\\tan^{-1}\\dfrac67\\approx40.60^{\\circ}$（B）。", "$\\theta=\\tan^{-1}\\dfrac67\\approx40.60^{\\circ}$ (B).")])

mc(16, 4, "arrangements", "排列（元音不相邻）", "Arrangements with vowels apart",
   "用 $\\text{INDIVIDUAL}$ 的全部字母排列。若元音不能相邻，共有多少种排法？",
   "Consider the arrangements of all the letters in the word $\\text{INDIVIDUAL}$. How many arrangements are there if the vowels cannot be adjacent?",
   ["$28800$", "$43200$", "$7200$", "$84600$"], 2,
   "先排辅音、留出空隙（隔板法），再把元音插进空隙；注意 $\\text{D}$ 出现两次、$\\text{I}$ 出现三次。",
   "Arrange the consonants first, then insert the vowels into the gaps; note $\\text{D}$ appears twice and $\\text{I}$ three times.",
   [S("清点", "Count letters", "元音 I,I,I,U,A 共 $5$ 个；辅音 N,D,D,V,L 共 $5$ 个，其中 D 重复。", "Vowels I,I,I,U,A: 5; consonants N,D,D,V,L: 5, with D repeated."),
    S("排辅音", "Arrange consonants", "$\\dfrac{5!}{2!}=60$ 种，形成 $6$ 个空隙。", "$\\dfrac{5!}{2!}=60$ ways, giving 6 gaps."),
    S("插元音", "Insert vowels", "选 $5$ 个空隙：$\\binom{6}{5}=6$；元音内部 $\\dfrac{5!}{3!}=20$ 种。", "Choose 5 of the 6 gaps: $\\binom{6}{5}=6$; the vowels give $\\dfrac{5!}{3!}=20$ orders."),
    S("答案", "Answer", "$60\\times6\\times20=7200$（C）。", "$60\\times6\\times20=7200$ (C).")])

mc(17, 4, "implicit-normal", "隐函数求导·法线斜率", "Implicit derivative and the normal",
   "求曲线 $y^{2}-3x^{2}y+2x^{3}=2$ 在点 $(1,3)$ 处的法线斜率。",
   "Find the gradient of the normal to the curve $y^{2}-3x^{2}y+2x^{3}=2$ at the point $(1,3)$.",
   ["$-12$", "$-\\dfrac{1}{4}$", "$4$", "$\\dfrac{1}{12}$"], 1,
   "先隐函数求导得切线斜率 $m$，法线斜率是 $-\\dfrac{1}{m}$。",
   "Differentiate implicitly for the tangent gradient $m$; the normal has gradient $-\\dfrac{1}{m}$.",
   [S("求导", "Differentiate", "$2yy'-6xy-3x^{2}y'+6x^{2}=0$。", "$2yy'-6xy-3x^{2}y'+6x^{2}=0$."),
    S("代点", "Substitute", "点 $(1,3)$：$6y'-18-3y'+6=0$，即 $3y'=12$，$y'=4$。", "At $(1,3)$: $6y'-18-3y'+6=0$, so $3y'=12$ and $y'=4$."),
    S("答案", "Answer", "法线斜率 $=-\\dfrac{1}{4}$（B）。", "Normal gradient $=-\\dfrac{1}{4}$ (B).")])

mc(18, 4, "log-derivative", "对数函数求导", "Derivative of a logarithm",
   "已知 $f(x)=\\ln(1+\\sin2x)$，求 $f'\\left(\\dfrac{\\pi}{2}\\right)$。",
   "Given that $f(x)=\\ln(1+\\sin2x)$, find $f'\\left(\\dfrac{\\pi}{2}\\right)$.",
   ["$-2$", "$2$", "$1$", "$-1$"], 0,
   "链式法则：$\\ln u$ 的导数是 $\\dfrac{u'}{u}$，其中 $u=1+\\sin2x$。",
   "Chain rule: the derivative of $\\ln u$ is $\\dfrac{u'}{u}$ with $u=1+\\sin2x$.",
   [S("求导", "Differentiate", "$f'(x)=\\dfrac{2\\cos2x}{1+\\sin2x}$。", "$f'(x)=\\dfrac{2\\cos2x}{1+\\sin2x}$."),
    S("代值", "Substitute", "$x=\\dfrac{\\pi}{2}$：$\\cos\\pi=-1$，$\\sin\\pi=0$，故 $f'=\\dfrac{2(-1)}{1+0}$。", "At $x=\\dfrac{\\pi}{2}$: $\\cos\\pi=-1$ and $\\sin\\pi=0$, so $f'=\\dfrac{2(-1)}{1+0}$."),
    S("答案", "Answer", "$f'\\left(\\dfrac{\\pi}{2}\\right)=-2$（A）。", "$f'\\left(\\dfrac{\\pi}{2}\\right)=-2$ (A).")])

mc(19, 4, "limit-e", "重要极限", "A limit giving e",
   "求 $\\lim\\limits_{x\\to\\infty}\\left(\\dfrac{x-2}{x}\\right)^{-\\frac{x}{3}}$。",
   "Find $\\lim\\limits_{x\\to\\infty}\\left(\\dfrac{x-2}{x}\\right)^{-\\frac{x}{3}}$.",
   ["$e^{-\\frac{2}{3}}$", "$e^{\\frac{3}{2}}$", "$1$", "$e^{\\frac{2}{3}}$"], 3,
   "化成 $\\left(1-\\dfrac{2}{x}\\right)$ 的形式，取对数后用 $\\ln(1+u)\\approx u$。",
   "Write it as $\\left(1-\\dfrac{2}{x}\\right)$ and take logarithms, using $\\ln(1+u)\\approx u$.",
   [S("取对数", "Take logs", "设 $L$ 为极限，$\\ln L=\\lim\\limits_{x\\to\\infty}\\left(-\\dfrac{x}{3}\\right)\\ln\\left(1-\\dfrac{2}{x}\\right)$。", "Let $L$ be the limit; $\\ln L=\\lim\\limits_{x\\to\\infty}\\left(-\\dfrac{x}{3}\\right)\\ln\\left(1-\\dfrac{2}{x}\\right)$."),
    S("近似", "Approximate", "$\\ln\\left(1-\\dfrac{2}{x}\\right)\\approx-\\dfrac{2}{x}$，故 $\\ln L\\approx\\dfrac{2}{3}$。", "$\\ln\\left(1-\\dfrac{2}{x}\\right)\\approx-\\dfrac{2}{x}$, so $\\ln L\\approx\\dfrac{2}{3}$."),
    S("答案", "Answer", "$L=e^{\\frac{2}{3}}$（D）。", "$L=e^{\\frac{2}{3}}$ (D).")])

mc(20, 4, "definite-integral", "定积分的性质", "Properties of definite integrals",
   "已知 $\\int_{3}^{9}f(x)\\,dx=6$，$\\int_{1}^{3}h(x)\\,dx=3$。求 $\\int_{1}^{3}\\left[f(3x)-h(x)\\right]dx$。",
   "Given $\\int_{3}^{9}f(x)\\,dx=6$ and $\\int_{1}^{3}h(x)\\,dx=3$, find $\\int_{1}^{3}\\left[f(3x)-h(x)\\right]dx$.",
   ["$0$", "$1$", "$2$", "$-1$"], 3,
   "$f(3x)$ 要换元 $u=3x$，上下限同时变成 $3$ 到 $9$，并多出因子 $\\dfrac{1}{3}$。",
   "For $f(3x)$ substitute $u=3x$: the limits become $3$ to $9$ and a factor $\\dfrac{1}{3}$ appears.",
   [S("换元", "Substitute", "$\\int_{1}^{3}f(3x)\\,dx=\\dfrac{1}{3}\\int_{3}^{9}f(u)\\,du=\\dfrac{6}{3}=2$。", "$\\int_{1}^{3}f(3x)\\,dx=\\dfrac{1}{3}\\int_{3}^{9}f(u)\\,du=\\dfrac{6}{3}=2$."),
    S("相减", "Subtract", "$2-3=-1$。", "$2-3=-1$."),
    S("答案", "Answer", "$-1$（D）。", "$-1$ (D).")])


# ---------------- 试卷二 ----------------
def essay(no, page, section, marks, topic, tzh, ten, zh, en, parts, hint, hint_en, sol):
    Q.append({"no": no, "label": str(no), "page": page, "section": section, "status": "checked",
              "marks": marks, "topic": topic, "topicZh": tzh, "topicEn": ten, "zh": zh, "en": en,
              "parts": parts, "hint": hint, "hintEn": hint_en, "solution": sol})


def P(label, marks, zh, en):
    return {"label": label, "marks": marks, "zh": zh, "en": en}


essay(1, 6, "p2jia", "4%", "rational-inverse", "反函数与定义域", "Inverse function and domain",
      "已知 $f(x)=\\dfrac{-4x-3}{x+2}$。",
      "Given that $f(x)=\\dfrac{-4x-3}{x+2}$.",
      [P("(a)", "1%", "把 $f(x)$ 写成 $a+\\dfrac{b}{x+2}$ 的形式。", "Express $f(x)$ in the form $a+\\dfrac{b}{x+2}$."),
       P("(b)", "3%", "求 $f^{-1}(x)$，并写出 $f^{-1}$ 的定义域。", "Find $f^{-1}(x)$ and state the domain of $f^{-1}$.")],
      "第 (a) 题做长除法（或凑项：把分子写成 $-4(x+2)+$ 常数）；第 (b) 题令 $y=f(x)$ 反解 $x$，分母不能为零即定义域。",
      "For (a) do a long division (write the numerator as $-4(x+2)+$ a constant); for (b) put $y=f(x)$ and solve for $x$ — the denominator cannot vanish.",
      [S("(a) 长除", "(a) Long division", "$-4x-3=-4(x+2)+5$，故 $f(x)=-4+\\dfrac{5}{x+2}$。", "$-4x-3=-4(x+2)+5$, so $f(x)=-4+\\dfrac{5}{x+2}$."),
       S("(b) 反解", "(b) Solve for x", "令 $y=-4+\\dfrac{5}{x+2}$，则 $x+2=\\dfrac{5}{y+4}$，$x=\\dfrac{5}{y+4}-2$。", "Put $y=-4+\\dfrac{5}{x+2}$; then $x+2=\\dfrac{5}{y+4}$ and $x=\\dfrac{5}{y+4}-2$."),
       S("(b) 答案", "(b) Answer", "$f^{-1}(x)=\\dfrac{5}{x+4}-2$，定义域 $x\\ne-4$（即原函数的值域 $y\\ne-4$）。", "$f^{-1}(x)=\\dfrac{5}{x+4}-2$ with domain $x\\ne-4$ (the range of $f$).")])

essay(2, 6, "p2jia", "4%", "triangle-identity", "三角形中的恒等式", "An identity in a triangle",
      "在 $\\triangle ABC$ 中，$\\dfrac{b}{a+c}+\\dfrac{c}{a+b}=1$。求 $\\angle A$。",
      "In $\\triangle ABC$, $\\dfrac{b}{a+c}+\\dfrac{c}{a+b}=1$. Find $\\angle A$.",
      [], "把等式两边乘 $(a+c)(a+b)$ 化成边长关系，再用余弦定理把 $\\cos A$ 算出来。",
      "Multiply by $(a+c)(a+b)$ to get a relation among the sides, then use the cosine rule for $\\cos A$.",
      [S("去分母", "Clear denominators", "$b(a+b)+c(a+c)=(a+c)(a+b)$。", "$b(a+b)+c(a+c)=(a+c)(a+b)$."),
       S("整理", "Simplify", "$ab+b^{2}+ac+c^{2}=a^{2}+ab+ac+bc$，故 $b^{2}+c^{2}=a^{2}+bc$。", "$ab+b^{2}+ac+c^{2}=a^{2}+ab+ac+bc$, so $b^{2}+c^{2}=a^{2}+bc$."),
       S("余弦定理", "Cosine rule", "$\\cos A=\\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\\dfrac{bc}{2bc}=\\dfrac{1}{2}$。", "$\\cos A=\\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\\dfrac{bc}{2bc}=\\dfrac{1}{2}$."),
       S("答案", "Answer", "$\\angle A=60^{\\circ}$。", "$\\angle A=60^{\\circ}$.")])

essay(3, 6, "p2jia", "4%", "probability", "独立事件的概率", "Independent events",
      "甲、乙、丙三人各自独立尝试破解同一个密码，成功的概率分别为 $\\dfrac{1}{2}$、$\\dfrac{1}{3}$、$\\dfrac{1}{4}$。求：",
      "Three persons A, B and C independently attempt to crack a password. The probabilities of success are $\\dfrac{1}{2}$, $\\dfrac{1}{3}$ and $\\dfrac{1}{4}$ respectively. Find",
      [P("(a)", "2%", "恰有两人成功的概率；", "the probability that exactly two of them succeed;"),
       P("(b)", "2%", "密码被破解的概率。", "the probability that the password is successfully cracked.")],
      "第 (a) 题列出「哪两人成功」的三种互斥情形；第 (b) 题用反面：三人都失败。",
      "For (a) list the three mutually exclusive cases of which two succeed; for (b) use the complement — all three fail.",
      [S("(a) 三种情形", "(a) Three cases", "$\\dfrac12\\cdot\\dfrac13\\cdot\\dfrac34+\\dfrac12\\cdot\\dfrac23\\cdot\\dfrac14+\\dfrac12\\cdot\\dfrac13\\cdot\\dfrac14$。", "$\\dfrac12\\cdot\\dfrac13\\cdot\\dfrac34+\\dfrac12\\cdot\\dfrac23\\cdot\\dfrac14+\\dfrac12\\cdot\\dfrac13\\cdot\\dfrac14$."),
       S("(a) 答案", "(a) Answer", "$=\\dfrac18+\\dfrac1{12}+\\dfrac1{24}=\\dfrac{3+2+1}{24}=\\dfrac14$。", "$=\\dfrac18+\\dfrac1{12}+\\dfrac1{24}=\\dfrac14$."),
       S("(b) 反面", "(b) Complement", "三人都失败：$\\dfrac12\\cdot\\dfrac23\\cdot\\dfrac34=\\dfrac14$。", "All three fail: $\\dfrac12\\cdot\\dfrac23\\cdot\\dfrac34=\\dfrac14$."),
       S("(b) 答案", "(b) Answer", "$1-\\dfrac14=\\dfrac34$。", "$1-\\dfrac14=\\dfrac34$.")])

essay(4, 6, "p2jia", "4%", "index-number", "综合指数", "Composite index",
      "下表列出 A、B、C、D 四种物品在 2022 年（基期）与 2024 年的价比及权数。",
      "The following table shows the price relatives and weights of four items A, B, C and D in 2022 (base period) and 2024.",
      [P("(a)", "3%", "若综合指数为 $137.06$，求 $x$ 的值（整数）。", "If the composite index is $137.06$, find the value of $x$ (an integer)."),
       P("(b)", "1%", "若物品 B 在 2024 年的价格为 RM50.40，求它在 2022 年的价格。", "If the price of item B is RM50.40 in 2024, find its price in 2022.")],
      "综合指数 $=\\dfrac{\\sum IW}{\\sum W}$，注意分母的权数和里要加上 $x$；第 (b) 题用「现价 $=$ 基期价 $\\times$ 价比 $\\div100$」。",
      "Composite index $=\\dfrac{\\sum IW}{\\sum W}$ — the weight total includes $x$. For (b) use new price $=$ base price $\\times$ index $\\div100$.",
      [S("(a) 列式", "(a) Set up", "$\\dfrac{135(5)+144x+125(2)+130(3)}{5+x+2+3}=137.06$。", "$\\dfrac{135(5)+144x+125(2)+130(3)}{5+x+2+3}=137.06$."),
       S("(a) 解 x", "(a) Solve", "$1315+144x=1370.6+137.06x$，得 $6.94x\\approx55.6$，$x=8$（代回恰为 $137.06$）。", "$1315+144x=1370.6+137.06x$ gives $6.94x\\approx55.6$, so $x=8$ (substituting back gives exactly $137.06$)."),
       S("(b) 反算", "(b) Back-calculate", "2022 年价格 $=\\dfrac{50.40}{144}\\times100=$ RM35.00。", "2022 price $=\\dfrac{50.40}{144}\\times100=$ RM35.00.")])
Q[-1]["table"] = {
    "head": [{"zh": "物品", "en": "Item"}, "A", "B", "C", "D"],
    "rows": [[{"zh": "价比", "en": "Price relative"}, "135", "144", "125", "130"],
             [{"zh": "权数", "en": "Weight"}, "5", "$x$", "2", "3"]],
}

essay(5, 6, "p2jia", "4%", "arrangement-probability", "排列与概率", "Arrangements and probability",
      "把 $\\text{ILOVEUMUM}$ 的全部字母排列。",
      "Arrange all the letters in $\\text{ILOVEUMUM}$.",
      [P("(a)", "2%", "求任何两个辅音都不相邻的排法数。", "Find the number of arrangements in which no two consonants are adjacent."),
       P("(b)", "2%", "求所有元音都相邻的概率。", "Find the probability that all the vowel letters are adjacent.")],
      "元音 I,O,E,U,U（$5$ 个，U 重复），辅音 L,V,M,M（$4$ 个，M 重复）。第 (a) 题用隔板法；第 (b) 题把元音捆成一块。",
      "Vowels I,O,E,U,U (5, with U repeated) and consonants L,V,M,M (4, with M repeated). Use gaps for (a); tie the vowels into one block for (b).",
      [S("清点", "Count", "共 $9$ 个字母：U 两个、M 两个，其余 I,L,O,V,E 各一个；总排法 $\\dfrac{9!}{2!2!}=90720$。", "9 letters in all: two U, two M, and I,L,O,V,E once each; total $\\dfrac{9!}{2!2!}=90720$."),
       S("(a) 排元音", "(a) Arrange vowels", "$\\dfrac{5!}{2!}=60$ 种，形成 $6$ 个空隙。", "$\\dfrac{5!}{2!}=60$ ways, giving 6 gaps."),
       S("(a) 插辅音", "(a) Insert consonants", "选 $4$ 个空隙 $\\binom{6}{4}=15$，辅音内部 $\\dfrac{4!}{2!}=12$ 种，故 $60\\times15\\times12=10800$。", "Choose 4 gaps: $\\binom{6}{4}=15$; the consonants give $\\dfrac{4!}{2!}=12$ orders, so $60\\times15\\times12=10800$."),
       S("(b) 捆绑", "(b) One block", "元音整体作一块，与 $4$ 个辅音共 $5$ 件：$5!\\times\\dfrac{5!}{2!}\\times\\dfrac{4!}{2!}=86400$。", "Treat the vowels as one block: $5!\\times\\dfrac{5!}{2!}\\times\\dfrac{4!}{2!}=86400$."),
       S("(b) 答案", "(b) Answer", "$P=\\dfrac{86400}{90720}=\\dfrac{20}{21}$。", "$P=\\dfrac{86400}{90720}=\\dfrac{20}{21}$.")])

essay(6, 7, "p2yi7", "10%", "exponential-log-variance", "指数方程、对数方程与方差", "Exponential, logarithmic and variance",
      "试回答下列各小题，各小题各自独立。",
      "Answer all parts; each part is independent.",
      [P("(a)", "4%", "解 $8\\times2^{x-1}=\\left(\\dfrac{1}{8}\\right)^{2x-3}$。", "Solve $8\\times2^{x-1}=\\left(\\dfrac{1}{8}\\right)^{2x-3}$."),
       P("(b)", "4%", "解 $\\log_{2}\\left(x+\\sqrt{x}\\right)=1$。", "Solve $\\log_{2}\\left(x+\\sqrt{x}\\right)=1$."),
       P("(c)", "2%", "五个数的平均数是 $6$，平方和为 $200$。若加入数 $8$，求这六个数的方差。", "The average of 5 numbers is 6 and the sum of their squares is 200. If the number 8 is added to the set, find the variance of these 6 numbers.")],
      "(a) 两边都化成底数 $2$；(b) 先去对数得 $x+\\sqrt{x}=2$，令 $t=\\sqrt{x}$；(c) 方差 $=\\dfrac{\\sum x^{2}}{n}-\\bar{x}^{2}$，加入 $8$ 后 $n$、和、平方和都要更新。",
      "(a) Put both sides over base 2. (b) Remove the log to get $x+\\sqrt{x}=2$ and put $t=\\sqrt{x}$. (c) Variance $=\\dfrac{\\sum x^{2}}{n}-\\bar{x}^{2}$; update $n$, the sum and the sum of squares.",
      [S("(a) 同底", "(a) Base 2", "$2^{x+2}=2^{-6x+9}$，故 $x+2=-6x+9$。", "$2^{x+2}=2^{-6x+9}$, so $x+2=-6x+9$."),
       S("(a) 答案", "(a) Answer", "$7x=7$，$x=1$。", "$7x=7$, so $x=1$."),
       S("(b) 去对数", "(b) Remove log", "$x+\\sqrt{x}=2$，令 $t=\\sqrt{x}$：$t^{2}+t-2=0$，$(t+2)(t-1)=0$。", "$x+\\sqrt{x}=2$; with $t=\\sqrt{x}$, $t^{2}+t-2=0$, so $(t+2)(t-1)=0$."),
       S("(b) 答案", "(b) Answer", "$t=1$（$t=-2$ 不合），$x=1$；检验 $1+1=2$，$\\log_{2}2=1$ 成立。", "$t=1$ ($t=-2$ rejected), so $x=1$; check $1+1=2$ and $\\log_{2}2=1$."),
       S("(c) 加入前", "(c) Before", "$\\sum x=30$，$\\sum x^{2}=200$，方差 $=\\dfrac{200}{5}-6^{2}=4$。", "$\\sum x=30$, $\\sum x^{2}=200$, variance $=\\dfrac{200}{5}-36=4$."),
       S("(c) 加入后", "(c) After", "$n=6$，$\\sum x=38$，$\\sum x^{2}=264$，故方差 $=44-\\left(\\dfrac{38}{6}\\right)^{2}=44-\\dfrac{361}{9}=\\dfrac{35}{9}\\approx3.89$。", "With $n=6$, $\\sum x=38$ and $\\sum x^{2}=264$: variance $=44-\\dfrac{361}{9}=\\dfrac{35}{9}\\approx3.89$.")])

essay(7, 7, "p2yi7", "10%", "log-proof-sequence", "对数证明与数列", "Logarithm proof and sequences",
      "试回答下列各小题，各小题各自独立。",
      "Answer all parts; each part is independent.",
      [P("(a)", "5%", "已知 $\\log_{2}3=a$，$\\log_{9}5=b$。不借助计算器，证明 $\\log90=\\dfrac{2a+2ab+1}{1+2ab}$。", "If $\\log_{2}3=a$ and $\\log_{9}5=b$, prove without a calculator that $\\log90=\\dfrac{2a+2ab+1}{1+2ab}$."),
       P("(b)", "5%", "某数列前 $n$ 项和为 $S_{n}=4n(n+3)$，求 (i) $a_{2}$；(ii) $\\sum\\limits_{i=5}^{10}a_{i}$。", "The first $n$ terms of a sequence have sum $S_{n}=4n(n+3)$. Find (i) $a_{2}$; (ii) $\\sum\\limits_{i=5}^{10}a_{i}$.")],
      "(a) 先用换底把 $\\log_{2}5$ 用 $a$、$b$ 表示，再把 $90=2\\times3^{2}\\times5$ 与 $10=2\\times5$ 拆成 $\\log_{2}$ 的和，最后相除。(b) 用 $a_{n}=S_{n}-S_{n-1}$，以及 $\\sum\\limits_{i=5}^{10}a_{i}=S_{10}-S_{4}$。",
      "(a) Use change of base to express $\\log_{2}5$ in $a,b$, split $90=2\\times3^{2}\\times5$ and $10=2\\times5$ into sums of $\\log_{2}$, then divide. (b) Use $a_{n}=S_{n}-S_{n-1}$ and $\\sum\\limits_{i=5}^{10}a_{i}=S_{10}-S_{4}$.",
      [S("(a) 求 log2 5", "(a) Find log2 5", "$b=\\dfrac{\\log_{2}5}{\\log_{2}9}=\\dfrac{\\log_{2}5}{2a}$，故 $\\log_{2}5=2ab$。", "$b=\\dfrac{\\log_{2}5}{\\log_{2}9}=\\dfrac{\\log_{2}5}{2a}$, so $\\log_{2}5=2ab$."),
       S("(a) 拆 90", "(a) Split 90", "$\\log_{2}90=\\log_{2}2+2\\log_{2}3+\\log_{2}5=1+2a+2ab$。", "$\\log_{2}90=\\log_{2}2+2\\log_{2}3+\\log_{2}5=1+2a+2ab$."),
       S("(a) 拆 10", "(a) Split 10", "$\\log_{2}10=\\log_{2}2+\\log_{2}5=1+2ab$。", "$\\log_{2}10=\\log_{2}2+\\log_{2}5=1+2ab$."),
       S("(a) 相除", "(a) Divide", "$\\log90=\\dfrac{\\log_{2}90}{\\log_{2}10}=\\dfrac{2a+2ab+1}{1+2ab}$，证毕。", "$\\log90=\\dfrac{\\log_{2}90}{\\log_{2}10}=\\dfrac{2a+2ab+1}{1+2ab}$, as required."),
       S("(b)(i)", "(b)(i)", "$S_{1}=4(1)(4)=16$，$S_{2}=4(2)(5)=40$，故 $a_{2}=40-16=24$。", "$S_{1}=16$ and $S_{2}=40$, so $a_{2}=40-16=24$."),
       S("(b)(ii)", "(b)(ii)", "$S_{10}=4(10)(13)=520$，$S_{4}=4(4)(7)=112$，故和为 $520-112=408$。", "$S_{10}=520$ and $S_{4}=112$, so the sum is $520-112=408$.")])

essay(8, 7, "p2yi7", "10%", "rcos-form", "化成 R cos(x−α)", "The form R cos(x−α)",
      "试回答下列各小题，各小题各自独立。",
      "Answer all parts; each part is independent.",
      [P("(a)", "6%", "已知 $\\sqrt{3}\\cos x+\\sin x=R\\cos(x-\\alpha)$，其中 $R>0$，$0^{\\circ}<\\alpha<90^{\\circ}$。求 $R$ 与 $\\alpha$；由此解方程 $\\sqrt{3}\\cos x+\\sin x=\\sqrt{3}$，其中 $-180^{\\circ}<x<360^{\\circ}$。", "Given $\\sqrt{3}\\cos x+\\sin x=R\\cos(x-\\alpha)$ with $R>0$ and $0^{\\circ}<\\alpha<90^{\\circ}$, find $R$ and $\\alpha$; hence solve $\\sqrt{3}\\cos x+\\sin x=\\sqrt{3}$ for $-180^{\\circ}<x<360^{\\circ}$."),
       P("(b)", "4%", "证明 $\\sin^{2}\\dfrac{x}{2}=\\dfrac{\\tan x-\\sin x}{2\\tan x}$。", "Prove that $\\sin^{2}\\dfrac{x}{2}=\\dfrac{\\tan x-\\sin x}{2\\tan x}$.")],
      "(a) 展开 $R\\cos(x-\\alpha)$ 比对系数：$R\\cos\\alpha=\\sqrt3$、$R\\sin\\alpha=1$；(b) 右边把 $\\tan x$ 写成 $\\dfrac{\\sin x}{\\cos x}$ 后通分。",
      "(a) Expand $R\\cos(x-\\alpha)$ and compare coefficients: $R\\cos\\alpha=\\sqrt3$, $R\\sin\\alpha=1$. (b) On the right, write $\\tan x=\\dfrac{\\sin x}{\\cos x}$ and simplify.",
      [S("(a) 求 R、α", "(a) Find R, alpha", "$R=\\sqrt{3+1}=2$，$\\tan\\alpha=\\dfrac{1}{\\sqrt3}$，故 $\\alpha=30^{\\circ}$。", "$R=\\sqrt{3+1}=2$ and $\\tan\\alpha=\\dfrac{1}{\\sqrt3}$, so $\\alpha=30^{\\circ}$."),
       S("(a) 解方程", "(a) Solve", "$2\\cos(x-30^{\\circ})=\\sqrt3$，即 $\\cos(x-30^{\\circ})=\\dfrac{\\sqrt3}{2}$。", "$2\\cos(x-30^{\\circ})=\\sqrt3$, i.e. $\\cos(x-30^{\\circ})=\\dfrac{\\sqrt3}{2}$."),
       S("(a) 通解", "(a) General solution", "$x-30^{\\circ}=\\pm30^{\\circ}+360^{\\circ}k$，故 $x=60^{\\circ}+360^{\\circ}k$ 或 $x=360^{\\circ}k$。", "$x-30^{\\circ}=\\pm30^{\\circ}+360^{\\circ}k$, so $x=60^{\\circ}+360^{\\circ}k$ or $x=360^{\\circ}k$."),
       S("(a) 取范围", "(a) In range", "$-180^{\\circ}<x<360^{\\circ}$ 内：$x=0^{\\circ}$，$60^{\\circ}$。", "Within $-180^{\\circ}<x<360^{\\circ}$: $x=0^{\\circ}$ and $60^{\\circ}$."),
       S("(b) 化简右式", "(b) Simplify RHS", "$\\dfrac{\\frac{\\sin x}{\\cos x}-\\sin x}{2\\frac{\\sin x}{\\cos x}}=\\dfrac{\\sin x\\left(\\frac{1}{\\cos x}-1\\right)}{2\\frac{\\sin x}{\\cos x}}$。", "$\\dfrac{\\frac{\\sin x}{\\cos x}-\\sin x}{2\\frac{\\sin x}{\\cos x}}=\\dfrac{\\sin x\\left(\\frac{1}{\\cos x}-1\\right)}{2\\frac{\\sin x}{\\cos x}}$."),
       S("(b) 约分", "(b) Cancel", "$=\\dfrac{\\frac{1}{\\cos x}-1}{\\frac{2}{\\cos x}}=\\dfrac{1-\\cos x}{2}=\\sin^{2}\\dfrac{x}{2}$，证毕。", "$=\\dfrac{\\frac{1}{\\cos x}-1}{\\frac{2}{\\cos x}}=\\dfrac{1-\\cos x}{2}=\\sin^{2}\\dfrac{x}{2}$, as required.")])

essay(9, 7, "p2yi7", "10%", "perp-bisector-locus", "垂直平分线与轨迹", "Perpendicular bisector and locus",
      "试回答下列各小题，各小题各自独立。",
      "Answer all parts; each part is independent.",
      [P("(a)", "6%", "已知直线 $x+2y-8=0$ 是点 $P(5,9)$ 与 $Q$ 的垂直平分线。(i) 求 $PQ$ 的方程；(ii) 求 $Q$ 的坐标。", "The straight line $x+2y-8=0$ is the perpendicular bisector of $P(5,9)$ and $Q$. (i) Find the equation of $PQ$. (ii) Find the coordinates of $Q$."),
       P("(b)", "4%", "动点到点 $(3,2)$ 的距离是它到点 $(1,3)$ 的距离的两倍，求该动点的轨迹。", "A moving point is twice as far from $(3,2)$ as it is from $(1,3)$. Find the locus of the moving point.")],
      "(a)(i) $PQ$ 与垂直平分线垂直，斜率取负倒数，再过 $P$；(ii) $PQ$ 与垂直平分线的交点就是中点 $M$，用中点公式反求 $Q$。(b) 按「到两定点距离之比」列式后平方。",
      "(a)(i) $PQ$ is perpendicular to the bisector, so take the negative reciprocal gradient through $P$. (ii) The intersection with the bisector is the midpoint $M$; use the midpoint formula for $Q$. (b) Square the distance ratio.",
      [S("(a)(i) 斜率", "(a)(i) Gradient", "直线斜率 $-\\dfrac12$，故 $PQ$ 斜率 $2$：$y-9=2(x-5)$。", "The line has gradient $-\\dfrac12$, so $PQ$ has gradient $2$: $y-9=2(x-5)$."),
       S("(a)(i) 方程", "(a)(i) Equation", "$2x-y-1=0$。", "$2x-y-1=0$."),
       S("(a)(ii) 中点", "(a)(ii) Midpoint", "联立：$x+2(2x-1)=8$，得 $x=2$，$y=3$，即 $M(2,3)$。", "Solving $x+2(2x-1)=8$ gives $x=2$, $y=3$, so $M(2,3)$."),
       S("(a)(ii) 答案", "(a)(ii) Answer", "$Q=2M-P=(4-5,\\ 6-9)=(-1,-3)$。", "$Q=2M-P=(4-5,\\ 6-9)=(-1,-3)$."),
       S("(b) 列式", "(b) Set up", "$(x-3)^{2}+(y-2)^{2}=4\\left[(x-1)^{2}+(y-3)^{2}\\right]$。", "$(x-3)^{2}+(y-2)^{2}=4\\left[(x-1)^{2}+(y-3)^{2}\\right]$."),
       S("(b) 整理", "(b) Simplify", "$x^{2}+y^{2}-6x-4y+13=4x^{2}+4y^{2}-8x-24y+40$。", "$x^{2}+y^{2}-6x-4y+13=4x^{2}+4y^{2}-8x-24y+40$."),
       S("(b) 答案", "(b) Answer", "$3x^{2}+3y^{2}-2x-20y+27=0$，即圆 $x^{2}+y^{2}-\\dfrac{2}{3}x-\\dfrac{20}{3}y+9=0$，圆心 $\\left(\\dfrac13,\\dfrac{10}{3}\\right)$，半径 $\\dfrac{2\\sqrt5}{3}$。", "$3x^{2}+3y^{2}-2x-20y+27=0$, i.e. the circle $x^{2}+y^{2}-\\dfrac{2}{3}x-\\dfrac{20}{3}y+9=0$ with centre $\\left(\\dfrac13,\\dfrac{10}{3}\\right)$ and radius $\\dfrac{2\\sqrt5}{3}$.")])

essay(10, 8, "p2yi7", "10%", "matrix-inverse", "逆矩阵与方程组", "Inverse matrix and a system",
      "试回答下列各小题，各小题各自独立。",
      "Answer all parts; each part is independent.",
      [P("(a)(i)", "5%", "求矩阵 $A=\\begin{pmatrix}4&3&0\\\\ 2&2&-2\\\\ 5&3&1\\end{pmatrix}$ 的逆矩阵。", "Find the inverse of the matrix $A=\\begin{pmatrix}4&3&0\\\\ 2&2&-2\\\\ 5&3&1\\end{pmatrix}$."),
       P("(a)(ii)", "2%", "由此解方程组 $4x+3y=4$，$2x+2y-2z=0$，$5x+3y+z=-2$。", "Hence solve the system $4x+3y=4$, $2x+2y-2z=0$, $5x+3y+z=-2$."),
       P("(b)", "3%", "等比数列的第二项为 $96$、第三项为 $72$，求该无穷等比数列的和。", "In a geometric sequence the second term is 96 and the third term is 72. Find the sum of the infinite geometric sequence.")],
      "(a) 先算行列式与各余子式（记得转置）；方程组写成 $AX=(4,0,-2)^{T}$，故 $X=A^{-1}(4,0,-2)^{T}$。(b) 先由相邻两项求公比 $r$，再回求首项，最后用 $S_{\\infty}=\\dfrac{a}{1-r}$。",
      "(a) Compute the determinant and the cofactors (transpose them). Write the system as $AX=(4,0,-2)^{T}$, so $X=A^{-1}(4,0,-2)^{T}$. (b) Get $r$ from consecutive terms, then $a$, then $S_{\\infty}=\\dfrac{a}{1-r}$.",
      [S("(a) 行列式", "(a) Determinant", "$|A|=4(2+6)-3(2+10)+0=-4$。", "$|A|=4(2+6)-3(2+10)+0=-4$."),
       S("(a) 余子式", "(a) Cofactors", "余子式矩阵为 $\\begin{pmatrix}8&-12&-4\\\\ -3&4&3\\\\ -6&8&2\\end{pmatrix}$，转置后除以 $-4$。", "The cofactor matrix is $\\begin{pmatrix}8&-12&-4\\\\ -3&4&3\\\\ -6&8&2\\end{pmatrix}$; transpose and divide by $-4$."),
       S("(a) 逆矩阵", "(a) Inverse", "$A^{-1}=\\begin{pmatrix}-2&\\frac34&\\frac32\\\\ 3&-1&-2\\\\ 1&-\\frac34&-\\frac12\\end{pmatrix}$。", "$A^{-1}=\\begin{pmatrix}-2&\\frac34&\\frac32\\\\ 3&-1&-2\\\\ 1&-\\frac34&-\\frac12\\end{pmatrix}$."),
       S("(a) 解方程组", "(a) Solve the system", "$X=A^{-1}\\begin{pmatrix}4\\\\0\\\\-2\\end{pmatrix}=\\begin{pmatrix}-11\\\\16\\\\5\\end{pmatrix}$，即 $x=-11$，$y=16$，$z=5$。", "$X=A^{-1}\\begin{pmatrix}4\\\\0\\\\-2\\end{pmatrix}=\\begin{pmatrix}-11\\\\16\\\\5\\end{pmatrix}$, i.e. $x=-11$, $y=16$, $z=5$."),
       S("(a) 验算", "(a) Check", "$4(-11)+3(16)=4$，$2(-11)+2(16)-2(5)=0$，$5(-11)+3(16)+5=-2$，全部成立。", "$4(-11)+3(16)=4$, $2(-11)+2(16)-2(5)=0$ and $5(-11)+3(16)+5=-2$ all hold."),
       S("(b) 公比", "(b) Ratio", "$r=\\dfrac{72}{96}=\\dfrac34$，$a=\\dfrac{96}{3/4}=128$。", "$r=\\dfrac{72}{96}=\\dfrac34$ and $a=\\dfrac{96}{3/4}=128$."),
       S("(b) 答案", "(b) Answer", "$S_{\\infty}=\\dfrac{128}{1-\\frac34}=512$。", "$S_{\\infty}=\\dfrac{128}{1-\\frac34}=512$.")])

essay(11, 8, "p2yi7", "10%", "monotonic-rate", "单调性与变化率", "Monotonicity and rates of change",
      "试回答下列各小题，各小题各自独立。",
      "Answer all parts; each part is independent.",
      [P("(a)", "6%", "判断 $f(x)=\\dfrac{1}{3}x^{3}-2x^{2}+3x$ 的递增、递减区间，并求其极值。", "Determine the intervals on which $f(x)=\\dfrac{1}{3}x^{3}-2x^{2}+3x$ is increasing or decreasing, and hence find its extreme values."),
       P("(b)", "4%", "金属球受热膨胀，体积以 $0.048\\text{ cm}^{3}\\text{s}^{-1}$ 的速率增加。当半径 $r=6\\text{ cm}$ 时，求表面积的变化率。", "A metal sphere expands when heated and its volume increases at $0.048\\text{ cm}^{3}\\text{s}^{-1}$. Find the rate of change of its surface area when $r=6\\text{ cm}$.")],
      "(a) 求导后因式分解定临界点，用 $f'$ 的符号判增减，再分别代入求极大、极小值。(b) 链式法则：$\\dfrac{dS}{dt}=\\dfrac{dS}{dr}\\cdot\\dfrac{dr}{dt}$，其中 $\\dfrac{dr}{dt}=\\dfrac{dV/dt}{dV/dr}$。",
      "(a) Factorise the derivative for the critical points, use the sign of $f'$ for monotonicity, then substitute for the maximum and minimum. (b) Chain rule: $\\dfrac{dS}{dt}=\\dfrac{dS}{dr}\\cdot\\dfrac{dr}{dt}$ with $\\dfrac{dr}{dt}=\\dfrac{dV/dt}{dV/dr}$.",
      [S("(a) 求导", "(a) Differentiate", "$f'(x)=x^{2}-4x+3=(x-1)(x-3)$。", "$f'(x)=x^{2}-4x+3=(x-1)(x-3)$."),
       S("(a) 判号", "(a) Signs", "$x<1$ 或 $x>3$ 时 $f'>0$（递增）；$1<x<3$ 时 $f'<0$（递减）。", "$f'>0$ for $x<1$ or $x>3$ (increasing); $f'<0$ for $1<x<3$ (decreasing)."),
       S("(a) 极值", "(a) Extreme values", "极大值 $f(1)=\\dfrac13-2+3=\\dfrac43$；极小值 $f(3)=9-18+9=0$。", "Maximum $f(1)=\\dfrac13-2+3=\\dfrac43$; minimum $f(3)=9-18+9=0$."),
       S("(b) 求 dr/dt", "(b) Find dr/dt", "$V=\\dfrac43\\pi r^{3}$，$\\dfrac{dV}{dr}=4\\pi r^{2}=144\\pi$，故 $\\dfrac{dr}{dt}=\\dfrac{0.048}{144\\pi}$。", "$V=\\dfrac43\\pi r^{3}$ and $\\dfrac{dV}{dr}=4\\pi r^{2}=144\\pi$, so $\\dfrac{dr}{dt}=\\dfrac{0.048}{144\\pi}$."),
       S("(b) 求 dS/dt", "(b) Find dS/dt", "$S=4\\pi r^{2}$，$\\dfrac{dS}{dr}=8\\pi r=48\\pi$，故 $\\dfrac{dS}{dt}=48\\pi\\cdot\\dfrac{0.048}{144\\pi}=0.016$。", "$S=4\\pi r^{2}$ and $\\dfrac{dS}{dr}=8\\pi r=48\\pi$, so $\\dfrac{dS}{dt}=48\\pi\\cdot\\dfrac{0.048}{144\\pi}=0.016$."),
       S("(b) 答案", "(b) Answer", "表面积以 $0.016\\text{ cm}^{2}\\text{s}^{-1}$ 增加。", "The surface area increases at $0.016\\text{ cm}^{2}\\text{s}^{-1}$.")])

essay(12, 8, "p2yi7", "10%", "integration-volume", "积分与旋转体体积", "Integration and a volume of revolution",
      "试回答下列各小题，各小题各自独立。",
      "Answer all parts; each part is independent.",
      [P("(a)", "6%", "求 (i) $\\displaystyle\\int\\sqrt{x\\sqrt{x}}\\,dx$；(ii) $\\displaystyle\\int\\left(e^{2}+\\dfrac{1}{4x}+2^{3x}\\right)dx$。", "Find (i) $\\displaystyle\\int\\sqrt{x\\sqrt{x}}\\,dx$; (ii) $\\displaystyle\\int\\left(e^{2}+\\dfrac{1}{4x}+2^{3x}\\right)dx$."),
       P("(b)", "4%", "求由 $y=x^{2}$ 与 $y=4x-x^{2}$ 围成的区域绕 $x$ 轴旋转所成的体积。", "Find the volume generated by revolving the region bounded by $y=x^{2}$ and $y=4x-x^{2}$ about the $x$-axis.")],
      "(a)(i) 先把双重根号化成单一指数；(ii) 逐项积分，$2^{3x}$ 用 $\\dfrac{a^{u}}{u\\ln a}$。(b) 先求交点定上下限，再用「外半径平方减内半径平方」的圆盘法。",
      "(a)(i) Write the nested root as a single power. (ii) Integrate term by term, using $\\dfrac{a^{u}}{u\\ln a}$ for $2^{3x}$. (b) Find the intersections for the limits, then use washers: outer radius squared minus inner radius squared.",
      [S("(a)(i) 化简", "(a)(i) Simplify", "$\\sqrt{x\\sqrt{x}}=x^{3/4}$。", "$\\sqrt{x\\sqrt{x}}=x^{3/4}$."),
       S("(a)(i) 答案", "(a)(i) Answer", "$\\dfrac{4}{7}x^{7/4}+C$。", "$\\dfrac{4}{7}x^{7/4}+C$."),
       S("(a)(ii) 逐项", "(a)(ii) Term by term", "$e^{2}x+\\dfrac14\\ln|x|+\\dfrac{2^{3x}}{3\\ln2}+C$。", "$e^{2}x+\\dfrac14\\ln|x|+\\dfrac{2^{3x}}{3\\ln2}+C$."),
       S("(b) 交点", "(b) Intersections", "$x^{2}=4x-x^{2}$，即 $2x^{2}=4x$，$x=0$ 或 $2$。", "$x^{2}=4x-x^{2}$ gives $2x^{2}=4x$, so $x=0$ or $2$."),
       S("(b) 被积式", "(b) Integrand", "$(4x-x^{2})^{2}-x^{4}=16x^{2}-8x^{3}$。", "$(4x-x^{2})^{2}-x^{4}=16x^{2}-8x^{3}$."),
       S("(b) 答案", "(b) Answer", "$V=\\pi\\left[\\dfrac{16x^{3}}{3}-2x^{4}\\right]_{0}^{2}=\\pi\\left(\\dfrac{128}{3}-32\\right)=\\dfrac{32\\pi}{3}$。", "$V=\\pi\\left[\\dfrac{16x^{3}}{3}-2x^{4}\\right]_{0}^{2}=\\pi\\left(\\dfrac{128}{3}-32\\right)=\\dfrac{32\\pi}{3}$.")])

doc = {
    "paper": "2025-jitsin-I",
    "section": "2025 大山脚日新独立中学 高级数学 I 毕业考",
    "note": "试卷一 20 题选择题（每题 2%，共 40%）；试卷二分甲、乙两组：甲组 5 题必答（20%），乙组 7 题选答 4 题（40%）。原卷未附答案卷，答案由重排者逐题计算。",
    "questions": Q,
}

out = os.path.join(ROOT, "data", "questions-2025-jitsin-I.json")
with io.open(out, "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=1)
    fh.write("\n")
print("wrote", out, len(Q), "questions")