# -*- coding: utf-8 -*-
"""培风（2026-payfong）英文解答补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=5, steps={
        0: r"Write $a$ for the first term and $d$ for the common difference: $(a+d)+(a+4d)=2a+5d=20$ and $(a+2d)+(a+8d)=2a+10d=10$.",
        1: r"Subtracting the two equations gives $5d=-10$, so $d=-2$; then $2a=20-5(-2)=30$, so $a=15$.",
        2: r"$a_{2}=a+d=15-2=\boxed{13}$, i.e. (B).",
    }),
    dict(no=7, steps={
        0: r"The constant $1$ is added $10$ times (for $n=2,\dots,11$), so $\displaystyle\sum_{n=2}^{11}\left(\dfrac{n^{2}}{3}+1\right)=\dfrac13\sum_{n=2}^{11}n^{2}+10$.",
        1: r"$\sum_{n=1}^{11}n^{2}=\dfrac{11\cdot12\cdot23}{6}=506$, so the sum from $n=2$ onwards is $506-1=505$.",
        2: r"Hence $\dfrac{505}{3}+10=\dfrac{505+30}{3}=\dfrac{535}{3}$, i.e. $\boxed{\dfrac{535}{3}}$ (D).",
    }),
    dict(no=9, steps={
        0: r"Expand along the first row: $1\cdot(-q-p)+0\cdot(\cdots)+(-2)\cdot(-2p+3)=-q-p+4p-6=3p-q-6$.",
        1: r"The condition $3p-q=7$ turns this into $7-6=1$ — the messy entries never need to be evaluated separately.",
        2: r"$\boxed{1}$ (C).",
    }),
    dict(no=10, steps={
        0: r"Arc length $=r\theta$, so the major arc gives $\theta_{\text{major}}=\dfrac{20}{5}=4$ radians $=\dfrac{720^{\circ}}{\pi}\approx229.18^{\circ}$.",
        1: r"The $\theta$ marked in the figure sits on the minor-arc side, so $\theta=360^{\circ}-229.18^{\circ}$.",
        2: r"$=\boxed{130.82^{\circ}}$ (C). The only trap here is that the $20\text{ cm}$ belongs to the major arc, not to the whole circumference.",
    }),
    dict(no=11, steps={
        0: r"Since $\sec(\pi-x)=-\sec x$, squaring removes the minus sign: $\sec^{2}(\pi-x)=\sec^{2}x$.",
        1: r"Using $\tan x=\dfrac{1}{\cot x}=\dfrac1k$: $\sec^{2}x=1+\tan^{2}x=1+\dfrac{1}{k^{2}}=\dfrac{k^{2}+1}{k^{2}}$.",
        2: r"$\boxed{\dfrac{1+k^{2}}{k^{2}}}$ (D).",
    }),
    dict(no=12, steps={
        0: r"The smallest angle is opposite the shortest side, $2$: $\cos\theta=\dfrac{3^{2}+4.5^{2}-2^{2}}{2\cdot3\cdot4.5}$.",
        1: r"$=\dfrac{9+20.25-4}{27}=\dfrac{25.25}{27}\approx0.9352$.",
        2: r"$\theta\approx\boxed{20.74^{\circ}}$ (A).",
    }),
    dict(no=14, steps={
        0: r"Drawing a ball that is not green means red or yellow, so $\dfrac{8+n}{13+n}=0.75$.",
        1: r"$8+n=9.75+0.75n$, hence $0.25n=1.75$ and $n=7$.",
        2: r"With $20$ balls in total, $P(\text{red})=\dfrac{8}{20}=\boxed{0.4}$ (A).",
    }),
    dict(no=21, labels={0: "Substitution", 1: "Back-substitute", 2: "Answer"}, steps={
        0: r"Let $u=x^{2}-2x$. The equation becomes $2u^{2}-3u-9=0$, which factorises as $(2u+3)(u-3)=0$, so $u=3$ or $u=-\dfrac32$.",
        1: r"For $u=3$: $x^{2}-2x-3=0$, i.e. $(x-3)(x+1)=0$, so $x=3$ or $x=-1$. For $u=-\dfrac32$: $x^{2}-2x+\dfrac32=0$ has discriminant $4-6=-2<0$, so it yields no real root.",
        2: r"$x=3$ or $x=-1$.",
    }),
    dict(no=22, labels={0: "(a)", 1: "(b)", 2: "Answer"}, steps={
        0: r"Each slant face is equilateral with base edge $4$, so the slant edge $VA=4$. The base diagonal is $AC=4\sqrt2$, hence $OA=2\sqrt2$. Then $VO=\sqrt{VA^{2}-OA^{2}}=\sqrt{16-8}=2\sqrt2\approx2.83$.",
        1: r"Let $M$ be the midpoint of $AB$. Then $VM\perp AB$ and $OM\perp AB$, so $\angle VMO$ is the required angle between the planes. $VM$ is the height of the equilateral triangle of side $4$, so $VM=2\sqrt3$; $OM$ is half the base edge, so $OM=2$. Thus $\cos\angle VMO=\dfrac{OM}{VM}=\dfrac{2}{2\sqrt3}=\dfrac{1}{\sqrt3}$ and $\angle VMO=54.74^{\circ}$.",
        2: r"$VO=2\sqrt2\approx2.83$; the angle between the planes is $54.74^{\circ}$.",
    }),
    dict(no=23, labels={0: "Midpoint", 1: "Gradient", 2: "Answer"}, steps={
        0: r"Midpoint: $M\left(\dfrac{-4+4}{2},\dfrac{1-3}{2}\right)=(0,-1)$.",
        1: r"$m_{AB}=\dfrac{-3-1}{4-(-4)}=-\dfrac12$, so the perpendicular bisector has gradient $m=2$.",
        2: r"$y-(-1)=2(x-0)$, i.e. $y=2x-1$ or $2x-y-1=0$.",
    }),
    dict(no=24, labels={0: "(a)", 1: "(b)", 2: "Answer"}, steps={
        0: r"The modal class is $60-69$ (frequency $12$), with frequency $8$ in the class before it and $7$ in the class after. Mode $=60+\dfrac{12-8}{(12-8)+(12-7)}\times10=60+\dfrac49\times10=64.44$.",
        1: r"Cumulative frequencies are $2,7,15,27$, so the $20$th student lies in the class $60-69$. Median $=60+\dfrac{20-15}{12}\times10=64.17$.",
        2: r"Mode $64.44$; median $64.17$.",
    }),
    dict(no=25, labels={0: "Differentiate", 1: "Substitute the point", 2: "Answer"}, steps={
        0: r"Differentiate both sides with respect to $x$: $y^{2}+2xy\dfrac{dy}{dx}-\left(2xy+x^{2}\dfrac{dy}{dx}\right)=0$, which rearranges to $\dfrac{dy}{dx}=\dfrac{2xy-y^{2}}{2xy-x^{2}}$.",
        1: r"At $(1,2)$: numerator $=2(1)(2)-4=0$, denominator $=4-1=3$, so the gradient is $m=0$.",
        2: r"A gradient of $0$ means a horizontal tangent, so the tangent is the line $y=2$.",
    }),
    dict(no=26, labels={0: "(a)", 1: "(b)", 2: "(c)(i)", 3: "(c)(ii)", 4: "Answer"}, steps={
        0: r"The domain requires $x\geq\dfrac12$. Move one square root across and square: $2x-1=9-6\sqrt{x+3}+x+3$, so $6\sqrt{x+3}=13-x$. Squaring again gives $x^{2}-62x+61=0$, i.e. $(x-1)(x-61)=0$. For $x=61$ the right-hand side $13-x$ is negative, so it is extraneous; substituting $x=1$ back gives $1+2=3$, which holds.",
        1: r"Let $t=\log_{4}x$; then $\log_{x}4=\dfrac1t$ and the equation becomes $2t-\dfrac3t=5$, i.e. $2t^{2}-5t-3=0$, $(2t+1)(t-3)=0$. So $t=3$ or $t=-\dfrac12$, giving $x=4^{3}=64$ or $x=4^{-1/2}=\dfrac12$.",
        2: r"Write $f(x)=\dfrac{(2x-3)+6}{2x-3}=1+\dfrac{6}{2x-3}$. Since $\dfrac{6}{2x-3}$ is never $0$, the range is $\{y:y\neq1,\ y\in R\}$.",
        3: r"Put $y=\dfrac{2x+3}{2x-3}$; then $2xy-3y=2x+3$, so $x(2y-2)=3y+3$ and $x=\dfrac{3(y+1)}{2(y-1)}$. Hence $f^{-1}(x)=\dfrac{3(x+1)}{2(x-1)}$ with $x\neq1$.",
        4: r"(a) $x=1$; (b) $x=64$ or $x=\dfrac12$; (c)(i) $y\neq1$; (c)(ii) $f^{-1}(x)=\dfrac{3(x+1)}{2(x-1)}$.",
    }),
    dict(no=27, labels={0: "(a)", 1: "(b)(i)", 2: "(b)(ii)", 3: "Answer"}, steps={
        0: r"The deposit is made at the start of each year and there are $10$ deposits, so this is an annuity due: $A=3000(1.03)\cdot\dfrac{1.03^{10}-1}{0.03}$. Now $1.03^{10}=1.343916$, so $\dfrac{0.343916}{0.03}=11.4639$; multiplying by $1.03$ gives $11.8078$. Hence $A=3000\times11.8078=\text{RM}35\,423.44$.",
        1: r"The three boundary lines are $x+3y=3$, $x-4y+4=0$ and $2x-y-6=0$. Solving them in pairs gives the vertices $(0,1)$, $(3,0)$ and $(4,2)$; $R$ is the triangle with these three vertices.",
        2: r"Evaluate $z=x-y$ at the three vertices: $(0,1)\to-1$, $(3,0)\to3$, $(4,2)\to2$. The minimum is $-1$, attained at $(0,1)$.",
        3: r"(a) RM 35 423.44; (b)(ii) the point $(0,1)$, minimum value $-1$.",
    }),
    dict(no=28, labels={0: "(a)(i)", 1: "(a)(ii)", 2: "(b)", 3: "Answer"}, steps={
        0: r"By the cosine rule, $\cos A=\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\dfrac{12.96+36-23.04}{2(3.6)(6)}=\dfrac{25.92}{43.2}=0.6$, so $\angle A=53.13^{\circ}$.",
        1: r"Area $=\dfrac12bc\sin A=\dfrac12(3.6)(6)(0.8)=8.64$.",
        2: r"$R=\sqrt{1^{2}+(\sqrt3)^{2}}=2$ and $\tan\alpha=\dfrac{\sqrt3}{1}$, so $\alpha=60^{\circ}$ and $\cos x+\sqrt3\sin x=2\cos(x-60^{\circ})$. The equation becomes $\cos(x-60^{\circ})=\dfrac12$, so $x-60^{\circ}=60^{\circ}$ or $300^{\circ}$, giving $x=120^{\circ}$ or $x=360^{\circ}$; the latter is outside $0^{\circ}<x<360^{\circ}$ and is rejected.",
        3: r"(a)(i) $53.13^{\circ}$; (a)(ii) $8.64$; (b) $2\cos(x-60^{\circ})$, $x=120^{\circ}$.",
    }),
    dict(no=29, labels={0: "(a)(i)", 1: "(a)(ii)", 2: "(b)", 3: "(c)", 4: "Answer"}, steps={
        0: r"Standardise: $Z=\dfrac{680-800}{80}=-1.5$, so $P(Z\geq-1.5)=P(Z\leq1.5)=0.9332$.",
        1: r"$150\times0.9332=139.98$, i.e. about $140$ mangoes.",
        2: r"The remaining prizes are $50-1-8-20=21$ of RM5. Then $E=\dfrac{1000+8(200)+20(50)+21(5)}{50}=\dfrac{1000+1600+1000+105}{50}=\dfrac{3705}{50}=\text{RM}74.10$.",
        3: r"Seat the men first: $(6-1)!=120$ circular arrangements. This leaves $6$ gaps, of which $5$ must be filled by the women so that no two sit together: $P(6,5)=6\times5!=720$. Total $=120\times720=86\,400$.",
        4: r"(a)(i) $0.9332$; (a)(ii) $140$ mangoes; (b) RM 74.10; (c) $86\,400$ ways.",
    }),
    dict(no=30, labels={0: "(a)", 1: "(b)(i)", 2: "(b)(ii)", 3: "(b)(iii)", 4: "Answer"}, steps={
        0: r"Let the centre be $(h,0)$. Equal distances to $A$ and $B$ give $(h+4)^{2}+1=h^{2}+9$, i.e. $8h+17=9$, so $h=-1$. Then $r^{2}=(-1-0)^{2}+(-3-0)^{2}=10$ and the circle is $(x+1)^{2}+y^{2}=10$.",
        1: r"Complete the squares: $x^{2}-8x+16+y^{2}+6y+9=11+25$, i.e. $(x-4)^{2}+(y+3)^{2}=36$. The centre is $(4,-3)$ and the radius is $6$.",
        2: r"Distance from $A(-4,2)$ to the centre: $d=\sqrt{(4+4)^{2}+(-3-2)^{2}}=\sqrt{64+25}=\sqrt{89}\approx9.43$. The farthest point is $d+r=9.43+6=15.43$ away, the nearest is $d-r=9.43-6=3.43$.",
        3: r"Tangency means the distance from the centre to the line equals the radius: $\dfrac{|3(4)-4(-3)+k|}{\sqrt{3^{2}+4^{2}}}=\dfrac{|24+k|}{5}=6$, so $|24+k|=30$ and $k=6$ or $k=-54$.",
        4: r"(a) $(x+1)^{2}+y^{2}=10$; (b)(i) centre $(4,-3)$, radius $6$; (b)(ii) farthest $15.43$, nearest $3.43$; (b)(iii) $k=6$ or $k=-54$.",
    }),
    dict(no=31, labels={0: "(a)", 1: "(b)", 2: "(c)", 3: "Answer"}, steps={
        0: r"By the product rule, $f'(x)=6xe^{3x}+9x^{2}e^{3x}=3xe^{3x}(2+3x)$, whose zeros are $x=0$ and $x=-\dfrac23$. Since $e^{3x}>0$, the sign of $f'$ follows $3x(2+3x)$: positive for $x<-\dfrac23$, negative for $-\dfrac23<x<0$, positive again for $x>0$. So $f$ increases on $\left(-\infty,-\dfrac23\right)$ and $(0,\infty)$, and decreases on $\left(-\dfrac23,0\right)$.",
        1: r"$V=\dfrac43\pi r^{3}$, so $\dfrac{dV}{dr}=4\pi r^{2}$ and $\dfrac{dV}{dt}=4\pi(8)^{2}(0.015)=3.84\pi\approx12.06\text{ cm}^{3}/\text{min}$.",
        2: r"$y=x^{-1/2}$ gives $\dfrac{dy}{dx}=-\dfrac12x^{-3/2}$. Take $x=100$ with $\delta x=-0.6$: $\dfrac{1}{\sqrt{99.4}}\approx\dfrac{1}{10}+\left(-\dfrac12(100)^{-3/2}\right)(-0.6)=0.1+0.0003=0.1003$.",
        3: r"(a) increasing on $\left(-\infty,-\dfrac23\right)$ and $(0,\infty)$, decreasing on $\left(-\dfrac23,0\right)$; (b) $12.06\text{ cm}^{3}/\text{min}$; (c) $\dfrac{dy}{dx}=-\dfrac12x^{-3/2}$, value $0.1003$.",
    }),
    dict(no=32, labels={0: "(a)", 1: "(a) continued", 2: "(b)", 3: "(b) continued", 4: "Answer"}, steps={
        0: r"Write $y=2(x\ln x)^{-1}$; by the chain rule $\dfrac{dy}{dx}=-2(x\ln x)^{-2}(\ln x+1)=-\dfrac{2(\ln x+1)}{(x\ln x)^{2}}$, so $\dfrac{\ln x+1}{(x\ln x)^{2}}=-\dfrac12\dfrac{dy}{dx}$.",
        1: r"Hence $\displaystyle\int_{2}^{4}\dfrac{\ln x+1}{(x\ln x)^{2}}\,dx=-\dfrac12\left[\dfrac{2}{x\ln x}\right]_{2}^{4}=-\dfrac12\left(\dfrac{2}{4\ln4}-\dfrac{2}{2\ln2}\right)=-\dfrac12\left(\dfrac{1}{4\ln2}-\dfrac{1}{\ln2}\right)=\dfrac{3}{8\ln2}\approx0.5410$.",
        2: r"At the intersections $\dfrac{y^{2}}{2}=y+4$, so $y^{2}-2y-8=0$ and $y=4$ or $y=-2$. Rotating about the $y$-axis with washers: $V=\pi\displaystyle\int_{-2}^{4}\left[(y+4)^{2}-\left(\dfrac{y^{2}}{2}\right)^{2}\right]dy=\pi\int_{-2}^{4}\left(y^{2}+8y+16-\dfrac{y^{4}}{4}\right)dy$.",
        3: r"Integrating term by term and substituting the limits gives $24+48+96-52.8=115.2$, so $V=115.2\pi\approx361.9$.",
        4: r"(a) $\dfrac{dy}{dx}=-\dfrac{2(\ln x+1)}{(x\ln x)^{2}}$, integral $=\dfrac{3}{8\ln2}\approx0.5410$; (b) $115.2\pi\approx361.9$.",
    }),
]

apply("2026-payfong", P)