import fitz
from PIL import Image
pdf = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2024-2025\高级数学I和高级数学II\2025大山脚日新独立中学 高级数学 II 毕业考（试卷一+二）.pdf"
doc = fitz.open(pdf)
pix = doc[6].get_pixmap(dpi=800)
pix.save(r"_peek\js7-800.png")
im = Image.open(r"_peek\js7-800.png")
W, H = im.size
print(W, H)
for name, box in (("c-q10b", (0.05, 0.14, 0.99, 0.30)), ("c-q12a", (0.05, 0.60, 0.99, 0.78))):
    c = im.crop((int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H)))
    w, h = c.size
    c.resize((2400, int(h*2400/w)), Image.LANCZOS).save(rf"_peek\{name}.png")
    print(name, "ok")
