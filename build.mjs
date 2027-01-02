// 站点构建：data/papers.json + data/questions-*.json → index.html + papers/*.html
// 用法: node build.mjs
import katex from "katex";
import { createHash } from "node:crypto";
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync, rmSync, openSync, readSync, closeSync } from "node:fs";
import { gzipSync } from "node:zlib";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { applyHead } from "./tools/head-hints.mjs";
import { figZh, figEn, hasCaption } from "./tools/figcap.mjs";

const ROOT = fileURLToPath(new URL(".", import.meta.url));
const read = (p) => JSON.parse(readFileSync(join(ROOT, p), "utf8"));

/* WebP 头解析：给笔记页 <img> 输出真实 width/height。
   卷轴模式是懒加载，没有占位高度时深链会跳错页（浏览器只能按已加载的图估位），所以要真尺寸。
   只读前 64 字节；解析不了就返回 null，模板里不写属性，退化为无占位。 */
const _webpDims = new Map();
const webpSize = (p) => {
  if (_webpDims.has(p)) return _webpDims.get(p);
  let out = null, fd;
  try {
    fd = openSync(join(ROOT, p), "r");
    const b = Buffer.alloc(64);
    if (readSync(fd, b, 0, 64, 0) >= 30 && b.toString("ascii", 0, 4) === "RIFF" && b.toString("ascii", 8, 12) === "WEBP") {
      const ck = b.toString("ascii", 12, 16);
      if (ck === "VP8X") out = { w: 1 + b.readUIntLE(24, 3), h: 1 + b.readUIntLE(27, 3) };
      else if (ck === "VP8 ") out = { w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff };
      else if (ck === "VP8L") { const v = b.readUInt32LE(21); out = { w: (v & 0x3fff) + 1, h: ((v >> 14) & 0x3fff) + 1 }; }
    }
  } catch { /* 文件缺失就退化为无占位 */ } finally { if (fd !== undefined) try { closeSync(fd); } catch { /* 忽略 */ } }
  _webpDims.set(p, out);
  return out;
};

/* 题图尺寸：从 SVG 的 width/height 或 viewBox 取，写进 <img width height>，
   让浏览器在图片到达前就按比例留出高度（消掉 CLS）。读不到就返回 null，不猜。 */
/* ---------- 题图内联（S0 灰度） ----------
   把 <img src="…svg"> 换成页面里的 <svg>。理由不只是深色底：
   <img> 引的 SVG 是一个独立文档，既拿不到页面的 CSS 变量（currentColor / --sheet），
   也拿不到页面的 @font-face —— 图里 773 处 KaTeX_Math 现在其实在走回退字体。
   净化只做三件事，颜色全部交给 assets/fig.css 的属性选择器覆盖，129 个源文件一个都不改。 */
const INLINE_SEQ = { n: 0 };
/* 题图资源版本号：<img> 引的 SVG 与 fig.css 都走 /assets/* 7 天长缓存，
   改了源图 viewBox 或 fig.css 必须提这个号，否则老访客 7 天内还是旧图。
   内联页不受影响（SVG 在 HTML 里），但未内联的位图 / 卷子页 / 回下岗仍靠它破缓存。 */
const FIG_VER = 4;
/* <style> 块里的颜色是"真 CSS"，优先级高于 fig.css 的属性选择器，所以必须在这一层就换掉，
   否则 j1 那种 text{fill:#111} / .cv{stroke:#222} 在深色下仍是深色线压在深底上。 */
const FIG_PAINT = {
  "#111": "currentColor", "#1a1a1a": "currentColor", "#222": "currentColor", "#333": "currentColor", "#444": "currentColor",
  "#555": "currentColor", "#666": "currentColor", "#777": "currentColor", "#888": "currentColor", "#999": "currentColor",
  "#9aa6ae": "currentColor", "#8a97a6": "currentColor", "#9aa6b2": "currentColor",
  "#fff": "var(--sheet)", "#ffffff": "var(--sheet)",
  "#c9d6e3": "var(--fig-tint)", "#c9d8ec": "var(--fig-tint)", "#d9e2ef": "var(--fig-tint)", "#dbe4f0": "var(--fig-tint)",
  "#cfe0f5": "var(--fig-tint)", "#dbe7f6": "var(--fig-tint)", "#8fa8c8": "var(--fig-tint)", "#a8bfdd": "var(--fig-tint)",
  "#1f6fb2": "var(--fig-accent)", "#2b5d8c": "var(--fig-accent)", "#1f6feb": "var(--fig-accent)",
  "#c0392b": "var(--fig-warn)",
};
const inlineFig = (slug, src, alt) => {
  let s;
  try { s = readFileSync(join(ROOT, "assets", "papers", slug, src), "utf8"); } catch { return ""; }
  s = s.replace(/<\?xml[\s\S]*?\?>/gi, "").replace(/<!DOCTYPE[\s\S]*?>/gi, "")
       .replace(/<!--[\s\S]*?-->/g, "").trim();
  const fid = "f" + (++INLINE_SEQ.n);
  /* 1) <style> 在 HTML 文档里是全局作用域的：j1 那种 text{fill:#111} 内联后会染掉整页正文，
        所以把块内每条选择器都限定到本图 #fN 下；颜色同时换成主题变量。 */
  s = s.replace(/<style\b[^>]*>([\s\S]*?)<\/style>/gi, (_m, css) => {
    const scoped = css.replace(/([^{}]+)\{([^{}]*)\}/g, (_x, group, body) => {
      const sels = group.split(",").map((x) => x.trim()).filter(Boolean).map((x) => `#${fid} ${x}`);
      const paint = body.replace(/\b(fill|stroke)\s*:\s*(#[0-9a-fA-F]{3,6})/g,
        (mm, prop, hex) => {
        const to = FIG_PAINT[hex.toLowerCase()];
        if (!to) return `${prop}:${hex}`;
        if (to === "var(--sheet)") return `${prop}:${to}`;
        /* 浅色下不定义这些变量，落回原色；只有深色（fig.css）才给值 */
        const v = to === "currentColor" ? "--fig-ink" : to.slice(4, -1);
        return `${prop}:var(${v}, ${hex})`;
      });
      return `${sels.join(",")}{${paint.replace(/\s+/g, " ").trim()}}`;
    });
    return `<style>${scoped}</style>`;
  });
  /* KaTeX_Math 的数字是旧式字形（20、5x−20 会高低不齐），且 <img> 时代从没真正用上它。
     内联后去掉，保持线上一直以来的字形（Times 系），标签位置也不偏移。 */
  s = s.replace(/(['"]?)KaTeX_Math\1\s*,\s*/g, "");
  /* 2) 根标签：补 id（上面 scoped 要用）与无障碍属性（<img> 原来的 alt 不能丢） */
  const aria = esc(alt || "原卷图形").replace(/"/g, "&quot;");
  s = s.replace(/<svg\b([^>]*?)\s*>/i, (_m, attrs) => {
    const a = attrs.replace(/\s(?:id|role|aria-label)="[^"]*"/gi, "");
    return `<svg${a} id="${fid}" role="img" aria-label="${aria}">`;
  });
  /* 容器可聚焦、可点击，所以要有 button 语义，否则读屏只说「图片」不知道能放大 */
  return `<span class="figsvg" tabindex="0" role="button" aria-label="放大题图">${s}</span>`;
};

const FIGDIMS = new Map();
const figDims = (slug, src) => {
  if (!slug || !src) return null;
  const key = slug + "/" + src;
  if (FIGDIMS.has(key)) return FIGDIMS.get(key);
  let out = null;
  try {
    const p = join(ROOT, "assets", "papers", slug, src);
    if (existsSync(p)) {
      const head = readFileSync(p, "utf8").slice(0, 2000);
      const wAttr = head.match(/<svg[^>]*\bwidth="([\d.]+)(?:px)?"/i);
      const hAttr = head.match(/<svg[^>]*\bheight="([\d.]+)(?:px)?"/i);
      const vb = head.match(/viewBox="([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"/i);
      const w = wAttr ? Number(wAttr[1]) : vb ? Number(vb[3]) : 0;
      const h = hAttr ? Number(hAttr[1]) : vb ? Number(vb[4]) : 0;
      if (w > 0 && h > 0) out = { w: Math.round(w), h: Math.round(h) };
    }
  } catch {}
  FIGDIMS.set(key, out);
  return out;
};

const papers = read("data/papers.json")
  .slice()
  .sort((a, b) => b.year - a.year || a.school.localeCompare(b.school, "zh") || a.slug.localeCompare(b.slug));
const qfiles = readdirSync(join(ROOT, "data"))
  .filter((f) => /^questions-.*\.json$/.test(f))
  .sort() /* 显式排序：Windows 的 readdir 本来按字母序，Linux 不保证；不排会让题的顺序随机器变 */
  .map((f) => "data/" + f);
const qmap = new Map();
for (const f of qfiles) {
  const d = read(f);
  qmap.set(d.paper, d);
}

/* 章节词表：data/chapters.json 是章节号的唯一权威 */
const CHAPTERS = read("data/chapters.json");
const CH = new Map(CHAPTERS.map((c) => [c.no, c]));
const SEC = new Map();
for (const c of CHAPTERS) for (const s of c.sections) SEC.set(s.no, { ch: c.no, zh: s.zh, en: s.en });

/* 题卡上的章徽标：中英各一套，指向章页 */
const chChip = (no, label) => {
  const c = CH.get(no);
  if (!c) return "";
  return `<a class="chip ch" href="../chapters/${c.id}.html" title="第 ${no} 章">${esc(label || c.zh)}</a>`;
};
const chChipInline = (no) => {
  const c = CH.get(no);
  return c ? `<a class="cchip" href="../chapters/${c.id}.html">${no}</a>` : "";
};

const CONJ = `<span class="conj" data-zh="或" data-en="or">或</span>`;

/* 行内 $...$ 与独立 $$...$$ 渲染；@@ 是选项连接词占位，避免与公式里的 C 冲突 */
const tex = (s, display = false) =>
  katex.renderToString(s, { displayMode: display, throwOnError: false, strict: false, output: "html" });

const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

const renderPlain = (s) =>
  esc(s).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");

const renderText = (s) => {
  if (s == null) return "";
  const src = String(s).replace(/@@\s*或\s*/g, "@@");
  return src
    .split("@@")
    .map((part) => {
      let out = "";
      let last = 0;
      const re = /\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g;
      let m;
      while ((m = re.exec(part))) {
        out += renderPlain(part.slice(last, m.index));
        out += m[1] != null ? tex(m[1], true) : tex(m[2], false);
        last = m.index + m[0].length;
      }
      out += renderPlain(part.slice(last));
      return out;
    })
    .join(CONJ);
};

/* 提示/另解：中英各一段，按 data-lang 切换；只给中文时两边都显示中文 */
const biText = (zh, en) => {
  const z = zh == null ? "" : String(zh);
  return en && en !== z
    ? `<span data-lang="zh">${renderText(z)}</span><span data-lang="en">${renderText(en)}</span>`
    : renderText(z);
};
/* 小标签（解答行首、考点胶囊）：切语言靠 data-zh/data-en 的纯文本；
   若文案里有 $...$ 或 **...**，属性里不能放富文本，改成内部两个 data-lang 片段 */
const biSpan = (cls, zh, en) => {
  const z = zh == null ? "" : String(zh);
  if (!en || en === z) return `<span class="${cls}">${renderText(z)}</span>`;
  if (/\$|\*\*/.test(z) || /\$|\*\*/.test(en))
    return `<span class="${cls}"><span data-lang="zh">${renderText(z)}</span><span data-lang="en">${renderText(en)}</span></span>`;
  return `<span class="${cls}" data-zh="${esc(z)}" data-en="${esc(en)}">${renderText(z)}</span>`;
};
const altTitle = (alt, lang) =>
  typeof alt === "string" ? "" : " · " + (lang === "zh" ? alt.title || "" : alt.titleEn || alt.title || "");
const altBody = (alt, lang) =>
  typeof alt === "string" ? alt : (lang === "zh" ? alt.body : alt.bodyEn || alt.body) || "";

/* 显示用文件名：「试卷一+二」统一改成「试卷一和试卷二」 */
const prettyFile = (s) =>
  String(s).replace(/试卷一\+二\+答案/g, "试卷一和试卷二（答案）").replace(/试卷一\+二/g, "试卷一和试卷二");

const CSS = `
:root{
  --bg:#f4f3ef; --card:#fbf6e9; --sheet:#fffdf5;
  --ink:#241d14; --body:#42382a; --muted:#6b6050; --faint:#7e7260;
  --line:#e2d7c0; --line-strong:#c2b294;
  --border:var(--line); --border-strong:var(--line-strong);
  --accent:#2c4788; --accent-soft:rgba(44,71,136,.08);
  --hi:#ffe483; --ok:#1f7a4a; --ok-soft:rgba(31,122,74,.10); --warn:#8a5426; --warn-soft:rgba(138,84,38,.10);
  --sans:"Hanken Grotesk","Inter","Noto Sans SC","Microsoft YaHei UI","Microsoft YaHei",system-ui,sans-serif;
  --serif:"Newsreader","Noto Serif SC","Songti SC",Georgia,serif;
  --mono:"IBM Plex Mono","JetBrains Mono","Cascadia Code",Consolas,"Segoe UI Symbol","Apple Symbols","Noto Sans Symbols 2",monospace;
  --shadow-hard:2px 2px 0 var(--line-strong);
  --radius:4px;
}
*{box-sizing:border-box}
html{background:var(--bg);overflow-x:hidden;overflow-x:clip;overscroll-behavior-x:none;scroll-padding-top:74px}
body{margin:0;background:var(--bg);color:var(--body);font-family:var(--sans);font-size:16px;line-height:1.75;-webkit-font-smoothing:antialiased;overflow-x:hidden;overflow-x:clip;max-width:100%;
  background-image:linear-gradient(rgba(28,26,23,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(28,26,23,.035) 1px,transparent 1px);
  background-size:24px 24px;background-attachment:fixed}
a{color:inherit;text-decoration:none}
.wrap{max-width:1000px;margin:0 auto;padding:0 26px}
.hero{padding-top:52px;padding-bottom:10px}
.kicker{font-family:var(--mono);font-size:11px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:var(--muted)}
.hero h1{font-family:var(--serif);font-weight:400;font-size:42px;color:var(--ink);margin:14px 0 10px;letter-spacing:-1px;line-height:1.06}
.hero h1 .mk{background:var(--hi);padding:0 .1em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.hero p{margin:0;color:var(--body);max-width:44em;font-size:15px}
::selection{background:var(--hi);color:var(--ink)}
.modes{display:grid;gap:11px;margin:16px 0 0;max-width:860px}
.mode{display:grid;grid-template-columns:1fr auto;gap:16px;align-items:center;padding:18px 20px;background:var(--card);border:1px solid var(--border);border-left:3px solid var(--border-strong);border-radius:4px;box-shadow:2px 2px 0 var(--border);text-decoration:none;color:var(--ink);transition:box-shadow .12s,border-color .12s,transform .12s}
.mode:hover{box-shadow:4px 4px 0 var(--ink);border-left-color:var(--ink);transform:translate(-1px,-1px)}
.mode.primary{border-left-color:var(--accent);background:var(--sheet)}
.mode.primary:hover{border-left-color:var(--accent)}
.mkick{display:inline-block;font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;background:var(--hi);color:var(--ink);padding:1px 5px;margin-bottom:7px}
.mode h2{font-family:var(--serif);font-weight:400;font-size:23px;line-height:1.2;margin:0 0 4px;color:var(--ink)}
.mode p{margin:0;font-size:13.5px;line-height:1.6;color:var(--body)}
.mode .arrow{font-family:var(--mono);font-size:18px;color:var(--faint)}
.mode:hover .arrow{color:var(--ink)}
.mode.off{opacity:.5;border-left-style:dotted}
.homehead{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap;margin-bottom:4px}
.recentbar{margin:18px 0 0;max-width:860px;display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;padding:12px 16px;background:var(--bg);border:1px dashed var(--border-strong);border-radius:4px}
.recentbar[hidden]{display:none}
.recentbar .lbl{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--faint)}
.recentbar .rtitle{font-family:var(--serif);font-size:17px;color:var(--ink);margin:0}
.recentbar .rsub{font-size:12px;color:var(--muted);margin:2px 0 0}
.recentbar .rgo{font-family:var(--mono);font-size:12px;color:var(--accent);text-decoration:none;white-space:nowrap}
.recentbar .rgo:hover{text-decoration:underline}
.cta{display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin:22px 0 0}
.btn-primary{display:inline-flex;align-items:center;gap:8px;background:var(--ink);color:var(--bg);border:1px solid var(--ink);border-radius:6px;padding:11px 20px;font-size:15px;text-decoration:none}
.btn-primary:hover{background:var(--accent);border-color:var(--accent);color:#fff}
.cta-alt{font-size:14px;color:var(--accent);text-decoration:none;border-bottom:1px solid transparent}
.cta-alt:hover{border-bottom-color:var(--accent)}
.statsline{margin:16px 0 0;font-size:12px;color:var(--muted);letter-spacing:.01em}
.howto{margin:22px 0 0;display:flex;gap:10px;flex-wrap:wrap;font-size:13px;color:var(--muted)}
.howto b{font-family:var(--mono);font-weight:400;color:var(--accent);margin-right:4px}
.howto span{display:inline-flex;align-items:center;gap:2px}
.howto span+span::before{content:"·";margin:0 10px 0 0;color:var(--line-strong)}
.badge.flag{color:var(--warn);background:var(--warn-soft,#fbf1e6);border-color:var(--warn-line,#e6cfb4)}
.fold.issue{margin-top:6px}
.fold.issue .fico{color:var(--warn);background:var(--warn-soft,#fbf1e6);border-color:var(--warn-line,#e6cfb4)}
.fold.issue .ftitle{color:var(--warn)}
.fold.issue .fold-body{color:var(--body);font-size:13.5px}
.issue{font-size:13.5px;line-height:1.7;color:var(--body);border-left:2px solid var(--warn-line,#e6cfb4);padding:2px 0 2px 10px;margin:8px 0 0}
.badge.diff{color:var(--ink-2,#4a4740);border-color:var(--line-strong);background:var(--subtle)}
.dlv{color:var(--muted);font-family:var(--mono);font-size:10.5px}
.qflag{font-family:var(--mono);font-size:10.5px;color:var(--warn);border:1px solid var(--warn-line,#e6cfb4);border-radius:999px;padding:1px 6px;margin-left:6px;white-space:nowrap}
.paperfold{border:1px solid var(--line);border-radius:10px;background:var(--surface);margin:40px 0 0;overflow:hidden}
.paperfold>summary{list-style:none;cursor:pointer;padding:18px 20px;margin:0;position:relative}
.paperfold>summary::-webkit-details-marker{display:none}
.paperfold>summary:hover{background:var(--subtle)}
.paperfold>summary::after{content:"▾";position:absolute;right:20px;top:22px;font-size:12px;color:var(--muted);transition:transform .15s}
.paperfold[open]>summary::after{transform:rotate(180deg)}
.paperfold[open]>summary{border-bottom:1px solid var(--line)}
.pfhint{display:block;font-size:12px;color:var(--muted);margin-top:4px}
.paperfold .filters{padding:14px 20px 0}
.paperfold .plist{margin:12px 20px 18px}
.paperfold .note{margin:0 20px 18px}
.modehead{margin:44px 0 14px}
.modehead .mh{font-family:var(--serif);font-weight:400;font-size:24px;margin:7px 0 0;color:var(--ink)}
.tpdone{width:30px;height:24px;padding:0;display:inline-grid;place-items:center;font-family:var(--mono);font-size:12px;line-height:1;cursor:pointer;background:none}
.tpdone::after{content:"✓"}
.tpdone{margin-left:0;opacity:.35;border-style:dashed}
.tpdone.on{opacity:1;border-style:solid}
.homelayout{display:grid;grid-template-columns:minmax(0,1fr) 292px;gap:34px;align-items:start;margin-top:24px}
.homehead{margin-bottom:12px}
.homerecent{position:sticky;top:20px}
.rcard{border:1px solid var(--border);background:var(--card);border-radius:4px;padding:18px 18px 20px;box-shadow:3px 3px 0 var(--border)}
.rcard h3{font-family:var(--serif);font-weight:400;font-size:19px;line-height:1.3;margin:10px 0 4px;color:var(--ink)}
.rcard .rsub{font-size:12.5px;color:var(--muted);margin:0 0 12px}
.rcard .rgo{font-family:var(--mono);font-size:12px;color:var(--accent);text-decoration:none}
.rcard .rgo:hover{text-decoration:underline}
.rcard .rdots{border-top:1px dashed var(--border-strong);margin:12px 0}
@media(max-width:820px){.homelayout{grid-template-columns:1fr}.homerecent{position:static}}
.stats{display:flex;gap:0;margin-top:26px;flex-wrap:wrap;border-top:1px dashed var(--line-strong);padding-top:16px}
.stat{padding:0 26px 0 0;margin-right:26px;border-right:1px solid var(--line)}
.stat:last-child{border-right:0;margin-right:0;padding-right:0}
.stat b{display:block;font-family:var(--serif);font-weight:400;font-size:26px;color:var(--ink);line-height:1.2;letter-spacing:-.02em}
.stat span{font-size:10.5px;color:var(--faint);font-family:var(--mono);letter-spacing:.08em;text-transform:uppercase}

.filters{display:flex;gap:8px;flex-wrap:wrap;padding:16px 0;border-top:1px solid var(--line);margin-top:28px;max-width:100%}
.filters .grp{display:flex;gap:6px;align-items:center;margin-right:14px;flex-wrap:wrap;min-width:0;max-width:100%}
.filters .lbl{font-size:10.5px;color:var(--faint);font-family:var(--mono);letter-spacing:.09em;text-transform:uppercase;margin-right:2px}
.fbtn{border:1px solid var(--line-strong);background:var(--card);border-radius:var(--radius);padding:3px 11px;font-size:13px;color:var(--body);cursor:pointer;font-family:var(--sans)}
.fbtn:hover{background:var(--sheet)}
.fbtn[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}

.plist{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:0;border-top:1px solid var(--line-strong);border-left:1px solid var(--line-strong);margin-top:6px}
.pcard{background:var(--card);border-right:1px solid var(--line-strong);border-bottom:1px solid var(--line-strong);padding:13px 16px;display:flex;flex-direction:column;gap:5px;transition:background .12s}
.pcard:hover{background:var(--sheet)}
.pcard .row1{display:flex;align-items:center;gap:7px;font-size:10.5px;color:var(--faint);font-family:var(--mono);letter-spacing:.06em;text-transform:uppercase}
.pcard h3{margin:0;font-size:17px;color:var(--ink);font-family:var(--serif);font-weight:500;line-height:1.35;letter-spacing:-.01em}
.pcard:hover h3{color:var(--accent)}
.pcard .row2{display:flex;align-items:center;gap:9px;flex-wrap:wrap;font-size:12px;color:var(--muted);font-family:var(--mono)}
.badge{font-size:10.5px;border-radius:2px;padding:1px 6px;border:1px solid var(--line-strong);color:var(--faint);background:transparent;font-family:var(--mono);letter-spacing:.04em}
.badge.ok{color:var(--ok);background:var(--ok-soft);border-color:rgba(30,127,75,.35)}
.badge.wait{color:var(--warn);background:var(--warn-soft);border-color:rgba(140,90,42,.3)}

.crumbs{font-size:11.5px;color:var(--faint);font-family:var(--mono);letter-spacing:.05em;padding:22px 0 0}
.crumbs a:hover{color:var(--accent)}
.phead{background:var(--sheet);border:1px solid var(--line-strong);box-shadow:var(--shadow-hard);border-radius:var(--radius);padding:22px 24px;margin:12px 0 26px}
.phead h1{font-family:var(--serif);font-weight:400;font-size:34px;color:var(--ink);margin:8px 0 6px;letter-spacing:-.8px;line-height:1.1}
.phead .m{word-break:break-word;font-size:12px;color:var(--faint);font-family:var(--mono);letter-spacing:.03em}
.pmeta{display:flex;gap:0;margin-top:16px;padding-top:14px;border-top:1px dashed var(--line-strong);flex-wrap:wrap}
.pmeta div{padding-right:24px;margin-right:24px;border-right:1px solid var(--line)}
.pmeta div:last-child{border-right:0}
.pmeta b{display:block;font-family:var(--serif);font-weight:400;font-size:20px;color:var(--ink);line-height:1.3}
.pmeta span{font-size:10px;color:var(--faint);font-family:var(--mono);letter-spacing:.08em;text-transform:uppercase}

.qcard{background:var(--sheet);border:1px solid var(--line-strong);border-radius:var(--radius);margin-bottom:14px;overflow:hidden}
.qhead{display:flex;align-items:center;gap:9px;padding:11px 16px;border-bottom:1px dashed var(--line);background:var(--sheet);flex-wrap:wrap}
.qno{font-family:var(--serif);font-size:16px;color:var(--ink);background:transparent;border:0;border-radius:0;padding:0;letter-spacing:-.01em}
.chip{font-size:10.5px;color:var(--accent);background:var(--accent-soft);border:1px solid rgba(34,56,181,.18);border-radius:2px;padding:1px 6px;font-family:var(--mono);letter-spacing:.03em}
.qhead .right{margin-left:auto;display:flex;gap:7px;align-items:center}
.qbody{padding:15px 16px 4px}
.stem{margin:0 0 6px;color:var(--ink);font-size:15.5px;line-height:2}
.stem.en{font-size:15px;color:var(--body)}
.opts{list-style:none;margin:12px 0 14px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px}
.opt{display:flex;align-items:center;gap:9px;border:1px solid var(--line);border-radius:2px;padding:6px 11px;font-size:15px;background:var(--card)}
.opt .mark{font-family:var(--mono);font-size:10.5px;color:var(--faint);width:12px;flex:none;text-transform:uppercase}
.opt-body{flex:1;min-width:0;overflow-x:auto}
.opt.is-answer{border-color:rgba(30,127,75,.45)}
.opt.is-answer .mark{color:var(--ok);font-weight:700}
.tag-ans{font-size:10px;line-height:1.5;color:var(--ok);background:var(--sheet);border:1px solid rgba(30,127,75,.4);border-radius:3px;padding:0 5px;flex:none;font-family:var(--mono);white-space:nowrap;align-self:center;letter-spacing:0;text-transform:none}
.conj{margin:0 .3em;color:var(--muted);font-size:.94em}
.katex-display{overflow-x:auto;overflow-y:hidden;padding:3px 0}
.katex-display>.katex{white-space:normal}
.qmarks{font-family:var(--mono);font-size:11px;color:var(--faint);border:0;padding:0;letter-spacing:.02em}

.part{display:flex;gap:10px;align-items:flex-start;margin:2px 0 12px}
.part .plabel{flex:none;min-width:42px;font-family:var(--mono);font-size:12.5px;color:var(--accent);padding-top:3px}
.part .pbody{flex:1;min-width:0}
.part .pm{flex:none;font-family:var(--mono);font-size:11px;color:var(--faint);padding-top:5px}
.part .stem{margin:0 0 2px}

.ftab{border-collapse:collapse;margin:4px 0 16px;font-size:13.5px;width:auto}
.ftab th,.ftab td{border:1px solid var(--line-strong);padding:6px 12px;text-align:center}
.ftab thead th{background:var(--bg);color:var(--ink);font-weight:600;font-family:var(--mono);font-size:11px;letter-spacing:.05em;text-transform:uppercase}
.ftab tbody th{background:var(--card);font-weight:500;color:var(--body);text-align:left}

.sech{font-family:var(--serif);font-weight:400;font-size:22px;color:var(--ink);margin:36px 0 10px;padding-bottom:8px;border-bottom:1px solid var(--line-strong);letter-spacing:-.3px}
.sech:first-of-type{margin-top:20px}

.fold.fig .fico{color:var(--faint);font-size:10px}
.figbox{text-align:center;padding-top:8px}
.figbox img{max-width:100%;border:1px solid var(--line);border-radius:2px;background:var(--sheet)}
.figcap{display:block;font-size:11.5px;color:var(--faint);margin-top:8px;font-family:var(--mono)}

.fold.sol .fico{color:var(--ink);border-color:var(--line-strong);background:var(--bg)}
.fold.sol .fold-body{padding:6px 16px 14px 14px}
.srow{display:flex;gap:10px;align-items:flex-start;margin:0 0 8px}
.srow .slabel{flex:none;min-width:56px;font-family:var(--mono);font-size:11.5px;color:var(--accent);padding-top:4px}
.srow .stext{flex:1;min-width:0}
.srow .stext p{margin:0 0 6px}

.fold{border:1px solid var(--line);border-radius:2px;background:var(--card);margin:0 0 7px}
.fold summary{display:flex;align-items:center;gap:8px;padding:7px 12px;cursor:pointer;list-style:none;font-size:13px;color:var(--muted)}
.fold summary::-webkit-details-marker{display:none}
.fold .fico{width:17px;height:17px;border-radius:50%;display:grid;place-items:center;font-size:10.5px;font-family:var(--mono);flex:none;background:var(--sheet);border:1px solid var(--line-strong);color:var(--faint)}
.fold .ftitle{flex:1;min-width:0;line-height:1.7}
.fold.alt summary{align-items:flex-start}
.fold.alt .fico{margin-top:4px}
.fold.alt .fchev{margin-top:3px}
.fold .fchev{font-family:var(--mono);color:var(--faint);font-size:10.5px;flex:none;letter-spacing:.04em}
.fold .fchev::after{content:"展开"}
.fold[open] .fchev::after{content:"收起"}
body[data-lang="en"] .fold .fchev::after{content:"open"}
body[data-lang="en"] .fold[open] .fchev::after{content:"close"}
.fold[open]{background:var(--sheet);border-color:var(--line-strong)}
.fold-body{padding:2px 16px 14px 39px;font-size:14.5px;line-height:2;color:var(--ink)}
.fold.hint .fico{color:var(--accent);border-color:rgba(34,56,181,.3);background:var(--accent-soft)}
.fold.alt{border-color:rgba(30,127,75,.28)}
.fold.alt .fico{color:var(--ok);border-color:rgba(30,127,75,.35);background:var(--ok-soft)}
.fold.alt summary{color:var(--body)}
.fold.alt[open]{border-color:rgba(30,127,75,.45);background:var(--sheet)}
.fold.alt .ftitle{color:var(--ink)}

.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;padding:8px 0 20px}
.gallery a{border:1px solid var(--line);border-radius:2px;overflow:hidden;background:var(--sheet);display:block}
.gallery img{width:100%;display:block}
.gallery span{display:block;font-size:10.5px;color:var(--faint);text-align:center;padding:4px 0;font-family:var(--mono)}

.note{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--line-strong);border-radius:2px;padding:13px 16px;font-size:13px;color:var(--muted);margin:18px 0}
footer{padding:38px 0 54px;color:var(--faint);font-size:12px;border-top:1px solid var(--line);margin-top:40px;font-family:var(--mono);letter-spacing:.02em}
body[data-lang="zh"] [data-lang="en"]{display:none}
body[data-lang="en"] [data-lang="zh"]{display:none}
@media(max-width:820px){.opts{grid-template-columns:1fr}.hero h1{font-size:32px}}
@media(max-width:640px){
  .wrap{padding:0 16px}
  .hero{padding-top:30px;padding-bottom:6px}
  .hero h1{font-size:27px;letter-spacing:-.6px}
  .stats{gap:0;row-gap:12px}
  .stat{padding-right:16px;margin-right:16px}
  .stat b{font-size:21px}
  .phead{padding:16px 16px}
  .phead h1{font-size:25px}
  .phead .m{font-size:11px}
  .note{font-size:13px}
  .qhead{flex-wrap:wrap;gap:7px}
  .qhead .right{margin-left:0}
  .qmarks{display:none}
  .stem,.part .stem{font-size:15.5px}
  .part{gap:6px}
  .part .plabel{min-width:30px;font-size:11.5px}
  .part .pm{font-size:10.5px}
  .fold-body{padding-left:14px;padding-right:12px;font-size:14px}
  .srow{gap:7px}
  .srow .slabel{min-width:44px;font-size:11px}
  .ftab{display:block;overflow-x:auto;font-size:12.5px}
  .ftab th,.ftab td{padding:5px 9px}
  .gallery{grid-template-columns:repeat(auto-fill,minmax(110px,1fr))}
  .plist{grid-template-columns:1fr}
  .filters{flex-direction:column;align-items:stretch;gap:6px}
  .filters .grp{margin-right:0}
  /* 真值表：右缘渐隐，提示右边还有列（末端只吃右内边距，正文不受伤）。 */
  .ftab{-webkit-mask-image:linear-gradient(to right,#000 0,#000 calc(100% - 24px),rgba(0,0,0,.28) 100%);mask-image:linear-gradient(to right,#000 0,#000 calc(100% - 24px),rgba(0,0,0,.28) 100%)}
}
/* 小问：左栏竖排「(a) / 章号 / 分值」，正文独占右栏。
   原来是四列 flex（标签 / 章号 chip / 正文 / 分值），375 下正文只剩 206px。 */
@media(max-width:720px){
  .qcard .part{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:7px;row-gap:1px;align-items:start}
  .qcard .part>.plabel{grid-column:1;grid-row:1;min-width:0;padding-top:0;font-size:11.5px;line-height:1.35}
  .qcard .part>.cchip{grid-column:1;grid-row:2;justify-self:start;font-size:9.5px;line-height:1.3;padding:0 3px}
  .qcard .part>.pm{grid-column:1;grid-row:3;font-size:10px;line-height:1.35;padding-top:0;color:var(--faint)}
  .qcard .part>.pbody{grid-column:2;grid-row:1/span 3;min-width:0}
}
@media(max-width:360px){
  .wrap{padding:0 13px}
  .hero h1{font-size:22px}
}
`;

const THEME_CSS = `
/* ===== theme v2：简约覆盖层 ===== */
:root{
  color-scheme:light dark;
  --bg:#f4f3ef; --surface:#fff; --subtle:#f2f1ed; --seg-on:#fff;
  --line:#e8e6e0; --line-strong:#d3d0c7;
  --ink:#1b1a17; --body:#3b3934; --muted:#66635b;
  --accent:#2c4788; --ok:#1f7a4a; --warn:#8a5426; --on-accent:#fff;
  --accent-soft:color-mix(in srgb,var(--accent) 8%,transparent);
  --accent-line:color-mix(in srgb,var(--accent) 22%,transparent);
  --ok-soft:color-mix(in srgb,var(--ok) 10%,transparent);
  --ok-line:color-mix(in srgb,var(--ok) 35%,transparent);
  --warn-soft:color-mix(in srgb,var(--warn) 10%,transparent);
  --warn-line:color-mix(in srgb,var(--warn) 30%,transparent);
  --hi:color-mix(in srgb,#ffd84d 55%,transparent);
  --r-sm:6px; --r-md:10px;
  --card:var(--surface); --sheet:var(--surface); --faint:var(--muted);
  --border:var(--line); --border-strong:var(--line-strong);
  --fg:var(--ink); --ink-2:var(--body);
  --shadow-hard:none;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#121214; --surface:#1a1a1d; --subtle:#222226; --seg-on:#34343b;
    --line:#2b2b30; --line-strong:#3d3d44;
    --ink:#f0efec; --body:#d2d0ca; --muted:#a19e96;
    --accent:#9db4ff; --ok:#6fcf97; --warn:#e3a86b; --on-accent:#121214;
    --hi:color-mix(in srgb,#ffd84d 30%,transparent);
  }
}
/* 手动切换：顶栏的 浅色 / 深色 / 跟随系统。跟随系统 = 不写 data-theme，由上面的媒体查询接管；
   深色要单独一份，因为媒体查询管不到「系统是浅色、用户选深色」。 */
:root[data-theme="light"]{color-scheme:light}
:root[data-theme="dark"]{
  color-scheme:dark;
  --bg:#121214; --surface:#1a1a1d; --subtle:#222226; --seg-on:#34343b;
  --line:#2b2b30; --line-strong:#3d3d44;
  --ink:#f0efec; --body:#d2d0ca; --muted:#a19e96;
  --accent:#9db4ff; --ok:#6fcf97; --warn:#e3a86b; --on-accent:#121214;
  --hi:color-mix(in srgb,#ffd84d 30%,transparent);
}
body{background-image:none}
/* ===== topbar v3：白底细边顶栏（对标 100milionseek）=====
   高度固定 56px：assets/drill.css 的 .bar{top:56px} 吸在它下面，改高度要连带改那边。
   图标用 mask 内嵌在这份共享 CSS 里，每页 HTML 不再各带一份 <svg>。 */
.topbar{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--surface) 88%,transparent);backdrop-filter:saturate(180%) blur(16px);-webkit-backdrop-filter:saturate(180%) blur(16px);border-bottom:1px solid var(--line)}
.topbar .wrap{display:flex;align-items:center;justify-content:space-between;height:56px;gap:16px}
.brand{display:flex;align-items:center;gap:9px;flex:none;font-weight:700;font-size:16.5px;letter-spacing:-.02em;color:var(--ink)}
.brand i{width:28px;height:28px;border-radius:8px;background:var(--ink);color:var(--bg);display:grid;place-items:center;font:700 14px var(--mono);font-style:normal}
.brand small{display:none}
.navwrap{display:flex;align-items:center;gap:8px;min-width:0}
.nav{display:flex;align-items:center;gap:2px;margin-right:6px;font-size:14px;color:var(--muted)}
.nav a{padding:6px 11px;border-radius:8px;white-space:nowrap;transition:background .15s ease,color .15s ease}
.nav a:hover{color:var(--ink);background:var(--subtle)}
.nav a[aria-current]{color:var(--ink);background:var(--subtle);font-weight:500}
.nav .nav-drill{display:none}
.topbar .cmdk-btn{height:32px;padding:0 10px;border-radius:8px}
.topbar .cmdk-btn{display:inline-flex;align-items:center;gap:6px;font:500 13px var(--sans,system-ui,sans-serif)}
.cmdk-btn .k-ico{display:block;flex:none}
.lang{display:flex;align-items:center;gap:2px;height:32px;padding:0 3px 0 9px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--muted)}
.lang button{height:24px;min-width:28px;padding:0 6px;border:0;border-radius:6px;background:transparent;font:500 11.5px var(--mono);letter-spacing:.04em;color:var(--muted);cursor:pointer;transition:background .15s ease,color .15s ease}
.lang button:hover{color:var(--ink)}
.lang button[aria-pressed="true"]{background:var(--subtle);color:var(--ink)}
.theme{display:flex;align-items:center;gap:2px;padding:3px;border-radius:999px;background:var(--subtle)}
.theme button{display:grid;place-items:center;width:26px;height:26px;padding:0;border:0;border-radius:50%;background:transparent;color:var(--muted);cursor:pointer;transition:background .15s ease,color .15s ease}
.theme button:hover{color:var(--ink)}
:root[data-theme="light"] .theme [data-set-theme="light"],:root[data-theme="dark"] .theme [data-set-theme="dark"],:root:not([data-theme]) .theme [data-set-theme="system"]{background:var(--seg-on);color:var(--ink);box-shadow:0 0 0 1px var(--line),0 1px 2px rgba(0,0,0,.08)}
.lang::before,.theme button::before{content:"";flex:none;width:14px;height:14px;background:currentColor;-webkit-mask:var(--ic) center/contain no-repeat;mask:var(--ic) center/contain no-repeat}
.lang::before{--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='9'/%3E%3Cpath d='M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18'/%3E%3C/svg%3E");margin-right:3px}
.theme [data-set-theme="light"]{--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='4'/%3E%3Cpath d='M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4'/%3E%3C/svg%3E")}
.theme [data-set-theme="dark"]{--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z'/%3E%3C/svg%3E")}
.theme [data-set-theme="system"]{--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='4' width='18' height='12' rx='2'/%3E%3Cpath d='M8 20h8M12 16v4'/%3E%3C/svg%3E")}
.nav-cta{display:inline-flex;align-items:center;height:34px;padding:0 16px;border-radius:10px;background:var(--ink);color:var(--bg);font:600 13.5px var(--sans);white-space:nowrap;transition:opacity .15s ease,transform .12s ease}
.nav-cta:hover{opacity:.86}
.nav-cta:active{transform:scale(.97)}
/* 窄屏：品牌 / ⌘K / 语言 / 主题 一行，导航独占第二行，整条不吸附（读长解答时不占版面）。
   主按钮「组卷」在窄屏退回导航里的普通链接。
   断点 860：桌面版一行排开需要约 772px 内容宽（≈824 视口），761–823 之间会把黑色主按钮挤出右缘、
   被裁掉一半（768 的 iPad 竖屏正是这一段）。860 留 36px 余量。drill.css 的同名断点必须一致。 */
@media(max-width:860px){
  .topbar{position:static;background:var(--surface);backdrop-filter:none;-webkit-backdrop-filter:none}
  .topbar .wrap{flex-wrap:wrap;height:auto;gap:0 8px}
  .brand{order:1;height:48px}
  .navwrap{display:contents}
  .cmdk-btn{order:2;margin-left:auto}
  .topbar .cmdk-btn{width:32px;padding:0;display:inline-grid;place-items:center;gap:0}
  .cmdk-btn .k-txt{display:none}
  .lang{order:3}
  .theme{order:4}
  .nav{order:5;flex:1 0 100%;width:100%;height:38px;margin:0;justify-content:space-between;border-top:1px solid var(--line);overflow-x:auto;overflow-y:hidden;scrollbar-width:none;font-size:13px}
  .nav::-webkit-scrollbar{display:none}
  .nav a{padding:5px 8px}
  .nav .nav-drill{display:inline-block}
  .nav-cta{display:none}
}
@media(max-width:560px){
  .lang{padding-left:3px}
  .lang::before{display:none}
  .nav{font-size:12.5px}
  .nav a{padding:5px 6px}
}
@media(max-width:360px){
  .topbar .wrap{gap:0 6px}
  .brand{gap:7px;font-size:15px}
  .brand i{width:24px;height:24px;border-radius:7px;font-size:12px}
  .topbar .cmdk-btn{padding:0 7px}
  .lang button{min-width:24px;padding:0 4px}
  .theme button{width:24px;height:24px}
  .nav{font-size:12px}
  .nav a{padding:5px 3px}
}
.hero h1 .mk{background:none;padding:0}
.mkick{background:var(--subtle);color:var(--muted)}
.mode,.rcard,.phead,.qcard,.chcard,.recentbar{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-md);box-shadow:none;transition:border-color .15s ease}
.mode{border-left:1px solid var(--line)}
.mode:hover{box-shadow:none;transform:none;border-color:var(--line-strong)}
.mode.primary{border-color:var(--accent)}
.mode .arrow{color:var(--muted)}
.mode:hover .arrow{color:var(--accent)}
.mode.off{display:none}
.stats,.pmeta{border-top:1px solid var(--line)}
.qhead{border-bottom:1px solid var(--line);background:transparent;display:flex;flex-direction:column;gap:6px;align-items:stretch;padding:12px 16px 10px}
.qhead-top{display:flex;justify-content:space-between;align-items:center;gap:10px}
.qcolophon{font:400 12px/1.5 var(--mono);color:var(--muted);display:flex;flex-wrap:wrap;gap:2px 8px;align-items:center}
.qmarks-inline{font-family:var(--mono);font-size:12px;color:var(--muted);font-style:normal}
.qlink-pg{font:500 11.5px var(--mono);color:var(--accent);text-decoration:none;border-bottom:1px dashed var(--accent-line);padding:1px 0;white-space:nowrap}
.qlink-pg:hover{border-bottom-color:var(--accent)}
.qhead-top{flex-wrap:wrap;row-gap:4px}
.qhead .right{flex-wrap:wrap;justify-content:flex-end;row-gap:4px}
/* 单题页固定链接：¶ 是排版界的传统 permalink 记号，比 🔗 更合纸感 */
.perm{display:inline-grid;place-items:center;width:24px;height:22px;border:1px solid var(--line);border-radius:var(--r-sm);font:500 12px/1 var(--mono);color:var(--muted);text-decoration:none;flex:0 0 auto}
.perm:hover{border-color:var(--accent-line);color:var(--ink);background:var(--accent-soft)}
.dlv-tag{font-weight:500;color:var(--muted)}
.dlv-tag[data-lv="3"]{color:var(--ink)}
.dlv-tag[data-lv="4"],.dlv-tag[data-lv="5"]{color:var(--accent);font-weight:600}
.col-warn{color:var(--warn);font-weight:500}
.qcard.nqtyped,.nqcard{background:color-mix(in srgb,var(--bg) 55%,var(--surface));border:1px solid var(--line);border-left:3px solid var(--warn)}
.npg.is-target{outline:2px solid var(--accent);outline-offset:3px;border-radius:var(--r-sm)}
.npg-jumps{display:inline-flex;flex-wrap:wrap;gap:4px;margin-left:4px}
.npg-qjump{font:500 11px var(--mono);color:var(--accent);text-decoration:none;border:1px solid var(--accent-line);border-radius:4px;padding:1px 5px;background:var(--accent-soft)}
.npg-qjump:hover{border-color:var(--accent)}
.mkbtn{border:1px solid var(--line);background:transparent;color:var(--muted);border-radius:var(--r-sm);padding:2px 8px;font:500 11.5px var(--sans);cursor:pointer;transition:border-color .15s ease,background .15s ease,color .15s ease,transform .12s ease}
.mkbtn:hover{border-color:var(--line-strong);color:var(--ink)}
.mkbtn:active{transform:scale(.97)}
.mkbtn.on{background:var(--warn-soft);border-color:var(--warn-line);color:var(--warn)}
.btn{border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);border-radius:var(--r-sm);padding:7px 14px;font:500 13px var(--sans);cursor:pointer;transition:border-color .15s ease,background .15s ease,transform .12s ease}
.btn:hover{border-color:var(--ink)}
.btn:active{transform:scale(.98)}
.btn.primary{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.cmdk-btn{border:1px solid var(--line);background:var(--surface);color:var(--muted);border-radius:var(--r-sm);padding:3px 8px;font:500 11.5px var(--mono);cursor:pointer;transition:border-color .15s ease,color .15s ease,transform .12s ease}
.cmdk-btn:hover{border-color:var(--line-strong);color:var(--ink)}
.cmdk-btn:active{transform:scale(.97)}
.tpfilters{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:0 0 18px}
.tpfilters .fbtn{font-size:12.5px;min-height:28px;padding:3px 10px}
.tpreset{margin-left:auto;border:1px solid var(--line);background:transparent;color:var(--muted);border-radius:var(--r-sm);padding:3px 10px;font:400 12px var(--sans);cursor:pointer}
.tpreset:hover{border-color:var(--warn-line);color:var(--warn)}
.uec-dlg,.cmdk-dlg{border:1px solid var(--line-strong);border-radius:12px;padding:0;background:var(--surface);color:var(--ink);max-width:520px;width:calc(100vw - 32px);box-shadow:0 18px 48px rgba(0,0,0,.14)}
.uec-dlg::backdrop,.cmdk-dlg::backdrop{background:rgba(18,18,20,.32);backdrop-filter:blur(4px)}
.dlg-box{padding:20px 22px}
.dlg-title{margin:0 0 8px;font-family:var(--serif);font-size:19px;font-weight:500}
.dlg-body{margin:0 0 18px;font-size:14px;color:var(--muted);line-height:1.65}
.dlg-actions{display:flex;justify-content:flex-end;gap:8px}
.dlg-cancel,.dlg-ok{border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);border-radius:var(--r-sm);padding:6px 14px;font:500 13px var(--sans);cursor:pointer}
.dlg-ok{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.dlg-ok.danger{background:var(--warn);border-color:var(--warn);color:#fff}
.cmdk-in-wrap{display:flex;align-items:center;gap:10px;padding:12px 14px;border-bottom:1px solid var(--line)}
.cmdk-ico{font:600 11.5px var(--mono);color:var(--muted);border:1px solid var(--line);border-radius:4px;padding:2px 6px}
.cmdk-input{flex:1;border:0;outline:0;background:transparent;color:var(--ink);font:400 14.5px var(--sans)}
.cmdk-esc{border:1px solid var(--line);background:transparent;color:var(--muted);border-radius:4px;padding:2px 6px;font:500 10.5px var(--mono);cursor:pointer}
.cmdk-list{max-height:340px;overflow:auto;padding:6px}
.cmdk-item{display:flex;align-items:baseline;gap:10px;padding:8px 10px;border-radius:var(--r-sm);color:var(--body);text-decoration:none}
.cmdk-item.on,.cmdk-item:hover{background:var(--subtle);color:var(--ink)}
.cmdk-tag{font:500 10px var(--mono);color:var(--accent);min-width:34px}
.cmdk-main{display:flex;flex-direction:column;min-width:0}
.cmdk-main b{font-weight:500;font-size:13.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cmdk-main small{font:400 11.5px var(--mono);color:var(--muted)}
.cmdk-empty{padding:24px;text-align:center;font-size:13px;color:var(--muted)}
.cmdk-foot{padding:8px 14px;border-top:1px solid var(--line);font:400 11px var(--mono);color:var(--muted)}
.mkcard{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-md);padding:14px 16px;margin-bottom:10px;display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.mkcard-main{min-width:0}
.mkcard-meta{font:400 12px var(--mono);color:var(--muted);margin-bottom:4px}
.mkcard-stem{font-size:14.5px;color:var(--ink);line-height:1.6}
.mkcard-act{display:flex;gap:8px;flex:none;align-items:center}
.note{background:var(--subtle);border:1px solid var(--line);border-left:1px solid var(--line);border-radius:var(--r-sm)}
.plist{display:block;border:1px solid var(--line);border-radius:var(--r-md);overflow:hidden;background:var(--surface)}
.pcard{background:transparent;border:0;border-bottom:1px solid var(--line);border-radius:0;box-shadow:none;padding:12px 16px}
.pcard:last-child{border-bottom:0}
.pcard:hover{background:var(--subtle)}
.chcard:hover{border-color:var(--line-strong)}
.fbtn{background:transparent;border-color:var(--line);border-radius:var(--r-sm);min-height:32px;padding:4px 12px}
.fbtn:hover{background:var(--subtle)}
.fbtn[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.chip,.badge,.cchip{border-radius:999px;padding:1px 8px}
.chip{color:var(--accent);background:var(--accent-soft);border-color:var(--accent-line)}
.badge{color:var(--muted);border-color:var(--line)}
.badge.ok{color:var(--ok);background:var(--ok-soft);border-color:var(--ok-line)}
.badge.wait{color:var(--warn);background:var(--warn-soft);border-color:var(--warn-line)}
.tag-ans{color:var(--ok);background:transparent;border-color:var(--ok-line)}
.opt{background:var(--surface);border-color:var(--line);border-radius:var(--r-sm)}
.opt.is-answer{border-color:var(--ok-line)}
.fold,.fold[open]{background:transparent;border-color:var(--line);border-radius:var(--r-sm)}
.fold[open]{border-color:var(--line-strong)}
.fold .fico{background:transparent;border-color:var(--line-strong);color:var(--muted)}
.fold.hint .fico,.fold.alt .fico{color:var(--accent);background:var(--accent-soft);border-color:var(--accent-line)}
.gallery a,.figbox img{border-radius:var(--r-sm);background:#fff}
.kicker,.stat span,.pcard .row1,.filters .lbl,.pmeta span,.recentbar .lbl,.mkick,.crumbs,.badge,.chip,.cchip,.qmarks,.gallery span,.figcap,.opt .mark,.chcard .cnt,.qrow .sid,.qrow .mt,.slabel,.plabel{font-size:12px;letter-spacing:.01em;text-transform:none;color:var(--muted)}
.chip,.cchip{color:var(--accent)}
.badge.ok,.tag-ans{color:var(--ok)} .badge.wait{color:var(--warn)}
.stem{font-size:16px}
.stem.en{font-size:15.5px}
.fold-body{font-size:15px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@keyframes uec-rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.hero,.phead{animation:uec-rise .3s cubic-bezier(.2,.7,.2,1) both}
.btn-primary,.btn,.fbtn,.chcard,.hch{transition:background-color .15s ease,border-color .15s ease,transform .15s ease,color .15s ease}
.btn-primary:active,.btn:active,.fbtn:active{transform:scale(.98)}
.chcard:hover{transform:translateY(-1px)}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
`;

/* 顶栏导航：[当前页键, 路径, 中文, 英文]。cur 由各页面生成处在构建期传入，
   当前页直接带 aria-current，不靠运行时 JS 判断，所以首屏就是对的、不会闪。
   「组卷」出现两次：桌面端是最右侧的黑色主按钮（.nav-cta），窄屏退回导航里的普通链接（.nav-drill），
   两份里只有一份显示（display:none 同时把另一份移出无障碍树）。 */
const NAV = [
  ["papers", "index.html", "题库", "Papers"],
  ["chapters", "chapters/index.html", "章节", "Chapters"],
  ["drill", "drill.html", "组卷", "Drill"],
  ["notes", "chapters/notes.html", "笔记", "Notes"],
  ["mistakes", "mistakes.html", "错题本", "Mistakes"],
  ["about", "about.html", "说明", "About"],
];
const navA = (pre, cur, [k, href, zh, en], cls = "") =>
  `<a${cls ? ` class="${cls}"` : ""} href="${pre}${href}"${cur === k ? ' aria-current="page"' : ""} data-zh="${zh}" data-en="${en}">${zh}</a>`;
const header = (sub, pre = "", subEn = "", cur = "") => `<div class="topbar"><div class="wrap">
  <a class="brand" href="${pre}index.html"><i>μ</i>uecmath<small${subEn ? ` data-zh="${esc(sub)}" data-en="${esc(subEn)}"` : ""}>${esc(sub)}</small></a>
  <div class="navwrap">
    <nav class="nav" aria-label="Main">${NAV.map((n) => navA(pre, cur, n, n[0] === "drill" ? "nav-drill" : "")).join("")}</nav>
    <button type="button" class="cmdk-btn" id="cmdkBtn" title="Search (Ctrl/⌘ K)" aria-label="Search"><svg class="k-ico" viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3 3"/></svg><span class="k-txt"><span data-lang="zh">搜索</span><span data-lang="en">Search</span></span></button>
    <div class="lang"><button type="button" data-set-lang="zh" aria-pressed="false">ZH</button><button type="button" data-set-lang="en" aria-pressed="true">EN</button></div>
    <div class="theme" role="group" aria-label="Theme · 主题"><button type="button" data-set-theme="light" aria-pressed="false" aria-label="Light · 浅色" title="Light · 浅色"></button><button type="button" data-set-theme="dark" aria-pressed="false" aria-label="Dark · 深色" title="Dark · 深色"></button><button type="button" data-set-theme="system" aria-pressed="true" aria-label="System · 跟随系统" title="System · 跟随系统"></button></div>
    ${navA(pre, cur, NAV[2], "nav-cta")}
  </div>
</div></div>`;

const LANGJS = `<script>
const setLang=(l)=>{const lang=l==="zh"?"zh":"en";document.body.dataset.lang=lang;document.documentElement.lang=lang==="zh"?"zh-CN":"en";
document.querySelectorAll("[data-set-lang]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.setLang===lang)));
document.querySelectorAll("[data-zh][data-en]").forEach(el=>{const v=el.dataset[lang];if(v!=null)el.textContent=v;});};
document.querySelectorAll("[data-set-lang]").forEach(b=>b.addEventListener("click",()=>{setLang(b.dataset.setLang);try{localStorage.setItem("uecmath-lang",b.dataset.setLang);}catch{}}));
const ql=new URLSearchParams(location.search).get("lang");let saved=null;try{saved=localStorage.getItem("uecmath-lang");}catch{}setLang(ql==="zh"||ql==="en"?ql:(saved==="zh"||saved==="en"?saved:"zh"));
(()=>{const b=document.querySelector(".brand"),pre=(b&&b.getAttribute("href")||"").replace(/index\\.html$/,"");document.body.dataset.pre=pre;const s=document.createElement("script");s.src=pre+"assets/ux.js?v=7";s.defer=true;document.head.appendChild(s);})();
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
/* 原件只含试卷二时标注出来，避免读者以为缺了试卷一 */
const onlyPaperTwo = (p) => /试卷二/.test(p.file || "") && !/试卷一/.test(p.file || "");

const card = (p) => `
    <a class="pcard" href="papers/${p.slug}.html" data-year="${p.year}" data-level="${p.level || "AM"}">
      <div class="row1"><span>${p.year}</span><span>·</span><span data-zh="${levelLabel(p)}" data-en="${levelLabelEn(p)}">${levelLabel(p)}</span></div>
      <h3 data-zh="${esc(p.school)}" data-en="${esc(p.schoolEn || p.school)}">${esc(p.school)}</h3>
      <div class="row2">
        <span data-zh="${esc(p.paper)}" data-en="${esc(paperEn(p))}">${esc(p.paper)}</span>
        ${p.isAnswer ? `<span>·</span><span data-zh="含答案" data-en="with answers">含答案</span>` : ""}
        ${onlyPaperTwo(p) ? `<span>·</span><span data-zh="仅试卷二" data-en="Paper 2 only">仅试卷二</span>` : ""}
        <span>·</span><span data-zh="${p.pages} 页" data-en="${p.pages} pages">${p.pages} 页</span>
        ${qCount(p) ? `<span class="badge ok" data-zh="已录入 ${qCount(p)} 题" data-en="${qCount(p)} questions">已录入 ${qCount(p)} 题</span>`
                    : `<span class="badge wait" data-zh="题目待录入" data-en="Not catalogued">题目待录入</span>`}
      </div>
    </a>`;

const FONTLINK = `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..500&family=Hanken+Grotesk:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">`;

const TOTAL_Q = [...qmap.values()].reduce((s, d) => s + d.questions.length, 0);
const TOTAL_SCHOOLS = new Set(papers.map((p) => p.school)).size;

const indexHtml = () => `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>uecmath · UEC Advanced Maths by topic</title>
${FONTLINK}
<link rel="stylesheet" href="assets/katex/katex.min.css">${G_PAGE.link()}</head>
<body data-lang="zh">
${header("题库", "", "Papers", "papers")}
<main>
  <div class="wrap hero" style="padding-bottom:2px">
    <span class="kicker" data-zh="UEC 高级数学 · 复习站" data-en="UEC Advanced Maths · Study">UEC 高级数学 · 复习站</span>
    <h1><span data-lang="zh">先按<span class="mk">主题</span>刷题，<br>再整卷计时。</span><span data-lang="en">Drill a <span class="mk">topic</span>,<br>then a whole paper.</span></h1>
    <p data-zh="题库按课本章节重排：同一考点跨年份、跨学校排在同一页，一页到底做完；历年整卷作为第二阶段，可逐题核对。"
       data-en="Questions regrouped by textbook chapter: one topic across every year and school, all on a single page. Whole past papers stay as the second stage.">题库按课本章节重排：同一考点跨年份、跨学校排在同一页，一页到底做完；历年整卷作为第二阶段，可逐题核对。</p>
  </div>

  <div class="wrap hero" style="padding-bottom:0">
    <div class="cta">
      <a class="btn-primary" href="chapters/index.html"><span data-zh="按章节刷题" data-en="Start practising">按章节刷题</span><span aria-hidden="true">→</span></a>
      <a class="cta-alt" href="#papers" data-zh="或直接做整卷 ↓" data-en="or sit a whole paper ↓">或直接做整卷 ↓</a>
      <a class="cta-alt" href="drill.html" data-zh="自选条件组卷 →" data-en="Build a custom set →">自选条件组卷 →</a>
    </div>
    <p class="statsline" data-zh="${CHAPTERS.length} 章 · ${TOTAL_Q} 题 · ${papers.length} 份整卷 · ${TOTAL_SCHOOLS} 所学校" data-en="${CHAPTERS.length} chapters · ${TOTAL_Q} questions · ${papers.length} papers · ${TOTAL_SCHOOLS} schools">${CHAPTERS.length} 章 · ${TOTAL_Q} 题 · ${papers.length} 份整卷 · ${TOTAL_SCHOOLS} 所学校</p>
  </div>

  <div class="wrap">
    <div class="recentbar" id="recentbar" hidden>
      <div>
        <span class="lbl">Recent</span>
        <div id="recent"></div>
      </div>
      <a class="rgo" id="recentgo" href="chapters/index.html"><span data-lang="zh">去挑一章 →</span><span data-lang="en">Pick a chapter →</span></a>
    </div>
  </div>

  <div class="wrap hchaps" id="hchaps">
    <div class="hchaps-hd">
      <h2 class="hh"><span data-lang="zh">挑一章，开始刷题</span><span data-lang="en">Pick a chapter</span></h2>
      <a class="hall" href="chapters/index.html"><span data-lang="zh">章节总览 →</span><span data-lang="en">All chapters →</span></a>
    </div>
    <div class="hgrid">${CHAPTERS.map((c) => {
      const n = (chData.get(c.no) || []).length;
      return `<a class="hch" href="chapters/${c.id}.html" data-no="${c.no}" data-t="${n}"><span class="hno">${String(c.no).padStart(2, "0")}</span><span class="hname"><span data-lang="zh">${esc(c.zh)}</span><span data-lang="en">${esc(c.en)}</span></span><span class="hmeta"><span><span data-lang="zh">${n} 题</span><span data-lang="en">${n} Qs</span></span><span class="hdone"></span></span><span class="hbar"><i></i></span></a>`;
    }).join("")}</div>
    <div class="howto">
      <span><b>1</b><span data-zh="挑一章" data-en="Pick a chapter">挑一章</span></span>
      <span><b>2</b><span data-zh="先自己想，卡住点提示" data-en="Try it, then the hint">先自己想，卡住点提示</span></span>
      <span><b>3</b><span data-zh="对答案，看参考解" data-en="Check the key, read the answer">对答案，看参考解</span></span>
    </div>
  </div>

  <div class="wrap">
    <details class="paperfold" id="papers">
    <summary class="modehead">
      <span class="kicker" data-zh="历年试卷 · ${papers.length} 份" data-en="Past papers · ${papers.length}">历年试卷 · ${papers.length} 份</span>
      <h2 class="mh" data-zh="整卷，从第一题做到最后一题" data-en="A whole paper, start to finish">整卷，从第一题做到最后一题</h2>
      <span class="pfhint" data-zh="点开可按年份与科目筛选" data-en="open to filter by year and subject">点开可按年份与科目筛选</span>
    </summary>
    <div class="filters">
      <div class="grp"><span class="lbl" data-zh="年份" data-en="Year">年份</span>
        <button class="fbtn" data-filter="year" data-value="all" aria-pressed="true" data-zh="全部" data-en="All">全部</button>
        ${[...new Set(papers.map((p) => p.year))].sort((a, b) => b - a).map((y) => `<button class="fbtn" data-filter="year" data-value="${y}" aria-pressed="false">${y}</button>`).join("")}
      </div>
      <div class="grp"><span class="lbl" data-zh="科目" data-en="Subject">科目</span>
        <button class="fbtn" data-filter="level" data-value="all" aria-pressed="true" data-zh="全部" data-en="All">全部</button>
        <button class="fbtn" data-filter="level" data-value="AM" aria-pressed="false" data-zh="高级数学" data-en="Adv. Maths">高级数学</button>
        <button class="fbtn" data-filter="level" data-value="I" aria-pressed="false" data-zh="高级数学 I" data-en="Adv. Maths I">高级数学 I</button>
        <button class="fbtn" data-filter="level" data-value="II" aria-pressed="false" data-zh="高级数学 II" data-en="Adv. Maths II">高级数学 II</button>
      </div>
    </div>
    <div class="plist">${papers.map(card).join("")}</div>
    <div class="note" data-zh="已录入 ${papers.filter((p) => qCount(p) > 0).length} 份卷、共 ${TOTAL_Q} 题${papers.filter((p) => !qCount(p)).length ? `；另有 ${papers.filter((p) => !qCount(p)).length} 份暂放扫描件` : ""}。题目逐字重排并对照原卷核对，附提示、另解与参考解。"
      data-en="${papers.filter((p) => qCount(p) > 0).length} of ${papers.length} papers catalogued, ${TOTAL_Q} questions in total${papers.filter((p) => !qCount(p)).length ? `; the rest have scans only` : ""}. Every question is re-typeset and checked against the scan, with hints, alt solutions and worked answers.">已录入 ${papers.filter((p) => qCount(p) > 0).length} 份卷、共 ${TOTAL_Q} 题。题目逐字重排并对照原卷核对，附提示、另解与参考解。</div>
    </details>
  </div>
</main>
<footer><div class="wrap" data-zh="内容来自各校公开流传的试卷扫描件，仅作学习与索引用途；版权归原校所有。" data-en="Scans of papers circulated among students, for study and indexing only; copyright belongs to the schools.">内容来自各校公开流传的试卷扫描件，仅作学习与索引用途；版权归原校所有。</div></footer>
<script>
const pf=document.getElementById("papers");
const openPF=()=>{if(pf)pf.open=true};
if(location.hash==="#papers")openPF();
document.querySelectorAll('a[href="#papers"]').forEach(a=>a.addEventListener("click",openPF));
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
<script>
try{
  const r=JSON.parse(localStorage.getItem("uec-last")||"null");
  if(r&&r.id){
    document.getElementById("recentbar").hidden=false;
    document.getElementById("recent").innerHTML='<p class="rtitle"><span data-lang="zh">第 '+r.no+' 章 · '+r.zh+'</span><span data-lang="en">Ch '+r.no+' · '+r.en+'</span></p>'
      +'<p class="rsub"><span data-lang="zh">还剩 '+(r.left||0)+' 题没勾完</span><span data-lang="en">'+(r.left||0)+' left</span></p>';
    const go=document.getElementById("recentgo");
    go.href=r.s?"chapters/practice-"+r.id+".html?s="+encodeURIComponent(r.s).replace(/%2C/g,","):"chapters/"+r.id+".html";
    go.innerHTML='<span data-lang="zh">接着做 →</span><span data-lang="en">Resume →</span>';
  }
  const P=JSON.parse(localStorage.getItem("uec-prog")||"{}");
  document.querySelectorAll(".hch").forEach(a=>{
    const t=+a.dataset.t||0,d=Math.min(t,(P[a.dataset.no]||{}).d||0);
    if(r&&String(r.no)===a.dataset.no)a.classList.add("last");
    if(!t||!d)return;
    a.querySelector(".hdone").textContent=d+"/"+t;
    a.querySelector(".hbar i").style.width=Math.round(d/t*100)+"%";
    if(d>=t)a.classList.add("done");
  });
}catch(e){}
</script>
${LANGJS}
</body></html>`;

/* ---------- 单份试卷页 ---------- */
/* 选项可写字符串（中英通用）或 {zh,en} 双语对象 */
const optBody = (o) =>
  typeof o === "string"
    ? renderText(o)
    : biText(o.zh, o.en);

/* ---------- 单题的规范地址：全站唯一来源 ----------
   题目身份只由 data/ 决定：<paper-slug>[-<section>]-q<no>。
   任何地方要指向一道题，都走 qIdOf / qPathOf / qUrlOf，
   不要拼 <某个页面>#<某个锚点>——那等于让网址跟着 UI 结构走：
   换版式、改锚点名、把题挪到别的容器，都会连带断链。 */
const SITE = "https://uecmath.geeweng-tan.workers.dev";
const qIdOf = (p, q) => `${p.slug}-${q.section ? `${q.section}-` : ""}q${q.no}`;
const qPathOf = (p, q) => `q/${qIdOf(p, q)}.html`;
const qUrlOf = (p, q) => `${SITE}/${qPathOf(p, q)}`;

const qcard = (q, p, opt = {}) => {
  const ans = q.answer;
  const opts = (q.options || []).map((o, i) => `
        <li class="opt${i === ans ? " is-answer" : ""}">
          <span class="mark">${"ABCD"[i]}</span>
          <span class="opt-body">${optBody(o)}</span>
          ${i === ans ? '<span class="tag-ans" data-zh="答案" data-en="Key">答案</span>' : ""}
        </li>`).join("");
  /* 表格单元格可给 {zh,en}，随语言切换；给字符串时照旧 */
  const biCell = (c) => (c && typeof c === "object")
    ? biText(String(c.zh ?? ""), c.en == null ? "" : String(c.en))
    : renderText(c);
  const tableHtml = (t) => `
          <table class="ftab">
            <thead><tr>${t.head.map((h) => `<th>${biCell(h)}</th>`).join("")}</tr></thead>
            <tbody>${t.rows.map((r) => `<tr>${r.map((c, i) => i === 0 ? `<th scope="row">${biCell(c)}</th>` : `<td>${biCell(c)}</td>`).join("")}</tr>`).join("")}</tbody>
          </table>`;
  const parts = (q.parts || []).map((pt) => `
          <div class="part">
            <span class="plabel">${pt.label}</span>
            ${pt.ch ? chChipInline(pt.ch) : ""}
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
              ${s.label ? biSpan("slabel", s.label, s.labelEn || "") : ""}
              <div class="stext">${biText(s.text, s.textEn)}</div>
            </div>`).join("");
  const badge = q.issue
    ? `<span class="badge flag" data-zh="原卷存疑" data-en="Scan unclear">原卷存疑</span>`
    : q.status === "checked"
    ? `<span class="badge ok" data-zh="已算过 · 待复核" data-en="Computed · to verify">已算过 · 待复核</span>`
    : `<span class="badge wait" data-zh="待核对" data-en="Needs review">待核对</span>`;
  const qAnchor = `${q.section ? `q${q.section}-` : "q"}${q.no}`;
  const qid = qIdOf(p, q);
  const d = diffOf(q, p.slug, qAnchor);
  const mkKey = `p:${p.slug}:${qAnchor}`;
  const stemSrc = String(q.zh || q.en || "");
  let stemPlain = stemSrc.slice(0, 200);
  if ((stemPlain.match(/\$/g) || []).length % 2) stemPlain = stemPlain.slice(0, stemPlain.lastIndexOf("$")).trim() + "…";
  /* 原卷扫描有时一面 PDF 拼了跨页两面（如 2023-jitsin-pre 的 p03 同时含原卷第 4、5 页），
     这类题的 page 会越过页图数量；此时退回最后一页图，别让「原页」链接整条消失。 */
  const pgN = Number(q.page);
  const pgList = p.pagesFiles || [];
  let pgFile = "";
  if (Number.isFinite(pgN) && pgN >= 1 && pgList.length) pgFile = pgList[Math.min(pgN, pgList.length) - 1] || "";
  const pageHref = pgFile ? `../${pgFile}` : "";
  /* ---- P3a：题干与解答条件分栏（只在 QSIDE_SAMPLE 列出的页面启用） ----
     左列 .qmain = 题干 + 表格 + 小问 + 选项；右列 .qside = 录入说明/图/提示/另解/参考解。
     两段各自的内部顺序、文本内容与原单栏版逐字相同，只是多了一层父节点。 */
  const stemHtml = q.en ? `<p class="stem" data-lang="en">${renderText(q.en)}</p>
          <p class="stem" data-lang="zh">${renderText(q.zh || q.en)}</p>` : "";
  const issueHtml = q.issue ? `<details class="fold issue">
            <summary><span class="fico">!</span><span class="ftitle" data-zh="录入说明 · 原卷存疑" data-en="Editor's note · scan unclear">录入说明 · 原卷存疑</span><span class="fchev"></span></summary>
            <div class="fold-body">${biText(q.issue, q.issueEn)}</div>
          </details>` : "";
  /* 题图：默认仍走 <img>（位图、以及没开内联的页面）；开了内联的 SVG 换成页面内 <svg>。
     读不到文件或净化失败就退回 <img>，不会让题目丢图。 */
  const figImg = q.figure
    ? `<img src="../assets/papers/${p.slug}/${q.figure.src}?v=${FIG_VER}" alt="${esc(q.figure.alt || "原卷图形")}"${(() => { const d = figDims(p.slug, q.figure.src); return d ? ` width="${d.w}" height="${d.h}"` : ""; })()} loading="lazy">`
    : "";
  const figInner = !q.figure
    ? ""
    : (opt.inline && /\.svg$/i.test(q.figure.src || "")
        ? (inlineFig(p.slug, q.figure.src, q.figure.alt) || figImg)
        : figImg);
  const figHtml = q.figure ? `<details class="fold fig">
            <summary><span class="fico">▣</span><span class="ftitle" data-zh="图 · 展开看题图" data-en="Figure">图 · 展开看题图</span><span class="fchev"></span></summary>
            <div class="fold-body figbox">
              ${figInner}
              ${hasCaption(q.figure) ? `<span class="figcap">${biText(figZh(q.figure), figEn(q.figure))}</span>` : ""}
            </div>
          </details>` : "";
  const hintHtml = q.hint ? `<details class="fold hint">
            <summary><span class="fico">?</span><span class="ftitle" data-zh="提示 · 卡住了再看" data-en="Hint · open only if stuck">提示 · 卡住了再看</span><span class="fchev"></span></summary>
            <div class="fold-body">${biText(q.hint, q.hintEn)}</div>
          </details>` : "";
  const altHtml = q.alt ? `<details class="fold alt">
            <summary><span class="fico">↯</span>${biSpan("ftitle", `另解${altTitle(q.alt, "zh")}`, `Alt${altTitle(q.alt, "en")}`)}<span class="fchev"></span></summary>
            <div class="fold-body">${biText(altBody(q.alt, "zh"), altBody(q.alt, "en"))}</div>
          </details>` : "";
  const solHtml = sol ? `<details class="fold sol">
            <summary><span class="fico">=</span><span class="ftitle" data-zh="参考解 · 对了答案再开" data-en="Worked answer">参考解 · 对了答案再开</span><span class="fchev"></span></summary>
            <div class="fold-body">${sol}</div>
          </details>` : "";
  const optsHtml = q.options ? `<ol class="opts">${opts}</ol>` : "";
  /* 题图属于题目本身，跟题干同列（左列）；只有提示/另解/参考解/录入说明放右列。 */
  const bodyHtml = opt.side
    ? `<div class="qmain">${stemHtml}${table}${parts}${optsHtml}${figHtml}</div><div class="qside">${issueHtml}${hintHtml}${altHtml}${solHtml}</div>`
    : `${stemHtml}${issueHtml}${table}${parts}${optsHtml}${figHtml}${hintHtml}${altHtml}${solHtml}`;
  return `
      <article class="qcard" id="${qAnchor}" data-qid="${qid}">
        <header class="qhead">
          <div class="qhead-top">
            <div style="display:flex;align-items:baseline;gap:8px">
              <span class="qno">${q.label ?? q.no}</span>
              ${q.marks ? `<span class="qmarks-inline">${esc(q.marks)}</span>` : ""}
            </div>
            <div class="right">
              <button type="button" class="mkbtn" data-mk-key="${esc(mkKey)}" data-mk-label="${esc(q.label ?? q.no)}" data-mk-ch="${q.ch ? `CH ${String(q.ch).padStart(2, "0")}` : ""}" data-mk-src="${esc(p.year + " " + p.school)}" data-mk-lv="L${d.level}" data-mk-url="papers/${p.slug}.html#${qAnchor}" data-mk-stem="${esc(stemPlain)}" aria-pressed="false" data-zh="错题本" data-en="Mistake">错题本</button>
              ${pageHref ? `<a href="${pageHref}" target="_blank" rel="noopener" class="qlink-pg" data-zh="原页 p.${q.page} ↗" data-en="p.${q.page} ↗">原页 p.${q.page} ↗</a>` : ""}
              ${opt.perm === false ? "" : `<a class="perm" href="../${qPathOf(p, q)}" data-qid="${qid}" title="单题页 · 固定链接" aria-label="单题页 · 固定链接">¶</a>`}
            </div>
          </div>
          <div class="qcolophon">
            ${biSpan("col-topic", q.topicZh, q.topicEn)}
            ${q.ch ? `<span>·</span><a href="../chapters/${CH.get(q.ch)?.id || String(q.ch).padStart(2, "0")}.html">CH ${String(q.ch).padStart(2, "0")}</a>` : ""}
            <span>·</span><span class="dlv-tag" data-lv="${d.level}" title="难度 L${d.level}（1 最易 · 5 最难）/ Difficulty L${d.level} (1 easiest · 5 hardest)" data-zh="${d.zh}" data-en="${d.en}">${d.zh}</span>
            <span>·</span>${badge}
          </div>
        </header>
        <div class="qbody">${bodyHtml}</div>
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

/* P3b：48 份卷子页全量接入条件分栏（qside.css / qside.js）。
   判据按「展开态」量：qside.js 在 DOMContentLoaded 把 details 全开，量完分栏/单栏两种卡高再复原，
   只有「分栏后不变高」的卡才留双栏；逐题展开时左列 sticky 把题干（含题图）钉住，右列解答自己往下滚。 */
const QSIDE_ALL_PAPERS = true;
/* 构建期自检：原卷扫描有时一页 PDF 拼了跨页两面，题的 page 会越过页图数量，
   这些题的「原页」链接只能退回最后一页图；这里把它们打出来，别让页码偏移悄悄过关。 */
const PAGE_OVER = [];

const withSections = (qs, p, opt = {}) => {
  let out = "";
  let cur = null;
  for (const q of qs) {
    const key = q.section || "";
    if (key !== cur) {
      cur = key;
      const s = SECTIONS[key] || { zh: key, en: key };
      out += `<h2 class="sech" data-zh="${esc(s.zh)}" data-en="${esc(s.en)}">${esc(s.zh)}</h2>`;
    }
    out += qcard(q, p, opt);
  }
  return out;
};

const paperHtml = (p) => {
  const qd = qmap.get(p.slug);
  if (qd) {
    const nPg = p.pagesFiles.length;
    const over = qd.questions.filter((q) => Number.isFinite(Number(q.page)) && Number(q.page) > nPg);
    if (over.length)
      PAGE_OVER.push(
        `${p.slug}：${over.length} 题页码越过 ${nPg} 张原卷页图（${over
          .map((q) => `q${q.no}→p${q.page}`)
          .join("、")}），原页链接已退回最后一页`
      );
  }
  const gallery = p.pagesFiles.map((f, i) => `
      <a href="../${f}" target="_blank" rel="noopener"><img src="../${f}" alt="第 ${i + 1} 页" loading="lazy"><span>p.${i + 1}</span></a>`).join("");
  return `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${p.year} ${esc(p.schoolEn || p.school)} · ${levelLabelEn(p)} · uecmath</title>
${FONTLINK}
<link rel="stylesheet" href="../assets/katex/katex.min.css">${G_PAGE.link("../")}${QSIDE_ALL_PAPERS ? `<link rel="stylesheet" href="../assets/qside.css?v=3">` : ""}</head>
<body data-lang="zh"${QSIDE_ALL_PAPERS ? ` data-qside="paper"` : ""}>
${header(p.school, "../", p.schoolEn || p.school, "papers")}
<main>
  <div class="wrap">
    <div class="crumbs"><a href="../index.html" data-zh="题库" data-en="Papers">题库</a> / ${p.year} / <span data-zh="${esc(p.school)}" data-en="${esc(p.schoolEn || p.school)}">${esc(p.school)}</span></div>
    <div class="phead">
      <span class="kicker">${p.year} · <span data-zh="${levelLabel(p)} · ${esc(p.paper)}" data-en="${levelLabelEn(p)} · ${esc(paperEn(p))}">${levelLabel(p)} · ${esc(p.paper)}</span></span>
      <h1 data-zh="${esc(p.school)}" data-en="${esc(p.schoolEn || p.school)}">${esc(p.school)}</h1>
      <div class="m"><span data-zh="${esc(prettyFile(p.file))}" data-en="${esc(`${p.year} ${p.schoolEn || p.school} ${paperEn(p)} (scan).pdf`)}">${esc(prettyFile(p.file))}</span></div>
      <div class="pmeta">
        <div><b>${p.pages}</b><span data-zh="页扫描" data-en="pages">页扫描</span></div>
        <div><b>${qd ? qd.questions.length : 0}</b><span data-zh="题已录入" data-en="questions">题已录入</span></div>
        ${onlyPaperTwo(p) ? `<div><b>II</b><span data-zh="仅试卷二" data-en="Paper 2 only">仅试卷二</span></div>` : ""}
      </div>
    </div>
    ${qd ? `<div class="note"><b data-zh="已录入 ${qd.questions.length} 题" data-en="${qd.questions.length} questions catalogued">已录入 ${qd.questions.length} 题</b>
      <span data-zh="· 每题下方有「提示」，卡住了再看；带绿色标记的题另附「另解」。答案由重排者逐题计算，标「待核对」的还没确认；带「原卷存疑」标记的，卷面本身有问题，点开下面的「录入说明」看原文与本站的改法。原卷有学生笔迹，仅作参考。" data-en="· Each question has a collapsible hint; some have an alternative method. Answers computed during re-typesetting; those marked “needs review” are unconfirmed. Questions tagged “scan unclear” have a defect in the printed paper itself; open the editor’s note to see the original wording and what was changed.">· 每题下方有「提示」，卡住了再看；带绿色标记的题另附「另解」。答案由重排者逐题计算，标「待核对」的还没确认。原卷有学生笔迹，仅作参考。</span></div>
      ${withSections(qd.questions, p, QSIDE_ALL_PAPERS ? { side: true } : {})}`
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
    if (!h || h.length < 2) return;
    let id = h.slice(1);
    try { id = decodeURIComponent(id); } catch {}
    const t = document.getElementById(id);
    if (t) setTimeout(() => t.scrollIntoView({ block: "center" }), 350);
  });
</script>
${LANGJS}
${QSIDE_ALL_PAPERS ? `<script src="../assets/qside.js?v=3" defer></script>` : ""}
</body></html>`;
};

/* ---------- 说明页 ---------- */
const aboutHtml = () => `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>About · uecmath</title>
${FONTLINK}
<link rel="stylesheet" href="assets/katex/katex.min.css">${G_PAGE.link()}</head>
<body data-lang="zh">
${header("说明", "", "About", "about")}
<main><div class="wrap">
  <div class="hero"><span class="kicker">About</span><h1 data-zh="这个站是怎么做的" data-en="How this site is made">这个站是怎么做的</h1></div>
  <div class="note" style="font-size:14.5px;line-height:2">
    <p><b data-zh="一、题目全部重排" data-en="1. Everything is re-typeset">一、题目全部重排</b><br>
    <span data-zh="扫描件没有文字层，无法直接检索。每道题都对照原卷录入：AI 先出初稿，人工逐条核对，公式用 LaTeX 排版，构建时渲染成静态 HTML。" data-en="The scans have no text layer. Every question is typed from the scan: an AI draft first, then checked line by line against the paper; formulas are LaTeX, rendered to static HTML at build time.">扫描件没有文字层，无法直接检索。每道题都由人工看原卷录入，公式用 LaTeX 排版，构建时渲染成静态 HTML。</span></p>
    <p><b data-zh="二、答案是算出来的，不是抄的" data-en="2. Answers are computed, not copied">二、答案是算出来的，不是抄的</b><br>
    <span data-zh="原卷上的笔迹来自学生，可能出错。录入时逐题重算，标注「已算过 · 待复核」；拿不准的标「待核对」，并写明分歧点，不做猜测。" data-en="Marks on the scans are students'. Each answer is recomputed; uncertain ones are flagged with the reason instead of being guessed.">原卷上的笔迹来自学生，可能出错。录入时逐题重算，标注「已算过 · 待复核」；拿不准的标「待核对」，并写明分歧点，不做猜测。</span></p>
    <p><b data-zh="三、提示与另解：先自己想，卡住再开" data-en="3. Hints and alternative methods">三、提示与另解：先自己想，卡住再开</b><br>
    <span data-zh="每题下方有一个折叠的「提示」，只给方向（该用哪个定理、要不要代特值），不给答案，默认收起，避免一眼就被剧透。部分选择题另附「另解」——不按课本那套路走，比如代特值筛选项、求导反推积分、只看不等式端点，专门用来练考场上省时间的思路。" data-en="Each question has a collapsed hint that gives direction only, never the answer. Some have an alternative method — substituting values, differentiating backwards, checking only endpoints — the quick routes worth having in an exam.">每题下方有一个折叠的「提示」，只给方向（该用哪个定理、要不要代特值），不给答案，默认收起，避免一眼就被剧透。部分选择题另附「另解」——不按课本那套路走，比如代特值筛选项、求导反推积分、只看不等式端点，专门用来练考场上省时间的思路。</span></p>
    <p><b data-zh="四、AI 参与程度" data-en="4. How much AI is involved">四、AI 参与程度</b><br>
    <span data-zh="题目录入、中英互译、提示与解答初稿由 AI 辅助完成；随后逐条对照原卷核对，口径、疑难判定与上线由人工决定。凡是拿不准的地方一律标出来，不靠猜。" data-en="Typing, translation and first drafts of hints and solutions are AI-assisted; everything is then checked against the scan, and judgement calls, ambiguous cases and releasing are decided by hand. Anything uncertain is flagged rather than guessed.">题目录入、中英互译、提示与解答初稿由 AI 辅助完成；随后逐条对照原卷核对，口径、疑难判定与上线由人工决定。凡是拿不准的地方一律标出来，不靠猜。</span></p>
    <p><b data-zh="五、难度标在题上" data-en="5. Difficulty labels">五、难度标在题上</b><br>
    <span data-zh="每道题带一个难度标签，形如「高数二 · L3」。前半是档案：高数一＝代数与统计基础，高数二＝三角、几何与微积分，高级数学＝跨章综合题。后半是难度 1–5，由章节思考权重、分值（≈步骤数）与子题数合成；选择题最高只到 L3。标签只作选题目录，不代替你自己判断。" data-en="Every question carries a label such as “AM II · L3”. The first half is the band: AM I = algebra and statistics, AM II = trigonometry, geometry and calculus, Adv Maths = cross-chapter questions. The second half is a 1–5 level combined from the chapter's thinking weight, the marks (≈ number of steps) and the number of parts; multiple-choice items cap at L3. It is a guide for picking questions, not a verdict.">每道题带一个难度标签，形如「高数二 · L3」。前半是档案：高数一＝代数与统计基础，高数二＝三角、几何与微积分，高级数学＝跨章综合题。后半是难度 1–5，由章节思考权重、分值（≈步骤数）与子题数合成；选择题最高只到 L3。标签只作选题目录，不代替你自己判断。</span></p>
    <p><b data-zh="六、版权" data-en="6. Copyright">六、版权</b><br>
    <span data-zh="试卷版权属于各独中，本站只做索引与学习用途，不售卖。若校方要求下架，会立刻移除。" data-en="Papers belong to the schools. This site indexes them for study only and will remove anything on request.">试卷版权属于各独中，本站只做索引与学习用途，不售卖。若校方要求下架，会立刻移除。</span></p>
  </div>
</div></main>
<footer><div class="wrap">uecmath</div></footer>
${LANGJS}
</body></html>`;

/* ---------- 章节页 ---------- */
/* 章节页只放题干摘要（纯文本，不渲染 KaTeX）：一个章动辄上百题，
   逐题渲染公式会让页面到 10 MB 级；完整题干与解答留在原卷页，用锚点跳回。 */
const NOTE_DIR = join(ROOT, "notes");
const noteIndex = new Set();
if (existsSync(NOTE_DIR)) {
  for (const slug of readdirSync(NOTE_DIR)) {
    for (const f of readdirSync(join(NOTE_DIR, slug)).filter((x) => x.endsWith(".svg")))
      noteIndex.add(`${slug}/${f.replace(/\.svg$/, "")}`);
  }
}

const plain = (s) =>
  String(s || "")
    .replace(/\$\$?/g, "")
    .replace(/\\[a-zA-Z]+/g, " ")
    .replace(/[{}^_]/g, "")
    .replace(/\s+/g, " ")
    .trim();
const clip = (s, n = 120) => (s.length > n ? s.slice(0, n).replace(/[ ,;:.]$/, "") + "…" : s);

/* ---------- 手写笔记（data/notes.json，页图在 notes/chNN/） ---------- */
const NOTES = existsSync(join(ROOT, "data", "notes.json")) ? read("data/notes.json") : {};
const notePageCount = (no) => (NOTES[no] || []).reduce((s, f) => s + f.pages.length, 0);
/* 综合复习：三份跨章综合卷，页图在 notes/mix/ */
const MIXED = existsSync(join(ROOT, "data", "notes-mixed.json")) ? read("data/notes-mixed.json") : [];
const mixPages = MIXED.reduce((s, f) => s + f.pages.length, 0);
/* 题级锚点：data/notes-ocr.json，key 是 PDF 文件名 */
const NOTES_OCR = existsSync(join(ROOT, "data", "notes-ocr.json")) ? read("data/notes-ocr.json") : {};
const OCR_NORM = new Map(Object.keys(NOTES_OCR).map((k) => [k.replace(/\s+/g, ""), k]));
const ocrOf = (file) => NOTES_OCR[file] || NOTES_OCR[OCR_NORM.get(file.replace(/\s+/g, ""))] || null;
/* 综合卷的题级锚点：data/notes-mix-ocr.json，key 也是 PDF 文件名，页图在 notes/mix/ */
const MIX_OCR = existsSync(join(ROOT, "data", "notes-mix-ocr.json")) ? read("data/notes-mix-ocr.json") : {};
/* 题片清单：data/notes-q.json，章 → [{date,page,no,file}]，图在 notes/q/chNN/ */
const NOTES_Q = existsSync(join(ROOT, "data", "notes-q.json")) ? read("data/notes-q.json") : {};
/* 已排成正式题目的笔记题（题目由图打出来，解区放原稿 + hint + 参考解） */
const NOTES_TYPED = existsSync(join(ROOT, "data", "notes-typed.json")) ? read("data/notes-typed.json") : {};
const noteTypedOf = (no) => NOTES_TYPED[String(no)] || [];
/* 章归属表：某些题片挂在 chNN 目录下但内容属于别的章 */
const NOTES_BELONG = existsSync(join(ROOT, "data", "notes-q-belong.json")) ? read("data/notes-q-belong.json") : [];
const belongKey = (ch, file) => `${ch}|${file}`;
const BELONG_MAP = new Map(NOTES_BELONG.map((b) => [belongKey(b.ch, b.file), b]));
const noteQOf = (no) => (NOTES_Q[String(no)] || []).slice().sort((a, b) => `${b.date || ""}${b.page || ""}`.localeCompare(`${a.date || ""}${a.page || ""}`));
/* 每份笔记的题号索引：点题号直接开该页并裁出该题 */
/* 下一题的上界：同页里 y 更大的最近一个锚点，找不到就留 0.18 的窗口 */
const y2of = (list, k) => {
  const cur = list[k].y;
  for (let j = k + 1; j < list.length; j++) {
    const ny = list[j].y;
    if (ny != null && ny > cur + 0.02) return Math.min(1, ny);
  }
  return Math.min(1, cur + 0.18);
};
const nqBtns = (pages, f, pre, collage) => {
  const btns = [];
  for (const p of pages) {
    const file = `${f.date}-p${String(p.page).padStart(2, "0")}.webp`;
    if (!f.pages.includes(file)) continue;
    const list = p.anchors.slice().sort((x, z) => (x.y == null ? 9 : x.y) - (z.y == null ? 9 : z.y));
    list.forEach((a, k) => {
      const label = a.group && a.group.length ? a.group.join("·") : a.no;
      /* 拼贴页：题号分散批注，y 不可靠，只做页级跳转、不裁图 */
      const isPage = a.y == null || collage;
      btns.push(`<button class="nq${isPage ? " pageonly" : ""}" data-full="${pre}/${file}" data-cap="${esc(f.date)} · ${esc(a.no)}"${isPage ? "" : ` data-y="${a.y}" data-y2="${y2of(list, k)}"`} title="${isPage ? "该题在此页（不裁图）" : "看该题"}">${esc(label)}</button>`);
    });
  }
  if (!btns.length) return "";
  return `<div class="nidx">${btns.join("")}</div>`;
};
const noteIndexHtml = (no, f) => {
  const o = ocrOf(f.file);
  if (!o) return "";
  return nqBtns(o.pages, f, `../notes/ch${String(no).padStart(2, "0")}`, o.collage);
};

/* 章页的笔记区：以页缩图为主体，题号缩成缩图下方的小字按钮 */
const notePagesHtml = (no, f, o) => {
  const pre = `../notes/ch${String(no).padStart(2, "0")}`;
  const cid = String(no).padStart(2, "0");
  const pmap = new Map(((o && o.pages) || []).map((p) => [p.page, p.anchors]));
  const typedMap = new Map();
  for (const t of noteTypedOf(no)) {
    const k = `${t.date}|${t.page}`;
    if (!typedMap.has(k)) typedMap.set(k, []);
    typedMap.get(k).push(t);
  }
  return `<div class="notegrid">${f.pages.map((pg) => {
    const m = /-p(\d+)\.webp$/.exec(pg);
    const pn = m ? Number(m[1]) : 0;
    const list = (pmap.get(pn) || []).slice().sort((x, z) => (x.y == null ? 9 : x.y) - (z.y == null ? 9 : z.y));
    const chips = list.map((a, k) => {
      const label = a.group && a.group.length ? a.group.join("·") : a.no;
      const isPage = a.y == null || (o && o.collage);
      return `<button class="nq${isPage ? " pageonly" : ""}" data-full="${pre}/${pg}" data-cap="${esc(f.date)} · ${esc(a.no)}"${isPage ? "" : ` data-y="${a.y}" data-y2="${y2of(list, k)}"`} title="${isPage ? "该题在此页（不裁图）" : "看该题"}">${esc(label)}</button>`;
    }).join("");
    const qJumps = (typedMap.get(`${f.date}|${pn}`) || []).map((t) =>
      `<a class="npg-qjump" href="practice-${cid}.html#nq-${esc(t.date)}-p${t.page}-${esc(t.no)}" title="跳到对应考题 / Jump to question">→ ${esc(t.no)}</a>`
    ).join("");
    return `<figure class="npg" id="note-${esc(f.date)}-p${pn}"><button class="nthumb" data-full="${pre}/${pg}" data-cap="${esc(f.date)} · ${pn}/${f.pages.length}"><img loading="lazy" src="${pre}/${pg}" alt="${esc(f.date)} p${pn}"></button><figcaption class="npgb"><span class="npgn">p${pn}</span><span class="nqs">${chips}${qJumps ? `<span class="npg-jumps">${qJumps}</span>` : ""}</span></figcaption></figure>`;
  }).join("")}</div>`;
};

/* 综合卷的题号索引：页图在 notes/mix/，锚点来自 data/notes-mix-ocr.json */
const mixIndexHtml = (f) => {
  const o = MIX_OCR[f.file];
  if (!o) return "";
  return nqBtns(o.pages, f, "../notes/mix", false);
};

/* ---------- 难度分档：band（高数一/高数二/高级数学）+ level 1-5 ---------- */
const DIFF = read("data/difficulty.json");
const DBAND = DIFF.chapterBand, DCW = DIFF.chapterWeight, DML = DIFF.marksLevel, DOV = DIFF.overrides || {};
const diffOf = (q, slug, anchor) => {
  const ov = DOV[`${slug}:${anchor}`] || {};
  const chs = [];
  if (q.ch) chs.push(String(q.ch));
  for (const x of q.parts || []) if (x.ch) chs.push(String(x.ch));
  const bands = [...new Set(chs.map((c) => DBAND[c]).filter(Boolean))];
  let band = bands.length > 1 ? "ADV" : bands[0] || "A1";
  const w = Math.max(...(chs.map((c) => DCW[c] || 3).concat([3])));
  const ml = DML[q.marks || ""] || 2;
  const parts = (q.parts || []).length;
  let level = Math.round(0.45 * w + 0.45 * ml + 0.35 * Math.max(0, parts - 1));
  level = Math.max(1, Math.min(5, level));
  if (q.options) level = Math.min(level, 3);
  band = ov.band || band;
  level = ov.level || level;
  const B = DIFF.bands[band] || { zh: "高数一", en: "AM I" };
  return { band, level, zh: `${B.zh} · L${level}`, en: `${B.en} · L${level}` };
};

const entriesByCh = new Map(CHAPTERS.map((c) => [c.no, []]));
const groupLabel = (q) => (SECTIONS[q.section || ""] || { zh: q.section || "试卷一" }).zh;
for (const p of papers) {
  const d = qmap.get(p.slug);
  if (!d) continue;
  for (const q of d.questions) {
    const anchor = `${q.section ? `q${q.section}-` : "q"}${q.no}`;
    const pchs = (q.parts || []).map((x) => x.ch).filter(Boolean);
    const meta = `${p.year} · ${p.school} · ${groupLabel(q)} · ${q.label ?? q.no}`;
    const push = (ch, sec, part, text) =>
      entriesByCh.get(ch)?.push({ p, q, anchor, ch, sec, part, meta, text: plain(text) });
    if (q.ch && new Set(pchs).size <= 1) {
      push(q.ch, q.sec, null, q.en || q.zh || "");
    } else {
      if (q.ch) push(q.ch, q.sec, null, q.en || q.zh || "");
      for (const pt of q.parts || [])
        if (pt.ch) push(pt.ch, pt.sec || null, pt, (pt.en || pt.zh || "").length ? `${pt.label} ${pt.en || pt.zh}` : pt.label);
    }
  }
}
for (const list of entriesByCh.values())
  list.sort((a, b) => (a.sec || "99").localeCompare(b.sec || "99", "zh") || b.p.year - a.p.year);

const CH_CSS = `
.chgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:22px 0 40px}
.chcard{display:block;background:var(--card);border:1px solid var(--border);border-radius:4px;padding:16px 16px 14px;color:inherit;text-decoration:none}
.chcard:hover{border-color:var(--fg)}
.chcard .no{font-family:var(--mono);font-size:12px;color:var(--accent);letter-spacing:.04em}
.chcard h3{font-family:var(--serif);font-size:19px;margin:5px 0 4px;line-height:1.25}
.chcard .en{font-size:12.5px;color:var(--muted,#7b766c)}
.chcard .cnt{margin-top:10px;font-family:var(--mono);font-size:11.5px;color:var(--muted,#7b766c)}
.chlist{margin:18px 0 60px}
.chcard.mixcard{background:var(--sheet);border-style:dashed}
.chcard.mixcard .no{color:var(--accent)}
.mixcard .cnt{color:var(--accent)}
.chsec{margin:30px 0 8px;font-family:var(--serif);font-size:16px;padding-bottom:6px;border-bottom:1px solid var(--border);display:flex;gap:10px;align-items:baseline}
.chsec b{font-family:var(--mono);font-size:12px;color:var(--accent);font-weight:500}
.qrow{display:grid;grid-template-columns:58px 1fr auto;gap:12px;align-items:baseline;padding:11px 4px;border-bottom:1px solid var(--border);text-decoration:none;color:inherit}
.qrow:hover{background:var(--sheet)}
.qrow .sid{font-family:var(--mono);font-size:11.5px;color:var(--muted,#7b766c)}
.qrow .tx{font-size:14px;line-height:1.65}
.qrow .mt{font-family:var(--mono);font-size:11px;color:var(--muted,#7b766c);text-align:right;white-space:nowrap}
.qrow .note{color:var(--accent)}
.notesec{margin:38px 0 20px}
.notefile{margin:0 0 26px}
.nfhd{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:0 0 9px;padding-bottom:5px;border-bottom:1px solid var(--border);font-family:var(--mono);font-size:11.5px;color:var(--muted,#7b766c)}
.nfhd b{color:var(--fg);font-weight:500}
.nfhd .nft{color:var(--ink-2,#4a463f);flex:1;font-family:var(--serif);font-size:13px}
.nfhd .nfc{margin-left:auto}
.notegrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}
.nthumb{padding:0;border:1px solid var(--border);background:var(--card);border-radius:3px;overflow:hidden;cursor:zoom-in;line-height:0;display:block;width:100%}
.nthumb img{width:100%;height:auto;display:block}
.nthumb:hover{border-color:var(--fg)}
.nlink{font-family:var(--mono);font-size:11.5px;color:var(--accent);text-decoration:none;margin-left:14px}
.nidx{display:flex;flex-wrap:wrap;gap:5px;margin:0 0 10px}
.npg{margin:0}
.npgb{display:flex;gap:6px;align-items:flex-start;padding:5px 2px 0;font-family:var(--mono);font-size:10.5px;color:var(--muted,#7b766c);min-height:20px}
.npgn{opacity:.8;line-height:1.6}
.nqs{display:flex;flex-wrap:wrap;gap:4px;flex:1}
.nqs .nq{font-size:10px;padding:0 5px;border-color:transparent;background:var(--sheet,var(--card));color:var(--ink-2,#4a463f)}
.nqs .nq:hover{border-color:var(--fg);background:var(--sheet,var(--card));color:var(--accent)}
.nq{font-family:var(--mono);font-size:11px;color:var(--accent);background:none;border:1px solid var(--border);border-radius:3px;padding:1px 6px;cursor:pointer;line-height:1.5}
.nq:hover{border-color:var(--fg);background:var(--sheet)}
.nmark{position:fixed;background:rgba(255,214,0,.30);border-top:2px solid #f0a800;pointer-events:none;z-index:95;display:none}
.nlb{position:fixed;top:0;left:0;right:0;bottom:0;width:100%;height:100%;overflow:hidden;background:#000;display:none;z-index:90;align-items:center;justify-content:center;padding:0;box-sizing:border-box;touch-action:none}
.nlb.on{display:flex}
.nlb img{max-width:100%;max-height:100%;background:#fff;display:block;transform-origin:0 0;touch-action:none;user-select:none;-webkit-user-drag:none}
.nlb .nbar{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;gap:12px;align-items:center;color:#ddd;font-family:var(--mono);font-size:12px;background:rgba(0,0,0,.5);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:5px 10px 5px 14px;opacity:.45;transition:opacity .18s;white-space:nowrap}
.nlb:hover .nbar,.nlb:active .nbar{opacity:1}
.nlb button{background:none;border:0;color:#e8e6e0;border-radius:999px;padding:3px 9px;cursor:pointer;font-family:var(--mono);font-size:12px}
.nlb button:hover{background:rgba(255,255,255,.16)}
.ncr{position:fixed;top:0;left:0;right:0;bottom:0;width:100%;height:100%;overflow:hidden;background:#000;display:none;z-index:92;align-items:center;justify-content:center;padding:0;box-sizing:border-box;touch-action:none}
.ncr.on{display:flex}
.ncr .crbox{background:#fff;overflow:hidden;max-width:100%;max-height:100%}
.ncr .crimg{background-repeat:no-repeat;background-color:#fff;width:min(860px,calc(100vw - 40px));transform-origin:0 0;touch-action:none}
.ncr .crbar{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;gap:12px;align-items:center;color:#ddd;font-family:var(--mono);font-size:12px;background:rgba(0,0,0,.5);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:5px 10px 5px 14px;max-width:92vw}
.ncr button{background:none;border:0;color:#e8e6e0;border-radius:999px;padding:3px 9px;cursor:pointer;font-family:var(--mono);font-size:12px}
.ncr button:hover{background:rgba(255,255,255,.16)}
@media(max-width:640px){.notegrid{grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:9px}}
.nqsec{margin:34px 0 20px}
.nqgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.nqcard{border:1px solid var(--border);border-radius:4px;background:var(--card);overflow:hidden}
.nqcard>summary{list-style:none;cursor:pointer;display:block}
.nqcard>summary::-webkit-details-marker{display:none}
.nqbox{max-height:168px;overflow:hidden;position:relative;background:#fff}
.nqbox::after{content:"";position:absolute;left:0;right:0;bottom:0;height:46px;background:linear-gradient(to bottom,rgba(255,255,255,0),#fff)}
.nqbox img{display:block;width:100%}
.nqcard[open] .nqbox{max-height:none}
.nqcard[open] .nqbox::after{display:none}
.nqcap{display:flex;align-items:baseline;gap:8px;padding:8px 11px;border-top:1px solid var(--border);font-family:var(--mono);font-size:11px;color:var(--muted,#7b766c)}
.nqcap b{color:var(--accent);font-size:12px}
.nqcap i{margin-left:auto;font-style:normal;color:var(--accent)}
.nqcard[open] .nqcap i::after{content:"▴"}
.nqcap i::after{content:"▾"}
.chip.ch{text-decoration:none}
.cchip{display:inline-block;margin-left:6px;font-family:var(--mono);font-size:10.5px;color:var(--accent);border:1px solid var(--border-strong);border-radius:3px;padding:0 4px;text-decoration:none;vertical-align:1px}
@media(max-width:640px){.qrow{grid-template-columns:1fr;gap:4px}.qrow .mt{text-align:left}}
`;

const chHead = (sub, subEn, pre, cur = "chapters") => header(sub, pre, subEn, cur);

const chaptersIndexHtml = () => `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Chapters · uecmath</title>
${FONTLINK}
${G_CHAPTER.link("../")}</head>
<body data-lang="zh">
${chHead("章节", "Chapters", "../")}
<main><div class="wrap">
  <div class="hero" style="padding-bottom:8px">
    <span class="kicker" data-zh="按课本章节索引" data-en="Indexed by textbook chapter">按课本章节索引</span>
    <h1><span data-lang="zh">从这里，按<span class="mk">章节</span>刷题</span><span data-lang="en">Study <span class="mk">chapter</span> by chapter</span></h1>
    <p data-zh="按课本 35 章的目录归题，点进去是一份题单：只列题干与出处，解答在原卷页。跨章的题会按门槛章拆到各子题上。" data-en="All questions filed under the 35 textbook chapters. Each chapter page is a plain list of stems with their source; solutions stay on the paper pages. Multi-topic parts are split by the chapter you must have studied first.">按课本 35 章的目录归题，点进去是一份题单：只列题干与出处，解答在原卷页。跨章的题会按门槛章拆到各子题上。</p>
  </div>
  <p style="font-family:var(--mono);font-size:12px;margin:-10px 0 20px"><a href="notes.html" style="color:var(--accent)">→ <span data-zh="手写笔记：${notesStats().chapters} 章 ${notesStats().parts} 段 ${notesStats().pages} 页" data-en="Handwritten notes: ${notesStats().chapters} chapters, ${notesStats().parts} parts, ${notesStats().pages} pages">手写笔记：${notesStats().chapters} 章 ${notesStats().parts} 段 ${notesStats().pages} 页</span></a></p>
  <div class="chgrid">
    ${CHAPTERS.map((c) => `<a class="chcard" href="${c.id}.html">
      <span class="no">CH ${String(c.no).padStart(2, "0")}</span>
      <h3>${esc(c.zh)}</h3>
      <div class="en">${esc(c.en)}</div>
      <div class="cnt">${entriesByCh.get(c.no).length} 题 · ${c.sections.length} 小节${notePageCount(c.no) ? ` · 笔记 ${notePageCount(c.no)} 页` : ""}</div>
    </a>`).join("")}${MIXED.length ? `<a class="chcard mixcard" href="mixed.html">
      <span class="no">MIX</span>
      <h3 data-zh="综合复习" data-en="Mixed revision">综合复习</h3>
      <div class="en" data-zh="跨章综合卷的课堂笔记" data-en="Cross-chapter papers, mixed topics">跨章综合卷的课堂笔记</div>
      <div class="cnt">${MIXED.length} <span data-zh="份" data-en="sets">份</span> · ${mixPages} <span data-zh="页" data-en="pages">页</span> →</div>
    </a>` : ""}
  </div>
</div></main>
<footer><div class="wrap" data-zh="章节号取自独中高数课本目录，题目的归章以「做这题之前必须先学到哪一章」为准。" data-en="Chapter numbers follow the UEC textbook contents; a question is filed under the earliest chapter you must have studied to attempt it.">章节号取自独中高数课本目录，题目的归章以「做这题之前必须先学到哪一章」为准。</div></footer>
${LANGJS}
</body></html>`;

/* 归属表里 to:"mix" 的题片：整份跨章卷不拆进单章，改挂综合复习页 */
const MIXQ = NOTES_BELONG.filter((b) => String(b.to) === "mix");
const mixCropHtml = () => {
  if (!MIXQ.length) return "";
  const byDate = new Map();
  for (const b of MIXQ) {
    if (!byDate.has(b.date)) byDate.set(b.date, []);
    byDate.get(b.date).push(b);
  }
  return [...byDate.entries()]
    .sort((a, b) => String(b[0]).localeCompare(String(a[0])))
    .map(([date, arr]) => {
      const pages = new Set(arr.map((x) => x.page)).size;
      const cards = arr
        .slice()
        .sort((a, b) => a.page - b.page || String(a.no).localeCompare(String(b.no), undefined, { numeric: true }))
        .map((it) => {
          const src = `../notes/q/ch${String(it.ch).padStart(2, "0")}`;
          return `<details class="nqcard">
        <summary><div class="nqbox"><img loading="lazy" src="${src}/${it.file}" alt="${esc(date)} p${it.page} ${esc(it.no)}"></div>
        <div class="nqcap"><b>${esc(String(it.no).replace(/_/g, " "))}</b><span>${esc(date)} · p${it.page}</span><i data-zh="看做法" data-en="Working">看做法</i></div></summary>
      </details>`;
        })
        .join("");
      return `<div class="notefile">
      <div class="nfhd"><b>${esc(date)}</b><span class="nft" data-zh="跨章综合卷" data-en="Cross-chapter paper">跨章综合卷</span><span class="nfc">${arr.length} <span data-zh="题" data-en="questions">题</span> · ${pages} <span data-zh="页" data-en="pages">页</span></span></div>
      <div class="nqgrid">${cards}</div>
    </div>`;
    })
    .join("");
};

/* 综合复习页：三份跨章综合卷的笔记，独立成页（页图 notes/mix/） */
const mixedHtml = () => `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mixed revision · uecmath</title>
${FONTLINK}
${G_CHAPTER.link("../")}</head>
<body data-lang="zh">
${chHead("综合复习", "Mixed revision", "../", "notes")}
<main><div class="wrap">
  <div class="crumbs"><a href="notes.html" data-zh="笔记" data-en="Notes">笔记</a> / <span data-zh="综合复习" data-en="Mixed revision">综合复习</span></div>
  <div class="phead">
    <span class="kicker">MIX · ${MIXED.length} <span data-zh="份" data-en="sets">份</span> · ${mixPages} <span data-zh="页" data-en="pages">页</span>${MIXQ.length ? ` · ${MIXQ.length} <span data-zh="题片" data-en="crops">题片</span>` : ""}</span>
    <h1 data-zh="综合复习" data-en="Mixed revision">综合复习</h1>
    <div class="m" data-zh="跨章综合卷 · 课堂笔记" data-en="Cross-chapter papers, notebook scans">跨章综合卷 · 课堂笔记</div>
    <p style="max-width:62ch;font-size:14.5px;line-height:1.9;color:var(--ink-2,#4a463f)" data-zh="这几份是跨越多个章节的综合卷，单章题单收不住，所以单独放在这里。题目仍是英文，解释与批注用华文；点缩图看大图，左右键翻页，Esc 关闭。" data-en="These papers cut across several chapters, so they do not belong to any single chapter list and sit here instead. Questions are in English, the explanations and jottings in Chinese. Tap a thumbnail to enlarge; arrow keys page through, Esc closes.">这几份是跨越多个章节的综合卷，单章题单收不住，所以单独放在这里。题目仍是英文，解释与批注用华文；点缩图看大图，左右键翻页，Esc 关闭。</p>
  </div>
  <section class="notesec" id="notes">
    ${MIXED.map((f) => `<div class="notefile">
      <div class="nfhd"><b>${esc(f.date)}</b>${f.topicZh ? `<span class="nft" data-zh="${esc(f.topicZh)}" data-en="${esc(f.topicEn || "")}">${esc(f.topicZh)}</span>` : ""}<span class="nfc">${f.pages.length} <span data-zh="页" data-en="pages">页</span></span></div>
      ${mixIndexHtml(f)}
      <div class="notegrid">${f.pages.map((pg, i) => `<button class="nthumb" data-full="../notes/mix/${pg}" data-cap="${esc(f.date)} · ${i + 1}/${f.pages.length}"><img loading="lazy" src="../notes/mix/${pg}" alt="${esc(f.date)} p${i + 1}"></button>`).join("")}</div>
    </div>`).join("")}
    ${mixCropHtml()}
  </section>
</div></main>
<footer><div class="wrap" data-zh="综合卷按整卷归档，不拆进单章题单；章内题目仍以章节页为准。" data-en="Mixed papers are kept whole, not split into chapter lists; chapter pages remain the place for single-chapter questions.">综合卷按整卷归档，不拆进单章题单；章内题目仍以章节页为准。</div></footer>
<div class="nlb" id="nlb"><img alt=""><div class="nbar"><button class="nprev">←</button><span class="ncap"></span><button class="nnext">→</button><button class="nzout">−</button><button class="nzin">＋</button><button class="nclose">Esc</button></div></div>
<div class="ncr" id="ncr"><div class="crbox"><div class="crimg"></div></div><div class="crbar"><span class="crcap"></span><button class="crfull">整页</button><button class="crclose">Esc</button></div></div>
<div class="nmark" id="nmark"></div>
<script src="../assets/notes.js?v=12" defer></script>
${LANGJS}
</body></html>`;

/* 手写笔记总页：每章一张卡，点进该章合订本；卡上的小节标签直达该节 */
const notesIndexHtml = () => {
  const st = notesStats();
  const cards = CHAPTERS.map((c) => {
    const bs = booksOfCh(c);
    if (!bs.length) return "";
    const pg = new Set(bs.flatMap((x) => x.list.map((p) => p.file))).size;
    const chips = bs.map((x) => `<a href="${binderHref(c, x.g)}" title="${esc(bookName(c, x.g).zh)}">${x.g === "mix" ? '<span data-lang="zh">综</span><span data-lang="en">Mix</span>' : x.g}<i>${x.list.length}</i></a>`).join("");
    return `<article class="ncard" id="ch-${c.id}" data-c="${c.id}"><a class="ncard-main" href="binder-${c.id}.html"><span class="no">CH ${String(c.no).padStart(2, "0")}</span><h3><span data-lang="zh">${esc(c.zh)}</span><span data-lang="en">${esc(c.en)}</span></h3><span class="meta">${pg} <span data-zh="页" data-en="pp">页</span> · ${bs.length} <span data-zh="段" data-en="parts">段</span></span></a><div class="ncard-secs">${chips}</div></article>`;
  }).join("");
  return `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Notes · uecmath</title>
${FONTLINK}
${G_NOTES.link("../")}<link rel="stylesheet" href="../assets/shelf.css?v=1"></head>
<body data-lang="zh">
${chHead("笔记", "Handwritten notes", "../", "notes")}
<main><div class="wrap">
  <div class="crumbs"><a href="index.html" data-zh="章节" data-en="Chapters">章节</a> / <span data-zh="手写笔记" data-en="Handwritten notes">手写笔记</span></div>
  <div class="phead">
    <span class="kicker">NOTES · ${st.chapters} <span data-zh="章" data-en="chapters">章</span> · ${st.parts} <span data-zh="段" data-en="parts">段</span> · ${st.pages} <span data-zh="页" data-en="pages">页</span></span>
    <h1 data-zh="手写笔记" data-en="Handwritten notes">手写笔记</h1>
    <p class="nsub" data-zh="课堂演算影印，每章合订成一份，从上往下连续看。点章名读整章，点小节号直接跳到那一节；一页讲到好几节时，每个小节都会收这一页；说不清是哪一节的放进「综合」。共 ${CHAPTERS.length} 章，其中 ${st.chapters} 章有笔记。" data-en="Class-work scans, bound into one scroll per chapter. Open a chapter to read it through, or tap a section number to jump straight to it. A page that covers several sections appears in each; unclear ones go to Mixed. ${st.chapters} of ${CHAPTERS.length} chapters have notes.">课堂演算影印，每章合订成一份，从上往下连续看。点章名读整章，点小节号直接跳到那一节；一页讲到好几节时，每个小节都会收这一页；说不清是哪一节的放进「综合」。共 ${CHAPTERS.length} 章，其中 ${st.chapters} 章有笔记。</p>
  </div>
  <a class="ncont" id="ncont" href="#" hidden><span class="k" data-zh="继续阅读" data-en="Continue">继续阅读</span><b id="ncontt"></b><span class="go">→</span></a>
  ${MIXED.length ? `<a class="nmix" href="mixed.html"><b data-zh="综合复习" data-en="Mixed revision">综合复习</b><span data-zh="跨章综合卷的课堂笔记" data-en="Cross-chapter papers, mixed topics">跨章综合卷的课堂笔记</span><span class="go">→</span></a>` : ""}
  <div class="ngrid">${cards}</div>
</div></main>
<footer><div class="wrap" data-zh="同一份笔记若跨章，归到最早出现的那一章；跨章综合卷单独放综合复习。" data-en="A set that spans several chapters is filed under the earliest one; cross-chapter papers live in Mixed revision.">同一份笔记若跨章，归到最早出现的那一章；跨章综合卷单独放综合复习。</div></footer>
<script src="../assets/shelf.js?v=1" defer></script>
${LANGJS}
</body></html>`;
};

/* 笔记题三个折叠区的正文：原稿图 / 提示 / 参考解。
   构建期就把 KaTeX 排好（renderText），运行时只注入 HTML 片段，不在客户端排版。
   骨架页拿它生成 api/<ch>/b<KK>.json；非骨架页直接内联进页面。 */
const nqFoldHtml = (q) => {
  const sol = (q.sol || []).map((s) => `
            <div class="srow">
              ${s.label ? biSpan("slabel", s.label, s.labelEn || "") : ""}
              <div class="stext">${biText(s.text, s.textEn)}</div>
            </div>`).join("");
  const nqimg = q.nq ? `<button type="button" class="nthumb" data-full="../${q.nq}" data-cap="${esc(q.date)} p.${q.page}"><img src="../${q.nq}" alt="${esc(q.date)} p${q.page} 原稿" loading="eager" decoding="async"></button><span class="zoomhint" data-zh="点图放大 · 滚轮或双指缩放" data-en="Click the scan to zoom">点图放大 · 滚轮或双指缩放</span>` : "";
  return { nqimg, hint: q.hint ? biText(q.hint, q.hintEn) : "", sol };
};

/* 笔记题（已排版）：题目在上，解区依次是 原稿图 / hint / 参考解 */
const nqCard = (q, chId = "", idx = 0, bookHref = "") => {
  /* 阶段 2：三个 <details> 正文剥成空骨架（保留 summary 与 .fold-body 结构），
     正文按需从 api/ 桶里取。data-skel="1" 标记空 body；data-lz 给出桶坐标（可反推）。 */
  const skel = SKELETON_CH.has(String(chId));
  const foldBody = (cls, inner) => skel
    ? `<div class="fold-body${cls}" data-skel="1"></div>`
    : `<div class="fold-body${cls}">${inner}</div>`;
  const hasSol = (q.sol || []).length > 0;
  const F = nqFoldHtml(q);
  const lz = skel && chId ? `ch${chId}/${bucketName(idx)}` : "";
  /* 选择题：选项排成两列方框，与试卷题卡同一套 .opts / .opt 样式；ans 有值时给正确项加绿框 + 「答案」chip */
  /* 图形题：笔记题卡也支持 figs（站内 svg），题干下方直接内联展示，不必点开原稿 */
  const figs = (q.figs || []).map((f) => `
            <div class="figbox"><img src="../${f.src}" alt="${esc(f.alt || "题图")}" loading="eager" decoding="async">${hasCaption(f) ? `<span class="figcap">${biText(figZh(f), figEn(f))}</span>` : ""}</div>`).join("");
  /* 数据表：笔记题卡也支持 tab（数组，可多张表），与试卷题卡共用 .ftab 样式 */
  const cellHtml = (c, head) => (c && typeof c === "object")
    ? biText(String(c.zh ?? ""), c.en == null ? "" : String(c.en))
    : renderText(String(c ?? ""));
  const nqTab = (q.tab || []).map((t) => `
            <table class="ftab">
              <thead><tr>${t.head.map((h) => `<th>${cellHtml(h, true)}</th>`).join("")}</tr></thead>
              <tbody>${t.rows.map((r) => `<tr>${r.map((c, i) => i === 0 ? `<th scope="row">${cellHtml(c, false)}</th>` : `<td>${cellHtml(c, false)}</td>`).join("")}</tr>`).join("")}</tbody>
            </table>`).join("");
  const ansIdx = q.ans ? "ABCDE".indexOf(String(q.ans).toUpperCase()) : -1;
  const opts = (q.opts || []).length ? `<ol class="opts">${q.opts.map((o, i) => `
            <li class="opt${i === ansIdx ? " is-answer" : ""}"><span class="mark">${"ABCDE"[i] || i + 1}</span><span class="opt-body">${typeof o === "string" ? renderText(o) : biText(o.zh, o.en)}</span>${i === ansIdx ? '<span class="tag-ans" data-zh="答案" data-en="Key">答案</span>' : ""}</li>`).join("")}
          </ol>` : "";
  const nqAnchor = `nq-${esc(q.date)}-p${q.page}-${esc(q.no)}`;
  const cid = chId || String(q.ch || "").padStart(2, "0");
  const mkKey = `n:${cid}:${q.date}:${q.page}:${q.no}`;
  const stemSrc = String(q.zh || q.en || "");
  let stemPlain = stemSrc.slice(0, 200);
  if ((stemPlain.match(/\$/g) || []).length % 2) stemPlain = stemPlain.slice(0, stemPlain.lastIndexOf("$")).trim() + "…";
  return `<article class="qcard nqtyped" id="${nqAnchor}">
        <header class="qhead">
          <div class="qhead-top">
            <span class="qno">${esc(q.no)}</span>
            <div class="right">
              <button type="button" class="mkbtn" data-mk-key="${esc(mkKey)}" data-mk-label="${esc(q.no)}" data-mk-ch="${cid ? `CH ${cid}` : ""}" data-mk-src="笔记 ${esc(q.date)} p.${q.page}" data-mk-lv="" data-mk-url="chapters/practice-${cid}.html#${nqAnchor}" data-mk-stem="${esc(stemPlain)}" aria-pressed="false" data-zh="错题本" data-en="Mistake">错题本</button>
              ${cid ? `<a class="qlink-pg" href="${bookHref || `${cid}.html`}#${esc(q.date)}-p${Number(q.page)}" data-zh="笔记 p.${q.page} ↗" data-en="Notes p.${q.page} ↗">笔记 p.${q.page} ↗</a>` : ""}
            </div>
          </div>
          <div class="qcolophon">
            <span data-zh="手写笔记" data-en="Handwritten Notes">手写笔记</span>
            <span>·</span><span>${esc(q.date)} · p.${q.page}</span>
            ${q.topicZh ? `<span>·</span>${biSpan("col-topic", q.topicZh, q.topicEn || "")}` : ""}
          </div>
        </header>
        <div class="qbody">
          <p class="stem" data-lang="en">${renderText(q.en)}</p>
          <p class="stem" data-lang="zh">${renderText(q.zh || q.en)}</p>${figs}${nqTab}
          ${opts}
          ${ansIdx >= 0 ? `<div class="tpkeyrow"><button type="button" class="tplink" data-nkey="1" aria-expanded="false" data-zh="对答案" data-en="Show key">对答案</button></div>` : ""}
          ${q.nq ? `<details class="fold nqimg"${skel ? ` data-lz="${lz}" data-nq="${nqAnchor}"` : ""}>
            <summary><span class="fico">▣</span><span class="ftitle" data-zh="老师原稿 · 展开看整段演算" data-en="Teacher's scan · the whole stretch">老师原稿 · 展开看整段演算</span><span class="fchev"></span></summary>
            ${foldBody(" figbox", F.nqimg)}
          </details>` : ""}
          ${q.hint ? `<details class="fold hint"${skel ? ` data-lz="${lz}" data-nq="${nqAnchor}"` : ""}>
            <summary><span class="fico">?</span><span class="ftitle" data-zh="提示 · 卡住了再看" data-en="Hint · open only if stuck">提示 · 卡住了再看</span><span class="fchev"></span></summary>
            ${foldBody("", F.hint)}
          </details>` : ""}
          ${hasSol ? `<details class="fold sol"${skel ? ` data-lz="${lz}" data-nq="${nqAnchor}"` : ""}>
            <summary><span class="fico">=</span><span class="ftitle" data-zh="参考解 · 对了答案再开" data-en="Worked answer">参考解 · 对了答案再开</span><span class="fchev"></span></summary>
            ${foldBody("", F.sol)}
          </details>` : ""}
        </div>
      </article>`;
};

/* 笔记题：题片来自课堂笔记原件（notes/q/chNN/）。按小节归组后写成 chapters/d/<章>-<节>.n.html 片段 */
const nqSliceHtml = (it, c) => {
  const src = `../notes/q/ch${String(it.ch || c.no).padStart(2, "0")}`;
  const tag = it.ch && String(it.ch) !== String(c.no)
    ? `<span>${esc(it.date)} · p${it.page} · <b style="color:var(--gold,#a8802a)">CH${String(it.ch).padStart(2, "0")}</b></span>`
    : `<span>${esc(it.date)} · p${it.page}</span>`;
  return `<details class="nqcard">
      <summary><div class="nqbox"><img loading="lazy" src="${src}/${it.file}" alt="${esc(it.date)} p${it.page} ${esc(it.no)}"></div>
      <div class="nqcap"><b>${esc(it.no.replace(/_\d+$/, "").replace(/_/g, " "))}</b>${tag}<i data-zh="看做法" data-en="Working">看做法</i></div></summary>
    </details>`;
};
/* 本章全部笔记题：已排版的 typed + 还没排版的切图 list */
const noteItemsOf = (c) => {
  const typed = noteTypedOf(c.no);
  const done = new Set(typed.flatMap((t) => [t.file, ...(t.files || [])]).filter(Boolean));
  const movedIn = NOTES_BELONG.filter((b) => String(b.to) === String(c.no) && !done.has(b.file));
  const list = [
    ...noteQOf(c.no)
      .filter((it) => !done.has(it.file) && !BELONG_MAP.has(belongKey(c.no, it.file)))
      .map((it) => ({ ...it, ch: c.no })),
    ...movedIn.map((b) => ({ ...b, ch: b.ch }))]
    .sort((a, b) => `${b.date || ""}${b.page || ""}`.localeCompare(`${a.date || ""}${a.page || ""}`));
  return { typed, list };
};

const chapterHtml = (c) => {
  const groups = chGroups.get(c.no);
  const total = (chData.get(c.no) || []).length;
  const bks = booksOfCh(c);
  const notesBlock = bks.length ? `
  <section class="notesec" id="notes">
    <h2 class="chsec"><b>NOTES</b><span data-zh="本章笔记本" data-en="Notebooks for this chapter">本章笔记本</span>
      <span style="font-family:var(--mono);font-size:11.5px;color:var(--muted,#7b766c);margin-left:auto">${bks.length} <span data-zh="本" data-en="books">本</span> · ${bks.reduce((t, x) => t + x.list.length, 0)} <span data-zh="页" data-en="pages">页</span></span></h2>
    <div class="shelf">${bks.map((x) => bookCardHtml(x)).join("")}</div>
  </section>` : "";

  return `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CH ${c.no} ${esc(c.en)} · uecmath</title>
${FONTLINK}
${G_CHAPTER.link("../")}</head>
<body data-lang="zh">
${chHead(c.zh, c.en, "../")}
<main><div class="wrap">
  <div class="crumbs"><a href="../chapters/index.html" data-zh="章节" data-en="Chapters">章节</a> / CH ${c.no}</div>
  <div class="pkhead">
    <h1 data-zh="${esc(c.zh)}" data-en="${esc(c.en)}">${esc(c.zh)}</h1>
    <p data-zh="勾选要练的小节，只加载选中的题目。" data-en="Tick the sections you want. Only those questions are loaded.">勾选要练的小节，只加载选中的题目。</p>
  </div>
  ${total ? `<div class="pklv" role="group" aria-label="Difficulty">
    <button type="button" data-lv="" aria-pressed="true" data-zh="全部难度" data-en="All levels">全部难度</button>
    <button type="button" data-lv="0" aria-pressed="false" title="较易 / Easier">L1–L2</button>
    <button type="button" data-lv="1" aria-pressed="false" title="中等 / Medium">L3</button>
    <button type="button" data-lv="2" aria-pressed="false" title="较难 / Harder">L4–L5</button>
  </div>
  <div class="pklist">${groups.map((g) => `
    <label class="pkrow${g.items.length || g.nn ? "" : " off"}">
      <input type="checkbox" value="${g.g}" data-n="${g.items.length}" data-m="${g.nn}" data-l="${g.lv.join(",")}"${g.items.length || g.nn ? "" : " disabled"}>
      <b>${g.g === "mix" ? '<span data-lang="zh">综</span><span data-lang="en">Mix</span>' : g.g}</b>
      <span class="pkname"><span data-lang="zh">${esc(g.zh)}</span><span data-lang="en">${esc(g.en)}</span>${g.pts.length ? `<span class="pkpts">${g.pts.map((x) => `<i><span data-lang="zh">${esc(x.zh)}</span><span data-lang="en">${esc(x.en)}</span></i>`).join("")}</span>` : ""}</span>
      <span class="pkct"><em class="pkn">${g.items.length}</em> <span data-zh="考题" data-en="exam">考题</span> · <em class="pkm">${g.nn}</em> <span data-zh="笔记题" data-en="notes">笔记题</span></span>
    </label>`).join("")}
  </div>
  <div class="pkbar">
    <button type="button" id="pkAll" data-zh="全选" data-en="Select all">全选</button>
    <button type="button" id="pkNone" data-zh="清空" data-en="Clear">清空</button>
    <span class="pksum" aria-live="polite"><span data-lang="zh">已选 <b class="pks">0</b> 节 · <b class="pkq">0</b> 考题 · <b class="pkm">0</b> 笔记题</span><span data-lang="en"><b class="pks">0</b> sections · <b class="pkq">0</b> exam · <b class="pkm">0</b> notes</span></span>
    <button type="button" id="pkGo" class="pkgo" disabled data-zh="开始练习 →" data-en="Start →">开始练习 →</button>
  </div>` : '<p class="note" data-zh="这一章暂时没有题。" data-en="No questions in this chapter yet.">这一章暂时没有题。</p>'}
  ${notesBlock}
</div></main>
<footer><div class="wrap">uecmath · CH ${c.no}</div></footer>
<script>
(()=>{
const boxes=[...document.querySelectorAll(".pkrow input")];if(!boxes.length)return;
const KEY="uec-sel-${c.id}";let lv="";
const count=(b)=>lv===""?+b.dataset.n:+b.dataset.l.split(",")[+lv];
const cntM=(b)=>lv===""?+b.dataset.m:0;
const sync=()=>{let ns=0,nq=0,nm=0;
  boxes.forEach(b=>{const n=count(b),m=cntM(b),row=b.closest(".pkrow");row.querySelector(".pkn").textContent=n;row.querySelector(".pkm").textContent=m;b.disabled=!(n+m);row.classList.toggle("off",!(n+m));
    row.classList.toggle("on",b.checked&&!!(n+m));if(b.checked&&(n+m)){ns++;nq+=n;nm+=m;}});
  document.querySelectorAll(".pks").forEach(e=>e.textContent=ns);document.querySelectorAll(".pkq").forEach(e=>e.textContent=nq);document.querySelectorAll(".pkm").forEach(e=>{if(e.closest(".pksum"))e.textContent=nm});
  document.getElementById("pkGo").disabled=!(nq+nm);};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(boxes.filter(b=>b.checked).map(b=>b.value)))}catch{}};
try{const sel=JSON.parse(localStorage.getItem(KEY)||"[]");boxes.forEach(b=>b.checked=sel.includes(b.value))}catch{}
boxes.forEach(b=>b.addEventListener("change",()=>{save();sync()}));
document.getElementById("pkAll").onclick=()=>{boxes.forEach(b=>{if(!b.disabled)b.checked=true});save();sync()};
document.getElementById("pkNone").onclick=()=>{boxes.forEach(b=>b.checked=false);save();sync()};
document.querySelectorAll(".pklv button").forEach(x=>x.onclick=()=>{lv=x.dataset.lv;document.querySelectorAll(".pklv button").forEach(y=>y.setAttribute("aria-pressed",String(y===x)));sync()});
document.getElementById("pkGo").onclick=()=>{const sel=boxes.filter(b=>b.checked&&!b.disabled).map(b=>b.value);
  location.href="practice-${c.id}.html?s="+sel.join(",")+(lv===""?"":"&lv="+["12","3","45"][+lv]);};
sync();
})();
</script>
${LANGJS}
</body></html>`;
};

/* ---------- 按章切分（Topical 视图用，数据内联进各章页面） ---------- */
const chData = new Map(CHAPTERS.map((c) => [c.no, []]));
for (const [ch, list] of entriesByCh) {
  for (const e of list) {
    const q = e.q, pt = e.part;
    chData.get(ch).push({
      a: e.anchor, s: e.p.slug, y: e.p.year, sc: e.p.school, scEn: e.p.schoolEn || e.p.school,
      lv: e.p.level || "", pp: e.p.paper, sec: e.sec || "", lb: q.label ?? q.no, pl: pt ? pt.label : "",
      tz: q.topicZh, te: q.topicEn, mk: (pt && pt.marks) || q.marks || "", pg: q.page,
      en: q.en || "", zh: q.zh || "", op: q.options || [], an: q.options ? q.answer : null,
      tbl: q.table || null,
      fig: q.figure ? { ...q.figure, ...(figDims(e.p.slug, q.figure.src) || {}) } : null,
      parts: (q.parts || []).map((x) => ({ l: x.label, en: x.en || "", zh: x.zh || "", mk: x.marks || "", ch: x.ch || null, sec: x.sec || "", tbl: x.table || null })),
      hint: q.hint || "", hintEn: q.hintEn || "", alt: q.alt || null, sol: q.solution || [],
      st: q.status || "", iss: q.issue || "", issEn: q.issueEn || "",
      bz: diffOf(q, e.p.slug, e.anchor).zh, be: diffOf(q, e.p.slug, e.anchor).en,
    });
  }
}

const BUCKET_SIZE = 10;
const bucketName = (i) => `b${String(Math.floor(i / BUCKET_SIZE)).padStart(2, "0")}`;
const SKELETON_CH = new Set(CHAPTERS.map((c) => String(c.id)));
/* ---------- 小节归属（data/sections.json 补原数据缺的标签）与按节数据文件 ---------- */
const SECDATA = existsSync(join(ROOT, "data", "sections.json")) ? read("data/sections.json") : { items: {}, pages: {} };
const plainName = (t) => String(t || "").replace(/\$/g, "").replace(/\^\{(\w+)\}/g, "^$1");
const chGroups = new Map();
const chNotesInfo = new Map();
for (const c of CHAPTERS) {
  const list = chData.get(c.no) || [];
  const valid = new Set(c.sections.map((x) => x.no));
  const mixPts = new Map();
  list.forEach((q, i) => {
    q.i = i;
    if (valid.has(String(q.sec))) { q.g = String(q.sec); return; }
    const hit = SECDATA.items[`q:${q.s}/${q.a}${q.pl ? "#" + q.pl : ""}`];
    q.g = hit && valid.has(hit.sec) ? hit.sec : "mix";
    if (q.g === "mix") for (const n of (hit && hit.pts) || []) mixPts.set(n, (mixPts.get(n) || 0) + 1);
  });
  /* 笔记题归组：已排版的按 sections.json；未排版切图跟同页已排版题走，其次看原稿页分类，最后进综合复习 */
  const { typed: nTyped, list: nList } = noteItemsOf(c);
  const nGroup = new Map(), pageVotes = new Map();
  nTyped.forEach((t, i) => {
    const hit = SECDATA.items[`n:${c.no}:${t.file || ""}:${t.date}:${t.page}:${t.no}`];
    const g = hit && valid.has(hit.sec) ? hit.sec : "mix";
    nGroup.set(t, g);
    if (g === "mix") for (const n of (hit && hit.pts) || []) mixPts.set(n, (mixPts.get(n) || 0) + 1);
    const pk = `${t.date}|${Number(t.page)}`;
    if (!pageVotes.has(pk)) pageVotes.set(pk, new Map());
    pageVotes.get(pk).set(g, (pageVotes.get(pk).get(g) || 0) + 1);
  });
  const sliceGroup = (it) => {
    const v = pageVotes.get(`${it.date}|${Number(it.page)}`);
    if (v) { const top = [...v.entries()].filter(([g]) => g !== "mix").sort((a, b) => b[1] - a[1])[0]; if (top) return top[0]; }
    const pg = SECDATA.pages[`${it.ch || c.no}/${it.date}-p${String(it.page).padStart(2, "0")}.webp`];
    return pg && pg.length === 1 && valid.has(pg[0]) ? pg[0] : "mix";
  };
  const nSliceG = new Map(nList.map((it) => [it, sliceGroup(it)]));
  chNotesInfo.set(c.no, { pageVotes, nSliceG });
  const defs = [...c.sections.map((x) => ({ g: x.no, zh: plainName(x.zh), en: plainName(x.en) })), { g: "mix", zh: "综合复习", en: "Mixed review" }];
  chGroups.set(c.no, defs.map((d) => {
    const items = list.filter((q) => q.g === d.g);
    const lv = [0, 0, 0];
    for (const q of items) {
      const n = Number((String(q.bz).match(/L(\d)/) || [])[1] || 0);
      if (n >= 1 && n <= 2) lv[0]++; else if (n === 3) lv[1]++; else if (n >= 4) lv[2]++;
    }
    const pts = d.g === "mix"
      ? [...mixPts.entries()].sort((a, b) => b[1] - a[1]).slice(0, 4).map(([no]) => c.sections.find((x) => x.no === no)).filter(Boolean)
      : [];
    const json = JSON.stringify(items);
    const tcards = nTyped.filter((t) => nGroup.get(t) === d.g);
    const scards = nList.filter((it) => nSliceG.get(it) === d.g);
    const nhtml = tcards.map((t) => nqCard(t, c.id, nTyped.indexOf(t), `book-${c.id}-${d.g}.html`)).join("") + (scards.length ? `<div class="nqgrid">${scards.map((it) => nqSliceHtml(it, c)).join("")}</div>` : "");
    const nn = tcards.length + scards.length;
    return { ...d, items, lv, pts, json, h: createHash("sha1").update(json).digest("hex").slice(0, 8), nn, nhtml, nh: createHash("sha1").update(nhtml).digest("hex").slice(0, 8) };
  }).filter((d) => d.g !== "mix" || d.items.length || d.nn));
}

/* ---------- 笔记本：每个小节一本（含综合复习），页面按内容归到对应小节，挂错章的页放进正确的章 ---------- */
const BOOKS = new Map(); // `${章号}|${节}` → { c, g, pages: Map(页key → 页) }
{
  const secCh = new Map(); // 小节号 → 章
  for (const c of CHAPTERS) for (const x of c.sections) secCh.set(x.no, c);
  const put = (c, g, page) => {
    const key = `${c.no}|${g}`;
    if (!BOOKS.has(key)) BOOKS.set(key, { c, g, pages: new Map() });
    BOOKS.get(key).pages.set(`${page.d}-p${page.n}`, page);
  };
  for (const c of CHAPTERS) {
    const info = chNotesInfo.get(c.no);
    const typed = noteTypedOf(c.no);
    for (const f of NOTES[c.no] || []) {
      for (const pg of f.pages) {
        const n = Number((pg.match(/-p(\d+)/) || [])[1] || 0);
        const page = { ch: c.no, file: pg, d: f.date, n, topicZh: f.topicZh || "", topicEn: f.topicEn || "", qs: typed.filter((t) => t.date === f.date && Number(t.page) === n) };
        const targets = new Set();
        const votes = info && info.pageVotes.get(`${f.date}|${n}`);
        if (votes) for (const g of votes.keys()) targets.add(`${c.no}|${g}`);
        const entry = SECDATA.pages[`${c.no}/${pg}`];
        if (entry && (!votes || [...votes.keys()].every((g) => g === "mix"))) {
          for (const sno of entry) {
            if (sno.endsWith(".mix")) targets.add(`${c.no}|mix`);
            else if (secCh.has(sno)) targets.add(`${secCh.get(sno).no}|${sno}`);
          }
        }
        if (info) for (const [it, g] of info.nSliceG) if (it.date === f.date && Number(it.page) === n) targets.add(`${c.no}|${g}`);
        if (!targets.size) targets.add(`${c.no}|mix`);
        for (const t of targets) {
          const [no, g] = [Number(t.split("|")[0]), t.split("|")[1]];
          put(CHAPTERS.find((x) => x.no === no), g, page);
        }
      }
    }
  }
  for (const b of BOOKS.values()) b.list = [...b.pages.values()].sort((x, y) => `${x.d}${String(x.n).padStart(3, "0")}`.localeCompare(`${y.d}${String(y.n).padStart(3, "0")}`));
}
/* 笔记题卡片里的「笔记 p.N ↗」：直连合订本对应小节的那一页。
   目标页不在该节、或该章没有这一节的合订本时，退到合订本顶部，绝不指向不存在的锚点。 */
for (const c of CHAPTERS) for (const d of chGroups.get(c.no) || []) {
  if (!d.nn) continue;
  d.nhtml = d.nhtml.replace(/href="book-([^"-]+)-([^"]+)\.html#([^"]+)"/g, (_, id, g, k) => {
    const bk = BOOKS.get(`${c.no}|${g}`);
    if (!bk) return `href="binder-${id}.html"`;
    return bk.pages.has(k) ? `href="binder-${id}.html#s-${g}-${k}"` : `href="binder-${id}.html#s-${g}"`;
  });
  d.nh = createHash("sha1").update(d.nhtml).digest("hex").slice(0, 8);
}
/* 笔记总口径：一律从合订本数据算出，首页入口、书架页、合订本共用，不再各算各的 */
const notesStats = () => {
  const bs = [...BOOKS.values()];
  const chs = new Set(bs.map((x) => x.c.no));
  const pages = new Set(bs.flatMap((x) => x.list.map((p) => `${p.ch}/${p.file}`)));
  return { chapters: chs.size, parts: bs.length, pages: pages.size };
};
const bookName = (c, g) => g === "mix" ? { zh: "综合复习", en: "Mixed review" } : (() => { const x = c.sections.find((y) => y.no === g) || { zh: g, en: g }; return { zh: plainName(x.zh), en: plainName(x.en) }; })();
const booksOfCh = (c) => [...c.sections.map((x) => x.no), "mix"].map((g) => BOOKS.get(`${c.no}|${g}`)).filter(Boolean);
const binderHref = (c, g, pre = "") => `${pre}binder-${c.id}.html${g ? `#s-${g}` : ""}`;
const bookCardHtml = (b, pre = "") => {
  const nm = bookName(b.c, b.g);
  return `<a class="book" href="${binderHref(b.c, b.g, pre)}"><b class="bno">${b.g === "mix" ? '<span data-lang="zh">综</span><span data-lang="en">Mix</span>' : b.g}</b><span class="bnm"><span data-lang="zh">${esc(nm.zh)}</span><span data-lang="en">${esc(nm.en)}</span></span><span class="bpg">${b.list.length} <span data-zh="页" data-en="pp">页</span></span></a>`;
};
/* 旧的 book-<章>-<节>.html：只留一个跳转页，旧链接（含 #日期-pN 深链）带着锚点进合订本 */
const bookStubHtml = (b) => {
  const to = `binder-${b.c.id}.html`;
  const nm = bookName(b.c, b.g);
  return `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${g0(b.g)}${esc(nm.en)} · Notes · uecmath</title>
<meta name="robots" content="noindex"><link rel="canonical" href="${SITE}/chapters/${to}">
<noscript><meta http-equiv="refresh" content="0;url=${to}#s-${b.g}"></noscript>
<script>(function(){var h=location.hash.slice(1);location.replace("${to}#s-${b.g}"+(h&&h.indexOf("s-")!==0?"-"+h:""))})()</script></head>
<body><p style="font:15px sans-serif;padding:24px"><a href="${to}#s-${b.g}">→ 笔记合订本 · Notes binder</a></p></body></html>`;
};
const g0 = (g) => (g === "mix" ? "" : g + " ");
/* 一章一份合订本：每个小节自成一段，页连续往下排；同一页涉及多个小节时各出现一次并标注 */
const binderHtml = (c) => {
  const books = booksOfCh(c);
  const where = new Map(); /* 页键 → 出现的小节 */
  for (const b of books) for (const p of b.list) {
    const k = `${p.d}-p${p.n}`;
    if (!where.has(k)) where.set(k, []);
    where.get(k).push(b.g);
  }
  const uniq = where.size;
  const total = books.reduce((s, b) => s + b.list.length, 0);
  const pre = `../notes/ch${String(c.no).padStart(2, "0")}/`;
  const secLb = (b) => {
    const nm = bookName(c, b.g);
    return { no: b.g === "mix" ? ["综", "Mix"] : [b.g, b.g], zh: nm.zh, en: nm.en };
  };
  const nav = books.map((b) => {
    const lb = secLb(b);
    return `<a href="#s-${b.g}" data-g="${b.g}"><b><span data-lang="zh">${lb.no[0]}</span><span data-lang="en">${lb.no[1]}</span></b><span class="bd-nm"><span data-lang="zh">${esc(lb.zh)}</span><span data-lang="en">${esc(lb.en)}</span></span><i>${b.list.length}</i></a>`;
  }).join("");
  let idx = 0;
  const secs = books.map((b) => {
    const lb = secLb(b);
    const grp = (chGroups.get(c.no) || []).find((x) => x.g === b.g);
    const pts = (grp && grp.pts) || [];
    const hasPractice = grp && (grp.items.length || grp.nn);
    let lastD = null;
    const figs = b.list.map((p, i) => {
      const k = `${p.d}-p${p.n}`;
      const rel = `notes/ch${String(p.ch).padStart(2, "0")}/${p.file}`;
      const dim = webpSize(rel);
      const also = where.get(k).filter((x) => x !== b.g);
      const qs = p.qs.map((t) => `<a href="practice-${c.id}.html#nq-${t.date}-p${t.page}-${t.no}">→ ${esc(String(t.no))}</a>`).join("");
      let head = "";
      if (p.d !== lastD) {
        lastD = p.d;
        const tz = p.topicZh, te = p.topicEn;
        head = `<div class="bd-set"><b>${esc(p.d)}</b>${tz ? `<span data-zh="${esc(tz)}" data-en="${esc(te || tz)}">${esc(tz)}</span>` : ""}</div>`;
      }
      idx++;
      return `${head}<figure class="bd-pg" id="s-${b.g}-${k}" data-k="${k}"><button type="button" class="bd-open" data-h="../notes2x/ch${String(p.ch).padStart(2, "0")}/${p.file}" aria-label="${esc(k)}"><img src="../${rel}" alt="${esc(p.d)} p${p.n}" loading="lazy" decoding="async"${dim ? ` width="${dim.w}" height="${dim.h}"` : ""}></button><figcaption><span class="bd-cap">${esc(p.d)} · p.${p.n}</span><span class="bd-ix">${i + 1} / ${b.list.length}</span>${also.length ? `<span class="bd-also"><span data-zh="也见于" data-en="Also in">也见于</span> ${also.map((x) => (x === "mix" ? "综合" : x)).join(" · ")}</span>` : ""}${qs ? `<span class="bd-q">${qs}</span>` : ""}</figcaption></figure>`;
    }).join("");
    return `<section class="bd-sec" id="s-${b.g}" data-g="${b.g}">
  <header class="bd-sh"><h2><b>${b.g === "mix" ? "" : b.g}</b><span data-lang="zh">${esc(lb.zh)}</span><span data-lang="en">${esc(lb.en)}</span></h2><i>${b.list.length} <span data-zh="页" data-en="pp">页</span></i>${hasPractice ? `<a class="bd-prac" href="practice-${c.id}.html?s=${b.g}" data-zh="练习本节题 →" data-en="Practise →">练习本节题 →</a>` : ""}</header>
  ${b.g === "mix" && pts.length ? `<div class="bkpts"><span data-zh="主要知识点" data-en="Main topics">主要知识点</span>${pts.map((x) => `<i><span data-lang="zh">${esc(x.zh)}</span><span data-lang="en">${esc(x.en)}</span></i>`).join("")}</div>` : ""}
  ${figs}
</section>`;
  }).join("\n");
  return `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CH ${c.no} ${esc(c.en)} · Notes binder · uecmath</title>
${FONTLINK}
<script>try{var z=localStorage.getItem("uecmath-bd-zoom");if(/^(fit|125|150|200)$/.test(z))document.documentElement.dataset.bdz=z}catch(e){}</script>
${G_NOTES.link("../")}<link rel="stylesheet" href="../assets/binder.css?v=4"></head>
<body data-lang="zh" data-bd-ch="${c.id}">
${chHead("笔记", "Handwritten notes", "../", "notes")}
<main><div class="wrap">
  <div class="crumbs"><a href="notes.html" data-zh="笔记" data-en="Notes">笔记</a> / CH ${c.no}</div>
  <div class="phead">
    <span class="kicker">CH ${String(c.no).padStart(2, "0")} · <span data-zh="笔记合订本" data-en="Notes binder">笔记合订本</span> · ${uniq} <span data-zh="页" data-en="pages">页</span> · ${books.length} <span data-zh="段" data-en="parts">段</span></span>
    <h1><span data-lang="zh">${esc(c.zh)}</span><span data-lang="en">${esc(c.en)}</span></h1>
    ${total > uniq ? `<p class="bd-note" data-zh="同一页涉及多个小节时，在每个小节里各出现一次（共 ${uniq} 页原稿，展示 ${total} 页次）" data-en="A page that touches several sections appears once in each (${uniq} source pages, ${total} shown)">同一页涉及多个小节时，在每个小节里各出现一次（共 ${uniq} 页原稿，展示 ${total} 页次）</p>` : ""}
  </div>
  <div class="bd">
    <nav class="bd-nav" id="bdnav" aria-label="小节" data-aria-zh="小节目录" data-aria-en="Sections"><div class="bd-nav-h" data-zh="小节" data-en="Sections">小节</div>${nav}</nav>
    <div class="bd-main">
      <div class="bd-tools" role="toolbar" aria-label="阅读" data-aria-zh="阅读工具" data-aria-en="Reader tools">
        <span class="bd-here" id="bdhere" aria-live="off"></span>
        <span class="bd-zs"><span class="bd-zl" data-zh="页宽" data-en="Width">页宽</span>
          <button type="button" data-z="fit" aria-pressed="true"><span data-zh="适合" data-en="Fit">适合</span></button><button type="button" data-z="125" aria-pressed="false">125%</button><button type="button" data-z="150" aria-pressed="false">150%</button><button type="button" data-z="200" aria-pressed="false">200%</button></span>
      </div>
      <div class="bd-scroll"><div class="bd-col">
${secs}
      </div></div>
    </div>
  </div>
</div></main>
<button type="button" class="bd-fab" id="bdfab" aria-controls="bdnav" aria-expanded="false"><span data-zh="目录" data-en="Index">目录</span> <b id="bdfabg"></b></button>
<div class="bd-veil" id="bdveil" hidden></div>
<footer><div class="wrap">uecmath · CH ${c.no}</div></footer>
<script src="../assets/binder.js?v=3" defer></script>
${LANGJS}
</body></html>`;
};

/* ---------- Topical 练习页（一章一页，左目录右逐题） ---------- */
const TP_CSS = `
.nqtyped:not(.revealed) .opt.is-answer{border-color:var(--line)}
.nqtyped:not(.revealed) .opt.is-answer .mark{color:inherit;font-weight:inherit}
.nqtyped:not(.revealed) .tag-ans{display:none}
#tpch .kicker,.tpqcard .dlv-tag{font-family:var(--sans);font-variant-numeric:tabular-nums}
.tpsep{width:1px;height:20px;background:var(--line);margin:0 4px;align-self:center}
.tpnotes{margin-top:18px}.tpnotes[hidden]{display:none}
.tpnhd{display:flex;align-items:baseline;gap:8px;margin:0 0 10px;font:600 13px var(--sans);color:var(--muted)}
.tpnhd i{font:500 11.5px var(--mono);font-style:normal;margin-left:auto}
@media (prefers-reduced-motion:no-preference){.tpload{opacity:0;animation:tpshow 0s .3s forwards}@keyframes tpshow{to{opacity:1}}.tpsk i{animation:tppulse 1.4s ease-in-out infinite}@keyframes tppulse{50%{opacity:.55}}}
.tpsk{display:grid;gap:10px;max-width:560px;margin:22px auto 0}.tpsk i{display:block;height:64px;border-radius:6px;background:var(--line);opacity:.8}
.tpload{text-align:center;padding:48px 16px;background:var(--surface);border:1px solid var(--line);border-radius:6px}
.tpload h2{margin:0;font-size:18px}.tpload .track{display:block;max-width:320px;height:4px;margin:18px auto 10px;background:var(--line);border-radius:2px;overflow:hidden}
.tpload .fill{display:block;height:4px;width:0;background:var(--ink);transition:width .2s ease}
.tpload p{margin:0;font-size:12.5px;color:var(--muted)}
.tpload button{margin-top:14px;border:1px solid var(--ink);background:var(--ink);color:var(--bg);border-radius:6px;padding:8px 16px;cursor:pointer}
.tpwrap{max-width:760px;margin:0 auto;padding:0 20px}
.tpside{position:sticky;top:0;align-self:start;max-height:100vh;overflow:auto;padding:16px 14px 60px 0;border-right:1px solid var(--border);scrollbar-width:thin}
.tpheadbar{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:16px 0 2px;font-family:var(--mono);font-size:11px;color:var(--muted)}
.tphead{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px;font-family:var(--mono);font-size:11px;color:var(--muted)}
.tpback{color:var(--accent);text-decoration:none}
.tpitem>a{display:grid;grid-template-columns:28px 1fr auto;gap:8px;align-items:baseline;padding:7px 6px;border-radius:3px;text-decoration:none;color:var(--body);font-size:13.5px;line-height:1.45}
.tpitem>a b{font-family:var(--mono);font-size:11px;color:var(--faint);font-weight:500}
.tpitem>a i{font-family:var(--mono);font-size:10.5px;font-style:normal;color:var(--faint)}
.tpitem.on>a{background:var(--ink);color:var(--bg)}
.tpitem.on>a b,.tpitem.on>a i{color:var(--bg);opacity:.75}
.tpitem>a:hover{background:var(--card)}
.tpsecs{margin:6px 0 14px 34px;border-left:1px solid var(--border);padding-left:10px}
.tpsec{margin:2px 0}
.tpsech{display:grid;grid-template-columns:36px 1fr auto;gap:6px;align-items:baseline;width:100%;background:none;border:0;padding:4px 0;text-align:left;cursor:pointer;font-size:12.5px;color:var(--muted)}
.tpsech b{font-family:var(--mono);font-size:10.5px;color:var(--accent);font-weight:500}
.tpsech i{font-family:var(--mono);font-size:10px;font-style:normal;color:var(--faint)}
.tpqs{display:none;flex-wrap:wrap;gap:4px;padding:2px 0 8px}
.tpsec.open .tpqs{display:flex}
.tpq{font-family:var(--mono);font-size:11px;text-decoration:none;color:var(--body);border:1px solid var(--border);border-radius:3px;padding:2px 5px;line-height:1.4}
.tpq small{font-size:9px;opacity:.7;margin-left:2px}
.tpq:hover{border-color:var(--accent);color:var(--accent)}
.tpq.on{background:var(--accent);border-color:var(--accent);color:#fff}
.tpq.done{border-color:var(--ink);color:var(--ink);background:var(--card)}
.tpq.done::after{content:"✓";margin-left:3px}
.tpmain{padding:22px 0 80px;min-width:0}
.tpqhead{display:flex;justify-content:space-between;gap:14px;align-items:flex-start;flex-wrap:wrap;margin-bottom:12px}
.tpqno-inline{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.tpqno-inline .qno-idx{font-family:var(--mono);font-size:11px;color:var(--faint);letter-spacing:.04em}
.tpqno-inline .qno-idx::after{content:"·";margin-left:8px;color:var(--faint)}
.tpqno-inline b{font-family:var(--serif);font-size:22px;font-weight:400;line-height:1.1;color:var(--ink)}
.tpqno-inline b small{font-size:14px;color:var(--muted);margin-left:2px}
.tpqno-inline .qno-tag{font-family:var(--mono);font-size:11px;color:var(--faint);margin-right:2px}
.tpqno-inline .qmarks-inline{font-family:var(--mono);font-size:11px;font-style:normal;color:var(--faint)}
.tpqno-inline .qmarks-inline::before{content:"·";margin-right:6px;color:var(--faint)}
.tpqno span{font-family:var(--mono);font-size:11px;color:var(--faint);letter-spacing:.04em}
.tpqno b{display:block;font-family:var(--serif);font-size:30px;font-weight:400;line-height:1.15;margin-top:2px}
.tpqno b small{font-size:15px;color:var(--muted);margin-left:6px}
.tpqno em{font-family:var(--mono);font-size:11px;font-style:normal;color:var(--faint)}
.tpqmeta{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.tpdone{cursor:pointer;background:none;font:inherit}
.tpdone.on{border-color:var(--ink);color:var(--ink);background:var(--hi)}
.tpcard{background:var(--card);border:1px solid var(--border);border-radius:var(--r-md,10px);padding:22px 22px 18px;box-shadow:none}
.tpstem{font-size:15px;line-height:1.95;color:var(--ink);margin:0 0 12px}
.tpopts{list-style:none;padding:0;margin:14px 0 0}
.tpo{display:flex;gap:10px;padding:8px 10px;border:1px solid var(--border);border-radius:3px;margin-bottom:6px;font-size:14px;line-height:1.8}
.tpo .tpk{font-family:var(--mono);font-size:11px;color:var(--faint)}
.tpo.ans{border-color:var(--ok);background:var(--ok-soft)}
.tpqcard.revealed .tpo.ans{border-color:var(--ok)}
.tpo .tag-ans[hidden]{display:none}
.tppart{margin:4px 0 8px}
.tpfig{margin:10px 0 6px;text-align:center}
.tpfig img{max-width:100%;height:auto;background:var(--sheet);border:1px solid var(--border);border-radius:3px}
.tpfig figcaption{font-size:12px;color:var(--faint);margin-top:6px}
.tpask{margin:18px 0 10px}
.tpask label{display:block;font-family:var(--mono);font-size:10.5px;color:var(--faint);margin-bottom:5px;letter-spacing:.03em}
.tpask textarea{width:100%;border:1px solid var(--border-strong);border-radius:3px;padding:9px 11px;font:14px/1.7 "Hanken Grotesk",system-ui,sans-serif;background:var(--sheet);color:var(--ink);resize:vertical}
.tpbtns{display:flex;gap:8px;flex-wrap:wrap;margin-top:4px}
.tpbtns .btn,.tpnav .btn{border:1px solid var(--border-strong);background:var(--sheet);color:var(--ink);border-radius:3px;padding:7px 14px;font-size:13px;cursor:pointer}
.tpbtns .btn:hover,.tpnav .btn:hover{border-color:var(--ink)}
.tpbtns .btn:disabled,.tpnav .btn:disabled{opacity:.38;cursor:default}
.tpnav{display:flex;justify-content:space-between;margin-top:20px;gap:10px}
.btn.primary{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.tpblock{margin:0 0 34px;scroll-margin-top:calc(57px + var(--tpbar-h,72px) + 14px)}
.tpblock+.tpblock{border-top:1px solid var(--border);padding-top:26px}
.tpsechd{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:0 0 14px;padding-bottom:8px;border-bottom:2px solid var(--ink);font-family:var(--serif);font-weight:400;font-size:20px;color:var(--ink)}
.tpsechd b{font-family:var(--mono);font-size:12px;color:var(--accent);font-weight:500}
.tpsechd i{font-family:var(--mono);font-size:11px;font-style:normal;color:var(--faint);margin-left:auto}
.tpqcard{scroll-margin-top:calc(57px + var(--tpbar-h,72px) + 14px)}
.nlb{position:fixed;top:0;left:0;right:0;bottom:0;width:100%;height:100%;overflow:hidden;background:#000;display:none;z-index:90;align-items:center;justify-content:center;padding:0;box-sizing:border-box;touch-action:none}
.nlb.on{display:flex}
.nlb img{max-width:100%;max-height:100%;background:#fff;display:block;transform-origin:0 0;touch-action:none;user-select:none;-webkit-user-drag:none}
.nlb .nbar{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;gap:12px;align-items:center;color:#ddd;font-family:var(--mono);font-size:12px;background:rgba(0,0,0,.5);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:5px 12px;opacity:.35;transition:opacity .2s}
.nlb:hover .nbar,.nlb:active .nbar{opacity:1}
.nlb button{background:none;border:0;color:#e8e6e0;border-radius:999px;padding:3px 9px;cursor:pointer;font-family:var(--mono);font-size:12px}
.nlb button:hover{background:rgba(255,255,255,.16)}
.nthumb{padding:0;border:0;background:none;display:block;width:100%;line-height:0;cursor:zoom-in}
.nthumb img{width:100%;height:auto;display:block}
.zoomhint{display:block;margin-top:7px;text-align:right;font-family:var(--mono);font-size:11px;color:var(--faint);letter-spacing:.02em}
.tpqcard+.tpqcard{margin-top:18px}
.tpqsrc{display:block;font-family:var(--mono);font-size:11px;font-style:normal;color:var(--faint);margin-top:5px}
.tpkeyrow{display:flex;justify-content:flex-end;margin:10px 0 0}
.tplink{background:none;border:0;border-bottom:1px dashed var(--accent-line);padding:1px 0;font-size:12px;color:var(--accent);cursor:pointer;font-family:inherit}
.tplink:hover{border-bottom-color:var(--accent)}
.tpqcard .fold{margin-top:12px}
.tpqcard .fold+.fold{margin-top:8px}
#tpmore details{margin-top:10px}
@media(max-width:860px){
  .tpwrap{grid-template-columns:1fr;gap:0}
  .tpside{position:static;max-height:none;border-right:0;border-bottom:1px solid var(--border);padding-right:0;margin-bottom:16px}
  .tplist{max-height:260px;overflow:auto}
}
/* ---- S2：学生视角练习页（进度条 / 小节 chips / 题头 / 已做） ---- */
html{scroll-padding-top:0}
.tpwrap{--dur-fast:150ms;--dur:220ms;--ease:cubic-bezier(.2,.7,.2,1)}
.tpbar{position:sticky;top:57px;z-index:15;margin:0 -20px 16px;padding:9px 20px 10px;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.tpprog{display:flex;align-items:center;gap:12px;font:500 12px var(--sans);color:var(--muted)}
.tpprogtxt{flex:none;white-space:nowrap}
.tpprogtxt b{font-weight:600;color:var(--ink);font-variant-numeric:tabular-nums}
.tpprog .track{flex:1;height:4px;border-radius:999px;background:var(--line);overflow:hidden}
.tpprog .fill{display:block;height:100%;width:0;background:var(--ink);border-radius:inherit;transition:width var(--dur) var(--ease)}
.tpchips{--fl:0px;--fr:0px;display:flex;gap:6px;margin-top:8px;overflow-x:auto;scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,transparent,#000 var(--fl),#000 calc(100% - var(--fr)),transparent);mask-image:linear-gradient(90deg,transparent,#000 var(--fl),#000 calc(100% - var(--fr)),transparent)}
.tpchips.more{--fr:34px}.tpchips.less{--fl:34px}
.tpchip i em,.tpsechd i em{font-style:normal;font-size:.88em;color:var(--faint);margin-left:4px}
.tpchips::-webkit-scrollbar{display:none}
.tpchip{flex:none;display:inline-flex;align-items:baseline;gap:6px;padding:3px 10px;border:1px solid var(--line);border-radius:var(--r-sm);font:500 12.5px var(--sans);color:var(--body);text-decoration:none;white-space:nowrap;transition:background var(--dur-fast) var(--ease),border-color var(--dur-fast) var(--ease),color var(--dur-fast) var(--ease)}
.tpchip b{font:500 11.5px var(--mono);color:var(--faint)}
.tpchip i{font:400 11px var(--mono);font-style:normal;color:var(--faint)}
.tpchip:hover{border-color:var(--line-strong);color:var(--ink)}
.tpchip.on{background:var(--subtle);border-color:var(--line-strong);color:var(--ink)}
.tpchip[hidden]{display:none}
.tpchip:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
.tpqhead{flex-direction:column;align-items:stretch;gap:6px}
.tpqhead .qhead-top{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.tpqmeta{flex-wrap:nowrap}
.tpqno-inline b{display:inline-flex;align-items:baseline;padding:3px 10px;border-radius:var(--r-sm);background:var(--subtle);font:600 14px var(--sans);color:var(--ink);line-height:1.3}
.tpqno-inline .qno-tag{font:inherit;color:var(--muted);margin-right:1px}
.tpqno-inline b small{font:500 12px var(--sans);color:var(--muted);margin-left:3px}
.tpqcard .qcolophon{font:400 12.5px/1.6 var(--sans);color:var(--muted)}
.tpqcard .qcolophon .dlv-tag{font-family:var(--mono);font-size:11.5px}
.tpqcard .mkbtn::before,.tpqcard .tpdone::before{content:"";display:inline-block;flex:none;width:12px;height:12px}
.tpqcard .mkbtn{display:inline-flex;align-items:center;gap:5px;height:26px;padding:0 10px 0 8px}
.tpqcard .mkbtn::before{background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 2h8v12l-4-3-4 3z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 2h8v12l-4-3-4 3z'/%3E%3C/svg%3E") center/contain no-repeat}
.tpqcard .tpdone{width:auto;height:26px;padding:0 10px 0 8px;display:inline-flex;align-items:center;gap:5px;border:1px solid var(--line);border-style:solid;border-radius:var(--r-sm);background:transparent;color:var(--muted);opacity:1;font:500 11.5px var(--sans);transition:border-color var(--dur-fast) var(--ease),background var(--dur-fast) var(--ease),color var(--dur-fast) var(--ease)}
.tpqcard .tpdone::after{content:none}
.tpqcard .tpdone::before{width:14px;height:14px;border:1.5px solid currentColor;border-radius:3px;background:center/9px no-repeat;transition:background-color var(--dur-fast) var(--ease),border-color var(--dur-fast) var(--ease)}
.tpqcard .tpdone:hover{border-color:var(--line-strong);color:var(--ink)}
.tpqcard .tpdone.on{background:var(--ok-soft);border-color:var(--ok-line);color:var(--ok)}
.tpqcard .tpdone.on::before{background-color:var(--ok);border-color:var(--ok);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' fill='none' stroke='white' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m3.5 8.5 3 3 6-7'/%3E%3C/svg%3E")}
.tpdlab>span{display:none}
body[data-lang="zh"] .tpdlab>[data-lang="zh"],body[data-lang="en"] .tpdlab>[data-lang="en"]{display:inline}
.tpqcard.tpcur{outline:2px solid var(--line-strong);outline-offset:6px;border-radius:var(--r-md)}
.tpqcard .fold.issue{margin-top:14px}
@media(max-width:860px){
  .tpbar{top:0;margin:0 -20px 12px}
  .tpblock,.tpqcard{scroll-margin-top:calc(var(--tpbar-h,72px) + 14px)}
}
@media(max-width:560px){.tpchip i{display:none}}
.tpnb{margin:34px 0 10px;padding-top:14px;border-top:1px solid var(--border)}
.tpnbs{display:flex;gap:8px;margin-top:10px}
.tpnbs img{width:86px;border:1px solid var(--border);border-radius:2px;display:block}
.tpnbs a:hover img{border-color:var(--ink)}
`;

/* ---------- CSS 外链（阶段 3 · 全站） ----------
   每页的主样式原来是 <style>…</style> 内联在 head 里。按页面实际用到的常量组合分四组，
   各组抽成 assets/base.<sha256 前 8 位>.css；**内容必须逐字节相同**（视觉冻结：只搬位置，不改任何值）。
   文件名带内容哈希，配合 _headers 的 /assets/* 长缓存；同组页面共享同一份缓存。 */
const NOTES_CSS_EXTRA = `
.chcard.nnone{opacity:.5;cursor:default}
.chcard.nnone:hover{border-color:var(--border)}
.nds{display:flex;flex-wrap:wrap;gap:3px 9px;margin:9px 0 0;font-family:var(--mono);font-size:10.5px;color:var(--muted,#7b766c)}
`;
/* 主题启动脚本：必须在 <head> 里、样式表之前同步执行，把用户上次选的浅色/深色写到 <html data-theme>，
   否则刷新时会先闪一下系统主题。「跟随系统」= 不写属性。挂在 link() 上是因为全站每页都有且只有一次。
   只用 ES5 语法；localStorage 被禁用时 try 吞掉，退回跟随系统。 */
const THEME_BOOT = `<script>try{var t=localStorage.getItem("uecmath-theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>`;
/* 冻结值来自改前快照：字节数与 sha256 前 8 位都对不上就说明样式被改过，直接中断构建。
   有意改样式时用 CSS_UNFREEZE=1 node build.mjs 先拿到四组新值，写回常量后再正常构建；
   这个开关只影响本地开发，CI 不带该变量，所以仍然严格。 */
const CSS_UNFREEZE = process.env.CSS_UNFREEZE === "1";
const cssGroup = (src, frozenBytes, frozenHash, name = "") => {
  const bytes = Buffer.byteLength(src, "utf8");
  const hash = createHash("sha256").update(src, "utf8").digest("hex").slice(0, 8);
  if (bytes !== frozenBytes || hash !== frozenHash) {
    if (!CSS_UNFREEZE) throw new Error(`CSS 组内容漂移：期望 ${frozenBytes} B / ${frozenHash}，实际 ${bytes} B / ${hash}`);
    console.warn(`[css-unfreeze] ${name || "组"} 新值：${bytes} B / ${hash}（旧 ${frozenBytes} / ${frozenHash}）`);
  }
  return { src, bytes, hash, file: `base.${hash}.css`, link: (pre = "") => `${THEME_BOOT}<link rel="stylesheet" href="${pre}assets/base.${hash}.css">` };
};
/* ---- S3：首页章节网格（只进 G_PAGE） ---- */
const HOME_CSS = `
.hero+.hero{padding-top:24px}
.recentbar{max-width:none}
.hchaps{margin-top:34px}
.hchaps-hd{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:0 0 12px}
.hh{font:600 17px var(--sans);color:var(--ink);margin:0}
.hall{font-size:13px;color:var(--accent);text-decoration:none}
.hall:hover{text-decoration:underline}
.hgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(212px,1fr));gap:10px}
.hch{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;align-items:baseline;padding:12px 14px 14px;background:var(--surface);border:1px solid var(--line);border-radius:var(--r-md);text-decoration:none;color:var(--ink);transition:border-color .15s ease,transform .15s ease}
.hch:hover{border-color:var(--line-strong);transform:translateY(-1px)}
.hch.last{border-color:var(--ink)}
.hno{font:500 12px var(--mono);color:var(--faint)}
.hname{font:500 14px/1.4 var(--sans);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.8em}
.hmeta{grid-column:1/-1;display:flex;justify-content:space-between;font:400 11.5px var(--mono);color:var(--muted);margin-top:4px}
.hbar{grid-column:1/-1;height:3px;border-radius:999px;background:var(--line);overflow:hidden;margin-top:6px}
.hbar i{display:block;height:100%;width:0;background:var(--ink);border-radius:inherit;transition:width .22s cubic-bezier(.2,.7,.2,1)}
.hch.done .hbar i{background:var(--ok)}
.hchaps .howto{margin-top:22px}
.mkempty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:44px 20px 40px;background:var(--surface);border:1px solid var(--line);border-radius:var(--r-md);color:var(--muted)}
.mkempty svg{color:var(--faint)}
.mkempty .mkt{margin:8px 0 0;font:600 17px var(--sans);color:var(--ink)}
.mkempty .mks{margin:0 0 14px;max-width:34em;font-size:13.5px;line-height:1.7}
.mkchips{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.mkchip{display:inline-flex;align-items:baseline;gap:6px;padding:3px 10px;border:1px solid var(--line);border-radius:var(--r-sm);background:transparent;font:500 12.5px var(--sans);color:var(--body);cursor:pointer;transition:background .15s ease,border-color .15s ease,color .15s ease}
.mkchip i{font:400 11px var(--mono);font-style:normal;color:var(--faint)}
.mkchip:hover{border-color:var(--line-strong);color:var(--ink)}
.mkchip.on{background:var(--subtle);border-color:var(--line-strong);color:var(--ink)}
@media(max-width:560px){.hgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.hch{padding:10px 11px 12px}.hname{font-size:13px}}
`;
const BOOK_CSS = `
.shelf{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}
.book{display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:baseline;padding:12px 14px;background:var(--surface);border:1px solid var(--line);border-left:3px solid var(--ink);border-radius:6px;color:var(--ink);text-decoration:none}
.book:hover{border-color:var(--line-strong);border-left-color:var(--ink)}
.book .bno{font:600 12px var(--mono);color:var(--muted)}.book .bnm{font-weight:600;font-size:14px;min-width:0}.book .bpg{font:500 12px var(--sans);font-variant-numeric:tabular-nums;color:var(--muted);white-space:nowrap}
.shch{margin:0 0 26px}.shch .chsec i{font:500 11.5px var(--mono);font-style:normal;color:var(--muted);margin-left:auto}
.shelves{margin-top:18px}.shelves>.mixcard{margin-bottom:22px}
.bkpts{display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin-top:10px;font-size:12.5px;color:var(--muted)}.bkpts i{font-style:normal;border:1px solid var(--line);border-radius:4px;padding:1px 8px;color:var(--ink)}
.bk{margin-top:20px}
.bkstage{display:grid;grid-template-columns:44px minmax(0,1fr) 44px;gap:6px;align-items:center}
.bkview{background:#fff;border:1px solid var(--line);border-radius:6px;overflow:hidden;min-height:320px;text-align:center}
.bkview img{display:block;width:100%;height:auto;cursor:zoom-in}
.bkstage.zoom .bkview{overflow:auto;max-height:80vh;cursor:zoom-out}.bkstage.zoom .bkview img{width:auto;max-width:none;cursor:zoom-out}
.bkarr{height:56px;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:6px;font-size:22px;cursor:pointer}.bkarr:disabled{opacity:.3;cursor:default}
.bkbar{display:flex;gap:14px;align-items:baseline;margin:10px 50px 0;font:500 12.5px var(--mono);color:var(--muted)}.bkbar .bkhint{margin-left:auto;font-family:var(--sans)}
.bkq{display:flex;flex-wrap:wrap;gap:8px;margin:8px 50px 0;min-height:4px}.bkq a{font:500 12px var(--mono);color:var(--accent);text-decoration:none;border-bottom:1px dashed currentColor}
.bktoc{margin-top:22px;border-top:1px solid var(--line);padding-top:14px}
.bkset{display:grid;grid-template-columns:minmax(0,230px) 1fr;gap:6px 14px;padding:7px 0;align-items:baseline}
.bkd b{font:600 12px var(--mono)}.bkd span{display:block;font-size:12.5px;color:var(--muted);margin-top:2px}
.bkpp{display:flex;flex-wrap:wrap;gap:6px}.bkt{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:6px;padding:4px 10px;font:500 12px var(--mono);cursor:pointer}.bkt.on{background:var(--ink);border-color:var(--ink);color:var(--bg)}
@media(max-width:640px){.bkstage{grid-template-columns:34px minmax(0,1fr) 34px;gap:4px}.bkbar,.bkq{margin-left:0;margin-right:0}.bkbar .bkhint{display:none}.bkset{grid-template-columns:1fr}.shelf{grid-template-columns:1fr 1fr}}
`;

const PICK_CSS = `
.pkhead h1{margin:8px 0 6px}.pkhead p{margin:0 0 18px;color:var(--muted);font-size:14px}
.pklv{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}
.pklv button,.pkbar button{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:6px;padding:8px 14px;font:500 13px var(--sans);cursor:pointer}
.pklv button[aria-pressed="true"]{background:var(--line);font-weight:600}
.pkrow{display:grid;grid-template-columns:auto 40px 1fr auto;gap:12px;align-items:center;padding:13px 16px;margin-bottom:8px;background:var(--surface);border:1px solid var(--line);border-radius:6px;cursor:pointer}
.pkrow:hover{border-color:var(--line-strong)}.pkrow.on{border-color:var(--ink)}.pkrow.off{opacity:.45;cursor:default}
.pkrow input{width:16px;height:16px;accent-color:var(--ink);margin:0}
.pkrow>b{font:600 12px var(--mono);color:var(--muted)}
.pkname{font-weight:600;font-size:15px;min-width:0}.pkname [data-lang]{line-height:1.5}
.pkpts{display:flex;flex-wrap:wrap;gap:5px;margin-top:5px}.pkpts i{font:400 11.5px var(--sans);font-style:normal;border:1px solid var(--line);border-radius:4px;padding:1px 7px;color:var(--muted)}
.pkct{font-size:12.5px;color:var(--muted);white-space:nowrap}.pkct em{font-style:normal}
.pkbar{position:sticky;bottom:12px;z-index:5;display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:16px 0 32px;padding:12px 14px;background:var(--surface);border:1px solid var(--line);border-radius:6px}
.pksum{font-size:13px;color:var(--muted)}
.pkbar .pkgo{margin-left:auto;background:var(--ink);border-color:var(--ink);color:var(--bg);font-weight:600;padding:10px 20px}
.pkbar .pkgo:disabled{opacity:.4;cursor:default}
@media(max-width:560px){.pkrow{grid-template-columns:auto 34px 1fr;gap:4px 10px;padding:12px}.pkct{grid-column:3}.pkbar .pkgo{width:100%;margin:0}}
`;

const G_PAGE = cssGroup(`${CSS}${THEME_CSS}${HOME_CSS}`, 39229, "138c4967", "G_PAGE"); // 根页 + 试卷页
const G_CHAPTER = cssGroup(`${CSS}${CH_CSS}${THEME_CSS}${PICK_CSS}${BOOK_CSS}`, 47967, "f5ba9410", "G_CHAPTER"); // 章节页
const G_NOTES = cssGroup(`${CSS}${CH_CSS}${THEME_CSS}${NOTES_CSS_EXTRA}${BOOK_CSS}`, 46376, "16b9b748", "G_NOTES"); // 笔记总页（多 219 B 专属规则）
const G_PRACTICE = cssGroup(`${CSS}${CH_CSS}${THEME_CSS}${TP_CSS}`, 58105, "fc808ff8", "G_PRACTICE"); // 练习页（含 TP_CSS）
const CSS_GROUPS = [G_PAGE, G_CHAPTER, G_NOTES, G_PRACTICE];
/* 全站：笔记卡三个 <details> 的正文剥成空骨架（解答不搬，后续步骤按需取）。
   data-skel="1" 标记空 body，供取数脚本定位。 */
/* 按需取数的桶：按卡在 typed 数组里的顺序每 BUCKET_SIZE 张一桶，桶号从 b00 起两位。
   桶名可反推：卡下标 i → b<floor(i/N)>，桶内键是题锚 nq-<date>-p<page>-<no>。
   N=10 依据：单桶预渲染 HTML p50 约 18 KB ≈ 一个 4G RTT（ADR-5），最大 22 KB。 */


const practiceHtml = (c) => {
  const meta = CHAPTERS.map((x) => {
    const list = chData.get(x.no) || [];
    return { no: x.no, id: x.id, zh: x.zh, en: x.en, cnt: list.length,
      secs: x.sections.map((ss) => ({ no: ss.no, zh: ss.zh, en: ss.en, cnt: list.filter((e) => String(e.sec || "") === ss.no).length })) };
  });
  const manifest = JSON.stringify({
    secs: chGroups.get(c.no).filter((g) => g.items.length || g.nn).map((g) => ({ no: g.g, zh: g.zh, en: g.en, n: g.items.length, h: g.h, nn: g.nn, nh: g.nh })),
    keys: chData.get(c.no).map((q) => `${q.s}-${q.a}${q.pl ? "-" + q.pl.replace(/\W+/g, "") : ""}`),
  }).replace(/</g, "\\u003c");
  return `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CH ${c.no} ${esc(c.en)} · Topical · uecmath</title>
<script>if(!/[?&]s=/.test(location.search)&&!location.hash)location.replace("${c.id}.html")</script>
${FONTLINK}
<link rel="stylesheet" href="../assets/katex/katex.min.css">${G_PRACTICE.link("../")}<link rel="stylesheet" href="../assets/fold-skel.css?v=2"><link rel="stylesheet" href="../assets/qpan.css?v=3"></head>
<body data-lang="zh" data-ch="${c.no}">
${header(c.zh, "../", c.en, "chapters")}
<main>
  <div class="tpwrap">
    <div class="tpheadbar"><a class="tpback" href="${c.id}.html" data-zh="← 换小节" data-en="← Change sections">← 换小节</a><span class="tpcnt"></span></div>
    <div class="tpmain">
      <div id="tpch" style="margin-bottom:14px">
        <span class="kicker">CH ${String(c.no).padStart(2, "0")} · ${c.sections.length} <span data-zh="小节" data-en="sections">小节</span> · ${chData.get(c.no).length} <span data-zh="题" data-en="questions">题</span></span>
        <h1><span data-lang="zh">${esc(c.zh)}</span><span data-lang="en">${esc(c.en)}</span></h1>
      </div>
      <div class="tpfilters" id="tpFilters">
        <button type="button" class="fbtn" data-tf="all" aria-pressed="true" data-zh="全部" data-en="All">全部</button>
        <button type="button" class="fbtn" data-tf="12" aria-pressed="false" title="较易 / Easier">L1–L2</button>
        <button type="button" class="fbtn" data-tf="3" aria-pressed="false" title="中等 / Medium">L3</button>
        <button type="button" class="fbtn" data-tf="45" aria-pressed="false" title="较难 / Harder">L4–L5</button>
        <button type="button" class="fbtn" data-tf="todo" aria-pressed="false" data-zh="未完成" data-en="To do">未完成</button>
        <span class="tpsep" aria-hidden="true"></span>
        <button type="button" class="fbtn" data-tt="all" aria-pressed="true" data-zh="全部题型" data-en="All types">全部题型</button>
        <button type="button" class="fbtn" data-tt="exam" aria-pressed="false" data-zh="只看考题" data-en="Exam only">只看考题</button>
        <button type="button" class="fbtn" data-tt="note" aria-pressed="false" data-zh="只看笔记题" data-en="Notes only">只看笔记题</button>
        <button type="button" class="tpreset" id="tpReset" data-zh="重置本章进度" data-en="Reset chapter">重置本章进度</button>
      </div>
      <div id="tploadbox" class="tpload" role="status" aria-live="polite">
        <h2><span data-lang="zh">正在加载本节题目…</span><span data-lang="en">Loading questions…</span></h2>
        <span class="track"><span class="fill"></span></span>
        <p id="tpldmsg">&nbsp;</p>
        <div class="tpsk" aria-hidden="true"><i></i><i></i><i></i></div>
      </div>
      <div id="tpmain"></div>
      ${booksOfCh(c).length ? `<div class="tpnb">
        <a class="tpback" href="binder-${c.id}.html" data-zh="这一章的笔记本 · ${booksOfCh(c).length} 本 →" data-en="Notebooks for this chapter · ${booksOfCh(c).length} →">这一章的笔记本 · ${booksOfCh(c).length} 本 →</a>
      </div>` : ""}
    </div>
  </div>
</main>
<footer><div class="wrap" data-zh="顺序按年份从新到旧；勾选与作答只存在本机浏览器，不做判分。" data-en="Newest year first. Ticks and drafts stay in your browser; nothing is graded.">顺序按年份从新到旧；勾选与作答只存在本机浏览器，不做判分。</div></footer>
<script id="ch-meta" type="application/json">${JSON.stringify(meta).replace(/</g, "\\u003c")}</script>
<script id="ch-data" type="application/json">${manifest}</script>
<script src="../assets/katex/katex.min.js"></script>
<script src="../assets/topical.js?v=14"></script>
<script src="../assets/qpan.js?v=3" defer></script>
<div class="nlb" id="nlb"><img alt=""><div class="nbar"><span class="ncap"></span><button class="nzout">−</button><button class="nzin">＋</button><button class="nclose">Esc</button></div></div>
<script src="../assets/notes.js?v=12" defer></script>
<script src="../assets/fold-lazy.js?v=1" defer></script>
${LANGJS}
</body></html>`;
};

const mistakesHtml = () => `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mistakes · uecmath</title>
${FONTLINK}
<link rel="stylesheet" href="assets/katex/katex.min.css">
${G_PAGE.link()}</head>
<body data-lang="zh">
${header("错题本", "", "Mistakes", "mistakes")}
<main><div class="wrap" style="padding-top:26px;padding-bottom:60px">
  <div class="phead">
    <span class="kicker" data-zh="本地错题本 · 不上传云端" data-en="Local Mistake Book · Browser Only">本地错题本 · 不上传云端</span>
    <h1 data-zh="错题本" data-en="Mistake Book">错题本</h1>
    <div class="m" data-zh="你在试卷页、按章练习或笔记题中标记的「错题本」都会集中在这里，方便考前按章回刷。" data-en="Questions you bookmarked across papers, chapter practice, and handwritten notes are collected here for focused review.">你在试卷页、按章练习或笔记题中标记的「错题本」都会集中在这里，方便考前按章回刷。</div>
    <div class="pmeta">
      <div><b id="mkCount">0</b><span data-zh="道待复习" data-en="saved">道待复习</span></div>
      <button type="button" class="tpreset" id="mkClearBtn" data-zh="清空错题本" data-en="Clear all">清空错题本</button>
    </div>
  </div>
  <div id="mkList"></div>
</div></main>
<footer><div class="wrap" data-zh="错题记录保存在本机浏览器 localStorage，清除浏览器数据会重置。" data-en="Saved locally in your browser's localStorage.">错题记录保存在本机浏览器 localStorage，清除浏览器数据会重置。</div></footer>
<script defer src="assets/katex/katex.min.js"></script>
${LANGJS}
<script>
window.addEventListener("DOMContentLoaded",()=>{
  const listEl=document.getElementById("mkList"),cntEl=document.getElementById("mkCount"),clrBtn=document.getElementById("mkClearBtn");
  let curCh="";
  const render=()=>{
    const items=(window.uecMistakes?window.uecMistakes.all():[]);
    cntEl.textContent=String(items.length);
    if(!items.length){
      listEl.innerHTML='<div class="mkempty"><svg viewBox="0 0 16 16" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true"><path d="M4 2h8v12l-4-3-4 3z"/></svg>'
        +'<p class="mkt"><span data-lang="zh">错题本还是空的</span><span data-lang="en">Your mistake book is empty</span></p>'
        +'<p class="mks"><span data-lang="zh">做题时遇到不会的，点题目右上角的「错题本」，它们会收在这里，考前按章回刷。</span><span data-lang="en">When a question trips you up, tap Mistake on its card. It will be collected here for review before the exam.</span></p>'
        +'<a class="btn-primary" href="chapters/index.html"><span data-lang="zh">去刷一章</span><span data-lang="en">Pick a chapter</span><span aria-hidden="true">→</span></a></div>';
      return;
    }
    const chs=[...new Set(items.map(i=>i.ch).filter(Boolean))].sort();
    if(curCh&&!chs.includes(curCh))curCh="";
    const shown=curCh?items.filter(i=>i.ch===curCh):items;
    const chip=(v,zh,en,n)=>'<button type="button" class="mkchip'+(curCh===v?' on':'')+'" data-mkch="'+v+'"><span data-lang="zh">'+zh+'</span><span data-lang="en">'+en+'</span><i>'+n+'</i></button>';
    const chips=chs.length>1?'<div class="mkchips">'+chip("","全部","All",items.length)+chs.map(c=>chip(c,c,c,items.filter(i=>i.ch===c).length)).join("")+'</div>':"";
    listEl.innerHTML=chips+shown.map(it=>\`<article class="mkcard">
      <div class="mkcard-main">
        <div class="mkcard-meta">\${[it.ch,it.label,it.src,it.lv].filter(Boolean).join(" · ")}</div>
        <div class="mkcard-stem">\${(it.stem||"").replace(/</g,"&lt;")}</div>
      </div>
      <div class="mkcard-act">
        <a class="btn" href="\${it.url||"#"}" data-zh="回原题 →" data-en="Open →">回原题 →</a>
        <button type="button" class="mkbtn on" data-rm="\${it.key}" data-zh="移除" data-en="Remove">移除</button>
      </div>
    </article>\`).join("");
    if(window.uecTypesetStem)window.uecTypesetStem(listEl);
    else document.addEventListener("uec:ux-ready",()=>{if(window.uecTypesetStem)window.uecTypesetStem(listEl);},{once:true});
  };
  let started=false;
  const start=()=>{
    if(started)return;started=true;
    listEl.addEventListener("click",(e)=>{
      const c=e.target.closest("[data-mkch]");
      if(c){curCh=c.dataset.mkch;render();return;}
      const b=e.target.closest("[data-rm]");if(!b)return;
      window.uecMistakes.remove(b.dataset.rm);render();
    });
    clrBtn.addEventListener("click",()=>{
      const go=()=>{window.uecMistakes.clear();render();};
      if(window.uecConfirm)window.uecConfirm({zhTitle:"清空错题本？",enTitle:"Clear Mistake Book?",zhBody:"将移除所有已收藏的错题记录，此操作不可撤销。",enBody:"All saved mistakes will be removed.",zhOk:"确认清空",enOk:"Clear",danger:true,onOk:go});
      else go();
    });
    render();
  };
  /* ux.js 由 LANGJS 动态异步插入（defer 对动态脚本无效），常晚于 DOMContentLoaded：
     等 window.uecMistakes 就绪再渲染，否则 saved 会读成 0 */
  if(window.uecMistakes){start();}
  else{
    document.addEventListener("uec:ux-ready",start,{once:true});
    let n=0;const tick=setInterval(()=>{if(window.uecMistakes){clearInterval(tick);start();}else if(++n>=120){clearInterval(tick);start();}},40);
  }
});
</script>
</body></html>`;

/* ---------- CSS 外链落盘（四组各一份；断言文件内容 == 原内联 <style> 逐字节相同） ---------- */
{
  mkdirSync(join(ROOT, "assets"), { recursive: true });
  const seen = new Set();
  for (const g of CSS_GROUPS) {
    if (seen.has(g.file)) throw new Error(`CSS 组文件名冲突：${g.file}`);
    seen.add(g.file);
    const dst = join(ROOT, "assets", g.file);
    const srcBuf = Buffer.from(g.src, "utf8");
    writeFileSync(dst, srcBuf);
    const got = readFileSync(dst);
    if (got.length !== g.bytes || Buffer.compare(got, srcBuf) !== 0) {
      throw new Error(`CSS 外链内容与源常量不一致：${dst}（${got.length} B / 期望 ${g.bytes} B）`);
    }
    console.log(`base css: assets/${g.file} ${g.bytes} B sha256:${g.hash}`);
  }
  /* 按需取数的两个源文件不进 base 组（那四组有字节冻结），但要确保真的在盘上 */
  for (const f of ["fold-skel.css", "fold-lazy.js", "binder.css", "binder.js", "shelf.css", "shelf.js"]) {
    const p = join(ROOT, "assets", f);
    if (!existsSync(p)) throw new Error(`缺少按需取数源文件：assets/${f}`);
    const n = readFileSync(p).length;
    if (n < 200) throw new Error(`assets/${f} 内容过短（${n} B）`);
    console.log(`asset: assets/${f} ${n} B`);
  }
}

/* ---------- 输出 ---------- */
mkdirSync(join(ROOT, "papers"), { recursive: true });
mkdirSync(join(ROOT, "chapters"), { recursive: true });
writeFileSync(join(ROOT, "index.html"), indexHtml(), "utf8");
writeFileSync(join(ROOT, "about.html"), aboutHtml(), "utf8");
writeFileSync(join(ROOT, "mistakes.html"), mistakesHtml(), "utf8");
writeFileSync(join(ROOT, "chapters", "index.html"), chaptersIndexHtml(), "utf8");
if (MIXED.length) writeFileSync(join(ROOT, "chapters", "mixed.html"), mixedHtml(), "utf8");
if (Object.keys(NOTES).length) writeFileSync(join(ROOT, "chapters", "notes.html"), notesIndexHtml(), "utf8");
for (const b of BOOKS.values()) writeFileSync(join(ROOT, "chapters", `book-${b.c.id}-${b.g}.html`), bookStubHtml(b), "utf8");
for (const c of CHAPTERS) if (booksOfCh(c).length) writeFileSync(join(ROOT, "chapters", `binder-${c.id}.html`), binderHtml(c), "utf8");
for (const c of CHAPTERS) writeFileSync(join(ROOT, "chapters", `${c.id}.html`), chapterHtml(c), "utf8");
rmSync(join(ROOT, "chapters", "d"), { recursive: true, force: true });
mkdirSync(join(ROOT, "chapters", "d"), { recursive: true });
for (const c of CHAPTERS) for (const g of chGroups.get(c.no)) {
  if (g.items.length) writeFileSync(join(ROOT, "chapters", "d", `${c.id}-${g.g}.json`), g.json, "utf8");
  if (g.nn) writeFileSync(join(ROOT, "chapters", "d", `${c.id}-${g.g}.n.html`), g.nhtml, "utf8");
}
for (const c of CHAPTERS) writeFileSync(join(ROOT, "chapters", `practice-${c.id}.html`), practiceHtml(c), "utf8");
for (const p of papers) writeFileSync(join(ROOT, "papers", `${p.slug}.html`), paperHtml(p), "utf8");

/* ---------- 单题页 q/<id>.html ----------
   id 规则见文件上方的 qIdOf；这里不再重复定义。
   1,401 页逐字节复用 qcard()，只把三处 <details class="fold"> 改成默认展开（open），
   这样搜索引擎能直接抓到解答，视觉与章节页完全一致，不新增任何 CSS。 */
const QSINGLE = [];
for (const p of papers) for (const q of qmap.get(p.slug)?.questions || []) QSINGLE.push({ p, q });
{
  const seen = new Map();
  for (const { p, q } of QSINGLE) {
    const id = qIdOf(p, q);
    if (seen.has(id)) throw new Error(`单题 id 冲突：${id}（${seen.get(id)} 与 ${p.slug}）`);
    seen.set(id, p.slug);
  }
  if (QSINGLE.length !== TOTAL_Q) throw new Error(`单题总数 ${QSINGLE.length} ≠ ${TOTAL_Q}`);
  mkdirSync(join(ROOT, "q"), { recursive: true });
  /* P3a：单题页条件分栏。1,401 页全量接入（先做过 3 页灰度），
     分栏与否仍由 qside.js 按卡高逐页决定；窄屏一律单栏。 */
  const QSIDE_ALL_SINGLE = true;
  const QSIDE_SAMPLE = new Set([
    "2026-payfong-q4",
    "2023-peimin-p2yi4-q12",
    "2025-chung-hwa-pre-p2yi4-q30"
  ]);
  const sideOn = (id) => QSIDE_ALL_SINGLE || QSIDE_SAMPLE.has(id);
  /* 题图内联（L1）：所有有 SVG 题图的单题页默认开启（位图题图仍走 <img>）。
     练习页（卡片由 assets/topical.js 在客户端渲染）与卷子页还没接。
     回滚：构建环境设 INLINE_FIG_ALL=0，就只剩下面这 4 页灰度内联；
     要完全回到 <img>，再把这个集合清空。 */
  const INLINE_FIG_ALL = process.env.INLINE_FIG_ALL !== "0";
  const INLINE_FIG_PAGES = new Set([
    "2026-sinmin-p2b-q29",          /* 大立体图 674×511（audit BUG-05 那张） */
    "2024-tsunjin-I-pre-p2jia-q1",  /* 三棱柱，源文件带 <style> 块，验作用域化 */
    "2024-hinhua-II-q19",           /* 强调蓝 stroke，验 --fig-accent */
    "2023-keat-hwa-q11"             /* 浅蓝区域填充，验 --fig-tint */
  ]);
  const inlineOn = (id) => INLINE_FIG_ALL || INLINE_FIG_PAGES.has(id);
  const NAVS = `display:flex;justify-content:space-between;gap:12px;margin:34px 0 40px;padding-top:16px;border-top:1px solid rgba(31,43,37,.14);font-size:14px`;
  const qPage = (p, q, i) => {
    const id = qIdOf(p, q);
    const prev = QSINGLE[i - 1], next = QSINGLE[i + 1];
    const stem = String(q.zh || q.en || "").replace(/\$[^$]*\$/g, "").replace(/\*\*/g, "").replace(/\s+/g, " ").trim().slice(0, 150);
    const label = q.label ?? q.no;
    const body = qcard(q, p, { perm: false, side: sideOn(id), inline: inlineOn(id) })
      .replace(/<details class="fold/g, '<details open class="fold')
      .replace(/data-mk-url="papers\//g, 'data-mk-url="../papers/');
    const navLink = (t, sub) => (t
      ? `<a href="${qIdOf(t.p, t.q)}.html" style="text-decoration:none;color:inherit;max-width:46%"><span style="display:block;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:rgba(31,43,37,.5)">${sub}</span><span style="display:block;margin-top:3px">${esc(t.p.year)} ${esc(t.p.school)} · Q${esc(String(t.q.label ?? t.q.no))}</span></a>`
      : `<span style="max-width:46%"></span>`);
    return `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(String(label))} · ${p.year} ${esc(p.schoolEn || p.school)} · ${levelLabelEn(p)} · uecmath</title>
<meta name="description" content="${esc(stem)}">
<link rel="canonical" href="https://uecmath.geeweng-tan.workers.dev/q/${id}.html">
${FONTLINK}
<link rel="stylesheet" href="../assets/katex/katex.min.css">${G_PAGE.link("../")}<link rel="stylesheet" href="../assets/qpage.css">${sideOn(id) ? `<link rel="stylesheet" href="../assets/qside.css?v=3">` : ""}${inlineOn(id) ? `<link rel="stylesheet" href="../assets/fig.css?v=${FIG_VER}">` : ""}</head>
<body data-lang="zh">
${header(p.school, "../", p.schoolEn || p.school, "papers")}
<main>
  <div class="wrap">
    <div class="crumbs"><a href="../index.html" data-zh="题库" data-en="Papers">题库</a> / <a href="../papers/${p.slug}.html">${esc(p.year)} ${esc(p.school)}</a> / <span>Q${esc(String(label))}</span></div>
    ${body}
    <nav style="${NAVS}">${navLink(prev, "上一题")}${navLink(next, "下一题")}</nav>
  </div>
</main>
${LANGJS}
${sideOn(id) ? `<script src="../assets/qside.js?v=3" defer></script>` : ""}${inlineOn(id) ? `<script src="../assets/fig.js?v=2" defer></script>` : ""}
</body></html>`;
  };
  QSINGLE.forEach(({ p, q }, i) => writeFileSync(join(ROOT, "q", `${qIdOf(p, q)}.html`), qPage(p, q, i), "utf8"));
  console.log(`q pages: ${QSINGLE.length} → q/（${new Set(QSINGLE.map(({ p, q }) => qIdOf(p, q))).size} 个唯一 id）`);
}

/* ---------- 题目注册表：assets/q-index.json ----------
   这是"内容层"的唯一答案：一道题在站点上的规范身份是什么、它的规范地址是什么。
   发布它有三个用处：
   1) 任何新界面（错题本、组卷、分享面板、以后的 App）都查这张表拿地址，不再从 DOM
      或 current location 反推；页面版式怎么改都与它无关。
   2) 构建期用它断言"sitemap 里的单题页集合 == 注册表集合"，防漏写/多写。
   3) 外站或脚本要批量取题，有一份机器可读清单。
   它只依赖 data/，不依赖任何页面结构，所以可以无条件重建。 */
{
  const rows = QSINGLE.map(({ p, q }) => ({
    id: qIdOf(p, q),
    path: qPathOf(p, q),
    no: q.no,
    ...(q.section ? { sec: q.section } : {}),
    ...(q.label != null && String(q.label) !== String(q.no) ? { label: q.label } : {}),
    ...(q.ch ? { ch: `CH${String(q.ch).padStart(2, "0")}` } : {}),
    y: p.year,
    sch: p.school,
  }));
  if (rows.length !== TOTAL_Q) throw new Error(`注册表 ${rows.length} 条 ≠ 总题数 ${TOTAL_Q}`);
  const json = JSON.stringify({ site: SITE, count: rows.length, items: rows });
  writeFileSync(join(ROOT, "assets", "q-index.json"), json, "utf8");
  console.log(`q-index: ${rows.length} 题 / ${json.length} B`);
}

/* ---------- 按需取数桶：api/<chNN>/b<KK>.json ----------
   每桶是 { "<题锚>": { nqimg, hint, sol } }，值为构建期排好版的 HTML 片段。
   构建期硬断言：每章桶内题锚集合 == 该章笔记卡题锚集合（不重不漏），全局合计对得上卡数。 */
{
  const apiRoot = join(ROOT, "api");
  rmSync(apiRoot, { recursive: true, force: true });
  const total = { chapters: 0, cards: 0, buckets: 0, bytes: 0, gz: 0 };
  const sizes = [];
  for (const c of CHAPTERS) {
    const typed = noteTypedOf(c.no);
    if (!typed.length) continue;
    const dir = join(apiRoot, `ch${c.id}`);
    mkdirSync(dir, { recursive: true });
    const seen = new Set();
    for (let i = 0; i < typed.length; i += BUCKET_SIZE) {
      const slice = typed.slice(i, i + BUCKET_SIZE);
      const out = {};
      for (const q of slice) {
        const key = `nq-${q.date}-p${q.page}-${q.no}`;
        if (seen.has(key)) throw new Error(`桶键重复：ch${c.id} ${key}`);
        seen.add(key);
        const F = nqFoldHtml(q);
        out[key] = { nqimg: F.nqimg, hint: F.hint, sol: F.sol };
      }
      const name = bucketName(i);
      const buf = Buffer.from(JSON.stringify(out), "utf8");
      writeFileSync(join(dir, `${name}.json`), buf);
      total.buckets++; total.bytes += buf.length; total.gz += gzipSync(buf, { level: 6 }).length;
      sizes.push({ ch: c.id, name, n: slice.length, bytes: buf.length });
    }
    /* 反查：桶内题锚必须恰好覆盖该章 typed，缺一题或串章都中断构建 */
    const want = new Set(typed.map((q) => `nq-${q.date}-p${q.page}-${q.no}`));
    if (want.size !== typed.length) throw new Error(`ch${c.id} 题锚自身重复：${typed.length} 卡 / ${want.size} 个锚`);
    if (seen.size !== want.size || [...want].some((k) => !seen.has(k))) {
      const miss = [...want].filter((k) => !seen.has(k));
      throw new Error(`ch${c.id} 桶未覆盖全部笔记卡：缺 ${miss.length} 个（${miss.slice(0, 3).join(", ")}）`);
    }
    total.chapters++; total.cards += typed.length;
  }
  sizes.sort((a, b) => b.bytes - a.bytes);
  const med = sizes.length ? sizes[Math.floor(sizes.length / 2)].bytes : 0;
  console.log(`[api] buckets=${total.buckets} chapters=${total.chapters} cards=${total.cards} bytes=${total.bytes} gzip=${total.gz} p50=${med} max=${sizes[0]?.bytes ?? 0} (${sizes[0]?.ch ?? "-"}/${sizes[0]?.name ?? "-"})`);
  if (total.cards !== [...CHAPTERS].reduce((s, c) => s + noteTypedOf(c.no).length, 0)) throw new Error("桶卡数合计与 noteTypedOf 不一致");
}

/* 校对用 CSV */
const rows = [["paper", "no", "topic", "answer", "studentMark", "status", "issue"]];
for (const [slug, d] of qmap) {
  for (const q of d.questions) {
    const ansTxt = q.options ? (q.answer === null ? "" : "ABCD"[q.answer]) : "";
    rows.push([slug, q.label || q.no, q.topicZh, ansTxt, q.studentMark == null ? "" : "ABCD"[q.studentMark], q.status, q.issue || ""]);
  }
}
writeFileSync(join(ROOT, "data", "review.csv"), "\ufeff" + rows.map((r) => r.map((c) => `"${String(c).replace(/"/g, '""')}"`).join(",")).join("\n"), "utf8");

/* 全局 ⌘K 搜索索引 */
const searchIdx = [
  ...CHAPTERS.map((c) => ({ k: "ch", t: `CH ${String(c.no).padStart(2, "0")} ${c.zh}`, s: `${c.en} · ${(chData.get(c.no) || []).length} 题`, u: `chapters/${c.id}.html` })),
  ...papers.map((p) => ({ k: "p", t: `${p.year} ${p.school}`, s: `${p.schoolEn || ""} · ${p.paper} · ${p.pages}p`, u: `papers/${p.slug}.html` })),
];
/* 笔记合订本：书架一条（默认列表里也显示）、每章一条、每小节一条，放在笔记题之前，搜「笔记」时排在前面 */
searchIdx.push({ k: "book", t: "笔记书架 · 手写笔记", s: `Notes shelf · ${notesStats().chapters} 章 · ${notesStats().pages} 页`, u: "chapters/notes.html" });
for (const c of CHAPTERS) {
  const bs = booksOfCh(c);
  if (!bs.length) continue;
  const pg = new Set(bs.flatMap((x) => x.list.map((p) => p.file))).size;
  searchIdx.push({ k: "book", t: `CH ${String(c.no).padStart(2, "0")} ${c.zh} · 笔记合订本`, s: `${c.en} · Notes binder · ${pg} 页`, u: `chapters/binder-${c.id}.html` });
  for (const x of bs) {
    const nm = bookName(c, x.g);
    searchIdx.push({ k: "book", t: `${x.g === "mix" ? "综合复习" : x.g + " " + nm.zh} · 笔记`, s: `CH ${c.id} · Notes · ${nm.en} · ${x.list.length} 页`, u: `chapters/binder-${c.id}.html#s-${x.g}` });
  }
}
for (const c of CHAPTERS) {
  for (const t of noteTypedOf(c.no)) {
    searchIdx.push({ k: "note", t: `${t.no} · ${t.topicZh || c.zh}`, s: `CH ${c.id} · ${t.date} p.${t.page}`, u: `chapters/practice-${c.id}.html#nq-${t.date}-p${t.page}-${t.no}` });
  }
}
for (const [slug, d] of qmap) {
  const p = papers.find((x) => x.slug === slug);
  for (const q of d.questions) {
    const qAnchor = `${q.section ? `q${q.section}-` : "q"}${q.no}`;
    searchIdx.push({ k: "q", t: `${p ? p.year + " " + p.school : slug} · ${q.label || q.no} · ${q.topicZh || ""}`, s: `p.${q.page} · ${String(q.zh || q.en || "").replace(/\$+/g, "").slice(0, 60)}`, u: p ? `q/${qIdOf(p, q)}.html` : `papers/${slug}.html#${qAnchor}` });
  }
}
writeFileSync(join(ROOT, "assets", "search-index.json"), JSON.stringify(searchIdx), "utf8");

/* ---------- sitemap.xml + robots.txt ----------
   只列 HTML 静态页，不列 api/ 与 assets/。根目录的 index.html 折成 /，其余按目录顺序。
   q/ 的 1,401 个单题页是本轮主要收录对象；不写 lastmod，避免每次构建变化引起反复抓取。 */
{
  const paths = [];
  const scan = (pre, dir) => {
    if (!existsSync(dir)) return;
    for (const f of readdirSync(dir).filter((x) => x.endsWith(".html") && !x.startsWith("_") && !/^book-/.test(x) && !/^google[0-9a-z]+\.html$/i.test(x)).sort()) {
      paths.push(pre === "" && f === "index.html" ? "/" : `/${pre}${f}`);
    }
  };
  scan("", ROOT);
  scan("chapters/", join(ROOT, "chapters"));
  scan("papers/", join(ROOT, "papers"));
  scan("q/", join(ROOT, "q"));
  /* drill.html 由 tools/drill.mjs 生成，跑 build 时它可能还不存在（产物出库后的干净检出就是如此）。
     它属于站点页面，sitemap 必须收它，否则每次现场构建都会少一条。 */
  if (!paths.includes("/drill.html")) {
    const at = paths.indexOf("/");
    paths.splice(at < 0 ? 0 : at, 0, "/drill.html");
  }
  /* 断言：sitemap 的单题页集合必须与题目注册表逐条对齐（不重不漏） */
  {
    const inMap = new Set(paths.filter((u) => u.startsWith("/q/")).map((u) => u.slice(1)));
    const reg = QSINGLE.map(({ p, q }) => qPathOf(p, q));
    const missing = reg.filter((u) => !inMap.has(u));
    const extra = [...inMap].filter((u) => !reg.includes(u));
    if (missing.length || extra.length) throw new Error(`sitemap ≠ 题目注册表：缺 ${missing.length}（${missing.slice(0, 3)}）多 ${extra.length}（${extra.slice(0, 3)}）`);
  }
  writeFileSync(
    join(ROOT, "sitemap.xml"),
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${paths.map((u) => `<url><loc>${SITE}${u}</loc></url>`).join("\n")}\n</urlset>\n`,
    "utf8",
  );
  writeFileSync(join(ROOT, "robots.txt"), `User-agent: *\nAllow: /\n\nSitemap: ${SITE}/sitemap.xml\n`, "utf8");
  console.log(`sitemap: ${paths.length} urls · robots.txt`);
}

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

/* 输出后自检：双语属性里混进标签会把属性值截断，页面上直接露出 "data-en=…" 文本 */
{
  const bad = [];
  const scan = (dir) =>
    readdirSync(dir)
      .filter((f) => f.endsWith(".html"))
      .forEach((f) => {
        const html = readFileSync(join(dir, f), "utf8");
        const m = html.match(/data-(?:zh|en)="[^"\n]*</);
        if (m) bad.push(`${dir.split(/[\\/]/).pop()}/${f}: ${m[0].slice(0, 60)}`);
      });
  scan(ROOT);
  scan(join(ROOT, "chapters"));
  scan(join(ROOT, "papers"));
  if (bad.length) console.warn(`!! 双语属性含标签 ${bad.length} 处\n  ` + bad.slice(0, 5).join("\n  "));
}

/* 站点图标 + 跨页体感（预渲染 / 视图转场）的常量与幂等补丁，统一放在
   tools/head-hints.mjs：tools/drill.mjs 也 import 同一份，两边写出的字节才一致，
   否则 build 与 drill 谁后跑谁就把 drill.html 改掉（曾经差一个换行）。 */
{
  let n = 0;
  for (const dir of [ROOT, join(ROOT, "chapters"), join(ROOT, "papers"), join(ROOT, "q")]) {
    if (!existsSync(dir)) continue;
    for (const f of readdirSync(dir).filter((x) => x.endsWith(".html") && !x.startsWith("_") && !/^google[0-9a-z]+\.html$/i.test(x))) {
      const p = join(dir, f);
      const h = readFileSync(p, "utf8");
      if (!h.includes("</head>")) continue;
      const nh = applyHead(h);
      if (nh !== h) writeFileSync(p, nh, "utf8");
      n++;
    }
  }
  console.log(`head hints: ${n} pages`);
}

/* 构建日志：逐页列出命中的 CSS 外链 hash（按内容 sha256 前 8 位），并核对分组页数。
   自有样式的两张页面（drill.html 自带 <style>、chapters/_svgt.html 无主样式）单独标注。 */
{
  const lines = [];
  const byHash = new Map();
  for (const [pre, dir] of [["", ROOT], ["chapters/", join(ROOT, "chapters")], ["papers/", join(ROOT, "papers")], ["q/", join(ROOT, "q")]]) {
    if (!existsSync(dir)) continue;
    for (const f of readdirSync(dir).filter((x) => x.endsWith(".html") && x !== "_preview.html" && !/^google[0-9a-z]+\.html$/i.test(x)).sort()) {
      const h = readFileSync(join(dir, f), "utf8");
      const m = h.match(/<link rel="stylesheet" href="(?:\.\.\/)*assets\/base\.([0-9a-f]{8})\.css">/);
      const page = pre + f;
      if (!m) {
        if (page === "drill.html" || page === "chapters/_svgt.html") { lines.push(`[css] ${page} 自有样式`); continue; }
        if (/^chapters\/book-.*\.html$/.test(page)) continue; /* 旧笔记本跳转页：无样式 */
        throw new Error(`页面未命中 base.<hash>.css 外链：${page}`);
      }
      const hash = m[1];
      if (!CSS_GROUPS.some((g) => g.hash === hash)) throw new Error(`页面引用了未登记的 CSS hash：${page} → ${hash}`);
      byHash.set(hash, (byHash.get(hash) || 0) + 1);
      lines.push(`[css] ${page} ${hash}`);
    }
  }
  console.log(lines.join("\n"));
  const total = lines.length;
  for (const g of CSS_GROUPS) {
    const n = byHash.get(g.hash) || 0;
    console.log(`[css-group] ${g.file} ${g.bytes} B pages=${n} share=${(n / total * 100).toFixed(1)}%`);
  }
  console.log(`[css-summary] pages=${total} groups=${byHash.size} own=2`);
}

console.log(`built: index.html, about.html, ${papers.length} paper pages, ${CHAPTERS.length} chapter pages, ${rows.length - 1} questions`);
if (PAGE_OVER.length) {
  console.warn(`[warn] 原卷页码越界 ${PAGE_OVER.length} 份：`);
  for (const w of PAGE_OVER) console.warn("   " + w);
} else console.log("原页链接：全部 页码↔页图 对齐");




