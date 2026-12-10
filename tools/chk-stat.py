import json
p = r"C:\Users\Owner\.opencode-deepseek\uec-math\data\questions-2024-tshung-tsin-II.json"
d = json.load(open(p, encoding="utf-8"))
for x in d["questions"]:
    if x.get("status") != "checked" or x.get("issue"):
        print("no", x["no"], "label", x["label"], "status", x.get("status"), "issue?", bool(x.get("issue")))
print("total", len(d["questions"]))
