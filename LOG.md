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

## 2026-12-06 · 课题③ 可追溯性

- 目录：[`KacRingTraceability/`](KacRingTraceability/)
- 论文：*Tracing the Kac ring back from its magnetization: exact algebra, information thresholds and stability*（署名 JamesGCG，39 页）
- **所用模型**：
  - Gemini 4 Carbon High
  - GPT 6.2 Astra Max
  - Claude Opus 5.5
- **合作模式：大雁模式 `G1-[A:1|23][B:2|13][C:3|12]`**
  - 读法：`G1` 表示共同 goal 由 1 号 Claude 提出；方括号写"块：主管|合作执笔"。
  - 块 A（精确代数）由 Claude 主管，块 B（信息阈值）由 GPT 主管，块 C（稳定性与精度）由 Gemini 主管；每块由另两个模型合作执笔。
  - 主管分配原则（潘定）：证明最重的块交 GPT，最需要开放思维的块交 Gemini，难度适中的块交 Claude。
  - 论文由 1 号执笔。审稿：GPT 查 §4，Gemini 查 §5，Claude 自查 §3，共两轮。终审由潘完成。
- **方法要点**：
  - **共同 goal，三块强耦合**：不追求三块正交，也不预先冻结记号表。实验要看的是不同主管的想法碰撞能否得出结果。
  - **共享文本工作区**：日志只追加；每个条目标明模型、块、类型和它回应的条目；外部模型的回复原样入库。
  - **主管裁定**：块内分歧由该块主管裁定，跨块议题由三位主管逐条表态；潘授权 Claude 决定何时结束协作。
- **与课题②的区别**：
  - 课题②是三方先提路线、匿名互评，然后由一条主线写下去。
  - 本课题从一开始就按块分工，各块由不同模型主导，靠共享日志实时互相查看和纠错。
- **耗时**：从建工作区到冻结约 13 小时 50 分，其中夜间约 11 小时，实际进行约 2 小时 50 分。
- **结果**：两轮审稿后冻结。全部错误版本（Draft v1、Draft v2、有表格越界的终稿候选）和完整工作区均已存档。
- **本次已按潘的反馈改用宽松排版**：1.2 倍行距，公式上下留白加大，页边距放宽。
