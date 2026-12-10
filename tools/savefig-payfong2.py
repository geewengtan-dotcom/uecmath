import os, glob
from PIL import Image
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
peek = os.path.join(root, "_peek")
out = os.path.join(root, "assets", "papers", "2026-payfong-II")
os.makedirs(out, exist_ok=True)
print(sorted(os.listdir(out)))
for src, dst in [("c-q5fig.png", "fig-q5-1.webp"), ("c-q11fig.png", "fig-q11-1.webp")]:
    im = Image.open(os.path.join(peek, src)).convert("RGB")
    p = os.path.join(out, dst)
    im.save(p, "WEBP", quality=90, method=6)
    print(dst, im.size, os.path.getsize(p))