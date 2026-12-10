# -*- coding: utf-8 -*-
"""扫描所有卷：题干与子题的重复程度（找出「上面重复一遍」的卷/题）"""
import io, json, os, re, glob

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
STRIP = re.compile(r"\$[^$]*\$|\s+")


def norm(s):
    s = STRIP.sub(lambda m: "" if m.group(0).startswith("$") else " ", s or "")
    return re.sub(r"[，。；：、,.;:()（）]", "", s)


def common(a, b):
    """最长公共子串长度（只在较短的 part 上滑窗）"""
    a, b = norm(a), norm(b)
    best = 0
    n = 10
    grams = {a[i:i + n] for i in range(max(0, len(a) - n + 1))}
    for i in range(max(0, len(b) - n + 1)):
        if b[i:i + n] in grams:
            L = n
            while i + L <= len(b) and b[i:i + L + 1] and b[i:i + L + 1] in a:
                L += 1
            best = max(best, L)
    return best


rows = []
for f in sorted(glob.glob(os.path.join(ROOT, "data", "questions-*.json"))):
    d = json.load(io.open(f, encoding="utf-8"))
    slug = d.get("paper")
    for q in d.get("questions", []):
        parts = q.get("parts") or []
        if not parts:
            continue
        stem = q.get("zh") or ""
        for p in parts:
            c = common(stem, p.get("zh") or "")
            if c >= 15:
                rows.append((slug, q.get("label") or q.get("no"), p.get("label"), c))
print("hits:", len(rows))
for r in rows:
    print("%-28s Q%-6s %-8s common=%d" % r)