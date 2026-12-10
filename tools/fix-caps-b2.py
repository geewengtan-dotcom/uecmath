import io, re
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
files = ["data\\questions-2024-hinhua-II.json", "data\\questions-2024-hinhua-II-pre.json",
         "data\\questions-2026-chungkwo-I.json",
         "tools\\gen-2024-hinhua-II.py", "tools\\gen-2024-hinhua-II-pre.py", "tools\\gen-2026-chungkwo-I.py"]
for f in files:
    p = root + "\\" + f
    s = io.open(p, encoding="utf-8").read()
    s = s.replace("题图：图：", "题图：").replace("题图：图 ", "题图 ").replace("题图：图（", "题图（")
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
