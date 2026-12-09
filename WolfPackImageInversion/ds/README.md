# 狼群模式 · 图像反解实验（DeepSeek 单模型）：从猜想到验证

**报告**：*From conjecture to verification: a process study of a single-model “wolf pack” solving an inverse problem*（署名 JamesGCG，未发表工作报告，英文，17 页）。

- **定稿**：v3，见 [`paper/03-v3/`](paper/03-v3/)。经三轮审稿，第 3 轮 Gemini 与 Codex 均为接受。
- **旧版**：[`paper/01-v1/`](paper/01-v1/)、[`paper/02-v2/`](paper/02-v2/)。
- **审稿意见**：[`paper/review_round1.md`](paper/review_round1.md)（v1，修订）、[`paper/review_round2.md`](paper/review_round2.md)（v2，小修）、[`paper/review_round3.md`](paper/review_round3.md)（v3，接受）。每份都含两位审稿人的原文和逐条处理。

**时间**：2026-12-08 至 2026-12-09（UTC）

**模型**：DeepSeek `deepseek-flash`（DeepSeek-V4.1-Flash-1017），推理等级 max。

**题目**：与[实验 1](../README.md) 相同。三张 256×256 灰度图经过同一条四步管线：`diffuse(pass 2, seed 42, iv 77) → mulmod(139, 11) → xor(37) → cat(37)`。

## 和实验 1 的区别

实验 1 判为不成功，原因是“子代理彼此独立”只写进了提示，没有落实成机制。这次全部 15 个子代理都是 DeepSeek 的独立 API 会话。每次调用都记下了服务器返回的响应 ID、用量和系统指纹，这样能从记录里核对它们是否真的独立。

规则沿用狼群模式：

- 每轮每个子代理提一个反解步骤，然后全体投票。
- 得票最高的步骤由程序执行，并做回代复核。
- 撤回需要至少 8 票，全组最多撤 3 次。

## 设计与结果

2×2 设计，每格 3 场，共 12 场。两个因素：

- **输入**：主线只给打乱后的图；附加轮还给原图和管线前两步。
- **工具**：沙箱 Python 开或关。

另有 5 场先导试跑。附加轮无 Python 那一格的提示有误，修正后又重跑了 3 场。全部共 20 场、80 轮。

| 条件 | 平衡组 | 先导 | 修正重跑 |
|---|---|---|---|
| 主线，有 Python | 0/3 | 0/1 | |
| 主线，无 Python | 0/3 | 0/1 | |
| 附加轮，有 Python | **3/3** | **2/2** | |
| 附加轮，无 Python | 0/3 | 0/1 | 0/3 |

表中数字是三图逐像素复原成功的场数。只有既拿到原图又能用 Python 的场次成功了。附加轮无 Python 的 6 场（平衡组 3 场、修正重跑 3 场）全部选了库默认参数 k=5、m=90，真值都是 37。

报告关心的不只是成败，还有一个结论怎样被提出、被群体接受、被检验：

- 成功场次里 37 的来源：每场都有子代理用代数推导出隐藏参数，也都有违反规则的搜参代码。
- 投票的作用。
- 无工具时出现的“伪实测”：子代理声称做过实际没做的计算。
- 最后 15 票全投给一个依据虚构数字的提议，发生在第 17 场第 1 轮。

详见报告。

## 目录

| 路径 | 内容 |
|---|---|
| `paper/` | 报告各版（tex + pdf）与三轮审稿意见 |
| `program/` | 实验程序：`engine.py`（流程、计票、执行与复核）、`deepseek.py`（API 与计价）、`sandbox.py`（Python 沙箱）、`group.py`（自动化实验组）、`app.py` + `ui.html`（本地控制台）、`实验组.json` 与 `plan_fix.json`（平衡组与修正重跑的计划）。算子库用实验 1 的 [`workspace/lib/imgops.js`](../workspace/lib/imgops.js)。`key.txt` 不在仓库里 |
| `data/runs/<场名>/state.json` | 每场的提议、选票、计票、当选步骤、执行与复核结果 |
| `data/runs/<场名>/sessions/` | 每个会话的全部消息、API 响应（ID、用量、指纹）和工具调用（代码、输出、返回码） |
| `data/outbox/`、`data/inbox/` | 发出的提示与收到的回复 |
| `data/boards/`、`data/collect/` | 每场的消息板与逐轮汇总 |
| `data/groups/` | 平衡组与修正重跑的名册和日志、Codex 逐场分析报告（17 场初版、20 场修订版）、核对记录、复算脚本 `核对脚本/1–8` |
| `originals/` | 三张原图 |
| `images.sha256` | 全部图像的 SHA-256 |

`data/runs/DS实验2` 是误建的空实验，没有花钱，也不在分析范围内。

## 图像

图像全部公开，结果可以直接比对：

- 三张原图在 `originals/`（A = 弹吉他，B = 唱片封面，C = 肖像）。
- 每场每层的中间图在 `data/runs/<场名>/img/`。
- 发给模型的图在 `data/outbox/`。
- 全部图像的 SHA-256 列在 `images.sha256`，可以用 `sha256sum -c images.sha256` 校验。

会话记录里内嵌的图像，为了控制文件大小，换成了 `[image withheld; sha256=…]`。同一批图像都另有 PNG 文件。

原图出处（公开照片，经缩放、转灰度后使用，仅用于研究）：

- https://edition.cnn.com/2021/01/08/us/elvis-presley-birthday-trnd/index.html
- https://www.sonymusic.co.uk/artist/elvis-presley/
- https://www.larousse.fr/encyclopedie/images/Elvis_Presley/1316331

## 署名

署名 **JamesGCG** 指 LingxiaoPAN（潘）、Claude（Anthropic）、GPT（OpenAI）、Gemini（Google）共同构成的 AI 自动化研究团队。分工如下：

- **潘**：定题、定规则，决定并启动每一场实验。
- **Claude**：写实验程序，并根据归档起草、修改文稿。
- **GPT（Codex）和 Gemini**：做归档分析和审稿。

文稿由 JamesGCG 起草、JamesGCG 审定。
