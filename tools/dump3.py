import os, re
ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
h = open(os.path.join(ROOT, "papers", "2024-tshung-tsin-II.html"), encoding="utf-8").read()
heads = re.findall(r'<style>.*?</style>', h, re.S)
links = re.findall(r'<link[^>]+>', h)
i = h.find('id="qp2d-29"')
j = h.find('<article class="qcard"', i + 10)
seg = h[i-260:j].replace("<details", "<details open")
open(os.path.join(ROOT, "_peek", "ts-q9.html"), "w", encoding="utf-8").write(
  "<html><head><meta charset='utf-8'>" + "".join(links) + "".join(heads) +
  "</head><body style='padding:24px;max-width:980px' data-lang='zh'>" + seg + "</body></html>")
print("ok")
