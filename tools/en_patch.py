"""改写 questions-*.json 里英文解答的公共函数。

用法（在别的脚本里）：
    from en_patch import apply
    apply("2026-payfong", [{"no": 21, "steps": {0: "...", 1: "..."}, "labels": {0: "Sub"}}, ...])
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def apply(slug, items):
    path = os.path.join(ROOT, "data", f"questions-{slug}.json")
    raw = open(path, encoding="utf-8").read()
    d = json.loads(raw)
    indent = 1 if raw.startswith('{\n "') and not raw.startswith('{\n  ') else 2
    tail = "\n" if raw.endswith("\n") else ""
    if json.dumps(d, ensure_ascii=False, indent=indent) + tail != raw:
        print(f"!! {slug} 原格式与 indent={indent} 不符，注意 diff 会变多")

    def pick(no, sec):
        for q in d["questions"]:
            if q["no"] == no and q.get("section") == sec:
                return q
        raise KeyError(f"{slug} 无 Q{no} section={sec}")

    n = 0
    for it in items:
        q = pick(it["no"], it.get("sec"))
        if it.get("hintEn"):
            q["hintEn"] = it["hintEn"]; n += 1
        if it.get("altTitleEn"):
            q["alt"]["titleEn"] = it["altTitleEn"]; n += 1
        if it.get("altBodyEn"):
            q["alt"]["bodyEn"] = it["altBodyEn"]; n += 1
        sol = q.get("solution") or []
        for idx, txt in (it.get("steps") or {}).items():
            sol[int(idx)]["textEn"] = txt; n += 1
        for idx, lab in (it.get("labels") or {}).items():
            sol[int(idx)]["labelEn"] = lab; n += 1
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=indent) + tail)
    print(f"{slug}: {n} fields updated")