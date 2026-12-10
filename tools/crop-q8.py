import sys
sys.path.insert(0, r"C:\Users\Owner\.opencode-deepseek\uec-math\tools")
from PIL import Image
def crop(name, box, dst):
    im = Image.open(rf"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\{name}.png")
    W, H = im.size
    x1, y1, x2, y2 = box
    im.crop((int(x1*W), int(y1*H), int(x2*W), int(y2*H))).save(rf"C:\Users\Owner\.opencode-deepseek\uec-math\_peek\{dst}.png")
    print(dst, "ok")
crop("jsp2-hi", (0.03, 0.185, 0.99, 0.30), "c-q8c")
