"""扫描 uec-pdf 试卷 → 生成 pages: 每页 webp + data/papers.json

用法: python tools/scan.py
"""
import pymupdf, glob, os, json, hashlib, re

SRC = r"C:\Users\Owner\.opencode-deepseek\uec-pdf\school-trialpaper"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_IMG = os.path.join(ROOT, "assets", "papers")
OUT_JSON = os.path.join(ROOT, "data", "papers.json")

SCHOOLS = {
    "马六甲培风中学": ("payfong", "Pay Fong High School"),
    "吉隆坡循人中学": ("tsunjin", "Tsun Jin High School"),
    "循人中学": ("tsunjin", "Tsun Jin High School"),
    "吉隆坡尊孔独立中学": ("chungkwo", "Chung Kwo High School"),
    "大山脚日新独立中学": ("jitsin", "Jit Sin High School"),
    "宽柔中学古来分校": ("foonyew-kulai", "Foon Yew Kulai"),
    "巴生兴华中学": ("hinhua", "Hin Hua High School"),
    "兴华中学": ("hinhua", "Hin Hua High School"),
    "巴生滨华中学": ("pinhua", "Pin Hua High School"),
    "诗巫黄乃裳中学": ("wongngiesiong", "Wong Ngie Siong"),
    "利丰港培华独立中学": ("peihua", "Pei Hua High School"),
    "双溪大年新民独立中学": ("sinmin", "Sin Min High School"),
    "美里培民中学": ("peimin", "Pei Min High School"),
    "亚罗士打吉华独立中学": ("keat-hwa", "Keat Hwa High School"),
    "霹雳育才独立中学": ("yuk-choy", "Yuk Choy High School"),
    "沙巴崇正中学": ("tshung-tsin", "Tshung Tsin Sabah"),
    "笨珍培群独立中学": ("pei-chun", "Pei Chun High School"),
    "吉隆坡坤成中学": ("kuen-cheng", "Kuen Cheng High School"),
    "吉隆坡中华独立中学": ("chung-hwa", "Chung Hwa High School"),
    "巴生中华独立中学": ("chung-hwa-klang", "Chung Hwa Klang"),
    "金宝培元独中": ("peiyuan", "Pei Yuan High School"),
}


ALIAS = {
    "兴华中学": "巴生兴华中学",
    "循人中学": "吉隆坡循人中学",
    "培元独中": "金宝培元独中",
}


def pretty(fname):
    """显示用的文件名：把「试卷一+二」统一改成「试卷一和试卷二」"""
    return fname.replace("试卷一+二+答案", "试卷一和试卷二（答案）").replace("试卷一+二", "试卷一和试卷二")


def parse(fname):
    """从文件名拆 year / school / level / kind"""
    name = fname[:-4]
    is_answer = "答案" in name
    name = name.replace("答案", "")
    m = re.match(r"(?:(\d{4})[\s\-]*)?(.+?(?:中学|分校|独中))\s*(高级数学|高数)\s*(I{1,2})?\s*(毕业考|预考)", name)
    if not m:
        return None
    year, school, subj_base, level, kind = m.groups()
    school = school.strip()
    school = ALIAS.get(school, school)
    return {
        "year": int(year) if year else None,
        "school": school,
        "level": level,
        "kind": kind,
        "answer": is_answer,
    }


def main():
    os.makedirs(OUT_IMG, exist_ok=True)
    papers = []
    for path in sorted(glob.glob(os.path.join(SRC, "**", "*.pdf"), recursive=True)):
        rel = os.path.relpath(path, SRC)
        folder_year = rel.split(os.sep)[0]          # 2023 / 2024-2025 / 2026
        info = parse(os.path.basename(path))
        if not info:
            print("SKIP", rel)
            continue
        year = info["year"] or int(folder_year.split("-")[0])
        code, en = SCHOOLS.get(info["school"], ("x-" + str(abs(hash(info["school"])) % 1000), info["school"]))
        suffix = f"-{info['level']}" if info["level"] else ""
        kind_suffix = {"毕业考": "", "预考": "-pre"}.get(info["kind"], "")
        if info.get("answer"):
            kind_suffix += "-ans"
        slug = f"{year}-{code}{suffix}{kind_suffix}"
        d = pymupdf.open(path)
        page_files = []
        pdir = os.path.join(OUT_IMG, slug)
        os.makedirs(pdir, exist_ok=True)
        for i in range(d.page_count):
            name = f"p{i+1:02d}.webp"
            out = os.path.join(pdir, name)
            if not os.path.exists(out):
                pix = d[i].get_pixmap(dpi=130)
                pix.pil_save(out, format="WEBP", quality=72, method=4)
            page_files.append(f"assets/papers/{slug}/{name}")
        papers.append({
            "slug": slug,
            "year": year,
            "school": info["school"],
            "schoolEn": en,
            "level": info["level"],
            "paper": info["kind"],
            "isAnswer": info.get("answer", False),
            "subject": "高级数学",
            "subjectEn": "Advanced Mathematics",
            "pages": d.page_count,
            "file": pretty(os.path.basename(path)),
            "sha": hashlib.sha256(open(path, "rb").read()).hexdigest()[:16],
            "pagesFiles": page_files,
            "status": "元数据完成",
        })
        print(f"{slug:28} {d.page_count:>3}p  {info['school']}  ({info['kind']})")

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(papers, f, ensure_ascii=False, indent=2)
    total = sum(p["pages"] for p in papers)
    print(f"\n{len(papers)} papers, {total} pages -> data/papers.json")


if __name__ == "__main__":
    main()