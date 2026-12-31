/* qside.js —— 单题页「题干与解答同屏」的条件分栏
   判据不看内容比例，直接量两种排法的卡片总高：
     分栏后的卡高 hB ≤ 单栏卡高 hA（留 8px 容差）才保留分栏；否则退回单栏。
   理由：双栏并不能普遍省高度。题干短、解答长的卡分栏后右列被挤窄反而更高，
   左列下方还会留一大片空白——那类卡留在单栏更好读。
   量法：每次先摘掉 qside-on 量单栏高，再加回量分栏高，同一帧内完成，用户看不到中间态。 */
(function () {
  var MIN = 1081, TOL = 8, ON = "qside-on";

  function run() {
    var cards = document.querySelectorAll(".qcard");
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      var main = card.querySelector(".qmain");
      var side = card.querySelector(".qside");
      if (!main || !side) continue;
      card.classList.remove(ON);
      if (window.innerWidth < MIN) continue;
      var hA = card.getBoundingClientRect().height;
      card.classList.add(ON);
      var hB = card.getBoundingClientRect().height;
      if (!(hB <= hA + TOL)) card.classList.remove(ON);
    }
  }

  var t = 0;
  function later() { clearTimeout(t); t = setTimeout(run, 120); }

  if (document.readyState === "complete") run();
  else window.addEventListener("load", run, { once: true });
  window.addEventListener("resize", later);
  /* KaTeX 二次排版、图片解码后高度会变，稳定后再算一次 */
  setTimeout(run, 500);
})();
