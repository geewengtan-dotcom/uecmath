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

  /* 「加载」幕布：只盖宽屏的单屏↔双屏切换（整页重排最卡的那一下），
     窄屏保持原有就地动效；双屏内换题不走幕布。淡入 40ms、淡出 70ms，收起时总计不超过约 160ms。 */
  let veil = null, veilBusy = false;
  const wait = (ms) => new Promise((r) => setTimeout(r, reduceMotion() ? 0 : ms));
  function veilOn() {
    if (!veil) {
      veil = document.createElement("div");
      veil.className = "qp-veil";
      veil.setAttribute("aria-hidden", "true");
      const en = document.body.dataset.lang === "en";
      veil.innerHTML = `<div class="fold-skel"><span class="fs-line"></span><span class="fs-line"></span><span class="fs-line short"></span><span class="fs-txt">${en ? "Loading…" : "分屏加载中…"}</span></div>`;
      document.body.append(veil);
    }
    void veil.offsetWidth;
    document.body.classList.add("qp-veil-on");
    return wait(45);
  }
  const veilOff = () => { document.body.classList.remove("qp-veil-on"); setTimeout(() => (veilBusy = false), reduceMotion() ? 0 : 80); };
  const st = { i: null, open: false, left: 58, hPx: 0, part: null, kind: null, closing: false };
  let pane = null, split = null, body = null, ratio = null, pxTimer = 0;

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
  /* 取内容：不动卡内那个折叠条，用一个离屏克隆把内容渲染出来再抄回去。
     这样点击时卡里不会先展开一帧原生的样子（那正是"先出旧版再来新版"的中间帧）。 */
  function ensure(d) {
    if (!d) return Promise.resolve("");
    if (d.dataset.filled === "1") return Promise.resolve(readBody(d));
    const card = d.closest(".tpqcard");
    if (!card) return Promise.resolve(readBody(d));
    const holder = document.createElement("div");
    holder.style.cssText = "position:absolute;left:-9999px;top:0;width:640px;visibility:hidden;pointer-events:none";
    const clone = d.cloneNode(true);
    clone.open = false;
    delete clone.dataset.filled;
    clone.dataset.qpOwn = "1";
    clone.dataset.lazy = "1";
    holder.appendChild(clone);
    card.appendChild(holder);
    clone.open = true;
    return new Promise((res) => {
      let n = 0;
      const tick = () => {
        if (clone.dataset.filled === "1" || ++n > 40) {
          const html = readBody(clone);
          if (html) {
            const b = d.querySelector(".fold-body");
            if (b) b.innerHTML = html;
            d.dataset.filled = "1";
          }
          holder.remove();
          res(html);
          return;
        }
        requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  }

  /* 小问标记出现在段首时切段；切不齐就整段返回（宁可整段，不要错切）。
     提示体是双语两槽（每个槽一份完整文本），所以必须逐槽切，不能在两个槽之间切。 */
  function cutByLabel(html, labels, want) {
    if (!html || !want || labels.length < 2) return html;
    try {
      return cutByLabelInner(html, labels, want);
    } catch {
      // 后行断言在老 Safari（<16.4）会抛错：宁可整段显示，也不要让右栏停在骨架
      return html;
    }
  }

  function cutByLabelInner(html, labels, want) {
    const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const re = new RegExp(`(?<=^|。|\\.|！|？|</p>|<br>)\\s*(?=${labels.map(esc).join("|")})`);
    const cutOne = (inner) => {
      const segs = inner.split(re).filter((x) => x.trim());
      if (segs.length !== labels.length) return null;
      const i = labels.indexOf(want);
      if (i < 0) return null;
      // 段首本身就是 "(b)"，标题里已经写了，正文去掉重复标记
      return segs[i].replace(new RegExp(`^\\s*${esc(want)}`), "").trim() || segs[i];
    };
    const t = document.createElement("div");
    t.innerHTML = html;
    const slots = [...t.querySelectorAll("[data-lang]")];
    if (!slots.length) return html;
    for (const s of slots) {
      const r = cutOne(s.innerHTML);
      if (r == null) return html;
      s.innerHTML = r;
    }
    return t.innerHTML;
  }

  /* 解答按小问取行：只要该小问那一行，另解跟着整题一起留 */
  function pickRows(html, want) {
    if (!html || !want) return html;
    const t = document.createElement("div");
    t.innerHTML = html;
    const rows = [...t.querySelectorAll(".srow")];
    const keep = rows.filter((r) => {
      const s = r.querySelector(".slabel");
      if (!s) return false;
      const txt = s.textContent.trim();
      return txt.startsWith(want) || /^(另解|Alt)/.test(txt);
    });
    if (!keep.length) return html;
    return keep.map((r) => r.outerHTML).join("");
  }

  /* ---------- 打开 ---------- */
  async function openPane(card, kind, partLabel) {
    if (!card || veilBusy) return;
    const veiled = !st.open && !narrow();
    if (veiled) { veilBusy = true; await veilOn(); }
    build();
    const i = card.dataset.i;
    const rawNo = ((card.querySelector(".tpqno-inline b") || {}).textContent || card.id).trim().replace(/\s+/g, " ");
    const qno = rawNo.replace(/\s*\([^)]*\)\s*/g, " ").trim() || rawNo;
    st.i = i;
    st.part = partLabel || null;
    if (!partLabel) card.querySelectorAll(".part.qp-hit").forEach((p) => p.classList.remove("qp-hit"));
    st.kind = kind;
    // 宽屏打开：列宽用 px 从「当前卡宽」过渡到目标宽，容器同时放宽。
    // 这样题卡只会从 720 平滑收到 519；若用百分比，起始容器还窄，卡会先被挤到 299 再弹回。
    const wideOpen = !narrow();
    if (wideOpen) {
      const startW = Math.round(card.getBoundingClientRect().width) || 720;
      const targetContent = Math.min(1220, innerWidth) - 40;
      document.documentElement.style.setProperty("--qp-left", startW + "px");
      requestAnimationFrame(() =>
        requestAnimationFrame(() => {
          document.documentElement.style.setProperty("--qp-left", Math.round((targetContent * st.left) / 100) + "px");
        })
      );
      clearTimeout(pxTimer);
      pxTimer = setTimeout(() => {
        document.documentElement.style.setProperty("--qp-left", st.left + "%");
      }, 360);
    }
    document.body.classList.add("qp-open");

    pane.querySelector(".qp-qno").textContent = partLabel ? `${qno} · ${partLabel}` : qno;
    // 头部副标题跟着这一栏实际显示的内容走：点提示就写「提示」，不要永远挂「提示与参考解」
    const subKind = kind === "hint" ? "提示" : kind === "sol" ? "参考解" : "提示与参考解";
    pane.querySelector(".qp-sub").textContent = subKind;
    pane.setAttribute("aria-label", subKind);
    body.innerHTML = '<div class="qp-skel"><i></i><i></i><i></i></div>';
    place(card);
    label();

    const labels = [...card.querySelectorAll(".tppart .plabel")].map((e) => e.textContent.trim());
    const needHint = kind === "hint" || kind === "part";
    const needSol = kind === "sol" || kind === "part";
    const hintD = needHint ? card.querySelector('details.fold[data-k="hint"]') : null;
    const solD = needSol ? card.querySelector('details.fold[data-k="sol"]') : null;
    const [hintHtml, solHtml] = await Promise.all([ensure(hintD), ensure(solD)]);
    if (st.i !== i || st.kind !== kind || (st.part || null) !== (partLabel || null)) { if (veiled) veilOff(); return; } // 期间换了目标

    const hTxt = hintHtml ? cutByLabel(hintHtml, labels, partLabel) : "";
    const sTxt = solHtml ? pickRows(solHtml, partLabel) : "";
    // 正文里只有一段时不再重复小标题（头部已经写了类型）；两段都有才各自标「提示」「参考解」
    const both = !!hTxt && !!sTxt;
    const hHead = "提示";
    const sHead = "参考解";

    body.innerHTML =
      (hTxt ? `<div class="qp-hint">${both ? `<h4>${hHead}</h4>` : ""}${hTxt}</div>` : "") +
      (sTxt ? `<div class="qp-sol">${both ? `<h4>${sHead}</h4>` : ""}${sTxt}</div>` : "") ||
      `<div class="qp-skel">这一题没有${needHint ? "提示" : ""}${needHint && needSol ? "与" : ""}${needSol ? "参考解" : ""}。</div>`;
    pane.querySelector(".qp-sub").textContent = both
      ? "提示与参考解"
      : hTxt
        ? "提示"
        : sTxt
          ? "参考解"
          : subKind;

    st.open = true;
    pane.classList.remove("qp-ready");
    requestAnimationFrame(() => {
      if (narrow()) blockBig(body); // 只在窄栏把大公式摆成独行；宽屏栏够宽，保持原样
      if (narrow()) st.hPx = pane.getBoundingClientRect().height;
      label();
      pane.classList.add("qp-ready");
      document.body.classList.add("qp-shown");
      if (partLabel) hitPart(card, partLabel);
      alignCard(card);
      const sel = getSelection();
      if (sel && sel.rangeCount) sel.removeAllRanges();
      if (veiled) veilOff();
    });
  }

  /* 大运算符公式（积分、求和、堆叠分数）在窄栏里自己占一行。
     它们会把行盒撑高，和上下行挤在一起——密度一高就"糊成一团"。
     判据不认 LaTeX 关键字，直接量渲染后的高度：超过行高 1.55 倍就算大。
     紧跟的标点一起挪进块里，免得标点单独落到下一行（对齐参考教材的排法）。 */
  function blockBig(root) {
    if (!root) return;
    const lh = parseFloat(getComputedStyle(root).lineHeight) || 25;
    const limit = lh * 1.55;
    [...root.querySelectorAll(".katex")].forEach((k) => {
      if (!k.isConnected || k.closest(".qp-big") || k.closest(".katex-display")) return;
      if (k.getBoundingClientRect().height <= limit) return;
      const wrap = document.createElement("span");
      wrap.className = "qp-big";
      k.replaceWith(wrap);
      wrap.append(k);
      const nx = wrap.nextSibling;
      if (nx && nx.nodeType === 3) {
        const m = /^([，。；、,.;:）)])/.exec(nx.nodeValue);
        if (m) {
          nx.nodeValue = nx.nodeValue.slice(m[1].length);
          wrap.append(document.createTextNode(m[1]));
        }
      }
    });
  }

  /* 打开后把题卡的头放到位：落点直接取该卡的 scroll-margin-top，
     和 J/K、深链用的是同一条基准线，按一次 J 就能跳到下一题，不会"白按一次"。
     已经在基准线附近（-4 ~ +72）就不动，免得无谓地扯一下画面。 */
  function alignCard(card) {
    const smt = parseFloat(getComputedStyle(card).scrollMarginTop) || 144;
    const r = card.getBoundingClientRect();
    if (r.top >= smt - 4 && r.top <= smt + 72) return;
    const y = Math.max(0, window.scrollY + r.top - smt);
    const reduce = matchMedia("(prefers-reduced-motion:reduce)").matches;
    window.scrollTo({ top: y, behavior: reduce ? "auto" : "smooth" });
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
    st.kind = null;
    document.body.classList.remove("qp-open", "qp-shown", "qp-closing", "qp-pulling", "qp-sized");
    if (pane) pane.classList.remove("qp-ready");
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

  /* 宽屏收起：幕布盖住 → 幕下一次性还原（qp-instant 关掉过渡）→ 揭开。
     和打开那一半同一套逻辑；还原时把当前题卡钉回原视口位置，揭开后不跳。 */
  async function closeWide() {
    veilBusy = true;
    await veilOn();
    clearTimeout(pxTimer);
    const card = st.i != null ? main.querySelector(`.tpqcard[data-i="${st.i}"]`) : null;
    const top0 = card ? card.getBoundingClientRect().top : null;
    document.body.classList.add("qp-instant");
    if (pane) pane.style.cssText = "";
    closeNow();
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    if (card && card.isConnected && top0 != null) {
      const d = card.getBoundingClientRect().top - top0;
      if (Math.abs(d) > 1) window.scrollBy({ top: d, behavior: "auto" });
    }
    st.closing = false;
    veilOff();
    setTimeout(() => document.body.classList.remove("qp-instant"), 120);
  }

  /* 窄屏收起：面板钉在原地、下移淡出，180ms 后复原并清空。
     宽屏收起走 closeWide（幕下一次性还原），旧的两段式轨道收窄已删除。 */
  function requestClose() {
    if (!st.open || st.closing || veilBusy) return;
    st.closing = true;
    document.body.classList.remove("qp-pulling");
    if (!narrow()) { closeWide(); return; }
    document.body.classList.add("qp-closing");
    pinPane();
    requestAnimationFrame(() =>
      requestAnimationFrame(() => {
        pane.style.transform = "translateY(120px)";
        pane.style.opacity = "0";
      })
    );
    setTimeout(() => {
      pane.style.cssText = "";
      st.closing = false;
      closeNow();
    }, 180);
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
            document.body.classList.add("qp-sized");
            document.documentElement.style.setProperty("--qp-h", Math.round(h) + "px");
            label();
          }
        } else {
          const r = host.getBoundingClientRect();
          st.left = Math.max(34, Math.min(63, Math.round(((ev.clientX - r.left) / r.width) * 100)));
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

  /* 折叠条：直接拦下点击，不让 details 原生展开（否则卡里会闪一帧旧样式） */
  main.addEventListener(
    "click",
    (ev) => {
      const sum = ev.target.closest("summary");
      if (!sum) return;
      const d = sum.parentElement;
      if (!d || d.tagName !== "DETAILS" || !d.classList.contains("fold")) return;
      const k = d.dataset.k;
      if (k !== "hint" && k !== "sol") return; // 图 / 录入说明保持原生折叠
      const card = d.closest(".tpqcard");
      if (!card) return;
      ev.preventDefault();
      ev.stopPropagation();
      // 同一种、同一题，再点一次就收回
      if (st.open && st.i === card.dataset.i && st.kind === k && !st.part) {
        requestClose();
        return;
      }
      openPane(card, k, null);
    },
    true
  );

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

  /* 手机上没地方"双击"：触屏窄屏点一次就展开；桌面保留单击划词、双击才定位 */
  let lastPointer = "mouse";
  main.addEventListener("pointerdown", (ev) => { lastPointer = ev.pointerType || "mouse"; }, true);

  main.addEventListener("click", (ev) => {
    const part = ev.target.closest(".tppart");
    if (!part) return;
    const oneTap = lastPointer === "touch" && matchMedia("(max-width:1080px)").matches;
    if (oneTap ? ev.detail !== 1 : ev.detail !== 2) return;
    const card = part.closest(".tpqcard");
    if (!card) return;
    const labelTxt = ((part.querySelector(".plabel") || {}).textContent || "").trim();
    if (st.open && st.i === card.dataset.i && st.part === labelTxt && st.kind === "part") {
      requestClose(); // 同一小问再点/再双击 → 收回
      return;
    }
    if (!card.querySelector('details.fold[data-k="sol"]')) return;
    ev.preventDefault();
    openPane(card, "part", labelTxt);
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
