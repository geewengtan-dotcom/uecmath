import fitz
from PIL import Image
pdf = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2024-2025\高级数学I和高级数学II\2025大山脚日新独立中学 高级数学 II 毕业考（试卷一+二）.pdf"
doc = fitz.open(pdf)
pix = doc[5].get_pixmap(dpi=1000)
pix.save(r"_peek\js6-1000.png")
im = Image.open(r"_peek\js6-1000.png")
W, H = im.size
print(W, H)
im.crop((int(0.05*W), int(0.56*H), int(0.99*W), int(0.68*H))).save(r"_peek\c-q7a.png")
im.crop((int(0.05*W), int(0.66*H), int(0.99*W), int(0.77*H))).save(r"_peek\c-q7b.png")
