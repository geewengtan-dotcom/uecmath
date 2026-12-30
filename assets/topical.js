/* Topical 视图：一章一页，左侧小节目录，右侧按小节把同类题全部铺开（一页到底，不用逐题跳） */
(async () => {
  const META = JSON.parse(document.getElementById("ch-meta").textContent);
  const MAN = JSON.parse(document.getElementById("ch-data").textContent);
  const DATA = [];
  const CHNO = Number(document.body.dataset.ch || 1);
  const BY_NO = new Map(META.map((c) => [c.no, c]));
  const CUR = BY_NO.get(CHNO) || META[0];
  const K = window.katex;
  /* 统计：每调用一次 KaTeX 渲染就 +1（性能诊断用） */
  let KTEX = 0;
  const __rs = K.renderToString.bind(K);
  K.renderToString = (s, o) => { KTEX++; return __rs(s, o); };
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  /* 选项里用 @@ 表示「或 / or」的连接词，单独包一层，避免被当成普通文字显示 */
  const CONJ = '<span class="conj" data-zh="或" data-en="or">或</span>';
  /* 混排：把 $...$ / $$...$$ 交给 KaTeX，其余转义 */
  const texOne = (s) => {
    s = String(s ?? "");
    let out = "", last = 0, m;
    const re = /\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g;
    while ((m = re.exec(s))) {
      out += esc(s.slice(last, m.index)).replace(/\n/g, "<br>");
      const body = m[1] != null ? m[1] : m[2];
      out += K.renderToString(body, { displayMode: m[1] != null, throwOnError: false, strict: false });
      last = m.index + m[0].length;
    }
    out += esc(s.slice(last)).replace(/\n/g, "<br>");
    return out;
  };
  const tex = (s) => String(s ?? "").split("@@").map(texOne).join(CONJ);
  const bi = (zh, en) =>
    `<span data-lang="zh">${tex(zh)}</span><span data-lang="en">${tex(en || zh)}</span>`;

  const LS = {
    get: (k, d) => { try { return localStorage.getItem(k) ?? d; } catch { return d; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch {} },
  };
  const doneKey = (q) => `uec-done-${q.s}-${q.a}${q.pl ? "-" + q.pl.replace(/\W+/g, "") : ""}`;
  const draftKey = (q) => `uec-draft-${q.s}-${q.a}${q.pl ? "-" + q.pl.replace(/\W+/g, "") : ""}`;
  const isDone = (q) => LS.get(doneKey(q), "") === "1";
  /* 「对答案」展开状态：键与 doneKey 同款，筛选重渲染后保留 */
  const REVEAL = new Set();
  const revKey = (q) => `uec-rev-${q.s}-${q.a}${q.pl ? "-" + q.pl.replace(/\W+/g, "") : ""}`;
  /* 图注两套键名并存：captionZh+caption / caption+captionEn，中文槽绝不回落到英文 */
  const figZh = (f) => (f && (f.captionZh || f.caption)) || "";
  const figEn = (f) => (f && (f.captionEn || (f.captionZh ? f.caption : ""))) || "";
  const isEN = () => document.documentElement.lang === "en" || document.body.dataset.lang === "en";

  /* 小节题量：主数字 = 考题（和顶部进度条同口径），笔记题另列 */
  const cntHtml = (g) => `<i title="${g.items.length} 道考题${g.nn ? ` + ${g.nn} 道笔记题` : ""} / ${g.items.length} exam${g.nn ? ` + ${g.nn} note questions` : ""}">${g.items.length}${g.nn ? `<em>+${g.nn}</em>` : ""}</i>`;

  /* ---------- 选中的小节 ---------- */
  const params = new URLSearchParams(location.search);
  const asked = (params.get("s") || "").split(",");
  let picked = MAN.secs.filter((x) => asked.includes(x.no));
  if (!picked.length) picked = MAN.secs; // 错题本/搜索的 #锚点 链接没有 ?s=：整章加载
  const selStr = picked.length === MAN.secs.length && !params.get("s") ? "" : picked.map((x) => x.no).join(",");
  let groups = [];
  const byI = new Map();
  const TOTAL = MAN.keys.length;

  /* 加载页：骨架写死在 HTML 里（慢网下脚本没到也能看见），CSS 延迟 0.3 秒才显示；这里只补文案和进度 */
  const mainEl = document.getElementById("tpmain");
  const names = (lang) => picked.map((x) => `${x.no === "mix" ? "" : x.no + " "}${lang === "en" ? x.en : x.zh}`).join(lang === "en" ? ", " : "、");
  let loadEl = document.getElementById("tploadbox"), pct = 0;
  const setPct = (v) => { pct = v; if (loadEl) loadEl.querySelector(".fill").style.width = Math.round(v * 100) + "%"; };
  if (loadEl) loadEl.querySelector("#tpldmsg").innerHTML = `<span data-lang="zh">${esc(names("zh"))}</span><span data-lang="en">${esc(names("en"))}</span>`;
  const slowTimer = setTimeout(() => {
    if (!loadEl) return;
    loadEl.querySelector("#tpldmsg").innerHTML = `<span data-lang="zh">加载较慢，请检查网络；也可以刷新重试</span><span data-lang="en">Slow connection — check your network or reload</span>`;
    if (!loadEl.querySelector("button")) loadEl.insertAdjacentHTML("beforeend", `<button type="button" onclick="location.reload()"><span data-lang="zh">刷新重试</span><span data-lang="en">Reload</span></button>`);
  }, 8000);
  const hideLoad = () => { clearTimeout(slowTimer); if (loadEl) loadEl.remove(); loadEl = null; };

  try {
    let got = 0;
    const need = picked.reduce((n, x) => n + (x.n ? 1 : 0) + (x.nn ? 1 : 0), 0) || 1;
    const get = async (url, kind) => {
      const r = await fetch(url);
      if (!r.ok) throw new Error(String(r.status));
      const v = await r[kind]();
      setPct((++got / need) * 0.7);
      return v;
    };
    const [parts, notes] = await Promise.all([
      Promise.all(picked.map((x) => (x.n ? get(`d/${CUR.id}-${x.no}.json?v=${x.h}`, "json") : []))),
      Promise.all(picked.map((x) => (x.nn ? get(`d/${CUR.id}-${x.no}.n.html?v=${x.nh}`, "text") : ""))),
    ]);
    groups = picked.map((x, k) => ({ no: x.no, zh: x.zh, en: x.en, items: parts[k], nn: x.nn || 0, nhtml: notes[k] }));
    parts.flat().sort((a, b) => a.i - b.i).forEach((q) => { DATA.push(q); byI.set(q.i, q); });
  } catch (e) {
    hideLoad();
    mainEl.innerHTML = `<div class="tpload"><h2><span data-lang="zh">题目没载下来</span><span data-lang="en">Could not load the questions</span></h2>
      <button type="button" onclick="location.reload()"><span data-lang="zh">重试</span><span data-lang="en">Retry</span></button></div>`;
    return;
  }

  /* ---------- 题目卡 ---------- */
  function optHtml(q, rev) {
    return (q.op || []).map((o, i) => {
      const body = typeof o === "string" ? tex(o) : bi(o.zh, o.en);
      const hit = q.an === i;
      /* 答案不在渲染时预标：li 只带 data-ans，绿色边框与「答案」角标全部靠 .revealed 打开 */
      return `<li class="tpo${hit && rev ? " ans" : ""}" data-ans="${hit ? 1 : 0}"><span class="tpk">${"ABCD"[i]}</span><span>${body}</span><em class="tag-ans" data-zh="答案" data-en="Key"${hit && rev ? "" : " hidden"}>答案</em></li>`;
    }).join("");
  }

  function tableHtml(t) {
    if (!t) return "";
    const cell = (c) => (c && typeof c === "object" ? bi(String(c.zh ?? ""), String(c.en ?? "")) : tex(c));
    return `<table class="ftab"><thead><tr>${t.head.map((h) => `<th>${cell(h)}</th>`).join("")}</tr></thead>
      <tbody>${t.rows.map((r) => `<tr>${r.map((c, i) => (i === 0 ? `<th scope="row">${cell(c)}</th>` : `<td>${cell(c)}</td>`)).join("")}</tr>`).join("")}</tbody></table>`;
  }

  function partHtml(q) {
    if (!q.parts || !q.parts.length) return "";
    return q.parts
      .map((p) => `<div class="part tppart">
        <span class="plabel">${esc(p.l)}</span>
        <div class="pbody">
          <p class="stem"><span data-lang="zh">${tex(p.zh || p.en)}</span><span data-lang="en">${tex(p.en)}</span></p>
          ${tableHtml(p.tbl)}
        </div>
        ${p.mk ? `<span class="pm">(${esc(p.mk)})</span>` : ""}
      </div>`)
      .join("");
  }

  function solHtml(q) {
    const rows = (q.sol || []).map((x) => `<div class="srow">${x.label ? `<span class="slabel">${bi(x.label, x.labelEn)}</span>` : ""}<div class="stext">${bi(x.text, x.textEn)}</div></div>`).join("");
    const alt = q.alt ? `<div class="srow"><span class="slabel">${bi("另解" + ((q.alt.title && " · " + q.alt.title) || ""), "Alt" + ((q.alt.titleEn && " · " + q.alt.titleEn) || ""))}</span><div class="stext">${typeof q.alt === "string" ? tex(q.alt) : bi(q.alt.body, q.alt.bodyEn)}</div></div>` : "";
    return rows + alt;
  }

  function qCard(q, i) {
    const done = isDone(q);
    const rev = REVEAL.has(revKey(q));
    const mkKey = `p:${q.s}:${q.a}${q.pl ? ":" + q.pl : ""}`;
    const mkOn = window.uecMistakes ? window.uecMistakes.has(mkKey) : false;
    const lvMatch = String(q.bz || "").match(/L(\d)/);
    const lvNum = lvMatch ? Number(lvMatch[1]) : 0;
    const lvTag = lvNum ? `L${lvNum}` : "";
    const stemSrc = String(q.zh || q.en || "");
    let stemPlain = stemSrc.slice(0, 200);
    if ((stemPlain.match(/\$/g) || []).length % 2) stemPlain = stemPlain.slice(0, stemPlain.lastIndexOf("$")).trim() + "…";
    return `<article class="tpqcard${rev ? " revealed" : ""}" id="q-${q.i}" data-i="${q.i}" data-lv="${lvNum}" data-done="${done ? "1" : "0"}">
      <div class="tpqhead">
        <div class="qhead-top">
          <div class="tpqno-inline">
            <span class="qno-idx">${String(DATA.indexOf(q) + 1).padStart(2, "0")}/${DATA.length}</span>
            <b><span class="qno-tag">Q</span>${esc(q.lb)}${q.pl ? `<small>${esc(q.pl)}</small>` : ""}</b>
            ${q.mk ? `<em class="qmarks-inline">${esc(q.mk)}</em>` : ""}
          </div>
          <div class="tpqmeta">
            <a class="qlink-pg" href="../papers/${q.s}.html#${q.a}" data-zh="原卷 p.${q.pg} ↗" data-en="p.${q.pg} ↗">原卷 p.${q.pg} ↗</a>
            <button type="button" class="mkbtn${mkOn ? " on" : ""}" data-mk-key="${esc(mkKey)}" data-mk-label="${esc(q.lb)}" data-mk-ch="CH ${String(CHNO).padStart(2, "0")}" data-mk-src="${esc(q.y + " " + q.sc)}" data-mk-lv="${esc(lvTag)}" data-mk-url="chapters/practice-${CUR.id}.html#q-${q.i}" data-mk-stem="${esc(stemPlain)}" aria-pressed="${mkOn}" title="加入错题本 / Mistake book" data-zh="错题本" data-en="Mistake">错题本</button>
            <button type="button" class="tpdone${done ? " on" : ""}" data-act="done" title="标记已做 / Mark done" aria-label="标记已做 / Mark done" aria-pressed="${done}"><span class="tpdlab"><span data-lang="zh">已做</span><span data-lang="en">Done</span></span></button>
          </div>
        </div>
        <div class="qcolophon">
          <span>${esc(q.y)} · ${esc(q.sc)}${q.lv ? " " + esc(q.lv) : ""}${q.pp ? " · " + esc(q.pp) : ""}</span>
          <span>·</span>
          <span data-zh="${esc(q.tz)}" data-en="${esc(q.te)}">${esc(q.tz)}</span>
          ${q.bz ? `<span>·</span><span class="dlv-tag" data-lv="${lvNum}" title="难度 L${lvNum}（1 最易 · 5 最难） / Difficulty L${lvNum} (1 easiest · 5 hardest)" data-zh="${esc(q.bz)}" data-en="${esc(q.be)}">${esc(q.bz)}</span>` : ""}
          ${q.iss ? `<span>·</span><span class="col-warn" data-zh="原卷存疑" data-en="Scan unclear">原卷存疑</span>` : ""}
        </div>
      </div>
      <div class="tpcard">
        <p class="tpstem"><span data-lang="zh">${tex(q.zh || q.en)}</span><span data-lang="en">${tex(q.en)}</span></p>
        ${q.fig ? `<figure class="tpfig"><img src="../assets/papers/${q.s}/${esc(q.fig.src)}" alt="${esc(q.fig.alt || "题图")}"${q.fig.w && q.fig.h ? ` width="${q.fig.w}" height="${q.fig.h}"` : ""} loading="lazy">${(figZh(q.fig) || figEn(q.fig)) ? `<figcaption>${bi(figZh(q.fig), figEn(q.fig))}</figcaption>` : ""}</figure>` : ""}
        ${tableHtml(q.tbl)}
        ${partHtml(q)}
        ${q.op.length ? `<ol class="opts tpopts">${optHtml(q, rev)}</ol>` : ""}
        ${q.op.length ? `<div class="tpkeyrow"><button type="button" class="tplink" data-act="key" data-zh="${rev ? "收起答案" : "对答案"}" data-en="${rev ? "Hide key" : "Show key"}" aria-expanded="${rev}">${rev ? "收起答案" : "对答案"}</button></div>` : ""}
        ${q.iss ? `<details class="fold issue" data-k="issue" data-lazy="1"><summary><span class="fico">!</span><span class="ftitle" data-zh="录入说明 · 原卷存疑" data-en="Editor's note · scan unclear">录入说明 · 原卷存疑</span></summary><div class="fold-body"></div></details>` : ""}
        ${q.hint ? `<details class="fold hint" data-k="hint" data-lazy="1"><summary><span class="fico">?</span><span class="ftitle" data-zh="提示 · 卡住了再看" data-en="Hint">提示 · 卡住了再看</span></summary><div class="fold-body"></div></details>` : ""}
        ${(q.sol.length || q.alt) ? `<details class="fold sol" data-k="sol" data-lazy="1"><summary><span class="fico">=</span><span class="ftitle" data-zh="参考解 · 对了答案再开" data-en="Worked answer">参考解 · 对了答案再开</span></summary><div class="fold-body"></div></details>` : ""}
      </div>
    </article>`;
  }

  /* ---------- 正文：一页到底（先出前几题，其余空闲时分批补） ---------- */
  const FIRST_BATCH = 6;   // 首批同步渲染的题数（够铺满一屏）
  const SLICE_MS = 12;     // 之后每片最多占主线程 12ms，再让出

  function foldBody(kind, q) {
    if (kind === "sol") return solHtml(q);
    if (kind === "hint") return q.hint ? bi(q.hint, q.hintEn) : "";
    if (kind === "issue") return q.iss ? bi(q.iss, q.issEn) : "";
    return "";
  }

  /* 折叠区展开时才渲染公式：首屏只有摘要条，正文留空 */
  function fillFold(d, q) {
    if (d.dataset.filled === "1") return;
    const body = d.querySelector(".fold-body");
    if (body) body.innerHTML = foldBody(d.dataset.k, q);
    d.dataset.filled = "1";
  }

  /* ---------- 答案分栏：展开提示/参考解时挪到右栏（宽屏）或底部升层（窄屏），两块都收起挪回原位 ---------- */
  function syncTop() {
    const tb = document.querySelector(".topbar");
    const sticky = tb && getComputedStyle(tb).position === "sticky";
    document.documentElement.style.setProperty("--tps-top", ((sticky ? Math.round(tb.getBoundingClientRect().height) : 0) + 14) + "px");
  }
  /* 窄屏的升层是固定定位，同时开两张卡会叠成一团、还分不清属于哪一题：
     开这一张的提示/参考解时，把其他卡已经展开的折叠块收回原位，只留一层 */
  const NARROW = matchMedia("(max-width:1119px)");
  /* 收回某一张卡上已展开的提示/参考解，并让它回到原位 */
  function collapseCard(c) {
    const open = ["hint", "sol"].map((k) => c.querySelector(`.fold[data-k="${k}"][open]`)).filter(Boolean);
    if (!open.length) return;
    open.forEach((d) => { d.open = false; });
    syncSplit(c);
  }
  function closeOthers(card) {
    if (!NARROW.matches) return;
    document.querySelectorAll("article.tpqcard").forEach((c) => {
      if (c !== card) collapseCard(c);
    });
  }
  /* 宽屏展开/收起时整张卡向两侧「撑开 / 收回」：量改动前后的宽度和左边距，用 WAAPI 在两者之间过渡。
     窄屏是底部升层（CSS 动画负责），减少动效偏好下直接切换。 */
  const REDUCE = matchMedia("(prefers-reduced-motion:reduce)");
  function morph(card, change) {
    if (REDUCE.matches || NARROW.matches || !card.animate) { change(); return; }
    const w0 = card.getBoundingClientRect().width, m0 = parseFloat(getComputedStyle(card).marginLeft) || 0;
    change();
    const w1 = card.getBoundingClientRect().width, m1 = parseFloat(getComputedStyle(card).marginLeft) || 0;
    if (Math.abs(w1 - w0) < 2 && Math.abs(m1 - m0) < 2) return;
    if (card._morph) card._morph.cancel();
    const an = card._morph = card.animate(
      [{ width: w0 + "px", marginLeft: m0 + "px" }, { width: w1 + "px", marginLeft: m1 + "px" }],
      { duration: 300, easing: "cubic-bezier(.2,.75,.2,1)" }
    );
    an.onfinish = an.oncancel = () => { if (card._morph === an) card._morph = null; };
  }
  function syncSplit(card) {
    const box = card.querySelector(".tpcard");
    if (!box) return;
    /* 两块可能已经在右栏里，所以从整张卡片找，不能只在 .tpcard 里找 */
    const folds = ["hint", "sol"].map((k) => card.querySelector(`.fold[data-k="${k}"]`)).filter(Boolean);
    if (!folds.length) return;
    let aside = card.querySelector(":scope > .tpaside");
    const open = folds.some((d) => d.open);
    if (open) {
      closeOthers(card);
      morph(card, () => {
        if (!aside) { aside = document.createElement("aside"); aside.className = "tpaside"; card.appendChild(aside); }
        folds.forEach((d) => {
          if (!d._home) { d._home = document.createComment("fold-home"); d.before(d._home); }
          if (d.parentNode !== aside) aside.appendChild(d);
        });
        card.classList.add("split");
        syncTop();
      });
    } else if (card.classList.contains("split")) {
      morph(card, () => {
        folds.forEach((d) => {
          const m = d._home;
          if (m && m.parentNode && d.parentNode === aside) m.parentNode.insertBefore(d, m);
        });
        card.classList.remove("split");
        if (aside) aside.remove();
      });
    }
  }
  syncTop();
  /* 宽屏缩到窄屏时，已经开着的两张卡也会同时变升层：只留最靠上那一张，其余收回原位 */
  function dedupeNarrow() {
    if (!NARROW.matches) return;
    const cards = [...document.querySelectorAll("article.tpqcard.split")];
    if (cards.length < 2) return;
    cards.sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top);
    cards.slice(1).forEach((c) => collapseCard(c));
  }
  addEventListener("resize", () => { syncTop(); dedupeNarrow(); }, { passive: true });

  function renderMain() {
    const main = document.getElementById("tpmain");
    if (!DATA.length && !groups.some((g) => g.nn)) {
      hideLoad();
      main.innerHTML = `<p class="note">这一章暂时没有题。</p>`;
      return;
    }
    main.innerHTML = groups.map((g) => `
      <section class="tpblock" id="sec-${esc(g.no || "x")}">
        <h2 class="tpsechd"><b>${esc(g.no || "—")}</b><span data-zh="${esc(g.zh)}" data-en="${esc(g.en)}">${esc(g.zh)}</span>${cntHtml(g)}</h2>
        <div class="tpfill"></div>
        ${g.nhtml ? `<div class="tpnotes"><h3 class="tpnhd"><span data-lang="zh">笔记题</span><span data-lang="en">From the notes</span><i>${g.nn}</i></h3>${g.nhtml}</div>` : ""}
      </section>`).join("");
    const fill = [...main.querySelectorAll(".tpfill")];
    buildBar(main);

    if (!DATA.length) hideLoad();
    const flat = [];
    groups.forEach((g, gi) => g.items.forEach((q) => flat.push({ q, gi })));
    let pos = 0;
    const append = ({ q, gi }) => fill[gi].insertAdjacentHTML("beforeend", qCard(q));

    const t0 = performance.now();
    while (pos < FIRST_BATCH && pos < flat.length) append(flat[pos++]);
    const SHOW_AT = Math.min(20, flat.length);
    window.__FIRST_BATCH_MS = performance.now() - t0;

    /* 等目标题渲出来再跳（不阻塞：渲到哪就跳到哪） */
    let pendingId = null;
    const pendingJump = () => {
      if (!pendingId) return;
      const el = document.getElementById(pendingId);
      if (!el) return;
      pendingId = null;
      el.scrollIntoView({ behavior: "auto", block: "start" });
    };

    /* 剩余题目分片渲染：每片最多占 12ms 主线程，然后让出去处理点击/滚动 */
    (function drain() {
      if (pos >= flat.length) { window.__KTEX = KTEX; hideLoad(); pendingJump(); return; }
      const t = performance.now();
      while (pos < flat.length && performance.now() - t < SLICE_MS) append(flat[pos++]);
      if (pos >= SHOW_AT) hideLoad(); else setPct(0.7 + 0.3 * (pos / SHOW_AT));
      pendingJump();
      setTimeout(drain, 0);
    })();

    const idxOf = (card) => Number(card.dataset.i);

    /* 笔记题的「对答案」：与考题一致，先作答再显示答案 */
    main.addEventListener("click", (ev) => {
      const btn = ev.target.closest("[data-nkey]");
      if (!btn) return;
      const card = btn.closest(".qcard");
      const on = !card.classList.contains("revealed");
      card.classList.toggle("revealed", on);
      btn.setAttribute("aria-expanded", String(on));
      btn.dataset.zh = on ? "收起答案" : "对答案";
      btn.dataset.en = on ? "Hide key" : "Show key";
      btn.textContent = isEN() ? btn.dataset.en : btn.dataset.zh;
    });

    main.addEventListener("click", (ev) => {
      const btn = ev.target.closest("[data-act]");
      if (!btn) return;
      const card = btn.closest(".tpqcard");
      const q = byI.get(idxOf(card));
      if (btn.dataset.act === "done") {
        const on = isDone(q);
        const applyToggle = () => {
          LS.set(doneKey(q), on ? "" : "1");
          btn.classList.toggle("on", !on);
          btn.setAttribute("aria-pressed", String(!on));
          card.dataset.done = !on ? "1" : "0";
          refreshCount();
        };
        if (on && window.uecConfirm) {
          window.uecConfirm({
            zhTitle: "取消「已完成」标记？",
            enTitle: "Unmark as done?",
            zhBody: "取消后该题将重新计入本章未完成题量。",
            enBody: "This question will be counted as uncompleted again.",
            zhOk: "确认取消",
            enOk: "Unmark",
            onOk: applyToggle,
          });
        } else {
          applyToggle();
        }
      } else if (btn.dataset.act === "key") {
        const on = !card.classList.contains("revealed");
        card.classList.toggle("revealed", on);
        card.querySelectorAll(".tpo").forEach((li) => {
          const hit = li.dataset.ans === "1";
          li.classList.toggle("ans", on && hit);
          const tag = li.querySelector(".tag-ans");
          if (tag) tag.hidden = !(on && hit);
        });
        if (on) REVEAL.add(revKey(q)); else REVEAL.delete(revKey(q));
        btn.setAttribute("aria-expanded", String(on));
        const zh = on ? "收起答案" : "对答案";
        const en = on ? "Hide key" : "Show key";
        btn.dataset.zh = zh; btn.dataset.en = en;
        btn.textContent = isEN() ? en : zh;
      }
    });

    /* toggle 不冒泡，用捕获阶段接住：展开哪一块就现渲染哪一块 */
    main.addEventListener("toggle", (ev) => {
      const d = ev.target;
      if (!d || d.tagName !== "DETAILS") return;
      const card = d.closest(".tpqcard");
      if (!card) return;
      if (d.dataset.k === "hint" || d.dataset.k === "sol") {
        /* toggle 是排队派发的，open 状态可能还没落到 DOM 上；推到下一个任务再判分栏 */
        setTimeout(() => syncSplit(card), 0);
      }
      if (!d.open || d.dataset.lazy !== "1") return;
      fillFold(d, byI.get(idxOf(card)));
    }, true);

    /* 带 #题号 进来时不能把整章同步渲完（那是几秒的卡顿）：
       先补渲染到目标题出现，剩下的交给分片队列，渲到哪就跳到哪 */
    if (location.hash) {
      hideLoad();
      const want = location.hash.slice(1);
      if (document.getElementById(want)) {
        jump(want, false);
      } else {
        pendingId = want;
        let guard = 0;
        while (pos < flat.length && !document.getElementById(want) && guard < 12) { append(flat[pos++]); guard++; }
        pendingJump();
      }
    }
  }


  /* ---------- 吸顶进度条 + 小节 chips ---------- */
  const reduceMotion = () => window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const scrollBehavior = () => (reduceMotion() ? "auto" : "smooth");
  let barEl = null;
  function buildBar(main) {
    if (barEl || !groups.length) return;
    barEl = document.createElement("div");
    barEl.className = "tpbar";
    barEl.innerHTML = `<div class="tpprog" role="progressbar" aria-valuemin="0" aria-valuemax="${DATA.length}" aria-valuenow="0">
        <span class="tpprogtxt"><b class="tpdn">0</b> / ${DATA.length} <span data-lang="zh">已做</span><span data-lang="en">done</span></span>
        <span class="track"><span class="fill"></span></span>
      </div>
      <nav class="tpchips" aria-label="Sections">${groups.map((g) => `<a class="tpchip" href="#sec-${esc(g.no || "x")}" data-sec="sec-${esc(g.no || "x")}"><b>${esc(g.no || "—")}</b><span data-lang="zh">${esc(g.zh)}</span><span data-lang="en">${esc(g.en)}</span>${cntHtml(g)}</a>`).join("")}</nav>`;
    main.parentNode.insertBefore(barEl, main);
    /* 吸顶条高度写进 CSS 变量：锚点跳转（chips / J·K / #q-N）的落点都靠它算 */
    const syncH = () => document.documentElement.style.setProperty("--tpbar-h", Math.round(barEl.getBoundingClientRect().height) + "px");
    syncH();
    if (window.ResizeObserver) new ResizeObserver(syncH).observe(barEl); else window.addEventListener("resize", syncH);
    const chipRow = barEl.querySelector(".tpchips");
    const fadeEdges = () => {
      chipRow.classList.toggle("less", chipRow.scrollLeft > 2);
      chipRow.classList.toggle("more", chipRow.scrollLeft + chipRow.clientWidth < chipRow.scrollWidth - 2);
    };
    chipRow.addEventListener("scroll", fadeEdges, { passive: true });
    window.addEventListener("resize", fadeEdges);
    fadeEdges();
    barEl.querySelector(".tpchips").addEventListener("click", (e) => {
      const a = e.target.closest(".tpchip");
      if (!a) return;
      e.preventDefault();
      const t = document.getElementById(a.dataset.sec);
      if (!t) return;
      t.scrollIntoView({ behavior: scrollBehavior(), block: "start" });
      history.replaceState(null, "", "#" + a.dataset.sec);
    });
    let ticking = false;
    const onScroll = () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(() => { ticking = false; markActiveSection(); });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    markActiveSection();
  }
  const barBottom = () => (barEl ? barEl.getBoundingClientRect().bottom : 0);
  function markActiveSection() {
    if (!barEl) return;
    const line = barBottom() + 24;
    let cur = null;
    document.querySelectorAll(".tpblock").forEach((b) => {
      if (b.hidden) return;
      if (b.getBoundingClientRect().top <= line) cur = b;
    });
    const id = cur ? cur.id : (document.querySelector(".tpblock:not([hidden])") || {}).id;
    const row = barEl.querySelector(".tpchips");
    barEl.querySelectorAll(".tpchip").forEach((c) => {
      const on = c.dataset.sec === id;
      if (on !== c.classList.contains("on")) {
        c.classList.toggle("on", on);
        if (on) row.scrollTo({ left: c.offsetLeft - (row.clientWidth - c.offsetWidth) / 2, behavior: scrollBehavior() });
      }
      c.hidden = !!(document.getElementById(c.dataset.sec) || {}).hidden;
    });
  }
  function updateBar(done) {
    if (!barEl) return;
    const total = DATA.length || 1;
    barEl.querySelector(".tpdn").textContent = String(done);
    barEl.querySelector(".fill").style.width = Math.round((done / total) * 100) + "%";
    barEl.querySelector(".tpprog").setAttribute("aria-valuenow", String(done));
  }

  /* ---------- 键盘：J/K 上下题，A 对答案 ---------- */
  const visibleCards = () => [...document.querySelectorAll(".tpqcard")].filter((c) => !c.hidden && !(c.closest(".tpblock") || {}).hidden);
  function flash(card) {
    card.classList.add("tpcur");
    setTimeout(() => card.classList.remove("tpcur"), 900);
  }
  document.addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.shiftKey) return;
    const k = e.key.toLowerCase();
    if (k !== "j" && k !== "k" && k !== "a") return;
    const t = e.target;
    if (t && t.closest && t.closest("input,textarea,select,[contenteditable],dialog[open]")) return;
    const cards = visibleCards();
    if (!cards.length) return;
    const line = barBottom() + 14;
    if (k === "a") {
      const cur = cards.find((c) => c.getBoundingClientRect().bottom > line + 40);
      const btn = cur && cur.querySelector('[data-act="key"]');
      if (btn) { e.preventDefault(); btn.click(); }
      return;
    }
    let target = null;
    if (k === "j") target = cards.find((c) => c.getBoundingClientRect().top > line + 12);
    else for (const c of cards) if (c.getBoundingClientRect().top < line - 12) target = c;
    if (!target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: scrollBehavior(), block: "start" });
    flash(target);
  });

  /* 侧栏锚点跳转 */
  function jump(id, push = true) {
    const el = document.getElementById(id);
    if (!el) return;
    el.scrollIntoView({ behavior: push ? scrollBehavior() : "auto", block: "start" });
    if (push) history.replaceState(null, "", `#${id}`);
    document.querySelectorAll(".tpq").forEach((a) => a.classList.toggle("on", a.dataset.i === String(Number(el.dataset.i))));
  }

  const chDone = () => MAN.keys.filter((k) => LS.get("uec-done-" + k, "") === "1").length;
  const refreshCount = () => {
    const done = DATA.filter(isDone).length;
    const cnt = document.querySelector(".tpcnt");
    const all = chDone();
    const left = TOTAL - all;
    updateBar(done);
    /* 首页章节网格读这份进度（章号 → 已做/总数） */
    try {
      const P = JSON.parse(LS.get("uec-prog", "{}") || "{}");
      P[CUR.no] = { d: all, t: TOTAL };
      LS.set("uec-prog", JSON.stringify(P));
    } catch {}
    if (cnt) {
      cnt.dataset.zh = `${DATA.length} 题 · 已做 ${done}`;
      cnt.dataset.en = `${DATA.length} questions · ${done} done`;
      cnt.textContent = document.body.dataset.lang === "en" ? cnt.dataset.en : cnt.dataset.zh;
    }
    /* 预渲染页（Speculation Rules）会先跑脚本但用户还没真进来：
       此时不能把该章记成「上次浏览」，等真正激活再写。 */
    const markLast = () => {
      try {
        LS.set("uec-last", JSON.stringify({ id: CUR.id, no: CUR.no, zh: CUR.zh, en: CUR.en, left, s: selStr }));
      } catch {}
    };
    if (document.prerendering) document.addEventListener("prerenderingchange", markLast, { once: true });
    else markLast();
  };

  renderMain();
  refreshCount();

  /* 难度/状态筛选 & 重置本章进度（需二次确认） */
  const fbar = document.getElementById("tpFilters");
  if (fbar) {
    let curFilter = "all", curType = "all";
    const applyFilter = () => {
      document.querySelectorAll(".tpqcard").forEach((c) => {
        const lv = Number(c.dataset.lv || 0);
        const dn = c.dataset.done === "1";
        let show = curType !== "note";
        if (curFilter === "12") show = show && lv >= 1 && lv <= 2;
        else if (curFilter === "3") show = show && lv === 3;
        else if (curFilter === "45") show = show && lv >= 4;
        else if (curFilter === "todo") show = show && !dn;
        c.hidden = !show;
      });
      /* 笔记题没有难度：按难度筛时不显示，其余照常 */
      const noteOk = curType !== "exam" && !/^(12|3|45)$/.test(curFilter);
      document.querySelectorAll(".tpnotes").forEach((n) => { n.hidden = !noteOk; });
      document.querySelectorAll(".tpblock").forEach((b) => {
        b.hidden = !(b.querySelector(".tpqcard:not([hidden])") || b.querySelector(".tpnotes:not([hidden])"));
      });
      markActiveSection();
    };
    const preset = fbar.querySelector(`[data-tf="${/^(12|3|45)$/.test(params.get("lv") || "") ? params.get("lv") : "all"}"]`);
    if (params.get("lv") && preset) {
      curFilter = preset.dataset.tf;
      fbar.querySelectorAll("[data-tf]").forEach((x) => x.setAttribute("aria-pressed", String(x === preset)));
      applyFilter();
      new MutationObserver(applyFilter).observe(mainEl, { childList: true, subtree: true });
    }
    fbar.addEventListener("click", (e) => {
      const t = e.target.closest("[data-tt]");
      if (t) {
        curType = t.dataset.tt;
        fbar.querySelectorAll("[data-tt]").forEach((x) => x.setAttribute("aria-pressed", String(x === t)));
        applyFilter();
        return;
      }
      const b = e.target.closest("[data-tf]");
      if (!b) return;
      curFilter = b.dataset.tf;
      fbar.querySelectorAll("[data-tf]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
      applyFilter();
    });
  }
  const resetBtn = document.getElementById("tpReset");
  if (resetBtn) {
    resetBtn.addEventListener("click", () => {
      const doReset = () => {
        MAN.keys.forEach((k) => LS.set("uec-done-" + k, ""));
        document.querySelectorAll(".tpdone.on").forEach((b) => {
          b.classList.remove("on");
          b.setAttribute("aria-pressed", "false");
        });
        document.querySelectorAll(".tpqcard").forEach((c) => { c.dataset.done = "0"; });
        refreshCount();
      };
      if (window.uecConfirm) {
        window.uecConfirm({
          zhTitle: "重置本章做题进度？",
          enTitle: "Reset chapter progress?",
          zhBody: "将清空本章所有题目的「已做」勾选记录，此操作不可撤销。",
          enBody: "This will clear all completed checkmarks for this chapter.",
          zhOk: "确认重置",
          enOk: "Reset",
          danger: true,
          onOk: doReset,
        });
      } else {
        doReset();
      }
    });
  }

  window.__RENDER_MS = Math.round(performance.now());
  window.__KTEX = KTEX;
})();