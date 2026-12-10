import json, os
ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
p = os.path.join(ROOT, "docs", "no-stem-ok.json")
d = json.load(open(p, encoding="utf-8"))
print(type(d), (list(d)[:3] if isinstance(d, dict) else d[:3]))
