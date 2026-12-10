import io, os, re
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
for slug in ["2026-peihua","2026-pinhua-II","2026-jitsin-I","2026-payfong"]:
    h = io.open("%s\\papers\\%s.html" % (root, slug), encoding="utf-8").read()
    srcs = re.findall(r'<img src="\.\./assets/papers/[^/]+/([^"]+)"', h)
    miss = [s for s in srcs if not os.path.exists("%s\\assets\\papers\\%s\\%s" % (root, slug, s))]
    print(slug, len(srcs), "missing:", miss)
