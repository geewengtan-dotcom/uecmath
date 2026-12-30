/* Shared editorial UX: ⌘K Spotlight Search, Confirmation Dialog, Mistake Book (uec-mistakes-v1) */
(() => {
  const pre = document.body.dataset.pre || "";
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const lang = () => (document.body.dataset.lang === "zh" ? "zh" : "en");

  /* ---------- 1. Mistake Book Store ---------- */
  const MK_KEY = "uec-mistakes-v1";
  const readMk = () => { try { return JSON.parse(localStorage.getItem(MK_KEY) || "{}"); } catch { return {}; } };
  const writeMk = (m) => { try { localStorage.setItem(MK_KEY, JSON.stringify(m)); } catch {} try { refreshBadge(); } catch {} };

  const uecMistakes = {
    all: () => Object.values(readMk()).sort((a, b) => (b.at || 0) - (a.at || 0)),
    has: (k) => !!readMk()[k],
    toggle: (item) => {
      const m = readMk();
      if (m[item.key]) { delete m[item.key]; writeMk(m); return false; }
      m[item.key] = { ...item, at: Date.now() };
      writeMk(m);
      return true;
    },
    remove: (k) => { const m = readMk(); delete m[k]; writeMk(m); },
    clear: () => { writeMk({}); },
  };
  window.uecMistakes = uecMistakes;

  /* ---------- 2. Confirmation Dialog ---------- */
  let dlg = null;
  function ensureDlg() {
    if (dlg) return dlg;
    dlg = document.createElement("dialog");
    dlg.className = "uec-dlg";
    dlg.innerHTML = `<div class="dlg-box">
      <h3 class="dlg-title"></h3>
      <p class="dlg-body"></p>
      <div class="dlg-actions">
        <button type="button" class="dlg-cancel"></button>
        <button type="button" class="dlg-ok"></button>
      </div>
    </div>`;
    document.body.appendChild(dlg);
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    return dlg;
  }

  window.uecConfirm = ({ zhTitle, enTitle, zhBody, enBody, zhOk = "确认", enOk = "Confirm", danger = false, onOk }) => {
    const d = ensureDlg();
    const zh = lang() === "zh";
    d.querySelector(".dlg-title").textContent = zh ? zhTitle : (enTitle || zhTitle);
    d.querySelector(".dlg-body").textContent = zh ? zhBody : (enBody || zhBody);
    const ok = d.querySelector(".dlg-ok");
    const cancel = d.querySelector(".dlg-cancel");
    ok.textContent = zh ? zhOk : enOk;
    cancel.textContent = zh ? "取消" : "Cancel";
    ok.className = "dlg-ok" + (danger ? " danger" : "");
    const cleanOk = ok.cloneNode(true);
    const cleanCancel = cancel.cloneNode(true);
    ok.replaceWith(cleanOk);
    cancel.replaceWith(cleanCancel);
    cleanCancel.addEventListener("click", () => d.close());
    cleanOk.addEventListener("click", () => { d.close(); if (onOk) onOk(); });
    d.showModal();
  };

  /* ---------- 1b. Toast + 导航「错题本」角标（样式自带，组卷页等不加载 base.*.css 的页面也能用） ---------- */
  (() => {
    const st = document.createElement("style");
    st.textContent = ".uec-toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,12px);z-index:95;padding:9px 16px;border-radius:8px;background:var(--ink,#1a1a1a);color:var(--bg,#fff);font:500 13px var(--sans,system-ui,sans-serif);opacity:0;pointer-events:none;transition:opacity .18s ease,transform .18s ease}.uec-toast.on{opacity:1;transform:translate(-50%,0)}.nbadge{display:inline-grid;place-items:center;min-width:16px;height:16px;padding:0 4px;margin-left:5px;border-radius:8px;background:var(--ink,#1a1a1a);color:var(--bg,#fff);font:600 10.5px var(--sans,system-ui,sans-serif);font-style:normal;vertical-align:1px}";
    document.head.appendChild(st);
  })();
  let toastEl = null, toastTimer = 0;
  function toast(zh, en) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "uec-toast";
      toastEl.setAttribute("role", "status");
      toastEl.setAttribute("aria-live", "polite");
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = lang() === "zh" ? zh : en;
    toastEl.classList.add("on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("on"), 1500);
  }
  function refreshBadge() {
    const n = Object.keys(readMk()).length;
    document.querySelectorAll('.nav a[href$="mistakes.html"]').forEach((a) => {
      let b = a.querySelector(".nbadge");
      if (!n) { if (b) b.remove(); return; }
      if (!b) { b = document.createElement("i"); b.className = "nbadge"; a.appendChild(b); }
      b.textContent = String(n);
    });
  }

  /* Wire paper/note card mistake buttons */
  function syncMistakeBtns() {
    document.querySelectorAll("[data-mk-key]").forEach((btn) => {
      const on = uecMistakes.has(btn.dataset.mkKey);
      btn.classList.toggle("on", on);
      btn.setAttribute("aria-pressed", String(on));
    });
  }
  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-mk-key]");
    if (!btn) return;
    const on = uecMistakes.toggle({
      key: btn.dataset.mkKey,
      label: btn.dataset.mkLabel || "",
      ch: btn.dataset.mkCh || "",
      src: btn.dataset.mkSrc || "",
      lv: btn.dataset.mkLv || "",
      url: btn.dataset.mkUrl || location.pathname + location.hash,
      stem: btn.dataset.mkStem || "",
    });
    btn.classList.toggle("on", on);
    btn.setAttribute("aria-pressed", String(on));
    toast(on ? "已加入错题本" : "已移出错题本", on ? "Added to Mistake Book" : "Removed from Mistake Book");
  });
  syncMistakeBtns();
  refreshBadge();
  window.uecSyncMistakes = syncMistakeBtns;

  /* ---------- 2b. Mistake stem typesetting ---------- */
  /* data-mk-stem 存的是带 $ 的原文；老记录（已去掉 $、残留 ^{2}）退化成可读文本 */
  const SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹", SUB = "₀₁₂₃₄₅₆₇₈₉";
  const lightTex = (s) => String(s)
    .replace(/\^\{([^{}]{1,10})\}/g, (m, g) => (/^\d+$/.test(g) ? g.replace(/\d/g, (d) => SUP[d]) : m))
    .replace(/_\{([^{}]{1,10})\}/g, (m, g) => (/^\d+$/.test(g) ? g.replace(/\d/g, (d) => SUB[d]) : m))
    .replace(/\\[dt]frac\{([^{}]*)\}\{([^{}]*)\}/g, "$1/$2")
    .replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g, "$1/$2")
    .replace(/\\sqrt\{([^{}]*)\}/g, "√($1)")
    .replace(/\\(pi|triangle|alpha|beta|theta|lambda|mu|infty)/g, (m, g) => ({ pi: "π", triangle: "△", alpha: "α", beta: "β", theta: "θ", lambda: "λ", mu: "μ", infty: "∞" }[g]))
    .replace(/\\(ln|log|sin|cos|tan|sec|csc|cot|lim)/g, "$1")
    .replace(/\\(left|right|displaystyle)/g, "")
    .replace(/\\cdot/g, "·").replace(/\\[,;! ]/g, " ").replace(/[{}]/g, "").replace(/\$/g, "");

  window.uecTypesetStem = (root) => {
    if (!root) return;
    root.querySelectorAll(".mkcard-stem").forEach((el) => {
      if (el.dataset.ts) return;
      el.dataset.ts = "1";
      const raw = el.textContent || "";
      if (!/\$/.test(raw) || typeof katex === "undefined") { el.innerHTML = esc(lightTex(raw)); return; }
      el.innerHTML = raw.split(/(\$[^$]+\$)/).map((seg, i) => {
        if (i % 2 === 1 && seg.length > 2) {
          try { return katex.renderToString(seg.slice(1, -1), { throwOnError: false, displayMode: false, strict: "ignore" }); }
          catch { return esc(lightTex(seg)); }
        }
        return esc(lightTex(seg));
      }).join("");
    });
  };

  /* ---------- 3. Global ⌘K Search Palette ---------- */
  let cmdk = null, idxCache = null, activeIdx = -1, curHits = [];

  function ensureCmdk() {
    if (cmdk) return cmdk;
    cmdk = document.createElement("dialog");
    cmdk.className = "cmdk-dlg";
    cmdk.innerHTML = `<div class="cmdk-box">
      <div class="cmdk-in-wrap">
        <span class="cmdk-ico">${/Mac|iPhone|iPad/.test(navigator.platform||navigator.userAgent)?"⌘K":"Ctrl K"}</span>
        <input type="search" class="cmdk-input" autocomplete="off" spellcheck="false" placeholder="搜索章节、学校、考点… / Search chapters, schools, topics…">
        <button type="button" class="cmdk-esc">ESC</button>
      </div>
      <div class="cmdk-list" role="listbox"></div>
      <div class="cmdk-foot"><span data-zh="↑↓ 选择 · Enter 跳转 · Esc 关闭" data-en="↑↓ navigate · Enter open · Esc close">↑↓ 选择 · Enter 跳转 · Esc 关闭</span></div>
    </div>`;
    document.body.appendChild(cmdk);
    const inp = cmdk.querySelector(".cmdk-input");
    const list = cmdk.querySelector(".cmdk-list");
    cmdk.querySelector(".cmdk-esc").addEventListener("click", () => cmdk.close());
    cmdk.addEventListener("click", (e) => { if (e.target === cmdk) cmdk.close(); });
    inp.addEventListener("input", () => renderHits(inp.value));
    inp.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Enter" && activeIdx >= 0 && curHits[activeIdx]) {
        e.preventDefault();
        location.href = pre + curHits[activeIdx].u;
        cmdk.close();
      }
    });
    list.addEventListener("click", (e) => {
      const a = e.target.closest("a");
      if (a) cmdk.close();
    });
    return cmdk;
  }

  function move(d) {
    if (!curHits.length) return;
    activeIdx = activeIdx < 0 ? (d > 0 ? 0 : curHits.length - 1) : (activeIdx + d + curHits.length) % curHits.length;
    cmdk.querySelectorAll(".cmdk-item").forEach((el, i) => {
      el.classList.toggle("on", i === activeIdx);
      if (i === activeIdx) el.scrollIntoView({ block: "nearest" });
    });
  }

  async function loadIdx() {
    if (idxCache) return idxCache;
    try {
      const r = await fetch(pre + "assets/search-index.json");
      if (r.ok) idxCache = await r.json();
    } catch {}
    return idxCache || [];
  }

  function renderHits(raw) {
    const q = raw.trim().toLowerCase();
    const list = cmdk.querySelector(".cmdk-list");
    if (!idxCache) {
      list.innerHTML = `<div class="cmdk-empty">${lang() === "zh" ? "正在加载索引…" : "Loading index…"}</div>`;
      return;
    }
    const items = q
      ? idxCache.filter((x) => { const hay = (x.t + " " + x.s).toLowerCase(); return q.split(/\s+/).every((w) => hay.includes(w)); }).slice(0, 24)
      : idxCache.filter((x) => x.k === "ch" || x.k === "p" || x.u === "chapters/notes.html");
    curHits = items;
    activeIdx = -1;
    if (!items.length) {
      list.innerHTML = `<div class="cmdk-empty">${lang() === "zh" ? "没有找到匹配内容" : "No matches found"}</div>`;
      return;
    }
    list.innerHTML = items.map((x, i) => `
      <a class="cmdk-item" href="${pre}${esc(x.u)}">
        <span class="cmdk-tag">${esc(x.k.toUpperCase())}</span>
        <span class="cmdk-main"><b>${esc(x.t)}</b>${x.s ? `<small>${esc(x.s)}</small>` : ""}</span>
      </a>`).join("");
  }

  async function openCmdk() {
    const d = ensureCmdk();
    d.showModal();
    const inp = d.querySelector(".cmdk-input");
    inp.value = "";
    renderHits("");
    inp.focus();
    await loadIdx();
    renderHits(inp.value);
  }

  document.addEventListener("keydown", (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (cmdk && cmdk.open) cmdk.close();
      else openCmdk();
    }
  });
  document.addEventListener("click", (e) => {
    if (e.target.closest("#cmdkBtn")) openCmdk();
  });

  /* ---------- 5. 主题切换：浅色 / 深色 / 跟随系统 ----------
     「跟随系统」= <html> 上不写 data-theme（由 CSS 的 prefers-color-scheme 接管），所以存储里也不留值。
     首屏的 data-theme 由 <head> 里的启动脚本同步写好（避免闪色）；这里只负责点击与 aria-pressed 同步。 */
  const THEME_KEY = "uecmath-theme";
  const themeNow = () => {
    const t = document.documentElement.getAttribute("data-theme");
    return t === "light" || t === "dark" ? t : "system";
  };
  const syncTheme = () => {
    const cur = themeNow();
    document.querySelectorAll("[data-set-theme]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.setTheme === cur)));
  };
  syncTheme();
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-set-theme]");
    if (!b) return;
    const t = b.dataset.setTheme;
    if (t === "light" || t === "dark") document.documentElement.setAttribute("data-theme", t);
    else document.documentElement.removeAttribute("data-theme");
    try { if (t === "system") localStorage.removeItem(THEME_KEY); else localStorage.setItem(THEME_KEY, t); } catch (err) {}
    syncTheme();
  });

  /* 本文件由 LANGJS 动态异步插入（defer 对动态脚本无效），加载时机常晚于 DOMContentLoaded：
     就绪后广播一次，让错题本等页面等待 window.uecMistakes 再渲染。 */
  document.dispatchEvent(new CustomEvent("uec:ux-ready", { detail: { mistakes: true, confirm: true } }));
})();
