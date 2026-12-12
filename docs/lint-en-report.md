# uecmath 英文 lint 报告

- 生成时间：2026-12-12 02:35
- 扫描范围：48 份 questions-*.json（48 份卷）
- 命中总数：**177**（其中 high 1）
- 明细：`docs/lint-en.csv`

> 读法：英文分三类 —— **A 原卷英文**（题干、选项，须逐字保留，命中了要回原卷确认）、**B 站内翻译**（原卷中文题的英文，要审译文）、**C 站内撰写**（提示、参考解、另解、疑点说明，重点润色）。lint 只报位置，不判断该不该改。

## 按规则

| 规则 | 说明 | 条数 | high |
|---|---|---|---|
| R1-spelling | 美式拼写残留 | 1 | 1 |
| R2-cjk | 英文字段里混入中文/全角 | 2 | 0 |
| R6-term | 术语写法不一致 | 154 | 0 |
| R4-figure | 图号写法 Fig. / Figure | 5 | 0 |
| R4-unit | 单位写法混用 | 11 | 0 |
| R3-spacing | 空格与标点间距 | 1 | 0 |
| R5-ending | 提示/解答结尾标点 | 3 | 0 |

## 需要先处理的 high

- `2025-kuen-cheng-pre` 6 · part3.en · Factorize → factorise —— Factorize m completely.

## 按卷

| 卷 | 条数 | high |
|---|---|---|
| 2024-hinhua-II | 16 | 0 |
| 2023-peimin | 9 | 0 |
| 2024-chungkwo | 9 | 0 |
| 2024-peihua-II | 9 | 0 |
| 2026-pinhua-II | 9 | 0 |
| 2023-keat-hwa | 8 | 0 |
| 2025-jitsin-II | 8 | 0 |
| 2023-jitsin | 7 | 0 |
| 2026-tsunjin-II | 7 | 0 |
| 2024-hinhua-II-pre | 6 | 0 |
| 2024-tsunjin-pre | 6 | 0 |
| 2023-jitsin-pre | 5 | 0 |
| 2024-tshung-tsin-I-pre | 5 | 0 |
| 2024-tsunjin-I-pre | 5 | 0 |
| 2026-jitsin-I | 5 | 0 |
| 2026-payfong-II | 5 | 0 |
| 2026-peimin | 5 | 0 |
| 2024-pei-chun-II | 4 | 0 |
| 2024-peiyuan | 4 | 0 |
| 2024-tshung-tsin-II | 4 | 0 |
| 2025-jitsin-I | 4 | 0 |
| 2026-hinhua-II | 4 | 0 |
| 2024-peihua-I | 3 | 0 |
| 2025-chung-hwa-klang | 3 | 0 |
| 2025-jitsin | 3 | 0 |
| 2026-chungkwo-I | 3 | 0 |
| 2026-foonyew-kulai-II | 2 | 0 |
| 2026-peihua | 2 | 0 |
| 2026-sinmin | 2 | 0 |
| 2026-tsunjin-I | 2 | 0 |
| 2026-wongngiesiong-II | 2 | 0 |
| 2023-chungkwo | 1 | 0 |
| 2023-tsunjin-I | 1 | 0 |
| 2023-tsunjin-II | 1 | 0 |
| 2024-jitsin | 1 | 0 |
| 2024-pinhua-I | 1 | 0 |
| 2024-pinhua-II | 1 | 0 |
| 2025-chung-hwa-pre | 1 | 0 |
| 2025-kuen-cheng-pre | 1 | 1 |
| 2026-payfong | 1 | 0 |
| 2026-tsunjin | 1 | 0 |
| 2026-wongngiesiong-I | 1 | 0 |
