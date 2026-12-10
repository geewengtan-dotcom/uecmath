# -*- coding: utf-8 -*-
import json

PAPER = "2026-pinhua-II"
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
       parts=None, figure=None, issue=None, issueEn=None, status="checked", table=None, alt=None):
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
    if table:
        q["table"] = table
    if alt:
        q["alt"] = alt
    q["hint"] = hint
    q["hintEn"] = hintEn
    q["solution"] = [{"label": a, "labelEn": b, "text": c, "textEn": d} for a, b, c, d in sol]
    qs.append(q)


# ---------------- 试卷一 选择题（15 题，30%） ----------------

mcq(1, 6, "distance-to-line-family", "点到直线族的距离", "Distance to a family of lines",
    r"The maximum distance from the point $(0,-1)$ to the line $y=k(x+1)$ is ___.",
    r"点 $(0,-1)$ 到直线 $y=k(x+1)$ 的距离最大值为 ___。",
    [r"$1$", r"$\sqrt2$", r"$\sqrt3$", r"$2$"], 1,
    r"这条直线不管 $k$ 取什么值都过 $(-1,0)$：距离是 $k$ 的函数 $d=\dfrac{|k+1|}{\sqrt{k^2+1}}$，平方后配方或求导。",
    r"Every line of the family passes through $(-1,0)$, and the distance is the function $d=\dfrac{|k+1|}{\sqrt{k^2+1}}$ of $k$; square it and optimise.",
    [("化一般式", "General form", r"$kx-y+k=0$，故 $d=\dfrac{|0-(-1)+k|}{\sqrt{k^2+1}}=\dfrac{|k+1|}{\sqrt{k^2+1}}$。",
      r"$kx-y+k=0$, so $d=\dfrac{|k+1|}{\sqrt{k^2+1}}$."),
     ("求极大", "Maximise", r"$d^2=\dfrac{k^2+2k+1}{k^2+1}=1+\dfrac{2k}{k^2+1}\le1+1=2$，等号当 $k=1$。",
      r"$d^2=1+\dfrac{2k}{k^2+1}\le2$, with equality at $k=1$."),
     ("答案", "Answer", r"$d_{\max}=\sqrt2$（B）。", r"$d_{\max}=\sqrt2$ (B).")],
    alt={"title": "把距离看成到定点的距离",
         "titleEn": "read it as a distance to a fixed point",
         "body": r"直线族恒过 $Q(-1,0)$，所以 $P(0,-1)$ 到动直线的距离永远不超过 $|PQ|=\sqrt2$；取 $PQ\perp$ 该直线（斜率 $1$）即能达到，一步出答案。",
         "bodyEn": r"The family passes through $Q(-1,0)$, so the distance from $P(0,-1)$ never exceeds $|PQ|=\sqrt2$, and equality holds when the line is perpendicular to $PQ$ (slope $1$)."})

mcq(2, 6, "log-differentiation", "幂指函数求导", "Differentiating a power tower",
    r"Given $y=x^{\ln x}$, $\dfrac{dy}{dx}=$ ___.",
    r"已知 $y=x^{\ln x}$，则 $\dfrac{dy}{dx}=$ ___。",
    [r"$x^{\ln x-1}\ln x$", r"$2x^{\ln x-1}\ln x$", r"$\dfrac1x+\ln x$", r"$e^{x}+\ln x$"], 1,
    r"两边取对数：$\ln y=(\ln x)^2$，再对 $x$ 求导，注意右边是复合函数。",
    r"Take logs: $\ln y=(\ln x)^2$, then differentiate implicitly.",
    [("取对数", "Take logs", r"$\ln y=(\ln x)^2$。", r"$\ln y=(\ln x)^2$."),
     ("求导", "Differentiate", r"$\dfrac{y'}{y}=2\ln x\cdot\dfrac1x$。", r"$\dfrac{y'}{y}=\dfrac{2\ln x}{x}$."),
     ("答案", "Answer", r"$y'=x^{\ln x}\cdot\dfrac{2\ln x}{x}=2x^{\ln x-1}\ln x$（B）。",
      r"$y'=2x^{\ln x-1}\ln x$ (B).")],
    alt={"title": "先写成 e 的指数",
         "titleEn": "rewrite as a power of e",
         "body": r"$y=e^{(\ln x)^2}$，直接链式法则：$y'=e^{(\ln x)^2}\cdot\dfrac{2\ln x}{x}$，与取对数法同一结果，适合不想记幂指函数公式的人。",
         "bodyEn": r"$y=e^{(\ln x)^2}$, so $y'=e^{(\ln x)^2}\cdot\dfrac{2\ln x}{x}$ — same result without a special formula."})

mcq(3, 6, "parabola-focus-directrix", "由焦点与准线求抛物线", "Parabola from focus and directrix",
    r"A parabola has focus $(3,-3)$ and directrix $y=1$. Its equation is ___.",
    r"焦点是 $(3,-3)$、准线是 $y=1$ 的抛物线的方程式是 ___。",
    [r"$(x-1)^2=-8(y+3)$", r"$(x-3)^2=8(y+1)$", r"$(x-1)^2=8(y+3)$", r"$(x-3)^2=-8(y+1)$"], 3,
    r"先找顶点：它是焦点与准线的中点。再判断开口方向，$p$ 是顶点到焦点的距离。",
    r"Locate the vertex (midpoint of focus and directrix), then decide the opening direction; $p$ is the vertex-to-focus distance.",
    [("顶点", "Vertex", r"顶点 $y=\dfrac{1+(-3)}{2}=-1$，$x$ 与焦点同，为 $3$：顶点 $(3,-1)$。",
      r"Vertex $(3,-1)$."),
     ("开口", "Opening", r"焦点在顶点下方，开口向下，形式 $(x-3)^2=-4p(y+1)$，且 $p=2$。",
      r"Opens downward: $(x-3)^2=-4p(y+1)$ with $p=2$."),
     ("答案", "Answer", r"$(x-3)^2=-8(y+1)$（D）。", r"$(x-3)^2=-8(y+1)$ (D).")],
    alt={"title": "用定义直接写",
         "titleEn": "use the definition",
         "body": r"到焦点与到准线等距：$(x-3)^2+(y+3)^2=(y-1)^2$，展开即得 $(x-3)^2=-8(y+1)$，不必先求顶点。",
         "bodyEn": r"Equal distances: $(x-3)^2+(y+3)^2=(y-1)^2$ expands straight to $(x-3)^2=-8(y+1)$."})

mcq(4, 6, "linear-ode-simple", "含导数的函数方程", "A functional equation with a derivative",
    r"If $f(x)+f'(x)=1$, then $f(x)=$ ___ (where $C_1,C_2$ are constants).",
    r"已知 $f(x)+f'(x)=1$，则 $f(x)=$ ___（以下 $C_1,C_2$ 为常数）。",
    [r"$1+C_1e^{-x}$", r"$C_1+C_2e^{-x}$", r"$1+e^{-C_1x}$", r"$C_1e^{-x}$"], 0,
    r"把 $1$ 移过去：$(f-1)+(f-1)'=0$，说明 $f-1$ 的导数等于它的相反数。最后代回原式验一次。",
    r"Shift the $1$: $(f-1)+(f-1)'=0$, so $f-1$ has derivative minus itself. Check the candidate back in the equation.",
    [("换元", "Substitute", r"令 $g=f-1$，则 $g+g'=0\Rightarrow g'=-g\Rightarrow g=Ce^{-x}$。",
      r"$g=f-1$ gives $g'=-g$, so $g=Ce^{-x}$."),
     ("答案", "Answer", r"$f=1+Ce^{-x}$（A）。", r"$f=1+Ce^{-x}$ (A)."),
     ("验算", "Check", r"$f'=-Ce^{-x}$，和 $=1$ ✓。", r"$f'=-Ce^{-x}$ and the sum is $1$.")],
    alt={"title": "当微分方程解",
         "titleEn": "treat it as an ODE",
         "body": r"$f'+f=1$ 是一阶线性方程，积分因子 $e^{x}$：$(fe^{x})'=e^{x}\Rightarrow fe^{x}=e^{x}+C\Rightarrow f=1+Ce^{-x}$。",
         "bodyEn": r"$f'+f=1$ with integrating factor $e^x$ gives $(fe^x)'=e^x$, hence $f=1+Ce^{-x}$."})

mcq(5, 6, "tangent-find-constants", "切线条件定参数", "Tangent conditions to fix parameters",
    r"The tangent to $y=ae^{x}+\ln x$ at the point $(1,ae)$ is $y=2x+b$. Then",
    r"已知曲线 $y=ae^{x}+\ln x$ 在点 $(1,ae)$ 处的切线方程式为 $y=2x+b$，则",
    [r"$a=e,\ b=-1$", r"$a=e,\ b=1$", r"$a=e^{-1},\ b=1$", r"$a=e^{-1},\ b=-1$"], 3,
    r"切线给出两条信息：斜率等于 $x=1$ 处的导数值，切点在直线上。两条分别管 $a$ 和 $b$。",
    r"The tangent gives two facts: the slope equals $y'(1)$, and the point lies on the line. They fix $a$ and $b$ separately.",
    [("斜率", "Slope", r"$y'=ae^{x}+\dfrac1x$，$y'(1)=ae+1=2\Rightarrow a=e^{-1}$。",
      r"$y'(1)=ae+1=2\Rightarrow a=e^{-1}$."),
     ("切点", "Point", r"$a=e^{-1}$ 时切点纵坐标 $ae=1$；代入 $y=2x+b$ 得 $1=2+b\Rightarrow b=-1$。",
      r"$ae=1$, and $1=2+b$ gives $b=-1$."),
     ("答案", "Answer", r"$a=e^{-1},\ b=-1$（D）。", r"$a=e^{-1},b=-1$ (D).")],
    alt={"title": "先算切点再算斜率",
         "titleEn": "point first, slope second",
         "body": r"切点纵坐标 $ae$ 必须等于 $2(1)+b$，而 $\ln1=0$ 让曲线过 $(1,ae)$ 变得很干净——先由斜率定 $a$，$b$ 自动落下。",
         "bodyEn": r"Since $\ln 1=0$ the point is exactly $(1,ae)$; the slope fixes $a=e^{-1}$ and then $b=-1$ follows."})

mcq(6, 6, "complex-power", "复数的乘方", "Powers of a complex number",
    r"Evaluate $\left(\dfrac{\sqrt2\,i}{1+i}\right)^{100}$.",
    r"计算 $\left(\dfrac{\sqrt2\,i}{1+i}\right)^{100}$ 的值。",
    [r"$-i$", r"$i$", r"$-1$", r"$1$"], 2,
    r"分子分母都写成极式：$\sqrt2i=\sqrt2e^{i\pi/2}$，$1+i=\sqrt2e^{i\pi/4}$，商就只剩一个单位复数。",
    r"Write both in polar form: $\sqrt2i=\sqrt2e^{i\pi/2}$ and $1+i=\sqrt2e^{i\pi/4}$; the quotient is a unit complex number.",
    [("极式", "Polar form", r"商 $=e^{i(\pi/2-\pi/4)}=e^{i\pi/4}$。", r"Quotient $=e^{i\pi/4}$."),
     ("乘方", "Raise", r"$(e^{i\pi/4})^{100}=e^{25\pi i}=e^{i\pi}=-1$。", r"$=e^{25\pi i}=-1$."),
     ("答案", "Answer", r"$-1$（C）。", r"$-1$ (C).")],
    alt={"title": "先平方",
         "titleEn": "square first",
         "body": r"$\left(\dfrac{\sqrt2i}{1+i}\right)^2=\dfrac{-2}{2i}=i$，于是 $100$ 次 $=i^{50}=(-1)^{25}=-1$——只用两次运算，连辐角都不用想。",
         "bodyEn": r"Square it: $\dfrac{-2}{2i}=i$, then $i^{50}=(-1)^{25}=-1$."})

mcq(7, 6, "quadratic-from-complex-root", "由复根还原二次方程", "Rebuilding a quadratic from a complex root",
    r"If one root of a quadratic equation with real coefficients is $\dfrac13-\dfrac{4\sqrt5}{3}i$, the equation is",
    r"若实系数的一元二次方程式的一根是 $\dfrac13-\dfrac{4\sqrt5}{3}i$，则此方程式为",
    [r"$3x^2+2x+27=0$", r"$3x^2-2x-27=0$", r"$3x^2-2x+27=0$", r"$3x^2-2x+9=0$"], 2,
    r"实系数方程的复根成共轭出现，所以两根之和、之积都是实数：用根与系数的关系，别硬展开。",
    r"Real coefficients force the conjugate root, so the sum and product are real: use Vieta instead of multiplying out.",
    [("和与积", "Sum and product", r"和 $=\dfrac23$，积 $=\dfrac19+\dfrac{80}{9}=9$。", r"Sum $=\dfrac23$, product $=9$."),
     ("列式", "Equation", r"$x^2-\dfrac23x+9=0$，乘 $3$ 得 $3x^2-2x+27=0$。", r"$x^2-\dfrac23x+9=0$, i.e. $3x^2-2x+27=0$."),
     ("答案", "Answer", r"（C）。", r"(C).")],
    alt={"title": "拿选项验根",
         "titleEn": "test the options",
         "body": r"四个选项常数项只有 $27$ 与 $9$ 两种，而 $|z|^2=\dfrac19+\dfrac{80}{9}=9$ 就是两根之积——常数项 $c/a$ 必须等于 $9$，直接筛掉三个。",
         "bodyEn": r"The product of the roots is $|z|^2=9$, so $c/a=9$; only one option survives."})

mcq(8, 6, "vector-angle", "向量夹角", "Angle between vectors",
    r"$\vec a,\vec b$ are unit vectors with $\vec a\cdot\vec b=0$. If $\vec c=2\vec a-\sqrt5\vec b$ and $\theta$ is the angle between $\vec a$ and $\vec c$, then $\cos\theta=$ ___.",
    r"已知 $\vec a,\vec b$ 为单位向量，且 $\vec a\cdot\vec b=0$。若 $\vec c=2\vec a-\sqrt5\vec b$，$\theta$ 为 $\vec a,\vec c$ 之夹角，则 $\cos\theta=$ ___。",
    [r"$\dfrac23$", r"$\dfrac29$", r"$0$", r"$-\dfrac35$"], 0,
    r"$\vec a\cdot\vec b=0$ 意味着可以放心取正交单位系 $\vec a=(1,0)$、$\vec b=(0,1)$，剩下的就是两点距离。",
    r"Since $\vec a\perp\vec b$, take $\vec a=(1,0)$, $\vec b=(0,1)$ and compute directly.",
    [("坐标化", "Coordinates", r"$\vec c=(2,-\sqrt5)$，$|\vec c|=\sqrt{4+5}=3$。", r"$\vec c=(2,-\sqrt5)$, $|\vec c|=3$."),
     ("点积", "Dot product", r"$\vec a\cdot\vec c=2$。", r"$\vec a\cdot\vec c=2$."),
     ("答案", "Answer", r"$\cos\theta=\dfrac{2}{1\cdot3}=\dfrac23$（A）。", r"$\cos\theta=\dfrac23$ (A).")],
    alt={"title": "直接用分配律",
         "titleEn": "expand instead",
         "body": r"$\vec a\cdot\vec c=2|\vec a|^2-\sqrt5\,\vec a\cdot\vec b=2$；$|\vec c|^2=4|\vec a|^2-4\sqrt5\,\vec a\cdot\vec b+5|\vec b|^2=9$，同样是 $\dfrac23$。",
         "bodyEn": r"$\vec a\cdot\vec c=2$ and $|\vec c|^2=9$, so $\cos\theta=\dfrac23$."})

mcq(9, 6, "inflexion-point", "拐点条件", "Conditions from a point of inflexion",
    r"The curve $y=x^3+ax^2+bx+14$ has a point of inflexion at $(1,3)$. Then $b-a=$ ___.",
    r"已知曲线 $y=x^3+ax^2+bx+14$ 的拐点为 $(1,3)$，则 $b-a=$ ___。",
    [r"$-12$", r"$0$", r"$-9$", r"$-6$"], 2,
    r"拐点给两条信息：$x=1$ 处 $y''=0$（定 $a$），点本身在曲线上（定 $b$）。",
    r"A point of inflexion gives two facts: $y''=0$ at $x=1$ (fixes $a$) and the point lies on the curve (fixes $b$).",
    [("二阶导", "Second derivative", r"$y'=3x^2+2ax+b$，$y''=6x+2a$；$y''(1)=0\Rightarrow a=-3$。",
      r"$y''=6x+2a$, so $y''(1)=0$ gives $a=-3$."),
     ("过点", "On the curve", r"$1-3+b+14=3\Rightarrow b=-12$。", r"$1-3+b+14=3\Rightarrow b=-12$."),
     ("答案", "Answer", r"$b-a=-12+3=-9$（C）。", r"$b-a=-9$ (C).")],
    alt={"title": "注意问的是 b−a",
         "titleEn": "it asks for b-a",
         "body": r"题目问的不是 $b$ 而是 $b-a$：一旦由 $y''=0$ 得到 $a=-3$，$b=-12$ 一代就完，省掉再解一次方程。",
         "bodyEn": r"Once $a=-3$ and $b=-12$ are known, $b-a=-9$ follows immediately."})

mcq(10, 7, "hexagon-triangle-probability", "六点取三点的三角形", "Triangles from three of six points",
    r"As shown in Figure 1, six points $A,B,C,D,E,F$ divide a circle into six equal arcs. Three of the six points are chosen at random. Find the probability that the triangle formed is not acute.",
    r"如图一，在一个圆上取 $A,B,C,D,E,F$ 六个点，将圆六等分，现从这 6 个点中随机取 3 个点，则所取的 3 个点构成的三角形不是锐角三角形的概率为",
    [r"$\dfrac25$", r"$\dfrac{9}{10}$", r"$\dfrac45$", r"$\dfrac{7}{10}$"], 1,
    r"总数只有 $\binom63=20$，别用补事件硬算概率——直接数：锐角三角形的条件是三段弧都小于半圆，六等分里只活下来两个。",
    r"Only $\binom63=20$ cases; count directly. A triangle is acute exactly when each of the three arcs is smaller than a semicircle, and in a regular hexagon only two such triples exist.",
    [("总数", "Total", r"$\binom63=20$。", r"$\binom63=20$."),
     ("锐角", "Acute ones", r"三段弧各占 $2$ 份（$120^\circ$）才全小于半圆：只有 $\{A,C,E\}$ 与 $\{B,D,F\}$ 两个正三角形。",
      r"Only $\{A,C,E\}$ and $\{B,D,F\}$ (equilateral, $120^\circ$ arcs) are acute."),
     ("答案", "Answer", r"非锐角 $=20-2=18$，概率 $\dfrac{18}{20}=\dfrac9{10}$（B）。",
      r"$18$ non-acute out of $20$: $\dfrac9{10}$ (B).")],
    figure={"src": "fig-q10-1.webp",
            "alt": "圆上六等分的 A 到 F 六点",
            "caption": "图一：圆上 $A,B,C,D,E,F$ 六等分",
            "captionEn": "Figure 1: the six equally spaced points on the circle"},
    alt={"title": "反过来数直角与钝角",
         "titleEn": "count right and obtuse instead",
         "body": r"$3$ 条直径各配剩下 $4$ 点，给出 $12$ 个直角三角形；钝角三角形 $6$ 个（三点落在同一个半圆内）；合起来 $18$，剩下才 $2$ 个锐角。",
         "bodyEn": r"$3$ diameters times $4$ remaining points give $12$ right triangles, plus $6$ obtuse ones: $18$ in all, leaving only $2$ acute."})

mcq(11, 7, "hyperbola-asymptote-area", "渐近线与焦点距离", "Asymptotes and focal distance",
    r"Let $O$ be the origin. The line $x=a$ meets the two asymptotes of the hyperbola $\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1$ $(a,b>0)$ at $A$ and $B$. If the area of $\triangle OAB$ is $8$, the minimum distance between the two foci is ___.",
    r"设 $O$ 为坐标原点，直线 $x=a$ 与双曲线 $\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1\ (a,b>0)$ 的两条渐近线分别交于 $A,B$ 两点，若 $\triangle OAB$ 的面积为 $8$，则此双曲线两焦点的距离的最小值为 ___。",
    [r"$4$", r"$8$", r"$16$", r"$32$"], 1,
    r"渐近线是 $y=\pm\dfrac bax$，所以 $A(a,b)$、$B(a,-b)$，面积恰好是 $ab$。接着把 $2c=2\sqrt{a^2+b^2}$ 用 AM–GM 压到 $ab$ 上。",
    r"Asymptotes $y=\pm\dfrac bax$ give $A(a,b)$, $B(a,-b)$, so the area is exactly $ab$. Then bound $2c=2\sqrt{a^2+b^2}$ below by AM–GM.",
    [("交点", "Intersections", r"$A(a,b)$、$B(a,-b)$，$\triangle OAB$ 面积 $=\dfrac12\cdot a\cdot2b=ab=8$。",
      r"Area $=\dfrac12\cdot a\cdot2b=ab=8$."),
     ("焦点距离", "Focal distance", r"$2c=2\sqrt{a^2+b^2}\ge2\sqrt{2ab}=2\sqrt{16}=8$。",
      r"$2c=2\sqrt{a^2+b^2}\ge2\sqrt{2ab}=8$."),
     ("取等", "Equality", r"当 $a=b=2\sqrt2$ 时取等，最小值为 $8$（B）。", r"At $a=b=2\sqrt2$: minimum $8$ (B).")],
    alt={"title": "先算面积再想形状",
         "titleEn": "area first, shape second",
         "body": r"面积为 $8$ 只锁定 $ab=8$，焦距却随 $a/b$ 变化；要最短就必须让 $a=b$（正方形那双曲线），$c=\sqrt{16}=4$，$2c=8$。",
         "bodyEn": r"Area $8$ only fixes $ab=8$; the focal distance is smallest for $a=b$, giving $2c=8$."})

mcq(12, 7, "polar-coordinates", "直角坐标化极坐标", "Cartesian to polar coordinates",
    r"The Cartesian point $(-3,4)$ has polar coordinates",
    r"直角坐标为 $(-3,4)$，其在极坐标系的坐标为",
    [r"$\left(5,\tan^{-1}\left(-\dfrac43\right)\right)$", r"$\left(5,\sin^{-1}\dfrac45\right)$",
     r"$\left(-5,-\cos^{-1}\dfrac35\right)$", r"$\left(-5,\cos^{-1}\left(-\dfrac35\right)\right)$"], 2,
    r"$r$ 只可能是 $5$ 或 $-5$：把每个选项代回 $x=r\cos\theta$、$y=r\sin\theta$ 验一遍，比推理快。",
    r"$r$ is either $5$ or $-5$; substitute each option into $x=r\cos\theta$, $y=r\sin\theta$.",
    [("试 C", "Test C", r"$r=-5,\theta=-\cos^{-1}\dfrac35$（约 $-53.13^\circ$）：$x=-5\cdot\dfrac35=-3$，$y=-5\cdot\left(-\dfrac45\right)=4$ ✓。",
      r"$r=-5$, $\theta\approx-53.13^\circ$: $x=-3$, $y=4$."),
     ("排除", "Rule out", r"$r=5$ 的正角选项给出 $(3,4)$ 或 $(5,0)$ 一类点；D 把 $r=-5$ 与 $126.87^\circ$ 相配，得 $(3,4)$，不对。",
      r"Option D pairs $r=-5$ with $126.87^\circ$ and gives $(3,4)$."),
     ("答案", "Answer", r"（C）。", r"(C).")],
    issue=r"其实 $\left(5,\cos^{-1}\left(-\frac35\right)\right)$ 也是 $(-3,4)$ 的一组极坐标（$r>0$、$\theta\approx126.87^\circ$），只是原卷没有这个选项；原卷唯一能用的选项是 C。",
    issueEn=r"$(5,\cos^{-1}(-3/5))$ would also be valid but is not offered; C is the only workable option on the paper.",
    alt={"title": "先定象限再定角",
         "titleEn": "quadrant first",
         "body": r"点落第二象限，$\tan\theta=-\dfrac43$。取 $r=-5$ 相当于把方向反转 $180^\circ$，于是角变成 $-53.13^\circ$ 这种「第四象限的角」，C 正是这个写法。",
         "bodyEn": r"With $r=-5$ the direction flips by $180^\circ$, which turns the angle into $-53.13^\circ$ — exactly option C."})

mcq(13, 7, "translation-origin", "坐标平移下的原点", "Origin under a translation",
    r"After a translation of axes the curve $x^2-y^2-2x-2y-1=0$ becomes $x'^2-y'^2=1$. The coordinates of the origin of the $xOy$ system in the $x'O'y'$ system are",
    r"曲线 $x^2-y^2-2x-2y-1=0$ 经过坐标平移后的新方程式为 $x'^2-y'^2=1$，则 $xOy$ 坐标系的原点在 $x'O'y'$ 坐标系中的坐标为",
    [r"$(1,1)$", r"$(-1,-1)$", r"$(-1,1)$", r"$(1,-1)$"], 2,
    r"先配方读出平移量，再问「旧原点在新系哪里」——那是平移量的相反数，别把方向弄反。",
    r"Complete the squares to read off the shift, then remember the old origin maps to the negative of the shift.",
    [("配方", "Complete squares", r"$(x-1)^2-(y+1)^2=1$，故 $x'=x-1$，$y'=y+1$。",
      r"$(x-1)^2-(y+1)^2=1$, so $x'=x-1$, $y'=y+1$."),
     ("代入原点", "Old origin", r"$(0,0)$ 代入得 $x'=-1$，$y'=1$。", r"$(0,0)\mapsto(-1,1)$."),
     ("答案", "Answer", r"$(-1,1)$（C）。", r"$(-1,1)$ (C).")],
    alt={"title": "用新系的定义反推",
         "titleEn": "work backwards from the definition",
         "body": r"平移公式写成 $x=x'+h$、$y=y'+k$，则新原点 $(0,0)$ 对应旧点 $(h,k)=(1,-1)$；题目问的是反过来，所以答案是 $(-1,1)$。",
         "bodyEn": r"With $x=x'+h$, $y=y'+k$ the new origin sits at $(1,-1)$ in the old system; the question asks the reverse, so $(-1,1)$."})

mcq(14, 7, "definite-integral-product", "三角积的定积分", "Integral of a product of sines",
    r"Evaluate $\displaystyle\int_0^{\pi/2}\sin3x\sin6x\,dx$.",
    r"计算定积分 $\displaystyle\int_0^{\pi/2}\sin3x\sin6x\,dx$。",
    [r"$0$", r"$-\dfrac29$", r"$-\dfrac19$", r"$-1$"], 1,
    r"积化和差：$\sin A\sin B=\dfrac12\left[\cos(A-B)-\cos(A+B)\right]$，然后逐项积分；上下限代入时注意 $\sin\dfrac{3\pi}{2}=-1$、$\sin\dfrac{9\pi}{2}=1$。",
    r"Use $\sin A\sin B=\dfrac12[\cos(A-B)-\cos(A+B)]$; when substituting the limits, $\sin\dfrac{3\pi}{2}=-1$ and $\sin\dfrac{9\pi}{2}=1$.",
    [("积化和差", "Product to sum", r"$\sin3x\sin6x=\dfrac12(\cos3x-\cos9x)$。", r"$=\dfrac12(\cos3x-\cos9x)$."),
     ("积分", "Integrate", r"$=\dfrac12\left[\dfrac{\sin3x}{3}-\dfrac{\sin9x}{9}\right]_0^{\pi/2}$。",
      r"$=\dfrac12\left[\dfrac{\sin3x}{3}-\dfrac{\sin9x}{9}\right]_0^{\pi/2}$."),
     ("答案", "Answer", r"$=\dfrac12\left(-\dfrac13-\dfrac19\right)=-\dfrac29$（B）。", r"$-\dfrac29$ (B).")],
    alt={"title": "先看对称性",
         "titleEn": "look for symmetry first",
         "body": r"$\sin6x$ 在 $\left[0,\frac\pi2\right]$ 上正负各半，但 $\sin3x$ 不变号，所以结果不可能是 $0$：A 立刻排除，剩下按大小估一下只剩 $-\frac29$。",
         "bodyEn": r"$\sin6x$ changes sign while $\sin3x$ does not, so the answer cannot be $0$; that rules out A immediately."})

mcq(15, 7, "normal-distribution", "标准正态分布查表", "Reading the normal table",
    r"The random variable $Z$ has a standard normal distribution and $P(|Z|<2k)=0.5468$. Find $k$.",
    r"已知随机变量 $Z$ 呈标准正态分布，且 $P(|Z|<2k)=0.5468$，求 $k$ 之值。",
    [r"$0.750$", r"$0.3750$", r"$0.2266$", r"$0.1133$"], 1,
    r"对称区间概率 $P(|Z|<c)=2\Phi(c)-1$，先把 $\Phi(2k)$ 算出来再查表——别把 $0.5468$ 直接当 $\Phi$。",
    r"$P(|Z|<c)=2\Phi(c)-1$: solve for $\Phi(2k)$ first, then read the table.",
    [("解方程", "Solve", r"$2\Phi(2k)-1=0.5468\Rightarrow\Phi(2k)=0.7734$。", r"$\Phi(2k)=0.7734$."),
     ("查表", "Table", r"由表 $\Phi(0.75)=0.7734$，故 $2k=0.75$。", r"$\Phi(0.75)=0.7734$, so $2k=0.75$."),
     ("答案", "Answer", r"$k=0.375$（B）。", r"$k=0.375$ (B).")],
    alt={"title": "用选项反推",
         "titleEn": "test the options",
         "body": r"选项 A 的 $0.750$ 正是 $2k$ 而不是 $k$——这是本题最常见的陷阱；题目给的是 $2k$，算出 $0.75$ 之后还要除 $2$。",
         "bodyEn": r"Option A is the value of $2k$, not of $k$: remember to halve $0.75$."})


# ---------------- 试卷二 甲组（5 题，各 4%，20%） ----------------

p2(16, "1", 13, "p2jia", "4%", "inequality-symmetric", "对称不等式的证明", "Proving a symmetric inequality",
   r"Given distinct positive real numbers $a,b$, prove that $\left(\dfrac{b^2}{a}+\dfrac{a^2}{b}\right)\left(\dfrac{b}{a}+\dfrac{a}{b}\right)\left(\dfrac1a+\dfrac1b\right)>8$.",
   r"已知 $a,b$ 是互不相等的正实数，证明 $\left(\dfrac{b^2}{a}+\dfrac{a^2}{b}\right)\left(\dfrac{b}{a}+\dfrac{a}{b}\right)\left(\dfrac1a+\dfrac1b\right)>8$。",
   r"三个括号都是对称式：令 $p=a+b$、$q=ab$ 全部化成 $u=\dfrac{p^2}{q}$ 的式子，$a\ne b$ 就等价于 $u>4$，最后只剩一个一元不等式的检查。",
   r"All three brackets are symmetric: put $p=a+b$, $q=ab$ and everything depends on $u=\dfrac{p^2}{q}$; the condition $a\ne b$ is exactly $u>4$.",
   [("换元", "Substitute", r"令 $p=a+b$，$q=ab$，则 $\dfrac{b^2}{a}+\dfrac{a^2}{b}=\dfrac{a^3+b^3}{ab}=\dfrac{p^3-3pq}{q}$，$\dfrac ba+\dfrac ab=\dfrac{p^2-2q}{q}$，$\dfrac1a+\dfrac1b=\dfrac pq$。",
     r"$p=a+b$, $q=ab$: the three factors are $\dfrac{p^3-3pq}{q}$, $\dfrac{p^2-2q}{q}$, $\dfrac pq$."),
    ("相乘", "Multiply", r"乘积 $=\dfrac{p(p^3-3pq)(p^2-2q)}{q^3}=\dfrac{p^2}{q}\cdot\dfrac{p^2-3q}{q}\cdot\dfrac{p^2-2q}{q}$。",
     r"Product $=\dfrac{p^2}{q}\cdot\dfrac{p^2-3q}{q}\cdot\dfrac{p^2-2q}{q}$."),
    ("设 u", "Let u", r"令 $u=\dfrac{p^2}{q}$，乘积 $=u(u-2)(u-3)$。",
     r"With $u=\dfrac{p^2}{q}$ the product is $u(u-2)(u-3)$."),
    ("定范围", "Range of u", r"$a\ne b>0\Rightarrow p^2>4q\Rightarrow u>4$。",
     r"$a\ne b$ gives $p^2>4q$, i.e. $u>4$."),
    ("比较", "Compare", r"$u(u-2)(u-3)-8=(u-4)(u^2-u+2)>0$（$u>4$ 且 $u^2-u+2>0$）。",
     r"$u(u-2)(u-3)-8=(u-4)(u^2-u+2)>0$ for $u>4$."),
    ("结论", "Conclusion", r"乘积 $>8$，证毕。", r"The product exceeds $8$, as claimed.")],
   alt={"title": "AM–GM 三对同时用",
        "titleEn": "three AM–GM bounds at once",
        "body": r"$\dfrac{b^2}{a}+\dfrac{a^2}{b}\ge2\sqrt{ab}$，$\dfrac ba+\dfrac ab\ge2$，$\dfrac1a+\dfrac1b\ge\dfrac{2}{\sqrt{ab}}$，三式相乘得 $\ge8$。但三处等号都要 $a=b$，与 $a\ne b$ 矛盾，所以只能严格大于 $8$——这是本题最快的写法。",
        "bodyEn": r"AM–GM gives $\ge2\sqrt{ab}$, $\ge2$, $\ge\dfrac{2}{\sqrt{ab}}$; multiplying yields $\ge8$, and equality in all three needs $a=b$, which is excluded, so the inequality is strict."})

p2(17, "2", 13, "p2jia", "4%", "telescoping-series", "望远镜级数", "A telescoping series",
   r"",
   r"",
   r"(a) 先拆项：$\dfrac{1}{4k^2-1}=\dfrac{1}{(2k-1)(2k+1)}=\dfrac12\left(\dfrac{1}{2k-1}-\dfrac{1}{2k+1}\right)$，求和时中间项全部抵消，只剩首尾。(b) 注意上限是 $12$ 而不是 $5$，拆项后照样只剩两项，再减去 $12$ 个 $1$。",
   r"(a) Split $\dfrac{1}{4k^2-1}=\dfrac12\left(\dfrac{1}{2k-1}-\dfrac{1}{2k+1}\right)$; the sum telescopes to its two ends. (b) The upper limit is now $12$, and $12$ ones are subtracted.",
   [("拆项", "Split", r"$\dfrac{1}{4k^2-1}=\dfrac12\left(\dfrac{1}{2k-1}-\dfrac{1}{2k+1}\right)$。",
     r"$\dfrac{1}{4k^2-1}=\dfrac12\left(\dfrac{1}{2k-1}-\dfrac{1}{2k+1}\right)$."),
    ("(a) 求和", "(a) Sum", r"$\displaystyle\sum_{k=1}^{5}=\dfrac12\left(1-\dfrac1{11}\right)=\boxed{\dfrac5{11}}$。",
     r"$\displaystyle\sum_{k=1}^{5}=\dfrac12\left(1-\dfrac1{11}\right)=\boxed{\dfrac5{11}}$."),
    ("(b) 求和", "(b) Sum", r"$\displaystyle\sum_{k=1}^{12}\dfrac1{4k^2-1}=\dfrac12\left(1-\dfrac1{25}\right)=\dfrac{12}{25}$。",
     r"$\displaystyle\sum_{k=1}^{12}\dfrac1{4k^2-1}=\dfrac12\left(1-\dfrac1{25}\right)=\dfrac{12}{25}$."),
    ("(b) 减 12", "(b) Subtract", r"$\dfrac{12}{25}-12=\dfrac{12-300}{25}=\boxed{-\dfrac{288}{25}}=-11.52$。",
     r"$\dfrac{12}{25}-12=\boxed{-\dfrac{288}{25}}=-11.52$.")],
   parts=[
       {"label": "(a)", "marks": "3%",
        "en": r"Find the sum $\displaystyle\sum_{k=1}^{5}\frac{1}{4k^2-1}$.",
        "zh": r"求级数 $\displaystyle\sum_{k=1}^{5}\frac{1}{4k^2-1}$。"},
       {"label": "(b)", "marks": "1%",
        "en": r"Evaluate $\displaystyle\sum_{k=1}^{12}\left(\frac{1}{4k^2-1}-1\right)$.",
        "zh": r"计算 $\displaystyle\sum_{k=1}^{12}\left(\frac{1}{4k^2-1}-1\right)$。"},
   ])

p2(18, "3", 13, "p2jia", "4%", "limit-at-minus-infinity", "负无穷处的极限", "A limit at minus infinity",
   r"Evaluate $\displaystyle\lim_{x\to-\infty}\frac{\ln(5+4e^{5x})}{\ln(4+5e^{4x})}$.",
   r"计算 $\displaystyle\lim_{x\to-\infty}\frac{\ln(5+4e^{5x})}{\ln(4+5e^{4x})}$。",
   r"$x\to-\infty$ 时 $e^{5x}$、$e^{4x}$ 都趋于 $0$，整个指数项消失，不是 $\frac\infty\infty$ 型——不需要洛必达。",
   r"As $x\to-\infty$ both $e^{5x}$ and $e^{4x}\to0$, so the exponentials vanish; this is not an indeterminate form and L'Hôpital is not needed.",
   [("观察", "Observe", r"$x\to-\infty$：$e^{5x}\to0$，$e^{4x}\to0$。", r"$e^{5x},e^{4x}\to0$."),
    ("取极限", "Limit", r"分子 $\to\ln5$，分母 $\to\ln4$。", r"Numerator $\to\ln5$, denominator $\to\ln4$."),
    ("答案", "Answer", r"$\dfrac{\ln5}{\ln4}\approx1.1610$。", r"$\dfrac{\ln5}{\ln4}\approx1.1610$.")],
   alt={"title": "先确认方向",
        "titleEn": "check the direction first",
        "body": r"若把 $x\to+\infty$ 看成同一个题，答案会变成 $\frac{5}{4}$（提出 $e^{5x}$、$e^{4x}$ 后只剩系数比）——所以本题的关键是看清 $-\infty$，指数项是「消失」而不是「主导」。",
        "bodyEn": r"For $x\to+\infty$ the answer would be $\frac54$; the sign of infinity decides whether the exponentials dominate or disappear."})

p2(19, "4", 13, "p2jia", "4%", "trig-substitution", "三角代换求不定积分", "Trigonometric substitution",
   r"Use a trigonometric substitution to find $\displaystyle\int\frac{x+2}{x^2\sqrt{1-x^2}}\,dx$.",
   r"利用三角代换法，求不定积分 $\displaystyle\int\frac{x+2}{x^2\sqrt{1-x^2}}\,dx$。",
   r"令 $x=\sin\theta$，$dx=\cos\theta\,d\theta$，根号直接变成 $\cos\theta$ 被约掉；剩下 $\dfrac{\sin\theta+2}{\sin^2\theta}$，拆成 $\csc\theta+2\csc^2\theta$ 两个基本积分。",
   r"Put $x=\sin\theta$; the square root becomes $\cos\theta$ and cancels. What remains is $\dfrac{\sin\theta+2}{\sin^2\theta}=\csc\theta+2\csc^2\theta$.",
   [("代换", "Substitute", r"$x=\sin\theta$，$dx=\cos\theta\,d\theta$，$\sqrt{1-x^2}=\cos\theta$。",
     r"$x=\sin\theta$, $\sqrt{1-x^2}=\cos\theta$."),
    ("化简", "Simplify", r"$\displaystyle\int\frac{(\sin\theta+2)\cos\theta}{\sin^2\theta\cos\theta}d\theta=\int\left(\csc\theta+2\csc^2\theta\right)d\theta$。",
     r"$=\displaystyle\int\left(\csc\theta+2\csc^2\theta\right)d\theta$."),
    ("积分", "Integrate", r"$=\ln\left|\csc\theta-\cot\theta\right|-2\cot\theta+C$。",
     r"$=\ln\left|\csc\theta-\cot\theta\right|-2\cot\theta+C$."),
    ("回代", "Back-substitute", r"$\csc\theta=\dfrac1x$，$\cot\theta=\dfrac{\sqrt{1-x^2}}{x}$，故 $\boxed{\ln\left|\dfrac{1-\sqrt{1-x^2}}{x}\right|-\dfrac{2\sqrt{1-x^2}}{x}+C}$。",
     r"$\boxed{\ln\left|\dfrac{1-\sqrt{1-x^2}}{x}\right|-\dfrac{2\sqrt{1-x^2}}{x}+C}$.")],
   alt={"title": "先拆成两个积分",
        "titleEn": "split into two integrals first",
        "body": r"被积函数可以拆成 $\dfrac{1}{x\sqrt{1-x^2}}+\dfrac{2}{x^2\sqrt{1-x^2}}$：第一项代 $u=\sqrt{1-x^2}$ 立刻出对数，第二项正是 $\left(\dfrac{\sqrt{1-x^2}}{x}\right)'$ 的一半，两项分别处理更省事。",
        "bodyEn": r"Split into $\dfrac{1}{x\sqrt{1-x^2}}$ (a $\ln$ after $u=\sqrt{1-x^2}$) and $\dfrac{2}{x^2\sqrt{1-x^2}}$ (essentially the derivative of $\frac{\sqrt{1-x^2}}{x}$)."})

p2(20, "5", 13, "p2jia", "4%", "vector-projection", "向量投影", "Projection of a vector",
   r"Given $A(1,2,-3)$, $B(4,1,1)$, $C(3,6,-1)$, find the projection of $\overrightarrow{AB}$ onto the direction of $\overrightarrow{AC}$.",
   r"已知 $A(1,2,-3)$，$B(4,1,1)$，$C(3,6,-1)$ 三点。求向量 $\overrightarrow{AB}$ 在向量 $\overrightarrow{AC}$ 方向的投影。",
   r"投影是一个数（不是向量）：$\dfrac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{\left|\overrightarrow{AC}\right|}$。两个向量先算出来，点积与模都不难。",
   r"A projection is a scalar: $\dfrac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{\left|\overrightarrow{AC}\right|}$.",
   [("向量", "Vectors", r"$\overrightarrow{AB}=(3,-1,4)$，$\overrightarrow{AC}=(2,4,2)$。",
     r"$\overrightarrow{AB}=(3,-1,4)$, $\overrightarrow{AC}=(2,4,2)$."),
    ("点积", "Dot product", r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=6-4+8=10$。", r"$=6-4+8=10$."),
    ("模", "Length", r"$\left|\overrightarrow{AC}\right|=\sqrt{4+16+4}=2\sqrt6$。", r"$=2\sqrt6$."),
    ("答案", "Answer", r"投影 $=\dfrac{10}{2\sqrt6}=\dfrac{5\sqrt6}{6}\approx2.041$。", r"Projection $=\dfrac{5\sqrt6}{6}\approx2.041$.")],
   alt={"title": "先求单位向量",
        "titleEn": "use the unit vector",
        "body": r"投影 $=\overrightarrow{AB}\cdot\hat{u}$，其中 $\hat{u}=\dfrac{1}{\sqrt6}(1,2,1)$：点积 $=\dfrac{3-2+4}{\sqrt6}=\dfrac{5}{\sqrt6}$，与上面的结果一致，而且不用先算模长再除。",
        "bodyEn": r"$\overrightarrow{AB}\cdot\hat u$ with $\hat u=\frac{1}{\sqrt6}(1,2,1)$ gives $\frac{5}{\sqrt6}$ directly."})


# ---------------- 试卷二 乙组（5 题，各 6%，30%） ----------------

p2(21, "6", 14, "p2yi", "6%", "kinematics-exp-sin", "指数正弦型速度的运动", "Motion with an exponential-sine velocity",
   r"",
   r"",
   r"(a) 静止就是 $v(t)=0$；除 $t=0$ 外第一个解是 $t=\pi$，加速度是 $v$ 的导数。(b) 位移直接积 $v$；路程要先看 $v$ 在 $(0,\pi)$ 与 $(\pi,2\pi)$ 上的正负，把两段取绝对值相加。",
   r"(a) Rest means $v(t)=0$, first after $t=0$ is $t=\pi$; acceleration is $v'$. (b) Displacement is $\int v$; for distance, check the sign of $v$ on $(0,\pi)$ and $(\pi,2\pi)$ and add the absolute values.",
   [("(a) 静止时刻", "(a) Rest", r"$\sin t=0\Rightarrow t=\pi$（$t>0$ 的第一个解）。", r"$t=\pi$."),
    ("(a) 加速度", "(a) Acceleration", r"$a=v'=e^{t}(\sin t+\cos t)$，$a(\pi)=e^{\pi}(0-1)=-e^{\pi}\approx-23.14\ \mathrm{m/s^2}$（方向沿 $x$ 轴负向）。",
     r"$a(\pi)=-e^{\pi}\approx-23.14\ \mathrm{m/s^2}$."),
    ("(b) 原函数", "(b) Antiderivative", r"$\displaystyle\int e^{t}\sin t\,dt=\dfrac{e^{t}(\sin t-\cos t)}{2}$。",
     r"$\displaystyle\int e^{t}\sin t\,dt=\dfrac{e^{t}(\sin t-\cos t)}{2}$."),
    ("(b) 位移", "(b) Displacement", r"$\left[\dfrac{e^{t}(\sin t-\cos t)}{2}\right]_0^{2\pi}=\dfrac{0-e^{2\pi}}{2}-\dfrac{-1}{2}=\dfrac{1-e^{2\pi}}{2}\approx-267.25\ \mathrm{m}$（沿 $x$ 轴负向）。",
     r"$=\dfrac{1-e^{2\pi}}{2}\approx-267.25\ \mathrm{m}$."),
    ("(b) 分段", "(b) Split", r"$v>0$ 于 $(0,\pi)$，$v<0$ 于 $(\pi,2\pi)$：$\displaystyle\int_0^{\pi}v=\dfrac{e^{\pi}+1}{2}\approx12.07$，$\displaystyle\int_{\pi}^{2\pi}v=-\dfrac{e^{2\pi}+e^{\pi}}{2}\approx-279.32$。",
     r"$\int_0^{\pi}v\approx12.07$, $\int_{\pi}^{2\pi}v\approx-279.32$."),
    ("(b) 路程", "(b) Distance", r"路程 $=12.07+279.32\approx291.39\ \mathrm{m}$。", r"Distance $\approx291.39\ \mathrm{m}$.")],
   parts=[
       {"label": "(a)", "marks": "2%",
        "en": r"A particle moves along the positive $x$-axis with velocity $v(t)=e^{t}\sin t$ (m/s). Find its acceleration at the first instant (other than $t=0$) when it is momentarily at rest.",
        "zh": r"一质点作直线运动，当质点过一定点 $O$ 后，朝 $x$ 轴的正方向移动，其速度为 $v(t)=e^{t}\sin t$（$\mathrm{m\,s^{-1}}$）。求质点第一次瞬时静止（除 $t=0$）时的加速度。"},
       {"label": "(b)", "marks": "4%",
        "en": r"At $t=2\pi$ seconds, find the displacement of the particle and the total distance travelled during the first $2\pi$ seconds.",
        "zh": r"当 $t=2\pi$ 秒时，求质点的位移及在首 $2\pi$ 秒内所经过的总路程。"},
   ])

p2(22, "7", 14, "p2yi", "6%", "induction-cos-sum", "余弦和的归纳证明", "Induction on a sum of cosines",
   r"Use mathematical induction to prove that for every positive integer $n$, $\cos x+\cos3x+\cos5x+\cdots+\cos(2n-1)x=\dfrac{\sin2nx}{2\sin x}$.",
   r"利用数学归纳法证明：对任何正整数 $n$，以下命题皆成立：$\cos x+\cos3x+\cos5x+\cdots+\cos(2n-1)x=\dfrac{\sin2nx}{2\sin x}$。",
   r"奠基 $n=1$ 就是倍角公式 $\sin2x=2\sin x\cos x$。递推时要用积化和差：$2\sin x\cos(2k+1)x=\sin(2k+2)x-\sin2kx$，中间那一项正好抵消。",
   r"Base case $n=1$ is $\sin2x=2\sin x\cos x$. In the inductive step use $2\sin x\cos(2k+1)x=\sin(2k+2)x-\sin2kx$.",
   [("奠基", "Base", r"$n=1$：右 $=\dfrac{\sin2x}{2\sin x}=\cos x=$ 左。", r"$n=1$: $\dfrac{\sin2x}{2\sin x}=\cos x$."),
    ("假设", "Assume", r"设 $n=k$ 时成立，即和 $=\dfrac{\sin2kx}{2\sin x}$。", r"Assume the case $n=k$."),
    ("递推", "Step", r"加第 $k+1$ 项：$\dfrac{\sin2kx}{2\sin x}+\cos(2k+1)x=\dfrac{\sin2kx+2\sin x\cos(2k+1)x}{2\sin x}$。",
     r"Add the $(k+1)$-th term and put over $2\sin x$."),
    ("和差化积", "Product to sum", r"$2\sin x\cos(2k+1)x=\sin(2k+2)x-\sin2kx$，分子 $=\sin(2k+2)x$。",
     r"$2\sin x\cos(2k+1)x=\sin(2k+2)x-\sin2kx$, so the numerator is $\sin(2k+2)x$."),
    ("结论", "Conclusion", r"得 $\dfrac{\sin2(k+1)x}{2\sin x}$，由归纳原理对一切正整数 $n$ 成立。",
     r"Gives $\dfrac{\sin2(k+1)x}{2\sin x}$, so the statement holds for all $n$.")],
   alt={"title": "顺便想一想为什么必须除以 2sin x",
        "titleEn": "why the factor 2 sin x",
        "body": r"每一项乘上 $2\sin x$ 都会裂成两个正弦之差（积化和差），相邻项首尾相消，这是「望远镜求和」的三角版本——记住这个机制，比背结论有用。（$x=m\pi$ 时两边都要另外理解。）",
        "bodyEn": r"Multiplying by $2\sin x$ turns each term into a difference of sines, so the sum telescopes — a trigonometric version of a telescoping sum."})

p2(23, "8", 14, "p2yi", "6%", "newton-raphson", "牛顿法求近似根", "Newton's method",
   r"",
   r"",
   r"(a) 只要证明连续且两端异号：$f(0)=-1<0$、$f(1)=e-1>0$。(b) $f'(x)=e^{x}(1+x)$，先写清迭代式 $x_{n+1}=x_n-\dfrac{x_ne^{x_n}-1}{e^{x_n}(1+x_n)}$，再老老实实代两次，中间保留四位以上小数。",
   r"(a) Continuity plus a sign change: $f(0)=-1<0$, $f(1)=e-1>0$. (b) $f'(x)=e^{x}(1+x)$; write the iteration and substitute twice, keeping extra digits.",
   [("(a) 定义函数", "(a) Define", r"$f(x)=xe^{x}-1$ 在 $[0,1]$ 上连续。", r"$f(x)=xe^{x}-1$ is continuous on $[0,1]$."),
    ("(a) 异号", "(a) Sign change", r"$f(0)=-1<0$，$f(1)=e-1>0$，由介值定理，$(0,1)$ 内至少有一实根。",
     r"$f(0)<0<f(1)$, so a root lies in $(0,1)$."),
    ("(b) 迭代式", "(b) Iteration", r"$x_{n+1}=x_n-\dfrac{x_ne^{x_n}-1}{e^{x_n}(1+x_n)}$。",
     r"$x_{n+1}=x_n-\dfrac{x_ne^{x_n}-1}{e^{x_n}(1+x_n)}$."),
    ("(b) x1", "(b) x1", r"$x_0=0$：$x_1=0-\dfrac{-1}{1}=\boxed{1}$。", r"$x_1=1$."),
    ("(b) x2", "(b) x2", r"$x_1=1$：$x_2=1-\dfrac{e-1}{2e}=1-\dfrac{1.71828}{5.43656}\approx\boxed{0.684}$。",
     r"$x_2=1-\dfrac{e-1}{2e}\approx\boxed{0.684}$."),
    ("备注", "Remark", r"真根约 $0.5671$，继续迭代两三次即可到四位准确——$x_1=1$ 离根还远，属正常现象。",
     r"The true root is about $0.5671$; two more iterations give four-figure accuracy.")],
   parts=[
       {"label": "(a)", "marks": "2%",
        "en": r"The equation is $xe^{x}=1$. Show that it has a real root between $x=0$ and $x=1$.",
        "zh": r"已知方程式 $xe^{x}=1$。试证此方程式在 $x=0$ 与 $x=1$ 之间有实数根。"},
       {"label": "(b)", "marks": "4%",
        "en": r"Taking $x_0=0$ as the initial value, use Newton's method to find approximations $x_1$ and $x_2$ (correct to $0.001$).",
        "zh": r"以 $x_0=0$ 为初始值，利用牛顿法求近似解 $x_1$ 与 $x_2$。（答案准确至 $0.001$）"},
   ])

p2(24, "9", 14, "p2yi", "6%", "trapezoidal-rule", "梯形法数值积分", "The trapezoidal rule",
   r"Use the trapezoidal rule to evaluate $\displaystyle\int_0^{4}\ln(1+e^{x})\,dx$ with $n=8$ (correct to $0.001$).",
   r"利用梯形法求定积分 $\displaystyle\int_0^{4}\ln(1+e^{x})\,dx$，取 $n=8$。（答案准确至 $0.001$）",
   r"$h=\dfrac{4-0}{8}=0.5$，公式 $\dfrac h2\left[y_0+y_8+2(y_1+\cdots+y_7)\right]$。列表算 $9$ 个函数值，每个保留四位小数即可。",
   r"$h=0.5$ and $\dfrac h2\left[y_0+y_8+2(y_1+\cdots+y_7)\right]$; tabulate nine values to four decimals.",
   [("步长", "Step", r"$h=\dfrac{4-0}{8}=0.5$。", r"$h=0.5$."),
    ("函数值", "Values", r"$y=\ln(1+e^{x})$：$x=0,0.5,1,1.5,2,2.5,3,3.5,4$ 时依次为",
     r"Values of $\ln(1+e^{x})$ at $x=0,0.5,\dots,4$:"),
    ("数值表", "Values", r"$y_0,\dots,y_8=0.6931,\ 0.9741,\ 1.3133,\ 1.7014,\ 2.1269,\ 2.5789,\ 3.0486,\ 3.5298,\ 4.0182$。", r"$0.6931,0.9741,1.3133,1.7014,2.1269,2.5789,3.0486,3.5298,4.0182$."),
    ("求和", "Sum", r"$y_0+y_8=0.6931+4.0182=4.7113$；$y_1+\cdots+y_7=15.2729$。",
     r"$y_0+y_8=4.7113$ and $y_1+\cdots+y_7=15.2729$."),
    ("答案", "Answer", r"$\dfrac{0.5}{2}\left[4.7113+2(15.2729)\right]=0.25\times35.2571\approx\boxed{8.814}$。",
     r"$0.25\times35.2571\approx\boxed{8.814}$.")],

   alt={"title": "用真值检验自己",
        "titleEn": "compare with the true value",
        "body": r"被积函数是凸的，梯形法一定高估：真值约 $8.804$，答案 $8.814$ 比它略大是正常现象。若算出比 $8.80$ 还小，说明函数值或系数抄错了。",
        "bodyEn": r"The integrand is convex, so the trapezoidal rule overestimates: the true value is about $8.804$, and $8.814$ sits just above it."})

p2(25, "10", 14, "p2yi", "6%", "radioactive-decay", "放射性衰变与半衰期", "Radioactive decay and half-life",
   r"",
   r"",
   r"(a) 分离变量：$\dfrac{dN}{N}=-\lambda\,dt$，积分得 $N=N_0e^{-\lambda t}$；半衰期就是让 $N=\dfrac{N_0}{2}$，得 $T_{1/2}=\dfrac{\ln2}{\lambda}$。(b) 「95% 已衰变」意味着剩下 $5\%$，即 $N=0.05N_0$。",
   r"(a) Separate: $\dfrac{dN}{N}=-\lambda\,dt$ gives $N=N_0e^{-\lambda t}$, and $N=\dfrac{N_0}{2}$ gives $T_{1/2}=\dfrac{\ln2}{\lambda}$. (b) 95% decayed leaves $5\%$.",
   [("(a) 解方程", "(a) Solve", r"$\displaystyle\int\frac{dN}{N}=-\int\lambda\,dt\Rightarrow\ln N=-\lambda t+C$，由 $t=0,N=N_0$ 得 $N=N_0e^{-\lambda t}$。",
     r"$N=N_0e^{-\lambda t}$."),
    ("(a) 半衰期", "(a) Half-life", r"$\dfrac{N_0}{2}=N_0e^{-\lambda T_{1/2}}\Rightarrow T_{1/2}=\dfrac{\ln2}{\lambda}$，即 $\lambda=\dfrac{\ln2}{T_{1/2}}$。",
     r"$T_{1/2}=\dfrac{\ln2}{\lambda}$."),
    ("(a) 求 λ", "(a) λ", r"$T_{1/2}=139$：$\lambda=\dfrac{0.6931}{139}\approx\boxed{0.005}$（每天）。",
     r"$\lambda=\dfrac{\ln2}{139}\approx\boxed{0.005}$ per day."),
    ("(b) 列式", "(b) Equation", r"$0.05N_0=N_0e^{-\lambda t}\Rightarrow t=\dfrac{\ln20}{\lambda}=\dfrac{139\ln20}{\ln2}$。",
     r"$t=\dfrac{139\ln20}{\ln2}$."),
    ("(b) 答案", "(b) Answer", r"$t\approx139\times4.3219\approx\boxed{601}$ 天（约 $1.6$ 年）。",
     r"$t\approx\boxed{601}$ days.")],
   alt={"title": "用「半衰期个数」估",
        "titleEn": "count half-lives",
        "body": r"剩 $1/2,1/4,1/8,1/16,1/32$ 分别对应 $1,2,3,4,5$ 个半衰期；$5\%$ 介于 $\frac1{16}$ 与 $\frac1{32}$ 之间（更靠近 $\frac1{16}$，因为 $6.25\%$ 与 $3.125\%$），约 $4.32$ 个半衰期 $\times139\approx600$ 天，可用来验算。",
        "bodyEn": r"$5\%$ lies between $1/16$ and $1/32$, i.e. about $4.32$ half-lives: $4.32\times139\approx600$ days."})

p2(26, "11", 15, "p2bing", "10%", "geometric-series-model", "等比级数建模", "A geometric-series model",
   r"A theme park's pirate-ship ride, after its motor cuts out, is slowed down by a mechanical damper until it stops. Suppose the arc length of the ride's first swing is $30$ metres. Because of the damper, the arc length of each following swing is $\cos\theta$ times that of the previous swing, where $\theta$ is the damping angle set by the engineers ($0<\theta<\dfrac{\pi}{2}$).",
   r"某游乐园区的「海盗船」设施在结束运转并失去动力后，会透过底部的「机械阻尼器」来逐渐减速直到停止。假设海盗船第一次摆盪的弧长为 $30$ 公尺。因为阻尼器的作用，之后每一次摆盪的弧长，都会是前一次摆盪弧长的 $\cos\theta$ 倍。其中 $\theta$ 为工程师设定的「阻尼角」（$0<\theta<\dfrac{\pi}{2}$）。",
   r"(a) 无穷等比级数 $S=\dfrac{a}{1-r}$，这里 $a=30$、$r=\cos\theta$，且 $0<\theta<\dfrac\pi2$ 保证 $0<\cos\theta<1$，级数收敛。(b) 解 $S\le60$ 就是解 $\cos\theta\le\dfrac12$，别忘 $\theta<\dfrac\pi2$。(c) 由 $\sin^2\theta+\cos^2\theta=1$ 且 $\theta$ 为锐角定 $\cos\theta>0$，再代回 (a)。",
   r"(a) $S=\dfrac{a}{1-r}$ with $a=30$, $r=\cos\theta$; $0<\theta<\dfrac\pi2$ guarantees convergence. (b) $S\le60$ means $\cos\theta\le\dfrac12$, with $\theta<\dfrac\pi2$. (c) Use $\sin^2+\cos^2=1$ with $\cos\theta>0$, then reuse (a).",
   [("(a) 列式", "(a) Set up", r"弧长依次为 $30,30\cos\theta,30\cos^2\theta,\dots$，公比 $r=\cos\theta$。",
     r"Arcs: $30,30\cos\theta,30\cos^2\theta,\dots$"),
    ("(a) 求和", "(a) Sum", r"$S=\dfrac{30}{1-\cos\theta}$。", r"$S=\dfrac{30}{1-\cos\theta}$."),
    ("(b) 不等式", "(b) Inequality", r"$\dfrac{30}{1-\cos\theta}\le60\Rightarrow1-\cos\theta\ge\dfrac12\Rightarrow\cos\theta\le\dfrac12$。",
     r"$\cos\theta\le\dfrac12$."),
    ("(b) 范围", "(b) Range", r"$0<\theta<\dfrac\pi2$ 上 $\cos$ 递减，故 $\theta\ge\dfrac\pi3$：$\theta\in\left[\dfrac\pi3,\dfrac\pi2\right)$（弧度）。",
     r"$\theta\in\left[\dfrac\pi3,\dfrac\pi2\right)$."),
    ("(c) 余弦", "(c) Cosine", r"$\cos\theta=\sqrt{1-\dfrac{16}{25}}=\dfrac35$（锐角取正）。", r"$\cos\theta=\dfrac35$."),
    ("(c) 总弧长", "(c) Total arc", r"$S=\dfrac{30}{1-\frac35}=\dfrac{30}{2/5}=75$ 公尺。", r"$S=75$ m."),
    ("(c) 判断", "(c) Verdict", r"$75>60$，不符合 (b) 的安全规范。", r"$75>60$, so it violates the safety rule.")],
   figure={"src": "fig-p2q11-1.webp",
           "alt": "海盗船摆臂与阻尼角 θ 的示意图",
           "caption": "海盗船摆臂与阻尼角 $\\theta$（$0<\\theta<\\frac{\\pi}{2}$）",
           "captionEn": "The pirate-ship arm and the damping angle $\\theta$"},
   parts=[
       {"label": "(a)", "marks": "3%",
        "en": r"Using the sum of an infinite geometric series, express in terms of $\theta$ the total arc length $S$ swept by the ride from the start of deceleration until it stops completely.",
        "zh": r"利用无穷等比级数的公式，以 $\theta$ 表示海盗船从开始减速到完全静止，所经过的总摆荡弧长 $S$。"},
       {"label": "(b)", "marks": "4%",
        "en": r"To keep guests from severe dizziness, safety rules require the total arc length $S$ during deceleration not to exceed $60$ m. Using this condition, solve the inequality that the damping angle $\theta$ must satisfy (answer in radians).",
        "zh": r"为了确保游客不会因为摇晃过久而感到严重晕眩，游乐园的安全规范严格要求：海盗船减速期间的总摆荡弧长 $S$ 不能超过 $60$ 公尺。试利用此条件，解出阻尼角 $\theta$ 必须满足的不等式范围（以弧度表示）。"},
       {"label": "(c)", "marks": "3%",
        "en": r"To extend the machine's life the engineers first set the damper so that $\sin\theta=\dfrac45$. Use trigonometric identities to find $\cos\theta$ and the resulting total arc length $S$. Does this setting satisfy the safety rule in (b)?",
        "zh": r"假设工程师为了延长机件寿命，初步将阻尼器参数调整为 $\sin\theta=\dfrac45$。试利用三角函数的恒等关系求出 $\cos\theta$ 之值，并计算此时的总摆荡弧长 $S$ 为多少公尺？这项设定是否符合 (b) 的安全规范？"},
   ])

p2(27, "12", 16, "p2bing", "10%", "roots-of-unity-factorisation", "单位根的分解", "Factorising with roots of unity",
   r"",
   r"",
   r"(a) 把 $x^3$ 看成一个整体 $u$：$u^2+u+1=0$，两根正是 $\cos\dfrac{2\pi}{3}\pm i\sin\dfrac{2\pi}{3}$，再把 $u=x^3$ 开三次方（每支三个根，棣美弗）。(b)(ii) 把 (a) 求出的六个根按共轭两两配对，每一对给出一个 $x^2-2x\cos\theta+1$。",
   r"(a) Treat $x^3$ as one unknown $u$: $u^2+u+1=0$ gives $u=\cos\dfrac{2\pi}{3}\pm i\sin\dfrac{2\pi}{3}$; then take cube roots with De Moivre (three roots for each). (b)(ii) Pair the six conjugate roots found in (a); each pair gives $x^2-2x\cos\theta+1$.",
   [("(a) 令 u", "(a) Let u", r"令 $u=x^3$，方程化为 $u^2+u+1=0$。", r"$u^2+u+1=0$."),
    ("(a) 解 u", "(a) Solve u", r"$u=\dfrac{-1\pm\sqrt3\,i}{2}=\cos\dfrac{2\pi}{3}\pm i\sin\dfrac{2\pi}{3}$（记作 $\omega,\omega^2$）。",
     r"$u=\cos\dfrac{2\pi}{3}\pm i\sin\dfrac{2\pi}{3}$."),
    ("(a) 开三次方", "(a) Cube roots", r"$x^3=\omega$：$x=\cos\dfrac{2\pi+6k\pi}{9}+i\sin\dfrac{2\pi+6k\pi}{9}$，$k=0,1,2$，即 $40^\circ,160^\circ,280^\circ$。",
     r"$x=\cos\dfrac{2\pi+6k\pi}{9}+i\sin\dfrac{2\pi+6k\pi}{9}$, giving $40^\circ,160^\circ,280^\circ$."),
    ("(a) 另一支", "(a) Second branch", r"$x^3=\omega^2$：$x=\cos\dfrac{4\pi+6k\pi}{9}+i\sin\dfrac{4\pi+6k\pi}{9}$，即 $80^\circ,200^\circ,320^\circ$。",
     r"$x^3=\omega^2$ gives $80^\circ,200^\circ,320^\circ$."),
    ("(a) 六根", "(a) Six roots", r"$\cos\dfrac{(2k+2)\pi}{9}\pm i\sin\dfrac{(2k+2)\pi}{9}$ 与 $\cos\dfrac{(2k+4)\pi}{9}\pm i\sin\dfrac{(2k+4)\pi}{9}$，$k=0,1,2$。",
     r"Six roots with angles $\dfrac{2\pi}{9},\dfrac{4\pi}{9},\dfrac{8\pi}{9}$ and their negatives."),
    ("(b)(i) 化简", "(b)(i) Simplify", r"$=x^2-x(\cos\theta+i\sin\theta+\cos\theta-i\sin\theta)+(\cos^2\theta+\sin^2\theta)=x^2-2x\cos\theta+1$。",
     r"$=x^2-2x\cos\theta+1$."),
    ("(b)(ii) 配对", "(b)(ii) Pair up", r"共轭两两配对：$\dfrac{2\pi}{9}$ 与 $-\dfrac{2\pi}{9}$（即 $\dfrac{16\pi}{9}$）、$\dfrac{4\pi}{9}$ 与 $\dfrac{14\pi}{9}$、$\dfrac{8\pi}{9}$ 与 $\dfrac{10\pi}{9}$。",
     r"Pair conjugates: $\pm\dfrac{2\pi}{9}$, $\pm\dfrac{4\pi}{9}$, $\pm\dfrac{8\pi}{9}$."),
    ("(b)(ii) 答案", "(b)(ii) Answer", r"$x^6+x^3+1=\left(x^2-2x\cos\dfrac{2\pi}{9}+1\right)\left(x^2-2x\cos\dfrac{4\pi}{9}+1\right)\left(x^2-2x\cos\dfrac{8\pi}{9}+1\right)$，其中 $\cos\dfrac{8\pi}{9}=-\cos\dfrac{\pi}{9}$。",
     r"$x^6+x^3+1=\prod_{k=1,2,4}\left(x^2-2x\cos\dfrac{2k\pi}{9}+1\right)$, with $\cos\dfrac{8\pi}{9}=-\cos\dfrac{\pi}{9}$.")],
   issue=r"原卷此题的 $x$ 指数与 (a) 的等式印刷模糊。若按「$x^7+x^5+1=0$ 且 $x=\cos\frac{2\pi}{3}\pm i\sin\frac{2\pi}{3}$」理解，(b)(ii) 不可能分解成三个二次式，与「六次、六个根」也矛盾；本站按「$x^6+x^3+1=0$、$x^3=\omega$ 或 $\omega^2$」理解，此时 (a)(b) 完全自洽。建议核对原卷。",
   issueEn=r"This item's exponents and the equality in (a) are smudged on the paper. Reading it as $x^7+x^5+1=0$ with $x=\omega$ would make (b)(ii) impossible and contradict 'degree six, six roots'; this entry uses $x^6+x^3+1=0$ with $x^3=\omega$ or $\omega^2$, under which (a) and (b) are consistent. Worth checking the paper.",
   parts=[
       {"label": "(a)", "marks": "6%",
        "en": r"Given the degree-six equation $x^6+x^3+1=0$, prove that $x^3=\cos\dfrac{2\pi}{3}\pm i\sin\dfrac{2\pi}{3}$, and solve the equation for its six roots.",
        "zh": r"已知一元六次方程式 $x^6+x^3+1=0$，证明 $x^3=\cos\dfrac{2\pi}{3}\pm i\sin\dfrac{2\pi}{3}$，并解此方程式的六个根。"},
       {"label": "(b)(i)", "marks": "1%",
        "en": r"Simplify $\left[x-(\cos\theta+i\sin\theta)\right]\left[x-(\cos\theta-i\sin\theta)\right]$.",
        "zh": r"化简 $\left[x-(\cos\theta+i\sin\theta)\right]\left[x-(\cos\theta-i\sin\theta)\right]$。"},
       {"label": "(b)(ii)", "marks": "3%",
        "en": r"Using the result in (i), factorise $x^6+x^3+1$ as a product of three quadratic expressions.",
        "zh": r"利用 (i) 的结果，分解 $x^6+x^3+1$ 为三个二次式的乘积。"},
   ])

data = {
    "paper": PAPER,
    "section": "巴生滨华中学 2026 高数 II 毕业考",
    "note": "试卷一 15 题选择题（30%，每题 2%）+ 试卷二 12 题作答题（70%）。试卷二分甲组 5 题（各 4%）、乙组 5 题（各 6%）、丙组 2 题（各 10%），三组全做。这卷没有官方答案卷，题为自行计算。",
    "questions": qs,
}

with open("data/questions-%s.json" % PAPER, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", len(qs), "questions")