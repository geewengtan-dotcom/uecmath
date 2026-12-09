import pymupdf
from PIL import Image
src = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2026\高级数学\马六甲培风中学 高级数学 毕业考（试卷一+二）.pdf"
doc = pymupdf.open(src)
pix = doc[4].get_pixmap(dpi=320)
img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
w, h = img.size
crop = img.crop((int(0.596*w), int(0.525*h), int(0.888*w), int(0.762*h)))
crop.save(r"C:\Users\Owner\.opencode-deepseek\uec-math\assets\papers\2026-payfong\fig-q12-3.webp", format="WEBP", quality=88)
print(crop.size)
