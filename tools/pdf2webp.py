# -*- coding: utf-8 -*-
"""把源 PDF 每页转成 webp，放入 assets/papers/<slug>/"""
import io, os, sys, pymupdf
from PIL import Image

src = sys.argv[1]
slug = sys.argv[2]
ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
out = os.path.join(ROOT, "assets", "papers", slug)
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(src)
for i, page in enumerate(doc, 1):
    pix = page.get_pixmap(dpi=150)
    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    p = os.path.join(out, "p%02d.webp" % i)
    img.save(p, "WEBP", quality=82, method=6)
    print(p, img.width, img.height, os.path.getsize(p) // 1024, "KB")