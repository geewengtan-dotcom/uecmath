# -*- coding: utf-8 -*-
"""删掉重复的 2023-yuk-choy 空条目（同一份 PDF 已用 2023-yukchoi 录入）"""
import json, io, os, shutil

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
p = os.path.join(ROOT, "data", "papers.json")
d = json.load(io.open(p, encoding="utf-8"))
keep = [x for x in d if x["slug"] != "2023-yuk-choy"]
print("before", len(d), "after", len(keep))
json.dump(keep, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

d2 = os.path.join(ROOT, "assets", "papers", "2023-yuk-choy")
if os.path.isdir(d2):
    shutil.rmtree(d2)
    print("removed", d2)
h = os.path.join(ROOT, "papers", "2023-yuk-choy.html")
if os.path.exists(h):
    os.remove(h)
    print("removed", h)