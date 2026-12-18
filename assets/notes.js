(function () {
  var th = [];
  function scan() {
    th = [].slice.call(document.querySelectorAll(".nthumb[data-full]"));
    return th;
  }
  scan();
  var lb = document.getElementById("nlb");
  if (!lb) return;
  var im = lb.querySelector("img"),
    cap = lb.querySelector(".ncap"),
    mk = document.getElementById("nmark"),
    cr = document.getElementById("ncr"),
    crimg = cr ? cr.querySelector(".crimg") : null,
    crcap = cr ? cr.querySelector(".crcap") : null,
    i = 0,
    lastK = -1;
  /* 缩放：一律以画面中心为基准；上限到原图 1:1（再放只会糊）；拖动只负责搬运，且有边界 */
  function addZoom(el, host, viewport, getNat) {
    var s = 1, px = 0, py = 0, d0 = null, s0 = 1, drag = null, mdrag = null;
    function size() {
      return [el.offsetWidth || el.clientWidth || 1, el.offsetHeight || el.clientHeight || 1];
    }
    function maxS() {
      var n = getNat ? getNat() : null, b = size();
      if (!n || !n[0]) return 3;
      var r = n[0] / b[0];
      if (n[1]) r = Math.min(r, n[1] / b[1]);
      return Math.min(4, Math.max(1.05, r));
    }
    function apply() {
      var b = size(), vw = viewport.clientWidth, vh = viewport.clientHeight;
      var mx = Math.max(0, (b[0] * s - vw) / 2);
      var my = Math.max(0, (b[1] * s - vh) / 2);
      px = Math.min(mx, Math.max(-mx, px));
      py = Math.min(my, Math.max(-my, py));
      var tx = (1 - s) * b[0] / 2 + px;
      var ty = (1 - s) * b[1] / 2 + py;
      el.style.transform = "translate3d(" + tx + "px," + ty + "px,0) scale(" + s + ")";
      host.style.cursor = s > 1 ? "grab" : "";
    }
    function reset() { s = 1; px = 0; py = 0; apply(); }
    function zoomTo(ns) {
      ns = Math.min(maxS(), Math.max(1, ns));
      if (Math.abs(ns - s) < 1e-4) return;
      s = ns;
      if (s <= 1.001) { s = 1; px = 0; py = 0; }
      apply();
    }
    host.addEventListener("wheel", function (e) {
      if (!host.classList.contains("on")) return;
      e.preventDefault();
      zoomTo(s * Math.exp(-e.deltaY * 0.0022));
    }, { passive: false });
    host.addEventListener("touchstart", function (e) {
      if (e.touches.length === 2) {
        var a = e.touches[0], b = e.touches[1];
        d0 = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
        s0 = s;
      } else if (e.touches.length === 1 && s > 1) {
        drag = [e.touches[0].clientX, e.touches[0].clientY];
      }
    }, { passive: false });
    host.addEventListener("touchmove", function (e) {
      if (e.touches.length === 2 && d0) {
        e.preventDefault();
        var a = e.touches[0], b = e.touches[1];
        var d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
        zoomTo(s0 * d / d0);
      } else if (drag && e.touches.length === 1 && s > 1) {
        e.preventDefault();
        px += e.touches[0].clientX - drag[0];
        py += e.touches[0].clientY - drag[1];
        drag = [e.touches[0].clientX, e.touches[0].clientY];
        apply();
      }
    }, { passive: false });
    host.addEventListener("touchend", function (e) {
      if (e.touches.length < 2) d0 = null;
      if (!e.touches.length) drag = null;
    });
    host.addEventListener("mousedown", function (e) {
      if (s > 1 && e.target !== host) { mdrag = [e.clientX, e.clientY]; host.style.cursor = "grabbing"; }
    });
    window.addEventListener("mousemove", function (e) {
      if (!mdrag) return;
      px += e.clientX - mdrag[0];
      py += e.clientY - mdrag[1];
      mdrag = [e.clientX, e.clientY];
      apply();
    });
    window.addEventListener("mouseup", function () {
      if (!mdrag) return;
      mdrag = null;
      host.style.cursor = s > 1 ? "grab" : "";
    });
    window.addEventListener("resize", function () { if (host.classList.contains("on")) apply(); });
    return { reset: reset, step: function (f) { zoomTo(s * f); } };
  }
  var lbZoom = addZoom(im, lb, lb, function () { return [im.naturalWidth, im.naturalHeight]; }),
    crZoom = cr && crimg
      ? addZoom(crimg, cr, cr.querySelector(".crbox"), function () { return [crimg.__nat || 0, 0]; })
      : null;
  /* iOS 不认 user-scalable=no，这里补一刀：页面本身不许双指缩放，图里的缩放走上面 */
  document.addEventListener("gesturestart", function (e) {
    if (!(e.target.closest && e.target.closest("#nlb, #ncr"))) e.preventDefault();
  });
  /* 宽屏走 2 倍页图（notes2x），手机仍用普通版省流量；缺图自动回退 */
  var USE_HD = !!(window.matchMedia && window.matchMedia("(min-width:820px)").matches);
  function hdOf(u) { return u ? u.replace("/notes/", "/notes2x/") + "?v=2" : u; }
  function hideMark() {
    if (mk) mk.style.display = "none";
  }
  function show(k) {
    scan();
    if (!th.length) return;
    i = (k + th.length) % th.length;
    var u = th[i].dataset.full;
    if (USE_HD) {
      im.onerror = function () { im.onerror = null; im.src = u; };
      im.onload = null;
      im.src = hdOf(u);
    } else {
      im.onerror = null;
      im.onload = null;
      im.src = u;
    }
    cap.textContent = th[i].dataset.cap;
    if (lbZoom) lbZoom.reset();
    lb.classList.add("on");
    hideMark();
  }
  function mark(y) {
    if (!mk) return;
    if (y === undefined || y === null || y === "") return hideMark();
    var yy = parseFloat(y);
    if (isNaN(yy)) return hideMark();
    requestAnimationFrame(function () {
      var r = im.getBoundingClientRect();
      if (!r.height) return hideMark();
      mk.style.display = "block";
      mk.style.left = r.left + "px";
      mk.style.width = r.width + "px";
      mk.style.height = Math.max(14, Math.round(r.height * 0.032)) + "px";
      mk.style.top = Math.round(r.top + yy * r.height - 8) + "px";
    });
  }
  /* 题级裁图：题目放在窗口正中；靠近页顶/页底时窗口贴边，题仍完整显示 */
  function crop(full, y, y2, caption) {
    if (!crimg) return;
    var W = Math.min(860, Math.max(240, window.innerWidth - 40));
    crimg.style.width = W + "px";
    crcap.textContent = caption || "";
    var probe = new Image();
    probe.onload = function () {
      var nh = probe.naturalHeight || 1,
        nw = probe.naturalWidth || 1,
        fullH = (nh / nw) * W,
        a = parseFloat(y),
        b = parseFloat(y2);
      if (isNaN(a)) a = 0;
      if (isNaN(b) || b <= a) b = Math.min(1, a + 0.18);
      var dy = b - a,
        hf = Math.max(dy * 1.7, 0.16, dy + 0.06),
        top;
      if (hf > 0.66) hf = Math.min(1, Math.max(dy, 0.66));
      top = (a + b) / 2 - hf / 2;
      if (top < 0.01) top = 0.01;
      if (top + hf > 0.99) top = Math.max(0.01, 0.99 - hf);
      crimg.style.height = Math.round(hf * fullH) + "px";
      crimg.style.backgroundImage = "url(" + (USE_HD ? hdOf(full) : full) + ")";
      crimg.style.backgroundSize = W + "px auto";
      crimg.style.backgroundPosition = "0 " + Math.round(-top * fullH) + "px";
      crimg.__nat = probe.naturalWidth || 0;
      if (crZoom) crZoom.reset();
      lb.classList.remove("on");
      hideMark();
      cr.classList.add("on");
    };
    probe.onerror = function () {
      if (probe.src.indexOf("/notes2x/") > -1) { probe.src = full; return; }
      cr.classList.remove("on");
    };
    probe.src = USE_HD ? hdOf(full) : full;
  }
  /* 缩略图点击：走事件委托，章练习页的题卡是分批插进来的，绑定时机不固定 */
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".nthumb[data-full]");
    if (!b) return;
    e.preventDefault();
    scan();
    var k = th.indexOf(b);
    if (k >= 0) {
      show(k);
      return;
    }
    im.onerror = null;
    im.src = b.dataset.full;
    cap.textContent = b.dataset.cap || "";
    if (lbZoom) lbZoom.reset();
    lb.classList.add("on");
  });
  [].slice.call(document.querySelectorAll(".nq")).forEach(function (b) {
    b.addEventListener("click", function () {
      var k = -1;
      for (var j = 0; j < th.length; j++)
        if (th[j].dataset.full === b.dataset.full) { k = j; break; }
      lastK = k;
      if (b.dataset.y && b.dataset.y2 && cr) {
        crop(b.dataset.full, b.dataset.y, b.dataset.y2, b.dataset.cap);
        return;
      }
      if (k >= 0) show(k);
      else {
        im.src = b.dataset.full;
        cap.textContent = b.dataset.cap || "";
        lb.classList.add("on");
      }
      mark(b.dataset.y);
    });
  });
  var nprev = lb.querySelector(".nprev"), nnext = lb.querySelector(".nnext");
  if (nprev) nprev.addEventListener("click", function (e) {
    e.stopPropagation();
    show(i - 1);
  });
  if (nnext) nnext.addEventListener("click", function (e) {
    e.stopPropagation();
    show(i + 1);
  });
  lb.querySelector(".nclose").addEventListener("click", function () {
    lb.classList.remove("on");
    hideMark();
  });
  var nzin = lb.querySelector(".nzin"),
    nzout = lb.querySelector(".nzout");
  if (nzin) nzin.addEventListener("click", function (e) { e.stopPropagation(); lbZoom.step(1.3); });
  if (nzout) nzout.addEventListener("click", function (e) { e.stopPropagation(); lbZoom.step(1 / 1.3); });
  lb.addEventListener("click", function (e) {
    if (e.target === lb) {
      lb.classList.remove("on");
      hideMark();
    }
  });
  if (cr) {
    cr.querySelector(".crfull").addEventListener("click", function () {
      cr.classList.remove("on");
      if (lastK >= 0) show(lastK);
    });
    cr.querySelector(".crclose").addEventListener("click", function () {
      cr.classList.remove("on");
    });
    cr.addEventListener("click", function (e) {
      if (e.target === cr || e.target.classList.contains("crbox")) cr.classList.remove("on");
    });
  }
  window.addEventListener("resize", hideMark);
  document.addEventListener("keydown", function (e) {
    if (cr && cr.classList.contains("on")) {
      if (e.key === "Escape") cr.classList.remove("on");
      return;
    }
    if (!lb.classList.contains("on")) return;
    if (e.key === "Escape") {
      lb.classList.remove("on");
      hideMark();
    } else if (e.key === "ArrowRight") show(i + 1);
    else if (e.key === "ArrowLeft") show(i - 1);
  });

  function highlightNoteHash() {
    var h = location.hash;
    if (!h || h.indexOf("#note-") !== 0) return;
    var el = document.getElementById(h.slice(1));
    if (!el) return;
    el.scrollIntoView({ behavior: "smooth", block: "center" });
    el.classList.add("is-target");
    setTimeout(function () { el.classList.remove("is-target"); }, 2200);
  }
  window.addEventListener("hashchange", highlightNoteHash);
  setTimeout(highlightNoteHash, 250);
})();