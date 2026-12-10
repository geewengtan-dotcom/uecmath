# -*- coding: utf-8 -*-
import io, os
os.chdir(r"C:\Users\Owner\.opencode-deepseek\uec-math")
pre = '"src": "../assets/papers/2025-chung-hwa-pre/'
for f in ["tools/gen-chpre-p1.py", "tools/gen-chpre-p2b1.py", "tools/gen-chpre-p2b2.py"]:
    s = io.open(f, encoding="utf-8").read()
    n = s.count(pre)
    s = s.replace(pre, '"src": "')
    io.open(f, "w", encoding="utf-8", newline="\n").write(s)
    print(f, n)