# 课题② 互评标签对照（不发给评审）

| 评审包 | 评审者 | 方案标签 → 作者 |
|---|---|---|
| packet_for_GPT.md | GPT 6.2 Astra Max | P = Gemini，Q = Claude |
| packet_for_Gemini.md | Gemini 4 Carbon High | X = Claude，Y = GPT |
| packet_for_Claude.md | Claude Opus 5.5 | M = GPT，N = Gemini |

## 原始方案与哈希
- Claude：`../claude_proposal.md`，SHA-256 `bcd8c638830201b415434ac4f3ee5ca90830b3cdc5d8545120782f741e93ff89`
- GPT：`../proposals/gpt_proposal.pdf`（原上传名"Kac环的宏观等价结构_研究提案.pdf"，ReportLab 生成，内嵌 kac_equivalence.py），SHA-256 `9ec30361bbbad80387ad5aa79372424400a13877ac1b3ae1f90f41f6f9aad83a`
- Gemini：`../proposals/gemini_proposal.pdf`（原上传名"kac_ring_equivalence_proposals.pdf"，LaTeX/MiKTeX 编译），SHA-256 `2f83dca17c0bd832cf159bc4a93d028ea215a62067071841e0b0cab173265583`

## 作者归属依据（潘已于 2026-12-03 确认）
两份 PDF 上传时没有标注作者。归属依据是 PDF 元数据：ReportLab 加内嵌 Python 脚本，是 ChatGPT 沙盒的典型产物；MiKTeX 是在本地编译 LaTeX 源码。潘已确认 kac_ring_equivalence_proposals.pdf 为 Gemini 所作，与判断一致。

## 已知偏差
三份评审包中所有方案的统一格式摘要均由 Claude 整理，其中也包括 Claude 自己的方案，存在利益冲突。为此做了以下约束：只统一记号、去掉措辞风格，不增删断言；各方案的风险栏原样保留；Claude 方案的已完成数值也按原文列出，不做额外强调。如需更严格的匿名，可以把原始 PDF 或 md 直接发给评审，但风格痕迹会暴露作者。
