# -*- coding: utf-8 -*-
"""2026 黄乃裳 II 英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=4, steps={
        0: r"Write $x=x'+h$ and $y=y'+k$. Substituting into $y^{2}=4x$ gives $(y'+k)^{2}=4(x'+h)$.",
        1: r"Comparing with $(y'+1)^{2}=4(x'-2)$: $k=1$ and $h=-2$.",
        2: r"So $(h,k)=\boxed{(-2,1)}$ (B).",
    }),
    dict(no=5, steps={
        0: r"By the chain rule, $y'=-\sin\left(e^{x}\right)\cdot e^{x}$.",
        1: r"So $\boxed{-e^{x}\sin\left(e^{x}\right)}$ (A).",
    }),
    dict(no=7, steps={
        0: r"Integrate by parts with $u=\ln x$, $dv=dx$: $\displaystyle\int\ln x\,dx=x\ln x-\int x\cdot\dfrac1x\,dx=x\ln x-\int1\,dx$.",
        1: r"So the answer is $\boxed{x\ln x-x+C}$ (A).",
    }),
    dict(no=8, steps={
        0: r"Intersections: $x^{2}=x$ gives $x=0$ or $x=1$, and on $(0,1)$ the line $y=x$ lies above $y=x^{2}$.",
        1: r"Area $=\displaystyle\int_{0}^{1}\left(x-x^{2}\right)dx=\dfrac12-\dfrac13$.",
        2: r"$=\boxed{\dfrac16}$ (A).",
    }),
    dict(no=9, steps={
        0: r"Separate the variables: $y\,dy=x\,dx$, so $\dfrac{y^{2}}{2}=\dfrac{x^{2}}{2}+c$.",
        1: r"Multiplying by $2$ and absorbing constants, $y^{2}-x^{2}=C$, i.e. $\boxed{y^{2}-x^{2}=C}$ (A).",
    }),
    dict(no=11, steps={
        0: r"With a variable upper limit, differentiate the integrand at that limit and multiply by its derivative: $\dfrac{d}{dx}\displaystyle\int_{1}^{x^{2}}\sin t\,dt=\sin\left(x^{2}\right)\cdot2x$.",
        1: r"So the answer is $\boxed{2x\sin\left(x^{2}\right)}$ (A).",
    }),
    dict(no=12, steps={
        0: r"Work by complement: the product is odd exactly when both numbers are odd, with probability $\dfrac{\binom32}{\binom52}=\dfrac{3}{10}$.",
        1: r"Hence $P(\text{even})=1-0.3=\boxed{0.7}$ (A).",
    }),
    dict(no=13, steps={
        0: r"Here $c=2$ with the foci on the $y$-axis, so the major axis is along $y$ and $b>a>0$: statement I is false.",
        1: r"Knowing only $c=2$ leaves infinitely many pairs $(a,b)$, so the equation is not unique: statement II is true.",
        2: r"The focal property gives $|PF_{1}|+|PF_{2}|=2b$, not $4$ — the value $4$ equals $2c$, twice the focal distance: statement III is false.",
        3: r"Only II is correct, i.e. $\boxed{\text{B}}$.",
    }),
    dict(no=14, steps={
        0: r"Mutually exclusive means they cannot occur together: $P(A\cap B)=0$.",
        1: r"Then $P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}=\dfrac{0}{0.5}=0$.",
        2: r"$\boxed{0}$ (A).",
    }),
]

apply("2026-wongngiesiong-II", P)