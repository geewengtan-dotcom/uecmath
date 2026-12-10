import re, os
p = r"C:\Users\Owner\.opencode-deepseek\uec-math\papers\2024-kuen-cheng-pre.html"
h = open(p, encoding="utf-8").read()
print("bytes", os.path.getsize(p))
print("cards", len(re.findall(r'<article class="qcard"', h)))
print("h2", re.findall(r'<h2[^>]*>(.*?)</h2>', h, re.S)[:6])
for bad in ["katex-error", "ParseError", "@@", "$$"]:
    print("bad", bad, h.count(bad))
print("imgs", sorted(set(re.findall(r'src="(\.\./assets/papers/[^"]+)"', h))))
for m in set(re.findall(r'src="(\.\./assets/papers/[^"]+)"', h)):
    f = os.path.normpath(os.path.join(os.path.dirname(p), m))
    print(m, os.path.exists(f))
print("answers", len(re.findall(r'tag-ans', h)))
print("folds", len(re.findall(r'<details', h)))
