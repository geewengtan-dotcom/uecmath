from PIL import Image
im = Image.open(r"_peek\2025-jitsin-II\p05.png")
W, H = im.size
im.crop((0, int(0.47*H), int(0.55*W), int(0.64*H))).save(r"_peek\c-fig2b.png")
print("ok")
