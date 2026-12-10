# -*- coding: utf-8 -*-
"""2026 黄乃裳 I 英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=2, steps={
        0: r"Product of roots: $\dfrac{-10}{a}=\dfrac43\cdot\left(-\dfrac52\right)=-\dfrac{10}{3}$, so $a=3$.",
        1: r"Sum of roots: $\alpha+\beta=\dfrac43-\dfrac52=\dfrac{8-15}{6}$.",
        2: r"$=\boxed{-\dfrac76}$ (A).",
    }),
    dict(no=8, steps={
        0: r"Substitute $u=\pi x$, so $dx=\dfrac{du}{\pi}$; as $x$ goes from $0$ to $\dfrac1\pi$, $u$ goes from $0$ to $1$.",
        1: r"The integral becomes $\dfrac{1}{\pi}\displaystyle\int_{0}^{1}f(u)\,du=\dfrac{3\pi}{\pi}$.",
        2: r"$=\boxed{3}$ (B).",
    }),
    dict(no=9, steps={
        0: r"Since $0\leq2$, the first piece applies: $f(0)=0+1=1$.",
        1: r"Since $1\leq2$, again the first piece: $f(1)=1+1=2$.",
        2: r"Finally $2\leq2$, so $f(2)=2+1=3$: the value is $\boxed{3}$ (D).",
    }),
    dict(no=11, steps={
        0: r"Expand along the first row: $1(1-2x)-x(0-4x)+x^{2}(0-4)=1-2x+4x^{2}-4x^{2}$.",
        1: r"The $x^{2}$ terms cancel, leaving the determinant $1-2x$. No inverse means the determinant is zero: $1-2x=0$.",
        2: r"Hence $x=\boxed{\dfrac12}$ (C) — a single solution, precisely because the quadratic terms vanished.",
    }),
    dict(no=12, steps={
        0: r"For $|r|<1$ the sum is $S=\dfrac{5}{1-r}$ with $r\in(-1,1)$.",
        1: r"As $r\to1^{-}$, $S\to+\infty$; as $r\to-1^{+}$, $S\to\dfrac52$. So every possible sum satisfies $S>\dfrac52$, i.e. $S\in\left(\dfrac52,\infty\right)$.",
        2: r"Thus $S$ can never lie in $\left(-\infty,\dfrac52\right]$, which is $\boxed{\text{B}}$.",
    }),
    dict(no=13, steps={
        0: r"The $10$ students gain $2$ each and the other $n-10$ lose $2$ each, so the total change is $10(+2)+(n-10)(-2)=40-2n$.",
        1: r"Dividing by $n$, the average changes by $\dfrac{40-2n}{n}=\dfrac{40}{n}-2$.",
        2: r"Hence the new mean is $m-2+\dfrac{40}{n}$, i.e. $\boxed{\text{B}}$.",
    }),
    dict(no=14, steps={
        0: r"Put $t=x-\pi$, so $x\to\pi$ means $t\to0$ and $\sin x=\sin(t+\pi)=-\sin t$.",
        1: r"The expression becomes $\dfrac{\sin^{2}t}{t}=\sin t\cdot\dfrac{\sin t}{t}$.",
        2: r"As $t\to0$ this tends to $0\cdot1=0$, i.e. $\boxed{0}$ (A).",
    }),
]

apply("2026-wongngiesiong-I", P)