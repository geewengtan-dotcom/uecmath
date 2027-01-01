/* fig.js v=2 —— 内联题图点击放大（S0 灰度）
   仅被开了 fig.css 的单题页加载。图已经是页面里的 DOM 节点，
   放大就是克隆一份铺满视口，不用去改只认 <img> 的灯箱。
   窄屏把 674 宽的图缩到 228px 时标注只剩 4–5px，这一步就是为它做的。

   v2 补的手机端行为：
   - 捏合交给浏览器原生（CSS touch-action: pinch-zoom），不自己写手势
   - 安卓返回键先关放大层：打开时 pushState 一条，关闭时 back()
   - 打开锁背景滚动，关闭把焦点还给原图
   - role=dialog / aria-modal 已有，关闭按钮拿初始焦点 */
(function () {
  var lb = null, innerEl = null, btn = null;
  var pushed = false, lastFocus = null;

  function build() {
    lb = document.createElement("div");
    lb.className = "figlb";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.setAttribute("aria-label", "题图放大");
    innerEl = document.createElement("div");
    /* 复用 .figbox > .figsvg 两层类名，图里的颜色覆盖规则在放大层里同样生效，
       深色下不会突然弹出一块白底 */
    innerEl.className = "figlb-in figbox";
    btn = document.createElement("button");
    btn.type = "button";
    btn.className = "figlb-x";
    btn.textContent = "关闭 Esc";
    lb.appendChild(innerEl);
    lb.appendChild(btn);
    document.body.appendChild(lb);

    lb.addEventListener("click", function (e) {
      if (e.target === lb || e.target === btn) hide(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && lb.classList.contains("on")) {
        e.preventDefault();
        hide(false);
      }
    });
    /* 安卓返回键 / 手势返回：pop 回来的是「进入放大层之前」那条历史，state 不是 {figlb:1}。
       判这一条是为了防快速「关→开」的竞态：hide() 里的 back() 是异步的，用户若立刻再打开，
       这条迟到的 pop 会落在新层上，此时 e.state 仍是 {figlb:1} —— 忽略它，别把新层关掉。 */
    window.addEventListener("popstate", function (e) {
      if (!lb.classList.contains("on")) { pushed = false; return; }
      if (e.state && e.state.figlb) return;
      hide(true);
    });
  }

  function lock(on) {
    var de = document.documentElement;
    if (on) {
      var sw = window.innerWidth - de.clientWidth;
      de.style.overflow = "hidden";
      if (sw > 0) de.style.paddingRight = sw + "px"; /* 补上滚动条宽度，避免背景横向跳一下 */
    } else {
      de.style.overflow = "";
      de.style.paddingRight = "";
    }
  }

  function hide(fromPop) {
    if (!lb || !lb.classList.contains("on")) return;
    lb.classList.remove("on");
    innerEl.innerHTML = "";
    lock(false);
    if (lastFocus && lastFocus.focus) {
      try { lastFocus.focus({ preventScroll: true }); } catch (e) { try { lastFocus.focus(); } catch (e2) {} }
    }
    if (pushed && !fromPop) {
      /* back() 是异步的：这里只是「发出回退请求」，真正落地在下一个 popstate。
         正在回退时又打开放大层的情况由 popstate 里的 state 判断兜住。 */
      pushed = false;
      try { history.back(); } catch (e) { /* 历史不可用就直接关，层已经收起了 */ }
      return;
    }
    pushed = false;
  }

  function show(srcSvg, host) {
    if (!lb) build();
    lastFocus = host || srcSvg;

    var c = srcSvg.cloneNode(true);
    /* 图里的 <style> 用的是 #fN 作用域选择器，克隆体必须换 id 并同步改选择器，
       否则要么样式全丢，要么和原图撞 id。 */
    var oldId = c.getAttribute("id") || "";
    if (oldId) {
      var nid = oldId + "-z";
      c.setAttribute("id", nid);
      var st = c.querySelector("style");
      if (st) st.textContent = st.textContent.split("#" + oldId + " ").join("#" + nid + " ");
    }
    c.removeAttribute("width");
    c.removeAttribute("height");

    innerEl.innerHTML = "";
    var wrap = document.createElement("span");
    wrap.className = "figsvg";
    wrap.appendChild(c);
    innerEl.appendChild(wrap);
    lb.classList.add("on");
    lb.scrollTop = 0;
    lock(true);

    /* 先显示再量：display:none 的祖先下 getBBox 一律返回 0，必须先 on。
       原图 viewBox 通常比图形大一圈留白，放大时把空白也算进去了，所以收紧到真实 bbox。 */
    try {
      var bb = c.getBBox();
      if (bb && bb.width > 0 && bb.height > 0) {
        var pad = Math.max(bb.width, bb.height) * 0.02;
        c.setAttribute("viewBox", [bb.x - pad, bb.y - pad, bb.width + pad * 2, bb.height + pad * 2]
          .map(function (v) { return Math.round(v * 10) / 10; }).join(" "));
      }
    } catch (e) { /* 量不到就按原 viewBox 显示 */ }

    try { btn.focus({ preventScroll: true }); } catch (e) { try { btn.focus(); } catch (e2) {} }

    if (!pushed) {
      try { history.pushState({ figlb: 1 }, ""); pushed = true; } catch (e) { pushed = false; }
    }
  }

  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest(".figlb")) return;
    var host = e.target.closest ? e.target.closest(".figsvg") : null;
    if (!host) return;
    var svg = host.querySelector("svg");
    if (!svg) return;
    e.preventDefault();
    show(svg, host);
  });

  /* 键盘：容器带 tabindex=0，Enter / 空格也能开 */
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Enter" && e.key !== " ") return;
    var host = e.target.closest ? e.target.closest(".figsvg") : null;
    if (!host || !host.hasAttribute("tabindex")) return;
    var svg = host.querySelector("svg");
    if (!svg) return;
    e.preventDefault();
    show(svg, host);
  });
})();
