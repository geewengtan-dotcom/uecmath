# -*- coding: utf-8 -*-
"""合并试卷一、试卷二，写出 data/questions-2023-yukchoi.json"""
import json, io, os

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"

with io.open(os.path.join(ROOT, "_peek", "yk-p1.json"), encoding="utf-8") as f:
    p1 = json.load(f)
with io.open(os.path.join(ROOT, "_peek", "yk-p2.json"), encoding="utf-8") as f:
    p2 = json.load(f)

qs = p1 + p2

# ---- 手工修补 ----
for q in qs:
    # 甲3 最后一格的检验句改成干净版本
    if q["no"] == 3 and q.get("section") == "p2jia":
        s = q["solution"][-1]
        s["text"] = (r"故 $A\left(\dfrac{6m+9}{m-2},\dfrac{21m}{m-2}\right)$，证毕。"
                     r"检验 $m=1$：$x=-15$，$y=-21$，而 $2(-15)+9=-21$ ✓。")
        s["textEn"] = (r"Hence $A\left(\dfrac{6m+9}{m-2},\dfrac{21m}{m-2}\right)$, as required. "
                       r"Check $m=1$: $x=-15$ and $y=-21$, while $2(-15)+9=-21$ ✓.")

# 试卷一 Q2 / Q11 的 issue
ISSUES = {
    "2": (r"原卷写「至无穷项之和」，但各项之间是乘号，须按连乘处理；又首项的上标在扫描中略糊，按分母规律 $n\cdot2^{n+1}$ 取 $\frac14$（若首项为 $2^{\frac12}$ 则结果会变为 $2^{\frac34}$）。",
          r"The paper says 'sum to infinitely many terms', but the factors are multiplied, so the product must be taken; the exponent of the first factor is slightly blurred in the scan and is taken as $\frac14$ from the pattern $n\cdot2^{n+1}$ (with $2^{\frac12}$ the answer would become $2^{\frac34}$)."),
    "11": (r"原卷四个选项的单位有的印成 km、有的印成 cm；半径与面积都以 cm 给出，正确单位应为 cm，km 为印刷错误。",
           r"The units in the four options are printed inconsistently (km and cm); the radius and area are given in cm, so the correct unit is cm and 'km' is a misprint."),
}
for q in qs:
    if not q.get("section") and str(q["no"]) in ISSUES:
        z, e = ISSUES[str(q["no"])]
        q["issue"] = z
        q["issueEn"] = e

data = {
    "paper": "2023-yukchoi",
    "section": "霹雳育才独立中学 2023 高级数学 毕业考",
    "note": ("试卷一 20 题选择题（每题 2%）+ 试卷二 甲组 5 题必答（20%，每题 4%）"
             "+ 乙组 7 题选答 4 题（40%，每题 10%）。原卷无答案卷，答案全部自行计算并数值核对。"),
    "questions": qs,
}
out = os.path.join(ROOT, "data", "questions-2023-yukchoi.json")
with io.open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(qs))