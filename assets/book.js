/* 小节笔记本阅读器：单页翻页 / 连续卷轴双模式，左右键 / 滑动 / 目录切换；#日期-pN 直达某页 */
(() => {
  const el = document.getElementById("bk-data");
  if (!el) return;
  const PAGES = JSON.parse(el.textContent);
  const $ = (s) => document.querySelector(s);
  const img = $("#bkimg"), pos = $("#bkpos"), cap = $("#bkcap"), jumps = $("#bkq");
  const stage = $("#bkstage");
  const bk = stage ? stage.closest(".bk") : null;
  const bar = $(".bkbar");
  const toc = $(".bktoc");
  const secsBar = $(".bk-secs");
  const nextSec = $("#bkNextSec");
  const MODE_KEY = "uecmath-bk-mode";
  let cur = 0, zoom = false, reqSeq = 0;
  let mode = "single";
  let scrollBox = null, scrollObs = null, lb = null, lbImg = null, lbCap = null, prevBodyOverflow = "";
  const key = (p) => `${p.d}-p${p.n}`;

  try {
    const saved = localStorage.getItem(MODE_KEY);
    if (saved === "scroll" || saved === "single") mode = saved;
  } catch {}

  if (PAGES.length <= 1) {
    if (bk) bk.classList.add("is-single");
    mode = "single";
  }

  /* 同章小节条在 375 宽左右渐隐（与 topical.js .tpchips 同一套 .less / .more 逻辑） */
  function syncSecsFade() {
    if (!secsBar) return;
    secsBar.classList.toggle("less", secsBar.scrollLeft > 2);
    secsBar.classList.toggle("more", secsBar.scrollLeft + secsBar.clientWidth < secsBar.scrollWidth - 2);
  }
  if (secsBar) {
    secsBar.addEventListener("scroll", syncSecsFade, { passive: true });
    window.addEventListener("resize", syncSecsFade, { passive: true });
    syncSecsFade();
  }

  /* 读屏 aria-label 随 body[data-lang] 同步中英文 */
  function syncAriaLang() {
    const en = document.body.dataset.lang === "en";
    document.querySelectorAll("[data-aria-zh][data-aria-en]").forEach((node) => {
      node.setAttribute("aria-label", en ? node.dataset.ariaEn : node.dataset.ariaZh);
    });
  }
  syncAriaLang();
  new MutationObserver(syncAriaLang).observe(document.body, { attributes: true, attributeFilter: ["data-lang"] });

  /* 只在 .bktoc 横向滚动容器内部滚动以显示当前 .bkt.on，绝不调用 scrollIntoView 滚整页 */
  function revealChipInToc(btn) {
    if (!btn || !toc) return;
    if (toc.scrollWidth > toc.clientWidth + 1) {
      const targetLeft = btn.offsetLeft - Math.max(0, (toc.clientWidth - btn.offsetWidth) / 2);
      toc.scrollLeft = Math.max(0, targetLeft);
    }
  }

  function syncMeta(i, push) {
    cur = Math.max(0, Math.min(PAGES.length - 1, i));
    const p = PAGES[cur];
    pos.textContent = `${cur + 1} / ${PAGES.length}`;
    cap.textContent = `${p.d} · p.${p.n}`;
    jumps.innerHTML = (p.q || []).map((q) => `<a href="${q.u}">→ ${q.t}</a>`).join("");
    $("#bkprev").disabled = cur === 0;
    $("#bknext").disabled = cur === PAGES.length - 1;
    /* 只有末页给「下一节 →」加细框强调，prev 永不强调 */
    if (nextSec) nextSec.classList.toggle("is-edge", cur === PAGES.length - 1);
    document.querySelectorAll(".bkt").forEach((b) => b.classList.toggle("on", Number(b.dataset.i) === cur));
    revealChipInToc(document.querySelector(".bkt.on"));
    if (push) history.replaceState(null, "", "#" + key(p));
  }

  /* 全屏放大浮层（供卷轴模式复用；打开时锁 body 滚动） */
  function ensureLightbox() {
    if (lb) return lb;
    lb = document.createElement("div");
    lb.className = "bk-lb";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.innerHTML = `<div class="bk-lb-stage"><img alt="" decoding="async"></div><div class="bk-lb-bar"><span class="bk-lb-cap"></span><button type="button" class="bk-lb-close">Esc</button></div>`;
    document.body.appendChild(lb);
    lbImg = lb.querySelector("img");
    lbCap = lb.querySelector(".bk-lb-cap");
    const close = () => closeLightbox();
    lb.querySelector(".bk-lb-close").addEventListener("click", close);
    lb.querySelector(".bk-lb-stage").addEventListener("click", close);
    return lb;
  }

  function openLightbox(i) {
    const p = PAGES[i];
    if (!p) return;
    ensureLightbox();
    lbImg.src = p.h;
    lbImg.alt = `${p.d} p${p.n}`;
    lbCap.textContent = `${p.d} · p.${p.n} · ${i + 1} / ${PAGES.length}`;
    if (!lb.classList.contains("on")) {
      prevBodyOverflow = document.body.style.overflow;
      document.body.style.overflow = "hidden";
      lb.classList.add("on");
    }
  }

  function closeLightbox() {
    if (!lb || !lb.classList.contains("on")) return;
    lb.classList.remove("on");
    document.body.style.overflow = prevBodyOverflow;
  }

  function stickyOffset() {
    const topbarH = window.matchMedia("(max-width: 640px)").matches ? 0 : 57;
    const barH = bar ? Math.round(bar.getBoundingClientRect().height) : 0;
    return topbarH + barH + 10;
  }

  function ensureScrollView() {
    if (scrollBox) return scrollBox;
    scrollBox = document.createElement("div");
    scrollBox.className = "bk-scroll";
    scrollBox.id = "bkscroll";
    scrollBox.innerHTML = PAGES.map((p, i) => {
      const qHtml = (p.q || []).map((q) => `<a href="${q.u}">→ ${q.t}</a>`).join("");
      return `<figure class="bk-spage" id="${key(p)}" data-i="${i}"><img class="bk-spage-img" src="${p.s}" alt="${p.d} p${p.n}" loading="lazy" decoding="async" data-i="${i}"><figcaption class="bk-spage-ft"><span>${p.d} · p.${p.n} · ${i + 1} / ${PAGES.length}</span>${qHtml ? `<span class="bk-spage-q">${qHtml}</span>` : ""}</figcaption></figure>`;
    }).join("");
    if (bar && bar.parentNode) {
      bar.parentNode.insertBefore(scrollBox, bar.nextSibling);
    } else if (bk) {
      bk.appendChild(scrollBox);
    }
    scrollBox.addEventListener("click", (e) => {
      const t = e.target;
      if (t && t.matches && t.matches(".bk-spage-img")) {
        openLightbox(Number(t.dataset.i));
      }
    });
    if ("IntersectionObserver" in window) {
      scrollObs = new IntersectionObserver((entries) => {
        if (mode !== "scroll") return;
        let best = null;
        for (const en of entries) {
          if (!en.isIntersecting) continue;
          if (!best || en.intersectionRatio > best.intersectionRatio) best = en;
        }
        if (best) {
          const idx = Number(best.target.dataset.i);
          if (!Number.isNaN(idx) && idx !== cur) syncMeta(idx, false);
        }
      }, { rootMargin: "-20% 0px -55% 0px", threshold: [0, 0.2, 0.5, 0.8] });
      scrollBox.querySelectorAll(".bk-spage").forEach((elPage) => scrollObs.observe(elPage));
    }
    return scrollBox;
  }

  function scrollToPageInScrollMode(i, behavior = "instant") {
    ensureScrollView();
    const fig = scrollBox.querySelector(`.bk-spage[data-i="${i}"]`);
    if (!fig) return;
    const top = Math.max(0, fig.getBoundingClientRect().top + scrollY - stickyOffset());
    window.scrollTo({ top, behavior });
  }

  /* 切换按钮挂在 .bkbar 右侧 */
  let modeBtns = [];
  if (bar && PAGES.length > 1) {
    const wrap = document.createElement("div");
    wrap.className = "bk-mode";
    wrap.setAttribute("role", "group");
    wrap.setAttribute("aria-label", "阅读模式");
    wrap.setAttribute("data-aria-zh", "阅读模式");
    wrap.setAttribute("data-aria-en", "Reading mode");
    wrap.innerHTML = `<button type="button" data-mode="single" aria-pressed="true"><span data-lang="zh">单页</span><span data-lang="en">Single</span></button><button type="button" data-mode="scroll" aria-pressed="false"><span data-lang="zh">卷轴</span><span data-lang="en">Scroll</span></button>`;
    bar.appendChild(wrap);
    modeBtns = [...wrap.querySelectorAll("button[data-mode]")];
    modeBtns.forEach((b) => b.addEventListener("click", () => applyMode(b.dataset.mode, true)));
    syncAriaLang();
  }

  function applyMode(nextMode, scrollToCur) {
    if (PAGES.length <= 1) nextMode = "single";
    mode = nextMode === "scroll" ? "scroll" : "single";
    try { localStorage.setItem(MODE_KEY, mode); } catch {}
    if (bk) bk.classList.toggle("is-scroll", mode === "scroll");
    modeBtns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.mode === mode)));
    if (mode === "scroll") {
      zoom = false;
      if (stage) { stage.classList.remove("zoom"); stage.style.minHeight = ""; }
      ensureScrollView();
      syncMeta(cur, false);
      if (scrollToCur) {
        requestAnimationFrame(() => scrollToPageInScrollMode(cur, "instant"));
      }
    } else {
      closeLightbox();
      show(cur, false, scrollToCur ? "init" : "keep");
      if (scrollToCur && stage) {
        requestAnimationFrame(() => {
          const r = stage.getBoundingClientRect();
          if (r.top < 0 || r.top > window.innerHeight * 0.75) {
            window.scrollTo({ top: Math.max(0, r.top + scrollY - 70), behavior: "instant" });
          }
        });
      }
    }
  }

  /* modeAction: "keep" = 翻页锁住舞台顶边不动 | "toc" = 目录点击后平滑对齐舞台顶 | "init" = 首屏直达 */
  function show(i, push, modeAction = "keep") {
    const mySeq = ++reqSeq;
    syncMeta(i, push);
    const p = PAGES[cur];

    if (mode === "scroll") {
      if (modeAction === "toc" || modeAction === "init") {
        scrollToPageInScrollMode(cur, modeAction === "toc" ? "smooth" : "instant");
      }
      return;
    }

    const prevTop = stage ? stage.getBoundingClientRect().top : 0;
    const prevH = stage ? stage.offsetHeight : 0;
    if (modeAction === "keep" && stage && prevH > 0) {
      stage.style.minHeight = prevH + "px";
    }

    zoom = false;
    if (stage) stage.classList.remove("zoom");
    img.alt = `${p.d} p${p.n}`;

    const restoreAnchor = () => {
      if (mySeq !== reqSeq || modeAction !== "keep" || !stage) return;
      const dy = stage.getBoundingClientRect().top - prevTop;
      if (Math.abs(dy) > 0.5) window.scrollBy({ top: dy, behavior: "instant" });
    };

    const onLoad = () => {
      if (mySeq !== reqSeq) return;
      if (stage) stage.style.minHeight = "";
      restoreAnchor();
    };
    img.onload = onLoad;
    img.onerror = onLoad;
    img.src = p.s;
    if (img.complete && img.naturalWidth > 0) {
      onLoad();
    } else {
      restoreAnchor();
    }

    if (modeAction === "toc" && stage) {
      window.scrollTo({ top: stage.getBoundingClientRect().top + scrollY - 70, behavior: "smooth" });
    }

    [PAGES[cur + 1], PAGES[cur - 1]].forEach((q) => { if (q) new Image().src = q.s; });
  }

  $("#bkprev").onclick = () => show(cur - 1, true, "keep");
  $("#bknext").onclick = () => show(cur + 1, true, "keep");
  document.querySelectorAll(".bkt").forEach((b) => b.addEventListener("click", () => show(Number(b.dataset.i), true, "toc")));
  img.addEventListener("click", () => {
    zoom = !zoom;
    stage.style.minHeight = "";
    stage.classList.toggle("zoom", zoom);
    img.src = zoom ? PAGES[cur].h : PAGES[cur].s;
  });
  document.addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target.closest && e.target.closest("input,textarea,select")) return;
    if (e.key === "Escape" && lb && lb.classList.contains("on")) { closeLightbox(); return; }
    if (mode === "single") {
      if (e.key === "ArrowRight") { e.preventDefault(); show(cur + 1, true, "keep"); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); show(cur - 1, true, "keep"); }
      else if (e.key === "Escape" && zoom) img.click();
    }
  });
  let x0 = null;
  stage.addEventListener("touchstart", (e) => { x0 = zoom || mode !== "single" ? null : e.touches[0].clientX; }, { passive: true });
  stage.addEventListener("touchend", (e) => {
    if (x0 == null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 60) show(cur + (dx < 0 ? 1 : -1), true, "keep");
  }, { passive: true });

  const start = PAGES.findIndex((p) => "#" + key(p) === location.hash);
  cur = start < 0 ? 0 : start;
  applyMode(mode, start >= 0);
})();
