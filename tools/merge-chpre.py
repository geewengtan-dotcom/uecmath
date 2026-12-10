# -*- coding: utf-8 -*-
"""合并四份片段，输出 data/questions-2025-chung-hwa-pre.json"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = "2025-chung-hwa-pre"

qs = []
for part in ["chpre-p1.json", "chpre-p2a.json", "chpre-p2b1.json", "chpre-p2b2.json"]:
    p = os.path.join(ROOT, "_peek", part)
    with open(p, encoding="utf-8") as f:
        qs.extend(json.load(f))

data = {
    "paper": PAPER,
    "section": "吉隆坡中华独立中学 2025 高级数学 预考",
    "note": "试卷一 20 题选择题（40%，每题 2%）+ 试卷二 甲组 5 题必答（20%，每题 4%）+ 乙组 7 题选答 4 题（40%，每题 4 小问共 10%）。这卷没有官方答案卷，答案全部自行计算并数值核对；原卷无配分的子题按上下文推定。第 16 题选项 C、D 的数值排版存疑，已在题目内注明。",
    "questions": qs,
}

out = os.path.join(ROOT, "data", "questions-%s.json" % PAPER)
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("wrote", out, len(qs), "questions")