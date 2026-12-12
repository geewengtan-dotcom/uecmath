// 章节一致性校验：data/chapters.json 为权威，题目的 ch/sec 必须落在其中。
// 用法: node tools/audit-chapter.mjs
// 退出码 0 = 全通过；1 = 有错（打印错误清单）
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

const ROOT = new URL("..", import.meta.url).pathname.replace(/^\//, "").replace(/%20/g, " ");
const read = (p) => JSON.parse(readFileSync(join(ROOT, p), "utf8"));

const chapters = read("data/chapters.json");
const CH = new Map(chapters.map((c) => [c.no, c]));
const SEC = new Map();
for (const c of chapters) for (const s of c.sections) SEC.set(s.no, c.no);

const errors = [];
const warn = [];
const perCh = new Map(chapters.map((c) => [c.no, 0]));
const perSec = new Map();

const check = (where, ch, sec) => {
  if (ch == null) return;
  if (!Number.isInteger(ch) || !CH.has(ch)) {
    errors.push(`${where}: ch=${JSON.stringify(ch)} 不在 chapters.json`);
    return;
  }
  perCh.set(ch, perCh.get(ch) + 1);
  if (sec == null) return;
  const owner = SEC.get(String(sec));
  if (owner == null) {
    errors.push(`${where}: sec=${JSON.stringify(sec)} 不是任何小节号`);
  } else if (owner !== ch) {
    errors.push(`${where}: sec=${sec} 属于第 ${owner} 章，却挂在第 ${ch} 章`);
  } else {
    perSec.set(String(sec), (perSec.get(String(sec)) || 0) + 1);
  }
};

const files = readdirSync(join(ROOT, "data")).filter((f) => /^questions-.*\.json$/.test(f)).sort();
let total = 0;
let whole = 0;
let mixed = 0;

for (const f of files) {
  const d = read("data/" + f);
  const slug = d.paper || f.replace(/^questions-|\.json$/g, "");
  for (const q of d.questions || []) {
    total++;
    const key = `${slug} ${q.section ? q.section + "#" : "p1#"}${q.no}`;
    const parts = q.parts || [];
    const pchs = parts.map((p) => p.ch).filter((x) => x != null);

    if (q.ch != null) {
      whole++;
      check(key, q.ch, q.sec);
      // 整题有 ch 但子题 ch 与整题冲突时，只有当子题章不完全一致才算“合题”，此时整题 ch 应缺省
      if (parts.length && pchs.length === parts.length && new Set(pchs).size > 1) {
        errors.push(`${key}: 合题子题跨 ${new Set(pchs).size} 章，整题不应再设 ch=${q.ch}`);
      }
    } else if (pchs.length) {
      mixed++;
    } else {
      errors.push(`${key}: 整题与子题都没有 ch`);
    }

    parts.forEach((p, i) => {
      if (p.ch == null) {
        errors.push(`${key} ${p.label || "#" + (i + 1)}: 子题缺 ch`);
        return;
      }
      check(`${key} ${p.label || "#" + (i + 1)}`, p.ch, p.sec);
    });

    if (q.ch != null && pchs.length && pchs.length < parts.length && new Set(pchs).size > 1) {
      warn.push(`${key}: 部分子题有章、部分没有，但仍设了整题 ch`);
    }
  }
}

const empty = chapters.filter((c) => perCh.get(c.no) === 0).map((c) => `CH${c.no} ${c.zh}`);
if (empty.length) errors.push(`有题数为 0 的章：${empty.join("、")}`);

const secTotal = chapters.reduce((s, c) => s + c.sections.length, 0);
const secCovered = [...SEC.keys()].filter((s) => perSec.has(s)).length;

console.log(`== 章节一致性`);
console.log(`章 ${chapters.length} / 小节 ${secTotal}；题 ${total}（整题带章 ${whole}，合题逐子题 ${mixed}）`);
console.log(`题-章对 ${[...perCh.values()].reduce((a, b) => a + b, 0)}；有小节落点的小节 ${secCovered}/${secTotal}`);
console.log(`错误 ${errors.length}，提示 ${warn.length}`);
for (const e of errors.slice(0, 40)) console.log("  ✗ " + e);
for (const w of warn.slice(0, 10)) console.log("  ! " + w);
if (errors.length) process.exitCode = 1;