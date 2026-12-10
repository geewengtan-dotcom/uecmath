import os
import re

s = open("papers/2026-peimin.html", encoding="utf-8").read()
print("figs", len(re.findall(r'<img src="\.\./assets/papers/2026-peimin/fig', s)))
print("cards", len(re.findall(r'<article class="qcard"', s)))
print("sections", re.findall(r'class="sech" data-zh="([^"]+)"', s))
for f in ["fig-q16-1.webp", "fig-p2q2-1.webp", "fig-p2q7c-1.webp", "fig-p2q8-1.webp",
          "fig-p2q9-1.webp", "fig-p2q10-1.webp", "fig-p2q12-1.webp"]:
    assert os.path.exists("assets/papers/2026-peimin/" + f), f
print("assets ok")