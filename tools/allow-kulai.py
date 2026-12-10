import json
p = r"C:\Users\Owner\.opencode-deepseek\uec-math\docs\no-stem-ok.json"
d = json.load(open(p, encoding="utf-8"))
d = [x for x in d if x not in ("2026-foonyew-kulai-II:16", "2026-foonyew-kulai-II:18", "2026-foonyew-kulai-II:21")]
for a in ("2026-foonyew-kulai-II:6", "2026-foonyew-kulai-II:8", "2026-foonyew-kulai-II:11"):
    if a not in d:
        d.append(a)
d.sort()
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("ok", len(d))