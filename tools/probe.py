# -*- coding: utf-8 -*-
import hashlib, urllib.request

local = open("papers/2026-sinmin.html", "rb").read()
url = "https://geewengtan-dotcom.github.io/uecmath/papers/2026-sinmin.html"
remote = urllib.request.urlopen(url, timeout=60).read()
print("local", len(local), hashlib.sha1(local).hexdigest()[:12])
print("remote", len(remote), hashlib.sha1(remote).hexdigest()[:12])
print("identical:", local == remote)

h = local.decode("utf-8")
i = h.find('id="qp2a-21"')
seg = h[i:i + 6000]
import re
txt = re.sub(r"<[^>]+>", "", seg)
print(re.sub(r"\s+", " ", txt)[:900])