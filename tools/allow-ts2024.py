import json, os
ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
p = os.path.join(ROOT, "docs", "no-stem-ok.json")
d = json.load(open(p, encoding="utf-8"))
for lab in ["2","3","4","5","6","7","8","9","10","11","12"]:
    k = "2024-tshung-tsin-II:%s" % lab
    if k not in d:
        d.append(k)
d = sorted(set(d))
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(len(d))
