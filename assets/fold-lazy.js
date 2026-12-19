/* 笔记题折叠区按需取数
   页面里的 .nqtyped 三个 <details> 只有摘要条，正文是空的 .fold-body[data-skel]。
   展开时才去 api/<ch>/b<KK>.json 取这一桶（桶里是按题锚索引的已排版 HTML 片段）。

   规则：
   1. 展开 → 先在 .fold-body 外面插一条 .fold-skel 骨架（独立节点，body 保持空）；
      fetch 桶 → 取出本题 → 注入 .fold-body → 移除 .fold-skel。
   2. 同一桶只请求一次（含在途合并）；失败不静默，给可点的重试。
   3. IntersectionObserver 提前 200px 预取卡片所在桶。
*/
(() => {
  const SEL = "details[data-lz]";
  const BUCKETS = new Map(); // 桶路径 → Promise<对象|null>
  const DONE = new WeakSet();

  const lang = () => (document.body.dataset.lang === "zh" ? "zh" : "en");

  /* 注入的片段里 data-zh/data-en 文本节点不会被 setLang 回头改写（它只跑一次），
     注入后按当前语言落一次；data-lang 的成对 span 由 CSS 自己切换，不用管。 */
  const applyLang = (root) => {
    const l = lang();
    root.querySelectorAll("[data-zh][data-en]").forEach((el) => {
      const v = el.dataset[l];
      if (v != null) el.textContent = v;
    });
  };

  const load = (path) => {
    if (!BUCKETS.has(path)) {
      const p = fetch(path, { credentials: "same-origin" }).then((r) => {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      });
      p.catch(() => BUCKETS.delete(path)); // 失败不缓存，重试才会真的再发一次
      BUCKETS.set(path, p);
    }
    return BUCKETS.get(path);
  };

  const skelHtml = () => {
    const zh = lang() === "zh";
    return `<span class="fs-line"></span><span class="fs-line"></span><span class="fs-line short"></span>` +
      `<span class="fs-txt">${zh ? "正在取解答…" : "Loading…"}</span>`;
  };

  const showSkel = (d) => {
    const box = document.createElement("div");
    box.className = "fold-skel";
    box.setAttribute("role", "status");
    box.setAttribute("aria-live", "polite");
    box.innerHTML = skelHtml();
    const body = d.querySelector(".fold-body");
    d.insertBefore(box, body || null);
    return box;
  };

  const showError = (d, box, retry) => {
    box.className = "fold-skel err";
    box.innerHTML = "";
    const b = document.createElement("button");
    b.type = "button";
    b.className = "fs-retry";
    b.textContent = lang() === "zh" ? "取解答失败，点此重试" : "Couldn't load — tap to retry";
    b.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      box.remove();
      retry();
    });
    box.appendChild(b);
  };

  const fill = (d) => {
    if (DONE.has(d)) return;
    const body = d.querySelector(".fold-body");
    if (!body) return;
    const path = "../api/" + d.dataset.lz + ".json";
    const key = d.dataset.nq;
    const box = showSkel(d);

    const run = () => {
      load(path).then((map) => {
        const piece = map && map[key];
        if (piece == null) throw new Error("题不在桶里：" + key);
        const kind = d.classList.contains("nqimg") ? "nqimg" : d.classList.contains("hint") ? "hint" : "sol";
        body.innerHTML = piece[kind] || "";
        applyLang(body);
        box.remove();
        DONE.add(d);
        d.dataset.loaded = "1";
      }).catch((err) => {
        console.warn("[fold-lazy]", path, key, err);
        showError(d, box, run);
      });
    };
    run();
  };

  /* toggle 不冒泡：文档级捕获阶段接住，保证展开瞬间骨架先到位 */
  document.addEventListener("toggle", (ev) => {
    const d = ev.target;
    if (!d || d.tagName !== "DETAILS" || !d.open || !d.dataset.lz) return;
    fill(d);
  }, true);

  /* 预取：卡片进视口前 200px 就把桶拉下来，等真点开时多半已经在缓存里 */
  const prefetch = (d) => {
    if (!d.dataset.lz) return;
    load("../api/" + d.dataset.lz + ".json").catch(() => {});
  };

  const start = () => {
    const cards = document.querySelectorAll(".nqtyped");
    if (!cards.length) return;
    if (!("IntersectionObserver" in window)) {
      const first = cards[0].querySelector(SEL);
      if (first) prefetch(first);
      return;
    }
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        const d = e.target.querySelector(SEL);
        if (d) prefetch(d);
        io.unobserve(e.target);
      }
    }, { rootMargin: "200px 0px" });
    cards.forEach((c) => io.observe(c));
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
