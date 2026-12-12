(function () {
  var th = [].slice.call(document.querySelectorAll(".nthumb"));
  var lb = document.getElementById("nlb");
  if (!lb || !th.length) return;
  var im = lb.querySelector("img"),
    cap = lb.querySelector(".ncap"),
    i = 0;
  function show(k) {
    i = (k + th.length) % th.length;
    im.src = th[i].dataset.full;
    cap.textContent = th[i].dataset.cap;
    lb.classList.add("on");
  }
  th.forEach(function (b, k) {
    b.addEventListener("click", function () {
      show(k);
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
  });
  lb.addEventListener("click", function (e) {
    if (e.target === lb) lb.classList.remove("on");
  });
  document.addEventListener("keydown", function (e) {
    if (!lb.classList.contains("on")) return;
    if (e.key === "Escape") lb.classList.remove("on");
    else if (e.key === "ArrowRight") show(i + 1);
    else if (e.key === "ArrowLeft") show(i - 1);
  });
})();