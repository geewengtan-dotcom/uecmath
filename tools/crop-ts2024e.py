import os
from PIL import Image
out = "_peek/2024-tshung-tsin-II"
im = Image.open(os.path.join(out, "hi07.png")); W,H = im.size
c = im.crop((int(0.05*W),int(0.15*H),int(0.60*W),int(0.24*H)))
c = c.resize((2000,int(c.height*2000/c.width)))
c.save(os.path.join(out,"c-q9a2.png")); print(c.size)
