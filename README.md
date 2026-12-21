# uecmath

UEC 高级数学历年试题库。纯静态站，零框架，零运行时依赖；公式在构建时渲染成静态 HTML。

## 目录

生成的文件**不入库**（在 `.gitignore` 里），由 CI 与 Cloudflare 构建时写出：

```
index.html  about.html  mistakes.html  drill.html        构建生成
papers/<slug>.html  chapters/*.html  q/*.html            构建生成
api/<ch>/b*.json  sitemap.xml  robots.txt                构建生成
assets/base.*.css  assets/q-index.json  assets/search-index.json   构建生成
data/drill.js  data/drill.json  data/review.csv          构建生成
```

仓库里只有源码：

```
assets/papers/<slug>/   扫描页 webp（130 dpi, q72）与裁切出的题图
assets/katex/           KaTeX 样式与字体
assets/ux.js  assets/drill.js  assets/drill.css  手写前端
data/papers.json        试卷元数据（由 tools/scan.py 生成，勿手改）
data/questions-*.json   题目数据（人工维护）
tools/scan.py           PDF → webp + papers.json
tools/drill.mjs         组卷页生成器（写 drill.html 与 data/drill.*）
tools/head-hints.mjs    head 补丁的单一来源（build 与 drill 共用）
build.mjs               JSON → HTML
wrangler.jsonc          Cloudflare 配置（assets 目录 ".".html 原样返回.空 previews）
.assetsignore           哪些目录不进静态资源（工具链、依赖、源料）
_headers  _redirects    缓存头与目录索引反代
```

## 流程

```powershell
python tools\scan.py         # 扫描 uec-pdf，渲染页面，更新 papers.json（改试卷时才用）
node build.mjs               # 生成站点 + review.csv
node tools\drill.mjs         # 生成组卷页
node archive\serve.mjs 8767  # 本地预览，打开 http://localhost:8767（archive/ 只在本机，不入公开仓库）
```

改题目只改 `data/questions-*.json`，然后重跑 `node build.mjs && node tools\drill.mjs`。

**发布**：产物不提交。建分支 → 开 PR → `build-and-verify` 绿 → 合并，Cloudflare 用 main 的源码现场跑 `node build.mjs && node tools/drill.mjs` 再部署（约 75 秒）。`main` 有分支保护，不能直推。PR 的预览构建会给出预览地址，合并前用它核对。


## 题目数据格式

```json
{
  "paper": "2026-payfong",
  "section": "试卷一 · 选择题",
  "questions": [
    {
      "no": 1, "page": 1,
      "topic": "log-fn", "topicZh": "对数函数", "topicEn": "Logarithmic function",
      "en": "Find the domain of $f(x)=...$.",     // 原文，$...$ 内是 LaTeX
      "zh": "求函数 $f(x)=...$ 的定义域。",        // 译文
      "options": ["$...$", "$...$", "$...$", "$...$"],
      "answer": 0,                                // 0-3；null = 存疑
      "status": "checked",                        // checked | needs-review
      "studentMark": 0,                            // 原卷学生标记，仅参考
      "issue": "存在分歧时写清楚原因",
      "hint": "只给方向的提示，$...$ 内可写 LaTeX",  // 可选，页面折叠显示
      "alt": { "title": "另解的一句话标题", "body": "不按常规走的解法" },  // 可选
      "figure": { "src": "fig-q2-1.webp", "alt": "图说给读屏用", "caption": "Fig. 1 · 原卷 p.4" }  // 可选，图形折叠展开
    }
  ]
}
```

**文件命名约定**：原卷若同时含两份试卷，文件名统一写「试卷一和试卷二」，不用 `+`。`scan.py` 里的 `pretty()` 会在写入 `papers.json` 时自动把「试卷一+二」替换成「试卷一和试卷二」，所以源文件保持旧名也不会显示错。

**图形处理**：有图的题（几何体、坐标系、统计图）不从扫描页截图了事，而是用 `tools/crop-figs.py` 按页面比例从 PDF 原页以 320 dpi 重新裁切，存成 `assets/papers/<slug>/fig-*.webp`，再在题卡里以折叠块呈现，点开才显示。

- 选项里的「或」用 `@@` 占位，构建时替换成可切换语言的中英连接词，不要写死。
- `answer: null` + `issue` 是允许的状态，宁可标存疑也不猜。
- `hint` 只写「该想什么」（用哪个定理、要不要代特值），**不写答案**；默认折叠，读者卡住才展开。
- `alt` 是「另解」：能用更少步骤、或者反着来的路子（代特值筛选项、求导反推积分、只看不等式端点）。写不出来就不写，不要凑。
- `tools/enrich.mjs` 是当初一次性灌入这批提示/另解的脚本，内容已经落在 JSON 里；日常直接在 JSON 里改，不要重复跑它，否则会覆盖手改。

## 校对约定

1. 原卷笔迹来自学生，不能当答案。
2. 每题由录入者重算，`status: checked` 只表示「算过」，仍需第二人复核。
3. 拿不准的标 `needs-review` 并在 `issue` 写清冲突点。
4. 校对结果直接改 json，或改 `data/review.csv` 后回填。

## 版权

试卷版权属各独中，本站仅作索引与学习用途，不售卖；收到校方要求即下架。