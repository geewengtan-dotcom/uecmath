# -*- coding: utf-8 -*-
"""手写笔记 PDF -> WebP 页面图，按章归档到 notes/<ch>/<date>-pNN.webp

用法：
  python -X utf8 tools/notes.py 22      # 重渲一章
  python -X utf8 tools/notes.py all     # 全站重渲
  python -X utf8 tools/notes.py rebuild # 只按现有图片重建 data/notes.json（含清空白页）

空白页（老师课堂抽题，常留空页）按「正文区纯白占比」判定：正文区（去掉页眉、页脚、右侧书签栏）
白底 >= 96.5% 即为空白页，不输出、不入索引。空白页的白色占比在 97.6% 以上，有内容的页不超过 94.9%，
两峰分离明显；早先用整页墨迹 0.3% 的阈值，S1 各章因页眉黑线把空白页顶到 0.386%，全被漏判。
页码沿用 PDF 原始页序，不重编号。
"""
import pymupdf, io, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\handwritting-math"
DPI = 170
Q = 80
BLANK = 0.965  # 正文区纯白占比阈值：>= 此值判为空白页

BLANK_LOG = os.path.join(ROOT, "data", "notes-blank.json")


def ink_ratio(im):
    """正文区纯白像素占比（去掉页眉 7%、页脚 10%、左右边 4%/7%）"""
    g = im.convert("L")
    w, h = g.size
    g = g.crop((int(w * 0.04), int(h * 0.07), int(w * 0.93), int(h * 0.90)))
    hist = g.histogram()
    return sum(hist[246:]) / (g.size[0] * g.size[1])


def key_of(f):
    d, m, y = os.path.basename(f).replace(".pdf", "").split(" ")[-1].split("-")
    return f"{y}-{m.zfill(2)}-{d.zfill(2)}"


def src_map():
    return json.load(io.open(os.path.join(ROOT, "data/notes-src.json"), encoding="utf-8"))


def render(ch):
    import PIL.Image as I
    import PIL.ImageChops as IC
    files = src_map().get(str(ch), [])
    outdir = os.path.join(ROOT, "notes", f"ch{int(ch):02d}")
    os.makedirs(outdir, exist_ok=True)
    index, blanks = [], []
    for f in files:
        key = key_of(f)
        pages = []
        doc = pymupdf.open(os.path.join(SRC, f))
        for i, page in enumerate(doc, 1):
            pix = page.get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
            im = I.frombytes("L", (pix.width, pix.height), pix.samples)
            bg = I.new("L", im.size, 255)
            bbox = IC.difference(im, bg).point(lambda v: 255 if v > 18 else 0).getbbox()
            if bbox:
                pad = 8
                im = im.crop((max(0, bbox[0] - pad), max(0, bbox[1] - pad),
                              min(im.width, bbox[2] + pad), min(im.height, bbox[3] + pad)))
            if ink_ratio(im) >= BLANK:
                blanks.append(f"{key}-p{i:02d}")
                continue
            name = f"{key}-p{i:02d}.webp"
            im.save(os.path.join(outdir, name), "WEBP", quality=Q, method=6)
            pages.append(name)
        index.append({"file": f, "date": key, "pages": pages})
        print(f"{key}  {len(pages)} 页（空白 {doc.page_count - len(pages)}）")
    write_index(ch, index, blanks)


def write_index(ch, index, blanks=None):
    p = os.path.join(ROOT, "data", "notes.json")
    all_idx = json.load(io.open(p, encoding="utf-8")) if os.path.exists(p) else {}
    all_idx[str(int(ch))] = index
    json.dump(all_idx, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if blanks is not None:
        log = json.load(io.open(BLANK_LOG, encoding="utf-8")) if os.path.exists(BLANK_LOG) else {}
        log[str(int(ch))] = sorted(set(log.get(str(int(ch)), [])) | set(blanks))
        json.dump(log, io.open(BLANK_LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def rebuild(ch):
    """按目录里现成的图片重建索引；顺手删掉判定为空白的页"""
    import PIL.Image as I
    files = src_map().get(str(ch), [])
    outdir = os.path.join(ROOT, "notes", f"ch{int(ch):02d}")
    old = {}
    p = os.path.join(ROOT, "data", "notes.json")
    if os.path.exists(p):
        for r in json.load(io.open(p, encoding="utf-8")).get(str(int(ch)), []):
            old[r["file"]] = r
    index, blanks = [], []
    for f in files:
        key = key_of(f)
        have = sorted(x for x in os.listdir(outdir) if x.startswith(key + "-p") and x.endswith(".webp"))
        keep = []
        for name in have:
            if ink_ratio(I.open(os.path.join(outdir, name))) >= BLANK:
                os.remove(os.path.join(outdir, name))
                blanks.append(name)
            else:
                keep.append(name)
        rec = {"file": f, "date": key, "pages": keep}
        for k, v in old.get(f, {}).items():  # 保留 topicZh/topicEn/blocks 等附加字段
            if k not in rec:
                rec[k] = v
        index.append(rec)
    write_index(ch, index, blanks)
    print(f"Ch{ch}: 保留 {sum(len(f['pages']) for f in index)} 页，删空白 {len(blanks)} 页")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "22"
    if arg in ("all", "rebuild"):
        src = src_map()
        for ch in sorted(src, key=int):
            print(f"--- Ch{ch}")
            rebuild(ch) if arg == "rebuild" else render(ch)
    else:
        render(arg)