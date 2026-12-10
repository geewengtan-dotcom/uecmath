# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

apply("2026-payfong", [
    dict(no=19, steps={
        0: r"Integrating term by term gives $y=x^{3}-2x^{2}+5x+C$.",
        1: r"The curve passes through $(2,3)$, so $8-8+10+C=3$, giving $C=-7$.",
        2: r"$y=x^{3}-2x^{2}+5x-7$, i.e. (D).",
    }),
    dict(no=20, steps={
        0: r"Reduce the power first: $\cos^{2}4x=\dfrac{1+\cos8x}{2}$.",
        1: r"Integrate term by term, remembering that the $8$ inside the cosine brings a factor $\dfrac18$: $\displaystyle\int\dfrac{1+\cos8x}{2}dx=\dfrac{x}{2}+\dfrac{\sin8x}{16}+C$.",
        2: r"$\boxed{\dfrac12x+\dfrac{\sin8x}{16}+C}$ (C).",
    }),
])