import fs from "fs";
import { scanFigure } from "./figcap.mjs";

const files = fs.readdirSync("data").filter((f) => f.startsWith("questions-") && f.endsWith(".json"));

// 已对过原卷、确认「原卷本来就没有题干」的题（子问自足），不再重复报
const noStemOk = new Set(JSON.parse(fs.readFileSync("docs/no-stem-ok.json", "utf8")));

// 去掉数学部分，只留自然语言文字
const textOnly = (s) =>
  (s || "")
    .replace(/\$\$[\s\S]*?\$\$/g, " ")
    .replace(/\$[^$]*\$/g, " ")
    .replace(/\\[a-zA-Z]+/g, " ")
    .replace(/[{}\\]/g, " ");

const ROMAN = new Set(["I", "II", "III", "IV", "V", "A", "B", "C", "D", "O", "P", "Q", "R", "x", "y", "t", "k", "a", "b", "c", "m", "n"]);
const words = (s) => (textOnly(s).match(/[A-Za-z]{2,}/g) || []).filter((w) => !ROMAN.has(w));

const rows = [];

// 页面不解析 Markdown：文本里出现 ** 会原样露出星号
const findMarkdown = (q) => {
  const hits = [];
  const walk = (node, path) => {
    if (typeof node === "string") {
      if (node.includes("**")) hits.push(path);
    } else if (Array.isArray(node)) node.forEach((v, i) => walk(v, `${path}[${i}]`));
    else if (node && typeof node === "object") for (const k of Object.keys(node)) walk(node[k], path ? `${path}.${k}` : k);
  };
  walk(q, "");
  return hits;
};

// 切语言用 data-zh/data-en 承载纯文本：构建后的页面里若属性值还带 $...$，
// 说明该处没走 biSpan 分流，切到英文会把 LaTeX 源码当文本显示。这里直接扫生成的 HTML。
const scanAttrMath = () => {
  const out = [];
  for (const f of fs.readdirSync("papers").filter((x) => x.endsWith(".html"))) {
    const s = fs.readFileSync("papers/" + f, "utf8");
    const m = s.match(/data-(?:zh|en)="[^"]*\$[^"]*"/g) || [];
    if (m.length) out.push({ slug: f, n: m.length, sample: m[0].slice(0, 90) });
  }
  return out;
};
for (const f of files) {
  const d = JSON.parse(fs.readFileSync("data/" + f, "utf8"));
  for (const q of d.questions) {
    const optTexts = (q.options || [])
      .map((o, i) => ({ i, o }))
      .filter(({ o }) => typeof o === "string" && !o.includes("@@") && words(o).length)
      .map(({ i, o }) => `${String.fromCharCode(65 + i)}:${o}`);

    const stemMissing =
      !!(q.parts && q.parts.length && !(q.en || "").trim() && !(q.zh || "").trim()) &&
      !noStemOk.has(`${d.paper}:${q.label}`);

    const sol = q.solution || [];
    const strip = (s) => (s || "").replace(/\$[^$]*\$/g, "").replace(/[^A-Za-z\u4e00-\u9fff]/g, "");
    const zhLen = sol.reduce((a, s) => a + strip(s.text).length, 0);
    const enLen = sol.reduce((a, s) => a + strip(s.textEn).length, 0);
    const ratio = zhLen ? enLen / zhLen : 1;
    const oneLiner = sol.length > 0 && sol.filter((s) => strip(s.textEn).length < 0.5 * strip(s.text).length && strip(s.text).length > 40).length;

    rows.push({
      slug: d.paper, no: q.no, label: q.label || "", optTexts, stemMissing, ratio: +ratio.toFixed(2), oneLiner,
      md: findMarkdown(q),
    });
  }
}

const opt = rows.filter((r) => r.optTexts.length);
const stem = rows.filter((r) => r.stemMissing);
const thin = rows.filter((r) => r.solution !== null && (r.ratio < 0.6 || r.oneLiner > 0));
const md = rows.filter((r) => r.md.length);
const attr = scanAttrMath();

console.log("== A. 选项仍是纯字符串（华文模式不变）total", opt.length);
for (const r of opt) console.log(`  ${r.slug} Q${r.no}  ${r.optTexts.join(" | ")}`);
console.log("\n== B. 有子问题但题干为空（可能缺已知条件）total", stem.length);
for (const r of stem) console.log(`  ${r.slug} Q${r.no}${r.label}`);
console.log("\n== C. 英文解答明显短于华文 total", thin.length);
const bySlug = {};
for (const r of thin) (bySlug[r.slug] = bySlug[r.slug] || []).push(`Q${r.no}(${r.ratio})`);
for (const [s, v] of Object.entries(bySlug)) console.log(`  ${s}: ${v.length} 题  ${v.join(" ")}`);
console.log("\n== D. 文本里残留 Markdown 粗体标记（** 会原样显示）total", md.length);
for (const r of md) console.log(`  ${r.slug} Q${r.no}  ${r.md.join(" ")}`);
console.log("\n== E. 页面 data-zh/data-en 属性值里仍含 $...$（切语言会露出 LaTeX）total", attr.length);
for (const r of attr) console.log(`  ${r.slug}  ${r.n} 处  ${r.sample}`);
// 报告文件放 _peek/：目录不存在时自己建（本地干净克隆里没有这个目录）
const PEEK = "_peek";
if (!fs.existsSync(PEEK)) fs.mkdirSync(PEEK, { recursive: true });

// F. 图注双语：中文槽必须含中文、英文槽不得含中文、键名只允许 src/alt/caption/captionZh/captionEn
// 同一套判定见 tools/figcap.mjs；CI 上由 tools/check-figcap.mjs 单独把关（这里只报告）
const figBad = [];
let figN = 0;
for (const f of files) {
  const d = JSON.parse(fs.readFileSync("data/" + f, "utf8"));
  const slug = d.paper || f;
  for (const q of d.questions) {
    if (q.figure) { figN++; figBad.push(...scanFigure(q.figure, `${slug} Q${q.label ?? q.no} figure`)); }
    for (const [i, g] of (q.figs || []).entries()) { figN++; figBad.push(...scanFigure(g, `${slug} Q${q.label ?? q.no} figs[${i}]`)); }
  }
}
console.log("\n== F. 图注双语（中文槽含中文 / 英文槽不含中文 / 键名白名单）扫描", figN, "条  total", figBad.length);
for (const b of figBad) console.log("  " + b);
fs.writeFileSync(`${PEEK}/audit.json`, JSON.stringify({ opt, stem, thin, md, attr, figBad }, null, 1));
