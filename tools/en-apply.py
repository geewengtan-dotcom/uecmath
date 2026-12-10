import json, sys, io, os

# 用法: python tools/en-apply.py patches.json
# patch 形如 [{slug, no, steps: {"0": "text", ...}, labels: {"0": "Label"}, hint: "..."}]
patch_file = sys.argv[1]
patches = json.load(open(patch_file, encoding="utf-8"))

by_slug = {}
for pt in patches:
    by_slug.setdefault(pt["slug"], []).append(pt)

for slug, items in by_slug.items():
    path = f"data/questions-{slug}.json"
    raw = open(path, encoding="utf-8").read()
    d = json.loads(raw)
    # 保留原 indent / 结尾换行
    indent = 1 if raw.startswith('{\n "') and not raw.startswith('{\n  ') else 2
    tail = "\n" if raw.endswith("\n") else ""
    if json.dumps(d, ensure_ascii=False, indent=indent) + tail != raw:
        print(f"!! {slug} 原文件格式与 indent={indent} 不一致，已按 indent={indent} 写回")
    changed = 0
    for it in items:
        q = [x for x in d["questions"] if x["no"] == it["no"]][0]
        if it.get("hintEn") is not None:
            q["hintEn"] = it["hintEn"]; changed += 1
        sol = q.get("solution") or []
        for k, txt in (it.get("steps") or {}).items():
            idx = int(k)
            assert idx < len(sol), f"{slug} Q{it['no']} step {idx} out of range"
            sol[idx]["textEn"] = txt
            changed += 1
        for k, lab in (it.get("labels") or {}).items():
            sol[int(k)]["labelEn"] = lab
            changed += 1
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=indent) + "\n")
    print(f"{slug}: {changed} fields")