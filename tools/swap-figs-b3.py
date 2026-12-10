import io, json, os, re
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
pairs = {
 "2026-peihua": ["fig-p2q3-1", "fig-p2q9-1", "fig-p2q12-1"],
 "2026-pinhua-II": ["fig-q10-1"],
 "2026-jitsin-I": ["fig-q12-1"],
 "2026-payfong": ["fig-q2-1", "fig-q12-3"],
}
for slug, names in pairs.items():
    jp = "%s\\data\\questions-%s.json" % (root, slug)
    d = json.load(open(jp, encoding="utf-8"))
    n = 0
    for q in d["questions"]:
        fg = q.get("figure")
        if not fg:
            continue
        for nm in names:
            if fg["src"] == nm + ".webp":
                fg["src"] = nm + ".svg"
                cap = fg.get("caption") or ""
                cap = re.sub(r"^原卷\s*图?\s*[（(]?[一二三四0-9]?[)）]?\s*[:：]?\s*", "题图：", cap)
                if not cap.startswith("题图"):
                    cap = "题图：" + cap
                fg["caption"] = cap
                n += 1
    json.dump(d, open(jp, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
    for ext in (".py", ".cjs", ".mjs"):
        gp = "%s\\tools\\gen-%s%s" % (root, slug, ext)
        if os.path.exists(gp):
            s = io.open(gp, encoding="utf-8").read()
            for nm in names:
                s = s.replace('"%s.webp"' % nm, '"%s.svg"' % nm)
            io.open(gp, "w", encoding="utf-8", newline="\n").write(s)
    print(slug, "switched:", n)
