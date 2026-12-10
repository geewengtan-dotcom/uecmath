# -*- coding: utf-8 -*-
"""把本卷的表格标签改成双语对象"""
import io, os
os.chdir(r"C:\Users\Owner\.opencode-deepseek\uec-math")
f = "tools/gen-chpre-p2b2.py"
s = io.open(f, encoding="utf-8").read()
old_head = 'table={"head": [r"分数", r"$3$", r"$n+1$", r"$8$", r"$10$", r"$2n+3$", r"$15$"],\n           "rows": [[r"学生人数", r"$1$", r"$2$", r"$1$", r"$1$", r"$2$", r"$1$"]]},'
new_head = ('table={"head": [{"zh": "分数", "en": "Score"}, r"$3$", r"$n+1$", r"$8$", r"$10$", r"$2n+3$", r"$15$"],\n'
            '           "rows": [[{"zh": "学生人数", "en": "Students"}, r"$1$", r"$2$", r"$1$", r"$1$", r"$2$", r"$1$"]]},')
print("found:", old_head in s)
s = s.replace(old_head, new_head)
io.open(f, "w", encoding="utf-8", newline="\n").write(s)