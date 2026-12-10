# -*- coding: utf-8 -*-
"""2023 美里培民 毕业考：试卷二 甲组 Q1–Q5"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from chpre_lib import p2, dump

Q = []

Q.append(p2(
    1, "1", 4, "p2jia", "4%", "quadratic-discriminant", "直线与抛物线不相交", "Line missing a parabola",
    r"If the line $x+y=2$ does not intersect the parabola $y=x^2+kx+3$, find the range of $k$.",
    r"若直线 $x+y=2$ 与抛物线 $y=x^2+kx+3$ 不相交，求 $k$ 的范围。",
    r"不相交 $=$ 联立后的一元二次方程无实根，即判别式 $<0$；把 $y=2-x$ 代进抛物线。",
    r"'No intersection' means the resulting quadratic has no real root, i.e. its discriminant is $<0$; substitute $y=2-x$ into the parabola.",
    [
        ("消去 y", "Eliminate y",
         r"由 $x+y=2$ 得 $y=2-x$，代入 $y=x^2+kx+3$：$2-x=x^2+kx+3$，即 $x^2+(k+1)x+1=0$。",
         r"From $x+y=2$, $y=2-x$; substituting into $y=x^2+kx+3$ gives $2-x=x^2+kx+3$, i.e. $x^2+(k+1)x+1=0$."),
        ("无实根的条件", "No real root",
         r"不相交 $\iff$ 该方程无实根 $\iff$ 判别式 $\Delta=(k+1)^2-4<0$。",
         r"No intersection $\iff$ no real root $\iff$ discriminant $\Delta=(k+1)^2-4<0$."),
        ("解不等式", "Solve",
         r"$(k+1)^2<4\Rightarrow-2<k+1<2\Rightarrow-3<k<1$。",
         r"$(k+1)^2<4$ gives $-2<k+1<2$, hence $-3<k<1$."),
        ("答案", "Answer",
         r"$-3<k<1$。验算 $k=0$：$x^2+x+1=0$ 的 $\Delta=1-4=-3<0$，确实无交点。",
         r"$-3<k<1$. Check with $k=0$: $x^2+x+1=0$ has $\Delta=1-4=-3<0$, so there is indeed no intersection."),
    ],
))

Q.append(p2(
    2, "2", 4, "p2jia", "4%", "three-d-geometry", "立体几何（夹角）", "Angles in a cuboid",
    r"Figure 1 shows a cuboid in which $T$ is a point on $PQ$. Given $PT=2\text{ cm}$, $TQ=3\text{ cm}$, $QR=3\text{ cm}$ and $CR=4\text{ cm}$,",
    r"图 1 所示为一长方体，$T$ 为 $PQ$ 上的一点。已知 $PT=2\text{ cm}$，$TQ=3\text{ cm}$，$QR=3\text{ cm}$，$CR=4\text{ cm}$，",
    r"建立坐标系：以 $P$ 为原点，$PQ$ 为 $x$ 轴、$PS$ 为 $y$ 轴、$PA$ 为 $z$ 轴。则 $P(0,0,0)$、$Q(5,0,0)$、$R(5,3,0)$、$S(0,3,0)$、$D(0,3,4)$、$C(5,3,4)$、$T(2,0,0)$。",
    r"Set up coordinates: take $P$ as origin, $PQ$ as the $x$-axis, $PS$ as the $y$-axis and $PA$ as the $z$-axis. Then $P(0,0,0)$, $Q(5,0,0)$, $R(5,3,0)$, $S(0,3,0)$, $D(0,3,4)$, $C(5,3,4)$ and $T(2,0,0)$.",
    [
        ("建系", "Coordinates",
         r"$PQ=PT+TQ=5$，$QR=3$，$CR=4$，取 $P(0,0,0)$、$Q(5,0,0)$、$R(5,3,0)$、$S(0,3,0)$、$A(0,0,4)$、$B(5,0,4)$、$C(5,3,4)$、$D(0,3,4)$、$T(2,0,0)$。",
         r"$PQ=PT+TQ=5$, $QR=3$, $CR=4$; take $P(0,0,0)$, $Q(5,0,0)$, $R(5,3,0)$, $S(0,3,0)$, $A(0,0,4)$, $B(5,0,4)$, $C(5,3,4)$, $D(0,3,4)$, $T(2,0,0)$."),
        ("(a) 方向向量与法向量", "(a) Direction and normal",
         r"$\overrightarrow{DT}=(2,-3,-4)$，$|DT|=\sqrt{4+9+16}=\sqrt{29}$；平面 $PQRS$ 即 $z=0$，法向量 $\vec n=(0,0,1)$。",
         r"$\overrightarrow{DT}=(2,-3,-4)$ with $|DT|=\sqrt{4+9+16}=\sqrt{29}$; the plane $PQRS$ is $z=0$ with normal $\vec n=(0,0,1)$."),
        ("(a) 线面角", "(a) Angle with the plane",
         r"$\sin\theta=\dfrac{|\overrightarrow{DT}\cdot\vec n|}{|DT|\,|\vec n|}=\dfrac{4}{\sqrt{29}}$，$\theta=47.97^\circ$。",
         r"$\sin\theta=\dfrac{|\overrightarrow{DT}\cdot\vec n|}{|DT|\,|\vec n|}=\dfrac{4}{\sqrt{29}}$, so $\theta=47.97^\circ$."),
        ("(b) 两个平面的法向量", "(b) Normals of the two planes",
         r"平面 $CDSR$：$y=3$，法向量 $\vec n_1=(0,1,0)$。平面 $TDC$：$\overrightarrow{DC}=(5,0,0)$、$\overrightarrow{DT}=(2,-3,-4)$，$\vec n_2=\overrightarrow{DC}\times\overrightarrow{DT}=(0,20,-15)\parallel(0,4,-3)$，$|\vec n_2|=5$。",
         r"Plane $CDSR$ is $y=3$ with normal $\vec n_1=(0,1,0)$. For plane $TDC$, $\overrightarrow{DC}=(5,0,0)$ and $\overrightarrow{DT}=(2,-3,-4)$ give $\vec n_2=\overrightarrow{DC}\times\overrightarrow{DT}=(0,20,-15)\parallel(0,4,-3)$ with $|\vec n_2|=5$."),
        ("(b) 面面角", "(b) Angle between the planes",
         r"$\cos\varphi=\dfrac{|\vec n_1\cdot\vec n_2|}{|\vec n_1||\vec n_2|}=\dfrac{4}{5}$，$\varphi=36.87^\circ$。",
         r"$\cos\varphi=\dfrac{|\vec n_1\cdot\vec n_2|}{|\vec n_1||\vec n_2|}=\dfrac{4}{5}$, so $\varphi=36.87^\circ$."),
        ("答案", "Answer",
         r"(a) $47.97^\circ$；(b) $36.87^\circ$。",
         r"(a) $47.97^\circ$; (b) $36.87^\circ$."),
    ],
    parts=[
        dict(label="(a)", marks="2%",
             en=r"find the angle between the line $DT$ and the plane $PQRS$;",
             zh=r"求直线 $DT$ 与平面 $PQRS$ 所成的角；"),
        dict(label="(b)", marks="2%",
             en=r"find the angle between the plane $TDC$ and the plane $CDSR$.",
             zh=r"求平面 $TDC$ 与平面 $CDSR$ 所成的角。"),
    ],
    figure=dict(src="fig-p2j2-1.svg", caption="Figure 1: the cuboid with $T$ on $PQ$",
                captionZh="图 1：长方体，$T$ 在 $PQ$ 上"),
    alt=dict(title="线面角的三角函数别放错", titleEn="keep sine and cosine in the right place",
             body=r"线面角用 $|$方向向量 $\cdot$ 法向量$|$ 除以模长得的是 $\sin\theta$；面面角用两个法向量的夹角余弦。$T$ 的坐标是 $(2,0,0)$ 而不是 $(0,2,0)$ —— 先想清楚哪条轴是 $x$。",
             bodyEn=r"For a line-plane angle the ratio $|$direction $\cdot$ normal$|/($moduli$)$ gives $\sin\theta$; for two planes you take the cosine between their normals. Note $T$ is $(2,0,0)$, not $(0,2,0)$ — fix the axes first."),
))

Q.append(p2(
    3, "3", 4, "p2jia", "4%", "probability-combination", "组合概率", "Probability by counting",
    r"Among the $192$ Form 4 students of a school, $64$ are science students. If three students are chosen at random from these $192$ students as Form 4 representatives, find the probability that all three are science students.",
    r"某校 $192$ 名高一学生中，有 $64$ 人是理科生。若从这 $192$ 名学生中任意挑出三人当高一的学生代表，求三位代表都是理科生的概率。",
    r"「任意挑三人」是不放回、不计顺序 $\Rightarrow$ 用组合数：分母 $\binom{192}{3}$，分子 $\binom{64}{3}$。",
    r"Choosing three at random is without replacement and order does not matter, so use combinations: $\binom{64}{3}$ over $\binom{192}{3}$.",
    [
        ("分子", "Numerator",
         r"从 $64$ 名理科生挑 $3$ 人：$\dbinom{64}{3}=\dfrac{64\cdot63\cdot62}{6}=41664$。",
         r"Choose $3$ of the $64$ science students: $\dbinom{64}{3}=\dfrac{64\cdot63\cdot62}{6}=41664$."),
        ("分母", "Denominator",
         r"从 $192$ 人挑 $3$ 人：$\dbinom{192}{3}=\dfrac{192\cdot191\cdot190}{6}=1161280$。",
         r"Choose $3$ of the $192$ students: $\dbinom{192}{3}=\dfrac{192\cdot191\cdot190}{6}=1161280$."),
        ("相除", "Divide",
         r"$P=\dfrac{41664}{1161280}=\dfrac{651}{18145}\approx0.0359$。",
         r"$P=\dfrac{41664}{1161280}=\dfrac{651}{18145}\approx0.0359$."),
        ("答案", "Answer",
         r"概率约为 $0.036$（即 $3.59\%$）。若改用「逐个抽」的乘法：$\dfrac{64}{192}\cdot\dfrac{63}{191}\cdot\dfrac{62}{190}$，结果完全相同，可作验算。",
         r"The probability is about $0.036$ (i.e. $3.59\%$). Multiplying successively, $\dfrac{64}{192}\cdot\dfrac{63}{191}\cdot\dfrac{62}{190}$, gives the same value — a useful check."),
    ],
))

Q.append(p2(
    4, "4", 4, "p2jia", "4%", "circle-equation", "圆的方程（圆心在 y 轴）", "Circle with centre on the y-axis",
    r"Find the equation of the circle passing through $P(-1,4)$ and $Q(3,2)$ whose centre lies on the $y$-axis.",
    r"求经过两点 $P(-1,4)$ 及 $Q(3,2)$，且圆心在 $y$ 轴上的圆的方程式。",
    r"圆心在 $y$ 轴上 $\Rightarrow$ 设圆心 $(0,k)$；再用 $|CP|=|CQ|$ 列一个方程解出 $k$。",
    r"Centre on the $y$-axis means $C(0,k)$; then $|CP|=|CQ|$ gives one equation for $k$.",
    [
        ("设圆心", "Set the centre",
         r"设圆心 $C(0,k)$，半径 $r$。",
         r"Let the centre be $C(0,k)$ with radius $r$."),
        ("两点等距", "Equal distances",
         r"$|CP|^2=(-1)^2+(4-k)^2=1+(4-k)^2$，$|CQ|^2=3^2+(2-k)^2=9+(2-k)^2$。",
         r"$|CP|^2=(-1)^2+(4-k)^2=1+(4-k)^2$ and $|CQ|^2=3^2+(2-k)^2=9+(2-k)^2$."),
        ("解 k", "Solve for k",
         r"$1+16-8k+k^2=9+4-4k+k^2\Rightarrow17-8k=13-4k\Rightarrow4=4k\Rightarrow k=1$，故 $r^2=1+9=10$。",
         r"$1+16-8k+k^2=9+4-4k+k^2$ gives $17-8k=13-4k$, so $4=4k$, $k=1$ and $r^2=1+9=10$."),
        ("答案", "Answer",
         r"$x^2+(y-1)^2=10$，即 $x^2+y^2-2y-9=0$。验算：$P$、$Q$ 代入都成立。",
         r"$x^2+(y-1)^2=10$, i.e. $x^2+y^2-2y-9=0$. Both $P$ and $Q$ satisfy it."),
    ],
))

Q.append(p2(
    5, "5", 4, "p2jia", "4%", "stationary-points", "极值条件求系数", "Stationary points to find coefficients",
    r"Given that the function $f(x)=x^4+2x^3+ax^2-bx+1$ has stationary points at $x=1$ and $x=-2$, find $a$ and $b$.",
    r"已知函数 $f(x)=x^4+2x^3+ax^2-bx+1$ 在 $x=1$ 及 $x=-2$ 有极值，求 $a$ 与 $b$ 的值。",
    r"「有极值」处 $f'(x)=0$：把 $x=1$ 与 $x=-2$ 分别代入 $f'$ 得两条一次方程，联立解 $a,b$。",
    r"At an extremum $f'(x)=0$; substituting $x=1$ and $x=-2$ into $f'$ gives two linear equations in $a$ and $b$.",
    [
        ("求导", "Differentiate",
         r"$f'(x)=4x^3+6x^2+2ax-b$。",
         r"$f'(x)=4x^3+6x^2+2ax-b$."),
        ("代 x = 1", "Put x = 1",
         r"$f'(1)=4+6+2a-b=0\Rightarrow2a-b=-10$ … ①",
         r"$f'(1)=4+6+2a-b=0$ gives $2a-b=-10$ … ①"),
        ("代 x = -2", "Put x = -2",
         r"$f'(-2)=-32+24-4a-b=0\Rightarrow-4a-b=8$ … ②",
         r"$f'(-2)=-32+24-4a-b=0$ gives $-4a-b=8$ … ②"),
        ("联立", "Solve the system",
         r"①$-$②：$6a=-18\Rightarrow a=-3$；代回 ①：$-6-b=-10\Rightarrow b=4$。",
         r"①$-$② gives $6a=-18$, so $a=-3$; back in ①, $-6-b=-10$ gives $b=4$."),
        ("答案", "Answer",
         r"$a=-3$，$b=4$。此时 $f'(x)=4x^3+6x^2-6x-4$ 在 $x=1$ 与 $x=-2$ 确实为 $0$，可再验 $f''$ 符号确认是极值。",
         r"$a=-3$, $b=4$. Then $f'(x)=4x^3+6x^2-6x-4$ does vanish at $x=1$ and $x=-2$; check the sign of $f''$ to confirm they are extrema."),
    ],
))

dump(r"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\pm-p2a.json", Q)