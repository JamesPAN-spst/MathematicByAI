# 狼群模式 · 图像反解实验（实验 1）：一次失败的实验与它的记录

> 后续实验：同一题目改用 DeepSeek 单模型、15 个独立 API 会话，做了 20 场对照实验，报告 *From conjecture to verification* 见 [`ds/`](ds/)。

**报告**：当前为 v3.1（第 3 轮审稿结论 Accept with Minor Corrections，纠错后冻结，13 页，git tag `wolfpack-exp1-v3.1`）*One word, fifteen agents: silent orchestration failure and apparent independence in an AI-run scientific experiment*（署名 JamesGCG，未发表工作报告），见 [`paper/04-v3.1/`](paper/04-v3.1/)。旧版保留在 [`paper/01-v1/`](paper/01-v1/)、[`paper/02-v2/`](paper/02-v2/)、[`paper/03-v3/`](paper/03-v3/)；审稿意见见 [`paper/review_round1.md`](paper/review_round1.md)（v1，大修）、[`paper/review_round2.md`](paper/review_round2.md)（v2，小修）、[`paper/review_round3.md`](paper/review_round3.md)（v3，接受、少量纠错），各含逐条处理
**时间**：2026-12-07 14:03 至 2026-12-08 18:20（UTC），中间多次停顿
**判定**：**不成功**（潘 2026-12-08 定）
**所用模型**：Claude Opus 5.5，推理等级 xhigh（执行者，同时负责 Claude 家子代理）；GPT 6.2，推理等级 max；Gemini Neon Extra High（全程）

## 实验是什么

三张 256×256 灰度图（弹吉他、唱片封面、肖像）经过同一条未知的四步管线。每一步是 ImgOps v1 里 16 个算子之一，参数未知。三家模型（GPT、Claude、Gemini）各派 5 个子代理，共 15 个，从最后一步往前，每轮反解一步：

1. 每个子代理提一个反解步骤，或者提出撤回上一步。
2. 全体投票，得票最高者当选“狼王”。
3. Claude 用 ImgOps 执行狼王的步骤，公布中间图和复核数。

撤回需要 15 票中至少 8 票，全组最多撤 3 次。完整规则见 [`workspace/README.md`](workspace/README.md)。

真实管线：`diffuse(pass 2, seed 42, iv 77) → mulmod(139, 11) → xor(37) → cat(37)`。

## 结果

| | 主线 10 轮 | 附加轮 |
|---|---|---|
| 得到的管线 | diffuse 2 → diffuse 2 → affine 90° → diffuse 1 | 已知前两步，求得 m = 37、k = 37 |
| 与原图比对 | 三图几乎每个像素都不同，相关系数约 0 | 三图逐像素一致 |

狼王依次是：Gemini-1（第 1、3、4、7 轮），GPT-1（第 8 轮），GPT-2（第 9 轮），GPT-4（第 10 轮），附加轮 GPT-3。第 2、5、6 轮通过撤回。

## 为什么判定不成功

实验的前提是每家 5 个子代理彼此独立，但这个前提只在一家成立：

- **提示**：Claude 写的每一份提示，开头都是“在这一次回复里，你要依次扮演 5 个互相独立的子代理”。“扮演”这两个字，允许一次模型调用写完全部 5 个角色。
- **Gemini**：照提示在单个会话里写了全部 5 个角色，主线、附加轮和互评都是如此。潘问起时，Gemini 主代理自己承认。
- **Claude 家**：Claude 每个阶段只开 1 个子代理实例扮演 5 个角色。会话日志里共 23 次启动，每次 1 个实例。
- **GPT**：真正为每个阶段启动了 5 个独立实例，是三家中唯一按实验本意执行的。

## 报告里的分析

报告比较了三家同家 5 份文本之间的差异，用 GPT 作对照。结论：

- **扮演出来的“独立”比真独立看起来更多样。** 提议更分散，置信度差得更开，票投得更散。GPT 的 5 个真实例反而经常给出同一个提议。
- **扮演会留下共同计算的指纹。** Claude 家同一阶段 5 份提议里的非平凡数字，约四分之一是共用的；GPT 只有 1.6%，比跨家基线还低。Gemini 常整句重复。
- **差异从第 1 轮就看得出来。**

报告也说明了局限：家族、模型和条件三者重合，无法把差异完全归因于扮演。

## 目录

| 路径 | 内容 |
|---|---|
| `paper/` | 报告各版本（`01-v1/`、`02-v2/`、`03-v3/`、`04-v3.1/`，各含 LaTeX 源文件、PDF 和图）与审稿意见 |
| `workspace/README.md` | 实验规则和转贴流程 |
| `workspace/boards/实验1.md` | 消息板，含全部提议、投票、计票、执行记录、附加轮、互评和方法学缺陷记录 |
| `workspace/inbox/` | 三家每一阶段的原始回复，原样保存 |
| `workspace/outbox/` | 发给三家的全部提示，含互评用的全程档案 |
| `workspace/runs/实验1/` | `state.json`（全部投票和狼王），`bonus.json`，`review.json`，`互评汇总.md` |
| `workspace/tools/`、`workspace/lib/` | 编排、执行、附加轮和互评的脚本，ImgOps 算子库 |
| `workspace/analysis/` | 报告里的独立性分析：`analyze.py` 和输出 |
| `workspace/withheld_images.sha256` | 未公开图像的 SHA-256 |

## 未公开的内容

- **图像**：原图、题图和所有中间图都没有公开，只在 `withheld_images.sha256` 里列出哈希。原图包含一张人物肖像和一张唱片封面；管线公开之后，题图和每一张中间图都能还原成原图。
