import os, re
ROOT = r"C:\Users\Owner\.opencode-deepseek\uec-math"
h = open(os.path.join(ROOT, "papers", "2024-tshung-tsin-II.html"), encoding="utf-8").read()
heads = re.findall(r'<style>.*?</style>', h, re.S)
links = re.findall(r'<link[^>]+>', h)
def dump(card_id, n, name):
    i = h.find('id="%s"' % card_id)
    j = h.find('<article class="qcard"', i + 10)
    seg = h[i-260:j if j > 0 else i+n]
    seg = seg.replace("<details", "<details open")
    open(os.path.join(ROOT, "_peek", name), "w", encoding="utf-8").write(
      "<html><head><meta charset='utf-8'>" + "".join(links) + "".join(heads) +
      "</head><body style='padding:24px;max-width:980px'>" + seg + "</body></html>")
dump("qp2g-24", 12000, "ts-q4.html")
dump("qp2t-21", 12000, "ts-q1p2.html")
print("ok")
