# -*- coding: utf-8 -*-
"""2023 美里培民 毕业考：试卷一 Q11–Q20"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from chpre_lib import mcq, dump

Q = []

Q.append(mcq(
    11, 2, "trig-equation", "三角方程解之和", "Sum of the roots of a trig equation",
    r"Find the sum of all the solutions of $2(\cos x+\sin x)=\dfrac{1}{\cos x-\sin x}$ in the interval $0^\circ<x<360^\circ$.",
    r"求方程式 $2(\cos x+\sin x)=\dfrac{1}{\cos x-\sin x}$ 在区间 $0^\circ<x<360^\circ$ 内所有解之和。",
    [r"$360^\circ$", r"$720^\circ$", r"$600^\circ$", r"$180^\circ$"], 1,
    r"两边同乘 $(\cos x-\sin x)$，左边会出现平方差 $\cos^2x-\sin^2x=\cos 2x$，化成 $\cos 2x$ 的一元方程。",
    r"Multiply both sides by $(\cos x-\sin x)$; the left side becomes a difference of squares $\cos^2x-\sin^2x=\cos2x$, leaving a single equation in $\cos2x$.",
    [
        ("去分母", "Clear the fraction",
         r"$x$ 满足 $\cos x-\sin x\ne 0$。两边乘 $(\cos x-\sin x)$：$2(\cos^2x-\sin^2x)=1$。",
         r"For $\cos x-\sin x\ne 0$, multiply both sides: $2(\cos^2x-\sin^2x)=1$."),
        ("用倍角", "Double angle",
         r"$\cos^2x-\sin^2x=\cos 2x$，所以 $2\cos 2x=1$，即 $\cos 2x=\dfrac12$。",
         r"Since $\cos^2x-\sin^2x=\cos2x$, $2\cos2x=1$, i.e. $\cos2x=\dfrac12$."),
        ("解出 x", "Solve for x",
         r"$0^\circ<x<360^\circ\Rightarrow 0^\circ<2x<720^\circ$，故 $2x=60^\circ,300^\circ,420^\circ,660^\circ$，得 $x=30^\circ,150^\circ,210^\circ,330^\circ$。这四个角都满足 $\cos x-\sin x\ne0$（$45^\circ$、$225^\circ$ 才不满足）。",
         r"$0^\circ<x<360^\circ$ gives $0^\circ<2x<720^\circ$, so $2x=60^\circ,300^\circ,420^\circ,660^\circ$ and $x=30^\circ,150^\circ,210^\circ,330^\circ$. None of these makes $\cos x-\sin x=0$ (that happens at $45^\circ$ and $225^\circ$)."),
        ("答案", "Answer",
         r"和 $=30^\circ+150^\circ+210^\circ+330^\circ=720^\circ$（B）。四个解两两相差 $180^\circ$，平均是 $180^\circ$，所以和为 $4\times180^\circ$，可作快速验算。",
         r"Sum $=30^\circ+150^\circ+210^\circ+330^\circ=720^\circ$ (B). The four roots are spaced $180^\circ$ apart with average $180^\circ$, so the sum is $4\times180^\circ$ — a quick check."),
    ],
))

Q.append(mcq(
    12, 2, "circle-equation", "圆的方程", "Equation of a circle",
    r"A circle passes through $(1,1)$ and $(1,-1)$, and the line $x=2$ is a tangent to it. Find the equation of the circle.",
    r"已知一圆经过两点 $(1,1)$、$(1,-1)$，且 $x=2$ 是此圆的切线方程式，求此圆的方程式。",
    [r"$x^2+y^2-2y=0$", r"$x^2+y^2-x-y=0$", r"$x^2+y^2-2x=0$", r"$x^2+y^2=2$"], 2,
    r"两点 $(1,1)$、$(1,-1)$ 关于 $x$ 轴对称，圆心必在 $y=0$ 上；设圆心 $(a,0)$，用「到 $x=2$ 的距离 = 半径」列式。",
    r"The points $(1,1)$, $(1,-1)$ are symmetric about the $x$-axis, so the centre lies on $y=0$. Put the centre at $(a,0)$ and use (distance to $x=2$) = radius.",
    [
        ("定圆心所在直线", "Where the centre lies",
         r"圆心到 $(1,1)$、$(1,-1)$ 等距 $\Rightarrow$ 圆心在它们的垂直平分线 $y=0$ 上，设圆心 $C(a,0)$。",
         r"Equal distances to $(1,1)$ and $(1,-1)$ put the centre on the perpendicular bisector $y=0$; write $C(a,0)$."),
        ("列两条半径", "Two expressions for r",
         r"过 $(1,1)$：$r^2=(a-1)^2+1$；与 $x=2$ 相切：$r=|a-2|$，即 $r^2=(a-2)^2$。",
         r"Through $(1,1)$: $r^2=(a-1)^2+1$. Tangent to $x=2$: $r=|a-2|$, so $r^2=(a-2)^2$."),
        ("解 a", "Solve for a",
         r"$(a-1)^2+1=(a-2)^2\Rightarrow a^2-2a+2=a^2-4a+4\Rightarrow2a=2\Rightarrow a=1$，于是 $r^2=1$。",
         r"$(a-1)^2+1=(a-2)^2$ gives $a^2-2a+2=a^2-4a+4$, so $2a=2$, $a=1$ and $r^2=1$."),
        ("答案", "Answer",
         r"$(x-1)^2+y^2=1$，展开为 $x^2+y^2-2x=0$（C）。验算：$x=2$ 与圆只交于 $(2,0)$ 一点，确为切线。",
         r"$(x-1)^2+y^2=1$, i.e. $x^2+y^2-2x=0$ (C). Check: $x=2$ meets the circle only at $(2,0)$, so it is indeed a tangent."),
    ],
))

Q.append(mcq(
    13, 2, "external-division", "外分点坐标", "Coordinates of an external division point",
    r"Given $A(a,2b)$ and $B(2a,b)$. If $Q$ divides $AB$ externally so that $AQ:QB=4:3$, find the coordinates of $Q$.",
    r"已知两点 $A(a,2b)$、$B(2a,b)$，点 $Q$ 外分 $AB$ 使得 $AQ:QB=4:3$，求点 $Q$ 之坐标。",
    [r"$(5b,-2a)$", r"$(-2b,5a)$", r"$(-2a,5b)$", r"$(5a,-2b)$"], 3,
    r"外分点 $Q=\dfrac{mB-nA}{m-n}$，$m:n=4:3$；分母 $m-n=1$，算起来特别干净。",
    r"For external division $Q=\dfrac{mB-nA}{m-n}$ with $m:n=4:3$; here $m-n=1$, which keeps the arithmetic clean.",
    [
        ("套公式", "Use the formula",
         r"$Q=\dfrac{4B-3A}{4-3}=4B-3A=4(2a,b)-3(a,2b)$。",
         r"$Q=\dfrac{4B-3A}{4-3}=4B-3A=4(2a,b)-3(a,2b)$."),
        ("算坐标", "Compute",
         r"$=(8a-3a,\ 4b-6b)=(5a,-2b)$。",
         r"$=(8a-3a,\ 4b-6b)=(5a,-2b)$."),
        ("答案", "Answer",
         r"$Q(5a,-2b)$（D）。取 $a=b=1$ 验算：$A(1,2)$、$B(2,1)$、$Q(5,-2)$，$\overrightarrow{AQ}=(4,-4)$、$\overrightarrow{QB}=(-3,3)$，恰好 $AQ:QB=4:3$ 且方向相反（外分）。",
         r"$Q(5a,-2b)$ (D). With $a=b=1$: $A(1,2)$, $B(2,1)$, $Q(5,-2)$ give $\overrightarrow{AQ}=(4,-4)$ and $\overrightarrow{QB}=(-3,3)$ — magnitudes $4:3$ with opposite directions, i.e. external division."),
    ],
))

Q.append(mcq(
    14, 2, "permutation", "排列（相邻限制）", "Permutations with an adjacency restriction",
    r"All the letters of the word 'coefficient' are arranged in a row. How many arrangements are there in which the two letters 'f' are not adjacent?",
    r"将「coefficient」一字的字母全取来排列，若两个「f」不能相邻，有多少种排法？",
    ["$3628800$", "$4536000$", "$2041200$", "$226800$"], 2,
    r"用补集：全部排法减去「两个 f 相邻」的排法。字母有重复（c、e、i、f 各两个），记得每次都除以 $2!$。",
    r"Use the complement: all arrangements minus those with the two f's adjacent. Repeated letters (two each of c, e, i, f) mean dividing by $2!$ every time.",
    [
        ("数清字母", "Count the letters",
         r"coefficient 共 $11$ 个字母：c、e、i、f 各 $2$ 个，o、n、t 各 $1$ 个。",
         r"'coefficient' has $11$ letters: two each of c, e, i, f and one each of o, n, t."),
        ("全部排法", "All arrangements",
         r"$\dfrac{11!}{(2!)^4}=\dfrac{39916800}{16}=2494800$。",
         r"$\dfrac{11!}{(2!)^4}=\dfrac{39916800}{16}=2494800$."),
        ("f 相邻的排法", "f's adjacent",
         r"把 ff 捆成一个字母，共 $10$ 个单位，其中 c、e、i 各重复 $2$ 次：$\dfrac{10!}{(2!)^3}=\dfrac{3628800}{8}=453600$。",
         r"Glue ff into one block: $10$ objects with c, e, i repeated twice each, giving $\dfrac{10!}{(2!)^3}=\dfrac{3628800}{8}=453600$."),
        ("相减", "Subtract",
         r"$2494800-453600=2041200$（C）。",
         r"$2494800-453600=2041200$ (C)."),
    ],
))

Q.append(mcq(
    15, 2, "composite-function", "复合函数反求", "Recovering an outer function",
    r"Given $f(x)=2x^2+7$ and $(g\circ f)(x)=4x^4+22x^2+29$, find $g(x)$.",
    r"已知 $f(x)=2x^2+7$ 及 $(g\circ f)(x)=4x^4+22x^2+29$，求 $g(x)$。",
    [r"$x^2-3x+1$", r"$x^2-3x-1$", r"$x^2-3x-49$", r"$x^2+3x-49$"], 0,
    r"令 $u=f(x)=2x^2+7$，把 $x^2=\dfrac{u-7}{2}$ 代回 $(g\circ f)(x)$，就得到 $g(u)$。",
    r"Put $u=f(x)=2x^2+7$, so $x^2=\dfrac{u-7}{2}$; substituting this into $(g\circ f)(x)$ produces $g(u)$.",
    [
        ("换元", "Substitute",
         r"$u=2x^2+7\Rightarrow x^2=\dfrac{u-7}{2}$，且 $x^4=\left(\dfrac{u-7}{2}\right)^2$。",
         r"$u=2x^2+7$ gives $x^2=\dfrac{u-7}{2}$ and $x^4=\left(\dfrac{u-7}{2}\right)^2$."),
        ("代入展开", "Expand",
         r"$g(u)=4\left(\dfrac{u-7}{2}\right)^2+22\cdot\dfrac{u-7}{2}+29=(u-7)^2+11(u-7)+29$。",
         r"$g(u)=4\left(\dfrac{u-7}{2}\right)^2+22\cdot\dfrac{u-7}{2}+29=(u-7)^2+11(u-7)+29$."),
        ("化简", "Simplify",
         r"$=u^2-14u+49+11u-77+29=u^2-3u+1$，所以 $g(x)=x^2-3x+1$。",
         r"$=u^2-14u+49+11u-77+29=u^2-3u+1$, hence $g(x)=x^2-3x+1$."),
        ("答案", "Answer",
         r"$g(x)=x^2-3x+1$（A）。验算：$g(2x^2+7)=(2x^2+7)^2-3(2x^2+7)+1=4x^4+28x^2+49-6x^2-21+1=4x^4+22x^2+29$ ✓。",
         r"$g(x)=x^2-3x+1$ (A). Check: $g(2x^2+7)=(2x^2+7)^2-3(2x^2+7)+1=4x^4+28x^2+49-6x^2-21+1=4x^4+22x^2+29$ ✓."),
    ],
))

Q.append(mcq(
    16, 2, "derivative-log", "对数函数求导", "Derivative of a logarithm",
    r"Given $f(x)=\ln(1+x^3)$, find $f'(2)$.",
    r"已知 $f(x)=\ln(1+x^3)$，求 $f'(2)$。",
    [r"$4\ln 9$", r"$12\ln 9$", r"$\dfrac89$", r"$\dfrac43$"], 3,
    r"链式法则：$\dfrac{d}{dx}\ln u=\dfrac{u'}{u}$，先求导再代 $x=2$。",
    r"Chain rule: $\dfrac{d}{dx}\ln u=\dfrac{u'}{u}$; differentiate first, substitute $x=2$ afterwards.",
    [
        ("求导", "Differentiate",
         r"$f'(x)=\dfrac{3x^2}{1+x^3}$。",
         r"$f'(x)=\dfrac{3x^2}{1+x^3}$."),
        ("代 x = 2", "Put x = 2",
         r"$f'(2)=\dfrac{3(4)}{1+8}=\dfrac{12}{9}=\dfrac43$。",
         r"$f'(2)=\dfrac{3(4)}{1+8}=\dfrac{12}{9}=\dfrac43$."),
        ("答案", "Answer",
         r"$\dfrac43$（D）。$f(2)=\ln 9$ 只是函数值，不是导数值；A、B 的 $\ln 9$ 就是在这一点上被误导。",
         r"$\dfrac43$ (D). $f(2)=\ln9$ is the value of the function, not of the derivative; options A and B with $\ln9$ fall for exactly that."),
    ],
))

Q.append(mcq(
    17, 2, "ftc", "微积分基本定理", "Fundamental theorem of calculus",
    r"Given $f(x)=\dfrac{d}{dx}\left(\dfrac{\cos x}{1+\sin x}\right)$, find $\displaystyle\int_0^{\pi/2}f(x)\,dx$.",
    r"已知 $f(x)=\dfrac{d}{dx}\left(\dfrac{\cos x}{1+\sin x}\right)$，求 $\displaystyle\int_0^{\pi/2}f(x)\,dx$。",
    ["$-1$", r"$-\dfrac12$", r"$\dfrac12$", "$1$"], 0,
    r"$f$ 已经是某个函数的导数，所以积分直接「还原」成原函数在两端的差，完全不用先求导。",
    r"$f$ is already the derivative of a known function, so the integral collapses to that function evaluated at the two ends — no differentiation needed.",
    [
        ("识别结构", "Spot the structure",
         r"$f(x)=\dfrac{d}{dx}F(x)$，其中 $F(x)=\dfrac{\cos x}{1+\sin x}$，于是 $\displaystyle\int_0^{\pi/2}f(x)\,dx=F\!\left(\dfrac{\pi}{2}\right)-F(0)$。",
         r"$f(x)=\dfrac{d}{dx}F(x)$ with $F(x)=\dfrac{\cos x}{1+\sin x}$, so $\displaystyle\int_0^{\pi/2}f(x)\,dx=F\!\left(\dfrac{\pi}{2}\right)-F(0)$."),
        ("算两端", "Evaluate the ends",
         r"$F\!\left(\dfrac{\pi}{2}\right)=\dfrac{0}{1+1}=0$；$F(0)=\dfrac{1}{1+0}=1$。",
         r"$F\!\left(\dfrac{\pi}{2}\right)=\dfrac{0}{1+1}=0$ and $F(0)=\dfrac{1}{1+0}=1$."),
        ("答案", "Answer",
         r"积分 $=0-1=-1$（A）。若真的去求商法则的导数再积分，会绕一大圈还容易错符号。",
         r"The integral is $0-1=-1$ (A). Actually differentiating by the quotient rule and then integrating wastes time and invites sign errors."),
    ],
))

Q.append(mcq(
    18, 2, "definite-integral-area", "由面积反求定积分", "Recovering an integral from an area",
    r"As shown in Figure 2, the shaded region is bounded by the curve $y=f(x)$ and the line $2x-y=6$. If the area of the shaded region is $7$ square units, find the value of $\displaystyle\int_{-1}^{3}f(x)\,dx$.",
    r"如图 2 所示的阴影部分是由曲线 $y=f(x)$ 与直线 $2x-y=6$ 所围成。若阴影部分的面积为 $7$ 平方单位，求 $\displaystyle\int_{-1}^{3}f(x)\,dx$ 的值。",
    ["$-9$", "$-3$", "$3$", "$9$"], 0,
    r"面积 $=\displaystyle\int_{-1}^{3}\left[f(x)-(2x-6)\right]dx$，先把直线的定积分算出来，再解出 $\int f$。",
    r"The area is $\displaystyle\int_{-1}^{3}\left[f(x)-(2x-6)\right]dx$; compute the integral of the line first, then solve for $\int f$.",
    [
        ("写成面积式", "Write the area",
         r"在 $[-1,3]$ 上曲线在直线上方，所以 $7=\displaystyle\int_{-1}^{3}\left[f(x)-(2x-6)\right]dx=\int_{-1}^{3}f(x)\,dx-\int_{-1}^{3}(2x-6)\,dx$。",
         r"On $[-1,3]$ the curve lies above the line, so $7=\displaystyle\int_{-1}^{3}\left[f(x)-(2x-6)\right]dx=\int_{-1}^{3}f(x)\,dx-\int_{-1}^{3}(2x-6)\,dx$."),
        ("算直线的积分", "Integral of the line",
         r"$\displaystyle\int_{-1}^{3}(2x-6)\,dx=\left[x^2-6x\right]_{-1}^{3}=(-9)-(7)=-16$。",
         r"$\displaystyle\int_{-1}^{3}(2x-6)\,dx=\left[x^2-6x\right]_{-1}^{3}=(-9)-(7)=-16$."),
        ("解出", "Solve",
         r"$7=\displaystyle\int_{-1}^{3}f(x)\,dx-(-16)\Rightarrow\int_{-1}^{3}f(x)\,dx=7-16=-9$。",
         r"$7=\displaystyle\int_{-1}^{3}f(x)\,dx-(-16)$, so $\int_{-1}^{3}f(x)\,dx=7-16=-9$."),
        ("答案", "Answer",
         r"$-9$（A）。注意 $\int f$ 本身可以是负数（曲线大半在 $x$ 轴下方），别把「面积 $7$」直接当成 $\int f$。",
         r"$-9$ (A). The integral itself may be negative (most of the curve is below the $x$-axis); do not take the area $7$ to be $\int f$."),
    ],
    figure=dict(src="fig-p1q18-1.svg", caption="Figure 2: the region between $y=f(x)$ and $2x-y=6$",
                captionZh="图 2：$y=f(x)$ 与直线 $2x-y=6$ 之间的阴影区"),
))

Q.append(mcq(
    19, 3, "related-rates", "相关变率", "Related rates",
    r"The edge of a cube increases at the rate of $0.4\text{ cm s}^{-1}$. When the edge is $5\text{ cm}$, find the rate of change of its total surface area.",
    r"某立方体的边长以 $0.4\text{ cm s}^{-1}$ 的速率增加。当其边长为 $5\text{ cm}$ 时，求其表面积的变率。",
    [r"$6\text{ cm s}^{-1}$", r"$9\text{ cm s}^{-1}$", r"$12\text{ cm s}^{-1}$", r"$24\text{ cm s}^{-1}$"], 3,
    r"表面积 $S=6x^2$，两边对 $t$ 求导得 $\dfrac{dS}{dt}=12x\dfrac{dx}{dt}$，再代 $x=5$、$\dfrac{dx}{dt}=0.4$。",
    r"With $S=6x^2$, differentiating with respect to $t$ gives $\dfrac{dS}{dt}=12x\dfrac{dx}{dt}$; then put $x=5$ and $\dfrac{dx}{dt}=0.4$.",
    [
        ("写关系式", "Relate the quantities",
         r"设立方体边长 $x$，总表面积 $S=6x^2$。",
         r"Let the edge be $x$; the total surface area is $S=6x^2$."),
        ("对时间求导", "Differentiate in time",
         r"$\dfrac{dS}{dt}=12x\dfrac{dx}{dt}$（链式法则，$x$ 是 $t$ 的函数）。",
         r"$\dfrac{dS}{dt}=12x\dfrac{dx}{dt}$ by the chain rule, since $x$ depends on $t$."),
        ("代入", "Substitute",
         r"$x=5$、$\dfrac{dx}{dt}=0.4$：$\dfrac{dS}{dt}=12(5)(0.4)=24$。",
         r"With $x=5$ and $\dfrac{dx}{dt}=0.4$: $\dfrac{dS}{dt}=12(5)(0.4)=24$."),
        ("答案", "Answer",
         r"$24\text{ cm}^2\text{s}^{-1}$（D）。原卷选项把单位印成 $\text{cm s}^{-1}$，面积的变率单位应是 $\text{cm}^2\text{s}^{-1}$。",
         r"$24\text{ cm}^2\text{s}^{-1}$ (D). The paper prints the unit as $\text{cm s}^{-1}$, but a rate of change of area should carry $\text{cm}^2\text{s}^{-1}$."),
    ],
    issue=r"原卷此题的速率单位印作 $\text{cm s}^{-1}$，按题意应为 $\text{cm}^2\text{s}^{-1}$（面积变率）。",
    issueEn=r"The paper prints the rate unit as $\text{cm s}^{-1}$; for a rate of change of area it should be $\text{cm}^2\text{s}^{-1}$.",
))

Q.append(mcq(
    20, 3, "probability", "骰子概率", "Dice probability",
    r"Two fair dice are thrown once. Find the probability that the sum of the two numbers is greater than $9$.",
    r"投掷两粒骰子一次，求点数之和大于 $9$ 的概率。",
    [r"$\dfrac{1}{12}$", r"$\dfrac16$", r"$\dfrac{3}{11}$", r"$\dfrac{5}{18}$"], 1,
    r"列出和为 $10$、$11$、$12$ 的有利结果个数，样本空间是 $36$。",
    r"Count the outcomes giving $10$, $11$ or $12$; the sample space has $36$ equally likely outcomes.",
    [
        ("样本空间", "Sample space",
         r"两粒骰子共 $6\times6=36$ 个等可能结果。",
         r"Two dice give $6\times6=36$ equally likely outcomes."),
        ("数有利结果", "Count favourable outcomes",
         r"和为 $10$：$(4,6),(5,5),(6,4)$ 共 $3$ 个；和为 $11$：$(5,6),(6,5)$ 共 $2$ 个；和为 $12$：$(6,6)$ 共 $1$ 个。合计 $3+2+1=6$。",
         r"Sum $10$: $(4,6),(5,5),(6,4)$ — three; sum $11$: $(5,6),(6,5)$ — two; sum $12$: $(6,6)$ — one. Total $3+2+1=6$."),
        ("答案", "Answer",
         r"$P=\dfrac{6}{36}=\dfrac16$（B）。",
         r"$P=\dfrac{6}{36}=\dfrac16$ (B)."),
        ("易错点", "Pitfall",
         r"「大于 $9$」不含 $9$；若误把和为 $9$ 的 $4$ 个结果算进去会得 $\dfrac{10}{36}$，四个选项都没有，说明边界读对了才可能选到答案。",
         r"'Greater than $9$' excludes $9$; wrongly including the four outcomes with sum $9$ gives $\dfrac{10}{36}$, which is not among the options — a sign that the boundary must be read carefully."),
    ],
))

dump(r"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\pm-p1b.json", Q)