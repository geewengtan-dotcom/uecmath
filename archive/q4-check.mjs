// Q-4 验收：题目注册表 / 固定链接 / 题号入口 / CSS 分组
// 用法: node archive\q4-check.mjs
import { readFileSync, existsSync, readdirSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const rd = (p) => readFileSync(`${ROOT}/${p}`, "utf8");
const fail = [];
const ok = (cond, msg) => (cond ? console.log(`  ✓ ${msg}`) : (fail.push(msg), console.log(`  ✗ ${msg}`)));

/* 1. 注册表自身 */
console.log("\n[1] assets/q-index.json");
const reg = JSON.parse(rd("assets/q-index.json"));
ok(reg.count === 1401, `count = ${reg.count}`);
ok(reg.items.length === 1401, `items = ${reg.items.length}`);
ok(reg.site === "https://uecmath.geeweng-tan.workers.dev", `site = ${reg.site}`);
const ids = new Set(reg.items.map((r) => r.id));
ok(ids.size === 1401, `id 唯一 = ${ids.size}`);
ok(reg.items.every((r) => r.path === `q/${r.id}.html`), "path 恒等于 q/<id>.html");
const onDisk = new Set(readdirSync(`${ROOT}/q`).filter((f) => f.endsWith(".html")));
ok(onDisk.size === 1401, `q/ 目录 ${onDisk.size} 个 html`);
ok(reg.items.every((r) => onDisk.has(`${r.id}.html`)), "注册表每一条都有对应文件");

/* 2. sitemap 与注册表 */
console.log("\n[2] sitemap.xml");
const sm = rd("sitemap.xml");
const locs = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].replace("https://uecmath.geeweng-tan.workers.dev", ""));
const htmlIn = (d) => readdirSync(`${ROOT}/${d}`).filter((f) => f.endsWith(".html") && !f.startsWith("_") && !/^book-/.test(f)).length;
const rootPages = ["index", "about", "drill", "mistakes"].filter((f) => existsSync(`${ROOT}/${f}.html`)).length;
const wantPages = htmlIn("q") + htmlIn("chapters") + htmlIn("papers") + rootPages;
ok(locs.length === wantPages, `url 数 = ${locs.length}（磁盘页面 ${wantPages}，不含旧笔记本跳转页）`);
const smQ = new Set(locs.filter((u) => u.startsWith("/q/")).map((u) => u.slice(1)));
ok(smQ.size === 1401, `q/ 条目 = ${smQ.size}`);
ok([...smQ].every((u) => onDisk.has(u.replace("q/", ""))), "sitemap 的 q/ 条目全部有文件");

/* 3. 试卷页的固定链接 */
console.log("\n[3] 试卷页 papers/*.html");
let paperPerm = 0, paperPermBad = 0, paperCards = 0;
for (const f of readdirSync(`${ROOT}/papers`).filter((x) => x.endsWith(".html") && !x.startsWith("_"))) {
  const h = rd(`papers/${f}`);
  const cards = (h.match(/class="qcard"/g) || []).length;
  const perms = [...h.matchAll(/<a class="perm" href="\.\.\/(q\/[^"]+)" data-qid="([^"]+)"/g)];
  paperCards += cards;
  paperPerm += perms.length;
  for (const m of perms) {
    const id = m[1].replace(/^q\//, "").replace(/\.html$/, "");
    if (!onDisk.has(`${id}.html`) || m[2] !== id) paperPermBad++;
  }
  if (perms.length !== cards) console.log(`    ! ${f} cards=${cards} perms=${perms.length}`);
}
ok(paperCards === 1401, `试卷页 qcard = ${paperCards}`);
ok(paperPerm === 1401, `试卷页 permalink = ${paperPerm}`);
ok(paperPermBad === 0, `坏链接 = ${paperPermBad}`);

/* 4. 章节页：选节页、按节数据文件、笔记本都与 data/sections.json / chapters.json 对得上 */
console.log("\n[4] 章节页 chapters/*.html（选节页 + 按节数据 + 笔记本）");
const CH = JSON.parse(rd("data/chapters.json"));
const SEC = JSON.parse(rd("data/sections.json"));
const validAll = new Set(CH.flatMap((c) => c.sections.map((x) => x.no)));
const badSec = Object.entries(SEC.items).filter(([, v]) => !(v.sec === "mix" || validAll.has(v.sec)) || (v.pts || []).some((x) => !validAll.has(x)));
ok(badSec.length === 0, `sections.json 里指向不存在小节的条目 = ${badSec.length}`);
let pickRows = 0, manifestSecs = 0, fileBad = 0, sumBad = 0, examTotal = 0, noteTotal = 0;
for (const c of CH) {
  const pick = rd(`chapters/${c.id}.html`);
  const rowsN = [...pick.matchAll(/<input type="checkbox" value="([^"]+)" data-n="(\d+)" data-m="(\d+)"/g)];
  pickRows += rowsN.length;
  const prac = rd(`chapters/practice-${c.id}.html`);
  const man = JSON.parse(prac.match(/id="ch-data" type="application\/json">(.*?)<\/script>/s)[1]);
  manifestSecs += man.secs.length;
  const exam = man.secs.reduce((t, x) => t + x.n, 0), notes = man.secs.reduce((t, x) => t + x.nn, 0);
  examTotal += exam; noteTotal += notes;
  const pickExam = rowsN.reduce((t, m) => t + Number(m[2]), 0), pickNote = rowsN.reduce((t, m) => t + Number(m[3]), 0);
  if (pickExam !== exam || pickNote !== notes || man.keys.length !== exam) sumBad++;
  for (const x of man.secs) {
    if (x.n) {
      const f = `${ROOT}/chapters/d/${c.id}-${x.no}.json`;
      if (!existsSync(f) || JSON.parse(readFileSync(f, "utf8")).length !== x.n) fileBad++;
    }
    if (x.nn && !existsSync(`${ROOT}/chapters/d/${c.id}-${x.no}.n.html`)) fileBad++;
  }
}
ok(pickRows >= CH.length, `选节页小节行 = ${pickRows}`);
ok(sumBad === 0, `选节页/练习页清单题数不一致的章 = ${sumBad}（含：清单 keys 数 = 考题数）`);
ok(fileBad === 0, `缺失或题数不符的按节数据文件 = ${fileBad}`);
ok(examTotal > 1200 && noteTotal > 1200, `考题 ${examTotal} / 笔记题 ${noteTotal}`);
let books = 0, bookBad = 0, binders = 0, binderBad = 0;
const seenImg = new Set();
for (const f of readdirSync(`${ROOT}/chapters`).filter((x) => /^binder-.*\.html$/.test(x))) {
  binders++;
  const id = f.match(/^binder-(.+)\.html$/)[1];
  const c = CH.find((x) => x.id === id);
  const h = rd(`chapters/${f}`);
  const secIds = [...h.matchAll(/<section class="bd-sec" id="s-([^"]+)"/g)].map((m) => m[1]);
  const figs = [...h.matchAll(/<img src="\.\.\/(notes\/[^"]+)"/g)].map((m) => m[1]);
  const navs = [...h.matchAll(/<a href="#s-([^"]+)" data-g=/g)].map((m) => m[1]);
  if (!c || !secIds.length || !figs.length || secIds.join() !== navs.join() || !secIds.every((g) => g === "mix" || c.sections.some((x) => x.no === g))) binderBad++;
  figs.forEach((p) => seenImg.add(p.replace("notes/", "")));
}
ok(binders > 0 && binderBad === 0, `合订本 ${binders} 份，章/节/侧栏对不上或为空 = ${binderBad}`);
/* 旧链接跳转页：每个都要指向存在的合订本和小节锚点 */
for (const f of readdirSync(`${ROOT}/chapters`).filter((x) => /^book-.*\.html$/.test(x))) {
  books++;
  const m = f.match(/^book-(\d+)-(.+)\.html$/);
  const h = rd(`chapters/${f}`);
  const to = h.match(/<noscript><meta http-equiv="refresh" content="0;url=(binder-[^#"]+\.html)#s-([^"]+)"/);
  const tgt = to && existsSync(`${ROOT}/chapters/${to[1]}`) ? rd(`chapters/${to[1]}`) : "";
  if (!to || !tgt.includes(`<section class="bd-sec" id="s-${to[2]}"`) || to[2] !== m[2]) bookBad++;
}
ok(books > 0 && bookBad === 0, `旧笔记本跳转页 ${books} 个，目标合订本/小节不存在 = ${bookBad}`);
const NT = JSON.parse(rd("data/notes.json"));
const allImg = new Set(Object.entries(NT).flatMap(([k, v]) => v.flatMap((f) => f.pages.map((p) => `ch${String(k).padStart(2, "0")}/${p}`))));
const lost = [...allImg].filter((x) => !seenImg.has(x));
ok(lost.length === 0, `原稿页没进任何笔记本 = ${lost.length}`);

/* 5. 单题页不该再套 permalink */
console.log("\n[5] q/*.html");
const one = rd("q/2025-peimin-q13.html");
ok(!/class="perm"/.test(one), "/q/ 页无 .perm（避免自指）");
ok(/data-mk-url="\.\.\/papers\/2025-peimin\.html#q13"/.test(one), "错题本 data-mk-url 仍为 ../papers/#id");
ok(/<link rel="canonical" href="https:\/\/uecmath\.geeweng-tan\.workers\.dev\/q\/2025-peimin-q13\.html">/.test(one), "canonical 正确");
ok(/data-qid="2025-peimin-q13"/.test(one), "article 带 data-qid");

/* 6. CSS 分组文件 */
console.log("\n[6] assets/base.*.css");
// 期望值不再手抄，直接取 build.mjs 里 G_* 的冻结值，免得改了 CSS 这份检查先失效。
const bsrc = rd("build.mjs");
const want = [...bsrc.matchAll(/cssGroup\(`[^`]*`,\s*(\d+),\s*"([0-9a-f]{8})"[^)]*\)/g)].map((m) => ({
  file: `base.${m[2]}.css`,
  bytes: Number(m[1]),
  hash: m[2],
}));
ok(want.length === 4, `build.mjs 里读到 ${want.length} 组冻结值`);
const css = readdirSync(`${ROOT}/assets`).filter((x) => /^base\..*\.css$/.test(x));
ok(css.length === 4 && want.every((w) => css.includes(w.file)), `四份 = ${css.join(", ")}`);
for (const w of want) {
  if (!css.includes(w.file)) continue;
  const buf = readFileSync(`${ROOT}/assets/${w.file}`);
  const h = createHash("sha256").update(buf).digest("hex").slice(0, 8);
  ok(buf.length === w.bytes && w.file.includes(h), `${w.file} ${buf.length} B ✓ hash ${h}`);
}

/* 7. 页面里没有残留旧 hash */
console.log("\n[7] 全站引用");
const OLD = ["0088c0dd", "667ed58c", "07f0833d", "9bbf3d47"];
let stale = 0;
const scanDirs = ["", "chapters", "papers", "q"];
for (const d of scanDirs) {
  const dir = d ? `${ROOT}/${d}` : ROOT;
  for (const f of readdirSync(dir).filter((x) => x.endsWith(".html"))) {
    const h = rd(`${d ? d + "/" : ""}${f}`);
    for (const o of OLD) if (h.includes(o)) stale++;
  }
}
ok(stale === 0, `残留旧 hash 引用 = ${stale}`);

console.log(fail.length ? `\nFAIL ${fail.length} 项\n` + fail.map((f) => " - " + f).join("\n") : "\nPASS · 全部通过\n");
if (fail.length) process.exit(1);
