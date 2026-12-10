# -*- coding: utf-8 -*-
"""第四批：把 6 张位图引用换成 svg，并规整 caption。只改精确文件名。"""
import io, json, os

ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"

SWAPS = {
    "data/questions-2026-sinmin.json": ["fig-q9-1", "fig-p2q9-1", "fig-p2q12-1"],
    "data/questions-2026-tsunjin-I.json": ["fig-q10-1"],
    "data/questions-2026-tsunjin-II.json": ["fig-q5-1", "fig-p2q8-1"],
}
GEN = {
    "tools/gen-2026-sinmin.py": ["fig-q9-1", "fig-p2q9-1", "fig-p2q12-1"],
    "tools/gen-2026-tsunjin-I.cjs": ["fig-q10-1"],
    "tools/gen-2026-tsunjin-II.py": ["fig-q5-1", "fig-p2q8-1"],
}

for rel, names in list(SWAPS.items()) + list(GEN.items()):
    p = os.path.join(ROOT, rel)
    s = io.open(p, encoding="utf-8").read()
    for n in names:
        old = n + ".webp"
        new = n + ".svg"
        if old in s:
            s = s.replace(old, new)
            print("swap", rel, old, "->", new)
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# caption 规整：data 文件里仍带「原卷图」的换「题图」
import glob
CAPFIX = [
    ('"caption": "原卷图 1：', '"caption": "题图 1：'),
    ('"caption": "原卷图 2（上）与图 3（下）。"', '"caption": "题图 2（上）与图 3（下）。"'),
    ('"caption": "原卷立体图 / Figure from the paper"',
     '"caption": "题图：屋脊 $ABCDEF$（$BCEF$ 为水平长方形，$\\triangle DEF$ 为垂直面）",\n        "captionEn": "Figure: the roof solid $ABCDEF$ ($BCEF$ is a horizontal rectangle and $\\triangle DEF$ is vertical)"'),
]
for rel in SWAPS:
    p = os.path.join(ROOT, rel)
    s = io.open(p, encoding="utf-8").read()
    for a, b in CAPFIX:
        if a in s:
            s = s.replace(a, b)
            print("cap", rel, a[:24])
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# JSON 合法性
for rel in SWAPS:
    json.load(io.open(os.path.join(ROOT, rel), encoding="utf-8"))
print("json ok")