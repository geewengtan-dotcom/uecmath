# -*- coding: utf-8 -*-
import io, json, os
ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
p1 = json.load(io.open(os.path.join(ROOT, "data", "_kh_p1.json"), encoding="utf-8"))
p2 = json.load(io.open(os.path.join(ROOT, "data", "_kh_p2.json"), encoding="utf-8"))
out = {
    "paper": "2023-keat-hwa",
    "section": "亚罗士打吉华独立中学 2023 高级数学 毕业考",
    "note": "试卷一 20 题选择题（每题 2%，全做 40%）+ 试卷二 甲组 5 题必答（20%，每题 4%）+ 乙组 7 题选答 4 题（40%，每题 10%）。原卷无答案卷，答案全部自行计算并数值核对。",
    "questions": p1 + p2,
}
with io.open(os.path.join(ROOT, "data", "questions-2023-keat-hwa.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("total", len(out["questions"]))
for f in ("_kh_p1.json", "_kh_p2.json"):
    os.remove(os.path.join(ROOT, "data", f))