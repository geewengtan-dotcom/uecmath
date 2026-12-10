import hashlib, urllib.request
base = "https://geewengtan-dotcom.github.io/uecmath/"
files = ["papers/2025-jitsin-II.html", "papers/2024-tshung-tsin-II.html", "papers/2024-kuen-cheng-pre.html",
         "assets/papers/2024-tshung-tsin-II/fig-p2q9-1.svg", "assets/papers/2025-jitsin-II/fig-p2q2-1.svg",
         "index.html"]
for f in files:
    loc = open(f, "rb").read()
    try:
        req = urllib.request.Request(base + f, headers={"Cache-Control": "no-cache"})
        r = urllib.request.urlopen(req, timeout=60)
        rem = r.read()
        print(f, r.status, len(rem), "MATCH" if hashlib.sha1(rem).hexdigest() == hashlib.sha1(loc).hexdigest() else "DIFF")
    except Exception as e:
        print(f, "ERR", e)
