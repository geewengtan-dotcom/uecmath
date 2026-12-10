# -*- coding: utf-8 -*-
"""生成 data/questions-2024-peihua-I.json（2024 利丰港培华独中 高级数学 I 毕业考）"""
import json, os

QS = []


def m(no, page, topic, tzh, ten, zh, en, opts, ans, hint, hintEn, sol, table=None):
    o = []
    for x in opts:
        if isinstance(x, tuple):
            o.append({"zh": x[0], "en": x[1]})
        else:
            o.append({"zh": x, "en": x})
    s = [{"label": a[0], "labelEn": a[1], "text": a[2], "textEn": a[3]} for a in sol]
    q = {"no": no, "label": str(no), "page": page, "marks": "2%", "topic": topic,
         "topicZh": tzh, "topicEn": ten, "zh": zh, "en": en, "options": o,
         "answer": ans - 1, "status": "checked", "hint": hint, "hintEn": hintEn,
         "solution": s}
    if table:
        q["table"] = table
    QS.append(q)


def q2(no, label, page, section, marks, topic, tzh, ten, zh, en, hint, hintEn, sol,
       parts=None, figure=None, issue=None, issueEn=None):
    s = [{"label": a[0], "labelEn": a[1], "text": a[2], "textEn": a[3]} for a in sol]
    ps = [{"label": p[0], "marks": p[1], "zh": p[2], "en": p[3]} for p in (parts or [])]
    q = {"no": no, "label": label, "page": page, "section": section, "marks": marks,
         "topic": topic, "topicZh": tzh, "topicEn": ten, "zh": zh, "en": en,
         "hint": hint, "hintEn": hintEn, "solution": s, "status": "checked"}
    if ps:
        q["parts"] = ps
    if figure:
        q["figure"] = figure
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    QS.append(q)


# ===================== 试卷一（20 题，每题 2%，共 40%） =====================
m(1, 2, "quadratic-roots", "根与系数的关系", "Sum and product of roots",
  r"已知 $\alpha$ 和 $\beta$ 是一元二次方程式 $3x^{2}+5x=10$ 的两根，且 $k\alpha^{4}\beta+k\alpha\beta^{4}=\dfrac{250}{81}$，则 $k=(\quad)$。",
  r"If $\alpha$ and $\beta$ are the roots of $3x^{2}+5x=10$ and $k\alpha^{4}\beta+k\alpha\beta^{4}=\dfrac{250}{81}$, then $k=(\quad)$.",
  [("$\\dfrac{1}{23}$", "$\\dfrac{1}{23}$"), ("$\\dfrac{2}{23}$", "$\\dfrac{2}{23}$"),
   ("$\\dfrac{3}{23}$", "$\\dfrac{3}{23}$"), ("$\\dfrac{4}{23}$", "$\\dfrac{4}{23}$")], 1,
  r"先把 $k\alpha^{4}\beta+k\alpha\beta^{4}$ 提出 $k\alpha\beta$，再用 $\alpha^{3}+\beta^{3}=(\alpha+\beta)^{3}-3\alpha\beta(\alpha+\beta)$。",
  r"Take out the factor $k\alpha\beta$ first, then use $\alpha^{3}+\beta^{3}=(\alpha+\beta)^{3}-3\alpha\beta(\alpha+\beta)$.",
  [("根与系数", "Sum and product",
    r"$3x^{2}+5x-10=0$，故 $\alpha+\beta=-\dfrac53$，$\alpha\beta=-\dfrac{10}{3}$。",
    r"From $3x^{2}+5x-10=0$, $\alpha+\beta=-\dfrac53$ and $\alpha\beta=-\dfrac{10}{3}$."),
   ("求 k", "Find $k$",
    r"$\alpha^{3}+\beta^{3}=-\dfrac{125}{27}-3\left(-\dfrac{10}{3}\right)\left(-\dfrac53\right)=-\dfrac{575}{27}$，于是 $k\left(-\dfrac{10}{3}\right)\left(-\dfrac{575}{27}\right)=\dfrac{250}{81}$，得 $k=\dfrac{1}{23}$。",
    r"$\alpha^{3}+\beta^{3}=-\dfrac{125}{27}-3\left(-\dfrac{10}{3}\right)\left(-\dfrac53\right)=-\dfrac{575}{27}$, so $k\left(-\dfrac{10}{3}\right)\left(-\dfrac{575}{27}\right)=\dfrac{250}{81}$, giving $k=\dfrac{1}{23}$.")])

m(2, 2, "integration", "定积分", "Definite integrals",
  r"$\displaystyle\int_{1}^{4}\dfrac{6x\sqrt{x}+3x+2}{\sqrt{x}}\,dx=(\quad)$。",
  r"$\displaystyle\int_{1}^{4}\dfrac{6x\sqrt{x}+3x+2}{\sqrt{x}}\,dx=(\quad)$.",
  ["$54$", "$63$", "$72$", "$81$"], 2,
  r"把分子逐项除以 $\sqrt{x}$：$6x\sqrt{x}\div\sqrt{x}=6x$，$3x\div\sqrt{x}=3\sqrt{x}$，$2\div\sqrt{x}=2x^{-1/2}$。",
  r"Divide each term by $\sqrt{x}$: $6x\sqrt{x}\div\sqrt{x}=6x$, $3x\div\sqrt{x}=3\sqrt{x}$ and $2\div\sqrt{x}=2x^{-1/2}$.",
  [("化简", "Simplify",
    r"被积式 $=6x+3x^{1/2}+2x^{-1/2}$。",
    r"The integrand is $6x+3x^{1/2}+2x^{-1/2}$."),
   ("积分", "Integrate",
    r"$\left[3x^{2}+2x^{3/2}+4x^{1/2}\right]_{1}^{4}=(48+16+8)-(3+2+4)=63$。",
    r"$\left[3x^{2}+2x^{3/2}+4x^{1/2}\right]_{1}^{4}=(48+16+8)-(3+2+4)=63$.")])

m(3, 2, "area-between-curves", "曲线与坐标轴围成的面积", "Area bounded by a curve",
  r"由曲线 $x=10+3y-y^{2}$ 和 $y$ 轴围起来的面积为（　）。",
  r"The area enclosed by the curve $x=10+3y-y^{2}$ and the $y$-axis is ( ).",
  [("$57\\dfrac56$ 平方单位", "$57\\dfrac56$ square units"),
   ("$57\\dfrac23$ 平方单位", "$57\\dfrac23$ square units"),
   ("$57\\dfrac13$ 平方单位", "$57\\dfrac13$ square units"),
   ("$57\\dfrac16$ 平方单位", "$57\\dfrac16$ square units")], 4,
  r"令 $x=0$ 求曲线与 $y$ 轴的交点，再对 $y$ 积分。",
  r"Set $x=0$ to find where the curve meets the $y$-axis, then integrate with respect to $y$.",
  [("交点", "Intercepts",
    r"$10+3y-y^{2}=0\Rightarrow y=-2$ 或 $y=5$。",
    r"$10+3y-y^{2}=0\Rightarrow y=-2$ or $y=5$."),
   ("积分", "Integrate",
    r"$\displaystyle\int_{-2}^{5}(10+3y-y^{2})\,dy=\left[10y+\dfrac{3y^{2}}{2}-\dfrac{y^{3}}{3}\right]_{-2}^{5}=57\dfrac16$。",
    r"$\displaystyle\int_{-2}^{5}(10+3y-y^{2})\,dy=\left[10y+\dfrac{3y^{2}}{2}-\dfrac{y^{3}}{3}\right]_{-2}^{5}=57\dfrac16$.")])

m(4, 2, "differentiation", "二阶导数", "Second derivative",
  r"已知 $y=(\sin 2x+\cos 2x)^{2}$，则 $\dfrac{d^{2}y}{dx^{2}}=(\quad)$。",
  r"Given $y=(\sin 2x+\cos 2x)^{2}$, $\dfrac{d^{2}y}{dx^{2}}=(\quad)$.",
  [("$-16\sin 4x$", "$-16\sin 4x$"), ("$-16\cos 4x$", "$-16\cos 4x$"),
   ("$-8\sin 4x$", "$-8\sin 4x$"), ("$-8\cos 4x$", "$-8\cos 4x$")], 1,
  r"先展开：$(\sin 2x+\cos 2x)^{2}=1+2\sin 2x\cos 2x=1+\sin 4x$。",
  r"Expand first: $(\sin 2x+\cos 2x)^{2}=1+2\sin 2x\cos 2x=1+\sin 4x$.",
  [("化简", "Simplify",
    r"$y=1+\sin 4x$。",
    r"$y=1+\sin 4x$."),
   ("两次求导", "Differentiate twice",
    r"$y'=4\cos 4x$，$y''=-16\sin 4x$。",
    r"$y'=4\cos 4x$ and $y''=-16\sin 4x$.")])

m(5, 2, "limits", "极限", "Limits",
  r"$\displaystyle\lim_{x\to 2}\dfrac{2x^{3}-16}{3x-6}=(\quad)$。",
  r"$\displaystyle\lim_{x\to 2}\dfrac{2x^{3}-16}{3x-6}=(\quad)$.",
  ["$4$", "$5$", "$8$", "$10$"], 3,
  r"代入 $x=2$ 得 $\dfrac00$，用洛必达法则或约去公因子 $(x-2)$。",
  r"Substituting $x=2$ gives $\dfrac00$; use L'Hôpital's rule or cancel the factor $(x-2)$.",
  [("洛必达", "L'Hôpital",
    r"$\displaystyle\lim_{x\to 2}\dfrac{6x^{2}}{3}=2(4)=8$。",
    r"$\displaystyle\lim_{x\to 2}\dfrac{6x^{2}}{3}=2(4)=8$.")])

m(6, 2, "algebraic-manipulation", "根式代数", "Radical algebra",
  r"已知 $\sqrt{x}+\dfrac{1}{\sqrt{x}}=8$，则 $x^{3/2}+x^{-3/2}=(\quad)$。",
  r"Given $\sqrt{x}+\dfrac{1}{\sqrt{x}}=8$, then $x^{3/2}+x^{-3/2}=(\quad)$.",
  ["$288$", "$388$", "$488$", "$588$"], 3,
  r"令 $u=\sqrt{x}$，则 $u+u^{-1}=8$，所求为 $u^{3}+u^{-3}$，用 $a^{3}+b^{3}=(a+b)^{3}-3ab(a+b)$。",
  r"Put $u=\sqrt{x}$, so $u+u^{-1}=8$ and the target is $u^{3}+u^{-3}$; use $a^{3}+b^{3}=(a+b)^{3}-3ab(a+b)$.",
  [("立方公式", "Cube identity",
    r"$u^{3}+u^{-3}=(u+u^{-1})^{3}-3(u+u^{-1})=512-24=488$。",
    r"$u^{3}+u^{-3}=(u+u^{-1})^{3}-3(u+u^{-1})=512-24=488$.")])

m(7, 2, "optimisation", "极小值", "Minimum value",
  r"如果 $x-y=9$，则 $x^{2}y$ 的极小值是（　）。",
  r"If $x-y=9$, the minimum value of $x^{2}y$ is ( ).",
  ["$-132$", "$-124$", "$-116$", "$-108$"], 4,
  r"由 $x=y+9$ 把 $x^{2}y$ 化成 $y$ 的函数，求导后令其为零。",
  r"Use $x=y+9$ to write $x^{2}y$ as a function of $y$, then set the derivative to zero.",
  [("求驻点", "Stationary point",
    r"$f(y)=(y+9)^{2}y=y^{3}+18y^{2}+81y$，$f'(y)=3y^{2}+36y+81=3(y+3)(y+9)$，$y=-3$ 或 $-9$。",
    r"$f(y)=(y+9)^{2}y=y^{3}+18y^{2}+81y$, $f'(y)=3y^{2}+36y+81=3(y+3)(y+9)$, so $y=-3$ or $y=-9$."),
   ("判断极小", "Identify the minimum",
    r"$y=-3$ 时 $x=6$，$x^{2}y=36(-3)=-108$；$y=-9$ 时 $x=0$，值为 $0$，故极小值为 $-108$。",
    r"At $y=-3$, $x=6$ and $x^{2}y=36(-3)=-108$; at $y=-9$, $x=0$ and the value is $0$. Hence the minimum is $-108$.")])

m(8, 2, "permutations", "排列与不相邻", "Permutations with no adjacent items",
  r"将「BLUETOOTH」全排列，所有元音都不相邻的排列数为（　）。",
  r"The letters of BLUETOOTH are arranged so that no two vowels are adjacent. The number of such arrangements is ( ).",
  ["$5400$", "$10800$", "$21600$", "$43200$"], 2,
  r"先排 5 个辅音（B、L、T、T、H），再在 6 个空隙中选 4 个放元音（U、E、O、O）。",
  r"Arrange the five consonants (B, L, T, T, H) first, then choose 4 of the 6 gaps for the vowels (U, E, O, O).",
  [("辅音", "Consonants",
    r"$\dfrac{5!}{2!}=60$ 种，形成 6 个空隙。",
    r"$\dfrac{5!}{2!}=60$ arrangements, giving 6 gaps."),
   ("元音", "Vowels",
    r"$\binom{6}{4}\times\dfrac{4!}{2!}=15\times12=180$，共 $60\times180=10800$。",
    r"$\binom{6}{4}\times\dfrac{4!}{2!}=15\times12=180$, so the total is $60\times180=10800$.")])

m(9, 2, "section-formula", "分点公式", "Division of a line segment",
  r"点 $A$ 的坐标 $(-3,-5)$，点 $B$ 在直线 $y=x-5$ 上。如果 $P(12,2k-3)$ 外分 $AB$ 成 $5:2$，则 $k=(\quad)$。",
  r"Point $A$ is $(-3,-5)$ and point $B$ lies on the line $y=x-5$. If $P(12,2k-3)$ divides $AB$ externally in the ratio $5:2$, then $k=(\quad)$.",
  ["$2$", "$3$", "$4$", "$5$"], 3,
  r"外分公式 $P=\dfrac{5B-2A}{3}$，先由 $x$ 坐标求 $B$，再用 $y$ 坐标求 $k$。",
  r"External division gives $P=\dfrac{5B-2A}{3}$; find $B$ from the $x$-coordinate, then $k$ from the $y$-coordinate.",
  [("求 B", "Find $B$",
    r"设 $B=(t,t-5)$，$\dfrac{5t-2(-3)}{3}=12\Rightarrow t=6$，故 $B=(6,1)$。",
    r"Let $B=(t,t-5)$; $\dfrac{5t-2(-3)}{3}=12\Rightarrow t=6$, so $B=(6,1)$."),
   ("求 k", "Find $k$",
    r"$\dfrac{5(1)-2(-5)}{3}=5=2k-3\Rightarrow k=4$。",
    r"$\dfrac{5(1)-2(-5)}{3}=5=2k-3\Rightarrow k=4$.")])

m(10, 2, "binomial-theorem", "二项式定理", "Binomial theorem",
  r"$(x^{2}-\dfrac{1}{2x^{7}})^{9}$ 展开式中的常数项是（　）。",
  r"The constant term in the expansion of $(x^{2}-\dfrac{1}{2x^{7}})^{9}$ is ( ).",
  ["$14$", "$12$", "$10$", "$9$"], 4,
  r"第 $r+1$ 项为 $\binom{9}{r}(x^{2})^{9-r}\left(-\dfrac{1}{2x^{7}}\right)^{r}$，令 $x$ 的指数为 $0$。",
  r"The $(r+1)$-th term is $\binom{9}{r}(x^{2})^{9-r}\left(-\dfrac{1}{2x^{7}}\right)^{r}$; set the index of $x$ to $0$.",
  [("定 r", "Find $r$",
    r"指数 $18-2r-7r=0\Rightarrow r=2$。",
    r"The index is $18-2r-7r=0$, so $r=2$."),
   ("常数项", "Constant term",
    r"$\binom{9}{2}\left(-\dfrac12\right)^{2}=36\times\dfrac14=9$。",
    r"$\binom{9}{2}\left(-\dfrac12\right)^{2}=36\times\dfrac14=9$.")])

m(11, 2, "trigonometry", "三角恒等式", "Trigonometric identities",
  r"已知 $\sin A=\dfrac35$，$\cos B=-\dfrac{15}{17}$，且 $A$ 和 $B$ 在同一象限，不用计算机，则 $\sin(2A-B)=(\quad)$。",
  r"Given $\sin A=\dfrac35$ and $\cos B=-\dfrac{15}{17}$, where $A$ and $B$ are in the same quadrant, find $\sin(2A-B)$ without a calculator.",
  [("$\\dfrac{302}{425}$", "$\\dfrac{302}{425}$"), ("$\\dfrac{303}{425}$", "$\\dfrac{303}{425}$"),
   ("$\\dfrac{304}{425}$", "$\\dfrac{304}{425}$"), ("$\\dfrac{305}{425}$", "$\\dfrac{305}{425}$")], 3,
  r"同象限且 $\sin A>0$、$\cos B<0$，所以都在第二象限，先求 $\cos A$ 与 $\sin B$，再用 $\sin(2A-B)=\sin 2A\cos B-\cos 2A\sin B$。",
  r"Both angles are in the second quadrant ( $\sin A>0$, $\cos B<0$ ). Find $\cos A$ and $\sin B$, then use $\sin(2A-B)=\sin 2A\cos B-\cos 2A\sin B$.",
  [("同角关系", "Related values",
    r"$\cos A=-\dfrac45$，$\sin B=\dfrac{8}{17}$。",
    r"$\cos A=-\dfrac45$ and $\sin B=\dfrac{8}{17}$."),
   ("代入", "Substitute",
    r"$\sin 2A=2\left(\dfrac35\right)\left(-\dfrac45\right)=-\dfrac{24}{25}$，$\cos 2A=\dfrac{9}{25}-\dfrac{16}{25}=-\dfrac{7}{25}$；$\sin(2A-B)=\left(-\dfrac{24}{25}\right)\left(-\dfrac{15}{17}\right)-\left(-\dfrac{7}{25}\right)\left(\dfrac{8}{17}\right)=\dfrac{360+56}{425}=\dfrac{304}{425}$。",
    r"$\sin 2A=-\dfrac{24}{25}$ and $\cos 2A=-\dfrac{7}{25}$, so $\sin(2A-B)=\left(-\dfrac{24}{25}\right)\left(-\dfrac{15}{17}\right)-\left(-\dfrac{7}{25}\right)\left(\dfrac{8}{17}\right)=\dfrac{304}{425}$.")])

m(12, 2, "determinants", "行列式与导数", "Determinants and derivatives",
  r"已知 $\begin{vmatrix}-3&0&2a+1\\ 8&4&-2\\ 5&9&16\end{vmatrix}=118$，$f(x)=\sqrt{8x+1}$，则 $f'(a)=(\quad)$。",
  r"Given $\begin{vmatrix}-3&0&2a+1\\ 8&4&-2\\ 5&9&16\end{vmatrix}=118$ and $f(x)=\sqrt{8x+1}$, then $f'(a)=(\quad)$.",
  [("$\\dfrac45$", "$\\dfrac45$"), ("$\\dfrac35$", "$\\dfrac35$"),
   ("$\\dfrac25$", "$\\dfrac25$"), ("$\\dfrac15$", "$\\dfrac15$")], 1,
  r"先按第一行展开行列式求 $a$，再求 $f'(x)$。",
  r"Expand the determinant along the first row to get $a$, then differentiate $f(x)$.",
  [("展开行列式", "Expand",
    r"$-3(64+18)+0+(2a+1)(72-20)=-246+52(2a+1)=104a-194=118\Rightarrow a=3$。",
    r"$-3(64+18)+(2a+1)(72-20)=-246+52(2a+1)=104a-194=118\Rightarrow a=3$."),
   ("求导数", "Differentiate",
    r"$f'(x)=\dfrac{4}{\sqrt{8x+1}}$，$f'(3)=\dfrac{4}{5}$。",
    r"$f'(x)=\dfrac{4}{\sqrt{8x+1}}$, so $f'(3)=\dfrac{4}{5}$.")])

m(13, 2, "tangents", "切线的斜率", "Slope of a tangent",
  r"已知曲线 $y=(4x-5)^{4}$ 在点 $A$ 处的斜率为 $4$，则点 $A$ 的坐标为（　）。",
  r"The curve $y=(4x-5)^{4}$ has a tangent of slope $4$ at the point $A$. The coordinates of $A$ are ( ).",
  [("$(1,1)$", "$(1,1)$"), ("$(\\dfrac98,\\dfrac{1}{16})$", "$(\\dfrac98,\\dfrac{1}{16})$"),
   ("$(\\dfrac{11}{8},\\dfrac14)$", "$(\\dfrac{11}{8},\\dfrac14)$"),
   ("$(\\dfrac{19}{16},\\dfrac{1}{256})$", "$(\\dfrac{19}{16},\\dfrac{1}{256})$")], 2,
  r"求 $y'$，再逐一代入各选项检查斜率与点的坐标是否同时符合。",
  r"Differentiate and test each option to see which point and slope fit together.",
  [("求导", "Differentiate",
    r"$y'=16(4x-5)^{3}$。若 $4x-5=\pm\dfrac12$，则 $y'=\pm2$；若 $4x-5=\pm1$，则 $y'=\pm16$，都得不到 $4$。",
    r"$y'=16(4x-5)^{3}$. If $4x-5=\pm\dfrac12$ then $y'=\pm2$; if $4x-5=\pm1$ then $y'=\pm16$; neither gives $4$."),
   ("核对选项", "Check the options",
    r"$(1,1)$：$y'=-16$；$\left(\dfrac98,\dfrac{1}{16}\right)$：$y'=-2$；$\left(\dfrac{11}{8},\dfrac14\right)$：$y$ 应为 $\dfrac{1}{16}$；$\left(\dfrac{19}{16},\dfrac{1}{256}\right)$：$y'=-\dfrac14$。四选项中只有 $\left(\dfrac98,\dfrac{1}{16}\right)$ 的坐标符合曲线方程，故取它。",
    r"$(1,1)$: $y'=-16$; $\left(\dfrac98,\dfrac{1}{16}\right)$: $y'=-2$; $\left(\dfrac{11}{8},\dfrac14\right)$: $y$ should be $\dfrac{1}{16}$; $\left(\dfrac{19}{16},\dfrac{1}{256}\right)$: $y'=-\dfrac14$. Only $\left(\dfrac98,\dfrac{1}{16}\right)$ lies on the curve, so it is the answer.")],
  )

m(14, 2, "inverse-functions", "反函数与复合函数", "Inverse and composite functions",
  r"已知 $f:x\mapsto 4x+7$，$g:x\mapsto\dfrac{2x+3}{x-4}$，则 $g^{-1}\circ f^{-1}(3)=(\quad)$。",
  r"Given $f:x\mapsto 4x+7$ and $g:x\mapsto\dfrac{2x+3}{x-4}$, then $g^{-1}\circ f^{-1}(3)=(\quad)$.",
  [("$\\dfrac13$", "$\\dfrac13$"), ("$\\dfrac14$", "$\\dfrac14$"),
   ("$\\dfrac15$", "$\\dfrac15$"), ("$\\dfrac16$", "$\\dfrac16$")], 3,
  r"$g^{-1}\circ f^{-1}=(f\circ g)^{-1}$，先求 $f^{-1}(3)$，再代入 $g$。",
  r"$g^{-1}\circ f^{-1}=(f\circ g)^{-1}$; evaluate $f^{-1}(3)$ first, then apply $g$.",
  [("f 的反函数", "Inverse of $f$",
    r"$f^{-1}(3)=\dfrac{3-7}{4}=-1$。",
    r"$f^{-1}(3)=\dfrac{3-7}{4}=-1$."),
   ("代入 g", "Apply $g$",
    r"$g(-1)=\dfrac{-2+3}{-1-4}=-\dfrac15$。",
    r"$g(-1)=\dfrac{-2+3}{-1-4}=-\dfrac15$.")])

_tab = {"head": [{"zh": "项目", "en": "Item"}, {"zh": "2022 年 (RM)", "en": "2022 (RM)"}, {"zh": "2024 年 (RM)", "en": "2024 (RM)"}, {"zh": "权数", "en": "Weight"}],
        "rows": [[{"zh": "食物", "en": "Food"}, "120", "150", "20"],
                 [{"zh": "服装", "en": "Clothing"}, "60", "80", "12"],
                 [{"zh": "租金", "en": "Rent"}, "90", "120", "15"],
                 [{"zh": "交通费用", "en": "Transport"}, "100", "125", "12"],
                 [{"zh": "其他", "en": "Others"}, "50", "80", "6"]]}

m(15, 3, "index-numbers", "加权指数", "Weighted index numbers",
  r"下表所示各项开销的资料，下列成本的增长率 $=(\quad)$。",
  r"The table shows the cost of several items. The rate of increase of the cost is ( ).",
  ["$21.25\\%$", "$31.69\\%$", "$42.15\\%$", "$32.2\\%$"], 2,
  r"先算每项的价格相对数 $\\dfrac{P_1}{P_0}\\times100$，再以权数求加权平均。",
  r"First find each price relative $\\dfrac{P_1}{P_0}\\times100$, then take the weighted mean.",
  [("各项增长率", "Individual increases",
    r"食物 $25\\%$、服装 $33.33\\%$、租金 $33.33\\%$、交通 $25\\%$、其他 $60\\%$。",
    r"Food $25\\%$, clothing $33.33\\%$, rent $33.33\\%$, transport $25\\%$, others $60\\%$."),
   ("加权平均", "Weighted mean",
    r"$\\dfrac{20(25)+12(33.33)+15(33.33)+12(25)+6(60)}{65}=\\dfrac{2060}{65}=31.69\\%$。",
    r"$\\dfrac{20(25)+12(33.33)+15(33.33)+12(25)+6(60)}{65}=\\dfrac{2060}{65}=31.69\\%$.")],
  table=_tab)

m(16, 3, "surds", "根式化简", "Simplifying surds",
  r"已知 $a=\sqrt{6+4\sqrt2}$，$b=\sqrt{3+\sqrt8}$，则 $\dfrac{a}{b}=(\quad)$。",
  r"Given $a=\sqrt{6+4\sqrt2}$ and $b=\sqrt{3+\sqrt8}$, then $\dfrac{a}{b}=(\quad)$.",
  [("$\\sqrt2$", "$\\sqrt2$"), ("$\\sqrt3$", "$\\sqrt3$"), ("$2$", "$2$"), ("$2\\sqrt2$", "$2\\sqrt2$")], 1,
  r"把 $6+4\\sqrt2$ 与 $3+2\\sqrt2$ 都写成完全平方。",
  r"Write both $6+4\\sqrt2$ and $3+2\\sqrt2$ as perfect squares.",
  [("配方", "Complete the square",
    r"$6+4\\sqrt2=(2+\\sqrt2)^{2}$，$3+2\\sqrt2=(1+\\sqrt2)^{2}$。",
    r"$6+4\\sqrt2=(2+\\sqrt2)^{2}$ and $3+2\\sqrt2=(1+\\sqrt2)^{2}$."),
   ("相除", "Divide",
    r"$\\dfrac{2+\\sqrt2}{1+\\sqrt2}=\\dfrac{(2+\\sqrt2)(1-\\sqrt2)}{-1}=\\sqrt2$。",
    r"$\\dfrac{2+\\sqrt2}{1+\\sqrt2}=\\dfrac{(2+\\sqrt2)(1-\\sqrt2)}{-1}=\\sqrt2$.")])

m(17, 3, "arithmetic-series", "等差数列的和", "Sum of an arithmetic series",
  r"已知一数列为 $2023,2019,2015,\dots$，当前 $n$ 项的和为负数，$n$ 的最小值是（　）。",
  r"The sequence is $2023,2019,2015,\dots$. The smallest $n$ for which the sum of the first $n$ terms is negative is ( ).",
  ["$1011$", "$1012$", "$1013$", "$1014$"], 3,
  r"公差 $-4$，$a_n=2027-4n$，用 $S_n=\\dfrac{n(a_1+a_n)}{2}$。",
  r"The common difference is $-4$ and $a_n=2027-4n$; use $S_n=\\dfrac{n(a_1+a_n)}{2}$.",
  [("求和", "Sum",
    r"$S_n=\\dfrac{n(2023+2027-4n)}{2}=\\dfrac{n(4050-4n)}{2}$。",
    r"$S_n=\\dfrac{n(2023+2027-4n)}{2}=\\dfrac{n(4050-4n)}{2}$."),
   ("解不等式", "Solve",
    r"$4050-4n<0\\Rightarrow n>1012.5$，最小整数为 $1013$。",
    r"$4050-4n<0\\Rightarrow n>1012.5$, so the smallest integer is $1013$.")])

m(18, 3, "inequalities", "不等式组", "Simultaneous inequalities",
  r"不等式组 $\\begin{cases}x(x-5)>6\ 12+x-x^{2}>0\\end{cases}$ 的解集为（　）。",
  r"The solution set of $\\begin{cases}x(x-5)>6\ 12+x-x^{2}>0\\end{cases}$ is ( ).",
  [("$-2<x<-1$", "$-2<x<-1$"), ("$-3<x<-1$", "$-3<x<-1$"),
   ("$-4<x<1$", "$-4<x<1$"), ("$-2<x<1$", "$-2<x<1$")], 2,
  r"两式各自因式分解，再取交集。",
  r"Factorise each inequality separately, then intersect the solution sets.",
  [("第一式", "First inequality",
    r"$x^{2}-5x-6>0\\Rightarrow(x-6)(x+1)>0\\Rightarrow x<-1$ 或 $x>6$。",
    r"$x^{2}-5x-6>0\\Rightarrow(x-6)(x+1)>0\\Rightarrow x<-1$ or $x>6$."),
   ("第二式", "Second inequality",
    r"$x^{2}-x-12<0\\Rightarrow(x-4)(x+3)<0\\Rightarrow -3<x<4$。两者相交得 $-3<x<-1$。",
    r"$x^{2}-x-12<0\\Rightarrow(x-4)(x+3)<0\\Rightarrow -3<x<4$. Intersecting gives $-3<x<-1$.")])

m(19, 3, "sine-rule", "正弦定理与面积", "Sine rule and area",
  r"在 $\triangle ABC$ 中，$AC=3\sqrt2$ cm，$\\angle A=105^{\circ}$，$\\angle B=30^{\circ}$，则 $\triangle ABC$ 的面积为（　）。",
  r"In $\triangle ABC$, $AC=3\sqrt2$ cm, $\\angle A=105^{\circ}$ and $\\angle B=30^{\circ}$. The area of $\triangle ABC$ is ( ).",
  [("$14.49$ cm$^{2}$", "$14.49$ cm$^{2}$"), ("$13.39$ cm$^{2}$", "$13.39$ cm$^{2}$"),
   ("$12.29$ cm$^{2}$", "$12.29$ cm$^{2}$"), ("$11.19$ cm$^{2}$", "$11.19$ cm$^{2}$")], 3,
  r"先求 $\\angle C=45^{\\circ}$，用正弦定理求 $BC$，再用 $\\dfrac12ab\\sin C$。",
  r"Find $\\angle C=45^{\\circ}$, get $BC$ from the sine rule, then use $\\dfrac12ab\\sin C$.",
  [("求 BC", "Find $BC$",
    r"$BC=\\dfrac{AC\\sin A}{\\sin B}=\\dfrac{3\\sqrt2\\sin105^{\circ}}{\\sin30^{\circ}}\\approx8.20$ cm。",
    r"$BC=\\dfrac{AC\\sin A}{\\sin B}=\\dfrac{3\\sqrt2\\sin105^{\circ}}{\\sin30^{\circ}}\\approx8.20$ cm."),
   ("面积", "Area",
    r"$\\dfrac12(3\\sqrt2)(8.20)\\sin45^{\\circ}\\approx12.29$ cm$^{2}$。",
    r"$\\dfrac12(3\\sqrt2)(8.20)\\sin45^{\\circ}\\approx12.29$ cm$^{2}$.")])

m(20, 3, "integration", "定积分", "Definite integrals",
  r"$\displaystyle\int_{0}^{\pi/6}\sin^{3}3x\cos 3x\,dx=(\quad)$。",
  r"$\displaystyle\int_{0}^{\pi/6}\sin^{3}3x\cos 3x\,dx=(\quad)$.",
  [("$\\dfrac{1}{15}$", "$\\dfrac{1}{15}$"), ("$\\dfrac{1}{12}$", "$\\dfrac{1}{12}$"),
   ("$\\dfrac{1}{9}$", "$\\dfrac{1}{9}$"), ("$\\dfrac{1}{6}$", "$\\dfrac{1}{6}$")], 2,
  r"令 $u=\\sin 3x$，则 $du=3\\cos 3x\\,dx$。",
  r"Put $u=\\sin 3x$, so $du=3\\cos 3x\\,dx$.",
  [("换元积分", "Substitute",
    r"$\displaystyle\int_{0}^{\pi/6}\sin^{3}3x\cos3x\,dx=\left[\dfrac{\sin^{4}3x}{12}\right]_{0}^{\pi/6}=\dfrac{1}{12}$。",
    r"$\displaystyle\int_{0}^{\pi/6}\sin^{3}3x\cos3x\,dx=\left[\dfrac{\sin^{4}3x}{12}\right]_{0}^{\pi/6}=\dfrac{1}{12}$.")])

# ===================== 试卷二 甲组（5 题必答，20%） =====================
q2(1, "1", 5, "p2jia", "4%", "tangent", "隐函数的切线", "Tangent to an implicit curve",
   r"求曲线 $x^{2}-xy+y^{2}=13$ 上点 $(-1,3)$ 的切线方程式。",
   r"Find the equation of the tangent to the curve $x^{2}-xy+y^{2}=13$ at the point $(-1,3)$.",
   r"两边对 $x$ 求导（$xy$ 用积法则），代入点的坐标求斜率，再用点斜式。",
   r"Differentiate both sides with respect to $x$ (use the product rule on $xy$), substitute the point to get the slope, then use the point-slope form.",
   [("求导", "Differentiate",
     r"$2x-\left(y+x\dfrac{dy}{dx}\right)+2y\dfrac{dy}{dx}=0$。代入 $(-1,3)$：$-2-(3-y')+6y'=0$。",
     r"$2x-\left(y+x\dfrac{dy}{dx}\right)+2y\dfrac{dy}{dx}=0$. At $(-1,3)$: $-2-(3-y')+6y'=0$."),
    ("切线", "Tangent",
     r"$7y'=5$，$y'=\dfrac57$；切线为 $y-3=\dfrac57(x+1)$，即 $5x-7y+26=0$。",
     r"$7y'=5$, so $y'=\dfrac57$; the tangent is $y-3=\dfrac57(x+1)$, i.e. $5x-7y+26=0$.")])

q2(2, "2", 5, "p2jia", "4%", "definite-integrals", "定积分的性质", "Properties of definite integrals",
   r"已知 $\displaystyle\int_{3}^{5}f(x)\,dx=6$，$\displaystyle\int_{5}^{9}f(x)\,dx=28$，$\displaystyle\int_{1}^{4}g(x)\,dx=5$，$\displaystyle\int_{3}^{4}g(x)\,dx=-5$，求 $\displaystyle\int_{1}^{3}\left[3f(3x)-5g(x)\right]dx$。",
   r"Given $\displaystyle\int_{3}^{5}f(x)\,dx=6$, $\displaystyle\int_{5}^{9}f(x)\,dx=28$, $\displaystyle\int_{1}^{4}g(x)\,dx=5$ and $\displaystyle\int_{3}^{4}g(x)\,dx=-5$, find $\displaystyle\int_{1}^{3}\left[3f(3x)-5g(x)\right]dx$.",
   r"$3f(3x)$ 用换元 $u=3x$，$g(x)$ 用区间相减拆开。",
   r"For $3f(3x)$ substitute $u=3x$; split the $g(x)$ integral by subtracting intervals.",
   [("换元", "Substitution",
     r"$\displaystyle\int_{1}^{3}3f(3x)\,dx=\int_{3}^{9}f(u)\,du=6+28=34$。",
     r"$\displaystyle\int_{1}^{3}3f(3x)\,dx=\int_{3}^{9}f(u)\,du=6+28=34$."),
    ("拆区间", "Split the interval",
     r"$\displaystyle\int_{1}^{3}g(x)\,dx=\int_{1}^{4}g-\int_{3}^{4}g=5-(-5)=10$。",
     r"$\displaystyle\int_{1}^{3}g(x)\,dx=\int_{1}^{4}g-\int_{3}^{4}g=5-(-5)=10$."),
    ("合并", "Combine",
     r"原式 $=34-5(10)=-16$。",
     r"The integral equals $34-5(10)=-16$.")])

q2(3, "3", 5, "p2jia", "4%", "combinations-matrices", "组合与矩阵", "Combinations and matrices",
   r"(a) 从 $10$ 个男生和 $6$ 个女生中，选 $8$ 个组成委员会，成员中至少有 $5$ 个男生的选法有多少种？\n(b) 已知 $A=\begin{pmatrix}-5&13\\ -3&8\end{pmatrix}$，如果 $BA=\begin{pmatrix}-17&44\\ -31&82\end{pmatrix}$，求 $B$。",
   r"(a) Eight students are chosen from 10 boys and 6 girls to form a committee. How many ways are there if the committee contains at least 5 boys?\n(b) Given $A=\begin{pmatrix}-5&13\\ -3&8\end{pmatrix}$ and $BA=\begin{pmatrix}-17&44\\ -31&82\end{pmatrix}$, find $B$.",
   r"(a) 分男生 $5,6,7,8$ 人四种情形相加。(b) $B=(BA)A^{-1}$，先求 $A$ 的行列式与逆矩阵。",
   r"(a) Add the four cases with 5, 6, 7, 8 boys. (b) $B=(BA)A^{-1}$; find $\det A$ and $A^{-1}$ first.",
   [("(a) 分类", "(a) Case by case",
     r"$\dbinom{10}{5}\dbinom63+\dbinom{10}{6}\dbinom62+\dbinom{10}{7}\dbinom61+\dbinom{10}{8}\dbinom60=5040+3150+720+45=8955$ 种。",
     r"$\dbinom{10}{5}\dbinom63+\dbinom{10}{6}\dbinom62+\dbinom{10}{7}\dbinom61+\dbinom{10}{8}\dbinom60=5040+3150+720+45=8955$ ways."),
    ("(b) 逆矩阵", "(b) Inverse",
     r"$|A|=-40+39=-1$，$A^{-1}=\dfrac{1}{-1}\begin{pmatrix}8&-13\\ 3&-5\end{pmatrix}=\begin{pmatrix}-8&13\\ -3&5\end{pmatrix}$。",
     r"$|A|=-40+39=-1$, so $A^{-1}=\begin{pmatrix}-8&13\\ -3&5\end{pmatrix}$."),
    ("(b) 求 B", "(b) Find $B$",
     r"$B=\begin{pmatrix}-17&44\\ -31&82\end{pmatrix}\begin{pmatrix}-8&13\\ -3&5\end{pmatrix}=\begin{pmatrix}4&-1\\ 2&7\end{pmatrix}$。",
     r"$B=\begin{pmatrix}-17&44\\ -31&82\end{pmatrix}\begin{pmatrix}-8&13\\ -3&5\end{pmatrix}=\begin{pmatrix}4&-1\\ 2&7\end{pmatrix}$.")],
   parts=[("(a)", "2%",
           r"从 $10$ 个男生和 $6$ 个女生中，选 $8$ 个组成委员会，成员中至少有 $5$ 个男生的选法。",
           r"Eight students are chosen from 10 boys and 6 girls. Find the number of ways if the committee contains at least 5 boys."),
          ("(b)", "2%",
           r"已知 $A=\begin{pmatrix}-5&13\\ -3&8\end{pmatrix}$，如果 $BA=\begin{pmatrix}-17&44\\ -31&82\end{pmatrix}$，求 $B$。",
           r"Given $A=\begin{pmatrix}-5&13\\ -3&8\end{pmatrix}$ and $BA=\begin{pmatrix}-17&44\\ -31&82\end{pmatrix}$, find $B$.")])

q2(4, "4", 5, "p2jia", "4%", "circles", "圆与切线长", "Circles and tangent lengths",
   r"求圆 $5x^{2}+5y^{2}-32x-24y+75=0$ 的圆心和半径，并求点 $(-5,20)$ 到圆的切线长。",
   r"Find the centre and radius of the circle $5x^{2}+5y^{2}-32x-24y+75=0$, and the length of the tangent from $(-5,20)$ to the circle.",
   r"先全式除以 $5$ 并配方；切线长 $=\sqrt{d^{2}-r^{2}}$。",
   r"Divide by $5$ and complete the squares; the tangent length is $\sqrt{d^{2}-r^{2}}$.",
   [("配方", "Complete the square",
     r"$x^{2}+y^{2}-\dfrac{32}{5}x-\dfrac{24}{5}y+15=0$，即 $\left(x-\dfrac{16}{5}\right)^{2}+\left(y-\dfrac{12}{5}\right)^{2}=1$，圆心 $\left(\dfrac{16}{5},\dfrac{12}{5}\right)$，半径 $1$。",
     r"$x^{2}+y^{2}-\dfrac{32}{5}x-\dfrac{24}{5}y+15=0$, i.e. $\left(x-\dfrac{16}{5}\right)^{2}+\left(y-\dfrac{12}{5}\right)^{2}=1$; centre $\left(\dfrac{16}{5},\dfrac{12}{5}\right)$, radius $1$."),
    ("切线长", "Tangent length",
     r"$d^{2}=\left(\dfrac{16}{5}+5\right)^{2}+\left(\dfrac{12}{5}-20\right)^{2}=\dfrac{1681}{25}+\dfrac{7744}{25}=377$，切线长 $=\sqrt{377-1}=2\sqrt{94}\approx19.39$。",
     r"$d^{2}=\dfrac{1681}{25}+\dfrac{7744}{25}=377$, so the tangent length is $\sqrt{377-1}=2\sqrt{94}\approx19.39$.")])

q2(5, "5", 5, "p2jia", "4%", "trigonometry", "和角公式", "Compound angle formulae",
   r"已知 $\cot x+\cot y=20$ 和 $\tan x+\tan y=12$，求 $\tan(x+y)$ 和 $\tan(2x+2y)$。",
   r"Given $\cot x+\cot y=20$ and $\tan x+\tan y=12$, find $\tan(x+y)$ and $\tan(2x+2y)$.",
   r"把两式都化成含 $\sin(x+y)$ 的式子，相除即得 $\cot x\cot y$，从而得 $\tan x\tan y$。",
   r"Write both expressions in terms of $\sin(x+y)$; dividing them gives $\cot x\cot y$, hence $\tan x\tan y$.",
   [("求 tan x tan y", "Find $\tan x\tan y$",
     r"$\cot x+\cot y=\dfrac{\sin(x+y)}{\sin x\sin y}=20$，$\tan x+\tan y=\dfrac{\sin(x+y)}{\cos x\cos y}=12$，相除得 $\cot x\cot y=\dfrac53$，即 $\tan x\tan y=\dfrac35$。",
     r"$\cot x+\cot y=\dfrac{\sin(x+y)}{\sin x\sin y}=20$ and $\tan x+\tan y=\dfrac{\sin(x+y)}{\cos x\cos y}=12$; dividing gives $\cot x\cot y=\dfrac53$, so $\tan x\tan y=\dfrac35$."),
    ("tan(x+y)", "$\tan(x+y)$",
     r"$\tan(x+y)=\dfrac{12}{1-\frac35}=30$。",
     r"$\tan(x+y)=\dfrac{12}{1-\frac35}=30$."),
    ("tan(2x+2y)", "$\tan(2x+2y)$",
     r"$\tan 2(x+y)=\dfrac{2(30)}{1-900}=\dfrac{60}{-899}=-\dfrac{60}{899}$。",
     r"$\tan 2(x+y)=\dfrac{2(30)}{1-900}=\dfrac{60}{-899}=-\dfrac{60}{899}$.")])

# ===================== 试卷二 乙组（7 题选 4，每题 10%） =====================
q2(6, "6", 5, "p2yi4", "10%", "quadratics-integration", "判别式与积分", "Discriminants and integrals",
   r"(a) 已知一元二次方程式 $4x^{2}+4(k-1)x+4k^{2}-39=0$ 有实数根，求 $k$ 的取值范围。\n(b) 解不等式 $2<|x-2|\le 6$。\n(c) 已知 $y=(x+4)\sqrt{2x-3}$，证明 $\dfrac{dy}{dx}=\dfrac{3x+1}{\sqrt{2x-3}}$；据此，求 $\displaystyle\int_{6}^{14}\dfrac{12x+4}{\sqrt{16x-27}}\,dx$。",
   r"(a) The quadratic equation $4x^{2}+4(k-1)x+4k^{2}-39=0$ has real roots. Find the range of $k$.\n(b) Solve the inequality $2<|x-2|\le 6$.\n(c) Given $y=(x+4)\sqrt{2x-3}$, prove that $\dfrac{dy}{dx}=\dfrac{3x+1}{\sqrt{2x-3}}$; hence evaluate $\displaystyle\int_{6}^{14}\dfrac{12x+4}{\sqrt{16x-27}}\,dx$.",
   r"(a) 判别式 $b^{2}-4ac\ge0$。(b) 拆成 $|x-2|>2$ 与 $|x-2|\le6$。(c) 用积法则；积分令 $t=\sqrt{16x-27}$。",
   r"(a) Use $b^{2}-4ac\ge0$. (b) Split into $|x-2|>2$ and $|x-2|\le6$. (c) Product rule; for the integral put $t=\sqrt{16x-27}$.",
   [("(a) 判别式", "(a) Discriminant",
     r"$16(k-1)^{2}-16(4k^{2}-39)\ge0\Rightarrow -3k^{2}-2k+40\ge0\Rightarrow 3k^{2}+2k-40\le0$，即 $(3k-10)(k+4)\le0$，得 $-4\le k\le\dfrac{10}{3}$。",
     r"$16(k-1)^{2}-16(4k^{2}-39)\ge0\Rightarrow 3k^{2}+2k-40\le0$, i.e. $(3k-10)(k+4)\le0$, so $-4\le k\le\dfrac{10}{3}$."),
    ("(b) 绝对值", "(b) Absolute value",
     r"$|x-2|>2\Rightarrow x<0$ 或 $x>4$；$|x-2|\le6\Rightarrow -4\le x\le8$。交集为 $-4\le x<0$ 或 $4<x\le8$。",
     r"$|x-2|>2\Rightarrow x<0$ or $x>4$; $|x-2|\le6\Rightarrow -4\le x\le8$. Hence $-4\le x<0$ or $4<x\le8$."),
    ("(c) 证明", "(c) Proof",
     r"$\dfrac{dy}{dx}=\sqrt{2x-3}+(x+4)\cdot\dfrac{1}{\sqrt{2x-3}}=\dfrac{2x-3+x+4}{\sqrt{2x-3}}=\dfrac{3x+1}{\sqrt{2x-3}}$。",
     r"$\dfrac{dy}{dx}=\sqrt{2x-3}+(x+4)\cdot\dfrac{1}{\sqrt{2x-3}}=\dfrac{3x+1}{\sqrt{2x-3}}$."),
    ("(c) 求积分", "(c) Evaluate",
     r"令 $t=\sqrt{16x-27}$，则 $x=\dfrac{t^{2}+27}{16}$，$dx=\dfrac{t}{8}dt$，$12x+4=\dfrac{3t^{2}+97}{4}$。积分 $=\displaystyle\int_{\sqrt{69}}^{\sqrt{197}}\dfrac{3t^{2}+97}{32}\,dt=\dfrac{1}{32}\left[t^{3}+97t\right]_{\sqrt{69}}^{\sqrt{197}}\approx85.86$。",
     r"Put $t=\sqrt{16x-27}$; then $x=\dfrac{t^{2}+27}{16}$, $dx=\dfrac{t}{8}dt$ and $12x+4=\dfrac{3t^{2}+97}{4}$. The integral is $\displaystyle\int_{\sqrt{69}}^{\sqrt{197}}\dfrac{3t^{2}+97}{32}\,dt=\dfrac{1}{32}\left[t^{3}+97t\right]_{\sqrt{69}}^{\sqrt{197}}\approx85.86$.")],
   parts=[("(a)", "3%", r"已知一元二次方程式 $4x^{2}+4(k-1)x+4k^{2}-39=0$ 有实数根，求 $k$ 的取值范围。",
           r"The quadratic equation $4x^{2}+4(k-1)x+4k^{2}-39=0$ has real roots. Find the range of $k$."),
          ("(b)", "3%", r"解不等式 $2<|x-2|\le 6$。", r"Solve the inequality $2<|x-2|\le 6$."),
          ("(c)", "4%",
           r"已知 $y=(x+4)\sqrt{2x-3}$，证明 $\dfrac{dy}{dx}=\dfrac{3x+1}{\sqrt{2x-3}}$；据此，求 $\displaystyle\int_{6}^{14}\dfrac{12x+4}{\sqrt{16x-27}}\,dx$。",
           r"Given $y=(x+4)\sqrt{2x-3}$, prove that $\dfrac{dy}{dx}=\dfrac{3x+1}{\sqrt{2x-3}}$; hence evaluate $\displaystyle\int_{6}^{14}\dfrac{12x+4}{\sqrt{16x-27}}\,dx$.")])

q2(7, "7", 5, "p2yi4", "10%", "roots-logarithms-circles", "根与系数、对数、圆", "Roots, logarithms and circles",
   r"(a) 已知 $\alpha$ 和 $\beta$ 是 $2x(x+2)=1$ 的两个根，求以 $\dfrac{4}{\alpha^{2}}$ 和 $\dfrac{4}{\beta^{2}}$ 为两根的新一元二次方程式。\n(b) 解方程式 $\log_{8}x-15\log_{512}x=-8$。\n(c) 已知两个硬币的半径分别是 $12$ cm 和 $8$ cm，紧靠一起放在直线 $CD$ 上，如图所示，求阴影部分的面积。（结果保留两位小数）",
   r"(a) $\alpha$ and $\beta$ are the roots of $2x(x+2)=1$. Find the quadratic equation whose roots are $\dfrac{4}{\alpha^{2}}$ and $\dfrac{4}{\beta^{2}}$.\n(b) Solve $\log_{8}x-15\log_{512}x=-8$.\n(c) Two coins of radii $12$ cm and $8$ cm rest together on the straight line $CD$ as shown. Find the shaded area, correct to 2 decimal places.",
   r"(a) 先写 $\alpha+\beta$ 与 $\alpha\beta$，再用对称式求新根的和与积。(b) 全部换成以 $2$ 为底。(c) 梯形减两个扇形。",
   r"(a) Write $\alpha+\beta$ and $\alpha\beta$, then find the sum and product of the new roots. (b) Change every logarithm to base $2$. (c) A trapezium minus two sectors.",
   [("(a) 原式", "(a) Original equation",
     r"$2x^{2}+4x-1=0$，$\alpha+\beta=-2$，$\alpha\beta=-\dfrac12$。",
     r"$2x^{2}+4x-1=0$, so $\alpha+\beta=-2$ and $\alpha\beta=-\dfrac12$."),
    ("(a) 新方程", "(a) New equation",
     r"和 $=4\cdot\dfrac{(\alpha+\beta)^{2}-2\alpha\beta}{(\alpha\beta)^{2}}=4\cdot\dfrac{5}{1/4}=80$，积 $=\dfrac{16}{(\alpha\beta)^{2}}=64$，故 $x^{2}-80x+64=0$。",
     r"Sum $=4\cdot\dfrac{5}{1/4}=80$, product $=\dfrac{16}{1/4}=64$, so $x^{2}-80x+64=0$."),
    ("(b) 换底", "(b) Change of base",
     r"设 $y=\log_{2}x$，则 $\dfrac{y}{3}-\dfrac{15y}{9}=-8\Rightarrow -\dfrac{4y}{3}=-8\Rightarrow y=6$，$x=2^{6}=64$。",
     r"Let $y=\log_{2}x$; $\dfrac{y}{3}-\dfrac{5y}{3}=-8\Rightarrow y=6$, so $x=64$."),
    ("(c) 梯形", "(c) Trapezium",
     r"两圆心距 $20$，高度差 $4$，故 $CD$ 上两切点相距 $\sqrt{20^{2}-4^{2}}=\sqrt{384}\approx19.60$。梯形面积 $=\dfrac{12+8}{2}(19.60)=195.96$。",
     r"The centres are $20$ apart with a height difference $4$, so the tangent points are $\sqrt{384}\approx19.60$ apart. Trapezium area $=\dfrac{12+8}{2}(19.60)=195.96$."),
    ("(c) 阴影", "(c) Shaded area",
     r"$\sin\phi=\dfrac{4}{20}$，$\phi=11.54^{\circ}$，两扇形圆心角都是 $90^{\circ}-\phi=78.46^{\circ}=1.3694$ rad。扇形面积 $=\dfrac12(12)^{2}(1.3694)=98.60$ 与 $\dfrac12(8)^{2}(1.3694)=43.82$。阴影 $=195.96-98.60-43.82\approx53.54$ cm$^{2}$。",
     r"$\sin\phi=\dfrac{4}{20}$, $\phi=11.54^{\circ}$, and both sectors subtend $90^{\circ}-\phi=78.46^{\circ}=1.3694$ rad. Their areas are $98.60$ and $43.82$. Shaded area $=195.96-98.60-43.82\approx53.54$ cm$^{2}$.")],
   parts=[("(a)", "3%", r"已知 $\alpha$ 和 $\beta$ 是 $2x(x+2)=1$ 的两个根，求以 $\dfrac{4}{\alpha^{2}}$ 和 $\dfrac{4}{\beta^{2}}$ 为两根的新一元二次方程式。",
           r"$\alpha$ and $\beta$ are the roots of $2x(x+2)=1$. Find the quadratic equation whose roots are $\dfrac{4}{\alpha^{2}}$ and $\dfrac{4}{\beta^{2}}$."),
          ("(b)", "3%", r"解方程式 $\log_{8}x-15\log_{512}x=-8$。", r"Solve $\log_{8}x-15\log_{512}x=-8$."),
          ("(c)", "4%", r"已知两个硬币的半径分别是 $12$ cm 和 $8$ cm，紧靠一起放在直线 $CD$ 上，如图所示，求阴影部分的面积。（结果保留两位小数）",
           r"Two coins of radii $12$ cm and $8$ cm rest together on the straight line $CD$ as shown. Find the shaded area, correct to 2 decimal places.")],
   figure={"src": "fig-q7c.svg", "alt": "两个相切的圆放在直线 CD 上，阴影为两圆与直线之间的区域",
           "caption": "两个硬币与直线 $CD$", "captionEn": "The two coins on the line $CD$"})

q2(8, "8", 5, "p2yi4", "10%", "polynomials", "多项式与极值", "Polynomials and extrema",
   r"(a) 已知 $f(-3)=f(2)=0$，$f(1)=-16$ 和 $f(-2)=32$，求此三次多项式 $f(x)$，据此，求 $f(x)$ 除以 $x+2$ 的余式。\n(b) 已知 $f(x)=4x^{3}-24x^{2}+36x+12$。\nI. 求 $f'(x)$ 和 $f''(x)$；\nII. 求此曲线的驻点，据此，判断极值的性质。",
   r"(a) Given $f(-3)=f(2)=0$, $f(1)=-16$ and $f(-2)=32$, find the cubic polynomial $f(x)$; hence find the remainder when $f(x)$ is divided by $x+2$.\n(b) Given $f(x)=4x^{3}-24x^{2}+36x+12$.\nI. Find $f'(x)$ and $f''(x)$.\nII. Find the stationary points and determine the nature of each extremum.",
   r"(a) 设 $f(x)=a(x+3)(x-2)(x-r)$，代两点解 $a$ 与 $r$。(b) 求导后令 $f'(x)=0$，用 $f''$ 判断。",
   r"(a) Let $f(x)=a(x+3)(x-2)(x-r)$ and use the two values to solve for $a$ and $r$. (b) Set $f'(x)=0$ and use $f''$ to classify.",
   [("(a) 设式", "(a) Set up",
     r"$f(x)=a(x+3)(x-2)(x-r)$。由 $f(1)=-16$ 得 $-4a(1-r)=-16$，即 $a(1-r)=4$；由 $f(-2)=32$ 得 $4a(2+r)=32$，即 $a(2+r)=8$。",
     r"$f(x)=a(x+3)(x-2)(x-r)$. From $f(1)=-16$, $-4a(1-r)=-16$ so $a(1-r)=4$; from $f(-2)=32$, $4a(2+r)=32$ so $a(2+r)=8$."),
    ("(a) 解出", "(a) Solve",
     r"两式相加 $3a=12$，$a=4$，$r=0$，故 $f(x)=4x(x+3)(x-2)=4x^{3}+4x^{2}-24x$。",
     r"Adding gives $3a=12$, so $a=4$ and $r=0$; hence $f(x)=4x(x+3)(x-2)=4x^{3}+4x^{2}-24x$."),
    ("(a) 余式", "(a) Remainder",
     r"由余式定理，余式 $=f(-2)=32$。",
     r"By the remainder theorem the remainder is $f(-2)=32$."),
    ("(b) 求导", "(b) Derivatives",
     r"$f'(x)=12x^{2}-48x+36=12(x-1)(x-3)$，$f''(x)=24x-48$。",
     r"$f'(x)=12x^{2}-48x+36=12(x-1)(x-3)$ and $f''(x)=24x-48$."),
    ("(b) 极值", "(b) Extrema",
     r"驻点 $x=1,3$。$f(1)=28$，$f''(1)=-24<0$，故 $(1,28)$ 为极大点；$f(3)=12$，$f''(3)=24>0$，故 $(3,12)$ 为极小点。",
     r"Stationary points at $x=1$ and $x=3$. $f(1)=28$ with $f''(1)=-24<0$, so $(1,28)$ is a maximum; $f(3)=12$ with $f''(3)=24>0$, so $(3,12)$ is a minimum.")],
   parts=[("(a)", "5%", r"已知 $f(-3)=f(2)=0$，$f(1)=-16$ 和 $f(-2)=32$，求此三次多项式 $f(x)$，据此，求 $f(x)$ 除以 $x+2$ 的余式。",
           r"Given $f(-3)=f(2)=0$, $f(1)=-16$ and $f(-2)=32$, find the cubic polynomial $f(x)$; hence find the remainder when $f(x)$ is divided by $x+2$."),
          ("(b) I", "1%", r"已知 $f(x)=4x^{3}-24x^{2}+36x+12$，求 $f'(x)$ 和 $f''(x)$。",
           r"Given $f(x)=4x^{3}-24x^{2}+36x+12$, find $f'(x)$ and $f''(x)$."),
          ("(b) II", "4%", r"求此曲线的驻点，据此，判断极值的性质。",
           r"Find the stationary points of the curve and determine the nature of each extremum.")])

q2(9, "9", 6, "p2yi4", "10%", "volume-rcos", "旋转体体积与 Rcos 形式", "Volumes of revolution and the $R\cos$ form",
   r"(a) 求由曲线 $y=5x-x^{2}$ 和直线 $y=x$ 围起来的面积，绕 $x$ 轴旋转 $360^{\circ}$ 的体积。\n(b) 已知 $\sqrt5\cos\theta-2\sin\theta=R\cos(\theta+\alpha)$，且 $R>0$，$0^{\circ}<\alpha<90^{\circ}$。\nI. 求 $R$ 和 $\alpha$；\nII. 求 $\sqrt5\cos\theta-2\sin\theta$ 的最大值；\nIII. 解方程式 $\sqrt5\cos\theta-2\sin\theta=1$，$-180^{\circ}<\theta<180^{\circ}$。",
   r"(a) Find the volume generated when the region bounded by $y=5x-x^{2}$ and $y=x$ is rotated through $360^{\circ}$ about the $x$-axis.\n(b) Given $\sqrt5\cos\theta-2\sin\theta=R\cos(\theta+\alpha)$ with $R>0$ and $0^{\circ}<\alpha<90^{\circ}$.\nI. Find $R$ and $\alpha$.\nII. Find the maximum value of $\sqrt5\cos\theta-2\sin\theta$.\nIII. Solve $\sqrt5\cos\theta-2\sin\theta=1$ for $-180^{\circ}<\theta<180^{\circ}$.",
   r"(a) 先求两曲线交点，体积 $=\pi\displaystyle\int(y_1^{2}-y_2^{2})dx$。(b) 展开比较系数；最大值即 $R$；解 $3\cos(\theta+\alpha)=1$。",
   r"(a) Find the intersections first, then $V=\pi\displaystyle\int(y_1^{2}-y_2^{2})dx$. (b) Expand and compare coefficients; the maximum is $R$; solve $3\cos(\theta+\alpha)=1$.",
   [("(a) 交点", "(a) Intersections",
     r"$5x-x^{2}=x\Rightarrow x^{2}-4x=0\Rightarrow x=0$ 或 $4$。",
     r"$5x-x^{2}=x\Rightarrow x=0$ or $x=4$."),
    ("(a) 体积", "(a) Volume",
     r"$V=\pi\displaystyle\int_{0}^{4}\left[(5x-x^{2})^{2}-x^{2}\right]dx=\pi\int_{0}^{4}(24x^{2}-10x^{3}+x^{4})dx=\pi\left[8x^{3}-\dfrac{5x^{4}}{2}+\dfrac{x^{5}}{5}\right]_{0}^{4}=\dfrac{384\pi}{5}$。",
     r"$V=\pi\displaystyle\int_{0}^{4}\left[(5x-x^{2})^{2}-x^{2}\right]dx=\pi\left[8x^{3}-\dfrac{5x^{4}}{2}+\dfrac{x^{5}}{5}\right]_{0}^{4}=\dfrac{384\pi}{5}$."),
    ("(b) I", "(b) I",
     r"$R\cos\alpha=\sqrt5$，$R\sin\alpha=2$，故 $R=\sqrt{5+4}=3$，$\tan\alpha=\dfrac{2}{\sqrt5}$，$\alpha=41.81^{\circ}$。",
     r"$R\cos\alpha=\sqrt5$ and $R\sin\alpha=2$, so $R=3$ and $\tan\alpha=\dfrac{2}{\sqrt5}$, giving $\alpha=41.81^{\circ}$."),
    ("(b) II", "(b) II",
     r"$\sqrt5\cos\theta-2\sin\theta=3\cos(\theta+41.81^{\circ})$，最大值为 $3$。",
     r"$\sqrt5\cos\theta-2\sin\theta=3\cos(\theta+41.81^{\circ})$, so the maximum is $3$."),
    ("(b) III", "(b) III",
     r"$3\cos(\theta+41.81^{\circ})=1\Rightarrow\theta+41.81^{\circ}=\pm70.53^{\circ}$，得 $\theta=28.72^{\circ}$ 或 $\theta=-112.34^{\circ}$。",
     r"$3\cos(\theta+41.81^{\circ})=1\Rightarrow\theta+41.81^{\circ}=\pm70.53^{\circ}$, so $\theta=28.72^{\circ}$ or $-112.34^{\circ}$.")],
   parts=[("(a)", "5%", r"求由曲线 $y=5x-x^{2}$ 和直线 $y=x$ 围起来的面积，绕 $x$ 轴旋转 $360^{\circ}$ 的体积。",
           r"Find the volume generated when the region bounded by $y=5x-x^{2}$ and $y=x$ is rotated through $360^{\circ}$ about the $x$-axis."),
          ("(b) I", "2%", r"已知 $\sqrt5\cos\theta-2\sin\theta=R\cos(\theta+\alpha)$，且 $R>0$，$0^{\circ}<\alpha<90^{\circ}$，求 $R$ 和 $\alpha$。",
           r"Given $\sqrt5\cos\theta-2\sin\theta=R\cos(\theta+\alpha)$ with $R>0$ and $0^{\circ}<\alpha<90^{\circ}$, find $R$ and $\alpha$."),
          ("(b) II", "1%", r"求 $\sqrt5\cos\theta-2\sin\theta$ 的最大值。",
           r"Find the maximum value of $\sqrt5\cos\theta-2\sin\theta$."),
          ("(b) III", "2%", r"解方程式 $\sqrt5\cos\theta-2\sin\theta=1$，$-180^{\circ}<\theta<180^{\circ}$。",
           r"Solve $\sqrt5\cos\theta-2\sin\theta=1$ for $-180^{\circ}<\theta<180^{\circ}$.")])

q2(10, "10", 6, "p2yi4", "10%", "related-rates-statistics", "相关变化率与统计", "Related rates and statistics",
   r"(a) 一个倒圆锥体容器，高 $42$ cm，底的半径为 $14$ cm。以 $3$ cm$^{3}$s$^{-1}$ 的恒定速率将水倒入此容器中，水位 $h$ 随时间增加，求当 $h=3$ cm 时的水位变化率。（答案用 $\pi$ 表达）\n(b) 已知 $5$、$20$、$13$、$14$ 和 $2x$ 的方差为 $26.8$，且 $x<7$，求 $x$ 和这组数据组的平均差。",
   r"(a) An inverted conical container is $42$ cm high with base radius $14$ cm. Water is poured in at a constant rate of $3$ cm$^{3}$s$^{-1}$ and the depth $h$ increases with time. Find the rate of change of the depth when $h=3$ cm, giving the answer in terms of $\pi$.\n(b) The variance of $5$, $20$, $13$, $14$ and $2x$ is $26.8$, where $x<7$. Find $x$ and the mean deviation of the data.",
   r"(a) 相似的圆锥：半径 $r=\dfrac{h}{3}$，体积 $V=\dfrac{\pi h^{3}}{27}$，对 $t$ 求导。(b) 用 $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar x^{2}$ 解 $x$，再算平均差。",
   r"(a) Similar cones give $r=\dfrac{h}{3}$ and $V=\dfrac{\pi h^{3}}{27}$; differentiate with respect to $t$. (b) Use $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar x^{2}$ to find $x$, then compute the mean deviation.",
   [("(a) 体积", "(a) Volume",
     r"$r=\dfrac{14}{42}h=\dfrac h3$，$V=\dfrac13\pi\left(\dfrac h3\right)^{2}h=\dfrac{\pi h^{3}}{27}$。",
     r"$r=\dfrac{14}{42}h=\dfrac h3$, so $V=\dfrac{\pi h^{3}}{27}$."),
    ("(a) 变化率", "(a) Rate",
     r"$\dfrac{dV}{dt}=\dfrac{\pi h^{2}}{9}\dfrac{dh}{dt}=3$，当 $h=3$ 时 $\dfrac{dh}{dt}=\dfrac{27}{9\pi}=\dfrac{3}{\pi}$ cm$s^{-1}$。",
     r"$\dfrac{dV}{dt}=\dfrac{\pi h^{2}}{9}\dfrac{dh}{dt}=3$, so when $h=3$, $\dfrac{dh}{dt}=\dfrac{3}{\pi}$ cm$s^{-1}$."),
    ("(b) 方差", "(b) Variance",
     r"$\bar x=\dfrac{52+2x}{5}$，$\displaystyle\sum x^{2}=790+4x^{2}$。由 $\dfrac{790+4x^{2}}{5}-\left(\dfrac{52+2x}{5}\right)^{2}=26.8$ 得 $x^{2}-13x+36=0$，$x=4$（$x<7$）。",
     r"$\bar x=\dfrac{52+2x}{5}$ and $\displaystyle\sum x^{2}=790+4x^{2}$. Solving $\dfrac{790+4x^{2}}{5}-\left(\dfrac{52+2x}{5}\right)^{2}=26.8$ gives $x^{2}-13x+36=0$, so $x=4$."),
    ("(b) 平均差", "(b) Mean deviation",
     r"数据为 $5,20,13,14,8$，平均 $12$；平均差 $=\dfrac{7+8+1+2+4}{5}=\dfrac{22}{5}=4.4$。",
     r"The data are $5,20,13,14,8$ with mean $12$; the mean deviation is $\dfrac{22}{5}=4.4$.")],
   parts=[("(a)", "5%", r"一个倒圆锥体容器，高 $42$ cm，底的半径为 $14$ cm。以 $3$ cm$^{3}$s$^{-1}$ 的恒定速率将水倒入此容器中，水位 $h$ 随时间增加，求当 $h=3$ cm 时的水位变化率。（答案用 $\pi$ 表达）",
           r"An inverted conical container is $42$ cm high with base radius $14$ cm. Water is poured in at $3$ cm$^{3}$s$^{-1}$. Find the rate of change of the depth when $h=3$ cm, in terms of $\pi$."),
          ("(b)", "5%", r"已知 $5$、$20$、$13$、$14$ 和 $2x$ 的方差为 $26.8$，且 $x<7$，求 $x$ 和这组数据组的平均差。",
           r"The variance of $5$, $20$, $13$, $14$ and $2x$ is $26.8$ with $x<7$. Find $x$ and the mean deviation.")])

q2(11, "11", 6, "p2yi4", "10%", "spherical-geometry", "球面几何与三角化简", "Spherical geometry and trigonometric simplification",
   r"(a) 已知地球上三点 $P(50^{\circ}N,40^{\circ}E)$，$Q(50^{\circ}N,100^{\circ}E)$ 和 $R$，$QR$ 是 $50^{\circ}N$ 纬圈的直径。\nI. 求 $R$ 的经度；\nII. 求 $R$ 经北极至 $Q$ 的最短距离；\nIII. 求沿纬线从 $P$ 点自西向东行至 $R$ 点的距离；\nIV. 已知点 $W$ 位于点 $P$ 正南 $5100$ 海里处，求 $W$ 的纬度。\n(b) 化简 $\sin^{2}\left(x-\dfrac{\pi}{6}\right)-\sin^{2}x+\sin^{2}\left(x+\dfrac{\pi}{6}\right)$。",
   r"(a) Three points on the Earth are $P(50^{\circ}N,40^{\circ}E)$, $Q(50^{\circ}N,100^{\circ}E)$ and $R$, where $QR$ is a diameter of the $50^{\circ}N$ circle of latitude.\nI. Find the longitude of $R$.\nII. Find the shortest distance from $R$ to $Q$ through the North Pole.\nIII. Find the distance from $P$ to $R$ travelling eastwards along the circle of latitude.\nIV. $W$ is $5100$ nautical miles due south of $P$. Find the latitude of $W$.\n(b) Simplify $\sin^{2}\left(x-\dfrac{\pi}{6}\right)-\sin^{2}x+\sin^{2}\left(x+\dfrac{\pi}{6}\right)$.",
   r"(a) 直径两端经度差 $180^{\circ}$；经极走经线每度 $60$ 海里；纬圈上每度 $60\cos50^{\circ}$ 海里。(b) 用 $\sin^{2}A=\dfrac{1-\cos2A}{2}$。",
   r"(a) Opposite ends of a diameter differ by $180^{\circ}$; along a meridian $1^{\circ}=60$ n miles; along a parallel $1^{\circ}=60\cos50^{\circ}$ n miles. (b) Use $\sin^{2}A=\dfrac{1-\cos2A}{2}$.",
   [("(a) I", "(a) I",
     r"$R$ 与 $Q$ 同纬度且为直径两端，经度差 $180^{\circ}$：$100^{\circ}E-180^{\circ}=80^{\circ}W$。",
     r"$R$ and $Q$ are opposite ends of a diameter on the same parallel, so their longitudes differ by $180^{\circ}$: $100^{\circ}E-180^{\circ}=80^{\circ}W$."),
    ("(a) II", "(a) II",
     r"$Q$ 与 $R$ 的经线相差 $180^{\circ}$，都经北极：$R$ 到北极 $40^{\circ}$，北极到 $Q$ $40^{\circ}$，共 $80^{\circ}$，距离 $=80\times60=4800$ 海里。",
     r"The meridians of $Q$ and $R$ are $180^{\circ}$ apart, both through the pole: $40^{\circ}+40^{\circ}=80^{\circ}$, so the distance is $4800$ n miles."),
    ("(a) III", "(a) III",
     r"自西向东：$40^{\circ}E\to180^{\circ}\to80^{\circ}W$ 共 $240^{\circ}$，距离 $=240\times60\cos50^{\circ}\approx9256$ 海里（约 $17142$ km）。若往西走则为 $120^{\circ}$，$4628$ 海里。",
     r"Eastwards from $40^{\circ}E$ to $80^{\circ}W$ is $240^{\circ}$, giving $240\times60\cos50^{\circ}\approx9256$ n miles. Westwards it would be $120^{\circ}$, i.e. $4628$ n miles."),
    ("(a) IV", "(a) IV",
     r"$5100\div60=85^{\circ}$，$50^{\circ}N-85^{\circ}=35^{\circ}S$。",
     r"$5100\div60=85^{\circ}$, so $50^{\circ}N-85^{\circ}=35^{\circ}S$."),
    ("(b) 化简", "(b) Simplify",
     r"$\sin^{2}\left(x-\dfrac{\pi}{6}\right)+\sin^{2}\left(x+\dfrac{\pi}{6}\right)=1-\cos2x\cos\dfrac{\pi}{3}=1-\dfrac{\cos2x}{2}$，再减 $\sin^{2}x=\dfrac{1-\cos2x}{2}$，得 $\dfrac12$。",
     r"$\sin^{2}\left(x-\dfrac{\pi}{6}\right)+\sin^{2}\left(x+\dfrac{\pi}{6}\right)=1-\dfrac{\cos2x}{2}$, and subtracting $\sin^{2}x=\dfrac{1-\cos2x}{2}$ leaves $\dfrac12$.")],
   parts=[("(a) I", "1%", r"已知 $P(50^{\circ}N,40^{\circ}E)$、$Q(50^{\circ}N,100^{\circ}E)$ 和 $R$，$QR$ 是 $50^{\circ}N$ 纬圈的直径，求 $R$ 的经度。",
           r"$P(50^{\circ}N,40^{\circ}E)$, $Q(50^{\circ}N,100^{\circ}E)$ and $R$ are on the Earth, $QR$ being a diameter of the $50^{\circ}N$ parallel. Find the longitude of $R$."),
          ("(a) II", "1.5%", r"求 $R$ 经北极至 $Q$ 的最短距离。",
           r"Find the shortest distance from $R$ to $Q$ through the North Pole."),
          ("(a) III", "2%", r"求沿纬线从 $P$ 点自西向东行至 $R$ 点的距离。",
           r"Find the distance from $P$ to $R$ travelling eastwards along the circle of latitude."),
          ("(a) IV", "1.5%", r"已知点 $W$ 位于点 $P$ 正南 $5100$ 海里处，求 $W$ 的纬度。",
           r"$W$ is $5100$ nautical miles due south of $P$. Find the latitude of $W$."),
          ("(b)", "4%", r"化简 $\sin^{2}\left(x-\dfrac{\pi}{6}\right)-\sin^{2}x+\sin^{2}\left(x+\dfrac{\pi}{6}\right)$。",
           r"Simplify $\sin^{2}\left(x-\dfrac{\pi}{6}\right)-\sin^{2}x+\sin^{2}\left(x+\dfrac{\pi}{6}\right)$.")])

q2(12, "12", 6, "p2yi4", "10%", "differentiation-area", "高阶导数与面积比", "Higher derivatives and area ratios",
   r"(a) 如果 $y=x\sqrt{4+2x^{2}}$，求 $\dfrac{dy}{dx}$ 和 $\dfrac{d^{2}y}{dx^{2}}$。\n(b) 已知 $B(a,c)$ 在曲线 $x=2y^{2}$ 上。如果 $AB$ 平行于 $y$ 轴，$BC$ 平行于 $x$ 轴，证明 $P$ 区域的面积与 $Q$ 区域的面积之比为 $1:2$。",
   r"(a) If $y=x\sqrt{4+2x^{2}}$, find $\dfrac{dy}{dx}$ and $\dfrac{d^{2}y}{dx^{2}}$.\n(b) $B(a,c)$ lies on the curve $x=2y^{2}$. If $AB$ is parallel to the $y$-axis and $BC$ is parallel to the $x$-axis, prove that the area of region $P$ and the area of region $Q$ are in the ratio $1:2$.",
   r"(a) 积法则，再对 $\dfrac{4(1+x^{2})}{\sqrt{4+2x^{2}}}$ 用商法则。(b) $a=2c^{2}$，两区域分别对 $y$ 积分。",
   r"(a) Product rule, then quotient rule on $\dfrac{4(1+x^{2})}{\sqrt{4+2x^{2}}}$. (b) $a=2c^{2}$; integrate each region with respect to $y$.",
   [("(a) 一阶导", "(a) First derivative",
     r"$\dfrac{dy}{dx}=\sqrt{4+2x^{2}}+\dfrac{2x^{2}}{\sqrt{4+2x^{2}}}=\dfrac{4+4x^{2}}{\sqrt{4+2x^{2}}}$。",
     r"$\dfrac{dy}{dx}=\sqrt{4+2x^{2}}+\dfrac{2x^{2}}{\sqrt{4+2x^{2}}}=\dfrac{4+4x^{2}}{\sqrt{4+2x^{2}}}$."),
    ("(a) 二阶导", "(a) Second derivative",
     r"$\dfrac{d^{2}y}{dx^{2}}=\dfrac{8x\sqrt{4+2x^{2}}-4(1+x^{2})\cdot\frac{2x}{\sqrt{4+2x^{2}}}}{4+2x^{2}}=\dfrac{8x(3+x^{2})}{(4+2x^{2})^{3/2}}$。",
     r"$\dfrac{d^{2}y}{dx^{2}}=\dfrac{8x\sqrt{4+2x^{2}}-4(1+x^{2})\cdot\frac{2x}{\sqrt{4+2x^{2}}}}{4+2x^{2}}=\dfrac{8x(3+x^{2})}{(4+2x^{2})^{3/2}}$."),
    ("(b) 参数", "(b) Parameters",
     r"$a=2c^{2}$，故 $A(2c^{2},0)$、$C(0,c)$。",
     r"$a=2c^{2}$, so $A(2c^{2},0)$ and $C(0,c)$."),
    ("(b) 面积", "(b) Areas",
     r"$P=\displaystyle\int_{0}^{c}2y^{2}dy=\dfrac{2c^{3}}{3}$，$Q=\displaystyle\int_{0}^{c}(2c^{2}-2y^{2})dy=\dfrac{4c^{3}}{3}$，故 $P:Q=1:2$。",
     r"$P=\displaystyle\int_{0}^{c}2y^{2}dy=\dfrac{2c^{3}}{3}$ and $Q=\displaystyle\int_{0}^{c}(2c^{2}-2y^{2})dy=\dfrac{4c^{3}}{3}$, so $P:Q=1:2$.")],
   parts=[("(a)", "6%", r"如果 $y=x\sqrt{4+2x^{2}}$，求 $\dfrac{dy}{dx}$ 和 $\dfrac{d^{2}y}{dx^{2}}$。",
           r"If $y=x\sqrt{4+2x^{2}}$, find $\dfrac{dy}{dx}$ and $\dfrac{d^{2}y}{dx^{2}}$."),
          ("(b)", "4%", r"已知 $B(a,c)$ 在曲线 $x=2y^{2}$ 上。如果 $AB$ 平行于 $y$ 轴，$BC$ 平行于 $x$ 轴，证明 $P$ 区域的面积与 $Q$ 区域的面积之比为 $1:2$。",
           r"$B(a,c)$ lies on $x=2y^{2}$. If $AB$ is parallel to the $y$-axis and $BC$ to the $x$-axis, prove that the areas of $P$ and $Q$ are in the ratio $1:2$.")],
   figure={"src": "fig-q12b.svg", "alt": "曲线 x=2y²、矩形 OACB 以及 P、Q 两个区域",
           "caption": "曲线 $x=2y^{2}$ 与区域 $P$、$Q$", "captionEn": "The curve $x=2y^{2}$ with regions $P$ and $Q$"})


# 去掉题干里对子题的原样复述
import re as _re
for _q in QS:
    for _p in _q.get("parts", []):
        _q["zh"] = _q["zh"].replace(_p["zh"], "")
        _q["en"] = _q["en"].replace(_p["en"], "")
    _q["zh"] = _re.sub(r"[ \t]+", " ", _q["zh"]).replace("\n ", "\n").strip()
    _q["en"] = _re.sub(r"[ \t]+", " ", _q["en"]).replace("\n ", "\n").strip()
    if len(_q["zh"]) < 6:
        _q["zh"] = ""
    if len(_q["en"]) < 6:
        _q["en"] = ""

for _q in QS:
    if _q["label"] in ("3", "6", "7", "8", "9", "10", "12") and _q.get("section") in ("p2jia", "p2yi4"):
        _q["zh"] = ""
        _q["en"] = ""
    if _q["label"] == "11" and _q.get("section") == "p2yi4":
        _q["zh"] = r"已知地球上三点 $P(50^{\circ}N,40^{\circ}E)$、$Q(50^{\circ}N,100^{\circ}E)$ 和 $R$，$QR$ 是 $50^{\circ}N$ 纬圈的直径。"
        _q["en"] = r"Three points on the Earth are $P(50^{\circ}N,40^{\circ}E)$, $Q(50^{\circ}N,100^{\circ}E)$ and $R$, where $QR$ is a diameter of the $50^{\circ}N$ circle of latitude."
for _q in QS:
    if _q.get("no") == 18 and not _q.get("section"):
        _bs = chr(92)
        _body = _bs + "begin{cases}x(x-5)>6" + _bs*2 + " 12+x-x^{2}>0" + _bs + "end{cases}"
        _q["zh"] = "不等式组 $" + _body + "$ 的解集为（　）。"
        _q["en"] = "The solution set of $" + _body + "$ is ( )."
    if _q.get("no") == 19 and not _q.get("section"):
        _b = chr(92)
        _q["zh"] = ("在 $" + _b + "triangle ABC$ 中，$AC=3" + _b + "sqrt2$ cm，" +
                    "$" + _b + "angle A=105^{" + _b + "circ}$，$" + _b + "angle B=30^{" + _b + "circ}$，" +
                    "则 $" + _b + "triangle ABC$ 的面积为（　）。")
        _q["en"] = ("In $" + _b + "triangle ABC$, $AC=3" + _b + "sqrt2$ cm, " +
                    "$" + _b + "angle A=105^{" + _b + "circ}$ and $" + _b + "angle B=30^{" + _b + "circ}$. " +
                    "The area of $" + _b + "triangle ABC$ is ( ).")

with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "data", "questions-2024-peihua-I.json"), "w", encoding="utf-8") as f:
    json.dump({"paper": "2024-peihua-I", "questions": QS}, f, ensure_ascii=False, indent=1)
print("wrote", len(QS), "questions")
