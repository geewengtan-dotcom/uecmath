import json, glob, re, sys, collections

WRITE = "--write" in sys.argv
EN = ("en",)

CANON = "Answer all parts; each part is independent."

RULES = [
    # 1. 子题独立性说明统一
    ("parts-independent",
     re.compile(r"Parts?\s*(?:\([a-d]\)(?:\s*,\s*\([a-d]\))*(?:\s*and\s*\([a-d]\))?)\s*are\s+independent\."),
     CANON),
    ("this-question-independent",
     re.compile(r"This question has [a-z]+ independent parts\."),
     CANON),
    ("answer-following-parts",
     re.compile(r"Answer the following parts;\s*each part is independent\."),
     CANON),
    ("answer-all-parts",
     re.compile(r"Answer (?:all|both)(?: (?:three|two|four))? parts;\s*each part is independent\."),
     CANON),
    # 2. 只回答、不声明独立性的，去掉 both/three 这种冗余限定
    ("answer-both-parts",
     re.compile(r"Answer (?:both|all three|all two) parts\."),
     "Answer all parts."),
    # 3. 冗长的被动开头
    ("it-is-given",
     re.compile(r"\bIt is given that\b"),
     "Given that"),
    # 4. 图引用句式统一到 "In Figure N,"
    ("as-shown-in-figure",
     re.compile(r"\bAs shown in (Figure \d+),\s*"),
     r"In \1, "),
    # 5. 选择题等号后问号统一留空格
    ("eq-question-space",
     re.compile(r"=\?"),
     "= ?"),
]

def mathchunks(s):
    return re.findall(r"\$[^$]*\$", s)

def digits(s):
    return collections.Counter(re.findall(r"\d+(?:\.\d+)?", s))

report = []
tot = collections.Counter()
for path in sorted(glob.glob("data/questions-*.json")):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^\{\r?\n( +)\"", raw)
    ind = len(m.group(1)) if m else 1
    d = json.loads(raw)
    changed = False
    for q in d["questions"]:
        t = q.get("en")
        if not isinstance(t, str):
            continue
        new = t
        for name, rx, rep in RULES:
            if name == "answer-all-parts" and new == CANON:
                continue
            if rx.search(new):
                cand = rx.sub(rep, new)
                if cand != new and mathchunks(cand) == mathchunks(new) and digits(cand) == digits(new):
                    report.append((d["paper"], q.get("label") or q.get("no"), name, new, cand))
                    tot[name] += 1
                    new = cand
        if new != t:
            q["en"] = new
            changed = True
    if WRITE and changed:
        open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind) + "\n")

print("changed", sum(tot.values()))
for k, v in tot.most_common():
    print(" ", k, v)

if WRITE:
    lines = ["# 题干句式统一（批次 1：指示句与固定开头）", "", "规则与命中数：", ""]
    for k, v in tot.most_common():
        lines.append("- `%s`：%d 处" % (k, v))
    lines += ["", "统一口径：有子题的题目一律写 **%s**；引用图一律写 **In Figure N, …**。" % CANON, ""]
    for r in report[:80]:
        lines += ["## %s · %s · %s" % (r[0], r[1], r[2]), "", "- 前：%s" % r[3], "- 后：%s" % r[4], ""]
    open("docs/polish-en-stem.md", "w", encoding="utf-8").write("\n".join(lines))
    print("report -> docs/polish-en-stem.md")