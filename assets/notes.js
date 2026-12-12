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
  function hideMark() {
    if (mk) mk.style.display = "none";
  }
  function show(k) {
    i = (k + th.length) % th.length;
    im.src = th[i].dataset.full;
    cap.textContent = th[i].dataset.cap;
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