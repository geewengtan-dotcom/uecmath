import json, glob, os
from PIL import Image
rows = []
for f in sorted(glob.glob("data/questions-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for q in d["questions"]:
        fg = q.get("figure")
        if not fg or fg["src"].lower().endswith(".svg"):
            continue
        p = os.path.join("assets", "papers", d["paper"], fg["src"])
        w = h = 0
        if os.path.exists(p):
            im = Image.open(p); w, h = im.size
        rows.append(dict(paper=d["paper"], no=q["no"], label=q.get("label") or "",
                         page=q.get("page"), src=fg["src"], alt=fg.get("alt", ""),
                         cap=fg.get("caption", ""), capen=fg.get("captionEn", ""),
                         w=w, h=h, zh=(q.get("zh") or q.get("en") or "").replace("\n", " ")[:110],
                         topic=q.get("topicZh", "")))
print(len(rows))
for r in rows:
    print(json.dumps(r, ensure_ascii=False))
