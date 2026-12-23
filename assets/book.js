/* 小节笔记本阅读器：一页一图，左右键 / 滑动 / 目录切换；#日期-pN 直达某页 */
(() => {
  const el = document.getElementById("bk-data");
  if (!el) return;
  const PAGES = JSON.parse(el.textContent);
  const $ = (s) => document.querySelector(s);
  const img = $("#bkimg"), pos = $("#bkpos"), cap = $("#bkcap"), jumps = $("#bkq");
  const stage = $("#bkstage");
  let cur = 0, zoom = false;
  const key = (p) => `${p.d}-p${p.n}`;
  const lang = () => (document.body.dataset.lang === "en" ? "en" : "zh");

  function show(i, push) {
    cur = Math.max(0, Math.min(PAGES.length - 1, i));
    const p = PAGES[cur];
    zoom = false; stage.classList.remove("zoom");
    img.src = p.s; img.alt = `${p.d} p${p.n}`;
    pos.textContent = `${cur + 1} / ${PAGES.length}`;
    cap.textContent = `${p.d} · p.${p.n}`;
    jumps.innerHTML = (p.q || []).map((q) => `<a href="${q.u}">→ ${q.t}</a>`).join("");
    $("#bkprev").disabled = cur === 0;
    $("#bknext").disabled = cur === PAGES.length - 1;
    document.querySelectorAll(".bkt").forEach((b) => b.classList.toggle("on", Number(b.dataset.i) === cur));
    const on = document.querySelector(".bkt.on");
    if (on) on.scrollIntoView({ block: "nearest", inline: "nearest" });
    if (push) history.replaceState(null, "", "#" + key(p));
    [PAGES[cur + 1], PAGES[cur - 1]].forEach((q) => { if (q) new Image().src = q.s; });
  }
  $("#bkprev").onclick = () => show(cur - 1, true);
  $("#bknext").onclick = () => show(cur + 1, true);
  document.querySelectorAll(".bkt").forEach((b) => b.addEventListener("click", () => { show(Number(b.dataset.i), true); window.scrollTo({ top: stage.getBoundingClientRect().top + scrollY - 70, behavior: "smooth" }); }));
  img.addEventListener("click", () => {
    zoom = !zoom;
    stage.classList.toggle("zoom", zoom);
    img.src = zoom ? PAGES[cur].h : PAGES[cur].s;
  });
  document.addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target.closest && e.target.closest("input,textarea,select")) return;
    if (e.key === "ArrowRight") { e.preventDefault(); show(cur + 1, true); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); show(cur - 1, true); }
    else if (e.key === "Escape" && zoom) img.click();
  });
  let x0 = null;
  stage.addEventListener("touchstart", (e) => { x0 = zoom ? null : e.touches[0].clientX; }, { passive: true });
  stage.addEventListener("touchend", (e) => {
    if (x0 == null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 60) show(cur + (dx < 0 ? 1 : -1), true);
  }, { passive: true });
  const start = PAGES.findIndex((p) => "#" + key(p) === location.hash);
  show(start < 0 ? 0 : start, false);
})();
