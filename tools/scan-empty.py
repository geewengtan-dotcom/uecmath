import io, json, glob, os, re
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
bad = []
for f in sorted(glob.glob(root + r"\data\questions-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    slug = os.path.basename(f)[len("questions-"):-5]
    for q in d["questions"]:
        if not (q.get("zh") or "").strip() and not (q.get("en") or "").strip():
            bad.append((slug, q.get("label") or q.get("no"), "整题无题干"))
        elif not (q.get("zh") or "").strip():
            bad.append((slug, q.get("label") or q.get("no"), "缺华文题干"))
        elif not (q.get("en") or "").strip():
            bad.append((slug, q.get("label") or q.get("no"), "缺英文题干"))
        for i, pt in enumerate(q.get("parts") or []):
            if not (pt.get("zh") or "").strip() or not (pt.get("en") or "").strip():
                bad.append((slug, (q.get("label") or q.get("no")) + pt.get("label",""), "子题缺一边"))
print("total problems:", len(bad))
for b in bad:
    print(b)
