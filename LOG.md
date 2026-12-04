# 工作日志

## 合作模式的记法

合作模式写成四段，依次是：**提出者 - 结构细化 - 执笔 - 审核**。

- 每一段写担任这一角色的模型编号：**1 = Claude**，**2 = GPT**，**3 = Gemini**。
- 一段里有几个编号，表示几个模型共同担任，例如 `23` 表示 GPT 和 Gemini 都参与。
- 括号（）表示附加环节。

## 2026-12-02 · 课题① 统计阈值

- 目录：[`KacRingThreshold/`](KacRingThreshold/)
- 论文：*A Sharp Threshold for Macroscopic Memory in the Kac Ring*
- **合作模式：1-1-1-2（3）**
  - Claude 提出研究方案（研究笔记 v0.1），细化结构，执笔；
  - GPT 审稿四轮；
  - （3）是附加环节：Gemini 审的不是论文本身，而是 GPT 的审稿意见。
- 所用模型版本当时没有记录。

## 2026-12-03（至 12-04）· 课题② 等价结构

- 目录：[`KacRingEquivalence/`](KacRingEquivalence/)
- 论文：*Macroscopic equivalence of Kac rings: initial ensembles, finite windows and the minimal correlation order*
- **所用模型**：
  - Gemini 4 Carbon High
  - GPT 6.2 Astra Max
  - Claude Opus 5.5
- **合作模式：1-23-1-23**
  - 1 号 Claude 是提出者；
  - 2、3 号 GPT 和 Gemini 做结构细化；
  - 1 号 Claude 执笔；
  - 2、3 号 GPT 和 Gemini 审核。
- **方法要点**：
  - **匿名独立审查**：路线互评时，方案匿名并统一记号；论文三轮审稿时，GPT 与 Gemini 各自独立审稿。
  - **执笔 AI 提出方向，其他 AI 给出具体行文思路**：Claude 定方向并写提示词，GPT 与 Gemini 提出具体路线；论文主线采用了 GPT 的路线，并吸收了 Gemini 的部分结果。
- **与课题①的区别**：
  - 研究路线由三方合作制定；
  - Gemini 改为直接审 Claude 的论文。
- **终审**：由潘本人完成，没有再发给 GPT 和 Gemini。
- **结果**：三轮审稿后冻结为 v5-final，共 18 页。
- **下次改进**：论文行距稍微加大（潘的反馈：本篇排版偏挤）。
