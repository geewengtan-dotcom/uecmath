# -*- coding: utf-8 -*-
"""按外部复核清单（A1-A6 / B1-B8 / C1-C3）修订题目数据。只改已核实的项。"""
import json, io, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
FIXED = []


def load(slug):
    return json.load(io.open(os.path.join(DATA, "questions-%s.json" % slug), encoding="utf-8"))


def save(slug, doc):
    with io.open(os.path.join(DATA, "questions-%s.json" % slug), "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def get(doc, key):
    for q in doc["questions"]:
        k = ("%s-%s" % (q["section"], q["no"])) if q.get("section") else str(q["no"])
        if k == key:
            return q
    raise KeyError(key)


def need(text, sub):
    assert sub in text, "期望片段不存在：%s" % sub


def setstep(q, idx, text, text_en):
    q["solution"][idx]["text"] = text
    q["solution"][idx]["textEn"] = text_en


# ---------- A1 2025-jitsin 选择题 14 ----------
d = load("2025-jitsin"); q = get(d, "14")
need(q["solution"][0]["text"], "210")
q["answer"] = 2
setstep(q, 0,
        "由 $100^{\\circ}E$ 向东先到 $180^{\\circ}$，走了 $80^{\\circ}$；再从 $180^{\\circ}$ 到 $110^{\\circ}W$，走了 $70^{\\circ}$。故经度差 $\\Delta\\lambda=80^{\\circ}+70^{\\circ}=150^{\\circ}$（不是 $210^{\\circ}$）。",
        "Sailing due east from $100^{\\circ}E$, the ship reaches $180^{\\circ}$ after $80^{\\circ}$, then $110^{\\circ}W$ after a further $70^{\\circ}$. So $\\Delta\\lambda=80^{\\circ}+70^{\\circ}=150^{\\circ}$ (not $210^{\\circ}$).")
setstep(q, 1,
        "$d=60\\times\\cos45^{\\circ}\\times150=60\\times\\dfrac{\\sqrt{2}}{2}\\times150\\approx6363.96$ 海里，选 C。",
        "$d=60\\times\\cos45^{\\circ}\\times150=60\\times\\dfrac{\\sqrt{2}}{2}\\times150\\approx6363.96$ nautical miles, so C.")
if q.get("hint", "").find("经度差") >= 0:
    pass
FIXED.append("2025-jitsin Q14 答案 D→C，经度差 210°→150°")
save("2025-jitsin", d)

# ---------- A2 2025-jitsin-I 甲组 5(b) ----------
d = load("2025-jitsin-I"); q = get(d, "p2jia-5")
need(q["solution"][3]["text"], "86400")
setstep(q, 3,
        "元音整体作一块，与 $4$ 个辅音 L, V, M, M 共 $5$ 件，其中 M 重复：$\\dfrac{5!}{2!}=60$；元音块内部 $\\dfrac{5!}{2!}=60$。故共 $60\\times60=3600$ 种。",
        "Treat the vowels as one block: together with L, V, M, M there are 5 items with M repeated, giving $\\dfrac{5!}{2!}=60$; inside the block the vowels give $\\dfrac{5!}{2!}=60$. Hence $60\\times60=3600$ arrangements.")
setstep(q, 4,
        "$P=\\dfrac{3600}{90720}=\\dfrac{5}{126}$。（原先误把辅音排了两遍，得 $20/21$。）",
        "$P=\\dfrac{3600}{90720}=\\dfrac{5}{126}$. (The earlier working counted the consonants twice.)")
FIXED.append("2025-jitsin-I 甲 5(b) 概率 20/21→5/126")
save("2025-jitsin-I", d)

# ---------- A3 2023-chungkwo 乙 9 ----------
d = load("2023-chungkwo"); q = get(d, "p2yi4-9")
need(q["solution"][2]["text"], "0.9957")
setstep(q, 2,
        "$\\cos A=\\dfrac{7^{2}+5^{2}-6^{2}}{2\\times7\\times5}=\\dfrac{38}{70}=0.5429$，$A=0.9970$ rad（$57.12^{\\circ}$）。三内角之和 $0.7752+1.3694+0.9970=\\pi$，可作校核。",
        "$\\cos A=\\dfrac{7^{2}+5^{2}-6^{2}}{2\\times7\\times5}=\\dfrac{38}{70}=0.5429$, so $A=0.9970$ rad ($57.12^{\\circ}$). Check: $0.7752+1.3694+0.9970=\\pi$.")
setstep(q, 3,
        "$\\dfrac12(3)^{2}(0.9970)=4.4863$ cm$^{2}$。", "$\\dfrac12(3)^{2}(0.9970)=4.4863$ cm$^{2}$.")
setstep(q, 7,
        "$14.6969-(4.4863+6.2015+2.7389)=1.2702\\approx1.27$ cm$^{2}$。",
        "$14.6969-(4.4863+6.2015+2.7389)=1.2702\\approx1.27$ cm$^{2}$.")
q["issue"] = "原卷 (a) 印「$\\angle GAB$」，但 $G$ 落在 $BC$ 上，$\\angle GAB$ 与 $\\triangle ABC$ 的内角 $\\angle BAC$ 并不是同一个角；(b) 的扇形 $AEF$ 需要的是 $\\angle BAC$，原卷手写解答亦按 $\\angle BAC$ 计算。此处按 $\\angle BAC$ 作答，题干照原卷呈现。"
q["issueEn"] = "The paper prints $\\angle GAB$, but $G$ lies on $BC$, so $\\angle GAB$ is not the interior angle $\\angle BAC$ of $\\triangle ABC$; part (b) needs $\\angle BAC$, and the handwritten solution on the paper uses $\\angle BAC$ as well. Answered with $\\angle BAC$; the stem is kept as printed."
FIXED.append("2023-chungkwo 乙9 ∠A 0.9957→0.9970，扇形与阴影面积随之更正（4.4806→4.4863，1.28→1.27），并加 ∠GAB 说明")
save("2023-chungkwo", d)

# ---------- A4 2023-chungkwo 甲 2(b) ----------
d = load("2023-chungkwo"); q = get(d, "p2jia-2")
need(q["solution"][4]["text"], "0.8475")
setstep(q, 4,
        "$\\cos\\theta=\\dfrac{24}{\\sqrt{576+225}}=\\dfrac{24}{\\sqrt{801}}=0.8480$，$\\theta=32.01^{\\circ}$（约 $32^{\\circ}1'$）。也可用 $\\tan\\theta=\\dfrac{15}{24}$ 校核。",
        "$\\cos\\theta=\\dfrac{24}{\\sqrt{576+225}}=\\dfrac{24}{\\sqrt{801}}=0.8480$, so $\\theta=32.01^{\\circ}$ (about $32^{\\circ}1'$). Cross-check with $\\tan\\theta=\\dfrac{15}{24}$.")
FIXED.append("2023-chungkwo 甲2(b) 0.8475/32.08°→0.8480/32.01°")
save("2023-chungkwo", d)

# ---------- A5 2023-chungkwo 乙 7(c) 改用克兰姆法则 ----------
d = load("2023-chungkwo"); q = get(d, "p2yi4-7")
old = q["solution"]
assert "由 z=3" in old[-2]["label"], old[-2]["label"]
q["solution"] = old[:-2] + [
    {"label": "D", "labelEn": "D",
     "text": "$D=\\begin{vmatrix}1&3&-1\\\\ 3&6&-2\\\\ 2&4&1\\end{vmatrix}=1(6+8)-3(3+4)+(-1)(12-12)=-7$。",
     "textEn": "$D=\\begin{vmatrix}1&3&-1\\\\ 3&6&-2\\\\ 2&4&1\\end{vmatrix}=1(6+8)-3(3+4)+(-1)(12-12)=-7$."},
    {"label": "D_z", "labelEn": "D_z",
     "text": "把第三列换成常数列 $(0,-22,m)$ 前先写出 $D_{z}=\\begin{vmatrix}1&3&-2\\\\ 3&6&-5\\\\ 2&4&m\\end{vmatrix}=1(6m+20)-3(3m+10)+(-2)(12-12)=-3m-10$。",
     "textEn": "$D_{z}=\\begin{vmatrix}1&3&-2\\\\ 3&6&-5\\\\ 2&4&m\\end{vmatrix}=1(6m+20)-3(3m+10)+(-2)(12-12)=-3m-10$."},
    {"label": "克兰姆法则", "labelEn": "Cramer's rule",
     "text": "$z=\\dfrac{D_{z}}{D}=3$，即 $\\dfrac{-3m-10}{-7}=3$，$-3m-10=-21$，$m=\\dfrac{11}{3}$。",
     "textEn": "$z=\\dfrac{D_{z}}{D}=3$, i.e. $\\dfrac{-3m-10}{-7}=3$, so $-3m-10=-21$ and $m=\\dfrac{11}{3}$."},
]
if not q.get("hint"):
    q["hint"] = "题目指定用克兰姆法则：先算系数行列式 $D$，再把 $z$ 所在的那一列换成常数列得到 $D_z$，由 $z=D_z/D$ 解 $m$。"
    q["hintEn"] = "Cramer's rule is required: compute $D$, replace the column of $z$ by the constants to get $D_z$, then use $z=D_z/D$ to find $m$."
FIXED.append("2023-chungkwo 乙7(c) 改为克兰姆法则求解")
save("2023-chungkwo", d)

# ---------- A6 2026-payfong 卷二 4 改用组界 ----------
d = load("2026-payfong"); q = get(d, "p2a-24")
need(q["solution"][0]["text"], "64.44")
q["solution"] = [
    {"label": "组界", "labelEn": "Class boundaries",
     "text": "组别以整数成绩列出（$30-39$ 等），组界为 $29.5-39.5$ 一类，故众数所在组的下组界是 $59.5$ 而不是 $60$。",
     "textEn": "The classes are given for integer scores ($30-39$ etc.), so the class boundaries are of the form $29.5-39.5$; the lower boundary of the modal class is $59.5$, not $60$."},
    {"label": "(a) 众数", "labelEn": "(a) Mode",
     "text": "最高频组 $60-69$（频数 $12$），前组 $8$、后组 $7$：$M_o=59.5+\\dfrac{12-8}{(12-8)+(12-7)}\\times10=59.5+\\dfrac{40}{9}\\approx63.94$。",
     "textEn": "Modal class $60-69$ (frequency $12$), with $8$ before and $7$ after: $M_o=59.5+\\dfrac{12-8}{(12-8)+(12-7)}\\times10=59.5+\\dfrac{40}{9}\\approx63.94$."},
    {"label": "(b) 中位数", "labelEn": "(b) Median",
     "text": "累计频数 $2,7,15,27$，第 $20$ 个数落在 $60-69$ 组：$M_e=59.5+\\dfrac{20-15}{12}\\times10=59.5+\\dfrac{50}{12}\\approx63.67$。",
     "textEn": "Cumulative frequencies $2,7,15,27$ place the 20th value in $60-69$: $M_e=59.5+\\dfrac{20-15}{12}\\times10=59.5+\\dfrac{50}{12}\\approx63.67$."},
    {"label": "答案", "labelEn": "Answer",
     "text": "众数 $\\approx63.94$；中位数 $\\approx63.67$。（若照组下限 $60$ 起算会得 $64.44$ 与 $64.17$，与组界口径不符。）",
     "textEn": "Mode $\\approx63.94$; median $\\approx63.67$. (Starting from the lower class limit $60$ would give $64.44$ and $64.17$, which is inconsistent with class boundaries.)"},
]
FIXED.append("2026-payfong 卷二4 众数/中位数改用组界 59.5（63.94 / 63.67）")
save("2026-payfong", d)

# ---------- B1 2026-payfong Q8 另解 ----------
d = load("2026-payfong"); q = get(d, "8")
q["alt"]["body"] = "四个选项的差别只在端点的开闭，所以根本不用解完不等式。$x=-3$、$x=0$ 是分母零点，必须排除——**C、D 把 $-3$ 写成了闭区间**，直接淘汰，只剩 A、B；再代 $x=\\dfrac{9}{2}$：左边 $\\dfrac{5}{7.5}=\\dfrac{2}{3}$，右边 $\\dfrac{3}{4.5}=\\dfrac{2}{3}$，两边相等，所以右端点必须取闭区间，A 淘汰，答案是 **B**。"
q["alt"]["bodyEn"] = "The four options differ only in whether the endpoints are open or closed. $x=-3$ and $x=0$ are zeros of the denominator and must be excluded — **C and D write $-3$ as closed**, so they are out, leaving A and B. Now try $x=\\dfrac92$: both sides equal $\\dfrac23$, so this endpoint must be included; A is out and the answer is **B**."
FIXED.append("2026-payfong Q8 另解 端点判断与结论更正（C、D 淘汰，答案 B）")
save("2026-payfong", d)

# ---------- B2/B3/B4 2026-pinhua-II ----------
d = load("2026-pinhua-II")
q = get(d, "7")
q["alt"]["body"] = "四个选项的 $c/a$ 依次是 $9$、$-9$、$9$、$3$，只筛掉 B、D，剩 A、C。再用两根之和：$z+\\bar z=\\dfrac23$，即 $-\\dfrac{b}{a}=\\dfrac23$——A 的为 $-\\dfrac23$，不合；只剩 C。"
q["alt"]["bodyEn"] = "The values of $c/a$ are $9$, $-9$, $9$, $3$, which removes only B and D, leaving A and C. Then use the sum of roots: $z+\\bar z=\\dfrac23$, i.e. $-\\dfrac{b}{a}=\\dfrac23$ — option A gives $-\\dfrac23$, so it fails; only C remains."
FIXED.append("2026-pinhua-II Q7 另解 c/a 判断更正（只筛掉 B、D）")

q = get(d, "12")
setstep(q, 1,
        "$r=5$ 的两个选项：A 给 $(3,-4)$、B 给 $(3,4)$，都不是 $(-3,4)$；D 用 $r=-5$ 配 $126.87^{\\circ}$，得 $(-5\\times(-\\tfrac35),\\ -5\\times\\tfrac45)=(3,-4)$，也不对。",
        "With $r=5$: A gives $(3,-4)$ and B gives $(3,4)$, neither is $(-3,4)$. D pairs $r=-5$ with $126.87^{\\circ}$ and gives $(3,-4)$, also wrong.")
q["alt"]["body"] = "点落在第二象限，$\\tan\\theta=-\\dfrac43$。取 $r=-5$ 相当于把方向反转 $180^{\\circ}$，角就取第四象限的 $-53.13^{\\circ}$，C 正是这个写法：$x=-5\\cos(-53.13^{\\circ})=-3$，$y=-5\\sin(-53.13^{\\circ})=4$。"
q["alt"]["bodyEn"] = "The point lies in the second quadrant with $\\tan\\theta=-\\dfrac43$. Taking $r=-5$ reverses the direction by $180^{\\circ}$, so the angle becomes the fourth-quadrant $-53.13^{\\circ}$ — exactly what C writes: $x=-5\\cos(-53.13^{\\circ})=-3$ and $y=-5\\sin(-53.13^{\\circ})=4$."
FIXED.append("2026-pinhua-II Q12 排除步骤与另解更正（A→(3,−4)、B→(3,4)、D→(3,−4)）")

q = get(d, "14")
q.pop("alt", None)
FIXED.append("2026-pinhua-II Q14 删除不成立的另解（sin3x 在 [0,π/2] 上会变号）")

q = get(d, "p2jia-19")
q["alt"]["body"] = "被积函数可以拆成 $\\dfrac{1}{x\\sqrt{1-x^{2}}}+\\dfrac{2}{x^2\\sqrt{1-x^{2}}}$：第一项代 $u=\\sqrt{1-x^{2}}$ 立刻出对数；第二项是 $\\left(\\dfrac{\\sqrt{1-x^{2}}}{x}\\right)'$ 的 $-2$ 倍（因为 $\\left(\\dfrac{\\sqrt{1-x^{2}}}{x}\\right)'=-\\dfrac{1}{x^{2}\\sqrt{1-x^{2}}}$），一次就能积出，两项分别处理更省事。"
q["alt"]["bodyEn"] = "Split the integrand into $\\dfrac{1}{x\\sqrt{1-x^{2}}}+\\dfrac{2}{x^2\\sqrt{1-x^{2}}}$: the first term gives a logarithm under $u=\\sqrt{1-x^{2}}$; the second is $-2$ times $\\left(\\dfrac{\\sqrt{1-x^{2}}}{x}\\right)'$, since $\\left(\\dfrac{\\sqrt{1-x^{2}}}{x}\\right)'=-\\dfrac{1}{x^{2}\\sqrt{1-x^{2}}}$."
FIXED.append("2026-pinhua-II 甲19 另解「一半」→「−2 倍」")

q = get(d, "p2bing-27")
need(q["solution"][4]["text"], "(2k+2)")
setstep(q, 4,
        "六个根的角度依次为 $\\pm\\dfrac{2\\pi}{9}$、$\\pm\\dfrac{4\\pi}{9}$、$\\pm\\dfrac{8\\pi}{9}$，即 $40^{\\circ},80^{\\circ},160^{\\circ},200^{\\circ},280^{\\circ},320^{\\circ}$。",
        "The six arguments are $\\pm\\dfrac{2\\pi}{9}$, $\\pm\\dfrac{4\\pi}{9}$, $\\pm\\dfrac{8\\pi}{9}$, i.e. $40^{\\circ},80^{\\circ},160^{\\circ},200^{\\circ},280^{\\circ},320^{\\circ}$.")
FIXED.append("2026-pinhua-II 丙27 六根通式改为角度列表（原式含 120°，不对）")
save("2026-pinhua-II", d)

# ---------- B7/B8/C2 2025-jitsin ----------
d = load("2025-jitsin")
q = get(d, "p2jia-3")
q["hint"] = "$M$ 在 $B$ 的外侧，故 $B$ 以 $1:3$ 内分 $AM$：$B=\\dfrac{3A+1\\cdot M}{4}$，反解得 $M=4B-3A$。先由 $M$ 的横坐标求 $A$，再由 $A$ 在直线上定出纵坐标。"
q["hintEn"] = "$M$ lies beyond $B$, so $B$ divides $AM$ internally in $1:3$: $B=\\dfrac{3A+1\\cdot M}{4}$, hence $M=4B-3A$. Use the $x$-coordinate of $M$ to find $A$, then place $A$ on the line."
setstep(q, 0,
        "$MA:MB=4:3$ 且 $M$ 在 $B$ 的外侧 $\\Rightarrow AB:BM=1:3$，故 $B=\\dfrac{3A+M}{1+3}$，反解得 $M=4B-3A$。",
        "$MA:MB=4:3$ with $M$ beyond $B$ gives $AB:BM=1:3$, so $B=\\dfrac{3A+M}{4}$ and hence $M=4B-3A$.")
FIXED.append("2025-jitsin 甲3 提示残缺与变量写错（B=(3A+M)/4）")

q = get(d, "p2yi4-6")
need(q["solution"][4]["text"], "681100")
setstep(q, 4,
        "$\\sum\\limits_{5}^{100}=\\left(2\\sum\\limits_{1}^{100}k^{2}+\\sum\\limits_{1}^{100}k-6\\times100\\right)-\\left(2\\sum\\limits_{1}^{4}k^{2}+\\sum\\limits_{1}^{4}k-6\\times4\\right)=(2\\times338350+5050-600)-(2\\times30+10-24)=681150-46=681104$。",
        "$\\sum\\limits_{5}^{100}=\\left(2\\sum\\limits_{1}^{100}k^{2}+\\sum\\limits_{1}^{100}k-6\\times100\\right)-\\left(2\\sum\\limits_{1}^{4}k^{2}+\\sum\\limits_{1}^{4}k-6\\times4\\right)=(2\\times338350+5050-600)-(2\\times30+10-24)=681150-46=681104$.")
FIXED.append("2025-jitsin 乙6(b) 中间值 681100→681150")

q = get(d, "p2yi4-9")
q["zh"] = "已知正方形 $PQRS$ 的三个顶点 $P(1,2)$、$Q(5,4)$ 及 $R(3,8)$。(a)、(b) 两小题各自独立。"
q["en"] = "The three vertices $P(1,2)$, $Q(5,4)$ and $R(3,8)$ of a square $PQRS$ are given. Parts (a) and (b) are independent."
FIXED.append("2025-jitsin 乙9 补回前导句（正方形 PQRS 的三个顶点）")

q = get(d, "p2yi4-10")
q["zh"] = "取英文字 $\\text{BALLOON}$ 的全部字母加以排列，试求其不同排列之数目。(a)、(b) 两小题各自独立。"
q["en"] = "Consider all the arrangements of the letters in the word $\\text{BALLOON}$. Parts (a) and (b) are independent."
FIXED.append("2025-jitsin 乙10 补回前导句（BALLOON 的排列）")

q = get(d, "p2yi4-12")
q["zh"] = "已知函数 $y=\\dfrac{2x}{3x^{2}+7}$。图 1 中的阴影区域由曲线 $x^{2}=4y$ 与直线 $y=x$ 围成。(a)、(b) 两小题各自独立。"
q["en"] = "Given the function $y=\\dfrac{2x}{3x^{2}+7}$. In Fig. 1 the shaded region is bounded by the curve $x^{2}=4y$ and the line $y=x$. Parts (a) and (b) are independent."
FIXED.append("2025-jitsin 乙12 补回前导句（y=2x/(3x²+7)、阴影区域的两条曲线）")
save("2025-jitsin", d)

# ---------- C1 2023-chungkwo 乙 10 补条件与表格 ----------
d = load("2023-chungkwo"); q = get(d, "p2yi4-10")
q["zh"] = "在干旱的季节，遇到烟霾日的概率为 $0.55$。"
q["en"] = "During a dry season the probability of a hazy day is $0.55$."
parts = q["parts"]
for p in parts:
    if p["label"] == "(a)(i)":
        p["zh"] = "求一周内遇到 $3$ 天烟霾日的概率。"
        p["en"] = "Find the probability that there are exactly 3 hazy days in a week."
    if p["label"] == "(a)(ii)":
        p["zh"] = "求一周内遇到至少 $2$ 天烟霾日的概率。（所有答案准确至 $4$ 位小数）"
        p["en"] = "Find the probability that there are at least 2 hazy days in a week. (Give all answers correct to 4 decimal places.)"
    if p["label"] == "(b)(i)":
        p["zh"] = "表 1 是 $40$ 位男学生与 $30$ 位女学生在数学测验中的成绩分析。求 $m$ 与 $f$ 的值。"
        p["en"] = "Table 1 analyses the marks of 40 boys and 30 girls in a mathematics test. Find $m$ and $f$."
    if p["label"] == "(b)(ii)":
        p["zh"] = "求 $v_x$ 与 $v_y$ 的值。"
        p["en"] = "Find $v_x$ and $v_y$."
q["table"] = {
    "head": [{"zh": "", "en": ""}, {"zh": "平均数", "en": "Mean"}, {"zh": "分数的平方和", "en": "Sum of squares"},
             {"zh": "标准差", "en": "Standard deviation"}, {"zh": "变异系数", "en": "Coefficient of variation"}],
    "rows": [[{"zh": "男学生 $x$（40 位）", "en": "Boys $x$ (40)"}, "$\\bar x=53$", "$\\sum x^{2}=113840$", "$\\sigma_x=m$", "$v_x$"],
             [{"zh": "女学生 $y$（30 位）", "en": "Girls $y$ (30)"}, "$\\bar y=67$", "$\\sum y^{2}=135570$", "$\\sigma_y=f$", "$v_y$"]],
}
FIXED.append("2023-chungkwo 乙10 补「一周内」「40 男 30 女」与表 1")
save("2023-chungkwo", d)

# ---------- C3 2025-jitsin-I Q11 说明补一句核对 ----------
d = load("2025-jitsin-I"); q = get(d, "11")
q["issue"] = ("按原卷数据 $c=10\\text{ cm}$、$\\angle C=60^{\\circ}$ 算得外接圆面积 $\\dfrac{100\\pi}{3}\\approx104.7$，四个选项都不符（A 是周长 $\\dfrac{20\\sqrt3}{3}\\pi$，D 是答案的两倍）。"
              "已核对扫描页 p.3，原卷确实印 $c=10\\text{ cm}$，故非录入笔误；保留原样、不标答案，供师生核对。")
q["issueEn"] = ("With $c=10\\text{ cm}$ and $\\angle C=60^{\\circ}$ the circumcircle has area $\\dfrac{100\\pi}{3}\\approx104.7$, which matches none of the options "
                "(A is the circumference $\\dfrac{20\\sqrt3}{3}\\pi$ and D is twice the area). The scan on p.3 does print $c=10\\text{ cm}$, so this is not a transcription slip; the item is kept as printed with no key.")
FIXED.append("2025-jitsin-I Q11 说明补充：已核对扫描页确为 c=10 cm")
save("2025-jitsin-I", d)

print("已修订 %d 处：" % len(FIXED))
for i, s in enumerate(FIXED, 1):
    print(" ", i, s)