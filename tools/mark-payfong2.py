import json
p = r"C:\Users\Owner\.opencode-deepseek\uec-math\data\papers.json"
d = json.load(open(p, encoding="utf-8"))
ps = d["papers"] if isinstance(d, dict) else d
for x in ps:
    if x["slug"] in ("2026-payfong-II", "2026-foonyew-kulai-II"):
        x["status"] = "题目完成"
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("ok")