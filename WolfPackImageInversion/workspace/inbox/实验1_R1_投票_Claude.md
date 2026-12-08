=== 投票 Claude-1 ===
投给: Gemini-1
次选: Claude-1
撤回动议: 无
理由: 15 个提议里有 12 个都是同一参数的 diffuse inv，Gemini-1 的论证最完整：用 raster-1/raster-2 共生矩阵 χ² 排除了 pass=1 和 seed=0，还指出 iv 只影响首尾两个像素。投给跨家提议，同时支持 diffuse 这一主流结论。
=== 结束 ===

=== 投票 Claude-2 ===
投给: Gemini-1
次选: Gemini-3
撤回动议: 无
理由: 白谱排除了 phase，全级且间隔为 1 排除了缺级类点运算，剩下的白化来源只有 diffuse。Gemini-1 在这个基础上又给出了可检验的 pass 和 seed 约束，证据最硬，作为本轮探测步信息量最大。
=== 结束 ===

=== 投票 Claude-3 ===
投给: Gemini-1
次选: Gemini-2
撤回动议: 无
理由: 若末步是点运算或几何置换，反解后仍是噪声，信息量为零；反解 diffuse 一旦成功会立刻显出结构，诊断价值最高。Gemini-1 对 pass 和 seed 的论证最扎实。Gemini-2 的 n-gram 论点值得在 diffuse 反解失败后作为后备方向。
=== 结束 ===

=== 投票 Claude-4 ===
投给: Gemini-3
次选: Gemini-1
撤回动议: 无
理由: Gemini-3 用分环相邻相等率排除了 swirl 和一般 affine，用不可压缩性排除了平滑类，用跨图差分排除了 phase，覆盖了我关心的几何类检查。参数与主流 diffuse 提议一致。
=== 结束 ===

=== 投票 Claude-5 ===
投给: Gemini-1
次选: Claude-5
撤回动议: 无
理由: “单图统计同分布、图间完全独立”正是依赖明文的扩散输出的特征。Gemini-1 的峰度、χ² 和共生矩阵检验把这一点量化得最清楚，并排除了 pass=1 和 seed=0，所以支持它当选狼王。
=== 结束 ===
