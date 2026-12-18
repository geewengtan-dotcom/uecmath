# -*- coding: utf-8 -*-
"""生成 data/questions-2023-jitsin.json（2023 大山脚日新 高级数学 毕业考：20 选择 + 12 作答）"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = []

def mc(no, page, topic, tz, te, zh, en, options, answer, hint, hintEn, steps, fig=None, issue=None):
    d = {
        "no": no, "page": page, "topic": topic, "topicZh": tz, "topicEn": te,
        "zh": zh, "en": en, "options": options, "answer": answer, "status": "checked",
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": a, "labelEn": b, "text": c, "textEn": e} for a, b, c, e in steps],
    }
    if fig: d["figure"] = fig
    if issue: d["issue"] = issue
    Q.append(d)

def lq(no, label, page, section, marks, topic, tz, te, zh, en, hint, hintEn, steps,
       parts=None, fig=None, table=None, issue=None):
    d = {
        "no": no, "label": label, "page": page, "section": section, "status": "checked",
        "marks": marks, "topic": topic, "topicZh": tz, "topicEn": te, "zh": zh, "en": en,
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": a, "labelEn": b, "text": c, "textEn": e} for a, b, c, e in steps],
    }
    if parts: d["parts"] = parts
    if fig: d["figure"] = fig
    if table: d["table"] = table
    if issue: d["issue"] = issue
    Q.append(d)

def P(label, marks, zh, en):
    return {"label": label, "marks": marks, "zh": zh, "en": en}

# ---------------- 试卷一 ----------------
mc(1, 1, "remainder-theorem", "余式定理", "Remainder theorem",
   "若 $m=-4$，求 $f(x)=x^{3}+mx^{2}+9x-43$ 除以 $x-5$ 所得的余式。",
   "Given $m=-4$, find the remainder when $f(x)=x^{3}+mx^{2}+9x-43$ is divided by $x-5$.",
   ["$-7$", "$-27$", "$7$", "$27$"], 3,
   "余式定理：除以 $x-5$ 的余式就是 $f(5)$。先把 $m=-4$ 代入，再算 $f(5)$，不必做长除法。",
   "By the remainder theorem the remainder is $f(5)$. Substitute $m=-4$ first, then evaluate $f(5)$; no long division needed.",
   [("代入 m", "Put in m", "$f(x)=x^{3}-4x^{2}+9x-43$。", "$f(x)=x^{3}-4x^{2}+9x-43$."),
    ("求 f(5)", "Evaluate", "$f(5)=125-100+45-43=27$。", "$f(5)=125-100+45-43=27$."),
    ("答案", "Answer", "$\\boxed{27}$（D）。", "$\\boxed{27}$ (D).")])

mc(2, 1, "quadratic-roots", "根与系数的关系", "Sum and product of roots",
   "已知 $4\\alpha$ 与 $4\\beta$ 是方程式 $x^{2}-4x+8=0$ 的二根，求以 $\\dfrac{2\\alpha}{\\beta}$ 与 $\\dfrac{2\\beta}{\\alpha}$ 为二根的方程式。",
   "Given that $4\\alpha$ and $4\\beta$ are the roots of $x^{2}-4x+8=0$, find the equation whose roots are $\\dfrac{2\\alpha}{\\beta}$ and $\\dfrac{2\\beta}{\\alpha}$.",
   ["$x^{2}+3x+4=0$", "$x^{2}-4x+3=0$", "$x^{2}-3x+4=0$", "$x^{2}+4x+3=0$"], 0,
   "先用 $4\\alpha+4\\beta=4$、$4\\alpha\\cdot4\\beta=8$ 抽出 $\\alpha+\\beta$ 与 $\\alpha\\beta$；新方程式的两根之积是 $4$，两根之和是 $\\dfrac{2(\\alpha^{2}+\\beta^{2})}{\\alpha\\beta}$。",
   "Read off $\\alpha+\\beta$ and $\\alpha\\beta$ from $4\\alpha+4\\beta=4$, $4\\alpha\\cdot4\\beta=8$. The new product is $4$; the new sum is $\\dfrac{2(\\alpha^{2}+\\beta^{2})}{\\alpha\\beta}$.",
   [("抽系数", "Read off", "$4\\alpha+4\\beta=4\\Rightarrow\\alpha+\\beta=1$；$16\\alpha\\beta=8\\Rightarrow\\alpha\\beta=\\dfrac12$。",
     "$4\\alpha+4\\beta=4$ gives $\\alpha+\\beta=1$; $16\\alpha\\beta=8$ gives $\\alpha\\beta=\\dfrac12$."),
    ("两数之和与积", "Sum and product", "和 $=\\dfrac{2(\\alpha^{2}+\\beta^{2})}{\\alpha\\beta}=\\dfrac{2\\left(1^{2}-2\\cdot\\frac12\\right)}{\\frac12}=0$；积 $=\\dfrac{4\\alpha\\beta}{\\alpha\\beta}=4$。",
     "Sum $=\\dfrac{2(\\alpha^{2}+\\beta^{2})}{\\alpha\\beta}=\\dfrac{2\\left(1-1\\right)}{\\frac12}=0$; product $=4$."),
    ("答案与说明", "Answer and note", "按原卷常数项 $8$，所得方程式为 $x^{2}+4=0$，不在选项中。若常数项为 $32$（卷面上有人手改），则 $\\alpha\\beta=2$、和为 $-3$，得 $x^{2}+3x+4=0$，即 $\\boxed{\\text{A}}$。",
     "With the printed constant $8$ the equation is $x^{2}+4=0$, which is not among the options. If the constant is $32$ (hand-corrected on the paper), then $\\alpha\\beta=2$ and the sum is $-3$, giving $x^{2}+3x+4=0$, i.e. $\\boxed{\\text{A}}$.")],
   issue="原卷印 $x^{2}-4x+8=0$，但按此式推出的新方程式 $x^{2}+4=0$ 不在四个选项中；卷面上有人把常数项手改为 $32$，此时答案为 A。此处照原卷呈现，答案按设计意图取 A。")

mc(3, 1, "determinant", "行列式", "Determinant",
   "若行列式 $\\begin{vmatrix}x-2&0&1\\\\ -1&1&2\\\\ x-1&2&-1\\end{vmatrix}=-9$，求 $x$ 的值。",
   "If $\\begin{vmatrix}x-2&0&1\\\\ -1&1&2\\\\ x-1&2&-1\\end{vmatrix}=-9$, find $x$.",
   ["$-3$", "$3$", "$-2$", "$2$"], 1,
   "沿第一行展开，中间那个 $0$ 的项直接消失，只剩两个二阶行列式。",
   "Expand along the first row: the term with the $0$ vanishes, leaving two $2\\times2$ determinants.",
   [("展开", "Expand", "$(x-2)\\begin{vmatrix}1&2\\\\ 2&-1\\end{vmatrix}+1\\begin{vmatrix}-1&1\\\\ x-1&2\\end{vmatrix}=(x-2)(-5)+(-2-x+1)$。",
     "$(x-2)\\begin{vmatrix}1&2\\\\ 2&-1\\end{vmatrix}+\\begin{vmatrix}-1&1\\\\ x-1&2\\end{vmatrix}=(x-2)(-5)+(-1-x)$."),
    ("化简", "Simplify", "$-5x+10-1-x=9-6x$。", "$-5x+10-1-x=9-6x$."),
    ("答案", "Answer", "$9-6x=-9\\Rightarrow x=3$，即 $\\boxed{\\text{B}}$。", "$9-6x=-9$ gives $x=3$, i.e. $\\boxed{\\text{B}}$.")])

mc(4, 1, "matrix", "矩阵与逆矩阵", "Matrices and inverse",
   "设 $\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}B=\\begin{pmatrix}3&13\\\\ 1&8\\end{pmatrix}$，求矩阵 $B$。",
   "Given $\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}B=\\begin{pmatrix}3&13\\\\ 1&8\\end{pmatrix}$, find the matrix $B$.",
   ["$\\begin{pmatrix}4&-2\\\\ -1&3\\end{pmatrix}$", "$\\begin{pmatrix}4&2\\\\ 1&3\\end{pmatrix}$",
    "$\\begin{pmatrix}3&2\\\\ -1&3\\end{pmatrix}$", "$\\begin{pmatrix}3&-2\\\\ -1&3\\end{pmatrix}$"], 2,
   "两边左乘系数矩阵的逆矩阵。$\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}$ 的行列式是 $1$，逆矩阵很好写。",
   "Multiply on the left by the inverse of the coefficient matrix. Its determinant is $1$, so the inverse is easy.",
   [("逆矩阵", "Inverse", "$\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}^{-1}=\\begin{pmatrix}2&-3\\\\ -1&2\\end{pmatrix}$（行列式为 $1$）。",
     "$\\begin{pmatrix}2&3\\\\ 1&2\\end{pmatrix}^{-1}=\\begin{pmatrix}2&-3\\\\ -1&2\\end{pmatrix}$ since the determinant is $1$."),
    ("相乘", "Multiply", "$B=\\begin{pmatrix}2&-3\\\\ -1&2\\end{pmatrix}\\begin{pmatrix}3&13\\\\ 1&8\\end{pmatrix}=\\begin{pmatrix}6-3&26-24\\\\ -3+2&-13+16\\end{pmatrix}=\\begin{pmatrix}3&2\\\\ -1&3\\end{pmatrix}$。",
     "$B=\\begin{pmatrix}2&-3\\\\ -1&2\\end{pmatrix}\\begin{pmatrix}3&13\\\\ 1&8\\end{pmatrix}=\\begin{pmatrix}3&2\\\\ -1&3\\end{pmatrix}$."),
    ("答案", "Answer", "$\\boxed{\\text{C}}$。", "$\\boxed{\\text{C}}$.")])

mc(5, 1, "binomial-expansion", "二项式展开", "Binomial expansion",
   "求 $\\left(\\sqrt{x}-\\dfrac{1}{\\sqrt{x}}\\right)^{6}$ 展开式中常数项的系数。",
   "Find the coefficient of the constant term in the expansion of $\\left(\\sqrt{x}-\\dfrac{1}{\\sqrt{x}}\\right)^{6}$.",
   ["$-20$", "$20$", "$-16$", "$16$"], 0,
   "写通项 $C_{r}^{6}\\left(\\sqrt{x}\\right)^{6-r}\\left(-\\dfrac{1}{\\sqrt{x}}\\right)^{r}$，指数相加为 $0$ 的那一项就是常数项。",
   "Write the general term $C_{r}^{6}\\left(\\sqrt{x}\\right)^{6-r}\\left(-\\dfrac1{\\sqrt x}\\right)^{r}$; the constant term is where the powers of $x$ cancel.",
   [("通项", "General term", "$x$ 的指数为 $\\dfrac{6-r}{2}-\\dfrac{r}{2}=3-r$，故常数项要 $r=3$。",
     "The power of $x$ is $\\dfrac{6-r}{2}-\\dfrac r2=3-r$, so $r=3$."),
    ("系数", "Coefficient", "$C_{3}^{6}(-1)^{3}=20\\times(-1)=-20$。", "$C_{3}^{6}(-1)^{3}=20\\times(-1)=-20$."),
    ("答案", "Answer", "$\\boxed{-20}$（A）。", "$\\boxed{-20}$ (A).")])

mc(6, 1, "arithmetic-progression", "等差数列", "Arithmetic progression",
   "一等差数列的首项与第 $13$ 项的和是 $28$，求它的第 $7$ 项。",
   "In an arithmetic progression the sum of the first term and the $13$th term is $28$. Find the $7$th term.",
   ["$11$", "$12$", "$13$", "$14$"], 3,
   "首项与第 $13$ 项的平均就是第 $7$ 项：$a_{1}+a_{13}=2a_{7}$。",
   "The average of the first and $13$th terms is the $7$th term: $a_{1}+a_{13}=2a_{7}$.",
   [("对称性", "Symmetry", "$a_{1}+a_{13}=(a_{7}-6d)+(a_{7}+6d)=2a_{7}$。", "$a_{1}+a_{13}=(a_{7}-6d)+(a_{7}+6d)=2a_{7}$."),
    ("答案", "Answer", "$2a_{7}=28\\Rightarrow a_{7}=14$，即 $\\boxed{\\text{D}}$。", "$2a_{7}=28$, so $a_{7}=14$, i.e. $\\boxed{\\text{D}}$.")])

mc(7, 1, "inequality", "分式不等式", "Rational inequality",
   "解不等式 $\\dfrac{5}{x^{2}-2x-3}>\\dfrac{x}{x^{2}-2x-3}$。",
   "Solve the inequality $\\dfrac{5}{x^{2}-2x-3}>\\dfrac{x}{x^{2}-2x-3}$.",
   ["$-1<x<3$ 或 $x>5$", "$x<-1$ 或 $3<x<5$", "$-1<x<5$", "$x<5$"], 1,
   "同分母相减得 $\\dfrac{5-x}{(x-3)(x+1)}>0$，再用数轴定号。千万不要直接乘掉分母（分母可正可负）。",
   "Subtract to get $\\dfrac{5-x}{(x-3)(x+1)}>0$, then use a sign chart. Do not multiply out the denominator — it can be negative.",
   [("移项", "Subtract", "$\\dfrac{5-x}{x^{2}-2x-3}>0$，而 $x^{2}-2x-3=(x-3)(x+1)$。",
     "$\\dfrac{5-x}{x^{2}-2x-3}>0$, with $x^{2}-2x-3=(x-3)(x+1)$."),
    ("定号", "Sign chart", "临界点 $-1,3,5$：在 $x<-1$ 时分子正、分母正，为正；在 $3<x<5$ 时分子正、分母正，也为正。",
     "Critical points $-1,3,5$: the expression is positive for $x<-1$ (numerator and denominator both positive) and for $3<x<5$."),
    ("答案", "Answer", "$x<-1$ 或 $3<x<5$，即 $\\boxed{\\text{B}}$。", "$x<-1$ or $3<x<5$, i.e. $\\boxed{\\text{B}}$.")])

mc(8, 1, "function-values", "函数值与换元", "Function values",
   "设 $f(x+3)=x^{3}-2x^{2}+4x+5$，求 $f(2)$ 的值。",
   "Given $f(x+3)=x^{3}-2x^{2}+4x+5$, find $f(2)$.",
   ["$-13$", "$13$", "$-2$", "$2$"], 2,
   "要 $f(2)$ 就让括号等于 $2$：$x+3=2$，即 $x=-1$，直接把 $-1$ 代右边。",
   "For $f(2)$ make the bracket equal $2$: $x+3=2$, i.e. $x=-1$, then substitute into the right side.",
   [("凑括号", "Match the input", "$x+3=2\\Rightarrow x=-1$。", "$x+3=2$ gives $x=-1$."),
    ("代入", "Substitute", "$f(2)=(-1)^{3}-2(1)+4(-1)+5=-1-2-4+5=-2$。", "$f(2)=-1-2-4+5=-2$."),
    ("答案", "Answer", "$\\boxed{-2}$（C）。", "$\\boxed{-2}$ (C).")])

mc(9, 1, "logarithm", "对数换底", "Change of base",
   "若 $\\log_{2}y=p$ 及 $\\log_{5}y=q$，求 $\\log_{10}\\left(10y^{2}\\right)$ 之值。",
   "Given $\\log_{2}y=p$ and $\\log_{5}y=q$, find $\\log_{10}\\left(10y^{2}\\right)$.",
   ["$\\dfrac{p+q+2pq}{p+q}$", "$\\dfrac{p+q}{p+q+2pq}$", "$\\dfrac{p+q+pq}{p+q}$", "$\\dfrac{p+q}{p+q+pq}$"], 0,
   "底数 $2$ 与 $5$ 凑成 $10$：$\\lg2=\\dfrac{\\lg y}{p}$、$\\lg5=\\dfrac{\\lg y}{q}$，而 $\\lg2+\\lg5=1$，先解出 $\\lg y$。",
   "The bases $2$ and $5$ combine to give $10$: $\\lg2=\\dfrac{\\lg y}{p}$, $\\lg5=\\dfrac{\\lg y}{q}$ and $\\lg2+\\lg5=1$, so solve for $\\lg y$.",
   [("取常用对数", "Take log base 10", "$p=\\dfrac{\\lg y}{\\lg2}$，$q=\\dfrac{\\lg y}{\\lg5}$，故 $\\lg2=\\dfrac{\\lg y}{p}$，$\\lg5=\\dfrac{\\lg y}{q}$。",
     "$p=\\dfrac{\\lg y}{\\lg2}$ and $q=\\dfrac{\\lg y}{\\lg5}$, so $\\lg2=\\dfrac{\\lg y}{p}$ and $\\lg5=\\dfrac{\\lg y}{q}$."),
    ("求 lg y", "Find lg y", "$\\dfrac{\\lg y}{p}+\\dfrac{\\lg y}{q}=1\\Rightarrow\\lg y=\\dfrac{pq}{p+q}$。",
     "$\\dfrac{\\lg y}{p}+\\dfrac{\\lg y}{q}=1$, so $\\lg y=\\dfrac{pq}{p+q}$."),
    ("答案", "Answer", "$\\log_{10}\\left(10y^{2}\\right)=1+2\\lg y=1+\\dfrac{2pq}{p+q}=\\dfrac{p+q+2pq}{p+q}$，即 $\\boxed{\\text{A}}$。",
     "$\\log_{10}\\left(10y^{2}\\right)=1+2\\lg y=1+\\dfrac{2pq}{p+q}=\\dfrac{p+q+2pq}{p+q}$, i.e. $\\boxed{\\text{A}}$.")],
   issue="原卷把底数与系数挤在一起，排作「log 10y²」；按四个选项反推，所求为 $\\log_{10}\\left(10y^{2}\\right)$。")

mc(10, 1, "collinear-points", "三点共线", "Collinear points",
   "已知 $A(2a-1,\\,2a+1)$、$B(5,7)$ 与 $C(-3,-1)$ 三点共线，求 $3a+1$ 之值。",
   "Given that $A(2a-1,\\,2a+1)$, $B(5,7)$ and $C(-3,-1)$ are collinear, find $3a+1$.",
   ["$1$", "$2$", "$3$", "$4$"], 3,
   "先写出 $BC$ 的方程，再看 $A$ 的坐标代入是否自动成立——若恒成立，就说明题目印错，只能按卷面答案交代。",
   "Write the equation of $BC$ and substitute $A$: if the condition holds for every $a$, the question is misprinted and only the script's answer can be reported.",
   [("求 BC", "Line BC", "$B(5,7)$、$C(-3,-1)$ 的斜率为 $\\dfrac{7+1}{5+3}=1$，故 $BC:\\ y=x+2$。",
     "The slope of $BC$ is $\\dfrac{7+1}{5+3}=1$, so $BC:\\ y=x+2$."),
    ("代入 A", "Substitute A", "$2a+1=(2a-1)+2=2a+1$ 恒成立，即 $A$ 无论 $a$ 取何值都在 $BC$ 上。",
     "$2a+1=(2a-1)+2=2a+1$ holds for every $a$, so $A$ always lies on $BC$."),
    ("答案与说明", "Answer and note", "题目条件不足，无法唯一确定 $a$；卷面勾 $4$（对应 $a=1$，即 $A(1,3)$），按设计意图取 $\\boxed{\\text{D}}$。",
     "The data do not determine $a$; the script marks $4$ (i.e. $a=1$, $A(1,3)$), so the intended answer is $\\boxed{\\text{D}}$.")],
   issue="按原卷坐标，$A(2a-1,2a+1)$ 恒在直线 $y=x+2$ 上，任何 $a$ 都满足三点共线，条件不足以定出 $a$；卷面答案 4 对应 $a=1$。此处照原卷呈现。")

mc(11, 1, "circle", "圆与距离", "Circle and distance",
   "求从一定点 $B(8,18)$ 到圆 $x^{2}+y^{2}-6x-12y+29=0$ 的最长距离。",
   "Find the greatest distance from the fixed point $B(8,18)$ to the circle $x^{2}+y^{2}-6x-12y+29=0$.",
   ["$15$", "$16$", "$17$", "$18$"], 2,
   "配方得圆心与半径；最长距离 $=$ 点到圆心的距离 $+$ 半径。",
   "Complete the square to get the centre and radius; greatest distance $=$ distance to the centre $+$ radius.",
   [("配方", "Complete the square", "$(x-3)^{2}+(y-6)^{2}=16$，圆心 $C(3,6)$，半径 $4$。",
     "$(x-3)^{2}+(y-6)^{2}=16$, centre $C(3,6)$, radius $4$."),
    ("点与圆心", "Point to centre", "$BC=\\sqrt{5^{2}+12^{2}}=13$。", "$BC=\\sqrt{5^{2}+12^{2}}=13$."),
    ("答案", "Answer", "$13+4=17$，即 $\\boxed{\\text{C}}$。", "$13+4=17$, i.e. $\\boxed{\\text{C}}$.")])

mc(12, 1, "point-line-distance", "点到直线的距离", "Distance from a point to a line",
   "若由点 $(2,k)$ 到直线 $12y=5x+6$ 的距离是 $4$，其中 $k>0$，求 $k$ 的值。",
   "If the distance from $(2,k)$ to the line $12y=5x+6$ is $4$, where $k>0$, find $k$.",
   ["$\\dfrac{14}{3}$", "$\\dfrac{17}{3}$", "$\\dfrac{19}{3}$", "$\\dfrac{20}{3}$"], 1,
   "先把直线写成 $5x-12y+6=0$，再用距离公式 $\\dfrac{|5(2)-12k+6|}{13}=4$，最后用 $k>0$ 取舍。",
   "Write the line as $5x-12y+6=0$, then use $\\dfrac{|5(2)-12k+6|}{13}=4$ and keep the root with $k>0$.",
   [("距离公式", "Distance formula", "$\\dfrac{|10-12k+6|}{\\sqrt{25+144}}=4\\Rightarrow|16-12k|=52$。",
     "$\\dfrac{|16-12k|}{13}=4$, so $|16-12k|=52$."),
    ("解绝对值", "Solve", "$16-12k=52\\Rightarrow k=-3$（舍）；$16-12k=-52\\Rightarrow k=\\dfrac{17}{3}$。",
     "$16-12k=52$ gives $k=-3$ (rejected); $16-12k=-52$ gives $k=\\dfrac{17}{3}$."),
    ("答案", "Answer", "$\\boxed{\\dfrac{17}{3}}$（B）。", "$\\boxed{\\dfrac{17}{3}}$ (B).")])

mc(13, 1, "cosine-rule", "余弦定理", "Cosine rule",
   "在 $\\triangle ABC$ 中，各边长为 $12\\text{ cm}$、$24\\text{ cm}$、$18\\text{ cm}$，求三角形最大的内角。",
   "In $\\triangle ABC$ the sides are $12\\text{ cm}$, $24\\text{ cm}$ and $18\\text{ cm}$. Find the largest angle.",
   ["$104^{\\circ}29'$", "$109^{\\circ}27'$", "$113^{\\circ}18'$", "$120^{\\circ}15'$"], 0,
   "最大角对着最长边 $24$，用余弦定理求它的余弦，注意结果是负数（钝角）。",
   "The largest angle faces the longest side $24$; use the cosine rule — the cosine comes out negative (obtuse).",
   [("余弦", "Cosine", "$\\cos\\theta=\\dfrac{12^{2}+18^{2}-24^{2}}{2\\cdot12\\cdot18}=\\dfrac{144+324-576}{432}=-\\dfrac14$。",
     "$\\cos\\theta=\\dfrac{144+324-576}{432}=-\\dfrac14$."),
    ("答案", "Answer", "$\\theta\\approx104^{\\circ}28.7'\\approx104^{\\circ}29'$，即 $\\boxed{\\text{A}}$。",
     "$\\theta\\approx104^{\\circ}28.7'\\approx104^{\\circ}29'$, i.e. $\\boxed{\\text{A}}$.")])

mc(14, 1, "trig-identities", "两角和的正切", "Tangent of a sum",
   "已知 $\\tan\\alpha$ 及 $\\tan\\beta$ 为方程式 $3x^{2}-2x+6=0$ 的两根，求 $\\tan(\\alpha+\\beta)$ 之值。",
   "Given that $\\tan\\alpha$ and $\\tan\\beta$ are the roots of $3x^{2}-2x+6=0$, find $\\tan(\\alpha+\\beta)$.",
   ["$-\\dfrac32$", "$-\\dfrac23$", "$\\dfrac32$", "$\\dfrac23$"], 1,
   "$\\tan\\alpha+\\tan\\beta=\\dfrac23$，$\\tan\\alpha\\tan\\beta=2$，代入 $\\tan(\\alpha+\\beta)=\\dfrac{p+q}{1-pq}$。",
   "$\\tan\\alpha+\\tan\\beta=\\dfrac23$, $\\tan\\alpha\\tan\\beta=2$; substitute into $\\tan(\\alpha+\\beta)=\\dfrac{p+q}{1-pq}$.",
   [("两根之和与积", "Sum and product", "$\\tan\\alpha+\\tan\\beta=\\dfrac23$，$\\tan\\alpha\\tan\\beta=\\dfrac63=2$。",
     "$\\tan\\alpha+\\tan\\beta=\\dfrac23$, $\\tan\\alpha\\tan\\beta=2$."),
    ("代入公式", "Substitute", "$\\tan(\\alpha+\\beta)=\\dfrac{\\frac23}{1-2}=-\\dfrac23$。", "$\\tan(\\alpha+\\beta)=\\dfrac{\\frac23}{1-2}=-\\dfrac23$."),
    ("答案", "Answer", "$\\boxed{-\\dfrac23}$（B）。", "$\\boxed{-\\dfrac23}$ (B).")])

mc(15, 1, "trig-identities", "三角恒等式", "Trigonometric identities",
   "若 $\\cos\\theta-\\sin\\theta=\\dfrac13$，求 $\\cos^{3}\\theta-\\sin^{3}\\theta$ 之值。",
   "If $\\cos\\theta-\\sin\\theta=\\dfrac13$, find the value of $\\cos^{3}\\theta-\\sin^{3}\\theta$.",
   ["$-\\dfrac{5}{27}$", "$-\\dfrac{13}{27}$", "$\\dfrac{5}{27}$", "$\\dfrac{13}{27}$"], 3,
   "用立方差：$\\cos^{3}\\theta-\\sin^{3}\\theta=(\\cos\\theta-\\sin\\theta)(1+\\sin\\theta\\cos\\theta)$，再由平方关系求 $\\sin\\theta\\cos\\theta$。",
   "Use $\\cos^{3}\\theta-\\sin^{3}\\theta=(\\cos\\theta-\\sin\\theta)(1+\\sin\\theta\\cos\\theta)$ and get $\\sin\\theta\\cos\\theta$ from the square.",
   [("求积", "Product", "$(\\cos\\theta-\\sin\\theta)^{2}=1-2\\sin\\theta\\cos\\theta=\\dfrac19\\Rightarrow\\sin\\theta\\cos\\theta=\\dfrac49$。",
     "$1-2\\sin\\theta\\cos\\theta=\\dfrac19$, so $\\sin\\theta\\cos\\theta=\\dfrac49$."),
    ("立方差", "Difference of cubes", "$\\dfrac13\\left(1+\\dfrac49\\right)=\\dfrac13\\cdot\\dfrac{13}{9}=\\dfrac{13}{27}$。",
     "$\\dfrac13\\left(1+\\dfrac49\\right)=\\dfrac{13}{27}$."),
    ("答案", "Answer", "$\\boxed{\\dfrac{13}{27}}$（D）。", "$\\boxed{\\dfrac{13}{27}}$ (D).")])

mc(16, 2, "limit", "重要极限", "Standard limit",
   "求 $\\lim\\limits_{x\\to\\infty}\\left(\\dfrac{3x}{3x+2}\\right)^{3x}$ 之值。",
   "Find $\\lim\\limits_{x\\to\\infty}\\left(\\dfrac{3x}{3x+2}\\right)^{3x}$.",
   ["$e^{2}$", "$e^{3}$", "$\\dfrac{1}{e^{2}}$", "$\\dfrac{1}{e^{3}}$"], 2,
   "改写成 $\\left(1-\\dfrac{2}{3x+2}\\right)^{3x}$，凑 $\\left(1+\\dfrac1u\\right)^{u}\\to e$ 的形式，指数上会留下 $-2$。",
   "Rewrite as $\\left(1-\\dfrac{2}{3x+2}\\right)^{3x}$ to match $\\left(1+\\dfrac1u\\right)^{u}\\to e$; the exponent leaves $-2$.",
   [("变形", "Rewrite", "$\\dfrac{3x}{3x+2}=1-\\dfrac{2}{3x+2}$，取 $u=-\\dfrac{3x+2}{2}\\to-\\infty$。",
     "$\\dfrac{3x}{3x+2}=1-\\dfrac{2}{3x+2}$; put $u=-\\dfrac{3x+2}{2}\\to-\\infty$."),
    ("指数", "Exponent", "$\\left(1+\\dfrac1u\\right)^{3x}=\\left[\\left(1+\\dfrac1u\\right)^{u}\\right]^{\\frac{3x}{u}}\\to e^{-2}$，因为 $\\dfrac{3xu}{u}$ 的极限为 $-2$。",
     "Since $\\left(1+\\dfrac1u\\right)^{u}\\to e$ and the effective exponent tends to $-2$, the limit is $e^{-2}$."),
    ("答案", "Answer", "$\\boxed{\\dfrac{1}{e^{2}}}$（C）。", "$\\boxed{\\dfrac1{e^{2}}}$ (C).")])

mc(17, 2, "tangent-line", "切线方程", "Equation of tangent",
   "已知一曲线方程式为 $y=e^{3x}+3x$，求 $x=1$ 时的切线方程式。",
   "The curve is $y=e^{3x}+3x$. Find the equation of the tangent at $x=1$.",
   ["$y=3\\left(e^{3}+1\\right)x-2e^{3}$", "$y=3\\left(e^{3}+1\\right)x-2e^{3}+3e$",
    "$y=3\\left(e^{3}+1\\right)x+2e^{3}$", "$y=3\\left(e^{3}+1\\right)x-2e^{3}-3e$"], 0,
   "先求点：$x=1$ 时 $y=e^{3}+3$；再求斜率 $y'=3e^{3x}+3$，在 $x=1$ 得 $3e^{3}+3$；最后用点斜式整理。",
   "The point is $\\left(1,e^{3}+3\\right)$; the slope is $y'=3e^{3x}+3$, equal to $3e^{3}+3$ at $x=1$; then simplify the point-slope form.",
   [("点", "Point", "$x=1:\\ y=e^{3}+3$。", "At $x=1$, $y=e^{3}+3$."),
    ("斜率", "Slope", "$y'=3e^{3x}+3$，$m=3e^{3}+3=3\\left(e^{3}+1\\right)$。", "$y'=3e^{3x}+3$, so $m=3\\left(e^{3}+1\\right)$."),
    ("整理", "Simplify", "$y-\\left(e^{3}+3\\right)=3\\left(e^{3}+1\\right)(x-1)\\Rightarrow y=3\\left(e^{3}+1\\right)x-2e^{3}$，即 $\\boxed{\\text{A}}$。",
     "$y-\\left(e^{3}+3\\right)=3\\left(e^{3}+1\\right)(x-1)$ gives $y=3\\left(e^{3}+1\\right)x-2e^{3}$, i.e. $\\boxed{\\text{A}}$.")])

mc(18, 2, "definite-integral", "定积分", "Definite integral",
   "求定积分 $\\displaystyle\\int_{0}^{4}\\dfrac{2x}{\\sqrt{x^{2}+4}}\\,dx$。",
   "Evaluate $\\displaystyle\\int_{0}^{4}\\dfrac{2x}{\\sqrt{x^{2}+4}}\\,dx$.",
   ["$2\\left(\\sqrt3-1\\right)$", "$2\\left(\\sqrt3+1\\right)$", "$4\\left(\\sqrt5-1\\right)$", "$4\\left(\\sqrt5+1\\right)$"], 2,
   "分子 $2x$ 正好是 $x^{2}+4$ 的导数，故原函数是 $2\\sqrt{x^{2}+4}$。",
   "The numerator $2x$ is the derivative of $x^{2}+4$, so an antiderivative is $2\\sqrt{x^{2}+4}$.",
   [("原函数", "Antiderivative", "$\\dfrac{d}{dx}\\left(2\\sqrt{x^{2}+4}\\right)=\\dfrac{2x}{\\sqrt{x^{2}+4}}$。",
     "$\\dfrac{d}{dx}\\left(2\\sqrt{x^{2}+4}\\right)=\\dfrac{2x}{\\sqrt{x^{2}+4}}$."),
    ("代入上下限", "Evaluate", "$\\left[2\\sqrt{x^{2}+4}\\right]_{0}^{4}=2\\sqrt{20}-2\\sqrt4=4\\sqrt5-4$。",
     "$\\left[2\\sqrt{x^{2}+4}\\right]_{0}^{4}=2\\sqrt{20}-4=4\\sqrt5-4$."),
    ("答案", "Answer", "$4\\left(\\sqrt5-1\\right)$，即 $\\boxed{\\text{C}}$。", "$4\\left(\\sqrt5-1\\right)$, i.e. $\\boxed{\\text{C}}$.")])

mc(19, 2, "area", "曲线与直线围成的面积", "Area between curve and line",
   "如图 1 所示，求曲线 $y=2x^{2}$ 与直线 $y=2x$ 所围成的阴影部分面积。",
   "As shown in Figure 1, find the area of the shaded region bounded by the curve $y=2x^{2}$ and the line $y=2x$.",
   ["$\\dfrac16$", "$\\dfrac15$", "$\\dfrac14$", "$\\dfrac13$"], 3,
   "先求交点（$2x^{2}=2x$ 得 $x=0,1$），再看哪条在上：在 $0<x<1$ 上直线在上，故 $\\int_{0}^{1}\\left(2x-2x^{2}\\right)dx$。",
   "Find the intersections ($2x^{2}=2x$ gives $x=0,1$), then integrate line minus curve on $0<x<1$.",
   [("交点", "Intersections", "$2x^{2}=2x\\Rightarrow x=0$ 或 $x=1$。", "$2x^{2}=2x$ gives $x=0$ or $x=1$."),
    ("积分", "Integrate", "$\\displaystyle\\int_{0}^{1}\\left(2x-2x^{2}\\right)dx=\\left[x^{2}-\\dfrac{2x^{3}}{3}\\right]_{0}^{1}=1-\\dfrac23=\\dfrac13$。",
     "$\\displaystyle\\int_{0}^{1}\\left(2x-2x^{2}\\right)dx=\\left[x^{2}-\\dfrac{2x^{3}}{3}\\right]_{0}^{1}=\\dfrac13$."),
    ("答案", "Answer", "$\\boxed{\\dfrac13}$（D）。", "$\\boxed{\\dfrac13}$ (D).")],
   fig={"src": "fig-q19.svg", "alt": "图 1：y=2x² 与 y=2x 所围的阴影区域",
        "caption": "题图：抛物线 $y=2x^{2}$ 与直线 $y=2x$ 交于 $O(0,0)$ 与 $(1,2)$，阴影为两者所围区域。"})

mc(20, 2, "differential-equation", "由导数求原函数", "Recovering a function from its derivative",
   "已知 $\\dfrac{dy}{dx}=3x^{2}-8x-5$，若当 $x=1$ 时 $y=-2$，试以 $x$ 表示 $y$。",
   "Given $\\dfrac{dy}{dx}=3x^{2}-8x-5$ and $y=-2$ when $x=1$, express $y$ in terms of $x$.",
   ["$y=2x^{3}-4x^{2}+5x+6$", "$y=x^{3}-4x^{2}-5x+6$", "$y=2x^{3}-4x^{2}-5x-6$", "$y=x^{3}-4x^{2}-5x-6$"], 1,
   "逐项积分得 $y=x^{3}-4x^{2}-5x+C$，再用 $x=1$、$y=-2$ 定出 $C$。",
   "Integrate term by term: $y=x^{3}-4x^{2}-5x+C$, then use $x=1$, $y=-2$ to fix $C$.",
   [("积分", "Integrate", "$y=x^{3}-4x^{2}-5x+C$。", "$y=x^{3}-4x^{2}-5x+C$."),
    ("定常数", "Find C", "$1-4-5+C=-2\\Rightarrow C=6$。", "$1-4-5+C=-2$, so $C=6$."),
    ("答案", "Answer", "$y=x^{3}-4x^{2}-5x+6$，即 $\\boxed{\\text{B}}$。", "$y=x^{3}-4x^{2}-5x+6$, i.e. $\\boxed{\\text{B}}$.")])

# ---------------- 试卷二 · 甲组（必答） ----------------
lq(21, "1", 3, "p2jia", "4%", "inverse-function", "复合函数与反函数", "Composite and inverse functions",
   "已知函数 $g$ 定义成 $g:x\\mapsto 2x+1$，及函数 $f$ 定义成 $f:x\\mapsto\\dfrac{x-1}{2x+3}$，$x\\ne-\\dfrac32$，求 $\\left(f\\circ g\\right)^{-1}(1)$。",
   "The function $g$ is defined by $g:x\\mapsto 2x+1$ and $f$ by $f:x\\mapsto\\dfrac{x-1}{2x+3}$, $x\\ne-\\dfrac32$. Find $\\left(f\\circ g\\right)^{-1}(1)$.",
   "求反函数在 $1$ 的值，等于解 $(f\\circ g)(x)=1$，不需要真的把反函数写出来。",
   "Evaluating the inverse at $1$ means solving $(f\\circ g)(x)=1$; there is no need to write the inverse explicitly.",
   [("复合", "Compose", "$(f\\circ g)(x)=\\dfrac{(2x+1)-1}{2(2x+1)+3}=\\dfrac{2x}{4x+5}$。",
     "$(f\\circ g)(x)=\\dfrac{(2x+1)-1}{2(2x+1)+3}=\\dfrac{2x}{4x+5}$."),
    ("解 =1", "Set equal to 1", "$\\dfrac{2x}{4x+5}=1\\Rightarrow 2x=4x+5\\Rightarrow x=-\\dfrac52$。",
     "$\\dfrac{2x}{4x+5}=1$ gives $2x=4x+5$, so $x=-\\dfrac52$."),
    ("答案", "Answer", "$\\left(f\\circ g\\right)^{-1}(1)=\\boxed{-\\dfrac52}$。", "$\\left(f\\circ g\\right)^{-1}(1)=\\boxed{-\\dfrac52}$.")])

lq(22, "2", 3, "p2jia", "4%", "indices", "指数方程式", "Indicial equation",
   "解方程式 $3^{2x+1}+11\\cdot 3^{x}=5-3^{0}$。",
   "Solve the equation $3^{2x+1}+11\\cdot 3^{x}=5-3^{0}$.",
   "右端先算出 $5-1=4$；再把 $3^{2x+1}$ 写成 $3\\left(3^{x}\\right)^{2}$，令 $u=3^{x}>0$ 化成二次式。",
   "The right side is $5-1=4$. Write $3^{2x+1}=3\\left(3^{x}\\right)^{2}$ and put $u=3^{x}>0$ to get a quadratic.",
   [("化简右端", "Simplify", "$5-3^{0}=5-1=4$，故 $3\\left(3^{x}\\right)^{2}+11\\cdot3^{x}-4=0$。",
     "$5-3^{0}=4$, so $3\\left(3^{x}\\right)^{2}+11\\cdot3^{x}-4=0$."),
    ("换元", "Substitute", "令 $u=3^{x}$：$3u^{2}+11u-4=0\\Rightarrow(3u-1)(u+4)=0$。",
     "With $u=3^{x}$: $3u^{2}+11u-4=0$, so $(3u-1)(u+4)=0$."),
    ("答案", "Answer", "$u=\\dfrac13$（$u=-4$ 不合，因 $u>0$），即 $3^{x}=3^{-1}$，得 $\\boxed{x=-1}$。",
     "$u=\\dfrac13$ (reject $u=-4$), so $3^{x}=3^{-1}$ and $\\boxed{x=-1}$.")])

lq(23, "3", 3, "p2jia", "4%", "cramers-rule", "克拉曼法则", "Cramer's rule",
   "试以克拉曼法则解联立方程式 $\\begin{cases}2y+z=7\\\\ x+3y-2z=1\\\\ 2x+2y+z=9\\end{cases}$。",
   "Use Cramer's rule to solve $\\begin{cases}2y+z=7\\\\ x+3y-2z=1\\\\ 2x+2y+z=9\\end{cases}$.",
   "第一式缺 $x$，系数行列式那一格补 $0$。先算 $D$，再用常数列 $(7,1,9)$ 分别替换三列。",
   "The first equation has no $x$, so that entry is $0$. Compute $D$, then replace each column by the constants $(7,1,9)$.",
   [("系数行列式", "Determinant", "$D=\\begin{vmatrix}0&2&1\\\\ 1&3&-2\\\\ 2&2&1\\end{vmatrix}=-2(1+4)+(2-6)=-14$。",
     "$D=\\begin{vmatrix}0&2&1\\\\ 1&3&-2\\\\ 2&2&1\\end{vmatrix}=-2(5)+(2-6)=-14$."),
    ("三个行列式", "Numerators", "$D_{x}=\\begin{vmatrix}7&2&1\\\\ 1&3&-2\\\\ 9&2&1\\end{vmatrix}=-14$，$D_{y}=\\begin{vmatrix}0&7&1\\\\ 1&1&-2\\\\ 2&9&1\\end{vmatrix}=-28$，$D_{z}=\\begin{vmatrix}0&2&7\\\\ 1&3&1\\\\ 2&2&9\\end{vmatrix}=-42$。",
     "$D_{x}=-14$, $D_{y}=-28$, $D_{z}=-42$."),
    ("答案", "Answer", "$x=\\dfrac{D_{x}}{D}=\\boxed{1}$，$y=\\boxed{2}$，$z=\\boxed{3}$（代回三式均成立）。",
     "$x=\\boxed{1}$, $y=\\boxed{2}$, $z=\\boxed{3}$ — all three equations check out.")])

lq(24, "4", 3, "p2jia", "4%", "half-angle", "半角公式", "Half-angle formulae",
   "已知 $\\cos\\alpha=\\dfrac{5}{13}$，且 $\\dfrac{3\\pi}{2}<\\alpha<2\\pi$，求 $\\cos\\dfrac{\\alpha}{2}-\\sin\\dfrac{\\alpha}{2}$ 的值。",
   "Given $\\cos\\alpha=\\dfrac{5}{13}$ and $\\dfrac{3\\pi}{2}<\\alpha<2\\pi$, find the value of $\\cos\\dfrac\\alpha2-\\sin\\dfrac\\alpha2$.",
   "先平方：$\\left(\\cos\\dfrac\\alpha2-\\sin\\dfrac\\alpha2\\right)^{2}=1-\\sin\\alpha$；再由 $\\alpha$ 的范围定出 $\\dfrac\\alpha2$ 所在象限，判断正负。",
   "Square first: $\\left(\\cos\\dfrac\\alpha2-\\sin\\dfrac\\alpha2\\right)^{2}=1-\\sin\\alpha$; then locate $\\dfrac\\alpha2$ to decide the sign.",
   [("求 sin α", "Find sin α", "$\\alpha$ 在第四象限，$\\sin\\alpha=-\\dfrac{12}{13}$。",
     "$\\alpha$ is in the fourth quadrant, so $\\sin\\alpha=-\\dfrac{12}{13}$."),
    ("平方", "Square", "$\\left(\\cos\\dfrac\\alpha2-\\sin\\dfrac\\alpha2\\right)^{2}=1-\\sin\\alpha=1+\\dfrac{12}{13}=\\dfrac{25}{13}$。",
     "$\\left(\\cos\\dfrac\\alpha2-\\sin\\dfrac\\alpha2\\right)^{2}=1-\\sin\\alpha=\\dfrac{25}{13}$."),
    ("定号与答案", "Sign and answer", "$\\dfrac{3\\pi}{4}<\\dfrac\\alpha2<\\pi$，故余弦为负、正弦为正，差为负：$\\boxed{-\\dfrac{5\\sqrt{13}}{13}}$。",
     "Since $\\dfrac{3\\pi}{4}<\\dfrac\\alpha2<\\pi$, cosine is negative and sine positive, so the answer is $\\boxed{-\\dfrac{5\\sqrt{13}}{13}}$.")])

lq(25, "5", 3, "p2jia", "4%", "implicit-differentiation", "隐函数求导与切线", "Implicit differentiation and tangent",
   "试求曲线 $x^{2}+xy-y^{3}=1$ 在点 $(2,3)$ 的切线方程式。",
   "Find the equation of the tangent to the curve $x^{2}+xy-y^{3}=1$ at the point $(2,3)$.",
   "两边对 $x$ 求导（$xy$ 用乘积法则，$y$ 视为 $y(x)$），再把 $x=2$、$y=3$ 代入解出 $\\dfrac{dy}{dx}$。",
   "Differentiate both sides with respect to $x$ (product rule on $xy$), then substitute $x=2$, $y=3$ to get $\\dfrac{dy}{dx}$.",
   [("求导", "Differentiate", "$2x+y+xy'-3y^{2}y'=0\\Rightarrow y'=\\dfrac{2x+y}{3y^{2}-x}$。",
     "$2x+y+xy'-3y^{2}y'=0$, so $y'=\\dfrac{2x+y}{3y^{2}-x}$."),
    ("斜率", "Slope", "$y'\\big|_{(2,3)}=\\dfrac{4+3}{27-2}=\\dfrac{7}{25}$。", "$y'=\\dfrac{7}{25}$ at $(2,3)$."),
    ("答案", "Answer", "$y-3=\\dfrac{7}{25}(x-2)\\Rightarrow\\boxed{7x-25y+61=0}$。",
     "$y-3=\\dfrac7{25}(x-2)$, i.e. $\\boxed{7x-25y+61=0}$.")],
   issue="点 $(2,3)$ 并不在曲线 $x^{2}+xy-y^{3}=1$ 上（代入得 $-17\\ne1$）。按原卷以该点为切点照算，斜率仍由该点的偏导给出。")

# ---------------- 试卷二 · 乙组（七选四） ----------------
lq(26, "6", 3, "p2yi7", "10%", "polynomial-gp-partial-fraction", "多项式、等比数列与部分分式",
   "Polynomials, geometric progression and partial fractions",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 余式是二次以下的多项式，设为 $ax+b$，用 $f(1)$、$f(2)$ 两点定系数。(b) 等比给 $b=a^{2}$，等差给 $2b=10+a$，消去 $b$。(c) 分子次数等于分母次数，先做除法分离出 $1$，再把剩下的真分式拆开。",
   "(a) Write the remainder as $ax+b$ and use $f(1)$, $f(2)$. (b) The GP gives $b=a^{2}$, the AP gives $2b=10+a$. (c) Divide first to take out $1$, then split the proper fraction.",
   [("(a)", "(a)", "$f(x)=(x+1)(x-2)Q(x)+4x+1$，故 $f(2)=9$，$f(1)=-2Q(1)+5=3\\Rightarrow Q(1)=1$。设余式为 $ax+b$：$a+b=3$、$2a+b=9$，解得 $a=6$、$b=-3$，余式 $\\boxed{6x-3}$。",
     "$f(x)=(x+1)(x-2)Q(x)+4x+1$, so $f(2)=9$ and $f(1)=3$ gives $Q(1)=1$. With remainder $ax+b$: $a+b=3$, $2a+b=9$, so the remainder is $\\boxed{6x-3}$."),
    ("(b)", "(b)", "等比：$b=a^{2}$；等差：$2b=10+a$。消去 $b$：$2a^{2}=10+a$，即 $\\boxed{2a^{2}-a-10=0}$，因式分解 $(2a-5)(a+2)=0$。故 $a=\\dfrac52$、$b=\\dfrac{25}{4}$，或 $a=-2$、$b=4$。",
     "GP: $b=a^{2}$; AP: $2b=10+a$. Eliminating $b$ gives $2a^{2}-a-10=0$, i.e. $(2a-5)(a+2)=0$. Hence $a=\\dfrac52,\\ b=\\dfrac{25}{4}$, or $a=-2,\\ b=4$."),
    ("(c)", "(c)", "$\\dfrac{x^{2}-3}{(x+2)(x-2)}=\\dfrac{(x^{2}-4)+1}{(x+2)(x-2)}=1+\\dfrac{1}{(x+2)(x-2)}$，而 $\\dfrac{1}{(x+2)(x-2)}=\\dfrac14\\left(\\dfrac{1}{x-2}-\\dfrac{1}{x+2}\\right)$。故 $\\boxed{1+\\dfrac{1}{4(x-2)}-\\dfrac{1}{4(x+2)}}$。",
     "$\\dfrac{x^{2}-3}{(x+2)(x-2)}=1+\\dfrac{1}{(x+2)(x-2)}$ and $\\dfrac{1}{(x+2)(x-2)}=\\dfrac14\\left(\\dfrac1{x-2}-\\dfrac1{x+2}\\right)$, so the answer is $\\boxed{1+\\dfrac{1}{4(x-2)}-\\dfrac{1}{4(x+2)}}$.")],
   parts=[P("(a)", "3%", "如果多项式 $f(x)$ 除以 $(x+1)(x-2)$ 的余式是 $4x+1$，且 $f(1)=3$，求 $f(x)$ 除以 $(x-1)(x-2)$ 的余式。",
            "If the remainder when a polynomial $f(x)$ is divided by $(x+1)(x-2)$ is $4x+1$, and $f(1)=3$, find the remainder when $f(x)$ is divided by $(x-1)(x-2)$."),
         P("(b)", "3%", "设一等比数列的首三项为 $1,a,b$，且 $10,b,a$ 为一等差数列的首三项，试证明 $2a^{2}-a-10=0$；据此，或用其他方法，求 $a$ 与 $b$ 的值。",
            "The first three terms of a geometric progression are $1,a,b$, and $10,b,a$ are the first three terms of an arithmetic progression. Show that $2a^{2}-a-10=0$; hence (or otherwise) find $a$ and $b$."),
         P("(c)", "4%", "化 $\\dfrac{x^{2}-3}{(x+2)(x-2)}$ 为部分分式。",
            "Express $\\dfrac{x^{2}-3}{(x+2)(x-2)}$ in partial fractions.")])

lq(27, "7", 3, "p2yi7", "10%", "inequality-binomial-roots", "不等式、二项式与根的恒等式",
   "Inequalities, binomial expansion and root identities",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 移项通分，分子因式分解成 $(x-2)(x-3)$，再在数轴上定号，注意 $x\\ne0,1$。(b) 比较 $x$ 与 $x^{2}$ 的系数。(c) 用 $\\beta^{2}=3\\beta-4$ 一路降次，把 $\\alpha^{3}+\\beta^{3}$ 弄成 $5(\\alpha+\\beta)-24$。",
   "(a) Combine into one fraction, factor the numerator as $(x-2)(x-3)$ and use a sign chart; note $x\\ne0,1$. (b) Compare coefficients of $x$ and $x^{2}$. (c) Reduce powers with $\\beta^{2}=3\\beta-4$.",
   [("(a)", "(a)", "$\\dfrac{x+1}{x-1}-\\dfrac6x=\\dfrac{x^{2}-5x+6}{x(x-1)}=\\dfrac{(x-2)(x-3)}{x(x-1)}\\le0$。临界点 $0,1,2,3$，定号得 $\\boxed{0<x<1\\ \\text{或}\\ 2\\le x\\le3}$。",
     "The difference equals $\\dfrac{(x-2)(x-3)}{x(x-1)}\\le0$. With critical points $0,1,2,3$ the solution is $\\boxed{0<x<1\\ \\text{or}\\ 2\\le x\\le3}$."),
    ("(b)", "(b)", "$x$ 项系数 $5p=10\\Rightarrow p=2$；$x^{2}$ 项系数 $C_{2}^{5}p^{2}=10\\times4=40=q$。故 $p+q=\\boxed{42}$。",
     "$5p=10$ gives $p=2$; the $x^{2}$ coefficient is $C_{2}^{5}p^{2}=40=q$, so $p+q=\\boxed{42}$."),
    ("(c)", "(c)", "$\\beta^{2}=3\\beta-4$，故 $\\beta^{3}=\\beta\\left(3\\beta-4\\right)=3\\beta^{2}-4\\beta=3\\left(3\\beta-4\\right)-4\\beta=5\\beta-12$。同理 $\\alpha^{3}=5\\alpha-12$。相加：$\\alpha^{3}+\\beta^{3}=5(\\alpha+\\beta)-24=5(3)-24=\\boxed{-9}$。",
     "$\\beta^{2}=3\\beta-4$ gives $\\beta^{3}=5\\beta-12$, and likewise for $\\alpha$. Adding, $\\alpha^{3}+\\beta^{3}=5(\\alpha+\\beta)-24=15-24=\\boxed{-9}$.")],
   parts=[P("(a)", "3%", "解不等式 $\\dfrac{x+1}{x-1}\\le\\dfrac6x$。", "Solve the inequality $\\dfrac{x+1}{x-1}\\le\\dfrac6x$."),
         P("(b)", "3%", "若 $(1+px)^{5}=1+10x+qx^{2}+\\cdots$，求 $p+q$ 的值。",
            "If $(1+px)^{5}=1+10x+qx^{2}+\\cdots$, find $p+q$."),
         P("(c)", "4%", "若方程式 $x^{2}-3x+4=0$ 的两根为 $\\alpha$ 及 $\\beta$，试证明 $\\beta^{2}=3\\beta-4$ 及 $\\beta^{3}=5\\beta-12$。据此，或用其他方法，求 $\\alpha^{3}+\\beta^{3}$ 的值。",
            "If $\\alpha$ and $\\beta$ are the roots of $x^{2}-3x+4=0$, show that $\\beta^{2}=3\\beta-4$ and $\\beta^{3}=5\\beta-12$; hence (or otherwise) find $\\alpha^{3}+\\beta^{3}$.")])

lq(28, "8", 3, "p2yi7", "7%", "trig-identities", "三角恒等式与合成",
   "Trigonometric identities and harmonic form",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 把 $\\sin^{4}\\theta+\\cos^{4}\\theta$ 看成 $\\left(\\sin^{2}+\\cos^{2}\\right)^{2}-2\\sin^{2}\\cos^{2}$，再用 $\\sin2\\theta=2\\sin\\theta\\cos\\theta$。(b) 比较系数得 $R=5$、$\\cos\\alpha=\\dfrac45$、$\\sin\\alpha=\\dfrac35$。",
   "(a) Regard $\\sin^{4}\\theta+\\cos^{4}\\theta$ as $\\left(\\sin^{2}+\\cos^{2}\\right)^{2}-2\\sin^{2}\\cos^{2}$, then use $\\sin2\\theta=2\\sin\\theta\\cos\\theta$. (b) Compare coefficients: $R=5$, $\\cos\\alpha=\\dfrac45$, $\\sin\\alpha=\\dfrac35$.",
   [("(a) 证明", "(a) Proof", "$\\sin^{4}\\theta+\\cos^{4}\\theta=1-2\\sin^{2}\\theta\\cos^{2}\\theta=1-\\dfrac12\\sin^{2}2\\theta$。由 $\\tan2\\theta=\\dfrac34$ 得 $\\sin^{2}2\\theta=\\dfrac{9}{25}$，故原式 $=1-\\dfrac{9}{50}=\\boxed{\\dfrac{41}{50}}$。",
     "$\\sin^{4}\\theta+\\cos^{4}\\theta=1-\\dfrac12\\sin^{2}2\\theta$. From $\\tan2\\theta=\\dfrac34$, $\\sin^{2}2\\theta=\\dfrac{9}{25}$, so the value is $1-\\dfrac9{50}=\\boxed{\\dfrac{41}{50}}$."),
    ("(b) 求 R、α", "(b) R and α", "$R\\cos\\alpha=4$、$R\\sin\\alpha=3$，故 $R=\\sqrt{4^{2}+3^{2}}=5$，$\\tan\\alpha=\\dfrac34$，$\\alpha\\approx36^{\\circ}52'$。",
     "$R\\cos\\alpha=4$, $R\\sin\\alpha=3$, so $R=5$ and $\\tan\\alpha=\\dfrac34$, i.e. $\\alpha\\approx36^{\\circ}52'$."),
    ("(b) 解方程式", "(b) Solve", "$5\\cos\\left(\\theta+36^{\\circ}52'\\right)=5\\Rightarrow\\cos\\left(\\theta+36^{\\circ}52'\\right)=1$，在 $0^{\\circ}<\\theta<360^{\\circ}$ 内 $\\theta=360^{\\circ}-36^{\\circ}52'=\\boxed{323^{\\circ}8'}$。",
     "$\\cos\\left(\\theta+36^{\\circ}52'\\right)=1$, so $\\theta=360^{\\circ}-36^{\\circ}52'=\\boxed{323^{\\circ}8'}$ in the given range.")],
   parts=[P("(a)", "4%", "证明 $\\sin^{4}\\theta+\\cos^{4}\\theta=1-\\dfrac12\\sin^{2}2\\theta$。据此，若 $\\tan2\\theta=\\dfrac34$，不许用计算机，求 $\\sin^{4}\\theta+\\cos^{4}\\theta$ 的值。",
            "Show that $\\sin^{4}\\theta+\\cos^{4}\\theta=1-\\dfrac12\\sin^{2}2\\theta$. Hence, without a calculator, find $\\sin^{4}\\theta+\\cos^{4}\\theta$ given $\\tan2\\theta=\\dfrac34$."),
         P("(b)", "3%", "设 $4\\cos\\theta-3\\sin\\theta=R\\cos(\\theta+\\alpha)$，求 $R$ 及 $\\alpha$ 的值。据此或其他方法，解 $4\\cos\\theta-3\\sin\\theta=5$，式中 $0^{\\circ}<\\theta<360^{\\circ}$。",
            "Write $4\\cos\\theta-3\\sin\\theta=R\\cos(\\theta+\\alpha)$ and find $R$ and $\\alpha$. Hence (or otherwise) solve $4\\cos\\theta-3\\sin\\theta=5$ for $0^{\\circ}<\\theta<360^{\\circ}$.")])

lq(29, "9", 3, "p2yi7", "10%", "coordinate-geometry-circle", "解析几何：中垂线与圆",
   "Coordinate geometry: perpendicular bisector and circle",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 中垂线的斜率是 $AC$ 斜率的负倒数，且过 $AC$ 的中点 $M$；$B$ 落在 $x$ 轴上（见图 1），代入 $x$ 轴即得 $B$；再用 $2BD=7BM$ 求 $D$。(b) 圆心在 $y=0$ 上（弦 $y$ 轴方向的垂直平分线），设圆心 $(h,0)$，用相切条件与过点条件等式。",
   "(a) The perpendicular bisector has slope $-1/m_{AC}$ and passes through the midpoint $M$; $B$ lies on the $x$-axis (see Figure 1); then use $2BD=7BM$ for $D$. (b) Put the centre at $(h,0)$ and equate the radius to the distance to the line $x=2$.",
   [("(a)(i)", "(a)(i)", "$M\\left(\\dfrac72,2\\right)$，$k_{AC}=\\dfrac{3-1}{1-6}=-\\dfrac25$，故 $BD$ 斜率 $\\dfrac52$：$y-2=\\dfrac52\\left(x-\\dfrac72\\right)$，即 $\\boxed{10x-4y-27=0}$。",
     "$M\\left(\\dfrac72,2\\right)$, $k_{AC}=-\\dfrac25$, so $BD$ has slope $\\dfrac52$ and the line is $\\boxed{10x-4y-27=0}$."),
    ("(a)(ii)", "(a)(ii)", "$B$ 在 $x$ 轴上，令 $y=0$：$10x=27\\Rightarrow x=\\dfrac{27}{10}$，故 $\\boxed{B\\left(\\dfrac{27}{10},0\\right)}$。",
     "$B$ is on the $x$-axis, so $10x=27$ and $\\boxed{B\\left(\\dfrac{27}{10},0\\right)}$."),
    ("(a)(iii)", "(a)(iii)", "$BM=\\sqrt{\\left(\\dfrac45\\right)^{2}+2^{2}}=\\dfrac{2\\sqrt{29}}{5}$，而 $2BD=7BM\\Rightarrow MD=\\dfrac52BM=\\sqrt{29}$。$\\vec{BM}$ 的单位向量为 $\\left(\\dfrac{2}{\\sqrt{29}},\\dfrac{5}{\\sqrt{29}}\\right)$，故 $D=\\left(\\dfrac72,2\\right)+\\sqrt{29}\\left(\\dfrac{2}{\\sqrt{29}},\\dfrac{5}{\\sqrt{29}}\\right)=\\boxed{\\left(\\dfrac{11}{2},7\\right)}$。",
     "$BM=\\dfrac{2\\sqrt{29}}{5}$ and $2BD=7BM$ give $MD=\\sqrt{29}$. The unit vector of $\\vec{BM}$ is $\\left(\\dfrac2{\\sqrt{29}},\\dfrac5{\\sqrt{29}}\\right)$, so $D=\\left(\\dfrac72,2\\right)+(2,5)=\\boxed{\\left(\\dfrac{11}{2},7\\right)}$."),
    ("(b)", "(b)", "圆过 $(1,1)$、$(1,-1)$，故圆心在 $y=0$ 上，设为 $(h,0)$；与 $x=2$ 相切得 $r=|h-2|$，又 $r^{2}=(h-1)^{2}+1$。故 $(h-2)^{2}=(h-1)^{2}+1\\Rightarrow h=1$，$r=1$，圆为 $\\boxed{(x-1)^{2}+y^{2}=1}$。",
     "The centre is $(h,0)$; tangency to $x=2$ gives $r=|h-2|$ and passing through $(1,1)$ gives $r^{2}=(h-1)^{2}+1$. Hence $h=1$, $r=1$ and the circle is $\\boxed{(x-1)^{2}+y^{2}=1}$.")],
   parts=[P("(a)", "6%", "图 1 所示 $ABCD$ 为四边形，其中顶点 $A$ 及 $C$ 各为 $(6,1)$ 和 $(1,3)$。若直线 $BD$ 为直线 $AC$ 的中垂线，且 $2BD=7BM$（$M$ 为 $AC$ 的中点），求 (i) 直线 $BD$ 的方程式；(ii) 点 $B$ 的坐标；(iii) 点 $D$ 的坐标。",
            "In Figure 1, $ABCD$ is a quadrilateral with vertices $A(6,1)$ and $C(1,3)$. The line $BD$ is the perpendicular bisector of $AC$ and $2BD=7BM$, where $M$ is the midpoint of $AC$. Find (i) the equation of $BD$; (ii) the coordinates of $B$; (iii) the coordinates of $D$."),
         P("(b)", "4%", "一圆通过点 $(1,1)$ 和 $(1,-1)$，并且与直线 $x-2=0$ 相切，求此圆的方程式。",
            "A circle passes through $(1,1)$ and $(1,-1)$ and is tangent to the line $x-2=0$. Find its equation.")],
   fig={"src": "fig-q9.svg", "alt": "图 1：四边形 ABCD，BD 垂直平分 AC 于 M",
        "caption": "题图：四边形 $ABCD$，$A(6,1)$、$C(1,3)$，$BD$ 为 $AC$ 的中垂线，$M$ 为 $AC$ 中点，$B$ 落在 $x$ 轴上。"})

lq(30, "10", 3, "p2yi7", "10%", "differentiation-integration", "近似值与旋转体体积",
   "Approximation and volume of revolution",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 把 $\\dfrac{1}{\\sqrt x}$ 写成 $x^{-1/2}$ 求导，再用 $f(a+\\Delta x)\\approx f(a)+f'(a)\\Delta x$，取 $a=64$、$\\Delta x=-0.1$。(b) 绕 $y$ 轴转，用水平薄片：$\\int\\pi\\left(x_{\\text{外}}^{2}-x_{\\text{内}}^{2}\\right)dy$，实际转了 $180^{\\circ}$，所以只要全旋转体积的一半。",
   "(a) Write $\\dfrac1{\\sqrt x}=x^{-1/2}$ and use $f(a+\\Delta x)\\approx f(a)+f'(a)\\Delta x$ with $a=64$, $\\Delta x=-0.1$. (b) Rotating about the $y$-axis: $\\int\\pi\\left(x_{\\text{outer}}^{2}-x_{\\text{inner}}^{2}\\right)dy$, then halve it for $180^{\\circ}$.",
   [("(a) 导数", "(a) Derivative", "$\\dfrac{dy}{dx}=-\\dfrac12x^{-3/2}$，$x=64$ 时为 $-\\dfrac12\\cdot\\dfrac1{512}=-\\dfrac1{1024}$。",
     "$\\dfrac{dy}{dx}=-\\dfrac12x^{-3/2}$, equal to $-\\dfrac1{1024}$ at $x=64$."),
    ("(a) 近似", "(a) Approximate", "$\\dfrac1{\\sqrt{63.9}}\\approx\\dfrac18+\\left(-\\dfrac1{1024}\\right)(-0.1)=\\dfrac18+\\dfrac1{10240}=\\boxed{\\dfrac{1281}{10240}}$。",
     "$\\dfrac1{\\sqrt{63.9}}\\approx\\dfrac18+\\dfrac1{10240}=\\boxed{\\dfrac{1281}{10240}}$."),
    ("(b) 面积", "(b) Area", "$y^{2}=x$ 与 $y=x$ 交于 $(0,0)$、$(1,1)$，在 $0<x<1$ 上曲线 $y=\\sqrt x$ 在上：$\\displaystyle\\int_{0}^{1}\\left(\\sqrt x-x\\right)dx=\\dfrac23-\\dfrac12=\\boxed{\\dfrac16}$。",
     "The curve and line meet at $(0,0)$ and $(1,1)$; the area is $\\displaystyle\\int_{0}^{1}\\left(\\sqrt x-x\\right)dx=\\boxed{\\dfrac16}$."),
    ("(b) 体积", "(b) Volume", "绕 $y$ 轴：外半径 $x=y$、内半径 $x=y^{2}$，全旋 $V=\\pi\\displaystyle\\int_{0}^{1}\\left(y^{2}-y^{4}\\right)dy=\\dfrac{2\\pi}{15}$；转 $180^{\\circ}$ 取半，得 $\\boxed{\\dfrac{\\pi}{15}}$。",
     "About the $y$-axis: $V=\\pi\\displaystyle\\int_{0}^{1}\\left(y^{2}-y^{4}\\right)dy=\\dfrac{2\\pi}{15}$ for a full turn, so a half turn gives $\\boxed{\\dfrac{\\pi}{15}}$.")],
   parts=[P("(a)", "5%", "若 $y=\\dfrac{1}{\\sqrt x}$，求当 $x=64$ 时 $\\dfrac{dy}{dx}$ 的值。据此，求 $\\dfrac{1}{\\sqrt{63.9}}$ 的近似值（答案以分数表示）。",
            "If $y=\\dfrac1{\\sqrt x}$, find $\\dfrac{dy}{dx}$ at $x=64$; hence find an approximate value of $\\dfrac1{\\sqrt{63.9}}$ as a fraction."),
         P("(b)", "5%", "图 2 所示为由曲线 $y^{2}=x$ 及直线 $y=x$ 所围成的面积。求阴影部分面积绕 $y$ 轴旋转 $180^{\\circ}$ 所形成的立体体积。",
            "Figure 2 shows the region bounded by the curve $y^{2}=x$ and the line $y=x$. Find the volume of the solid formed when the shaded region is rotated through $180^{\\circ}$ about the $y$-axis.")],
   fig={"src": "fig-q10.svg", "alt": "图 2：y²=x 与 y=x 所围的阴影区域",
        "caption": "题图：曲线 $y^{2}=x$（即 $x=y^{2}$）与直线 $y=x$ 交于 $O(0,0)$ 与 $(1,1)$，阴影为两者所围区域。"},
   issue="卷面上曲线印作 $y^{2}=x$，有人手写改为 $y^{2}=4x$。此处照原卷以 $y^{2}=x$ 计算（若改为 $4x$，则面积为 $\\dfrac83$、体积为 $\\dfrac{64\\pi}{15}$）。")

lq(31, "11", 4, "p2yi7", "10%", "statistics-probability-counting", "统计、概率与排列组合",
   "Statistics, probability and counting",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 用组中值 $44.5,54.5,\\dots,94.5$ 算平均数，中位数用累加次数定位到 $70-79$ 组。(b) 恰有两人通过 $=$ 三种情形相加。(c) 按末位分类：末位为 $0$ 与末位为其它偶数，注意首位不能是 $9$、数字不可重复。",
   "(a) Use class midpoints; locate the median class by cumulative frequency. (b) Add the three ways exactly two pass. (c) Split by the last digit ($0$ vs other even digits), with no repeated digits and first digit from $4$ to $8$.",
   [("(a) 中位数", "(a) Median", "累加次数 $3,9,16,24,33,40$，第 $20$ 个落在 $70-79$：$69.5+\\dfrac{20-16}{8}\\times10=\\boxed{74.5\\text{ kg}}$。",
     "Cumulative frequencies $3,9,16,24,33,40$; the $20$th value lies in $70-79$: $69.5+\\dfrac{4}{8}\\times10=\\boxed{74.5\\text{ kg}}$."),
    ("(a) 标准差", "(a) Standard deviation", "$\\bar x=73.25$，$\\sum f(x-\\bar x)^{2}=9437.5$，方差 $=\\dfrac{9437.5}{40}=235.9375$，标准差 $\\approx\\boxed{15.36\\text{ kg}}$。",
     "$\\bar x=73.25$, $\\sum f(x-\\bar x)^{2}=9437.5$, variance $=235.9375$, so the standard deviation is $\\boxed{15.36\\text{ kg}}$."),
    ("(b)", "(b)", "$\\dfrac38\\cdot\\dfrac12\\cdot\\dfrac14+\\dfrac38\\cdot\\dfrac12\\cdot\\dfrac34+\\dfrac58\\cdot\\dfrac12\\cdot\\dfrac34=\\dfrac{3+9+15}{64}=\\boxed{\\dfrac{27}{64}}$。",
     "$\\dfrac38\\cdot\\dfrac12\\cdot\\dfrac14+\\dfrac38\\cdot\\dfrac12\\cdot\\dfrac34+\\dfrac58\\cdot\\dfrac12\\cdot\\dfrac34=\\boxed{\\dfrac{27}{64}}$."),
    ("(c)", "(c)", "末位 $0$：首位 $5$ 选，中间两位 $8\\times7$，共 $5\\times56=280$。末位 $2$：首位 $5$ 选，共 $280$。末位 $4,6,8$：首位各剩 $4$ 选，共 $3\\times4\\times56=672$。合计 $280+280+672=\\boxed{1232}$。",
     "Last digit $0$: $5\\times56=280$; last digit $2$: $280$; last digits $4,6,8$: $3\\times4\\times56=672$. Total $\\boxed{1232}$.")],
   parts=[P("(a)", "5%", "表 1 所示是某所学校 $40$ 位学生体重的分布情况。试求学生体重的（答案准确至小数两位）(i) 中位数；(ii) 标准差。",
            "Table 1 shows the weights of $40$ students. Find (i) the median; (ii) the standard deviation (answers to 2 decimal places)."),
         P("(b)", "2%", "甲、乙、丙三名高中生参加一次数学考试，他们通过考试的概率分别是 $\\dfrac38$、$\\dfrac12$、$\\dfrac34$，试求恰有两名学生通过考试的概率。",
            "Three students A, B and C sit a test with passing probabilities $\\dfrac38$, $\\dfrac12$ and $\\dfrac34$. Find the probability that exactly two of them pass."),
         P("(c)", "3%", "在 $4000$ 和 $9000$ 之间，共有多少个不重复的偶数？",
            "How many even numbers with no repeated digits lie between $4000$ and $9000$?")],
   table={"head": [{"zh": "体重 (kg)", "en": "Weight (kg)"}, "40 – 49", "50 – 59", "60 – 69", "70 – 79", "80 – 89", "90 – 99"],
          "rows": [[{"zh": "人数", "en": "Frequency"}, "3", "6", "7", "8", "9", "7"]]})

lq(32, "12", 4, "p2yi7", "10%", "differentiation-integration", "求导与相关变率",
   "Differentiation and rates of change",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 用乘积法则求导，整理后会得到分母为 $2\\sqrt{3x+1}$ 的形式；积分时注意 $18x+4=2(9x+2)$，正好凑成 $2y'$。(b) 顶点角 $45^{\\circ}$ 表示 $\\tan45^{\\circ}=\\dfrac rh=1$，即 $r=h$，把 $V$ 化成只含 $h$ 的函数再对 $t$ 求导。",
   "(a) Differentiate by the product rule and tidy up; in the integral note $18x+4=2(9x+2)$. (b) A semi-vertical angle of $45^{\\circ}$ gives $r=h$, so write $V$ in terms of $h$ and differentiate with respect to $t$.",
   [("(a) 证明", "(a) Proof", "$\\dfrac{dy}{dx}=\\sqrt{3x+1}+\\dfrac{3x}{2\\sqrt{3x+1}}=\\dfrac{2(3x+1)+3x}{2\\sqrt{3x+1}}=\\dfrac{9x+2}{2\\sqrt{3x+1}}$。",
     "$\\dfrac{dy}{dx}=\\sqrt{3x+1}+\\dfrac{3x}{2\\sqrt{3x+1}}=\\dfrac{9x+2}{2\\sqrt{3x+1}}$."),
    ("(a) 积分", "(a) Integral", "$\\displaystyle\\int_{1}^{5}\\dfrac{18x+4}{\\sqrt{3x+1}}dx=2\\int_{1}^{5}\\dfrac{9x+2}{\\sqrt{3x+1}}dx=2\\left[x\\sqrt{3x+1}\\right]_{1}^{5}=2\\left(5\\cdot4-1\\cdot2\\right)=\\boxed{36}$。",
     "$\\displaystyle\\int_{1}^{5}\\dfrac{18x+4}{\\sqrt{3x+1}}dx=2\\left[x\\sqrt{3x+1}\\right]_{1}^{5}=2(20-2)=\\boxed{36}$."),
    ("(b)", "(b)", "$r=h$，故 $V=\\dfrac13\\pi h^{3}$，$\\dfrac{dV}{dt}=\\pi h^{2}\\dfrac{dh}{dt}=\\pi(25)(2)=\\boxed{50\\pi\\text{ cm}^{3}/\\text{s}}$。",
     "$r=h$, so $V=\\dfrac13\\pi h^{3}$ and $\\dfrac{dV}{dt}=\\pi h^{2}\\dfrac{dh}{dt}=\\boxed{50\\pi\\text{ cm}^{3}/\\text{s}}$.")],
   parts=[P("(a)", "5%", "已知 $y=x\\sqrt{3x+1}$，证明 $\\dfrac{dy}{dx}=\\dfrac{9x+2}{2\\sqrt{3x+1}}$。据此，或用其他方法，求 $\\displaystyle\\int_{1}^{5}\\dfrac{18x+4}{\\sqrt{3x+1}}\\,dx$ 的值。",
            "Given $y=x\\sqrt{3x+1}$, show that $\\dfrac{dy}{dx}=\\dfrac{9x+2}{2\\sqrt{3x+1}}$; hence (or otherwise) evaluate $\\displaystyle\\int_{1}^{5}\\dfrac{18x+4}{\\sqrt{3x+1}}\\,dx$."),
         P("(b)", "5%", "图 3 所示，将水倒入一圆锥形容器中，已知水的升高率是每秒 $2\\text{ cm}$，试求当水深 $h$ 为 $5\\text{ cm}$ 时，其体积的变率。（体积公式：$V=\\dfrac13\\pi r^{2}h$）",
            "Water is poured into a conical vessel at a constant rate; the water level rises at $2\\text{ cm/s}$. Find the rate of change of the volume when the depth is $h=5\\text{ cm}$. (Volume: $V=\\dfrac13\\pi r^{2}h$)")],
   fig={"src": "fig-q12.svg", "alt": "图 3：圆锥形容器，半顶角 45°，水深 h，水面半径 r",
        "caption": "题图：倒置的圆锥形容器，半顶角 $45^{\\circ}$，水深 $h$，水面半径 $r$。"})

data = {
    "paper": "2023-jitsin",
    "section": "",
    "note": "2023 年度大山脚日新独立中学高三毕业考 · 高级数学 · 试卷一（20 题选择题）与试卷二（甲组 5 题必答 20%，乙组 7 题选答 4 题 40%）。原卷为中文命题，英文为本站翻译。",
    "questions": Q,
}
out = os.path.join(ROOT, "data", "questions-2023-jitsin.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(Q), "questions")