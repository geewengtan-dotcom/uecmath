# -*- coding: utf-8 -*-
"""删掉生成脚本里会原样显示的 ** 强调符"""
import io, os
os.chdir(r"C:\Users\Owner\.opencode-deepseek\uec-math")
pairs = [
    ("tools/gen-pm-p1a.py", [("只有**一个**解", "只有一个解"), ("only **one** solution", "only one solution"),
                             ("是**两**个解", "是两个解"), ("of **two** solutions", "of two solutions")]),
    ("tools/gen-pm-p2a.py", [("用**两个法向量**", "用两个法向量"), ("their **normals**", "their normals")]),
]
for f, reps in pairs:
    s = io.open(f, encoding="utf-8").read()
    for a, b in reps:
        if a not in s:
            print("MISS", f, a)
        s = s.replace(a, b)
    io.open(f, "w", encoding="utf-8", newline="\n").write(s)
    print("patched", f)