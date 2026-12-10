import json

P = 'data/questions-2026-payfong.json'

S = {}

S[1] = [
    ("真数为正", "Positive argument", r"$\dfrac{x^{2}-9}{x}>0$，即 $\dfrac{(x-3)(x+3)}{x}>0$。", r"$\dfrac{(x-3)(x+3)}{x}>0$."),
    ("数轴标根", "Sign chart", r"根 $-3,0,3$ 把数轴分四段，代入取正号的是 $(-3,0)$ 与 $(3,\infty)$。", r"Critical points $-3,0,3$; the expression is positive on $(-3,0)$ and $(3,\infty)$."),
    ("答案", "Answer", r"$\boxed{-3<x<0\ \text{或}\ x>3}$（A）。", r"$\boxed{\text{A}}$."),
]
S[2] = [
    ("和与积", "Sum and product", r"$\alpha+\beta=\dfrac12$，$\alpha\beta=2$。", r"$\alpha+\beta=\tfrac12$, $\alpha\beta=2$."),
    ("新根", "New roots", r"和 $=\dfrac{(\alpha+\beta)^{2}-2\alpha\beta}{\alpha\beta}=\dfrac{\frac14-4}{2}=-\dfrac{15}{8}$，积 $=1$。", r"Sum $=-\dfrac{15}{8}$, product $=1$."),
    ("答案", "Answer", r"$x^{2}+\dfrac{15}{8}x+1=0$，即 $\boxed{8x^{2}+15x+8=0}$（C）。", r"$\boxed{8x^{2}+15x+8=0}$ (C)."),
]
S[3] = [
    ("设商式", "Quotient", r"商式必为 $3x+a$：$(x^{2}-x+1)(3x+a)=3x^{3}+(a-3)x^{2}+(3-a)x+a$。", r"Quotient $3x+a$ gives $3x^{3}+(a-3)x^{2}+(3-a)x+a$."),
    ("加余式比对", "Add remainder", r"再加 $-2x+3$：$x^{2}$ 系数 $a-3=-4\Rightarrow a=-1$；$x$ 系数 $(3-a)-2=p\Rightarrow p=2$；常数 $a+3=-q\Rightarrow q=-2$。", r"$a=-1$, then $p=2$ and $q=-2$."),
    ("答案", "Answer", r"$p+q=0$，即 $\boxed{0}$（A）。", r"$p+q=\boxed{0}$ (A)."),
]
S[4] = [
    ("化指数", "Exponents", r"$\sqrt{xy}=x^{1/2}y^{1/2}$；$\sqrt{x\sqrt{y^{3}}}=x^{1/2}y^{3/4}$；$\sqrt{\sqrt{y^{3}}}=y^{3/4}$。", r"$\sqrt{xy}=x^{1/2}y^{1/2}$, $\sqrt{x\sqrt{y^{3}}}=x^{1/2}y^{3/4}$, $\sqrt{\sqrt{y^{3}}}=y^{3/4}$."),
    ("合并", "Combine", r"分子 $y$ 的指数 $\frac12+\frac34=\frac54$（$x$ 为 $\frac12+\frac12=1$），除以 $y^{3/4}$ 得 $xy^{1/2}=x\sqrt{y}$。", r"Result $x\sqrt{y}$."),
    ("说明", "Note", r"$x\sqrt{y}$ 不在选项中——四选项依次为 $x^{1/2}y^{1/2}$、$x^{1/2}y^{3/2}$、$xy$、$xy^{2}$，故此题的印刷式或选项至少有一处走样，答案留待核对。", r"$x\sqrt{y}$ is not among the four options, so either the printed expression or the options are corrupted; left for checking."),
]
S[5] = [
    ("列式", "Set up", r"$(a+d)+(a+4d)=2a+5d=20$；$(a+2d)+(a+8d)=2a+10d=10$。", r"$2a+5d=20$, $2a+10d=10$."),
    ("解", "Solve", r"相减得 $5d=-10\Rightarrow d=-2$，$2a=30\Rightarrow a=15$。", r"$d=-2$, $a=15$."),
    ("答案", "Answer", r"$a_{2}=15-2=\boxed{13}$（B）。", r"$a_{2}=13$: $\boxed{\text{B}}$."),
]
S[6] = [
    ("定位", "Locate", r"$6$ 次展开共 $7$ 项，中间是第 $4$ 项（$r=3$）。", r"$n=6$: the middle term is the 4th ($r=3$)."),
    ("通项", "General term", r"$C_{3}^{6}(x^{3})^{3}\left(-\dfrac1x\right)^{3}=20\cdot x^{9}\cdot(-x^{-3})=-20x^{6}$。", r"$C_{3}^{6}x^{9}(-x^{-3})=-20x^{6}$."),
    ("答案", "Answer", r"$\boxed{-20x^{6}}$（D）。负号来自奇次幂的 $-\frac1x$。", r"$\boxed{\text{D}}$; the sign comes from the odd power."),
]
S[7] = [
    ("拆", "Split", r"$\displaystyle\sum_{2}^{11}\dfrac{n^{2}}{3}+10=\dfrac13\sum_{2}^{11}n^{2}+10$。", r"$\dfrac13\sum_{2}^{11}n^{2}+10$."),
    ("平方和", "Sum of squares", r"$\sum_{1}^{11}n^{2}=\dfrac{11\cdot12\cdot23}{6}=506$，故 $\sum_{2}^{11}=505$。", r"$506-1=505$."),
    ("答案", "Answer", r"$\dfrac{505}{3}+10=\dfrac{535}{3}$，即 $\boxed{\dfrac{535}{3}}$（D）。", r"$\dfrac{535}{3}$ (D)."),
]
S[8] = [
    ("移项通分", "Combine", r"$\dfrac{5}{x+3}-\dfrac3x=\dfrac{5x-3(x+3)}{x(x+3)}=\dfrac{2x-9}{x(x+3)}\ge0$。", r"$\dfrac{2x-9}{x(x+3)}\ge0$."),
    ("标根", "Sign chart", r"临界点 $-3,0,\dfrac92$。四段中取正的只有 $(-3,0)$ 与 $\left[\dfrac92,\infty\right)$。", r"Positive on $(-3,0)$ and $\left[\tfrac92,\infty\right)$."),
    ("答案", "Answer", r"$\boxed{(-3,0)\cup\left[\dfrac92,\infty\right)}$（B）。左端点 $-3$ 不能取（分母为 0），右端点可以（分子为 0）。", r"$\boxed{\text{B}}$; $-3$ excluded, $\dfrac92$ included."),
]
S[9] = [
    ("展开", "Expand", r"按第一行：$1\cdot(-q-p)+(-2)\cdot(-2p+3)=-q-p+4p-6$。", r"$=3p-q-6$."),
    ("代入", "Substitute", r"$3p-q=7\Rightarrow3p-q-6=1$。", r"$7-6=1$."),
    ("答案", "Answer", r"$\boxed{1}$（C）。", r"$\boxed{1}$ (C)."),
]
S[10] = [
    ("优弧角", "Major angle", r"$\theta_{\text{优}}=\dfrac{20}{5}=4$ 弧度 $=\dfrac{720}{\pi}^{\circ}\approx229.18^{\circ}$。", r"$4$ rad $\approx229.18^{\circ}$."),
    ("取劣弧", "Minor arc", r"图中 $\theta$ 是劣弧那侧：$360^{\circ}-229.18^{\circ}$。", r"$360^{\circ}-229.18^{\circ}$."),
    ("答案", "Answer", r"$\boxed{130.82^{\circ}}$（C）。用「优弧」而非整圆，是这题唯一的陷阱。", r"$\boxed{130.82^{\circ}}$ (C)."),
]
S[11] = [
    ("化简", "Simplify", r"$\sec(\pi-x)=-\sec x\Rightarrow\sec^{2}(\pi-x)=\sec^{2}x$。", r"$\sec^{2}(\pi-x)=\sec^{2}x$."),
    ("换成 cot", "Use cot", r"$\sec^{2}x=1+\tan^{2}x=1+\dfrac{1}{k^{2}}=\dfrac{k^{2}+1}{k^{2}}$。", r"$=1+\dfrac{1}{k^{2}}=\dfrac{1+k^{2}}{k^{2}}$."),
    ("答案", "Answer", r"$\boxed{\dfrac{1+k^{2}}{k^{2}}}$（D）。", r"$\boxed{\text{D}}$."),
]
S[12] = [
    ("最小角", "Smallest angle", r"最小角对最短边 $2$：$\cos\theta=\dfrac{3^{2}+4.5^{2}-2^{2}}{2\cdot3\cdot4.5}$。", r"$\cos\theta=\dfrac{9+20.25-4}{27}$."),
    ("算", "Compute", r"$\cos\theta=\dfrac{25.25}{27}\approx0.9352$。", r"$\cos\theta\approx0.9352$."),
    ("答案", "Answer", r"$\theta\approx\boxed{20.74^{\circ}}$（A）。", r"$\theta\approx20.74^{\circ}$ (A)."),
]
S[13] = [
    ("弧长公式", "Arc length", r"$s=R\Delta\lambda$，$3668.94=6371\Delta\lambda\Rightarrow\Delta\lambda\approx0.5759$ 弧度。", r"$\Delta\lambda\approx0.5759$ rad."),
    ("换度", "To degrees", r"$\Delta\lambda\approx33^{\circ}$。乙在甲正西，经度数值更大，故 $b=35+33$。", r"$\approx33^{\circ}$, and westwards means a larger west longitude."),
    ("答案", "Answer", r"$b=\boxed{68}$（D）。", r"$b=68$ (D)."),
]
S[14] = [
    ("列式", "Set up", r"$\dfrac{8+n}{13+n}=0.75$。", r"$\dfrac{8+n}{13+n}=0.75$."),
    ("解", "Solve", r"$8+n=9.75+0.75n\Rightarrow0.25n=1.75\Rightarrow n=7$。", r"$n=7$."),
    ("答案", "Answer", r"总数 $20$，$P(\text{红})=\dfrac{8}{20}=\boxed{0.4}$（A）。", r"$\dfrac{8}{20}=0.4$ (A)."),
]
S[15] = [
    ("标准差", "s.d.", r"$\text{CV}=\dfrac{\sigma}{\bar x}=0.03125\Rightarrow\sigma=40\times0.03125=1.25$。", r"$\sigma=1.25$."),
    ("方差", "Variance", r"方差 $=\sigma^{2}=1.25^{2}=1.5625$。", r"$\sigma^{2}=1.5625$."),
    ("答案", "Answer", r"$\boxed{1.5625}$（B）。选项 A 是标准差，正是这题要考的地方。", r"$\boxed{\text{B}}$; A is the s.d. itself."),
]
S[16] = [
    ("化标准式", "Standard form", r"除以 3：$x^{2}+y^{2}-2x+3y-\dfrac13=0$，圆心 $(1,-1.5)$，$r^{2}=1+2.25+\dfrac13=\dfrac{43}{12}$。", r"Centre $(1,-\tfrac32)$, $r^{2}=\dfrac{43}{12}$."),
    ("距离", "Distance", r"$d^{2}=(1-1)^{2}+(2+1.5)^{2}=12.25$。", r"$d^{2}=12.25$."),
    ("答案", "Answer", r"$PT^{2}=d^{2}-r^{2}=12.25-3.583\approx8.667$，$PT\approx\boxed{2.94}$（B）。", r"$PT\approx2.94$ (B)."),
]
S[17] = [
    ("配系数", "Match", r"$\dfrac{7x}{\sin5x}=\dfrac75\cdot\dfrac{5x}{\sin5x}$。", r"$=\dfrac75\cdot\dfrac{5x}{\sin5x}$."),
    ("极限", "Limit", r"$\dfrac{5x}{\sin5x}\to1$。", r"$\to1$."),
    ("答案", "Answer", r"$\boxed{\dfrac75}$（D）。", r"$\boxed{\tfrac75}$ (D)."),
]
S[18] = [
    ("二阶导", "Second derivative", r"$y=2x^{6}-5x^{4}$，$y''=60x^{4}-60x^{2}=60x^{2}(x-1)(x+1)$。", r"$y''=60x^{2}(x^{2}-1)$."),
    ("变号判定", "Sign change", r"$x=0$ 处 $x^{2}$ 不变号，不是拐点；$x=\pm1$ 处各变号一次。", r"$x=0$ gives no sign change; $x=\pm1$ do."),
    ("答案", "Answer", r"拐点 $2$ 个，$\boxed{2}$（C）。（$y''=0$ 只是必要条件。）", r"$\boxed{\text{C}}$ — $y''=0$ is only necessary."),
]
S[19] = [
    ("积分", "Integrate", r"$y=x^{3}-2x^{2}+5x+C$。", r"$y=x^{3}-2x^{2}+5x+C$."),
    ("定常数", "Fix $C$", r"$8-8+10+C=3\Rightarrow C=-7$。", r"$C=-7$."),
    ("答案", "Answer", r"$\boxed{y=x^{3}-2x^{2}+5x-7}$（D）。", r"$\boxed{\text{D}}$."),
]
S[20] = [
    ("降幂", "Reduce power", r"$\cos^{2}4x=\dfrac{1+\cos8x}{2}$。", r"$\cos^{2}4x=\dfrac{1+\cos8x}{2}$."),
    ("积分", "Integrate", r"$\displaystyle\int\dfrac{1+\cos8x}{2}dx=\dfrac{x}{2}+\dfrac{\sin8x}{16}+C$。", r"$\dfrac{x}{2}+\dfrac{\sin8x}{16}+C$."),
    ("答案", "Answer", r"$\boxed{\dfrac12x+\dfrac{\sin8x}{16}+C}$（C）。", r"$\boxed{\text{C}}$."),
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
print('payfong patched', n)