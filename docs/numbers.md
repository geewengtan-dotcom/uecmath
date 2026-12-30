# 站上几个「题数」各指什么

| 数字 | 含义 | 来源 |
|---|---|---|
| 1401 | 试卷页里的独立题数（`q/*.html`、sitemap 里的 q 页） | `build.mjs` 构建输出 `questions` |
| 1645 | 按章节拆开的考题条数。跨章大题按子题拆到各章，所以比 1401 多 | `data/chapters` 各章 manifest 的 `n` 之和 |
| 1323 | 已排版的笔记题（有题干文字） | `data/notes-typed.json`；`archive/verify-buckets.mjs` 校验页面卡数等于它 |
| 299 | 还没排版、只有切图的笔记题（`notes/q/`） | `data/notes-q.json` 里不在 typed 中的项 |
| 1909 | 需要在 `data/sections.json` 里归类的条目 = 586 条没有可用小节标签的考题 + 1323 道笔记题 | `data/sections.json` 的 `items` |
| 522 / 761 / 28 / 138 | 手写原稿页数 / 合订本里展示的页次（跨节的页在每个涉及的小节里各出现一次）/ 合订本份数（每章一份）/ 小节段数 | `data/notes.json`、`chapters/binder-*.html`（旧的 `book-*.html` 现在只是跳转页，不进 sitemap） |

练习页顶部进度条的分母 = 当前所选小节的**考题**数；小节 chip 上的数字是 `考题 +笔记题`（鼠标悬停有说明）。笔记题不计入「已做」。
