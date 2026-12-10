import sys, os, fitz

pdf = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper\2024-2025\高级数学I和高级数学II\2024沙巴崇正中学 高级数学 II 毕业考（试卷一+二）.pdf"
doc = fitz.open(pdf)
DPI = 420
out = "_peek/2024-tshung-tsin-II"
os.makedirs(out, exist_ok=True)

# (page_index, x0,y0,x1,y1 as fractions)
jobs = {
    "c-p1q5opt": (1, 0.05, 0.40, 0.62, 0.48),
    "c-p1q11": (2, 0.05, 0.46, 0.95, 0.62),
    "c-p1q12": (2, 0.05, 0.05, 0.95, 0.19),
    "c-p2q1fig": (4, 0.45, 0.08, 0.95, 0.35),
    "c-p2q2c": (4, 0.05, 0.32, 0.95, 0.38),
    "c-p2q9a": (6, 0.05, 0.08, 0.60, 0.16),
    "c-p2q3a": (4, 0.05, 0.42, 0.60, 0.55),
}
for name, (pi, x0, y0, x1, y1) in jobs.items():
    page = doc[pi]
    pix = page.get_pixmap(dpi=DPI)
    img_path = os.path.join(out, "hi%02d.png" % (pi + 1))
    if not os.path.exists(img_path):
        pix.save(img_path)
    from PIL import Image
    im = Image.open(img_path)
    W, H = im.size
    box = (int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))
    c = im.crop(box)
    if c.width > 2200:
        r = 2200 / c.width
        c = c.resize((2200, int(c.height * r)))
    c.save(os.path.join(out, name + ".png"))
    print(name, c.size)