/* 全站 <head> 的公共补丁：站点图标 + 跨页体感（预渲染 / 视图转场）。

   为什么单独一个模块：build.mjs 与 tools/drill.mjs 都要写这段 head，而且两边
   必须写出**逐字节相同**的结果，否则谁后跑谁就把对方的产物改掉，CI 的
   「产物必须与提交一致」就会误报红。

   历史坑：drill.mjs 曾经在自己的模板里手抄一份 PERF（`</script>` 后带一个换行），
   而 build.mjs 的 stripHead 用 `\s*` 把换行吃掉后紧贴 `</head>` 写回。两边差一个
   换行，于是 build → drill 与 drill → build 的产物不同，顺序一换就红。

   现在只有一个来源：drill 模板里不写 PERF，生成完调 applyHead()；
   build 对每个页面也调 applyHead()。两边输出天然一致，先后顺序不再影响结果。

   幂等：每次先剥掉旧的一段再按需插回，改规则后重建即可全站更新。 */

export const PERF = `<style>@view-transition{navigation:auto}@media(prefers-reduced-motion:reduce){@view-transition{navigation:none}}</style>
<script type="speculationrules">{"prerender":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/*.{pdf,webp,png,jpg,jpeg,svg,json,js,css}"}}]},"eagerness":"conservative"}],"prefetch":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/*.{pdf,webp,png,jpg,jpeg,svg,json,js,css}"}}]},"eagerness":"conservative"}]}</script>`;

/* 站点图标：内联 SVG data URI。有 <link rel="icon"> 后浏览器不再自动请求 /favicon.ico，
   避免 headless 检查脚本把 favicon 404 记成 FAIL；子目录页也无需相对路径。 */
export const FAVICON = `<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='13' fill='%231f6b4a'/%3E%3Ctext x='32' y='47' font-family='Georgia,serif' font-size='42' font-style='italic' text-anchor='middle' fill='%23f7f2e7'%3E%CE%BC%3C/text%3E%3C/svg%3E">`;

export const stripHead = (h) =>
  h
    .replace(/<style>@view-transition\{navigation:auto\}[^<]*<\/style>\s*/g, "")
    .replace(/<script type="speculationrules">[\s\S]*?<\/script>\s*/g, "");

/* 剥掉旧补丁 → 缺 favicon 就补 → 一律在 </head> 前紧贴写回（不额外加换行）。
   这个「紧贴」是刻意的：两边都走同一个函数，字节才会一样。 */
export function applyHead(h) {
  if (!h.includes("</head>")) return h;
  let out = stripHead(h);
  let add = "";
  if (!/rel=["']icon["']/.test(out)) add += FAVICON;
  add += PERF;
  return out.replace("</head>", add + "</head>");
}
