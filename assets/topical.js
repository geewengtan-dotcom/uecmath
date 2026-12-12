/* Topical 视图：一章一页，左侧小节目录，右侧按小节把同类题全部铺开（一页到底，不用逐题跳） */
(() => {
  const META = JSON.parse(document.getElementById("ch-meta").textContent);
  const DATA = JSON.parse(document.getElementById("q-data").textContent);
  const CHNO = Number(document.body.dataset.ch || 1);
  const BY_NO = new Map(META.map((c) => [c.no, c]));
  const CUR = BY_NO.get(CHNO) || META[0];
  const K = window.katex;
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  /* 混排：把 $...$ / $$...$$ 交给 KaTeX，其余转义 */
  const tex = (s) => {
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

  /* ---------- 侧栏 ---------- */
  function renderSide() {
    const side = document.getElementById("tpside");
    const done = DATA.filter(isDone).length;
    side.innerHTML = `
      <div class="tphead">
        <a href="index.html" class="tpback" data-zh="← 章节总览" data-en="← All chapters">← 章节总览</a>
        <span class="tpcnt" data-zh="${DATA.length} 题 · 已做 ${done}" data-en="${DATA.length} questions · ${done} done">${DATA.length} 题 · 已做 ${done}</span>
      </div>
      <nav class="tplist">
        ${META.map((c) => `
          <div class="tpitem${c.no === CHNO ? " on" : ""}">
            <a href="practice-${c.id}.html"><b>${String(c.no).padStart(2, "0")}</b><span data-zh="${esc(c.zh)}" data-en="${esc(c.en)}">${esc(c.zh)}</span><i>${c.cnt}</i></a>
            ${c.no === CHNO ? `<div class="tpsecs">${groups.map((g) => `
              <div class="tpsec open">
                <a class="tpsech" href="#sec-${esc(g.no || "x")}" data-sec="${esc(g.no || "x")}"><b>${esc(g.no || "—")}</b><span data-zh="${esc(g.zh)}" data-en="${esc(g.en)}">${esc(g.zh)}</span><i>${g.items.length}</i></a>
                <div class="tpqs">${g.items.map((q) => `<a href="#q-${DATA.indexOf(q)}" class="tpq${isDone(q) ? " done" : ""}" data-i="${DATA.indexOf(q)}">${esc(q.lb)}${q.pl ? `<small>${esc(q.pl)}</small>` : ""}</a>`).join("")}</div>
              </div>`).join("")}</div>` : ""}
          </div>`).join("")}
      </nav>`;
  }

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
          <a class="badge" href="../papers/${q.s}.html#${q.a}" data-zh="原卷 p.${q.pg}" data-en="page ${q.pg}">原卷 p.${q.pg}</a>
          <span class="badge" data-zh="${esc(q.tz)}" data-en="${esc(q.te)}">${esc(q.tz)}</span>
          <button type="button" class="badge tpdone${done ? " on" : ""}" data-act="done" title="标记已做 / Mark done" aria-label="标记已做 / Mark done" aria-pressed="${done}"></button>
        </div>
      </div>
      <div class="tpcard">
        <p class="tpstem"><span data-lang="zh">${tex(q.zh || q.en)}</span><span data-lang="en">${tex(q.en)}</span></p>
        ${q.iss ? `<p class="issue">${bi(q.iss, q.issEn)}</p>` : ""}
        ${tableHtml(q.tbl)}
        ${partHtml(q)}
        ${q.op.length ? `<ol class="opts tpopts">${optHtml(q)}</ol>` : ""}
        ${q.fig ? `<figure class="tpfig"><img src="../assets/papers/${q.s}/${esc(q.fig.src)}" alt="${esc(q.fig.alt || "题图")}" loading="lazy">${q.fig.caption ? `<figcaption>${bi(q.fig.caption, q.fig.captionEn)}</figcaption>` : ""}</figure>` : ""}
        <div class="tpask">
          <label data-zh="作答（只存在你本机，不上传）" data-en="Your answer (stored locally)">作答（只存在你本机，不上传）</label>
          <textarea rows="3" data-draft placeholder=""></textarea>
        </div>
        <div class="tpbtns">
          ${q.hint ? `<button type="button" class="btn" data-act="hint" data-zh="看提示" data-en="Hint">看提示</button>` : ""}
          ${q.op.length ? `<button type="button" class="btn" data-act="key" data-zh="对答案" data-en="Show key">对答案</button>` : ""}
          ${q.sol.length || q.alt ? `<button type="button" class="btn" data-act="sol" data-zh="参考解" data-en="Worked answer">参考解</button>` : ""}
        </div>
        <div data-more></div>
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

    main.querySelectorAll("[data-draft]").forEach((ta) => {
      const q = DATA[Number(ta.closest(".tpqcard").dataset.i)];
      ta.value = LS.get(draftKey(q), "");
      ta.addEventListener("input", () => LS.set(draftKey(q), ta.value));
    });

    main.addEventListener("click", (ev) => {
      const btn = ev.target.closest("[data-act]");
      if (!btn) return;
      const card = btn.closest(".tpqcard");
      const q = DATA[Number(card.dataset.i)];
      const more = card.querySelector("[data-more]");
      const showMore = (html) => {
        more.insertAdjacentHTML("beforeend", html);
        more.querySelectorAll("details").forEach((d) => (d.open = true));
      };

      if (btn.dataset.act === "done") {
        const on = isDone(q);
        LS.set(doneKey(q), on ? "" : "1");
        btn.classList.toggle("on", !on);
        btn.setAttribute("aria-pressed", String(!on));
        document.querySelectorAll(`.tpq[data-i="${card.dataset.i}"]`).forEach((el) => el.classList.toggle("done", !on));
        refreshCount();
      } else if (btn.dataset.act === "hint") {
        showMore(`<details class="fold hint" open><summary><span class="fico">?</span><span class="ftitle" data-zh="提示 · 卡住了再看" data-en="Hint">提示 · 卡住了再看</span></summary><div class="fold-body">${bi(q.hint, q.hintEn)}</div></details>`);
        btn.disabled = true;
      } else if (btn.dataset.act === "key") {
        card.querySelectorAll(".tpo").forEach((li, i) => li.classList.toggle("ans", i === q.an));
        btn.disabled = true;
      } else if (btn.dataset.act === "sol") {
        const rows = (q.sol || []).map((s) => `<div class="srow">${s.label ? `<span class="slabel">${bi(s.label, s.labelEn)}</span>` : ""}<div class="stext">${bi(s.text, s.textEn)}</div></div>`).join("");
        const alt = q.alt ? `<div class="srow"><span class="slabel">${bi("另解" + ((q.alt.title && " · " + q.alt.title) || ""), "Alt" + ((q.alt.titleEn && " · " + q.alt.titleEn) || ""))}</span><div class="stext">${typeof q.alt === "string" ? tex(q.alt) : bi(q.alt.body, q.alt.bodyEn)}</div></div>` : "";
        showMore(`<details class="fold sol" open><summary><span class="fico">=</span><span class="ftitle" data-zh="参考解 · 对了答案再开" data-en="Worked answer">参考解 · 对了答案再开</span></summary><div class="fold-body">${rows}${alt}</div></details>`);
        btn.disabled = true;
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

  document.getElementById("tpside").addEventListener("click", (ev) => {
    const a = ev.target.closest('a[href^="#"]');
    if (!a) return;
    ev.preventDefault();
    jump(a.getAttribute("href").slice(1));
  });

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

  renderSide();
  renderMain();
  refreshCount();
})();