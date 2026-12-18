# -*- coding: utf-8 -*-
"""生成 2025 吉隆坡坤成中学 高级数学 预考（SE05）的题目 JSON"""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "2025-kuen-cheng-pre"

QS = []


def mcq(no, page, topic, topicZh, topicEn, zh, en, opts, ans, hint, hintEn, sol, solEn,
        figure=None, issue=None, issueEn=None):
    q = {
        "no": no, "label": str(no), "page": page,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "zh": zh, "en": en,
        "options": opts,
        "answer": ans,
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": "解", "labelEn": "Solution", "text": sol, "textEn": solEn}],
        "status": "checked",
    }
    if figure:
        q["figure"] = figure
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    QS.append(q)


def q2(no, page, section, marks, topic, topicZh, topicEn, parts, hint, hintEn, sol,
       figure=None, issue=None, issueEn=None, zh="", en="", table=None):
    q = {
        "no": no, "label": str(no), "page": page, "section": section, "marks": marks,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "zh": zh, "en": en,
        "hint": hint, "hintEn": hintEn,
        "solution": sol,
        "status": "checked",
        "parts": parts,
    }
    if table:
        q["table"] = table
    if figure:
        q["figure"] = figure
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    QS.append(q)


def P(label, marks, zh, en):
    return {"label": label, "marks": marks, "zh": zh, "en": en}


def S(label, labelEn, zh, en):
    return {"label": label, "labelEn": labelEn, "text": zh, "textEn": en}


# ==================== 试卷一 ====================
mcq(1, 5, "quadratic-roots", "二次方程的实根", "Real roots of a quadratic",
    r"若方程式 $3x^{2}+(k-x)x+2-k^{2}=0$ 的根为实数，求 $k$ 的取值范围。",
    r"If the roots of the equation $3x^{2}+(k-x)x+2-k^{2}=0$ are real, find the range of values of $k$.",
    [r"$-\dfrac43\le k\le\dfrac43$",
     {"zh": r"$k\le-\dfrac43$ 或 $k\ge\dfrac43$", "en": r"$k\le-\dfrac43$ or $k\ge\dfrac43$"},
     r"$-\dfrac23\le k\le\dfrac23$",
     {"zh": r"$k\le-\dfrac23$ 或 $k\ge\dfrac23$", "en": r"$k\le-\dfrac23$ or $k\ge\dfrac23$"}], 1,
    r"先把方程式整理成标准二次式，再令判别式 $\Delta=b^{2}-4ac\ge0$。",
    r"Tidy the equation into the standard quadratic form, then require the discriminant $\Delta=b^{2}-4ac\ge0$.",
    r"$(k-x)x=kx-x^{2}$，故方程式化为 $2x^{2}+kx+(2-k^{2})=0$。根为实数：$\Delta=k^{2}-8(2-k^{2})=9k^{2}-16\ge0$，即 $k^{2}\ge\dfrac{16}{9}$，得 $k\le-\dfrac43$ 或 $k\ge\dfrac43$。答案 B。",
    r"Since $(k-x)x=kx-x^{2}$, the equation becomes $2x^{2}+kx+(2-k^{2})=0$. The roots are real when $\Delta=k^{2}-8(2-k^{2})=9k^{2}-16\ge0$, i.e. $k^{2}\ge\dfrac{16}{9}$, so $k\le-\dfrac43$ or $k\ge\dfrac43$. Answer B.")

mcq(2, 5, "cubic-range", "三次函数的值域", "Range of a cubic on an interval",
    r"已知 $f(x)=2x^{3}+7x+3$ 且 $-4<x\le2$，求 $f(x)$ 的值域。",
    r"Given that $f(x)=2x^{3}+7x+3$ and $-4<x\le2$, find the range of $f(x)$.",
    [r"$-\dfrac{25}{8}\le f(x)\le25$", r"$7<f(x)<25$", r"$7\le f(x)\le25$",
     {"zh": "以上皆非", "en": "None of the above"}], 3,
    r"先求导判断单调性，再算区间两端的函数值。",
    r"Differentiate to decide the monotonicity, then evaluate $f$ at the two ends of the interval.",
    r"$f'(x)=6x^{2}+7>0$，故 $f$ 在区间上严格递增。$x\to-4^{+}$ 时 $f\to2(-64)+7(-4)+3=-153$；$f(2)=16+14+3=33$。值域为 $(-153,\,33]$，四个选项都不符，答案 D。",
    r"$f'(x)=6x^{2}+7>0$, so $f$ is strictly increasing on the interval. As $x\to-4^{+}$, $f\to2(-64)+7(-4)+3=-153$, and $f(2)=16+14+3=33$. The range is $(-153,\,33]$, which matches none of the options. Answer D.")

mcq(3, 5, "binomial", "二项式系数", "Coefficient in a binomial expansion",
    r"在 $(1-ax)^{24}$ 的展开式中，$x^{2}$ 的系数为 $69$，其中 $a>0$。求 $x^{3}$ 的系数。",
    r"The coefficient of $x^{2}$ is $69$ in the expansion of $(1-ax)^{24}$, where $a>0$. Find the coefficient of $x^{3}$.",
    ["$-253$", "$-32$", "$253$", "$1024$"], 0,
    r"第 $r+1$ 项为 $\dbinom{24}{r}(-ax)^{r}$，先用 $x^{2}$ 的系数定出 $a$。",
    r"The $(r+1)$-th term is $\dbinom{24}{r}(-ax)^{r}$; first use the coefficient of $x^{2}$ to find $a$.",
    r"$x^{2}$ 的系数为 $\dbinom{24}{2}a^{2}=276a^{2}=69$，故 $a^{2}=\dfrac14$；因 $a>0$，$a=\dfrac12$。$x^{3}$ 的系数为 $-\dbinom{24}{3}a^{3}=-2024\times\dfrac18=-253$。答案 A。",
    r"The coefficient of $x^{2}$ is $\dbinom{24}{2}a^{2}=276a^{2}=69$, so $a^{2}=\dfrac14$ and, since $a>0$, $a=\dfrac12$. The coefficient of $x^{3}$ is $-\dbinom{24}{3}a^{3}=-2024\times\dfrac18=-253$. Answer A.")

mcq(4, 5, "remainder-theorem", "余式定理", "Remainder theorem",
    r"已知 $f(x)=x^{4}-2x^{3}+1$。求 $f(x+2)$ 除以 $x+1$ 的余式。",
    r"Given that $f(x)=x^{4}-2x^{3}+1$. Find the remainder when $f(x+2)$ is divided by $x+1$.",
    ["$-2$", "$-1$", "$0$", "$1$"], 2,
    r"由余式定理，余式等于 $f((-1)+2)$。",
    r"By the remainder theorem the remainder is $f((-1)+2)$.",
    r"余式 $=f(-1+2)=f(1)=1-2+1=0$。答案 C。",
    r"The remainder is $f(-1+2)=f(1)=1-2+1=0$. Answer C.")

mcq(5, 5, "matrix", "矩阵乘法的条件", "When a matrix product is defined",
    r"若 $P=\begin{pmatrix}3&0&2\\1&8&4\end{pmatrix}$，$Q=\begin{pmatrix}6\\-1\\10\end{pmatrix}$，$R=\begin{pmatrix}11&6&9\\3&3&6\\-8&4&2\end{pmatrix}$，下列哪一个运算有定义？",
    r"If $P=\begin{pmatrix}3&0&2\\1&8&4\end{pmatrix}$, $Q=\begin{pmatrix}6\\-1\\10\end{pmatrix}$, $R=\begin{pmatrix}11&6&9\\3&3&6\\-8&4&2\end{pmatrix}$, which of the following calculations is defined?",
    ["$PRQ$", "$QRP$", "$RPQ$", "$RQP$"], 0,
    r"先写出三个矩阵的阶（$P$ 为 $2\times3$、$Q$ 为 $3\times1$、$R$ 为 $3\times3$），再逐项检查相邻两矩阵的列数与行数是否相等。",
    r"Write down the orders first ($P$ is $2\times3$, $Q$ is $3\times1$, $R$ is $3\times3$), then check the columns of each factor against the rows of the next one.",
    r"$P$ 为 $2\times3$、$Q$ 为 $3\times1$、$R$ 为 $3\times3$。$P$ 的列数 $3$ 等于 $R$ 的行数，$PR$ 为 $2\times3$；其列数 $3$ 又等于 $Q$ 的行数，故 $PRQ$ 有定义，为 $2\times1$ 矩阵。$QR$、$PQ$、$RP$ 均因阶数不合而无定义。答案 A。",
    r"$P$ is $2\times3$, $Q$ is $3\times1$, $R$ is $3\times3$. The three columns of $P$ match the three rows of $R$, so $PR$ is $2\times3$; its three columns match the three rows of $Q$, so $PRQ$ is defined and is a $2\times1$ matrix. The products $QR$, $PQ$ and $RP$ are all undefined. Answer A.",
    issue=r"按原卷所给答案取 A。不过按阶数检验，$RQP$ 其实也有定义（$RQ$ 为 $3\times1$，再乘 $P$ 得 $2\times1$），本题应只有一个正确答案，属原卷疏漏。",
    issueEn=r"The paper's answer, A, is adopted here. Strictly, however, $RQP$ is also defined ($RQ$ is $3\times1$, and multiplying by $P$ gives $2\times1$); the question should have a unique answer, so this is a slip in the original paper.")

mcq(6, 6, "inequality", "分式不等式", "A rational inequality",
    r"解不等式 $\dfrac{1}{x}<\dfrac{2}{x^{2}(x-1)}$。",
    r"Solve the inequality $\dfrac{1}{x}<\dfrac{2}{x^{2}(x-1)}$.",
    [{"zh": r"$x<-1$ 或 $1<x<2$", "en": r"$x<-1$ or $1<x<2$"},
     {"zh": r"$-1<x<1$ 或 $x>2$", "en": r"$-1<x<1$ or $x>2$"},
     {"zh": r"$-1<x<0$ 或 $1<x<2$", "en": r"$-1<x<0$ or $1<x<2$"},
     {"zh": r"$x<-1$ 或 $0<x<1$ 或 $x>2$", "en": r"$x<-1$ or $0<x<1$ or $x>2$"}], 0,
    r"移项通分，把所有项移到一边，再用符号表判断。",
    r"Bring everything to one side over a common denominator, then use a sign table.",
    r"$\dfrac{1}{x}-\dfrac{2}{x^{2}(x-1)}=\dfrac{x(x-1)-2}{x^{2}(x-1)}=\dfrac{(x-2)(x+1)}{x^{2}(x-1)}<0$。临界值为 $-1,0,1,2$。符号表：$x<-1$ 负，$(-1,0)$ 正，$(0,1)$ 正，$(1,2)$ 负，$x>2$ 正。故解为 $x<-1$ 或 $1<x<2$。答案 A。",
    r"$\dfrac{1}{x}-\dfrac{2}{x^{2}(x-1)}=\dfrac{x(x-1)-2}{x^{2}(x-1)}=\dfrac{(x-2)(x+1)}{x^{2}(x-1)}<0$. The critical values are $-1,0,1,2$. From the sign table the expression is negative on $x<-1$, positive on $(-1,0)$, positive on $(0,1)$, negative on $(1,2)$ and positive on $x>2$. Hence the solution is $x<-1$ or $1<x<2$. Answer A.")

mcq(7, 6, "ap", "等差数列", "Sum of an arithmetic progression",
    r"等差数列 $\{a_{n}\}$ 中，$a_{6}+a_{20}=8$，则首 $25$ 项之和为",
    r"In an arithmetic progression $\{a_{n}\}$, $a_{6}+a_{20}=8$, the sum of the first $25$ terms is",
    ["$200$", "$120$", "$100$", "$80$"], 2,
    r"$a_{6}+a_{20}=2a_{1}+24d$，而 $S_{25}=\dfrac{25}{2}(2a_{1}+24d)$，正好用上已知条件。",
    r"$a_{6}+a_{20}=2a_{1}+24d$, while $S_{25}=\dfrac{25}{2}(2a_{1}+24d)$ uses exactly that quantity.",
    r"$a_{6}+a_{20}=2a_{1}+24d=8$。$S_{25}=\dfrac{25}{2}(2a_{1}+24d)=\dfrac{25}{2}\times8=100$。答案 C。",
    r"$a_{6}+a_{20}=2a_{1}+24d=8$. Then $S_{25}=\dfrac{25}{2}(2a_{1}+24d)=\dfrac{25}{2}\times8=100$. Answer C.")

mcq(8, 6, "spherical", "球面距离", "Great-circle distance",
    r"已知 $A(43^{\circ}N,125^{\circ}W)$ 与 $B$ 在同一大圆上，$A$、$B$ 间的最短距离为 $6480$ 海里。求 $B$ 的位置。",
    r"Given that $A(43^{\circ}N,125^{\circ}W)$ and $B$ are located at a great circle. The shortest distance between $A$ and $B$ is $6480$ n.m. Find the location of $B$.",
    [r"$(43^{\circ}N,55^{\circ}E)$", r"$(29^{\circ}N,55^{\circ}E)$",
     r"$(29^{\circ}N,125^{\circ}W)$", r"$(43^{\circ}S,125^{\circ}W)$"], 1,
    r"角距 $=6480\div60=108^{\circ}$，再逐个选项用球面余弦公式检验。",
    r"The angular distance is $6480\div60=108^{\circ}$; test each option with the spherical cosine formula.",
    r"角距 $=6480\div60=108^{\circ}$。取 $B(29^{\circ}N,55^{\circ}E)$：它与 $A$ 的经度相差 $180^{\circ}$（$125^{\circ}W$ 与 $55^{\circ}E$ 是同一条大圆上的对径经线），$\cos d=\sin43^{\circ}\sin29^{\circ}+\cos43^{\circ}\cos29^{\circ}\cos180^{\circ}=0.3306-0.6397=-0.3091$，得 $d=108^{\circ}$，符合题意。其余选项的角距分别约为 $84^{\circ}$、$0^{\circ}$、$86^{\circ}$，均不合。答案 B。",
    r"The angular distance is $6480\div60=108^{\circ}$. Take $B(29^{\circ}N,55^{\circ}E)$: its longitude differs from that of $A$ by $180^{\circ}$ ($125^{\circ}W$ and $55^{\circ}E$ are opposite meridians of the same great circle), and $\cos d=\sin43^{\circ}\sin29^{\circ}+\cos43^{\circ}\cos29^{\circ}\cos180^{\circ}=0.3306-0.6397=-0.3091$, giving $d=108^{\circ}$, as required. The other options give angular distances of about $84^{\circ}$, $0^{\circ}$ and $86^{\circ}$. Answer B.")

mcq(9, 6, "trig", "诱导公式", "A reduction formula",
    r"已知 $\cos\theta=\dfrac{k}{2}$，$\theta\in\left[\pi,\dfrac{3\pi}{2}\right]$。求 $\cos\left(\dfrac{\pi}{2}+\theta\right)$ 的值。",
    r"Given that $\cos\theta=\dfrac{k}{2}$, $\theta\in\left[\pi,\dfrac{3\pi}{2}\right]$. Find the value of $\cos\left(\dfrac{\pi}{2}+\theta\right)$.",
    [r"$\dfrac{\sqrt{4-k^{2}}}{2}$", r"$-\dfrac{\sqrt{4-k^{2}}}{2}$",
     r"$-\dfrac{\sqrt{4-k^{2}}}{2k}$", r"$\dfrac{\sqrt{4-k^{2}}}{2k}$"], 0,
    r"先化简 $\cos\left(\dfrac{\pi}{2}+\theta\right)=-\sin\theta$，再按 $\theta$ 的象限决定 $\sin\theta$ 的符号。",
    r"First simplify $\cos\left(\dfrac{\pi}{2}+\theta\right)=-\sin\theta$, then fix the sign of $\sin\theta$ from the quadrant of $\theta$.",
    r"$\cos\left(\dfrac{\pi}{2}+\theta\right)=-\sin\theta$。$\theta$ 在第三象限，故 $\sin\theta<0$；又 $\sin^{2}\theta=1-\dfrac{k^{2}}{4}=\dfrac{4-k^{2}}{4}$，所以 $\sin\theta=-\dfrac{\sqrt{4-k^{2}}}{2}$，于是 $\cos\left(\dfrac{\pi}{2}+\theta\right)=\dfrac{\sqrt{4-k^{2}}}{2}$。答案 A。",
    r"$\cos\left(\dfrac{\pi}{2}+\theta\right)=-\sin\theta$. Since $\theta$ is in the third quadrant, $\sin\theta<0$; also $\sin^{2}\theta=1-\dfrac{k^{2}}{4}=\dfrac{4-k^{2}}{4}$, so $\sin\theta=-\dfrac{\sqrt{4-k^{2}}}{2}$ and therefore $\cos\left(\dfrac{\pi}{2}+\theta\right)=\dfrac{\sqrt{4-k^{2}}}{2}$. Answer A.")

mcq(10, 6, "sine-rule", "正弦定理与比例", "Ratios of sides and sines",
    r"在 $\triangle ABC$ 中，$(a+b):(b+c):(a+c)=4:5:6$，求 $\sin A:\sin B:\sin C$。",
    r"In $\triangle ABC$, $(a+b):(b+c):(a+c)=4:5:6$, find $\sin A:\sin B:\sin C$.",
    ["$3:7:5$", "$6:4:5$", "$5:6:4$", "$5:3:7$"], 3,
    r"设 $a+b=4t$、$b+c=5t$、$a+c=6t$，先解出 $a,b,c$，再用正弦定理换成正弦之比。",
    r"Let $a+b=4t$, $b+c=5t$, $a+c=6t$, solve for $a,b,c$, then use the sine rule to pass to sines.",
    r"令 $a+b=4t$、$b+c=5t$、$a+c=6t$。三式相加得 $2(a+b+c)=15t$，即 $a+b+c=7.5t$，于是 $a=2.5t$、$b=1.5t$、$c=3.5t$，故 $a:b:c=5:3:7$。由正弦定理 $\sin A:\sin B:\sin C=a:b:c=5:3:7$。答案 D。",
    r"Let $a+b=4t$, $b+c=5t$, $a+c=6t$. Adding gives $2(a+b+c)=15t$, so $a+b+c=7.5t$, hence $a=2.5t$, $b=1.5t$, $c=3.5t$ and $a:b:c=5:3:7$. By the sine rule $\sin A:\sin B:\sin C=a:b:c=5:3:7$. Answer D.")

mcq(11, 7, "trig-extremum", "三角函数的最值", "Minimum of a trigonometric expression",
    r"已知 $y=2-3\sin\left(\dfrac{x}{2}-\dfrac{\pi}{4}\right)$，其中 $-\pi\le x\le\pi$。求 $y$ 的最小值。",
    r"Given that $y=2-3\sin\left(\dfrac{x}{2}-\dfrac{\pi}{4}\right)$, where $-\pi\le x\le\pi$. Find the smallest value of $y$.",
    ["$-3$", "$-1$", "$1$", "$3$"], 1,
    r"先求角 $\dfrac{x}{2}-\dfrac{\pi}{4}$ 的范围，再看 $\sin$ 在该范围内取到的最大、最小值。",
    r"Find the range of the angle $\dfrac{x}{2}-\dfrac{\pi}{4}$, then read off the largest and smallest values of $\sin$ there.",
    r"$-\pi\le x\le\pi$ 给出 $-\dfrac{3\pi}{4}\le\dfrac{x}{2}-\dfrac{\pi}{4}\le\dfrac{\pi}{4}$。在该范围内 $\sin$ 随角增大，故最大值为 $\sin\dfrac{\pi}{4}=\dfrac{\sqrt2}{2}$（$x=\pi$ 时取到），最小值在 $x=-\pi$ 时为 $-\dfrac{\sqrt2}{2}$。于是 $y=2-3\sin u$ 的最小值为 $2-3\times\dfrac{\sqrt2}{2}=2-\dfrac{3\sqrt2}{2}\approx-0.12$。精确最小值不在选项中，最接近的选项为 $-1$，答案 B。",
    r"$-\pi\le x\le\pi$ gives $-\dfrac{3\pi}{4}\le\dfrac{x}{2}-\dfrac{\pi}{4}\le\dfrac{\pi}{4}$. On this interval $\sin u$ increases with $u$, so its largest value is $\sin\dfrac{\pi}{4}=\dfrac{\sqrt2}{2}$ (at $x=\pi$) and its smallest is $-\dfrac{\sqrt2}{2}$ (at $x=-\pi$). Hence the smallest value of $y=2-3\sin u$ is $2-3\times\dfrac{\sqrt2}{2}=2-\dfrac{3\sqrt2}{2}\approx-0.12$. The exact minimum is not among the options; the nearest is $-1$, so the answer is B.",
    issue=r"精确最小值为 $2-\dfrac{3\sqrt2}{2}\approx-0.12$，四个选项都没有这个数，按最接近者取 B（$-1$）。原卷选项应有误。",
    issueEn=r"The exact minimum is $2-\dfrac{3\sqrt2}{2}\approx-0.12$, which appears in none of the options; the nearest option, B ($-1$), is adopted. The options of the original paper appear to be in error.")

mcq(12, 7, "permutation", "排列（女生不相邻）", "Permutations with no two girls adjacent",
    r"$5$ 名男生与 $3$ 名女生排成一列。求任意两名女生都不相邻的排法数。",
    r"5 boys and 3 girls are to form a line. Find the number of arrangements in which no two girls stand next to each other.",
    ["$720$", "$2400$", "$3600$", "$14400$"], 3,
    r"先排男生，再在男生之间的空位插入女生。",
    r"Arrange the boys first, then insert the girls into the gaps between them.",
    r"先排 $5$ 名男生：$5!=120$ 种；前后连同中间共 $6$ 个空位，选 $3$ 个排女生：$\dbinom{6}{3}\times3!=20\times6=120$ 种。共 $120\times120=14400$ 种。答案 D。",
    r"Arrange the 5 boys first: $5!=120$ ways. This leaves 6 gaps (including the two ends); choose 3 of them and permute the girls: $\dbinom{6}{3}\times3!=20\times6=120$ ways. Altogether $120\times120=14400$ arrangements. Answer D.")

mcq(13, 7, "probability", "同色球的概率", "Probability of two balls of the same colour",
    r"袋中有 $6$ 个红球与 $4$ 个白球。随机从袋中抽出两个球，求两球同色的概率。",
    r"A bag contains 6 red balls and 4 white balls. Two balls are drawn at random from the bag. Find the probability that the two balls are of the same colour.",
    [r"$\dfrac{4}{25}$", r"$\dfrac{21}{50}$", r"$\dfrac{13}{25}$", r"$\dfrac{7}{15}$"], 3,
    r"分别数两红与两白的情形，再除以总抽法数。",
    r"Count the two-red and two-white cases separately, then divide by the total number of pairs.",
    r"同色情形：$\dbinom{6}{2}+\dbinom{4}{2}=15+6=21$；总抽法：$\dbinom{10}{2}=45$。概率 $=\dfrac{21}{45}=\dfrac{7}{15}$。答案 D。",
    r"Same-colour cases: $\dbinom{6}{2}+\dbinom{4}{2}=15+6=21$; total pairs: $\dbinom{10}{2}=45$. The probability is $\dfrac{21}{45}=\dfrac{7}{15}$. Answer D.")

mcq(14, 7, "expectation", "数学期望", "Expected value",
    r"Andy 花 RM5 买了一张彩票。彩票共售出 $500$ 张，将抽出 $5$ 名得奖者：首奖 RM250、二奖 RM150、三奖 RM100，第四与第五名各得 RM50。求 Andy 所得奖金的期望值。",
    r"Andy purchased a RM5 lottery ticket. A total of 500 tickets are sold. 5 winners will be drawn. 1st prize will be RM 250, 2nd prize will be RM 150, 3rd prize will be RM 100. The 4th and 5th place winners will each receive RM 50. What is the expected value of Andy's winnings?",
    [r"$-\mathrm{RM}\,3.50$", r"$\mathrm{RM}\,3.50$", r"$-\mathrm{RM}\,3.80$", r"$\mathrm{RM}\,3.80$"], 2,
    r"先算发出的奖金总额，再平均分给 $500$ 张票，最后扣除票价。",
    r"Add up the total prize money, spread it over the 500 tickets, then subtract the price of a ticket.",
    r"奖金总额 $=250+150+100+50+50=600$，每张票的期望奖金 $=\dfrac{600}{500}=1.20$。扣除票价 $5$：期望净收益 $=1.20-5=-3.80$。答案 C。",
    r"Total prize money $=250+150+100+50+50=600$, so the expected prize per ticket is $\dfrac{600}{500}=1.20$. Subtracting the price of $5$: the expected net gain is $1.20-5=-3.80$. Answer C.")

mcq(15, 7, "line", "直线与垂直", "Perpendicular lines",
    r"直线 $l$ 经过点 $(a,1-a)$，垂直于 $2x+3y-1=0$，且在 $y$ 轴上的截距为 $\dfrac52$。求 $a$ 的值。",
    r"A straight line $l$ passes through $(a,1-a)$ is perpendicular to $2x+3y-1=0$ and intersect $y$-axis at $\dfrac52$. Find the value of $a$.",
    [r"$-\dfrac92$", "$-1$", r"$-\dfrac35$", "$3$"], 2,
    r"由垂直关系求 $l$ 的斜率，再用 $y$ 轴截距写出 $l$ 的方程，最后代入 $(a,1-a)$。",
    r"Get the gradient of $l$ from the perpendicular condition, write the equation of $l$ using its $y$-intercept, then substitute $(a,1-a)$.",
    r"$2x+3y-1=0$ 的斜率为 $-\dfrac23$，故 $l$ 的斜率为 $\dfrac32$；又 $l$ 在 $y$ 轴截距为 $\dfrac52$，即 $y=\dfrac32x+\dfrac52$。代入 $(a,1-a)$：$1-a=\dfrac32a+\dfrac52$，得 $-\dfrac32=\dfrac52a$，即 $a=-\dfrac35$。答案 C。",
    r"The gradient of $2x+3y-1=0$ is $-\dfrac23$, so $l$ has gradient $\dfrac32$; with $y$-intercept $\dfrac52$, $l$ is $y=\dfrac32x+\dfrac52$. Substituting $(a,1-a)$: $1-a=\dfrac32a+\dfrac52$, so $-\dfrac32=\dfrac52a$ and $a=-\dfrac35$. Answer C.")

mcq(16, 7, "circle", "圆的最远距离", "Farthest distance from a circle",
    r"求点 $(7,-4)$ 到圆 $x^{2}+y^{2}-6x+14y+49=0$ 的最远距离。",
    r"Find the longest distance from $(7,-4)$ to $x^{2}+y^{2}-6x+14y+49=0$.",
    ["$2$", "$5$", "$7$", "$8$"], 3,
    r"先配方求圆心与半径，最远距离 $=$ 点到圆心的距离 $+$ 半径。",
    r"Complete the square to get the centre and radius; the longest distance is the distance to the centre plus the radius.",
    r"配方：$(x-3)^{2}+(y+7)^{2}=9$，圆心 $C(3,-7)$、半径 $r=3$。$PC=\sqrt{(7-3)^{2}+(-4+7)^{2}}=\sqrt{16+9}=5$。最远距离 $=PC+r=5+3=8$。答案 D。",
    r"Completing squares: $(x-3)^{2}+(y+7)^{2}=9$, so the centre is $C(3,-7)$ and $r=3$. $PC=\sqrt{(7-3)^{2}+(-4+7)^{2}}=\sqrt{16+9}=5$. The longest distance is $PC+r=5+3=8$. Answer D.")

mcq(17, 8, "limit", "重要极限", "A standard limit",
    r"求 $\displaystyle\lim_{x\to\infty}\left(\dfrac{x}{x-3}\right)^{x-3}$。",
    r"Evaluate $\displaystyle\lim_{x\to\infty}\left(\dfrac{x}{x-3}\right)^{x-3}$.",
    ["$e^{-3}$", "$e$", "$e^{3}$", "$3e$"], 2,
    r"把底数写成 $1+\dfrac{3}{x-3}$，再用 $\lim_{t\to\infty}\left(1+\dfrac1t\right)^{t}=e$。",
    r"Write the base as $1+\dfrac{3}{x-3}$ and use $\lim_{t\to\infty}\left(1+\dfrac1t\right)^{t}=e$.",
    r"$\left(\dfrac{x}{x-3}\right)^{x-3}=\left(1+\dfrac{3}{x-3}\right)^{x-3}=\left[\left(1+\dfrac{3}{x-3}\right)^{\frac{x-3}{3}}\right]^{3}\to e^{3}$。答案 C。",
    r"$\left(\dfrac{x}{x-3}\right)^{x-3}=\left(1+\dfrac{3}{x-3}\right)^{x-3}=\left[\left(1+\dfrac{3}{x-3}\right)^{\frac{x-3}{3}}\right]^{3}\to e^{3}$. Answer C.")

mcq(18, 8, "normal", "隐函数求导与法线", "Normal to an implicit curve",
    r"求曲线 $x^{2}y+xy^{2}+2=0$ 在点 $(-1,-1)$ 处的法线方程。",
    r"Find the equation of normal to the curve $x^{2}y+xy^{2}+2=0$ at point where $(-1,-1)$.",
    ["$x-y=0$", "$x+y=-2$", "$x-y=-2$", "$x+y=0$"], 0,
    r"两边对 $x$ 隐函数求导，代点求斜率，再取负倒数得法线斜率。",
    r"Differentiate both sides implicitly with respect to $x$, substitute the point for the gradient, then take the negative reciprocal for the normal.",
    r"两边对 $x$ 求导：$2xy+x^{2}y'+y^{2}+2xyy'=0$。代入 $(-1,-1)$：$2+y'+1+2y'=0$，得 $y'=-1$。法线斜率 $=1$，过 $(-1,-1)$：$y+1=x+1$，即 $x-y=0$。答案 A。",
    r"Differentiating both sides with respect to $x$: $2xy+x^{2}y'+y^{2}+2xyy'=0$. Substituting $(-1,-1)$: $2+y'+1+2y'=0$, giving $y'=-1$. The normal has gradient $1$ and passes through $(-1,-1)$: $y+1=x+1$, i.e. $x-y=0$. Answer A.")

mcq(19, 8, "definite-integral", "定积分的性质", "Properties of definite integrals",
    r"已知 $\displaystyle\int_{0}^{4}f(x)\,dx=5$ 且 $\displaystyle\int_{4}^{8}f(x)\,dx=7$，求 $\displaystyle\int_{0}^{4}\left[f(2x)-1\right]dx$。",
    r"Given that $\displaystyle\int_{0}^{4}f(x)\,dx=5$ and $\displaystyle\int_{4}^{8}f(x)\,dx=7$, find $\displaystyle\int_{0}^{4}\left[f(2x)-1\right]dx$.",
    ["$1$", "$2$", "$6$", "$8$"], 1,
    r"令 $u=2x$ 换元，注意 $dx=\dfrac12du$ 与积分上下限的变动。",
    r"Substitute $u=2x$, remembering $dx=\dfrac12du$ and how the limits change.",
    r"$\int_{0}^{4}f(2x)dx=\dfrac12\int_{0}^{8}f(x)dx=\dfrac12(5+7)=6$；又 $\int_{0}^{4}1\,dx=4$。故原式 $=6-4=2$。答案 B。",
    r"$\int_{0}^{4}f(2x)dx=\dfrac12\int_{0}^{8}f(x)dx=\dfrac12(5+7)=6$, and $\int_{0}^{4}1\,dx=4$. Hence the integral equals $6-4=2$. Answer B.")

mcq(20, 8, "chain-rule", "对数与链式法则", "Differentiating a logarithmic function",
    r"已知 $f(x)=\ln\left[\sin\left(x^{2}-2\right)\right]$，求 $f'(x)$。",
    r"Given that $f(x)=\ln\left[\sin\left(x^{2}-2\right)\right]$, find $f'(x)$.",
    [r"$\cot\left(x^{2}-2\right)$", r"$\tan\left(x^{2}-2\right)$",
     r"$2x\cot\left(x^{2}-2\right)$", r"$\dfrac{2x}{\sin\left(x^{2}-2\right)}$"], 2,
    r"外层取对数、内层是正弦，两次用链式法则。",
    r"An outer logarithm with an inner sine: apply the chain rule twice.",
    r"$f'(x)=\dfrac{1}{\sin(x^{2}-2)}\cdot\cos(x^{2}-2)\cdot2x=2x\cot(x^{2}-2)$。答案 C。",
    r"$f'(x)=\dfrac{1}{\sin(x^{2}-2)}\cdot\cos(x^{2}-2)\cdot2x=2x\cot(x^{2}-2)$. Answer C.")

# ==================== 试卷二 甲组 ====================
q2(1, 5, "p2a", "4%", "quadratic-roots", "根与系数的关系", "Roots and coefficients",
   [], r"新根之和、之积都可以用 $\alpha+\beta$ 与 $\alpha\beta$ 表示。",
   r"Both the sum and the product of the new roots can be written in terms of $\alpha+\beta$ and $\alpha\beta$.",
   [S("解", "Solution",
      r"由根与系数的关系：$\alpha+\beta=-\dfrac32$，$\alpha\beta=-2$。",
      r"By the relations between roots and coefficients, $\alpha+\beta=-\dfrac32$ and $\alpha\beta=-2$."),
    S("新根之和", "Sum of the new roots",
      r"$(3\alpha-\beta)+(3\beta-\alpha)=2(\alpha+\beta)=2\left(-\dfrac32\right)=-3$。",
      r"$(3\alpha-\beta)+(3\beta-\alpha)=2(\alpha+\beta)=2\left(-\dfrac32\right)=-3$."),
    S("新根之积", "Product of the new roots",
      r"$(3\alpha-\beta)(3\beta-\alpha)=9\alpha\beta-3\alpha^{2}-3\beta^{2}+\alpha\beta=10\alpha\beta-3\left[(\alpha+\beta)^{2}-2\alpha\beta\right]$。代入得 $10(-2)-3\left(\dfrac94+4\right)=-20-\dfrac{75}{4}=-\dfrac{155}{4}$。",
      r"$(3\alpha-\beta)(3\beta-\alpha)=9\alpha\beta-3\alpha^{2}-3\beta^{2}+\alpha\beta=10\alpha\beta-3\left[(\alpha+\beta)^{2}-2\alpha\beta\right]$. Substituting, $10(-2)-3\left(\dfrac94+4\right)=-20-\dfrac{75}{4}=-\dfrac{155}{4}$."),
    S("方程式", "The equation",
      r"所求方程式为 $x^{2}-(-3)x+\left(-\dfrac{155}{4}\right)=0$，即 $4x^{2}+12x-155=0$（与原卷手写答案一致）。",
      r"The required equation is $x^{2}-(-3)x+\left(-\dfrac{155}{4}\right)=0$, i.e. $4x^{2}+12x-155=0$.")],
   zh=r"已知方程式 $2x^{2}+3x-4=0$ 的两根为 $\alpha$ 与 $\beta$。求以 $3\alpha-\beta$ 与 $3\beta-\alpha$ 为根的一元二次方程式。",
   en=r"Given that the equation $2x^{2}+3x-4=0$ has roots $\alpha$ and $\beta$. Find a quadratic equation with roots $3\alpha-\beta$ and $3\beta-\alpha$.")

q2(2, 5, "p2a", "4%", "solid-geometry", "正四面体的两面角", "Dihedral angle of a regular tetrahedron",
   [], r"取 $VB$ 的中点 $M$，则 $AM\perp VB$、$CM\perp VB$，两面角就是 $\angle AMC$，用余弦定理即可。",
   r"Let $M$ be the midpoint of $VB$; then $AM\perp VB$ and $CM\perp VB$, so the dihedral angle is $\angle AMC$ and the cosine rule finishes it.",
   [S("作图", "Construction",
      r"设 $M$ 为 $VB$ 的中点。因 $\triangle VAB$ 与 $\triangle VBC$ 都是边长为 $2$ 的正三角形，故 $AM\perp VB$、$CM\perp VB$。于是平面 $VAB$ 与平面 $VBC$ 的两面角为 $\angle AMC$。",
      r"Let $M$ be the midpoint of $VB$. Since $\triangle VAB$ and $\triangle VBC$ are equilateral with side $2$, $AM\perp VB$ and $CM\perp VB$. Hence the dihedral angle between planes $VAB$ and $VBC$ is $\angle AMC$."),
    S("边长", "Lengths",
      r"正三角形的高 $AM=CM=2\sin60^{\circ}=\sqrt3$；又 $AC=2$（正四面体的棱）。",
      r"The altitude of an equilateral triangle gives $AM=CM=2\sin60^{\circ}=\sqrt3$, and $AC=2$ (an edge of the tetrahedron)."),
    S("余弦定理", "Cosine rule",
      r"$\cos\angle AMC=\dfrac{AM^{2}+CM^{2}-AC^{2}}{2\cdot AM\cdot CM}=\dfrac{3+3-4}{2\times3}=\dfrac{2}{6}=\dfrac13$。故两面角为 $\cos^{-1}\left(\dfrac13\right)\approx70.53^{\circ}$，得证。",
      r"$\cos\angle AMC=\dfrac{AM^{2}+CM^{2}-AC^{2}}{2\cdot AM\cdot CM}=\dfrac{3+3-4}{2\times3}=\dfrac{2}{6}=\dfrac13$. Hence the dihedral angle is $\cos^{-1}\left(\dfrac13\right)\approx70.53^{\circ}$, as required.")],
   zh=r"图一所示为正四面体 $VABC$，棱长为 $2$ 单位。证明平面 $VAB$ 与平面 $VBC$ 的夹角为 $\cos^{-1}\left(\dfrac13\right)$。",
   en=r"Diagram 1 shows a tetrahedron $VABC$ with sides 2 unit. Prove that the angle between $VAB$ and plane $VBC$ is $\cos^{-1}\left(\dfrac13\right)$.",
   figure={"src": "fig-tetra.svg",
           "alt": "正四面体 VABC，V 在顶端，A 在左前，B 在前下，C 在右后，AC 为隐藏棱（虚线）",
           "caption": "图一（甲 2）",
           "captionEn": "Diagram 1 (A2)"})

q2(3, 5, "p2a", "4%", "combinatorics", "组合与数字排列", "Combinations and digit arrangements",
   [P("(a)", "2%", r"从十八名委员中选出三名执委，共有多少种不同的选法？",
      r"How many different way are there of selecting three executive committee members from eighteen general committee members?"),
    P("(b)", "2%", r"用数字 $1,5,7,7,7,8$ 可以组成多少个大于 $500000$ 的六位奇数？",
      r"How many different 6 digit odd numbers greater than 500,000 can be formed by using the digits 1, 5, 7, 7, 7, 8?")],
   r"(a) 选出执委与顺序无关，用组合数。(b) 先看末位（必须为奇数），再看首位（必须 $\ge5$），重复的数字 $7$ 要除以阶乘去掉重复。",
   r"(a) Choosing office-bearers is order-free, so use a combination. (b) Deal with the last digit first (it must be odd), then the leading digit (at least $5$), and divide by the factorial of the repeated digit $7$.",
   [S("(a) 组合数", "(a) A combination",
      r"$\dbinom{18}{3}=\dfrac{18\times17\times16}{3\times2\times1}=816$ 种。",
      r"$\dbinom{18}{3}=\dfrac{18\times17\times16}{3\times2\times1}=816$ ways."),
    S("(b) 分类", "(b) Cases",
      r"六个数字全部用上，其中 $7$ 重复三次。要求末位为奇数（$1,5,7$）、首位 $\ge5$（$5,7,8$）。按首位分类。",
      r"All six digits are used, with $7$ repeated three times. The last digit must be odd ($1,5,7$) and the leading digit at least $5$ ($5,7,8$). Classify by the leading digit."),
    S("(b) 首位 5", "(b) Leading digit 5",
      r"剩下 $\{1,7,7,7,8\}$，末位只能取 $1$ 或 $7$：末位 $1$ 有 $\dfrac{4!}{3!}=4$ 个，末位 $7$ 有 $\dfrac{4!}{2!}=12$ 个，共 $16$ 个。",
      r"What remains is $\{1,7,7,7,8\}$ and the last digit can only be $1$ or $7$: $1$ gives $\dfrac{4!}{3!}=4$ numbers and $7$ gives $\dfrac{4!}{2!}=12$, so $16$ in all."),
    S("(b) 首位 7", "(b) Leading digit 7",
      r"剩下 $\{1,5,7,7,8\}$：末位 $1$ 有 $\dfrac{4!}{2!}=12$ 个，末位 $5$ 有 $12$ 个，末位 $7$ 有 $4!=24$ 个，共 $48$ 个。",
      r"What remains is $\{1,5,7,7,8\}$: last digit $1$ gives $\dfrac{4!}{2!}=12$, last digit $5$ gives $12$, last digit $7$ gives $4!=24$, so $48$ in all."),
    S("(b) 首位 8", "(b) Leading digit 8",
      r"剩下 $\{1,5,7,7,7\}$：末位 $1$ 有 $\dfrac{4!}{3!}=4$ 个，末位 $5$ 有 $4$ 个，末位 $7$ 有 $\dfrac{4!}{2!}=12$ 个，共 $20$ 个。",
      r"What remains is $\{1,5,7,7,7\}$: last digit $1$ gives $\dfrac{4!}{3!}=4$, last digit $5$ gives $4$, last digit $7$ gives $\dfrac{4!}{2!}=12$, so $20$ in all."),
    S("(b) 结论", "(b) Conclusion",
      r"合计 $16+48+20=84$ 个不同的六位奇数。",
      r"Altogether $16+48+20=84$ different six-digit odd numbers.")])

q2(4, 5, "p2a", "4%", "locus", "轨迹方程与圆锥曲线", "Loci and conics",
   [], r"「点到 $x$ 轴的距离」就是 $|y|$；把两段距离代入条件后平方，整理成标准形式。",
   r"The distance from the $x$-axis is $|y|$; substitute both distances into the condition, square, and tidy into standard form.",
   [S("列式", "Set up",
      r"设动点 $P(x,y)$。与 $x$ 轴的距离为 $|y|$，与 $(-1,3)$ 的距离为 $\sqrt{(x+1)^{2}+(y-3)^{2}}$，故 $|y|=2\sqrt{(x+1)^{2}+(y-3)^{2}}$。",
      r"Let $P(x,y)$. Its distance from the $x$-axis is $|y|$ and its distance from $(-1,3)$ is $\sqrt{(x+1)^{2}+(y-3)^{2}}$, so $|y|=2\sqrt{(x+1)^{2}+(y-3)^{2}}$."),
    S("平方整理", "Squaring",
      r"平方：$y^{2}=4\left[(x+1)^{2}+(y-3)^{2}\right]$，展开得 $y^{2}=4(x+1)^{2}+4y^{2}-24y+36$，即 $4(x+1)^{2}+3y^{2}-24y+36=0$。",
      r"Squaring gives $y^{2}=4\left[(x+1)^{2}+(y-3)^{2}\right]$, i.e. $y^{2}=4(x+1)^{2}+4y^{2}-24y+36$, so $4(x+1)^{2}+3y^{2}-24y+36=0$."),
    S("标准形式", "Standard form",
      r"配方：$4(x+1)^{2}+3(y-4)^{2}=48-36=12$，即 $\dfrac{(x+1)^{2}}{3}+\dfrac{(y-4)^{2}}{4}=1$。轨迹是以 $(-1,4)$ 为中心、半长轴 $2$（竖直方向）、半短轴 $\sqrt3$ 的椭圆。",
      r"Completing the square: $4(x+1)^{2}+3(y-4)^{2}=48-36=12$, i.e. $\dfrac{(x+1)^{2}}{3}+\dfrac{(y-4)^{2}}{4}=1$. The locus is an ellipse centred at $(-1,4)$ with semi-major axis $2$ (vertical) and semi-minor axis $\sqrt3$.")],
   zh=r"动点 $P$ 与 $x$ 轴的距离，恒为它与点 $(-1,3)$ 距离的 $2$ 倍。求点 $P$ 的轨迹。",
   en=r"A moving point $P$ moves such that its distance from $x$-axis is always 2 times its distance from $(-1,3)$. Find the locus of point $P$.")

q2(5, 5, "p2a", "4%", "second-derivative", "二阶微分方程", "A second-order differential equation",
   [], r"求出 $y'$ 与 $y''$ 后直接代入左边，把同类项合并即可。",
   r"Find $y'$ and $y''$, substitute into the left-hand side and collect like terms.",
   [S("一阶导", "First derivative",
      r"$y=e^{x}\cos x$，$y'=e^{x}\cos x-e^{x}\sin x=e^{x}(\cos x-\sin x)$。",
      r"$y=e^{x}\cos x$, so $y'=e^{x}\cos x-e^{x}\sin x=e^{x}(\cos x-\sin x)$."),
    S("二阶导", "Second derivative",
      r"$y''=e^{x}(\cos x-\sin x)+e^{x}(-\sin x-\cos x)=-2e^{x}\sin x$。",
      r"$y''=e^{x}(\cos x-\sin x)+e^{x}(-\sin x-\cos x)=-2e^{x}\sin x$."),
    S("代入", "Substitute",
      r"$y''-2y'+2y=-2e^{x}\sin x-2e^{x}(\cos x-\sin x)+2e^{x}\cos x=-2e^{x}\sin x+2e^{x}\sin x-2e^{x}\cos x+2e^{x}\cos x=0$，得证。",
      r"$y''-2y'+2y=-2e^{x}\sin x-2e^{x}(\cos x-\sin x)+2e^{x}\cos x=(-2+2)e^{x}\sin x+(-2+2)e^{x}\cos x=0$, as required.")],
   zh=r"若 $y=e^{x}\cos x$，证明 $\dfrac{d^{2}y}{dx^{2}}-2\dfrac{dy}{dx}+2y=0$。",
   en=r"If $y=e^{x}\cos x$, prove that $\dfrac{d^{2}y}{dx^{2}}-2\dfrac{dy}{dx}+2y=0$.")

# ==================== 试卷二 乙组 ====================
q2(6, 6, "p2b", "10%", "logarithm-polynomial", "对数方程与多项式", "A logarithmic equation and a polynomial",
   [P("(a)", "4%", r"解方程式 $2\left(\log_{9}x+\log_{x}9\right)=5$。",
      r"Solve the equation $2\left(\log_{9}x+\log_{x}9\right)=5$."),
    P("(b)(i)", "2%", r"已知 $f(x)=6x^{4}+17x^{3}+ax^{2}+bx-6$，其中 $a$、$b$ 为常数。若 $x-1$ 是 $f(x)$ 的因式，且 $f(x)$ 除以 $x+1$ 的余式为 $4$，求 $a$ 与 $b$ 的值。",
      r"Given that $f(x)=6x^{4}+17x^{3}+ax^{2}+bx-6$, where $a$ and $b$ are constants. If $x-1$ is a factor of $f(x)$ and when $f(x)$ is divided by $x+1$ the remainder is $4$, find the values of $a$ and $b$."),
    P("(b)(ii)", "2%", r"将 $f(x)$ 完全因式分解。",
      r"Factorize $f(x)$ completely."),
    P("(b)(iii)", "2%", r"解不等式 $f(x)>0$。",
      r"Solve the inequality $f(x)>0$.")],
   r"(a) 令 $t=\log_{9}x$，注意 $\log_{x}9=\dfrac1t$。(b) 用因式定理（$f(1)=0$）与余式定理（$f(-1)=4$）建立方程组。",
   r"(a) Put $t=\log_{9}x$ and note that $\log_{x}9=\dfrac1t$. (b) Use the factor theorem ($f(1)=0$) and the remainder theorem ($f(-1)=4$) to get two equations.",
   [S("(a) 换元", "(a) Substitution",
      r"令 $t=\log_{9}x$，则 $\log_{x}9=\dfrac1t$（$x>0$，$x\ne1$）。方程式化为 $2\left(t+\dfrac1t\right)=5$，即 $2t^{2}-5t+2=0$。",
      r"Let $t=\log_{9}x$; then $\log_{x}9=\dfrac1t$ ($x>0$, $x\ne1$). The equation becomes $2\left(t+\dfrac1t\right)=5$, i.e. $2t^{2}-5t+2=0$."),
    S("(a) 求解", "(a) Solving",
      r"$(2t-1)(t-2)=0$，得 $t=\dfrac12$ 或 $t=2$。故 $x=9^{1/2}=3$ 或 $x=9^{2}=81$。两解均满足 $x>0$、$x\ne1$。",
      r"$(2t-1)(t-2)=0$ gives $t=\dfrac12$ or $t=2$, so $x=9^{1/2}=3$ or $x=9^{2}=81$. Both satisfy $x>0$, $x\ne1$."),
    S("(b)(i) 列方程", "(b)(i) Setting up",
      r"$x-1$ 为因式：$f(1)=6+17+a+b-6=0$，即 $a+b=-17$。余式 $f(-1)=6-17+a-b-6=4$，即 $a-b=21$。",
      r"$x-1$ is a factor: $f(1)=6+17+a+b-6=0$, so $a+b=-17$. The remainder gives $f(-1)=6-17+a-b-6=4$, so $a-b=21$."),
    S("(b)(i) 答案", "(b)(i) Answer",
      r"解得 $a=2$、$b=-19$。此时 $f(x)=6x^{4}+17x^{3}+2x^{2}-19x-6$。",
      r"Solving, $a=2$ and $b=-19$, so $f(x)=6x^{4}+17x^{3}+2x^{2}-19x-6$."),
    S("(b)(ii) 因式分解", "(b)(ii) Factorizing",
      r"$f(x)=(x-1)(6x^{3}+23x^{2}+25x+6)$。再由 $f(-2)=0$ 得因式 $x+2$：$6x^{3}+23x^{2}+25x+6=(x+2)(6x^{2}+11x+3)=(x+2)(2x+3)(3x+1)$。故 $f(x)=(x-1)(x+2)(2x+3)(3x+1)$。",
      r"$f(x)=(x-1)(6x^{3}+23x^{2}+25x+6)$. Since $f(-2)=0$, $x+2$ is also a factor: $6x^{3}+23x^{2}+25x+6=(x+2)(6x^{2}+11x+3)=(x+2)(2x+3)(3x+1)$. Hence $f(x)=(x-1)(x+2)(2x+3)(3x+1)$."),
    S("(b)(iii) 符号表", "(b)(iii) Sign table",
      r"零点为 $-2,-\dfrac32,-\dfrac13,1$，首项系数为正。符号依次为 $+,-,+,−,+$，故 $f(x)>0$ 的解为 $x<-2$ 或 $-\dfrac32<x<-\dfrac13$ 或 $x>1$。",
      r"The zeros are $-2,-\dfrac32,-\dfrac13,1$ and the leading coefficient is positive, so the signs are $+,-,+,−,+$. Hence $f(x)>0$ for $x<-2$, $-\dfrac32<x<-\dfrac13$ or $x>1$.")])

q2(7, 6, "p2b", "10%", "ap-surds-partial", "等差数列、根式方程与部分分式", "An AP, a surd equation and partial fractions",
   [P("(a)", "3%", r"一等差数列的前三项为 $-\dfrac98$、$-\dfrac58$、$-\dfrac18$。证明其前 $n$ 项之和为 $S_{n}=\dfrac{n}{8}(2n-11)$。",
      r"The first three terms of an arithmetic progression are $-\dfrac98$, $-\dfrac58$, $-\dfrac18$. Show that the sum, $S_{n}$, of the first $n$ terms of this series is $S_{n}=\dfrac{n}{8}(2n-11)$."),
    P("(b)", "4%", r"解方程式 $\sqrt{2x+8}-\sqrt{6x+1}=1$。",
      r"Solve $\sqrt{2x+8}-\sqrt{6x+1}=1$."),
    P("(c)", "3%", r"已知 $\dfrac{x^{2}-2x-1}{x^{3}-x^{2}+x-1}\equiv\dfrac{A}{x-1}+\dfrac{Bx+C}{x^{2}+1}$，求 $A$、$B$、$C$ 的值。",
      r"Given that $\dfrac{x^{2}-2x-1}{x^{3}-x^{2}+x-1}\equiv\dfrac{A}{x-1}+\dfrac{Bx+C}{x^{2}+1}$, find the value of $A$, $B$ and $C$.")],
   r"(a) 先求公差 $d$，再用 $S_{n}=\dfrac n2\left[2a+(n-1)d\right]$。(b) 把一根式移到右边再平方，最后必须验算增根。(c) 两边乘 $(x-1)(x^{2}+1)$ 比较系数，或先代 $x=1$ 求 $A$。",
   r"(a) Find the common difference $d$ first, then use $S_{n}=\dfrac n2\left[2a+(n-1)d\right]$. (b) Move one surd to the other side before squaring, and check for extraneous roots at the end. (c) Multiply both sides by $(x-1)(x^{2}+1)$ and compare coefficients, or substitute $x=1$ to get $A$ first.",
   [S("(a) 公差", "(a) Common difference",
      r"$d=-\dfrac58-\left(-\dfrac98\right)=\dfrac12$，首项 $a=-\dfrac98$。",
      r"$d=-\dfrac58-\left(-\dfrac98\right)=\dfrac12$ and the first term is $a=-\dfrac98$."),
    S("(a) 求和", "(a) Summing",
      r"$S_{n}=\dfrac n2\left[2\left(-\dfrac98\right)+(n-1)\cdot\dfrac12\right]=\dfrac n2\cdot\dfrac{-9+2n-2}{4}=\dfrac{n(2n-11)}{8}$，得证。",
      r"$S_{n}=\dfrac n2\left[2\left(-\dfrac98\right)+(n-1)\cdot\dfrac12\right]=\dfrac n2\cdot\dfrac{2n-11}{4}=\dfrac{n(2n-11)}{8}$, as required."),
    S("(b) 平方", "(b) Squaring",
      r"需 $2x+8\ge0$、$6x+1\ge0$，即 $x\ge-\dfrac16$。移项：$\sqrt{2x+8}=1+\sqrt{6x+1}$，平方得 $2x+8=1+6x+1+2\sqrt{6x+1}$，即 $6-4x=2\sqrt{6x+1}$，$3-2x=\sqrt{6x+1}$。",
      r"We need $2x+8\ge0$ and $6x+1\ge0$, i.e. $x\ge-\dfrac16$. Rearranged, $\sqrt{2x+8}=1+\sqrt{6x+1}$; squaring gives $2x+8=1+6x+1+2\sqrt{6x+1}$, i.e. $6-4x=2\sqrt{6x+1}$ and so $3-2x=\sqrt{6x+1}$."),
    S("(b) 求解与验算", "(b) Solve and check",
      r"再平方：$9-12x+4x^{2}=6x+1$，即 $4x^{2}-18x+8=0$，$2x^{2}-9x+4=0$，得 $x=\dfrac12$ 或 $x=4$。验算：$x=4$ 时 $\sqrt{16}-\sqrt{25}=4-5=-1\ne1$，为增根，舍去；$x=\dfrac12$ 时 $\sqrt9-\sqrt4=3-2=1$ ✓。故 $x=\dfrac12$。",
      r"Squaring again: $9-12x+4x^{2}=6x+1$, i.e. $4x^{2}-18x+8=0$ or $2x^{2}-9x+4=0$, giving $x=\dfrac12$ or $x=4$. Check: for $x=4$, $\sqrt{16}-\sqrt{25}=4-5=-1\ne1$, an extraneous root, so reject it; for $x=\dfrac12$, $\sqrt9-\sqrt4=3-2=1$ ✓. Hence $x=\dfrac12$."),
    S("(c) 分解分母", "(c) Factorizing the denominator",
      r"$x^{3}-x^{2}+x-1=(x-1)(x^{2}+1)$。两边乘 $(x-1)(x^{2}+1)$：$x^{2}-2x-1=A(x^{2}+1)+(Bx+C)(x-1)$。",
      r"$x^{3}-x^{2}+x-1=(x-1)(x^{2}+1)$. Multiplying both sides by $(x-1)(x^{2}+1)$: $x^{2}-2x-1=A(x^{2}+1)+(Bx+C)(x-1)$."),
    S("(c) 比较系数", "(c) Comparing coefficients",
      r"令 $x=1$：$-2=2A$，$A=-1$。展开比较：$x^{2}$ 系数 $1=A+B$，故 $B=2$；常数项 $-1=A-C$，故 $C=0$。检验 $x$ 项：$-2=-B+C=-2$ ✓。故 $A=-1$、$B=2$、$C=0$。",
      r"Put $x=1$: $-2=2A$, so $A=-1$. Comparing coefficients: of $x^{2}$, $1=A+B$ gives $B=2$; the constant term gives $-1=A-C$, so $C=0$. The $x$ coefficient checks: $-2=-B+C=-2$ ✓. Hence $A=-1$, $B=2$, $C=0$.")])

q2(8, 6, "p2b", "10%", "trigonometry", "三角恒等式与三角方程", "Trigonometric identities and equations",
   [P("(a)", "2%", r"证明 $\cos2x=\dfrac{1-\tan^{2}x}{1+\tan^{2}x}$。",
      r"Prove that $\cos2x=\dfrac{1-\tan^{2}x}{1+\tan^{2}x}$."),
    P("(b)", "3%", r"已知 $\sin\alpha\sin\beta=-\dfrac{3}{13}$ 且 $\cos(\alpha+\beta)=-\dfrac{33}{65}$，求 $\dfrac{1}{\cot\alpha\cot\beta}$ 的值。",
      r"Given that $\sin\alpha\sin\beta=-\dfrac{3}{13}$ and $\cos(\alpha+\beta)=-\dfrac{33}{65}$, find the value of $\dfrac{1}{\cot\alpha\cot\beta}$."),
    P("(c)", "5%", r"将 $\sqrt3\sin x+\cos x$ 表成 $R\sin(x+\theta)$ 的形式，其中 $R>0$、$\theta$ 为锐角。据此解 $3\sin x+\sqrt3\cos x=-1$，$0\le x\le2\pi$。",
      r"Express $\sqrt3\sin x+\cos x$ in form of $R\sin(x+\theta)$, where $R>0$ and $\theta$ is an acute angle. Hence, solve $3\sin x+\sqrt3\cos x=-1$ for $0\le x\le2\pi$.")],
   r"(a) 把右边化成 $\cos$、$\sin$ 再化简。(b) 先由 $\cos(\alpha+\beta)$ 的展开式反求 $\cos\alpha\cos\beta$，注意 $\cot\alpha\cot\beta=\dfrac{\cos\alpha\cos\beta}{\sin\alpha\sin\beta}$。(c) 注意第二个方程可先提出 $\sqrt3$。",
   r"(a) Turn the right-hand side into sines and cosines and simplify. (b) First use the expansion of $\cos(\alpha+\beta)$ to find $\cos\alpha\cos\beta$, noting $\cot\alpha\cot\beta=\dfrac{\cos\alpha\cos\beta}{\sin\alpha\sin\beta}$. (c) Note that the second equation can start with a factor $\sqrt3$.",
   [S("(a) 由右边出发", "(a) Starting from the right",
      r"$\dfrac{1-\tan^{2}x}{1+\tan^{2}x}=\dfrac{1-\dfrac{\sin^{2}x}{\cos^{2}x}}{1+\dfrac{\sin^{2}x}{\cos^{2}x}}=\dfrac{\cos^{2}x-\sin^{2}x}{\cos^{2}x+\sin^{2}x}=\cos2x$，得证。",
      r"$\dfrac{1-\tan^{2}x}{1+\tan^{2}x}=\dfrac{1-\dfrac{\sin^{2}x}{\cos^{2}x}}{1+\dfrac{\sin^{2}x}{\cos^{2}x}}=\dfrac{\cos^{2}x-\sin^{2}x}{\cos^{2}x+\sin^{2}x}=\cos2x$, as required."),
    S("(b) 求余弦之积", "(b) The product of the cosines",
      r"$\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta$，故 $\cos\alpha\cos\beta=-\dfrac{33}{65}+\left(-\dfrac{3}{13}\right)=-\dfrac{33}{65}-\dfrac{15}{65}=-\dfrac{48}{65}$。",
      r"$\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta$, so $\cos\alpha\cos\beta=-\dfrac{33}{65}+\left(-\dfrac{3}{13}\right)=-\dfrac{33}{65}-\dfrac{15}{65}=-\dfrac{48}{65}$."),
    S("(b) 求值", "(b) Evaluate",
      r"$\dfrac{1}{\cot\alpha\cot\beta}=\tan\alpha\tan\beta=\dfrac{\sin\alpha\sin\beta}{\cos\alpha\cos\beta}=\dfrac{-\dfrac{3}{13}}{-\dfrac{48}{65}}=\dfrac{3}{13}\times\dfrac{65}{48}=\dfrac{5}{16}$。",
      r"$\dfrac{1}{\cot\alpha\cot\beta}=\tan\alpha\tan\beta=\dfrac{\sin\alpha\sin\beta}{\cos\alpha\cos\beta}=\dfrac{-\dfrac{3}{13}}{-\dfrac{48}{65}}=\dfrac{3}{13}\times\dfrac{65}{48}=\dfrac{5}{16}$."),
    S("(c) 合成", "(c) Combining",
      r"$R=\sqrt{3+1}=2$，$\tan\theta=\dfrac{1}{\sqrt3}$，$\theta=30^{\circ}$，故 $\sqrt3\sin x+\cos x=2\sin(x+30^{\circ})$。",
      r"$R=\sqrt{3+1}=2$ and $\tan\theta=\dfrac{1}{\sqrt3}$, so $\theta=30^{\circ}$ and $\sqrt3\sin x+\cos x=2\sin(x+30^{\circ})$."),
    S("(c) 解方程", "(c) Solving",
      r"$3\sin x+\sqrt3\cos x=\sqrt3\left(\sqrt3\sin x+\cos x\right)=2\sqrt3\sin(x+30^{\circ})=-1$，故 $\sin(x+30^{\circ})=-\dfrac{1}{2\sqrt3}\approx-0.28868$。基本角 $\approx16.78^{\circ}$，在 $0\le x\le2\pi$ 内 $x+30^{\circ}$ 取 $196.78^{\circ}$ 或 $343.22^{\circ}$，得 $x\approx166.78^{\circ}$ 或 $x\approx313.22^{\circ}$（约 $2.91$ 或 $5.47$ 弧度）。",
      r"$3\sin x+\sqrt3\cos x=\sqrt3\left(\sqrt3\sin x+\cos x\right)=2\sqrt3\sin(x+30^{\circ})=-1$, so $\sin(x+30^{\circ})=-\dfrac{1}{2\sqrt3}\approx-0.28868$. The basic angle is about $16.78^{\circ}$, and for $0\le x\le2\pi$ we take $x+30^{\circ}=196.78^{\circ}$ or $343.22^{\circ}$, giving $x\approx166.78^{\circ}$ or $x\approx313.22^{\circ}$ (about $2.91$ or $5.47$ radians).")])

q2(9, 7, "p2b", "10%", "coordinates-circle", "坐标几何与圆", "Coordinate geometry and circles",
   [P("(a)", "2%", r"已知两点 $A(-2,-3)$ 与 $B(0,-7)$。若 $P$ 以 $2:3$ 的比例外分 $AB$，求 $P$ 的坐标。",
      r"Given two points $A(-2,-3)$ and $B(0,-7)$. If $P$ divides $AB$ externally in the ratio $2:3$, find the coordinates of $P$."),
    P("(b)", "4%", r"已知 $P(8,0)$ 是 $Q$ 关于直线 $3x-2y+2=0$ 的反射像，求 $Q$ 的坐标。",
      r"Given that $P(8,0)$ is image of $Q$ under reflection at $3x-2y+2=0$. Find the coordinates of $Q$."),
    P("(c)", "4%", r"求与 $x$ 轴、$y$ 轴都相切且过点 $(1,2)$ 的圆的方程。",
      r"Find the equation of a circle which touches both $x$-axis and $y$-axis and passes through the point $(1,2)$.")],
   r"(a) 外分公式为 $P=\dfrac{mB-nA}{m-n}$，注意分母是两比例之差。(b) 先求 $P$ 在直线上的垂足，$Q$ 是 $P$ 关于垂足的对称点。(c) 与两轴都相切，圆心在第一象限时为 $(r,r)$，半径 $r$。",
   r"(a) For external division $P=\dfrac{mB-nA}{m-n}$, with the difference of the two ratios in the denominator. (b) Find the foot of the perpendicular from $P$ to the line; $Q$ is the reflection of $P$ in that foot. (c) Touching both axes with the centre in the first quadrant means the centre is $(r,r)$ and the radius is $r$.",
   [S("(a) 外分", "(a) External division",
      r"$P=\dfrac{2B-3A}{2-3}=3A-2B=3(-2,-3)-2(0,-7)=(-6-0,\,-9+14)=(-6,5)$。",
      r"$P=\dfrac{2B-3A}{2-3}=3A-2B=3(-2,-3)-2(0,-7)=(-6,\,-9)+(0,14)=(-6,5)$."),
    S("(b) 垂足", "(b) The foot",
      r"过 $P(8,0)$ 且垂直于 $3x-2y+2=0$ 的直线斜率为 $-\dfrac23$，方程为 $y=-\dfrac23(x-8)$。与 $3x-2y+2=0$ 联立：$3x-2\left[-\dfrac23(x-8)\right]+2=0$，乘以 $3$：$9x+4(x-8)+6=0$，得 $x=2$，$y=4$。垂足 $F(2,4)$。",
      r"The line through $P(8,0)$ perpendicular to $3x-2y+2=0$ has gradient $-\dfrac23$, i.e. $y=-\dfrac23(x-8)$. Solving with $3x-2y+2=0$: $3x+\dfrac43(x-8)+2=0$, and multiplying by $3$ gives $9x+4(x-8)+6=0$, so $x=2$ and $y=4$. The foot is $F(2,4)$."),
    S("(b) 反射点", "(b) The reflection",
      r"$F$ 是 $PQ$ 的中点，故 $Q=2F-P=(4,8)-(8,0)=(-4,8)$。检验：$QF$ 的中点为 $(2,4)$ 在直线上（$6-8+2=0$ ✓），且 $PQ$ 斜率 $\dfrac{8-0}{-4-8}=-\dfrac23$ 与直线垂直 ✓。",
      r"$F$ is the midpoint of $PQ$, so $Q=2F-P=(4,8)-(8,0)=(-4,8)$. Check: the midpoint of $QP$ is $(2,4)$, which lies on the line ($6-8+2=0$ ✓), and the gradient of $QP$, $\dfrac{8-0}{-4-8}=-\dfrac23$, is perpendicular to the line ✓."),
    S("(c) 设圆心", "(c) Setting the centre",
      r"圆心在第一象限时设为 $(r,r)$，半径 $r$：$(x-r)^{2}+(y-r)^{2}=r^{2}$。过 $(1,2)$：$(1-r)^{2}+(2-r)^{2}=r^{2}$，展开得 $r^{2}-6r+5=0$，$r=1$ 或 $r=5$。",
      r"Take the centre as $(r,r)$ in the first quadrant with radius $r$: $(x-r)^{2}+(y-r)^{2}=r^{2}$. Passing through $(1,2)$ gives $(1-r)^{2}+(2-r)^{2}=r^{2}$, i.e. $r^{2}-6r+5=0$, so $r=1$ or $r=5$."),
    S("(c) 答案", "(c) Answer",
      r"两解：$(x-1)^{2}+(y-1)^{2}=1$ 与 $(x-5)^{2}+(y-5)^{2}=25$。点 $(1,2)$ 到圆心 $(1,1)$ 的距离为 $1$、到 $(5,5)$ 为 $\sqrt{16+9}=5$，均等于半径 ✓。",
      r"Two circles: $(x-1)^{2}+(y-1)^{2}=1$ and $(x-5)^{2}+(y-5)^{2}=25$. The point $(1,2)$ is at distance $1$ from $(1,1)$ and $\sqrt{16+9}=5$ from $(5,5)$, both equal to the respective radii ✓.")])

q2(10, 7, "p2b", "10%", "statistics", "统计量与正态分布", "Statistics and the normal distribution",
   [P("(a)(i)", "1%", r"若众数为 $2$，求 $x$ 的最大值。",
      r"If the mode is $2$, find the maximum value of $x$."),
    P("(a)(ii)", "2%", r"若平均数大于 $2.6$，求 $x$ 的最小值。",
      r"If the mean is greater than $2.6$, find the minimum value of $x$."),
    P("(b)(i)", "3%", r"已知六个数 $2,x,y,9,11,15$ 按递增次序排列，且平均数与中位数同为 $8$。求 $x$ 与 $y$ 的值。",
      r"Given that six numbers $2,x,y,9,11$ and $15$ are arranged in an ascending order. Given that the mean is same as its median, that is $8$. Find the value of $x$ and of $y$."),
    P("(b)(ii)", "2%", r"求标准差。",
      r"Find the standard deviation."),
    P("(b)(iii)", "2%", r"求变异系数。",
      r"Find the coefficient of variation.")],
   r"(a)(i) 众数为 $2$ 表示 $2$ 的人数最多且唯一。(a)(ii) 用平均数公式解不等式，$x$ 为人数须取整数。(b) 六个数中位数为中间两个数的平均，即 $\dfrac{y+9}{2}$。",
   r"(a)(i) A mode of $2$ means the frequency of $2$ is strictly the largest. (a)(ii) Write the mean as an inequality; $x$ counts pupils, so it is an integer. (b) For six numbers the median is the mean of the middle two, namely $\dfrac{y+9}{2}$.",
   [S("(a)(i)", "(a)(i)",
      r"$2$ 已出现 $5$ 次，要成为唯一的众数需 $x<5$，又 $x$ 为非负整数，故 $x$ 的最大值为 $4$。",
      r"$2$ already occurs $5$ times; to be the unique mode we need $x<5$, and $x$ is a non-negative integer, so the maximum is $4$."),
    S("(a)(ii)", "(a)(ii)",
      r"平均数 $=\dfrac{3+10+3x+12+5}{12+x}=\dfrac{30+3x}{12+x}>2.6$，即 $30+3x>31.2+2.6x$，$0.4x>1.2$，$x>3$。故 $x$ 的最小值为 $4$。",
      r"The mean is $\dfrac{3+10+3x+12+5}{12+x}=\dfrac{30+3x}{12+x}>2.6$, i.e. $30+3x>31.2+2.6x$, $0.4x>1.2$, so $x>3$ and the minimum value of $x$ is $4$."),
    S("(b)(i)", "(b)(i)",
      r"中位数 $=\dfrac{y+9}{2}=8$，得 $y=7$。总和 $=6\times8=48$，故 $2+x+7+9+11+15=48$，即 $x+44=48$，$x=4$。检验递增次序 $2,4,7,9,11,15$ ✓。",
      r"The median is $\dfrac{y+9}{2}=8$, so $y=7$. The total is $6\times8=48$, hence $2+x+7+9+11+15=48$, giving $x=4$. The order $2,4,7,9,11,15$ is ascending ✓."),
    S("(b)(ii)", "(b)(ii)",
      r"离差为 $-6,-4,-1,1,3,7$，平方和 $=36+16+1+1+9+49=112$。标准差 $\sigma=\sqrt{\dfrac{112}{6}}=\sqrt{18.67}\approx4.32$（若按样本标准差除以 $5$，则为 $4.73$）。",
      r"The deviations are $-6,-4,-1,1,3,7$ and the sum of squares is $112$. The standard deviation is $\sigma=\sqrt{\dfrac{112}{6}}=\sqrt{18.67}\approx4.32$ (or $4.73$ if the divisor $n-1=5$ is used)."),
    S("(b)(iii)", "(b)(iii)",
      r"变异系数 $=\dfrac{\sigma}{\bar x}=\dfrac{4.32}{8}\approx0.540$，即 $54.0\%$。",
      r"The coefficient of variation is $\dfrac{\sigma}{\bar x}=\dfrac{4.32}{8}\approx0.540$, i.e. $54.0\%$.")],
   zh=r"某班学生一次测验的成绩如表一所示。",
   en=r"The marks scored by a group of pupils in a class test are shown in Table 1.",
   table={"head": [{"zh": "分数", "en": "Marks"}, "1", "2", "3", "4", "5"],
          "rows": [[{"zh": "学生人数", "en": "Number of pupils"}, "3", "5", "x", "3", "1"]]})

q2(11, 7, "p2b", "10%", "differentiation-integration", "驻点与积分", "Stationary points and an integral",
   [P("(a)(i)", "3%", r"已知 $(2,a)$ 是曲线 $y=x^{3}+bx^{2}+3$ 的驻点，求 $a$ 与 $b$ 的值。",
      r"Given that $(2,a)$ is a turning point to the curve $y=x^{3}+bx^{2}+3$. Determine the value of $a$ and $b$."),
    P("(a)(ii)", "2%", r"求另一个驻点。",
      r"Find the other turning point."),
    P("(a)(iii)", "2%", r"判断这些驻点是极大值还是极小值。",
      r"Determine whether these turning points are local maximum or local minimum."),
    P("(b)", "3%", r"求 $\displaystyle\int\dfrac{x}{\sqrt{2x+1}}\,dx$。",
      r"Find $\displaystyle\int\dfrac{x}{\sqrt{2x+1}}\,dx$.")],
   r"(a) 驻点处 $y'=0$，先由 $x=2$ 定出 $b$，再回代求 $a$，最后用二阶导判断极值性质。(b) 令 $u=2x+1$ 换元最省力。",
   r"(a) At a turning point $y'=0$: use $x=2$ to find $b$, substitute back for $a$, then use the second derivative to classify. (b) The substitution $u=2x+1$ is the simplest route.",
   [S("(a)(i)", "(a)(i)",
      r"$y'=3x^{2}+2bx$。$x=2$ 处 $y'=0$：$12+4b=0$，$b=-3$。又 $y(2)=8-12+3=-1$，故 $a=-1$。",
      r"$y'=3x^{2}+2bx$. At $x=2$, $y'=0$ gives $12+4b=0$, so $b=-3$. Also $y(2)=8-12+3=-1$, so $a=-1$."),
    S("(a)(ii)", "(a)(ii)",
      r"$y'=3x^{2}-6x=3x(x-2)=0$，另一驻点为 $x=0$，$y(0)=3$，即 $(0,3)$。",
      r"$y'=3x^{2}-6x=3x(x-2)=0$, so the other turning point is $x=0$ with $y(0)=3$, i.e. $(0,3)$."),
    S("(a)(iii)", "(a)(iii)",
      r"$y''=6x-6$。$x=0$ 时 $y''=-6<0$，$(0,3)$ 为极大值点；$x=2$ 时 $y''=6>0$，$(2,-1)$ 为极小值点。",
      r"$y''=6x-6$. At $x=0$, $y''=-6<0$, so $(0,3)$ is a local maximum; at $x=2$, $y''=6>0$, so $(2,-1)$ is a local minimum."),
    S("(b) 换元", "(b) Substitution",
      r"令 $u=2x+1$，则 $x=\dfrac{u-1}{2}$，$dx=\dfrac12du$：$\displaystyle\int\dfrac{x}{\sqrt{2x+1}}dx=\int\dfrac{u-1}{2\sqrt u}\cdot\dfrac{du}{2}=\dfrac14\int\left(u^{1/2}-u^{-1/2}\right)du$。",
      r"Put $u=2x+1$; then $x=\dfrac{u-1}{2}$ and $dx=\dfrac12du$, so $\displaystyle\int\dfrac{x}{\sqrt{2x+1}}dx=\int\dfrac{u-1}{2\sqrt u}\cdot\dfrac{du}{2}=\dfrac14\int\left(u^{1/2}-u^{-1/2}\right)du$."),
    S("(b) 积分", "(b) Integrating",
      r"$=\dfrac14\left(\dfrac23u^{3/2}-2u^{1/2}\right)+C=\dfrac{\sqrt u}{6}(u-3)+C=\dfrac13(x-1)\sqrt{2x+1}+C$。求导检验：$\dfrac13\sqrt{2x+1}+\dfrac13(x-1)\cdot\dfrac{1}{\sqrt{2x+1}}=\dfrac{(2x+1)+(x-1)}{3\sqrt{2x+1}}=\dfrac{x}{\sqrt{2x+1}}$ ✓。",
      r"$=\dfrac14\left(\dfrac23u^{3/2}-2u^{1/2}\right)+C=\dfrac{\sqrt u}{6}(u-3)+C=\dfrac13(x-1)\sqrt{2x+1}+C$. Check by differentiating: $\dfrac13\sqrt{2x+1}+\dfrac{x-1}{3\sqrt{2x+1}}=\dfrac{(2x+1)+(x-1)}{3\sqrt{2x+1}}=\dfrac{x}{\sqrt{2x+1}}$ ✓.")])

q2(12, 8, "p2b", "10%", "integration-rate", "定积分求面积与小增量", "Area by integration and small increments",
   [P("(a)", "6%", r"图二中，证明由曲线 $y=e^{x}$、$y=e^{-x+1}$、$y$ 轴与直线 $x=1$ 所围成的区域面积为 $2e+2-4\sqrt e$。",
      r"In Diagram 2, show that the area bounded by the curves $y=e^{x}$, $y=e^{-x+1}$, $y$-axis and $x=1$ is $2e+2-4\sqrt e$."),
    P("(b)", "4%", r"已知 $y=2x^{3}$。若 $x$ 增加 $0.2\%$，求 $y$ 的近似百分比变化。",
      r"Given that $y=2x^{3}$. If $x$ increased by $0.2\%$, find the approximate percentage change in $y$.")],
   r"(a) 先求两曲线交点 $x=\dfrac12$，再分 $[0,\frac12]$ 与 $[\frac12,1]$ 两段积分，注意每段谁在上。(b) 用 $\dfrac{\delta y}{y}\approx\dfrac{dy}{dx}\cdot\dfrac{\delta x}{y}$，即相对变化是自变量的 $3$ 倍。",
   r"(a) Find the intersection $x=\dfrac12$, then integrate over $[0,\frac12]$ and $[\frac12,1]$, watching which curve is on top. (b) Use $\dfrac{\delta y}{y}\approx\dfrac{dy}{dx}\cdot\dfrac{\delta x}{y}$: the relative change is three times that of $x$.",
   [S("(a) 交点", "(a) Intersection",
      r"令 $e^{x}=e^{-x+1}$，得 $x=-x+1$，$x=\dfrac12$，交点为 $\left(\dfrac12,\sqrt e\right)$。$0<x<\dfrac12$ 时 $e^{-x+1}>e^{x}$，$\dfrac12<x<1$ 时 $e^{x}>e^{-x+1}$。",
      r"Setting $e^{x}=e^{-x+1}$ gives $x=-x+1$, so $x=\dfrac12$ and the curves meet at $\left(\dfrac12,\sqrt e\right)$. On $0<x<\dfrac12$, $e^{-x+1}>e^{x}$; on $\dfrac12<x<1$, $e^{x}>e^{-x+1}$."),
    S("(a) 分段积分", "(a) Two integrals",
      r"面积 $=\displaystyle\int_{0}^{1/2}\left(e^{-x+1}-e^{x}\right)dx+\int_{1/2}^{1}\left(e^{x}-e^{-x+1}\right)dx$。",
      r"Area $=\displaystyle\int_{0}^{1/2}\left(e^{-x+1}-e^{x}\right)dx+\int_{1/2}^{1}\left(e^{x}-e^{-x+1}\right)dx$."),
    S("(a) 计算", "(a) Evaluating",
      r"第一段：$\left[-e^{-x+1}-e^{x}\right]_{0}^{1/2}=\left(-\sqrt e-\sqrt e\right)-(-e-1)=e+1-2\sqrt e$。第二段：$\left[e^{x}+e^{-x+1}\right]_{1/2}^{1}=(e+1)-\left(2\sqrt e\right)=e+1-2\sqrt e$。合计 $2e+2-4\sqrt e$，得证。",
      r"First part: $\left[-e^{-x+1}-e^{x}\right]_{0}^{1/2}=(-2\sqrt e)-(-e-1)=e+1-2\sqrt e$. Second part: $\left[e^{x}+e^{-x+1}\right]_{1/2}^{1}=(e+1)-2\sqrt e=e+1-2\sqrt e$. Summing gives $2e+2-4\sqrt e$, as required."),
    S("(b) 求导", "(b) Differentiate",
      r"$\dfrac{dy}{dx}=6x^{2}$，故 $\dfrac{\delta y}{y}\approx\dfrac{6x^{2}}{2x^{3}}\delta x=3\cdot\dfrac{\delta x}{x}$。",
      r"$\dfrac{dy}{dx}=6x^{2}$, so $\dfrac{\delta y}{y}\approx\dfrac{6x^{2}}{2x^{3}}\delta x=3\cdot\dfrac{\delta x}{x}$."),
    S("(b) 结论", "(b) Conclusion",
      r"$\dfrac{\delta x}{x}=0.2\%$，故 $\dfrac{\delta y}{y}\approx3\times0.2\%=0.6\%$，即 $y$ 约增加 $0.6\%$。",
      r"With $\dfrac{\delta x}{x}=0.2\%$, $\dfrac{\delta y}{y}\approx3\times0.2\%=0.6\%$, so $y$ increases by about $0.6\%$.")],
   zh=r"",
   en=r"",
   figure={"src": "fig-area.svg",
           "alt": "两条曲线 y = e^x 与 y = e^(−x+1) 在 y 轴与 x = 1 之间围成的区域",
           "caption": "图二（乙 12）",
           "captionEn": "Diagram 2 (B12)"})

data = {
    "paper": SLUG,
    "section": "2025 年度吉隆坡坤成中学高级数学预考（SE05）",
    "note": "试卷一 20 题选择题（每题 2%，共 40%）；试卷二 Section A 5 题必答（20%）、Section B 7 题选答 4 题（40%）。原卷以英文出题，题目已加上华文对照；原卷不提供答案，解答为自行计算并逐题复核。原卷选择题第 5 题有两个选项都符合矩阵乘法条件、第 11 题选项与精确最小值不符，均已在题卡内注明。",
    "questions": QS,
}

out = os.path.join(ROOT, "data", "questions-%s.json" % SLUG)
with io.open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(QS), "questions")