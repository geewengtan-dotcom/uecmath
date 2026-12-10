import json, sys
slug = sys.argv[1]
d = json.load(open(f"data/questions-{slug}.json", encoding="utf-8"))
for q in d["questions"]:
    print(f"### Q{q['no']}")
    print("H:", q.get("hint"))
    if q.get("alt"):
        print("ALT-T:", q["alt"].get("title"))
        print("ALT-B:", q["alt"].get("body"))