import json

path = "data/questions-2026-chungkwo-I.json"
d = json.load(open(path, encoding="utf-8"))

q = next(x for x in d["questions"] if x.get("no") == 8 and x.get("section") == "p2")

q["figure"]["alt"] = (
    "圆 O 半径 6 cm，AB 于 B 相切且 AB=8 cm，AOC 为过圆心的直线，C 在圆上；"
    "阴影为 AC 下方的整个半圆，加上 A 端由 AB、弧 BD 围成的圆外小楔"
)

q["hint"] = (
    "$OB\\perp AB$ 给 $AO=10$、$AC=16$。阴影 ＝ 以 $AC$ 为直径的**整个半圆** ＋ $AB$、$AD$ 与弧 $BD$ 围成的**圆外小楔**"
    "（$D$ 为近侧交点），两块不重叠；别把三角形和整圆相加再减半圆，那会把重叠部分算两次。"
    "弧长用 $\\angle BOC=180^{\\circ}-\\angle AOB$。"
)
q["hintEn"] = (
    "$OB\\perp AB$ gives $AO=10$ and $AC=16$. The shaded region is the whole semicircle on diameter $AC$ "
    "plus the small piece outside the circle bounded by $AB$, $AD$ and arc $BD$ ($D$ = nearer intersection); "
    "the two do not overlap — do not add the triangle to the whole circle and then subtract a semicircle, "
    "that counts the overlap twice. For the arc use $\\angle BOC=180^{\\circ}-\\angle AOB$."
)

sol = q["solution"]
sol[0]["label"] = "(a) 求角"
sol[0]["labelEn"] = "(a) Angle"
sol[0]["text"] = (
    "$OB\\perp AB$（半径垂直于切线），故 $AO=\\sqrt{8^{2}+6^{2}}=10$，$AC=AO+6=16$；"
    "$\\angle AOB=\\cos^{-1}\\dfrac{6}{10}=53.13^{\\circ}$，$AOC$ 是一直线，故 $\\angle BOC=180^{\\circ}-53.13^{\\circ}=126.87^{\\circ}=2.2143$ rad。"
)
sol[0]["textEn"] = (
    "$OB\\perp AB$ (radius perpendicular to tangent), so $\\triangle AOB$ is right-angled: "
    "$AO=\\sqrt{8^{2}+6^{2}}=10$ and $AC=AO+6=16$. "
    "Then $\\angle AOB=\\cos^{-1}\\dfrac{6}{10}=53.13^{\\circ}$; since $AOC$ is a straight line, "
    "$\\angle BOC=180^{\\circ}-53.13^{\\circ}=126.87^{\\circ}=2.2143$ rad."
)

sol[1]["label"] = "(a) 周长"
sol[1]["labelEn"] = "(a) Perimeter"
sol[1]["text"] = (
    "弧 $BC=6\\times2.2143=13.29$。阴影边界为 $AB$、弧 $BC$ 与 $CA$（$CA$ 过圆心，长 $16$），"
    "周长 $=8+13.29+16=\\boxed{37.3\\ \\text{cm}}$。"
)
sol[1]["textEn"] = (
    "Arc $BC=6\\times2.2143=13.29$ cm. The boundary of the shaded region is $AB$, arc $BC$ and $CA$ "
    "(which passes through $O$, so $CA=16$). Perimeter $=8+13.29+16=\\boxed{37.3\\ \\text{cm}}$."
)

sol[2]["label"] = "(b) 半圆"
sol[2]["labelEn"] = "(b) Semicircle"
sol[2]["text"] = (
    "阴影的下半部正是以 $AC$ 为直径的整个半圆（$AC$ 过圆心）：$\\dfrac12\\pi(6)^{2}=18\\pi=56.55$。"
)
sol[2]["textEn"] = (
    "The lower part of the shaded region is the whole semicircle with diameter $AC$ (since $AC$ passes "
    "through the centre): $\\dfrac12\\pi(6)^{2}=18\\pi=56.55$ cm$^{2}$."
)

sol[3]["label"] = "(b) 圆外小楔"
sol[3]["labelEn"] = "(b) Small piece outside"
sol[3]["text"] = (
    "设 $D$ 为 $AC$ 与圆的近侧交点，$AD=AO-6=4$。$AB$、$AD$ 与弧 $BD$ 围出圆外小楔："
    "$\\triangle AOB-\\text{扇形 }BOD=\\dfrac12(8)(6)-\\dfrac12(6^{2})(0.9273)=24-16.69=7.31$。它与半圆不重叠。"
)
sol[3]["textEn"] = (
    "Let $D$ be the nearer intersection of $AC$ with the circle, so $AD=AO-6=4$. "
    "$AB$, $AD$ and arc $BD$ enclose the small piece outside the circle: "
    "$\\triangle AOB-\\text{sector }BOD=\\dfrac12(8)(6)-\\dfrac12(6^{2})(0.9273)=24-16.69=7.31$ cm$^{2}$. "
    "This piece does not overlap the semicircle."
)

sol[4]["label"] = "(b) 面积"
sol[4]["labelEn"] = "(b) Area"
sol[4]["text"] = "$56.55+7.31=\\boxed{63.9\\ \\text{cm}^{2}}$。"
sol[4]["textEn"] = "$56.55+7.31=\\boxed{63.9\\ \\text{cm}^{2}}$."

open(path, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2))
print("patched")