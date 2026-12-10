import fitz
from PIL import Image

pdf = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2024-2025\高级数学I和高级数学II\2025大山脚日新独立中学 高级数学 II 毕业考（试卷一+二）.pdf"
doc = fitz.open(pdf)
for idx, name in ((1, "jsp2-hi"), (2, "jsp3-hi")):
    pix = doc[idx].get_pixmap(dpi=450)
    pix.save(rf"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\{name}.png")
    print(name, pix.width, pix.height)

def crop(name, box, dst):
    im = Image.open(rf"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\{name}.png")
    W, H = im.size
    x1, y1, x2, y2 = box
    im.crop((int(x1 * W), int(y1 * H), int(x2 * W), int(y2 * H))).save(
        rf"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\{dst}.png")
    print(dst, "ok")

crop("jsp2-hi", (0.03, 0.29, 0.99, 0.41), "c-q8b")
crop("jsp3-hi", (0.03, 0.79, 0.99, 0.97), "c-q20b")