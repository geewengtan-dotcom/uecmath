# -*- coding: utf-8 -*-
"""修正 alt 标题里的 $...$ 与转义问题（标题是纯文本，不经 KaTeX）"""
import io, os
os.chdir(r"C:\Users\Owner\.opencode-deepseek\uec-math")

pairs = {
    "tools/gen-chpre-p1.py": [
        (r'"title": "用 $S=\frac{\theta}{360^\circ}\pi r^2$ 直接算"',
         r'"title": "用 S = θ/360° · πr² 直接算"'),
        (r'"title": "用 $r=\frac12\sqrt{D^2+E^2-4F}$"',
         r'"title": "用 r = ½√(D² + E² − 4F)"'),
        (r'"title": "背下 $P(|Z|\le 1)=0.6826$ 也能估"',
         r'"title": "背下 P(|Z| ≤ 1) = 0.6826 也能估"'),
        (r'"titleEn": "anchor on $P(|Z|\le1)=0.6826$"',
         r'"titleEn": "anchor on P(|Z| ≤ 1) = 0.6826"'),
        (r'"titleEn": "plug into $r=\frac12\sqrt{D^2+E^2-4F}$"',
         r'"titleEn": "plug into r = ½√(D² + E² − 4F)"'),
    ],
    "tools/gen-chpre-p2a.py": [
        (r'"title": "用 $\cos2x-\sin2x$ 合成一条正弦"',
         r'"title": "把 5cos2x − 2sin2x 合成一条正弦"'),
        (r'"title": "用直线系「$l_1+\lambda l_2=0$」"',
         r'"title": "用直线系 l₁ + λl₂ = 0"'),
        (r'"titleEn": "use the pencil $l_1+\lambda l_2=0$"',
         r'"titleEn": "use the pencil l₁ + λl₂ = 0"'),
    ],
    "tools/gen-chpre-p2b1.py": [
        (r'"title": "交点必在 $y=x$ 上"', r'"title": "交点必在 y = x 上"'),
        (r'"titleEn": "the intersection lies on $y=x$"',
         r'"titleEn": "the intersection lies on y = x"'),
    ],
}

for f, subs in pairs.items():
    s = io.open(f, encoding="utf-8").read()
    for a, b in subs:
        if a not in s:
            print("NOT FOUND in", f, "->", a[:40])
        s = s.replace(a, b)
    io.open(f, "w", encoding="utf-8", newline="\n").write(s)
    print("patched", f)