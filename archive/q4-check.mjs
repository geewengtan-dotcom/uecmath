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
ok(locs.length === 1526, `url 数 = ${locs.length}`);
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

/* 4. 章节页的题号入口 */
console.log("\n[4] 章节页 chapters/*.html");
let rows = 0, rowsBad = 0, rowsAnchor = 0;
for (const f of readdirSync(`${ROOT}/chapters`).filter((x) => x.endsWith(".html"))) {
  const h = rd(`chapters/${f}`);
  const all = [...h.matchAll(/<a class="qrow" href="([^"]+)"/g)];
  rows += all.length;
  for (const m of all) {
    const u = m[1];
    if (u.includes("#")) rowsAnchor++;
    const p = u.replace(/^\.\.\//, "");
    if (!onDisk.has(p.replace(/^q\//, "")) ) rowsBad++;
  }
}
ok(rows > 1200, `qrow 总数 = ${rows}`);
ok(rowsAnchor === 0, `仍指向 #锚点 的 = ${rowsAnchor}`);
ok(rowsBad === 0, `指向不存在的 q/ 页 = ${rowsBad}`);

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
