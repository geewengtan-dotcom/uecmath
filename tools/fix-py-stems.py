# -*- coding: utf-8 -*-
"""把 2024 培元 试卷二 的题干收干净：只留共用的设定，子题各自带条件"""
import io, json, os
ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
p = os.path.join(ROOT, "data", "questions-2024-peiyuan.json")
d = json.load(io.open(p, encoding="utf-8"))

stems = {
    4: ("本题有 (a)、(b) 两个彼此独立的小题。",
        "Parts (a) and (b) are independent."),
    6: ("本题有 (a)、(b)、(c) 三个小题，第 (c) 小题的可行域见图 2。",
        "Parts (a), (b) and (c); the feasible region for part (c) is shown in Figure 2."),
    7: ("本题有 (a)、(b) 两个彼此独立的小题。",
        "Parts (a) and (b) are independent."),
    8: ("本题有 (a)、(b) 两个小题，第 (b) 小题的多边形见图 3。",
        "Parts (a) and (b); the polygon for part (b) is shown in Figure 3."),
    10: ("本题有 (a)、(b)、(c) 三个彼此独立的小题。",
         "Parts (a), (b) and (c) are independent."),
    11: ("本题有 (a)、(b)、(c) 三个彼此独立的小题。",
         "Parts (a), (b) and (c) are independent."),
    12: ("本题有 (a)、(b) 两个小题，第 (b) 小题的区域见图 4。",
         "Parts (a) and (b); the region for part (b) is shown in Figure 4."),
}

for q in d["questions"]:
    if q.get("section") and q.get("parts") and q["no"] in stems:
        zh, en = stems[q["no"]]
        q["zh"] = zh
        q["en"] = en

with io.open(p, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print("patched")