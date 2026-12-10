# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chpre_lib import p2, dump

qs = []

# ---------------- 试卷二 · 甲组（必答，5 题全做，20%） ----------------

qs.append(p2(
    21, "1", 7, "p2jia", "4%", "simultaneous-equations", "联立方程组", "Simultaneous equations",
    r"Solve the simultaneous equations $\begin{cases} y=-x+3\\ xy-2y(1-y)=6\end{cases}$.",
    r"解方程组 $\begin{cases} y=-x+3\\ xy-2y(1-y)=6\end{cases}$。",
    r"第二个方程只有 $x$ 的一次项，直接把 $x=3-y$ 代进去，会得到一条关于 $y$ 的二次方程。",
    r"The second equation is linear in $x$, so substitute $x=3-y$ and it collapses to a quadratic in $y$.",
    [("消元", "Eliminate $x$",
      r"由第一式 $x=3-y$，代入第二式：$(3-y)y-2y(1-y)=6$。",
      r"From the first equation $x=3-y$; substituting into the second gives $(3-y)y-2y(1-y)=6$."),
     ("展开", "Expand",
      r"$3y-y^2-2y+2y^2=6\Rightarrow y^2+y-6=0$。",
      r"$3y-y^2-2y+2y^2=6$, i.e. $y^2+y-6=0$."),
     ("因式分解", "Factorise",
      r"$(y+3)(y-2)=0\Rightarrow y=-3$ 或 $y=2$。",
      r"$(y+3)(y-2)=0$, so $y=-3$ or $y=2$."),
     ("回代求 x", "Back-substitute",
      r"$y=2\Rightarrow x=1$；$y=-3\Rightarrow x=6$。",
      r"$y=2$ gives $x=1$; $y=-3$ gives $x=6$."),
     ("答案", "Answer",
      r"$(x,y)=(1,2)$ 或 $(6,-3)$。检验：$1\cdot2-2\cdot2\cdot(1-2)=2+4=6$ ✓；$6(-3)-2(-3)(4)=-18+24=6$ ✓。",
      r"$(x,y)=(1,2)$ or $(6,-3)$. Check: $2-4(-1)=6$ and $-18+24=6$, both correct.")],
    alt={"title": "把第二式整理成 x 的表达式",
         "titleEn": "solve the second equation for $x$",
         "body": r"$xy=6+2y-2y^2\Rightarrow x=\dfrac{6+2y-2y^2}{y}$（$y\ne0$），再与 $x=3-y$ 相等：$6+2y-2y^2=3y-y^2\Rightarrow y^2+y-6=0$。结果相同，但在 $y$ 可能为 $0$ 时要先声明 $y\ne0$，比直接代入多一个隐患。",
         "bodyEn": r"$xy=6+2y-2y^2$ gives $x=\dfrac{6+2y-2y^2}{y}$ for $y\ne0$, and equating with $x=3-y$ returns $y^2+y-6=0$. Same answer, but one has to exclude $y=0$ explicitly, which is an extra thing to remember."}
))

qs.append(p2(
    22, "2", 7, "p2jia", "4%", "trigonometric-equation", "三角方程", "Trigonometric equation",
    r"Given that $90^\circ<x<270^\circ$ and $5\cos 2x=2(1+\sin 2x)$, find all possible values of $x$.",
    r"已知 $90^\circ<x<270^\circ$，且 $5\cos 2x=2(1+\sin 2x)$，求 $x$ 的所有可能值。",
    r"把 $\cos2x$、$\sin2x$ 都换成 $\tan x$ 的有理式：$\cos2x=\dfrac{1-t^2}{1+t^2}$、$\sin2x=\dfrac{2t}{1+t^2}$，方程就变成 $t$ 的二次式。",
    r"Write $\cos2x=\dfrac{1-t^2}{1+t^2}$ and $\sin2x=\dfrac{2t}{1+t^2}$ with $t=\tan x$; the equation becomes a quadratic in $t$.",
    [("设 t=tan x", "Let $t=\tan x$",
      r"$\cos2x=\dfrac{1-t^2}{1+t^2}$，$\sin2x=\dfrac{2t}{1+t^2}$（$1+t^2\ne0$ 恒成立）。",
      r"$\cos2x=\dfrac{1-t^2}{1+t^2}$ and $\sin2x=\dfrac{2t}{1+t^2}$; the denominator $1+t^2$ never vanishes."),
     ("化成二次式", "Quadratic in $t$",
      r"$5\dfrac{1-t^2}{1+t^2}=2\left(1+\dfrac{2t}{1+t^2}\right)=\dfrac{2(1+t^2+2t)}{1+t^2}$。",
      r"$5\dfrac{1-t^2}{1+t^2}=2\left(1+\dfrac{2t}{1+t^2}\right)=\dfrac{2(1+t^2+2t)}{1+t^2}$."),
     ("整理求解", "Collect and solve",
      r"$5-5t^2=2+2t^2+4t\Rightarrow 7t^2+4t-3=0\Rightarrow t=\dfrac{-4\pm10}{14}$，即 $t=\dfrac37$ 或 $t=-1$。",
      r"$5-5t^2=2+2t^2+4t$ gives $7t^2+4t-3=0$, so $t=\dfrac{-4\pm10}{14}$, i.e. $t=\dfrac37$ or $t=-1$."),
     ("按范围取角", "Select the angles",
      r"$90^\circ<x<270^\circ$：$t=-1\Rightarrow x=135^\circ$；$t=\dfrac37\Rightarrow x=180^\circ+23.20^\circ=203^\circ12'$（$23.20^\circ$ 不在范围内，舍）。",
      r"Within $90^\circ<x<270^\circ$: $t=-1$ gives $x=135^\circ$, while $t=\dfrac37$ gives $x=180^\circ+23.20^\circ=203^\circ12'$ (the value $23.20^\circ$ itself is outside the range and is rejected)."),
     ("答案", "Answer",
      r"$x=135^\circ$ 或 $203^\circ12'$。检验 $x=135^\circ$：$5\cos270^\circ=0$，$2(1+\sin270^\circ)=2(0)=0$ ✓。",
      r"$x=135^\circ$ or $203^\circ12'$. Check $x=135^\circ$: $5\cos270^\circ=0$ and $2(1+\sin270^\circ)=0$ ✓.")],
    alt={"title": "把 5cos2x − 2sin2x 合成一条正弦",
         "titleEn": "combine into a single sine",
         "body": r"$5\cos2x-2\sin2x=2\Rightarrow\sqrt{29}\cos(2x+\alpha)=2$，$\alpha=\tan^{-1}\frac{2}{5}=21.8^\circ$，$\cos(2x+21.8^\circ)=0.3714\Rightarrow 2x+21.8^\circ=68.2^\circ$ 或 $291.8^\circ$ ……得 $x=23.2^\circ$ 或 $135^\circ$，落在范围内的仍是 $135^\circ$ 与 $203.2^\circ$。这条路的优点是无需限制 $\tan x$，缺点是 $\alpha$ 不是特殊角。",
         "bodyEn": r"$5\cos2x-2\sin2x=2$ becomes $\sqrt{29}\cos(2x+\alpha)=2$ with $\alpha=21.8^\circ$, giving $\cos(2x+21.8^\circ)=0.3714$ and hence $x=23.2^\circ$ or $135^\circ$; inside the stated range these yield $135^\circ$ and $203.2^\circ$. It avoids restricting $\tan x$, at the cost of a non-special reference angle."}
))

qs.append(p2(
    23, "3", 7, "p2jia", "4%", "combinations", "组合计数", "Counting combinations",
    r"Four students are chosen from $9$ boys and $7$ girls to form the committee for Teachers' Day.",
    r"从 $9$ 名男学生及 $7$ 名女学生中选出 $4$ 名学生组成教师节的筹主团。",
    r"(a) 全是男生：从 $9$ 个男生里挑 $4$ 个。(b)「至少 $3$ 名女生」分成恰好 $3$ 女 $1$ 男、恰好 $4$ 女两种互斥情形。",
    r"(a) All boys: choose $4$ from the $9$ boys. (b) 'At least three girls' splits into exactly $3$ girls $+1$ boy and exactly $4$ girls, two mutually exclusive cases.",
    [("(a) 全男", "(a) All boys",
      r"$\binom94=\dfrac{9\cdot8\cdot7\cdot6}{4!}=126$。",
      r"$\binom94=\dfrac{9\cdot8\cdot7\cdot6}{24}=126$."),
     ("(b) 拆分情形", "(b) Split the cases",
      r"「至少 $3$ 名女生」$=$「$3$ 女 $1$ 男」$+$「$4$ 女」，两种情形不能同时发生。",
      r"'At least three girls' means 'exactly $3$ girls and $1$ boy' or 'all $4$ girls'; the two cases cannot occur together."),
     ("(b) 分别计数", "(b) Count each",
      r"$3$ 女 $1$ 男：$\binom73\binom91=35\times9=315$；$4$ 女：$\binom74=35$。",
      r"$3$ girls and $1$ boy: $\binom73\binom91=35\times9=315$; $4$ girls: $\binom74=35$."),
     ("(b) 相加", "(b) Add",
      r"$315+35=350$。",
      r"$315+35=350$."),
     ("答案", "Answer",
      r"(a) $126$ 种；(b) $350$ 种。（若用「任意 $4$ 人减去 $0,1,2$ 名女生」：$\binom{16}{4}-\binom{9}{4}-\binom{7}{1}\binom{9}{3}-\binom{7}{2}\binom{9}{2}=1820-126-588-756=350$，可作验算。）",
      r"(a) $126$; (b) $350$. As a check, subtract the cases with $0,1,2$ girls from all choices: $\binom{16}{4}-\binom94-\binom71\binom93-\binom72\binom92=1820-126-588-756=350$.")],
    parts=[{"label": "(a)", "marks": "1%",
            "en": r"If all members of the committee are boys, how many different committees can be formed?",
            "zh": r"若团员全部都是男学生，可组成多少种不同的筹主团？"},
           {"label": "(b)", "marks": "3%",
            "en": r"If the committee contains at least $3$ girls, how many different committees can be formed?",
            "zh": r"若团员中至少 $3$ 名女学生，可组成多少种不同的筹主团？"}],
    alt={"title": "反面计数（补集法）",
         "titleEn": "count the complement",
         "body": r"全部选法 $\binom{16}{4}=1820$，减去「$0$ 女」「$1$ 女」「$2$ 女」：$1820-(126+588+756)=350$。当「至少 $3$」变成「至少 $5$」（例如选 $6$ 人）时，补集往往项数更少，值得养成习惯。",
         "bodyEn": r"All choices are $\binom{16}{4}=1820$; subtract the cases with $0$, $1$ or $2$ girls: $1820-(126+588+756)=350$. When 'at least $3$' turns into 'at least $5$' (say, choosing $6$ students), the complement usually has fewer terms — a habit worth keeping."}
))

qs.append(p2(
    24, "4", 7, "p2jia", "4%", "straight-line", "直线方程", "Equation of a straight line",
    r"Find the equation, in gradient–intercept form, of the line which passes through the point of intersection of the lines $l_1:2x+5y=0$ and $l_2:x-4y=4$ and has $y$-intercept $-3$.",
    r"求过两直线 $l_1:2x+5y=0$ 与 $l_2:x-4y=4$ 的交点，且纵截距为 $-3$ 的直线方程式（以斜截式表示）。",
    r"先联立求交点，再用「两点定斜率」：交点与 $(0,-3)$ 两点定出斜率，最后写 $y=mx-3$。",
    r"Find the intersection first, then use the two points (intersection and $(0,-3)$) to get the gradient, and finish with $y=mx-3$.",
    [("求交点", "Intersection",
      r"由 $l_2$：$x=4+4y$，代入 $l_1$：$2(4+4y)+5y=0\Rightarrow 8+13y=0\Rightarrow y=-\dfrac{8}{13}$，$x=4-\dfrac{32}{13}=\dfrac{20}{13}$。",
      r"From $l_2$, $x=4+4y$; substituting into $l_1$ gives $2(4+4y)+5y=0$, so $8+13y=0$, $y=-\dfrac{8}{13}$ and $x=4-\dfrac{32}{13}=\dfrac{20}{13}$."),
     ("用两点求斜率", "Gradient from two points",
      r"所求直线过 $\left(\dfrac{20}{13},-\dfrac{8}{13}\right)$ 与 $(0,-3)$，斜率 $m=\dfrac{-\frac{8}{13}+3}{\frac{20}{13}-0}=\dfrac{31/13}{20/13}=\dfrac{31}{20}$。",
      r"The line passes through $\left(\dfrac{20}{13},-\dfrac{8}{13}\right)$ and $(0,-3)$, so $m=\dfrac{-\frac{8}{13}+3}{\frac{20}{13}}=\dfrac{31}{20}$."),
     ("写斜截式", "Gradient–intercept form",
      r"纵截距已知为 $-3$，故 $y=\dfrac{31}{20}x-3$。",
      r"The $y$-intercept is $-3$, hence $y=\dfrac{31}{20}x-3$."),
     ("答案", "Answer",
      r"$y=\dfrac{31}{20}x-3$（即 $31x-20y-60=0$）。检验：代 $x=\frac{20}{13}$，$y=\frac{31}{20}\cdot\frac{20}{13}-3=\frac{31}{13}-\frac{39}{13}=-\frac{8}{13}$ ✓。",
      r"$y=\dfrac{31}{20}x-3$, i.e. $31x-20y-60=0$. Check: at $x=\frac{20}{13}$, $y=\frac{31}{13}-\frac{39}{13}=-\frac{8}{13}$ ✓.")],
    alt={"title": "用直线系 l₁ + λl₂ = 0",
         "titleEn": "use the pencil l₁ + λl₂ = 0",
         "body": r"设所求直线为 $2x+5y+\lambda(x-4y-4)=0$，令 $x=0$ 得 $y$ 截距 $\dfrac{4\lambda}{5-4\lambda}=-3\Rightarrow 4\lambda=-15+12\lambda\Rightarrow\lambda=\dfrac{15}{8}$，回代整理得 $31x-20y-60=0$。不需要先求交点坐标，适合「交点不必写出」的题。",
         "bodyEn": r"Write the family $2x+5y+\lambda(x-4y-4)=0$. Setting $x=0$ gives intercept $\dfrac{4\lambda}{5-4\lambda}=-3$, so $\lambda=\dfrac{15}{8}$, and simplifying returns $31x-20y-60=0$ without ever computing the intersection point."}
))

qs.append(p2(
    25, "5", 7, "p2jia", "4%", "integration-partial-fraction", "部分分式积分", "Integration by partial fractions",
    r"Prove that $\dfrac23-\dfrac{1}{x+3}=\dfrac{2x+3}{3x+9}$. Hence find $\displaystyle\int\frac{2x+3}{3x+9}\,dx$.",
    r"试证明 $\dfrac23-\dfrac{1}{x+3}=\dfrac{2x+3}{3x+9}$。据此，求 $\displaystyle\int\frac{2x+3}{3x+9}\,dx$。",
    r"通分即可证；积分时把被积函数换回「常数 $-$ 简单分式」，两项都能直接积。",
    r"Prove it by putting the left side over a common denominator; for the integral, rewrite the integrand as a constant minus a simple fraction, both of which integrate at once.",
    [("通分证明", "Common denominator",
      r"$\dfrac23-\dfrac{1}{x+3}=\dfrac{2(x+3)-3}{3(x+3)}=\dfrac{2x+3}{3x+9}$，证毕。",
      r"$\dfrac23-\dfrac{1}{x+3}=\dfrac{2(x+3)-3}{3(x+3)}=\dfrac{2x+3}{3x+9}$, as required."),
     ("换写被积函数", "Rewrite the integrand",
      r"由已证的恒等式，$\displaystyle\int\frac{2x+3}{3x+9}dx=\int\left(\frac23-\frac{1}{x+3}\right)dx$。",
      r"By the identity just proved, $\displaystyle\int\frac{2x+3}{3x+9}dx=\int\left(\frac23-\frac{1}{x+3}\right)dx$."),
     ("逐项积分", "Integrate term by term",
      r"$=\dfrac23x-\ln|x+3|+C$。",
      r"$=\dfrac23x-\ln|x+3|+C$."),
     ("说明绝对值", "Note the modulus",
      r"$\ln|x+3|$ 的绝对值不能省：$x<-3$ 时分母为负，积分仍成立。",
      r"The modulus in $\ln|x+3|$ must not be dropped: the formula stays valid when $x<-3$, where the denominator is negative."),
     ("答案", "Answer",
      r"$\displaystyle\int\frac{2x+3}{3x+9}dx=\dfrac23x-\ln|x+3|+C$。验算：求导得 $\dfrac23-\dfrac{1}{x+3}=\dfrac{2x+3}{3x+9}$ ✓。",
      r"$\displaystyle\int\frac{2x+3}{3x+9}dx=\dfrac23x-\ln|x+3|+C$. Differentiating gives $\dfrac23-\dfrac{1}{x+3}=\dfrac{2x+3}{3x+9}$ ✓.")],
    alt={"title": "直接长除法分解",
         "titleEn": "divide out directly",
         "body": r"$\dfrac{2x+3}{3x+9}$ 分子分母同次，先除：$\dfrac{2x+3}{3x+9}=\dfrac{2}{3}\cdot\dfrac{x+1.5}{x+3}=\dfrac23\left(1-\dfrac{1.5}{x+3}\right)=\dfrac23-\dfrac{1}{x+3}$。题目给的恒等式其实就是这一步的结果，考试时「据此」二字提醒你必须先用它，直接长除虽然也对，但拿不到证明分。",
         "bodyEn": r"Numerator and denominator have the same degree, so divide first: $\dfrac{2x+3}{3x+9}=\dfrac23\cdot\dfrac{x+1.5}{x+3}=\dfrac23-\dfrac{1}{x+3}$. The given identity is exactly this reduction; the word 'hence' means the marks for the proof are separate, so the division alone does not earn them."}
))

dump(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_peek", "chpre-p2a.json"), qs)