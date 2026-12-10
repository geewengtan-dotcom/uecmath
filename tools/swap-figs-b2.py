import io, json, re
pairs = {
 "2024-hinhua-II-pre": ["fig-p2q10-1", "fig-p2q11-1"],
 "2024-hinhua-II": ["fig-q19-1", "fig-p2q1-1"],
 "2026-chungkwo-I": ["fig-q10-1", "fig-p2q2-1", "fig-p2q8-1"],
}
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
for slug, names in pairs.items():
    # 数据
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
                cap = re.sub(r"^原卷图形[:：]\s*", "题图：", cap)
                cap = re.sub(r"^原卷 ?图（?[一二三四]）?[:：]?\s*", "题图：", cap)
                cap = re.sub(r"^原卷 ?图 ?\\d?[:：]?\s*", "题图：", cap)
                cap = re.sub(r"^原卷\s*", "题图：", cap)
                fg["caption"] = cap
                n += 1
    json.dump(d, open(jp, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
    # 生成脚本
    gp = "%s\\tools\\gen-%s.py" % (root, slug)
    s = io.open(gp, encoding="utf-8").read()
    for nm in names:
        s = s.replace('"src": "%s.webp"' % nm, '"src": "%s.svg"' % nm)
    io.open(gp, "w", encoding="utf-8", newline="\n").write(s)
    print(slug, "figures switched:", n)
