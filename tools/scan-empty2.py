import json, glob, os
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
bad = []
for f in sorted(glob.glob(root + r"\data\questions-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    slug = os.path.basename(f)[len("questions-"):-5]
    for q in d["questions"]:
        zh = (q.get("zh") or "").strip(); en = (q.get("en") or "").strip()
        parts = q.get("parts") or []
        parts_ok = parts and all((p.get("zh") or "").strip() and (p.get("en") or "").strip() for p in parts)
        if not zh and not en and not parts_ok:
            bad.append((slug, q.get("label") or q.get("no"), "无题干且无完整子题"))
        elif (zh and not en) or (en and not zh):
            bad.append((slug, q.get("label") or q.get("no"), "题干缺一边"))
        for p in parts:
            if not (p.get("zh") or "").strip() or not (p.get("en") or "").strip():
                bad.append((slug, str(q.get("label") or q.get("no")) + p.get("label",""), "子题缺一边"))
print("real problems:", len(bad))
for b in bad: print(b)
