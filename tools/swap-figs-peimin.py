import io, json, re
# 1) 生成脚本：webp -> svg（只改这 6 张）
p = r"C:\Users\Owner\.opencode-deepseek\uec-math\tools\gen-2026-peimin.py"
s = io.open(p, encoding="utf-8").read()
for n in ["fig-p2q2-1","fig-p2q7c-1","fig-p2q8-1","fig-p2q9-1","fig-p2q10-1","fig-p2q12-1"]:
    s = s.replace('"src": "%s.webp"' % n, '"src": "%s.svg"' % n)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
# 2) 数据文件
d = json.load(open(r"C:\Users\Owner\.opencode-deepseek\uec-math\data\questions-2026-peimin.json", encoding="utf-8"))
cnt = 0
for q in d["questions"]:
    fg = q.get("figure")
    if fg and fg["src"].startswith(("fig-p2q2-1", "fig-p2q7c-1", "fig-p2q8-1", "fig-p2q9-1", "fig-p2q10-1", "fig-p2q12-1")):
        fg["src"] = fg["src"].replace(".webp", ".svg")
        fg["alt"] = "矢量重绘图：" + fg.get("alt", "").split("：")[-1]
        cnt += 1
json.dump(d, open(r"C:\Users\Owner\.opencode-deepseek\uec-math\data\questions-2026-peimin.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
# 3) 检查脚本里的文件清单
c = r"C:\Users\Owner\.opencode-deepseek\uec-math\tools\check-peimin.py"
t = io.open(c, encoding="utf-8").read().replace(".webp\"", ".svg\"")
io.open(c, "w", encoding="utf-8", newline="\n").write(t)
print("figures switched:", cnt)
