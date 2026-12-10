from PIL import Image
im = Image.open(r"_peek\2025-jitsin-II\p05.png")
W, H = im.size
im.crop((0, int(0.40*H), int(0.62*W), int(0.50*H))).save(r"_peek\c-fig2b2.png")
print("ok")
