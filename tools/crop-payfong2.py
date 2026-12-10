import fitz, os
from PIL import Image
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
peek = os.path.join(root, "_peek")
pdf = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2026\高级数学I和高级数学II\马六甲培风中学 高级数学 II 毕业考（试卷一+二）.pdf"
doc = fitz.open(pdf)
for pno in (5, 6):
    page = doc[pno - 1]
    pix = page.get_pixmap(dpi=450)
    out = os.path.join(peek, "pf%02d-hi.png" % pno)
    pix.save(out)
    print(out, pix.width, pix.height)

def crop(src, box, dst):
    im = Image.open(src)
    W, H = im.size
    x1, y1, x2, y2 = box
    im2 = im.crop((int(x1 * W), int(y1 * H), int(x2 * W), int(y2 * H)))
    im2.save(dst)
    print(dst, im2.size)

crop(os.path.join(peek, "pf05-hi.png"), (0.66, 0.37, 0.94, 0.52), os.path.join(peek, "c-q5fig.png"))
crop(os.path.join(peek, "pf06-hi.png"), (0.53, 0.36, 0.85, 0.48), os.path.join(peek, "c-q11fig.png"))