# -*- coding: utf-8 -*-
"""培风（2026-payfong）提示与另解英文补写。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_patch import apply

H = {
1: r"Think first about what a logarithm's argument must satisfy: it must be positive, and the denominator cannot be zero. Treat $\dfrac{x^{2}-9}{x}$ as a single expression, put it over a common denominator, and watch how the signs of $x^{2}-9$ and $x$ change.",
2: r"You do not need to find $\alpha$ and $\beta$. Use the sum and product of roots to write down $\alpha+\beta$ and $\alpha\beta$, then put $\dfrac{\alpha}{\beta}+\dfrac{\beta}{\alpha}$ over a common denominator so that only those two quantities appear.",
3: r"Let the quotient be $3x+a$ (its leading term must produce $3x^{3}$), multiply out by $x^{2}-x+1$ and compare term by term with $3x^{3}-4x^{2}+px-q$. The remainder is already given; for the $x$-term remember to add the quotient's contribution and the remainder's together.",
4: r"Turn every radical into an index: $\sqrt{y^{3}}=y^{3/2}$ and $\sqrt{\sqrt{y^{3}}}=y^{3/4}$. The numerator multiplies two radicals, so the indices add; then divide by the denominator.",
5: r"Write $a_{2}$, $a_{5}$, $a_{3}$, $a_{9}$ each as $a$ plus a multiple of $d$; that gives two linear equations in two unknowns. Or subtract one equation from the other and see whether $d$ drops out directly.",
6: r"The expansion of a sixth power has $7$ terms and the middle one is the $4$th, i.e. $r=3$. Watch the minus sign in the general term: $\left(-\dfrac{1}{x}\right)^{3}$ is negative.",
7: r"Split the sum into $\dfrac13\sum n^{2}$ and $\sum 1$. For the sum of squares use $\dfrac{n(n+1)(2n+1)}{6}$, but note the lower limit is $n=2$, not $1$.",
8: r"Do not multiply both sides by $x(x+3)$ — you do not know its sign. Move everything to one side, combine into a single fraction, then use a sign chart on the number line.",
9: r"Expanding along the first row is cheapest: $1\cdot\begin{vmatrix}-1&1\\p&q\end{vmatrix}-0+(-2)\cdot\begin{vmatrix}-2&-1\\3&p\end{vmatrix}$. Once expanded the combination $3p-q$ appears — exactly what the question gives you.",
10: r"Note that the $20\text{ cm}$ is the major arc. The whole circumference is $2\pi(5)\approx31.4\text{ cm}$, so the major arc subtends more than $180^{\circ}$, while the $\theta$ in the figure sits on the minor-arc side.",
11: r"Simplify $\sec^{2}(\pi-x)$ first: $\sec(\pi-x)=-\sec x$, and squaring removes the minus sign, so it equals $\sec^{2}x$. Then use $1+\tan^{2}x=\sec^{2}x$ together with $\tan x=\dfrac{1}{\cot x}$.",
12: r"The smallest angle faces the shortest side. The sides are $2$, $3$ and $4.5$, so the angle opposite $2$ is the smallest; substitute into the cosine rule.",
13: r"Arc length between two points on the equator is $s=R\Delta\lambda$, with $\Delta\lambda$ in radians. Take $R\approx6371\text{ km}$, find the difference in longitude, then decide whether $b$ is larger or smaller than $35$.",
14: r"Start from the probability of not drawing green: red plus yellow, $8+n$ balls out of $13+n$. Once $n$ is found, the probability of red is $\dfrac{8}{13+n}$.",
15: r"The coefficient of variation is $\dfrac{\sigma}{\bar x}$, so find the standard deviation $\sigma$ first. The question asks for the variance, so remember to square it.",
16: r"Tangent length formula: $PT^{2}=d^{2}-r^{2}$, where $d$ is the distance from $P$ to the centre. Divide the circle's equation by $3$ to reach standard form, then read off the centre and radius.",
17: r"Use the standard limit $\lim\limits_{u\to0}\dfrac{\sin u}{u}=1$. Build the $5x$ in the denominator: $\dfrac{7x}{\sin5x}=\dfrac75\cdot\dfrac{5x}{\sin5x}$.",
18: r"Expand to $y=2x^{6}-5x^{4}$ first, then differentiate twice and factorise. A point of inflexion needs a change of sign in the second derivative, not merely a zero.",
19: r"Integrate $\dfrac{dy}{dx}$ to get the general $y$, then substitute $(2,3)$ to fix the constant.",
20: r"$\cos^{2}\theta$ cannot be integrated directly. Reduce the power first with $\cos^{2}\theta=\dfrac{1+\cos2\theta}{2}$, where here $\theta=4x$.",
21: r"The same bracket appears twice — that is the signal for a substitution. What you get is a quadratic, so resist expanding it into a quartic.",
22: r"Every slant face is an equilateral triangle of side $4$, so the slant edge $VA=4$. Start from half the base diagonal; for (b) look for a segment perpendicular to the common line $AB$ of the two planes and draw it.",
23: r"A perpendicular bisector needs two things: it passes through the midpoint, and its gradient times that of $AB$ equals $-1$.",
24: r"Both answers come from grouped data, so you cannot simply point at a class. For the mode use the interpolation formula inside the modal class; for the median find first the class containing the $20$th value.",
25: r"$y$ is a function of $x$, so each product needs the product rule and neither factor may lose its $\dfrac{dy}{dx}$. Substitute the point to get the gradient, then notice what kind of gradient it is.",
26: r"(a) Isolate a single square root before squaring, and always substitute back — extraneous roots appear. (b) The two logarithms are reciprocals, so put $t=\log_{4}x$ and it becomes a quadratic. (c) Rewrite the numerator as a multiple of the denominator and the range is immediate.",
27: r"(a) Deposits are made at the start of each year, so every deposit earns one extra year — one more factor of $1.03$ than an ordinary annuity. (b)(ii) The sketch need not be accurate: find the three pairwise intersections and compare $z$ there.",
28: r"(a) With three sides given, reach for the cosine rule; for the area, $\dfrac12bc\sin A$ is faster than Heron. (b) Expand $R\cos(x-\alpha)$ and match coefficients with the left side; $R=\sqrt{1+3}$.",
29: r"(a) Standardise first: $\dfrac{680-800}{80}=-1.5$. (b) Work out how many prizes are RM5, remembering $1+8+20=29$. (c) Fix the men around the circle first ($(6-1)!$), then insert the women into the gaps — it is '5 of the 6 gaps'.",
30: r"(a) Let the centre be $(h,0)$ and use 'equidistant from the two given points'; the $h^{2}$ cancels. (b)(ii) The farthest and nearest points lie on the line from the centre through $A$: add and subtract the radius. (b)(iii) Tangency means the distance from the centre to the line equals the radius; the absolute value gives two branches.",
31: r"(a) Always factorise after differentiating; the sign of $3xe^{3x}(2+3x)$ depends only on $x(2+3x)$ since $e^{3x}>0$. (b) Write the chain rule explicitly: $\dfrac{dV}{dt}=\dfrac{dV}{dr}\cdot\dfrac{dr}{dt}$. (c) Use $x=100$ as the base point with $\delta x=-0.6$.",
32: r"(a) The question is set up for you: the derivative of the given function already contains $\dfrac{\ln x+1}{(x\ln x)^{2}}$, so the integral is $-\dfrac12$ times the difference of the function at the two limits. (b) For rotation about the $y$-axis, write both curves as $x=f(y)$, integrate along $y$, and use $\pi$ times the difference of squares 'right minus left'.",
}

ALT = {
4: ("Try two numbers and the misreading shows itself",
    r"Rather than fighting the radicals, test the options with numbers. Take $x=4,\ y=9$. Read one way, as $\sqrt{xy}\cdot\sqrt{x\sqrt{y^{3}}}\div\sqrt{\sqrt{y^{3}}}$, the expression simplifies to $x\sqrt{y}=4\times3=12$. Substituting $x=4,\ y=9$ into the four options gives A $=\sqrt{36}=6$, B $=9\sqrt{36}=54$, C $=xy=36$, D $=xy^{2}=324$ — none is $12$. Read the same expression another way (second factor as $\sqrt{xy}\cdot\sqrt{x\sqrt{y^{3}}}$) and the value becomes $xy=36$, which matches C exactly. Two readings, two answers — that is why this question is marked 'needs review' rather than forced: someone has to check where the radical bar really ends on the original paper."),
5: ("Subtract the equations, skip the algebra",
    r"Expand $(a_{3}+a_{9})-(a_{2}+a_{5})=10-20$: the left side is $(a_{3}-a_{2})+(a_{9}-a_{5})=d+4d=5d$, so $d=-2$ in one line, without ever touching $a$. Then substitute back into either equation to recover $a$."),
8: ("Check the four endpoints, skip the sign chart",
    r"The four options differ only in whether endpoints are open or closed, so the inequality never has to be solved. $x=-3$ and $x=0$ are zeros of the denominator and must be excluded — B and D write $-3$ as closed, so they are out, leaving A and C. Now try $x=\dfrac92$: the left side is $\dfrac{5}{7.5}=\dfrac23$ and the right side $\dfrac{3}{4.5}=\dfrac23$, equal on both sides, so this endpoint is allowed — C is out and the answer is A. Thirty seconds, against a full common-denominator sign chart."),
10: ("Circumference first, then subtract",
     r"The circumference is $2\pi(5)=10\pi\approx31.416\text{ cm}$. The major arc is $20$, so the minor arc is $31.416-20=11.416\text{ cm}$, and the angle it subtends is $\dfrac{11.416}{5}=2.283\text{ rad}=130.8^{\circ}$. This keeps you from going the wrong way round, which is easy to do when computing $\dfrac{20}{5}=4\text{ rad}$ and then subtracting $2\pi$."),
11: ("Set $x=45^{\circ}$, skip the identities",
     r"Take $x=45^{\circ}$, so $\cot x=1$, i.e. $k=1$; then $\sec^{2}(\pi-45^{\circ})=\sec^{2}135^{\circ}=(\sqrt2)^{2}=2$. Substituting $k=1$ into the four options gives A $=-2$, B $=-\dfrac12$, C $=\dfrac12$, D $=2$. Only D matches. In an exam this beats deriving the identity."),
13: ("Use 'one degree is about 111 km'",
     r"On the equator $1^{\circ}$ of longitude is about $111.3\text{ km}$, since $\dfrac{2\pi R}{360}\approx111.3$. Then $3668.94\div111.3\approx32.96^{\circ}$, i.e. $33^{\circ}$. $B$ is due west of $A$, so $b=35+33=68$. No radians needed."),
15: ("Spot the trap: 1.25 is the standard deviation, not the variance",
     r"$\sigma=3.125\%\times40=1.25$, and that number is sitting in option A — it is there for people who forget to square. The variance is $\sigma^{2}=1.5625$, so the answer is B. When a question asks for a variance and one option is exactly the intermediate result, that option is almost certainly bait."),
17: ("One round of L'Hôpital",
     r"It is a $\dfrac00$ form, so differentiate top and bottom: $\dfrac{7}{5\cos5x}$, and letting $x\to0$ gives $\dfrac75$. One step fewer than manufacturing $\dfrac{5x}{\sin5x}$, which matters in an exam."),
18: ("Beware the false inflexion at $x=0$",
     r"$y''=60x^{2}(x^{2}-1)$ has zeros at $-1,0,1$. But $x^{2}$ is an even factor, so $y''$ keeps the same positive sign on both sides of $x=0$ — no change of sign, so it is not an inflexion point. Only $x=\pm1$ qualify. Option 3 exists for people who just count zeros."),
19: ("One number gives the constant",
     r"All four options share $x^{3}-2x^{2}+5x$ and differ only in the constant. Evaluate that part at $x=2$: $8-8+10=10$. The curve must pass through $(2,3)$, so $10+\text{constant}=3$ and the constant must be $-7$ — that is D at a glance. No integration, no substituting all four options."),
20: ("Differentiate backwards and check one option",
     r"Integrating forwards means reducing the power and matching coefficients, and the $\dfrac12x$ term is easy to lose. Go the other way and differentiate C: $\dfrac12+\dfrac{8\cos8x}{16}=\dfrac{1+\cos8x}{2}=\cos^{2}4x$, which recovers the integrand. A has no $\dfrac12x$ term, so its derivative cannot produce the constant $\dfrac12$; B and D are $\sin^{3}$-type, whose derivatives always carry a $\cos$ factor and cannot recover it either. On a multiple-choice paper, differentiating one option backwards is usually faster than integrating."),
}

items = []
for no in sorted(set(list(H) + list(ALT))):
    it = {"no": no}
    if no in H:
        it["hintEn"] = H[no]
    if no in ALT:
        it["altTitleEn"], it["altBodyEn"] = ALT[no]
    items.append(it)

apply("2026-payfong", items)