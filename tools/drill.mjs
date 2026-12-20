// 组卷工作区原型：从 35 个章节页的 q-data 汇总题目，生成 data/drill.json 与 drill.html
// 只写 drill 相关文件，不动任何既有页面。
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const CH_DIR = path.join(ROOT, "chapters");

const metas = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "chapters.json"), "utf8"));
const byNo = new Map(metas.map((m) => [m.no, m]));

const key = (q) => `${q.s}|${q.a}|${q.pl || ""}`;
const all = new Map();

for (const m of metas) {
  const file = path.join(CH_DIR, `practice-${m.id}.html`);
  if (!fs.existsSync(file)) { console.log("skip", file); continue; }
  const html = fs.readFileSync(file, "utf8");
  const hit = html.match(/<script id="q-data"[^>]*>([\s\S]*?)<\/script>/);
  if (!hit) { console.log("no q-data", m.id); continue; }
  let list;
  try { list = JSON.parse(hit[1]); } catch (e) { console.log("bad json", m.id); continue; }
  for (const q of list) {
    const k = key(q);
    if (all.has(k)) continue;
    q.ch = m.no;
    q.chz = m.zh;
    q.che = m.en;
    all.set(k, q);
  }
}

const items = [...all.values()];
const byCh = {};
for (const q of items) byCh[q.ch] = (byCh[q.ch] || 0) + 1;
console.log("total questions:", items.length);
console.log("per chapter:", JSON.stringify(byCh));

fs.writeFileSync(path.join(ROOT, "data", "drill.json"), JSON.stringify(items), "utf8");
// 同一份数据再写一份 .js：直接双击 drill.html（file:// 打开）时 fetch 会被拦，用 <script> 加载才稳
fs.writeFileSync(path.join(ROOT, "data", "drill.js"), "window.__DRILL=" + JSON.stringify(items) + ";\n", "utf8");
const size = fs.statSync(path.join(ROOT, "data", "drill.json")).size;
console.log("drill.json", (size / 1048576).toFixed(2), "MB");

const chList = metas.map((m) => ({ no: m.no, id: m.id, zh: m.zh, en: m.en, n: byCh[m.no] || 0 }));

const VER = process.env.DRILL_VER || "20261220a";
const html = `<!DOCTYPE html>
<html lang="zh"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>组卷练习 · uecmath</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='13' fill='%231f6b4a'/%3E%3Ctext x='32' y='47' font-family='Georgia,serif' font-size='42' font-style='italic' text-anchor='middle' fill='%23f7f2e7'%3E%CE%BC%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..500&family=Hanken+Grotesk:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<script>try{var t=localStorage.getItem("uecmath-theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
<link rel="stylesheet" href="assets/katex/katex.min.css">
<link rel="stylesheet" href="assets/drill.css?v=${VER}">
<style>@view-transition{navigation:auto}@media(prefers-reduced-motion:reduce){@view-transition{navigation:none}}</style>
<script type="speculationrules">{"prerender":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/*.{pdf,webp,png,jpg,jpeg,svg,json,js,css}"}}]},"eagerness":"conservative"}],"prefetch":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/*.{pdf,webp,png,jpg,jpeg,svg,json,js,css}"}}]},"eagerness":"conservative"}]}</script>
</head><body data-lang="zh">
<header class="topbar"><div class="wrap">
  <a class="brand" href="index.html"><i>μ</i>uecmath<small data-zh="题库" data-en="Papers">题库</small></a>
  <div class="navwrap">
    <nav class="nav" aria-label="Main">
      <a href="index.html" data-zh="题库" data-en="Papers">题库</a><a href="chapters/index.html" data-zh="章节" data-en="Chapters">章节</a>
      <a class="nav-drill" href="drill.html" aria-current="page" data-zh="组卷" data-en="Drill">组卷</a><a href="chapters/notes.html" data-zh="笔记" data-en="Notes">笔记</a><a href="mistakes.html" data-zh="错题本" data-en="Mistakes">错题本</a><a href="about.html" data-zh="说明" data-en="About">说明</a>
    </nav>
    <button type="button" class="cmdk-btn" id="cmdkBtn" title="Search (⌘K)" aria-label="Search"><span>⌘K</span></button>
    <div class="lang"><button data-lang-btn="zh" aria-pressed="true">ZH</button><button data-lang-btn="en" aria-pressed="false">EN</button></div>
    <div class="theme" role="group" aria-label="Theme · 主题"><button type="button" data-set-theme="light" aria-pressed="false" aria-label="Light · 浅色" title="Light · 浅色"></button><button type="button" data-set-theme="dark" aria-pressed="false" aria-label="Dark · 深色" title="Dark · 深色"></button><button type="button" data-set-theme="system" aria-pressed="true" aria-label="System · 跟随系统" title="System · 跟随系统"></button></div>
    <a class="nav-cta" href="drill.html" aria-current="page" data-zh="组卷" data-en="Drill">组卷</a>
  </div>
</div></header>

<div class="bar"><div class="wrap bar-in">
  <div class="bar-scroll">
  <button class="cfg" id="btnCh" aria-expanded="false"><b>章节</b><span id="chSummary">全部 35 章</span><i class="chev" aria-hidden="true">▾</i></button>
  <div class="cfg-group" id="pGroup"><b>卷别</b><button data-p="all" class="on">全部</button><button data-p="p1">试卷一</button><button data-p="p2">试卷二</button></div>
  <div class="cfg-group" id="nGroup"><b>题量</b><button data-n="10" class="on">10</button><button data-n="20">20</button><button data-n="27">27</button></div>
  <div class="cfg-group" id="dGroup"><b>难度</b><button data-d="all" class="on">全部</button><button data-d="12">L1–2</button><button data-d="3">L3</button><button data-d="45">L4–5</button></div>
  <div class="cfg-group" id="tGroup"><b>限时</b><button data-t="0" class="on">不限</button><button data-t="30">30′</button><button data-t="45">45′</button><button data-t="60">60′</button></div>
  </div>
  <button class="btn-run" id="btnRun">抽题开始 <span>↻</span></button>
</div>
<div class="chpanel" id="chPanel" hidden><div class="wrap">
  <div class="chpanel-hd"><b>选择章节</b><span id="chCount"></span><button id="chAll">全选</button><button id="chNone">清空</button><button id="chClose">收起</button></div>
  <div class="chgrid" id="chGrid"></div>
</div></div>
</div>

<main class="wrap main">
  <section class="col-q" id="qcol"><p class="empty" id="qEmpty">选好条件，按「抽题开始」。默认从全站 1401 道试卷题里随机取 10 道。</p></section>
  <aside class="col-s" id="sheetCol">
    <div class="sheet" id="sheet">
      <div class="timer" id="timer"><span id="clock">--:--</span><small id="timerNote">不限时</small></div>
      <div class="matrix" id="matrix"></div>
      <div class="legend"><i class="lg-done"></i>已答<i class="lg-flag"></i>存疑<i class="lg-none"></i>未答</div>
      <button class="btn-submit" id="btnSubmit" disabled>交卷并批改</button>
      <button class="btn-again" id="btnAgain" hidden>再来一组</button>
      <p class="sheet-note">选择题自动批改；主观题按「自评」计数。作答只存在本机浏览器。</p>
    </div>
  </aside>
</main>

<script id="ch-list" type="application/json">${JSON.stringify(chList)}</script>
<script src="assets/katex/katex.min.js"></script>
<script src="data/drill.js"></script>
<script src="assets/drill.js?v=${VER}"></script>
<script>(()=>{const b=document.querySelector(".brand"),pre=(b&&b.getAttribute("href")||"").replace(/index\.html$/,"");document.body.dataset.pre=pre;const s=document.createElement("script");s.src=pre+"assets/ux.js?v=4";document.head.appendChild(s);})();</script>
</body></html>`;

fs.writeFileSync(path.join(ROOT, "drill.html"), html, "utf8");
console.log("wrote drill.html");