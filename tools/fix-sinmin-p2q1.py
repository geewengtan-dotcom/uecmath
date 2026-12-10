# -*- coding: utf-8 -*-
"""把甲组 Q1 的 L2 修正为 x+(k+3)y=6，解法与答案同步改为 k=2 或 -4"""
import json, io

p = "data/questions-2026-sinmin.json"
d = json.load(open(p, encoding="utf-8"))
q = [x for x in d["questions"] if x["no"] == 21][0]

q["en"] = (r"Two straight lines are given: $L_{1}:(k-1)x+5y=2k$ and $L_{2}:x+(k+3)y=6$. "
           r"If $L_{1}$ and $L_{2}$ have no common point, find the value of $k$.")
q["zh"] = r"已知两直线 $L_{1}:(k-1)x+5y=2k$ 及 $L_{2}:x+(k+3)y=6$。若 $L_{1}$ 与 $L_{2}$ 没有交点，求 $k$ 的值。"

q["hint"] = (r"「没有交点」就是两条直线平行但不重合：$x$ 系数与 $y$ 系数成比例，但常数项不成同一比例。"
             r"把 $\dfrac{k-1}{1}=\dfrac{5}{k+3}$ 写成方程即可；别忘了最后验一验常数项有没有同比。")
q["hintEn"] = (r"No common point means the two lines are parallel but not coincident: the $x$- and $y$-coefficients "
               r"are proportional, while the constant terms are not in the same ratio. Write "
               r"$\frac{k-1}{1}=\frac{5}{k+3}$ as an equation, then check that the constant terms are not in the same ratio.")

q["solution"] = [
    {"label": "系数成比例", "labelEn": "Proportional coefficients",
     "text": r"$\dfrac{k-1}{1}=\dfrac{5}{k+3}$，交叉相乘得 $(k-1)(k+3)=5$，即 $k^{2}+2k-8=0$。",
     "textEn": r"$\frac{k-1}{1}=\frac{5}{k+3}$, so $(k-1)(k+3)=5$, i.e. $k^{2}+2k-8=0$."},
    {"label": "解方程", "labelEn": "Solve",
     "text": r"$(k+4)(k-2)=0\Rightarrow k=-4$ 或 $k=2$。",
     "textEn": r"$(k+4)(k-2)=0$, so $k=-4$ or $k=2$."},
    {"label": "排除重合", "labelEn": "Rule out coincident lines",
     "text": (r"$k=2$：$L_{1}:x+5y=4$，$L_{2}:x+5y=6$，常数项不同，平行而不重合；"
              r"$k=-4$：$L_{1}:-5x+5y=-8$，$L_{2}:x-y=6$，同样平行而不重合。"),
     "textEn": (r"For $k=2$: $L_{1}:x+5y=4$ and $L_{2}:x+5y=6$ have different constant terms, so they are parallel "
                r"and distinct; for $k=-4$: $L_{1}:-5x+5y=-8$ and $L_{2}:x-y=6$ are likewise parallel and distinct.")},
    {"label": "答案", "labelEn": "Answer",
     "text": r"$\boxed{k=2\ \text{或}\ k=-4}$。",
     "textEn": r"$\boxed{k=2\ \text{or}\ k=-4}$."},
]
q["status"] = "checked"
q.pop("issue", None)
q.pop("issueEn", None)

io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2))
print("Q21 updated")