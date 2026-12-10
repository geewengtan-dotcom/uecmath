import os
from PIL import Image
out = "_peek/2024-tshung-tsin-II"
im = Image.open(os.path.join(out, "hi03.png"))
W, H = im.size
jobs = {
    "c-q11": (0.05, 0.395, 0.85, 0.495),
    "c-q12": (0.05, 0.055, 0.85, 0.155),
    "c-q10": (0.05, 0.345, 0.85, 0.425),
}
for name, (x0, y0, x1, y1) in jobs.items():
    c = im.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H)))
    if c.width > 2200:
        c = c.resize((2200, int(c.height*2200/c.width)))
    c.save(os.path.join(out, name + ".png"))
    print(name, c.size)

im5 = Image.open(os.path.join(out, "hi05.png"))
W, H = im5.size
for name, (x0, y0, x1, y1) in {"c-q5det": (0.05, 0.29, 0.85, 0.375)}.items():
    c = im5.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H)))
    if c.width > 2200:
        c = c.resize((2200, int(c.height*2200/c.width)))
    c.save(os.path.join(out, name + ".png"))
    print(name, c.size)