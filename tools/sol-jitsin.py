import json

P = 'data/questions-2026-jitsin-I.json'
S = {}

S[1] = [
    ("凑括号", "Match the input", r"令 $x-1=3\Rightarrow x=4$。", r"$x-1=3$ gives $x=4$."),
    ("代入", "Substitute", r"$f(3)=2(16)-5(4)+3=32-20+3$。", r"$=32-20+3$."),
    ("答案", "Answer", r"$\boxed{15}$（A）。", r"$\boxed{15}$ (A)."),
]
S[2] = [
    ("合并", "Combine", r"$k\underline a+\underline b=(3k-2,\ 4k+6)$。", r"$(3k-2,4k+6)$."),
    ("平行", "Parallel", r"$\dfrac{3k-2}{2}=\dfrac{4k+6}{3}\Rightarrow9k-6=8k+12$。", r"$9k-6=8k+12$."),
    ("答案", "Answer", r"$k=\boxed{18}$（B）。", r"$k=18$ (B)."),
]
S[3] = [
    ("读 $f(-1)$", "$f(-1)$", r"除以 $(x+1)$ 的余数 = 旧余式在 $x=-1$ 的值：$2(-1)-1=-3$。", r"$f(-1)=2(-1)-1=-3$."),
    ("设余式", "Set up", r"余式 $ax+b$：$-a+b=-3$，$3a+b=5$。", r"$-a+b=-3$, $3a+b=5$."),
    ("答案", "Answer", r"$a=2,\ b=-1$，余式 $\boxed{2x-1}$（C）。", r"$\boxed{2x-1}$ (C)."),
]
S[4] = [
    ("和与积", "Sum and product", r"$\alpha+\beta=4$，$\alpha\beta=-2$。", r"$\alpha+\beta=4$, $\alpha\beta=-2$."),
    ("新根", "New roots", r"和 $=\dfrac{(\alpha+\beta)^{2}-2\alpha\beta}{(\alpha\beta)^{2}}=\dfrac{16+4}{4}=5$；积 $=\dfrac{1}{4}$。", r"Sum $=5$, product $=\dfrac14$."),
    ("说明", "Note", r"所以方程是 $x^{2}-5x+\dfrac14=0$，即 $\boxed{4x^{2}-20x+1=0}$，四个选项都不符合（选项里的 $-9$、$-18$ 对不上 $5$），故本题标为待核对。", r"$4x^{2}-20x+1=0$ matches none of the options, hence flagged."),
]
S[5] = [
    ("化简", "Simplify", r"$a_{k}=k^{2}-1-2k=k^{2}-2k-1$。", r"$a_k=k^{2}-2k-1$."),
    ("分组求和", "Sum in parts", r"$\sum_{11}^{50}k^{2}=42925-385=42540$；$\sum_{11}^{50}k=1275-55=1220$；共 $40$ 项。", r"$42540-2(1220)-40$."),
    ("答案", "Answer", r"$42540-2440-40=\boxed{40060}$（A）。", r"$40060$ (A)."),
]
S[6] = [
    ("展开", "Expand", r"按第一行：$(x+1)\begin{vmatrix}1&-1\\-x&-1\end{vmatrix}=(x+1)(-1-x)$。", r"$(x+1)(-1-x)=-(x+1)^{2}$."),
    ("解", "Solve", r"$-(x+1)^{2}=-4\Rightarrow(x+1)^{2}=4\Rightarrow x+1=\pm2$。", r"$(x+1)^2=4$."),
    ("答案", "Answer", r"$x=\boxed{-3\ \text{或}\ 1}$（C）。", r"$x=-3$ or $1$ (C)."),
]
S[7] = [
    ("逆矩阵", "Inverse", r"$A^{-1}=\begin{pmatrix}2&-3\\-1&2\end{pmatrix}$（行列式为 $1$）。", r"$A^{-1}=\begin{pmatrix}2&-3\\-1&2\end{pmatrix}$."),
    ("相乘", "Multiply", r"$X=A^{-1}B=\begin{pmatrix}6-3&26-24\\-3+2&-13+16\end{pmatrix}$。", r"$X=\begin{pmatrix}3&2\\-1&3\end{pmatrix}$."),
    ("答案", "Answer", r"$\boxed{\begin{pmatrix}3&2\\-1&3\end{pmatrix}}$（B）。", r"$\boxed{\text{B}}$."),
]
S[8] = [
    ("通项", "General term", r"$C_{r}^{6}(x^{2})^{6-r}\left(-\dfrac{1}{2x}\right)^{r}$，次数 $12-3r$。", r"Degree $12-3r$."),
    ("定 $r$", "Find $r$", r"$r=4$。", r"$r=4$."),
    ("答案", "Answer", r"$C_{4}^{6}\left(\dfrac{1}{2}\right)^{4}=\dfrac{15}{16}$，即 $\boxed{\dfrac{15}{16}}$（D）。", r"$\dfrac{15}{16}$ (D)."),
]
S[9] = [
    ("通分", "Combine", r"$\dfrac{15-(3x-2)(x-2)}{x-2}<0\Rightarrow\dfrac{-3x^{2}+8x+11}{x-2}<0$。", r"$\dfrac{-3x^{2}+8x+11}{x-2}<0$."),
    ("标根", "Sign chart", r"乘 $-1$ 反向：$\dfrac{(3x-11)(x+1)}{x-2}>0$，临界点 $-1,2,\dfrac{11}{3}$。", r"Critical points $-1,2,\dfrac{11}{3}$."),
    ("答案", "Answer", r"$\boxed{-1<x<2\ \text{或}\ x>\dfrac{11}{3}}$（B）。", r"$\boxed{\text{B}}$."),
]
S[10] = [
    ("换底", "Change of base", r"$\log2=\dfrac{\log x}{a}$，$\log5=\dfrac{\log x}{b}$，两者相加为 $1$。", r"$\log2+\log5=1$."),
    ("解 $\log x$", "Solve", r"$\log x\left(\dfrac1a+\dfrac1b\right)=1\Rightarrow\log x=\dfrac{ab}{a+b}$。", r"$\log x=\dfrac{ab}{a+b}$."),
    ("答案", "Answer", r"$\log(100x)=2+\dfrac{ab}{a+b}=\dfrac{2(a+b)+ab}{a+b}$，即 $\boxed{\text{A}}$。", r"$\boxed{\text{A}}$."),
]
S[11] = [
    ("化角", "Reduce", r"$\cot130^{\circ}=-\cot50^{\circ}$。", r"$\cot130^{\circ}=-\cot50^{\circ}$."),
    ("三角形", "Triangle", r"邻边 $a$、斜边 $b$，则对边 $\sqrt{b^{2}-a^{2}}$，$\cot50^{\circ}=\dfrac{a}{\sqrt{b^{2}-a^{2}}}$。", r"$\cot50^{\circ}=\dfrac{a}{\sqrt{b^{2}-a^{2}}}$."),
    ("答案", "Answer", r"$\boxed{-\dfrac{a}{\sqrt{b^{2}-a^{2}}}}$（C）。", r"$\boxed{\text{C}}$."),
]
S[12] = [
    ("倍角", "Double angle", r"$\cos4x=1-2\sin^{2}2x\Rightarrow f(t)=1-2t^{2}$。", r"$f(t)=1-2t^{2}$."),
    ("代入", "Substitute", r"$t=\cos\dfrac{\pi}{3}=\dfrac12$，$f=1-2\cdot\dfrac14=\dfrac12$。", r"$f\left(\tfrac12\right)=\tfrac12$."),
    ("答案", "Answer", r"$\boxed{\dfrac12}$（D）。", r"$\boxed{\tfrac12}$ (D)."),
]
S[13] = [
    ("余弦定理", "Cosine rule", r"最大角对 $32$：$\cos C=\dfrac{16^{2}+21^{2}-32^{2}}{2\cdot16\cdot21}$。", r"$\cos C=\dfrac{256+441-1024}{672}$."),
    ("算", "Compute", r"$\cos C=-\dfrac{327}{672}\approx-0.4866$。", r"$\approx-0.4866$."),
    ("答案", "Answer", r"$C\approx\boxed{119.12^{\circ}}$（A）。负余弦说明是钝角，B、C、D 都比 $120^{\circ}$ 更钝，可先排除。", r"$C\approx119.12^{\circ}$ (A)."),
]
S[14] = [
    ("排女士", "Seat women", r"$4$ 位女士围圆：$(4-1)!=6$。", r"$3!=6$."),
    ("插男士", "Insert men", r"桌上 $4$ 个空位，两位男士进去并讲顺序：$4\times3=12$。", r"$4\times3=12$."),
    ("答案", "Answer", r"$6\times12=\boxed{72}$（B）。", r"$72$ (B)."),
]
S[15] = [
    ("标准式", "Standard form", r"$3x-4y+5=0$，分母 $\sqrt{3^{2}+4^{2}}=5$。", r"$\dfrac{|3x-4y+5|}{5}$."),
    ("代点", "Substitute", r"$\dfrac{|6-4k+5|}{5}=\dfrac15\Rightarrow|11-4k|=1$。", r"$|11-4k|=1$."),
    ("答案", "Answer", r"$4k=10$ 或 $12$，$k=\boxed{\dfrac52\ \text{或}\ 3}$（C）。", r"$k=\dfrac52$ or $3$ (C)."),
]
S[16] = [
    ("斜率 $AC$", "Slope $AC$", r"$m_{AC}=\dfrac{1-7}{1+8}=-\dfrac23$。", r"$m_{AC}=-\dfrac23$."),
    ("$BC$ 相等", "Slope $BC$", r"$\dfrac{p}{-p-1}=-\dfrac23\Rightarrow-3p=-2p-2$。", r"$p=2$."),
    ("答案", "Answer", r"$p=\boxed{2}$（D）。", r"$p=2$ (D)."),
]
S[17] = [
    ("有理化", "Rationalise", r"$\dfrac{x}{x(\sqrt{x+16}+4)}=\dfrac{1}{\sqrt{x+16}+4}$。", r"$\dfrac{1}{\sqrt{x+16}+4}$."),
    ("答案", "Answer", r"$x\to0$ 时 $=\dfrac{1}{8}$，即 $\boxed{\dfrac18}$（C）。", r"$\dfrac18$ (C)."),
]
S[18] = [
    ("积化和差", "Product to sum", r"$2\cos4x\cos2x=\cos6x+\cos2x$。", r"$=\cos6x+\cos2x$."),
    ("积分", "Integrate", r"$\displaystyle\int\cos6x\,dx=\dfrac{\sin6x}{6}$，$\displaystyle\int\cos2x\,dx=\dfrac{\sin2x}{2}$。", r"$\dfrac{\sin6x}{6}+\dfrac{\sin2x}{2}$."),
    ("答案", "Answer", r"$\boxed{\dfrac16\sin6x+\dfrac12\sin2x+C}$（A）。", r"$\boxed{\text{A}}$."),
]
S[19] = [
    ("求导", "Differentiate", r"$S=4\pi r^{2}\Rightarrow\dfrac{dS}{dt}=8\pi r\dfrac{dr}{dt}$。", r"$\dfrac{dS}{dt}=8\pi r\dfrac{dr}{dt}$."),
    ("代入", "Substitute", r"$5=8\pi(5)\dfrac{dr}{dt}$。", r"$5=40\pi\dfrac{dr}{dt}$."),
    ("答案", "Answer", r"$\dfrac{dr}{dt}=\boxed{\dfrac{1}{8\pi}}\ \text{cm s}^{-1}$（B）。", r"$\dfrac{1}{8\pi}$ (B)."),
]
S[20] = [
    ("换元", "Substitute", r"$u=\pi x$，$dx=\dfrac{du}{\pi}$，$x:\ 0\to\dfrac{2}{\pi}$ 即 $u:\ 0\to2$。", r"$u=0\to2$."),
    ("代入", "Apply", r"原式 $=\dfrac{1}{\pi}\displaystyle\int_{0}^{2}f(u)\,du$。", r"$=\dfrac1\pi\int_0^2 f$."),
    ("答案", "Answer", r"$=\dfrac{4\pi}{\pi}=\boxed{4}$（D）。", r"$=4$ (D)."),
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
print('jitsin patched', n)