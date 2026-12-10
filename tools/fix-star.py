import io
p = r"C:\Users\Owner\.opencode-deepseek\uec-math\tools\gen-2024-tshung-tsin-II.py"
s = io.open(p, encoding="utf-8").read()
s = s.replace("**无解**", "无解").replace("**no solution**", "no solution")
s = s.replace("do **not** start at", "do not start at")
s = s.replace("**起点不要取", "起步时不要取").replace("**（那里", "（那里")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("**" in s)
