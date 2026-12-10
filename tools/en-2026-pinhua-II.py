# -*- coding: utf-8 -*-
"""2026 滨华 II 英文解答补写（试卷二 甲组 Q19、乙组 Q21）。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

P = [
    dict(no=19, sec="p2jia", steps={
        0: r"Substitute $x=\sin\theta$, so $dx=\cos\theta\,d\theta$ and $\sqrt{1-x^{2}}=\cos\theta$.",
        1: r"The integrand becomes $\dfrac{(\sin\theta+2)\cos\theta}{\sin^{2}\theta\cos\theta}=\csc\theta+2\csc^{2}\theta$.",
        2: r"Integrating: $\ln\left|\csc\theta-\cot\theta\right|-2\cot\theta+C$.",
        3: r"Since $\csc\theta=\dfrac1x$ and $\cot\theta=\dfrac{\sqrt{1-x^{2}}}{x}$, the answer is $\boxed{\ln\left|\dfrac{1-\sqrt{1-x^{2}}}{x}\right|-\dfrac{2\sqrt{1-x^{2}}}{x}+C}$.",
    }),
    dict(no=21, sec="p2yi", steps={
        0: r"At rest means $v=0$: $e^{t}\sin t=0$ with $e^{t}>0$, so $\sin t=0$ and the first positive solution is $t=\pi$.",
        1: r"$a=v'=e^{t}(\sin t+\cos t)$, so $a(\pi)=e^{\pi}(0-1)=-e^{\pi}\approx-23.14\ \mathrm{m/s^2}$, directed along the negative $x$-axis.",
        2: r"$\displaystyle\int e^{t}\sin t\,dt=\dfrac{e^{t}(\sin t-\cos t)}{2}$.",
        3: r"Displacement $=\left[\dfrac{e^{t}(\sin t-\cos t)}{2}\right]_{0}^{2\pi}=\dfrac{0-e^{2\pi}}{2}-\dfrac{-1}{2}=\dfrac{1-e^{2\pi}}{2}\approx-267.25\ \mathrm{m}$, i.e. along the negative $x$-axis.",
        4: r"$v>0$ on $(0,\pi)$ and $v<0$ on $(\pi,2\pi)$, so the motion reverses: $\displaystyle\int_{0}^{\pi}v=\dfrac{e^{\pi}+1}{2}\approx12.07$ and $\displaystyle\int_{\pi}^{2\pi}v=-\dfrac{e^{2\pi}+e^{\pi}}{2}\approx-279.32$.",
        5: r"Distance is the sum of the magnitudes: $12.07+279.32\approx291.39\ \mathrm{m}$.",
    }),
]

apply("2026-pinhua-II", P)