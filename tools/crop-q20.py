import fitz
from PIL import Image
pdf = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2024-2025\高级数学I和高级数学II\2025大山脚日新独立中学 高级数学 II 毕业考（试卷一+二）.pdf"
doc = fitz.open(pdf)
pix = doc[2].get_pixmap(dpi=1200)
pix.save(r"_peek\js-1200.png")
im = Image.open(r"_peek\js-1200.png")
W, H = im.size
print(W, H)
im.crop((int(0.06*W), int(0.795*H), int(0.62*W), int(0.845*H))).save(r"_peek\c-q20c.png")
