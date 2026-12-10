# -*- coding: utf-8 -*-
"""2026 日新 I 英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=3, steps={
        0: r"The remainder on division by $(x+1)$ is the old remainder evaluated at $x=-1$: $2(-1)-1=-3$, so $f(-1)=-3$.",
        1: r"Let the new remainder be $ax+b$. Then $-a+b=-3$ (from $x=-1$) and $3a+b=5$ (from $f(3)=5$).",
        2: r"Solving: $4a=8$, so $a=2$ and $b=-1$. The remainder is $\boxed{2x-1}$ (C).",
    }),
    dict(no=5, steps={
        0: r"Expand the general term: $a_{k}=(k+1)(k-1)-2k=k^{2}-1-2k=k^{2}-2k-1$.",
        1: r"Sum term by term. $\sum_{k=11}^{50}k^{2}=42925-385=42540$, $\sum_{k=11}^{50}k=1275-55=1220$, and the constant $-1$ is taken $40$ times.",
        2: r"So the sum is $42540-2(1220)-40=42540-2440-40=\boxed{40060}$ (A).",
    }),
    dict(no=7, steps={
        0: r"The determinant of $A=\begin{pmatrix}2&3\\1&2\end{pmatrix}$ is $1$, so $A^{-1}=\begin{pmatrix}2&-3\\-1&2\end{pmatrix}$.",
        1: r"$X=A^{-1}B=\begin{pmatrix}2&-3\\-1&2\end{pmatrix}\begin{pmatrix}3&13\\1&8\end{pmatrix}=\begin{pmatrix}6-3&26-24\\-3+2&-13+16\end{pmatrix}=\begin{pmatrix}3&2\\-1&3\end{pmatrix}$.",
        2: r"$\boxed{\begin{pmatrix}3&2\\-1&3\end{pmatrix}}$ (B).",
    }),
    dict(no=10, steps={
        0: r"Changing base: $\log2=\dfrac{\log x}{\log_{2}x}=\dfrac{\log x}{a}$ and $\log5=\dfrac{\log x}{b}$.",
        1: r"Since $\log2+\log5=\log10=1$, we get $\log x\left(\dfrac1a+\dfrac1b\right)=1$, so $\log x=\dfrac{ab}{a+b}$.",
        2: r"$\log(100x)=2+\log x=\dfrac{2(a+b)+ab}{a+b}$, i.e. $\boxed{\text{A}}$.",
    }),
    dict(no=11, steps={
        0: r"$130^{\circ}$ is in the second quadrant, so $\cot130^{\circ}=-\cot50^{\circ}$.",
        1: r"From $\cos50^{\circ}=\dfrac ab$ in a right triangle, the adjacent side is $a$ and the hypotenuse $b$, so the opposite side is $\sqrt{b^{2}-a^{2}}$ and $\cot50^{\circ}=\dfrac{a}{\sqrt{b^{2}-a^{2}}}$.",
        2: r"Hence $\cot130^{\circ}=\boxed{-\dfrac{a}{\sqrt{b^{2}-a^{2}}}}$ (C).",
    }),
    dict(no=13, steps={
        0: r"The largest angle faces the longest side $32$: $\cos C=\dfrac{16^{2}+21^{2}-32^{2}}{2\cdot16\cdot21}=\dfrac{256+441-1024}{672}$.",
        1: r"$\cos C=-\dfrac{327}{672}\approx-0.4866$.",
        2: r"$C\approx\boxed{119.12^{\circ}}$ (A). A negative cosine means an obtuse angle; options B, C and D are all blunter than $120^{\circ}$ and can be ruled out at once.",
    }),
    dict(no=14, steps={
        0: r"Seat the four women first: $(4-1)!=3!=6$ circular arrangements.",
        1: r"This leaves $4$ gaps, and the two men must take two different gaps with order mattering: $4\times3=12$.",
        2: r"Total $=6\times12=\boxed{72}$ (B).",
    }),
    dict(no=17, steps={
        0: r"Multiply by the conjugate: $\dfrac{\sqrt{x+16}-4}{x}\cdot\dfrac{\sqrt{x+16}+4}{\sqrt{x+16}+4}=\dfrac{x}{x\left(\sqrt{x+16}+4\right)}=\dfrac{1}{\sqrt{x+16}+4}$.",
        1: r"Letting $x\to0$ gives $\dfrac{1}{4+4}=\dfrac18$, i.e. $\boxed{\dfrac18}$ (C).",
    }),
    dict(no=18, steps={
        0: r"Product to sum: $2\cos4x\cos2x=\cos(4x+2x)+\cos(4x-2x)=\cos6x+\cos2x$.",
        1: r"Integrate each term: $\displaystyle\int\cos6x\,dx=\dfrac{\sin6x}{6}$ and $\displaystyle\int\cos2x\,dx=\dfrac{\sin2x}{2}$.",
        2: r"So the answer is $\boxed{\dfrac16\sin6x+\dfrac12\sin2x+C}$ (A).",
    }),
    dict(no=20, steps={
        0: r"Substitute $u=\pi x$, so $dx=\dfrac{du}{\pi}$; as $x$ runs from $0$ to $\dfrac{2}{\pi}$, $u$ runs from $0$ to $2$.",
        1: r"The integral becomes $\dfrac{1}{\pi}\displaystyle\int_{0}^{2}f(u)\,du$.",
        2: r"$=\dfrac{4\pi}{\pi}=\boxed{4}$ (D).",
    }),
]

apply("2026-jitsin-I", P)