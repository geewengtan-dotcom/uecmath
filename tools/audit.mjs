import fs from "fs";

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

    rows.push({ slug: d.paper, no: q.no, label: q.label || "", optTexts, stemMissing, ratio: +ratio.toFixed(2), oneLiner });
  }
}

const opt = rows.filter((r) => r.optTexts.length);
const stem = rows.filter((r) => r.stemMissing);
const thin = rows.filter((r) => r.solution !== null && (r.ratio < 0.6 || r.oneLiner > 0));

console.log("== A. 选项仍是纯字符串（华文模式不变）total", opt.length);
for (const r of opt) console.log(`  ${r.slug} Q${r.no}  ${r.optTexts.join(" | ")}`);
console.log("\n== B. 有子问题但题干为空（可能缺已知条件）total", stem.length);
for (const r of stem) console.log(`  ${r.slug} Q${r.no}${r.label}`);
console.log("\n== C. 英文解答明显短于华文 total", thin.length);
const bySlug = {};
for (const r of thin) (bySlug[r.slug] = bySlug[r.slug] || []).push(`Q${r.no}(${r.ratio})`);
for (const [s, v] of Object.entries(bySlug)) console.log(`  ${s}: ${v.length} 题  ${v.join(" ")}`);
fs.writeFileSync("_peek/audit.json", JSON.stringify({ opt, stem, thin }, null, 1));