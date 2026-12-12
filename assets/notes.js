(function () {
  var th = [].slice.call(document.querySelectorAll(".nthumb"));
  var lb = document.getElementById("nlb");
  if (!lb || !th.length) return;
  var im = lb.querySelector("img"),
    cap = lb.querySelector(".ncap"),
    mk = document.getElementById("nmark"),
    cr = document.getElementById("ncr"),
    crimg = cr ? cr.querySelector(".crimg") : null,
    crcap = cr ? cr.querySelector(".crcap") : null,
    i = 0,
    lastK = -1;
  /* 缩放：滚轮、双指、拖动。裁图窗口和整页大图共用。 */
  function addZoom(el, wrap) {
    var s = 1, tx = 0, ty = 0, d0 = null, s0 = 1, mx = 0, my = 0, drag = null, mdrag = null;
    function apply() {
      el.style.transform = "translate3d(" + tx + "px," + ty + "px,0) scale(" + s + ")";
      wrap.style.cursor = s > 1 ? "grab" : "";
    }
    function reset() { s = 1; tx = 0; ty = 0; apply(); }
    function local(e) {
      var r = wrap.getBoundingClientRect();
      return [e.clientX - r.left, e.clientY - r.top];
    }
    function zoomTo(ns, cx, cy) {
      ns = Math.max(1, Math.min(5, ns));
      if (Math.abs(ns - s) < 1e-4) return;
      var k = ns / s;
      tx = cx - (cx - tx) * k;
      ty = cy - (cy - ty) * k;
      s = ns;
      if (s <= 1.001) { s = 1; tx = 0; ty = 0; }
      apply();
    }
    wrap.addEventListener("wheel", function (e) {
      if (!wrap.classList.contains("on")) return;
      e.preventDefault();
      var p = local(e);
      zoomTo(s * Math.exp(-e.deltaY * 0.0022), p[0], p[1]);
    }, { passive: false });
    wrap.addEventListener("dblclick", function (e) {
      if (!wrap.classList.contains("on")) return;
      e.preventDefault();
      var p = local(e);
      zoomTo(s > 1.2 ? 1 : 2.4, p[0], p[1]);
    });
    wrap.addEventListener("touchstart", function (e) {
      if (e.touches.length === 2) {
        var a = e.touches[0], b = e.touches[1], r = wrap.getBoundingClientRect();
        d0 = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
        s0 = s;
        mx = (a.clientX + b.clientX) / 2 - r.left;
        my = (a.clientY + b.clientY) / 2 - r.top;
      } else if (e.touches.length === 1 && s > 1) {
        drag = [e.touches[0].clientX, e.touches[0].clientY];
      }
    }, { passive: false });
    wrap.addEventListener("touchmove", function (e) {
      if (e.touches.length === 2 && d0) {
        e.preventDefault();
        var a = e.touches[0], b = e.touches[1];
        var d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
        zoomTo(s0 * d / d0, mx, my);
      } else if (drag && e.touches.length === 1 && s > 1) {
        e.preventDefault();
        tx += e.touches[0].clientX - drag[0];
        ty += e.touches[0].clientY - drag[1];
        drag = [e.touches[0].clientX, e.touches[0].clientY];
        apply();
      }
    }, { passive: false });
    wrap.addEventListener("touchend", function (e) {
      if (e.touches.length < 2) d0 = null;
      if (!e.touches.length) drag = null;
    });
    wrap.addEventListener("mousedown", function (e) {
      if (s > 1 && e.target !== wrap) { mdrag = [e.clientX, e.clientY]; wrap.style.cursor = "grabbing"; }
    });
    window.addEventListener("mousemove", function (e) {
      if (!mdrag) return;
      tx += e.clientX - mdrag[0];
      ty += e.clientY - mdrag[1];
      mdrag = [e.clientX, e.clientY];
      apply();
    });
    window.addEventListener("mouseup", function () {
      if (!mdrag) return;
      mdrag = null;
      wrap.style.cursor = s > 1 ? "grab" : "";
    });
    return { reset: reset };
  }
  var lbZoom = addZoom(im, lb),
    crZoom = cr && crimg ? addZoom(crimg, cr) : null;
  /* iOS 不认 user-scalable=no，这里补一刀：页面本身不许双指缩放，图里的缩放走上面 */
  document.addEventListener("gesturestart", function (e) {
    if (!(e.target.closest && e.target.closest("#nlb, #ncr"))) e.preventDefault();
  });
  function hideMark() {
    if (mk) mk.style.display = "none";
  }
  function show(k) {
    i = (k + th.length) % th.length;
    im.src = th[i].dataset.full;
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
    var W = Math.min(860, Math.round(window.innerWidth * 0.94));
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
      crimg.style.backgroundImage = "url(" + full + ")";
      crimg.style.backgroundSize = W + "px auto";
      crimg.style.backgroundPosition = "0 " + Math.round(-top * fullH) + "px";
      if (crZoom) crZoom.reset();
      lb.classList.remove("on");
      hideMark();
      cr.classList.add("on");
    };
    probe.src = full;
  }
  th.forEach(function (b, k) {
    b.addEventListener("click", function () {
      show(k);
    });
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
  lb.querySelector(".nprev").addEventListener("click", function (e) {
    e.stopPropagation();
    show(i - 1);
  });
  lb.querySelector(".nnext").addEventListener("click", function (e) {
    e.stopPropagation();
    show(i + 1);
  });
  lb.querySelector(".nclose").addEventListener("click", function () {
    lb.classList.remove("on");
    hideMark();
  });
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
})();