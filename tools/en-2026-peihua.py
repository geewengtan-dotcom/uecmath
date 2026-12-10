# -*- coding: utf-8 -*-
"""2026 培华 英文解答补写（试卷一 + 试卷二）。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    # 试卷一
    dict(no=7, steps={
        0: r"General term: $T_{r+1}={}_{9}C_{r}(4x)^{9-r}\left(-\dfrac{3}{x^{2}}\right)^{r}={}_{9}C_{r}4^{9-r}(-3)^{r}x^{9-3r}$.",
        1: r"For a constant term the power of $x$ must vanish: $9-3r=0$, so $r=3$.",
        2: r"$T_{4}={}_{9}C_{3}4^{6}(-3)^{3}=-\;{}_{9}C_{3}4^{6}\times3^{3}$, i.e. $\boxed{\text{A}}$ — an odd $r$ makes the whole term negative.",
    }),
    dict(no=12, steps={
        0: r"The difference of the two arc lengths equals $AC\cdot\theta$: $10\pi-6\pi=12\theta$, so $12\theta=4\pi$ and $\theta=\dfrac{\pi}{3}$.",
        1: r"From $r\theta=6\pi$: $r=\dfrac{6\pi}{\pi/3}=18$ cm, and the outer radius is $R=18+12=30$ cm.",
        2: r"The area between the arcs is $\dfrac12\theta\left(R^{2}-r^{2}\right)=\dfrac12\cdot\dfrac{\pi}{3}(900-324)=96\pi$, i.e. $\boxed{96\pi}$ (C).",
    }),
    dict(no=14, steps={
        0: r"The centre is $(2,-3)$ with radius $5$. Distance from $(7,9)$ to the centre: $d=\sqrt{(7-2)^{2}+(9+3)^{2}}=\sqrt{25+144}=13$.",
        1: r"The shortest distance is $13-5=\boxed{8}$ (C). (The longest would be $13+5=18$, which is not what is asked.)",
    }),
    dict(no=17, steps={
        0: r"Multiply by the conjugate: $\dfrac{2x+1-9}{(x-4)\left(\sqrt{2x+1}+3\right)}=\dfrac{2(x-4)}{(x-4)\left(\sqrt{2x+1}+3\right)}=\dfrac{2}{\sqrt{2x+1}+3}$.",
        1: r"Letting $x\to4$: $\dfrac{2}{3+3}=\boxed{\dfrac13}$ (B).",
    }),
    # 试卷二 乙组
    dict(no=12, sec="p2b", steps={
        0: r"$x^{2}<9$ gives $-3<x<3$; the second inequality rearranges to $x^{2}+x-2>0$, i.e. $(x+2)(x-1)>0$, so $x<-2$ or $x>1$. Intersecting: $\boxed{(-3,-2)\cup(1,3)}$.",
        1: r"$A=\begin{pmatrix}6&1\\17&3\end{pmatrix}$ has $\det A=18-17=1$, so $A^{-1}=\begin{pmatrix}3&-1\\-17&6\end{pmatrix}$. Then $\dbinom xy=A^{-1}\dbinom{11}{31}=\dbinom{33-31}{-187+186}=\dbinom{2}{-1}$, i.e. $\boxed{x=2,\ y=-1}$.",
        2: r"$\sqrt{7-4\sqrt3}=\sqrt{(2-\sqrt3)^{2}}=2-\sqrt3$ (positive). Hence $\dfrac{\sqrt6}{2-\sqrt3}=\sqrt6\left(2+\sqrt3\right)=\boxed{2\sqrt6+3\sqrt2}$.",
    }),
    dict(no=15, sec="p2b", steps={
        0: r"Seat the boys first: $(5-1)!=4!=24$ circular arrangements. The $4$ girls go into $4$ of the $5$ gaps, order mattering: ${}_{5}P_{4}=120$. Total $=24\times120=\boxed{2880}$.",
        1: r"There are $100-1-5-20=74$ prizes of RM1, so $E=\dfrac{1(1000)+5(100)+20(10)+74(1)}{100}=\dfrac{1774}{100}=\boxed{\text{RM}17.74}$.",
        2: r"Taking class mid-points $57,62,67,72,77,82,87$: $\sum fx=114+186+1005+720+539+738+348=3650$, so $\bar x=\dfrac{3650}{50}=\boxed{73.00}$.",
        3: r"Using squared deviations, $\sum f(x-\bar x)^{2}=3050$, so the variance is $\dfrac{3050}{50}=61$ and the standard deviation is $\sqrt{61}\approx\boxed{7.81}$.",
    }),
    dict(no=16, sec="p2b", steps={
        0: r"$y'=6x-6=6$ gives $x=2$, and $y=12-12+2=2$, so $P(2,2)$. The normal has gradient $-\dfrac16$: $y-2=-\dfrac16(x-2)$, i.e. $\boxed{x+6y-14=0}$.",
        1: r"By the product rule, $y'=\sqrt{4+2x^{2}}+x\cdot\dfrac{2x}{\sqrt{4+2x^{2}}}=\dfrac{4+2x^{2}+2x^{2}}{\sqrt{4+2x^{2}}}=\dfrac{4\left(1+x^{2}\right)}{\sqrt{4+2x^{2}}}$.",
        2: r"The proof shows $\dfrac{1+x^{2}}{\sqrt{4+2x^{2}}}=\dfrac14y'$, so the integral is $\dfrac14\left[x\sqrt{4+2x^{2}}\right]_{0}^{4}=\dfrac14\left(4\sqrt{36}-0\right)=\boxed{6}$.",
    }),
]

apply("2026-peihua", P)