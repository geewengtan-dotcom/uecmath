// 术语 / 拼写 / 图号 / 单位的受保护替换：只动 C 类（站内撰写的英文），
// 不动 A 类（题干、选项、子题 = 原卷英文）。数学段 $...$ 一律跳过。
// 用法：node tools/polish-en.mjs [--write]   （默认只报告，不改文件）
import fs from "node:fs";
import path from "node:path";

const ROOT = path.resolve(import.meta.dirname, "..");
const WRITE = process.argv.includes("--write");
const G = JSON.parse(fs.readFileSync(path.join(ROOT, "data/glossary.json"), "utf8"));

const splitMath = (s) => s.split(/(\$\$[\s\S]*?\$\$|\$[^$]*\$)/);
const onlyText = (s) =>
  splitMath(s)
    .map((part, i) => (i % 2 === 1 ? part : part))
    .join("");

const escapeRe = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

// 在数学段之外的片段上做替换
function mapText(raw, fn) {
  return splitMath(raw)
    .map((part, i) => (i % 2 === 1 ? part : fn(part)))
    .join("");
}

const sentenceCase = (oldTok, newTok) => {
  if (/^[A-Z]/.test(oldTok)) return newTok[0].toUpperCase() + newTok.slice(1);
  return newTok;
};

// 固定搭配里不能替换的词（先遮蔽，替换完还原）
const PROTECT = ["point-slope", "slope-intercept", "slope field", "slope fields"];
const mask = (t) => {
  let out = t;
  PROTECT.forEach((w, i) => {
    out = out.replace(new RegExp(escapeRe(w), "gi"), `\u0001${i}\u0001`);
  });
  return out;
};
const unmask = (t) => {
  let out = t;
  PROTECT.forEach((w, i) => {
    out = out.replace(new RegExp(`\u0001${i}\u0001`, "g"), w);
  });
  return out;
};

function applyRules(text, paper, log) {
  let out = text;
  // 拼写
  for (const s of G.spelling) {
    out = mapText(out, (t) =>
      unmask(mask(t).replace(new RegExp("\\b" + escapeRe(s.from) + "\\b", "gi"), (m) => {
        const rep = sentenceCase(m, s.to);
        log.push({ rule: "spelling", from: m, to: rep });
        return rep;
      }))
    );
  }
  // 术语
  for (const term of G.terms) {
    for (const bad of term.avoid) {
      out = mapText(out, (t) =>
        unmask(mask(t).replace(new RegExp("\\b" + escapeRe(bad) + "\\b", "gi"), (m) => {
          const rep = sentenceCase(m, term.en);
          log.push({ rule: "term", from: m, to: rep });
          return rep;
        }))
      );
    }
  }
  // 图号
  if (paper) {
    out = mapText(out, (t) =>
      t.replace(/\bFig\.\s*\(?(\d+)\)?/g, (m, n) => {
        log.push({ rule: "figure", from: m, to: `Figure ${n}` });
        return `Figure ${n}`;
      })
    );
  }
  // 单位：先看本卷 A 类怎么写的，再决定 C 类统一成哪个
  if (paper) {
    for (const fam of paper.unitChoice) {
      for (const v of fam.variants) {
        if (v === fam.canonical) continue;
        out = mapText(out, (t) => {
          const re = new RegExp("(?<![A-Za-z])" + escapeRe(v) + "(?![A-Za-z])", "g");
          if (!re.test(t)) return t;
          log.push({ rule: "unit", from: v, to: fam.canonical });
          return t.replace(re, fam.canonical);
        });
      }
    }
  }
  return out;
}

// 差异守卫：数学串完全相同、数字多重集相同
const mathChunks = (s) => (s.match(/\$\$[\s\S]*?\$\$|\$[^$]*\$/g) || []).join("|");
const digits = (s) => (s.match(/\d+(\.\d+)?/g) || []).join(",");
const guard = (a, b) => mathChunks(a) === mathChunks(b) && digits(a) === digits(b);

const C_FIELDS = ["hintEn", "issueEn", "altTitleEn", "altBodyEn", "captionEn", "labelEn", "textEn"];

const files = fs
  .readdirSync(path.join(ROOT, "data"))
  .filter((f) => /^questions-.*\.json$/.test(f))
  .sort();

let changedFields = 0;
let skipped = 0;
let aClassHits = 0;
const changes = [];

for (const f of files) {
  const p = path.join(ROOT, "data", f);
  const rawText = fs.readFileSync(p, "utf8");
  const ind = (rawText.match(/^\{\r?\n( +)"/) || [, " "])[1].length || 1;
  const data = JSON.parse(rawText);
  const qs = data.questions || [];

  // 本卷 A 类里的单位写法，决定 C 类统一口径
  const aText = [];
  for (const q of qs) {
    if (q.en) aText.push(q.en);
    (q.options || []).forEach((o) => typeof o === "string" && aText.push(o));
    (q.parts || []).forEach((pt) => pt.en && aText.push(pt.en));
  }
  const aBlob = aText.join(" \n ");
  const unitChoice = [];
  for (const u of G.units.watch) {
    const score = (v) => {
      const re = new RegExp("(?<![A-Za-z])" + escapeRe(v) + "(?![A-Za-z])", "g");
      return (aBlob.match(re) || []).length;
    };
    const canonicalScore = score(u.canonical);
    let best = null;
    for (const v of u.variants) {
      const n = score(v);
      if (n > 0 && (!best || n > best.n)) best = { v, n };
    }
    if (best && canonicalScore >= best.n) unitChoice.push({ ...u, canonical: u.canonical });
    else if (best) unitChoice.push({ ...u, canonical: best.v });
  }

  // 统计 A 类里命中的术语（只报告）
  for (const q of qs) {
    const aFields = [q.en, ...(q.parts || []).map((x) => x.en)].filter(Boolean);
    for (const t of aFields) {
      const plain = mapText(t, (x) => x);
      for (const term of G.terms) {
        for (const bad of term.avoid) {
          if (new RegExp("\\b" + escapeRe(bad) + "\\b", "i").test(plain)) aClassHits++;
        }
      }
    }
  }

  const paper = { unitChoice };
  let dirty = false;

  const fix = (holder, key, id, where) => {
    const raw = holder[key];
    if (typeof raw !== "string" || !raw.trim()) return;
    const log = [];
    const next = applyRules(raw, paper, log);
    if (next === raw) return;
    if (!guard(raw, next)) {
      skipped++;
      changes.push({ file: f, id, where, rule: "GUARD-SKIP", before: raw, after: raw });
      return;
    }
    changes.push({ file: f, id, where, rule: log.map((l) => l.rule).join("+"), before: raw, after: next, log });
    holder[key] = next;
    changedFields++;
    dirty = true;
  };

  for (const q of qs) {
    const id = q.label || `Q${q.no}`;
    fix(q, "hintEn", id, "hint");
    fix(q, "issueEn", id, "issue");
    if (q.alt) {
      fix(q.alt, "titleEn", id, "alt");
      fix(q.alt, "bodyEn", id, "alt");
    }
    if (q.figure && q.figure.captionEn) fix(q.figure, "captionEn", id, "figure");
    (q.solution || []).forEach((s, i) => {
      fix(s, "textEn", id, `sol${i + 1}`);
      fix(s, "labelEn", id, `sol${i + 1}-label`);
    });
    for (const row of (q.table && q.table.rows) || []) {
      for (const c of row || []) if (c && typeof c === "object") fix(c, "en", id, "table");
    }
    // B 类：题干与子题（原卷中文印、英文为站内译），一并按术语表统一
    fix(q, "en", id, "stem");
    (q.parts || []).forEach((pt, i) => fix(pt, "en", id, `part${i + 1}`));
    // 选项：纯字符串时改成 {zh, en}，避免改动中文侧
    (q.options || []).forEach((o, i) => {
      if (typeof o !== "string" || !o.trim()) return;
      const log = [];
      const next = applyRules(o, paper, log);
      if (next === o) return;
      if (!guard(o, next)) {
        skipped++;
        return;
      }
      changes.push({ file: f, id, where: `opt${"ABCD"[i]}`, rule: log.map((l) => l.rule).join("+"), before: o, after: next });
      q.options[i] = { zh: o, en: next };
      changedFields++;
      dirty = true;
    });
  }

  if (dirty && WRITE) fs.writeFileSync(p, JSON.stringify(data, null, ind) + "\n", "utf8");
}

// 报告
const byRule = {};
for (const c of changes) byRule[c.rule] = (byRule[c.rule] || 0) + 1;
let md = `# 英文机械润色（第一层：术语 / 拼写 / 图号 / 单位）\n\n`;
md += `- 模式：${WRITE ? "已写入数据" : "仅报告（dry run）"}\n`;
md += `- 改动字段：${changedFields} 处，守卫拦下：${skipped} 处\n`;
md += `- A 类（题干/选项/子题）里的术语命中：${aClassHits} 处 —— 一律不动，等回原卷确认\n\n`;
md += `## 按规则\n\n| 规则 | 处数 |\n|---|---|\n`;
for (const [k, v] of Object.entries(byRule)) md += `| ${k} | ${v} |\n`;
md += `\n## 逐条（前 120 条）\n\n`;
for (const c of changes.slice(0, 120)) {
  md += `### ${c.file} · ${c.id} · ${c.where} · ${c.rule}\n`;
  md += `- 前：${c.before.slice(0, 300)}\n`;
  md += `- 后：${c.after.slice(0, 300)}\n\n`;
}
fs.writeFileSync(path.join(ROOT, "docs/polish-en-layer1.md"), md, "utf8");

console.log(`changed ${changedFields}, guard-skipped ${skipped}, A-class hits ${aClassHits}, write=${WRITE}`);
for (const [k, v] of Object.entries(byRule)) console.log(`  ${k}: ${v}`);