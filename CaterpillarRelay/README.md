# 毛虫模式 · 三模型接力研究（历史题）

三个模型排成一列接力研究：每一棒只拿到上一棒交来的一个问题，研究完再给下一棒出一个新问题。种子问题是 1752 年英国改历，题目限定在历史（含政治、经济史）。

- **接力顺序**：Claude → GPT → Gemini 循环。第 001 棒由 Claude 出种子问题，研究棒为 002–031，共 30 个问题，每家 10 棒。
- **隔离规则**：每一棒只能读自己的交接文件和“已作答问题列表”（只有问题原文）。任何一棒都不得读前面各棒的研究文本。
- **时间**：2026-12-10 02:12 至 16:37（UTC），其中两次停顿合计约 8.8 小时。13:35 潘加入上限：最多研究 30 个问题。
- **所用模型（潘 2026-12-14 确认）**：Claude Opus 5.5；GPT 6.2 Astra Max（Codex）；Gemini 4 Neon xhigh（Antigravity）。各棒自报为 GPT-6、Gemini 4。
- **署名**：JamesGCG（见仓库根目录 `LOG.md`）。

## 目录

| 路径 | 内容 |
|---|---|
| [`workspace/协议.md`](workspace/协议.md) | 实验协议 v1（13:35 加入 30 题上限） |
| [`workspace/启动提示词.md`](workspace/启动提示词.md) | 潘贴给 GPT、Gemini 的启动提示词 |
| [`workspace/问题列表.md`](workspace/问题列表.md) | 30 个已作答问题的原文 |
| [`workspace/inbox/`](workspace/inbox/) | 交接文件：每一棒收到的问题与引出理由（002–034） |
| [`workspace/relay/`](workspace/relay/) | 每一棒的完整产出（001–034；032–034 只有“结束”） |
| [`workspace/评价/`](workspace/评价/) | 三家互评：评价说明、评分模板、匿名材料 T01–T30、三份评分原文、汇总分析 |
| [`workspace/论文/`](workspace/论文/) | 研究内容论文（GPT 执笔，v1、v2）、给 GPT 的提示词、审稿意见与修改清单 |
| [`paper/content/`](paper/content/) | 研究内容论文说明与 v2 复核记录（Gemini、Claude） |
| [`workspace/_文件修改时间_UTC.json`](workspace/_文件修改时间_UTC.json) | 原工作区各文件的最后修改时间（git 不保存时间戳，时间线据此重建） |
| [`paper/workflow/`](paper/workflow/) | 工作流研究论文（Claude 执笔）：《毛虫模式：三个模型盲接力研究的工作流分析》。`01-v1/`（13 页）、`02-v2/`（17 页）、`03-v3/`（19 页）、`04-v4/`（19 页）、`05-v4.1/`（20 页，现行版）；`review_round1/`–`review_round4/`（Gemini 三轮、GPT/Codex 四轮审稿原文，GPT 的复核脚本及逐条回应） |
| [`analysis/`](analysis/) | 论文的分析脚本与中间数据；`sh run_all.sh` 复现全部数字与图 |

## 说明

- `workspace/` 是实验工作区的原样拷贝，没有改动任何文件，包括各棒的错误与未核实的说法。
- 各棒引文的核查结果见 `workspace/评价/结果/` 三份评分（每条引文都逐条核查过）和 `workspace/评价/汇总/三家互评分析报告.md`。
- Claude 一侧有一处工具选择失误：网页抓取工具被拦后，Claude 误以为环境打不开网页，10 棒都只用了搜索摘要；实际上同一环境的云端浏览器可以打开原文。详见互评分析报告第 7 节。
- 互评的匿名编号与原棒号的对照见 `workspace/评价/汇总/编号对照.json`。
- 工作流研究论文的人工编码（主题簇、问题引出方式、连接点来源、主年份）由参与模型 Claude 单独完成，编码规则见论文第 2.4 节，编码表在 `analysis/qfeatures.py`、`analysis/dataset_figs.py`，可以复核。“问题对象来源”自 v3 起改为脚本按匹配词判定（`TARGET` 表），v4 改称“指定词命中”，只是近似指标（命中不等于前文已讨论该事件），逐题备注见论文表 7。
