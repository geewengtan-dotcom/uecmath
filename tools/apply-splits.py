import json, re, sys

WRITE = "--write" in sys.argv
patch = json.load(open("tools/polish3-splits.json", encoding="utf-8"))
by = {}
for it in patch:
    by.setdefault(it["paper"], []).append(it)

for slug, items in by.items():
    path = "data/questions-%s.json" % slug
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^\{\r?\n( +)\"", raw)
    ind = len(m.group(1)) if m else 1
    d = json.loads(raw)
    for it in items:
        hit = 0
        for q in d["questions"]:
            for s in q.get("solution") or []:
                t = s.get("textEn")
                if isinstance(t, str) and it["old"] in t:
                    s["textEn"] = t.replace(it["old"], it["new"], 1)
                    hit += 1
        print(slug, "hit", hit)
    if WRITE:
        open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind) + "\n")
print("write" if WRITE else "dry")