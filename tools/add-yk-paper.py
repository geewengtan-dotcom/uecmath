# -*- coding: utf-8 -*-
"""在 data/papers.json 里加入 2023 霹雳育才 毕业考（按 slug 排序插入）"""
import io, json

P = r"C:\Users\Owner\.opencode-deepseek\uec-math\data\papers.json"
d = json.load(io.open(P, encoding="utf-8"))
slug = "2023-yukchoi"
d = [p for p in d if p.get("slug") != slug]
entry = {
    "slug": slug,
    "year": 2023,
    "school": "霹雳育才独立中学",
    "schoolEn": "Yuk Choy High School",
    "level": None,
    "paper": "毕业考",
    "isAnswer": False,
    "subject": "高级数学",
    "subjectEn": "Advanced Mathematics",
    "pages": 6,
    "file": "2023霹雳育才独立中学 高级数学 毕业考（试卷一+二）.pdf",
    "sha": "7dbafb17e7f9a9d3",
    "pagesFiles": ["assets/papers/%s/p%02d.webp" % (slug, i) for i in range(1, 7)],
    "status": "元数据完成",
}
d.append(entry)
d.sort(key=lambda p: (p["year"], p["school"], p["slug"]))
io.open(P, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1))
print("papers:", len(d))