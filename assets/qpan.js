/* qpan.js —— 练习题页「题干与解答同屏」交互层（P1）

   设计要点（与样张的关系）：
   · 只借样张的交互与动效，不借它那套 height:100% 固定外壳；
     本页仍是整页滚动，右栏自己 sticky，深链 #q-N / #nq-… 与 J/K 落点不变。
   · 挂在 #tpmain 上做委托，renderMain() 重写 innerHTML 后无需重新挂载；
     只有"当前打开的卡被换掉"这种情况，由 MutationObserver 兜住并收起。
   · 折叠内容仍由 topical.js 懒渲染（fillFold），本文件只负责把它搬到右栏；
     DOM 文本不动、顺序不动，只是读一份 innerHTML 显示到另一个容器里。
   · 灰度：?qpan=0 直接退出，页面回到现状。

   手势（与样张一致）：
   宽屏：抓手左右拖 34–60% 调比例。
   窄屏：抓手向上拖调高度（28–64vh）；向下拉超过 12px 死区即进入收起手势，
         松手累计 ≥100px（去死区 88px）才真正收起；内容滚动越界绝不触发关闭。
   */
(() => {
  const P = new URLSearchParams(location.search);
  if (P.get("qpan") === "0") return;

  const main = document.getElementById("tpmain");
  if (!main) return;
  const host = main.parentElement;
  const reduceMotion = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
  const narrow = () => !matchMedia("(min-width:1081px)").matches;

  const st = { i: null, open: false, left: 44, hPx: 0, part: null, closing: false };
  let pane = null, split = null, body = null, ratio = null, wideTimer = 0;

  /* ---------- 组装 ---------- */
  function build() {
    if (pane) return;
    split = document.createElement("div");
    split.className = "qp-split";
    split.setAttribute("role", "separator");
    split.setAttribute("aria-label", "拖动调整题目与解答的比例");
    split.innerHTML = '<div class="qp-grip"></div>';

    pane = document.createElement("aside");
    pane.className = "qp-pane";
    pane.setAttribute("aria-label", "提示与参考解");
    pane.innerHTML = `<div class="qp-hd"><b class="qp-qno">—</b><span class="qp-sub">提示与参考解</span>
      <span class="qp-ratio"></span><button type="button" class="qp-x" data-qp-close="1" aria-label="收起解答">收起</button></div>
      <div class="qp-body"></div>`;
    body = pane.querySelector(".qp-body");
    ratio = pane.querySelector(".qp-ratio");
    // 收起按钮绑在面板自己身上：宽屏时面板在 .tpmain 之外，main 的委托收不到
    pane.addEventListener("click", (ev) => {
      if (ev.target.closest("[data-qp-close]")) requestClose();
    });
    host.append(split, pane);
    bindSplit();
    bindKeys();
    document.body.classList.add("qp-ready");
  }

  /* ---------- 读数：把折叠区内容取出来（懒渲染仍由 topical 做） ----------
     不赌 toggle 的派发顺序：自己把 details 打开，轮询到 filled 再收起。
     打开时刻意打标记，避免自己的 toggle 又被当成"用户点了摘要条"。 */
  const readBody = (d) => {
    if (!d) return "";
    const b = d.querySelector(".fold-body");
    return b ? b.innerHTML : "";
  };
  function ensure(d) {
    if (!d) return Promise.resolve("");
    if (d.dataset.filled === "1") return Promise.resolve(readBody(d));
    if (!d.open) {
      d.dataset.qpOwn = "1";
      d.open = true;
    }
    return new Promise((res) => {
      let n = 0;
      const tick = () => {
        if (d.dataset.filled === "1" || ++n > 40) {
          d.open = false;
          res(readBody(d));
          return;
        }
        requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  }

  /* ---------- 打开 ---------- */
  async function openPane(card, kind, partLabel) {
    if (!card) return;
    build();
    const i = card.dataset.i;
    const qno = (card.querySelector(".tpqno-inline b") || {}).textContent || card.id;
    st.i = i;
    st.part = partLabel || null;
    document.body.classList.add("qp-open");

    pane.querySelector(".qp-qno").textContent = qno.trim().replace(/\s+/g, " ");
    body.innerHTML = '<div class="qp-skel"><i></i><i></i><i></i></div>';
    place(card);
    label();

    const hintD = card.querySelector('details.fold[data-k="hint"]');
    const solD = card.querySelector('details.fold[data-k="sol"]');
    const [hintHtml, solHtml] = await Promise.all([ensure(hintD), ensure(solD)]);
    if (st.i !== i) return; // 期间换了题

    body.innerHTML =
      (hintHtml ? `<div class="qp-hint"><h4>${(qno || "").trim().replace(/\s+/g, " ")} · 提示</h4>${hintHtml}</div>` : "") +
      (solHtml ? `<div class="qp-sol">${solHtml}</div>` : "") ||
      '<div class="qp-skel">这一题没有提示与参考解。</div>';

    st.open = true;
    requestAnimationFrame(() => {
      if (narrow()) st.hPx = pane.getBoundingClientRect().height;
      label();
      document.body.classList.add("qp-shown");
      if (partLabel) hitPart(card, partLabel);
      if (narrow()) pane.scrollIntoView({ block: "nearest" });
    });
  }

  function hitPart(card, label) {
    card.querySelectorAll(".part.qp-hit").forEach((p) => p.classList.remove("qp-hit"));
    const part = [...card.querySelectorAll(".part")].find(
      (p) => (p.querySelector(".plabel") || {}).textContent.trim() === label
    );
    if (part) part.classList.add("qp-hit");

    const rows = [...body.querySelectorAll(".qp-sol .srow")];
    rows.forEach((r) => r.classList.remove("qp-hit"));
    const row = rows.find((r) => {
      const sl = r.querySelector(".slabel");
      return sl && sl.textContent.trim().startsWith(label);
    });
    if (row) {
      row.classList.add("qp-hit");
      row.scrollIntoView({ block: "nearest" });
    }
  }

  /* ---------- 位置：宽屏进三列，窄屏就地插到卡后面 ---------- */
  function place(card) {
    if (narrow()) {
      if (pane.parentElement !== main || pane.previousElementSibling !== split) {
        card.after(split, pane);
      }
    } else if (pane.parentElement !== host) {
      if (split.parentElement !== host) host.append(split);
      host.append(pane);
    }
  }

  function label() {
    if (!ratio) return;
    ratio.textContent = narrow()
      ? `上下 ${Math.round((st.hPx / innerHeight) * 100)}% / ${Math.round(100 - (st.hPx / innerHeight) * 100)}%`
      : `左右 ${st.left}% / ${100 - st.left}%`;
  }

  /* ---------- 收起 ---------- */
  function closeNow() {
    st.open = false;
    st.i = null;
    st.part = null;
    document.body.classList.remove("qp-open", "qp-shown", "qp-closing", "qp-wideclosing", "qp-pulling");
    if (body) body.innerHTML = "";
    document.querySelectorAll(".part.qp-hit").forEach((p) => p.classList.remove("qp-hit"));
  }

  /* 收起前把面板钉在原地：脱离文档流、宽高冻结。
     窄屏是为了不让题目块长满把它顶走；宽屏是为了不让轨道收缩把内容挤着重排。 */
  function pinPane() {
    const pr = pane.getBoundingClientRect();
    pane.style.position = "absolute";
    pane.style.top = pr.top + window.scrollY + "px";
    pane.style.left = pr.left + "px";
    pane.style.width = pr.width + "px";
    pane.style.maxHeight = pr.height + "px";
    pane.style.margin = "0";
  }

  function requestClose() {
    if (!st.open || st.closing) return;
    st.closing = true;
    document.body.classList.remove("qp-pulling");
    document.body.classList.add("qp-closing");
    const wide = !narrow();
    if (!wide) pinPane();
    // 宽屏分两段：先让右栏原地淡出（宽度不动，避免文字重排），淡完再收窄容器与左列
    else wideTimer = setTimeout(() => document.body.classList.add("qp-wideclosing"), 90);
    requestAnimationFrame(() =>
      requestAnimationFrame(() => {
        pane.style.transform = wide ? "translateX(14px)" : "translateY(120px)";
        pane.style.opacity = "0";
      })
    );
    setTimeout(() => {
      clearTimeout(wideTimer);
      pane.style.cssText = "";
      st.closing = false;
      closeNow();
    }, wide ? 320 : 180);
  }

  /* ---------- 抓手拖动 ---------- */
  function bindSplit() {
    split.addEventListener("pointerdown", (e) => {
      if (!st.open) return;
      e.preventDefault();
      document.body.classList.add("qp-drag");
      const y0 = e.clientY, x0 = e.clientX;
      const h0 = pane.getBoundingClientRect().height;
      let pull = 0;
      const move = (ev) => {
        if (narrow()) {
          const dy = ev.clientY - y0;
          if (dy >= 12) {
            // 往下拉 = 收起手势，比例不动
            pull = dy - 12;
            paintPull(pull);
          } else {
            if (pull) clearPull();
            const h = Math.max(innerHeight * 0.28, Math.min(innerHeight * 0.64, h0 + (y0 - ev.clientY)));
            st.hPx = h;
            document.documentElement.style.setProperty("--qp-h", Math.round(h) + "px");
            label();
          }
        } else {
          const r = host.getBoundingClientRect();
          st.left = Math.max(34, Math.min(60, Math.round(((ev.clientX - r.left) / r.width) * 100)));
          document.documentElement.style.setProperty("--qp-left", st.left + "%");
          label();
        }
      };
      const up = () => {
        document.body.classList.remove("qp-drag");
        removeEventListener("pointermove", move);
        removeEventListener("pointerup", up);
        removeEventListener("pointercancel", up);
        if (narrow() && pull >= 88) {
          clearPull(true);
          requestClose();
          return;
        }
        clearPull();
      };
      addEventListener("pointermove", move);
      addEventListener("pointerup", up);
      addEventListener("pointercancel", up);
    });
  }

  let pullPx = 0;
  function paintPull(v) {
    if (!st.open || !narrow()) return;
    pullPx = v;
    document.body.classList.add("qp-pulling");
    const d = Math.min(v * 0.75, 96);
    pane.style.transition = "none";
    pane.style.transform = `translateY(${d.toFixed(1)}px)`;
    pane.style.opacity = String(Math.max(0.4, 1 - v / 260).toFixed(2));
  }
  function clearPull(keep) {
    pullPx = 0;
    document.body.classList.remove("qp-pulling");
    if (pane) {
      pane.style.transition = "";
      if (!keep) {
        pane.style.transform = "";
        pane.style.opacity = "";
      }
    }
  }

  function bindKeys() {
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && st.open) {
        e.preventDefault();
        requestClose();
      }
    });
  }

  /* ---------- 事件委托（#tpmain 被重写也照样工作） ---------- */
  main.addEventListener(
    "toggle",
    (ev) => {
      const d = ev.target;
      if (!d || d.tagName !== "DETAILS" || !d.classList.contains("fold")) return;
      // 自己为了取内容而打开的，不算用户操作
      if (d.dataset.qpOwn === "1") {
        delete d.dataset.qpOwn;
        return;
      }
      if (!d.open) return;
      const k = d.dataset.k;
      if (k !== "hint" && k !== "sol") return; // 图 / 录入说明保持原生折叠
      const card = d.closest(".tpqcard");
      if (!card) return;
      d.open = false; // 左卡不展开内容，交给右栏
      openPane(card, k, null);
    },
    true
  );

  main.addEventListener("click", (ev) => {
    const part = ev.target.closest(".tppart, .part");
    if (!part || !part.classList.contains("tppart")) return;
    const card = part.closest(".tpqcard");
    if (!card) return;
    const lb = (part.querySelector(".plabel") || {}).textContent || "";
    const labelTxt = lb.trim();
    if (st.open && st.i === card.dataset.i && st.part === labelTxt) {
      requestClose(); // 再点同一小问 → 收回
      return;
    }
    if (!card.querySelector('details.fold[data-k="sol"]')) return;
    ev.preventDefault();
    openPane(card, "sol", labelTxt);
  });

  /* 小问可点的视觉提示 */
  const markParts = () => {
    main.querySelectorAll(".tpqcard").forEach((card) => {
      if (!card.querySelector('details.fold[data-k="sol"]')) return;
      card.querySelectorAll(".tppart").forEach((p) => p.classList.add("qp-hot"));
    });
  };

  /* ---------- 初始化：等 topical 渲染出第一张卡 ---------- */
  let inited = false;
  const mo = new MutationObserver(() => {
    if (!inited && (main.querySelector(".tpqcard") || main.querySelector(".tpnotes"))) {
      inited = true;
      build();
      markParts();
      label();
      return;
    }
    if (!inited) return;
    markParts();
    if (!st.open || !st.i) return;
    const card = main.querySelector(`.tpqcard[data-i="${st.i}"]`);
    // 重渲染后当前卡没了：收起，避免右栏挂着别的题
    if (!card) return closeNow();
    // 重渲染重写了 #tpmain，窄屏插在卡后的抓手与右栏会被一并移除：原地接回去
    if (narrow() && pane && !pane.isConnected) {
      place(card);
      document.body.classList.add("qp-open", "qp-shown");
      st.hPx = pane.getBoundingClientRect().height;
      label();
      if (st.part) {
        const p2 = [...card.querySelectorAll(".part")].find(
          (pp) => ((pp.querySelector(".plabel") || {}).textContent || "").trim() === st.part
        );
        if (p2) p2.classList.add("qp-hit");
      }
    }
  });
  mo.observe(main, { childList: true, subtree: true });

  /* 断点切换：宽屏↔窄屏时把节点挪到正确位置 */
  let lastNarrow = narrow();
  addEventListener("resize", () => {
    if (!pane || !st.open) return;
    const n = narrow();
    if (n === lastNarrow) return;
    lastNarrow = n;
    const card = main.querySelector(`.tpqcard[data-i="${st.i}"]`);
    if (!card) return closeNow();
    st.hPx = narrow() ? innerHeight * 0.56 : st.hPx;
    document.documentElement.style.setProperty("--qp-h", Math.round(st.hPx) + "px");
    place(card);
    label();
  });

  window.__QPAN = { open: openPane, close: requestClose, state: st };
})();
