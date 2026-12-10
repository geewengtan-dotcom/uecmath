import os
from PIL import Image
root = r"C:\Users\Owner\.opencode-deepseek\uec-math"
peek = os.path.join(root, "_peek")


def crop(name, box, dst):
    im = Image.open(os.path.join(peek, name))
    W, H = im.size
    x1, y1, x2, y2 = box
    im2 = im.crop((int(x1 * W), int(y1 * H), int(x2 * W), int(y2 * H)))
    im2.save(os.path.join(peek, dst))
    print(dst, im2.size)


crop("pf05-hi.png", (0.598, 0.3795, 0.862, 0.5235), "c-q5fig.png")
crop("pf06-hi.png", (0.512, 0.330, 0.836, 0.478), "c-q11fig.png")