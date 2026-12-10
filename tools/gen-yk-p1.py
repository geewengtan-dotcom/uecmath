# -*- coding: utf-8 -*-
"""2023 霹雳育才 毕业考：试卷一 Q1–Q20"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chpre_lib import mcq, dump

QS = []

QS.append(mcq(
    1, 1, "matrix-transpose", "矩阵与转置", "Matrices and transpose",
    r"If the matrix $A=\begin{pmatrix}1&2&2\\ 2&1&-2\\ a&2&b\end{pmatrix}$ satisfies $AA^{T}=9I$, where $A^{T}$ is the transpose of $A$ and $I$ is the identity matrix, then $(a,b)=$ ?",
    r"若矩阵 $A=\begin{pmatrix}1&2&2\\ 2&1&-2\\ a&2&b\end{pmatrix}$，且 $AA^{T}=9I$，其中 $A^{T}$ 为转置矩阵，$I$ 为单位矩阵，则 $(a,b)=$ ?",
    [r"$(2,1)$", r"$(-2,-1)$", r"$(2,-1)$", r"$(-2,1)$"], 1,
    r"$AA^{T}=9I$ 逐格比对：第 3 个对角元给 $a^{2}+b^{2}+4=9$；两个非对角元给两条一次式，联立即可。",
    r"Compare entries of $AA^{T}$ with $9I$: the third diagonal entry gives $a^{2}+b^{2}+4=9$, and the two off-diagonal entries give two linear equations; solve them together.",
    [
        ("对角元", "Diagonal entries",
         r"$AA^{T}$ 的对角元是各行的平方和。第 1 行：$1+4+4=9$ ✓；第 2 行：$4+1+4=9$ ✓；第 3 行：$a^{2}+4+b^{2}$，故 $a^{2}+b^{2}+4=9$，即 $a^{2}+b^{2}=5$。",
         r"The diagonal entries of $AA^{T}$ are the sums of squares of the rows: row 1 gives $1+4+4=9$ ✓, row 2 gives $4+1+4=9$ ✓, row 3 gives $a^{2}+4+b^{2}$, so $a^{2}+b^{2}+4=9$, i.e. $a^{2}+b^{2}=5$."),
        ("非对角元", "Off-diagonal entries",
         r"$(1,3)$ 元：$1\cdot a+2\cdot2+2\cdot b=a+2b+4=0$。$(2,3)$ 元：$2a+1\cdot2+(-2)\cdot b=2a-2b+2=0$，即 $a-b=-1$。",
         r"The $(1,3)$ entry is $1\cdot a+2\cdot2+2\cdot b=a+2b+4=0$. The $(2,3)$ entry is $2a+1\cdot2+(-2)\cdot b=2a-2b+2=0$, i.e. $a-b=-1$."),
        ("联立求解", "Solve",
         r"由 $a=b-1$ 代入 $a+2b=-4$：$3b-1=-4$，$b=-1$，$a=-2$。检验 $a^{2}+b^{2}=4+1=5$ ✓。所以 $(a,b)=(-2,-1)$，选 B。",
         r"Substituting $a=b-1$ into $a+2b=-4$ gives $3b-1=-4$, so $b=-1$ and $a=-2$. Check: $a^{2}+b^{2}=4+1=5$ ✓. Hence $(a,b)=(-2,-1)$, option B."),
    ]))

QS.append(mcq(
    2, 1, "series-product", "无穷级数（乘项）", "Infinite product",
    r"Find the value of $2^{\frac14}\times 4^{\frac{1}{16}}\times 8^{\frac{1}{48}}\times 16^{\frac{1}{128}}\times\cdots$ up to infinitely many terms.",
    r"求 $2^{\frac14}\times 4^{\frac{1}{16}}\times 8^{\frac{1}{48}}\times 16^{\frac{1}{128}}\times\cdots$ 至无穷项之值。",
    [r"$2^{\frac12}$", r"$2^{\frac14}$", r"$1$", r"$2$"], 0,
    r"每项都化成以 2 为底：第 $n$ 项是 $(2^{n})^{\frac{1}{n\cdot 2^{n+1}}}=2^{\frac{1}{2^{n+1}}}$，指数成等比，加起来即可。",
    r"Write every factor with base 2: the $n$th factor is $(2^{n})^{\frac{1}{n\cdot 2^{n+1}}}=2^{\frac{1}{2^{n+1}}}$. The exponents form a geometric series, so just add them.",
    [
        ("统一底数", "One base",
         r"第 $n$ 项为 $(2^{n})^{\frac{1}{n\cdot 2^{n+1}}}$：这里 $1,\,16,\,48,\,128$ 依次是 $n\cdot 2^{n+1}$（$n=1,2,3,4$）。所以第 $n$ 项 $=2^{\frac{n}{n\cdot 2^{n+1}}}=2^{\frac{1}{2^{n+1}}}$。",
         r"The $n$th factor is $(2^{n})^{\frac{1}{n\cdot 2^{n+1}}}$, since $1,\,16,\,48,\,128$ are $n\cdot 2^{n+1}$ for $n=1,2,3,4$. Hence it equals $2^{\frac{n}{n\cdot 2^{n+1}}}=2^{\frac{1}{2^{n+1}}}$."),
        ("指数相加", "Add the exponents",
         r"乘积的指数 $=\displaystyle\sum_{n=1}^{\infty}\frac{1}{2^{n+1}}=\frac{1}{4}+\frac{1}{8}+\frac{1}{16}+\cdots=\frac{\frac14}{1-\frac12}=\frac12$。",
         r"The exponent of the product is $\displaystyle\sum_{n=1}^{\infty}\frac{1}{2^{n+1}}=\frac{1}{4}+\frac{1}{8}+\frac{1}{16}+\cdots=\frac{\frac14}{1-\frac12}=\frac12$."),
        ("结果", "Answer",
         r"乘积 $=2^{\frac12}=\sqrt2$，选 A。（检验前两项：$2^{\frac14}\cdot4^{\frac{1}{16}}=2^{0.25+0.125}=2^{0.375}$，与公式一致。）",
         r"Product $=2^{\frac12}=\sqrt2$, option A. (Check the first two factors: $2^{\frac14}\cdot4^{\frac{1}{16}}=2^{0.25+0.125}=2^{0.375}$, as the formula predicts.)"),
    ]))

QS.append(mcq(
    3, 1, "quadratic-roots", "一元二次方程的根", "Roots of a quadratic equation",
    r"The two roots of $7x^{2}-3x-2=0$ are $\alpha$ and $\beta$. Find the value of $\dfrac{\alpha}{1-\alpha}+\dfrac{\beta}{1-\beta}$.",
    r"方程式 $7x^{2}-3x-2=0$ 的两根为 $\alpha$ 及 $\beta$，求 $\dfrac{\alpha}{1-\alpha}+\dfrac{\beta}{1-\beta}$ 的值。",
    [r"$\dfrac32$", r"$\dfrac{1}{24}$", r"$\dfrac38$", r"$\dfrac72$"], 3,
    r"先用韦达定理拿 $\alpha+\beta=\frac37$、$\alpha\beta=-\frac27$，再把所求通分成「只含和与积」的形式。",
    r"Use Vieta to get $\alpha+\beta=\frac37$ and $\alpha\beta=-\frac27$, then put the expression over a common denominator so that only the sum and product appear.",
    [
        ("韦达定理", "Vieta",
         r"$\alpha+\beta=\dfrac{3}{7}$，$\alpha\beta=-\dfrac{2}{7}$。",
         r"$\alpha+\beta=\dfrac{3}{7}$ and $\alpha\beta=-\dfrac{2}{7}$."),
        ("通分", "Common denominator",
         r"原式 $=\dfrac{\alpha(1-\beta)+\beta(1-\alpha)}{(1-\alpha)(1-\beta)}=\dfrac{\alpha+\beta-2\alpha\beta}{1-(\alpha+\beta)+\alpha\beta}$。",
         r"The expression equals $\dfrac{\alpha(1-\beta)+\beta(1-\alpha)}{(1-\alpha)(1-\beta)}=\dfrac{\alpha+\beta-2\alpha\beta}{1-(\alpha+\beta)+\alpha\beta}$."),
        ("代入", "Substitute",
         r"分子 $=\dfrac37-2\left(-\dfrac27\right)=\dfrac37+\dfrac47=1$；分母 $=1-\dfrac37-\dfrac27=\dfrac27$。故原式 $=\dfrac{1}{2/7}=\dfrac72$，选 D。",
         r"Numerator $=\dfrac37-2\left(-\dfrac27\right)=\dfrac37+\dfrac47=1$; denominator $=1-\dfrac37-\dfrac27=\dfrac27$. So the value is $\dfrac{1}{2/7}=\dfrac72$, option D."),
    ]))

QS.append(mcq(
    4, 1, "composite-function", "复合函数", "Composite functions",
    r"A function $g$ is defined by $g:x\mapsto 3x-5$, and another function $f$ is such that $g\circ f:x\mapsto 3x^{2}-12x+40$. Find the value of $(f\circ g)(4)$.",
    r"一函数 $g$ 定义为 $g:x\mapsto 3x-5$，另一函数 $f$ 使得 $g\circ f:x\mapsto 3x^{2}-12x+40$，求 $(f\circ g)(4)$ 的值。",
    [r"$18$", r"$24$", r"$30$", r"$36$"], 3,
    r"由 $g(f(x))=3f(x)-5$ 反解 $f(x)$，再算 $f(g(4))$。",
    r"From $g(f(x))=3f(x)-5$ recover $f(x)$, then evaluate $f(g(4))$.",
    [
        ("先求 f", "Find f first",
         r"$g(f(x))=3f(x)-5=3x^{2}-12x+40$，所以 $f(x)=x^{2}-4x+15$。",
         r"$g(f(x))=3f(x)-5=3x^{2}-12x+40$, so $f(x)=x^{2}-4x+15$."),
        ("内层", "Inner value",
         r"$g(4)=3(4)-5=7$。",
         r"$g(4)=3(4)-5=7$."),
        ("代入", "Evaluate",
         r"$(f\circ g)(4)=f(7)=49-28+15=36$，选 D。",
         r"$(f\circ g)(4)=f(7)=49-28+15=36$, option D."),
    ]))

QS.append(mcq(
    5, 1, "binomial-theorem", "二项式定理", "Binomial theorem",
    r"It is given that the constant term in the expansion of $\left(\sqrt[3]{x}+\dfrac{1}{bx}\right)^{12}$ is $\dfrac{55}{54}$. Find the value of $b$.",
    r"已知 $\left(\sqrt[3]{x}+\dfrac{1}{bx}\right)^{12}$ 展开式中的常数项为 $\dfrac{55}{54}$，求 $b$ 的值。",
    [r"$6$", r"$5$", r"$4$", r"$3$"], 0,
    r"写出通项 $\binom{12}{k}x^{\frac{12-k}{3}-k}b^{-k}$，令 $x$ 的指数为 $0$ 定出 $k$，再与 $\frac{55}{54}$ 比较。",
    r"Write the general term $\binom{12}{k}x^{\frac{12-k}{3}-k}b^{-k}$, set the exponent of $x$ to $0$ to fix $k$, then compare with $\frac{55}{54}$.",
    [
        ("通项", "General term",
         r"$T_{k+1}=\dbinom{12}{k}\left(x^{\frac13}\right)^{12-k}\left(\dfrac{1}{bx}\right)^{k}=\dbinom{12}{k}b^{-k}x^{\frac{12-k}{3}-k}$。",
         r"$T_{k+1}=\dbinom{12}{k}\left(x^{\frac13}\right)^{12-k}\left(\dfrac{1}{bx}\right)^{k}=\dbinom{12}{k}b^{-k}x^{\frac{12-k}{3}-k}$."),
        ("定 k", "Find k",
         r"常数项要 $\dfrac{12-k}{3}-k=0$，即 $12-k=3k$，$k=3$。",
         r"The constant term needs $\dfrac{12-k}{3}-k=0$, i.e. $12-k=3k$, so $k=3$."),
        ("比较系数", "Compare",
         r"常数项 $=\dbinom{12}{3}b^{-3}=\dfrac{220}{b^{3}}=\dfrac{55}{54}$，得 $b^{3}=220\times\dfrac{54}{55}=216$，$b=6$，选 A。",
         r"The constant term is $\dbinom{12}{3}b^{-3}=\dfrac{220}{b^{3}}=\dfrac{55}{54}$, so $b^{3}=220\times\dfrac{54}{55}=216$ and $b=6$, option A."),
    ]))

QS.append(mcq(
    6, 1, "log-function", "对数函数求值", "Evaluating from a logarithmic relation",
    r"It is given that $f(x^{3})=2\log_{3}x$. Find the value of $f(81)$.",
    r"已知 $f(x^{3})=2\log_{3}x$，求 $f(81)$ 的值。",
    [r"$4$", r"$\dfrac83$", r"$\dfrac43$", r"$\dfrac13$"], 1,
    r"令 $x^{3}=81$，先求 $x$，再代回右边。",
    r"Put $x^{3}=81$, find $x$, then substitute into the right-hand side.",
    [
        ("令变元", "Set the variable",
         r"要 $f(81)$，令 $x^{3}=81=3^{4}$，则 $x=3^{\frac43}$。",
         r"For $f(81)$, take $x^{3}=81=3^{4}$, so $x=3^{\frac43}$."),
        ("代回", "Substitute",
         r"$f(81)=2\log_{3}3^{\frac43}=2\times\dfrac43=\dfrac83$，选 B。",
         r"$f(81)=2\log_{3}3^{\frac43}=2\times\dfrac43=\dfrac83$, option B."),
    ]))

QS.append(mcq(
    7, 1, "inequality", "高次不等式", "Polynomial inequality",
    r"Solve the inequality $\dfrac{(x-1)^{3}(x^{2}+7x-8)}{6-x}>0$.",
    r"解不等式 $\dfrac{(x-1)^{3}(x^{2}+7x-8)}{6-x}>0$。",
    [{"zh": r"$x>6$ 或 $-8<x<1$", "en": r"$x>6$ or $-8<x<1$"},
     {"zh": r"$-8<x<6$", "en": r"$-8<x<6$"},
     {"zh": r"$-8<x<1$ 或 $1<x<6$", "en": r"$-8<x<1$ or $1<x<6$"},
     {"zh": r"$x<-8$ 或 $1<x<6$", "en": r"$x<-8$ or $1<x<6$"}], 2,
    r"先因式分解：$x^{2}+7x-8=(x+8)(x-1)$，于是分子 $=(x-1)^{4}(x+8)$。偶次幂不改变符号，只需看 $(x+8)$ 与 $(6-x)$。",
    r"Factorise first: $x^{2}+7x-8=(x+8)(x-1)$, so the numerator is $(x-1)^{4}(x+8)$. An even power does not change sign, so only $(x+8)$ and $(6-x)$ matter.",
    [
        ("因式分解", "Factorise",
         r"分子 $=(x-1)^{3}(x+8)(x-1)=(x-1)^{4}(x+8)$，其中 $(x-1)^{4}\ge0$，且 $x=1$ 时分子为 $0$，不等式不成立。",
         r"The numerator is $(x-1)^{3}(x+8)(x-1)=(x-1)^{4}(x+8)$; $(x-1)^{4}\ge0$, and at $x=1$ the numerator is $0$, so the inequality fails there."),
        ("看符号", "Sign analysis",
         r"当 $x\ne1$ 时，符号由 $\dfrac{x+8}{6-x}$ 决定：分子在 $x>-8$ 时为正，分母在 $x<6$ 时为正，故 $(-8,6)$ 上为正。",
         r"For $x\ne1$ the sign is that of $\dfrac{x+8}{6-x}$: positive when $x>-8$ and $x<6$, so the expression is positive on $(-8,6)$."),
        ("剔除零点", "Remove the zero",
         r"$x=1$ 代入得 $0$，不满足 $>0$，须剔除。解集为 $-8<x<1$ 或 $1<x<6$，选 C。",
         r"At $x=1$ the expression is $0$, not $>0$, so it must be removed. The solution is $-8<x<1$ or $1<x<6$, option C."),
    ]))

QS.append(mcq(
    8, 1, "trig-equation", "三角方程解的个数", "Number of solutions of a trigonometric equation",
    r"Find the number of solutions of the equation $\tan x+\sec x=2\cos x$ in the interval $[0,2\pi)$.",
    r"求方程式 $\tan x+\sec x=2\cos x$ 在区间 $[0,2\pi)$ 的解的个数。",
    [r"$0$", r"$1$", r"$2$", r"$3$"], 2,
    r"两边乘 $\cos x$ 化为只含 $\sin x$ 的方程，解出后再用 $\cos x\ne0$ 剔除无效根。",
    r"Multiply through by $\cos x$ to get an equation in $\sin x$ only; after solving, discard the roots where $\cos x=0$.",
    [
        ("去分母", "Clear the denominator",
         r"$\cos x\ne0$。乘 $\cos x$：$\sin x+1=2\cos^{2}x=2(1-\sin^{2}x)$。",
         r"Here $\cos x\ne0$. Multiplying by $\cos x$: $\sin x+1=2\cos^{2}x=2(1-\sin^{2}x)$."),
        ("解二次", "Quadratic",
         r"$2\sin^{2}x+\sin x-1=0$，$(2\sin x-1)(\sin x+1)=0$，得 $\sin x=\dfrac12$ 或 $\sin x=-1$。",
         r"$2\sin^{2}x+\sin x-1=0$, so $(2\sin x-1)(\sin x+1)=0$, giving $\sin x=\dfrac12$ or $\sin x=-1$."),
        ("筛根", "Screen the roots",
         r"$\sin x=\dfrac12$：$x=\dfrac{\pi}{6},\dfrac{5\pi}{6}$；$\sin x=-1$：$x=\dfrac{3\pi}{2}$，但此时 $\cos x=0$，原式无意义，舍去。共 $2$ 个解，选 C。",
         r"$\sin x=\dfrac12$ gives $x=\dfrac{\pi}{6},\dfrac{5\pi}{6}$; $\sin x=-1$ gives $x=\dfrac{3\pi}{2}$, but there $\cos x=0$ and the original expression is undefined, so it is rejected. Two solutions in all, option C."),
    ]))

QS.append(mcq(
    9, 2, "cosine-rule", "余弦定理", "Cosine rule",
    r"In $\triangle ABC$, the lengths of the three sides are $a$, $b$ and $c$. If $(a+b):(a+c):(b+c)=11:14:15$, find $\cos A$.",
    r"在 $\triangle ABC$ 中，其三边的长度为 $a,b,c$。若 $(a+b):(a+c):(b+c)=11:14:15$，求 $\cos A$。",
    [r"$\dfrac{25}{27}$", r"$\dfrac{23}{27}$", r"$\dfrac{20}{27}$", r"$\dfrac{16}{27}$"], 1,
    r"设三者和分别为 $11t,14t,15t$，把 $a,b,c$ 解出来（三式相加再减），再用余弦定理。",
    r"Put the three sums equal to $11t,14t,15t$, solve for $a,b,c$ (add all three, then subtract), then use the cosine rule.",
    [
        ("解出边长", "Recover the sides",
         r"设 $a+b=11t$，$a+c=14t$，$b+c=15t$。三式相加：$2(a+b+c)=40t$，$a+b+c=20t$。于是 $a=20t-15t=5t$，$b=20t-14t=6t$，$c=20t-11t=9t$。",
         r"Let $a+b=11t$, $a+c=14t$, $b+c=15t$. Adding: $2(a+b+c)=40t$, so $a+b+c=20t$. Hence $a=20t-15t=5t$, $b=20t-14t=6t$, $c=20t-11t=9t$."),
        ("余弦定理", "Cosine rule",
         r"$\cos A=\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\dfrac{36t^{2}+81t^{2}-25t^{2}}{2\cdot6t\cdot9t}=\dfrac{92}{108}$。",
         r"$\cos A=\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\dfrac{36t^{2}+81t^{2}-25t^{2}}{2\cdot6t\cdot9t}=\dfrac{92}{108}$."),
        ("化简", "Simplify",
         r"$\dfrac{92}{108}=\dfrac{23}{27}$，选 B。",
         r"$\dfrac{92}{108}=\dfrac{23}{27}$, option B."),
    ]))

QS.append(mcq(
    10, 2, "trig-roots", "三角函数的根与系数", "Roots of a trigonometric quadratic",
    r"It is given that $\cos\theta$ and $\sin\theta$ are the two roots of the equation $32x^{2}-40x+p=0$. Find the value of $p$.",
    r"若 $\cos\theta$ 及 $\sin\theta$ 为方程式 $32x^{2}-40x+p=0$ 的两根，求 $p$ 的值。",
    [r"$3$", r"$5$", r"$7$", r"$9$"], 3,
    r"韦达定理给出和与积，再用恒等式 $\sin^{2}\theta+\cos^{2}\theta=1$。",
    r"Vieta gives the sum and product; then use $\sin^{2}\theta+\cos^{2}\theta=1$.",
    [
        ("韦达定理", "Vieta",
         r"$\sin\theta+\cos\theta=\dfrac{40}{32}=\dfrac54$，$\sin\theta\cos\theta=\dfrac{p}{32}$。",
         r"$\sin\theta+\cos\theta=\dfrac{40}{32}=\dfrac54$ and $\sin\theta\cos\theta=\dfrac{p}{32}$."),
        ("平方恒等式", "Use the identity",
         r"$1=\sin^{2}\theta+\cos^{2}\theta=(\sin\theta+\cos\theta)^{2}-2\sin\theta\cos\theta=\dfrac{25}{16}-\dfrac{p}{16}$。",
         r"$1=\sin^{2}\theta+\cos^{2}\theta=(\sin\theta+\cos\theta)^{2}-2\sin\theta\cos\theta=\dfrac{25}{16}-\dfrac{p}{16}$."),
        ("解 p", "Solve for p",
         r"$\dfrac{25-p}{16}=1$，$p=9$，选 D。",
         r"$\dfrac{25-p}{16}=1$, so $p=9$, option D."),
    ]))

QS.append(mcq(
    11, 2, "sector", "扇形与弧长", "Sector and arc length",
    r"A circle of radius $2$ cm has a minor sector of area $2$ cm$^{2}$. Find the length of its major arc, in cm.",
    r"半径为 $2$ cm 的圆，其劣扇形的面积为 $2$ cm$^{2}$，求优弧的长度（以 cm 表示）。",
    [r"$2(\pi-1)$", r"$2\pi-\dfrac12$", r"$2\pi-1$", r"$2(2\pi-1)$"], 3,
    r"先用 $A=\frac12r^{2}\theta$ 求圆心角（弧度），优弧对应角为 $2\pi-\theta$。",
    r"Use $A=\frac12r^{2}\theta$ to get the angle in radians; the major arc subtends $2\pi-\theta$.",
    [
        ("求圆心角", "Find the angle",
         r"$2=\dfrac12(2)^{2}\theta=2\theta$，所以 $\theta=1$ 弧度。",
         r"$2=\dfrac12(2)^{2}\theta=2\theta$, so $\theta=1$ radian."),
        ("优弧", "Major arc",
         r"优弧对应 $2\pi-1$ 弧度，长度 $=r(2\pi-1)=2(2\pi-1)$ cm，选 D。",
         r"The major arc subtends $2\pi-1$ radians, so its length is $r(2\pi-1)=2(2\pi-1)$ cm, option D."),
        ("其他选项", "Why not the others",
         r"$2\pi-1$ 是半径 $1$ 时的情形；$2(\pi-1)$ 用的是优扇形（面积补集）的角，都会算错。",
         r"$2\pi-1$ would be the answer for radius $1$; using the major sector's angle would give $2(\pi-1)$. Both are the usual slips."),
    ]))

QS.append(mcq(
    12, 2, "distance-line", "点到直线的距离", "Distance from a point to a line",
    r"A point on the $y$-axis is at a distance of $5$ from the line $5x-12y+5=0$. Find the coordinates of the point.",
    r"若 $y$ 轴上的一点到直线 $5x-12y+5=0$ 的距离是 $5$，求该点的坐标。",
    [r"$(0,-5)$", r"$\left(0,\dfrac{35}{6}\right)$", r"$(0,-5),\left(0,\dfrac{35}{6}\right)$", r"$(0,5),\left(0,-\dfrac{35}{6}\right)$"], 2,
    r"设点为 $(0,y)$，代距离公式 $\frac{|Ax_{0}+By_{0}+C|}{\sqrt{A^{2}+B^{2}}}=5$，解绝对值方程有两个答案。",
    r"Let the point be $(0,y)$ and use $\frac{|Ax_{0}+By_{0}+C|}{\sqrt{A^{2}+B^{2}}}=5$; an absolute-value equation gives two answers.",
    [
        ("设点", "Set up",
         r"设点为 $(0,y)$。距离 $=\dfrac{|5(0)-12y+5|}{\sqrt{25+144}}=\dfrac{|5-12y|}{13}=5$。",
         r"Let the point be $(0,y)$. Then $\dfrac{|5(0)-12y+5|}{\sqrt{25+144}}=\dfrac{|5-12y|}{13}=5$."),
        ("解绝对值", "Solve",
         r"$|5-12y|=65$，所以 $5-12y=65$ 或 $5-12y=-65$，即 $y=-5$ 或 $y=\dfrac{35}{6}$。",
         r"$|5-12y|=65$, so $5-12y=65$ or $5-12y=-65$, giving $y=-5$ or $y=\dfrac{35}{6}$."),
        ("结论", "Conclusion",
         r"点为 $(0,-5)$ 及 $\left(0,\dfrac{35}{6}\right)$，选 C。",
         r"The points are $(0,-5)$ and $\left(0,\dfrac{35}{6}\right)$, option C."),
    ]))

QS.append(mcq(
    13, 2, "intercepts", "截距与中点", "Intercepts and midpoint",
    r"The line $5x-3y+15=0$ cuts the two coordinate axes at $P$ and $Q$. Find the midpoint of $PQ$.",
    r"一直线 $5x-3y+15=0$ 与两坐标轴所截的点为 $P$ 及 $Q$，求 $PQ$ 的中点。",
    [r"$(-3,5)$", r"$(5,-3)$", r"$\left(-\dfrac32,\dfrac52\right)$", r"$\left(\dfrac52,-\dfrac32\right)$"], 2,
    r"分别令 $y=0$、$x=0$ 得两个截距点，再取平均。",
    r"Put $y=0$ and $x=0$ to get the two intercepts, then average.",
    [
        ("截距", "Intercepts",
         r"$y=0$：$5x+15=0$，$x=-3$，得 $P(-3,0)$。$x=0$：$-3y+15=0$，$y=5$，得 $Q(0,5)$。",
         r"$y=0$ gives $5x+15=0$, $x=-3$, so $P(-3,0)$; $x=0$ gives $-3y+15=0$, $y=5$, so $Q(0,5)$."),
        ("中点", "Midpoint",
         r"中点 $=\left(\dfrac{-3+0}{2},\dfrac{0+5}{2}\right)=\left(-\dfrac32,\dfrac52\right)$，选 C。（选 A 是把中点错当交点。）",
         r"Midpoint $=\left(\dfrac{-3+0}{2},\dfrac{0+5}{2}\right)=\left(-\dfrac32,\dfrac52\right)$, option C. (Option A is the point $P$ itself, a common slip.)"),
    ]))

QS.append(mcq(
    14, 2, "circle-equation", "圆的一般式", "General form of a circle",
    r"Find the equation of the circle with centre $(-5,4)$ that is tangent to the $x$-axis.",
    r"求以 $(-5,4)$ 为圆心，且与 $x$ 轴相切的圆的方程式。",
    [r"$x^{2}+y^{2}-10x+8y+25=0$", r"$x^{2}+y^{2}+10x-8y+25=0$", r"$x^{2}+y^{2}-10x+8y+16=0$", r"$x^{2}+y^{2}+10x-8y+16=0$"], 1,
    r"与 $x$ 轴相切 ⇒ 半径 $=$ 圆心纵坐标的绝对值，再展开成一般式。",
    r"Tangent to the $x$-axis means the radius equals the modulus of the $y$-coordinate of the centre; then expand to the general form.",
    [
        ("半径", "Radius",
         r"圆心到 $x$ 轴的距离 $=4$，故 $r=4$。",
         r"The distance from the centre to the $x$-axis is $4$, so $r=4$."),
        ("标准式", "Standard form",
         r"$(x+5)^{2}+(y-4)^{2}=16$。",
         r"$(x+5)^{2}+(y-4)^{2}=16$."),
        ("展开", "Expand",
         r"$x^{2}+10x+25+y^{2}-8y+16=16$，即 $x^{2}+y^{2}+10x-8y+25=0$，选 B。",
         r"$x^{2}+10x+25+y^{2}-8y+16=16$, i.e. $x^{2}+y^{2}+10x-8y+25=0$, option B."),
    ]))

QS.append(mcq(
    15, 2, "combination", "组合计数", "Counting with combinations",
    r"In how many ways can $4$ people be chosen from $6$ married couples so that no couple is chosen together?",
    r"自 $6$ 对夫妇中任选 $4$ 人组合，问夫妇不同时当选的方法有多少种？",
    [r"$15$", r"$120$", r"$240$", r"$280$"], 2,
    r"先从 $6$ 对里挑 $4$ 对，每对再各选 1 人。",
    r"First choose $4$ of the $6$ couples, then take one person from each chosen couple.",
    [
        ("挑对", "Choose the couples",
         r"$6$ 对中选 $4$ 对：$\dbinom{6}{4}=15$ 种。",
         r"Choose $4$ couples out of $6$: $\dbinom{6}{4}=15$ ways."),
        ("各选一人", "One from each",
         r"每对 $2$ 种选法，共 $2^{4}=16$。",
         r"Each couple gives $2$ choices, so $2^{4}=16$."),
        ("相乘", "Multiply",
         r"$15\times16=240$ 种，选 C。（$15$ 是漏了「各选一人」，$120=\binom{8}{4}$ 是没排除夫妇同选。）",
         r"$15\times16=240$ ways, option C. (Answer $15$ forgets the last step; $120=\binom{8}{4}$ ignores the restriction.)"),
    ]))

QS.append(mcq(
    16, 2, "definite-integral", "定积分", "Definite integral",
    r"It is given that $\dfrac{d}{dx}\left(\dfrac{x^{2}}{x-1}\right)=f(x)$. Find the value of $\displaystyle\int_{-1}^{2}\left[f(x)+6x\right]dx$.",
    r"已知 $\dfrac{d}{dx}\left(\dfrac{x^{2}}{x-1}\right)=f(x)$，求 $\displaystyle\int_{-1}^{2}\left[f(x)+6x\right]dx$ 之值。",
    [r"$13\dfrac12$", r"$14\dfrac12$", r"$15\dfrac12$", r"$16\dfrac12$"], 0,
    r"$f$ 的原函数就是 $\frac{x^{2}}{x-1}$，拆成两个定积分分别算。",
    r"The antiderivative of $f$ is $\frac{x^{2}}{x-1}$; split the integral into two and evaluate each.",
    [
        ("拆积分", "Split",
         r"$\displaystyle\int_{-1}^{2}f(x)\,dx=\left[\dfrac{x^{2}}{x-1}\right]_{-1}^{2}=\dfrac{4}{1}-\dfrac{1}{-2}=4+\dfrac12=\dfrac92$。",
         r"$\displaystyle\int_{-1}^{2}f(x)\,dx=\left[\dfrac{x^{2}}{x-1}\right]_{-1}^{2}=\dfrac{4}{1}-\dfrac{1}{-2}=4+\dfrac12=\dfrac92$."),
        ("第二项", "Second part",
         r"$\displaystyle\int_{-1}^{2}6x\,dx=\left[3x^{2}\right]_{-1}^{2}=12-3=9$。",
         r"$\displaystyle\int_{-1}^{2}6x\,dx=\left[3x^{2}\right]_{-1}^{2}=12-3=9$."),
        ("合计", "Total",
         r"$\dfrac92+9=13\dfrac12$，选 A。注意积分上下限是 $-1$ 到 $2$，不是 $-1$ 到 $3$。",
         r"$\dfrac92+9=13\dfrac12$, option A. Note the limits are $-1$ to $2$, not $-1$ to $3$."),
    ]))

QS.append(mcq(
    17, 2, "normal-line", "法线与导数", "Normal line and derivative",
    r"If the normal to the curve $y=ax+\dfrac{b}{x}$ at the point $(-1,-1)$ has equation $x-5y-4=0$, find $a^{2}+3b$.",
    r"若曲线 $y=ax+\dfrac{b}{x}$ 在点 $(-1,-1)$ 处的法线方程式为 $x-5y-4=0$，求 $a^{2}+3b$。",
    [r"$11$", r"$12$", r"$13$", r"$14$"], 2,
    r"两点信息：曲线过 $(-1,-1)$；法线斜率给出切线斜率（互为负倒数）。",
    r"Two facts: the curve passes through $(-1,-1)$, and the normal's gradient gives the tangent's gradient (negative reciprocal).",
    [
        ("过点", "Through the point",
         r"$-1=-a-b$，即 $a+b=1$。",
         r"$-1=-a-b$, so $a+b=1$."),
        ("斜率", "Gradients",
         r"法线 $x-5y-4=0$ 的斜率为 $\dfrac15$，故切线斜率为 $-5$。而 $y'=a-\dfrac{b}{x^{2}}$，在 $x=-1$ 处 $y'=a-b$，所以 $a-b=-5$。",
         r"The normal $x-5y-4=0$ has gradient $\dfrac15$, so the tangent has gradient $-5$. Now $y'=a-\dfrac{b}{x^{2}}$, which at $x=-1$ equals $a-b$; hence $a-b=-5$."),
        ("求解", "Solve",
         r"联立得 $a=-2$，$b=3$，所以 $a^{2}+3b=4+9=13$，选 C。",
         r"Solving gives $a=-2$, $b=3$, so $a^{2}+3b=4+9=13$, option C."),
    ]))

QS.append(mcq(
    18, 3, "limit", "极限（有理化）", "Limit by rationalising",
    r"$\displaystyle\lim_{x\to 3}\frac{\sqrt{3x}-3}{\sqrt{2x-4}-\sqrt2}=$ ?",
    r"$\displaystyle\lim_{x\to 3}\frac{\sqrt{3x}-3}{\sqrt{2x-4}-\sqrt2}=$ ?",
    [r"$\sqrt3$", r"$\dfrac{1}{\sqrt2}$", r"$\dfrac{\sqrt3}{2}$", r"$\dfrac{1}{2\sqrt2}$"], 1,
    r"分子分母都是 $0/0$，各自乘上共轭式，约去 $(x-3)$。",
    r"Both numerator and denominator vanish at $x=3$; multiply each by its conjugate and cancel $(x-3)$.",
    [
        ("分子有理化", "Rationalise the numerator",
         r"$\sqrt{3x}-3=\dfrac{3x-9}{\sqrt{3x}+3}=\dfrac{3(x-3)}{\sqrt{3x}+3}$。",
         r"$\sqrt{3x}-3=\dfrac{3x-9}{\sqrt{3x}+3}=\dfrac{3(x-3)}{\sqrt{3x}+3}$."),
        ("分母有理化", "Rationalise the denominator",
         r"$\sqrt{2x-4}-\sqrt2=\dfrac{(2x-4)-2}{\sqrt{2x-4}+\sqrt2}=\dfrac{2(x-3)}{\sqrt{2x-4}+\sqrt2}$。",
         r"$\sqrt{2x-4}-\sqrt2=\dfrac{(2x-4)-2}{\sqrt{2x-4}+\sqrt2}=\dfrac{2(x-3)}{\sqrt{2x-4}+\sqrt2}$."),
        ("取极限", "Take the limit",
         r"原式 $=\dfrac{3\left(\sqrt{2x-4}+\sqrt2\right)}{2\left(\sqrt{3x}+3\right)}\to\dfrac{3\cdot2\sqrt2}{2\cdot6}=\dfrac{\sqrt2}{2}=\dfrac{1}{\sqrt2}$，选 B。",
         r"The quotient becomes $\dfrac{3\left(\sqrt{2x-4}+\sqrt2\right)}{2\left(\sqrt{3x}+3\right)}\to\dfrac{3\cdot2\sqrt2}{2\cdot6}=\dfrac{\sqrt2}{2}=\dfrac{1}{\sqrt2}$, option B."),
    ]))

QS.append(mcq(
    19, 3, "implicit-diff", "隐函数求导", "Implicit differentiation",
    r"Find the value of the derivative of the curve $2x^{3}+2y^{3}-9xy=0$ at the point $(2,1)$.",
    r"求曲线 $2x^{3}+2y^{3}-9xy=0$ 上一点 $(2,1)$ 的导数值。",
    [r"$\dfrac54$", r"$-\dfrac54$", r"$\dfrac45$", r"$-\dfrac45$"], 0,
    r"两边对 $x$ 求导，把 $y$ 看成 $y(x)$，最后代入 $(2,1)$。",
    r"Differentiate both sides with respect to $x$, treating $y$ as $y(x)$, then substitute $(2,1)$.",
    [
        ("求导", "Differentiate",
         r"$6x^{2}+6y^{2}y'-9(y+xy')=0$。",
         r"$6x^{2}+6y^{2}y'-9(y+xy')=0$."),
        ("代入", "Substitute",
         r"以 $x=2$，$y=1$：$24+6y'-9(1+2y')=0$，即 $24+6y'-9-18y'=0$。",
         r"With $x=2$, $y=1$: $24+6y'-9(1+2y')=0$, i.e. $24+6y'-9-18y'=0$."),
        ("解出", "Solve",
         r"$15-12y'=0$，$y'=\dfrac54$，选 A。",
         r"$15-12y'=0$, so $y'=\dfrac54$, option A."),
    ]))

QS.append(mcq(
    20, 3, "integration-basic", "基本积分", "Basic integration",
    r"$\displaystyle\int\left(x+\sin\frac{\pi}{4}\right)dx=$ ?",
    r"$\displaystyle\int\left(x+\sin\frac{\pi}{4}\right)dx=$ ?",
    [r"$\dfrac{x^{2}}{2}-4\cos\dfrac{\pi}{4}+C$", r"$1+4\cos\dfrac{\pi}{4}+C$",
     r"$\dfrac{x^{2}}{2}+x\sin\dfrac{\pi}{4}+C$", r"$\dfrac{x^{2}}{2}+4x\cos\dfrac{\pi}{4}+C$"], 2,
    r"$\sin\frac{\pi}{4}$ 是常数，直接乘 $x$ 即可，别对它求导/积分。",
    r"$\sin\frac{\pi}{4}$ is a constant, so it simply multiplies $x$; do not differentiate or integrate it.",
    [
        ("拆项", "Split",
         r"$\displaystyle\int x\,dx=\dfrac{x^{2}}{2}$；$\displaystyle\int\sin\dfrac{\pi}{4}\,dx=x\sin\dfrac{\pi}{4}$（因为 $\sin\frac{\pi}{4}=\frac{\sqrt2}{2}$ 是常数）。",
         r"$\displaystyle\int x\,dx=\dfrac{x^{2}}{2}$ and $\displaystyle\int\sin\dfrac{\pi}{4}\,dx=x\sin\dfrac{\pi}{4}$, since $\sin\frac{\pi}{4}=\frac{\sqrt2}{2}$ is a constant."),
        ("结果", "Answer",
         r"$=\dfrac{x^{2}}{2}+x\sin\dfrac{\pi}{4}+C$，选 C。求导验证：$\frac{d}{dx}\left(\frac{x^2}{2}+x\frac{\sqrt2}{2}\right)=x+\frac{\sqrt2}{2}$ ✓。",
         r"$=\dfrac{x^{2}}{2}+x\sin\dfrac{\pi}{4}+C$, option C. Check by differentiating: $\frac{d}{dx}\left(\frac{x^2}{2}+\frac{\sqrt2}{2}x\right)=x+\frac{\sqrt2}{2}$ ✓."),
    ]))

if __name__ == "__main__":
    dump(r"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\yk-p1.json", QS)