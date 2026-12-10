import io, os, re
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
for slug in ["2024-hinhua-II-pre","2024-hinhua-II","2026-chungkwo-I"]:
    h = io.open("%s\\papers\\%s.html" % (root, slug), encoding="utf-8").read()
    srcs = re.findall(r'<img src="\.\./assets/papers/[^/]+/([^"]+)"', h)
    miss = [s for s in srcs if not os.path.exists("%s\\assets\\papers\\%s\\%s" % (root, slug, s))]
    print(slug, len(srcs), "missing:", miss)
