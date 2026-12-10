# -*- coding: utf-8 -*-
import os, sys, pymupdf

src = sys.argv[1]
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(src)
print("pages", doc.page_count)
for i, page in enumerate(doc, 1):
    pix = page.get_pixmap(dpi=170)
    p = os.path.join(out, "p%02d.png" % i)
    pix.save(p)
    print(p, pix.width, pix.height)