# -*- coding: utf-8 -*-
"""手写笔记 PDF -> WebP 页面图，按章归档到 notes/<ch>/<date>-pNN.webp

用法：python -X utf8 tools/notes.py 22
读 data/notes-src.json（章 -> 文件列表），输出图片与 data/notes.json 索引。
"""
import pymupdf, io, json, os, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\handwritting-math"
DPI = 170
Q = 80

def render(ch):
    src = json.load(io.open(os.path.join(ROOT, "data/notes-src.json"), encoding="utf-8"))
    files = src.get(str(ch), [])
    outdir = os.path.join(ROOT, "notes", f"ch{int(ch):02d}")
    os.makedirs(outdir, exist_ok=True)
    index = []
    for f in files:
        path = os.path.join(SRC, f)
        date = os.path.basename(f).replace(".pdf", "").split(" ")[-1]
        d, m, y = date.split("-")
        key = f"{y}-{m.zfill(2)}-{d.zfill(2)}"
        pages = []
        doc = pymupdf.open(path)
        for i, page in enumerate(doc, 1):
            pix = page.get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
            # 裁掉四周纯白边（留 8px 余量）
            import PIL.Image as I
            import PIL.ImageChops as IC
            im = I.frombytes("L", (pix.width, pix.height), pix.samples)
            bg = I.new("L", im.size, 255)
            bbox = IC.difference(im, bg).point(lambda v: 255 if v > 18 else 0).getbbox()
            if bbox:
                pad = 8
                im = im.crop((max(0, bbox[0]-pad), max(0, bbox[1]-pad),
                              min(im.width, bbox[2]+pad), min(im.height, bbox[3]+pad)))
            name = f"{key}-p{i:02d}.webp"
            im.save(os.path.join(outdir, name), "WEBP", quality=Q, method=6)
            pages.append(name)
        index.append({"file": f, "date": key, "pages": pages})
        print(f"{key}  {len(pages)} 页")
    idx_path = os.path.join(ROOT, "data", "notes.json")
    all_idx = json.load(io.open(idx_path, encoding="utf-8")) if os.path.exists(idx_path) else {}
    all_idx[str(int(ch))] = index
    json.dump(all_idx, io.open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("=>", idx_path)

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "22"
    if arg == "all":
        src = json.load(io.open(os.path.join(ROOT, "data/notes-src.json"), encoding="utf-8"))
        for ch in sorted(src, key=int):
            print(f"--- Ch{ch}")
            render(ch)
    else:
        render(arg)