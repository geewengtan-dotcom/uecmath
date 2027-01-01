/* check-figinline.mjs —— 内联题图的静态闸门（CI 里跟着 build 跑）
   1) 源 SVG 的 <style> 里不能有 @media / @keyframes / @font-face / @import / @supports
      —— 正则作用域化只认普通选择器，遇到 at-rule 会静默漏掉
   2) 构建产物里，内联图的 <style> 块内每条选择器都必须带 #fN 前缀（没有裸选择器漏出）
   3) 同页 #fN 唯一，且 style 引用的 id 都真实存在；每条内联 <svg> 都有 role + aria-label
   用法: node tools/check-figinline.mjs */
import fs from "node:fs";
import path from "node:path";

let bad = 0;
const say = (ok, msg) => { if (!ok) bad++; console.log(`${ok ? "OK  " : "FAIL"}  ${msg}`); };

/* ---- 1) 源文件 ---- */
const srcDir = "assets/papers";
const svgs = [];
(function walk(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name.endsWith(".svg")) svgs.push(p);
  }
})(srcDir);

const AT = /@(media|keyframes|-webkit-keyframes|font-face|import|supports|page|layer)\b/;
let styled = 0, atHit = [];
for (const f of svgs) {
  const s = fs.readFileSync(f, "utf8");
  const m = s.match(/<style\b[^>]*>([\s\S]*?)<\/style>/i);
  if (!m) continue;
  styled++;
  if (AT.test(m[1])) atHit.push(f.replace(/\\/g, "/"));
}
say(atHit.length === 0, `源 SVG 的 <style> 块无 at-rule（带 style 的 ${styled} 个）${atHit.length ? " → " + atHit.join(", ") : ""}`);

/* ---- 2)+3) 构建产物 ---- */
const qDir = "q";
const qs = fs.readdirSync(qDir).filter((f) => f.endsWith(".html"));
let pages = 0, figs = 0, nakedSel = [], dupId = [], missRef = [], noAria = [];
for (const qf of qs) {
  const c = fs.readFileSync(path.join(qDir, qf), "utf8");
  if (!c.includes('class="figsvg"')) continue;
  pages++;
  const ids = [...c.matchAll(/<svg\b[^>]*\bid="(f\d+)"/g)].map((m) => m[1]);
  figs += ids.length;
  if (new Set(ids).size !== ids.length) dupId.push(qf);
  for (const id of new Set(ids)) {
    const blocks = [...c.matchAll(/<style>([\s\S]*?)<\/style>/g)].map((m) => m[1]).filter((x) => x.includes("#" + id));
    for (const b of blocks) {
      for (const m of b.matchAll(/([^{}]+)\{/g)) {
        for (const sel of m[1].split(",").map((x) => x.trim()).filter(Boolean)) {
          if (!sel.startsWith("#" + id)) nakedSel.push(`${qf}: ${sel}`);
        }
      }
    }
  }
  // style 里引用的 #fN 必须在页面里存在
  for (const m of c.matchAll(/#(f\d+) (?:\.|\w)/g)) {
    if (!ids.includes(m[1])) missRef.push(`${qf}: #${m[1]}`);
  }
  for (const m of c.matchAll(/<svg\b[^>]*>/g)) {
    if (!/class="k-ico"/.test(m[0]) && m[0].includes('id="f') && !(m[0].includes('role="img"') && m[0].includes('aria-label="')))
      noAria.push(qf);
  }
}
say(nakedSel.length === 0, `内联 <style> 无裸选择器（${figs} 张图 / ${pages} 页）${nakedSel.length ? " → " + nakedSel.slice(0, 5).join(" ; ") : ""}`);
say(dupId.length === 0, `同页 #fN 唯一${dupId.length ? " → " + dupId.join(", ") : ""}`);
say(missRef.length === 0, `style 引用的 id 都存在${missRef.length ? " → " + missRef.slice(0, 5).join(", ") : ""}`);
say(noAria.length === 0, `内联 <svg> 都有 role+aria-label${noAria.length ? " → " + noAria.slice(0, 5).join(", ") : ""}`);

console.log(`\n${bad === 0 ? "PASS" : "FAIL(" + bad + ")"} · 扫描 ${svgs.length} 个源 SVG / ${qs.length} 个单题页 / 内联 ${figs} 张图（${pages} 页）`);
if (figs === 0) console.log("WARN  产物里没有内联图：要么灰度开关被关（合法回滚），要么 INLINE_FIG 路线断了，请确认是哪一种");
process.exit(bad === 0 ? 0 : 1);
