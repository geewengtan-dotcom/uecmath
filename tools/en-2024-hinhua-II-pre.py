# -*- coding: utf-8 -*-
"""2024 兴华 II 预考（pre）英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=7, steps={
        0: r"Let $|\underline b|=k$. Then $|\underline a|=3k$ and $|\underline a+2\underline b|=3k$.",
        1: r"Squaring the last equation: $|\underline a|^{2}+4\,\underline a\cdot\underline b+4|\underline b|^{2}=9k^{2}$.",
        2: r"Substituting the lengths and $\underline a\cdot\underline b=(3k)(k)\cos\theta$: $9k^{2}+12k^{2}\cos\theta+4k^{2}=9k^{2}$, so $12k^{2}\cos\theta=-4k^{2}$.",
        3: r"Since $k\neq0$, $\cos\theta=-\dfrac13$, i.e. $\boxed{\text{B}}$.",
    }),
    dict(no=14, steps={
        0: r"Rotating the axes does not move the point, so its distance from the origin is unchanged: $OP=O'P'$.",
        1: r"Hence $(-3)^{2}+7^{2}=\left(\sqrt{22}\right)^{2}+k^{2}$, i.e. $9+49=22+k^{2}$.",
        2: r"$k^{2}=36$, so $k=\boxed{\pm6}$ (D) — both signs are possible, depending on the angle of rotation.",
    }),
    dict(no=17, steps={
        0: r"$\dfrac{dy}{dt}=-e^{-t}$ and $\dfrac{dx}{dt}=e^{t}+e^{-t}$, so $\dfrac{dy}{dx}=\dfrac{-e^{-t}}{e^{t}+e^{-t}}=-\dfrac{1}{e^{2t}+1}$.",
        1: r"Differentiate that with respect to $t$: $\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)=\dfrac{2e^{2t}}{\left(e^{2t}+1\right)^{2}}$.",
        2: r"Divide by $\dfrac{dx}{dt}=e^{t}+e^{-t}$: $\dfrac{d^{2}y}{dx^{2}}=\dfrac{2e^{2t}}{\left(e^{2t}+1\right)^{2}}\cdot\dfrac{1}{e^{t}+e^{-t}}=\dfrac{2}{\left(e^{t}+e^{-t}\right)^{3}}$.",
        3: r"$\boxed{\text{D}}$.",
    }),
    dict(no=18, steps={
        0: r"The limit is finite while the denominator tends to $0$, so the numerator must also vanish at $x=3$; the quotient is a $\dfrac00$ form and L'Hôpital applies: $\lim\dfrac{2x-a}{1}=6-a=10$, giving $a=-4$.",
        1: r"For the numerator to vanish at $x=3$: $9-3a+b=0$, i.e. $9+12+b=0$, so $b=-21$.",
        2: r"$\boxed{-21}$ (A).",
    }),
    dict(no=19, steps={
        0: r"Split into two standard integrals: $\displaystyle\int\dfrac{2x-1}{x^{2}+4}dx=\int\dfrac{2x}{x^{2}+4}dx-\int\dfrac{1}{x^{2}+4}dx$.",
        1: r"The first piece is a log form: $\displaystyle\int\dfrac{2x}{x^{2}+4}dx=\ln\left(x^{2}+4\right)$ — no modulus needed, since $x^{2}+4>0$.",
        2: r"For the second, substitute $x=2u$: $\displaystyle\int\dfrac{dx}{x^{2}+4}=\dfrac12\tan^{-1}\dfrac x2$.",
        3: r"So the answer is $\boxed{\ln\left(x^{2}+4\right)-\dfrac12\tan^{-1}\dfrac x2+C}$ (C).",
    }),
    dict(no=21, steps={
        0: r"Put the left side over one denominator: $\sec2x+\tan2x=\dfrac{1+\sin2x}{\cos2x}=\dfrac{(\sin x+\cos x)^{2}}{(\cos x-\sin x)(\cos x+\sin x)}=\dfrac{\cos x+\sin x}{\cos x-\sin x}=\dfrac{1+\tan x}{1-\tan x}=\tan\left(\dfrac\pi4+x\right)$.",
        1: r"The equation becomes $\tan\left(\dfrac\pi4+x\right)=\sin\left(\dfrac\pi4+x\right)$, so either $\sin\left(\dfrac\pi4+x\right)=0$, or, after dividing it out, $\cos\left(\dfrac\pi4+x\right)=1$.",
        2: r"Thus $x=n\pi-\dfrac\pi4$ or $x=2n\pi-\dfrac\pi4$, $n\in\mathbb{Z}$.",
        3: r"The centroid divides each median in the ratio $2:1$. The median of the equilateral base is $CM=\sqrt3$, so $CO=\dfrac{2\sqrt3}{3}$, and $DO=\sqrt{2^{2}-\dfrac43}=\sqrt{\dfrac83}\approx\boxed{1.63}$ m.",
        4: r"Let $N$ be the midpoint of $BD$. Then $AN=CN=\sqrt3$ (heights of the equilateral faces) with $AC=2$, so $\cos\angle ANC=\dfrac{3+3-4}{2\cdot3}=\dfrac13$ and $\angle ANC\approx\boxed{70.53^{\circ}}$.",
    }),
    dict(no=22, steps={
        0: r"Take the tangent of both sides, using $\tan^{-1}p+\tan^{-1}q=\tan^{-1}\dfrac{p+q}{1-pq}$: $\dfrac{x+(1-x)}{1-x(1-x)}=\dfrac{2\sqrt{x-x^{2}}}{1-(x-x^{2})}$, which reduces to $1=2\sqrt{x-x^{2}}$.",
        1: r"Squaring: $4x^{2}-4x+1=0$, i.e. $(2x-1)^{2}=0$.",
        2: r"So $x=\boxed{\dfrac12}$; substituting back confirms both sides agree.",
        3: r"By the cosine rule, $BC^{2}=17.89^{2}+35.78^{2}-2(17.89)(35.78)\cos36.87^{\circ}$, giving $BC\approx\boxed{24}$ m.",
        4: r"The three points lie on the circle of maximum range, so $\dfrac{24}{\sin36.87^{\circ}}=2R$ and $R\approx\boxed{20}$ m.",
        5: r"$P=\dfrac{\pi(20)^{2}}{100\times60}=\dfrac{400\pi}{6000}\approx\boxed{0.2094}$.",
    }),
    dict(no=26, steps={
        0: r"$\triangle AF_{1}F_{2}$ is equilateral with side $4$, so $2c=4$ and $c=2$. Also $|AF_{1}|=4$ and $|AF_{1}|=\sqrt{b^{2}+c^{2}}$, so $b^{2}=16-4=12$.",
        1: r"From $c^{2}=a^{2}-b^{2}$: $4=a^{2}-12$, so $a=4$ (the ellipse has $a>b$).",
        2: r"The latus rectum is $\dfrac{2b^{2}}{a}=\dfrac{24}{4}=\boxed{6}$.",
        3: r"With asymptotes $y=\pm\dfrac x2$, write the hyperbola as $(x+2y)(x-2y)=c$. Substituting $(-5,2)$ gives $(-1)(-9)=9$, so $\boxed{x^{2}-4y^{2}=9}$.",
        4: r"A tangent parallel to $2x+y=5$ has the form $y=-2x+c$. Substituting into the hyperbola gives $15x^{2}-16cx+4c^{2}+9=0$; tangency means $\Delta=0$, i.e. $256c^{2}-60(4c^{2}+9)=0$, so $4c^{2}=135$.",
        5: r"Hence $c=\pm\dfrac{3\sqrt{15}}{2}$ and the tangents are $y=-2x\pm\dfrac{3\sqrt{15}}{2}$.",
    }),
    dict(no=29, steps={
        0: r"With six strips on $[0,2]$, $h=\dfrac13$. Evaluating $y=\sqrt{4-x^{2}}$ gives $y_{0}=2$, $y_{1}=1.9720$, $y_{2}=1.8856$, $y_{3}=1.7321$, $y_{4}=1.4907$, $y_{5}=1.1055$, $y_{6}=0$.",
        1: r"Trapezoidal rule: $A\approx\dfrac{1/3}{2}\left[2+0+2(1.9720+1.8856+1.7321+1.4907+1.1055)\right]=\dfrac{1/3}{2}\left[2+2(8.1859)\right]$.",
        2: r"$A\approx\boxed{3.062}$. It falls short of the true quarter-circle area $\pi\approx3.142$ because the chords lie inside the arc.",
        3: r"At the intersection $\sqrt3\sin\theta=3\cos\theta$, so $\tan\theta=\sqrt3$ and $\theta=\dfrac\pi3$.",
        4: r"Split the region at the intersection: $A=\dfrac12\displaystyle\int_{0}^{\pi/3}3\sin^{2}\theta\,d\theta+\dfrac12\int_{\pi/3}^{\pi/2}9\cos^{2}\theta\,d\theta$.",
        5: r"Using $\sin^{2}\theta=\dfrac{1-\cos2\theta}{2}$ and $\cos^{2}\theta=\dfrac{1+\cos2\theta}{2}$ gives $A=\dfrac{5\pi}{8}-\dfrac{3\sqrt3}{4}\approx\boxed{0.665}$.",
    }),
]

apply("2024-hinhua-II-pre", P)