// 组卷工作区原型：从 35 个章节页的 q-data 汇总题目，生成 data/drill.json 与 drill.html
// 只写 drill 相关文件，不动任何既有页面。
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { applyHead } from "./head-hints.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const CH_DIR = path.join(ROOT, "chapters");

const metas = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "chapters.json"), "utf8"));
const byNo = new Map(metas.map((m) => [m.no, m]));

const key = (q) => `${q.s}|${q.a}|${q.pl || ""}`;
const all = new Map();

for (const m of metas) {
  const file = path.join(CH_DIR, `practice-${m.id}.html`);
  if (!fs.existsSync(file)) { console.log("skip", file); continue; }
  const dir = path.join(CH_DIR, "d");
  const list = fs.readdirSync(dir).filter((f) => f.startsWith(m.id + "-") && f.endsWith(".json"))
    .flatMap((f) => JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")))
    .sort((a, b) => a.i - b.i);
  list.forEach((q) => { delete q.i; delete q.g; });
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
/* 题图尺寸：从 SVG 的 viewBox/width/height 取，写进数据，让 <img> 在下载前就留出高度 */
const dimCache = new Map();
for (const q of items) {
  if (!q.fig || !q.fig.src) continue;
  const key = q.s + "/" + q.fig.src;
  if (!dimCache.has(key)) {
    let d = null;
    try {
      const p = path.join(ROOT, "assets", "papers", q.s, q.fig.src);
      if (fs.existsSync(p)) {
        const head = fs.readFileSync(p, "utf8").slice(0, 2000);
        const wA = head.match(/<svg[^>]*\bwidth="([\d.]+)(?:px)?"/i);
        const hA = head.match(/<svg[^>]*\bheight="([\d.]+)(?:px)?"/i);
        const vb = head.match(/viewBox="([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"/i);
        const w = wA ? Number(wA[1]) : vb ? Number(vb[3]) : 0;
        const h = hA ? Number(hA[1]) : vb ? Number(vb[4]) : 0;
        if (w > 0 && h > 0) d = { w: Math.round(w), h: Math.round(h) };
      }
    } catch {}
    dimCache.set(key, d);
  }
  const d = dimCache.get(key);
  if (d) { q.fig.w = d.w; q.fig.h = d.h; }
}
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

const VER = process.env.DRILL_VER || "20261222e";
const html = `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>组卷练习 · uecmath</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='13' fill='%231f6b4a'/%3E%3Ctext x='32' y='47' font-family='Georgia,serif' font-size='42' font-style='italic' text-anchor='middle' fill='%23f7f2e7'%3E%CE%BC%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..500&family=Hanken+Grotesk:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<script>try{var t=localStorage.getItem("uecmath-theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
<link rel="stylesheet" href="assets/katex/katex.min.css">
<link rel="stylesheet" href="assets/drill.css?v=${VER}">
</head><body data-lang="zh">
<header class="topbar"><div class="wrap">
  <a class="brand" href="index.html"><i>μ</i>uecmath<small data-zh="题库" data-en="Papers">题库</small></a>
  <div class="navwrap">
    <nav class="nav" aria-label="Main">
      <a href="index.html" data-zh="题库" data-en="Papers">题库</a><a href="chapters/index.html" data-zh="章节" data-en="Chapters">章节</a>
      <a class="nav-drill" href="drill.html" aria-current="page" data-zh="组卷" data-en="Drill">组卷</a><a href="chapters/notes.html" data-zh="笔记" data-en="Notes">笔记</a><a href="mistakes.html" data-zh="错题本" data-en="Mistakes">错题本</a><a href="about.html" data-zh="说明" data-en="About">说明</a>
    </nav>
    <button type="button" class="cmdk-btn" id="cmdkBtn" title="Search (Ctrl/⌘ K)" aria-label="Search"><svg class="k-ico" viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3 3"/></svg><span class="k-txt"><span data-lang="zh">搜索</span><span data-lang="en">Search</span></span></button>
    <div class="lang"><button data-lang-btn="zh" aria-pressed="true">ZH</button><button data-lang-btn="en" aria-pressed="false">EN</button></div>
    <div class="theme" role="group" aria-label="Theme · 主题"><button type="button" data-set-theme="light" aria-pressed="false" aria-label="Light · 浅色" title="Light · 浅色"></button><button type="button" data-set-theme="dark" aria-pressed="false" aria-label="Dark · 深色" title="Dark · 深色"></button><button type="button" data-set-theme="system" aria-pressed="true" aria-label="System · 跟随系统" title="System · 跟随系统"></button></div>
    <a class="nav-cta" href="drill.html" aria-current="page" data-zh="组卷" data-en="Drill">组卷</a>
  </div>
</div></header>

<div class="bar"><div class="wrap bar-in">
  <div class="bar-scroll">
  <button class="cfg" id="btnCh" aria-expanded="false"><b><span data-lang="zh">章节</span><span data-lang="en">Chapters</span></b><span id="chSummary">全部 35 章</span><i class="chev" aria-hidden="true">▾</i></button>
  <div class="cfg-group" id="pGroup"><b><span data-lang="zh">卷别</span><span data-lang="en">Paper</span></b><button data-p="all" class="on"><span data-lang="zh">全部</span><span data-lang="en">All</span></button><button data-p="p1"><span data-lang="zh">试卷一</span><span data-lang="en">Paper 1</span></button><button data-p="p2"><span data-lang="zh">试卷二</span><span data-lang="en">Paper 2</span></button></div>
  <div class="cfg-group" id="nGroup"><b><span data-lang="zh">题量</span><span data-lang="en">Questions</span></b><button data-n="10" class="on">10</button><button data-n="20">20</button><button data-n="27">27</button></div>
  <div class="cfg-group" id="dGroup"><b><span data-lang="zh">难度</span><span data-lang="en">Level</span></b><button data-d="all" class="on"><span data-lang="zh">全部</span><span data-lang="en">All</span></button><button data-d="12">L1–2</button><button data-d="3">L3</button><button data-d="45">L4–5</button></div>
  <div class="cfg-group" id="tGroup"><b><span data-lang="zh">限时</span><span data-lang="en">Time</span></b><button data-t="0" class="on"><span data-lang="zh">不限</span><span data-lang="en">No limit</span></button><button data-t="30">30′</button><button data-t="45">45′</button><button data-t="60">60′</button></div>
  </div>
  <button class="btn-run" id="btnRun"><span data-lang="zh">抽题开始</span><span data-lang="en">Start</span> <span>↻</span></button>
</div>
<div class="chpanel" id="chPanel" hidden><div class="wrap">
  <div class="chpanel-hd"><b><span data-lang="zh">选择章节</span><span data-lang="en">Select chapters</span></b><span id="chCount"></span><div class="chacts"><button id="chAll"><span data-lang="zh">全选</span><span data-lang="en">All</span></button><button id="chNone"><span data-lang="zh">清空</span><span data-lang="en">Clear</span></button><button id="chClose"><span data-lang="zh">收起</span><span data-lang="en">Close</span></button></div></div>
  <div class="chgrid" id="chGrid"></div>
</div></div>
</div>

<main class="wrap main">
  <section class="col-q" id="qcol"><p class="empty" id="qEmpty"><span data-lang="zh">选好条件，按「抽题开始」。默认从全站 1401 道试卷题里随机取 10 道。</span><span data-lang="en">Pick your filters, then press Start. By default it draws 10 random questions from all 1401 paper questions.</span></p></section>
  <aside class="col-s" id="sheetCol">
    <div class="sheet" id="sheet">
      <div class="timer" id="timer"><span id="clock">--:--</span><small id="timerNote"><span data-lang="zh">不限时</span><span data-lang="en">No limit</span></small></div>
      <div class="matrix" id="matrix"></div>
      <div class="legend"><i class="lg-ok"></i><span data-lang="zh">对</span><span data-lang="en">Right</span><i class="lg-bad"></i><span data-lang="zh">错</span><span data-lang="en">Wrong</span><i class="lg-done"></i><span data-lang="zh">已答</span><span data-lang="en">Done</span><i class="lg-flag"></i><span data-lang="zh">存疑（角标）</span><span data-lang="en">Flagged (corner)</span><i class="lg-none"></i><span data-lang="zh">未答</span><span data-lang="en">To do</span></div>
      <button class="btn-submit" id="btnSubmit" disabled><span data-lang="zh">交卷并批改</span><span data-lang="en">Hand in &amp; mark</span></button>
      <button class="btn-again" id="btnAgain" hidden><span data-lang="zh">再来一组</span><span data-lang="en">Another set</span></button>
      <p class="sheet-note"><span data-lang="zh">选择题自动批改；主观题按「自评」计数。作答只存在本机浏览器。</span><span data-lang="en">Multiple choice is marked automatically; written answers count by your self-grade. Answers stay in this browser.</span></p>
    </div>
  </aside>
</main>

<script id="ch-list" type="application/json">${JSON.stringify(chList)}</script>
<script src="assets/katex/katex.min.js"></script>
<script src="data/drill.js"></script>
<script src="assets/drill.js?v=${VER}"></script>
<script>(()=>{const b=document.querySelector(".brand"),pre=(b&&b.getAttribute("href")||"").replace(/index\.html$/,"");document.body.dataset.pre=pre;const s=document.createElement("script");s.src=pre+"assets/ux.js?v=6";document.head.appendChild(s);})();</script>
</body></html>`;

fs.writeFileSync(path.join(ROOT, "drill.html"), applyHead(html), "utf8");
console.log("wrote drill.html");