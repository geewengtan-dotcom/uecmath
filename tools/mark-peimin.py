import json

p = "data/papers.json"
d = json.load(open(p, encoding="utf-8"))
papers = d if isinstance(d, list) else d["papers"]
for x in papers:
    if x["slug"] == "2026-peimin":
        print("before", x["status"])
        x["status"] = "题目完成"
open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2))
print("ok")