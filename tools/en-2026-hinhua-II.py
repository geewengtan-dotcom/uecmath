# -*- coding: utf-8 -*-
"""2026 兴华 II 英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=1, steps={
        0: r"Substitute $-x$: $f(-x)=\log\left(-x+\sqrt{x^{2}+1}\right)$.",
        1: r"Rationalise the argument: $-x+\sqrt{x^{2}+1}=\dfrac{1}{x+\sqrt{x^{2}+1}}$, so $f(-x)=\log\dfrac{1}{x+\sqrt{x^{2}+1}}=-f(x)$.",
        2: r"So $f$ is an $\boxed{\text{odd}}$ function (A). Its domain is all real $x$, and $f(0)=0$ checks out too.",
    }),
    dict(no=2, steps={
        0: r"Split the fraction: $\dfrac{1+x}{(1-x)^{2}}=(1+x)\displaystyle\sum_{k\geq0}(k+1)x^{k}$.",
        1: r"The $x^{n}$ term comes from $1\cdot(n+1)x^{n}$ and from $x\cdot nx^{n-1}$, so the coefficient is $(n+1)+n$.",
        2: r"That is $2n+1$, i.e. $\boxed{2n+1}$ (D).",
    }),
    dict(no=8, steps={
        0: r"Take $A(0,0,0)$ as origin with $AB$, $AD$, $AE$ along the axes: $B(13,0,0)$, $D(0,5,0)$, $E(0,0,3)$. Since $GM=4$ and $HG=13$, $M=(9,5,3)$.",
        1: r"The plane $ADHE$ is $x=0$, so its normal is $(1,0,0)$. The vector $\overrightarrow{AM}=(9,5,3)$ has length $|AM|=\sqrt{81+25+9}=\sqrt{115}$.",
        2: r"$\sin\theta=\dfrac{\overrightarrow{AM}\cdot(1,0,0)}{|AM|}=\dfrac{9}{\sqrt{115}}$, so $\theta\approx\boxed{57.06^{\circ}}$ (C). Note $\arccos\dfrac{9}{\sqrt{115}}$ is the angle with the normal; the $90^{\circ}$ complement is the angle with the plane.",
    }),
    dict(no=10, steps={
        0: r"Choose which $2$ of the $5$ children are boys: $\dbinom52\left(\dfrac12\right)^{5}$, since every sequence of $5$ births has probability $\left(\dfrac12\right)^{5}$.",
        1: r"$=10\cdot\dfrac{1}{32}=\dfrac{5}{16}$, i.e. $\boxed{\dfrac{5}{16}}$ (A).",
    }),
    dict(no=12, steps={
        0: r"Factor out $x$: $\sqrt{x^{2}-2x+4}=x\sqrt{1-\dfrac2x+\dfrac{4}{x^{2}}}\approx x\left(1-\dfrac1x+\cdots\right)=x-1$.",
        1: r"For the limit to be finite the linear terms must cancel: $(1+a)x=0$, so $a=-1$ (then $b=-1$ and the limit is exactly $0$).",
        2: r"$\boxed{-1}$ (B).",
    }),
    dict(no=14, steps={
        0: r"Rewrite as $y'-3y=e^{4x}$ (linear) and multiply by the integrating factor $e^{-3x}$: $\left(ye^{-3x}\right)'=e^{x}$.",
        1: r"Integrating: $ye^{-3x}=e^{x}+C$, so $y=e^{4x}+Ce^{3x}$. The point $(0,-3)$ gives $1+C=-3$, hence $C=-4$.",
        2: r"Setting $y=0$: $e^{4x}=4e^{3x}$, so $e^{x}=4$ and $k=\boxed{\ln4}$ (D).",
    }),
]

apply("2026-hinhua-II", P)