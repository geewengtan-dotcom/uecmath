import json

def R(a, b, c, e):
    return {"label": a, "labelEn": b, "text": c, "textEn": e}

def apply(path, S):
    d = json.load(open(path, encoding='utf-8'))
    n = 0
    for q in d['questions']:
        if q.get('section'):
            continue
        if q['no'] in S:
            q['solution'] = [R(*row) for row in S[q['no']]]
            n += 1
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(path, 'patched', n)


I = {}
I[1] = [
    ("除法原理", "Division identity", r"$p(x)=(x^{2}+3x-2)(2x-1)+(3x+1)$。", r"$p(x)=(x^2+3x-2)(2x-1)+(3x+1)$."),
    ("代 $x=\frac12$", r"Substitute $x=\tfrac12$", r"第一项含 $(2x-1)$，代 $\dfrac12$ 后整项为 0。", r"The first product vanishes at $x=\tfrac12$."),
    ("答案", "Answer", r"$p\left(\dfrac12\right)=0+\dfrac32+1=\boxed{\dfrac52}$（D）。", r"$=\boxed{\tfrac52}$ (D)."),
]
I[2] = [
    ("求 $a$", "Find $a$", r"两根之积 $\dfrac{-10}{a}=\dfrac43\cdot\left(-\dfrac52\right)=-\dfrac{10}{3}\Rightarrow a=3$。", r"$a=3$."),
    ("求和", "Sum", r"$\alpha+\beta=\dfrac43-\dfrac52=\dfrac{8-15}{6}$。", r"$=\dfrac{8-15}{6}$."),
    ("答案", "Answer", r"$=\boxed{-\dfrac76}$（A）。", r"$\boxed{-\tfrac76}$ (A)."),
]
I[3] = [
    ("展开", "Expand", r"$(3k+1)^{2}=9k^{2}+6k+1$。", r"$9k^{2}+6k+1$."),
    ("分项求和", "Sum each part", r"$\sum_{1}^{50}k^{2}=42925$，$\sum_{1}^{50}k=1275$。", r"$42925$, $1275$, $50$."),
    ("答案", "Answer", r"$9(42925)+6(1275)+50=386325+7650+50=\boxed{394025}$（D）。", r"$\boxed{394025}$ (D)."),
]
I[4] = [
    ("化角", "Reduce", r"$\tan160^{\circ}=-\tan20^{\circ}$。", r"$=-\tan20^{\circ}$."),
    ("三角形", "Triangle", r"$\sin20^{\circ}=\dfrac ab$：对边 $a$、斜边 $b$，邻边 $\sqrt{b^{2}-a^{2}}$。", r"Adjacent $=\sqrt{b^{2}-a^{2}}$."),
    ("答案", "Answer", r"$\tan160^{\circ}=-\dfrac{a}{\sqrt{b^{2}-a^{2}}}$，即 $\boxed{\text{D}}$。", r"$\boxed{\text{D}}$."),
]
I[5] = [
    ("排顺序", "Order", r"凸四边形的顺序是 $(0,-4)\to(3,0)\to(3,5)\to(x,0)$，不是题面书写顺序。", r"Use the convex order, not the printed order."),
    ("鞋带公式", "Shoelace", r"面积 $=\dfrac12\left|(15-4x)-(-12+5x)\right|=\dfrac12\left|27-9x\right|$。", r"$=\dfrac12|27-9x|$."),
    ("答案", "Answer", r"$|27-9x|=72\Rightarrow x=\boxed{-5\ \text{或}\ 11}$（D）。", r"$x=-5$ or $11$ (D)."),
]
I[6] = [
    ("设概率", "Set up", r"$500p-150(1-p)=32$。", r"$500p-150(1-p)=32$."),
    ("解", "Solve", r"$650p=182$。", r"$650p=182$."),
    ("答案", "Answer", r"$p=\boxed{0.28}$（B）。", r"$p=0.28$ (B)."),
]
I[7] = [
    ("求导", "Differentiate", r"$3x^{2}-y-xy'+2yy'=0$。", r"$3x^{2}-y-xy'+2yy'=0$."),
    ("代点", "Substitute", r"$(1,2)$：$3-2-y'+4y'=0\Rightarrow1+3y'=0$。", r"$1+3y'=0$."),
    ("答案", "Answer", r"$y'=\boxed{-\dfrac13}$（A）。", r"$-\tfrac13$ (A)."),
]
I[8] = [
    ("换元", "Substitute", r"$u=\pi x$，$dx=\dfrac{du}{\pi}$，$x:0\to\dfrac1\pi$ 对应 $u:0\to1$。", r"$u:0\to1$."),
    ("代入", "Apply", r"原式 $=\dfrac{1}{\pi}\displaystyle\int_{0}^{1}f(u)\,du=\dfrac{3\pi}{\pi}$。", r"$=\dfrac{3\pi}{\pi}$."),
    ("答案", "Answer", r"$=\boxed{3}$（B）。", r"$\boxed{3}$ (B)."),
]
I[9] = [
    ("内层", "Innermost", r"$0\le2\Rightarrow f(0)=1$。", r"$f(0)=1$."),
    ("第二层", "Second", r"$1\le2\Rightarrow f(1)=2$。", r"$f(1)=2$."),
    ("答案", "Answer", r"$2\le2\Rightarrow f(2)=3$，即 $\boxed{3}$（D）。", r"$f(2)=3$ (D)."),
]
I[10] = [
    ("单调", "Monotone", r"$\sqrt{2x-1}$ 在 $x\ge1$ 上递增，最小值在 $x=1$。", r"Minimum at $x=1$."),
    ("算", "Compute", r"$f(1)=1+4=5$，且随 $x$ 增大无上界。", r"$f(1)=5$, unbounded above."),
    ("答案", "Answer", r"值域 $\{y\mid y\ge5\}$，即 $\boxed{\text{C}}$。", r"$\boxed{\text{C}}$."),
]
I[11] = [
    ("展开行列式", "Determinant", r"$1(1-2x)-x(0-4x)+x^{2}(0-4)=1-2x+4x^{2}-4x^{2}$。", r"$=1-2x$."),
    ("令为 0", "Set to zero", r"$1-2x=0$。", r"$1-2x=0$."),
    ("答案", "Answer", r"$x=\boxed{\dfrac12}$（C）。$x^{2}$ 项恰好抵销，所以只有一个解。", r"$x=\tfrac12$ (C)."),
]
I[12] = [
    ("和函数", "Sum", r"$S=\dfrac{5}{1-r}$，$r\in(-1,1)$。", r"$S=\dfrac{5}{1-r}$, $r\in(-1,1)$."),
    ("值域", "Range", r"$r\to1^{-}$ 时 $S\to+\infty$；$r\to-1^{+}$ 时 $S\to\dfrac52$，故 $S>\dfrac52$。", r"$S\in\left(\tfrac52,\infty\right)$."),
    ("答案", "Answer", r"$S$ 不可能落在 $(-\infty,\dfrac52]$，即 $\boxed{\text{B}}$。", r"$\boxed{\text{B}}$."),
]
I[13] = [
    ("净变化", "Net change", r"$10(+2)+(n-10)(-2)=20-2n+20=40-2n$。", r"$=40-2n$."),
    ("平均", "Mean", r"平均每人的变化 $=\dfrac{40}{n}-2$。", r"$\dfrac{40}{n}-2$."),
    ("答案", "Answer", r"新平均 $=m-2+\dfrac{40}{n}$，即 $\boxed{\text{B}}$。", r"$\boxed{\text{B}}$."),
]
I[14] = [
    ("换元", "Substitute", r"令 $t=x-\pi$，$\sin x=-\sin t$。", r"$t=x-\pi$, $\sin x=-\sin t$."),
    ("化简", "Simplify", r"$\dfrac{\sin^{2}t}{t}=\sin t\cdot\dfrac{\sin t}{t}$。", r"$=\sin t\cdot\dfrac{\sin t}{t}$."),
    ("答案", "Answer", r"$t\to0$ 时为 $0\cdot1=0$，即 $\boxed{0}$（A）。", r"$\boxed{0}$ (A)."),
]
I[15] = [
    ("性质", "Property", r"$\displaystyle\int_{0}^{3}f'(x)\,dx=f(3)-f(0)$。", r"$=f(3)-f(0)$."),
    ("代入", "Substitute", r"$f(3)=\sqrt{13}$，$f(0)=1$。", r"$\sqrt{13}-1$."),
    ("答案", "Answer", r"$\boxed{\sqrt{13}-1}$（C）。", r"$\sqrt{13}-1$ (C)."),
]

II = {}
II[1] = [
    ("化简", "Simplify", r"$z=\dfrac{(1-i)^{2}}{(1+i)(1-i)}=\dfrac{-2i}{2}=-i$。", r"$z=-i$."),
    ("求幂", "Power", r"$(-i)^{20}=i^{20}=(i^{4})^{5}=1$。", r"$i^{20}=1$."),
    ("答案", "Answer", r"$\boxed{1}$（B）。", r"$\boxed{1}$ (B)."),
]
II[2] = [
    ("平行", "Parallel", r"$\dfrac{k}{2}=\dfrac{-1}{4}$。", r"$\dfrac{k}{2}=\dfrac{-1}{4}$."),
    ("答案", "Answer", r"$k=\boxed{-0.5}$（D）。", r"$k=-0.5$ (D)."),
]
II[3] = [
    ("半径", "Radius", r"$r=\sqrt{1+1}=\sqrt2$。", r"$r=\sqrt2$."),
    ("象限", "Quadrant", r"第三象限，$\tan\theta=1$ 且 $\theta\in(\pi,\tfrac{3\pi}{2})$。", r"Third quadrant: $\theta=\pi+\tfrac\pi4$."),
    ("答案", "Answer", r"$\theta=\boxed{\dfrac{5\pi}{4}}$（C）。", r"$\theta=\tfrac{5\pi}{4}$ (C)."),
]
II[4] = [
    ("代换", "Substitution", r"$x=x'+h$，$y=y'+k$，代入 $y^{2}=4x$ 得 $(y'+k)^{2}=4(x'+h)$。", r"$(y'+k)^{2}=4(x'+h)$."),
    ("对照", "Compare", r"与 $(y'+1)^{2}=4(x'-2)$ 比：$k=1$，$h=-2$。", r"$k=1$, $h=-2$."),
    ("答案", "Answer", r"$(h,k)=\boxed{(-2,1)}$（B）。", r"$(-2,1)$ (B)."),
]
II[5] = [
    ("链式", "Chain rule", r"$y'=-\sin(e^{x})\cdot e^{x}$。", r"$-\sin(e^{x})e^{x}$."),
    ("答案", "Answer", r"$\boxed{-e^{x}\sin(e^{x})}$（A）。", r"$\boxed{\text{A}}$."),
]
II[6] = [
    ("凑增量", "Rescale", r"$\dfrac{f(a+2h)-f(a)}{h}=2\cdot\dfrac{f(a+2h)-f(a)}{2h}$。", r"$=2\cdot\dfrac{f(a+2h)-f(a)}{2h}$."),
    ("答案", "Answer", r"$\to2f'(a)=2(2)=\boxed{4}$（A）。", r"$=4$ (A)."),
]
II[7] = [
    ("分部积分", "By parts", r"$u=\ln x$、$dv=dx$：$\displaystyle\int\ln x\,dx=x\ln x-\int1\,dx$。", r"$x\ln x-\int dx$."),
    ("答案", "Answer", r"$\boxed{x\ln x-x+C}$（A）。", r"$\boxed{\text{A}}$."),
]
II[8] = [
    ("交点", "Intersections", r"$x^{2}=x\Rightarrow x=0,1$，且 $x>x^{2}$。", r"$x=0,1$."),
    ("积分", "Integrate", r"$\displaystyle\int_{0}^{1}(x-x^{2})dx=\dfrac12-\dfrac13$。", r"$=\dfrac12-\dfrac13$."),
    ("答案", "Answer", r"$=\boxed{\dfrac16}$（A）。", r"$\dfrac16$ (A)."),
]
II[9] = [
    ("分离变量", "Separate", r"$y\,dy=x\,dx\Rightarrow\dfrac{y^{2}}{2}=\dfrac{x^{2}}{2}+c$。", r"$y^{2}/2=x^{2}/2+c$."),
    ("答案", "Answer", r"$y^{2}-x^{2}=\boxed{C}$，即 $\boxed{y^{2}-x^{2}=C}$（A）。", r"$y^{2}-x^{2}=C$ (A)."),
]
II[10] = [
    ("通解", "General solution", r"$y'=-y\Rightarrow y=Ce^{-x}$。", r"$y=Ce^{-x}$."),
    ("逐项核对", "Check options", r"$\cos x$ 的导数是 $-\sin x$（函数变了）；$e^{x}$ 的导数是 $e^{x}$（符号不对）；$x^{2}$、$\ln x$ 更不符。", r"None of $\cos x$, $e^{x}$, $x^{2}$, $\ln x$ solves it."),
    ("说明", "Note", r"正确答案应为 $y=Ce^{-x}$ 这一族，四个选项都不对，故此题的选项待核对。", r"Correct family is $y=Ce^{-x}$; the options are faulty."),
]
II[11] = [
    ("变上限", "Variable upper limit", r"$\dfrac{d}{dx}\displaystyle\int_{1}^{x^{2}}\sin t\,dt=\sin(x^{2})\cdot(x^{2})'$。", r"$=\sin(x^{2})\cdot2x$."),
    ("答案", "Answer", r"$\boxed{2x\sin(x^{2})}$（A）。", r"$\boxed{\text{A}}$."),
]
II[12] = [
    ("反面", "Complement", r"积为奇数 ⟺ 两数皆奇：$\dfrac{\binom32}{\binom52}=\dfrac{3}{10}$。", r"$\dfrac{3}{10}$."),
    ("答案", "Answer", r"$P(\text{偶})=1-0.3=\boxed{0.7}$（A）。", r"$0.7$ (A)."),
]
II[13] = [
    ("焦点位置", "Foci", r"$c=2$，焦点在 $y$ 轴上 $\Rightarrow$ 长轴沿 $y$，$b>a$，故 I 错。", r"$b>a$: I false."),
    ("II", "II", r"只知道 $c=2$，$a,b$ 有无穷多组，II 对。", r"II true."),
    ("III", "III", r"$|PF_{1}|+|PF_{2}|=2b\ne4$（$4=2c$ 是焦距的两倍），III 错。", r"III false."),
    ("答案", "Answer", r"只有 II 正确，即 $\boxed{\text{B}}$。", r"$\boxed{\text{B}}$."),
]
II[14] = [
    ("互斥", "Exclusive", r"$A$、$B$ 互斥 $\Rightarrow P(A\cap B)=0$。", r"$P(A\cap B)=0$."),
    ("条件概率", "Conditional", r"$P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}=0$。", r"$=0$."),
    ("答案", "Answer", r"$\boxed{0}$（A）。", r"$\boxed{0}$ (A)."),
]
II[15] = [
    ("参数式", "Parametric", r"$\dfrac{dy}{dx}=\dfrac{dy/dt}{dx/dt}=\dfrac{2}{2t}$。", r"$=\dfrac{2}{2t}$."),
    ("答案", "Answer", r"$=\boxed{\dfrac1t}$（A）。", r"$\dfrac1t$ (A)."),
]

apply('data/questions-2026-wongngiesiong-I.json', I)
apply('data/questions-2026-wongngiesiong-II.json', II)