from PIL import Image
im = Image.open(r"_peek\js6-1000.png")
W, H = im.size
c = im.crop((int(0.05*W), int(0.515*H), int(0.99*W), int(0.585*H)))
w, h = c.size
c.resize((2400, int(h*2400/w)), Image.LANCZOS).save(r"_peek\c-q7a2.png")
print("ok")
