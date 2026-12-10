# -*- coding: utf-8 -*-
"""合并 2023 培民 毕业考的四个片段为 data/questions-2023-peimin.json"""
import json, io, os, sys
sys.path.insert(0, os.path.dirname(__file__))

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
parts = ["pm-p1a", "pm-p1b", "pm-p2a", "pm-p2b1", "pm-p2b2"]
qs = []
for p in parts:
    qs += json.load(io.open(os.path.join(ROOT, "_peek", p + ".json"), encoding="utf-8"))

data = {
    "paper": "2023-peimin",
    "section": "美里培民中学 2023 高级数学 毕业考",
    "note": "试卷一 20 题选择题（每题 2%）+ 试卷二 甲组 5 题必答（20%，每题 4%）+ 乙组 7 题选答 4 题（40%，每题 10%）。这卷没有官方答案卷，答案全部自行计算并数值核对；原卷第 4 题（指数方程）印刷疑漏项，已在题内注明。",
    "questions": qs,
}
out = os.path.join(ROOT, "data", "questions-2023-peimin.json")
with io.open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(qs))