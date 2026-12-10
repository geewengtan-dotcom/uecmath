import os
import fitz
from PIL import Image

root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
peek = os.path.join(root, "_peek")
pdf = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2026\高级数学I和高级数学II\马六甲培风中学 高级数学 II 毕业考（试卷一+二）.pdf"
doc = fitz.open(pdf)
pix = doc[2].get_pixmap(dpi=450)
pix.save(os.path.join(peek, "pf03-hi.png"))
print("pf03", pix.width, pix.height)

im = Image.open(os.path.join(peek, "pf03-hi.png"))
W, H = im.size
box = (0.605, 0.020, 0.960, 0.290)
im.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H))).save(
    os.path.join(peek, "c-q11p1fig.png"))
print("crop ok")