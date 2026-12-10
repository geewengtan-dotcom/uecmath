# -*- coding: utf-8 -*-
import io, json

p = r"C:\Users\Owner\.opencode-deepseek\uec-math\data\questions-2026-tsunjin-I.json"
raw = io.open(p, encoding="utf-8").read()
print("tab present:", "\t" in raw)
data = json.loads(raw)
n = 0
for q in data["questions"]:
    fig = q.get("figure") or {}
    if fig.get("src") == "fig-q10-1.svg":
        fig["caption"] = "题图：屋脊 $ABCDEF$（$BCEF$ 为水平长方形，$\\triangle DEF$ 为垂直面）"
        fig["captionEn"] = ("Figure: the roof solid $ABCDEF$ ($BCEF$ is a horizontal rectangle "
                            "and $\\triangle DEF$ is vertical)")
        n += 1
print("patched", n)
s = json.dumps(data, ensure_ascii=False, indent=2)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("has tab now:", "\t" in s)