# PR #35 复验报告：合订本按评审修完后的独立验证

- 复验对象：`feat/notes-binder` head **`667204e8`**（2 commits / 7 files / +426 −746，`mergeable_state=clean`，`draft=false`）
- 基线：`main` = `82e1adae`（生产仍是这一版，未合并）
- 本地构建：`node build.mjs` exit 0，`pages=1554 groups=4 own=2`，1452/37/29/35 四组与冻结哈希一致
- 浏览器：headless Chrome（`--headless=new` + CDP），本地 `node archive\serve.mjs 8099`，1280×800 与 375×812 两档，`setCacheDisabled=true`
- 复验人：我（不是引用作者结论）。作者自述的"七条校验通过、Playwright 六项"仅作对照，不作文档依据

---

## 一、结论

**代码层面可以合。** 上一轮 3 处必改全部改对，5 条建议全部落地，我能在浏览器里命中的回归项全部通过；作者承认没做量化的"放大清晰度"我这次补上了（10.41，与去掉 `will-change` 的参照值 10.43 同量级）。

合并前唯一没消掉的风险仍是 **iOS 真机未测**（两批 PR 都留这个口子），另外有 1 处窄屏裁切、2 处代码清洁度问题，都不拦合并。

**合并需要你当次点头**：合并 main 会直接触发 Cloudflare 生产构建，这属于"要当次同意"的写操作，我不会自己按。

---

## 二、3 处必改：声明 vs 我的实测

| # | 作者声明 | 我的实测 | 判定 |
|---|---|---|---|
| ① 小节锚点被吸顶条盖住 | 补了 `scroll-margin-top`，留 12px | 五档宽度 `#s-13.3` 落地：1280/900 时 `scrollMarginTop=115px`、标题顶 115 / 工具条底 103 → **间距 12**；820/700/375 时 `scrollMarginTop=58px`、标题顶 58 / 工具条底 46 → **间距 12** | 通过 |
| ② 单击图片误关、双击放大失效 | 改成 pointerdown 时记 `onImg` | 桌面：单击图片 → **flip 保持打开、scale 1**（改前是 `on:false`）；快速双击（间隔 90ms）→ **scale 2.5**；再双击 → **回到 1**；scale=1 时点空白 → 关闭；**scale=2.5 时点空白 → 不关**。触摸：单指点图不关，双指点按 → 2.5，再双指 → 1 | 通过 |
| ③ 放大发虚（`will-change:transform`） | 删掉了，只确认样式里没有 | 全站产物与 `assets/binder.css`、`binder.js` 里 `will-change` 命中 **0**；`getComputedStyle().willChange` = `auto`；放大 3.53×（图宽 1744）后中心区高频能量 **10.41**，与上一轮"手动设为 auto"的参照值 **10.43** 相差 0.02（有 `will-change` 时是 **1.65**） | 通过 |

版本号：28/28 份合订本页面均引 `binder.css?v=2`、`binder.js?v=2`。

---

## 三、5 条建议：落地情况

**1. 笔记卡直连合订本（1323 条）**

- 全产物解析 `<a ... class="…qlink-pg…">`：笔记卡共 **4119** 条标签，其中「笔记 p.N」**1323** 条，另 2796 条是「原页 p.N ↗」（另一类链接，未受影响）
- 1323 条全部落在 `chapters/d/*.n.html` 片段里，href 为同级 `binder-XX.html#…`；宿主页是 `chapters/practice-NN.html`（`topical.js` 取 `d/<ch>-<sec>.n.html` 注入），页面与片段同目录，**相对路径成立**
- 逐条解析：目标合订本存在、锚点 id 存在，**坏链接 0**
- 从真实路径点进去验证（`chapters/practice-13.html?s=13.1` → 点最后一张卡）：1280 落 `binder-13.html#s-13.1-2025-11-19-p1`，图顶 115 / 工具条底 103（间距 12），工具条显示「13.1 · 6 / 6」；375 同样 12px、显示「13.1 · 6 / 6」
- 三个原本的死链（`book-13-mix`、`book-17-mix`、`book-22-mix`）现在 `#` 都没有，直接指向 `binder-13/17/22.html` 顶部；打开后 `scrollY=0`（这三章确实没有 mix 小节，退到顶是对的）
- 顺带：产物里指向 `book-*.html` 的 href 现在是 **0 条**（上一轮是 2646 条）

**2. 页次 762**

- `chapters\binder-*.html` 的 `.bd-pg` 合计 **762**，28 份；`docs/numbers.md` 已写 `522 / 762 / 28 / 138`；PR 正文已写"展示 762 页次"
- 另外核了页头文案：CH10 页头"18 页原稿，展示 37 页次"，与 13 章合计口径一致

**3. 375 宽工具条不换行**

- 28 本逐个量：高度全部 **46px**，四个档位按钮同一行（top 差 ≤2px），**无横向溢出**
- `.bd-here` 有 `white-space:nowrap;text-overflow:ellipsis`，实测生效
- 但 **2/28 本**（CH10「10.1 · 1 / 10」、CH20「20.1 · 1 / 12」）被截 9px，屏上显示成「10.1 · 1 /…」，分母被吃掉（截图见第五节 #2）。这是"单行省略"的正常行为，但把页码分母省掉比省节号更可惜

**4. 浮层页码改节内序号**

- 静态核 138 个节、762 张图：每节内 `.bd-ix` 必须是 `i / n` 且 n = 该节页图数，**不合规 0**
- 浏览器命中：`13.1 · 2025-10-22 · p.1 · 1 / 6`（改前是全局 `12 / 47`）

**5. 手机抽屉焦点陷阱**

- 375 开抽屉后连按 9 次 Tab：始终在 `#bdnav` 的 5 个链接间循环（13.1→13.2→13.3→13.4→13.5→13.1…），**没有一次跑到页面后面**
- Shift+Tab 仍在抽屉内；Esc 关闭抽屉并把焦点还给 `#bdfab`
- 抽屉内没有 `<button>`（`<a>` 5 个），所以只拦 `<a>` 不漏元素

---

## 四、回归项

| 项 | 结果 |
|---|---|
| `node build.mjs` | exit 0；`pages=1554 groups=4 own=2`；四组冻结 CSS 哈希未变 |
| `tools\drill.mjs` / `tools\audit.mjs` / `tools\check-figcap.mjs` / `archive\verify-buckets.mjs` / `archive\qlink-check.mjs` / `archive\q4-check.mjs` | 六条 **exit 0**；buckets `1323 卡 / 3969 节点 / 147 桶`；q4 `PASS · 全部通过` |
| q4 反向测试（该文件本 PR 改过，必须重做） | 把 `binder-13.html` 的 `id="s-13.3"` 改成 `id="s-99.9"` → **exit 1**（`✗ 合订本 28 份，章/节/侧栏对不上或为空 = 1`）；还原 → **exit 0** |
| sitemap | `<loc>` **1554**，其中 binder **28**、`/book-` **0** |
| 375 深链（第 15 张页图 `s-13.2-2025-11-05-p3`） | 落在**第 15 页**，图顶 58 / 工具条底 46（12px），hash 保留、工具条「13.2 · 9 / 19」 |
| 旧 `book-*.html` 跳转页 | 375 打开 `book-13-13.1.html#2025-10-22-p1` → `binder-13.html#s-13.1-2025-10-22-p1`，间距 12；1280 打开 `book-13-13.4.html#2025-11-09-p4` → `#s-13.4-2025-11-09-p4`，间距 12；不带页码 → `#s-13.4`，落在节顶 |
| 控制台 | 全程 **0** 报错（异常 + error 级 console 都计了） |

---

## 五、截图（公网）

1. 375 宽 `#s-13.3` 落地后标题与工具条留 12px：https://aka.doubaocdn.com/s/6NJUQUEHqV
2. 375 宽 CH10 工具条：单行不换行，但页码被截成「10.1 · 1 /…」：https://aka.doubaocdn.com/s/zWShiLb1d7
3. 放大 3.53×、无 `will-change`：笔画锐利（高频能量 10.41）：https://aka.doubaocdn.com/s/K8mo9VEkwh
4. 375 深链落到第 15 页：https://aka.doubaocdn.com/s/3ja3h9iqct

---

## 六、还剩什么（都不拦合并）

**必须知道的 1 条**

- **iOS 真机没测**。合订本的三处最脆的地方都在 Safari 上：吸顶条 `position:sticky` 在 `overflow-x:auto` 容器里的表现、双指缩放（`touch-action:none` + 自己算 `pinch`）、深链落地时懒加载图补高度后的滚动。建议用 iPhone 打开 `chapters/binder-13.html#s-13.2-2025-11-05-p3`：① 是否落在第 15 页；② 往下滚吸顶条是否贴顶；③ 点图放大、双指缩放、点空白退出是否正常。

**可选建议（按性价比）**

1. **375 页码被截 9px（2/28 本）**。`binder.css` 第 24–25 行：`.bd-zs` 四个档位按钮占了约 220px，`.bd-here` 只剩 89px。三行 CSS 可解：`@media(max-width:430px){.bd-zl{display:none}.bd-zs{gap:4px}.bd-zs button{padding:4px 7px}}`，能腾出约 30px，CH10/CH20 不再截。
2. **`binder.css` 里 `.bd-sec` 出现了两条规则**（`.bd-sec{margin:0 0 34px}` 和新增的 `.bd-sec{scroll-margin-top:…}`），可合并成一条。纯清洁度。
3. **过期的旧书签**：`book-13-13.4.html#2025-11-26-p2` 这种指向本就不存在页的 hash，跳转后落在 `#s-13.4-2025-11-26-p2`（不存在的 id），浏览器停在第 0 屏而不是该节顶。可在跳转页脚本里加一句"目标 id 不存在就退到 `#s-<g>`"，约 2 行。现实场景很少（要求读者书签里存着从未存在过的页号），可留到后续。
4. 仍留在后续的：卷轴模式手机竖屏转横屏页码漂移（上一批就记过）、书架页瘦身、深色白闪、⌘K「笔记」分组。

---

## 七、怎么复现我这轮的数字

```powershell
cd C:\Users\Owner\.antigravity
& "C:\Program Files\Git\cmd\git.exe" switch review-35
& "C:\Program Files\Git\cmd\git.exe" reset --hard origin/feat/notes-binder   # 667204e8
node build.mjs                                                               # ~3.5 分钟
node tools\drill.mjs
node tools\audit.mjs
node tools\check-figcap.mjs
node archive\verify-buckets.mjs
node archive\qlink-check.mjs
node archive\q4-check.mjs
node archive\serve.mjs 8099                                                  # 另开窗口
node archive\_vfy_binder12.mjs   # 锚点 12px、375 工具条、单击/双击/空白、清晰度、抽屉 Tab、375 深链
node archive\_vfy_binder13.mjs   # 138 节 / 762 图的节内序号口径
node archive\_vfy_binder14.mjs   # 快速双击（90ms）与触摸双击的 scale 序列
node archive\_vfy_binder15.mjs   # 4119 条 qlink-pg 的相对路径解析（1323 笔记卡 + 2796 原页卡）
node archive\_vfy_binder16.mjs   # 练习页 → 点笔记卡 → 落点间距、mix 退到合订本顶
node archive\_vfy_binder17.mjs   # 375 宽 28 本的换行/截断统计
node archive\_vfy_binder18.mjs   # 旧 book 跳转页在 375/1280 的落地
```

脚本都在 `archive\`（gitignore，不入库）。`_vfy_binder12` 起的几个是这轮新写的。

---

## 八、合并与回滚

- 合并方式：squash 进 `main`，Cloudflare 会**现场构建并部署生产**；合并前请确认没有别的分支在同时改 `build.mjs`/`assets/`
- 合并后 30 秒内自检三件事：`https://uecmath.geeweng-tan.workers.dev/chapters/binder-01.html` 能打开、页面引 `binder.css?v=2` 与 `binder.js?v=2`、旧链接 `chapters/book-13-13.1.html#2025-10-22-p1` 仍能跳到合订本第 1 页
- sitemap 会从 1664 变 1554（138 个跳转页不再收录），Search Console 里 138 条 `/book-` URL 会逐步转为"已排除"，属预期
- 回滚：`git revert <squash sha>` 后 push，Workers 自动重建；上一批的回滚点是 `bbe128bb`
- 只有真机 iOS 出问题时才考虑回滚：那说明整个合订本方向在 Safari 上不成立，而不是某处小改

---

## 九、自主进化日志

**这轮我自己踩的坑（都记下来，下次不再重犯）**

1. **PowerShell 管道后取 `$LASTEXITCODE` 不可靠**。第一次做 q4 反向测试时写成 `node archive\q4-check.mjs | Select-String …` 再读 `$LASTEXITCODE`，拿到的是 `Select-String` 的 0，于是误判"改坏 id 也没变红"。改成 `$o = & node …; $LASTEXITCODE` 后才得到正确的 exit 1。上一批的笔记里写过这条，这次仍然复发，说明"看到 exit=0 就先怀疑取法"要变成条件反射。
2. **测试脚本的输出函数吞掉了参数**。`_vfy_binder14.mjs` 里 `out(k, v)` 只打印两个参数，我传了四个，于是"双击后的 scale"这一列根本没打印出来，一度以为双击没生效。修法：输出统一 JSON 化，`out(...a)` 全部展开。
3. **假设了 class 在 href 前面**。第一版链接扫描只匹配 `class="qlink-pg" href="…"`，漏掉 `href="…" class="qlink-pg"` 的写法，得出"产物里只剩 1323 条"，实际是 4119 条。以后扫链接一律按整段 `<a …>` 标签解析，不猜属性顺序。
4. **猜了文件名的拼接规则**。旧跳转页我以为是 `book-13-1.1.html`，实际是 `book-13-13.1.html`（`${ch}-${g}`，g 自带章内小节号），于是 404 页被当成"跳转失效"，白跑一轮。查产物先 `Get-ChildItem` 看真实名字。
5. **"删了样式" ≠ "不再发虚"**。作者只声明"样式里已无 `will-change`"，这条在上一批就是问题根源；我没有接受声明，而是量了 Laplacian 高频能量（10.41 vs 1.65），并在报告里给出与参照值 10.43 的差值。凡是"视觉/性能"类修复，都必须有可复算的数字。

**这轮对流程的改进**

- 把"作者声明 → 我实测"做成逐项对照表，每格填具体数值而不是"通过/不通过"，避免下一轮再把"声明"当"结论"。
- 对**改过的校验脚本**（`archive/q4-check.mjs` 本 PR +20/−8）强制重跑反向测试，而不是信"七条全绿"。
- 新增 `_vfy_binder15.mjs`：从宿主页的真实 URL 出发解析相对路径（而不是只看 href 字面量）。这是这轮唯一能发现"片段同目录链接在宿主页是否成立"的办法。
