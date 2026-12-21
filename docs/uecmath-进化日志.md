# uecmath 进化日志

> 规矩写在 `AGENTS.md` §10。这里只放**已经发生过的改进与重大修复**，倒序排列。
> 写进来的标准：下次遇到同类问题，这条能让人少走一步；否则不写。
> 每条五段：类型 / 事实 / 根因 / 怎么定位到的 / 留下的规矩。结论被推翻时不删旧条目，在条目里补一行「更正」。

---

## 2026-12-21 · 卷别命名统一时踩到的坑：`level` 是科目，不是试卷一/二

- **类型**：结论更正（自己改错、自己查出来、当天改回）。PR [#18](https://github.com/geewengtan-dotcom/uecmath/pull/18) → `c0ecbe59` 错，PR [#19](https://github.com/geewengtan-dotcom/uecmath/pull/19) → `a20bb505` 更正，PR [#20](https://github.com/geewengtan-dotcom/uecmath/pull/20) → `3d84c163` 收尾。
- **事实**：按"卷别统一成试卷一/试卷二"的口径，我把题库筛选条的「卷 I/II」也改成了「试卷一/试卷二」。查 `data/papers.json` 才发现 `level` 只有 `I`/`II`/空，对应文件名里的「高级数学 I」「高级数学 II」「高级数学」；48 份里每份文件本身都同时含试卷一和试卷二（唯一例外 2023 尊孔是「仅试卷二」）。卡片副标题本来就写「高级数学 II」，按钮写「试卷一」等于点它筛出高数 I 的卷子。
- **根因**：同一个罗马数字在站内指两件事——**科目等级**（高级数学 I/II）与**试卷编号**（试卷一/二）。我在改名前只看按钮文本，没去看它背后的数据字段语义，把两件事当成一件事合并了。用户的口径本身没错（组卷页确实是试卷一/二），错在我把口径套到了不该套的位置。
- **怎么定位到的**：截图验证时看到筛选条写「试卷一」而卡片副标题写「高级数学 II」，两者并列出现在同一屏——**新文案和它旁边的事实自相矛盾**，这是最快的发现方式。随后拉 `papers.json` 的 `name/level/file` 三列对照，一次看穿。
- **留下的规矩**（已落到 `AGENTS.md` §11 第 5 条）：改一处命名前，先拉出它背后的数据字段看语义，不要只读界面文案；改完必须让新文案和同一屏的其它文字并排看一眼。
- **续**：顺手把该筛选组的分组标题由「卷别」改成「科目 / Subject」——按钮筛的是科目，标「卷别」会继续误导。

---

## 2026-12-21 · UX 评测报告落地第一批：练习页不剧透、题图前移与预留高度

- **类型**：改进 + 修复。PR [#17](https://github.com/geewengtan-dotcom/uecmath/pull/17) → `9ced55a3`。
- **起因**：第三方 UX 评测报告 P0 六条。核对时先去掉三条不成立的（默认语言已改中文、`<details>` 无 `open`、单题页选项不可点是设计），留下四条真问题，其中一条自己写探针量化：**练习页未作答就亮绿答案 81 处**。
- **根因**：`assets/topical.js` 的 `optHtml()` 把「哪项是答案」编进静态 HTML（`class="tpo keyed"` + `<em class="tag-ans">`），而点击「对答案」只是给同一项再加一个 `.ans`。等于判定与呈现写在渲染期，交互期再补一遍，答案永远在首屏。
- **改法**：渲染期只写 `li[data-ans="0|1"]`，角标默认 `hidden`；点击才加 `.ans`、去 `hidden`、按钮切「收起答案」；展开态存 `Set`（键同 `doneKey`），筛选重渲染后保持。同一次提交里把 `partHtml()` 改用全站 `.part` 布局（子题标签/正文/分值同排），图注改走 `figZh/figEn`（中文槽不再回落英文）。
- **题图**：练习页与组卷页的 `<figure>` 都从「作答区之后」前移到题干之后；尺寸由 `build.mjs` / `tools/drill.mjs` 从 SVG 的 `width/height` 或 `viewBox` 现算（不引依赖、不改 data），`<img>` 带 `width/height`，CSS 加 `height:auto`，消掉图片到达前的跳动。
- **验收**：`archive/ux-probe.mjs` 5/5（改前 1/4）；`build` 1526 页不变；四件套全绿。
- **留下的规矩**：①「答案在哪」只能存在于交互态，渲染出的 HTML 里不许出现答案信号；②凡是自带固有比例的图，产物里必须带 `width/height`；③`archive/q4-check.mjs` 读冻结值靠正则，`cssGroup` 加参数后它静默归零——**改函数签名后要顺手搜一遍「谁在解析它的返回值」**。
- **待办**：卷别命名统一、说明页纠错入口等拍板；双栏工作台与 `steps` 结构化解答本轮不做（见 `docs/uecmath-UX改版执行方案.md` §2）。

---

## 2026-12-21 · 图注判定改按语言槽，并加 CI 闸门（第二次修同一处）

- **类型**：改进 + 修复。PR [#15](https://github.com/geewengtan-dotcom/uecmath/pull/15) → `456c4183`，已上线。
- **起因**：审阅提了三点，都成立——①189 条图注只核了 136 个单题页，差 53 条说不清；②上一版 `captionZh || caption` 是**按键名存在性猜**，新卷子换个写法就再错；③只改读法没堵源头。
- **①的答案**：189 条 = **136 个唯一题**，多出的 53 条是同一题在组卷池里按多个主题桶重复收录（`2023-yukchoi-p2yi4-q10` 出现 4 次，类似 28 组）。不存在「只在池里、没单题页」的图注，136 页核完等于全部覆盖。之前把「池 1,645 条 − 页 1,401 个」当缺口，是同一个错：把重复索引当成了缺页。
- **②的做法**：新增 `tools/figcap.mjs` 作唯一口径——中文槽必须含 CJK、英文槽必须不含 CJK，键名白名单 `src/alt/caption/captionZh/captionEn`。`build.mjs` 两处、`drill.js` 一处共用一个判定，第三套写法不会再静默显示错语言。
- **③的做法**：新增 `tools/check-figcap.mjs`，三类违规直接 exit 1（中文槽非中文 / 英文槽为空或含中文 / 未知键），接进 `verify.yml`，三件套变四件套。自测三种坏样例都被拦下。`audit.mjs` 增报告段 F。
- **验收**：单题页 136/136（配平 span 解析取两槽，中文槽含中文、英文槽不含）；组卷页 17 批 92 个 `figcaption` 节点，ZH 0 违规、EN 槽 0 中文；`audit` A–F 全 0；CSS 四组字节未变。`VER 20261221h`。
- **根因（同一天第二次）**：**修症状不算修完，得让下一次同类错误自己变红。** 上一版只把 30 条改成能显示中文，判定仍依赖「哪个键先出现」——这等于把正确性寄托在录入者的写法上。这次把「槽里是不是中文」写成可执行断言，并放进 PR 必过。

---
## 2026-12-21 · 图注读错字段：ZH 页面显示英文（修复 + 一条口径更正）

- **类型**：修复。PR [#14](https://github.com/geewengtan-dotcom/uecmath/pull/14) → `cefb2c5a`，已上线。
- **事实**：配额里写着「211 道题缺英文题干（12.8%）」，核账后不成立——那 211 条的 `zh` 与 `en` **都是空的**，是没有引导句、内容全在 `parts` 里纯子题题，`parts` 的 584 段中英齐全。按 `zh 有 && en 空` 数：题干 0、选项 0、子题 0、提示 0、解答行 0、另解 0。真正的缺陷是图注：数据里 159 条用 `caption`(中)+`captionEn`(英)，30 条用 `captionZh`(中)+`caption`(英)，代码只读前者，于是这 30 条在 **ZH 视图显示 `Figure 1: the circle through…`**。已在 `build.mjs` 两处与 `drill.js` 一处改成容错读，`VER 20261221g`；136 个含图注的单题页源码逐个核，zh 槽含中文 + en 槽存在 136/136。
- **根因**：两件事同一个毛病——**拿「某个字段为空」当结论，没先看这个字段是不是本来就该为空**。题干为空是结构（纯 parts 题），`en` 为空是它的影子；图注则是同一份数据换过键名，代码照着一个样例写死。
- **怎么定位到的**：按用户要求导出 211 清单看分布，导出时顺手把 `q.zh` 一起打印，发现同一批题 `zh` 也是空的；再按字段做普查（`zh 有 && en 空`）得到全 0。继续查图注时把 189 条按「caption 是否含中文 / 有无 captionEn / 有无 captionZh」四类打表，才看见两套约定（159 : 30）。运行时证据是单题页 `lang=zh-CN` 里 `figcap` 直接以 `Figure 1:` 开头。
- **留下的规矩**：`AGENTS.md` §4 第 27 条改写（判据 `zh 有 && en 空`，并保留内容区白名单），新增第 30 条（图注两套键名要容错读；新字段先跑真实数据的键名分布）、第 31 条（`LANGJS` 前移是「已知、有意不做」，别当 bug 顺手修）。清单留在 `docs/uecmath-EN收尾核账.md` 与 `docs/uecmath-图注30条清单.csv`。
- **更正**：本日志 2026-12-21 那条「全站默认语言改为华文」与 B 方案 §10.3 里提到「211 题缺英文题干是已知内容项」，口径作废，以上面这段为准。

---
## 2026-12-21 · 组卷页动态串双语化，并修掉空态按钮的错文案

- **类型**：改进 + 修复。PR [#13](https://github.com/geewengtan-dotcom/uecmath/pull/13) → `a06c035f`，已上线。
- **事实**：`assets/drill.js` 里约 30 条由脚本拼出来的中文串改成按语言取值（章节计数、题量、另解、三种判分行、题卡徽标、提示/参考解、三种卷头、成绩条、计时四态、空态、两处报错）。工具函数两个：`T(zh,en)` 产出 `<span data-lang>` 双片段、`t(zh,en)` 按当前语言返回纯文本。`applyLang()` 末尾新增 `applyLangTexts()` 重算 `textContent` 与 `title`/`alt` 类文案。同时发现并修掉一处既有错误：无题时 `renderSheet()` 会把交卷按钮写成「交卷对答案」，与静态模板的「交卷并批改」不一致——**改前线上空态就是这个错的**。EN 下另有 `MIXED SET MIXED` 的重复小标，用 `body[data-lang="en"] .ph-l > span{display:none}` 收掉。`VER` 升 `20261221f`。
- **根因**：界面串有两条出路——`innerHTML` 路径可以塞 `data-lang` 双片段让 CSS 切换；`textContent` 和属性只能在赋值那一刻定语言，所以切语言后必须重算一次，否则留在旧语言。空态那条是另一回事：`renderAll()` 启动即调 `renderSheet()`，`mcTotal=0` 让它落到「未作答」分支，静态模板根本轮不到显示。
- **怎么定位到的**：先在本地跑可见文本节点扫描（EN 断言 chrome 层无 `\u4e00-\u9fff`，ZH 反向断言无英文 UI 串），再跑 320/375/1280 三档 `scrollWidth==innerWidth`。空态那条是扫描时读到「Hand in & check」才发现的，第一次还被自己的探针坑了两次：`#nGroup b` 用 `textContent` 会把两种语言的 span 一起读出来（要用 `innerText`），隐藏的 `<p class="empty">` 用 `innerText` 又会回落成 `textContent`（要按 `offsetParent` 过滤）。
- **留下的规矩**：`AGENTS.md` §4 第 28 条（界面串分两套写 + 双向扫描 + 先点开面板再量）、第 29 条（`#btnSubmit` 空态文案由脚本写，静态模板不算数）。另记一条 CSS 教训：`body[data-lang="en"] .ph-l span` 会把 `<b>` 里的双语片段一起隐藏，写这类隐藏规则必须用 `>` 定位直接子元素。

---

## 2026-12-21 · 组卷页静态模板改双语（EN 下配置条与答题卡不再中文）

- **类型**：改进。PR [#12](https://github.com/geewengtan-dotcom/uecmath/pull/12) → `b72afcc0`，已上线。
- **事实**：`tools/drill.mjs` 13 处模板、24 条串改成 `data-lang` 双片段（配置条的章节/卷别/题量/难度/限时/抽题开始、各组按钮、章节面板三键、答题卡已答/存疑/未答/交卷/再来一组/说明句）；`applyLang()` 补 `document.title`；`drill.css` 修章节面板头在 320px 的挤压（EN 文案更长，会把「选择章节」压成一字一行，中文本来也被压成「选择章/节」）。`VER` 升 `20261221e`。
- **根因**：A 阶段只修了顶栏语言按钮，配置条与答题卡是静态写死的中文，切到 EN 后仍整片中文——「顶栏英文、面板中文」的半吊子状态。
- **怎么定位到的**：把 `drill.mjs` 模板按行清点，逐条标出硬写中文的位置；再在 320/375/1280 三档 EN 截图里看换行，发现面板头被压碎。
- **留下的规矩**：静态模板里的可换文案一律写成 `<span data-lang="zh">…</span><span data-lang="en">…</span>`，别指望脚本兜；英文文案比中文长，改完必须回到 320px 看换行。
## 2026-12-21 · 全站默认语言改为华文（改进 + 一处误判）

- **类型**：改进。PR [#11](https://github.com/geewengtan-dotcom/uecmath/pull/11) → `ae2c5590`，已上线。
- **事实**：`build.mjs` 的 **10 个模板**静态标记由 `<html lang="en">` + `<body data-lang="en">` 改成 `zh-CN` / `zh`，`LANGJS` 兜底 `"en"` → `"zh"`；`tools/drill.mjs` 的 `lang` 统一 `zh-CN`、`VER` 升 `20261221c`；`drill.js` 恢复分支改成 `pickLang`（`?lang` > 存档 > 默认 `zh`），`aria-pressed` 跟随 `pick`。本地、PR 预览、生产三处 11 个地址逐个查 `view-source`：全部 `lang="zh-CN"` + `body data-lang="zh"`；`1526/1526` 页如此，`en` 两种标记各 0；四组 `base.*.css` 字节未变；`audit` A–E 五项 0；`sitemap` 1,526 条。
- **根因**：首屏可见语言由静态 `body[data-lang]` + CSS（`body[data-lang="zh"] [data-lang="en"]{display:none}`）决定，比页尾 `LANGJS` 早一个渲染周期。只改脚本兜底，会让多数访客每次刷新先看到英文再跳中文。
- **怎么定位到的**：① 评审指出「9 个模板静态是英文」后逐处检索，实际 **10 处**（首页、试卷、关于、章节索引、综合、笔记索引、笔记题页、章节详情、练习、错题）；② 顺带发现组卷页静态本来就是 `zh`，全站与组卷页默认值并存，这才是早前文档「全站首屏是中文」那句话自相矛盾的来源；③ 闪动不靠感觉，用 `Page.addScriptToEvaluateOnNewDocument` 注入逐帧采样器数 `body[data-lang]` 的帧——满速 **0 帧**，慢 3G（400ms RTT / 1.5Mbps）**12 帧 ≈ 0.2 秒**；④ `_headers` 确认 HTML 不设缓存，只有 `/assets/*`、`/notes/*`、`/notes2x/*` 7 天，所以合并后不会有旧英文静态页残留。
- **留下的规矩**：`AGENTS.md` §4 第 26 条（静态标记、`LANGJS` 兜底、组卷页 `pickLang` 必须同一次改完；`<html lang>` 用 `zh-CN`；`og:locale`/`hreflang` 为 0，`<html lang>` 是唯一对外语言信号）。
- **更正**：两次误判——「PR-0 只是一行」错（实际 3 文件、10+10 处静态标记）；「有 en 存档的访客会闪一秒」错（满速 0 帧，慢 3G 约 0.2 秒）。
## 2026-12-21 · 320px 题卡被宽公式撑破（重大修复）

- **类型**：重大修复。PR [#10](https://github.com/geewengtan-dotcom/uecmath/pull/10) → `455a5128`，已上线。
- **事实**：320px 抽到含 125 字符显示式的题时，题卡连同整列被撑到 **456px**，右侧被裁。修后同题实测 320 **456 → 272**、375 **456 → 327**、1280 **784 不变**；`.katex-display` 在 320/375 变成可横向滑动（414 / 230、414 / 285）。本地、PR 预览、生产三处数字逐项一致；`/drill.html` 引用 `drill.css?v=20261221b`；四组 `base.*.css` 字节未变（35,937 / 42,617 / 42,836 / 50,680）；`tools/audit.mjs` A–E 五项 `total 0`。
- **根因**：`drill.css` 窄屏断点 `@media (max-width:960px)` 写的是 `grid-template-columns:1fr`。`1fr` 的自动最小值是 **min-content**，于是一道 414px 宽的公式把整列顶到 456。桌面断点的 `minmax(0,1fr) 320px` 本来就是对的。`.katex-display{overflow-x:auto;max-width:100%}` 早就有，但卡已经 456 宽，`max-width:100%` 就等于 456，滚动条永远不出现——**单独给公式加 overflow 是无效方向**。
- **怎么定位到的**：① 先发现随机抽题的溢出数字在 305–457 之间乱跳 → 判定不是同一个东西，不能横向比较；② 用 `Object.defineProperty` 拦 `window.__DRILL` 的赋值，按 `?pins=<qid>` 过滤，把组卷池钉成指定的题；③ 同题、三档、每次全新加载后等 2.2s 再抽题、等 2.6s 再量，取稳定态；④ 先在 DOM 里注入候选样式验证假设（272 / 327 / 784），再改文件；⑤ 改完在**新构建上**运行时把旧规则注回去（`1fr !important`），三档量回 **456 / 456 / 784**，与修前逐字相同——证明变化只来自那 2 行。
- **留下的规矩**：`AGENTS.md` §4 第 24 条（含"看卡宽不看 `doc.scrollWidth`""随机样本不可比""固定 qid 才能对比"）。
- **更正**：早前两条判断被推翻——「375px 未见溢出」是随机样本的假象（该题 375 同样 456）；「嫌疑是题卡容器缺 `min-width:0`、数学块缺横向滚动兜底」方向错了一半，真正缺的是 grid 轨道的 `minmax(0,…)`。

## 2026-12-21 · 部署报成功之后，边缘还会 404 一两分钟（判据更正）

- **类型**：结论更正 / 流程判据。
- **事实**：`455a5128` 上线时 `Workers Builds` 于 **09:47:24** 报 success；**09:48** 测到 `/`、`/drill.html`、`/data/drill.json` 全部 404，而 `/assets/drill.css` 已经 **200 且是新内容**（24,955 B，含 `minmax(0,1fr)`）；约两分钟后再测，全部 200。PR 预览部署也是同一现象。
- **根因**：未确证。可确认的是**不是构建失败**——静态资源已是新版本，只有 HTML 入口暂时 404。
- **怎么定位到的**：部署后立刻逐路径打点，并同时取静态资源与 HTML 两条；看到"资源 200 + HTML 404"这个组合才没有误判为空站。
- **留下的规矩**：`AGENTS.md` §4 第 25 条（部署后别在 60 秒内下结论，等两分钟；先看这个组合）。

## 2026-12-21 · 组卷页顶栏不随 ZH/EN 切换（改进）

- **类型**：改进。PR [#9](https://github.com/geewengtan-dotcom/uecmath/pull/9) → `d9bee88c`，已上线。
- **事实**：`drill.js` 新增 `applyLang()`，与全站 `LANGJS` 同一行写法重写 `[data-zh][data-en]` 的 `textContent`，并同步 `documentElement.lang`；顶栏 8 个节点随语言换文本。清空 `localStorage` 首次进中文 → 点 EN 全变英文（`Papers / Chapters / Drill / Notes / Mistakes / About`）→ 刷新保持 → EN 下抽题 11 节点 10 卡、异常 0 → 点 ZH 复原。320/375/1280 顶栏无溢出；`VER` 升 `20261221a`。
- **根因**：`drill.js` 只设 `body.dataset.lang` 翻 `[data-lang]` 片段，从不碰顶栏属性式文案；全站有那一行，组卷页漏了。
- **怎么定位到的**：对比 `build.mjs` 的 `LANGJS` 与 `drill.js` 的切换分支，一眼看出缺 textContent 重写。
- **留下的规矩**：`AGENTS.md` §4 第 22 条（并写明仍有两处不统一：默认 `zh` vs 全站 `en`、11 处界面串硬写中文，归 B）。
- **更正**：早前文档写过"全站内联脚本在 head 里先跑"，错。`LANGJS` 实际插在 `</body></html>` 之前（11 个模板收尾处），全站与组卷页同源都会闪一下；将来前移到 head 还要把 `document.body.dataset.lang` 改成写在 `documentElement` 上，否则首屏抛错。

## 2026-12-21 · README 与工作流文档还在讲旧链路（改进）

- **类型**：改进。PR [#8](https://github.com/geewengtan-dotcom/uecmath/pull/8) → `dcaa14ba`，已合并。
- **事实**：README 当时仍写"打开 `index.html` 即可看""`node build.mjs` 后 push"，而产物早已出库。改写为：生成物不入库 / 源码清单 / `node build.mjs && node tools\drill.mjs` / 分支→PR→`build-and-verify`→合并 / Cloudflare 现场构建约 75 秒。本机 `docs/uecmath-工作流.md` 同样整篇重写（原文写着"Cloudflare 没有构建步骤""不引入 `_redirects`""直推 main"，三处全错）。
- **根因**：流程改了，文档没跟着改；文档是下一个人（或下一个 agent）的入口。
- **怎么定位到的**：出库上线后按"还有没完成的吗"回头逐份文档读，拿代码与面板实际行为对。
- **留下的规矩**：`AGENTS.md` §2（源与产物：哪些在仓库、哪些现场生成）。

## 2026-12-20 · 构建产物出库，改为 Cloudflare 现场构建（重大流程变更）

- **类型**：重大流程变更。PR [#7](https://github.com/geewengtan-dotcom/uecmath/pull/7) → `f9b30f38`，已上线。
- **事实**：仓库不再存 1,526 个生成页；Cloudflare 的 Production 与 Previews Base 两处 Build command 都设为 `node build.mjs && node tools/drill.mjs`，Node 22.23.2；一次构建+部署约 75 秒；产物字节与冻结值一致（四组 CSS hash 未变）。回滚必须**同时** revert 提交并清空 Build command。
- **根因**：产物入库带来大量噪声提交与冲突；现场构建能把"源码 → 站点"这条链在预览上真实跑一遍。
- **怎么定位到的**：先确认 `html_handling` 四档里没有"`.html` 直出且 `/` 正常"的组合，才决定用 `_redirects` 200 反代 + `html_handling:"none"`。
- **留下的规矩**：`AGENTS.md` §2、§4 第 23 条（回滚要成对，否则会部署出空站）。
