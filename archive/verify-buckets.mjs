/* 验收 b：1323 张笔记卡逐节点可达
   遍历 chapters/practice-01..35.html，抓每个 .nqtyped 卡里三个 details 的 data-lz + data-nq，
   断言 api/<lz>.json 里存在该题锚，且对应 kind 字段非空。
   反向核对：每个桶里的 key 是否都被页面用到（防多塞）。
   用法：node archive/verify-buckets.mjs
*/
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const CH = join(ROOT, "chapters");

/* 笔记卡现在按小节存成片段 chapters/d/<章>-<节>.n.html，不再内嵌在练习页里 */
const pages = readdirSync(join(CH, "d")).filter((f) => f.endsWith(".n.html")).sort();

const bucketCache = new Map();
const bucket = (lz) => {
  if (!bucketCache.has(lz)) {
    const p = join(ROOT, "api", lz + ".json");
    bucketCache.set(lz, existsSync(p) ? JSON.parse(readFileSync(p, "utf8")) : null);
  }
  return bucketCache.get(lz);
};

/* 按任意 <article class="qcard... 切卡，只留 nqtyped；卡内 details 全量匹配 */
const CARD = /<article class="qcard([^"]*)"/g;
const RE = /<details class="fold ([a-z]+)"[^>]*?data-lz="([^"]+)"[^>]*?data-nq="([^"]+)"/g;

let cards = 0, nodes = 0, missing = [], empty = [], pagesScanned = 0;
const used = new Set();
const perPage = [];
const badCards = [];

for (const f of pages) {
  const html = readFileSync(join(CH, "d", f), "utf8");
  /* 找出所有 article 起点 */
  const starts = [];
  CARD.lastIndex = 0;
  let m;
  while ((m = CARD.exec(html))) starts.push({ at: m.index, cls: m[1] });
  let pc = 0, pn = 0;
  for (let i = 0; i < starts.length; i++) {
    if (!starts[i].cls.includes("nqtyped")) continue;
    const end = i + 1 < starts.length ? starts[i + 1].at : html.length;
    const chunk = html.slice(starts[i].at, end);
    pc++;
    let d, hit = 0;
    RE.lastIndex = 0;
    while ((d = RE.exec(chunk))) {
      const [, kind, lz, nq] = d;
      hit++; pn++; nodes++;
      used.add(lz + "|" + nq);
      const b = bucket(lz);
      if (!b) { missing.push({ page: f, card: pc, kind, lz, nq, why: "桶文件不存在" }); continue; }
      const piece = b[nq];
      if (piece == null) { missing.push({ page: f, card: pc, kind, lz, nq, why: "桶里没有该题锚" }); continue; }
      if (!piece[kind] || !String(piece[kind]).trim()) empty.push({ page: f, card: pc, kind, lz, nq, why: "kind 字段为空" });
    }
    if (hit !== 3) badCards.push({ page: f, card: pc, details: hit, bytes: chunk.length });
  }
  cards += pc;
  perPage.push({ page: f, cards: pc, details: pn });
  pagesScanned++;
}

/* 反向：桶里有没有页面根本没用到的 key */
const orphan = [];
for (const [lz, b] of bucketCache) {
  if (!b) continue;
  for (const k of Object.keys(b)) if (!used.has(lz + "|" + k)) orphan.push({ lz, key: k });
}

let bucketFiles = 0, bucketKeys = 0;
for (const d of readdirSync(join(ROOT, "api"))) {
  const sub = join(ROOT, "api", d);
  try {
    for (const x of readdirSync(sub)) if (x.endsWith(".json")) {
      bucketFiles++;
      bucketKeys += Object.keys(JSON.parse(readFileSync(join(sub, x), "utf8"))).length;
    }
  } catch {}
}

const summary = {
  pagesScanned, cards, details: nodes, bucketFiles, bucketKeys,
  missingCount: missing.length, emptyCount: empty.length, orphanCount: orphan.length, badCards: badCards.length,
};
console.log(JSON.stringify({ summary }, null, 2));
if (badCards.length) { console.log("\n[badCards]"); badCards.slice(0, 20).forEach((x) => console.log(JSON.stringify(x))); }
if (missing.length) { console.log("\n[missing]"); missing.slice(0, 50).forEach((x) => console.log(JSON.stringify(x))); if (missing.length > 50) console.log(`… 另有 ${missing.length - 50} 条`); }
if (empty.length) { console.log("\n[empty]"); empty.slice(0, 20).forEach((x) => console.log(JSON.stringify(x))); }
if (orphan.length) { console.log("\n[orphan]"); orphan.slice(0, 20).forEach((x) => console.log(JSON.stringify(x))); if (orphan.length > 20) console.log(`… 另有 ${orphan.length - 20} 条`); }
/* 防「空转也通过」：卡数必须等于 data/notes-typed.json 里的已排版笔记题总数 */
const typedTotal = Object.values(JSON.parse(readFileSync(join(ROOT, "data", "notes-typed.json"), "utf8"))).reduce((t, l) => t + l.length, 0);
const countOk = cards === typedTotal && cards > 0;
if (!countOk) console.log(`\n[count] 页面笔记卡 ${cards} ≠ notes-typed ${typedTotal}`);
const pass = countOk && missing.length === 0 && empty.length === 0 && badCards.length === 0;
console.log(`\n[result] ${pass ? "PASS" : "FAIL"} · ${cards} 卡 / ${nodes} 节点 / ${bucketFiles} 桶 / 桶内 ${bucketKeys} 题`);
process.exit(pass ? 0 : 1);
