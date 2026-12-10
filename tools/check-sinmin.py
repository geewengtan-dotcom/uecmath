# -*- coding: utf-8 -*-
import re
h = open("papers/2026-sinmin.html", encoding="utf-8").read()
body = h.split("<main", 1)[-1]
# 去掉 katex 的 TeX annotation 之外，看 $ 出现在什么上下文
idxs = [m.start() for m in re.finditer(r"\$", body)]
samples = set()
for i in idxs:
    samples.add(body[max(0, i - 40):i + 40].replace("\n", " "))
for s in list(samples)[:6]:
    print("---", s)
print("katex spans:", body.count('class="katex"'))