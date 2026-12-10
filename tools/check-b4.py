import os, re, io

base = r"C:\Users\Owner\.opencode-deepseek\uec-math"
pages = ["2026-sinmin", "2026-tsunjin-I", "2026-tsunjin-II"]
for slug in pages:
    html = io.open(os.path.join(base, "papers", slug + ".html"), encoding="utf-8").read()
    srcs = re.findall(r'<img src="\.\./assets/papers/([^"]+)"', html)
    miss = [s for s in srcs if not os.path.exists(os.path.join(base, "assets", "papers", s.replace("/", os.sep)))]
    print(slug, "imgs", len(srcs), "missing:", miss)
    print("   ", sorted(set(os.path.basename(s) for s in srcs)))

# 剩余 webp 统计
cnt = {}
for slug in pages:
    d = os.path.join(base, "assets", "papers", slug)
    for f in os.listdir(d):
        cnt.setdefault(slug, []).append(f)
for k, v in cnt.items():
    print(k, sorted(v))