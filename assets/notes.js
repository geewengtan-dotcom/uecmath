(function () {
  var th = [].slice.call(document.querySelectorAll(".nthumb"));
  var lb = document.getElementById("nlb");
  if (!lb || !th.length) return;
  var im = lb.querySelector("img"),
    cap = lb.querySelector(".ncap"),
    mk = document.getElementById("nmark"),
    i = 0;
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
  window.addEventListener("resize", hideMark);
  document.addEventListener("keydown", function (e) {
    if (!lb.classList.contains("on")) return;
    if (e.key === "Escape") {
      lb.classList.remove("on");
      hideMark();
    } else if (e.key === "ArrowRight") show(i + 1);
    else if (e.key === "ArrowLeft") show(i - 1);
  });
})();