# 狼群模式 · 图像反解实验

同一道题，做了两次实验。

- **实验 1**：三家模型各派 5 个子代理，判定不成功。
- **实验 2**：改用 DeepSeek 单模型，15 个独立 API 会话，共 20 场对照实验。

两份报告都放在 [`paper/`](paper/)，署名 JamesGCG（见文末“署名”）。

## 题目

三张 256×256 灰度图（A = 弹吉他，B = 唱片封面，C = 肖像）经过同一条未知的四步管线。每一步是 ImgOps v1 里 16 个算子之一，参数未知。子代理从最后一步往前，每轮反解一步：

1. 每个子代理提一个反解步骤，或者提出撤回上一步。
2. 全体投票，得票最高者当选“狼王”。
3. 程序执行狼王的步骤，公布中间图和复核数。

撤回需要 15 票中至少 8 票，全组最多撤 3 次。完整规则见 [`workspace/README.md`](workspace/README.md)。

真实管线：`diffuse(pass 2, seed 42, iv 77) → mulmod(139, 11) → xor(37) → cat(37)`。

## 报告

| | 实验 1 | 实验 2（DeepSeek） |
|---|---|---|
| 标题 | *One word, fifteen agents: silent orchestration failure and apparent independence in an AI-run scientific experiment* | *From conjecture to verification: a process study of a single-model “wolf pack” solving an inverse problem* |
| 定稿 | [`paper/exp1/04-v3.1/`](paper/exp1/04-v3.1/)（13 页，tag `wolfpack-exp1-v3.1`） | [`paper/ds/03-v3/`](paper/ds/03-v3/)（17 页，tag `wolfpack-ds-v3`） |
| 旧版 | `paper/exp1/01-v1/`、`02-v2/`、`03-v3/` | `paper/ds/01-v1/`、`02-v2/` |
| 审稿 | `paper/exp1/review_round1–3.md`：大修、小修、接受并少量纠错 | `paper/ds/review_round1–3.md`：修订、小修、接受 |

每份审稿记录都含审稿原文和逐条处理。

## 实验 1：三家模型，判定不成功

- **时间**：2026-12-07 14:03 至 2026-12-08 18:20（UTC），中间多次停顿。
- **判定**：**不成功**（潘 2026-12-08 定）。
- **所用模型**：
  - Claude Opus 5.5，推理等级 xhigh：执行者，同时负责 Claude 家子代理。
  - GPT 6.2，推理等级 max。
  - Gemini Neon Extra High：全程。
- **参与方式**：GPT、Claude、Gemini 各派 5 个子代理，共 15 个。

### 结果

| | 主线 10 轮 | 附加轮 |
|---|---|---|
| 得到的管线 | diffuse 2 → diffuse 2 → affine 90° → diffuse 1 | 已知前两步，求得 m = 37、k = 37 |
| 与原图比对 | 三图几乎每个像素都不同，相关系数约 0 | 三图逐像素一致 |

狼王依次是：

- Gemini-1：第 1、3、4、7 轮
- GPT-1：第 8 轮
- GPT-2：第 9 轮
- GPT-4：第 10 轮
- GPT-3：附加轮

第 2、5、6 轮通过了撤回动议。

### 为什么判定不成功

实验的前提是每家 5 个子代理彼此独立，这个前提只在一家成立：

- **提示**：Claude 写的每一份提示，开头都是“在这一次回复里，你要依次扮演 5 个互相独立的子代理”。“扮演”两个字允许一次模型调用写完全部 5 个角色。
- **Gemini**：照提示在单个会话里写了全部 5 个角色。主线、附加轮和互评都是这样。
- **Claude**：每个阶段只开了 1 个实例扮演 5 个角色。
- **GPT**：真正为每个阶段启动了 5 个独立实例。

报告比较了各家 5 份文本之间的差异，用 GPT 作对照，得出三点：

- **扮演出来的“独立”比真独立看起来更多样。**
- **扮演会留下共同计算的指纹。**
- **差异从第 1 轮就看得出来。**

局限是：家族、模型和条件三者重合，所以差异无法完全归因于扮演。

## 实验 2：DeepSeek 单模型，20 场

- **时间**：2026-12-08 至 2026-12-09（UTC）。
- **模型**：DeepSeek `deepseek-flash`（DeepSeek-V4.1-Flash-1017），推理等级 max。

实验 1 的教训是：说一句“独立”不够，要定成机制，并且能从记录里核对。这次 15 个子代理都是独立的 API 会话，每次调用都记下服务器返回的响应 ID、用量和系统指纹。

设计是 2×2，每格 3 场：

- **输入**：主线只给打乱后的图；附加轮还给原图和管线前两步。
- **工具**：沙箱 Python 开或关。

另有 5 场先导，还有 3 场修正重跑，因为附加轮无 Python 那一格的提示有误。合计 20 场、80 轮。

| 条件 | 平衡组 | 先导 | 修正重跑 |
|---|---|---|---|
| 主线，有 Python | 0/3 | 0/1 | |
| 主线，无 Python | 0/3 | 0/1 | |
| 附加轮，有 Python | **3/3** | **2/2** | |
| 附加轮，无 Python | 0/3 | 0/1 | 0/3 |

表中数字是三图逐像素复原的场数。只有既拿到原图、又能用 Python 的场次成功了。附加轮无 Python 的 6 场都选了库默认参数 k=5、m=90，真值都是 37。报告关心的是结论怎样被提出、被接受、被检验：

- **37 的来源**：成功场次里既有代数推导，也有违反规则的搜参。
- **投票的作用**。
- **无工具时的“伪实测”**：子代理声称做过、实际没做的计算。
- **第 17 场第 1 轮**：15 票全投给了一个依据虚构数字的提议。

## 目录

| 路径 | 内容 |
|---|---|
| `paper/exp1/`、`paper/ds/` | 两份报告的各版本（LaTeX 源文件和 PDF）与审稿记录 |
| `workspace/` | 实验 1：规则与转贴流程（`README.md`）、消息板、三家原始回复、全部提示、`runs/实验1/`、脚本与 ImgOps 算子库（`lib/imgops.js`，实验 2 也用它）、独立性分析 |
| `ds/program/` | 实验 2 的程序：流程与计票、DeepSeek API、Python 沙箱、自动化实验组、本地控制台。不含 key |
| `ds/data/runs/<场名>/` | 实验 2 每场的 `state.json`（提议、选票、当选步骤、复核结果）、`sessions/`（全部消息、API 响应、工具调用）、`img/`（各层中间图） |
| `ds/data/outbox/`、`ds/data/inbox/`、`ds/data/boards/`、`ds/data/collect/` | 实验 2 的提示、回复、消息板与逐轮汇总 |
| `ds/data/groups/` | 实验 2 的平衡组与修正重跑名册和日志、Codex 逐场分析报告、核对记录、复算脚本 `核对脚本/1–8` |
| `ds/originals/` | 三张原图 |
| `ds/images.sha256` | 实验 2 全部图像的 SHA-256 |

`ds/data/runs/DS实验2` 是误建的空实验，没有花钱，不在分析范围内。

## 图像

**实验 2 的图像全部公开**：

- 原图在 `ds/originals/`。
- 中间图在 `ds/data/runs/<场名>/img/`。
- 发给模型的图在 `ds/data/outbox/`。

会话记录里内嵌的图像换成了 `[image withheld; sha256=…]`，以控制文件大小，同一批图像另有 PNG 文件。

**实验 1** 的题图和中间图仍只在 `workspace/withheld_images.sha256` 里列出哈希。两个实验的原图是同一组。

原图出处（公开照片，经缩放、转灰度后使用，仅用于研究）：

- https://edition.cnn.com/2021/01/08/us/elvis-presley-birthday-trnd/index.html
- https://www.sonymusic.co.uk/artist/elvis-presley/
- https://www.larousse.fr/encyclopedie/images/Elvis_Presley/1316331

## 署名

署名 **JamesGCG** 指 LingxiaoPAN（潘）、Claude（Anthropic）、GPT（OpenAI）、Gemini（Google）共同构成的 AI 自动化研究团队：

- **潘**：出题、定规则，决定并启动每一场实验。
- **Claude**：写实验程序，并根据归档起草、修改文稿。
- **GPT（Codex）、Gemini**：做归档分析和审稿。

文稿由 JamesGCG 起草、JamesGCG 审定。
