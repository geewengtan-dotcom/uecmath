# 笔记阅读器改版 · 交接说明（供外部评审）

> 分支：`feat/notes-reader-ux`（基于 `main` = `094d372e`，即 #33 合并后的线上状态）
> 站点根：`C:\Users\Owner\.antigravity`　生产：`https://uecmath.geeweng-tan.workers.dev/`
> 本文件给「没有本机环境、只能看仓库」的评审者用：结论都写成了可复现的命令与数字，不需要看截图。

---

## 一、这个分支做了什么

目标是学生视角的三条痛点：翻页时视口乱跳、小节之间没有通路、笔记深链被吸顶栏遮住。改动只落在 4 个文件：

| 文件 | 性质 | 说明 |
|---|---|---|
| `assets/book.js` | 重写（`?v=4`） | 翻页锚点锁、目录内滚动、单页/连续卷轴双模式、全屏放大浮层、双语 aria |
| `assets/book.css` | 新增（`?v=3`） | 同章小节条、上一节/下一节条、模式开关、浮层；只做新增，唯一覆盖是单页本 |
| `assets/fold-skel.css` | +10 行（`?v=2`） | 补 `.qcard.nqtyped` 的 `scroll-margin-top`（笔记题卡深链间距） |
| `build.mjs` | +43/−? | 每本 `book-*.html` 输出小节条与上一节/下一节；mixed 页三处修复；三处版本号 |

**四组冻结 CSS 零字节变动**（这是本仓库最容易被踩坏的约束）：

```
G_PAGE     39229 B / 138c4967
G_CHAPTER  47967 B / f5ba9410
G_NOTES    46376 B / 16b9b748
G_PRACTICE 58105 B / fc808ff8
```

新增样式一律走独立文件 `assets/book.css`，没有上提到 `build.mjs` 的全局 CSS 常量。

---

## 二、已完成项与实测证据

以下数字由评审方（本地 headless Chrome + CDP，`127.0.0.1:8099`）独立复测，不是实现方自报。

| 项 | 实现 | 实测 |
|---|---|---|
| 翻页视口跳动（原 P0-1） | 根因是 `book.js` 每次切页都 `scrollIntoView()` 对齐底部目录里的当前页按钮，把整页往下拽。改为只在 `.bktoc` 横向容器内调整 `scrollLeft`；同时记录舞台顶边、换图后按差值 `scrollBy` 补回，`#bkstage` 用 `minHeight` 过渡防塌陷 | `book-02-2.2` / `book-22-22.2` / `book-13-13.2` 在 1280×800 连点 › 与连按 ArrowRight 翻完全部页：舞台顶边偏移 **maxDelta = 0px**、`scrollY` 不跳 0、扫描图上半截不出视口；375×812 同样 `maxDelta = 0` |
| 书内无跨小节通路（原 P0-2） | `build.mjs` 用 `booksOfCh(c)`（与章节页同源）生成 `.bk-secs` 小节条与 `.bk-snav` 上一节/下一节；没有笔记的小节自动跳过 | 138 本 `book-*.html` 全部有条；跨节链接死链 **0**；`ch5` 正确跳过缺笔记的 5.3/5.5；14 本 `*-mix.html` 均无「下一节」；末节指向 `book-NN-mix.html` |
| 笔记深链被吸顶栏遮（原 P0-4） | `.qcard.nqtyped` 原先没有 `scroll-margin-top`（只有 `.tpqcard`/`.tpblock` 有），补到 `fold-skel.css` 并与 `.tpqcard` 同值 | `.nqtyped` 与 `.tpqcard` 计算值：桌面 **144px = 144px**、375 **87px = 87px**；真深链 `practice-02.html?s=2.2#nq-2025-02-05-p4-1.9` 落在吸顶栏下方 **14px**（桌面）/ **15px**（手机），不再遮挡 |
| `mixed.html` 三处 bug（原 P1-3） | `chHead(...)` 补第 4 参数 `"notes"`；面包屑改指 `notes.html`「笔记」；`data-zh`/`data-en` 换回正确方向 | 顶栏 `aria-current="page"` 落在「笔记」；面包屑「笔记 / 综合复习」；中文模式副标题「跨章综合卷 · 课堂笔记」，切 EN 变 `Cross-chapter papers, notebook scans` |
| 单页本残留禁用控件（原 P2-4 之一） | `PAGES.length <= 1` 时给 `.bk` 加 `.is-single` | `book-01-1.1.html`：`#bkprev`/`#bknext`/`.bkhint` 均 `display:none`，舞台单列 948px（wrap 1000），不留空列 |

---

## 三、新增功能：单页 / 连续卷轴双模式

- 开关在 `.bkbar` 右侧（`.bk-mode`），双语「单页 / 卷轴」，`aria-pressed` 同步；
- 偏好存 `localStorage["uecmath-bk-mode"]`（`single` / `scroll`），切小节、刷新都保持一致；单页本强制 single 且不显示开关；
- 卷轴模式：把本节所有页竖排成 `.bk-spage` 图块（`loading="lazy"` `decoding="async"`），每块保留锚点 `id="日期-pN"` 与该页的 `→ x.x` 链接；`.bkbar` 变 `position: sticky`；用 `IntersectionObserver` 把页码、日期与底部目录的当前项跟着滚动位置更新（实测滚到第 3 页时 `1/19 → 3/19`、目录 `p4` 高亮）；
- 卷轴模式点图进入全屏浮层 `.bk-lb`（`role=dialog` `aria-modal`），打开时锁 `body` 滚动，Esc 或点背景关闭后恢复；
- **图片一律不加 `will-change: transform`**（已知坑：会让放大只拉伸位图）。

独立实测（`book-13-13.2.html`，19 页）：

| 检查 | 结果 |
|---|---|
| 切卷轴后图块数 / 已加载数 | 19 / **2**（懒加载生效，全部 `loading="lazy"`） |
| 文档横向溢出 | 0（1280 与 375 均 0；375 下单页宽 343px） |
| 舞台隐藏 / 目录条吸附 | `#bkstage` → `display:none`；`.bkbar` → `sticky`（375 下高 42px） |
| 页码跟随滚动 | `1/19 → 3/19`，`cap` 与目录高亮同步 |
| 浮层 | 打开 `body.overflow=hidden`、关闭恢复空值 |
| 切回单页 | 页码不丢（切前 3/19、切后 3/19），舞台回到视口内（`top=70px`） |
| 切回后单页翻页 | `maxDelta = 0`（未退化） |
| 刷新持久化 | `localStorage=scroll` 后重载：`.bk.is-scroll`、`#bkscroll` 存在 |

---

## 四、全部校验命令与结果（本分支重跑）

```
node build.mjs                  → 退出 0，1664 页、1401 题；四组 base css 字节/哈希不变
node tools/drill.mjs            → 退出 0，drill.json 3.99 MB，1645 题
node archive/verify-buckets.mjs → PASS · 1323 卡 / 3969 节点 / 147 桶 / 桶内 1323 题
node archive/qlink-check.mjs    → missing 0
node archive/q4-check.mjs       → PASS · 全部通过（含 [6] 四组冻结值）
node tools/check-figcap.mjs     → figure 136 + drill.fig 189，0 违规
node tools/audit.mjs            → C/D/E/F 各项 total 0
```

注意：本地若改过 CSS，构建前必须先删 `assets/base.*.css`，否则 `q4-check` 的 `[6]` 会红；CI 从零构建不受影响。

---

## 五、还没做的事（下一阶段候选，按收益排序）

1. **`notes.html` 降噪**（P1-1）：单页平铺 28 章 / 138 本，桌面 6,276px、手机 9,541px；缺章内快跳、筛选/搜索、「继续上次阅读」。
2. **统计口径不一致**（P1-2）：`chapters/index.html` 显示 35 章，`notes.html` 显示 28 章 / 138 本 / 522 页，横幅另写「27 章 82 份 522 页」并漏 `CH 23`。要统一到同一份索引数据，并对无笔记章节给空状态。
3. **`.bktoc` 是盲页码**（P1-4）：只显示 `p1/p2/p3`，学生不知道每页讲哪题；建议补题号小字（如 `p4 · 1.8`）或悬停缩略。
4. **暗色模式扫描图白闪**（P2-1）：WebP 加载时是纯白矩形；建议容器给深灰占位、加载后轻微降亮，并提供「原色」开关。
5. **`notes.html` 卡片行高被长标题拉高**（P2-2）、**顶栏在 729/375 换行**（P2-3）。
6. **单页模式手机端交互**（原 P0-3 剩余部分）：375 下舞台仍被左右各 34px 箭头挤到 328px；卷轴模式已有全屏浮层，单页模式仍是旧的内联 `zoom`。建议把浮层复用给单页模式，箭头改到舞台下方。
7. **`Ctrl/⌘K` 增加「笔记」分组、Esc 稳定关闭**（P2-4 剩余）、**localStorage 已读/续看**。

---

## 六、硬约束（改这个仓库前必须知道）

- **不要动** `build.mjs` 里 `cssGroup(...)` 的四行冻结值。改样式优先放页面专属 CSS（本分支就是 `assets/book.css`）；确实要上提全局 CSS，先 `CSS_UNFREEZE=1 node build.mjs` 取新「字节/哈希」写回四行，再普通构建一次，并删掉旧的 `assets/base.*.css`。
- **改任何 `assets/` 下文件都要递增 `?v=`**，否则 7 天缓存内用户看不到变化。当前：`book.js?v=4`、`book.css?v=3`、`fold-skel.css?v=2`、`topical.js?v=14`、`notes.js?v=12`、`ux.js?v=6`。
- 改 `.assetsignore` / `wrangler.jsonc` / `verify.yml` / `.node-version` / `package.json` 前要先确认，这些会直接影响 Cloudflare 现场构建。
- 站点保持 `.html` URL 形态（`html_handling: none`），`sitemap.xml` 必须与页面数一致（当前 1,664）。
- 中文页不得出现英文正文；所有新增文案用 `data-zh` / `data-en` 成对，或 `[data-lang]` 双 span（CSS 已按 `body[data-lang]` 互斥隐藏）。
- 图片禁止 `will-change: transform`。
- 改动走 PR：`main` 有分支保护，必须过 `build-and-verify`，合并即触发 Cloudflare 生产部署。

---

## 七、怎么验（不需要本机）

1. 看 diff：`git diff main...feat/notes-reader-ux --stat`（4 个文件，源码；`chapters/*.html` 是构建产物，不入库）。
2. 读 `assets/book.js` 的三个函数：`syncMeta()`（含 `revealChipInToc` 与 `is-edge`）、`show(i, push, modeAction)`（`keep` / `toc` / `init` 三种滚动语义）、`applyMode()`（双模式切换与页码保持）。
3. 读 `build.mjs` 的 `bookHtml()`：`siblings = booksOfCh(c)`、`secStrip`、`secNav`、`book.css` 与 `book.js?v=4` 的引入位置。
4. 读 `build.mjs` 的 `mixedHtml()`：`chHead(..., "notes")`、面包屑、`data-zh/data-en`。
5. 有环境的话跑第五节的 7 条命令；需要浏览器行为时用 CDP：`Network.setCacheDisabled`、`Emulation.setDeviceMetricsOverride`（1280×800 / 375×812）。

---

## 八、回滚

- 整支分支：`git checkout main && git branch -D feat/notes-reader-ux`（未合并前，随时可弃）。
- 合并后单点回滚：`git revert <squash commit>`；若只想退回阅读器行为，把 `book.js?v=` 与 `book.css` 引入撤掉、或把 `book.css` 清空即可，冻结组不受影响。

---

## 九、交接状态

- 分支已推送到 `origin/feat/notes-reader-ux`，对应 **草稿 PR #34**（`https://github.com/geewengtan-dotcom/uecmath/pull/34`），**未合并**；评审确认前不要转正、不要合并。
- 分支提交：`8ed47f27`（基于 `main` = `094d372e`）。
- 已验证：源码可构建、7 条校验全绿、四组冻结值零变动、双模式与深链行为如上表。
- 待评审：本文件第二节的「已完成」判断是否成立、第五节优先级是否需要调整。

---

## 十、公网入口（评审不用本机环境）

| 用途 | 地址 |
|---|---|
| 草稿 PR（diff + CI） | `https://github.com/geewengtan-dotcom/uecmath/pull/34` |
| 本文件 | `https://github.com/geewengtan-dotcom/uecmath/blob/feat/notes-reader-ux/docs/uecmath-笔记区改版交接.md` |
| 分支预览站 | 取 PR #34 里 Cloudflare 机器人表格的 **Preview** 链接（每次推送都会换一个 hash 前缀，别用旧链接） |

> 预览域名的 hash 前缀每推一次就换一个，最新地址取 PR 里 Cloudflare 机器人表格的 **Preview** 链接；旧 hash 仍可访问但内容是旧提交。

> 第二轮（修复四个必须改）已在同一分支：commit `1404588b`，`build-and-verify` 与 `Workers Builds` 均通过。线上预览实测：375 深链第 15 页 gap 10px（fonts loaded）、700px 宽吸顶 `top:0`。

预览站可直接核对的页面：

- `…/chapters/book-27-27.1.html` —— 单页本（1 页），应无翻页箭头、无「下一节」
- `…/chapters/book-13-13.2.html` —— 19 页，连点 › 看视口是否抖动；右上「单页 / 卷轴」切模式
- `…/chapters/book-02-mix.html` —— 综合复习页，顶栏应高亮「笔记」、面包屑「笔记 / 综合复习」
- `…/chapters/practice-02.html?s=2.2#nq-2025-02-05-p4-1.9` —— 深链，题卡不应被吸顶栏遮住
- `…/chapters/book-05-5.6.html` —— 章末无 mix 的末节，应无「下一节」

`build-and-verify` 在 `cbe79ec` 上已通过。

## 十一、我本地没覆盖到的，建议重点怀疑
1. **只在 Chrome headless + CDP 上验过**：iOS Safari 的 `position: sticky` 与 `IntersectionObserver` 根滚动行为没测过，卷轴模式的吸顶栏与页码跟随在真机上可能不一致。
2. **压力场景只测了 3 本书**（1 / 5 / 19 页）：`minHeight` 过渡 + 换图后 `scrollBy` 补正在极快连翻、图未解码完成时是否累积误差，未做连续 50 次压测。
3. **`stickyOffset()` 现在实测顶栏**（`position: sticky` 才计入高度，否则按 0），不再写死 57；但字体切换导致顶栏换行时，滚动目标是在变化前算的，靠 `realignAfterLayout()` 在字体落位后补一次。这段在慢字体下是否够稳，只在本机验证过。
4. **卷轴模式复制了每页锚点 `id="日期-pN"`**：同一文档里只有一份（单页模式数据不渲染），但若将来两种模式同时存在 DOM，会出现重复 id。
5. **无障碍**：`#bkpos` 有 `aria-live="polite"`（页码变化会播报），但切模式、翻节没有播报，浮层打开后焦点没有移进去、卷轴图片也无法用键盘打开。

---

## 十二、第一轮评审后的修复（四个必须改 + 两处文档更正）

评审在本地构建 + headless Chromium 里复现了 4 个问题，全部已修并逐条复测。版本号已递增：`book.js?v=5`、`book.css?v=4`。

| # | 问题 | 根因 | 修法 | 复测（1280×800 / 375×812） |
|---|---|---|---|---|
| ① | 点图放大时跳回顶部 | 放大换 `src` 会再次触发上次翻页留下的 `img.onload`，按旧位置补滚动 | `restoreAnchor` 的 `prevTop`/`dy` 改用文档坐标（`rect.top + scrollY`）；点击放大前 `reqSeq++` 并清 `img.onload/onerror` | `scrollY` 500 → 500 → 500（放大 / 退出都归位）；点击点漂移 dY=1px、dX=2px |
| ② | 卷轴深链落错页 | 懒加载图没有固有高度，滚动目标算早了 | `build.mjs` 读 WebP 头给每页输出 `iw`/`ih`，卷轴图带 `width`/`height` 占位 | 375 打开第 15 页：落在 15/19，图顶距吸顶栏 10px；1280 同样 10px。522 个 WebP 全部解析成功 |
| ③ | 浮层里超宽图左侧看不到 | `justify-content:center` 让溢出方向固定在左边，滚不到 | 删掉 `justify-content:center`，图片改 `margin: 0 auto` | 375：图宽 2811，`scrollLeft=0` 时左缘可见；1280 同样 |
| ④ | 641–860px 吸顶错位 | 顶栏在 ≤860 已改 `static`，阅读条还停在 `top:57px` | 新增 `@media(max-width:860px)`：`.bk.is-scroll .bkbar{top:0}`、`.bk-spage{scroll-margin-top:56px}`；`stickyOffset()` 改为实测顶栏（`position:sticky` 才计入） | 700 / 820：`top:0`、滚动态 `rect.top:0`；861 / 1280：`top:57px`、`rect.top:57`、`scroll-margin-top:112px` |

顺带做的三件事：

- **`.bk{overflow-anchor:none}`**：阅读器自己用 `minHeight` + 文档坐标差做锚点补偿，浏览器再补一次会打架（放大时会把 `scrollY` 从 500 拽到 231）。关掉后放大 / 缩小的整页位置都不动。
- **浮层关闭按钮**改成「关闭 / Close」+ 灰字 `Esc`，手机用户不必猜 Esc 是什么。
- **`realignAfterLayout()`**：字体落位会让书页上方的高度变几十像素，深链因此偏低（实测差 38px）。版面稳定后再对一次；读者一旦自己滚动（wheel / touchmove / keydown）立即放弃，不抢控制权。

文档更正（上一版与代码不符）：

- `#bkpos` 当时**没有** `aria-live`，现在已在模板里加上 `aria-live="polite" aria-atomic="true"`。
- `stickyOffset()` 当时写死 57、也不读 `--tpbar-h`，现在改为实测顶栏高度。

复测脚本（都在 `archive/`，不入库）：`_vfy_fix1.mjs`（四项 + 单页连翻回归，`maxDelta=0`）、`_vfy_zoom.mjs`（放大点击点保持）、`_vfy_probe.mjs`（375 深链逐秒稳定）。

七条校验重跑：build 退出 0（四组冻结值 138c4967 / f5ba9410 / 16b9b748 / fc808ff8 未变）、drill 1645、verify-buckets PASS 1323 卡、qlink-check missing 0、q4-check PASS、check-figcap 0 违规、audit total 0。

仍未做：真机 iOS Safari 过一遍卷轴深链与吸顶条；浮层焦点管理与键盘打开卷轴图；卷轴滚动更新 URL hash。

---

## 十三、第二轮评审后的修复（两处抢滚动）

评审复述：原来的四项都已修好；只剩新加的两段代码各会抢一次读者的滚动。已改，`book.js?v=6`。

**① `realignAfterLayout()` 抢滚动（拖滚动条 / 脚本滚动不发 wheel 事件）**
除了 wheel / touchmove / keydown，再加一道位置判据：初始定位完成后记下 `mine = scrollY`，`done()` 里若 `|scrollY - mine| > 2` 就认为读者已经在动，直接放弃；重对齐成功后把 `mine` 更新。

复测方法（避开时序误差）：用 CDP `Fetch` 拦 `.woff2`，让 `document.fonts.ready` 停在 pending，等首次定位完成（`scrollY=7752`、图顶 52px）后用 `window.scrollBy(0,120)` 模拟拖滚动条 → 再放行字体 → `fonts.ready` 兑现、realign 触发：`scrollY` 保持 7872（`figTop=-30`，确实没被拽回）。

**② 放大后高清图晚到覆盖读者平移**
`place()` 记录上次摆好的位置 `placed`，下一次执行时若当前 `scrollTop`/`scrollLeft` 与 `placed` 相差超过 2px，说明读者自己平移过，放弃重摆。

复测方法：用 CDP `Fetch` 拦 `*notes2x*` 卡住高清图 → 点图放大（1x 图 1406×1954，`.bkview` 可滚 1306px）→ 首次 place 落在 631/567 → 读者拖到 400 → 放行高清图 → 2x 到达（2811 宽）后位置保持 400/0。

这两条判据都是「只让位、不强制」：位置没被动过就照旧校正，被动过就放手。

**评审确认保留的两处**
- `overflow-anchor:none` 保留。代价：卷轴模式把窗口从 1280 缩到 900，页码会从 10 漂到 11（开着锚定则不漂），影响很小。
- 真 `width/height` 优于固定比例，762 条页面记录与实际图片尺寸全部一致，与 `loading=lazy` 无副作用。

**已知仍未处理**：卷轴模式手机竖屏转横屏，页码会从 10 掉到 5（开不开锚定一样），可以在 `resize` 时按当前页重新对齐；真机 iOS Safari 仍未实测。

---

## 十四、合并与上线核验（2026-12-24 合并，2026-12-30 复核）

**合并方式**：PR #34 先转正草稿（REST `PATCH draft:false` 不生效，改用 GraphQL `markPullRequestReadyForReview`），再以 `sha=<head>` 保险做 **squash** 合并。

| 项 | 值 |
|---|---|
| 分支 HEAD | `c78f7afd`（7 commits / 5 files / +927 −32） |
| squash commit | `bbe128bb` |
| 合并前 main | `094d372e` (#33) |
| 合并后 main | `bbe128bb` |
| PR 状态 | `closed`（已合并） |
| CI（合并前 `c78f7afd`） | `build-and-verify` success、`Workers Builds: uecmath` success |
| 生产部署（`bbe128bb`） | `Workers Builds: uecmath` completed/success |
| 回滚 | `git revert bbe128bb` 后 push；或临时撤掉 `book.js` 引入（冻结组 CSS 不受影响） |

**生产核验项（2026-12-24 与 2026-12-30 各做一次，结果一致）**

- `https://uecmath.geeweng-tan.workers.dev/chapters/book-13-13.2.html` 引 `book.js?v=6`、`book.css?v=4`，含 `.bk-secs`、`#bkpos aria-live`、`bk-data` 中 19 个页位均带 `iw/ih`。
- 线上 `assets/book.css`（6,928 B / 313 行）与 `assets/book.js`（15,976 B）与本地工作区**逐行 diff 完全一致**；`overflow-anchor:none`、`@media(max-width:860px)`、`mine` / `placed` 两条判据都在线上文件里。
- 抽查 6 本 + sitemap 随机 3 本：`book.js?v=6`、`.bk-secs`、`iw/ih` 全部到位。
- sitemap 仍 1,664 条，`chapters/book-*` 仍 138 本，首页 200。

**核验方法的两个坑（写下来免得再踩）**

第一次检查报了「线上没有 `overflow-anchor:none`」「线上有 `will-change:transform`」，两个都是假警报：前者正则漏了冒号后的空格，后者命中的是 CSS 注释里那句「不给图片加 `will-change: transform`」。结论：判断「线上有没有这段代码」时用逐行 diff 或字节比对，不要用单条正则。

**合并后新增待办：真机 iOS Safari 补测（唯一未覆盖的主要风险）**

打开 `…/chapters/book-13-13.2.html#2025-11-19-p1`（第 15 页深链），三处：

1. 卷轴模式是否直接落在第 15 页，图顶距吸顶栏约 10px。
2. 继续下滚：阅读条是否贴顶，页码是否从 `15 / 19` 跟随递增。
3. 切回单页：点图放大 → 平移 → 再点退出，看整页是否跳（应回到原滚动位置）。

出问题按上表回滚，不要在生产上直接打补丁。

**仍未做（与第五节重叠部分已被本节取代）**：转横屏页码 10→5、浮层焦点管理与 `aria-label`、卷轴图键盘可打开、滚动静止后 `replaceState` 更新 hash、`notes.html` 降噪与统计口径、盲页码、暗色扫描图白闪、卡片行高与顶栏换行、`⌘K` 加「笔记」分组。
