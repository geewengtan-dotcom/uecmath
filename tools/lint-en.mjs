// 英文润色 lint：只读，不改数据。输出 docs/lint-en.csv 与 docs/lint-en-report.md
// 规则见 docs/lint-en-rules.md 与 data/glossary.json
import fs from "node:fs";
import path from "node:path";

const ROOT = path.resolve(import.meta.dirname, "..");
const GLOSS = JSON.parse(fs.readFileSync(path.join(ROOT, "data/glossary.json"), "utf8"));
const SCHOOLS = JSON.parse(fs.readFileSync(path.join(ROOT, "data/schools.json"), "utf8"));
const PAPERS = JSON.parse(fs.readFileSync(path.join(ROOT, "data/papers.json"), "utf8"));

const CJK = /[\u3400-\u9fff\u3000-\u303f\uff00-\uffef]/;
const escapeReLint = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const CJK_LETTER = /[\u3400-\u9fff]/;
const FULLWIDTH_PUNCT = /[\u3000-\u303f\uff00-\uffef]/;

const hits = [];
// 已知可放行的条目（例如英文题面本身就要出现中文汉字）
const ALLOW_PATH = path.join(ROOT, "data/lint-en-allow.json");
const ALLOW = fs.existsSync(ALLOW_PATH) ? JSON.parse(fs.readFileSync(ALLOW_PATH, "utf8")) : [];
const allowed = (slug, qno, rule) =>
  ALLOW.some((a) => a.slug === slug && String(a.qno) === String(qno) && (a.rule === rule || a.rule === "*"));
const push = (slug, qno, field, rule, sev, msg, text) => {
  if (allowed(slug, qno, rule)) return;
  hits.push({ slug, qno, field, rule, sev, msg, text: (text || "").replace(/\s+/g, " ").slice(0, 160) });
};

// 去掉 $...$ 数学段，只留自然语言部分（间隔规则用）
const stripMath = (s) =>
  s.replace(/\$\$[\s\S]*?\$\$/g, "m").replace(/\$[^$]*\$/g, "m");

// 英文可读文本（用于大小写/断句类检查）
const engText = (o) => {
  if (typeof o === "string") return o;
  if (o && typeof o === "object") return o.en || "";
  return "";
};

// 本卷 A 类里各单位的写法，决定 C 类允许哪个
let CUR_UNITS = [];
const unitChoiceFor = (questions) => {
  const aText = [];
  for (const q of questions) {
    if (q.en) aText.push(q.en);
    (q.options || []).forEach((o) => typeof o === "string" && aText.push(o));
    (q.parts || []).forEach((pt) => pt.en && aText.push(pt.en));
  }
  const blob = aText.join(" \n ");
  const out = [];
  for (const u of GLOSS.units.watch) {
    const score = (v) => {
      const re = new RegExp("(?<![A-Za-z])" + v.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "(?![A-Za-z])", "g");
      return (blob.match(re) || []).length;
    };
    let best = null;
    for (const v of u.variants) {
      const n = score(v);
      if (n > 0 && (!best || n > best.n)) best = { v, n };
    }
    const cScore = score(u.canonical);
    if (best && cScore >= best.n) out.push({ canonical: u.canonical, variants: u.variants });
    else if (best) out.push({ canonical: best.v, variants: u.variants });
  }
  return out;
};

function checkText(slug, qno, field, raw, { isHint = false, isLabel = false, checkEnd = false } = {}) {
  if (!raw) return;
  // R2 中日韩字符 / 全角标点（全角标点只看公式外的自然语言部分）
  if (CJK_LETTER.test(raw)) {
    push(slug, qno, field, "R2-cjk", "high", "英文字段里出现中文字", raw);
  } else if (FULLWIDTH_PUNCT.test(stripMath(raw))) {
    push(slug, qno, field, "R2-cjk", "low", "英文字段里出现全角标点", raw);
  }
  const plain = stripMath(raw).replace(/\s+/g, " ").trim();
  // R1 美式拼写
  for (const s of GLOSS.spelling) {
    const re = new RegExp("\\b" + s.from.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", s.flags || "gi");
    const m = plain.match(re);
    if (m) push(slug, qno, field, "R1-spelling", "high", `${m[0]} → ${s.to}`, plain);
  }
  // R3 空格
  if (/ {2,}/.test(stripMath(raw))) push(slug, qno, field, "R3-spacing", "low", "连续两个空格", raw);
  if (/[A-Za-z0-9)\]] +[,.;:](?!\d)/.test(plain)) push(slug, qno, field, "R3-spacing", "low", "标点前多了空格", plain);
  if (/[,;:][A-Za-z]{2,}/.test(plain) && !/\(\d/.test(plain)) push(slug, qno, field, "R3-spacing", "low", "逗号后缺空格", plain);
  // R4 图与单位
  for (const b of GLOSS.style.figure.bad) {
    if (new RegExp("\\b" + b.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "i").test(plain))
      push(slug, qno, field, "R4-figure", "med", `写成 “${b}”，应为 Figure 1`, plain);
  }
  // R4 单位：只看本卷 A 类（题干/选项/子题）定下的写法，C 类偏离才算
  for (const u of CUR_UNITS) {
    for (const v of u.variants) {
      if (v === u.canonical) continue;
      const re = new RegExp("(?<![A-Za-z])" + v.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
      if (re.test(plain)) push(slug, qno, field, "R4-unit", "med", `本卷原卷写 ${u.canonical}，此处写 ${v}`, plain);
    }
  }
  // R5 结尾标点（解答步骤标签是名词短语，不要求句号）
  if (checkEnd && !isLabel) {
    const t = raw.trim();
    const okEnd = /[.?!)：:。]$/.test(t) || /\$$/.test(t) || /”$|"$/.test(t) || /[①②③④⑤⑥⑦⑧⑨✓]$/.test(t);
    if (!okEnd) push(slug, qno, field, "R5-ending", "low", isHint ? "提示结尾缺句号" : "结尾缺标点", t);
  }
  // R6 术语变体（固定搭配里的词不算，如 point-slope form）
  const PROTECT = ["point-slope", "slope-intercept", "slope field", "slope fields"];
  let plainForTerm = plain;
  PROTECT.forEach((w) => {
    plainForTerm = plainForTerm.replace(new RegExp(escapeReLint(w), "gi"), "§");
  });
  for (const term of GLOSS.terms) {
    for (const bad of term.avoid) {
      const re = new RegExp("\\b" + escapeReLint(bad) + "\\b", term.caseSensitive ? "" : "i");
      if (re.test(plainForTerm)) push(slug, qno, field, "R6-term", "med", `${bad} → ${term.en}（${term.zh}）`, plain);
    }
  }
}

// 校名一致性：papers.json 的 schoolEn 必须来自 schools.json
const enByZh = new Map(SCHOOLS.map((s) => [s.zh, s.en]));
for (const p of PAPERS) {
  const want = enByZh.get(p.school);
  if (want && p.schoolEn && p.schoolEn !== want)
    push(p.slug, "-", "papers.schoolEn", "R8-school", "high", `与 schools.json 不一致：${p.schoolEn} ≠ ${want}`, p.schoolEn);
  if (!want) push(p.slug, "-", "papers.school", "R8-school", "high", "schools.json 里没有这所学校", p.school || "");
}

const files = fs
  .readdirSync(path.join(ROOT, "data"))
  .filter((f) => /^questions-.*\.json$/.test(f))
  .sort();

for (const f of files) {
  const data = JSON.parse(fs.readFileSync(path.join(ROOT, "data", f), "utf8"));
  const slug = data.paper?.slug || f.replace(/^questions-|\.json$/g, "");
  CUR_UNITS = unitChoiceFor(data.questions || []);
  for (const q of data.questions || []) {
    const id = q.label || `Q${q.no}`;
    checkText(slug, id, "stem.en", q.en);
    (q.options || []).forEach((o, i) => {
      if (typeof o === "string") checkText(slug, id, `opt${"ABCD"[i]}.en`, o);
      else checkText(slug, id, `opt${"ABCD"[i]}.en`, engText(o));
    });
    checkText(slug, id, "hintEn", q.hintEn, { isHint: true, checkEnd: true });
    checkText(slug, id, "issueEn", q.issueEn, { checkEnd: true });
    (q.parts || []).forEach((p, i) => checkText(slug, id, `part${i + 1}.en`, p.en));
    (q.solution || []).forEach((s, i) => {
      checkText(slug, id, `sol${i + 1}.labelEn`, s.labelEn, { isLabel: true });
      checkText(slug, id, `sol${i + 1}.textEn`, s.textEn, { checkEnd: true });
    });
    if (q.alt) {
      checkText(slug, id, "alt.titleEn", q.alt.titleEn);
      checkText(slug, id, "alt.bodyEn", q.alt.bodyEn);
    }
    if (q.figure?.captionEn) checkText(slug, id, "figure.captionEn", q.figure.captionEn);
    const tableCells = (t, field) => {
      if (!t || typeof t !== "object") return;
      for (const c of t.head || []) if (c && typeof c === "object") checkText(slug, id, field, c.en || "");
      for (const row of t.rows || [])
        for (const c of row || []) if (c && typeof c === "object") checkText(slug, id, field, c.en || "");
    };
    tableCells(q.table, "table.en");
    for (const p of q.parts || []) tableCells(p.table, "table.en");
  }
}

// 输出 CSV
fs.mkdirSync(path.join(ROOT, "docs"), { recursive: true });
const esc = (s) => `"${String(s ?? "").replace(/"/g, '""')}"`;
const csv = [["slug", "qno", "field", "rule", "sev", "msg", "excerpt"].map(esc).join(",")]
  .concat(hits.map((h) => [h.slug, h.qno, h.field, h.rule, h.sev, h.msg, h.text].map(esc).join(",")))
  .join("\n");
fs.writeFileSync(path.join(ROOT, "docs/lint-en.csv"), "\ufeff" + csv, "utf8");

// 汇总
const byRule = {};
const bySlug = {};
for (const h of hits) {
  byRule[h.rule] = byRule[h.rule] || { n: 0, high: 0 };
  byRule[h.rule].n++;
  if (h.sev === "high") byRule[h.rule].high++;
  bySlug[h.slug] = bySlug[h.slug] || { n: 0, high: 0 };
  bySlug[h.slug].n++;
  if (h.sev === "high") bySlug[h.slug].high++;
}

const RULE_TITLE = {
  "R1-spelling": "美式拼写残留",
  "R2-cjk": "英文字段里混入中文/全角",
  "R3-spacing": "空格与标点间距",
  "R4-figure": "图号写法 Fig. / Figure",
  "R4-unit": "单位写法混用",
  "R5-ending": "提示/解答结尾标点",
  "R6-term": "术语写法不一致",
  "R8-school": "校名与 schools.json 不一致",
};

const order = ["R1-spelling", "R2-cjk", "R6-term", "R4-figure", "R4-unit", "R3-spacing", "R5-ending", "R8-school"];
let md = `# uecmath 英文 lint 报告\n\n`;
md += `- 生成时间：${new Date().toISOString().slice(0, 16).replace("T", " ")}\n`;
md += `- 扫描范围：${files.length} 份 questions-*.json（${PAPERS.length} 份卷）\n`;
md += `- 命中总数：**${hits.length}**（其中 high ${hits.filter((h) => h.sev === "high").length}）\n`;
md += `- 明细：\`docs/lint-en.csv\`\n\n`;
md += `> 读法：英文分三类 —— **A 原卷英文**（题干、选项，须逐字保留，命中了要回原卷确认）、**B 站内翻译**（原卷中文题的英文，要审译文）、**C 站内撰写**（提示、参考解、另解、疑点说明，重点润色）。lint 只报位置，不判断该不该改。\n\n`;
md += `## 按规则\n\n| 规则 | 说明 | 条数 | high |\n|---|---|---|---|\n`;
for (const r of order) if (byRule[r]) md += `| ${r} | ${RULE_TITLE[r]} | ${byRule[r].n} | ${byRule[r].high} |\n`;
if (hits.some((h) => h.sev === "high")) {
  md += `\n## 需要先处理的 high\n\n`;
  for (const h of hits.filter((x) => x.sev === "high").slice(0, 40))
    md += `- \`${h.slug}\` ${h.qno} · ${h.field} · ${h.msg} —— ${h.text}\n`;
}
md += `\n## 按卷\n\n| 卷 | 条数 | high |\n|---|---|---|\n`;
for (const [s, v] of Object.entries(bySlug).sort((a, b) => b[1].n - a[1].n))
  md += `| ${s} | ${v.n} | ${v.high} |\n`;

fs.writeFileSync(path.join(ROOT, "docs/lint-en-report.md"), md, "utf8");

console.log(`hits ${hits.length} (high ${hits.filter((h) => h.sev === "high").length})`);
for (const r of order) if (byRule[r]) console.log(`  ${r.padEnd(14)} ${byRule[r].n}`);
console.log("wrote docs/lint-en.csv, docs/lint-en-report.md");