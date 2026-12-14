/* Topical 视图：一章一页，左侧小节目录，右侧按小节把同类题全部铺开（一页到底，不用逐题跳） */
(() => {
  const META = JSON.parse(document.getElementById("ch-meta").textContent);
  const DATA = JSON.parse(document.getElementById("q-data").textContent);
  const CHNO = Number(document.body.dataset.ch || 1);
  const BY_NO = new Map(META.map((c) => [c.no, c]));
  const CUR = BY_NO.get(CHNO) || META[0];
  const K = window.katex;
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

  /* ---------- 按小节分组 ---------- */
  const groups = (() => {
    const secs = (CUR.secs || []).slice();
    const known = new Set(secs.map((s) => s.no));
    const rest = DATA.filter((q) => !known.has(q.sec || ""));
    const gs = secs.map((s) => ({ no: s.no, zh: s.zh, en: s.en, items: DATA.filter((q) => (q.sec || "") === s.no) }));
    if (rest.length) gs.push({ no: "", zh: "未标小节", en: "Section not set", items: rest });
    return gs.filter((g) => g.items.length);
  })();

  /* ---------- 题目卡 ---------- */
  function optHtml(q) {
    return (q.op || []).map((o, i) => {
      const body = typeof o === "string" ? tex(o) : bi(o.zh, o.en);
      return `<li class="tpo${q.an === i ? " keyed" : ""}"><span class="tpk">${"ABCD"[i]}</span><span>${body}</span>${q.an === i ? '<em class="tag-ans" data-zh="答案" data-en="Key">答案</em>' : ""}</li>`;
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
      .map((p) => `<div class="tppart">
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
    return `<article class="tpqcard" id="q-${i}" data-i="${i}">
      <div class="tpqhead">
        <div class="tpqno"><span>${String(i + 1).padStart(2, "0")} / ${DATA.length}</span>
          <b>${esc(q.lb)}${q.pl ? `<small>${esc(q.pl)}</small>` : ""}</b>
          ${q.mk ? `<em>${esc(q.mk)}</em>` : ""}
          <em class="tpqsrc">${esc(q.y)} · ${esc(q.sc)}${q.lv ? " " + esc(q.lv) : ""} · ${esc(q.pp || "")}</em>
        </div>
        <div class="tpqmeta">
          ${q.iss ? '<span class="badge flag" data-zh="原卷存疑" data-en="Scan unclear">原卷存疑</span>' : ""}
          <a class="badge" href="../papers/${q.s}.html#${q.a}" data-zh="原卷 p.${q.pg}" data-en="page ${q.pg}">原卷 p.${q.pg}</a>
          <span class="badge" data-zh="${esc(q.tz)}" data-en="${esc(q.te)}">${esc(q.tz)}</span>
          ${q.bz ? `<span class="badge diff" data-zh="${esc(q.bz)}" data-en="${esc(q.be)}">${esc(q.bz)}</span>` : ""}
          <button type="button" class="badge tpdone${done ? " on" : ""}" data-act="done" title="标记已做 / Mark done" aria-label="标记已做 / Mark done" aria-pressed="${done}"></button>
        </div>
      </div>
      <div class="tpcard">
        <p class="tpstem"><span data-lang="zh">${tex(q.zh || q.en)}</span><span data-lang="en">${tex(q.en)}</span></p>
        ${q.iss ? `<details class="fold issue" data-k="issue"><summary><span class="fico">!</span><span class="ftitle" data-zh="录入说明 · 原卷存疑" data-en="Editor's note · scan unclear">录入说明 · 原卷存疑</span></summary><div class="fold-body">${bi(q.iss, q.issEn)}</div></details>` : ""}
        ${tableHtml(q.tbl)}
        ${partHtml(q)}
        ${q.op.length ? `<ol class="opts tpopts">${optHtml(q)}</ol>` : ""}
        ${q.fig ? `<figure class="tpfig"><img src="../assets/papers/${q.s}/${esc(q.fig.src)}" alt="${esc(q.fig.alt || "题图")}" loading="lazy">${q.fig.caption ? `<figcaption>${bi(q.fig.caption, q.fig.captionEn)}</figcaption>` : ""}</figure>` : ""}
        ${q.op.length ? `<div class="tpkeyrow"><button type="button" class="tplink" data-act="key" data-zh="对答案" data-en="Show key">对答案</button></div>` : ""}
        ${q.hint ? `<details class="fold hint" data-k="hint"><summary><span class="fico">?</span><span class="ftitle" data-zh="提示 · 卡住了再看" data-en="Hint">提示 · 卡住了再看</span></summary><div class="fold-body">${bi(q.hint, q.hintEn)}</div></details>` : ""}
        ${(q.sol.length || q.alt) ? `<details class="fold sol" data-k="sol"><summary><span class="fico">=</span><span class="ftitle" data-zh="参考解 · 对了答案再开" data-en="Worked answer">参考解 · 对了答案再开</span></summary><div class="fold-body">${solHtml(q)}</div></details>` : ""}
      </div>
    </article>`;
  }

  /* ---------- 正文：一页到底 ---------- */
  function renderMain() {
    const main = document.getElementById("tpmain");
    if (!DATA.length) {
      main.innerHTML = `<p class="note">这一章暂时没有题。</p>`;
      return;
    }
    main.innerHTML = groups.map((g) => `
      <section class="tpblock" id="sec-${esc(g.no || "x")}">
        <h2 class="tpsechd"><b>${esc(g.no || "—")}</b><span data-zh="${esc(g.zh)}" data-en="${esc(g.en)}">${esc(g.zh)}</span><i>${g.items.length}</i></h2>
        ${g.items.map((q) => qCard(q, DATA.indexOf(q))).join("")}
      </section>`).join("");

    main.addEventListener("click", (ev) => {
      const btn = ev.target.closest("[data-act]");
      if (!btn) return;
      const card = btn.closest(".tpqcard");
      const q = DATA[Number(card.dataset.i)];
      if (btn.dataset.act === "done") {
        const on = isDone(q);
        LS.set(doneKey(q), on ? "" : "1");
        btn.classList.toggle("on", !on);
        btn.setAttribute("aria-pressed", String(!on));
        refreshCount();
      } else if (btn.dataset.act === "key") {
        const on = card.querySelectorAll(".tpo.ans").length === 0;
        card.querySelectorAll(".tpo").forEach((li, i) => li.classList.toggle("ans", on && i === q.an));
        btn.setAttribute("aria-expanded", String(on));
      }
    });

    if (location.hash) jump(location.hash.slice(1), false);
  }

  /* 侧栏锚点跳转 */
  function jump(id, push = true) {
    const el = document.getElementById(id);
    if (!el) return;
    el.scrollIntoView({ behavior: "smooth", block: "start" });
    if (push) history.replaceState(null, "", `#${id}`);
    document.querySelectorAll(".tpq").forEach((a) => a.classList.toggle("on", a.dataset.i === String(Number(el.dataset.i))));
  }

  const refreshCount = () => {
    const done = DATA.filter(isDone).length;
    const cnt = document.querySelector(".tpcnt");
    const left = DATA.length - done;
    if (cnt) {
      cnt.dataset.zh = `${DATA.length} 题 · 已做 ${done}`;
      cnt.dataset.en = `${DATA.length} questions · ${done} done`;
      cnt.textContent = document.body.dataset.lang === "en" ? cnt.dataset.en : cnt.dataset.zh;
    }
    try {
      LS.set("uec-last", JSON.stringify({ id: CUR.id, no: CUR.no, zh: CUR.zh, en: CUR.en, left }));
    } catch {}
  };

  renderMain();
  refreshCount();
})();