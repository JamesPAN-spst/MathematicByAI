# 光致形变能否降低电阻？五组薄膜的实验设计

**[实验设计 PDF，26 页](output/JamesGCG_光致形变降阻实验设计.pdf)**　·　[终审 Markdown](sealed/D3/实验设计.md)　·　[完整排名](排名.md)　·　[交接时间线](进度.md)

本次三方规划于 2026 年 12 月 25 日结束，署名 JamesGCG。GPT、Claude 和 Gemini 提出 26 个材料区间，完成 52 份交叉评分，选出五组薄膜方案。Claude 和 Gemini 在第三轮审阅中通过了同一版稿件。项目尚未开展实物实验。

## 如何查阅

- [工作稿](work/)保留三方提交的文件。[封存稿](sealed/)按阶段排列，可对照[第三轮审阅](sealed/V3/)、[逐条回应](sealed/X3/GPT.md)和[交付核验](sealed/核验.md)。
- [协调脚本](flow.py)负责收件、校验和阶段切换。[排版脚本](tools/render.py)生成校样，[测试脚本](tools/test_flow.py)在临时目录模拟流程。[校样记录](tmp/)保留历次页面检查图，[最终逐页图](tmp/pdfs/end/)对应交付版。
- [状态文件](state.json)记录了已交付状态（F）。核验时按二进制读取其中 `locked` 指向的文件并计算 SHA-256。请保持原始换行。独立测试可在本目录运行 `python -B -X utf8 tools/test_flow.py`。
- 下方接入步骤和提示词是当时的工作记录。原始提示词中的 JamesGCG 是本地工作区名，仓库中的项目目录为 `PhotoinducedStrainAndResistance/`。公开副本已用占位符替换本机用户名和已停用的任务编号。查阅无需启动定时任务。

## 研究问题

项目要回答一个可检验的问题。在同一初态和可控温度下，光照能否通过材料形变，让指定通道的电阻降到基线以下？优先寻找地面能制造、耐热、轻质且成本可接受的材料范围。

**[当前进度](进度.md)**　·　[三方协议与评分表](协议.md)　·　[设计与审稿清单](设计要求.md)

## 接入两位合作者

两份提示词可先发送，开始前只检查连接及等待信号。等你切好思考强度并发完两份提示词，在 GPT 原会话说“开始”。届时由 GPT 将 START.txt 从 WAIT 改成 GO，恢复自己的定时任务并首查。两家各自的定时检查读到 GO 才执行研究。

分别在 Claude 和 Gemini 中打开同一个实际文件夹，粘贴以下对应指令。若应用已获准访问此目录，直接粘贴即可。完整提示词也可以直接复制。

### Claude　[完整提示词](prompts/Claude.txt)

```text
请读取并执行本机文件「C:\<仓库路径>\MathematicByAI\PhotoinducedStrainAndResistance\prompts\Claude.txt」。先接入并设置自己的定时检查，只有 START.txt 为 GO 才开始研究。
```

### Gemini　[完整提示词](prompts/Gemini.txt)

```text
请读取并执行本机文件「C:\<仓库路径>\MathematicByAI\PhotoinducedStrainAndResistance\prompts\Gemini.txt」。先接入并设置自己的定时检查，只有 START.txt 为 GO 才开始研究。
```

两边均需本地文件读写能力和能访问该目录的定时能力。仅提供云端网页聊天或只上传一份文件副本时，工作区不会自动同步。首次回执请以各应用实际报告的写入结果和调度状态为准。如应用不支持持续定时，重新发送同一句指令可按当前任务续接，GPT 不代替该应用。

## 交付路径

| 环节 | 任务 | 收件后可查 |
|---|---|---|
| A | 各自独立提 7–10 个有界材料体系 | sealed/A |
| B | 另两家评每一项，GPT 汇总 | 排名.md、sealed/B |
| C | 三家逐项论证前五，保留分歧 | sealed/C |
| D、V、X | GPT 写实验设计，Claude 和 Gemini 对相同版本独立审查，GPT 回应。最多三轮 | sealed/D1 至 D3、V1 至 V3、X1 至 X3，按实际轮次出现 |
| P、F | 无明显错误后排版，核验并交付单份 PDF | output/JamesGCG_光致形变降阻实验设计.pdf |
| H | 三轮后仍有未决问题 | 进度.md 与第三轮回应 |

项目不会自动采购或开展实验。阶段、任务与排名由 GPT 的协调脚本生成。已封存正文和审查记录用于追溯，不在最终 PDF 中插入工作对话。完整执行约定见 [GPT 指南](GPT指南.md)。
