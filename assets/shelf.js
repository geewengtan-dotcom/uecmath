/* 笔记书架：读 localStorage 里合订本记下的进度，给「继续阅读」入口 */
(() => {
  let v = null;
  try { v = JSON.parse(localStorage.getItem("uecmath-bd-last") || "null"); } catch {}
  if (!v || !v.c || !v.id) return;
  const card = document.querySelector(`.ncard[data-c="${CSS.escape(String(v.c))}"]`);
  const a = document.getElementById("ncont");
  if (!card || !a) return;
  const m = /^s-([^-]+)-(\d{4}-\d{2}-\d{2})-p(\d+)$/.exec(v.id);
  const no = card.querySelector(".no").textContent;
  const sec = m ? (m[1] === "mix" ? "综合" : m[1]) : "";
  a.href = `binder-${v.c}.html#${v.id}`;
  document.getElementById("ncontt").textContent = m ? `${no} · ${sec} · ${m[2]} p.${m[3]}` : no;
  a.hidden = false;
  card.classList.add("is-last");
})();
