/*
 * 图注双语闸门：CI 上失败即拦下，不靠人眼。
 * 规则见 tools/figcap.mjs：中文槽必须含中文、英文槽不得含中文、键名只允许五个。
 *
 * 覆盖两处数据：
 *   1) data/questions-*.json 的 q.figure（单题页 / 试卷页的源）
 *   2) 笔记里的 q.figs[]（笔记题卡）
 * 组卷页读的是 data/drill.json（由上面两份生成），同一批对象，不重复扫。
 *
 * 退出码：0 全部合格；1 有违规（打印全部，最多 40 条）。
 */
import fs from "fs";
import { scanFigure } from "./figcap.mjs";

const bad = [];
const seen = { figure: 0, figs: 0 };

for (const f of fs.readdirSync("data").filter((x) => x.startsWith("questions-") && x.endsWith(".json"))) {
  const d = JSON.parse(fs.readFileSync("data/" + f, "utf8"));
  const slug = d.paper || f.replace(/^questions-|\.json$/g, "");
  for (const q of d.questions || []) {
    const at = `${slug} Q${q.label ?? q.no}`;
    if (q.figure) { seen.figure++; bad.push(...scanFigure(q.figure, `${at} figure`)); }
    for (const [i, g] of (q.figs || []).entries()) { seen.figs++; bad.push(...scanFigure(g, `${at} figs[${i}]`)); }
  }
}

// 题库汇总（drill.json）也扫一遍：它是组卷页真正读的那份，防止汇总阶段丢字段
if (fs.existsSync("data/drill.json")) {
  const Q = JSON.parse(fs.readFileSync("data/drill.json", "utf8"));
  for (const q of Q) if (q.fig) bad.push(...scanFigure(q.fig, `drill ${q.s} ${q.a}`));
}

console.log(`== F. 图注双语（中文槽含中文 / 英文槽不含中文 / 键名白名单）`);
console.log(`   扫描 figure ${seen.figure} 条、笔记 figs ${seen.figs} 条、drill.fig ${fs.existsSync("data/drill.json") ? JSON.parse(fs.readFileSync("data/drill.json", "utf8")).filter((q) => q.fig).length : 0} 条`);
if (bad.length) {
  console.log(`   违规 ${bad.length} 条：`);
  for (const b of bad.slice(0, 40)) console.log("   - " + b);
  if (bad.length > 40) console.log(`   …另有 ${bad.length - 40} 条`);
  process.exit(1);
}
console.log("   0 违规");
