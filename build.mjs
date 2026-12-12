// 站点构建：data/papers.json + data/questions-*.json → index.html + papers/*.html
// 用法: node build.mjs
import katex from "katex";
import { readFileSync, writeFileSync, mkdirSync, existsSync, writeFileSync as wf } from "node:fs";
import { join } from "node:path";

const ROOT = new URL(".", import.meta.url).pathname.replace(/^\//, "").replace(/%20/g, " ");
const read = (p) => JSON.parse(readFileSync(join(ROOT, p), "utf8"));

const papers = read("data/papers.json")
  .slice()
  .sort((a, b) => b.year - a.year || a.school.localeCompare(b.school, "zh") || a.slug.localeCompare(b.slug));
import { readdirSync } from "node:fs";
const qfiles = readdirSync(join(ROOT, "data"))
  .filter((f) => /^questions-.*\.json$/.test(f))
  .map((f) => "data/" + f);
const qmap = new Map();
for (const f of qfiles) {
  const d = read(f);
  qmap.set(d.paper, d);
}

const CONJ = `<span class="conj" data-zh="或" data-en="or">或</span>`;

/* 行内 $...$ 与独立 $$...$$ 渲染；@@ 是选项连接词占位，避免与公式里的 C 冲突 */
const tex = (s, display = false) =>
  katex.renderToString(s, { displayMode: display, throwOnError: false, strict: false, output: "html" });

const renderText = (s) =>
  String(s)
    .replace(/@@\s*或\s*/g, "@@")                 // 源里 @@ 后还留着「或」时去掉，避免重复
    .split("@@")
    .join("\u0000")                                  // 保护连接词
    .replace(/\$\$([\s\S]+?)\$\$/g, (_, m) => tex(m, true))
    .replace(/\$([^$]+?)\$/g, (_, m) => tex(m))
    .split("\u0000").join(CONJ);

const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

/* 提示/另解：中英各一段，按 data-lang 切换；只给中文时两边都显示中文 */
const biText = (zh, en) =>
  en && en !== zh
    ? `<span data-lang="zh">${renderText(zh)}</span><span data-lang="en">${renderText(en)}</span>`
    : renderText(zh);
const altTitle = (alt, lang) =>
  typeof alt === "string" ? "" : " · " + (lang === "zh" ? alt.title || "" : alt.titleEn || alt.title || "");
const altBody = (alt, lang) =>
  typeof alt === "string" ? alt : (lang === "zh" ? alt.body : alt.bodyEn || alt.body) || "";

/* 显示用文件名：「试卷一+二」统一改成「试卷一和试卷二」 */
const prettyFile = (s) =>
  String(s).replace(/试卷一\+二\+答案/g, "试卷一和试卷二（答案）").replace(/试卷一\+二/g, "试卷一和试卷二");

const CSS = `
:root{
  --paper:#FAF8F3; --card:#fff; --ink:#1F2A26; --body:#3C4742; --muted:#7C877F;
  --line:rgba(31,42,38,.13); --accent:#D97757; --accent-soft:#F6DED4;
  --ok:#2F7A55; --ok-soft:#E9F3ED; --warn:#A9642A; --warn-soft:#F8EEDF;
  --sans:"Inter","Noto Sans SC","Microsoft YaHei UI","Microsoft YaHei",system-ui,sans-serif;
  --serif:"Noto Serif SC","Songti SC","SimSun",Georgia,serif;
  --mono:"JetBrains Mono","Cascadia Code",Consolas,monospace;
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--body);font-family:var(--sans);font-size:16px;line-height:1.8;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{max-width:1000px;margin:0 auto;padding:0 26px}
.topbar{position:sticky;top:0;z-index:20;background:rgba(250,248,243,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.topbar .wrap{display:flex;align-items:center;justify-content:space-between;height:58px}
.brand{display:flex;align-items:center;gap:9px;font-weight:600;color:var(--ink)}
.brand i{width:22px;height:22px;border-radius:7px;background:var(--ink);color:var(--paper);display:grid;place-items:center;font:700 11px var(--mono);font-style:normal}
.brand small{font-weight:400;color:var(--muted);font-size:12.5px;margin-left:4px}
.nav{display:flex;gap:20px;font-size:13.5px;color:var(--muted)}
.nav a:hover{color:var(--ink)}
.lang{display:flex;gap:4px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:3px}
.lang button{border:0;background:transparent;font:500 12.5px var(--sans);color:var(--muted);padding:5px 12px;border-radius:999px;cursor:pointer}
.lang button[aria-pressed="true"]{background:var(--ink);color:#fff}

.hero{padding:46px 0 26px}
.kicker{font-family:var(--mono);font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.hero h1{font-family:var(--serif);font-size:32px;color:var(--ink);margin:12px 0 12px;letter-spacing:-.01em;line-height:1.3}
.hero p{margin:0;color:var(--body);max-width:46em;font-size:15.5px}
.stats{display:flex;gap:28px;margin-top:24px;flex-wrap:wrap}
.stat b{display:block;font-family:var(--serif);font-size:24px;color:var(--ink);line-height:1.2}
.stat span{font-size:12px;color:var(--muted);font-family:var(--mono)}

.filters{display:flex;gap:8px;flex-wrap:wrap;padding:14px 0 18px;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:26px;max-width:100%}
.filters .grp{display:flex;gap:6px;align-items:center;margin-right:14px;flex-wrap:wrap;min-width:0;max-width:100%}
.filters .lbl{font-size:11.5px;color:var(--muted);font-family:var(--mono);letter-spacing:.06em}
.fbtn{border:1px solid var(--line);background:#fff;border-radius:999px;padding:4px 13px;font-size:13px;color:var(--body);cursor:pointer;font-family:var(--sans)}
.fbtn[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}

.plist{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;padding:24px 0 10px}
.pcard{background:var(--card);border:1px solid var(--line);border-radius:13px;padding:17px 18px;display:flex;flex-direction:column;gap:9px;transition:border-color .16s,transform .16s}
.pcard:hover{border-color:rgba(31,42,38,.34);transform:translateY(-2px)}
.pcard .row1{display:flex;align-items:center;gap:8px;font-size:11.5px;color:var(--muted);font-family:var(--mono)}
.pcard h3{margin:0;font-size:16px;color:var(--ink);font-family:var(--serif);font-weight:600;line-height:1.4}
.pcard .row2{display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:12.5px;color:var(--muted)}
.badge{font-size:11.5px;border-radius:999px;padding:1px 9px;border:1px solid var(--line);color:var(--muted);background:var(--paper)}
.badge.ok{color:var(--ok);background:var(--ok-soft);border-color:rgba(47,122,85,.3)}
.badge.wait{color:var(--warn);background:var(--warn-soft);border-color:rgba(169,100,42,.3)}

.crumbs{font-size:12.5px;color:var(--muted);font-family:var(--mono);padding:20px 0 0}
.phead{padding:14px 0 18px;border-bottom:2px solid var(--ink);margin-bottom:22px}
.phead h1{font-family:var(--serif);font-size:26px;color:var(--ink);margin:6px 0 6px}
.phead .m{word-break:break-word;font-size:13px;color:var(--muted);font-family:var(--mono)}

.qcard{background:var(--card);border:1px solid var(--line);border-radius:14px;margin-bottom:16px;overflow:hidden}
.qhead{display:flex;align-items:center;gap:10px;padding:11px 18px;border-bottom:1px solid var(--line);background:#FCFBF8;flex-wrap:wrap}
.qno{font-family:var(--mono);font-size:12.5px;font-weight:700;color:var(--ink);background:var(--paper);border:1px solid var(--line);border-radius:7px;padding:1px 9px}
.chip{font-size:12px;color:var(--accent);background:var(--accent-soft);border-radius:999px;padding:2px 10px}
.qhead .right{margin-left:auto;display:flex;gap:8px;align-items:center}
.qbody{padding:16px 18px 6px}
.stem{margin:0 0 6px;color:var(--ink);font-size:15.5px;line-height:2.1}
.stem.en{font-size:15px;color:var(--body)}
.opts{list-style:none;margin:12px 0 14px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
.opt{display:flex;align-items:center;gap:9px;border:1px solid var(--line);border-radius:9px;padding:7px 12px;font-size:15px;background:#fff}
.opt .mark{font-family:var(--mono);font-size:11.5px;color:var(--muted);width:14px;flex:none}
.opt-body{flex:1;min-width:0;overflow-x:auto}
.opt.is-answer{border-color:rgba(47,122,85,.4);background:var(--ok-soft)}
.opt.is-answer .mark{color:var(--ok)}
.tag-ans{font-size:11px;color:var(--ok);background:#fff;border:1px solid rgba(47,122,85,.35);border-radius:999px;padding:0 7px;flex:none}
.conj{margin:0 .3em;color:var(--muted);font-size:.94em}
.katex-display{overflow-x:auto;overflow-y:hidden;padding:3px 0}
.katex-display>.katex{white-space:normal}
.qmarks{font-family:var(--mono);font-size:11.5px;color:var(--muted);border:1px dashed var(--line);border-radius:999px;padding:1px 8px}

.part{display:flex;gap:10px;align-items:flex-start;margin:2px 0 12px}
.part .plabel{flex:none;min-width:44px;font-family:var(--mono);font-size:13px;color:var(--accent);padding-top:2px}
.part .pbody{flex:1;min-width:0}
.part .pm{flex:none;font-family:var(--mono);font-size:11.5px;color:var(--muted);padding-top:4px}
.part .stem{margin:0 0 2px}

.ftab{border-collapse:collapse;margin:4px 0 16px;font-size:13.5px;width:auto}
.ftab th,.ftab td{border:1px solid var(--line);padding:6px 12px;text-align:center}
.ftab thead th{background:#F5F2EA;color:var(--ink);font-weight:600}
.ftab tbody th{background:#FCFBF8;font-weight:500;color:var(--body);text-align:left}

.sech{font-family:var(--serif);font-size:17px;color:var(--ink);margin:34px 0 6px;padding-bottom:8px;border-bottom:1px solid var(--line)}
.sech:first-of-type{margin-top:20px}

.fold.fig .fico{color:#5A6B60;font-size:10px}
.figbox{text-align:center;padding-top:8px}
.figbox img{max-width:100%;border:1px solid var(--line);border-radius:8px;background:#fff}
.figcap{display:block;font-size:12px;color:var(--muted);margin-top:8px;font-family:var(--mono)}

.fold.sol .fico{color:var(--ink);border-color:var(--line);background:#F2EFE7}
.fold.sol .fold-body{padding:6px 16px 14px 14px}
.srow{display:flex;gap:10px;align-items:flex-start;margin:0 0 8px}
.srow .slabel{flex:none;min-width:58px;font-family:var(--mono);font-size:12px;color:var(--accent);padding-top:3px}
.srow .stext{flex:1;min-width:0}
.srow .stext p{margin:0 0 6px}

.fold{border:1px solid var(--line);border-radius:9px;background:#FCFBF8;margin:0 0 8px}
.fold summary{display:flex;align-items:center;gap:8px;padding:8px 13px;cursor:pointer;list-style:none;font-size:13.5px;color:var(--body)}
.fold summary::-webkit-details-marker{display:none}
.fold .fico{width:18px;height:18px;border-radius:50%;display:grid;place-items:center;font-size:11px;font-family:var(--mono);flex:none;background:var(--paper);border:1px solid var(--line);color:var(--muted)}
.fold .ftitle{flex:1;min-width:0;line-height:1.7}
.fold.alt summary{align-items:flex-start}
.fold.alt .fico{margin-top:4px}
.fold.alt .fchev{margin-top:3px}
.fold .fchev{font-family:var(--mono);color:var(--muted);font-size:11px;flex:none}
.fold .fchev::after{content:"展开"}
.fold[open] .fchev::after{content:"收起"}
body[data-lang="en"] .fold .fchev::after{content:"open"}
body[data-lang="en"] .fold[open] .fchev::after{content:"close"}
.fold[open]{background:#fff;border-color:rgba(31,42,38,.26)}
.fold-body{padding:2px 16px 14px 39px;font-size:14.5px;line-height:2;color:var(--ink)}
.fold.hint .fico{color:var(--accent);border-color:var(--accent-soft);background:var(--accent-soft)}
.fold.alt{border-color:rgba(47,122,85,.28)}
.fold.alt .fico{color:var(--ok);border-color:rgba(47,122,85,.3);background:var(--ok-soft)}
.fold.alt summary{color:var(--ink)}
.fold.alt[open]{border-color:rgba(47,122,85,.45);background:#FBFDFC}

.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;padding:8px 0 20px}
.gallery a{border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff;display:block}
.gallery img{width:100%;display:block}
.gallery span{display:block;font-size:11px;color:var(--muted);text-align:center;padding:4px 0;font-family:var(--mono)}

.note{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 18px;font-size:13.5px;color:var(--muted);margin:18px 0}
footer{padding:40px 0 54px;color:var(--muted);font-size:12.5px;border-top:1px solid var(--line);margin-top:36px}
body[data-lang="zh"] [data-lang="en"]{display:none}
body[data-lang="en"] [data-lang="zh"]{display:none}
@media(max-width:820px){.opts{grid-template-columns:1fr}.hero h1{font-size:24px}}
@media(max-width:640px){
  .wrap{padding:0 16px}
  .topbar .wrap{height:52px;gap:10px}
  .brand small{display:none}
  .brand{gap:7px;font-size:14.5px}
  .nav{gap:13px;font-size:12.5px}
  .lang button{padding:4px 9px;font-size:11.5px}
  .hero{padding:30px 0 18px}
  .hero h1{font-size:22px}
  .stats{gap:18px}
  .stat b{font-size:20px}
  .phead h1{font-size:24px}
  .note{font-size:13.5px}
  .qhead{flex-wrap:wrap;gap:7px}
  .qhead .right{margin-left:0}
  .qmarks{display:none}
  .stem,.part .stem{font-size:15.5px}
  .part{gap:6px}
  .part .plabel{min-width:32px;font-size:12px}
  .part .pm{font-size:11px}
  .fold-body{padding-left:14px;padding-right:12px;font-size:14px}
  .srow{gap:7px}
  .srow .slabel{min-width:46px;font-size:11px}
  .ftab{display:block;overflow-x:auto;font-size:12.5px}
  .ftab th,.ftab td{padding:5px 9px}
  .gallery{grid-template-columns:repeat(auto-fill,minmax(110px,1fr))}
  .plist{grid-template-columns:1fr}
  .filters{flex-direction:column;align-items:stretch;gap:6px}
  .filters .grp{margin-right:0}
  .stats{flex-wrap:wrap;row-gap:14px}
}
@media(max-width:360px){
  .wrap{padding:0 13px}
  .nav{gap:10px;font-size:12px}
  .hero h1{font-size:20px}
  .brand{font-size:14px}
}
`;

const header = (sub, pre = "", subEn = "") => `<div class="topbar"><div class="wrap">
  <a class="brand" href="${pre}index.html"><i>μ</i>uecmath<small${subEn ? ` data-zh="${esc(sub)}" data-en="${esc(subEn)}"` : ""}>${esc(sub)}</small></a>
  <div style="display:flex;align-items:center;gap:18px">
    <nav class="nav"><a href="${pre}index.html" data-zh="题库" data-en="Papers">题库</a><a href="${pre}about.html" data-zh="说明" data-en="About">说明</a></nav>
    <div class="lang"><button type="button" data-set-lang="zh" aria-pressed="false">ZH</button><button type="button" data-set-lang="en" aria-pressed="true">EN</button></div>
  </div>
</div></div>`;

const LANGJS = `<script>
const setLang=(l)=>{document.body.dataset.lang=l;document.documentElement.lang=l==="zh"?"zh-CN":"en";
document.querySelectorAll("[data-set-lang]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.setLang===l)));
document.querySelectorAll("[data-zh][data-en]").forEach(el=>{el.textContent=el.dataset.zh?el.dataset[l]:el.dataset[l];});};
document.querySelectorAll("[data-set-lang]").forEach(b=>b.addEventListener("click",()=>{setLang(b.dataset.setLang);localStorage.setItem("uecmath-lang",b.dataset.setLang);}));
const ql=new URLSearchParams(location.search).get("lang");const saved=localStorage.getItem("uecmath-lang");setLang(ql||saved||"en");
</script>`;

/* ---------- 首页 ---------- */
const levelLabel = (p) => (p.level ? `高级数学 ${p.level}` : "高级数学");
const levelLabelEn = (p) => (p.level ? `Advanced Maths ${p.level}` : "Advanced Maths");
const paperEn = (p) => ({
  毕业考: "Final exam",
  预考: "Mock exam",
  "期末考兼统考预考": "Final exam & mock unified exam",
}[p.paper] || p.paper);
const qCount = (p) => (qmap.get(p.slug)?.questions.length ?? 0);

const card = (p) => `
    <a class="pcard" href="papers/${p.slug}.html" data-year="${p.year}" data-level="${p.level || "AM"}">
      <div class="row1"><span>${p.year}</span><span>·</span><span data-zh="${levelLabel(p)}" data-en="${levelLabelEn(p)}">${levelLabel(p)}</span></div>
      <h3 data-zh="${esc(p.school)}" data-en="${esc(p.schoolEn || p.school)}">${esc(p.school)}</h3>
      <div class="row2">
        <span data-zh="${esc(p.paper)}" data-en="${esc(paperEn(p))}">${esc(p.paper)}</span>
        ${p.isAnswer ? `<span>·</span><span data-zh="含答案" data-en="with answers">含答案</span>` : ""}
        <span>·</span><span data-zh="${p.pages} 页" data-en="${p.pages} pages">${p.pages} 页</span>
        ${qCount(p) ? `<span class="badge ok" data-zh="已录入 ${qCount(p)} 题 · 带提示" data-en="${qCount(p)} questions · with hints">已录入 ${qCount(p)} 题 · 带提示</span>`
                    : `<span class="badge wait" data-zh="题目待录入" data-en="Not catalogued">题目待录入</span>`}
      </div>
    </a>`;

const indexHtml = `<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>uecmath · UEC Advanced Maths past papers</title>
<link rel="stylesheet" href="assets/katex/katex.min.css"><style>${CSS}</style></head>
<body data-lang="en">
${header("题库", "", "Papers")}
<main>
  <div class="wrap hero">
    <span class="kicker" data-zh="UEC 高级数学 · 开源索引" data-en="UEC Advanced Maths · Open index">UEC 高级数学 · 开源索引</span>
    <h1 data-zh="历年试卷，按学校、年份、考点索引" data-en="Past papers, indexed by school, year and topic">历年试卷，按学校、年份、考点索引</h1>
    <p data-zh="收集马来西亚华文独中高级数学的毕业考与预考试卷，逐题重排成可搜索、可统计的文本。题目原文为英文，附中文初译。"
       data-en="A collection of UEC Advanced Maths final and trial papers, re-typeset question by question so they can be searched and counted. Stems stay in the original English, with a Chinese draft translation.">收集马来西亚华文独中高级数学的毕业考与预考试卷，逐题重排成可搜索、可统计的文本。题目原文为英文，附中文初译。</p>
    <div class="stats">
      <div class="stat"><b>${papers.length}</b><span data-zh="份试卷" data-en="papers">份试卷</span></div>
      <div class="stat"><b>${papers.reduce((s, p) => s + p.pages, 0)}</b><span data-zh="页扫描" data-en="pages">页扫描</span></div>
      <div class="stat"><b>${[...qmap.values()].reduce((s, d) => s + d.questions.length, 0)}</b><span data-zh="题已录入" data-en="questions">题已录入</span></div>
      <div class="stat"><b>${new Set(papers.map((p) => p.school)).size}</b><span data-zh="所学校" data-en="schools">所学校</span></div>
    </div>

    <div class="filters">
      <div class="grp"><span class="lbl" data-zh="年份" data-en="Year">年份</span>
        <button class="fbtn" data-filter="year" data-value="all" aria-pressed="true" data-zh="全部" data-en="All">全部</button>
        ${[...new Set(papers.map((p) => p.year))].sort((a, b) => b - a).map((y) => `<button class="fbtn" data-filter="year" data-value="${y}" aria-pressed="false">${y}</button>`).join("")}
      </div>
      <div class="grp"><span class="lbl" data-zh="卷别" data-en="Paper">卷别</span>
        <button class="fbtn" data-filter="level" data-value="all" aria-pressed="true" data-zh="全部" data-en="All">全部</button>
        <button class="fbtn" data-filter="level" data-value="AM" aria-pressed="false" data-zh="高级数学" data-en="Adv. Maths">高级数学</button>
        <button class="fbtn" data-filter="level" data-value="I" aria-pressed="false" data-zh="卷 I" data-en="Paper I">卷 I</button>
        <button class="fbtn" data-filter="level" data-value="II" aria-pressed="false" data-zh="卷 II" data-en="Paper II">卷 II</button>
      </div>
    </div>
  </div>

  <div class="wrap"><div class="plist">${papers.map(card).join("")}</div>
    <div class="note" data-zh="目前只完成一份卷的题目录入（2026 培风），其余 49 份先放扫描页与元数据。题目录入是逐字重排 + 人工核对，一份卷约 20–30 分钟。"
      data-en="Only one paper has been catalogued so far (2026 Pay Fong); the other 49 have scans and metadata. Cataloguing is manual re-typesetting plus checking, about 20–30 minutes a paper.">目前只完成一份卷的题目录入（2026 培风），其余 49 份先放扫描页与元数据。题目录入是逐字重排 + 人工核对，一份卷约 20–30 分钟。</div>
  </div>
</main>
<footer><div class="wrap" data-zh="内容来自各校公开流传的试卷扫描件，仅作学习与索引用途；版权归原校所有。" data-en="Scans of papers circulated among students, for study and indexing only; copyright belongs to the schools.">内容来自各校公开流传的试卷扫描件，仅作学习与索引用途；版权归原校所有。</div></footer>
<script>
document.querySelectorAll(".fbtn").forEach(btn=>{
  btn.addEventListener("click",()=>{
    const f=btn.dataset.filter, v=btn.dataset.value;
    document.querySelectorAll('.fbtn[data-filter="'+f+'"]').forEach(b=>b.setAttribute("aria-pressed",String(b===btn)));
    const sel={};
    document.querySelectorAll(".fbtn").forEach(b=>{if(b.getAttribute("aria-pressed")==="true")sel[b.dataset.filter]=b.dataset.value});
    document.querySelectorAll(".pcard").forEach(c=>{
      const okY=(sel.year||"all")==="all"||c.dataset.year===sel.year;
      const okL=(sel.level||"all")==="all"||c.dataset.level===sel.level;
      c.style.display=(okY&&okL)?"":"none";
    });
  });
});
</script>
${LANGJS}
</body></html>`;

/* ---------- 单份试卷页 ---------- */
/* 选项可写字符串（中英通用）或 {zh,en} 双语对象 */
const optBody = (o) =>
  typeof o === "string"
    ? renderText(o)
    : `<span data-lang="zh">${renderText(o.zh)}</span><span data-lang="en">${renderText(o.en || o.zh)}</span>`;
const qcard = (q, p) => {
  const ans = q.answer;
  const opts = (q.options || []).map((o, i) => `
        <li class="opt${i === ans ? " is-answer" : ""}">
          <span class="mark">${"ABCD"[i]}</span>
          <span class="opt-body">${optBody(o)}</span>
          ${i === ans ? '<span class="tag-ans" data-zh="答案" data-en="Key">答案</span>' : ""}
        </li>`).join("");
  /* 表格单元格可给 {zh,en}，随语言切换；给字符串时照旧 */
  const biCell = (c) => (c && typeof c === "object")
    ? `<span data-lang="zh">${renderText(c.zh)}</span><span data-lang="en">${renderText(c.en || c.zh)}</span>`
    : renderText(c);
  const tableHtml = (t) => `
          <table class="ftab">
            <thead><tr>${t.head.map((h) => `<th>${biCell(h)}</th>`).join("")}</tr></thead>
            <tbody>${t.rows.map((r) => `<tr>${r.map((c, i) => i === 0 ? `<th scope="row">${biCell(c)}</th>` : `<td>${biCell(c)}</td>`).join("")}</tr>`).join("")}</tbody>
          </table>`;
  const parts = (q.parts || []).map((pt) => `
          <div class="part">
            <span class="plabel">${pt.label}</span>
            <div class="pbody">
              <p class="stem" data-lang="en">${renderText(pt.en)}</p>
              <p class="stem" data-lang="zh">${renderText(pt.zh || pt.en)}</p>
              ${pt.table ? tableHtml(pt.table) : ""}
            </div>
            ${pt.marks ? `<span class="pm">(${pt.marks})</span>` : ""}
          </div>`).join("");
  const table = q.table ? tableHtml(q.table) : "";
  const sol = (q.solution || []).map((s) => `
            <div class="srow">
              ${s.label ? `<span class="slabel"${s.labelEn ? ` data-zh="${esc(s.label)}" data-en="${esc(s.labelEn)}"` : ""}>${renderText(s.label)}</span>` : ""}
              <div class="stext">${biText(s.text, s.textEn)}</div>
            </div>`).join("");
  const badge = q.status === "checked"
    ? `<span class="badge ok" data-zh="已算过 · 待复核" data-en="Computed · to verify">已算过 · 待复核</span>`
    : `<span class="badge wait" data-zh="待核对" data-en="Needs review">待核对</span>`;
  return `
      <article class="qcard" id="${q.section ? `q${q.section}-` : "q"}${q.no}">
        <header class="qhead">
          <span class="qno">${q.label ?? q.no}</span>
          <span class="chip" data-zh="${q.topicZh}" data-en="${q.topicEn}">${q.topicZh}</span>
          ${q.marks ? `<span class="qmarks">${q.marks}</span>` : ""}
          <div class="right">
            ${badge}
            <a href="../${p.pagesFiles[q.page - 1]}" target="_blank" rel="noopener" class="badge" data-zh="原页 p.${q.page}" data-en="page ${q.page}">原页 p.${q.page}</a>
          </div>
        </header>
        <div class="qbody">
          ${q.en ? `<p class="stem" data-lang="en">${renderText(q.en)}</p>
          <p class="stem" data-lang="zh">${renderText(q.zh || q.en)}</p>` : ""}
          ${q.issue ? `<p class="issue">${biText(q.issue, q.issueEn)}</p>` : ""}
          ${table}${parts}
          ${q.options ? `<ol class="opts">${opts}</ol>` : ""}
          ${q.figure ? `<details class="fold fig">
            <summary><span class="fico">▣</span><span class="ftitle" data-zh="图 · 展开看题图" data-en="Figure">图 · 展开看题图</span><span class="fchev"></span></summary>
            <div class="fold-body figbox">
              <img src="../assets/papers/${p.slug}/${q.figure.src}" alt="${esc(q.figure.alt || "原卷图形")}" loading="lazy">
              ${q.figure.caption ? `<span class="figcap">${biText(q.figure.caption, q.figure.captionEn)}</span>` : ""}
            </div>
          </details>` : ""}
          ${q.hint ? `<details class="fold hint">
            <summary><span class="fico">?</span><span class="ftitle" data-zh="提示 · 卡住了再看" data-en="Hint · open only if stuck">提示 · 卡住了再看</span><span class="fchev"></span></summary>
            <div class="fold-body">${biText(q.hint, q.hintEn)}</div>
          </details>` : ""}
          ${q.alt ? `<details class="fold alt">
            <summary><span class="fico">↯</span><span class="ftitle" data-zh="另解${altTitle(q.alt, "zh")}" data-en="Alt${esc(altTitle(q.alt, "en"))}">另解${altTitle(q.alt, "zh")}</span><span class="fchev"></span></summary>
            <div class="fold-body">${biText(altBody(q.alt, "zh"), altBody(q.alt, "en"))}</div>
          </details>` : ""}
          ${sol ? `<details class="fold sol">
            <summary><span class="fico">=</span><span class="ftitle" data-zh="参考解 · 对了答案再开" data-en="Worked answer">参考解 · 对了答案再开</span><span class="fchev"></span></summary>
            <div class="fold-body">${sol}</div>
          </details>` : ""}
        </div>
      </article>`;
};

const SECTIONS = {
  p2a: { zh: "试卷二 · A 组（必答，五题全做）", en: "Paper 2 · Section A (compulsory)" },
  p2b: { zh: "试卷二 · B 组（七选四）", en: "Paper 2 · Section B (any four)" },
  p2t: { zh: "试卷二 · 甲组 三角学（选 1–2 题）", en: "Paper 2 · Group A, Trigonometry (choose 1–2)" },
  p2g: { zh: "试卷二 · 乙组 代数（选 1–2 题）", en: "Paper 2 · Group B, Algebra (choose 1–2)" },
  p2c: { zh: "试卷二 · 丙组 解析几何（选 1–2 题）", en: "Paper 2 · Group C, Coordinate geometry (choose 1–2)" },
  p2d: { zh: "试卷二 · 丁组 微积分（选 1–2 题）", en: "Paper 2 · Group D, Calculus (choose 1–2)" },
  p2jia: { zh: "试卷二 · 甲组（必答，五题全做）", en: "Paper 2 · Group A (compulsory, all five)" },
  p2yi: { zh: "试卷二 · 乙组（必答，五题全做）", en: "Paper 2 · Group B (compulsory, all five)" },
  p2bing: { zh: "试卷二 · 丙组（必答，两题全做）", en: "Paper 2 · Group C (compulsory, both)" },
  p2yi4: { zh: "试卷二 · 乙组（七选四，每题十分）", en: "Paper 2 · Group B (any four of seven, 10 marks each)" },
  p2yi7: { zh: "试卷二 · 乙组（七选四，共 40%）", en: "Paper 2 · Group B (any four of seven, 40% in total)" },
  p2: { zh: "试卷二 · 作答题", en: "Paper 2 · Written questions" },
  "": { zh: "试卷一 · 选择题", en: "Paper 1 · Multiple choice" }
};

const withSections = (qs, p) => {
  let out = "";
  let cur = null;
  for (const q of qs) {
    const key = q.section || "";
    if (key !== cur) {
      cur = key;
      const s = SECTIONS[key] || { zh: key, en: key };
      out += `<h2 class="sech" data-zh="${s.zh}" data-en="${s.en}">${s.zh}</h2>`;
    }
    out += qcard(q, p);
  }
  return out;
};

const paperHtml = (p) => {
  const qd = qmap.get(p.slug);
  const gallery = p.pagesFiles.map((f, i) => `
      <a href="../${f}" target="_blank" rel="noopener"><img src="../${f}" alt="第 ${i + 1} 页" loading="lazy"><span>p.${i + 1}</span></a>`).join("");
  return `<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${p.year} ${esc(p.schoolEn || p.school)} · ${levelLabelEn(p)} · uecmath</title>
<link rel="stylesheet" href="../assets/katex/katex.min.css"><style>${CSS}</style></head>
<body data-lang="en">
${header(p.school, "../", p.schoolEn || p.school)}
<main>
  <div class="wrap">
    <div class="crumbs"><a href="../index.html" data-zh="题库" data-en="Papers">题库</a> / ${p.year} / <span data-zh="${esc(p.school)}" data-en="${esc(p.schoolEn || p.school)}">${esc(p.school)}</span></div>
    <div class="phead">
      <span class="kicker">${p.year} · <span data-zh="${levelLabel(p)} · ${esc(p.paper)}" data-en="${levelLabelEn(p)} · ${esc(paperEn(p))}">${levelLabel(p)} · ${esc(p.paper)}</span></span>
      <h1 data-zh="${esc(p.school)}" data-en="${esc(p.schoolEn || p.school)}">${esc(p.school)}</h1>
      <div class="m">${p.pages} <span data-zh="页" data-en="pages">页</span> · <span data-zh="${p.isAnswer ? "含答案" : "试题"}" data-en="${p.isAnswer ? "with answers" : "question paper"}">${p.isAnswer ? "含答案" : "试题"}</span> · <span data-zh="文件" data-en="File">文件</span> <span data-zh="${esc(prettyFile(p.file))}" data-en="${esc(`${p.year} ${p.schoolEn || p.school} ${paperEn(p)} (scan).pdf`)}">${esc(prettyFile(p.file))}</span></div>
    </div>
    ${qd ? `<div class="note"><b data-zh="已录入 ${qd.questions.length} 题" data-en="${qd.questions.length} questions catalogued">已录入 ${qd.questions.length} 题</b>
      <span data-zh="· 每题下方有「提示」，卡住了再看；带绿色标记的题另附「另解」。答案由重排者逐题计算，标「待核对」的还没确认。原卷有学生笔迹，仅作参考。" data-en="· Each question has a collapsible hint; some have an alternative method. Answers computed during re-typesetting; those marked “needs review” are unconfirmed.">· 每题下方有「提示」，卡住了再看；带绿色标记的题另附「另解」。答案由重排者逐题计算，标「待核对」的还没确认。原卷有学生笔迹，仅作参考。</span></div>
      ${withSections(qd.questions, p)}`
    : `<div class="note" data-zh="这份卷还没录入题目，下面是扫描页，可直接点开看。" data-en="This paper has not been catalogued; the scans are below.">这份卷还没录入题目，下面是扫描页，可直接点开看。</div>`}
    <h2 style="font-family:var(--serif);font-size:18px;color:var(--ink);margin:26px 0 4px" data-zh="扫描页" data-en="Scanned pages">扫描页</h2>
    <div class="gallery">${gallery}</div>
  </div>
</main>
<footer><div class="wrap">uecmath · ${p.sha}</div></footer>
<script>
  if (new URLSearchParams(location.search).get("open") === "1")
    document.querySelectorAll("details.fold").forEach((d) => (d.open = true));
  window.addEventListener("load", () => {
    const h = location.hash;
    if (!h) return;
    const t = document.querySelector(h);
    if (t) setTimeout(() => t.scrollIntoView(), 350);
  });
</script>
${LANGJS}
</body></html>`;
};

/* ---------- 说明页 ---------- */
const aboutHtml = `<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>说明 · uecmath</title>
<link rel="stylesheet" href="assets/katex/katex.min.css"><style>${CSS}</style></head>
<body data-lang="en">
${header("说明", "", "About")}
<main><div class="wrap">
  <div class="hero"><span class="kicker">About</span><h1 data-zh="这个站是怎么做的" data-en="How this site is made">这个站是怎么做的</h1></div>
  <div class="note" style="font-size:14.5px;line-height:2">
    <p><b data-zh="一、题目全部重排" data-en="1. Everything is re-typeset">一、题目全部重排</b><br>
    <span data-zh="扫描件没有文字层，无法直接检索。每道题都由人工看原卷录入，公式用 LaTeX 排版，构建时渲染成静态 HTML。" data-en="The scans have no text layer. Every question is typed by hand from the scan; formulas are LaTeX, rendered to static HTML at build time.">扫描件没有文字层，无法直接检索。每道题都由人工看原卷录入，公式用 LaTeX 排版，构建时渲染成静态 HTML。</span></p>
    <p><b data-zh="二、答案是算出来的，不是抄的" data-en="2. Answers are computed, not copied">二、答案是算出来的，不是抄的</b><br>
    <span data-zh="原卷上的笔迹来自学生，可能出错。录入时逐题重算，标注「已算过 · 待复核」；拿不准的标「待核对」，并写明分歧点，不做猜测。" data-en="Marks on the scans are students'. Each answer is recomputed; uncertain ones are flagged with the reason instead of being guessed.">原卷上的笔迹来自学生，可能出错。录入时逐题重算，标注「已算过 · 待复核」；拿不准的标「待核对」，并写明分歧点，不做猜测。</span></p>
    <p><b data-zh="三、提示与另解：先自己想，卡住再开" data-en="3. Hints and alternative methods">三、提示与另解：先自己想，卡住再开</b><br>
    <span data-zh="每题下方有一个折叠的「提示」，只给方向（该用哪个定理、要不要代特值），不给答案，默认收起，避免一眼就被剧透。部分选择题另附「另解」——不按课本那套路走，比如代特值筛选项、求导反推积分、只看不等式端点，专门用来练考场上省时间的思路。" data-en="Each question has a collapsed hint that gives direction only, never the answer. Some have an alternative method — substituting values, differentiating backwards, checking only endpoints — the quick routes worth having in an exam.">每题下方有一个折叠的「提示」，只给方向（该用哪个定理、要不要代特值），不给答案，默认收起，避免一眼就被剧透。部分选择题另附「另解」——不按课本那套路走，比如代特值筛选项、求导反推积分、只看不等式端点，专门用来练考场上省时间的思路。</span></p>
    <p><b data-zh="四、版权" data-en="4. Copyright">四、版权</b><br>
    <span data-zh="试卷版权属于各独中，本站只做索引与学习用途，不售卖。若校方要求下架，会立刻移除。" data-en="Papers belong to the schools. This site indexes them for study only and will remove anything on request.">试卷版权属于各独中，本站只做索引与学习用途，不售卖。若校方要求下架，会立刻移除。</span></p>
  </div>
</div></main>
<footer><div class="wrap">uecmath</div></footer>
${LANGJS}
</body></html>`;

/* ---------- 输出 ---------- */
mkdirSync(join(ROOT, "papers"), { recursive: true });
writeFileSync(join(ROOT, "index.html"), indexHtml, "utf8");
writeFileSync(join(ROOT, "about.html"), aboutHtml, "utf8");
for (const p of papers) writeFileSync(join(ROOT, "papers", `${p.slug}.html`), paperHtml(p), "utf8");

/* 校对用 CSV */
const rows = [["paper", "no", "topic", "answer", "studentMark", "status", "issue"]];
for (const [slug, d] of qmap) {
  for (const q of d.questions) {
    const ansTxt = q.options ? (q.answer === null ? "" : "ABCD"[q.answer]) : "";
    rows.push([slug, q.label || q.no, q.topicZh, ansTxt, q.studentMark == null ? "" : "ABCD"[q.studentMark], q.status, q.issue || ""]);
  }
}
writeFileSync(join(ROOT, "data", "review.csv"), "\ufeff" + rows.map((r) => r.map((c) => `"${String(c).replace(/"/g, '""')}"`).join(",")).join("\n"), "utf8");

/* 只渲染某一组题的预览页：ONLY=p2a,p2b node build.mjs → _preview.html */
if (process.env.ONLY) {
  const keys = process.env.ONLY.split(",").map((s) => s.trim());
  const target = papers.find((p) => p.slug === (process.env.PAPER || "2026-payfong"));
  const d = qmap.get(target.slug);
  const html = paperHtml(target)
    .replace(/<article[\s\S]*?<\/article>/g, "")
    .replace(/<h2 class="sech"[\s\S]*?<\/h2>/g, "");
  const picked = d.questions.filter((q) => keys.includes(q.section || ""));
  const out = html.replace(
    /(<div class="wrap">[\s\S]*?)(<h2[^>]*>扫描页)/,
    (_, head, tail) => head + withSections(picked, target) + tail
  );
  mkdirSync(join(ROOT, "papers"), { recursive: true });
  writeFileSync(join(ROOT, "papers", "_preview.html"), out, "utf8");
  console.log("preview:", picked.length, "questions");
}

console.log(`built: index.html, about.html, ${papers.length} paper pages, ${rows.length - 1} questions`);