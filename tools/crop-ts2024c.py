import os
from PIL import Image
out = "_peek/2024-tshung-tsin-II"
def crop(src, name, box):
    im = Image.open(os.path.join(out, src)); W,H = im.size
    x0,y0,x1,y1 = box
    c = im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
    if c.width > 2200: c = c.resize((2200,int(c.height*2200/c.width)))
    c.save(os.path.join(out, name+".png")); print(name, c.size)
crop("hi02.png","c-q11",(0.05,0.885,0.95,0.965))
crop("hi03.png","c-q12x",(0.05,0.06,0.95,0.13))
crop("hi02.png","c-q5",(0.05,0.30,0.95,0.40))
