# -*- coding: utf-8 -*-
"""合并 2025 美里培民 毕业考（试卷一 + 试卷二）"""
import json, io, os, sys
sys.path.insert(0, os.path.dirname(__file__))

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"

def load(p):
    return json.load(io.open(os.path.join(ROOT, p), encoding="utf-8"))

p1 = load("data/_pm_p1.json")
p2 = load("data/_pm_p2.json")
data = {
    "paper": "2025-peimin",
    "section": "美里培民中学 2025 高级数学 模拟考试",
    "note": p1["note"] + " " + p2["note"],
    "questions": p1["questions"] + p2["questions"],
}
out = os.path.join(ROOT, "data", "questions-2025-peimin.json")
with io.open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote", out, len(data["questions"]))