import json

P = 'data/questions-2026-hinhua-II.json'
S = {}

S[1] = [
    ("代 $-x$", "Substitute $-x$", r"$f(-x)=\log\left(-x+\sqrt{x^{2}+1}\right)$。", r"$f(-x)=\log(-x+\sqrt{x^{2}+1})$."),
    ("有理化", "Rationalise", r"$-x+\sqrt{x^{2}+1}=\dfrac{1}{x+\sqrt{x^{2}+1}}$，故 $f(-x)=-f(x)$。", r"$-x+\sqrt{x^{2}+1}=\dfrac{1}{x+\sqrt{x^{2}+1}}$, so $f(-x)=-f(x)$."),
    ("答案", "Answer", r"$\boxed{\text{奇函数}}$（A）。定义域为全体实数，$f(0)=0$ 也对得上。", r"$\boxed{\text{A}}$ odd."),
]
S[2] = [
    ("拆开", "Split", r"$\dfrac{1+x}{(1-x)^{2}}=(1+x)\displaystyle\sum_{k\ge0}(k+1)x^{k}$。", r"$(1+x)\sum(k+1)x^{k}$."),
    ("凑 $x^{n}$", "Coefficient", r"$x^{n}$ 来自 $1\cdot(n+1)x^{n}$ 与 $x\cdot n x^{n-1}$，两系数相加。", r"$(n+1)+n$."),
    ("答案", "Answer", r"$2n+1$，即 $\boxed{2n+1}$（D）。", r"$\boxed{\text{D}}$."),
]
S[3] = [
    ("定真值", "Truth values", r"$\sim p$ 真 $\Rightarrow p$ 假；$p\lor q$ 真而 $p$ 假 $\Rightarrow q$ 真。", r"$p$ false, $q$ true."),
    ("逐项", "Check", r"$q$ 真；$\sim p\lor\sim q$ 真；$\sim p\land q$ 真；$p\land q$ 假。", r"Only $p\land q$ is false."),
    ("答案", "Answer", r"$\boxed{p\land q}$（C）。", r"$\boxed{\text{C}}$."),
]
S[4] = [
    ("行和", "Row sums", r"每行和 $=(a-b)+(b-c)+(c-a)=0$，三行线性相关。", r"Each row sums to $0$."),
    ("答案", "Answer", r"行列式 $\boxed{0}$（A）。也可用「把后两列都加到第一列，第一列全为 0」。", r"$\boxed{0}$: add columns 2 and 3 to column 1."),
]
S[5] = [
    ("看周期", "Period", r"$x$ 加 $3$，角加 $3\pi$：$\sin$ 与 $\cos$ 都变号。", r"Adding 3 to $x$ adds $3\pi$: both terms change sign."),
    ("接起来", "Relate", r"$f(7)-2=-(f(4)-2)$。", r"$f(7)-2=-(f(4)-2)$."),
    ("答案", "Answer", r"$f(7)=2-(3-2)=\boxed{1}$（B）。", r"$f(7)=1$ (B)."),
]
S[6] = [
    ("消 $r$", "Eliminate $r$", r"$2r+r\theta=20\Rightarrow r=\dfrac{20}{2+\theta}$。", r"$r=\dfrac{20}{2+\theta}$."),
    ("面积", "Area", r"$A=\dfrac12r^{2}\theta=\dfrac{200\theta}{(2+\theta)^{2}}$，求导：分子给 $\theta=2$ 时最大。", r"$A=\dfrac{200\theta}{(2+\theta)^{2}}$ is maximised at $\theta=2$."),
    ("答案", "Answer", r"$\theta=\boxed{2}$ 弧度（B），此时 $r=5$，正是半圆。", r"$\theta=2$ rad (B) — a semicircle."),
]
S[7] = [
    ("叉积", "Cross product", r"$\underline d=(2,-1,3)\times(1,2,-1)=(-5,5,5)$。", r"$\underline d=(-5,5,5)$."),
    ("垂直", "Perpendicular", r"$\underline c\cdot\underline d=-5+5x-10=0\Rightarrow x=3$。", r"$-5+5x-10=0$, $x=3$."),
    ("答案", "Answer", r"$\boxed{3}$（C）。", r"$\boxed{3}$ (C)."),
]
S[8] = [
    ("建系", "Coordinates", r"$A(0,0,0)$、$B(13,0,0)$、$D(0,5,0)$、$E(0,0,3)$；$M=(9,5,3)$。", r"$A(0,0,0)$, $B(13,0,0)$, $D(0,5,0)$, $E(0,0,3)$, $M(9,5,3)$."),
    ("法向量", "Normal", r"平面 $ADHE$ 是 $x=0$，法向量 $(1,0,0)$；$\overrightarrow{AM}=(9,5,3)$，$|AM|=\sqrt{115}$。", r"Normal $(1,0,0)$, $|\overrightarrow{AM}|=\sqrt{115}$."),
    ("答案", "Answer", r"$\sin\theta=\dfrac{9}{\sqrt{115}}\Rightarrow\theta\approx\boxed{57.06^{\circ}}$（C）。（$\arccos\frac{9}{\sqrt{115}}$ 是与法向量的夹角，$90^{\circ}$ 减一下才是与平面的角。）", r"$\theta\approx57.06^{\circ}$ (C)."),
]
S[9] = [
    ("化圆", "Circle", r"$C_{2}$：$x^{2}+(y+5)^{2}=1$，圆心 $(0,-5)$、半径 $1$。", r"Centre $(0,-5)$, $r=1$."),
    ("焦点", "Focus", r"$x^{2}=4ay$ 的焦点 $F(0,a)$，到圆心距离 $a+5$。", r"$F(0,a)$, distance $a+5$."),
    ("答案", "Answer", r"$(a+5)-1=6\Rightarrow a=\boxed{2}$（D）。", r"$a=2$ (D)."),
]
S[10] = [
    ("选男孩", "Choose boys", r"$\dbinom52\left(\dfrac12\right)^{5}$。", r"$\dbinom52\left(\tfrac12\right)^5$."),
    ("答案", "Answer", r"$10\cdot\dfrac1{32}=\dfrac{5}{16}$，即 $\boxed{\dfrac{5}{16}}$（A）。", r"$\dfrac{5}{16}$ (A)."),
]
S[11] = [
    ("平均", "Mean", r"$\bar y=-3(60)+185=5$。", r"$\bar y=5$."),
    ("标准差", "s.d.", r"$\sigma_{y}=|-3|\sigma_{x}=15$。", r"$\sigma_y=15$."),
    ("答案", "Answer", r"$\bar y=5,\ \sigma_y=15$，即 $\boxed{\bar y=5,\ \sigma_y=15}$（D）。标准差不能为负，B、C 直接排除。", r"$\boxed{\text{D}}$; a deviation can never be negative."),
]
S[12] = [
    ("展开", "Expand", r"$\sqrt{x^{2}-2x+4}=x\sqrt{1-\dfrac2x+\dfrac{4}{x^{2}}}\approx x-1$。", r"$\approx x-1$."),
    ("消去", "Cancel", r"要使极限有限，$x$ 的一次项必须抵销：$1+a=0\Rightarrow a=-1$（此时 $b=-1$，极限为 0）。", r"$1+a=0$, so $a=-1$."),
    ("答案", "Answer", r"$\boxed{-1}$（B）。", r"$\boxed{-1}$ (B)."),
]
S[13] = [
    ("换元", "Substitute", r"$u=\log x$ 时 $du=\dfrac{dx}{x}$，$x:1\to e$ 对应 $u:0\to1$，故所求 $=\displaystyle\int_{0}^{1}f(u)\,du$。", r"$u=\log x$ turns the integral into $\displaystyle\int_0^1 f(u)\,du$."),
    ("对照", "Compare", r"题给 $\displaystyle\int_{0}^{\log_e e}f=6$，而 $\log_e e=1$，即 $\displaystyle\int_0^1 f=6$。", r"$\log_e e=1$, so the given integral is $\int_0^1 f=6$."),
    ("说明", "Note", r"按原卷印法答案为 $\boxed{6}$。若原意是 $\log_e 10$，则所给条件用不上、题目不成立，故此题的印刷值待核对。", r"Answer $6$ as printed; if it meant $\ln 10$ the question breaks down."),
]
S[14] = [
    ("积分因子", "Integrating factor", r"$y'-3y=e^{4x}$，乘 $e^{-3x}$：$(ye^{-3x})'=e^{x}$。", r"$(ye^{-3x})'=e^{x}$."),
    ("通解", "General solution", r"$ye^{-3x}=e^{x}+C\Rightarrow y=e^{4x}+Ce^{3x}$；用 $(0,-3)$ 得 $1+C=-3\Rightarrow C=-4$。", r"$y=e^{4x}-4e^{3x}$."),
    ("答案", "Answer", r"$y=0$：$e^{4x}=4e^{3x}\Rightarrow e^{x}=4\Rightarrow k=\boxed{\ln4}$（D）。", r"$k=\ln 4$ (D)."),
]
S[15] = [
    ("对称", "Symmetry", r"两根 $-4,8$ 关于 $x=2$ 对称，顶点在 $x=2$，整图关于 $x=2$ 对称。", r"The graph is symmetric about $x=2$."),
    ("逐项", "Check each", r"A、B、D 都能由对称性验证成立；C 的 $\displaystyle\int_{-4}^{0}f$ 只覆盖左半边的一段 $[-4,0]$，并非一半。", r"A, B, D hold by symmetry; C covers only part of the left half."),
    ("答案", "Answer", r"错误的叙述是 $\boxed{\text{C}}$，正确应为 $2\displaystyle\int_{-4}^{2}f(x)\,dx$。", r"$\boxed{\text{C}}$; the area is $2\int_{-4}^{2}f$."),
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
print('hinhua patched', n)