/* 组卷工作区：抽题 → 作答 → 交卷批改。零依赖，数据一次性从 data/drill.json 读入。 */
(() => {
  const K = window.katex;
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const CONJ = '<span class="conj"><span data-lang="zh">或</span><span data-lang="en">or</span></span>';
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
  /* 界面串：T() 产出双片段（CSS 切换），t() 按当前语言取纯文本（给 textContent 与属性用）。 */
  const langNow = () => (document.body.dataset.lang === "en" ? "en" : "zh");
  const t = (zh, en) => (langNow() === "en" ? en : zh);
  const T = (zh, en) => `<span data-lang="zh">${zh}</span><span data-lang="en">${en}</span>`;

  /* 图注：两套键名并存（caption 中 + captionEn 英 / captionZh 中 + caption 英），
     按「槽里是不是中文」判定，不按哪个键先出现——口径与 tools/figcap.mjs 一致。 */
  const CJK = /[\u4e00-\u9fff]/;
  const figZh = (f) => {
    if (!f) return "";
    const z = String(f.captionZh ?? "").trim();
    if (z) return z;
    const c = String(f.caption ?? "").trim();
    return CJK.test(c) ? c : "";
  };
  const figEn = (f) => {
    if (!f) return "";
    const e = String(f.captionEn ?? "").trim();
    if (e) return e;
    const c = String(f.caption ?? "").trim();
    return c && !CJK.test(c) ? c : "";
  };
  const hasCaption = (f) => !!(f && (String(f.caption ?? "").trim() || String(f.captionZh ?? "").trim() || String(f.captionEn ?? "").trim()));

  const CHLIST = JSON.parse(document.getElementById("ch-list").textContent);
  const $ = (s) => document.querySelector(s);

  /* ---------- 状态 ---------- */
  const S = {
    data: [], byId: new Map(),
    sel: new Set(),            // 选中的章
    n: 10, diff: "all", limit: 0,
    paper: "all",              // all | p1（试卷一·选择）| p2（试卷二·作答）
    items: [], ids: [],
    answers: {},               // i -> option idx
    flags: new Set(),
    self: {},                  // i -> true/false
    submitted: false,
    startedAt: 0,
    pickWarn: "",
  };
  const idOf = (q) => `${q.s}-${q.a}${q.pl ? "-" + q.pl : ""}`;
  const LSKEY = "uec-drill-session-v1";
  const save = () => {
    try {
      localStorage.setItem(LSKEY, JSON.stringify({
        ids: S.ids, answers: S.answers, flags: [...S.flags], self: S.self,
        submitted: S.submitted, startedAt: S.startedAt, limit: S.limit,
        paper: S.paper, n: S.n, diff: S.diff, sel: [...S.sel],
      }));
    } catch {}
  };
  const load = () => { try { return JSON.parse(localStorage.getItem(LSKEY) || "null"); } catch { return null; } };

  /* ---------- 配置条 ---------- */
  const chGrid = $("#chGrid"), chPanel = $("#chPanel"), btnCh = $("#btnCh"), chSummary = $("#chSummary");

  function renderChGrid() {
    chGrid.innerHTML = CHLIST.map((c) =>
      `<button class="chip${S.sel.has(c.no) ? " on" : ""}" data-ch="${c.no}"><i>CH ${String(c.no).padStart(2, "0")}</i><span>${T(esc(c.zh), esc(c.en))}</span><s>${c.n}</s></button>`
    ).join("");
    $("#chCount").textContent = S.sel.size ? t(`已选 ${S.sel.size} 章`, `${S.sel.size} selected`) : t("未选 = 全站", "None = all");
    chSummary.textContent = S.sel.size ? t(`已选 ${S.sel.size} 章`, `${S.sel.size} selected`) : t("全部 35 章", "All 35 chapters");
  }
  chGrid.addEventListener("click", (e) => {
    const b = e.target.closest("[data-ch]"); if (!b) return;
    const no = Number(b.dataset.ch);
    S.sel.has(no) ? S.sel.delete(no) : S.sel.add(no);
    b.classList.toggle("on", S.sel.has(no));
    $("#chCount").textContent = S.sel.size ? t(`已选 ${S.sel.size} 章`, `${S.sel.size} selected`) : t("未选 = 全站", "None = all");
    chSummary.textContent = S.sel.size ? t(`已选 ${S.sel.size} 章`, `${S.sel.size} selected`) : t("全部 35 章", "All 35 chapters");
  });
  btnCh.addEventListener("click", () => {
    chPanel.hidden = !chPanel.hidden;
    btnCh.setAttribute("aria-expanded", String(!chPanel.hidden));
  });
  $("#chAll").addEventListener("click", () => { CHLIST.forEach((c) => S.sel.add(c.no)); renderChGrid(); });
  $("#chNone").addEventListener("click", () => { S.sel.clear(); renderChGrid(); });
  $("#chClose").addEventListener("click", () => { chPanel.hidden = true; btnCh.setAttribute("aria-expanded", "false"); });

  $("#nGroup").addEventListener("click", (e) => {
    const b = e.target.closest("[data-n]"); if (!b) return;
    S.n = Number(b.dataset.n);
    [...$("#nGroup").querySelectorAll("button")].forEach((x) => x.classList.toggle("on", x === b));
  });

  /* 卷别：试卷一 = 选择题，试卷二 = 作答（含填空/结构题）。题量档位跟着换 */
  const N_BY_PAPER = { all: [10, 20, 27], p1: [10, 20, 25, 30], p2: [3, 5, 8, 12] };
  const isP1 = (q) => !!(q.op && q.op.length);
  function renderN() {
    const list = N_BY_PAPER[S.paper] || N_BY_PAPER.all;
    if (!list.includes(S.n)) S.n = S.paper === "p2" ? 5 : S.paper === "p1" ? 20 : 10;
    $("#nGroup").innerHTML = `<b>${T("题量", "Questions")}</b>` + list.map((n) => `<button data-n="${n}"${n === S.n ? ' class="on"' : ""}>${n}</button>`).join("");
  }
  $("#pGroup").addEventListener("click", (e) => {
    const b = e.target.closest("[data-p]"); if (!b) return;
    S.paper = b.dataset.p;
    [...$("#pGroup").querySelectorAll("button")].forEach((x) => x.classList.toggle("on", x === b));
    renderN();
  });
  $("#dGroup").addEventListener("click", (e) => {
    const b = e.target.closest("[data-d]"); if (!b) return;
    S.diff = b.dataset.d;
    [...$("#dGroup").querySelectorAll("button")].forEach((x) => x.classList.toggle("on", x === b));
  });
  $("#tGroup").addEventListener("click", (e) => {
    const b = e.target.closest("[data-t]"); if (!b) return;
    S.limit = Number(b.dataset.t);
    [...$("#tGroup").querySelectorAll("button")].forEach((x) => x.classList.toggle("on", x === b));
  });

  /* ---------- 抽题 ---------- */
  const lv = (q) => { const m = String(q.bz || "").match(/L(\d)/); return m ? Number(m[1]) : 0; };
  function pick() {
    let pool = S.data.filter((q) => {
      if (S.sel.size && !S.sel.has(q.ch)) return false;
      if (S.paper === "p1") return isP1(q) && q.an != null;
      if (S.paper === "p2") return !isP1(q);
      return !isP1(q) || q.an != null;
    });
    if (S.diff !== "all") {
      const lo = S.diff === "12" ? 1 : S.diff === "3" ? 3 : 4;
      const hi = S.diff === "12" ? 2 : S.diff === "3" ? 3 : 5;
      const f = pool.filter((q) => { const l = lv(q); return l >= lo && l <= hi; });
      if (f.length >= 3) pool = f;
    }
    for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [pool[i], pool[j]] = [pool[j], pool[i]]; }
    // 尽量不重复同一卷
    const seen = new Set(), out = [];
    for (const q of pool) { if (seen.has(q.s)) continue; seen.add(q.s); out.push(q); if (out.length >= S.n) break; }
    for (const q of pool) { if (out.length >= S.n) break; if (!out.includes(q)) out.push(q); }
    return out;
  }

  /* ---------- 渲染题卡 ---------- */
  function optHtml(q, i) {
    const picked = S.answers[i];
    return `<ol class="opts${S.submitted ? " locked" : ""}" data-opts="${i}">` + (q.op || []).map((o, k) => {
      const body = typeof o === "string" ? tex(o) : bi(o.zh, o.en);
      const cls = ["opt"];
      if (S.submitted) {
        if (k === q.an) cls.push("keyed");
        else if (k === picked) cls.push("picked");
      } else if (k === picked) cls.push("picked");
      const mark = S.submitted ? (k === q.an ? '<em class="tick">✓</em>' : (k === picked ? '<em class="cross">✕</em>' : "")) : "";
      return `<li class="${cls.join(" ")}" data-k="${k}"><b>${"ABCD"[k]}</b><span>${body}</span>${mark}</li>`;
    }).join("") + `</ol>`;
  }

  function tableHtml(t) {
    if (!t) return "";
    const cell = (c) => (c && typeof c === "object" ? bi(String(c.zh ?? ""), String(c.en ?? "")) : tex(c));
    return `<table class="ftab"><thead><tr>${t.head.map((h) => `<th>${cell(h)}</th>`).join("")}</tr></thead><tbody>` +
      t.rows.map((r) => `<tr>${r.map((c, i) => (i === 0 ? `<th scope="row">${cell(c)}</th>` : `<td>${cell(c)}</td>`)).join("")}</tr>`).join("") +
      `</tbody></table>`;
  }
  function partsHtml(q) {
    if (!q.parts || !q.parts.length) return "";
    return q.parts.map((p) => `<div class="tppart"><span class="plabel">${esc(p.l)}</span><div class="pbody"><p class="stem">${bi(p.zh || p.en, p.en)}</p>${tableHtml(p.tbl)}</div></div>`).join("");
  }
  function solHtml(q) {
    const rows = (q.sol || []).map((x) => `<div class="srow"><span class="slabel">${esc(x.label)}</span><div class="stext">${bi(x.text, x.textEn)}</div></div>`).join("");
    const alt = q.alt ? `<div class="srow"><span class="slabel">${T("另解", "Alt. method")}</span><div class="stext">${typeof q.alt === "string" ? tex(q.alt) : bi(q.alt.body, q.alt.bodyEn)}</div></div>` : "";
    return rows + alt;
  }

  function verdictHtml(q, i) {
    if (!S.submitted) return "";
    if (!(q.op && q.op.length)) {
      const s = S.self[i];
      return `<div class="selfgrade" data-self-box="${i}">
        <span data-lang="zh">主观题自评：</span><span data-lang="en">Self-grade: </span>
        <button type="button" class="sg-btn${s === true ? " on ok" : ""}" data-self="${i}" data-v="1">✓ <span data-lang="zh">做对了</span><span data-lang="en">Got it</span></button>
        <button type="button" class="sg-btn${s === false ? " on bad" : ""}" data-self="${i}" data-v="0">✕ <span data-lang="zh">没做对</span><span data-lang="en">Missed</span></button>
      </div>`;
    }
    const picked = S.answers[i];
    if (picked == null) return `<p class="verdict bad">${T(`未作答 · 正确答案 ${"ABCD"[q.an]}`, `Not answered · answer ${"ABCD"[q.an]}`)}</p>`;
    return picked === q.an
      ? `<p class="verdict ok">${T("✓ 正确", "✓ Correct")}</p>`
      : `<p class="verdict bad">${T(`✕ 选 ${"ABCD"[picked]}，正确答案 ${"ABCD"[q.an]}`, `✕ Chose ${"ABCD"[picked]}, answer is ${"ABCD"[q.an]}`)}</p>`;
  }

  function qCard(q, i) {
    const lvTxt = q.bz ? String(q.bz).replace(/^.*?·\s*/, "") : "";
    const isMc = !!(q.op && q.op.length);
    const statusCls = S.submitted
      ? (isMc ? (S.answers[i] === q.an ? " is-ok" : " is-bad") : (S.self[i] === true ? " is-ok" : S.self[i] === false ? " is-bad" : ""))
      : "";
    return `<article class="qcard${statusCls}" id="qc-${i}" data-i="${i}">
      <div class="qhead">
        <span class="qno">Q${String(i + 1).padStart(2, "0")}</span>
        ${q.mk && !(q.op && q.op.length) ? `<span class="qmk">${esc(String(q.mk).replace(/%$/, ""))}%</span>` : ""}
        <span class="badge">CH ${String(q.ch).padStart(2, "0")} · ${T(esc(q.chz), esc(q.che || q.chz))}</span>
        <span class="badge">${esc(q.y)} · ${T(esc(q.sc), esc(q.scEn || q.sc))}</span>
        ${lvTxt ? `<span class="badge diff">${esc(lvTxt)}</span>` : ""}
        <div class="qmeta"><button class="flagbtn${S.flags.has(i) ? " on" : ""}" data-flag="${i}" title="${t("标记存疑", "Flag for review")}">◆</button></div>
      </div>
      <p class="stem">${bi(q.zh || q.en, q.en)}</p>
      ${q.fig ? `<figure class="qfig"><img src="assets/papers/${esc(q.s)}/${esc(q.fig.src)}" alt="${t("题图", "Question figure")}"${q.fig.w && q.fig.h ? ` width="${q.fig.w}" height="${q.fig.h}"` : ""} loading="lazy">${hasCaption(q.fig) ? `<figcaption>${bi(figZh(q.fig), figEn(q.fig))}</figcaption>` : ""}</figure>` : ""}
      ${tableHtml(q.tbl)}
      ${partsHtml(q)}
      ${q.op && q.op.length ? optHtml(q, i) : ""}
      ${q.op && q.op.length ? "" : `<div class="workspace"><span data-lang="zh">作答区 · 在纸上写</span><span data-lang="en">Working space · write on paper</span></div>`}
      ${verdictHtml(q, i)}
      ${(() => {
        const hasSol = !!((q.sol && q.sol.length) || q.alt);
        const examLocked = S.limit > 0 && !S.submitted;
        if (!q.hint && !hasSol) return "";
        if (examLocked) return `<div class="locked-note"><span data-lang="zh">模拟考模式：提示与参考解在交卷后解锁。</span><span data-lang="en">Exam mode: hints and worked answers unlock after you hand in.</span></div>`;
        return (q.hint ? `<details class="fold" data-k="hint"><summary><span class="fico">?</span>${T("提示 · 卡住了再看", "Hint · only if stuck")}</summary><div class="fold-body">${bi(q.hint, q.hintEn)}</div></details>` : "")
          + (hasSol ? `<details class="fold" data-k="sol"><summary><span class="fico">=</span>${T("参考解 · 对了答案再开", "Worked answer · after checking")}</summary><div class="fold-body">${solHtml(q)}</div></details>` : "");
      })()}
    </article>`;
  }

  /* ---------- 渲染整体 ---------- */
  const qcol = $("#qcol"), matrix = $("#matrix"), btnSubmit = $("#btnSubmit"), btnAgain = $("#btnAgain");

  function renderSheet() {
    matrix.innerHTML = S.items.map((q, i) => {
      const cls = ["cell"];
      const isMc = !!(q.op && q.op.length);
      if (S.submitted) {
        if (isMc) cls.push(S.answers[i] != null && S.answers[i] === q.an ? "ok" : "bad");
        else if (S.self[i] === true) cls.push("ok");
        else if (S.self[i] === false) cls.push("bad");
      } else if (S.answers[i] != null) cls.push("done");
      if (S.flags.has(i)) cls.push("flag");
      return `<button class="${cls.join(" ")}" data-jump="${i}">${i + 1}</button>`;
    }).join("");
    const mcTotal = S.items.filter((q) => q.op && q.op.length).length;
    const answered = S.items.filter((q, i) => (q.op && q.op.length ? S.answers[i] != null : S.self[i] != null)).length;
    btnSubmit.disabled = !S.items.length || S.submitted;
    /* 空态保持静态模板的「交卷并批改」：此前会落到下面的 else 分支写成「交卷对答案」，
       与静态模板不一致，也和 applyLangTexts() 打架。 */
    btnSubmit.textContent = !S.items.length ? t("交卷并批改", "Hand in & mark")
      : S.submitted ? t("已交卷", "Handed in")
        : (mcTotal ? t(`交卷并批改（${answered}/${S.items.length}）`, `Hand in & mark (${answered}/${S.items.length})`) : t("交卷对答案", "Hand in & check"));
    btnAgain.hidden = !S.submitted;
    syncSheetSpace();
  }

  /* 窄屏答题卡是 position:fixed 贴在底部，高度随题量涨（10 题 2 行、27 题 6 行）。
     把实测高度写进 --sheet-h，让 .main 的 padding-bottom 跟着变，否则最后一题的尾部
     会被那张卡永久压住——滚到底也露不出来。 */
  function syncSheetSpace() {
    const s = document.querySelector(".col-s");
    if (!s) return;
    const fixed = getComputedStyle(s).position === "fixed";
    const h = fixed ? Math.round(s.getBoundingClientRect().height) : 0;
    document.documentElement.style.setProperty("--sheet-h", h + "px");
  }
  syncSheetSpace();
  addEventListener("resize", syncSheetSpace);

  function paperHead() {
    const n = S.items.length;
    if (S.paper === "p1") {
      return `<header class="paperhead"><div class="ph-l"><b>${T("试卷一", "Paper 1")}</b><span>PAPER 1</span></div>
        <div class="ph-r"><em>${T(`选择题 · 共 ${n} 题`, `${n} multiple-choice questions`)}</em><i>${T("每题选一个答案", "Pick one answer per question")}</i></div></header>`;
    }
    if (S.paper === "p2") {
      return `<header class="paperhead"><div class="ph-l"><b>${T("试卷二", "Paper 2")}</b><span>PAPER 2</span></div>
        <div class="ph-r"><em>${T(`作答题 · 共 ${n} 题`, `${n} written questions`)}</em><i>${T("在纸上写过程，交卷后对答案", "Work on paper, check after handing in")}</i></div></header>`;
    }
    return `<header class="paperhead"><div class="ph-l"><b>${T("综合练习", "Mixed set")}</b><span>MIXED</span></div>
      <div class="ph-r"><em>${T(`共 ${n} 题`, `${n} questions`)}</em><i>${T("选择题自动批改，作答题目评", "Multiple choice auto-marked; written answers self-graded")}</i></div></header>`;
  }

  function renderAll() {
    qcol.className = "col-q" + (S.paper === "p1" ? " p1" : S.paper === "p2" ? " p2" : "");
    if (!S.items.length) {
      qcol.innerHTML = `<p class="empty" data-lang="zh">选好条件，按「抽题开始」。默认从全站 1401 道试卷题里随机取 10 道。</p>
        <p class="empty" data-lang="en">Pick your filters, then press Start. By default it draws 10 random questions from all 1401 paper questions.</p>
        <div class="qstart" role="group" aria-label="Quick start">
          <button type="button" class="qs" data-quick="all,10,all,0"><b>${T("随机 10 题", "Random 10")}</b><span class="qsd">${T("全站 · 不限时 · 先热身", "Whole bank · untimed · warm-up")}</span></button>
          <button type="button" class="qs" data-quick="p1,20,all,0"><b>${T("选择题 20 题", "20 multiple-choice")}</b><span class="qsd">${T("试卷一 · 不限时 · 练手感", "Paper 1 · untimed · get the feel")}</span></button>
          <button type="button" class="qs" data-quick="p2,5,all,45"><b>${T("模拟考 · 试卷二", "Mock exam · Paper 2")}</b><span class="qsd">${T("5 题 · 45 分钟计时", "5 questions · 45 min timer")}</span></button>
        </div>`;
      if (S.pickWarn) qcol.insertAdjacentHTML("afterbegin", `<p class="pickwarn">${S.pickWarn}</p>`);
      renderSheet(); renderTimer(); return;
    }
    const res = S.submitted ? resultHtml() : "";
    qcol.innerHTML = paperHead() + res + S.items.map(qCard).join("");
    renderSheet(); renderTimer();
  }

  function resultHtml() {
    const mc = S.items.map((q, i) => ({ q, i })).filter(({ q }) => q.op && q.op.length);
    const right = mc.filter(({ q, i }) => S.answers[i] === q.an).length;
    const rate = mc.length ? Math.round((right / mc.length) * 100) : 0;
    return `<div class="result"><b>${right}/${mc.length}</b><span>${T(`正确率 ${rate}%`, `${rate}% correct`)}${S.self && Object.keys(S.self).length ? T(` · 自评 ${Object.values(S.self).filter(Boolean).length}/${Object.keys(S.self).length}`, ` · self-graded ${Object.values(S.self).filter(Boolean).length}/${Object.keys(S.self).length}`) : ""}</span>
      <button id="btnRetrySame">${T("重做这一组", "Redo this set")}</button></div>`;
  }

  /* ---------- 计时 ---------- */
  let tick = null;
  function renderTimer() {
    const clock = $("#clock"), note = $("#timerNote");
    if (!S.items.length) { clock.textContent = "--:--"; clock.classList.remove("warn"); note.textContent = t("不限时", "No limit"); return; }
    if (!S.limit) { clock.textContent = "∞"; clock.classList.remove("warn"); note.textContent = t("练习模式", "Practice mode"); return; }
    const left = Math.max(0, S.limit * 60 - Math.floor((Date.now() - S.startedAt) / 1000));
    const mm = String(Math.floor(left / 60)).padStart(2, "0"), ss = String(left % 60).padStart(2, "0");
    clock.textContent = `${mm}:${ss}`;
    clock.classList.toggle("warn", left <= 60);
    note.textContent = left <= 0 ? t("时间到", "Time's up") : t("模拟考模式", "Exam mode");
  }
  function startTick() {
    clearInterval(tick);
    tick = setInterval(() => {
      if (!S.items.length || !S.limit || S.submitted) return;
      renderTimer();
      const left = Math.max(0, S.limit * 60 - Math.floor((Date.now() - S.startedAt) / 1000));
      if (left <= 0 && !S.submitted) submit();
    }, 1000);
  }

  /* ---------- 交互 ---------- */
  qcol.addEventListener("click", (e) => {
    const flag = e.target.closest("[data-flag]");
    if (flag) {
      const i = Number(flag.dataset.flag);
      S.flags.has(i) ? S.flags.delete(i) : S.flags.add(i);
      flag.classList.toggle("on", S.flags.has(i));
      renderSheet(); save(); return;
    }
    const li = e.target.closest(".opt");
    if (li && !S.submitted) {
      const ol = li.closest("[data-opts]");
      const i = Number(ol.dataset.opts);
      const k = Number(li.dataset.k);
      S.answers[i] = k;
      ol.querySelectorAll(".opt").forEach((x) => x.classList.toggle("picked", x === li));
      renderSheet(); save();
    }
    const retry = e.target.closest("#btnRetrySame");
    if (retry) { run(true); return; }
    const sg = e.target.closest("[data-self]");
    if (sg) {
      const i = Number(sg.dataset.self);
      const val = sg.dataset.v === "1";
      S.self[i] = S.self[i] === val ? undefined : val;
      if (S.self[i] === undefined) delete S.self[i];
      renderAll(); save();
    }
  });

  matrix.addEventListener("click", (e) => {
    const b = e.target.closest("[data-jump]"); if (!b) return;
    const el = document.getElementById(`qc-${b.dataset.jump}`);
    /* 用 start + .qcard 的 scroll-margin-top 落位，不用 center：
       卡片比视口高时，center 会把题头推到 sticky 顶栏后面（顶栏 57+bar ~57=114px），
       而 start + scroll-margin 无论卡多高都停在顶栏下沿之内。 */
    if (el) el.scrollIntoView({ block: "start" });
  });

  function submit() {
    if (!S.items.length || S.submitted) return;
    const blank = S.items.filter((q, i) => (q.op && q.op.length ? S.answers[i] == null : S.self[i] == null)).length;
    const doSubmit = () => { S.submitted = true; renderAll(); save(); };
    if (!window.uecConfirm) { doSubmit(); return; }
    window.uecConfirm({
      zhTitle: blank ? `还有 ${blank} 题未作答，确认交卷？` : "确认交卷并批改？",
      enTitle: blank ? `${blank} question${blank > 1 ? "s" : ""} still blank — hand in anyway?` : "Hand in and mark?",
      zhBody: blank
        ? "未作答的题会按「未答」计入结果，交卷后不能改答案。"
        : "交卷后答案锁定，不能再修改。",
      enBody: blank
        ? "Blank answers are counted as unanswered. You cannot change answers after handing in."
        : "Answers lock after you hand in and can no longer be changed.",
      zhOk: "交卷", enOk: "Hand in",
      onOk: doSubmit,
    });
  }
  btnSubmit.addEventListener("click", submit);
  btnAgain.addEventListener("click", () => run(false));

  $("#btnRun").addEventListener("click", () => run(false));
  /* 空态的「快速开始」：先点对应的配置按钮（它们各自维护 S），再点「抽题开始」 */
  qcol.addEventListener("click", (e) => {
    const b = e.target.closest("[data-quick]");
    if (!b) return;
    const [p, n, d, t] = b.dataset.quick.split(",");
    [`#pGroup [data-p="${p}"]`, `#nGroup [data-n="${n}"]`, `#dGroup [data-d="${d}"]`, `#tGroup [data-t="${t}"]`].forEach((sel) => { const x = document.querySelector(sel); if (x) x.click(); });
    $("#btnRun").click();
  });

  function run(keepSame) {
    if (!S.data.length) {
      dataError(t("题库是空的。", "The question bank is empty."));
      return;
    }
    S.pickWarn = "";
    if (keepSame && S.items.length) {
      S.answers = {}; S.flags.clear(); S.self = {}; S.submitted = false; S.startedAt = Date.now();
    } else {
      S.items = pick();
      if (!S.items.length) {
        S.ids = [];
        S.pickWarn = '<span data-lang="zh">这个条件下没有可抽的题：换个章节，或把难度放宽到「全部」。</span><span data-lang="en">No questions match these filters — pick other chapters or widen the difficulty.</span>';
        renderAll(); save();
        return;
      }
      S.ids = S.items.map(idOf);
      S.answers = {}; S.flags.clear(); S.self = {}; S.submitted = false; S.startedAt = Date.now();
    }
    renderAll(); save(); startTick();
    chPanel.hidden = true; btnCh.setAttribute("aria-expanded", "false");
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  /* ---------- 语言 ---------- */
  /* 顶栏等 data-zh/data-en 元素：与 build.mjs 的 LANGJS 同一套做法。
     内容区仍走 [data-lang] 片段（drill.css 的 display 规则），这里只负责属性式文案。 */
  const applyLang = () => {
    const l = document.body.dataset.lang === "en" ? "en" : "zh";
    document.documentElement.lang = l === "zh" ? "zh-CN" : "en";
    document.title = l === "en" ? "Drill · uecmath" : "组卷练习 · uecmath";
    document.querySelectorAll("[data-zh][data-en]").forEach((el) => {
      const v = el.dataset[l];
      if (v != null) el.textContent = v;
    });
    applyLangTexts();
  };

  /* textContent 与属性式文案不在 [data-zh]/[data-lang] 里，切语言后要重算一次。
     renderSheet()/renderTimer() 自己按空态、练习模式、考试模式分叉，这里不重复判断。 */
  function applyLangTexts() {
    const cc = $("#chCount");
    if (cc) cc.textContent = S.sel.size ? t(`已选 ${S.sel.size} 章`, `${S.sel.size} selected`) : t("未选 = 全站", "None = all");
    if (chSummary) chSummary.textContent = S.sel.size ? t(`已选 ${S.sel.size} 章`, `${S.sel.size} selected`) : t("全部 35 章", "All 35 chapters");
    renderN();
    document.querySelectorAll("[data-flag]").forEach((b) => { b.title = t("标记存疑", "Flag for review"); });
    document.querySelectorAll(".qfig img").forEach((im) => { im.alt = t("题图", "Question figure"); });
    renderSheet();
    renderTimer();
  }
  document.querySelectorAll("[data-lang-btn]").forEach((b) => {
    b.addEventListener("click", () => {
      document.body.dataset.lang = b.dataset.langBtn;
      document.querySelectorAll("[data-lang-btn]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
      applyLang();
      try { localStorage.setItem("uecmath-lang", b.dataset.langBtn); } catch {}
    });
  });
  const savedLang = (() => { try { return localStorage.getItem("uecmath-lang"); } catch { return null; } })();
  /* 取值顺序与全站 LANGJS 一致：?lang= > 存档 > 默认（默认 zh）。?lang= 只对本次生效，不写回存档。 */
  const qLang = new URLSearchParams(location.search).get("lang");
  const pickLang = qLang === "zh" || qLang === "en" ? qLang
    : (savedLang === "zh" || savedLang === "en" ? savedLang : "zh");
  if (pickLang === "en") document.body.dataset.lang = "en";
  document.querySelectorAll("[data-lang-btn]").forEach((x) =>
    x.setAttribute("aria-pressed", String(x.dataset.langBtn === pickLang)));
  applyLang();

  /* ---------- 布局诊断（?diag=1） ---------- */
  if (new URLSearchParams(location.search).has("diag")) {
    setTimeout(() => {
      const q = (id) => { const e = document.getElementById(id); return id + "=" + (e ? e.offsetWidth + "/" + e.scrollWidth : "null"); };
      const parts = ["bar", "barIn", "barScroll", "btnRun", "main", "qcol", "wrap"].map(q);
      const first = document.querySelector(".qcard");
      parts.push("qcard=" + (first ? first.offsetWidth + "/" + first.scrollWidth : "null"));
      parts.push("vw=" + document.documentElement.clientWidth, "body=" + document.body.scrollWidth);
      document.title = "DIAG " + parts.join(" ");
      const box = document.createElement("pre");
      box.textContent = parts.join("\n");
      box.style.cssText = "position:fixed;inset:0 auto auto 0;z-index:9999;background:#fff;color:#000;font:11px/1.4 monospace;padding:6px;margin:0;white-space:pre-wrap;max-width:100vw";
      document.body.appendChild(box);
    }, 800);
  }

  /* ---------- 启动 ---------- */
  async function loadData() {
    if (Array.isArray(window.__DRILL) && window.__DRILL.length) return window.__DRILL;
    const res = await fetch("data/drill.json");
    if (!res.ok) throw new Error("HTTP " + res.status);
    return res.json();
  }

  function dataError(msg) {
    const box = $("#qEmpty");
    if (box) {
      box.innerHTML = `<b>${T("题库没加载出来。", "Couldn't load the question bank.")}</b><br>${msg}<br>${T("如果是直接双击 HTML 打开，请确认 <code>data/drill.js</code> 和 <code>drill.html</code> 在同一个文件夹里（或改用本地服务打开）。", "If you opened the file directly, make sure <code>data/drill.js</code> sits next to <code>drill.html</code> (or serve the folder over http).")}`;
    }
    const btn = $("#btnRun");
    if (btn) { btn.disabled = true; btn.style.opacity = ".5"; btn.style.cursor = "not-allowed"; }
    const sub = $("#btnSubmit");
    if (sub) sub.disabled = true;
  }

  (async () => {
    let data;
    try {
      data = await loadData();
    } catch (e) {
      dataError(t("读取失败：", "Load failed: ") + (e && e.message ? e.message : e));
      return;
    }
    S.data = data;
    S.data.forEach((q) => S.byId.set(idOf(q), q));
    renderChGrid();
    renderN();
    const st = load();
    const params = new URLSearchParams(location.search);
    const auto = params.get("auto");
    const pQ = params.get("p");
    if (pQ) {
      S.paper = pQ === "1" ? "p1" : pQ === "2" ? "p2" : "all";
      document.querySelectorAll("#pGroup button").forEach((b) => b.classList.toggle("on", b.dataset.p === S.paper));
      renderN();
    }
    if (auto) {
      if (auto === "3") S.limit = 45;
      run(false);
      if (auto === "2") {
        S.items.forEach((q, i) => { S.answers[i] = i % 4; });
        submit(); save();
      }
      return;
    }
    if (st && st.ids && st.ids.length) {
      const mapped = st.ids.map((id, oldIdx) => ({ q: S.byId.get(id), id, oldIdx })).filter((x) => x.q);
      S.items = mapped.map((x) => x.q);
      S.ids = mapped.map((x) => x.id);
      const newAns = {}, newSelf = {}, newFlags = new Set();
      mapped.forEach((x, newIdx) => {
        if (st.answers && st.answers[x.oldIdx] != null) newAns[newIdx] = st.answers[x.oldIdx];
        if (st.self && st.self[x.oldIdx] != null) newSelf[newIdx] = st.self[x.oldIdx];
        if (st.flags && st.flags.includes(x.oldIdx)) newFlags.add(newIdx);
      });
      S.answers = newAns; S.self = newSelf; S.flags = newFlags;
      S.submitted = !!st.submitted; S.limit = st.limit || 0;
      S.paper = st.paper || "all"; S.n = st.n || S.n; S.diff = st.diff || "all";
      if (Array.isArray(st.sel)) S.sel = new Set(st.sel);
      S.startedAt = st.startedAt || Date.now();
      document.querySelectorAll("#pGroup button").forEach((b) => b.classList.toggle("on", b.dataset.p === S.paper));
      document.querySelectorAll("#dGroup button").forEach((b) => b.classList.toggle("on", b.dataset.d === S.diff));
      document.querySelectorAll("#tGroup button").forEach((b) => b.classList.toggle("on", Number(b.dataset.t) === S.limit));
      renderChGrid(); renderN(); renderAll(); startTick();
    } else {
      renderAll();
    }
  })();
})();