import re, os
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
p = os.path.join(root, "papers", "2026-payfong-II.html")
h = open(p, encoding="utf-8").read()
print("bytes", len(h.encode()))
print("cards", len(re.findall(r'id="q[^"]+"', h)))
print("h2", re.findall(r'<h2 class="sech"[^>]*>([^<]*)</h2>', h))
for bad in ["katex-error", "ParseError"]:
    print("bad", bad, h.count(bad))
for m in re.findall(r'<img src="([^"]+)"', h):
    fp = os.path.normpath(os.path.join(root, "papers", m))
    print("img", m, os.path.exists(fp))