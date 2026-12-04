# 课题② 第 3 轮答复表（v3 → v4）

- 稿件：`kac_equivalence_v3.pdf` → `kac_equivalence_v4.pdf`（18 页，内嵌 4 份脚本）
- 审稿人：GPT 6.2 Astra Max（`reviews_round3/gpt_round3_review.pdf`，3 页，结论"勘误后接受"）；Gemini 4 Carbon High（`reviews_round3/gemini_round3_review.pdf`，3 页，结论"勘误后接受"）。两份相互独立。
- 作者归属核对：中文"终审意见"由 ReportLab 生成，内嵌 `round3_audit.py` → GPT；英文文件名那份由 MiKTeX/LaTeX 生成，没有附件 → Gemini。与前两轮的惯例一致。
- 两位审稿人对第 2 轮答复表的全部条目（A2′、A7′、A9′、B1′、B5′、C8′、C12′、B1–B7）都标为【已解决】。本轮新增内容（m*(5)=13 的上下界证明、注 2.4、命题 7.3(2) 的 U_I 分解、N=12 平台终点例子）两位都标为【正确】；Gemini 对注 2.4 标【表述问题】（缺 t 的范围）。
- 本轮只做勘误，不改结构、不加结果。审稿人脚本没有运行。

| # | 来源 | 位置 | 意见 | 核对 | 处理 |
|---|---|---|---|---|---|
| E1 | 两者 | 注 2.4 | 定义 d=min(t,N−t) 前要写 0≤t≤N，否则 t>N 时 d<0 | 成立 | ✅ 改为"for 0≤t≤N put d=min(t,N−t)" |
| E2 | GPT | 注 2.4 | "1−u∞²<1"不对：严格小于当且仅当 u∞≠0。例如偶数 N、w=N/2−1 时有限环都在非平衡壳上，但 u_N→0；末句应写"临近回归时极限可以改变" | 成立 | ✅ 照改，并保留 t=N−1 的极限公式 |
| E3 | GPT | 主结果 (6) | 概括偶数 b 不独立时，要加 N/b≥2 和 \|r\|<1（r=1 时粗标记恒为 1，常量族是独立的） | 成立 | ✅ 补上条件，与命题 7.3(2) 一致 |
| E4 | GPT | 第 7 节末段 | 过渡句要区分"平台最后时刻 t=9=N−b+1"和"首次因绕回改变 t=10=N−b+2" | 成立 | ✅ 改写为"(3) 中的范围可以取到等号"，并分别写出两个时刻 |
| E5 | GPT | `review2_checks.py` | 二阶矩检验多除了一次 N：EA2 已经返回 E[(A_t/N)²]，原代码拿 E/N 去比较，检验太弱 | **成立，是我的代码错误**。例如 N=20、t=1、r=1/2 时真值 23/80，原代码比较的是 23/1600 | ✅ 去掉多余的 /N；网格改为 0≤t≤N，共 432 项，全部通过。另加 3≤N≤9 全部环境的精确有理数枚举，与 EA2 公式完全一致 |
| E6 | GPT | PDF 附件 | 四个嵌入文件的 Unicode 文件名（/UF）丢了下划线，例如 `code/review2checks.py` | 成立（用 pypdf 读出确认） | ✅ `\embedfile` 加 `ucfilespec`。终版 /F 和 /UF 都是 `code/eq_numerics.py` 这类正确名字，四份附件内容与 `code/` 下源文件逐字节一致 |
| E7 | GPT | `review1_checks.py` | 输出标签和注释的范围（N≤22→24、3≤T≤min(8,N+2)）以及"Remark 5.4"应为 5.5 | 成立 | ✅ 照改（只改标签和注释，计算不变，重跑结果不变） |
| E8 | — | 日期与致谢 | — | ✅ 日期改为"v4 (after third review round, for final check)"；致谢补记第 3 轮 |

## v4 复核

- `review1_checks.py`、`review2_checks.py` 在 v4 代码上重跑，全部通过（输出与答复表 E 节一致，新增 `e_EA2_exact_vs_enumeration_N3..9 => True`、432 项上界检验通过）。
- `eq_numerics.py`、`eq_figs.py` 自 v2 起没有改动，表 1、表 2、图 1–4 不变。
- 编译无 overfull、无未定义引用。

## 下一步

潘要求在冻结前再做一次终审（2026-12-04 15:26 UTC）。v4 送终审，提示词见 `review_final_prompt.md`。终审只接受勘误级修改，之后冻结为 v5-final。哈希见 `hashes.sha256`。
