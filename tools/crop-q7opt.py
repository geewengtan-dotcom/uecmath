from PIL import Image
im = Image.open(r"_peek\jsp2-hi.png")
W, H = im.size
c = im.crop((int(0.05*W), int(0.10*H), int(0.95*W), int(0.20*H)))
w, h = c.size
c.resize((2400, int(h*2400/w)), Image.LANCZOS).save(r"_peek\c-q7opt.png")
print("ok", c.size)
