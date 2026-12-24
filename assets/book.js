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
  let cur = 0, zoom = false, reqSeq = 0, zoomScrollY = 0;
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
    lb.innerHTML = `<div class="bk-lb-stage"><img alt="" decoding="async"></div><div class="bk-lb-bar"><span class="bk-lb-cap"></span><button type="button" class="bk-lb-close"><span data-lang="zh">关闭</span><span data-lang="en">Close</span><span class="bk-lb-k">Esc</span></button></div>`;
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
    /* 顶栏在 ≤860 宽改为 static（与 build.mjs 的 @media(max-width:860px) 一致），此时不占吸顶位；
       宽屏顶栏高度实测，不再写死 57，避免顶栏换行/字号变化后算错。 */
    const tb = document.querySelector(".topbar");
    const tbSticky = tb && getComputedStyle(tb).position === "sticky";
    const topbarH = tbSticky ? Math.round(tb.getBoundingClientRect().height) : 0;
    const barH = bar ? Math.round(bar.getBoundingClientRect().height) : 0;
    return topbarH + barH + 10;
  }

  /* 卷轴模式每页用真尺寸占位（iw/ih 由 build.mjs 从 WebP 头读出）：
     懒加载的图在加载前没有固有高度，否则滚动目标会算早，深链落错页。 */
  function ensureScrollView() {
    if (scrollBox) return scrollBox;
    scrollBox = document.createElement("div");
    scrollBox.className = "bk-scroll";
    scrollBox.id = "bkscroll";
    scrollBox.innerHTML = PAGES.map((p, i) => {
      const qHtml = (p.q || []).map((q) => `<a href="${q.u}">→ ${q.t}</a>`).join("");
      const dim = p.iw > 0 && p.ih > 0 ? ` width="${p.iw}" height="${p.ih}"` : "";
      return `<figure class="bk-spage" id="${key(p)}" data-i="${i}"><img class="bk-spage-img" src="${p.s}" alt="${p.d} p${p.n}"${dim} loading="lazy" decoding="async" data-i="${i}"><figcaption class="bk-spage-ft"><span>${p.d} · p.${p.n} · ${i + 1} / ${PAGES.length}</span>${qHtml ? `<span class="bk-spage-q">${qHtml}</span>` : ""}</figcaption></figure>`;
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

  /* 首屏字体 / 小节 chip 折行会让书页上方的高度变化几十像素，
     滚动目标是在这之前算的，深链会偏低。版面稳定后再对一次；读者一旦自己滚动就放弃，不抢控制权。
     「自己滚动」不能只听 wheel/touchmove/keydown——拖滚动条、脚本滚动都不发这些事件，
     所以再比对一次滚动位置：位置变了就认为读者已经在移动，让位。 */
  function realignAfterLayout(i) {
    let cancelled = false;
    let mine = null;
    const cancel = () => { cancelled = true; };
    const opts = { passive: true, once: true };
    ["wheel", "touchmove", "keydown"].forEach((t) => window.addEventListener(t, cancel, opts));
    requestAnimationFrame(() => requestAnimationFrame(() => { mine = scrollY; }));
    const done = () => {
      if (cancelled || mode !== "scroll" || cur !== i) return;
      if (mine !== null && Math.abs(scrollY - mine) > 2) return;
      scrollToPageInScrollMode(i, "instant");
      mine = scrollY;
    };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(done).catch(() => {});
    window.addEventListener("load", () => setTimeout(done, 60), { once: true });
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
        realignAfterLayout(cur);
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

    /* 用文档坐标记录舞台位置：读者在图片加载期间自己滚动了，视口差值会把页面拽回去；
       文档坐标只反映版面位移，滚动多少都不影响补偿量。 */
    const prevTop = stage ? stage.getBoundingClientRect().top + window.scrollY : 0;
    const prevH = stage ? stage.offsetHeight : 0;
    if (modeAction === "keep" && stage && prevH > 0) {
      stage.style.minHeight = prevH + "px";
    }

    zoom = false;
    if (stage) stage.classList.remove("zoom");
    img.alt = `${p.d} p${p.n}`;

    const restoreAnchor = () => {
      if (mySeq !== reqSeq || modeAction !== "keep" || !stage) return;
      const dy = stage.getBoundingClientRect().top + window.scrollY - prevTop;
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
  img.addEventListener("click", (e) => {
    /* 放大要换 src，会把上一次 show() 挂的 onload 再触发一次，用旧位置补滚动 → 跳回顶部。
       先吊销回调并让序号前进，再换图。 */
    reqSeq++;
    img.onload = null;
    img.onerror = null;
    const view = img.parentElement;
    const vb = view.getBoundingClientRect();
    const rx = vb.width ? Math.min(1, Math.max(0, ((e?.clientX ?? 0) - vb.left) / vb.width)) : 0.5;
    const ry = vb.height ? Math.min(1, Math.max(0, ((e?.clientY ?? 0) - vb.top) / vb.height)) : 0.5;
    const cx = e?.clientX ?? 0, cy = e?.clientY ?? 0;
    zoom = !zoom;
    stage.style.minHeight = "";
    stage.classList.toggle("zoom", zoom);
    img.src = zoom ? PAGES[cur].h : PAGES[cur].s;
    if (!zoom) {
      view.scrollTop = 0; view.scrollLeft = 0;
      /* 退出放大时版面恢复原样，把整页滚动位置也放回去，读者不会被留在别处 */
      const y = zoomScrollY;
      requestAnimationFrame(() => window.scrollTo({ top: y, behavior: "instant" }));
      return;
    }
    zoomScrollY = window.scrollY;
    /* 放大后舞台会缩到 80vh 并变成内部滚动容器，若不变，读者会看到图片顶端、丢掉刚才看的位置。
       把点击处按同一屏幕坐标放回去；但高清图晚到时要先看读者有没有自己平移过——
       位置已经不是我们上次摆的那个点，就别再摆回去。 */
    let placed = null;
    const place = () => {
      if (!zoom) return;
      if (placed && (Math.abs(view.scrollTop - placed[0]) > 2 || Math.abs(view.scrollLeft - placed[1]) > 2)) return;
      const b = view.getBoundingClientRect();
      view.scrollTop = Math.max(0, ry * img.offsetHeight - (cy - b.top));
      view.scrollLeft = Math.max(0, rx * img.offsetWidth - (cx - b.left));
      placed = [view.scrollTop, view.scrollLeft];
    };
    requestAnimationFrame(() => requestAnimationFrame(place));
    img.addEventListener("load", place, { once: true });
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
