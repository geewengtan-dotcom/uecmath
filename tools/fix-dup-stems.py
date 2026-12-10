# -*- coding: utf-8 -*-
"""去掉「题干把子题又抄一遍」的重复：题干只留共享情境/一句引导语，子题各自写全条件。
   影响卷：2023-peimin(Q6/Q7/Q9/Q10/Q11/Q12)、2025-chung-hwa-pre(Q6/Q7/Q9/Q10/Q11/Q12)、2026-sinmin(Q12)
   注意：本脚本直接改 data/*.json（build.mjs 读的是它），重跑 gen-*.py 会覆盖，需重跑本脚本。"""
import io, json, os

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
LEAD_ZH = "解下列各小题。"
LEAD_EN = "Solve each of the following."


def load(slug):
    p = os.path.join(ROOT, "data", "questions-%s.json" % slug)
    return p, json.load(io.open(p, encoding="utf-8"))


def q_of(d, label):
    for q in d["questions"]:
        if str(q.get("label")) == label and q.get("parts"):
            return q
    raise SystemExit("question not found: " + label)


def part(q, label):
    for p in q["parts"]:
        if p["label"] == label:
            return p
    raise SystemExit("part not found: " + label)


# ---------------- 2023 培民 毕业考 ----------------
p, d = load("2023-peimin")

for lab in ("6", "7", "11", "12"):
    q = q_of(d, lab)
    q["zh"], q["en"] = LEAD_ZH, LEAD_EN

q = q_of(d, "9")
q["zh"], q["en"] = LEAD_ZH, LEAD_EN
b1 = part(q, "(b)(i)")
b1["zh"] = "已知 $\\sqrt3\\cos\\theta-\\sin\\theta=R\\cos(\\theta+\\alpha)$，其中 $R>0$ 且 $0^\\circ<\\alpha<90^\\circ$，求 $R$ 及 $\\alpha$ 的值。"
b1["en"] = ("Given that $\\sqrt3\\cos\\theta-\\sin\\theta=R\\cos(\\theta+\\alpha)$, where $R>0$ and "
            "$0^\\circ<\\alpha<90^\\circ$, find $R$ and $\\alpha$.")

q = q_of(d, "10")
q["zh"] = "(a) 一个袋子装有 $4$ 个红球、$6$ 个白球。(b) 一个南利汉堡档于 $2015$ 年及 $2019$ 年的每月开销如表 1 所示。"
q["en"] = ("(a) A bag contains $4$ red balls and $6$ white balls. (b) The monthly expenses of a burger stall "
           "in $2015$ and $2019$ are shown in Table 1.")

io.open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
print("peimin done")

# ---------------- 2025 中华 预考 ----------------
p, d = load("2025-chung-hwa-pre")

for lab in ("6", "9", "12"):
    q = q_of(d, lab)
    q["zh"], q["en"] = LEAD_ZH, LEAD_EN

# Q7：共享条件是「α、β 是 x(x−4)=2p−7 的两实根」，留在题干
q = q_of(d, "7")
q["zh"] = "已知 $\\alpha$ 和 $\\beta$ 为方程式 $x(x-4)=2p-7$ 的两个实数根，$p$ 是常数。"
q["en"] = ("Given that $\\alpha$ and $\\beta$ are the two real roots of the equation $x(x-4)=2p-7$, "
           "where $p$ is a constant.")

# Q10：(a)(b) 条件补全到子题里，题干只留引导语
q = q_of(d, "10")
q["zh"], q["en"] = LEAD_ZH, LEAD_EN
a = part(q, "(a)")
a["zh"] = ("已知一酸奶生产商所生产的瓶罐酸奶容量呈常态分配，平均容量为 $300$ ml，标准差为 $2$ ml。"
           "若罐中容量少于 $294$ ml 的酸奶将被当作不合格，则在 $9000$ 罐酸奶中估计有多少罐不合格。")
a["en"] = ("The capacity of the bottles of yoghurt produced by a manufacturer is normally distributed with "
           "mean $300$ ml and standard deviation $2$ ml. Bottles containing less than $294$ ml are treated "
           "as rejects. Out of $9000$ bottles, estimate how many are rejects.")
b = part(q, "(b)")
b["zh"] = ("图 2 所示为四张英文字母卡和四张数字卡。在密室逃脱游戏的其中一关卡中，需从这 $8$ 张卡片中"
           "随机选取 $4$ 张组成解码序列。若解码序列首位必须为字母 B 且末位必须为奇数数字，求满足该条件的概率。")
b["en"] = ("Figure 2 shows four letter cards and four digit cards. In one level of an escape-room game, "
           "four of these eight cards are drawn at random to form a code. If the first character of the code "
           "must be the letter B and the last character must be an odd digit, find the probability that this "
           "condition is satisfied.")

# Q11：曲线条件是 (b) 的共享条件，留在题干
q = q_of(d, "11")
q["zh"] = "已知曲线 $4x^2+xy+y^2=240$ 在点 $A$ 处的切线与 $x$ 轴平行，且点 $A$ 在第四象限。"
q["en"] = ("It is given that the tangent to the curve $4x^2+xy+y^2=240$ at the point $A$ is parallel to "
           "the $x$-axis, and that $A$ lies in the fourth quadrant.")

# Q12(c)：图 3 的条件补回子题
q = q_of(d, "12")
c = part(q, "(c)")
c["zh"] = ("图 3 所示的阴影部分是由曲线 $y=\\dfrac{1}{2-x}$、直线 $x=1$、$x$ 轴和 $y$ 轴所围成的区域。"
           "求阴影部分绕 $x$ 轴旋转 $360^\\circ$ 所得的旋转体体积。（答案以 $\\pi$ 表示）")
c["en"] = ("The shaded region in Figure 3 is bounded by the curve $y=\\dfrac{1}{2-x}$, the line $x=1$, "
           "the $x$-axis and the $y$-axis. Find the volume of the solid formed when this region is rotated "
           "through $360^\\circ$ about the $x$-axis. (Give the answer in terms of $\\pi$.)")

io.open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
print("chung-hwa-pre done")

# ---------------- 2026 新民 ----------------
p, d = load("2026-sinmin")
q = q_of(d, "12")
q["zh"], q["en"] = LEAD_ZH, LEAD_EN
a = part(q, "(a)")
a["zh"] = "图 2 所示为抛物线 $y=-x^{2}+4x+3$ 与直线 $y=x+3$ 的图像。求图中阴影区域的面积。"
a["en"] = ("Figure 2 shows the graph of the parabola $y=-x^{2}+4x+3$ and the line $y=x+3$. "
           "Find the area of the shaded region.")
b = part(q, "(b)")
b["zh"] = "图 3 中的阴影区域是由曲线 $y=4-x^{2}$ 与直线 $2x+y=4$ 所围成。求此区域绕 $x$ 轴旋转 $360^{\\circ}$ 所形成的旋转体体积。"
b["en"] = ("The shaded region in Figure 3 is bounded by the curve $y=4-x^{2}$ and the line $2x+y=4$. "
           "Find the volume of the solid formed when this region is rotated through $360^{\\circ}$ about the $x$-axis.")
io.open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
print("sinmin done")