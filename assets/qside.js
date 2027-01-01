/* qside.js —— 题库「题干与解答同屏」的条件分栏
   判据不看内容比例，直接量两种排法的卡片总高：
     分栏后的卡高 hB ≤ 单栏卡高 hA（留 8px 容差）才保留分栏；否则退回单栏。
   理由：双栏并不能普遍省高度。题干短、解答长的卡分栏后右列被挤窄反而更高，
   左列下方还会留一大片空白——那类卡留在单栏更好读。

   两种量法：
   - 单题页（默认）：按「折叠态」逐卡量，快（<50ms），量法在同一帧内完成，看不到中间态。
   - 卷子页（body[data-qside="paper"]）：按「展开态」批量量。卷子页右列只有折叠条，
     折叠态看不出解答多长，会两头判错（长解答题被挡、短解答长题干题被误分）；
     details 全开后一次量完，代价是一页 0.7–1.2s（32 卡），一次性。
   窄屏（<1081）一律单栏。卷子页只在跨过断点时才重算。 */
(function () {
  var MIN = 1081, TOL = 8, ON = "qside-on";
  var PAPER = document.body && document.body.getAttribute("data-qside") === "paper";
  var lastWide = null;

  function pick() {
    return Array.prototype.filter.call(document.querySelectorAll(".qcard"), function (c) {
      return c.querySelector(".qmain") && c.querySelector(".qside");
    });
  }

  function runSingle() {
    var cards = pick();
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      card.classList.remove(ON);
      if (window.innerWidth < MIN) continue;
      var hA = card.getBoundingClientRect().height;
      card.classList.add(ON);
      var hB = card.getBoundingClientRect().height;
      if (!(hB <= hA + TOL)) card.classList.remove(ON);
    }
  }

  function runPaper() {
    var cards = pick();
    var wide = window.innerWidth >= MIN;
    lastWide = wide;
    if (!wide) {
      for (var k = 0; k < cards.length; k++) cards[k].classList.remove(ON);
      return;
    }
    var ds = [], keep = [];
    for (var i = 0; i < cards.length; i++) {
      var arr = Array.prototype.slice.call(cards[i].querySelectorAll("details.fold"));
      ds.push(arr);
      keep.push(arr.map(function (d) { return d.open; }));
    }
    /* 全开折叠项 → 分栏量一次 → 单栏量一次 → 复原，共 3 次整页布局，同步完成不重绘 */
    ds.forEach(function (arr) { arr.forEach(function (d) { d.open = true; }); });
    document.body.offsetHeight;
    cards.forEach(function (c) { c.classList.add(ON); });
    document.body.offsetHeight;
    var hB = cards.map(function (c) { return c.getBoundingClientRect().height; });
    cards.forEach(function (c) { c.classList.remove(ON); });
    document.body.offsetHeight;
    var hA = cards.map(function (c) { return c.getBoundingClientRect().height; });
    ds.forEach(function (arr, i) { arr.forEach(function (d, j) { d.open = keep[i][j]; }); });
    document.body.offsetHeight;
    cards.forEach(function (c, i) { if (hB[i] <= hA[i] + TOL) c.classList.add(ON); });
  }

  function run() { if (PAPER) runPaper(); else runSingle(); }

  var t = 0;
  window.addEventListener("resize", function () {
    if (PAPER) {
      var wide = window.innerWidth >= MIN;
      if (wide !== lastWide) { clearTimeout(t); t = setTimeout(run, 150); }
      return;
    }
    clearTimeout(t); t = setTimeout(runSingle, 120);
  });

  /* defer 脚本执行时 DOM 已解析完，此时就量，不必等 load（等图片会晚 1s 以上，
     用户会先看到单栏再跳成定版） */
  if (document.readyState !== "loading") run();
  else document.addEventListener("DOMContentLoaded", run, { once: true });
  /* KaTeX 二次排版、图片解码后高度会变；卷子页判据用的是展开态，不再重跑 */
  if (!PAPER) setTimeout(runSingle, 500);
})();
