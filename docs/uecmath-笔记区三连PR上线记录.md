# 笔记区三连 PR 上线记录（#35 → #36 → #37）

- 时间：2026-12-30 16:37–16:49（UTC+8）
- 合并前 main：`82e1adae`
- 合并后 main：**`c6f55e33`**，生产 `https://uecmath.geeweng-tan.workers.dev/` 已按新构建部署
- 三个 PR 都是 squash 合并，三条提交依次落在 main 上

| PR | 分支 | 提交（squash） | 内容 |
|---|---|---|---|
| #35 | feat/notes-binder | `83eb3b8f` | 28 份合订本阅读器；138 个旧笔记本降级为跳转页；`binder.js/css` 取代 `book.js/css`；页次 762 |
| #36 | feat/notes-shelf | `a22fc6f8` | 书架页改 28 张章卡 + 继续阅读；`notesStats()` 统一口径 28 章 138 段 522 页（补 CH23）；合订本占位底色改主题色，深色不再白闪；`binder.css?v=3` |
| #37 | feat/notes-cmdk | `c6f55e33` | 搜索索引 +167 条 `book`；默认列表含笔记书架；查询按空格拆词、全部词命中；`ux.js?v=7` |

---

## 一、合并顺序与一个坑

按 #35 → #36 → #37 走。**踩到一个坑，记录如下：**

- #36、#37 是叠起来的（#36 base 是 `feat/notes-binder`，#37 base 是 `feat/notes-shelf`）。合并 #35 后我顺手删了 `feat/notes-binder`，**GitHub 并没有把 #36 自动改基到 main，而是直接把它 closed 了**（报错原文：`state cannot be changed. The feat/notes-binder branch has been deleted.`）。
- 补救：在 main 现有提交上重建同名分支 `feat/notes-binder` → #36 可以重新 open → 再 `PATCH base=main`。
- 正确姿势：**先 `PATCH base=main` 把下游 PR 改到 main，再删上游分支**；或者干脆等三个都合完再统一删分支。
- 另外：叠起来的 PR 在 squash 合并后，下游分支里还留着上游的原始提交，直接改基会显示 `dirty`。本轮的处理是把下游分支 `rebase --onto origin/main`（#37 用 `cherry-pick`）后 `--force-with-lease` 推上去，PR 就变 `clean`。

---

## 二、三条 PR 的验收结论

### #35（已在上一份复验报告里逐项实测）

3 处必改全部改对：节锚点留 12px（五档宽度）、单击不再误关/双击 2.5×、`will-change` 删除后高频能量 10.41（有它时 1.65）。5 条建议全部落地：1323 条笔记卡直连合订本（坏链接 0）、页次 762、375 工具条不换行、浮层页码节内序号、抽屉焦点陷阱。六条校验 exit 0，q4 反向测试改坏即红。详见 `docs/uecmath-笔记合订本PR35复验.md`。

### #36 书架页（我这轮实测）

| 检查 | 结果 |
|---|---|
| 构建 / drill / audit / check-figcap / verify-buckets / qlink-check / q4-check | 全部 exit 0；`pages=1554`，四组冻结 CSS 未变 |
| `chapters/notes.html` | 28 张 `.ncard`；页面上的 `binder-*` 链接 166 条，**逐条解析：坏 0**（含 14 章的 `#s-mix`） |
| 页高 | 1280：2,411px（作者报 2,406）；375：3,651px；729：3,124px |
| 横向滚动 | 三档宽度都**没有**；375/729 为两列，1280 三列 |
| 继续阅读 | 先在 `binder-13` 写入 `uecmath-bd-last`，再进书架：入口由隐藏变可见，文案 `CH 13 · 13.1 · 2025-10-22 p.1`，链接 `binder-13.html#s-13.1-2025-10-22-p1`，CH13 卡片高亮（`.is-last`） |
| 空查询时 | 入口默认隐藏（没有进度就不显示） |
| 深链 `#ch-23`（原先漏掉的章） | 卡片存在，落点在顶栏下方 101px，`scroll-margin-top:84px` 生效，没被盖住 |
| 深色模式 | 合订本图占位底色 `rgb(43,43,48)`（主题色），不再是白块；图片自身背景透明 |
| 控制台 | 0 报错 |

### #37 ⌘K 笔记分组 + 多词（我这轮实测）

| 检查 | 结果 |
|---|---|
| 索引规模 | 2,974 条；`k` 分布 `ch 35 / p 48 / book 167 / note 1323 / q 1401`；`book` 正好 167 条（1 书架 + 28 章 + 138 节） |
| `book` 条目链接 | 逐条解析：坏 **0**（含 14 条 `#s-mix`） |
| 默认（空查询）列表 | 84 条 = 35 CH + 48 卷 + 1「笔记书架 · 手写笔记」 |
| 搜「笔记」 | 24 条（上限），全是 BOOK，第一屏就是书架、CH01 合订本、CH01 各小节 |
| 搜「1.7 笔记」 | **1 条**命中 `1.7 点到直线的距离 · 笔记`（改前整句子串匹配，这种查法搜不到） |
| 搜「数列 笔记」 | 5 条（CH13 合订本 + 13.1 13.2 13.3 …） |
| 搜「合订本 13」 | 1 条（CH13 笔记合订本） |
| 无命中 | 正确显示「没有找到匹配内容」 |
| 键盘 | ↓ 高亮第 1 条，↵ 直接落 `binder-13.html#s-13.1`（12px 留白同前） |
| `ux.js` 版本 | 150 个页面全部 `?v=7`，无残留 `?v=6` |
| 控制台 | 0 报错 |

---

## 三、生产核验（合并后 1 分钟内）

| 项 | 线上实际 |
|---|---|
| `chapters/binder-01.html` | 200；引 `binder.css?v=3`、`binder.js?v=2` |
| `chapters/binder-13.html` | 200 |
| `chapters/notes.html` | 200；28 张卡；引 `shelf.css?v=1`、`ux.js?v=7`；页头「28 章 · 138 段 · 522 页」 |
| `chapters/index.html` 入口 | 「手写笔记：28 章 138 段 522 页」与本地一致 |
| `sitemap.xml` | 1,554 条，其中 binder 28、`/book-` 0 |
| `assets/search-index.json` | 167 条 `"k":"book"` |
| `chapters/book-13-13.1.html`（旧书签） | 200，1,489 B，脚本仍指向 `binder-13.html` |
| Workers Builds | `c6f55e33` 的构建 success |

---

## 四、还没做的 / 仍要知道

1. **iOS Safari 真机始终没测**（三批 PR 都留这个口子）。建议 iPhone 上过三处：靠后页码深链是否落对页、下滑吸顶条是否贴顶、点图放大后双指缩放与退出。
2. **375 宽有 2/28 本合订本**（CH10「10.1 · 1 / 10」、CH20「20.1 · 1 / 12」）页码被截 9px，显示成「10.1 · 1 /…」。`binder.css` 加一条窄屏规则即可（`.bd-zl{display:none}` + 收窄 `.bd-zs` 的 gap/padding），未做。
3. 搜索里 `book` 的标签显示成英文 `BOOK`（与 `CH`/`P`/`NOTE` 一致），如果想更贴中文可以映射成「笔记」。
4. 卷轴/合订本模式手机竖屏转横屏页码漂移（早前记录，不丢数据）。
5. 过期的旧书签：指向本就不存在页的 `book-*.html#...` 会落到合订本顶部而不是该节——可在跳转页里加"锚点不存在就退到 `#s-<g>`"，约 2 行。

---

## 五、回滚

- 顺序回滚：`git revert c6f55e33`（搜索）→ `a22fc6f8`（书架）→ `83eb3b8f`（合订本），每次 revert 后 push，Workers 自动重建
- 只回滚书架：`git revert a22fc6f8` 即可，但要注意 `notes.html` 会退回 138 张卡，且 `binder.css?v=3` 会跟着回退（合订本占位又会白闪，功能不受影响）
- 分支已清理：`feat/notes-binder`、`feat/notes-shelf`、`feat/notes-cmdk` 三个均删除，本地 `review-35/36/37` 保留用于复查

---

## 六、这轮的进化日志

1. **GitHub 的"自动改基"只发生在 base 分支还活着的时候**。删掉 base 等于把下游 PR 直接关掉，不是改基。#36 因此被 closed 一次，我用"重建同名分支 → 重新 open → PATCH base=main"救回来。以后叠 PR 一律：先改下游 base，再删上游分支。
2. **squash 合并会让叠着的下游分支变 dirty**，因为下游还带着上游的原始 commit。修法是 rebase/cherry-pick 到新 main 后 `--force-with-lease`，#37 我用 `cherry-pick` 只搬它自己那一个 commit，得到干净的单提交 PR。
3. **验收要落到"用户实际怎么点到"上**。#36 的 166 条链接、#37 的 167 条索引条目，我都是"从宿主页 / 从索引文件逐条解析目标与锚点"，而不是只统计数量。
4. **筛选器不能靠猜 DOM**。第一次测 ⌘K 我用 `.cmdk li` 之类的选择器，拿到 0 条就以为功能坏了；实际是 `<dialog>` 里的 `.cmdk-item`。以后先 `Read` 源文件确认结构再写断言。
5. **PowerShell 里 `$home` 是只读变量**（`$HOME`），这次撞了一次，改用 `$c`。同类保留变量还有 `$host`、`$pid`、`$profile`。
