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

## 2026-12-07（至 12-08）· 实验④ 狼群模式图像反解（实验 1，判定不成功）

- 目录：[`WolfPackImageInversion/`](WolfPackImageInversion/)
- 报告 v1：*One word, fifteen agents: a failed multi-model image-inversion experiment and what its records reveal about collapsed sub-agent independence*（署名 JamesGCG，10 页）
- 报告 v2（12-08，按外部审稿意见大修，结论为 Major Revision）：*One word, fifteen agents: silent orchestration failure and apparent independence in an AI-run scientific experiment*（11 页）
- 报告 v3（12-08，第 2 轮审稿结论为 Minor Revision，按意见小修，13 页，git tag `wolfpack-exp1-v3`）
- 报告 v3.1（12-08，第 3 轮审稿结论为 Accept with Minor Corrections，纠错后冻结，13 页，git tag `wolfpack-exp1-v3.1`）
- **所用模型**：
  - Claude Opus 5.5，推理等级 xhigh（执行者，同时负责 Claude 家子代理）
  - GPT 6.2，推理等级 max
  - Gemini Neon Extra High（全程，潘确认）
- **合作模式：狼群模式**
  - 题目由潘出，盲测。三家各 5 个子代理，共 15 个，每轮提议、投票，选出“狼王”，由 Claude 执行它的反解步骤。
  - Claude 只执行、计票、记录，不出题、不提议、不投票。
- **结果**：
  - 主线 10 轮得到的管线只对了第一步，复原图与原图无关（相关系数约 0）。
  - 附加轮公开原图和前两步后，15 个子代理都解出 m=37、k=37，三图逐像素复原。
- **判定不成功的原因**：
  - Claude 写的提示要求每家“在这一次回复里依次扮演 5 个互相独立的子代理”。
  - Gemini 照此在单个会话里写了全部 5 个角色。Claude 家每个阶段也只开了 1 个实例扮演 5 个。只有 GPT 真正启动了 5 个独立实例。
  - 实验依赖的“子代理彼此独立”只在三家中的一家成立。
  - 报告记录了成因，并从记录中分析三家的差异。
- **教训**：要求独立时要规定机制，不能只写一句话；每轮从日志核对实例数。
- **原图未公开**：含肖像和唱片封面，且所有中间图在公开管线后都能还原原图，因此只列 SHA-256。

## 2026-12-08（至 12-09）· 实验⑤ 狼群模式图像反解（DeepSeek 单模型，20 场）

- 目录：[`WolfPackImageInversion/`](WolfPackImageInversion/)（报告在 `paper/ds/`，程序和数据在 `ds/`）
- 报告：*From conjecture to verification: a process study of a single-model “wolf pack” solving an inverse problem*（署名 JamesGCG）
  - v1（12-09，13 页）
  - v2（12-09，按 Gemini 与 Codex 第 1 轮意见修订，16 页）
  - v3（12-09，第 2 轮 Gemini 接受、Codex 小修，修订后 17 页；第 3 轮两位均接受，定稿，git tag `wolfpack-ds-v3`）
- **受试模型**：DeepSeek `deepseek-flash`，推理等级 max，15 个独立 API 会话。
- **合作模式**：潘 - 123 - 1 - 23
  - 潘出题、定规则、决定并启动每一场实验。
  - GPT（Codex）与 Gemini 给写作建议、做逐场归档分析，并审了三轮稿。
  - Claude 写实验程序，复算全部数字并执笔。
- **结果**：2×2 平衡组（输入 × Python），只有“附加轮 + Python”复原了三图（3/3）。加上 5 场先导和 3 场修正重跑，共 20 场 80 轮，成功的 5 场全在这一格。
- **审稿中的纠错**：
  - Codex 的归档分析发现，附加轮无 Python 的提示误写了可以计算。Claude 查出程序原因并修正后，重跑了 3 场。
  - Gemini 补出了三份漏判的伪实测。
  - 修订后的归档又发现修正组里有一个错误的统计数。
- **图像公开**：原图和全部中间图都已上传，出处写在目录 README 里。会话记录里内嵌的图像换成了哈希，同一批图像另有 PNG 文件。
- **署名**：JamesGCG 指 LingxiaoPAN（潘）、Claude、GPT、Gemini 共同构成的 AI 自动化研究团队。

## 2026-12-10（至 12-14）· 实验⑥ 毛虫模式接力研究（历史题）

- 目录：[`CaterpillarRelay/`](CaterpillarRelay/)
- **设计**：三个模型按 Claude → GPT → Gemini 循环接力，每一棒只看到上一棒交来的问题（附引出理由与提醒）和只含问题原文的问题列表，不得读前棒研究文本，研究后再出下一个问题。种子问题由潘定方向（历史题），由 Claude 出题（1752 年英国改历）。上限 30 题，每家 10 棒。
- **所用模型（潘 2026-12-14 确认）**：Claude Opus 5.5；GPT 6.2 Astra Max（Codex）；Gemini 4 Neon xhigh（Antigravity）。各棒自报为 GPT-6、Gemini 4。
- **过程**：2026-12-10 02:12–16:37（UTC）。两次长间隔（含该棒研究时间）：第 002 棒约 117 分钟，据潘记述为等待审批；第 008 棒约 409 分钟，据潘记述为定时任务没有触发。其余每棒中位数约 10 分钟。
- **话题漂移**：1752 年改历 → 英国争议选举的裁决 → 秘密投票 → 美国选票版式与联合提名 → 选举人团的应急选举、产生方式与国会清点 → 失信选举人 → 候选人死亡与第二十修正案。
- **互评**：三家给全部 30 篇打分（含自评），共 6 个维度，引文逐条核查。三位评价者都把 Claude 组的研究排在最后；GPT 与 Gemini 接近，先后随汇总方式变化（去掉自评后 Gemini 略高）。差距在研究，出题三家接近。
- **已知失误**：Claude 在接力中误以为环境打不开网页，只用了搜索摘要；实际上云端浏览器可用。
- **论文**：研究内容论文由 GPT 执笔（v1 经 Claude 与外部审稿合并成 12 项修改清单，v2 于 2026-12-14 完成，Gemini 与 Claude 复核均通过；见 `paper/content/`）；工作流研究论文由 Claude 执笔：《毛虫模式：三个模型盲接力研究的工作流分析》（署名 JamesGCG），回答潘提出的四个问题：稳定性、互评解释了什么、流程是否可理解、研究焦点的偏向。v1（13 页）经第 1 轮审稿（Gemini；GPT/Codex，建议大修）后改为 v2（17 页），经第 2 轮审稿（两家均为小修）后改为 v3（19 页），经第 3 轮审稿（Gemini 接收，GPT/Codex 小修后接收）后改为 v4（19 页），第 4 轮 GPT/Codex 接收，按 3 处文字校对与确认后的模型版本改为 v4.1（20 页）。审稿原文与逐条回应在 `paper/workflow/review_round1/`–`review_round4/`。
- **主要发现（v4.1）**：可由文件核对的格式与交接规则几乎全部遵守，上限条款在之后的交接中持续出现；最大的问题在取证，Claude 组十棒均披露取证限制，流程未触发及时复核，三位评价者都给该组最低研究分（因果无法量化）；29 次交接中 15 次的引出理由与送评版本不同；链接数与资料真实性的强相关主要来自组间差异，D5 与下一棒研究分关联较弱；三家出题方式有差别（GPT 侧向收窄、Gemini 追溯上推、Claude 沿时间顺推），“开题—溯源—顺推”组合在前半段多次出现（9 组中 4 组完整），部分可能由固定顺序造成。

## 2026-12-25 · 实验⑦ 光致形变能否降低电阻

- 目录 [`PhotoinducedStrainAndResistance/`](PhotoinducedStrainAndResistance/)
- 实验设计 [《光致形变能否降低电阻？五组薄膜的实验设计》](PhotoinducedStrainAndResistance/output/JamesGCG_光致形变降阻实验设计.pdf)（署名 JamesGCG，26 页）
- **所用模型**
  - 1 号 Claude Opus 5.6，推理强度超高（潘确认）
  - 2 号 GPT 6.3 Astra（Codex），推理强度 Max（潘确认）
  - 3 号 Gemini Neon，推理强度极高（潘确认）
- **合作模式**　`123-123-2-13`（第一段指谁提出材料方案）
  - **潘出题、定规则。** 从卫星轻质材料的设想出发，先在地面检验“光照 → 形变 → 电阻下降”。优先直接光驱动，保留光热对照。拉伸、膨胀、收缩、弯曲和扭转均可入选，须记录形变方向及测量段的局部应变。
  - **三家独立提案、交叉评分，再分别论证同一批候选。** 潘规定每家只评另外两家的方案。选出前五后，每家都要分析全部五项，包括自己提出的方案。
  - **GPT 统筹并执笔，Claude 和 Gemini 独立审稿。** GPT 汇总三份分析，负责取舍、写稿、答复和排版。
- **工作区与交接**　潘把[两份提示词](PhotoinducedStrainAndResistance/prompts/)分别发给两家。确认启动后，共享目录中的 `START.txt` 从 `WAIT` 改为 `GO`。三方定时查看各自的任务文件，只在自己的 `work/` 子目录提交工作稿。GPT 的检查间隔设为 15 分钟，用 [flow.py](PhotoinducedStrainAndResistance/flow.py) 收件、校验、封存，收齐当阶段的稿件后再分派下一步任务。独立性依靠[读写约定](PhotoinducedStrainAndResistance/协议.md)，目录未做权限隔离。
- **筛选流程**
  1. **[A　独立提案](PhotoinducedStrainAndResistance/sealed/A/)**　按协议，各家须在阅读他方提案前先交 7–10 项，用配比、膜厚、层数或取向等限定可筛选的材料区间。Claude 提 9 项（C），GPT 提 8 项（P），Gemini 提 9 项（G），共 26 项。
  2. **[B　交叉评分](PhotoinducedStrainAndResistance/sealed/B/)**　编号可识别提案方，禁止自评和互看同轮评分。机理、可测性、制造、成本、轻量、耐热各占 25、20、20、15、10、10 分。Claude、GPT、Gemini 分别评了 17、18、17 项，共 52 份评分。按两位外评的总分均值排序。同分先比较两位评审给出的机理分之和，再按同样方法依次比较可测性和制造分，仍相同才按编号排序。
  3. **[C　逐项论证](PhotoinducedStrainAndResistance/sealed/C/)**　[前五](PhotoinducedStrainAndResistance/排名.md)依次为 C03（74.5）、C09（71）、P06（70）、P01（67.5）、G01（65.5）。三家分别复查机理、估算信号、提出对照和淘汰条件。每份报告覆盖五项，共 15 项分析，不再打分。C03、C09 和 G01 共用驱动膜，验证驱动的同一批数据只算一次。
- **分歧怎样影响设计**　第一名 C03 在偶氮聚酰亚胺膜背面放置 n、p 两种单晶硅条。[Claude](PhotoinducedStrainAndResistance/sealed/C/Claude.md)主张先测 p 型硅条受压时的电阻，以减少热膨胀的干扰，[Gemini](PhotoinducedStrainAndResistance/sealed/C/Gemini.md)更看重 n 型硅条受拉时的降阻。为直接回答潘最初的拉伸降阻问题，GPT 将 n 型条受拉列为主检验，p 型条受压单独报告。试制前先测裸膜背面的应变，达到检出要求再转印硅条。
- **三轮审稿与纠错**　每轮由 GPT 冻结一版 Markdown（D），Claude 和 Gemini 针对同一版各交一份审稿意见（V），注明稿件的 SHA-256，不互看本轮评语。GPT 收齐两份后逐条回应（X）。实质修改须重新送审。只有两家通过同一版且 GPT 复核无明显错误，才能排版。三轮后仍不满足条件就停止，不出 PDF。
  - **[第一轮](PhotoinducedStrainAndResistance/sealed/V1/)两家均要求修改。** 针对[初稿](PhotoinducedStrainAndResistance/sealed/D1/实验设计.md)的遮光方案 G01，Claude 指出胶层可能使硅条应变反号，Gemini 指出遮光铝层会把光反射回驱动膜。GPT [合并两方意见](PhotoinducedStrainAndResistance/sealed/X1/GPT.md)，在[第二版](PhotoinducedStrainAndResistance/sealed/D2/实验设计.md)中按胶厚和反射率重算应变，并补做热干扰、漏光和检出限分析。
  - **[第二轮](PhotoinducedStrainAndResistance/sealed/V2/)两家均通过，GPT 决定再修。** Claude 提醒核对 C09 金颗粒膜的配体。GPT [复查原文](PhotoinducedStrainAndResistance/sealed/X2/GPT.md)后发现，横向响应和长循环数据来自使用 MHA 配体的样品，拟用的 MPA 配体样品另有开裂记录。GPT 在第三版中分开标明两种样品的证据，重新送审。
  - **[第三轮](PhotoinducedStrainAndResistance/sealed/V3/)两家均通过。** GPT 在[最终回应](PhotoinducedStrainAndResistance/sealed/X3/GPT.md)中记录估算限制和书目勘误，复核确认无明显错误后，采用已审的[第三版](PhotoinducedStrainAndResistance/sealed/D3/实验设计.md)，仅调整版式，用[排版脚本](PhotoinducedStrainAndResistance/tools/render.py)生成校样，经[逐页核验](PhotoinducedStrainAndResistance/sealed/核验.md)后交付 PDF。
- **[耗时](PhotoinducedStrainAndResistance/进度.md)**　按交接记录（UTC+1），03:53 进入提案阶段，04:01 GPT 首份提案已封存，04:07 潘确认启动，05:07 确定前五，05:37 转入写稿，07:32 交付。从确认启动到交付约 3 小时 25 分，含等待收件的时间。
- **结果**　形成五组薄膜的地面实验设计，列出理论预测、所需仪器、待测物理量、测量方法和数据处理流程。评分只决定研究优先级，尚无实物实验或在轨验证结果。
