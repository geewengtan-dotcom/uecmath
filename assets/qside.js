/* qside.js —— 题库「题干与解答同屏」的条件分栏
   判据不看内容比例，直接量两种排法的卡片总高：
     分栏后的卡高 hB ≤ 单栏卡高 hA（留 8px 容差）才保留分栏；否则退回单栏。
   理由：双栏并不能普遍省高度。题干短、解答长的卡分栏后右列被挤窄反而更高，
   左列下方还会留一大片空白——那类卡留在单栏更好读。

   两种量法：
   - 单题页（默认）：折叠项本来就展开，量的是展开态；逐卡量，快（<50ms），同一帧内完成，看不到中间态。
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
    bigOpen(cards.filter(function (c) { return c.classList.contains(ON); }));
    guardOverflow(cards.filter(function (c) { return c.classList.contains(ON); }));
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
    cards.forEach(function (c, i) { if (hB[i] <= hA[i] + TOL) c.classList.add(ON); });
    /* details 此刻还全开着，公式高度是真的——在这里摆大公式，收起来的解答也一起排好 */
    bigAll();
    guardOverflow(cards);
    ds.forEach(function (arr, i) { arr.forEach(function (d, j) { d.open = keep[i][j]; }); });
    document.body.offsetHeight;
  }

  function run() { if (PAPER) runPaper(); else runSingle(); }

  /* 列宽只有 446px：积分、求和、堆叠分数这类高公式会把行盒撑起来，跟中文挤成一团，
     分式还会被从中间折断。判据不认 LaTeX 关键字，直接量渲染后高度——超过行高 1.55 倍就算大，
     让它独占一行；紧跟的标点一起吸进块里，免得标点单独落到下一行。
     返回本轮包了几处。 */
  function blockBig(root) {
    if (!root) return 0;
    var lh = parseFloat(getComputedStyle(root).lineHeight);
    if (!(lh > 0)) lh = 25;
    var limit = lh * 1.55;
    var n = 0;
    Array.prototype.forEach.call(root.querySelectorAll(".katex"), function (k) {
      if (!k.isConnected || k.closest(".qside-big") || k.closest(".katex-display")) return;
      if (k.getBoundingClientRect().height <= limit) return;
      var wrap = document.createElement("span");
      wrap.className = "qside-big";
      k.replaceWith(wrap);
      wrap.appendChild(k);
      var nx = wrap.nextSibling;
      if (nx && nx.nodeType === 3) {
        var m = /^([，。；、,.;:）)])/.exec(nx.nodeValue);
        if (m) {
          nx.nodeValue = nx.nodeValue.slice(m[1].length);
          wrap.appendChild(document.createTextNode(m[1]));
        }
      }
      n++;
    });
    return n;
  }

  /* 摆完一处会让后面的行重新换行，原本「不高」的公式可能被挤成两行——所以要迭代到收敛。
     实测最多两轮；第三轮只是保险，代价是一次整页布局。 */
  function settle(cards) {
    for (var pass = 0; pass < 3; pass++) {
      document.body.offsetHeight;
      var n = 0;
      cards.forEach(function (c) {
        n += blockBig(c.querySelector(".qmain")) + blockBig(c.querySelector(".qside"));
      });
      if (!n) break;
    }
  }

  /* 分栏后如果有内容比列宽还宽（超长的 display 公式、宽表格、大图），
     宁可不高也要退回单栏——单栏版心 1000px 放得下，分栏只会把它裁掉一半。 */
  function guardOverflow(cards) {
    cards.forEach(function (c) {
      if (!c.classList.contains(ON)) return;
      var cols = [c.querySelector(".qmain"), c.querySelector(".qside")];
      for (var i = 0; i < 2; i++) {
        var el = cols[i];
        if (el && el.scrollWidth > el.clientWidth + 2) {
          c.classList.remove(ON);
          return;
        }
      }
    });
  }

  /* 只在已定版为分栏的卡上摆大公式：单栏版心 1000px 够宽，不必动它的排版 */
  function bigAll() {
    settle(Array.prototype.slice.call(document.querySelectorAll(".qcard." + ON)));
  }

  /* 折叠着的解答里，公式高度是 0，blockBig 会漏掉它们（展开后才发现挤成一团）。
     所以摆大公式时先把这几张卡的折叠项全开、摆完再复原。同步完成，不产生中间帧。 */
  function bigOpen(cards) {
    if (!cards.length) return;
    var saved = cards.map(function (c) {
      return Array.prototype.slice.call(c.querySelectorAll("details.fold")).map(function (d) { return d.open; });
    });
    cards.forEach(function (c) {
      Array.prototype.forEach.call(c.querySelectorAll("details.fold"), function (d) { d.open = true; });
    });
    settle(cards);
    cards.forEach(function (c, i) {
      Array.prototype.forEach.call(c.querySelectorAll("details.fold"), function (d, j) { d.open = saved[i][j]; });
    });
    document.body.offsetHeight;
  }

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
  /* KaTeX 的 woff2 字体到位后公式会重新量算、字变宽变高：那之后再摆一次大公式、
     复查一次横向溢出（实测靠这一步才能收掉「字体没到位时量小了」漏网的那几处）。
     分栏判定不重算——版心宽度不受字体影响。 */
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(function () {
      if (window.innerWidth < MIN) return;
      var on = pick().filter(function (c) { return c.classList.contains(ON); });
      if (!on.length) return;
      bigOpen(on);
      guardOverflow(on);
    });
  }
  /* 单题页的折叠项默认展开，字体之外还有图片解码会让卡变高，再复核一次判定 */
  if (!PAPER) setTimeout(runSingle, 500);
})();
