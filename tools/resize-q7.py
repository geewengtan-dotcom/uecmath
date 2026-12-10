from PIL import Image
for n in ("c-q7a", "c-q7b"):
    im = Image.open(rf"_peek\{n}.png")
    w, h = im.size
    im = im.resize((2400, int(h*2400/w)), Image.LANCZOS)
    im.save(rf"_peek\{n}s.png")
    print(n, im.size)
