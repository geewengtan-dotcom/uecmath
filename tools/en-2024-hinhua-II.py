# -*- coding: utf-8 -*-
"""2024 兴华 II（正卷）英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=2, steps={
        0: r"Adding the two given equations: $a+b=(\cos^{-1}x+\sin^{-1}x)+(\sin^{-1}y-\cos^{-1}y)=\dfrac{\pi}{2}+\left(2\sin^{-1}y-\dfrac{\pi}{2}\right)=2\sin^{-1}y$.",
        1: r"So the required value is $\sin(a+b)=\sin a\cos b+\cos a\sin b=ab+\sqrt{1-a^{2}}\sqrt{1-b^{2}}$, taking the positive roots since $x,y>0$ make both angles acute.",
        2: r"$\boxed{\text{A}}$.",
    }),
    dict(no=4, steps={
        0: r"The centre of the base is $\dfrac{230.37}{2}=115.185$ m from the midpoint of each edge; this is the horizontal leg.",
        1: r"The slant face rises $146.59$ m over that run, so $\tan\theta=\dfrac{146.59}{115.185}=1.2726$.",
        2: r"$\theta=51.843^{\circ}=51^{\circ}50'$, i.e. $\boxed{\text{D}}$.",
    }),
    dict(no=7, steps={
        0: r"The fourth term uses $r=3$: $\dbinom{1/2}{3}=\dfrac{\frac12\left(-\frac12\right)\left(-\frac32\right)}{6}=\dfrac{1}{16}$.",
        1: r"With $\sqrt{a-3x}=\sqrt a\left(1-\dfrac{3x}{a}\right)^{1/2}$, the fourth term's coefficient is $\dfrac{1}{16}\left(-\dfrac{3}{a}\right)^{3}\sqrt a=-\dfrac{27}{16a^{5/2}}$.",
        2: r"Equating magnitudes: $\dfrac{27}{16a^{5/2}}=\dfrac{27}{512}$, so $a^{5/2}=32$ and $a=32^{2/5}=4$.",
        3: r"$\boxed{4}$ (A).",
    }),
    dict(no=9, steps={
        0: r"Substituting $x=1$: the left side is $\dfrac{5-2}{(1+1+1)(2+1)}=\dfrac{3}{9}=\dfrac13$, while the right side is $\dfrac{A+B}{3}+\dfrac{C}{3}=\dfrac{A+B+C}{3}$.",
        1: r"Hence $A+B+C=3\times\dfrac13=\boxed{1}$ (A). One substitution is enough — there is no need to solve for $A$, $B$ and $C$ separately.",
    }),
    dict(no=10, steps={
        0: r"Here $x$ is the number of Year-2 students, so $\dfrac{3000}{x}$ is the average donation of a Year-2 student. In the second term the denominator $(1-20\%)x$ therefore must be the number of Year-3 students.",
        1: r"That means $N_{3}=0.8N_{2}$, i.e. 'the number of Year-3 students is $20\%$ fewer than the number of Year-2 students' — option C.",
        2: r"$\boxed{\text{C}}$.",
    }),
    dict(no=11, steps={
        0: r"Rewrite the two lines as $y=\dfrac43x+\cdots$ and $y=-\dfrac43x+\cdots$; comparing with the asymptotes $y=\pm\dfrac{b}{a}x$ of the hyperbola gives $\dfrac{b}{a}=\dfrac43$.",
        1: r"$e=\sqrt{1+\dfrac{b^{2}}{a^{2}}}=\sqrt{1+\dfrac{16}{9}}=\dfrac53$.",
        2: r"$\boxed{\dfrac53}$ (D).",
    }),
    dict(no=12, steps={
        0: r"The string is the constant sum of focal distances, so $2a=1.2$ m and $a=0.6$ m. The two fixed ends are the foci, so $2c=0.8$ m and $c=0.4$ m.",
        1: r"$e=\dfrac{c}{a}=\dfrac{0.4}{0.6}=\dfrac23$.",
        2: r"$\boxed{\dfrac23}$ (B).",
    }),
    dict(no=13, steps={
        0: r"At $\theta=\dfrac{\pi}{4}$: $x=\cos^{2}\dfrac{\pi}{4}=\dfrac12$ and $y=3\tan\dfrac{\pi}{4}-2=1$, so the point is $\left(\dfrac12,1\right)$.",
        1: r"$\dfrac{dx}{d\theta}=-2\sin\theta\cos\theta$ and $\dfrac{dy}{d\theta}=3\sec^{2}\theta$. At $\theta=\dfrac{\pi}{4}$ these are $-1$ and $6$, so $\dfrac{dy}{dx}=\dfrac{dy/d\theta}{dx/d\theta}=-6$.",
        2: r"$y-1=-6\left(x-\dfrac12\right)$, i.e. $6x+y-4=0$.",
        3: r"$\boxed{\text{C}}$.",
    }),
    dict(no=14, steps={
        0: r"Let $P(x_{1},y_{1})$ lie on the ellipse. The tangent at $P$ is $\dfrac{xx_{1}}{144}+\dfrac{yy_{1}}{25}=1$.",
        1: r"Putting $x=0$ gives the $y$-intercept $OT=\left|\dfrac{25}{y_{1}}\right|$, while $M=(0,y_{1})$ gives $OM=|y_{1}|$.",
        2: r"Multiplying, $OM\times OT=|y_{1}|\cdot\left|\dfrac{25}{y_{1}}\right|=25$, independent of where $P$ sits: $\boxed{\text{C}}$.",
    }),
    dict(no=16, steps={
        0: r"Differentiate the volume with respect to depth: $\dfrac{dV}{dh}=9h^{2}-2h+9$, which at $h=6$ equals $324-12+9=321$.",
        1: r"By the chain rule $\dfrac{dV}{dt}=\dfrac{dV}{dh}\cdot\dfrac{dh}{dt}$, so $3=321\dfrac{dh}{dt}$ and $\dfrac{dh}{dt}=\dfrac{1}{107}$ m/s.",
        2: r"$\boxed{\dfrac{1}{107}}$ (A).",
    }),
    dict(no=20, steps={
        0: r"Separate the variables: $\cot y\,dy=\dfrac{2\,dx}{\sqrt{1-4x^{2}}}$.",
        1: r"Integrating both sides: $\ln|\sin y|=\sin^{-1}2x+c$, since $\displaystyle\int\dfrac{2\,dx}{\sqrt{1-4x^{2}}}=\sin^{-1}2x$.",
        2: r"Taking exponentials gives $\sin y=Ke^{\sin^{-1}2x}$; writing the constant as $\dfrac1k$ gives $k\sin y=e^{\sin^{-1}2x}$.",
        3: r"$\boxed{\text{D}}$.",
    }),
    dict(no=21, steps={
        0: r"By the projection formula $a\cos B+b\cos A=c$, so the condition becomes $c=2c-18$ and $c=18$.",
        1: r"By the sine rule $\sin C=\dfrac{c}{2R}=\dfrac{18}{12\sqrt3}=\dfrac{\sqrt3}{2}$, so $C=60^{\circ}$ or $120^{\circ}$.",
        2: r"If $C=60^{\circ}$ then $A+B=120^{\circ}$, and with $A-B=30^{\circ}$ we get $A=75^{\circ}$, which makes $a>c$ — contradicting $c>a$. Hence $C=120^{\circ}$, $A=45^{\circ}$, $B=15^{\circ}$.",
        3: r"$b=2R\sin B=12\sqrt3\cdot\dfrac{\sqrt6-\sqrt2}{4}=9\sqrt2-3\sqrt6\approx7.38$.",
        4: r"From the figure $AB=8$, $AC=6$, $BC=10$, so $8^{2}+6^{2}=10^{2}$ and $\angle BAC=90^{\circ}$. Then $VB=\sqrt{5^{2}+8^{2}}=\sqrt{89}\approx9.434$ and $VC=\sqrt{25+36}=\sqrt{61}\approx7.810$, both independent of $M$.",
        5: r"Only $VM$ varies, and it is shortest when $AM\perp BC$, where $AM=\dfrac{6\times8}{10}=4.8$. Then $VM=\sqrt{25+4.8^{2}}\approx6.931$, so the minimum total is $9.434+7.810+6.931\approx24.18$ m.",
        6: r"$\tan\angle VMA=\dfrac{AV}{AM}=\dfrac{5}{4.8}$, so $\angle VMA\approx46.17^{\circ}$.",
    }),
    dict(no=23, steps={
        0: r"If $7-2x<0$, i.e. $x>\dfrac72$, then the left side $\sqrt{x-3}\geq0$ already exceeds the negative right side, so every such $x$ works.",
        1: r"If $3\leq x\leq\dfrac72$ the right side is non-negative and squaring is safe: $x-3\geq49-28x+4x^{2}$, i.e. $4x^{2}-29x+52\leq0$, $(4x-13)(x-4)\leq0$, so $\dfrac{13}{4}\leq x\leq4$. Intersecting with $x\leq\dfrac72$ leaves $\dfrac{13}{4}\leq x\leq\dfrac72$.",
        2: r"Combining both cases: $\boxed{x\geq\dfrac{13}{4}}$.",
        3: r"The mother must be $I^{A}I^{A}$ (probability $\frac12$), giving a type A child for sure, or $I^{A}I^{O}$ (probability $\frac12$), giving a type A child with probability $\frac12$. Thus $P=\frac12(1)+\frac12\left(\frac12\right)=\frac34$.",
        4: r"Following the official answer: $P(\text{child O})=\dfrac49$ and $P(\text{father O}\cap\text{child O})=\dfrac29$, so $P(\text{father O}\mid\text{child O})=\dfrac{2/9}{4/9}=\dfrac12$.",
    }),
    dict(no=26, steps={
        0: r"Let $y$ be a value in the range and clear the denominator: $y(2x^{2}-3x+9)=x^{2}-3x+1$, i.e. $(2y-1)x^{2}+(3-3y)x+(9y-1)=0$.",
        1: r"For a real $x$ to exist, the discriminant must be non-negative: $(3-3y)^{2}-4(2y-1)(9y-1)\geq0$, which simplifies to $-63y^{2}+26y+5\geq0$, i.e. $(7y+1)(9y-5)\leq0$.",
        2: r"So the range is $\left[-\dfrac17,\dfrac59\right]$.",
        3: r"Base case $n=2$: the left side is $1+\dfrac14=\dfrac54$ and the right side $2-\dfrac12=\dfrac32$, and $\dfrac54<\dfrac32$ holds.",
        4: r"Assume it holds for $n=k$. Then $1+\cdots+\dfrac{1}{k^{2}}+\dfrac{1}{(k+1)^{2}}<2-\dfrac1k+\dfrac{1}{(k+1)^{2}}$. Using the given inequality $\dfrac{1}{(k+1)^{2}}<\dfrac1k-\dfrac1{k+1}$, the right side is below $2-\dfrac1k+\dfrac1k-\dfrac1{k+1}=2-\dfrac{1}{k+1}$.",
        5: r"By mathematical induction the statement holds for all $n\geq2$.",
    }),
    dict(no=29, steps={
        0: r"Differentiate twice: $y'=e^{3x}(3\cos2x-2\sin2x)$ and $y''=e^{3x}(5\cos2x-12\sin2x)$.",
        1: r"Since $y''+ay'+by=0$ holds for all $x$, comparing the coefficients of $\cos2x$ and $\sin2x$ gives $\boxed{a=-6,\ b=13}$.",
        2: r"Integrate by parts with $u=\cot^{-1}x$, $dv=2x\,dx$: $\displaystyle\int_{-1}^{1}2x\cot^{-1}x\,dx=\left[x^{2}\cot^{-1}x\right]_{-1}^{1}+\int_{-1}^{1}\frac{x^{2}}{1+x^{2}}\,dx$.",
        3: r"Now $\left[x^{2}\cot^{-1}x\right]_{-1}^{1}=\dfrac{\pi}{4}-\dfrac{3\pi}{4}=-\dfrac{\pi}{2}$ and $\displaystyle\int_{-1}^{1}\frac{x^{2}}{1+x^{2}}dx=\int_{-1}^{1}\left(1-\frac{1}{1+x^{2}}\right)dx=2-\frac{\pi}{2}$, so the value is $\boxed{2-\pi}$.",
    }),
    dict(no=30, steps={
        0: r"With $6$ strips on $[9.5,12.5]$, $\Delta x=0.5$. Evaluating $y=\sqrt{x-4}\sin x$ at the seven ordinates: $y_{0}=-0.1762$, $y_{1}=-1.3326$, $y_{2}=-2.2428$, $y_{3}=-2.6457$, $y_{4}=-2.3975$, $y_{5}=-1.5177$, $y_{6}=-0.1934$.",
        1: r"Simpson's rule: $\dfrac{0.5}{3}\left[(-0.1762-0.1934)+4(-1.3326-2.6457-1.5177)+2(-2.2428-2.3975)\right]\approx-5.272$.",
        2: r"An area is positive, so the answer is $\boxed{5.272}$ square units.",
        3: r"Differentiate both sides with respect to $x$: $f'(\tan^{-1}2x)\cdot\dfrac{2}{1+4x^{2}}$, while the right side $\dfrac{x}{\sqrt{1+4x^{2}}}$ differentiates to $\dfrac{1}{(1+4x^{2})^{3/2}}$.",
        4: r"Putting $x=0$: $f'(0)\cdot2=1$, so $f'(0)=\dfrac12$.",
    }),
]

apply("2024-hinhua-II", P)