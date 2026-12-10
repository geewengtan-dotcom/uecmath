import os
from PIL import Image
out = "_peek/2024-tshung-tsin-II"
im = Image.open(os.path.join(out, "hi02.png")); W,H = im.size
c = im.crop((int(0.05*W),int(0.80*H),int(0.95*W),int(0.90*H)))
c = c.resize((2200,int(c.height*2200/c.width)))
c.save(os.path.join(out,"c-q11b.png")); print(c.size)
