import fs from "fs";

// 补回被漏掉的题干（原卷里公共条件写在 stem，录入时只留了子问题）
const stems = {
  "2024-hinhua-II": {
    label: "7",
    zh: "一圆锥曲线的参数方程为 $\\begin{cases}x=t^{2}-3\\\\ y=\\sqrt{8}\\,t+2\\end{cases}$，其中 $t$ 是参数。",
    en: "A conic has parametric equations $x=t^{2}-3$, $y=\\sqrt{8}\\,t+2$, where $t$ is a parameter.",
  },
  "2026-pinhua-II": {
    label: "11",
    zh: "某游乐园区的「海盗船」设施在结束运转并失去动力后，会透过底部的「机械阻尼器」来逐渐减速直到停止。假设海盗船第一次摆盪的弧长为 $30$ 公尺。因为阻尼器的作用，之后每一次摆盪的弧长，都会是前一次摆盪弧长的 $\\cos\\theta$ 倍。其中 $\\theta$ 为工程师设定的「阻尼角」（$0<\\theta<\\dfrac{\\pi}{2}$）。",
    en: "A theme park's pirate-ship ride, after its motor cuts out, is slowed down by a \"mechanical damper\" until it stops. Suppose the arc length of the ride's first swing is $30$ metres. Because of the damper, the arc length of each following swing is $\\cos\\theta$ times that of the previous swing, where $\\theta$ is the \"damping angle\" set by the engineers ($0<\\theta<\\dfrac{\\pi}{2}$).",
  },
};

for (const [slug, s] of Object.entries(stems)) {
  const p = "data/questions-" + slug + ".json";
  const d = JSON.parse(fs.readFileSync(p, "utf8"));
  const q = d.questions.find((x) => x.label === s.label && x.parts);
  if (!q) throw new Error(slug + " Q" + s.label + " not found");
  if ((q.en || "").trim() || (q.zh || "").trim()) throw new Error(slug + " Q" + s.label + " already has stem");
  q.zh = s.zh;
  q.en = s.en;
  fs.writeFileSync(p, JSON.stringify(d, null, 2));
  console.log(slug, "Q" + s.label, "stem added");
}