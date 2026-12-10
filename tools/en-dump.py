import json, sys, re, os

slug = sys.argv[1]
nos = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
p = f"data/questions-{slug}.json"
d = json.load(open(p, encoding="utf-8"))
for q in d["questions"]:
    if nos and q["no"] not in nos:
        continue
    print(f"===== Q{q['no']}{q.get('section') or ''} [{q.get('topic','')}]")
    print("QEN:", q.get("en"))
    print("QZH:", q.get("zh"))
    if q.get("parts"):
        for pt in q["parts"]:
            print(f"  part {pt.get('label')}: EN={pt.get('en')}")
    for i, s in enumerate(q.get("solution") or []):
        print(f"  [{i}] label={s.get('label')} / {s.get('labelEn')}")
        print(f"      ZH: {s.get('text')}")
        print(f"      EN: {s.get('textEn')}")