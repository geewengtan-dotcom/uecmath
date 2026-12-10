import json

p = r"C:\Users\Owner\.opencode-deepseek\uec-math\docs\no-stem-ok.json"
d = json.load(open(p, encoding="utf-8"))
for i in range(1, 13):
    a = "2025-jitsin-II:%d" % i
    if a not in d:
        d.append(a)
d.sort()
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("ok", len(d))