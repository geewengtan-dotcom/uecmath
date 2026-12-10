import json

P = 'data/questions-2026-tsunjin-I.json'
S = {}

S[1] = [
    ("和与积", "Sum and product", r"$\alpha+\beta=-2$，$\alpha\beta=5$。", r"$\alpha+\beta=-2$, $\alpha\beta=5$."),
    ("立方和", "Sum of cubes", r"$\alpha^{3}+\beta^{3}=(-2)^{3}-3(5)(-2)$。", r"$=-8+30$."),
    ("答案", "Answer", r"$=\boxed{22}$（A）。两根为共轭复数，但立方和是实数。", r"$22$ (A); the roots are complex conjugates but the sum is real."),
]
S[2] = [
    ("回代 $Q$", "Back-substitute", r"$f(x)=(x+1)(x+2)\left[(x-1)h(x)+5\right]+3x-2$。", r"$f=(x+1)(x+2)[(x-1)h+5]+3x-2$."),
    ("分出去", "Separate", r"含 $h$ 的项 $=(x^{2}-1)(x+2)h(x)$，正好是除式的倍数。", r"Terms with $h$ are multiples of $(x^{2}-1)(x+2)$."),
    ("答案", "Answer", r"余式 $=5(x^{2}+3x+2)+3x-2=\boxed{5x^{2}+18x+8}$（D）。", r"$5x^{2}+18x+8$ (D)."),
]
S[3] = [
    ("次数", "Exponent", r"$(8-r)-\dfrac{r}{3}=0\Rightarrow r=6$。", r"$r=6$."),
    ("系数", "Coefficient", r"$C_{6}^{8}\left(\dfrac12\right)^{2}(-1)^{6}=\dfrac{28}{4}$。", r"$=\dfrac{28}{4}$."),
    ("答案", "Answer", r"$=\boxed{7}$（C）。", r"$7$ (C)."),
]
S[4] = [
    ("换元", "Substitute", r"$u=\log_{3}x$：$u+\dfrac8u=6\Rightarrow u^{2}-6u+8=0$。", r"$u^{2}-6u+8=0$."),
    ("根", "Roots", r"$u=2,\ 4$，即 $x=3^{2}$、$3^{4}$，故 $s=2$、$t=4$。", r"$s=2$, $t=4$."),
    ("答案", "Answer", r"$st=\boxed{8}$（D）。问的是指数的积，不是 $u$ 的和。", r"$st=8$ (D)."),
]
S[5] = [
    ("形式", "Form", r"记 $p$：去吉隆坡；$q$：去槟城。已知 $p\Rightarrow q$ 与 $\lnot q$。", r"$p\Rightarrow q$ and $\lnot q$."),
    ("否定后件", "Modus tollens", r"由 $p\Rightarrow q$ 与 $\lnot q$ 只能推出 $\lnot p$。", r"Hence $\lnot p$."),
    ("答案", "Answer", r"小明没有去吉隆坡，即 $\boxed{\text{B}}$。由 $q$ 反推 $p$ 是常见的错误。", r"$\boxed{\text{B}}$."),
]
S[6] = [
    ("内分点", "Section formula", r"$P=\dfrac{3A+5B}{8}$，$A(a,0)$、$B(0,b)$。", r"$P=\dfrac{3A+5B}{8}$."),
    ("解截距", "Intercepts", r"$\dfrac{3a}{8}=-4\Rightarrow a=-\dfrac{32}{3}$；$\dfrac{5b}{8}=3\Rightarrow b=\dfrac{24}{5}$。", r"$a=-\dfrac{32}{3}$, $b=\dfrac{24}{5}$."),
    ("答案", "Answer", r"$\dfrac{x}{a}+\dfrac{y}{b}=1$ 化简为 $\boxed{9x-20y+96=0}$（D）。", r"$9x-20y+96=0$ (D)."),
]
S[7] = [
    ("化圆", "Circle", r"$(x-5)^{2}+(y+1)^{2}=36$，圆心 $(5,-1)$、$r=6$。", r"Centre $(5,-1)$, $r=6$."),
    ("距离", "Distance", r"$|QO|=\sqrt{12^{2}+5^{2}}=13$。", r"$=13$."),
    ("答案", "Answer", r"最远 $=13+6=\boxed{19}$（D）。$13$ 只是到圆心的距离，是选项 C 的陷阱。", r"$=19$ (D)."),
]
S[8] = [
    ("补事件", "Complement", r"$1-P(X\le2)$，$X\sim B(50,0.03)$。", r"$1-P(X\le2)$."),
    ("三项", "Three terms", r"$P_{0}=0.97^{50}\approx0.2181$，$P_{1}\approx0.3373$，$P_{2}\approx0.2556$。", r"$0.2181+0.3373+0.2556$."),
    ("答案", "Answer", r"$1-0.8110\approx\boxed{0.1892}$（B）。", r"$\approx0.1892$ (B)."),
]
S[9] = [
    ("不含 6", "No 6", r"从 $0,1,2,3,4,5,7,8$ 取三个：$8\cdot7\cdot6-7\cdot6=294$。", r"$336-42=294$."),
    ("含 6", "With 6", r"另两张从其余 8 张取：$C_{2}^{8}\cdot3!=168$，减去首位为 0 的 $14$ 个，得 $154$；$6$ 可作 $9$，故 $154\times2=308$。", r"$154$ arrangements, doubled to $308$."),
    ("答案", "Answer", r"$294+308=\boxed{602}$（A）。同一张卡只有一个 $6$，所以 $6$ 与 $9$ 不会同时出现在同一个数里。", r"$602$ (A)."),
]
S[10] = [
    ("标准化", "Standardise", r"$60$、$80$ 各距平均数一个标准差。", r"$\pm1$ s.d."),
    ("查表", "Table", r"$P(-1<Z<1)=1-2(0.1587)=0.6826$。", r"$=0.6826$."),
    ("答案", "Answer", r"约 $\boxed{68\%}$（C）。", r"$\approx68\%$ (C)."),
]
S[11] = [
    ("平方", "Square", r"$(\cos\alpha-\sin\alpha)^{2}=1-2\cdot\dfrac18=\dfrac34$。", r"$=\dfrac34$."),
    ("定符号", "Sign", r"$\alpha>\dfrac{\pi}{4}\Rightarrow\sin\alpha>\cos\alpha$，取负。", r"Negative on the given interval."),
    ("答案", "Answer", r"$\cos\alpha-\sin\alpha=\boxed{-\dfrac{\sqrt3}{2}}$（B）。", r"$-\dfrac{\sqrt3}{2}$ (B)."),
]
S[12] = [
    ("单看 $a=2$", "Case $a=2$", r"得 $0=5x-1$，即 $x=\dfrac15$ 的竖直线，不过第二象限，合格。", r"$x=\dfrac15$: acceptable."),
    ("斜截式", "Slope form", r"$a\ne2$ 时斜率 $\dfrac{3a-1}{a-2}\ge0$ 且截距 $-\dfrac{1}{a-2}\le0$，后者给 $a>2$（此时斜率条件自动满足）。", r"Intercept $\le0$ gives $a>2$."),
    ("答案", "Answer", r"合并得 $\boxed{a\ge2}$（D）。", r"$a\ge2$ (D)."),
]
S[13] = [
    ("求导", "Differentiate", r"$2x+y+xy'=0\Rightarrow y'=-\dfrac{2x+y}{x}$。", r"$y'=-\dfrac{2x+y}{x}$."),
    ("代点", "At the point", r"$(2,-1)$：$y'=-\dfrac{4-1}{2}=-\dfrac32$。", r"$=-\dfrac32$."),
    ("答案", "Answer", r"$y+1=-\dfrac32(x-2)$，即 $\boxed{3x+2y-4=0}$（D）。", r"$3x+2y-4=0$ (D)."),
]
S[14] = [
    ("换元", "Substitute", r"$u=f(2x)$，$du=2f'(2x)\,dx$。", r"$du=2f'(2x)dx$."),
    ("积分", "Integrate", r"原式 $=\dfrac12\displaystyle\int\dfrac{du}{u}=\dfrac12\ln|u|+C$。", r"$=\dfrac12\ln|f(2x)|+C$."),
    ("答案", "Answer", r"$\boxed{\dfrac12\ln\left|f(2x)\right|+C}$（A）。", r"$\boxed{\text{A}}$."),
]
S[15] = [
    ("二阶导", "Second derivative", r"$f'=\dfrac{8x}{(x^{2}+1)^{2}}$，$f''=\dfrac{8(1-3x^{2})}{(x^{2}+1)^{3}}$。", r"$f''=\dfrac{8(1-3x^{2})}{(x^{2}+1)^{3}}$."),
    ("取点", "Evaluate", r"$x=\pm\dfrac{1}{\sqrt3}$，$f=4\cdot\dfrac13\div\dfrac43=1$。", r"$f=1$."),
    ("答案", "Answer", r"$\left(\pm\dfrac{1}{\sqrt3},1\right)$，即 $\boxed{\text{C}}$。$x=0$ 处 $f''$ 不变号，是极小点不是拐点。", r"$\boxed{\text{C}}$; $x=0$ is a minimum."),
]

d = json.load(open(P, encoding='utf-8'))
n = 0
for q in d['questions']:
    if q.get('section'):
        continue
    if q['no'] in S:
        q['solution'] = [{"label": a, "labelEn": b, "text": c, "textEn": e} for a, b, c, e in S[q['no']]]
        n += 1
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('tsunjin patched', n)