# -*- coding: utf-8 -*-
"""生成 2023 巴生滨华中学 高级数学 毕业考 的题目 JSON"""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "2023-pinhua"

QS = []


def mcq(no, page, topic, topicZh, topicEn, zh, en, opts, ans, hint, hintEn, sol, solEn,
        figure=None, opten=None, issue=None, issueEn=None):
    q = {
        "no": no, "label": str(no), "page": page,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "zh": zh, "en": en,
        "options": opten if opten else opts,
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


# ==================== 试卷一 ====================
mcq(1, 1, "polynomials", "多项式除法与余式定理", "Remainder theorem and polynomial division",
    "已知多项式 $p(x)=2x^{3}-kx^{2}+3x-6$ 除以 $(x+2)$ 所得的余式为 $-40$，求当 $p(x)$ 除以 $(x^{2}-x-3)$ 时，所得的余式。",
    "Given that the polynomial $p(x)=2x^{3}-kx^{2}+3x-6$ leaves a remainder of $-40$ when divided by $(x+2)$, find the remainder when $p(x)$ is divided by $(x^{2}-x-3)$.",
    ["$2x+5$", "$8x-9$", "$14x+9$", "$9x-10$"], 1,
    "先用余式定理由 $p(-2)=-40$ 定出 $k$，再作长除法。",
    "Use the remainder theorem with $p(-2)=-40$ to find $k$, then do long division.",
    "$p(-2)=2(-8)-4k-6-6=-4k-28=-40$，故 $k=3$，即 $p(x)=2x^{3}-3x^{2}+3x-6$。除以 $x^{2}-x-3$ 得商 $2x-1$，余式 $(8x-9)$。故选 B。",
    "$p(-2)=-16-4k-12=-4k-28=-40$, so $k=3$ and $p(x)=2x^{3}-3x^{2}+3x-6$. Dividing by $x^{2}-x-3$ gives quotient $2x-1$ and remainder $8x-9$. Answer B.")

mcq(2, 1, "quadratics", "一元二次方程的根", "Roots of a quadratic equation",
    "若一元二次方程式 $16x^{2}+ax+1=0$ 的一个实根是另一实根的立方，则 $a$ 的可能值为",
    "If one real root of the quadratic equation $16x^{2}+ax+1=0$ is the cube of the other real root, the possible values of $a$ are",
    ["$-10$ 或 $10$", "$-6$ 或 $-10$", "$8$ 或 $-8$", "$-6$ 或 $10$"], 0,
    "设两根为 $r$ 与 $r^{3}$，用两根之积 $r^{4}=\\dfrac{1}{16}$ 求 $r$。",
    "Let the roots be $r$ and $r^{3}$; use the product $r^{4}=\\dfrac{1}{16}$ to find $r$.",
    "设两根为 $r$、$r^{3}$，则 $r\\cdot r^{3}=r^{4}=\\dfrac{1}{16}\\Rightarrow r=\\pm\\dfrac12$。两根之和 $r+r^{3}=-\\dfrac{a}{16}$：当 $r=\\dfrac12$ 时和 $=\\dfrac58$，得 $a=-10$；当 $r=-\\dfrac12$ 时和 $=-\\dfrac58$，得 $a=10$。故选 A。",
    "Let the roots be $r$ and $r^{3}$. Then $r^{4}=\\dfrac{1}{16}$, so $r=\\pm\\dfrac12$. Since $r+r^{3}=-\\dfrac{a}{16}$: for $r=\\dfrac12$ the sum is $\\dfrac58$ giving $a=-10$; for $r=-\\dfrac12$ the sum is $-\\dfrac58$ giving $a=10$. Answer A.")

mcq(3, 1, "binomial", "二项式定理", "Binomial theorem",
    "已知 $\\left(x^{2}-\\dfrac{2a}{x^{3}}\\right)^{6}$ 的展开式中的 $x^{7}$ 项系数为 $-48$，求 $a$ 之值。",
    "In the expansion of $\\left(x^{2}-\\dfrac{2a}{x^{3}}\\right)^{6}$ the coefficient of the term in $x^{7}$ is $-48$. Find the value of $a$.",
    ["$-8$", "$8$", "$-4$", "$4$"], 3,
    "第 $r+1$ 项的指数为 $12-5r$，令其等于 7。",
    "The $(r+1)$-th term has index $12-5r$; set it equal to 7.",
    "通项 $T_{r+1}=C(6,r)(x^{2})^{6-r}\\left(-\\dfrac{2a}{x^{3}}\\right)^{r}$，$x$ 的指数为 $12-5r$。令 $12-5r=7$ 得 $r=1$，系数为 $6\\times(-2a)=-12a=-48$，故 $a=4$。故选 D。",
    "The general term is $T_{r+1}=C(6,r)(x^{2})^{6-r}\\left(-\\dfrac{2a}{x^{3}}\\right)^{r}$ with index $12-5r$. Setting $12-5r=7$ gives $r=1$, so the coefficient is $-12a=-48$, hence $a=4$. Answer D.")

mcq(4, 1, "inequalities", "分式不等式", "Fractional inequalities",
    "解不等式 $\\dfrac{1}{2-x}\\le\\dfrac{1}{x-3}$。",
    "Solve the inequality $\\dfrac{1}{2-x}\\le\\dfrac{1}{x-3}$.",
    ["$x\\le\\dfrac52$ 或 $x>3$", "$\\dfrac12<x<\\dfrac52$", "$2<x\\le\\dfrac52$ 或 $x>3$", "$2<x<\\dfrac52$"], 2,
    "移项通分，注意分母 $2-x$ 与 $x-3$ 的符号变化。",
    "Bring to one side and combine; watch the signs of $2-x$ and $x-3$.",
    "移项得 $\\dfrac{1}{2-x}-\\dfrac{1}{x-3}=\\dfrac{x-3-(2-x)}{(2-x)(x-3)}=\\dfrac{2x-5}{(2-x)(x-3)}\\le0$，即 $\\dfrac{2x-5}{(x-2)(x-3)}\\ge0$。临界点 $2,\\dfrac52,3$，用符号表得 $2<x\\le\\dfrac52$ 或 $x>3$。故选 C。",
    "Bringing to one side gives $\\dfrac{2x-5}{(2-x)(x-3)}\\le0$, i.e. $\\dfrac{2x-5}{(x-2)(x-3)}\\ge0$. With critical points $2,\\dfrac52,3$ a sign chart gives $2<x\\le\\dfrac52$ or $x>3$. Answer C.")

mcq(5, 1, "logarithms", "对数的换底", "Change of base",
    "已知 $\\log_{a}x=2$，$\\log_{b}x=3$，$\\log_{c}x=5$，求 $\\log_{abc}x$ 之值。",
    "Given $\\log_{a}x=2$, $\\log_{b}x=3$ and $\\log_{c}x=5$, find the value of $\\log_{abc}x$.",
    ["$30$", "$\\dfrac{31}{30}$", "$\\dfrac{30}{31}$", "$\\dfrac{1}{30}$"], 1,
    "$\\log_{abc}x=\\dfrac{1}{\\log_{x}a+\\log_{x}b+\\log_{x}c}$。",
    "$\\log_{abc}x=\\dfrac{1}{\\log_{x}a+\\log_{x}b+\\log_{x}c}$.",
    "$\\log_{x}a=\\dfrac12$，$\\log_{x}b=\\dfrac13$，$\\log_{x}c=\\dfrac15$，故 $\\log_{abc}x=\\dfrac{1}{\\dfrac12+\\dfrac13+\\dfrac15}=\\dfrac{1}{31/30}=\\dfrac{30}{31}$。故选 C。",
    "$\\log_{x}a=\\dfrac12$, $\\log_{x}b=\\dfrac13$, $\\log_{x}c=\\dfrac15$, so $\\log_{abc}x=\\dfrac{1}{\\frac12+\\frac13+\\frac15}=\\dfrac{30}{31}$. Answer C.")

mcq(6, 1, "determinants", "行列式的性质", "Properties of determinants",
    "若 $\\begin{vmatrix}a&b&c\\\\x&y&z\\\\p&q&r\\end{vmatrix}=4$，求 $\\begin{vmatrix}a+2x&b+2y&c+2z\\\\p&q&r\\\\x-3p&y-3q&z-3r\\end{vmatrix}$ 之值。",
    "If $\\begin{vmatrix}a&b&c\\\\x&y&z\\\\p&q&r\\end{vmatrix}=4$, find the value of $\\begin{vmatrix}a+2x&b+2y&c+2z\\\\p&q&r\\\\x-3p&y-3q&z-3r\\end{vmatrix}$.",
    ["$4$", "$3$", "$5$", "$-4$"], 3,
    "用行的线性性质拆开，只有一项不为零。",
    "Expand by linearity of rows; only one term survives.",
    "第 1 行减去 $2\\times$第 3 行得 $(a,b,c)$，第 3 行加 $3\\times$第 2 行得 $(x,y,z)$，两步都不改变行列式，故原式 $=\\begin{vmatrix}a&b&c\\\\p&q&r\\\\x&y&z\\end{vmatrix}$。交换第 2、3 行需变号，与 $\\begin{vmatrix}a&b&c\\\\x&y&z\\\\p&q&r\\end{vmatrix}=4$ 比较共换两次，故其值为 $-4$。故选 D。",
    "Subtract $2\\times$row 3 from row 1 and add $3\\times$row 2 to row 3 (neither changes the value); the determinant is $\\begin{vmatrix}a&b&c\\\\p&q&r\\\\x&y&z\\end{vmatrix}$. Two row swaps give $-4$, since the original determinant is $4$. Answer D.")

mcq(7, 1, "sequences", "数列的前 n 项和", "Sum of the first $n$ terms",
    "已知一数列的首 $n$ 项之和为 $S_{n}=n(n+5)$，则其通项 $a_{n}$ 为",
    "The sum of the first $n$ terms of a sequence is $S_{n}=n(n+5)$. Its general term $a_{n}$ is",
    ["$2(n+2)$", "$2(n+3)$", "$2(4n-1)$", "无法确定 Cannot be determined"], 0,
    "$a_{n}=S_{n}-S_{n-1}$（$n\\ge2$），再验证 $n=1$。",
    "$a_{n}=S_{n}-S_{n-1}$ for $n\\ge2$; then check $n=1$.",
    "$a_{n}=n^{2}+5n-[(n-1)^{2}+5(n-1)]=n^{2}+5n-(n^{2}+3n-4)=2n+4=2(n+2)$；又 $a_{1}=S_{1}=6=2(1+2)$，故对所有 $n$ 成立。故选 A。",
    "$a_{n}=n^{2}+5n-[(n-1)^{2}+5(n-1)]=2n+4=2(n+2)$; also $a_{1}=S_{1}=6=2(1+2)$, so it holds for all $n$. Answer A.",
    opten=["$2(n+2)$", "$2(n+3)$", "$2(4n-1)$", {"zh": "无法确定", "en": "Cannot be determined"}])

mcq(8, 2, "triangles", "正弦定理与三角形面积", "Sine rule and area of a triangle",
    "已知三角形 $ABC$ 的面积为 $\\dfrac{25\\sqrt3}{2}\\ \\text{cm}^{2}$，$\\angle C=60^{\\circ}$ 与 $BC=5\\ \\text{cm}$，则 $\\angle A$ 之大小为",
    "The area of triangle $ABC$ is $\\dfrac{25\\sqrt3}{2}\\ \\text{cm}^{2}$ with $\\angle C=60^{\\circ}$ and $BC=5\\ \\text{cm}$. The size of $\\angle A$ is",
    ["$120^{\\circ}$", "$75^{\\circ}$", "$30^{\\circ}$ 或 $150^{\\circ}$", "$30^{\\circ}$"], 3,
    "先用面积公式求 $AC$，再用正弦定理求 $\\sin A$，最后检验。",
    "Find $AC$ from the area formula, then $\\sin A$ by the sine rule, and check.",
    "面积 $=\\dfrac12(AC)(BC)\\sin60^{\\circ}=\\dfrac12(AC)(5)\\dfrac{\\sqrt3}{2}=\\dfrac{25\\sqrt3}{2}\\Rightarrow AC=10$。由余弦定理 $AB^{2}=10^{2}+5^{2}-2(10)(5)\\cos60^{\\circ}=75$，$AB=5\\sqrt3$。正弦定理：$\\sin A=\\dfrac{BC\\sin C}{AB}=\\dfrac{5\\cdot\\frac{\\sqrt3}{2}}{5\\sqrt3}=\\dfrac12$，得 $A=30^{\\circ}$ 或 $150^{\\circ}$；但 $150^{\\circ}+60^{\\circ}>180^{\\circ}$，故 $A=30^{\\circ}$。故选 D。",
    "Area $=\\dfrac12(AC)(5)\\sin60^{\\circ}=\\dfrac{25\\sqrt3}{2}$ gives $AC=10$. By the cosine rule $AB^{2}=100+25-50=75$, so $AB=5\\sqrt3$. Then $\\sin A=\\dfrac{5\\sin60^{\\circ}}{5\\sqrt3}=\\dfrac12$, so $A=30^{\\circ}$ or $150^{\\circ}$; $A=150^{\\circ}$ is impossible since $150^{\\circ}+60^{\\circ}>180^{\\circ}$. Answer D.")

mcq(9, 2, "spherical", "纬线上的距离", "Distance along a parallel of latitude",
    "一辆飞机沿着南纬从 $A(60^{\\circ}\\text{S},30^{\\circ}\\text{W})$ 向东飞行至 $B(60^{\\circ}\\text{S},40^{\\circ}\\text{E})$，再向正北飞行至 $C(20^{\\circ}\\text{N},40^{\\circ}\\text{E})$。若飞行速率为每小时 480 海里，求其全程的飞行时间。",
    "An aeroplane flies east along the parallel $60^{\\circ}\\text{S}$ from $A(60^{\\circ}\\text{S},30^{\\circ}\\text{W})$ to $B(60^{\\circ}\\text{S},40^{\\circ}\\text{E})$, then due north to $C(20^{\\circ}\\text{N},40^{\\circ}\\text{E})$. If it flies at 480 knots, find the total flying time.",
    ["$14.38$ 小时", "$18.75$ 小时", "$9.38$ 小时", "$10.63$ 小时"], 0,
    "在纬度 $60^{\\circ}$ 上每经度 $=60\\cos60^{\\circ}$ 海里；沿经线每度 $=60$ 海里。",
    "On the parallel $60^{\\circ}$, one degree of longitude is $60\\cos60^{\\circ}$ nautical miles; along a meridian one degree is $60$ nautical miles.",
    "经度差 $=70^{\\circ}$，$AB=70\\times60\\cos60^{\\circ}=2100$ 海里；纬度差 $=80^{\\circ}$，$BC=80\\times60=4800$ 海里。总航程 $=6900$ 海里，时间 $=\\dfrac{6900}{480}=14.375\\approx14.38$ 小时。故选 A。",
    "The longitude difference is $70^{\\circ}$, so $AB=70\\times60\\cos60^{\\circ}=2100$ n mi; the latitude difference is $80^{\\circ}$, so $BC=80\\times60=4800$ n mi. Total $6900$ n mi, time $=\\dfrac{6900}{480}=14.375\\approx14.38$ hours. Answer A.",
    opten=[{"zh": "14.38 小时", "en": "14.38 hours"}, {"zh": "18.75 小时", "en": "18.75 hours"}, {"zh": "9.38 小时", "en": "9.38 hours"}, {"zh": "10.63 小时", "en": "10.63 hours"}])

mcq(10, 2, "sectors", "扇形的弧长与周长", "Arc length and perimeter of a sector",
    "图 1 所示为一个以 $O$ 为圆心的扇形 $AOB$，其中 $AP=PB=PO=10\\ \\text{cm}$，$\\angle APB=120^{\\circ}$。求阴影部分的周长。",
    "Figure 1 shows a sector $AOB$ with centre $O$, where $AP=PB=PO=10\\ \\text{cm}$ and $\\angle APB=120^{\\circ}$. Find the perimeter of the shaded region.",
    ["$\\left(20+\\dfrac{5\\sqrt3\\pi}{6}\\right)\\ \\text{cm}$", "$\\left(20+\\dfrac{20\\pi}{3}\\right)\\ \\text{cm}$",
     "$\\left(20+\\dfrac{10\\sqrt3\\pi}{3}\\right)\\ \\text{cm}$", "$\\left(20+\\dfrac{5\\sqrt3\\pi}{3}\\right)\\ \\text{cm}$"], 2,
    "$A,B,O$ 都在以 $P$ 为圆心、半径 10 的圆上，先求扇形半径与圆心角。",
    "$A,B,O$ all lie on the circle with centre $P$ and radius 10; find the radius and angle of the sector first.",
    "因 $PA=PB=PO=10$，$A,B,O$ 都在以 $P$ 为圆心、半径 10 的圆上。$\\angle APB=120^{\\circ}$ 是该圆的圆心角，故弦 $AB=2(10)\\sin60^{\\circ}=10\\sqrt3$；而 $O$ 在大弧上，故圆周角 $\\angle AOB=\\dfrac12(120^{\\circ})=60^{\\circ}$。在扇形中 $OA=OB=R$，$\\triangle AOB$ 为等边三角形，$R=AB=10\\sqrt3$。于是弧 $AB=R\\theta=10\\sqrt3\\cdot\\dfrac{\\pi}{3}=\\dfrac{10\\sqrt3\\pi}{3}$。阴影周长 $=PA+PB+$弧 $AB=20+\\dfrac{10\\sqrt3\\pi}{3}\\approx 38.14\\ \\text{cm}$。故选 C。",
    "$PA=PB=PO=10$ puts $A,B,O$ on the circle with centre $P$, radius 10. The angle $\\angle APB=120^{\\circ}$ is central, so $AB=2(10)\\sin60^{\\circ}=10\\sqrt3$; as $O$ lies on the major arc, the inscribed $\\angle AOB=60^{\\circ}$. Then $\\triangle AOB$ is equilateral with $OA=OB=R=AB=10\\sqrt3$, and arc $AB=R\\cdot\\dfrac{\\pi}{3}=\\dfrac{10\\sqrt3\\pi}{3}$. The perimeter is $10+10+\\dfrac{10\\sqrt3\\pi}{3}=20+\\dfrac{10\\sqrt3\\pi}{3}$. Answer C.",
    figure={"src": "fig-s10.svg", "alt": "扇形 AOB 与阴影区域", "caption": "图 1（Q10）", "captionEn": "Figure 1 (Q10)"},
    issue="原卷阴影区域由 $PA$、$PB$ 与弧 $AB$ 围成。由 $PA=PB=PO=10$ 可定出扇形半径 $OA=10\\sqrt3$ 与圆心角 $\\angle AOB=60^{\\circ}$，据此求得周长为 $20+\\dfrac{10\\sqrt3\\pi}{3}$。",
    issueEn="The shaded region is bounded by $PA$, $PB$ and arc $AB$. From $PA=PB=PO=10$ we get $OA=10\\sqrt3$ and $\\angle AOB=60^{\\circ}$, giving a perimeter of $20+\\dfrac{10\\sqrt3\\pi}{3}$.")

mcq(11, 2, "trig-equations", "三角方程", "Trigonometric equations",
    "求方程式 $2(\\cos x+\\sin x)=\\dfrac{1}{\\cos x-\\sin x}$ 在区间 $0^{\\circ}<x<360^{\\circ}$ 内所有解之和。",
    "Find the sum of all roots of $2(\\cos x+\\sin x)=\\dfrac{1}{\\cos x-\\sin x}$ in the interval $0^{\\circ}<x<360^{\\circ}$.",
    ["$360^{\\circ}$", "$720^{\\circ}$", "$600^{\\circ}$", "$180^{\\circ}$"], 1,
    "两边乘 $(\\cos x-\\sin x)$，得 $2\\cos2x=1$。",
    "Multiply both sides by $(\\cos x-\\sin x)$ to get $2\\cos2x=1$.",
    "因 $(\\cos x+\\sin x)(\\cos x-\\sin x)=\\cos^{2}x-\\sin^{2}x=\\cos2x$，原式化为 $2\\cos2x=1$，即 $\\cos2x=\\dfrac12$。$2x=60^{\\circ},300^{\\circ},420^{\\circ},660^{\\circ}$，故 $x=30^{\\circ},150^{\\circ},210^{\\circ},330^{\\circ}$，其和 $=720^{\\circ}$。故选 B。",
    "Since $(\\cos x+\\sin x)(\\cos x-\\sin x)=\\cos2x$, the equation becomes $2\\cos2x=1$, i.e. $\\cos2x=\\dfrac12$. Then $2x=60^{\\circ},300^{\\circ},420^{\\circ},660^{\\circ}$, so $x=30^{\\circ},150^{\\circ},210^{\\circ},330^{\\circ}$ and their sum is $720^{\\circ}$. Answer B.")

mcq(12, 2, "circles", "圆的方程式", "Equation of a circle",
    "已知一圆经过两点 $(1,1)$、$(1,-1)$，且 $x=2$ 是此圆的切线方程式，求此圆的方程式。",
    "A circle passes through $(1,1)$ and $(1,-1)$, and the line $x=2$ is a tangent to the circle. Find the equation of the circle.",
    ["$x^{2}+y^{2}-2y=0$", "$x^{2}+y^{2}-x-y=0$", "$x^{2}+y^{2}-2x=0$", "$x^{2}+y^{2}=2$"], 2,
    "圆心在 $y=0$ 上，设为 $(h,0)$；切线与圆心距离等于半径。",
    "The centre lies on $y=0$, say $(h,0)$; the distance to the tangent equals the radius.",
    "两点的垂直平分线为 $y=0$，设圆心 $(h,0)$，半径 $r$。由切线 $x=2$ 得 $r=|2-h|$；由点 $(1,1)$ 得 $r^{2}=(h-1)^{2}+1$。于是 $(2-h)^{2}=(h-1)^{2}+1\\Rightarrow h^{2}-4h+4=h^{2}-2h+2$，得 $h=1$，$r=1$。圆为 $(x-1)^{2}+y^{2}=1$，即 $x^{2}+y^{2}-2x=0$。故选 C。",
    "The perpendicular bisector of the chord is $y=0$; let the centre be $(h,0)$ with radius $r$. Tangency to $x=2$ gives $r=|2-h|$, and $(1,1)$ gives $r^{2}=(h-1)^{2}+1$. Hence $(2-h)^{2}=(h-1)^{2}+1$, so $h=1$, $r=1$, and the circle is $x^{2}+y^{2}-2x=0$. Answer C.")

mcq(13, 2, "coordinates", "外分点的坐标", "Point dividing a segment externally",
    "已知两点 $A(a,2b)$，$B(2a,b)$，点 $Q$ 外分 $AB$ 使得 $AQ:QB=4:3$，求点 $Q$ 之坐标。",
    "Given $A(a,2b)$ and $B(2a,b)$, the point $Q$ divides $AB$ externally with $AQ:QB=4:3$. Find the coordinates of $Q$.",
    ["$(5b,-2a)$", "$(-2b,5a)$", "$(-2a,5b)$", "$(5a,-2b)$"], 3,
    "外分公式 $Q=\\dfrac{mA-nB}{m-n}$，其中 $m=4$，$n=3$。",
    "For external division $Q=\\dfrac{mA-nB}{m-n}$ with $m=4$, $n=3$.",
    "$Q=\\dfrac{4A-3B}{4-3}=(4a-6a,\\ 8b-3b)=(-2a,5b)$。故选 C。",
    "$Q=\\dfrac{4A-3B}{1}=(4a-6a,\\ 8b-3b)=(-2a,5b)$. Answer C.")

# Q14：原卷扫描被灰色块遮挡，题干不可辨，故未收录

mcq(15, 3, "permutations", "圆排列", "Circular permutations",
    "5 男 5 女围着一个圆桌而坐，若要求男女相间而坐，问有多少种坐法？",
    "Five men and five women sit around a round table. In how many ways can they be seated so that men and women alternate?",
    ["576", "2880", "14400", "5760"], 1,
    "先排 5 位男生成环，再在 5 个空位插入 5 位女生。",
    "Arrange the five men in a circle, then place the five women in the five gaps.",
    "5 位男生环排 $(5-1)!=24$ 种；5 位女生插入 5 个空位有 $5!=120$ 种。共 $24\\times120=2880$ 种。故选 B。",
    "The five men form a circle in $(5-1)!=24$ ways; the five women fill the five gaps in $5!=120$ ways. Total $24\\times120=2880$. Answer B.")

mcq(16, 3, "functions", "复合函数与定义域", "Composite functions and domains",
    "已知函数 $f(x)=x^{2}+3$，$g(x)=\\log_{10}(x-3)$。若合成函数 $g\\circ f(x)$ 存在，则以下哪一个 $g\\circ f(x)$ 的解析式是**不正确**的？",
    "Given $f(x)=x^{2}+3$ and $g(x)=\\log_{10}(x-3)$. If the composite $g\\circ f(x)$ exists, which of the following expressions for $g\\circ f(x)$ is **incorrect**?",
    ["$2\\log_{10}|x|$", "$2\\log_{10}x$", "$\\log_{10}x^{2}$", "$\\dfrac12\\log_{10}x^{4}$"], 1,
    "$g\\circ f(x)=\\log_{10}x^{2}$，其定义域为 $x\\ne0$，须写作 $2\\log_{10}|x|$。",
    "$g\\circ f(x)=\\log_{10}x^{2}$ has domain $x\\ne0$, so it must be written $2\\log_{10}|x|$.",
    "$g\\circ f(x)=\\log_{10}(x^{2}+3-3)=\\log_{10}x^{2}=2\\log_{10}|x|$，定义域 $x\\ne0$。选项 A、C、D 都等于 $2\\log_{10}|x|$；只有 B 的定义域是 $x>0$，与合成函数的定义域不符，故 B 不正确。故选 B。",
    "$g\\circ f(x)=\\log_{10}(x^{2}+3-3)=\\log_{10}x^{2}=2\\log_{10}|x|$ with domain $x\\ne0$. Options A, C and D all equal $2\\log_{10}|x|$; only B has domain $x>0$, which does not match the composite, so B is incorrect. Answer B.")

mcq(17, 3, "limits", "极限", "Limits",
    "求 $\\lim\\limits_{x\\to2}\\left(\\dfrac{1}{x-2}-\\dfrac{4}{x^{2}-4}\\right)$。",
    "Evaluate $\\lim\\limits_{x\\to2}\\left(\\dfrac{1}{x-2}-\\dfrac{4}{x^{2}-4}\\right)$.",
    ["$\\dfrac{6}{25}$", "$0.249$", "$\\dfrac14$", "不存在 Does not exist"], 2,
    "通分后约去 $x-2$。",
    "Combine into one fraction and cancel $x-2$.",
    "原式 $=\\lim\\limits_{x\\to2}\\dfrac{(x+2)-4}{(x-2)(x+2)}=\\lim\\limits_{x\\to2}\\dfrac{x-2}{(x-2)(x+2)}=\\lim\\limits_{x\\to2}\\dfrac{1}{x+2}=\\dfrac14$。故选 C。",
    "The expression equals $\\lim\\limits_{x\\to2}\\dfrac{(x+2)-4}{(x-2)(x+2)}=\\lim\\limits_{x\\to2}\\dfrac{1}{x+2}=\\dfrac14$. Answer C.",
    opten=["$\\dfrac{6}{25}$", "$0.249$", "$\\dfrac14$", {"zh": "不存在", "en": "Does not exist"}])

mcq(18, 3, "derivatives", "积的求导法则", "Product rule",
    "已知 $f(x)=x^{2}\\sin^{3}x$，求 $f'\\left(\\dfrac{\\pi}{2}\\right)$。",
    "Given $f(x)=x^{2}\\sin^{3}x$, find $f'\\left(\\dfrac{\\pi}{2}\\right)$.",
    ["$-\\pi$", "$\\dfrac{\\pi}{2}$", "$2\\pi$", "$\\pi$"], 3,
    "$f'(x)=2x\\sin^{3}x+3x^{2}\\sin^{2}x\\cos x$。",
    "$f'(x)=2x\\sin^{3}x+3x^{2}\\sin^{2}x\\cos x$.",
    "$f'(x)=2x\\sin^{3}x+x^{2}\\cdot3\\sin^{2}x\\cos x$。在 $x=\\dfrac{\\pi}{2}$ 时 $\\sin=1$、$\\cos=0$，故 $f'\\left(\\dfrac{\\pi}{2}\\right)=2\\left(\\dfrac{\\pi}{2}\\right)(1)+0=\\pi$。故选 D。",
    "$f'(x)=2x\\sin^{3}x+3x^{2}\\sin^{2}x\\cos x$. At $x=\\dfrac{\\pi}{2}$, $\\sin=1$ and $\\cos=0$, so $f'\\left(\\dfrac{\\pi}{2}\\right)=\\pi$. Answer D.")

mcq(19, 3, "integration", "定积分", "Definite integrals",
    "已知 $\\dfrac{d}{dx}\\left(\\dfrac{3x^{2}}{x^{2}+2}\\right)=\\dfrac{12x}{(x^{2}+2)^{2}}$，求 $\\int_{0}^{m}\\dfrac{4x}{(x^{2}+2)^{2}}\\,dx$ 之值。",
    "Given $\\dfrac{d}{dx}\\left(\\dfrac{3x^{2}}{x^{2}+2}\\right)=\\dfrac{12x}{(x^{2}+2)^{2}}$, find $\\int_{0}^{m}\\dfrac{4x}{(x^{2}+2)^{2}}\\,dx$.",
    ["$\\dfrac{m^{2}}{3(m^{2}+2)}$", "$\\dfrac{m^{2}}{m^{2}+2}$", "$\\dfrac{3m^{2}}{m^{2}+2}$", "$\\dfrac{12m^{2}}{m^{2}+2}$"], 1,
    "把被积函数写成 $\\dfrac13\\times\\dfrac{12x}{(x^{2}+2)^{2}}$。",
    "Write the integrand as $\\dfrac13\\times\\dfrac{12x}{(x^{2}+2)^{2}}$.",
    "$\\int_{0}^{m}\\dfrac{4x}{(x^{2}+2)^{2}}dx=\\dfrac13\\int_{0}^{m}\\dfrac{12x}{(x^{2}+2)^{2}}dx=\\dfrac13\\left[\\dfrac{3x^{2}}{x^{2}+2}\\right]_{0}^{m}=\\dfrac{m^{2}}{m^{2}+2}$。故选 B。",
    "$\\int_{0}^{m}\\dfrac{4x}{(x^{2}+2)^{2}}dx=\\dfrac13\\left[\\dfrac{3x^{2}}{x^{2}+2}\\right]_{0}^{m}=\\dfrac{m^{2}}{m^{2}+2}$. Answer B.")

mcq(20, 4, "integration", "定积分与面积", "Definite integrals and area",
    "图 2 所示的阴影部分是由曲线 $y=f(x)$ 与直线 $y=x-3$ 所围成。若阴影部分的面积为 $A$ 平方单位，求 $\\int_{\\frac12}^{3}f(x)\\,dx$ 的值。",
    "The shaded region in Figure 2 is bounded by the curve $y=f(x)$ and the line $y=x-3$. If its area is $A$ square units, find the value of $\\int_{\\frac12}^{3}f(x)\\,dx$.",
    ["$-\\dfrac{25}{8}-A$", "$A-\\dfrac{25}{8}$", "$\\dfrac{25}{8}-A$", "$A+\\dfrac{25}{8}$"], 0,
    "阴影面积 $=\\int_{\\frac12}^{3}\\left[(x-3)-f(x)\\right]dx$，先算 $\\int_{\\frac12}^{3}(x-3)dx=-\\dfrac{25}{8}$。",
    "The shaded area is $\\int_{\\frac12}^{3}\\left[(x-3)-f(x)\\right]dx$, and $\\int_{\\frac12}^{3}(x-3)dx=-\\dfrac{25}{8}$.",
    "在 $\\left[\\dfrac12,3\\right]$ 上曲线在直线下方，故 $A=\\int_{\\frac12}^{3}(x-3)dx-\\int_{\\frac12}^{3}f(x)dx$。而 $\\int_{\\frac12}^{3}(x-3)dx=\\left[\\dfrac{(x-3)^{2}}{2}\\right]_{\\frac12}^{3}=0-\\dfrac{25}{8}=-\\dfrac{25}{8}$，所以 $\\int_{\\frac12}^{3}f(x)dx=-\\dfrac{25}{8}-A$。故选 A。",
    "On $\\left[\\dfrac12,3\\right]$ the curve lies below the line, so $A=\\int_{\\frac12}^{3}(x-3)dx-\\int_{\\frac12}^{3}f(x)dx$. Since $\\int_{\\frac12}^{3}(x-3)dx=\\left[\\dfrac{(x-3)^{2}}{2}\\right]_{\\frac12}^{3}=-\\dfrac{25}{8}$, we get $\\int_{\\frac12}^{3}f(x)dx=-\\dfrac{25}{8}-A$. Answer A.",
    figure={"src": "fig-s20.svg", "alt": "曲线 y=f(x) 与直线 y=x-3 围成的阴影区域", "caption": "图 2（Q20）", "captionEn": "Figure 2 (Q20)"})

# ==================== 试卷二 甲组 ====================
q2(1, 5, "p2jia", "4%", "polynomials", "多项式的因式分解", "Factorising a cubic",
   [{"label": "(a)", "marks": "2%",
     "zh": "不许使用计算机，将多项式 $6x^{3}+13x^{2}+x-2$ 因式分解。",
     "en": "Without using a calculator, factorise the polynomial $6x^{3}+13x^{2}+x-2$ completely."},
    {"label": "(b)", "marks": "2%",
     "zh": "据此，解方程式 $6x^{3}+13x^{2}+x-2=0$。",
     "en": "Hence solve the equation $6x^{3}+13x^{2}+x-2=0$."}],
   "令 $x=-2$ 代入得零，取因子 $(x+2)$，再用十字相乘分解二次式。",
   "Substituting $x=-2$ gives zero, so take out $(x+2)$, then factorise the quadratic.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$p(-2)=-48+52-2-2=0$，故 $x+2$ 为因子：$6x^{3}+13x^{2}+x-2=(x+2)(6x^{2}+x-1)=(x+2)(3x-1)(2x+1)$。",
     "textEn": "$p(-2)=-48+52-2-2=0$, so $x+2$ is a factor: $6x^{3}+13x^{2}+x-2=(x+2)(6x^{2}+x-1)=(x+2)(3x-1)(2x+1)$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "由 (a)，$x+2=0$、$3x-1=0$ 或 $2x+1=0$，故 $x=-2$、$x=\\dfrac13$ 或 $x=-\\dfrac12$。",
     "textEn": "From (a), $x+2=0$, $3x-1=0$ or $2x+1=0$, giving $x=-2$, $x=\\dfrac13$ or $x=-\\dfrac12$."}])

q2(2, 5, "p2jia", "4%", "solid-geometry", "四面体中的长度与角", "Lengths and an angle in a tetrahedron",
   [{"label": "(a)", "marks": "2%",
     "zh": "求 $AM$ 与 $BM$ 之长（$M$ 是 $CD$ 的中点）。",
     "en": "Find the lengths of $AM$ and $BM$, where $M$ is the midpoint of $CD$."},
    {"label": "(b)", "marks": "2%",
     "zh": "求 $\\angle AMB$。",
     "en": "Find $\\angle AMB$."}],
   "$BCD$ 是边长 6 的等边三角形，$BM$ 为其高；由 $AB\\perp$ 平面 $BCD$ 得 $AB\\perp BM$。",
   "$BCD$ is equilateral with side 6, so $BM$ is its altitude; $AB\\perp$ plane $BCD$ gives $AB\\perp BM$.",
   [{"label": "(a) 先求 $AB$", "labelEn": "(a) Find $AB$ first",
     "text": "$AB\\perp$ 平面 $BCD\\Rightarrow AB\\perp BC$，由 $AC=10$、$BC=6$ 得 $AB=\\sqrt{100-36}=8$。等边三角形高 $BM=6\\sin60^{\\circ}=3\\sqrt3$；$\\triangle ACD$ 中 $AC=AD=10$、$CD=6$，$M$ 为中点，故 $AM=\\sqrt{10^{2}-3^{2}}=\\sqrt{91}$。",
     "textEn": "$AB\\perp$ plane $BCD$ means $AB\\perp BC$, so from $AC=10$ and $BC=6$, $AB=\\sqrt{100-36}=8$. The altitude of the equilateral triangle is $BM=6\\sin60^{\\circ}=3\\sqrt3$; in $\\triangle ACD$ with $AC=AD=10$ and $CD=6$, $M$ is the midpoint, so $AM=\\sqrt{100-9}=\\sqrt{91}$."},
    {"label": "(a) 答案", "labelEn": "(a) Answer",
     "text": "$AM=\\sqrt{91}\\approx9.54\\ \\text{cm}$，$BM=3\\sqrt3\\approx5.20\\ \\text{cm}$。",
     "textEn": "$AM=\\sqrt{91}\\approx9.54\\ \\text{cm}$ and $BM=3\\sqrt3\\approx5.20\\ \\text{cm}$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "因 $AB\\perp$ 平面 $BCD$，$AB\\perp BM$，$\\triangle ABM$ 为直角三角形：$\\tan\\angle AMB=\\dfrac{AB}{BM}=\\dfrac{8}{3\\sqrt3}=\\dfrac{8\\sqrt3}{9}\\approx1.5396$，故 $\\angle AMB\\approx57.0^{\\circ}$。",
     "textEn": "Since $AB\\perp$ plane $BCD$, $AB\\perp BM$ and $\\triangle ABM$ is right-angled: $\\tan\\angle AMB=\\dfrac{8}{3\\sqrt3}\\approx1.5396$, so $\\angle AMB\\approx57.0^{\\circ}$."}],
   figure={"src": "fig-j2.svg", "alt": "四面体 ABCD，M 为 CD 中点", "caption": "图 1（甲 2）", "captionEn": "Figure 1 (Q2)"})

q2(3, 5, "p2jia", "4%", "lines", "直线方程", "Equations of straight lines",
   [{"label": "(a)", "marks": "4%",
     "zh": "求通过点 $P$ 且平行于 $x+3y=0$ 的直线方程式，其中 $P$ 是直线 $5x-y+10=0$ 与 $8x+4y+9=0$ 的交点。",
     "en": "Find the equation of the line through $P$ parallel to $x+3y=0$, where $P$ is the point of intersection of $5x-y+10=0$ and $8x+4y+9=0$."}],
   "先联立两式求 $P$，再设平行线为 $x+3y+c=0$。",
   "Solve the two equations for $P$, then write the parallel line as $x+3y+c=0$.",
   [{"label": "求 $P$", "labelEn": "Find $P$",
     "text": "由 $y=5x+10$ 代入 $8x+4y+9=0$：$8x+20x+40+9=0$，得 $x=-\\dfrac74$，$y=\\dfrac54$，故 $P\\left(-\\dfrac74,\\dfrac54\\right)$。",
     "textEn": "Substituting $y=5x+10$ into $8x+4y+9=0$ gives $28x=-49$, so $x=-\\dfrac74$ and $y=\\dfrac54$, i.e. $P\\left(-\\dfrac74,\\dfrac54\\right)$."},
    {"label": "求直线", "labelEn": "The line",
     "text": "平行于 $x+3y=0$ 的直线为 $x+3y+c=0$。代入 $P$：$-\\dfrac74+\\dfrac{15}{4}+c=0\\Rightarrow c=-2$。故直线为 $x+3y-2=0$。",
     "textEn": "A line parallel to $x+3y=0$ has the form $x+3y+c=0$. Substituting $P$ gives $c=-2$, so the line is $x+3y-2=0$."}])

q2(4, 5, "p2jia", "4%", "statistics", "平均数与标准差", "Mean and standard deviation",
   [{"label": "(a)", "marks": "4%",
     "zh": "已知有五个数，其平均数为 $\\sqrt{p}$，标准差为 $2q$。求以 $p$，$q$ 表示这五个数的平方和。",
     "en": "Five numbers have mean $\\sqrt{p}$ and standard deviation $2q$. Express the sum of the squares of the five numbers in terms of $p$ and $q$."}],
   "用 $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar x^{2}$。",
   "Use $\\sigma^{2}=\\dfrac{\\sum x^{2}}{n}-\\bar x^{2}$.",
   [{"label": "解", "labelEn": "Solution",
     "text": "$(2q)^{2}=\\dfrac{\\sum x^{2}}{5}-(\\sqrt{p})^{2}\\Rightarrow\\dfrac{\\sum x^{2}}{5}=4q^{2}+p$，故 $\\sum x^{2}=20q^{2}+5p$。",
     "textEn": "$4q^{2}=\\dfrac{\\sum x^{2}}{5}-p$, so $\\sum x^{2}=5(4q^{2}+p)=20q^{2}+5p$."}])

q2(5, 5, "p2jia", "4%", "integration", "绕 y 轴旋转的体积", "Volume of revolution about the $y$-axis",
   [{"label": "(a)", "marks": "4%",
     "zh": "图 2 中的阴影部分是由曲线 $y=8x^{3}$ 与 $y^{2}=2x$ 所围成。求此区域绕 $y$ 轴旋转 $360^{\\circ}$ 所形成的旋转体体积。",
     "en": "The shaded region in Figure 2 is bounded by $y=8x^{3}$ and $y^{2}=2x$. Find the volume of the solid formed when the region is rotated through $360^{\\circ}$ about the $y$-axis."}],
   "先求交点，再用壳层法 $V=2\\pi\\int x(y_{\\text{上}}-y_{\\text{下}})dx$。",
   "Find the intersection, then use shells $V=2\\pi\\int x(y_{\\text{upper}}-y_{\\text{lower}})dx$.",
   [{"label": "交点", "labelEn": "Intersection",
     "text": "$(8x^{3})^{2}=2x\\Rightarrow64x^{6}=2x\\Rightarrow x(32x^{5}-1)=0$，故 $x=0$ 或 $x=\\dfrac12$，交点 $(0,0)$ 与 $\\left(\\dfrac12,1\\right)$。",
     "textEn": "$(8x^{3})^{2}=2x$ gives $64x^{6}=2x$, so $x=0$ or $x=\\dfrac12$, with points $(0,0)$ and $\\left(\\dfrac12,1\\right)$."},
    {"label": "壳层法", "labelEn": "Shells",
     "text": "在 $0\\le x\\le\\dfrac12$ 上 $\\sqrt{2x}\\ge8x^{3}$，故 $V=2\\pi\\int_{0}^{\\frac12}x\\left(\\sqrt{2x}-8x^{3}\\right)dx$。",
     "textEn": "On $0\\le x\\le\\dfrac12$, $\\sqrt{2x}\\ge8x^{3}$, so $V=2\\pi\\int_{0}^{\\frac12}x\\left(\\sqrt{2x}-8x^{3}\\right)dx$."},
    {"label": "计算", "labelEn": "Evaluation",
     "text": "$\\int x\\sqrt{2x}\\,dx=\\sqrt2\\cdot\\dfrac25x^{5/2}$，$\\int8x^{4}dx=\\dfrac85x^{5}$。代入上下限：$\\sqrt2\\cdot\\dfrac25\\cdot\\dfrac{\\sqrt2}{8}=\\dfrac{1}{10}$，$\\dfrac85\\cdot\\dfrac{1}{32}=\\dfrac{1}{20}$，故 $V=2\\pi\\left(\\dfrac{1}{10}-\\dfrac{1}{20}\\right)=\\dfrac{\\pi}{10}\\approx0.314$ 立方单位。",
     "textEn": "$\\int x\\sqrt{2x}dx=\\sqrt2\\cdot\\dfrac25x^{5/2}$ and $\\int8x^{4}dx=\\dfrac85x^{5}$. At the limits these give $\\dfrac{1}{10}$ and $\\dfrac{1}{20}$, so $V=2\\pi\\left(\\dfrac{1}{10}-\\dfrac{1}{20}\\right)=\\dfrac{\\pi}{10}\\approx0.314$ cubic units."}],
   figure={"src": "fig-j5.svg", "alt": "y=8x³ 与 y²=2x 围成的阴影区域", "caption": "图 2（甲 5）", "captionEn": "Figure 2 (Q5)"})

# ==================== 试卷二 乙组 ====================
q2(6, 6, "p2yi4", "10%", "equations", "指数、对数与等比数列", "Indices, logarithms and geometric series",
   [{"label": "(a)", "marks": "3%",
     "zh": "解方程式 $2^{x+2}-2^{-x}+3=0$。",
     "en": "Solve the equation $2^{x+2}-2^{-x}+3=0$."},
    {"label": "(b)", "marks": "3%",
     "zh": "解方程式 $\\log_{10}x+\\log_{10}(x+3)=\\log_{10}(x+8)$。",
     "en": "Solve the equation $\\log_{10}x+\\log_{10}(x+3)=\\log_{10}(x+8)$."},
    {"label": "(c)", "marks": "4%",
     "zh": "已知等比级数 $5+15+45+\\cdots$，问至少要加到第几项，其总和才会超过 $10^{8}$？",
     "en": "For the geometric series $5+15+45+\\cdots$, find the least number of terms needed so that the sum exceeds $10^{8}$."}],
   "(a) 令 $u=2^{x}$；(b) 合并对数后检验定义域；(c) 用 $S_{n}=\\dfrac{5(3^{n}-1)}{2}>10^{8}$。",
   "(a) Let $u=2^{x}$; (b) combine the logarithms and check the domain; (c) use $S_{n}=\\dfrac{5(3^{n}-1)}{2}>10^{8}$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "令 $u=2^{x}>0$：$4u-\\dfrac1u+3=0\\Rightarrow4u^{2}+3u-1=0\\Rightarrow(4u-1)(u+1)=0$，取 $u=\\dfrac14$（$u=-1$ 不合），故 $2^{x}=2^{-2}$，$x=-2$。",
     "textEn": "Let $u=2^{x}>0$: $4u-\\dfrac1u+3=0$ gives $4u^{2}+3u-1=0$, i.e. $(4u-1)(u+1)=0$. Taking $u=\\dfrac14$ (rejecting $u=-1$), $2^{x}=2^{-2}$, so $x=-2$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "需 $x>0$。$\\log_{10}x(x+3)=\\log_{10}(x+8)\\Rightarrow x^{2}+3x=x+8\\Rightarrow x^{2}+2x-8=0\\Rightarrow(x+4)(x-2)=0$。$x=-4$ 不合定义域，故 $x=2$。",
     "textEn": "We need $x>0$. Then $x(x+3)=x+8$, so $x^{2}+2x-8=0$ and $(x+4)(x-2)=0$. Rejecting $x=-4$, $x=2$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "$a=5$，$r=3$，$S_{n}=\\dfrac{5(3^{n}-1)}{2}>10^{8}\\Rightarrow3^{n}>4\\times10^{7}+1$。$3^{15}=14348907$，$3^{16}=43046721$，故 $n=16$：$S_{16}=107616800>10^{8}$，而 $S_{15}=35872265<10^{8}$。至少要加 $16$ 项。",
     "textEn": "$a=5$, $r=3$, so $S_{n}=\\dfrac{5(3^{n}-1)}{2}>10^{8}$ requires $3^{n}>4\\times10^{7}+1$. Since $3^{15}=14348907$ and $3^{16}=43046721$, $n=16$: $S_{16}=107616800>10^{8}$ while $S_{15}=35872265<10^{8}$. At least $16$ terms."}])

q2(7, 6, "p2yi4", "10%", "quadratics", "根与系数的关系、克拉默法则", "Symmetric functions of roots; Cramer's rule",
   [{"label": "(a)", "marks": "5%",
     "zh": "已知 $\\alpha$，$\\beta$ 为一元二次方程式 $x^{2}-2x+3=0$ 的两个根，求以 $\\alpha^{2}+\\beta^{2}$ 与 $2\\alpha\\beta$ 为两根的一元二次方程式。",
     "en": "Given that $\\alpha$ and $\\beta$ are the roots of $x^{2}-2x+3=0$, form the quadratic equation whose roots are $\\alpha^{2}+\\beta^{2}$ and $2\\alpha\\beta$."},
    {"label": "(b)", "marks": "5%",
     "zh": "用克拉默法则解三元一次方程组 $\\begin{cases}x-2y+3z=6\\\\2x+3y-4z=20\\\\3x-2y-5z=6\\end{cases}$。",
     "en": "Use Cramer's rule to solve the system $\\begin{cases}x-2y+3z=6\\\\2x+3y-4z=20\\\\3x-2y-5z=6\\end{cases}$."}],
   "(a) $\\alpha+\\beta=2$，$\\alpha\\beta=3$；(b) 依次求 $D$、$D_{x}$、$D_{y}$、$D_{z}$。",
   "(a) $\\alpha+\\beta=2$, $\\alpha\\beta=3$; (b) evaluate $D$, $D_{x}$, $D_{y}$, $D_{z}$ in turn.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$\\alpha+\\beta=2$，$\\alpha\\beta=3$。$\\alpha^{2}+\\beta^{2}=(\\alpha+\\beta)^{2}-2\\alpha\\beta=4-6=-2$，$2\\alpha\\beta=6$。两根之和 $=4$，两根之积 $=-12$，故方程式为 $x^{2}-4x-12=0$。",
     "textEn": "$\\alpha+\\beta=2$, $\\alpha\\beta=3$. Then $\\alpha^{2}+\\beta^{2}=4-6=-2$ and $2\\alpha\\beta=6$. Sum of roots $=4$, product $=-12$, so the equation is $x^{2}-4x-12=0$."},
    {"label": "(b) 行列式", "labelEn": "(b) Determinants",
     "text": "$D=\\begin{vmatrix}1&-2&3\\\\2&3&-4\\\\3&-2&-5\\end{vmatrix}=-23+4-39=-58$；$D_{x}=\\begin{vmatrix}6&-2&3\\\\20&3&-4\\\\6&-2&-5\\end{vmatrix}=-138-152-174=-464$。",
     "textEn": "$D=\\begin{vmatrix}1&-2&3\\\\2&3&-4\\\\3&-2&-5\\end{vmatrix}=-58$ and $D_{x}=\\begin{vmatrix}6&-2&3\\\\20&3&-4\\\\6&-2&-5\\end{vmatrix}=-464$."},
    {"label": "(b) 答案", "labelEn": "(b) Answer",
     "text": "$D_{y}=-76-12-144=-232$，$D_{z}=58-96-78=-116$，故 $x=\\dfrac{-464}{-58}=8$，$y=\\dfrac{-232}{-58}=4$，$z=\\dfrac{-116}{-58}=2$。检验：$8-8+6=6$，$16+12-8=20$，$24-8-10=6$，全部符合。",
     "textEn": "$D_{y}=-232$ and $D_{z}=-116$, so $x=8$, $y=4$, $z=2$. Check: $8-8+6=6$, $16+12-8=20$, $24-8-10=6$, all satisfied."}])

q2(8, 6, "p2yi4", "10%", "trigonometry", "三角方程与三角恒等式", "Trigonometric equations and identities",
   [{"label": "(a)", "marks": "3%",
     "zh": "若 $\\sin\\theta$ 为 $4x^{2}+4x-3=0$ 的一个根，求 $\\cos2\\theta$ 之值。",
     "en": "If $\\sin\\theta$ is a root of $4x^{2}+4x-3=0$, find the value of $\\cos2\\theta$."},
    {"label": "(b)", "marks": "3%",
     "zh": "已知 $\\sin\\alpha=\\dfrac35$，$\\dfrac{\\pi}{2}<\\alpha<\\pi$。不使用计算机，求 $\\sin\\dfrac{\\alpha}{2}$ 之值。",
     "en": "Given $\\sin\\alpha=\\dfrac35$ with $\\dfrac{\\pi}{2}<\\alpha<\\pi$, find $\\sin\\dfrac{\\alpha}{2}$ without using a calculator."},
    {"label": "(c)", "marks": "4%",
     "zh": "已知函数 $f(x)=\\cos^{2}x-3\\cos x+3$。用完全平方法求 $f(x)$ 的最大值。",
     "en": "Given $f(x)=\\cos^{2}x-3\\cos x+3$, use completing the square to find the maximum value of $f(x)$."}],
   "(a) 先解二次式，只保留 $|\\sin\\theta|\\le1$ 的根；(c) 配方后看 $\\cos x$ 的取值范围。",
   "(a) Solve the quadratic and keep only roots with $|\\sin\\theta|\\le1$; (c) complete the square and use the range of $\\cos x$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$4x^{2}+4x-3=0\\Rightarrow x=\\dfrac{-4\\pm8}{8}$，即 $x=\\dfrac12$ 或 $x=-\\dfrac32$。因 $|\\sin\\theta|\\le1$，取 $\\sin\\theta=\\dfrac12$。$\\cos2\\theta=1-2\\sin^{2}\\theta=1-2\\left(\\dfrac14\\right)=\\dfrac12$。",
     "textEn": "$4x^{2}+4x-3=0$ gives $x=\\dfrac12$ or $x=-\\dfrac32$. Since $|\\sin\\theta|\\le1$, $\\sin\\theta=\\dfrac12$, so $\\cos2\\theta=1-2\\sin^{2}\\theta=\\dfrac12$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "$\\cos\\alpha=-\\sqrt{1-\\dfrac{9}{25}}=-\\dfrac45$（第二象限）。$\\dfrac{\\pi}{4}<\\dfrac{\\alpha}{2}<\\dfrac{\\pi}{2}$，故 $\\sin\\dfrac{\\alpha}{2}=\\sqrt{\\dfrac{1-\\cos\\alpha}{2}}=\\sqrt{\\dfrac{1+\\frac45}{2}}=\\sqrt{\\dfrac{9}{10}}=\\dfrac{3\\sqrt{10}}{10}$。",
     "textEn": "In the second quadrant $\\cos\\alpha=-\\dfrac45$. Since $\\dfrac{\\pi}{4}<\\dfrac{\\alpha}{2}<\\dfrac{\\pi}{2}$, $\\sin\\dfrac{\\alpha}{2}=\\sqrt{\\dfrac{1-\\cos\\alpha}{2}}=\\sqrt{\\dfrac{9}{10}}=\\dfrac{3\\sqrt{10}}{10}$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "$f(x)=\\left(\\cos x-\\dfrac32\\right)^{2}+3-\\dfrac94=\\left(\\cos x-\\dfrac32\\right)^{2}+\\dfrac34$。因 $-1\\le\\cos x\\le1$，平方项在 $\\cos x=-1$ 时最大：$\\left(-\\dfrac52\\right)^{2}+\\dfrac34=\\dfrac{25}{4}+\\dfrac34=7$。故最大值为 $7$（当 $x=180^{\\circ}$）。",
     "textEn": "$f(x)=\\left(\\cos x-\\dfrac32\\right)^{2}+\\dfrac34$. Since $-1\\le\\cos x\\le1$, the square is largest at $\\cos x=-1$: $\\dfrac{25}{4}+\\dfrac34=7$. Maximum $7$ (at $x=180^{\\circ}$)."}])

q2(9, 6, "p2yi4", "10%", "coordinates", "共点线、四边形面积与圆", "Concurrent lines, area and circles",
   [{"label": "(a)", "marks": "2%",
     "zh": "三条直线 $ax+2y+8=0$，$4x+3y-10=0$ 和 $2x-y-10=0$ 相交于一点，求 $a$ 之值。",
     "en": "The three lines $ax+2y+8=0$, $4x+3y-10=0$ and $2x-y-10=0$ are concurrent. Find the value of $a$."},
    {"label": "(b)", "marks": "3%",
     "zh": "已知一四边形 $PQRS$ 的顶点分别是 $P(0,5)$，$Q(-2,1)$，$R(1,-2)$ 及 $S(k,1)$，且四边形的面积大小为 14 平方单位。求 $k$ 的所有可能值。",
     "en": "The vertices of quadrilateral $PQRS$ are $P(0,5)$, $Q(-2,1)$, $R(1,-2)$ and $S(k,1)$, and its area is 14 square units. Find all possible values of $k$."},
    {"label": "(c)", "marks": "5%",
     "zh": "求圆心在直线 $x-2y=4$ 上，且通过点 $(1,4)$ 与 $(0,-3)$ 的圆的方程式。",
     "en": "Find the equation of the circle whose centre lies on $x-2y=4$ and which passes through $(1,4)$ and $(0,-3)$."}],
   "(b) 用鞋带公式列面积方程；(c) 设圆心 $(2t+4,t)$，用等距条件。",
   "(b) Use the shoelace formula and set the area equal to 14; (c) let the centre be $(2t+4,t)$ and equate the distances.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "由 $2x-y-10=0$ 得 $y=2x-10$，代入 $4x+3y-10=0$：$10x-40=0$，$x=4$，$y=-2$，交点为 $(4,-2)$。代入 $ax+2y+8=0$：$4a-4+8=0\\Rightarrow a=-1$。",
     "textEn": "From $y=2x-10$ substituted into $4x+3y-10=0$, $x=4$ and $y=-2$, so the point is $(4,-2)$. Then $4a-4+8=0$ gives $a=-1$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "$S_{1}=x_{P}y_{Q}+x_{Q}y_{R}+x_{R}y_{S}+x_{S}y_{P}=0+4+1+5k=5+5k$；$S_{2}=y_{P}x_{Q}+y_{Q}x_{R}+y_{R}x_{S}+y_{S}x_{P}=-10+1-2k=-9-2k$。面积 $=\\dfrac12\\left|S_{1}-S_{2}\\right|=\\dfrac12\\left|14+7k\\right|=14\\Rightarrow\\left|14+7k\\right|=28$，故 $k=2$ 或 $k=-6$。",
     "textEn": "$S_{1}=5+5k$ and $S_{2}=-9-2k$, so the area is $\\dfrac12\\left|14+7k\\right|=14$, giving $\\left|14+7k\\right|=28$, i.e. $k=2$ or $k=-6$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "设圆心 $(2t+4,t)$。$(2t+3)^{2}+(t-4)^{2}=(2t+4)^{2}+(t+3)^{2}\\Rightarrow4t=22t\\Rightarrow t=0$，圆心 $(4,0)$。$r^{2}=(4-1)^{2}+(0-4)^{2}=25$。圆为 $(x-4)^{2}+y^{2}=25$，即 $x^{2}+y^{2}-8x-9=0$。",
     "textEn": "Let the centre be $(2t+4,t)$. Then $(2t+3)^{2}+(t-4)^{2}=(2t+4)^{2}+(t+3)^{2}$, giving $t=0$ and centre $(4,0)$; $r^{2}=9+16=25$. The circle is $(x-4)^{2}+y^{2}=25$, i.e. $x^{2}+y^{2}-8x-9=0$."}])

q2(10, 7, "p2yi4", "10%", "statistics", "综合指数、正态分布与概率", "Composite index, normal distribution and probability",
   [{"label": "(a)(i)", "marks": "2%",
     "zh": "求 $h$ 与 $k$ 之值。",
     "en": "Find the values of $h$ and $k$."},
    {"label": "(a)(ii)", "marks": "3%",
     "zh": "求该商品于 2022 年的综合指数（以 2020 年为基期）。",
     "en": "Find the composite index of the product for 2022 with 2020 as the base year."},
    {"label": "(b)", "marks": "3%",
     "zh": "某班在一次高数预考中的成绩是呈常态分布，已知该班平均分为 62 分，标准差为 10 分。求考生考获 68 至 75 分的人数百分率（答案准确至二位小数）。",
     "en": "The marks of a class in a Mathematics trial examination are normally distributed with mean 62 and standard deviation 10. Find the percentage of candidates scoring between 68 and 75 (2 decimal places)."},
    {"label": "(c)", "marks": "2%",
     "zh": "同时掷两粒骰子，求两颗骰子的点数和为 8 的概率。",
     "en": "Two dice are thrown together. Find the probability that the sum of the two numbers is 8."}],
   "(a) 价比 $=\\dfrac{\\text{计算期价格}}{\\text{基期价格}}\\times100$，权重取饼图的圆心角；(b) 用 $Z=\\dfrac{X-62}{10}$ 查表。",
   "(a) Price relative $=\\dfrac{\\text{2022 price}}{\\text{2020 price}}\\times100$ with the pie-chart angles as weights; (b) use $Z=\\dfrac{X-62}{10}$ and the table.",
   [{"label": "(a)(i)", "labelEn": "(a)(i)",
     "text": "$h=\\dfrac{0.90}{0.80}\\times100=112.5$；$k=\\dfrac{3.75}{1.25}=3.00$。",
     "textEn": "$h=\\dfrac{0.90}{0.80}\\times100=112.5$ and $k=\\dfrac{3.75}{1.25}=3.00$."},
    {"label": "(a)(ii)", "labelEn": "(a)(ii)",
     "text": "饼图各扇形的圆心角为 $P$ 200°、$Q$ 135°、$R$ 15°、$S$ 10°（合 360°）。综合指数 $=\\dfrac{200(150)+135(120)+15(112.5)+10(125)}{360}=\\dfrac{49137.5}{360}=136.49$。",
     "textEn": "The angles are $P$ 200°, $Q$ 135°, $R$ 15° and $S$ 10° (total 360°). Composite index $=\\dfrac{200(150)+135(120)+15(112.5)+10(125)}{360}=136.49$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "$z_{1}=\\dfrac{68-62}{10}=0.6$，$z_{2}=\\dfrac{75-62}{10}=1.3$，所求 $=Q(0.6)-Q(1.3)=0.2743-0.0968=0.1775$，即 $17.75\\%$。",
     "textEn": "$z_{1}=0.6$ and $z_{2}=1.3$; the answer is $Q(0.6)-Q(1.3)=0.2743-0.0968=0.1775$, i.e. $17.75\\%$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "和为 8 的组合有 $(2,6),(3,5),(4,4),(5,3),(6,2)$ 共 5 种，概率 $=\\dfrac{5}{36}$。",
     "textEn": "There are 5 favourable outcomes $(2,6),(3,5),(4,4),(5,3),(6,2)$, so the probability is $\\dfrac{5}{36}$."}],
   table={"head": [{"zh": "成份", "en": "Ingredient"}, {"zh": "2020 年每公斤价格 (RM)", "en": "Price/kg in 2020 (RM)"},
                   {"zh": "2022 年每公斤价格 (RM)", "en": "Price/kg in 2022 (RM)"}, {"zh": "价比", "en": "Price relative"}],
          "rows": [["$P$", "4.00", "6.00", "150"], ["$Q$", "1.80", "2.16", "120"],
                   ["$R$", "0.80", "0.90", "$h$"], ["$S$", "$k$", "3.75", "125"]]},
   zh="表 1 为某商品的四种制作成份，每种成份是以 2020 年为基期，2022 年为计算期的物价与价比。图 3 是以圆形分布图（pie chart）表示这四种成份的占比。",
   en="Table 1 shows the prices and price relatives of four ingredients of a product, with 2020 as the base year and 2022 as the year under consideration. Figure 3 is a pie chart showing the proportions of the four ingredients.",
   figure={"src": "fig-pie.svg", "alt": "四种成份占比的饼图", "caption": "图 3（乙 10）", "captionEn": "Figure 3 (Q10)"})

q2(11, 7, "p2yi4", "10%", "calculus", "不定积分与函数的性质", "Indefinite integrals and properties of a function",
   [{"label": "(a)", "marks": "2%",
     "zh": "求不定积分 $\\displaystyle\\int\\dfrac{x}{\\sqrt{3-2x^{2}}}\\,dx$。",
     "en": "Find the indefinite integral $\\displaystyle\\int\\dfrac{x}{\\sqrt{3-2x^{2}}}\\,dx$."},
    {"label": "(b)(i)", "marks": "3%",
     "zh": "求函数 $f(x)=\\dfrac{x}{x^{2}+1}$ 的驻点坐标。",
     "en": "Find the coordinates of the stationary points of $f(x)=\\dfrac{x}{x^{2}+1}$."},
    {"label": "(b)(ii)", "marks": "2%",
     "zh": "判定函数在哪一个区间是增函数，在哪一个区间是减函数？",
     "en": "On which intervals is the function increasing and on which is it decreasing?"},
    {"label": "(b)(iii)", "marks": "3%",
     "zh": "求函数的凸向区间及拐点坐标。",
     "en": "Find the intervals where the curve is concave upwards or downwards, and the coordinates of the points of inflexion."}],
   "(a) 令 $u=3-2x^{2}$；(b) $f'(x)=\\dfrac{1-x^{2}}{(x^{2}+1)^{2}}$，$f''(x)=\\dfrac{2x(x^{2}-3)}{(x^{2}+1)^{3}}$。",
   "(a) Let $u=3-2x^{2}$; (b) $f'(x)=\\dfrac{1-x^{2}}{(x^{2}+1)^{2}}$ and $f''(x)=\\dfrac{2x(x^{2}-3)}{(x^{2}+1)^{3}}$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "令 $u=3-2x^{2}$，$du=-4x\\,dx$：$\\displaystyle\\int\\dfrac{x}{\\sqrt{3-2x^{2}}}dx=-\\dfrac14\\int u^{-\\frac12}du=-\\dfrac14\\cdot2\\sqrt{u}+C=-\\dfrac12\\sqrt{3-2x^{2}}+C$。",
     "textEn": "With $u=3-2x^{2}$ and $du=-4x\\,dx$, the integral is $-\\dfrac14\\int u^{-\\frac12}du=-\\dfrac12\\sqrt{3-2x^{2}}+C$."},
    {"label": "(b)(i)", "labelEn": "(b)(i)",
     "text": "$f'(x)=\\dfrac{(x^{2}+1)-x(2x)}{(x^{2}+1)^{2}}=\\dfrac{1-x^{2}}{(x^{2}+1)^{2}}=0\\Rightarrow x=\\pm1$。驻点为 $\\left(1,\\dfrac12\\right)$ 与 $\\left(-1,-\\dfrac12\\right)$。",
     "textEn": "$f'(x)=\\dfrac{1-x^{2}}{(x^{2}+1)^{2}}=0$ gives $x=\\pm1$, so the stationary points are $\\left(1,\\dfrac12\\right)$ and $\\left(-1,-\\dfrac12\\right)$."},
    {"label": "(b)(ii)", "labelEn": "(b)(ii)",
     "text": "$f'(x)$ 的符号由 $1-x^{2}$ 决定：$-1<x<1$ 时 $f'(x)>0$，函数递增；$x<-1$ 或 $x>1$ 时 $f'(x)<0$，函数递减。",
     "textEn": "The sign of $f'(x)$ follows $1-x^{2}$: $f$ increases on $-1<x<1$ and decreases on $x<-1$ or $x>1$."},
    {"label": "(b)(iii)", "labelEn": "(b)(iii)",
     "text": "$f''(x)=\\dfrac{-2x(x^{2}+1)^{2}-(1-x^{2})\\cdot2(x^{2}+1)(2x)}{(x^{2}+1)^{4}}=\\dfrac{2x(x^{2}-3)}{(x^{2}+1)^{3}}$。$f''=0$ 于 $x=0,\\pm\\sqrt3$。当 $x\\in(-\\sqrt3,0)\\cup(\\sqrt3,\\infty)$ 时 $f''>0$（凹向上）；当 $x\\in(-\\infty,-\\sqrt3)\\cup(0,\\sqrt3)$ 时 $f''<0$（凹向下）。拐点为 $(0,0)$、$\\left(\\sqrt3,\\dfrac{\\sqrt3}{4}\\right)$、$\\left(-\\sqrt3,-\\dfrac{\\sqrt3}{4}\\right)$。",
     "textEn": "$f''(x)=\\dfrac{2x(x^{2}-3)}{(x^{2}+1)^{3}}$, zero at $x=0,\\pm\\sqrt3$. It is positive (concave upwards) on $(-\\sqrt3,0)\\cup(\\sqrt3,\\infty)$ and negative (concave downwards) on $(-\\infty,-\\sqrt3)\\cup(0,\\sqrt3)$. The points of inflexion are $(0,0)$, $\\left(\\sqrt3,\\dfrac{\\sqrt3}{4}\\right)$ and $\\left(-\\sqrt3,-\\dfrac{\\sqrt3}{4}\\right)$."}])

q2(12, 8, "p2yi4", "10%", "limits-derivatives", "极限、隐函数求导与相关变化率", "Limits, implicit differentiation and related rates",
   [{"label": "(a)", "marks": "3%",
     "zh": "求 $\\lim\\limits_{x\\to0}\\dfrac{x^{2}}{\\tan^{2}3x}$。",
     "en": "Evaluate $\\lim\\limits_{x\\to0}\\dfrac{x^{2}}{\\tan^{2}3x}$."},
    {"label": "(b)", "marks": "3%",
     "zh": "求曲线 $2x^{2}+xy-2y^{2}=4$ 在点 $(2,-1)$ 的切线斜率。",
     "en": "Find the gradient of the tangent to the curve $2x^{2}+xy-2y^{2}=4$ at the point $(2,-1)$."},
    {"label": "(c)", "marks": "4%",
     "zh": "两个同心圆的半径分别在 $4\\ \\text{cm}$ 与 $12\\ \\text{cm}$ 时同时以每秒 $0.5\\ \\text{cm}$ 增加。求两圆之间圆环区域的面积在此刻的变化率。",
     "en": "The radii of two concentric circles are $4\\ \\text{cm}$ and $12\\ \\text{cm}$ and both increase at $0.5\\ \\text{cm}$ per second. Find the rate of change of the area of the annulus at this instant."}],
   "(a) 用 $\\lim\\limits_{t\\to0}\\dfrac{\\tan t}{t}=1$；(b) 隐函数求导；(c) $A=\\pi(R^{2}-r^{2})$，$\\dfrac{dR}{dt}=\\dfrac{dr}{dt}=0.5$。",
   "(a) Use $\\lim\\limits_{t\\to0}\\dfrac{\\tan t}{t}=1$; (b) differentiate implicitly; (c) $A=\\pi(R^{2}-r^{2})$ with $\\dfrac{dR}{dt}=\\dfrac{dr}{dt}=0.5$.",
   [{"label": "(a)", "labelEn": "(a)",
     "text": "$\\dfrac{x^{2}}{\\tan^{2}3x}=\\dfrac{1}{9}\\left(\\dfrac{3x}{\\tan3x}\\right)^{2}\\to\\dfrac19$，故极限为 $\\dfrac19$。",
     "textEn": "$\\dfrac{x^{2}}{\\tan^{2}3x}=\\dfrac{1}{9}\\left(\\dfrac{3x}{\\tan3x}\\right)^{2}\\to\\dfrac19$, so the limit is $\\dfrac19$."},
    {"label": "(b)", "labelEn": "(b)",
     "text": "两边对 $x$ 求导：$4x+y+xy'-4yy'=0\\Rightarrow y'=\\dfrac{-(4x+y)}{x-4y}$。在 $(2,-1)$：$y'=\\dfrac{-(8-1)}{2+4}=-\\dfrac76$。",
     "textEn": "Differentiating: $4x+y+xy'-4yy'=0$, so $y'=\\dfrac{-(4x+y)}{x-4y}$. At $(2,-1)$, $y'=-\\dfrac76$."},
    {"label": "(c)", "labelEn": "(c)",
     "text": "$A=\\pi(R^{2}-r^{2})$，$\\dfrac{dA}{dt}=2\\pi\\left(R\\dfrac{dR}{dt}-r\\dfrac{dr}{dt}\\right)=2\\pi(0.5)(12-4)=8\\pi\\approx25.13\\ \\text{cm}^{2}/\\text{s}$。",
     "textEn": "$A=\\pi(R^{2}-r^{2})$, so $\\dfrac{dA}{dt}=2\\pi(0.5)(12-4)=8\\pi\\approx25.13\\ \\text{cm}^{2}\\text{s}^{-1}$."}])

data = {
    "paper": SLUG,
    "section": "巴生滨华中学 2023 高级数学 毕业考",
    "note": "源 PDF 共 9 页（扫描件有考生手写痕迹）：第 1–4 页试卷一（20 题选择题，占 40%）、第 5–8 页试卷二（甲组 5 题必答 20%，乙组 7 题选答 4 题 40%）、第 9 页标准常态分配表。原卷第 14 题的题干在扫描件中被灰色块完全遮盖、无法辨认，故本卷未收录该题（题目编号保留原状）。",
    "questions": QS,
}

out = os.path.join(ROOT, "data", "questions-%s.json" % SLUG)
with io.open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(QS), "questions")