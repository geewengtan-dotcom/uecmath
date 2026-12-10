import re, io, os
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
p = os.path.join(root, "papers", "2026-foonyew-kulai-II.html")
h = open(p, encoding="utf-8").read()
print("bytes", len(h.encode()))
ids = re.findall(r'id="q([^"]+)"', h)
print("cards", len(ids), ids[:5], ids[-3:])
print("h2", re.findall(r'<h2 class="sech"[^>]*>([^<]*)</h2>', h))
print("h2 en", re.findall(r'<h2 class="sech" data-zh="[^"]*" data-en="([^"]*)"', h))
for bad in ["katex-error", "ParseError", "\\\\(", "$$", "@@"]:
    print("bad", bad, h.count(bad))
print("details count", h.count('<details class="fold"'))
print("ans tags", h.count('tag-ans'))
print("frac raw", h.count("\\frac"), h.count("\\dfrac"))