import json, re, sys, glob, collections

PATCH = sys.argv[1] if len(sys.argv) > 1 else "tools/polish2-batch1.json"
WRITE = "--write" in sys.argv
EN = ("en", "hintEn", "issueEn", "labelEn", "textEn", "bodyEn", "titleEn", "captionEn")

def mathchunks(s):
    return re.findall(r"\$[^$]*\$", s)

def digits(s):
    return collections.Counter(re.findall(r"\d+(?:\.\d+)?", s))

def cjk(s):
    return re.search(r"[\u4e00-\u9fff\u3400-\u4dbf]", s)

def guard(old, new):
    errs = []
    if mathchunks(old) != mathchunks(new):
        a, b = mathchunks(old), mathchunks(new)
        diff = [x for x in a if a.count(x) != b.count(x)] or [x for x in b if b.count(x) != a.count(x)]
        errs.append("math differs: %s" % diff[:3])
    if digits(old) != digits(new):
        errs.append("digits differ: %s vs %s" % (dict(digits(old)), dict(digits(new))))
    if cjk(new):
        errs.append("CJK in new text")
    if old and abs(len(new) - len(old)) / max(len(old), 1) > 0.30:
        errs.append("length change %.0f%%" % (100 * (len(new) - len(old)) / len(old)))
    return errs

patch = json.load(open(PATCH, encoding="utf-8"))
by_paper = collections.defaultdict(list)
for it in patch:
    by_paper[it["paper"]].append(it)

report = []
applied = skipped = 0
for slug, items in by_paper.items():
    path = "data/questions-%s.json" % slug
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^\{\r?\n( +)\"", raw)
    ind = len(m.group(1)) if m else 1
    d = json.loads(raw)
    for it in items:
        fld = it["field"]
        seen = 0
        cur = None
        for q in d["questions"]:
            if fld == "any":
                cands = [("en", q.get("en")), ("hintEn", q.get("hintEn")), ("issueEn", q.get("issueEn"))]
                for i, s in enumerate(q.get("solution") or []):
                    cands.append(("sol%d.textEn" % i, s.get("textEn")))
                for f2, v2 in cands:
                    if isinstance(v2, str) and it["old"] in v2:
                        seen += 1
                        if seen == 1:
                            cur = q
                            cur_fld = f2
                            cur_old = v2
                            cur_new = v2.replace(it["old"], it["new"], 1)
                continue
                idx = int(re.match(r"sol(\d+)", fld).group(1))
                key = fld.split(".")[1]
                try:
                    val = q["solution"][idx][key]
                except Exception:
                    val = None
            else:
                key = fld
                val = q.get(key)
            if isinstance(val, str) and it["old"] in val:
                seen += 1
                if seen == 1:
                    cur = q
                    cur_old = val
                    cur_new = val.replace(it["old"], it["new"], 1)
        if seen == 0:
            report.append(("OLD-MISMATCH", slug, it["label"], fld, "", ""))
            skipped += 1
            continue
        q = cur
        if seen > 1:
            print("  note: %s %s %s matched %d times" % (slug, it["label"], fld, seen))
        if it.get("allow_answer_removal"):
            errs = []
            if cjk(cur_new):
                errs.append("CJK in new text")
        else:
            errs = guard(cur_old, cur_new)
        if errs:
            report.append(("GUARD", slug, it["label"], fld, "; ".join(errs), ""))
            skipped += 1
            continue
        if cur_fld.startswith("sol"):
            ci = int(re.match(r"sol(\d+)", cur_fld).group(1))
            q["solution"][ci]["textEn"] = cur_new
        else:
            q[cur_fld] = cur_new
        report.append(("OK", slug, it["label"], cur_fld, cur_old, cur_new))
        applied += 1
    if WRITE and applied:
        open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind) + "\n")

print("applied %d, skipped %d" % (applied, skipped))
for r in report:
    if r[0] != "OK":
        print("  !", r[0], r[1], r[2], r[3], "|", str(r[4])[:160])

if WRITE:
    lines = ["# 英文语言润色（第二层：句式改写）批次 1", "", "对象：长句/绕口句候选最多的 8 卷。守卫：公式串一致、数字多重集一致、无中日韩字符、长度变化 ≤30%。", ""]
    for r in report:
        if r[0] != "OK":
            continue
        lines += ["## %s · %s · %s" % (r[1], r[2], r[3]), "", "- 前：%s" % r[4], "- 后：%s" % r[5], ""]
    open("docs/polish-en-layer2.md", "w", encoding="utf-8").write("\n".join(lines))
    print("report -> docs/polish-en-layer2.md")