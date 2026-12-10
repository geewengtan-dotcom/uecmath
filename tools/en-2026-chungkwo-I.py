# -*- coding: utf-8 -*-
"""2026 尊孔 I 英文解答补写（试卷一 + 试卷二）。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    # 试卷一
    dict(no=5, steps={
        0: r"The only zero of the denominator is $x=-1$, which is excluded, so the boundary points that appear closed in the solution come from the numerator: $a=2$ and $b=3$.",
        1: r"Thus $a-b=2-3=\boxed{-1}$ (A).",
    }),
    dict(no=6, steps={
        0: r"The distance from $P(x,y)$ to the $y$-axis is $|x|$, and its distance to the point $(1,2)$ is $\sqrt{(x-1)^{2}+(y-2)^{2}}$, so $|x|=2\sqrt{(x-1)^{2}+(y-2)^{2}}$.",
        1: r"Squaring: $x^{2}=4\left(x^{2}-2x+1+y^{2}-4y+4\right)$.",
        2: r"Collecting terms gives $\boxed{3x^{2}+4y^{2}-8x-16y+20=0}$ (C).",
    }),
    dict(no=15, steps={
        0: r"The straight line runs from $(0,a)$ to $(c,b)$, so the area under it is the trapezium $\dfrac12c(a+b)$.",
        1: r"The shaded area is that trapezium minus the area under the curve, $\displaystyle\int_{0}^{c}f(x)\,dx$.",
        2: r"So the correct expression is $\boxed{\text{A}}$. In B, C and D the trapezium or rectangle does not match the boundary of the shaded region in the figure.",
    }),
    # 试卷二
    dict(no=2, sec="p2", steps={
        0: r"The third angle is $\angle ACB=180^{\circ}-60^{\circ}-75^{\circ}=45^{\circ}$.",
        1: r"By the sine rule, $\dfrac{AC}{\sin75^{\circ}}=\dfrac{AB}{\sin45^{\circ}}=\dfrac{\sqrt3}{\frac{\sqrt2}{2}}=\sqrt6$, so $AC=\sqrt6\sin75^{\circ}$.",
        2: r"The area is $\dfrac12(\sqrt3)\left(\sqrt6\sin75^{\circ}\right)\sin60^{\circ}=\dfrac{3\sqrt6}{4}\sin75^{\circ}$, using the two sides $AB$, $AC$ and the included angle $60^{\circ}$.",
        3: r"Setting this equal to the given area: $\dfrac{3\sqrt6}{4}\sin75^{\circ}=\dfrac{3+\sqrt3}{4}$, so $\sin75^{\circ}=\dfrac{3+\sqrt3}{3\sqrt6}=\dfrac{3\sqrt6+\sqrt{18}}{18}=\dfrac{\sqrt6+\sqrt2}{6}$.",
    }),
    dict(no=4, sec="p2", steps={
        0: r"The parents occupy the two ends in $2!$ ways and the other five people fill the middle in $5!$ ways: $2!\cdot5!=2\cdot120=\boxed{240}$.",
        1: r"Take the parents together with the brother between them as one block: the parents can swap ($2$ ways) and any of the $3$ brothers can stand in the middle, giving $2\times3=6$ arrangements inside the block.",
        2: r"The block plus the remaining $4$ people makes $5$ units, arranged in $5!=120$ ways, so the total is $6\times120=\boxed{720}$.",
    }),
    dict(no=5, sec="p2", steps={
        0: r"Multiply through by $(x-3)$ and put $x=3$: $A=\dfrac{1}{3-4}=-1$. Put $x=4$: $B=\dfrac{1}{4-3}=1$. Hence $\boxed{A=-1,\ B=1}$.",
        1: r"Now $\displaystyle\int_{5}^{7}\left(\dfrac{1}{x-4}-\dfrac{1}{x-3}\right)dx=\left[\ln\dfrac{x-4}{x-3}\right]_{5}^{7}$.",
        2: r"$=\ln\dfrac31-\ln\dfrac21=\boxed{\ln\dfrac32}\ (\approx0.405)$.",
    }),
    dict(no=6, sec="p2", steps={
        0: r"A unit vector parallel to $\underline c$ is $\dfrac{1}{|\underline c|}\underline c$ with $|\underline c|=\sqrt{8^{2}+5^{2}}=\sqrt{89}$, i.e. $\left(\dfrac{8}{\sqrt{89}},\dfrac{5}{\sqrt{89}}\right)$.",
        1: r"Compare with $m\underline a+n\underline b=\dbinom{2m}{-3m+4n}$: from the first component $2m=\dfrac{8}{\sqrt{89}}$, so $m=\dfrac{4}{\sqrt{89}}$; then $-3m+4n=\dfrac{5}{\sqrt{89}}$ gives $n=\dfrac{17}{4\sqrt{89}}$.",
        2: r"Perpendicular means $\underline a\cdot\underline d=2(2)+(-3)k=4-3k=0$, so $k=\boxed{\dfrac43}$.",
    }),
    dict(no=9, sec="p2", steps={
        0: r"Guessing at least one wrong is the complement of guessing all six right: $1-\left(\dfrac12\right)^{6}=1-\dfrac{1}{64}=\boxed{\dfrac{63}{64}}\approx0.984$.",
        1: r"Exactly three correct out of six: $C_{3}^{6}\left(\dfrac12\right)^{3}\left(\dfrac12\right)^{3}=\dfrac{20}{64}=\boxed{\dfrac{5}{16}}=0.3125$.",
        2: r"Per cup the shop gains $12.00-3.50=8.50$ if sold and loses $3.50$ if not, so the expected gain is $0.57(8.50)-0.43(3.50)=4.845-1.505=3.34$.",
        3: r"Over $250$ cups: $250(3.34)=\boxed{\text{RM }835}$ — equivalently $250(0.57)(12)-250(3.50)=835$, charging the cost on all cups produced.",
    }),
    dict(no=10, sec="p2", steps={
        0: r"Replace $\cos^{2}\theta$ by $1-\sin^{2}\theta$: $\sin^{2}\theta+2-2\sin^{2}\theta=4\sin\theta+3$, so $\sin^{2}\theta+4\sin\theta+1=0$.",
        1: r"Solving the quadratic: $\sin\theta=-2\pm\sqrt3$; $-2-\sqrt3$ is outside $[-1,1]$, leaving $\sin\theta=-0.2679$ with reference angle $15.5^{\circ}$.",
        2: r"Sine is negative in the third and fourth quadrants, so $\theta=180^{\circ}+15.5^{\circ}$ or $360^{\circ}-15.5^{\circ}$, i.e. $\boxed{195.5^{\circ},\ 344.5^{\circ}}$.",
        3: r"Split the $9$ dishes into groups of $2$, $3$ and $4$: $C_{2}^{9}\,C_{3}^{7}\,C_{4}^{4}=36\times35=1260$.",
        4: r"Assign the three group sizes to Nana, Xiaomei and Jiawei in $3!=6$ ways, giving $1260\times6=\boxed{7560}$.",
    }),
    dict(no=11, sec="p2", steps={
        0: r"Taking logs and differentiating, $\dfrac{dy}{y}=5\dfrac{dx}{x}$, so a $0.1\%$ increase in $x$ gives $5(0.1\%)=\boxed{0.5\%}$ in $y$.",
        1: r"$\dfrac{d}{dx}(x^{2}+3)^{-1}=\dfrac{-2x}{(x^{2}+3)^{2}}$, so comparing with $\dfrac{hx}{(x^{2}+3)^{2}}$ gives $\boxed{h=-2}$.",
        2: r"Write $2x^{2}+6=2(x^{2}+3)$, so $\displaystyle\int\dfrac{5x}{(2x^{2}+6)^{2}}dx=\dfrac54\int\dfrac{x}{(x^{2}+3)^{2}}dx$; with $u=x^{2}+3$ this is $\dfrac54\left(-\dfrac{1}{2u}\right)=\boxed{-\dfrac{5}{8(x^{2}+3)}+C}$.",
        3: r"$\displaystyle\int_{3}^{9}g=3+9=12$. Substituting $u=3x$: $\displaystyle\int_{1}^{3}g(3x)\,dx=\dfrac13\int_{3}^{9}g(u)\,du=\dfrac13(12)=\boxed{4}$.",
    }),
    dict(no=12, sec="p2", steps={
        0: r"For the limit to exist the two pieces must agree at $x=2$: $6(4)+k=3+k(8)$, i.e. $24+k=3+8k$, so $21=7k$ and $k=\boxed{3}$.",
        1: r"Differentiate implicitly: $5-2y'=y^{2}+2xyy'$, so $y'(2+2xy)=5-y^{2}$ and $y'=\boxed{\dfrac{5-y^{2}}{2+2xy}}$.",
        2: r"Rotating about the $y$-axis, the radius is $x=\sqrt{y-2}$, so $V=\pi\displaystyle\int_{2}^{k}(y-2)\,dy=\dfrac{\pi(k-2)^{2}}{2}=\dfrac{9\pi}{2}$.",
        3: r"Thus $(k-2)^{2}=9$; the region lies above $y=2$, so $\boxed{k=5}$.",
    }),
]

apply("2026-chungkwo-I", P)