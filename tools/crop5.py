# -*- coding: utf-8 -*-
import sys
from PIL import Image

src, out, box = sys.argv[1], sys.argv[2], sys.argv[3]
l, t, r, b = [int(v) for v in box.split(",")]
im = Image.open(src)
crop = im.crop((l, t, r, b))
crop = crop.resize((int(crop.width * 1.5), int(crop.height * 1.5)), Image.LANCZOS)
crop.save(out)
print(out, crop.size)