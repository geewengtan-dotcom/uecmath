/* 笔记合订本：滚动定位小节、页宽档位、全屏查看（拖动/缩放）、记住读到哪 */
(() => {
  const root = document.documentElement;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const secs = $$(".bd-sec");
  if (!secs.length) return;
  const figs = $$(".bd-pg");
  const nav = $("#bdnav"), here = $("#bdhere"), fab = $("#bdfab"), fabg = $("#bdfabg"), veil = $("#bdveil");
  const chId = document.body.dataset.bdCh;
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} },
  };

  /* 读屏 aria-label 跟随语言 */
  const syncAria = () => {
    const en = document.body.dataset.lang === "en";
    $$("[data-aria-zh][data-aria-en]").forEach((n) => n.setAttribute("aria-label", en ? n.dataset.ariaEn : n.dataset.ariaZh));
  };
  syncAria();
  new MutationObserver(syncAria).observe(document.body, { attributes: true, attributeFilter: ["data-lang"] });

  /* 吸顶偏移：顶栏 ≤860 宽不吸顶，宽屏实测高度 */
  const measure = () => {
    const tb = $(".topbar");
    const sticky = tb && getComputedStyle(tb).position === "sticky";
    root.style.setProperty("--bd-top", (sticky ? Math.round(tb.getBoundingClientRect().height) : 0) + "px");
    const t = $(".bd-tools");
    if (t) root.style.setProperty("--bd-tools-h", Math.round(t.getBoundingClientRect().height) + "px");
  };
  measure();
  addEventListener("resize", measure, { passive: true });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);

  /* ---------- 滚动定位 ---------- */
  const navLinks = new Map($$("a[data-g]", nav).map((a) => [a.dataset.g, a]));
  let curSec = null, curFig = null, ticking = false, saveT = 0, moved = false;
  /* 读者自己动手之前不改地址栏、不存进度：深链刚落地时版面还在稳定，别把目标页覆盖掉 */
  ["wheel", "touchstart", "keydown", "pointerdown"].forEach((t) => addEventListener(t, () => { moved = true; }, { passive: true, once: true }));
  const target = () => {
    try {
      if (location.hash.length < 2) return null;
      const id = decodeURIComponent(location.hash.slice(1));
      const hit = document.getElementById(id);
      if (hit) return hit;
      const keep = (el) => { if (el && el.id) { try { history.replaceState(null, "", "#" + el.id); } catch {} } return el; };
      /* 过期书签 a：旧跳转页把 #p<n> 改写成 s-<小节>-p<n>，合订本里的页图 id 带日期（s-<小节>-<日期>-p<n>），
         所以按「该小节第 n 张页图」的序位落点，n 越界就退到小节开头 */
      const m = /^s-(.+)-p(\d+)$/.exec(id);
      if (m) {
        const sec = document.getElementById("s-" + m[1]);
        if (sec) { const pgs = $$(".bd-pg", sec); return keep(pgs[Number(m[2]) - 1] || sec); }
      }
      /* 过期书签 b：其余形如 s-<小节>-… 的旧 id，逐段去掉尾部退到还存在的上一级 */
      const parts = id.split("-");
      for (let n = parts.length - 1; n >= 2; n--) {
        const cand = document.getElementById(parts.slice(0, n).join("-"));
        if (cand) return keep(cand);
      }
      return null;
    } catch { return null; }
  };
  const realign = () => { const t = target(); if (t && !moved) { t.scrollIntoView({ block: "start", behavior: "instant" }); req(); } };
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(realign);
  addEventListener("load", () => setTimeout(realign, 60), { once: true });
  /* 同一页面内换 hash（粘贴新地址、点旧书签）：浏览器不会为不存在的 id 滚动，这里按读者意图重新定位。
     不能在这里动 moved：它是"读者已动手、开始记进度"的开关，置回 false 会让地址栏和 uecmath-bd-last 从此不再更新 */
  addEventListener("hashchange", () => { const t = target(); if (t) { t.scrollIntoView({ block: "start", behavior: "instant" }); req(); } }, { passive: true });
  const line = () => {
    const top = parseFloat(getComputedStyle(root).getPropertyValue("--bd-top")) || 0;
    return top + (($(".bd-tools") || {}).offsetHeight || 46) + 40;
  };
  const update = () => {
    ticking = false;
    const y = line();
    let sec = secs[0];
    for (const s of secs) { if (s.getBoundingClientRect().top <= y) sec = s; else break; }
    let fg = null;
    for (const f of $$(".bd-pg", sec)) { if (f.getBoundingClientRect().top <= y) fg = f; else break; }
    if (sec !== curSec) {
      curSec = sec;
      navLinks.forEach((a, g) => { const on = g === sec.dataset.g; a.classList.toggle("on", on); if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
      const on = navLinks.get(sec.dataset.g);
      if (on && nav.scrollHeight > nav.clientHeight && getComputedStyle(nav).position === "sticky") {
        const r = on.getBoundingClientRect(), n = nav.getBoundingClientRect();
        if (r.top < n.top || r.bottom > n.bottom) nav.scrollTop += r.top - n.top - 40;
      }
      fabg.textContent = sec.dataset.g === "mix" ? "综" : sec.dataset.g;
    }
    const list = $$(".bd-pg", sec);
    const i = fg ? list.indexOf(fg) + 1 : 0;
    here.textContent = `${sec.dataset.g === "mix" ? "综合" : sec.dataset.g} · ${i || 1} / ${list.length}`;
    if (fg && fg !== curFig && moved) {
      curFig = fg;
      clearTimeout(saveT);
      saveT = setTimeout(() => {
        history.replaceState(null, "", "#" + fg.id);
        store.set("uecmath-bd-last", JSON.stringify({ c: chId, id: fg.id, t: Date.now() }));
      }, 400);
    }
  };
  const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  addEventListener("scroll", req, { passive: true });
  addEventListener("resize", req, { passive: true });
  update();

  /* ---------- 页宽档位：换档后把读者原来看的那页放回原位 ---------- */
  const zbtns = $$(".bd-zs button");
  const setZoom = (z, keep) => {
    let anchor = null, off = 0;
    if (keep) {
      const y = line();
      const f = figs.find((x) => x.getBoundingClientRect().bottom > y) || figs[figs.length - 1];
      if (f) { anchor = f; off = f.getBoundingClientRect().top; }
    }
    if (z === "fit") delete root.dataset.bdz; else root.dataset.bdz = z;
    zbtns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.z === z)));
    store.set("uecmath-bd-zoom", z);
    if (anchor) scrollBy({ top: anchor.getBoundingClientRect().top - off, behavior: "instant" });
    measure();
    req();
  };
  zbtns.forEach((b) => b.addEventListener("click", () => setZoom(b.dataset.z, true)));
  setZoom(root.dataset.bdz || "fit", false);

  /* ---------- 手机目录抽屉 ---------- */
  const mobile = () => matchMedia("(max-width:860px)").matches;
  const setNav = (open) => {
    nav.classList.toggle("open", open);
    veil.hidden = !open;
    fab.setAttribute("aria-expanded", String(open));
    if (open) { const a = $("a.on", nav) || $("a", nav); a && a.focus({ preventScroll: true }); }
    else if (document.activeElement && nav.contains(document.activeElement)) fab.focus({ preventScroll: true });
  };
  fab.addEventListener("click", () => setNav(!nav.classList.contains("open")));
  veil.addEventListener("click", () => setNav(false));
  nav.addEventListener("click", (e) => { if (mobile() && e.target.closest("a")) setNav(false); });

  /* ---------- 全屏查看 ---------- */
  let lb = null, lbImg, lbCap, li = 0, last = null;
  const S = { s: 1, x: 0, y: 0 };
  const ptrs = new Map();
  let pinch = null;
  const apply = () => {
    if (S.s <= 1.001) { S.s = 1; S.x = 0; S.y = 0; }
    lbImg.style.transform = `translate(-50%,-50%) translate(${S.x}px,${S.y}px) scale(${S.s})`;
  };
  const zoomAt = (ns, cx, cy) => {
    ns = Math.max(1, Math.min(6, ns));
    const r = lb.getBoundingClientRect();
    const mx = cx - (r.left + r.width / 2), my = cy - (r.top + r.height / 2);
    const k = ns / S.s;
    S.x = mx - k * (mx - S.x); S.y = my - k * (my - S.y); S.s = ns;
    apply();
  };
  const reset = () => { S.s = 1; S.x = 0; S.y = 0; apply(); };
  const openAt = (i) => {
    li = Math.max(0, Math.min(figs.length - 1, i));
    const f = figs[li];
    const btn = $(".bd-open", f);
    lbImg.src = btn.dataset.h;
    lbImg.alt = $("img", btn).alt;
    const sec = f.closest(".bd-sec");
    lbCap.textContent = `${sec.dataset.g === "mix" ? "综合" : sec.dataset.g} · ${$(".bd-cap", f).textContent} · ${$(".bd-ix", f).textContent}`;
    reset();
  };
  const build = () => {
    lb = document.createElement("div");
    lb.className = "bd-lb";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.setAttribute("aria-label", "页面查看");
    lb.innerHTML = `<img alt="" draggable="false" decoding="async"><div class="bd-lb-bar"><span class="bd-lb-cap"></span><button type="button" data-a="prev" aria-label="上一页">‹</button><button type="button" data-a="next" aria-label="下一页">›</button><button type="button" data-a="out" aria-label="缩小">−</button><button type="button" data-a="in" aria-label="放大">+</button><button type="button" data-a="close">关闭 Esc</button></div>`;
    document.body.appendChild(lb);
    lbImg = $("img", lb); lbCap = $(".bd-lb-cap", lb);
    const mid = () => { const r = lb.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
    $(".bd-lb-bar", lb).addEventListener("click", (e) => {
      const a = e.target.closest("button"); if (!a) return;
      const k = a.dataset.a;
      if (k === "close") close();
      else if (k === "prev") openAt(li - 1);
      else if (k === "next") openAt(li + 1);
      else if (k === "in") zoomAt(S.s * 1.5, ...mid());
      else if (k === "out") zoomAt(S.s / 1.5, ...mid());
    });
    lb.addEventListener("pointerdown", (e) => {
      if (e.target.closest(".bd-lb-bar")) return;
      lb.setPointerCapture(e.pointerId);
      ptrs.set(e.pointerId, { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: Date.now(), onImg: e.target === lbImg });
      if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), s: S.s }; }
      lb.classList.add("drag");
    });
    lb.addEventListener("pointermove", (e) => {
      const p = ptrs.get(e.pointerId); if (!p) return;
      const dx = e.clientX - p.x, dy = e.clientY - p.y;
      p.x = e.clientX; p.y = e.clientY;
      if (ptrs.size === 2 && pinch) {
        const [a, b] = [...ptrs.values()];
        zoomAt(pinch.s * Math.hypot(a.x - b.x, a.y - b.y) / pinch.d, (a.x + b.x) / 2, (a.y + b.y) / 2);
      } else if (S.s > 1) { S.x += dx; S.y += dy; apply(); }
    });
    const up = (e) => {
      const p = ptrs.get(e.pointerId); if (!p) return;
      ptrs.delete(e.pointerId);
      if (ptrs.size < 2) pinch = null;
      if (!ptrs.size) lb.classList.remove("drag");
      /* 几乎没动的轻点：放大时是双击切换，没放大时点空白处关闭 */
      if (Math.hypot(e.clientX - p.x0, e.clientY - p.y0) < 6 && Date.now() - p.t < 350) {
        const onImg = p.onImg; /* setPointerCapture 会把 pointerup 的 target 改成 lb，判据要在按下时记 */
        const now = Date.now();
        if (onImg && now - (lb._tap || 0) < 320) { lb._tap = 0; if (S.s > 1) reset(); else zoomAt(2.5, e.clientX, e.clientY); }
        else { lb._tap = now; if (!onImg && S.s === 1) close(); }
      }
    };
    lb.addEventListener("pointerup", up);
    lb.addEventListener("pointercancel", up);
    lb.addEventListener("wheel", (e) => { e.preventDefault(); zoomAt(S.s * Math.exp(-e.deltaY * 0.0018), e.clientX, e.clientY); }, { passive: false });
  };
  const open = (i) => {
    if (!lb) build();
    last = document.activeElement;
    document.body.style.overflow = "hidden";
    lb.classList.add("on");
    openAt(i);
    $("[data-a=close]", lb).focus({ preventScroll: true });
  };
  const close = () => {
    if (!lb || !lb.classList.contains("on")) return;
    lb.classList.remove("on");
    document.body.style.overflow = "";
    if (last && last.focus) last.focus({ preventScroll: true });
  };
  $$(".bd-open").forEach((b) => b.addEventListener("click", () => open(figs.indexOf(b.closest(".bd-pg")))));

  document.addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (lb && lb.classList.contains("on")) {
      const k = e.key;
      if (k === "Escape") { e.preventDefault(); close(); }
      else if (k === "ArrowLeft") { e.preventDefault(); openAt(li - 1); }
      else if (k === "ArrowRight") { e.preventDefault(); openAt(li + 1); }
      else if (k === "+" || k === "=") { const r = lb.getBoundingClientRect(); zoomAt(S.s * 1.5, r.left + r.width / 2, r.top + r.height / 2); }
      else if (k === "-") { const r = lb.getBoundingClientRect(); zoomAt(S.s / 1.5, r.left + r.width / 2, r.top + r.height / 2); }
      else if (k === "0") reset();
      else if (k === "Tab") {
        const bs = $$(".bd-lb-bar button", lb); const f = bs.indexOf(document.activeElement);
        e.preventDefault();
        bs[(f + (e.shiftKey ? bs.length - 1 : 1)) % bs.length].focus();
      }
      return;
    }
    if (nav.classList.contains("open")) {
      if (e.key === "Escape") { setNav(false); return; }
      if (e.key === "Tab") {
        const ls = $$("a", nav); const f = ls.indexOf(document.activeElement);
        e.preventDefault();
        ls[(f < 0 ? 0 : f + (e.shiftKey ? ls.length - 1 : 1)) % ls.length].focus();
      }
    }
  });
})();
