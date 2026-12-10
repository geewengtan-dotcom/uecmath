# -*- coding: utf-8 -*-
import json, io
p = "data/questions-2026-sinmin.json"
d = json.load(open(p, encoding="utf-8"))
D = chr(36)
n = 0
for q in d["questions"]:
    for s in q.get("solution", []):
        for k in ("label", "labelEn"):
            if isinstance(s.get(k), str) and D in s[k]:
                s[k] = s[k].replace(D, "")
                n += 1
    if "alt" in q:
        for k in ("title", "titleEn"):
            if D in q["alt"].get(k, ""):
                q["alt"][k] = q["alt"][k].replace(D, "")
                n += 1
io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2))
print("fixed", n)