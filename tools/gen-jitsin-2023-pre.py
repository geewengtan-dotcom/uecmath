# -*- coding: utf-8 -*-
"""生成 data/questions-2023-jitsin-pre.json（2023 大山脚日新 高级数学 预考：16 选择 + 甲组 5 必答 + 乙组 7 选答）"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = []

def mc(no, page, topic, tz, te, zh, en, options, answer, hint, hintEn, steps, fig=None, issue=None):
    d = {
        "no": no, "page": page, "topic": topic, "topicZh": tz, "topicEn": te,
        "zh": zh, "en": en, "options": options, "answer": answer, "status": "checked",
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": a, "labelEn": b, "text": c, "textEn": e} for a, b, c, e in steps],
    }
    if fig: d["figure"] = fig
    if issue: d["issue"] = issue
    Q.append(d)

def lq(no, label, page, section, marks, topic, tz, te, zh, en, hint, hintEn, steps,
       parts=None, fig=None, table=None, issue=None):
    d = {
        "no": no, "label": label, "page": page, "section": section, "status": "checked",
        "marks": marks, "topic": topic, "topicZh": tz, "topicEn": te, "zh": zh, "en": en,
        "hint": hint, "hintEn": hintEn,
        "solution": [{"label": a, "labelEn": b, "text": c, "textEn": e} for a, b, c, e in steps],
    }
    if parts: d["parts"] = parts
    if fig: d["figure"] = fig
    if table: d["table"] = table
    if issue: d["issue"] = issue
    Q.append(d)

def P(label, marks, zh, en):
    return {"label": label, "marks": marks, "zh": zh, "en": en}

# ================= 试卷一 · A 组 16 题选择题 =================
mc(1, 1, "sector-area", "扇形与阴影面积", "Sectors and shaded area",
   "如图所示，两个圆心同为 $O$ 的扇形 $OAB$ 及 $OCD$。已知 $OC=9\\text{ cm}$，$OC:OA=3:5$ 及阴影 $ABCD$ 面积 $60\\text{ cm}^{2}$，求其圆心角 $\\theta$（弧度）。",
   "In the figure, $OAB$ and $OCD$ are sectors with the same centre $O$. Given $OC=9\\text{ cm}$, $OC:OA=3:5$ and the shaded region $ABCD$ has area $60\\text{ cm}^{2}$, find the angle $\\theta$ at the centre, in radians.",
   ["$\\dfrac{1}{4}$", "$\\dfrac{3}{5}$", "$\\dfrac{5}{6}$", "$\\dfrac{6}{7}$"], 2,
   "阴影是大扇形减小扇形：$\\dfrac12\\theta\\left(OA^{2}-OC^{2}\\right)$。先由 $3:5$ 定出 $OA$。",
   "The shaded area is the difference of the two sectors: $\\dfrac12\\theta\\left(OA^{2}-OC^{2}\\right)$. First use the ratio $3:5$ to get $OA$.",
   [("求 OA", "Find OA", "$OA=\\dfrac{5}{3}\\times9=15\\text{ cm}$。", "$OA=\\dfrac53\\times9=15\\text{ cm}$."),
    ("列方程", "Set up", "$\\dfrac12\\theta\\left(15^{2}-9^{2}\\right)=60\\Rightarrow\\dfrac12\\theta(144)=60\\Rightarrow72\\theta=60$。",
     "$\\dfrac12\\theta\\left(15^{2}-9^{2}\\right)=60$, i.e. $72\\theta=60$."),
    ("答案", "Answer", "$\\theta=\\dfrac{60}{72}=\\boxed{\\dfrac56}$（C）。", "$\\theta=\\dfrac{60}{72}=\\boxed{\\dfrac56}$ (C).")],
   fig={"src": "fig-q1.svg", "alt": "两个同心扇形 OAB 与 OCD，阴影为环带 ABCD，圆心角 θ",
        "caption": "题图：同心扇形 $OAB$（外）与 $OCD$（内），阴影为两弧之间的环带 $ABCD$，圆心角为 $\\theta$。"})

mc(2, 1, "trig-identities", "三角恒等式", "Trigonometric identities",
   "若 $\\cot\\theta=\\dfrac13$，$\\theta$ 为锐角，求 $\\dfrac{1}{\\csc^{2}\\theta}-\\cos\\theta\\sin\\theta+\\dfrac{2}{\\sec^{2}\\theta}$ 的值。",
   "If $\\cot\\theta=\\dfrac13$ and $\\theta$ is acute, find the value of $\\dfrac{1}{\\csc^{2}\\theta}-\\cos\\theta\\sin\\theta+\\dfrac{2}{\\sec^{2}\\theta}$.",
   ["$\\dfrac{5}{12}$", "$\\dfrac{\\sqrt{13}}{3}$", "$\\dfrac{5\\sqrt3}{3}$", "$\\dfrac45$"], 3,
   "先把 $\\dfrac1{\\csc^{2}\\theta}$ 化成 $\\sin^{2}\\theta$、$\\dfrac2{\\sec^{2}\\theta}$ 化成 $2\\cos^{2}\\theta$；由 $\\cot\\theta=\\dfrac13$ 取 $\\sin\\theta=\\dfrac{3}{\\sqrt{10}}$、$\\cos\\theta=\\dfrac{1}{\\sqrt{10}}$。",
   "Rewrite $\\dfrac1{\\csc^{2}\\theta}$ as $\\sin^{2}\\theta$ and $\\dfrac2{\\sec^{2}\\theta}$ as $2\\cos^{2}\\theta$; from $\\cot\\theta=\\dfrac13$ take $\\sin\\theta=\\dfrac3{\\sqrt{10}}$, $\\cos\\theta=\\dfrac1{\\sqrt{10}}$.",
   [("化简", "Simplify", "原式 $=\\sin^{2}\\theta-\\sin\\theta\\cos\\theta+2\\cos^{2}\\theta$。",
     "The expression equals $\\sin^{2}\\theta-\\sin\\theta\\cos\\theta+2\\cos^{2}\\theta$."),
    ("代值", "Substitute", "$\\sin^{2}\\theta=\\dfrac9{10}$，$\\sin\\theta\\cos\\theta=\\dfrac3{10}$，$2\\cos^{2}\\theta=\\dfrac2{10}$，故原式 $=\\dfrac{9-3+2}{10}=\\dfrac8{10}=\\dfrac45$。",
     "$\\sin^{2}\\theta=\\dfrac9{10}$, $\\sin\\theta\\cos\\theta=\\dfrac3{10}$, $2\\cos^{2}\\theta=\\dfrac2{10}$, so the value is $\\dfrac{9-3+2}{10}=\\dfrac45$."),
    ("答案", "Answer", "$\\boxed{\\dfrac45}$（D）。", "$\\boxed{\\dfrac45}$ (D).")])

mc(3, 1, "sine-rule", "正弦定理", "Sine rule",
   "三角形 $\\triangle ABC$，若 $\\angle A=75^{\\circ}$、$\\angle B=60^{\\circ}$、$AC=2\\sqrt2$，求 $AB$ 的值。",
   "In $\\triangle ABC$, $\\angle A=75^{\\circ}$, $\\angle B=60^{\\circ}$ and $AC=2\\sqrt2$. Find $AB$.",
   ["$\\dfrac{4\\sqrt3}{3}$", "$\\dfrac{2\\sqrt3}{3}$", "$\\dfrac{\\sqrt3}{3}$", "$\\sqrt3$"], 0,
   "先求 $\\angle C=180^{\\circ}-75^{\\circ}-60^{\\circ}=45^{\\circ}$，再用正弦定理 $\\dfrac{AB}{\\sin C}=\\dfrac{AC}{\\sin B}$。",
   "First $\\angle C=180^{\\circ}-75^{\\circ}-60^{\\circ}=45^{\\circ}$, then use $\\dfrac{AB}{\\sin C}=\\dfrac{AC}{\\sin B}$.",
   [("求角 C", "Find angle C", "$\\angle C=45^{\\circ}$。", "$\\angle C=45^{\\circ}$."),
    ("正弦定理", "Sine rule", "$AB=\\dfrac{AC\\sin C}{\\sin B}=\\dfrac{2\\sqrt2\\cdot\\frac{\\sqrt2}{2}}{\\frac{\\sqrt3}{2}}=\\dfrac{2}{\\frac{\\sqrt3}{2}}=\\dfrac{4}{\\sqrt3}=\\dfrac{4\\sqrt3}{3}$。",
     "$AB=\\dfrac{AC\\sin C}{\\sin B}=\\dfrac{2}{\\frac{\\sqrt3}{2}}=\\dfrac{4\\sqrt3}{3}$."),
    ("答案", "Answer", "$\\boxed{\\dfrac{4\\sqrt3}{3}}$（A）。", "$\\boxed{\\dfrac{4\\sqrt3}{3}}$ (A).")])

mc(4, 1, "cubic-inequality", "三次不等式", "Cubic inequality",
   "已知不等式 $(x-2)(x-a)(x-b)<0$ 的解为 $x<-3$ 或 $2<x<4$。求 $ab$ 的值。",
   "The solution of $(x-2)(x-a)(x-b)<0$ is $x<-3$ or $2<x<4$. Find $ab$.",
   ["$4$", "$-12$", "$-8$", "$1$"], 1,
   "三次式的系数为正时，解集是「左边一段 + 中间一段」，两个边界 $a,b$ 就是 $-3$ 与 $4$；$x=2$ 是第三个根。",
   "For a cubic with positive leading coefficient the solution set is the outer left part plus the middle interval, so the other two roots are $-3$ and $4$; $x=2$ is the third root.",
   [("定根", "Identify roots", "$\\{a,b\\}=\\{-3,4\\}$。", "$\\{a,b\\}=\\{-3,4\\}$."),
    ("答案", "Answer", "$ab=(-3)(4)=\\boxed{-12}$（B）。", "$ab=(-3)(4)=\\boxed{-12}$ (B).")])

mc(5, 1, "circle-diameter", "圆的一般式", "General form of a circle",
   "求圆 $x^{2}+y^{2}+2x+2y-11=0$ 的直径长（长度单位）。",
   "Find the length of the diameter of the circle $x^{2}+y^{2}+2x+2y-11=0$.",
   ["$3\\sqrt2$", "$4\\sqrt3$", "$2\\sqrt{13}$", "$5\\sqrt7$"], 2,
   "配方成 $(x+1)^{2}+(y+1)^{2}=r^{2}$，直径是 $2r$。",
   "Complete the square to $(x+1)^{2}+(y+1)^{2}=r^{2}$; the diameter is $2r$.",
   [("配方", "Complete the square", "$(x+1)^{2}+(y+1)^{2}=1+1+11=13$，故 $r=\\sqrt{13}$。",
     "$(x+1)^{2}+(y+1)^{2}=13$, so $r=\\sqrt{13}$."),
    ("答案", "Answer", "直径 $=2\\sqrt{13}$，即 $\\boxed{\\text{C}}$。", "Diameter $=2\\sqrt{13}$, i.e. $\\boxed{\\text{C}}$.")])

mc(6, 1, "permutation", "重复元素的排列", "Permutations with repetition",
   "将「日新 日新 又日新」全部字母一字排开，可排出多少不同的排法？",
   "How many different arrangements can be made with all the characters of “日新 日新 又日新”?",
   ["$32$", "$36$", "$140$", "$162$"], 2,
   "数清楚每个字出现几次：「日」$3$ 个、「新」$3$ 个、「又」$1$ 个，共 $7$ 个；用 $\\dfrac{7!}{3!\\,3!\\,1!}$。",
   "Count the repeats: three 日, three 新 and one 又, seven symbols in all; use $\\dfrac{7!}{3!\\,3!\\,1!}$.",
   [("计数", "Count", "共 $7$ 个字：「日」出现 $3$ 次、「新」出现 $3$ 次、「又」出现 $1$ 次（空格不排）。",
     "There are seven characters: 日 appears 3 times, 新 3 times and 又 once (the spacing is ignored)."),
    ("排列数", "Number of arrangements", "$\\dfrac{7!}{3!\\,3!}=\\dfrac{5040}{6\\times6}=140$。",
     "$\\dfrac{7!}{3!\\,3!}=\\dfrac{5040}{36}=140$."),
    ("答案", "Answer", "$\\boxed{140}$（C）。", "$\\boxed{140}$ (C).")])

mc(7, 1, "binomial-expansion", "二项式展开", "Binomial expansion",
   "求 $\\left(3x-\\dfrac{1}{3x^{2}}\\right)^{9}$ 展开式中的第 $6$ 项的系数。",
   "Find the coefficient of the 6th term in the expansion of $\\left(3x-\\dfrac{1}{3x^{2}}\\right)^{9}$.",
   ["$-42$", "$-378$", "$378$", "$-2268$"], 0,
   "第 $6$ 项对应 $r=5$：$T_{6}=C_{5}^{9}(3x)^{4}\\left(-\\dfrac{1}{3x^{2}}\\right)^{5}$。",
   "The 6th term uses $r=5$: $T_{6}=C_{5}^{9}(3x)^{4}\\left(-\\dfrac1{3x^{2}}\\right)^{5}$.",
   [("写项", "Write the term", "$T_{6}=C_{5}^{9}(3x)^{4}\\left(-\\dfrac{1}{3x^{2}}\\right)^{5}=126\\cdot81x^{4}\\cdot\\left(-\\dfrac{1}{243x^{10}}\\right)$。",
     "$T_{6}=C_{5}^{9}(3x)^{4}\\left(-\\dfrac1{3x^{2}}\\right)^{5}=126\\cdot81\\cdot\\left(-\\dfrac1{243}\\right)x^{-6}$."),
    ("系数", "Coefficient", "$126\\times\\dfrac{81}{243}=126\\times\\dfrac13=42$，符号为负：$-42$。",
     "$126\\times\\dfrac{81}{243}=42$, with a minus sign: $-42$."),
    ("答案", "Answer", "$\\boxed{-42}$（A）。", "$\\boxed{-42}$ (A).")],
   issue="选项 B 在卷面上印刷模糊（只隐约看得出负号，疑为 $-378$）。正确答案为 A，B 的数值按 $-378$ 呈现。")

mc(8, 1, "logarithm-change-base", "对数换底", "Change of base",
   "若 $\\log_a3=m$ 与 $\\log_b9=n$，因此 $\\log_3\\left(a^{2}b^{5}\\right)=$？",
   "If $\\log_a3=m$ and $\\log_b9=n$, then $\\log_3\\left(a^{2}b^{5}\\right)=$ ?",
   ["$\\dfrac{10m+2n}{mn}$", "$\\dfrac{2m+n}{2}$", "$\\dfrac{5m+n}{mn}$", "$\\dfrac{2m+10n}{mn+2}$"], 0,
   "把已知条件都换成以 $3$ 为底：$\\log_3a=\\dfrac1m$；由 $\\log_b9=n$ 得 $\\log_3b=\\dfrac2n$。",
   "Convert both conditions to base $3$: $\\log_3a=\\dfrac1m$, and $\\log_b9=n$ gives $\\log_3b=\\dfrac2n$.",
   [("换底", "Convert", "$\\log_3a=\\dfrac{1}{\\log_a3}=\\dfrac1m$；$n=\\log_b9=\\dfrac{\\log_39}{\\log_3b}=\\dfrac{2}{\\log_3b}\\Rightarrow\\log_3b=\\dfrac2n$。",
     "$\\log_3a=\\dfrac1m$ and $n=\\dfrac{2}{\\log_3b}$, so $\\log_3b=\\dfrac2n$."),
    ("展开", "Expand", "$\\log_3\\left(a^{2}b^{5}\\right)=2\\log_3a+5\\log_3b=\\dfrac2m+\\dfrac{10}{n}=\\dfrac{2n+10m}{mn}$。",
     "$\\log_3\\left(a^{2}b^{5}\\right)=2\\log_3a+5\\log_3b=\\dfrac2m+\\dfrac{10}{n}=\\dfrac{10m+2n}{mn}$."),
    ("答案", "Answer", "$\\boxed{\\dfrac{10m+2n}{mn}}$（A）。", "$\\boxed{\\dfrac{10m+2n}{mn}}$ (A).")])

mc(9, 1, "differentiation-power", "导数与幂函数", "Differentiation of a power",
   "若 $f(x)=\\dfrac{3k}{(2x-5)^{3/2}}$，当 $x=7$ 时，其导数为 $54$。求 $k$ 值。",
   "If $f(x)=\\dfrac{3k}{(2x-5)^{3/2}}$ and its derivative is $54$ when $x=7$, find $k$.",
   ["$\\dfrac59$", "$\\dfrac25$", "$3$", "$2$"], 3,
   "把分式写成 $3k(2x-5)^{-3/2}$ 再求导（链式法则乘 $2$），代入 $x=7$ 后解 $k$。",
   "Write it as $3k(2x-5)^{-3/2}$ and differentiate (chain rule with the factor $2$), then put $x=7$ and solve for $k$.",
   [("按卷面分式求导", "Differentiate the printed fraction", "$f'(x)=-9k(2x-5)^{-5/2}$，$f'(7)=-\\dfrac{9k}{9^{5/2}}=-\\dfrac{k}{27}=54$ 得 $k=-1458$，不在选项中。",
     "$f'(x)=-9k(2x-5)^{-5/2}$ and $f'(7)=-\\dfrac{k}{27}=54$ gives $k=-1458$, which is not an option."),
    ("按选项反推", "Read the option back", "若 $f(x)=3k(2x-5)^{3/2}$，则 $f'(x)=9k(2x-5)^{1/2}$，$f'(7)=9k\\cdot3=27k=54$，得 $k=2$。",
     "If instead $f(x)=3k(2x-5)^{3/2}$, then $f'(x)=9k(2x-5)^{1/2}$ and $f'(7)=27k=54$, so $k=2$."),
    ("答案", "Answer", "$\\boxed{2}$（D）。", "$\\boxed{2}$ (D).")],
   issue="原卷把函数印成 $f(x)=\\dfrac{3k}{(2x-5)^{3/2}}$，按此式算出的 $k=-1458$ 不在选项中；按四个选项反推，卷面应为乘积形式 $f(x)=3k(2x-5)^{3/2}$，此时 $k=2$。此处照原卷呈现，答案取 D。")

mc(10, 1, "remainder-theorem", "余式定理", "Remainder theorem",
   "已知 $f(x)=12x^{3}+kx^{2}-13x+5$，若以 $2x-1$ 除 $f(x)$ 得余数 $2$。若以 $x+2$ 除 $f(x)$，求其余数。",
   "Given $f(x)=12x^{3}+kx^{2}-13x+5$ leaves remainder $2$ on division by $2x-1$. Find the remainder when $f(x)$ is divided by $x+2$.",
   ["$-5$", "$-10$", "$-18$", "$-33$"], 3,
   "除以 $2x-1$ 的余数是 $f\\left(\\dfrac12\\right)$，先定 $k$；再算 $f(-2)$。",
   "The remainder on division by $2x-1$ is $f\\left(\\dfrac12\\right)$; find $k$ first, then evaluate $f(-2)$.",
   [("定 k", "Find k", "$f\\left(\\dfrac12\\right)=\\dfrac{12}{8}+\\dfrac{k}{4}-\\dfrac{13}{2}+5=\\dfrac{k}{4}=2\\Rightarrow k=8$。",
     "$f\\left(\\dfrac12\\right)=\\dfrac{12}{8}+\\dfrac{k}{4}-\\dfrac{13}{2}+5=\\dfrac{k}{4}=2$, so $k=8$."),
    ("求余数", "Remainder", "$f(-2)=-96+32+26+5=-33$。", "$f(-2)=-96+32+26+5=-33$."),
    ("答案", "Answer", "$\\boxed{-33}$（D）。", "$\\boxed{-33}$ (D).")])

mc(11, 2, "heron-area", "海伦公式与中线", "Heron's formula and a median",
   "如图所示，$AB=8\\text{ cm}$，$BC=12\\text{ cm}$，$AC=9\\text{ cm}$，$M$ 为 $BC$ 的中点。求 $\\triangle ABM$ 的面积（近似至 $\\text{cm}^{2}$）。",
   "In the figure $AB=8\\text{ cm}$, $BC=12\\text{ cm}$, $AC=9\\text{ cm}$ and $M$ is the midpoint of $BC$. Find the area of $\\triangle ABM$ (to the nearest $\\text{cm}^{2}$).",
   ["$18$", "$24$", "$36$", "$48$"], 0,
   "先用海伦公式算整个 $\\triangle ABC$；中线把三角形分成两个等底等高的三角形，面积各占一半。",
   "Use Heron's formula on $\\triangle ABC$ first; the median splits it into two triangles of equal base and height, so each is half.",
   [("海伦公式", "Heron", "$s=\\dfrac{8+9+12}{2}=14.5$，$[ABC]=\\sqrt{14.5\\times6.5\\times5.5\\times2.5}\\approx36.0$。",
     "$s=\\dfrac{8+9+12}{2}=14.5$ and $[ABC]=\\sqrt{14.5\\times6.5\\times5.5\\times2.5}\\approx36.0$."),
    ("取一半", "Halve it", "$BM=MC$，故 $[ABM]=[AMC]=\\dfrac{[ABC]}{2}\\approx18$。",
     "$BM=MC$, so $[ABM]=[AMC]=\\dfrac{[ABC]}{2}\\approx18$."),
    ("答案", "Answer", "$\\boxed{18}$（A）。", "$\\boxed{18}$ (A).")],
   fig={"src": "fig-q11.svg", "alt": "三角形 ABC，AB=8cm，AC=9cm，BC=12cm，M 为 BC 中点，连 AM",
        "caption": "题图：$\\triangle ABC$，$AB=8\\text{ cm}$、$AC=9\\text{ cm}$、$BC=12\\text{ cm}$，$M$ 为 $BC$ 中点，$BM=MC$。"})

mc(12, 2, "log-inequality", "对数不等式", "Logarithmic inequality",
   "解不等式 $\\log_{10}\\left(4-x^{2}\\right)-\\log_{10}(2+x)<0$。",
   "Solve the inequality $\\log_{10}\\left(4-x^{2}\\right)-\\log_{10}(2+x)<0$.",
   ["$-1\\le x\\le0$", "$-1\\le x<1$", "$1<x<2$", "$-2<x<1$"], 2,
   "先写定义域：$4-x^{2}>0$ 且 $2+x>0$，即 $-2<x<2$；再合并成 $\\log_{10}\\dfrac{4-x^{2}}{2+x}<0$，化为 $\\dfrac{4-x^{2}}{2+x}<1$。",
   "First the domain: $4-x^{2}>0$ and $2+x>0$, i.e. $-2<x<2$. Then combine into $\\log_{10}\\dfrac{4-x^{2}}{2+x}<0$, i.e. $\\dfrac{4-x^{2}}{2+x}<1$.",
   [("定义域", "Domain", "$-2<x<2$。", "$-2<x<2$."),
    ("化简", "Simplify", "$\\dfrac{4-x^{2}}{2+x}=2-x<1\\Rightarrow x>1$。", "$\\dfrac{4-x^{2}}{2+x}=2-x<1$, so $x>1$."),
    ("答案", "Answer", "与定义域取交集：$\\boxed{1<x<2}$（C）。", "Intersecting with the domain: $\\boxed{1<x<2}$ (C).")])

mc(13, 2, "combination", "组合计数", "Combinations",
   "在一群喜爱唱歌的 $15$ 人中，其中有 $6$ 人是女性，另 $3$ 人为小男孩。从中选出 $5$ 人成立一支混声合唱小组。若此小组必须有一位小男孩及至少 $2$ 名女性。共有多少种选法？",
   "In a group of 15 singers, 6 are women and 3 are small boys. A mixed choir of 5 is chosen. If the choir must contain one small boy and at least 2 women, how many selections are possible?",
   ["$804$", "$980$", "$1080$", "$1140$"], 2,
   "按「恰一位小男孩」分类（其余 $6$ 人既非女性亦非小男孩）：女性取 $2、3、4$ 人三种情形，再乘上从 $3$ 个男孩中选 $1$ 个。",
   "Take exactly one boy (the other 6 people are neither women nor boys): split into 2, 3 or 4 women, and multiply by choosing 1 of the 3 boys.",
   [("三类", "Three cases", "$C_1^3\\left[C_2^6C_2^6+C_3^6C_1^6+C_4^6C_0^6\\right]$。",
     "$C_1^3\\left[C_2^6C_2^6+C_3^6C_1^6+C_4^6C_0^6\\right]$."),
    ("计算", "Compute", "$=3\\left[15\\times15+20\\times6+15\\times1\\right]=3[225+120+15]=3\\times360=1080$。",
     "$=3\\left[225+120+15\\right]=3\\times360=1080$."),
    ("答案", "Answer", "$\\boxed{1080}$（C）。（若按「至少一位小男孩」，则为 $1425$，不在选项中。）",
     "$\\boxed{1080}$ (C). (Reading it as “at least one boy” would give $1425$, which is not an option.)")])

mc(14, 2, "quadratic-range", "二次函数值域", "Range of a quadratic",
   "求函数 $y=x^{2}-8x+3$，$x\\in\\mathbb{R}$ 的值域。",
   "Find the range of $y=x^{2}-8x+3$ for $x\\in\\mathbb{R}$.",
   ["$[-13,\\infty)$", "$[-19,\\infty)$", "$(-13,19]$", "$(-19,13]$"], 0,
   "配方：$y=(x-4)^{2}-13$，开口向上，最小值是 $-13$。",
   "Complete the square: $y=(x-4)^{2}-13$; the parabola opens upwards, so the least value is $-13$.",
   [("配方", "Complete the square", "$y=x^{2}-8x+16-13=(x-4)^{2}-13$。", "$y=(x-4)^{2}-13$."),
    ("答案", "Answer", "值域 $\\boxed{[-13,\\infty)}$（A）。", "The range is $\\boxed{[-13,\\infty)}$ (A).")])

mc(15, 2, "compound-interest", "复利", "Compound interest",
   "某人把钱存入银行 RM $10$ 万作定期存款，若年利率 $4.8\\%$ 保持不变。以复利计算，问至少需多少年，本利和才能超越 RM $22$ 万？",
   "RM 100 000 is deposited at a fixed rate of $4.8\\%$ per annum, compounded annually. After at least how many years does the amount first exceed RM 220 000?",
   ["$15$", "$16$", "$17$", "$18$"], 2,
   "解 $100000(1.048)^{n}>220000$，即 $1.048^{n}>2.2$，两边取对数。",
   "Solve $100000(1.048)^{n}>220000$, i.e. $1.048^{n}>2.2$, by taking logarithms.",
   [("列式", "Set up", "$1.048^{n}>2.2$。", "$1.048^{n}>2.2$."),
    ("取对数", "Logarithms", "$n>\\dfrac{\\log2.2}{\\log1.048}=\\dfrac{0.3424}{0.02036}\\approx16.82$。",
     "$n>\\dfrac{\\log2.2}{\\log1.048}\\approx16.82$."),
    ("答案", "Answer", "取整数 $n=17$，即 $\\boxed{17}$（C）。", "The least integer is $n=17$, i.e. $\\boxed{17}$ (C).")])

mc(16, 2, "normal-line", "法线方程", "Equation of a normal",
   "求曲线 $y=-x^{2}+5x+14$ 于 $x=-1$ 处的法线方程式。",
   "Find the equation of the normal to the curve $y=-x^{2}+5x+14$ at $x=-1$.",
   ["$x-2y+17=0$", "$2x+y-6=0$", "$7x-y+15=0$", "$x+7y-55=0$"], 3,
   "先求切点纵坐标，再求 $y'=-2x+5$ 得切线斜率 $7$，法线斜率是 $-\\dfrac17$。",
   "Find the point's $y$-value, then $y'=-2x+5$ gives tangent slope $7$, so the normal has slope $-\\dfrac17$.",
   [("切点", "Point", "$x=-1$ 时 $y=-1-5+14=8$，点为 $(-1,8)$。", "At $x=-1$, $y=8$: the point is $(-1,8)$."),
    ("斜率", "Slope", "$y'=-2x+5$，$y'(-1)=7$，法线斜率 $-\\dfrac17$。", "$y'(-1)=7$, so the normal slope is $-\\dfrac17$."),
    ("答案", "Answer", "$y-8=-\\dfrac17(x+1)\\Rightarrow x+7y-55=0$，即 $\\boxed{\\text{D}}$。",
     "$y-8=-\\dfrac17(x+1)$, i.e. $x+7y-55=0$ — $\\boxed{\\text{D}}$.")])

# ================= 试卷二 · 甲组（必答 5 题 × 4%） =================
lq(1, "1", 3, "p2jia", "4%", "circle-tangent-length", "圆外一点的切距", "Tangent length from an external point",
   "求从圆 $3x^{2}+3y^{2}-12x+18y-18=0$ 外一点 $P(-4,5)$ 到圆的切距。",
   "Find the tangent length from the point $P(-4,5)$ to the circle $3x^{2}+3y^{2}-12x+18y-18=0$.",
   "先把方程除以 $3$ 化成标准式求圆心与半径，再用「切距 $=\\sqrt{PC^{2}-r^{2}}$」（$C$ 为圆心）。",
   "Divide by 3 to get the centre and radius, then use tangent length $=\\sqrt{PC^{2}-r^{2}}$, where $C$ is the centre.",
   [("化标准式", "Standard form", "除以 $3$：$x^{2}+y^{2}-4x+6y-6=0$，配方得 $(x-2)^{2}+(y+3)^{2}=19$，圆心 $(2,-3)$，$r=\\sqrt{19}$。",
     "Dividing by 3 gives $x^{2}+y^{2}-4x+6y-6=0$, i.e. $(x-2)^{2}+(y+3)^{2}=19$: centre $(2,-3)$, $r=\\sqrt{19}$."),
    ("求 PC", "Find PC", "$PC^{2}=(2+4)^{2}+(-3-5)^{2}=36+64=100$。", "$PC^{2}=6^{2}+(-8)^{2}=100$."),
    ("答案", "Answer", "切距 $=\\sqrt{PC^{2}-r^{2}}=\\sqrt{100-19}=\\sqrt{81}=\\boxed{9}$（长度单位）。",
     "Tangent length $=\\sqrt{100-19}=9$ units.")])

lq(2, "2", 3, "p2jia", "4%", "logarithm-expression", "对数式化简", "Simplifying a logarithmic expression",
   "已知 $2^{a}=3$，$3^{b}=5$。试以 $a$ 或 $b$ 表示 $\\log_2 27-5\\log_3 100$。",
   "Given $2^{a}=3$ and $3^{b}=5$, express $\\log_2 27-5\\log_3 100$ in terms of $a$ and $b$.",
   "$2^{a}=3$ 即 $a=\\log_23$，$3^{b}=5$ 即 $b=\\log_35$。把 $100=2^{2}\\cdot5^{2}$ 拆开，再全部换底成 $2$ 或 $3$。",
   "$2^{a}=3$ means $a=\\log_23$ and $3^{b}=5$ means $b=\\log_35$. Split $100=2^{2}\\cdot5^{2}$ and convert everything to base 2 or 3.",
   [("第一项", "First term", "$\\log_227=3\\log_23=3a$。", "$\\log_227=3\\log_23=3a$."),
    ("第二项", "Second term", "$\\log_3100=\\log_3\\left(2^{2}\\cdot5^{2}\\right)=2\\log_32+2\\log_35=\\dfrac{2}{a}+2b$。",
     "$\\log_3100=2\\log_32+2\\log_35=\\dfrac2a+2b$, since $\\log_32=\\dfrac1a$."),
    ("答案", "Answer", "$3a-5\\left(\\dfrac2a+2b\\right)=\\boxed{3a-\\dfrac{10}{a}-10b}$。",
     "$3a-5\\left(\\dfrac2a+2b\\right)=\\boxed{3a-\\dfrac{10}{a}-10b}$.")])

lq(3, "3", 3, "p2jia", "4%", "product-rule-constant", "乘积法则与待定系数", "Product rule and undetermined coefficients",
   "若 $\\dfrac{d}{dx}\\left[e^{3x}\\cos^{5}3x\\right]=Pe^{3x}\\cos^{4}3x+Qe^{3x}\\cos^{5}3x$，其中 $P,Q$ 皆为常数。试求 $\\dfrac{P}{Q}$ 的值。",
   "If $\\dfrac{d}{dx}\\left[e^{3x}\\cos^{5}3x\\right]=Pe^{3x}\\cos^{4}3x+Qe^{3x}\\cos^{5}3x$, where $P$ and $Q$ are constants, find $\\dfrac PQ$.",
   "用乘积法则求导，$\\cos^{5}3x$ 的导数是 $5\\cos^{4}3x\\cdot(-3\\sin3x)$，整理后与右式比较系数。",
   "Differentiate by the product rule; the derivative of $\\cos^{5}3x$ is $5\\cos^{4}3x\\cdot(-3\\sin3x)$. Then compare coefficients with the right-hand side.",
   [("求导", "Differentiate", "$\\dfrac{d}{dx}\\left[e^{3x}\\cos^{5}3x\\right]=3e^{3x}\\cos^{5}3x+e^{3x}\\cdot5\\cos^{4}3x\\cdot(-3\\sin3x)=3e^{3x}\\cos^{5}3x-15e^{3x}\\cos^{4}3x\\sin3x$。",
     "$\\dfrac{d}{dx}\\left[e^{3x}\\cos^{5}3x\\right]=3e^{3x}\\cos^{5}3x-15e^{3x}\\cos^{4}3x\\sin3x$."),
    ("比较系数", "Compare", "对照右式，$\\cos^{4}3x$ 那一项对应 $P=-15$，$\\cos^{5}3x$ 那一项对应 $Q=3$。",
     "Matching with the right-hand side: the $\\cos^{4}3x$ term gives $P=-15$ and the $\\cos^{5}3x$ term gives $Q=3$."),
    ("答案", "Answer", "$\\dfrac PQ=-\\dfrac{15}{3}=\\boxed{-5}$。", "$\\dfrac PQ=\\boxed{-5}$.")],
   issue="卷面右式印作 $Pe^{3x}\\cos^{4}3x+Qe^{3x}\\cos^{5}3x$，漏掉了 $\\cos^{4}3x$ 项的 $\\sin3x$（没有 $\\sin3x$ 这个等式不可能成立）。此处按标准求导结果比较系数，即 $P=-15$、$Q=3$。")

lq(4, "4", 3, "p2jia", "4%", "related-rates-sphere", "相关变率：球", "Related rates for a sphere",
   "一球体的表面积以 $3\\text{ cm}^{2}/\\text{s}$ 的速率在增加，求当半径为 $6\\text{ cm}$ 时，球的体积的变率。",
   "The surface area of a sphere is increasing at $3\\text{ cm}^{2}/\\text{s}$. Find the rate of change of its volume when the radius is $6\\text{ cm}$.",
   "由 $S=4\\pi r^{2}$ 求 $\\dfrac{dr}{dt}$，再代入 $\\dfrac{dV}{dt}=4\\pi r^{2}\\dfrac{dr}{dt}$。",
   "Find $\\dfrac{dr}{dt}$ from $S=4\\pi r^{2}$, then substitute into $\\dfrac{dV}{dt}=4\\pi r^{2}\\dfrac{dr}{dt}$.",
   [("表面积", "Surface area", "$\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}=3$，$r=6$ 时 $48\\pi\\dfrac{dr}{dt}=3\\Rightarrow\\dfrac{dr}{dt}=\\dfrac{1}{16\\pi}$。",
     "$\\dfrac{dS}{dt}=8\\pi r\\dfrac{dr}{dt}=3$; at $r=6$, $48\\pi\\dfrac{dr}{dt}=3$, so $\\dfrac{dr}{dt}=\\dfrac1{16\\pi}$."),
    ("体积", "Volume", "$\\dfrac{dV}{dt}=4\\pi r^{2}\\dfrac{dr}{dt}=4\\pi(36)\\cdot\\dfrac{1}{16\\pi}=9$。",
     "$\\dfrac{dV}{dt}=4\\pi(36)\\cdot\\dfrac1{16\\pi}=9$."),
    ("答案", "Answer", "$\\boxed{9\\text{ cm}^{3}/\\text{s}}$。", "$\\boxed{9\\text{ cm}^{3}/\\text{s}}$.")])

lq(5, "5", 3, "p2jia", "4%", "sector-perimeter-area", "扇形周长与面积", "Perimeter and area of a sector",
   "已知一扇形的周长是 $28\\text{ cm}$，面积是 $48\\text{ cm}^{2}$。求扇形的可能半径。",
   "A sector has perimeter $28\\text{ cm}$ and area $48\\text{ cm}^{2}$. Find the possible radii.",
   "设半径 $r$、弧长 $l$：周长 $2r+l=28$，面积 $\\dfrac12rl=48$，消去 $l$。",
   "Let the radius be $r$ and the arc length $l$: $2r+l=28$ and $\\dfrac12rl=48$; eliminate $l$.",
   [("列式", "Set up", "$l=28-2r$，$\\dfrac12r(28-2r)=48\\Rightarrow r^{2}-14r+48=0$。",
     "$l=28-2r$ and $\\dfrac12r(28-2r)=48$, so $r^{2}-14r+48=0$."),
    ("解方程", "Solve", "$(r-6)(r-8)=0$，$r=6$ 或 $r=8$（对应 $l=16$ 或 $l=12$，圆心角分别为 $\\dfrac83$、$\\dfrac32$ 弧度，均合理）。",
     "$(r-6)(r-8)=0$, so $r=6$ or $r=8$ (with $l=16$ or $12$, giving angles $\\dfrac83$ and $\\dfrac32$ radians)."),
    ("答案", "Answer", "$\\boxed{r=6\\text{ cm}\\ \\text{或}\\ 8\\text{ cm}}$。", "$\\boxed{r=6\\text{ cm}\\ \\text{or}\\ 8\\text{ cm}}$.")])

# ================= 试卷二 · 乙组（选答 7 题，每题 10%） =================
lq(6, "6", 3, "p2yi7", "10%", "trig-supplementary-factorisation", "补角关系与因式分解",
   "Supplementary angles and factorisation",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) $A,E,D$ 在一直线上，所以 $\\angle AEB$ 与 $\\angle BED$ 互补：$\\alpha=180^{\\circ}-\\theta$，用诱导公式取负号。(b) 展开后移项成三次方程，试根 $x=2$，再分解出 $(x+1)^{2}$。",
   "(a) $A,E,D$ are collinear, so $\\angle AEB$ and $\\angle BED$ are supplementary: $\\alpha=180^{\\circ}-\\theta$ and the cosine changes sign. (b) Expand, move everything to one side and factor the cubic, noting $x=2$ is a root.",
   [("(a)", "(a)", "$\\alpha=180^{\\circ}-\\theta$，故 $\\cos\\alpha=\\cos\\left(180^{\\circ}-\\theta\\right)=-\\cos\\theta$。由 $\\sin\\theta=\\dfrac5{13}$ 且 $\\theta$ 为锐角，$\\cos\\theta=\\dfrac{12}{13}$，所以 $\\cos\\alpha=\\boxed{-\\dfrac{12}{13}}$。",
     "$\\alpha=180^{\\circ}-\\theta$, so $\\cos\\alpha=-\\cos\\theta$. With $\\sin\\theta=\\dfrac5{13}$ and $\\theta$ acute, $\\cos\\theta=\\dfrac{12}{13}$ and $\\cos\\alpha=\\boxed{-\\dfrac{12}{13}}$."),
    ("(b)", "(b)", "$(x-1)^{2}(x+2)=x^{3}-3x+2=4\\Rightarrow x^{3}-3x-2=0$。试 $x=2$ 成立，除得 $(x-2)\\left(x^{2}+2x+1\\right)=0$，即 $\\boxed{(x-2)(x+1)^{2}=0}$，故 $x=2$ 或 $x=-1$（重根）。",
     "$(x-1)^{2}(x+2)=x^{3}-3x+2=4$, so $x^{3}-3x-2=0$. Since $x=2$ is a root, $(x-2)(x^{2}+2x+1)=0$, i.e. $\\boxed{(x-2)(x+1)^{2}=0}$, giving $x=2$ or $x=-1$ (repeated).")],
   parts=[P("(a)", "5%", "如图所示，是直角三角形 $ABE$ 与平行四边形 $BCDE$ 的组合。$AED$ 为一直线，且 $\\angle AEB=\\theta$，$\\angle BED=\\alpha$。已知 $\\sin\\theta=\\dfrac5{13}$，试求 $\\cos\\alpha$ 的值。",
            "The figure shows a right-angled triangle $ABE$ combined with a parallelogram $BCDE$. $AED$ is a straight line, $\\angle AEB=\\theta$ and $\\angle BED=\\alpha$. Given $\\sin\\theta=\\dfrac5{13}$, find $\\cos\\alpha$."),
         P("(b)", "5%", "因式分解 $(x-1)^{2}(x+2)=4$。", "Solve $(x-1)^{2}(x+2)=4$ by factorisation.")],
   fig={"src": "fig-b1.svg", "alt": "直角三角形 ABE 与平行四边形 BCDE 组合，A、E、D 在一直线上，∠AEB=θ，∠BED=α",
        "caption": "题图：$A$、$E$、$D$ 在一直线上，$\\triangle ABE$ 在 $B$ 处为直角，$BCDE$ 为平行四边形；$\\angle AEB=\\theta$，$\\angle BED=\\alpha$，两者互补。"})

lq(7, "7", 3, "p2yi7", "10%", "circle-and-segment", "圆的方程与弓形面积",
   "Equation of a circle and area of a segment",
   "试回答下列各小题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 圆心到切线的距离就是半径，用点到直线距离公式。(b) $\\triangle AOC$ 在 $O$ 处为直角，由 $AC$ 与 $\\angle ACO$ 定出半径；阴影是 $90^{\\circ}$ 扇形减去直角三角形。",
   "(a) The distance from the centre to the tangent is the radius — use the point-to-line distance. (b) $\\triangle AOC$ is right-angled at $O$, so $AC$ and $\\angle ACO$ give the radius; the shaded part is a quarter sector minus a right triangle.",
   [("(a)", "(a)", "$r=\\dfrac{|2(1)-(1)+4|}{\\sqrt{2^{2}+(-1)^{2}}}=\\dfrac{5}{\\sqrt5}=\\sqrt5$，故圆为 $(x-1)^{2}+(y-1)^{2}=5$，即 $\\boxed{x^{2}+y^{2}-2x-2y-3=0}$。",
     "$r=\\dfrac{|2-1+4|}{\\sqrt5}=\\sqrt5$, so the circle is $(x-1)^{2}+(y-1)^{2}=5$, i.e. $\\boxed{x^{2}+y^{2}-2x-2y-3=0}$."),
    ("(b) 半径", "(b) Radius", "$OC\\perp AB$，$\\triangle AOC$ 中 $\\angle AOC=90^{\\circ}$，$AO=AC\\sin30^{\\circ}=3$，故 $r=3\\text{ cm}$；$OD\\perp AB$ 使 $\\angle DOB=90^{\\circ}$。",
     "$OC\\perp AB$, so in right triangle $AOC$, $AO=AC\\sin30^{\\circ}=3$: $r=3\\text{ cm}$, and $OD\\perp AB$ gives $\\angle DOB=90^{\\circ}$."),
    ("(b) 面积", "(b) Area", "阴影 $=$ 扇形 $ODB\\ -\\triangle ODB=\\dfrac14\\pi(3)^{2}-\\dfrac12(3)(3)=\\dfrac{9\\pi}{4}-\\dfrac92\\approx\\boxed{2.57\\text{ cm}^{2}}$。",
     "Shaded $=$ sector $ODB-\\triangle ODB=\\dfrac{9\\pi}{4}-\\dfrac92\\approx\\boxed{2.57\\text{ cm}^{2}}$.")],
   parts=[P("(a)", "5%", "已知某圆的圆心坐标为 $(1,1)$。若直线 $2x-y+4=0$ 是此圆的一条切线，试求此圆方程式。",
            "A circle has centre $(1,1)$ and the line $2x-y+4=0$ is a tangent to it. Find the equation of the circle."),
         P("(b)", "5%", "如图所示，$O$ 为半圆 $ADB$ 的圆心。$OC$ 为直线垂直于 $AB$ 且经圆于 $D$。已知 $\\angle ACO=30^{\\circ}$，$AC=6\\text{ cm}$。试求阴影部分的面积。（答案至小数二位）",
            "In the figure $O$ is the centre of the semicircle $ADB$. $OC\\perp AB$ meets the circle at $D$. Given $\\angle ACO=30^{\\circ}$ and $AC=6\\text{ cm}$, find the area of the shaded region (to 2 decimal places).")],
   fig={"src": "fig-b2.svg", "alt": "半圆 ADB，圆心 O，AB 为直径，OC 垂直于 AB 交圆于 D，C 在 D 上方，∠ACO=30°，阴影为弦 DB 与弧 DB 之间的弓形",
        "caption": "题图：半圆 $ADB$ 以 $AB$ 为直径、$O$ 为圆心，$OC\\perp AB$ 交圆于 $D$，$\\angle ACO=30^{\\circ}$；阴影为弦 $DB$ 与弧 $DB$ 之间的弓形。"})

lq(8, "8", 3, "p2yi7", "10%", "binomial-and-elevation", "二项式常数项与仰角测量",
   "Constant term and an angle-of-elevation problem",
   "试回答下列各题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 写通项 $C_r^{12}\\left(2x^{2}\\right)^{12-r}\\left(-\\dfrac1x\\right)^{r}$，令 $x$ 的指数为 $0$。(b) 在 $\\triangle PQS$ 中先求 $\\angle PSQ=180^{\\circ}-68^{\\circ}-97^{\\circ}=15^{\\circ}$，用正弦定理求 $QS$，再在直角三角形里取高。",
   "(a) Write the general term $C_r^{12}\\left(2x^{2}\\right)^{12-r}\\left(-\\dfrac1x\\right)^{r}$ and set the power of $x$ to $0$. (b) In $\\triangle PQS$ first get $\\angle PSQ=15^{\\circ}$, use the sine rule for $QS$, then take the height in the right triangle.",
   [("(a)", "(a)", "指数 $24-3r=0\\Rightarrow r=8$，常数项 $=C_8^{12}\\cdot2^{4}\\cdot(-1)^{8}=495\\times16=\\boxed{7920}$。",
     "The power is $24-3r$, so $r=8$ and the constant term is $C_8^{12}\\cdot2^{4}=495\\times16=\\boxed{7920}$."),
    ("(b)", "(b)", "$\\angle PQS=180^{\\circ}-83^{\\circ}=97^{\\circ}$，故 $\\angle PSQ=15^{\\circ}$。正弦定理：$QS=\\dfrac{163.57\\sin68^{\\circ}}{\\sin15^{\\circ}}\\approx586.0\\text{ m}$；山高 $=QS\\sin83^{\\circ}\\approx\\boxed{581.6\\text{ m}}$。",
     "$\\angle PQS=180^{\\circ}-83^{\\circ}=97^{\\circ}$, so $\\angle PSQ=15^{\\circ}$. Sine rule gives $QS=\\dfrac{163.57\\sin68^{\\circ}}{\\sin15^{\\circ}}\\approx586.0\\text{ m}$, and the height is $QS\\sin83^{\\circ}\\approx\\boxed{581.6\\text{ m}}$.")],
   parts=[P("(a)", "5%", "求 $\\left(2x^{2}-\\dfrac1x\\right)^{12}$ 展开式中的常数项。",
            "Find the constant term in the expansion of $\\left(2x^{2}-\\dfrac1x\\right)^{12}$."),
         P("(b)", "5%", "如图所示，从平地上两点 $P$ 及 $Q$ 分别测得大山脚卓坤山顶 $S$ 的仰角是 $68^{\\circ}$ 及 $83^{\\circ}$。已知 $P,Q$ 两点的距离是 $163.57\\text{ m}$，求卓坤山的高度。（至小数一位）",
            "From two points $P$ and $Q$ on level ground the angles of elevation of the summit $S$ of Bukit Tokun are $68^{\\circ}$ and $83^{\\circ}$. Given $PQ=163.57\\text{ m}$, find the height of the hill (to 1 decimal place).")],
   fig={"src": "fig-b3.svg", "alt": "P、Q 两点在地面上，P 点仰角 68°，Q 点仰角 83°，S 为山顶，R 为垂足，PQ=163.57m",
        "caption": "题图：$P$、$Q$ 在地面上（$Q$ 在 $P$ 与垂足 $R$ 之间），$S$ 为山顶，$SR\\perp PR$；$\\angle SPR=68^{\\circ}$，$\\angle SQR=83^{\\circ}$，$PQ=163.57\\text{ m}$。"})

lq(9, "9", 3, "p2yi7", "10%", "composite-function-inequality", "复合函数值与分式不等式",
   "Composite function values and a rational inequality",
   "试回答下列各题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 由内到外：先定 $-3$ 落在哪一段，再逐层代入。(b) 移项通分成一个分式，分子 $x^{2}+5x-6=(x+6)(x-1)$，再在数轴上定号（分母 $x(x+2)\\ne0$）。",
   "(a) Work from the inside out: locate $x=-3$ in the correct piece, then substitute layer by layer. (b) Combine into a single fraction whose numerator is $(x+6)(x-1)$, then use a sign chart (with $x(x+2)\\ne0$).",
   [("(a)", "(a)", "$f(-3)=(-3)^{2}+1=10$（因 $-3\\le x\\le5$）。$g(10)=2(10)+5=25$（因 $x>8$）。$f(25)=4(25)-10=90$（因 $x>5$）。故 $f\\left[g\\left(f(-3)\\right)\\right]=\\boxed{90}$。",
     "$f(-3)=9+1=10$ (since $-3\\le x\\le5$); $g(10)=2(10)+5=25$ (since $x>8$); $f(25)=4(25)-10=90$ (since $x>5$). Hence $f\\left[g\\left(f(-3)\\right)\\right]=\\boxed{90}$."),
    ("(b)", "(b)", "$\\dfrac{x+8}{x+2}-\\dfrac3x=\\dfrac{x^{2}+5x-6}{x(x+2)}=\\dfrac{(x+6)(x-1)}{x(x+2)}\\ge0$。临界点 $-6,-2,0,1$，定号得 $x\\le-6$ 或 $-2<x<0$ 或 $x\\ge1$，即 $\\boxed{(-\\infty,-6]\\cup(-2,0)\\cup[1,\\infty)}$。",
     "$\\dfrac{x+8}{x+2}-\\dfrac3x=\\dfrac{(x+6)(x-1)}{x(x+2)}\\ge0$. With critical points $-6,-2,0,1$ the solution is $x\\le-6$, $-2<x<0$ or $x\\ge1$, i.e. $\\boxed{(-\\infty,-6]\\cup(-2,0)\\cup[1,\\infty)}$.")],
   parts=[P("(a)", "5%", "已知函数 $f(x)=\\begin{cases}3x-1,&x<-3\\\\ x^{2}+1,&-3\\le x\\le5\\\\ 4x-10,&x>5\\end{cases}$ 及 $g(x)=\\begin{cases}x^{2}-2x+3,&x\\le-1\\\\ 3(x-1)^{2},&-1<x\\le8\\\\ 2x+5,&x>8\\end{cases}$。求 $f\\left[g\\left(f(-3)\\right)\\right]$ 的值。",
            "Given $f(x)=\\begin{cases}3x-1,&x<-3\\\\ x^{2}+1,&-3\\le x\\le5\\\\ 4x-10,&x>5\\end{cases}$ and $g(x)=\\begin{cases}x^{2}-2x+3,&x\\le-1\\\\ 3(x-1)^{2},&-1<x\\le8\\\\ 2x+5,&x>8\\end{cases}$, find $f\\left[g\\left(f(-3)\\right)\\right]$."),
         P("(b)", "5%", "解不等式 $\\dfrac{x+8}{x+2}\\ge\\dfrac3x$。", "Solve the inequality $\\dfrac{x+8}{x+2}\\ge\\dfrac3x$.")])

lq(10, "10", 4, "p2yi7", "10%", "exponential-log-equations", "指数与对数方程",
   "Exponential and logarithmic equations",
   "试回答下列各题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 令 $u=5^{x}$，方程化成 $u^{2}-31u+150=0$。(b) 两边都化成以 $2$ 为底：$2^{3+\\lg x}=2^{2+2\\lg(x-20)}$，再比较指数，注意 $x>20$。",
   "(a) Put $u=5^{x}$ to get $u^{2}-31u+150=0$. (b) Write both sides to base 2: $2^{3+\\lg x}=2^{2+2\\lg(x-20)}$, compare exponents, and remember $x>20$.",
   [("(a) 换元", "(a) Substitute", "令 $u=5^{x}$：$u^{2}-6u=25u-150\\Rightarrow u^{2}-31u+150=0\\Rightarrow(u-25)(u-6)=0$。",
     "With $u=5^{x}$: $u^{2}-6u=25u-150$, so $u^{2}-31u+150=0$ and $(u-25)(u-6)=0$."),
    ("(a) 答案", "(a) Answer", "$5^{x}=25\\Rightarrow\\boxed{x=2}$；$5^{x}=6\\Rightarrow\\boxed{x=\\log_56\\approx1.113}$。",
     "$5^{x}=25$ gives $\\boxed{x=2}$; $5^{x}=6$ gives $\\boxed{x=\\log_56\\approx1.113}$."),
    ("(b)", "(b)", "$2^{3+\\lg x}=2^{2+2\\lg(x-20)}\\Rightarrow3+\\lg x=2+2\\lg(x-20)\\Rightarrow\\lg x=2\\lg(x-20)-1$。取 $10$ 的幂：$x=\\dfrac{(x-20)^{2}}{10}\\Rightarrow x^{2}-50x+400=0\\Rightarrow x=10$ 或 $x=40$；因 $x>20$，故 $\\boxed{x=40}$。",
     "$2^{3+\\lg x}=2^{2+2\\lg(x-20)}$ gives $\\lg x=2\\lg(x-20)-1$, so $x=\\dfrac{(x-20)^{2}}{10}$ and $x^{2}-50x+400=0$, i.e. $x=10$ or $40$. Since $x>20$, $\\boxed{x=40}$.")],
   parts=[P("(a)", "5%", "解方程式 $5^{2x}-6\\left(5^{x}\\right)=25\\left(5^{x}-6\\right)$。",
            "Solve $5^{2x}-6\\left(5^{x}\\right)=25\\left(5^{x}-6\\right)$."),
         P("(b)", "5%", "解方程式 $2^{3}\\times2^{\\lg x}=4^{1+\\lg(x-20)}$。",
            "Solve $2^{3}\\times2^{\\lg x}=4^{1+\\lg(x-20)}$.")])

lq(11, "11", 4, "p2yi7", "10%", "cubic-curve", "三次函数的增减与拐点、切线斜率",
   "Increasing/decreasing intervals and a point on a curve",
   "试回答下列各题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 先求 $f'(x)$ 并因式分解定增减区间；拐点用 $f''(x)=0$ 再加检验 $f''$ 变号。(b) 点 $(1,7)$ 在曲线上、且该处斜率为 $2$，联立两式解 $a,b$。",
   "(a) Factor $f'(x)$ to get the intervals; the point of inflexion comes from $f''(x)=0$. (b) The point $(1,7)$ lies on the curve and the slope there is $2$ — solve the two equations for $a$ and $b$.",
   [("(a)(i)", "(a)(i)", "$f'(x)=\\boxed{3x^{2}+4x-4}$。", "$f'(x)=\\boxed{3x^{2}+4x-4}$."),
    ("(a)(ii)", "(a)(ii)", "$3x^{2}+4x-4=0\\Rightarrow x=-2$ 或 $x=\\dfrac23$。$f'>0$ 在 $x<-2$ 及 $x>\\dfrac23$：递增区间 $\\boxed{(-\\infty,-2)}$ 与 $\\boxed{\\left(\\dfrac23,\\infty\\right)}$；递减区间 $\\boxed{\\left(-2,\\dfrac23\\right)}$。",
     "$3x^{2}+4x-4=0$ at $x=-2$ and $x=\\dfrac23$. Increasing on $\\boxed{(-\\infty,-2)}$ and $\\boxed{\\left(\\dfrac23,\\infty\\right)}$, decreasing on $\\boxed{\\left(-2,\\dfrac23\\right)}$."),
    ("(a)(iii)", "(a)(iii)", "$f''(x)=6x+4=0\\Rightarrow x=-\\dfrac23$，$f\\left(-\\dfrac23\\right)=-\\dfrac{8}{27}+\\dfrac89+\\dfrac83+2=\\dfrac{142}{27}\\approx5.26$，拐点为 $\\boxed{\\left(-\\dfrac23,\\dfrac{142}{27}\\right)}$。",
     "$f''(x)=6x+4=0$ gives $x=-\\dfrac23$ and $f\\left(-\\dfrac23\\right)=\\dfrac{142}{27}$, so the point of inflexion is $\\boxed{\\left(-\\dfrac23,\\dfrac{142}{27}\\right)}$."),
    ("(b)", "(b)", "过点：$a+b=7$；$y'=-\\dfrac{a}{x^{2}}+2bx$，$x=1$ 时为 $-a+2b=2$。解得 $a=7-b$ 代入：$-7+b+2b=2\\Rightarrow b=3$，$a=4$，即 $\\boxed{a=4,\\ b=3}$。",
     "The point gives $a+b=7$; $y'=-\\dfrac{a}{x^{2}}+2bx$ at $x=1$ gives $-a+2b=2$. Solving, $\\boxed{a=4,\\ b=3}$.")],
   parts=[P("(a)", "5%", "函数 $f(x)=x^{3}+2x^{2}-4x+2$，求 (i) $f'(x)$；(ii) 增、减函数的区间；(iii) 拐点坐标。",
            "For $f(x)=x^{3}+2x^{2}-4x+2$ find (i) $f'(x)$; (ii) the intervals where it increases and decreases; (iii) the coordinates of the point of inflexion."),
         P("(b)", "5%", "已知曲线 $y=\\dfrac{a}{x}+bx^{2}$ 在点 $(1,7)$ 的斜率为 $2$，求 $a$ 与 $b$ 的值。",
            "The curve $y=\\dfrac ax+bx^{2}$ has slope $2$ at the point $(1,7)$. Find $a$ and $b$.")])

lq(12, "12", 4, "p2yi7", "10%", "maximum-and-approximation", "最大值与近似值",
   "Maximum value and approximation",
   "试回答下列各题，各小题各自独立。",
   "Answer the following parts; each part is independent.",
   "(a) 由二次式解出 $y^{2}=\\dfrac{6x-5x^{2}}{3}$ 代入目标式，化成一元二次函数求顶点。(b) 用 $\\sqrt[3]{x}$ 在 $x=27$ 处的切线做线性近似，$\\Delta x=0.6$。",
   "(a) Solve the relation for $y^{2}=\\dfrac{6x-5x^{2}}{3}$ and substitute to get a quadratic in $x$. (b) Linearise $\\sqrt[3]{x}$ near $x=27$ with $\\Delta x=0.6$.",
   [("(a)", "(a)", "$3y^{2}=6x-5x^{2}$，故 $x^{2}+6y^{2}+6x=x^{2}+2\\left(6x-5x^{2}\\right)+6x=-9x^{2}+18x=-9(x-1)^{2}+9\\le9$。$x=1$ 时 $y^{2}=\\dfrac13$（合法），故最大值为 $\\boxed{9}$。",
     "$3y^{2}=6x-5x^{2}$, so $x^{2}+6y^{2}+6x=x^{2}+2(6x-5x^{2})+6x=-9(x-1)^{2}+9\\le9$; at $x=1$, $y^{2}=\\dfrac13$ is valid, so the maximum is $\\boxed{9}$."),
    ("(b)", "(b)", "$y=x^{1/3}$，$y'=\\dfrac13x^{-2/3}$，$x=27$ 时 $y=3$、$y'=\\dfrac13\\cdot\\dfrac19=\\dfrac1{27}$。$\\Delta x=0.6$：$\\sqrt[3]{27.6}\\approx3+\\dfrac1{27}(0.6)=3+\\dfrac{1}{45}=\\boxed{\\dfrac{136}{45}}$（$\\approx3.0222$）。",
     "$y=x^{1/3}$, $y'=\\dfrac13x^{-2/3}$; at $x=27$, $y=3$ and $y'=\\dfrac1{27}$. With $\\Delta x=0.6$, $\\sqrt[3]{27.6}\\approx3+\\dfrac{0.6}{27}=\\boxed{\\dfrac{136}{45}}\\approx3.0222$.")],
   parts=[P("(a)", "5%", "若 $5x^{2}+3y^{2}=6x$，求 $x^{2}+6y^{2}+6x$ 的最大值。",
            "If $5x^{2}+3y^{2}=6x$, find the maximum value of $x^{2}+6y^{2}+6x$."),
         P("(b)", "5%", "以微分法，近似计算 $\\sqrt[3]{27.6}$，答案以分数表示。",
            "Using differentiation, approximate $\\sqrt[3]{27.6}$ and give the answer as a fraction.")])

data = {
    "paper": "2023-jitsin-pre",
    "section": "",
    "note": "2023 年度大山脚日新独立中学第二期考（预考）· 高级数学 · 试卷一（A 组 16 题选择题 40%）与试卷二（甲组 5 题必答 20%，乙组 7 题选答 4 题 40%）。原卷为中文命题，英文为本站翻译。",
    "questions": Q,
}
out = os.path.join(ROOT, "data", "questions-2023-jitsin-pre.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(Q), "questions")