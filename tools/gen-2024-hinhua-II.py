# -*- coding: utf-8 -*-
import json

PAPER = "2024-hinhua-II"
qs = []


def mcq(no, page, topic, topicZh, topicEn, en, zh, options, answer, hint, hintEn, sol,
        status="checked", issue=None, issueEn=None, figure=None, alt=None):
    q = {
        "no": no, "page": page, "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "en": en, "zh": zh, "options": options, "answer": answer, "status": status,
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": a, "labelEn": b, "text": c, "textEn": d} for a, b, c, d in sol],
    }
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    if figure:
        q["figure"] = figure
    if alt:
        q["alt"] = alt
    qs.append(q)


def p2(no, label, page, section, marks, topic, topicZh, topicEn, en, zh, hint, hintEn, sol,
       parts=None, figure=None, issue=None, issueEn=None, status="checked"):
    q = {
        "no": no, "label": label, "page": page, "section": section, "marks": marks,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "en": en, "zh": zh, "status": status,
    }
    if parts:
        q["parts"] = [dict(p) for p in parts]
    if figure:
        q["figure"] = figure
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    q["hint"] = hint
    q["hintEn"] = hintEn
    q["solution"] = [{"label": a, "labelEn": b, "text": c, "textEn": d} for a, b, c, d in sol]
    qs.append(q)


# ---------------- 试卷一 选择题（20 题，40%） ----------------

mcq(1, 3, "trig-maximum", "三角函数的最值", "Maximum of a trig expression",
    r"Find the maximum value of $\left|2\cos(x+60^{\circ})-3\sqrt3\sin x-4\right|$.",
    r"求 $\left|2\cos(x+60^{\circ})-3\sqrt3\sin x-4\right|$ 的最大值。",
    [r"$6$", r"$4+3\sqrt3$", r"$11$", r"$5+4\sqrt3$"], 2,
    r"先把 $2\cos(x+60^{\circ})$ 展开，绝对值里的三项都是 $\cos x$ 与 $\sin x$ 的组合，合并成单一的 $R\cos(x+\alpha)$，再让它跑到最负的位置。",
    r"Expand $2\cos(x+60^\circ)$ first: everything inside the modulus becomes one $R\cos(x+\alpha)$, and you push it to the negative end of its range.",
    [("展开", "Expand", r"$2\cos(x+60^{\circ})=\cos x-\sqrt3\sin x$，故绝对值内为 $\cos x-4\sqrt3\sin x-4$。", r"$2\cos(x+60^\circ)=\cos x-\sqrt3\sin x$."),
     ("合并", "Combine", r"$R=\sqrt{1+48}=7$，即 $\cos x-4\sqrt3\sin x=7\cos(x+\alpha)$，范围 $[-7,7]$。", r"$R=\sqrt{1+48}=7$, range $[-7,7]$."),
     ("取最大", "Maximise", r"$\cos(x+\alpha)=-1$ 时得 $|-7-4|=11$。", r"At $\cos(x+\alpha)=-1$: $|-7-4|=11$."),
     ("答案", "Answer", r"$\boxed{11}$（C）。", r"$\boxed{11}$ (C).")],
    alt={"title": "看成向量内积",
         "titleEn": "read it as a dot product",
         "body": r"$\cos x-4\sqrt3\sin x$ 是向量 $(1,4\sqrt3)$ 与单位向量 $(\cos x,\sin x)$ 的内积，最小值直接就是 $-\sqrt{1+48}=-7$，连 $\alpha$ 都不必求。",
         "bodyEn": r"$\cos x-4\sqrt3\sin x$ is the dot product of $(1,4\sqrt3)$ with the unit vector $(\cos x,\sin x)$, so its minimum is $-\sqrt{1+48}=-7$ without finding $\alpha$."})

mcq(2, 3, "inverse-trig-identity", "反三角恒等式", "Inverse trigonometric identities",
    r"Given $x,y>0$ such that $\cos^{-1}x+\sin^{-1}y=a$ and $\sin^{-1}x-\cos^{-1}y=b$, find $\sin\left(2\sin^{-1}y\right)$.",
    r"已知 $x,y>0$ 且 $\cos^{-1}x+\sin^{-1}y=a$，$\sin^{-1}x-\cos^{-1}y=b$，求 $\sin\left(2\sin^{-1}y\right)$。",
    [r"$ab+\sqrt{(1-a^{2})(1-b^{2})}$", r"$a+b$", r"$a\sqrt{1-b^{2}}+b\sqrt{1-a^{2}}$", r"$2ab$"], 0,
    r"把两式相加。注意 $\cos^{-1}x+\sin^{-1}x=\frac{\pi}{2}$、$\sin^{-1}y+\cos^{-1}y=\frac{\pi}{2}$，两对都「互补」，加完只剩 $2\sin^{-1}y$。",
    r"Add the two equations: each inverse pair sums to $\frac{\pi}{2}$, so what is left is $a+b=2\sin^{-1}y$.",
    [("相加", "Add", r"$a+b=(\cos^{-1}x+\sin^{-1}x)+(\sin^{-1}y-\cos^{-1}y)=\frac{\pi}{2}+\left(2\sin^{-1}y-\frac{\pi}{2}\right)=2\sin^{-1}y$。", r"$a+b=2\sin^{-1}y$."),
     ("展开", "Expand", r"$\sin(a+b)=\sin a\cos b+\cos a\sin b=ab+\sqrt{1-a^{2}}\sqrt{1-b^{2}}$（$a,b$ 为锐角时取正根）。", r"$=ab+\sqrt{(1-a^{2})(1-b^{2})}$."),
     ("答案", "Answer", r"$\boxed{\text{A}}$。", r"$\boxed{\text{A}}$.")],
    issue=r"原题没有限定 $a,b$ 的范围。若 $a$ 落在 $\frac{\pi}{2}$ 之后，$\cos a$ 会取负根，答案不唯一；官方答案按 $0\le a,b\le\frac{\pi}{2}$ 处理。",
    issueEn=r"The paper does not state the ranges of $a$ and $b$. If $a$ goes beyond $\frac{\pi}{2}$, $\cos a$ changes sign and the answer is no longer unique; the official key assumes $0\le a,b\le\frac{\pi}{2}$.")

mcq(3, 3, "trig-graphical-solutions", "三角方程的图象解法", "Trigonometric equations by graphs",
    r"Find the number of solutions of $\cot x=3\sin 2x-1$ for $x\in[0,\pi]$.",
    r"求 $\cot x=3\sin(2x)-1$ 在 $x\in[0,\pi]$ 的解的个数。",
    [r"$2$", r"$3$", r"$4$", r"$5$"], 1,
    r"硬解会掉进四次方程。改成看两条曲线：$y=\cot x$ 在 $(0,\pi)$ 上从 $+\infty$ 单调掉到 $-\infty$，$y=3\sin2x-1$ 在 $[-4,2]$ 之间来回摆，数交点即可。",
    r"Do not expand into a quartic. Sketch $y=\cot x$, which falls monotonically from $+\infty$ to $-\infty$, against $y=3\sin2x-1$, which oscillates in $[-4,2]$, and count intersections.",
    [("图象", "Graph", r"$y=\cot x$ 在 $(0,\pi)$ 上严格递减，端点分别趋向 $+\infty$ 与 $-\infty$。", r"$\cot x$ decreases strictly on $(0,\pi)$."),
     ("定位", "Locate", r"逐段验算得三个交点分别在 $\left(30^{\circ},45^{\circ}\right)$、$\left(75^{\circ},85^{\circ}\right)$、$\left(150^{\circ},170^{\circ}\right)$。", r"Roots lie in $(30^\circ,45^\circ)$, $(75^\circ,85^\circ)$, $(150^\circ,170^\circ)$."),
     ("答案", "Answer", r"$\boxed{3}$ 个（B）。$x=0,\pi$ 处 $\cot x$ 无定义，不计。", r"$\boxed{3}$ (B). $\cot x$ is undefined at $0$ and $\pi$.")])

mcq(4, 3, "pyramid-inclination", "棱锥的坡度角", "Inclination of a pyramid face",
    r"The Great Pyramid is a pyramid with a square base, height $146.59$ m and base side $230.37$ m. Find the angle of inclination of its faces.",
    r"胡夫金字塔是底面为正方形的棱锥体，其高为 $146.59$ 米，底面边长为 $230.37$ 米，求其坡度。",
    [r"$41^{\circ}59'$", r"$38^{\circ}0'$", r"$48^{\circ}1'$", r"$51^{\circ}50'$"], 3,
    r"坡度角藏在「顶点 $V$、底边中点 $M$、底面中心 $O$」的直角三角形里：对边是高，邻边是底边的一半。别把整条底边当成邻边。",
    r"The angle lives in the right triangle formed by the apex, the midpoint of a base edge and the centre of the base: opposite side is the height, adjacent side is half the base edge.",
    [("邻边", "Adjacent", r"底面中心到边中点 $=\dfrac{230.37}{2}=115.185$ m。", r"$115.185$ m."),
     ("正切", "Tangent", r"$\tan\theta=\dfrac{146.59}{115.185}=1.2726$。", r"$\tan\theta=1.2726$."),
     ("答案", "Answer", r"$\theta=51.843^{\circ}=51^{\circ}50'$，即 $\boxed{\text{D}}$。", r"$\theta=51^{\circ}50'$: $\boxed{\text{D}}$.")])

mcq(5, 3, "vector-angle", "向量的夹角", "Angle between vectors",
    r"In $\triangle ABC$, $\overrightarrow{AB}=\binom{4}{-3}$ and $\overrightarrow{AC}=-6\underline{i}-\underline{j}$. Find $\angle A$.",
    r"在 $\triangle ABC$ 中，$\overrightarrow{AB}=\binom{4}{-3}$，$\overrightarrow{AC}=-6\underline{i}-\underline{j}$，求 $\angle A$。",
    [r"$46.33^{\circ}$", r"$43.67^{\circ}$", r"$136.33^{\circ}$", r"$133.67^{\circ}$"], 3,
    r"用 $\cos A=\dfrac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{|AB||AC|}$。点积是负数——说明是钝角，若算出 $46.33^{\circ}$ 就掉进了补角的陷阱。",
    r"Use $\cos A=\frac{\vec{AB}\cdot\vec{AC}}{|AB||AC|}$. The dot product is negative, so the angle is obtuse; $46.33^\circ$ is the trap (it is the supplement).",
    [("点积", "Dot product", r"$(4)(-6)+(-3)(-1)=-24+3=-21$。", r"$=-21$."),
     ("模长", "Lengths", r"$|AB|=5$，$|AC|=\sqrt{36+1}=\sqrt{37}$。", r"$5$ and $\sqrt{37}$."),
     ("答案", "Answer", r"$\cos A=\dfrac{-21}{5\sqrt{37}}=-0.6906$，$A=133.67^{\circ}$，$\boxed{\text{D}}$。", r"$A=133.67^\circ$: $\boxed{\text{D}}$.")])

mcq(6, 3, "counting-matches", "计数与赛程", "Counting matches",
    r"In the Paris Olympics badminton singles, each category is split into 13 groups: in the men's draw two groups have 4 players and the other 11 have 3; in the women's draw every group has 3. In the group stage every player plays each opponent in the same group once. The 13 group winners then enter a 16-player knockout, in which the top three seeds receive a bye into the quarter-finals. How many matches are played in all, from the group stage to the final (third-place match included)?",
    r"巴黎奥运会羽毛球赛单打分成男单及女单两种组别，每一组别都分有 13 个小组，其中男单有两组是 4 名选手，其余 11 组每组 3 名选手，女单每组都是 3 名选手。在小组赛，每位选手必须与同一小组的对手各对打一次，然后各小组的第一名共 13 人参加 16 强淘汰赛，其中第一、第二及第三种子的选手在淘汰赛的首轮轮空，直接晋级 8 强。问从小组赛到分出冠亚季军，单打羽毛球赛事总共进行了多少场比赛？",
    [r"$108$", r"$110$", r"$114$", r"$116$"], 1,
    r"分两段数。小组赛用组合数（每组 $C(n,2)$ 场）；淘汰赛先只算一个组别：13 人进 16 强、3 人轮空，所以首轮只打 5 场，再接 4+2+1+1。最后别忘了男单女单要各算一次。",
    r"Count in two stages. Groups: $C(n,2)$ per group. Knockout, per category: 13 players with 3 byes means only 5 first-round matches, then 4+2+1+1. Remember there are two categories.",
    [("男单小组赛", "Men's groups", r"$2\times C_{2}^{4}+11\times C_{2}^{3}=2(6)+11(3)=45$ 场。", r"$45$ matches."),
     ("女单小组赛", "Women's groups", r"$13\times C_{2}^{3}=39$ 场，小组赛共 $84$ 场。", r"$39$; group stage total $84$."),
     ("淘汰赛", "Knockout", r"每个组别：首轮 5 场（3 人轮空）、8 强 4 场、半决赛 2 场、决赛 1 场、季军赛 1 场，共 13 场；两个组别 $26$ 场。", r"$13$ per category, $26$ in all."),
     ("答案", "Answer", r"$84+26=\boxed{110}$（B）。", r"$\boxed{110}$ (B).")])

mcq(7, 3, "binomial-expansion", "二项式展开", "Binomial expansion",
    r"In the expansion of $\sqrt{a-3x}$, the coefficient of the fourth term is $-\dfrac{27}{512}$. Find the constant $a$.",
    r"展开 $\sqrt{a-3x}$，其第四项的系数为 $-\dfrac{27}{512}$，求常数 $a$ 的值。",
    [r"$4$", r"$\sqrt[3]{32}$", r"$\sqrt[3]{100}$", r"$2$"], 0,
    r"先提出 $\sqrt a$，括号里是 $\left(1-\frac{3x}{a}\right)^{1/2}$。第四项对应 $r=3$，二项系数 $\binom{1/2}{3}=\frac{1}{16}$，别把它算成 $\frac12\cdot\frac12\cdot\frac12$。",
    r"Factor out $\sqrt a$ to get $\left(1-\frac{3x}{a}\right)^{1/2}$. The fourth term uses $r=3$ with $\binom{1/2}{3}=\frac{1}{16}$.",
    [("二项系数", "Coefficient", r"$\binom{1/2}{3}=\dfrac{\frac12\left(-\frac12\right)\left(-\frac32\right)}{6}=\dfrac{1}{16}$。", r"$\binom{1/2}{3}=\frac{1}{16}$."),
     ("第四项", "Fourth term", r"系数 $=\dfrac{1}{16}\left(-\dfrac{3}{a}\right)^{3}\sqrt a=-\dfrac{27}{16a^{5/2}}$。", r"$=-\frac{27}{16a^{5/2}}$."),
     ("解", "Solve", r"$\dfrac{27}{16a^{5/2}}=\dfrac{27}{512}\Rightarrow a^{5/2}=32\Rightarrow a=32^{2/5}=4$。", r"$a=32^{2/5}=4$."),
     ("答案", "Answer", r"$\boxed{4}$（A）。", r"$\boxed{4}$ (A).")])

mcq(8, 3, "complex-roots-of-unity", "单位根", "Cube roots of unity",
    r"Given that $\omega$ is a cube root of unity and $\omega\ne1$, simplify $\left(2-3\omega+2\omega^{2}\right)\left(2\omega^{2023}-3\omega^{2024}+2\omega^{2025}\right)$.",
    r"已知 $\omega$ 是 $1$ 的立方根，且 $\omega\ne1$。化简 $\left(2-3\omega+2\omega^{2}\right)\left(2\omega^{2023}-3\omega^{2024}+2\omega^{2025}\right)$。",
    [r"$5+5\omega$", r"$10$", r"$-25$", r"$25$"], 3,
    r"先把 $\omega^{2023}$ 之类的降次：指数除以 $3$ 看余数。再用 $1+\omega+\omega^{2}=0$ 把每个括号压成单项，乘积会落在 $\omega^{3}=1$ 上。",
    r"Reduce the high powers modulo $3$ first, then use $1+\omega+\omega^{2}=0$ to collapse each bracket into a single term; the product lands on $\omega^{3}=1$.",
    [("降次", "Reduce", r"$2023\equiv1$、$2024\equiv2$、$2025\equiv0\pmod 3$，故第二个括号 $=2\omega-3\omega^{2}+2$。", r"Second bracket $=2\omega-3\omega^{2}+2$."),
     ("压成单项", "Collapse", r"用 $\omega^{2}=-1-\omega$：第一个括号 $=2-3\omega+2(-1-\omega)=-5\omega$；第二个 $=2-3(-1-\omega)+2\omega=-5\omega^{2}$。", r"$-5\omega$ and $-5\omega^{2}$."),
     ("相乘", "Multiply", r"$(-5\omega)(-5\omega^{2})=25\omega^{3}=25$。", r"$25\omega^{3}=25$."),
     ("答案", "Answer", r"$\boxed{25}$（D）。", r"$\boxed{25}$ (D).")],
    alt={"title": "看成共轭相乘",
         "titleEn": "spot the conjugate pair",
         "body": r"第二个括号正好是把第一个括号里的 $\omega$ 换成 $\omega^{2}$，也就是它的共轭。所以乘积 $=|2-3\omega+2\omega^{2}|^{2}$；而 $2-3\omega+2\omega^{2}=-5\omega$ 的模是 $5$，平方即 $25$，不必真的展开两个括号。",
         "bodyEn": r"The second bracket is the first one with $\omega$ replaced by $\omega^{2}$, i.e. its conjugate. The product is $|2-3\omega+2\omega^{2}|^{2}$, and $2-3\omega+2\omega^{2}=-5\omega$ has modulus $5$, so the answer is $25$."})

mcq(9, 3, "partial-fractions", "部分分式", "Partial fractions",
    r"If $\dfrac{5x-2}{(x^{2}+x+1)(2x+1)}\equiv\dfrac{Ax+B}{x^{2}+x+1}+\dfrac{C}{2x+1}$, find $A+B+C$.",
    r"若 $\dfrac{5x-2}{(x^{2}+x+1)(2x+1)}\equiv\dfrac{Ax+B}{x^{2}+x+1}+\dfrac{C}{2x+1}$，求 $A+B+C$ 之值。",
    [r"$1$", r"$3$", r"$6$", r"$9$"], 0,
    r"题目只问 $A+B+C$，那就别把三个系数都解出来：代 $x=1$，右边变成 $\frac{A+B}{3}+\frac{C}{3}$，左边是一个数，一步到位。",
    r"Only $A+B+C$ is wanted, so do not solve for all three: put $x=1$, the right side becomes $\frac{A+B}{3}+\frac{C}{3}$ and the left side is a single number.",
    [("代 $x=1$", "Put $x=1$", r"左 $=\dfrac{5-2}{(1+1+1)(3)}=\dfrac{3}{9}=\dfrac13$；右 $=\dfrac{A+B}{3}+\dfrac{C}{3}$。", r"$\frac13=\frac{A+B+C}{3}$."),
     ("答案", "Answer", r"$\boxed{A+B+C=1}$（A）。", r"$\boxed{1}$ (A).")],
    alt={"title": "想求 C 就代 x = −½",
         "titleEn": "to get C, substitute x = -1/2",
         "body": r"想知道三个值也不难：$x=-\frac12$ 时右边只剩 $C$，得 $C=\dfrac{5(-\frac12)-2}{\frac14-\frac12+1}=-6$；再比 $x^{2}$ 系数得 $2A+C=0\Rightarrow A=3$；比常数项得 $B+C=-2\Rightarrow B=4$。三个加起来仍是 $1$。",
         "bodyEn": r"Substituting $x=-\frac12$ isolates $C=-6$; comparing $x^{2}$ coefficients gives $A=3$, and constants give $B=4$. They sum to $1$ as well."})

mcq(10, 4, "modelling-percentage", "百分比的建模", "Modelling with percentages",
    r"A student's script is partly covered by ink: Year-2 and Year-3 students raised RM3000 and RM3500 respectively, and each Year-3 student donated RM2.50 more than each Year-2 student. The working begins ``Let the number of Year-2 students be $x$, then $\dfrac{3500}{(1-20\%)x}-\dfrac{3000}{x}=2.5$''. Which of the four missing statements makes the equation correct? (In the options $N_{2}$ and $N_{3}$ are the numbers of Year-2 and Year-3 students.)",
    r"以下是一学生的数学考卷中呈现的画面：某独中学生到兴华进行募捐，活动结束后统计得知高二和高三的学生分别捐了 RM3000 及 RM3500 且高三比高二人均多捐了 RM2.50，……求高二生的人数。解：设高二生人数为 $x$，则可得方程 $\dfrac{3500}{(1-20\%)x}-\dfrac{3000}{x}=2.5$。题目中被墨水痕迹覆盖掉的缺失条件是下列何者？（选项中 $N_{2}$、$N_{3}$ 分别表示高二、高三的人数。）",
    [r"$N_{2}=0.8N_{3}$", r"$N_{2}=1.2N_{3}$", r"$N_{3}=0.8N_{2}$", r"$N_{3}=1.2N_{2}$"], 2,
    r"看分母：$3000$ 属于高二、以 $x$ 为分母，$3500$ 属于高三却以 $(1-20\%)x$ 为分母——所以高三人数是高二的 $0.8$ 倍。原卷四句话依次是「高二比高三少 20%」「高二是高三的 120%」「高三比高二少 20%」「高三是高二的 120%」。",
    r"Read the denominators: RM3000 over $x$ (Year-2), RM3500 over $(1-20\%)x$ — so the Year-3 count is $0.8$ times the Year-2 count. The four printed statements were: Year-2 is 20% fewer than Year-3; Year-2 is 120% of Year-3; Year-3 is 20% fewer than Year-2; Year-3 is 120% of Year-2.",
    [("读方程", "Read the equation", r"$x$ 是高二人数，$\frac{3000}{x}$ 是高二的人均捐款；$3500$ 那一项的分母 $(1-20\%)x$ 就是高三人数。", r"$(1-20\%)x$ is the Year-3 count."),
     ("对应", "Match", r"即 $N_{3}=0.8N_{2}$，也就是「高三人数比高二人数少 20%」，选项 C。", r"$N_{3}=0.8N_{2}$: option C."),
     ("答案", "Answer", r"$\boxed{\text{C}}$。", r"$\boxed{\text{C}}$.")])

mcq(11, 4, "hyperbola-eccentricity", "双曲线的离心率", "Eccentricity of a hyperbola",
    r"The asymptotes of the hyperbola $\dfrac{(x-3)^{2}}{a^{2}}-\dfrac{(y+1)^{2}}{b^{2}}=k$ are $4x-3y+c_{1}=0$ and $4x+3y+c_{2}=0$, where $k>0$ and $c_{1},c_{2}$ are constants. Find its eccentricity.",
    r"已知双曲线 $\dfrac{(x-3)^{2}}{a^{2}}-\dfrac{(y+1)^{2}}{b^{2}}=k$ 的渐近线为 $4x-3y+c_{1}=0$ 及 $4x+3y+c_{2}=0$，$k>0$ 且 $c_{1},c_{2}$ 为常数，求此双曲线的离心率。",
    [r"$\dfrac{25}{4}$", r"$\dfrac{\sqrt7}{3}$", r"$\dfrac{5}{4}$", r"$\dfrac{5}{3}$"], 3,
    r"渐近线的斜率是 $\pm\frac{b}{a}$：把两条直线写成 $y=\frac43x+\cdots$ 与 $y=-\frac43x+\cdots$，就得到 $\frac{b}{a}=\frac43$，剩下交给 $e=\sqrt{1+\frac{b^{2}}{a^{2}}}$。",
    r"The asymptote slopes are $\pm\frac{b}{a}$; rewriting the two lines gives $\frac{b}{a}=\frac43$, then $e=\sqrt{1+\frac{b^{2}}{a^{2}}}$.",
    [("斜率", "Slopes", r"两直线化为 $y=\frac43x+\cdots$、$y=-\frac43x+\cdots$，故 $\frac{b}{a}=\frac43$。", r"$b/a=4/3$."),
     ("离心率", "Eccentricity", r"$e=\sqrt{1+\frac{16}{9}}=\frac{5}{3}$。", r"$e=\frac53$."),
     ("答案", "Answer", r"$\boxed{\dfrac53}$（D）。", r"$\boxed{\frac53}$ (D).")])

mcq(12, 4, "ellipse-eccentricity", "椭圆的离心率", "Eccentricity of an ellipse",
    r"A carpenter makes an elliptical table by fixing the two ends of a $1.2$ m string $80$ cm apart and tracing the curve with the string taut, as shown. Find the eccentricity of the ellipse.",
    r"一木匠要做一个椭圆形的桌子，他将一长 $1.2$ m 的绳子两端固定，拉紧绳后将椭圆画出，如右图所示。已知被固定的两端相距 $80$ cm，求此椭圆形的离心率。",
    [r"$0.015$", r"$\dfrac23$", r"$0.8$", r"$\dfrac34$"], 1,
    r"绳长就是 $2a$，两个焦点相距就是 $2c$——图里那两个固定点正是焦点。单位先统一成米或厘米。",
    r"The string length is $2a$ and the distance between the two fixed points is $2c$; those pins are exactly the foci. Keep the units consistent.",
    [("定 $a,c$", "Find $a,c$", r"$2a=1.2$ m $\Rightarrow a=0.6$ m；$2c=0.8$ m $\Rightarrow c=0.4$ m。", r"$a=0.6$, $c=0.4$."),
     ("离心率", "Eccentricity", r"$e=\dfrac{c}{a}=\dfrac{0.4}{0.6}=\dfrac23$。", r"$e=\frac23$."),
     ("答案", "Answer", r"$\boxed{\dfrac23}$（B）。", r"$\boxed{\frac23}$ (B).")])

mcq(13, 4, "parametric-tangent", "参数方程的切线", "Tangent to a parametric curve",
    r"The curve is given parametrically by $x=\cos^{2}\theta$, $y=3\tan\theta-2$, where $\theta$ is a parameter. Find the equation of the tangent at $\theta=\dfrac{\pi}{4}$.",
    r"已知 $\begin{cases}x=\cos^{2}\theta\\ y=3\tan\theta-2\end{cases}$，其中 $\theta$ 是参数，求在 $\theta=\dfrac{\pi}{4}$ 处的切线方程。",
    [r"$6x-y-2=0$", r"$6x+y+2=0$", r"$6x+y-4=0$", r"$x-6y-9=0$"], 2,
    r"参数曲线的斜率是 $\dfrac{dy/d\theta}{dx/d\theta}$，不是 $\dfrac{dy}{d\theta}$。算完别忘了先求 $\theta=\frac{\pi}{4}$ 对应的点坐标。",
    r"The slope is $\frac{dy/d\theta}{dx/d\theta}$, not $dy/d\theta$ alone; also find the point at $\theta=\frac{\pi}{4}$ first.",
    [("点", "Point", r"$x=\frac12$，$y=3-2=1$，即 $\left(\frac12,1\right)$。", r"$\left(\frac12,1\right)$."),
     ("斜率", "Slope", r"$\frac{dx}{d\theta}=-2\sin\theta\cos\theta$，$\frac{dy}{d\theta}=3\sec^{2}\theta$；在 $\theta=\frac{\pi}{4}$ 处 $\frac{dx}{d\theta}=-1$、$\frac{dy}{d\theta}=6$，故 $\frac{dy}{dx}=-6$。", r"$\frac{dy}{dx}=-6$."),
     ("切线", "Tangent", r"$y-1=-6\left(x-\frac12\right)\Rightarrow 6x+y-4=0$。", r"$6x+y-4=0$."),
     ("答案", "Answer", r"$\boxed{\text{C}}$。", r"$\boxed{\text{C}}$.")])

mcq(14, 4, "ellipse-rectangle", "椭圆中的定值", "A constant product in an ellipse",
    r"$P$ is any point on the ellipse $\dfrac{x^{2}}{144}+\dfrac{y^{2}}{25}=1$ other than a vertex. $M$ is the foot of the perpendicular from $P$ to the minor axis, and $T$ is the $y$-intercept of the tangent at $P$. Find $OM\times OT$, where $O$ is the origin.",
    r"$P$ 是椭圆 $\dfrac{x^{2}}{144}+\dfrac{y^{2}}{25}=1$ 上非顶点的任意点，$M$ 是 $P$ 到短轴上的垂足，$T$ 是过 $P$ 点的切线与 $y$ 轴的交点，求 $OM\times OT$，其中 $O$ 为原点。",
    [r"$13$", r"$144$", r"$25$", r"$169$"], 2,
    r"这题不必设角度。切线方程 $\frac{xx_{1}}{144}+\frac{yy_{1}}{25}=1$ 里令 $x=0$ 马上得到 $OT$，而 $OM$ 就是 $|y_{1}|$，两个 $y_{1}$ 恰好互相约掉。",
    r"No angle needed: in $\frac{xx_{1}}{144}+\frac{yy_{1}}{25}=1$ put $x=0$ to get $OT$; $OM=|y_{1}|$ and the $y_{1}$ cancel.",
    [("切线", "Tangent", r"设 $P(x_{1},y_{1})$，切线 $\dfrac{xx_{1}}{144}+\dfrac{yy_{1}}{25}=1$。", r"$\frac{xx_{1}}{144}+\frac{yy_{1}}{25}=1$."),
     ("截距", "Intercepts", r"令 $x=0$ 得 $OT=\left|\dfrac{25}{y_{1}}\right|$；而 $M=(0,y_{1})$，$OM=|y_{1}|$。", r"$OT=\left|\frac{25}{y_{1}}\right|$, $OM=|y_{1}|$."),
     ("答案", "Answer", r"$OM\times OT=25$，即 $\boxed{\text{C}}$（与 $P$ 的位置无关）。", r"$OM\times OT=25$: $\boxed{\text{C}}$.")])

mcq(15, 4, "limit-ln", "对数极限", "A limit with a logarithm",
    r"Find $\lim\limits_{x\to2}\dfrac{(x-2)^{2}(2x+1)}{\ln(x^{2}-4x+5)}$.",
    r"求 $\lim\limits_{x\to2}\dfrac{(x-2)^{2}(2x+1)}{\ln(x^{2}-4x+5)}$ 的值。",
    [r"$0$", r"$5$", r"$10$", {"zh": "不存在", "en": "does not exist"}], 1,
    r"换元 $u=x-2$，指数里的式子会变成 $u^{2}+1$，于是分子分母同时出现 $u^{2}$，用 $\ln(1+u^{2})\sim u^{2}$ 一步收掉。",
    r"Put $u=x-2$: the log becomes $\ln(1+u^{2})$, so use $\ln(1+u^{2})\sim u^{2}$ and cancel.",
    [("换元", "Substitute", r"$u=x-2$：分子 $=u^{2}(2u+5)$，分母 $=\ln(u^{2}+1)$。", r"$u^{2}(2u+5)/\ln(1+u^{2})$."),
     ("等价", "Equivalence", r"$\ln(1+u^{2})\sim u^{2}$，商 $\to 2u+5$。", r"Ratio $\to 2u+5$."),
     ("答案", "Answer", r"$u\to0$ 得 $\boxed{5}$（B）。", r"$\boxed{5}$ (B).")])

mcq(16, 5, "related-rates", "相关变化率", "Related rates",
    r"The volume of a pool is $V=3h^{3}-h^{2}+9h$ m$^{3}$, where $h$ m is the depth of the water. Water is pumped in at $3$ m$^{3}$/s. Find the rate at which the water level rises when $h=6$ m.",
    r"一水池的体积 $V$（m$^{3}$）与高度 $h$（m）的关系为 $V=3h^{3}-h^{2}+9h$。一人将水以 $3$ m$^{3}$/s 的速度注入水池中，求在水池高度 $6$ m 时，水面的升高速度（m/s）。",
    [r"$\dfrac{1}{107}$", r"$107$", r"$3$", r"$\dfrac{1}{301}$"], 0,
    r"对时间求导：$\dfrac{dV}{dt}=\dfrac{dV}{dh}\cdot\dfrac{dh}{dt}$。先算 $\dfrac{dV}{dh}$ 在 $h=6$ 的值，再除以它——不是乘。",
    r"Differentiate in time: $\frac{dV}{dt}=\frac{dV}{dh}\cdot\frac{dh}{dt}$. Evaluate $\frac{dV}{dh}$ at $h=6$ and divide by it.",
    [("求导", "Differentiate", r"$\dfrac{dV}{dh}=9h^{2}-2h+9$，$h=6$ 时为 $324-12+9=321$。", r"$\left.\frac{dV}{dh}\right|_{6}=321$."),
     ("链式", "Chain rule", r"$3=321\dfrac{dh}{dt}\Rightarrow\dfrac{dh}{dt}=\dfrac{1}{107}$ m/s。", r"$\frac{dh}{dt}=\frac{1}{107}$."),
     ("答案", "Answer", r"$\boxed{\dfrac{1}{107}}$（A）。", r"$\boxed{\frac{1}{107}}$ (A).")])

mcq(17, 5, "integration-substitution", "换元积分", "Integration by substitution",
    r"Find $\displaystyle\int\dfrac{\sqrt{x^{2}-4}}{x^{8}}\,dx$. (In the options $C$ is the constant of integration.)",
    r"求 $\displaystyle\int\dfrac{\sqrt{x^{2}-4}}{x^{8}}\,dx$。（选项中的 $C$ 为积分常数）",
    [r"$\dfrac{3}{16}\sqrt{1-\dfrac{4}{x^{2}}}+C$",
     r"$\dfrac18\sqrt{\left(1-\dfrac{4}{x^{2}}\right)^{3}}+C$",
     r"$\left(\dfrac{32}{x^{5}}-\dfrac{7}{x^{3}}\right)\sqrt{\dfrac{1}{x^{2}}-4}+C$",
     r"$\dfrac1{12}\sqrt{\left(1-\dfrac{4}{x^{2}}\right)^{3}}+C$"], 3,
    r"四个选项都含 $\sqrt{1-\frac{4}{x^{2}}}$，说明该令 $u=1-\frac{4}{x^{2}}$。求 $du$ 之后看能不能把被积函数整条换掉——若对不上，多半是原卷的幂次印错。",
    r"Every option contains $\sqrt{1-\frac{4}{x^{2}}}$, so try $u=1-\frac{4}{x^{2}}$; if the $du$ does not match the integrand, the printed power is probably wrong.",
    [("求导验算", "Differentiate back", r"$\dfrac{d}{dx}\left[\dfrac1{12}\left(1-\dfrac4{x^{2}}\right)^{3/2}\right]=\dfrac1{12}\cdot\dfrac32\left(1-\dfrac4{x^{2}}\right)^{1/2}\cdot\dfrac{8}{x^{3}}=\dfrac{\sqrt{x^{2}-4}}{x^{4}}$。", r"$=\frac{\sqrt{x^{2}-4}}{x^{4}}$."),
     ("对照", "Compare", r"与选项 D 完全吻合，但分母是 $x^{4}$ 而不是题目印的 $x^{8}$。", r"Matches D with $x^{4}$, not the printed $x^{8}$."),
     ("答案", "Answer", r"按选项作答取 $\boxed{\text{D}}$。", r"By the options: $\boxed{\text{D}}$.")],
    issue=r"原卷被积函数的分母印作 $x^{8}$，但四个选项无一匹配；若按 $x^{4}$ 读，选项 D 的导数恰好等于被积函数。按选项作答取 D，建议核对原卷。",
    issueEn=r"The paper prints the denominator as $x^{8}$, but none of the four options matches; reading it as $x^{4}$ makes option D differentiate back exactly. Answering by the options gives D — worth checking the paper.")

mcq(18, 5, "ftc-derivative", "微积分基本定理", "Fundamental theorem of calculus",
    r"Given $f(x)=\displaystyle\int_{3}^{x}\left(\sqrt{\ln(t+e^{4})}-\cos 2t\right)dt$, find $f'(0)$.",
    r"已知 $f(x)=\displaystyle\int_{3}^{x}\left(\sqrt{\ln(t+e^{4})}-\cos 2t\right)dt$，求 $f'(0)$。",
    [r"$4$", r"$2$", r"$1$", r"$0$"], 2,
    r"变上限定积分求导就是把上限代入被积函数（下限是常数，直接消失）。剩下只是把 $x=0$ 代进去算一个数，注意 $e^{4}$ 与 $\ln$ 会互相抵消一部分。",
    r"Differentiating a variable-upper-limit integral just substitutes the upper limit; the constant lower limit disappears. Then evaluate at $x=0$.",
    [("求导", "Differentiate", r"$f'(x)=\sqrt{\ln(x+e^{4})}-\cos 2x$。", r"$f'(x)=\sqrt{\ln(x+e^{4})}-\cos2x$."),
     ("代入", "Substitute", r"$f'(0)=\sqrt{\ln(1+e^{4})}-1$，而 $\ln(1+e^{4})=4+\ln(1+e^{-4})\approx4.0183$，故 $f'(0)\approx2.0046-1\approx1.0046$。", r"$f'(0)\approx2.0046-1=1.0046$."),
     ("答案", "Answer", r"最接近 $\boxed{1}$（C）。", r"Closest to $\boxed{1}$ (C).")])

mcq(19, 5, "polar-area", "极坐标面积", "Area in polar coordinates",
    r"The figure shows the graph of $r=\sqrt{2-4\cos 4\theta}$. Find the area enclosed by the graph.",
    r"右图所示为 $r=\sqrt{2-4\cos(4\theta)}$ 的图像，求此图像所围成的面积。",
    [r"$4\pi$", r"$\dfrac{4\pi}{3}+2\sqrt3$", r"$2\pi$", r"$2\sqrt{3}-\dfrac{2\pi}{3}$"], 1,
    r"先看 $r^{2}=2-4\cos4\theta\ge0$ 的范围，才知道一片花瓣张在哪个角度区间；再算一片，乘上花瓣数。$r^{2}$ 的周期是 $\frac{\pi}{2}$，但满足条件的只是一段。",
    r"First find where $r^{2}=2-4\cos4\theta\ge0$ to see the angular span of one petal; compute one petal and multiply. Note $r^{2}$ has period $\frac{\pi}{2}$ but only part of it is allowed.",
    [("范围", "Range", r"$\cos4\theta\le\frac12\Rightarrow4\theta\in\left[\frac{\pi}{3}+2k\pi,\frac{5\pi}{3}+2k\pi\right]$，一片花瓣为 $\theta\in\left[\frac{\pi}{12},\frac{5\pi}{12}\right]$，共 4 片。", r"One petal: $\theta\in\left[\frac{\pi}{12},\frac{5\pi}{12}\right]$; four petals."),
     ("一片", "One petal", r"$\frac12\displaystyle\int_{\pi/12}^{5\pi/12}(2-4\cos4\theta)d\theta=\frac12\left[2\theta-\sin4\theta\right]_{\pi/12}^{5\pi/12}=\frac12\left(\frac{2\pi}{3}+\sqrt3\right)$。", r"$=\frac12\left(\frac{2\pi}{3}+\sqrt3\right)$."),
     ("总面积", "Total", r"$\times4$ 得 $\dfrac{4\pi}{3}+2\sqrt3$。", r"$=\frac{4\pi}{3}+2\sqrt3$."),
     ("答案", "Answer", r"$\boxed{\text{B}}$。", r"$\boxed{\text{B}}$.")],
    figure={"src": "fig-q19-1.webp",
            "alt": "极坐标四叶玫瑰线，四条花瓣位于四个象限之间，标出 π/12 与 5π/12 两条射线",
            "caption": "原卷图：四片花瓣，两条射线分别切出一片。"})

mcq(20, 5, "differential-equation", "一阶微分方程", "First-order differential equation",
    r"Given $\sqrt{1-4x^{2}}\dfrac{dy}{dx}-2\tan y=0$, find its general solution. ($k$ is a constant.)",
    r"若 $\sqrt{1-4x^{2}}\dfrac{dy}{dx}-2\tan y=0$，求其通解。（答案中的 $k$ 为常数）",
    [r"$k\sqrt{\sin y}=\dfrac{\sin^{-1}2x}{2}$", r"$\ln\csc^{2}y=\sin^{-1}2x+k$",
     r"$k\sin^{2}y=\sqrt{e^{\sin^{-1}2x}}$", r"$k\sin y=e^{\sin^{-1}2x}$"], 3,
    r"先分离变量：把 $\tan y$ 移到右边变成 $\cot y\,dy$，$x$ 那边是 $\frac{2\,dx}{\sqrt{1-4x^{2}}}$——这个积分正好是 $\sin^{-1}2x$。",
    r"Separate: $\cot y\,dy=\frac{2\,dx}{\sqrt{1-4x^{2}}}$, and that $x$-integral is exactly $\sin^{-1}2x$.",
    [("分离", "Separate", r"$\cot y\,dy=\dfrac{2\,dx}{\sqrt{1-4x^{2}}}$。", r"$\cot y\,dy=\frac{2dx}{\sqrt{1-4x^{2}}}$."),
     ("积分", "Integrate", r"$\ln|\sin y|=\sin^{-1}2x+c$。", r"$\ln|\sin y|=\sin^{-1}2x+c$."),
     ("化形", "Rearrange", r"取指数得 $\sin y=Ke^{\sin^{-1}2x}$，把常数写成 $\frac1k$ 即 $k\sin y=e^{\sin^{-1}2x}$。", r"$\sin y=Ke^{\sin^{-1}2x}$, i.e. $k\sin y=e^{\sin^{-1}2x}$."),
     ("答案", "Answer", r"$\boxed{\text{D}}$。", r"$\boxed{\text{D}}$.")])

# ---------------- 试卷二 甲组 三角学 ----------------

p2(21, "1", 7, "p2t", "10%", "triangle-projection-3d", "三角学与三维距离", "Triangle geometry and a 3-D distance problem",
   r"In $\triangle ABC$ the circumradius is $6\sqrt3$, $a\cos B+b\cos A=2c-18$ and $A-B=30^{\circ}$, with $c>a$.",
   r"$\triangle ABC$ 外接一个半径为 $6\sqrt{3}$ 的圆，且 $a\cos B+b\cos A=2c-18$，$A-B=30^{\circ}$，$c>a$。",
   r"(a) 用射影定理把 $a\cos B+b\cos A$ 换成 $c$，先得 $c$；再用正弦定理得 $\sin C$，会有 $60^{\circ}$ 与 $120^{\circ}$ 两个候选，靠 $c>a$ 淘汰一个。(b) $VB$、$VC$ 与 $M$ 无关，只有 $VM$ 随 $M$ 变——让 $AM\perp BC$ 即可。",
   r"(a) $a\cos B+b\cos A=c$ by projection, so $c$ is immediate; then the sine rule gives two candidates for $C$ and $c>a$ kills one. (b) $VB$ and $VC$ are fixed, so only $VM$ varies: take $AM\perp BC$.",
   [("射影定理", "Projection", r"$a\cos B+b\cos A=c$，故 $c=2c-18\Rightarrow c=18$。", r"$a\cos B+b\cos A=c$, so $c=18$."),
    ("正弦定理", "Sine rule", r"$\sin C=\dfrac{c}{2R}=\dfrac{18}{12\sqrt3}=\dfrac{\sqrt3}{2}$，$C=60^{\circ}$ 或 $120^{\circ}$。", r"$\sin C=\frac{\sqrt3}{2}$: $C=60^\circ$ or $120^\circ$."),
    ("取舍", "Choose", r"$C=60^{\circ}$ 时 $A+B=120^{\circ}$、$A=75^{\circ}$，则 $a>c$，与 $c>a$ 矛盾；故 $C=120^{\circ}$，$A=45^{\circ}$，$B=15^{\circ}$。", r"$C=120^\circ$, $A=45^\circ$, $B=15^\circ$."),
    ("(a) 答案", "(a) Answer", r"$b=2R\sin B=12\sqrt3\cdot\dfrac{\sqrt6-\sqrt2}{4}=9\sqrt2-3\sqrt6\approx7.38$。", r"$b=9\sqrt2-3\sqrt6\approx7.38$."),
    ("(b) 定长", "(b) Fixed parts", r"图中 $AB=8$、$AC=6$、$BC=10$，故 $\angle BAC=90^{\circ}$；$VB=\sqrt{5^{2}+8^{2}}=\sqrt{89}\approx9.434$，$VC=\sqrt{25+36}=\sqrt{61}\approx7.810$，与 $M$ 无关。", r"$VB=\sqrt{89}=9.434$, $VC=\sqrt{61}=7.810$."),
    ("(b) 最小", "(b) Minimum", r"$AM\perp BC$ 时 $AM=\dfrac{6\times8}{10}=4.8$，$VM=\sqrt{25+4.8^{2}}\approx6.931$，故最小值 $\approx24.18$ m。", r"$AM=4.8$, $VM=6.931$, sum $24.18$."),
    ("(b) 角度", "(b) Angle", r"$\tan\angle VMA=\dfrac{AV}{AM}=\dfrac{5}{4.8}\Rightarrow\angle VMA\approx46.17^{\circ}$。", r"$\angle VMA\approx46.17^\circ$.")],
   parts=[{"label": "(a)", "marks": "6%",
           "en": r"Find the side $b$, leaving surds in your answer.",
           "zh": r"求边长 $b$。（答案以根号表示）"},
          {"label": "(b)", "marks": "4%",
           "en": r"As shown, $A$, $B$ and $C$ are three points on the ground and a flagpole stands vertically at $A$ with $AV=5$ m. Ropes $VB$, $VC$ and $VM$ are to be stretched from $V$, where $M$ lies on $BC$ between $B$ and $C$. Find the minimum value of $VM+VB+VC$, and find $\angle VMA$. (From the figure, $AB=8$ m, $AC=6$ m, $BC=10$ m. Give your answers correct to 2 decimal places.)",
           "zh": r"如图所示，$A$、$B$ 及 $C$ 是地上三点，一旗杆垂直立在 $AV$ 处，旗杆 $AV=5$ m。现在要从 $V$ 处拉三条绳 $VB$、$VC$、$VM$，其中 $M$ 在直线 $BC$ 之间，求 $VM+VB+VC$ 的最小值，并求 $\angle VMA$。（图中 $AB=8$ m，$AC=6$ m，$BC=10$ m。答案准确到小数二位）"}],
   figure={"src": "fig-p2q1-1.webp",
           "alt": "三维图：V 为顶点，AV 垂直立于地面，A 在中间，B、C 在两侧，AB 标 8m、AC 标 6m、BC 标 10m，虚线 VA 与 AM",
           "caption": "原卷图一：旗杆 AV 垂直立于地面，AB = 8 m，AC = 6 m，BC = 10 m，M 在 BC 上。"})

p2(22, "2", 7, "p2t", "10%", "trig-equation-navigation", "三角方程与航海", "A trigonometric equation and navigation",
   r"",
   r"",
   r"(a) 见到 $\cos x-\cos3x$ 就用和差化积，整条方程会因式分解成 $(\sin x+1)(2\sin2x-1)=0$。(b) 方位角的差就是 $\angle ABC$；第二问要的是「内切圆半径」——到三边的距离都是 $r$，所以只需比较 $r-10$ 与 $5$。",
   r"(a) Use the sum-to-product identity on $\cos x-\cos3x$; the equation factorises. (b) The difference of the bearings is $\angle ABC$; the clearance to every side is the inradius, so compare $r-10$ with $5$.",
   [("(a) 和差化积", "(a) Factorise", r"$\cos x-\cos3x=2\sin2x\sin x$，方程化为 $2\sin2x(\sin x+1)=\sin x+1$，即 $(\sin x+1)(2\sin2x-1)=0$。", r"$(\sin x+1)(2\sin2x-1)=0$."),
    ("(a) 解", "(a) Solve", r"$\sin x=-1\Rightarrow x=n\pi+(-1)^{n}\left(-\dfrac{\pi}{2}\right)$；$\sin2x=\dfrac12\Rightarrow x=\dfrac{n\pi}{2}+(-1)^{n}\dfrac{\pi}{12}$。", r"$x=n\pi+(-1)^{n}\left(-\frac{\pi}{2}\right)$ or $x=\frac{n\pi}{2}+(-1)^{n}\frac{\pi}{12}$."),
    ("(b)(i) 夹角", "(b)(i) Angle", r"$BA$ 的方位角为 $215^{\circ}$，$\angle ABC=215^{\circ}-145^{\circ}=70^{\circ}$。", r"$\angle ABC=70^\circ$."),
    ("(b)(i) 答案", "(b)(i) Answer", r"$AC^{2}=50^{2}+60^{2}-2(50)(60)\cos70^{\circ}=4048\Rightarrow AC\approx63.62$ km。", r"$AC\approx63.62$ km."),
    ("(b)(ii) 半径", "(b)(ii) Inradius", r"面积 $=\frac12(50)(60)\sin70^{\circ}\approx1409.54$，$s=\frac{50+60+63.62}{2}\approx86.81$，$r=\frac{A}{s}\approx16.24$ km。", r"$r\approx16.24$ km."),
    ("(b)(ii) 结论", "(b)(ii) Conclusion", r"到各边的最近距离为 $16.24-10=6.24$ km $>5$ km，故三条边都还能安全直线航行。", r"Clearance $6.24>5$ km, so all three legs are safe.")],
   parts=[{"label": "(a)", "marks": "4%",
           "en": r"Find the general solution of $\cos x+2\sin 2x-\cos 3x=\sin x+1$.",
           "zh": r"求 $\cos x+2\sin 2x-\cos 3x=\sin x+1$ 的一般解。"},
          {"label": "(b)", "marks": "",
           "en": r"A boat sails $50$ km from $A$ on a bearing of $035^{\circ}$ to $B$, then $60$ km on a bearing of $145^{\circ}$ to $C$. (Give your answers correct to 2 decimal places.)",
           "zh": r"一艘船自 $A$ 地往 $035^{\circ}$ 的方向航行了 $50$ km 到 $B$ 地，休整后再往 $145^{\circ}$ 的方向航行 $60$ km 到 $C$ 地。（答案准确到小数二位）"},
          {"label": "(i)", "marks": "3%",
           "en": r"Find the distance $AC$.",
           "zh": r"求 $AC$ 的距离；"},
          {"label": "(ii)", "marks": "3%",
           "en": r"A whirlpool of radius $10$ km forms inside $\triangle ABC$. To sail safely a boat must keep at least $5$ km away from its edge. Can the boat still sail in straight lines along $AB$, $BC$ and $CA$? Give your reasons.",
           "zh": r"若在 $\triangle ABC$ 内形成了一个半径为 $10$ km 的漩涡，船如果要安全航行必须远离漩涡边缘至少 $5$ km，问船只是否还有可能分别沿着 $AB$、$BC$、$CA$ 作直线航行？请说出你的理由。"}])

# ---------------- 试卷二 乙组 代数 ----------------

p2(23, "3", 7, "p2g", "10%", "surd-inequality-bloodtype", "根式不等式与概率", "A surd inequality and genetics probability",
   r"",
   r"",
   r"(a) 先看 $7-2x$ 的符号：$x\ge\frac72$ 时右端已非正，不等式自动成立；剩下 $3\le x<\frac72$ 才平方，解出 $\left[\frac{13}{4},4\right]$ 后再与区间求交。(b) 父亲 O 型基因固定，只有母亲的基因组合要讨论——官方答案假设母亲的两种组合各占一半。",
   r"(a) Split at $7-2x=0$: for $x\ge\frac72$ it is automatic, and only $3\le x<\frac72$ needs squaring. (b) The father is fixed at $I^{O}I^{O}$; only the mother's genotype is in doubt, and the official answer takes the two possibilities as equally likely.",
   [("(a) 第一段", "(a) First case", r"$7-2x<0$ 即 $x>\frac72$ 时，左边 $\sqrt{x-3}\ge0>$ 右边，全部成立。", r"For $x>\frac72$ it holds automatically."),
    ("(a) 第二段", "(a) Second case", r"$3\le x\le\frac72$ 时平方：$x-3\ge49-28x+4x^{2}\Rightarrow4x^{2}-29x+52\le0\Rightarrow(4x-13)(x-4)\le0\Rightarrow\frac{13}{4}\le x\le4$，与 $x\le\frac72$ 取交得 $\frac{13}{4}\le x\le\frac72$。", r"$\frac{13}{4}\le x\le\frac72$."),
    ("(a) 答案", "(a) Answer", r"合并得 $\boxed{x\ge\dfrac{13}{4}}$。", r"$\boxed{x\ge\frac{13}{4}}$."),
    ("(b)(i)", "(b)(i)", r"母亲为 $I^{A}I^{A}$（概率 $\frac12$）时孩子必为 A 型；为 $I^{A}I^{O}$（概率 $\frac12$）时孩子 A 型的概率为 $\frac12$。故 $P=\frac12(1)+\frac12\left(\frac12\right)=\frac34$。", r"$\frac12(1)+\frac12\left(\frac12\right)=\frac34$."),
    ("(b)(ii)", "(b)(ii)", r"按官方答案：$P(\text{子 O})=\frac49$，$P(\text{父 O}\cap\text{子 O})=\frac29$，故 $P(\text{父 O}\mid\text{子 O})=\dfrac{2/9}{4/9}=\frac12$。", r"$\frac{2/9}{4/9}=\frac12$.")],
   parts=[{"label": "(a)", "marks": "5%",
           "en": r"Find the solution of $\sqrt{x-3}+2x\ge7$.",
           "zh": r"求 $\sqrt{x-3}+2x\ge7$ 的解。"},
          {"label": "(b)", "marks": "",
           "en": r"Human blood type is determined by two genes chosen from $I^{A}$, $I^{B}$ and $I^{O}$, as shown in the table. A child's genes are formed by taking one gene from each parent.",
           "zh": r"人类的血型基因有 $I^{A}$、$I^{B}$ 及 $I^{O}$ 三种，血型的表现由两个血型基因组成，如下表所示。而孩子的血型基因是从父母的血型基因各取一个组合而成。",
           "table": {"head": ["血型 Blood type", "A", "B", "AB", "O"],
                     "rows": [["基因组合 Genotype", "$I^{A}I^{A}$ or $I^{A}I^{O}$", "$I^{B}I^{B}$ or $I^{B}I^{O}$", "$I^{A}I^{B}$", "$I^{O}I^{O}$"]]}},
          {"label": "(i)", "marks": "2%",
           "en": r"The father is type O and the mother is type A. Find the probability that the child is type A.",
           "zh": r"父亲的血型是 O 型，母亲的血型是 A 型，求孩子的血型是 A 型的概率。"},
          {"label": "(ii)", "marks": "3%",
           "en": r"Given that the child is type O, find the probability that the father is also type O.",
           "zh": r"已知孩子的血型是 O 型，求父亲的血型也是 O 型的概率。"}],
   issue=r"原题没有说明母亲的两种基因组合各占多少比例，第 (ii) 问还牵涉到人群基因频率。官方答案按两种组合各 $\frac12$、并按给定的概率模型计算；换一套假设答案会变。",
   issueEn=r"The paper never states how likely the mother's two genotypes are, and part (ii) also depends on population gene frequencies. The official key assumes $\frac12$ each; a different assumption changes the answer.")

p2(24, "4", 7, "p2g", "10%", "vectors-collinear-indices", "向量与指数方程", "Vectors and an exponential equation",
   r"In $\triangle OAB$, $\overrightarrow{OA}=12\underline{a}$ and $\overrightarrow{OB}=12\underline{b}$. Points $P$ and $Q$ lie on $OA$ and $OB$ respectively, with $\overrightarrow{OA}=3\overrightarrow{OP}$ and $\overrightarrow{OB}=3\overrightarrow{OQ}$.",
   r"$\triangle OAB$ 中，$\overrightarrow{OA}=12\underline{a}$，$\overrightarrow{OB}=12\underline{b}$。$P$、$Q$ 分别是 $OA$ 及 $OB$ 上的点，使 $\overrightarrow{OA}=3\overrightarrow{OP}$，$\overrightarrow{OB}=3\overrightarrow{OQ}$。",
   r"$P$、$Q$ 都在三分点处：$\overrightarrow{OP}=4\underline a$、$\overrightarrow{OQ}=4\underline b$，所以 (a)(i) 几乎一眼可读。(ii) 用 $\overrightarrow{PB}=4\overrightarrow{PX}$ 反解 $\overrightarrow{PX}=\frac14\overrightarrow{PB}$，再把 $AX$ 拆成 $\overrightarrow{AP}+\overrightarrow{PX}$。共线只要 $\overrightarrow{AX}=k\overrightarrow{XQ}$。(b) 令 $u=2^{x}$，注意 $4^{x+1}=4u^{2}$、$3\times2^{x+2}=12u$。",
   r"$P$ and $Q$ are the trisecting points: $\overrightarrow{OP}=4a$, $\overrightarrow{OQ}=4b$. For (ii) use $\overrightarrow{PX}=\frac14\overrightarrow{PB}$ and split $\overrightarrow{AX}=\overrightarrow{AP}+\overrightarrow{PX}$; collinearity needs $\overrightarrow{AX}=k\overrightarrow{XQ}$. In (b) put $u=2^{x}$.",
   [("(a)(i)", "(a)(i)", r"$\overrightarrow{OP}=\frac13\overrightarrow{OA}=4\underline a$，$\overrightarrow{OQ}=4\underline b$，故 $\overrightarrow{PQ}=\overrightarrow{PO}+\overrightarrow{OQ}=4\underline b-4\underline a$。", r"$\overrightarrow{PQ}=4b-4a$."),
    ("(a)(ii) BP", "(a)(ii) BP", r"$\overrightarrow{BP}=\overrightarrow{BO}+\overrightarrow{OP}=-12\underline b+4\underline a$。", r"$4a-12b$."),
    ("(a)(ii) AX", "(a)(ii) AX", r"$\overrightarrow{PX}=\frac14\overrightarrow{PB}$，$\overrightarrow{AX}=\overrightarrow{AP}+\overrightarrow{PX}=-\frac23\overrightarrow{OA}-\frac14\overrightarrow{BP}=3\underline b-9\underline a$。", r"$3b-9a$."),
    ("(a)(ii) XQ", "(a)(ii) XQ", r"$\overrightarrow{XQ}=\overrightarrow{XA}+\overrightarrow{AO}+\overrightarrow{OQ}=3\underline a-3\underline b-12\underline a+4\underline b=\underline b-3\underline a$。", r"$b-3a$."),
    ("(a)(ii) 共线", "(a)(ii) Collinear", r"$\overrightarrow{AX}=3\underline b-9\underline a=3(\underline b-3\underline a)=3\overrightarrow{XQ}$，故 $Q$、$X$、$A$ 三点共线。", r"$\overrightarrow{AX}=3\overrightarrow{XQ}$, hence collinear."),
    ("(b)", "(b)", r"$4(2^{x})^{2}-12(2^{x})+5=0$，即 $(2\cdot2^{x}-1)(2\cdot2^{x}-5)=0$，故 $2^{x}=\frac12$ 或 $\frac52$，$x=-1$ 或 $\log_{2}\dfrac52$。", r"$x=-1$ or $\log_{2}\frac52$.")],
   parts=[{"label": "(a)(i)", "marks": "1.5%",
           "en": r"Express $\overrightarrow{PQ}$ in terms of $\underline{a}$ and $\underline{b}$.",
           "zh": r"以 $\underline{a}$、$\underline{b}$ 表示向量 $\overrightarrow{PQ}$。"},
          {"label": "(a)(ii)", "marks": "5.5%",
           "en": r"A point $X$ satisfies $\overrightarrow{PB}=4\overrightarrow{PX}$. Express $\overrightarrow{BP}$, $\overrightarrow{AX}$ and $\overrightarrow{XQ}$ in terms of $\underline{a}$ and $\underline{b}$. Hence prove that $Q$, $X$ and $A$ are collinear.",
           "zh": r"一点 $X$ 满足 $\overrightarrow{PB}=4\overrightarrow{PX}$，试以 $\underline{a}$、$\underline{b}$ 表示向量 $\overrightarrow{BP}$、$\overrightarrow{AX}$ 和 $\overrightarrow{XQ}$。据此，证明 $Q$、$X$、$A$ 三点共线。"},
          {"label": "(b)", "marks": "3%",
           "en": r"If $4^{x+1}-3\times2^{x+2}+5=0$, find the value of $x$.",
           "zh": r"若 $4^{x+1}-3\times2^{x+2}+5=0$，求 $x$ 的值。"}])

p2(25, "5", 7, "p2g", "10%", "de-moivre-factor-theorem", "棣美弗定理与因式定理", "De Moivre's theorem and the factor theorem",
   r"",
   r"",
   r"(a) $z^{n}+z^{-n}$ 的证明只要把 $\frac{1}{z^{n}}$ 有理化成 $\cos n\theta-i\sin n\theta$。化简要先把四个底数都写成 $\cos\theta+i\sin\theta$（模长都是 1）；两个括号分别以 $100$ 与 $50$ 次方放大角度，再套公式。(b) 先用因式定理 $f(9)=0$ 求 $a$，长除法得二次式；把 $x^{2}=u$ 代进第二个方程，会发现它正好由同一个三次式变形而来。",
   r"(a) Rationalise $\frac{1}{z^{n}}$ to get $\cos n\theta-i\sin n\theta$, and write all four bases in polar form (moduli are $1$). (b) $f(9)=0$ gives $a$; for (ii) substitute $u=x^{2}$ and the equation turns out to be a disguised version of the same cubic.",
   [("(a) 证明", "(a) Proof", r"$z^{n}+\dfrac{1}{z^{n}}=(\cos n\theta+i\sin n\theta)+(\cos n\theta-i\sin n\theta)=2\cos n\theta$。", r"$=2\cos n\theta$."),
    ("(a) 化极式", "(a) Polar form", r"$\dfrac{1}{\sqrt2}-\dfrac{i}{\sqrt2}=\cos(-45^{\circ})+i\sin(-45^{\circ})$；$-\dfrac{\sqrt3}{2}-\dfrac i2=\cos210^{\circ}+i\sin210^{\circ}$；$\dfrac{\sqrt2}{1-i}=\cos45^{\circ}+i\sin45^{\circ}$；$-\dfrac{2}{\sqrt3+i}=\cos150^{\circ}+i\sin150^{\circ}$。", r"Angles: $-45^\circ$, $210^\circ$, $45^\circ$, $150^\circ$."),
    ("(a) 结果", "(a) Result", r"原式 $=2\cos(-4500^{\circ})+2\cos(10500^{\circ})=2(-1)+2\left(\frac12\right)=-1$。", r"$=2(-1)+2(\frac12)=-1$."),
    ("(b)(i)", "(b)(i)", r"$f(9)=4(729)-41(81)+9a-9=0\Rightarrow a=46$；长除得 $f(x)=(x-9)(4x^{2}-5x+1)=(x-9)(4x-1)(x-1)$。", r"$a=46$, $f(x)=(x-9)(4x-1)(x-1)$."),
    ("(b)(ii)", "(b)(ii)", r"令 $u=x^{2}$：$9u^{3}-46u^{2}+41u-4=0\Rightarrow(u-4)(9u-1)(u-1)=0$，故 $u=4,\frac19,1$，$x=\pm2$、$\pm\frac13$、$\pm1$。", r"$x=\pm2$, $\pm\frac13$, $\pm1$.")],
   parts=[{"label": "(a)", "marks": "4%",
           "en": r"Given $z=\cos\theta+i\sin\theta$, prove that $z^{n}+\dfrac{1}{z^{n}}=2\cos n\theta$ for $n\in\mathbb{N}$. Hence, or otherwise, simplify $\left(\dfrac{1}{\sqrt2}-\dfrac{i}{\sqrt2}\right)^{100}+\left(-\dfrac{\sqrt3}{2}-\dfrac i2\right)^{50}+\left(\dfrac{\sqrt2}{1-i}\right)^{100}+\left(-\dfrac{2}{\sqrt3+i}\right)^{50}$.",
           "zh": r"已知 $z=\cos\theta+i\sin\theta$，证明 $z^{n}+\dfrac{1}{z^{n}}=2\cos n\theta$，其中 $n\in\mathbb{N}$。据此或用其他方法化简 $\left(\dfrac{1}{\sqrt2}-\dfrac{i}{\sqrt2}\right)^{100}+\left(-\dfrac{\sqrt3}{2}-\dfrac i2\right)^{50}+\left(\dfrac{\sqrt2}{1-i}\right)^{100}+\left(-\dfrac{2}{\sqrt3+i}\right)^{50}$。"},
          {"label": "(b)", "marks": "",
           "en": r"Given that $x-9$ is a factor of $f(x)=4x^{3}-41x^{2}+ax-9$.",
           "zh": r"已知 $x-9$ 是 $f(x)=4x^{3}-41x^{2}+ax-9$ 的一个因式。"},
          {"label": "(i)", "marks": "2%",
           "en": r"Find $a$ and factorise $f(x)$ completely.",
           "zh": r"求 $a$ 的值，并因式分解 $f(x)$。"},
          {"label": "(ii)", "marks": "4%",
           "en": r"Hence, or otherwise, solve $9x^{6}-46x^{4}+41x^{2}-4=0$.",
           "zh": r"据此或用其他方法求 $9x^{6}-46x^{4}+41x^{2}-4=0$ 的解。"}])

p2(26, "6", 8, "p2g", "10%", "range-induction", "函数值域与数学归纳法", "Range of a function and induction",
   r"",
   r"",
   r"(a) 值域题的标准套路：令 $y=f(x)$，整理成关于 $x$ 的二次方程，因 $x$ 有实数解，判别式必须 $\ge0$——得到一条关于 $y$ 的二次不等式。(b) 归纳步要把 $\frac{1}{(k+1)^{2}}$ 用题目给的不等式放大成 $\frac1k-\frac1{k+1}$，正好与已有的 $-\frac1k$ 抵消。",
   r"(a) Write $y=f(x)$ as a quadratic in $x$; real $x$ forces the discriminant $\ge0$, giving an inequality in $y$. (b) In the induction step bound $\frac{1}{(k+1)^{2}}<\frac1k-\frac1{k+1}$ so the $-\frac1k$ cancels.",
   [("(a) 整理", "(a) Rearrange", r"$y(2x^{2}-3x+9)=x^{2}-3x+1\Rightarrow(2y-1)x^{2}+(3-3y)x+(9y-1)=0$。", r"$(2y-1)x^{2}+(3-3y)x+(9y-1)=0$."),
    ("(a) 判别式", "(a) Discriminant", r"$(3-3y)^{2}-4(2y-1)(9y-1)\ge0\Rightarrow-63y^{2}+26y+5\ge0\Rightarrow(7y+1)(9y-5)\le0$。", r"$(7y+1)(9y-5)\le0$."),
    ("(a) 答案", "(a) Answer", r"值域为 $\left[-\dfrac17,\dfrac59\right]$。", r"$\left[-\frac17,\frac59\right]$."),
    ("(b) 奠基", "(b) Base", r"$n=2$：左 $=1+\frac14=\frac54$，右 $=2-\frac12=\frac32$，$\frac54<\frac32$ 成立。", r"$n=2$: $\frac54<\frac32$."),
    ("(b) 归纳", "(b) Induction", r"设 $n=k$ 成立，则 $1+\cdots+\frac{1}{k^{2}}+\frac{1}{(k+1)^{2}}<2-\frac1k+\frac{1}{(k+1)^{2}}<2-\frac1k+\frac1k-\frac1{k+1}=2-\frac{1}{k+1}$。", r"$<2-\frac1k+\left(\frac1k-\frac1{k+1}\right)=2-\frac1{k+1}$."),
    ("(b) 结论", "(b) Conclusion", r"由数学归纳法，对一切 $n\ge2$ 成立。", r"Holds for all $n\ge2$.")],
   parts=[{"label": "(a)", "marks": "4%",
           "en": r"Find the range of $f(x)=\dfrac{x^{2}-3x+1}{2x^{2}-3x+9}$.",
           "zh": r"求 $f(x)=\dfrac{x^{2}-3x+1}{2x^{2}-3x+9}$ 的值域。"},
          {"label": "(b)", "marks": "6%",
           "en": r"Given that for $n\ge2$, $\dfrac{1}{n^{2}}<\dfrac{1}{n-1}-\dfrac{1}{n}$, use mathematical induction to prove that $1+\dfrac{1}{2^{2}}+\dfrac{1}{3^{2}}+\cdots+\dfrac{1}{n^{2}}<2-\dfrac{1}{n}$ for $n\ge2$.",
           "zh": r"已知 $n\ge2$ 时，$\dfrac{1}{n^{2}}<\dfrac{1}{n-1}-\dfrac{1}{n}$。应用数学归纳法证明 $1+\dfrac{1}{2^{2}}+\dfrac{1}{3^{2}}+\cdots+\dfrac{1}{n^{2}}<2-\dfrac{1}{n}$，其中 $n\ge2$。"}])

# ---------------- 试卷二 丙组 解析几何 ----------------

p2(27, "7", 8, "p2c", "10%", "parabola-focal-chord-normal", "抛物线与法线", "A parabola, its focal chord and a normal",
   r"A conic has parametric equations $x=t^{2}-3$, $y=\sqrt{8}\,t+2$, where $t$ is a parameter.",
   r"一圆锥曲线的参数方程为 $\begin{cases}x=t^{2}-3\\ y=\sqrt{8}\,t+2\end{cases}$，其中 $t$ 是参数。",
   r"(a)(i) 由 $x=t^{2}-3$ 反解 $t$，平方后得 $(y-2)^{2}=8(x+3)$，是开口向右的抛物线，$4p=8$ 得 $p=2$。(ii) 焦弦的两个端点可以写成 $(\frac{y^{2}}{8}\cdots)$ 的形式，利用「以焦点为端点的弦」的斜率相等消去参数，最后会剩 $(b-a)(ab+2)=0$。(b) 设切点 $(2t,\frac2t)$，写出法线，再要求它过 $(4,4)$。",
   r"(a)(i) Solve $x=t^{2}-3$ for $t$ and square to get $(y-2)^{2}=8(x+3)$; $4p=8$ gives $p=2$. (ii) Equate slopes for the focal chord and factor out $(b-a)$. (b) Let the point be $(2t,\frac2t)$ and force the normal through $(4,4)$.",
   [("(a)(i) 消参", "(a)(i) Eliminate", r"$t=\dfrac{y-2}{\sqrt8}\Rightarrow x+3=\dfrac{(y-2)^{2}}{8}$，即 $(y-2)^{2}=8(x+3)$，抛物线。", r"$(y-2)^{2}=8(x+3)$."),
    ("(a)(i) 焦点", "(a)(i) Focus", r"顶点 $(-3,2)$，$4p=8\Rightarrow p=2$，焦点 $(-1,2)$，准线 $x=-5$。", r"Focus $(-1,2)$, directrix $x=-5$."),
    ("(a)(ii)", "(a)(ii)", r"$A\left(a^{2}-3,\sqrt{8a}+2\right)$、$B\left(b^{2}-3,\sqrt{8b}+2\right)$ 与焦点 $(-1,2)$ 共线，比较斜率：$\dfrac{a}{a^{2}-2}=\dfrac{b}{b^{2}-2}$，交叉相乘得 $ab(b-a)=-2(b-a)$，因 $a\ne b$ 故 $ab=-2$。", r"$ab=-2$."),
    ("(b) 法线", "(b) Normal", r"$y=\dfrac4x$，$\dfrac{dy}{dx}=-\dfrac{4}{x^{2}}$；在 $\left(2t,\dfrac2t\right)$ 处切线斜率 $-\dfrac{1}{t^{2}}$，法线斜率 $t^{2}$。", r"Normal slope $t^{2}$ at $(2t,\frac2t)$."),
    ("(b) 过点", "(b) Through $(4,4)$", r"$4-\dfrac2t=t^{2}(4-2t)\Rightarrow t^{4}-2t^{3}+2t-1=0\Rightarrow(t-1)(t+1)(t^{2}-2t+2)=0$，故 $t=\pm1$，斜率 $t^{2}=1$。", r"$t=\pm1$, slope $1$."),
    ("(b) 答案", "(b) Answer", r"所求法线为 $y-4=1(x-4)$，即 $\boxed{y=x}$。", r"$\boxed{y=x}$.")],
   parts=[{"label": "(a)(i)", "marks": "2.5%",
           "en": r"Determine the type of conic and find its focus.",
           "zh": r"判断其为何种曲线，并求其焦点。"},
          {"label": "(a)(ii)", "marks": "2.5%",
           "en": r"$AB$ is a focal chord of the curve with $y_{A}=\sqrt{8a}+2$ and $y_{B}=\sqrt{8b}+2$. Prove that $ab=-2$.",
           "zh": r"$AB$ 是曲线的焦弦，且 $y_{A}=\sqrt{8a}+2$，$y_{B}=\sqrt{8b}+2$，证明 $ab=-2$。"},
          {"label": "(b)", "marks": "5%",
           "en": r"Find the equation of the normal to $xy=4$ that passes through the point $(4,4)$.",
           "zh": r"求过点 $(4,4)$ 且是 $xy=4$ 的法线方程式。"}])

p2(28, "8", 8, "p2c", "10%", "tangent-ellipse-circle", "椭圆切线与圆", "Tangents to an ellipse and a circle",
   r"",
   r"",
   r"(a) 椭圆上一点 $(a,b)$ 的切线是 $2ax+7by=30$，把 $(6,3)$ 代进去得到一条关于 $a,b$ 的线性关系，与 $2a^{2}+7b^{2}=30$ 联立即可。注意联立后是 $b$ 的二次式，别漏根。(b) 圆一般式 $x^{2}+y^{2}+2gx+2fy+c=0$ 有三个条件：过定点、圆心在直线上、与已知圆正交（圆心距平方 $=r_{1}^{2}+r_{2}^{2}$，即 $2gg'+2ff'=c+c'$）。",
   r"(a) The tangent at $(a,b)$ is $2ax+7by=30$; substituting $(6,3)$ plus $2a^{2}+7b^{2}=30$ gives both points. (b) Use the general circle and the orthogonality condition $2gg'+2ff'=c+c'$.",
   [("(a) 切线", "(a) Tangent", r"切点为 $(a,b)$ 时切线 $2ax+7by=30$，过 $(6,3)$ 得 $12a+21b=30$，即 $4a+7b=10$。", r"$4a+7b=10$."),
    ("(a) 联立", "(a) Solve", r"$a=\dfrac{10-7b}{4}$ 代入 $2a^{2}+7b^{2}=30$：$105b^{2}-140b-140=0\Rightarrow3b^{2}-4b-4=0\Rightarrow b=-\dfrac23$ 或 $2$。", r"$b=-\frac23$ or $2$."),
    ("(a) 答案", "(a) Answer", r"切点为 $\left(\dfrac{11}{3},-\dfrac23\right)$ 与 $(-1,2)$。", r"$\left(\frac{11}{3},-\frac23\right)$ and $(-1,2)$."),
    ("(b) 列式", "(b) Set up", r"设圆 $x^{2}+y^{2}+2gx+2fy+c=0$：过 $(1,-2)$ 得 $2g-4f+c=-5$；圆心 $(-g,-f)$ 在 $x-2y+5=0$ 上得 $-g+2f=-5$；与 $x^{2}+y^{2}-6x+2y-5=0$ 正交得 $6g-2f=c-5$。", r"Three equations in $g,f,c$."),
    ("(b) 答案", "(b) Answer", r"解得 $g=3$，$f=-1$，$c=-15$，故 $\boxed{x^{2}+y^{2}+6x-2y-15=0}$。", r"$x^{2}+y^{2}+6x-2y-15=0$.")],
   parts=[{"label": "(a)", "marks": "6%",
           "en": r"A line through $(6,3)$ is tangent to the ellipse $2x^{2}+7y^{2}=30$. Find their points of contact.",
           "zh": r"一直线经过点 $(6,3)$ 且与椭圆 $2x^{2}+7y^{2}=30$ 相切，求它们的交点。"},
          {"label": "(b)", "marks": "4%",
           "en": r"A circle passes through $(1,-2)$, its centre lies on $x-2y+5=0$, and it cuts the circle $x^{2}+y^{2}-6x+2y-5=0$ orthogonally. Find the equation of this circle.",
           "zh": r"一圆过点 $(1,-2)$ 且其圆心落在 $x-2y+5=0$ 上，此圆也与圆 $x^{2}+y^{2}-6x+2y-5=0$ 正交，求此圆的方程式。"}])

# ---------------- 试卷二 丁组 微积分 ----------------

p2(29, "9", 8, "p2d", "10%", "ode-constant-integration-by-parts", "二阶方程定常数与分部积分", "Constants in a differential equation, and integration by parts",
   r"",
   r"",
   r"(a) 老老实实求两次导再代进方程比较系数即可；注意 $\cos2x$ 求导会生出 $\sin2x$，所以 $y''$ 里两项都有。(b) 取 $u=\cot^{-1}x$、$dv=2x\,dx$，分部后剩下的 $\dfrac{x^{2}}{1+x^{2}}$ 写成 $1-\dfrac{1}{1+x^{2}}$ 就能积出来。",
   r"(a) Differentiate twice and compare coefficients. (b) Take $u=\cot^{-1}x$, $dv=2x\,dx$; write $\frac{x^{2}}{1+x^{2}}=1-\frac{1}{1+x^{2}}$.",
   [("(a) 求导", "(a) Differentiate", r"$y'=e^{3x}(3\cos2x-2\sin2x)$，$y''=e^{3x}(5\cos2x-12\sin2x)$。", r"$y''=e^{3x}(5\cos2x-12\sin2x)$."),
    ("(a) 比较", "(a) Compare", r"$y''+ay'+by=0$ 对一切 $x$ 成立，比较 $\cos2x$、$\sin2x$ 的系数得 $\boxed{a=-6,\ b=13}$。", r"$\boxed{a=-6,\ b=13}$."),
    ("(b) 分部", "(b) By parts", r"$\displaystyle\int_{-1}^{1}2x\cot^{-1}x\,dx=\left[x^{2}\cot^{-1}x\right]_{-1}^{1}+\int_{-1}^{1}\frac{x^{2}}{1+x^{2}}dx$。", r"$=\left[x^{2}\cot^{-1}x\right]_{-1}^{1}+\int_{-1}^{1}\frac{x^{2}}{1+x^{2}}dx$."),
    ("(b) 计算", "(b) Evaluate", r"$=\left(\frac{\pi}{4}-\frac{3\pi}{4}\right)+\left(2-\frac{\pi}{2}\right)=\boxed{2-\pi}$。", r"$=-\frac{\pi}{2}+2-\frac{\pi}{2}=\boxed{2-\pi}$.")],
   parts=[{"label": "(a)", "marks": "5%",
           "en": r"Given $y=e^{3x}\cos 2x$ and $y''+ay'+by=0$, find the constants $a$ and $b$.",
           "zh": r"已知 $y=e^{3x}\cos 2x$ 且 $y''+ay'+by=0$，求常数 $a,b$ 的值。"},
          {"label": "(b)", "marks": "5%",
           "en": r"Find $\displaystyle\int_{-1}^{1}2x\cot^{-1}x\,dx$.",
           "zh": r"求 $\displaystyle\int_{-1}^{1}2x\cot^{-1}x\,dx$。"}])

p2(30, "10", 8, "p2d", "10%", "simpson-chain-rule", "辛普森法与链式法则", "Simpson's rule and the chain rule",
   r"",
   r"",
   r"(a) 先算 $\Delta x=\frac{12.5-9.5}{6}=0.5$，逐点列表（角度用弧度），再套 $\frac{\Delta x}{3}\left[y_{0}+y_{6}+4(y_{1}+y_{3}+y_{5})+2(y_{2}+y_{4})\right]$。函数在这个区间取负值，面积要取绝对值。(b) 两边对 $x$ 求导，左边要用链式法则，得到 $f'(\tan^{-1}2x)$ 的方程后令 $x=0$。",
   r"(a) $\Delta x=0.5$; tabulate the values (radians) and apply Simpson. The integrand is negative here, so take the absolute value. (b) Differentiate both sides in $x$ and put $x=0$.",
   [("(a) 函数值", "(a) Table", r"$\Delta x=0.5$；$y_{0}=-0.1762$，$y_{1}=-1.3326$，$y_{2}=-2.2428$，$y_{3}=-2.6457$，$y_{4}=-2.3975$，$y_{5}=-1.5177$，$y_{6}=-0.1934$。", r"$y_{0}=-0.1762$, $y_{1}=-1.3326$, $y_{2}=-2.2428$, $y_{3}=-2.6457$, $y_{4}=-2.3975$, $y_{5}=-1.5177$, $y_{6}=-0.1934$."),
    ("(a) 辛普森", "(a) Simpson", r"$\dfrac{0.5}{3}\left[(-0.1762-0.1934)+4(-1.3326-2.6457-1.5177)+2(-2.2428-2.3975)\right]\approx-5.272$。", r"$\approx-5.272$."),
    ("(a) 答案", "(a) Answer", r"面积取正值，$\boxed{5.272}$ 平方单位。", r"Area $\boxed{5.272}$."),
    ("(b) 求导", "(b) Differentiate", r"$\left[f(\tan^{-1}2x)\right]'=f'(\tan^{-1}2x)\cdot\dfrac{2}{1+4x^{2}}$，右边求导得 $\dfrac{1}{(1+4x^{2})^{3/2}}$。", r"$f'(\tan^{-1}2x)\cdot\frac{2}{1+4x^{2}}$."),
    ("(b) 答案", "(b) Answer", r"令 $x=0$：$f'(0)\cdot2=1\Rightarrow f'(0)=\dfrac12$。", r"$f'(0)=\frac12$.")],
   parts=[{"label": "(a)", "marks": "6%",
           "en": r"Divide $[9.5,12.5]$ into 6 equal parts and use Simpson's rule to find the area bounded by $y=\sqrt{x-4}\sin x$, the $x$-axis and the lines $x=9.5$, $x=12.5$. (Give your answer correct to 3 decimal places.)",
           "zh": r"把 $[9.5,12.5]$ 分成 $6$ 等分，用辛普森法求 $y=\sqrt{x-4}\sin x$ 与 $x$ 轴及 $x=9.5$、$x=12.5$ 所围成的面积。（答案准确到小数 3 位）"},
          {"label": "(b)", "marks": "4%",
           "en": r"Given $f(\tan^{-1}2x)=\dfrac{x}{\sqrt{1+4x^{2}}}$, find $f'(0)$.",
           "zh": r"已知 $f(\tan^{-1}2x)=\dfrac{x}{\sqrt{1+4x^{2}}}$，求 $f'(0)$。"}])

p2(31, "11", 8, "p2d", "10%", "optimisation-ode", "最值与一阶线性方程", "Optimisation and a linear ODE",
   r"",
   r"",
   r"(a) 材料固定就是表面积 $S$ 固定，把 $h$ 用 $r$ 表示后代入体积，变成单变量极值；求出 $r$ 后回代看 $h$。(b) 这是一阶线性方程，积分因子 $e^{\int-\frac3x dx}=\frac{1}{x^{3}}$，左边立刻成为 $\left(\frac{y}{x^{3}}\right)'$。",
   r"(a) Fixed material means fixed $S$; eliminate $h$ and maximise $V(r)$. (b) The integrating factor is $e^{\int-\frac3x dx}=\frac{1}{x^{3}}$, so the left side becomes $\left(\frac{y}{x^{3}}\right)'$.",
   [("(a) 消元", "(a) Eliminate", r"$h=\dfrac{S-2\pi r^{2}}{2\pi r}$，$V=\pi r^{2}h=\dfrac{Sr}{2}-\pi r^{3}$。", r"$V=\frac{Sr}{2}-\pi r^{3}$."),
    ("(a) 求极值", "(a) Optimise", r"$\dfrac{dV}{dr}=\dfrac S2-3\pi r^{2}=0\Rightarrow S=6\pi r^{2}$，且 $\dfrac{d^{2}V}{dr^{2}}=-6\pi r<0$ 为极大。", r"$S=6\pi r^{2}$, a maximum."),
    ("(a) 答案", "(a) Answer", r"回代得 $h=2r$，故 $\boxed{\dfrac hr=2}$。", r"$\boxed{\frac hr=2}$."),
    ("(b) 积分因子", "(b) IF", r"$\mu=e^{\int-\frac3x dx}=\dfrac{1}{x^{3}}$，方程化为 $\left(\dfrac{y}{x^{3}}\right)'=4xe^{x^{2}}$。", r"$\left(\frac{y}{x^{3}}\right)'=4xe^{x^{2}}$."),
    ("(b) 积分", "(b) Integrate", r"$\dfrac{y}{x^{3}}=2e^{x^{2}}+C$。", r"$y=x^{3}\left(2e^{x^{2}}+C\right)$."),
    ("(b) 定常数", "(b) Constant", r"$y(1)=2e+3\Rightarrow2e+C=2e+3\Rightarrow C=3$，故 $\boxed{y=2x^{3}e^{x^{2}}+3x^{3}}$。", r"$\boxed{y=2x^{3}e^{x^{2}}+3x^{3}}$.")],
   parts=[{"label": "(a)", "marks": "5%",
           "en": r"A closed cylinder has height $h$ and radius $r$. For a fixed amount of material, what value of $\dfrac hr$ gives the largest possible volume? ($V=\pi r^{2}h$, $S=2\pi r^{2}+2\pi rh$)",
           "zh": r"若圆柱体的高为 $h$，半径是 $r$，问 $\dfrac hr$ 是多少时，可用同样多的材料做出有盖圆柱体的最大体积？（$V=\pi r^{2}h$，$S=2\pi r^{2}+2\pi rh$）"},
          {"label": "(b)", "marks": "5%",
           "en": r"Given $\dfrac{dy}{dx}-\dfrac{3y}{x}=4x^{4}e^{x^{2}}$ and $y(1)=2e+3$, find the particular solution.",
           "zh": r"若 $\dfrac{dy}{dx}-\dfrac{3y}{x}=4x^{4}e^{x^{2}}$，且 $y(1)=2e+3$，求其特解。"}])

p2(32, "12", 8, "p2d", "10%", "inflexion-asymptote-volume", "拐点、渐近线与旋转体", "Points of inflexion, asymptotes and volumes of revolution",
   r"",
   r"",
   r"(a) 用商法则求 $y'$，再求 $y''$；注意 $y''$ 的分子只剩 $2x+4$，所以拐点只有一个，还要看 $y''$ 在 $x=-2$ 两侧确实变号。(b) 绕 $y=-2$ 旋转，薄片的外半径是 $\sin\frac x2+2$、内半径是 $2$，所以 $V=\pi\int\left[\left(\sin\frac x2+2\right)^{2}-4\right]dx$。",
   r"(a) Quotient rule twice; the numerator of $y''$ is $2x+4$, so there is one inflexion and the sign must actually change. (b) About $y=-2$ the washer has outer radius $\sin\frac x2+2$ and inner radius $2$.",
   [("(a) 一阶", "(a) First derivative", r"$y'=\dfrac{(x-4)^{2}-(x-2)\cdot2(x-4)}{(x-4)^{4}}=-\dfrac{x}{(x-4)^{3}}$。", r"$y'=-\frac{x}{(x-4)^{3}}$."),
    ("(a) 二阶", "(a) Second derivative", r"$y''=\dfrac{2x+4}{(x-4)^{4}}$，故 $x=-2$ 时 $y''=0$ 且左右变号。", r"$y''=\frac{2x+4}{(x-4)^{4}}$."),
    ("(a) 答案", "(a) Answer", r"拐点 $\left(-2,-\dfrac19\right)$；垂直渐近线 $x=4$，水平渐近线 $y=0$。", r"Inflexion $\left(-2,-\frac19\right)$; asymptotes $x=4$, $y=0$."),
    ("(b) 体积式", "(b) Integral", r"$V=\pi\displaystyle\int_{\pi/3}^{3\pi/2}\left[\left(\sin\dfrac x2+2\right)^{2}-4\right]dx=\pi\int_{\pi/3}^{3\pi/2}\left(\sin^{2}\dfrac x2+4\sin\dfrac x2\right)dx$。", r"$V=\pi\int_{\pi/3}^{3\pi/2}\left(\sin^{2}\frac x2+4\sin\frac x2\right)dx$."),
    ("(b) 积分", "(b) Integrate", r"$=\pi\left[\dfrac x2-\dfrac{\sin x}{2}-8\cos\dfrac x2\right]_{\pi/3}^{3\pi/2}$。", r"$=\pi\left[\frac x2-\frac{\sin x}{2}-8\cos\frac x2\right]_{\pi/3}^{3\pi/2}$."),
    ("(b) 答案", "(b) Answer", r"$\approx\boxed{48.23}$ 立方单位。", r"$\approx\boxed{48.23}$.")],
   parts=[{"label": "(a)", "marks": "5%",
           "en": r"Find the point of inflexion and the asymptotes of the curve $y=\dfrac{x-2}{(x-4)^{2}}$.",
           "zh": r"求曲线 $y=\dfrac{x-2}{(x-4)^{2}}$ 的拐点和渐近线。"},
          {"label": "(b)", "marks": "5%",
           "en": r"The region bounded by $y=\sin\dfrac x2$, $x=\dfrac{\pi}{3}$, $x=\dfrac{3\pi}{2}$ and the $x$-axis is rotated through one revolution about $y=-2$. Find the volume of the solid formed. (Give your answer correct to 2 decimal places.)",
           "zh": r"求 $y=\sin\dfrac x2$ 与 $x=\dfrac{\pi}{3}$、$x=\dfrac{3\pi}{2}$ 及 $x$ 轴所围成的图形绕 $y=-2$ 旋转一周的旋转体体积。（答案准确到小数二位）"}])

data = {
    "paper": PAPER,
    "section": "巴生兴华中学 2024 高数 II 毕业考",
    "note": "试卷一 20 题选择题（40%）+ 试卷二 12 题作答题（60%）。试卷二分甲（三角）、乙（代数）、丙（解析几何）、丁（微积分）四组，每组至少选 1 题、最多 2 题，共 6 题，每题约 10%。选择题答案取自本校官方答案卷。",
    "questions": qs,
}
with open(f"data/questions-{PAPER}.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("wrote", len(qs), "questions")