import hashlib, os, urllib.request

base = "https://geewengtan-dotcom.github.io/uecmath/"
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"

def sha(b):
    return hashlib.sha1(b).hexdigest()

pairs = [
    ("papers/2026-foonyew-kulai-II.html", "papers/2026-foonyew-kulai-II.html"),
    ("papers/2026-payfong-II.html", "papers/2026-payfong-II.html"),
    ("index.html", "index.html"),
]
for rel, url in pairs:
    local = open(os.path.join(root, rel), "rb").read()
    try:
        req = urllib.request.Request(base + url, headers={"Cache-Control": "no-cache"})
        remote = urllib.request.urlopen(req, timeout=60).read()
        print(rel, "local", len(local), sha(local)[:12], "| remote", len(remote), sha(remote)[:12],
              "MATCH" if sha(local) == sha(remote) else "DIFF")
    except Exception as e:
        print(rel, "ERR", e)

for u in ["assets/papers/2026-payfong-II/fig-p2q5-1.svg",
          "assets/papers/2026-payfong-II/fig-p2q11-1.svg",
          "assets/papers/2026-payfong-II/p05.webp"]:
    try:
        r = urllib.request.urlopen(base + u, timeout=60)
        print(u, r.status, len(r.read()))
    except Exception as e:
        print(u, "ERR", e)