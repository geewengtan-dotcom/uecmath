# 把 topic 规则映射成章节字段，写入 data/questions-*.json
# 用法：python -X utf8 tools/apply-chapters.py [--write]
# 不加 --write 只出报告（_peek/chapter-*.tsv），不改数据。
import json, glob, re, sys, collections

RULES = [(r["canon"], r["ch"], r["sec"], r["keys"])
         for r in json.load(open("data/topic-rules.json", encoding="utf-8"))]
WRITE = "--write" in sys.argv
CANON = {r[0]: (r[1], r[2]) for r in RULES}
PART_TOPICS = json.load(open("tools/part-topics.json", encoding="utf-8"))

def norm(t):
    return re.sub(r"[^a-z0-9]+", "-", (t or "").lower()).strip("-")

# 关键词按“特异性”排序：连字符越多越具体，其次更长者优先。
# 这样 normal-distribution 会先于 normal，tangent-length 先于 tangent。
IDX = [(k, c, ch, s) for c, ch, s, keys in RULES for k in keys]
IDX.sort(key=lambda x: (-x[0].count("-"), -len(x[0])))

# 只对完整 topic 名生效的短词，避免 "ode" 命中 "model"、"ap" 命中 "graph"
EXACT = {
    "ode": (30, None), "second-order-ode": (30, "30.3"), "ode-cooling": (30, "30.2"),
    "ode-solution": (30, None), "ap": (13, "13.2"), "gp": (13, "13.3"), "mean": (25, "25.1"),
    "area": (24, "24.3"), "line": (1, "1.5"),
}

def segments_conflict(topic):
    """topic 名像 'series-complex-binomial' 这种拼接时，若各段指向不同章，说明它其实是多章合题，
    不能整题打一章，返回 True 交由人工。"""
    segs = [s for s in norm(topic).split("-") if len(s) >= 4]
    chs = set()
    for s in segs:
        for k, canon, ch, sec in IDX:
            if k in s:
                chs.add(ch)
                break
    return len(chs) > 1

# 人工确认过的少数例外（机器按 topic 词形判错，逐题覆盖）
OVERRIDE = {
    ("2024-jitsin", "p2yi4#12"): (24, "24.3"),        # area-volume，实为两曲线间面积
    ("2023-jitsin-pre", "p2jia#3"): (22, "22.2"),     # product-rule-constant，求导后比对系数
}

def classify(topic, stem=""):
    n = norm(topic)
    if n == "normal":
        if re.search(r"distribut|standard deviation|probabilit", stem or "", re.I):
            return "normal-distribution", 26, "26.7"
        return "normal-line", 22, "22.5"
    if n in EXACT:
        ch, sec = EXACT[n]
        return n, ch, sec
    if n in CANON:
        ch, sec = CANON[n]
        return n, ch, sec
    for k, canon, ch, sec in IDX:
        if k in n:
            return canon, ch, sec
    return None, None, None

def qkey(q):
    # no 在试卷一/试卷二之间会重复；试卷二的题带 section（p2jia / p2yi4 …）
    return "%s#%s" % (q.get("section") or "p1", q.get("no"))

rows, unm, mixed = [], [], []
stat = collections.Counter()

for f in sorted(glob.glob("data/questions-*.json")):
    raw = open(f, encoding="utf-8").read()
    m = re.search(r"\n( +)\"", raw)
    indent = len(m.group(1)) if m else 1   # 原文件 1 或 2 空格，必须保留原有风格
    d = json.loads(raw)
    slug = d["paper"]
    changed = False
    for q in d["questions"]:
        parts = q.get("parts") or []
        ov = OVERRIDE.get((slug, qkey(q)))
        if parts:
            # 先看整题 topic：多数 parts 题的 topic 已指向单一章，逐子题继承即可
            canon0, ch0, sec0 = classify(q.get("topic") or "", q.get("en") or "")
            if ov:
                canon0, (ch0, sec0) = q.get("topic") or "", ov
            elif ch0 and segments_conflict(q.get("topic") or ""):
                canon0 = ch0 = sec0 = None
            if ch0:
                stat["parts_single"] += 1
                q["ch"] = ch0
                if sec0:
                    q["sec"] = sec0
                else:
                    q.pop("sec", None)
                for p in parts:
                    p["ch"] = ch0
                    if sec0:
                        p["sec"] = sec0
                    else:
                        p.pop("sec", None)
                changed = True
                rows.append((slug, qkey(q), q.get("topic") or "", canon0, ch0, sec0 or ""))
                continue
            # 人工补齐的子题 topic（tools/part-topics.json）
            manual = PART_TOPICS.get(slug, {}).get(qkey(q))
            if manual:
                if len(manual) != len(parts):
                    print("!! 子题数量不符", slug, qkey(q), len(manual), len(parts))
                got = [classify(t, parts[i].get("en") or "") if i < len(parts) else (None, None, None)
                       for i, t in enumerate(manual)]
                got += [(None, None, None)] * (len(parts) - len(got))
                for i, (p, t) in enumerate(zip(parts, manual)):
                    p["topic"] = t
            else:
                got = [classify(p.get("topic") or "", p.get("en") or "") for p in parts]
            chs = {g[1] for g in got if g[1]}
            miss = [i for i, g in enumerate(got) if not g[1]]
            if miss:
                stat["parts_unmapped"] += 1
                unm.append((slug, qkey(q), q.get("topic") or "", "子题未标 %d 问" % len(miss)))
                rows.append((slug, qkey(q), q.get("topic") or "", "", "", ""))
                continue
            if len(chs) == 1:
                stat["parts_single"] += 1
                q["ch"] = got[0][1]
                q.pop("sec", None)
                if got[0][2] and all(g[2] == got[0][2] for g in got):
                    q["sec"] = got[0][2]
                for p, g in zip(parts, got):
                    p["ch"] = g[1]
                    if g[2]:
                        p["sec"] = g[2]
                    else:
                        p.pop("sec", None)
                changed = True
                rows.append((slug, qkey(q), q.get("topic") or "", ", ".join(g[0] for g in got), got[0][1], got[0][2] or ""))
            else:
                # 子题分属不同章：整题不设 ch，逐子题打章
                stat["parts_mixed"] += 1
                q.pop("ch", None)
                q.pop("sec", None)
                for p, g in zip(parts, got):
                    p["ch"] = g[1]
                    if g[2]:
                        p["sec"] = g[2]
                    else:
                        p.pop("sec", None)
                changed = True
                mixed.append((slug, qkey(q), " / ".join("%s→%s" % ((p.get("topic") or "?")[:24], g[1]) for p, g in zip(parts, got))))
                rows.append((slug, qkey(q), q.get("topic") or "", "mixed", "", ""))
            continue
        canon, ch, sec = classify(q.get("topic") or "", q.get("en") or "")
        if ov:
            canon, (ch, sec) = q.get("topic") or "", ov
        # 单问的题即使 topic 拼接得像多章，也按最先命中的最具体键走；只有 parts 题才做合题判定
        if ch:
            stat["q_ok"] += 1
            q["ch"] = ch
            if sec:
                q["sec"] = sec
            else:
                q.pop("sec", None)
            changed = True
            rows.append((slug, qkey(q), q.get("topic") or "", canon, ch, sec or ""))
        else:
            stat["q_unmapped"] += 1
            unm.append((slug, qkey(q), q.get("topic") or "", (q.get("en") or "").replace("\n", " ")[:70]))
            rows.append((slug, qkey(q), q.get("topic") or "", "", "", ""))
    if WRITE and changed:
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(d, fh, ensure_ascii=False, indent=indent)
            fh.write("\n")

tot = sum(stat.values())
ok = stat["q_ok"] + stat["parts_single"]
print("questions %d / labelled %d (%.1f%%)" % (tot, ok, 100 * ok / tot))
print("plain-ok %d / parts-single %d / parts-mixed %d / parts-unmapped %d / plain-unmapped %d" % (
    stat["q_ok"], stat["parts_single"], stat["parts_mixed"], stat["parts_unmapped"], stat["q_unmapped"]))
dups = [k for k, c in collections.Counter((r[0], r[1]) for r in rows).items() if c > 1]
print("dup keys:", len(dups), dups[:3])

for name, data, head in [("chapter-map", rows, "paper\tkey\ttopic\tcanon\tch\tsec"),
                         ("chapter-mixed", mixed, "paper\tkey\tdetail"),
                         ("chapter-unmapped", unm, "paper\tkey\ttopic\tnote")]:
    with open("_peek/%s.tsv" % name, "w", encoding="utf-8") as fh:
        fh.write(head + "\n")
        for r in data:
            fh.write("\t".join(str(x) for x in r) + "\n")
print("-> _peek/chapter-map.tsv / chapter-mixed.tsv / chapter-unmapped.tsv")
if WRITE:
    print("written.")