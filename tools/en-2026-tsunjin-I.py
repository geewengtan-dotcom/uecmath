# -*- coding: utf-8 -*-
"""2026 循人 I 英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=4, steps={
        0: r"Let $u=\log_{3}x$; then $\log_{x}3=\dfrac1u$ and the equation becomes $u+\dfrac8u=6$, i.e. $u^{2}-6u+8=0$.",
        1: r"$u=2$ or $u=4$, so $x=3^{2}$ or $x=3^{4}$, giving $s=2$ and $t=4$.",
        2: r"$st=\boxed{8}$ (D). The question asks for the product of the exponents, not the sum of the $u$'s.",
    }),
    dict(no=5, steps={
        0: r"Let $p$: Xiao Ming goes to Kuala Lumpur; $q$: Xiao Wang goes to Penang. The premises are $p\Rightarrow q$ and $\lnot q$.",
        1: r"From $p\Rightarrow q$ together with $\lnot q$, modus tollens gives $\lnot p$.",
        2: r"So Xiao Ming did not go to Kuala Lumpur, i.e. $\boxed{\text{B}}$. Arguing backwards from $q$ to $p$ is the common mistake here.",
    }),
    dict(no=6, steps={
        0: r"Let $A(a,0)$ and $B(0,b)$. Since $P$ divides $AB$ internally in $5:3$, $P=\dfrac{3A+5B}{3+5}=\dfrac{3A+5B}{8}$.",
        1: r"Matching coordinates: $\dfrac{3a}{8}=-4$, so $a=-\dfrac{32}{3}$; and $\dfrac{5b}{8}=3$, so $b=\dfrac{24}{5}$.",
        2: r"From $\dfrac xa+\dfrac yb=1$ this simplifies to $\boxed{9x-20y+96=0}$ (D).",
    }),
    dict(no=7, steps={
        0: r"Complete the squares: $(x-5)^{2}+(y+1)^{2}=10+25+1=36$, so the centre is $(5,-1)$ with radius $6$.",
        1: r"Distance from $Q(-7,4)$ to the centre: $|QO|=\sqrt{12^{2}+5^{2}}=13$.",
        2: r"The greatest distance is $13+6=\boxed{19}$ (D). The value $13$ alone is only the distance to the centre — that is option C, the trap.",
    }),
    dict(no=9, steps={
        0: r"Without the card $6$: three cards from $0,1,2,3,4,5,7,8$ give $8\cdot7\cdot6-7\cdot6=336-42=294$ valid three-digit numbers (the subtraction removes those starting with $0$).",
        1: r"With the card $6$: the other two come from the remaining $8$ cards, giving $C_{2}^{8}\cdot3!=168$; removing the $14$ starting with $0$ leaves $154$, and since the $6$ may be read as $9$ this doubles to $308$.",
        2: r"Total $294+308=\boxed{602}$ (A). There is only one $6$ card, so a single number can never contain both a $6$ and a $9$.",
    }),
    dict(no=10, steps={
        0: r"Both $60$ and $80$ lie one standard deviation from the mean of $70$, so the required probability is $P(-1<Z<1)$.",
        1: r"From the table $P(Z>1)=0.1587$, so $P(-1<Z<1)=1-2(0.1587)=0.6826$.",
        2: r"That is about $\boxed{68\%}$ (C).",
    }),
    dict(no=13, steps={
        0: r"Differentiate implicitly: $2x+y+xy'=0$, so $y'=-\dfrac{2x+y}{x}$.",
        1: r"At $(2,-1)$: $y'=-\dfrac{4-1}{2}=-\dfrac32$.",
        2: r"$y+1=-\dfrac32(x-2)$, i.e. $\boxed{3x+2y-4=0}$ (D).",
    }),
    dict(no=14, steps={
        0: r"Let $u=f(2x)$; then $du=2f'(2x)\,dx$, so $f'(2x)\,dx=\dfrac12du$.",
        1: r"The integral becomes $\dfrac12\displaystyle\int\dfrac{du}{u}=\dfrac12\ln|u|+C=\dfrac12\ln\left|f(2x)\right|+C$.",
        2: r"So the answer is $\boxed{\dfrac12\ln\left|f(2x)\right|+C}$ (A).",
    }),
]

apply("2026-tsunjin-I", P)