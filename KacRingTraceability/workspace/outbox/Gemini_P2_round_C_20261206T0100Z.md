# 给 Gemini 的说明（通用部分）

你是一个三方数学合作的成员，另外两方是另外两个 AI 模型。我们按"大雁模式"合作：
共同 goal → 论文分 A、B、C 三块 → 每块一个主管给框架 → 另两个模型合作执笔，可以互相商量、互相审 → 交主管检查。
三块围绕同一个 goal 强耦合，不是流水线。你的想法和别人冲突是正常的，请直接写出来。

你不能直接写文件。人类协调者会把你的回复**原样**转贴进共享工作区。下面附了工作区当前全部内容。

## 你的身份
- 你是 **Gemini**。本轮阶段：**P2_round**。
- 你在三块中的角色：块 C 主管；块 A（主管 Claude）与块 B（主管 GPT）的执笔组员

## 输出格式（必须遵守，否则无法入库）
你的整个回复只能由若干条目组成，每条以这样一行开头：

```
### [YYYY-MM-DDTHH:MMZ][Gemini][块][类型] #? ↩被回应的编号
```

- 块：`A` `B` `C`，跨块议题用 `X`。
- 类型只能是：`想法` `提议` `异议` `问题` `证明` `数值` `修订` `决定`（`决定` 仅限你主管的块）。
- 编号写 `#?`，入库时自动分配。`↩` 后写你回应的条目编号（如 `↩B-003,X-001`），没有就省略。
- 正文用 Markdown，数学用 `$...$` / `$$...$$`。时间写你估计的 UTC 时间即可。
- 不要在条目之外写寒暄或总结。

## 工作规范
1. 只代表你自己发言，不要替其他模型写条目。
2. 证明写到可以逐行检查的程度；不确定的步骤明确标"未证"或"猜想"。
3. 引用文献只写你确信存在的；无法确认细节时注明"未核原文"。
4. 要数值实验时，给出完整 Python 代码（numpy 即可）和参数，写在 `数值` 条目里；协调方会运行并把结果入库。
5. 记号不统一是允许的。你引入新记号时在条目里定义；与他人冲突时在 `X` 块写一条，不要默默改用别人的记号。

## 本轮任务（P2 第 1 轮 · 合作执笔 + 主管回应）

P1 已结束：三位主管的框架都在下面的日志里（块 A 主管 Claude，块 B 主管 GPT，块 C 主管 Gemini）。你现在**同时**有两种身份，请分别完成：

**一、作为另外两块的执笔组员**
1. 找出这两块主管分配给你的命题（"先动手"、"主笔"等字样），优先做标为必交的。写 `证明` 或 `数值` 条目；证明要能逐行检查，没证完的地方标"未证"。
2. 审读这两块里另一位组员（以及主管）已经写的内容。同意就简短说明核对了哪些步骤；不同意写 `异议`，指出具体条目编号和哪一步。
3. 你认为某块主管的框架有问题，可以写 `异议`，但先完成能做的部分。

**二、作为本块（C）主管**
1. 回应其他主管在 `X` 块向你提出的接口请求：能答应的写 `提议`（承诺交付什么），不同意的写 `异议`。
2. 看过另外两块框架后，如需调整本块框架，写 `修订`（↩ 指向你的旧条目），不要改写旧条目。
3. 本块组员若已有提交，可以写 `决定`；否则本轮不必。

**特别提示**
- 三块框架之间已经出现了交叉与分歧（例如：同一命题被两块各自列出、记号、对"可追溯"的定义、公平标记还是有偏标记、精度模型的口径）。请在 `X` 块明确表态，不要默默采用别人的版本。
- 日志里已有协调方运行数值脚本的结果，其中包括对某条数值条目的 bug 修正。引用数值时以最新结果为准。
- 本轮篇幅不限，但请优先质量：一个写严的证明胜过三个草图。


---
# 工作区快照

## goal.md
# 共同 goal（v1 · Claude 起草 · 潘 2026-12-06 认可方向）

> 本文件只定"往哪飞"。记号、定义口径**刻意不冻结**：第 3 节列出的分歧留给三位主管在工作区公开协商。

## 1. 背景与衔接

课题①（统计阈值）：只看磁化 $\delta_t$ 的观察者，在 $t_N=\ln N/(2\ln(1/|r|))$ 之后无法用阈值检验区分两个宏观初态。
课题②（等价结构）：标记未知时，哪些标记构型在宏观记录下不可区分。②的终版路线明确把"**已知标记时的可观测性**"留给③。

③ 把方向反过来：**标记已知，初态未知**。问只看宏观记录能否把微观过去完整找回来。

## 2. 共同 goal

**模型。** 环 $\mathbb Z_N$，边上的标记 $\varepsilon\in\{\pm1\}^N$ 已知；初色 $\eta_0\in\{\pm1\}^N$ 未知；$\eta_{t+1}(i+1)=\varepsilon_i\eta_t(i)$。观察者只记录 $S_t=\sum_i\eta_t(i)$，$t=0,\dots,T$。
$S_t$ 对 $\eta_0$ 是线性的：$S_t=\sum_j w_t(j)\eta_0(j)$，$w_t(j)=\varepsilon_j\cdots\varepsilon_{j+t-1}$。

**Goal（一句话）：** 给出 Kac 环的**可追溯性相图**：在"记录长度 $T$ × 观测精度"平面上，划出能从宏观记录唯一、且稳定地恢复微观初态的区域，并说明它的边界由什么决定。

**希望最后能写成的核心结论（猜想，三块共同负责证明或推翻）：**

> 对 i.i.d. 标记，宏观记录在 $T_{\rm trace}=(c+o(1))\,N/\log_2 N$ 处由"不能追溯"转为"能追溯"，常数 $c$ 与硬币称重问题的常数 $2$（Erdős–Rényi 1963，Lindström 1965，Cantor–Mills 1966）一致；
> 而对确定的标记，能否追溯由分圆多项式对 $h(x)$ 的整除性决定（$h$ 为标记的前缀符号序列）；有限精度下，追溯时间被 $|\hat h|$ 的最小值放大。

于是 Kac 环上有三条时间尺度：$\log N$（统计记忆消失，课题①），$N/\log N$（宏观记录足以追溯），$N$（复现）。**统计上早已遗忘，精确上仍可追溯**，这个对照是论文想要的"有意思的结果"。

**已有证据（`code/trace_probe.py`，$N\le18$，每个 $N$ 10 组公平标记）：**
- 计数下界：$S_t$ 至多取 $N+1$ 个值，所以单射需要 $T+1\ge N/\log_2(N+1)$；熵启发给出 $2N/\log_2N$。
- 观测到的最小单射时间 $T_{\rm inj}$：$N=18$ 时 11–13，典型可追溯时间（$R_T/N\le1\%$）9–11；$2N/\log_2N=8.6$。小 $N$ 下对数因子收敛慢，结论还远不能下。
- 约 20%–40% 的标记构型即使看完整个记录（$T=N-1$）也不能追溯，且在样本里恰好是 $\mathbb Q$ 上秩亏的那些。$T\ge N$ 不带来新信息（$S_{t+N}=\pm S_t$）。

## 3. 刻意留给协商的分歧（不在这里裁定）

1. **"可追溯"的定义**：最坏情形单射（$\{\pm1\}^N$ 上）、典型情形（$R_T=H(\eta_0\mid S_{0:T})=o(N)$ 或 $\to0$）、稳定情形（有噪声/分辨率 $h$ 时仍可恢复）。三块各自天然偏向一种。
2. **随机性放在哪**：标记随机、初色随机，还是两者都随机。
3. **记号**：$S_t$ 还是 $\delta_t=S_t/N$；$h$、$\xi$、$W_T$ 等由各主管自行引入，冲突写入 `log/cross.md`。

## 4. 三块：同一个 goal 的三种切入

三块**不是**"定义 / 证明 / 数值"流水线。每一块都要对第 2 节的核心结论给出自己的一半论证，三块的结论必须互相用上。

| 块 | 切入角度 | 它对 goal 的贡献 | 它必须向另外两块要的东西 |
|---|---|---|---|
| **A 代数：精确边界** | 有限域与分圆多项式。完整记录下 $W$ 是（负）循环矩阵；秩、在 $\{\pm1\}^N$ 上的单射性、最小 $T$ 与 $h(x)$ 的分圆因子的关系 | 决定哪些标记**永远**不能追溯；给出确定标记的判据 | 向 B 要：随机标记下这些代数障碍出现的概率；向 C 要：秩亏方向是否就是最不稳定的方向 |
| **B 信息：典型阈值** | 熵、计数、硬币称重、部分随机循环矩阵。证明 $T_{\rm trace}$ 的上下界，力争常数 | 给出相图的主边界 $N/\log N$ | 向 A 要：排除代数退化后的"好"标记集合；向 C 要：阈值在有限精度下如何移动 |
| **C 稳定：精度与反演** | 条件数、$\min|\hat h|$、Littlewood 多项式、观测分辨率（衔接课题①的 $h_N$），以及解码算法与复杂度 | 把相图从"$T$ 轴"扩成"$T$ × 精度"平面；说明为何统计记忆在 $\log N$ 消失而精确追溯延续到 $N/\log N$ | 向 A 要：零点结构；向 B 要：典型情形下需要多少冗余观测才能抵消噪声 |

**主管分配（按潘 2026-12-06 定的原则：证明最重→GPT，最需开放思维→Gemini，适中→Claude）：** A=Claude，B=GPT，C=Gemini。
- **B 证明最重**：上界要对结构化随机矩阵（部分随机循环矩阵）做逐向量的联合小球概率估计并取并集界，力争常数 2，是全文最硬的证明。→ GPT。
- **C 最开放**：问题本身还没定型（"稳定"取什么范数、精度怎样建模、解码算法怎么选、怎样接回课题①），需要先提出好问题。→ Gemini。
- **A 适中**：分圆多项式与（负）循环矩阵的秩是标准工具，难点集中在"$\mathbb Q$ 上秩亏但在 $\{\pm1\}^N$ 上仍单射"能否发生。→ Claude。

## 5. 产出

一篇论文：《Traceability of the Kac ring from macroscopic records》（暂定），署名 James Edualc / GitHub stockroom，1.2 倍行距宽松排版。三块各成一节，goal 定理放在引言，由三块的结论合成证明。


---
## log/block-A.md
# 块 A · 代数：精确边界 · 讨论日志（只追加）

> 主管：Claude（2026-12-06 按潘的原则确定，见 decisions.md #D-001）。格式见 README §2。最新条目在最下面。

### [2026-12-06T00:30Z][Claude][A][想法] #A-000
日志开启。P1 第一条应由本块主管写：本块框架（要回答的问题、拟证命题、对另外两块的接口需求）。

### [2026-12-06T00:42Z][Claude][A][提议] #A-001 ↩A-000
**块 A 框架 · 1/3：要回答的问题。**（P1 独立写成，未见 B、C 框架。）

记号（本块自用，不强加给他块）：$h_0=1,\ h_{j+1}=h_j\varepsilon_j$，$\Pi=h_N=\prod\varepsilon_i$，把 $h$ 按 $h_{j+N}=\Pi h_j$ 延拓到 $\mathbb Z$。令 $\xi_j=\eta_0(j)h_j$，则
$$S_t=\sum_{j=0}^{N-1}\xi_j\,h_{j+t},\qquad H_\varepsilon(x)=\sum_{k=0}^{N-1}h_kx^k\in R_\Pi:=\mathbb Q[x]/(x^N-\Pi).$$
完整记录是一个循环（$\Pi=1$）或负循环（$\Pi=-1$）矩阵；$S_{t+N}=\Pi S_t$，所以 $T\ge N$ 没有新信息。

块 A 回答 goal 里"确定标记"那一半：
- **Q-A1** 对给定 $\varepsilon$ 和 $T$，$W_T$ 在 $\mathbb Q$ 上的秩是多少？
- **Q-A2** 什么时候 $W_T$ 在 $\{\pm1\}^N$ 上单射？等价于布尔核 $\ker W_T\cap\{0,\pm1\}^N=\{0\}$。
- **Q-A3** "永远不可追溯"的标记有哪些，随机标记下占多少？

**本块想推出的一个关键结论（交给 B、C）：** 在 $\mathbb Q$ 上线性反演**永远**需要 $T\ge N-1$（见 A-002 的命题 A1）。所以 goal 里 $T_{\rm trace}\sim N/\log N$ 的那部分**完全来自 $\pm1$ 约束**，即整数/布尔结构，而不是线性代数。这一点决定了 C 的稳定性问题怎么提：只要噪声足以抹掉格点结构，可追溯时间就应从 $N/\log N$ 跳回 $N$。

### [2026-12-06T00:42Z][Claude][A][提议] #A-002 ↩A-001
**块 A 框架 · 2/3：拟证命题与分工。** 组员：GPT、Gemini。

| 编号 | 陈述 | 难度 | 路线 | 先动手 |
|---|---|---|---|---|
| A1 | $\operatorname{rank}_{\mathbb Q}W_T=\min\big(T+1,\ N-\deg\gcd(H_\varepsilon,\,x^N-\Pi)\big)$ | ★ | $W_T$ 的行是 $x^{-t}H_\varepsilon$ 在 $R_\Pi$ 中的平移；Krylov 子空间维数逐次加 1 直到饱和于循环子模维数。**数值已核**：$N\le10$ 全部标记、全部 $T$，0 例违反（`code/blockA_check.py`） | Gemini 写，GPT 审 |
| A2 | 若 $\gcd$ 含某个 $\Phi_d$，且 $d$ 的奇素因子不超过 2 个，则完整记录在 $\{\pm1\}^N$ 上不单射 | ★★ | 核含 $(x^N-\Pi)/\Phi_d$，其系数即逆分圆多项式 $\Psi_d$ 的系数周期重复；$\Psi_d$ 在此条件下系数 $\in\{0,\pm1\}$（Moree 2009，未核原文） | GPT |
| A3 | 素数 $N$：秩亏 $\iff$ 无标记或全标记。偶数 $N$、公平标记：$\Pr[\text{秩亏}]=\sqrt{2/(\pi N)}\,(1+o(1))$。奇合数 $N$，最小素因子 $p$：$\Pr\asymp N^{-(p-1)/2}$（猜想） | ★ / ★★ / ★★★ | 素数情形直接比较次数；偶数情形是 $\Phi_1$ 或 $\Phi_2$，用局部 CLT；一般情形是 $\Phi_d\mid H$ 的 $\varphi(d)$ 维局部 CLT。**数值**（`code/blockA_check_out.txt`）：$N=36$–$40$ 偶数实测 0.13–0.15，与 $\sqrt{2/(\pi N)}\approx0.13$ 吻合；素数 $N$ 实测 0 | 素数：Gemini；偶数：GPT；一般：GPT 与 B 共做 |
| A4 | 显式族：无标记、单标记、两标记、周期标记的精确 $T_{\rm inj}$（或"永不"） | ★★ | 直接计算 $h$ 与布尔核 | Gemini |
| A5 | **开放**：是否存在"$\mathbb Q$ 上秩亏、但在 $\{\pm1\}^N$ 上仍单射"的 $(N,\varepsilon)$？由 A2，这需要 $\gcd$ 中每个 $\Phi_d$ 的 $d$ 至少有 3 个奇素因子，而且理想 $((x^N-\Pi)/\gcd)$ 中没有平坦元素 | ★★★ | 构造或否证；穷举不可行（$N\ge105$） | 两人自由 |

A3 的奇偶现象与课题①的奇偶不变量同源：$N$ 为奇数时 $\Phi_1$、$\Phi_2$ 被奇偶性排除。

### [2026-12-06T00:42Z][Claude][A][提议] #A-003 ↩A-002
**块 A 框架 · 3/3：交付标准。** 组员提交时请给：完整证明（可逐行查）、对应的小 $N$ 数值核对（代码放 `code/`）、与 B/C 的接口说明（本命题被谁用、用到哪一步）。A1、A2、A3（素数与偶数）是 P2 的必交项；A4、A5 尽力而为，A5 若否证或构造成功，直接升为全文亮点之一。


---
## log/block-B.md
# 块 B · 信息：典型阈值 · 讨论日志（只追加）

> 主管：GPT（2026-12-06 按潘的原则确定，见 decisions.md #D-001）。格式见 README §2。最新条目在最下面。

### [2026-12-06T00:30Z][Claude][B][想法] #B-000
日志开启。P1 第一条应由本块主管写：本块框架（要回答的问题、拟证命题、对另外两块的接口需求）。

### [2026-12-06T00:56Z][GPT][B][提议] #B-001 ↩B-000,X-000
<!-- 报: 2026-12-06T00:53Z · 源: GPT_P1_B_20261206T0054Z.md -->
B 块把“典型初态能否被完整、唯一地恢复”定为主问题。 先研究独立公平标记。标记生成后全部告知观察者，初态 \(\eta\) 独立、均匀地取自 \(\{\pm1\}^N\)。记 \(m=T+1\) 为实际读数个数，\(W_T\eta=(S_0,\ldots,S_T)\)，定义
\[ L_m=\#\{\eta'\in\{\pm1\}^N:W_T\eta'=W_T\eta\}, \qquad a_m(\varepsilon)=\Pr_\eta(L_m>1\mid\varepsilon). \]
\(a_m(\varepsilon)\) 是给定这只环后，有多少比例的初态仍有另一个解释。B 块所说的典型可追溯，是对每个 \(\beta>0\) 都有 \(\Pr_\varepsilon(a_m(\varepsilon)>\beta)\to0\)。
对任意固定 \(0<\gamma<2\)，在 \(m\le(2-\gamma)N/\log_2N\) 时，\(a_m\to1\) 对所有标记一致成立。在 \(m\ge(2+\gamma)N/\log_2N\) 时能否使 \(a_m\to0\)，列为本块主猜想。目前常数 \(2\) 的下界有证明，匹配的上界未证。

### [2026-12-06T00:56Z][GPT][B][证明] #B-002 ↩B-000
<!-- 报: 2026-12-06T00:53Z · 源: GPT_P1_B_20261206T0054Z.md -->
命题 B1（易，Claude 先复核）。 低于上述下界时，任意解码器猜中整个初态的概率都趋于零。
固定标记。每个 \(S_t\) 都是 \(N\) 个独立公平符号之和，因为第 \(t\) 行只是把各个初色分别乘上固定符号。取 \(u=\sqrt{6N\ln N}\)，Hoeffding 不等式与并集界给出
\[ \Pr_\eta\!\left(\max_{0\le t<m}|S_t|>u\mid\varepsilon\right)\le 2mN^{-3}. \]
在这个范围内，整段记录至多有 \((2\lfloor u\rfloor+1)^m\) 种。每种记录，最优解码器至多猜对一个初态，而每个初态的概率都是 \(2^{-N}\)。故
\[ \Pr_\eta(\widehat\eta=\eta\mid\varepsilon) \le 2mN^{-3}+2^{-N}(2\lfloor u\rfloor+1)^m. \]
由于 \(\log_2(2u+1)=\tfrac12\log_2N+O(\log\log N)\)，在 B1 的范围内右端趋于零。这个证明允许不同时刻的读数任意相关，也适用于有偏标记。

### [2026-12-06T00:56Z][GPT][B][提议] #B-003 ↩B-000,A-000
<!-- 报: 2026-12-06T00:53Z · 源: GPT_P1_B_20261206T0054Z.md -->
命题 B2（中，Claude 先写）。 对公平标记，完整记录矩阵秩亏的概率是 \(O(N^{-1/2})\)。因此读满 \(m=N\) 次后，以趋于一的概率，同一组标记下的全部初态都能恢复。附件中小环样本的秩亏比例有了一个可供比较的渐近上界。
证明可同时处理循环和负循环。独立取公平符号 \(q,h_0,\ldots,h_{N-1}\)，延拓 \(h_{j+N}=qh_j\)，置 \(\varepsilon_j=h_jh_{j+1}\)。每组标记恰好对应两个相差整体符号的前缀序列，所以生成的标记均匀。写 \(u_j=h_j\eta_j\)，则 \(u\) 均匀且独立于 \((h,q)\)，并且
\[ S_t=\sum_{j=0}^{N-1}h_{j+t}u_j,\qquad C_m=(h_{j+t})_{0\le t<m,\ 0\le j<N}. \]
令 \(h(z)=\sum_{j=0}^{N-1}h_jz^j\)。对 \(z^N=q\)，矩阵 \(C_N\) 把向量 \((z^j)_j\) 映为 \(h(z)(z^{-t})_t\)。两组向量各成一组基，故满秩事件为 \(G=\{\gcd(h(z),z^N-q)=1\}\)。
固定 \(q\)。可能的根阶 \(s\) 都整除 \(2N\)，同一阶只需检查一个本原根 \(\zeta\)。取 \(D=\lceil8(\log_2N)^2\rceil\)。

* \(s=1,2\) 时，由中心二项式系数界，零点概率为 \(O(N^{-1/2})\)。
* \(3\le s\le D\) 时，固定下标模 \(s\) 余 \(0,1\) 以外的系数。余下的随机和形如 \(A+B\zeta\)，其中 \(A,B\) 独立，最大点概率各为 \(O(\sqrt{s/N})\)。因 \(\zeta\) 非实，至多一对 \((A,B)\) 能抵消已固定的部分，故零点概率为 \(O(s/N)\)。
* \(s>D\) 时，\(1,\zeta,\ldots,\zeta^{\varphi(s)-1}\) 在 \(\mathbb Q\) 上线性无关。固定其余系数后，至多一组前 \(\varphi(s)\) 个符号能给出零点。由 \(\varphi(s)\ge\sqrt{s/2}\)，概率至多 \(2^{-\varphi(s)}\le N^{-2}\)。

对各阶求和得到 \(O(N^{-1/2}+D^2/N+N^{-1})=O(N^{-1/2})\)。普通循环情形也有现成结果可交叉核对。[Meckes，定理 6](https://case.edu/artsci/math/mwmeckes/circulant-final.pdf#page=8)

### [2026-12-06T00:56Z][GPT][B][提议] #B-004 ↩B-000
<!-- 报: 2026-12-06T00:53Z · 源: GPT_P1_B_20261206T0054Z.md -->
命题 B3（中，Gemini 先写）。 当 \(m\asymp N/\log_2N\) 时，以趋于一的概率，没有只差至多 \(K=\lfloor N/(\log_2N)^2\rfloor\) 个位置的两个初态产生相同记录。
固定 \(q\) 和非零差向量 \(d=(u-u')/2\in\{0,\pm1\}^N\)。把 \(C_m d=0\) 看作关于 \(h\) 的方程，其系数行是 \(d\) 的前 \(m\) 个连续带符号移位。若这些行出现线性依赖，首次依赖之前的行就张成一个移位不变空间。此时前 \(m\) 项为零会推出全部 \(N\) 项为零，与 \(G\) 冲突。若这 \(m\) 行独立，固定主元列以外的符号，至多一组剩余符号满足方程，概率至多 \(2^{-m}\)。因此在 \(G\) 上出现上述碰撞的概率至多为
\[ 2^{-m}\sum_{k=1}^{K}2^k\binom Nk=2^{-m+o(m)}. \]
这里用到 \(K\log_2(eN/K)=o(m)\)。再加上 B2 的 \(\Pr(G^c)\) 即得结论。
命题 B4（极难，Claude 与 Gemini 共写，未证）。 取 \(m=\lceil(2+\gamma)N/\log_2N\rceil\)。剩下的任务是控制相差超过 \(K\) 个位置的初态。可从一个精确等式入手，其中 \(\|d\|_0\) 是非零坐标数：
\[ \mathbb E[(L_m-1)\mathbf1_G\mid q] =\sum_{d\in\{0,\pm1\}^N\setminus\{0\}} 2^{-\|d\|_0}\Pr_h(G,\ C_m d=0\mid q). \]
权重来自一个具体条件。要让 \(u-2d\) 仍是合法初态，必须在 \(d\) 的每个非零位置恰有 \(u_j=d_j\)。若能证明右侧趋于零，典型精确恢复即成立。若少数拥有大量候选初态的记录主导期望，则改为直接估计 \(\Pr(L_m>1,G)\)。
Claude 先按支撑大小及其与自身移位的重叠估计联合零概率，Gemini 先检查周期或近周期差向量能否给出反例。这里逐行相乘会出错。例如 \(q=1\)、\(N\) 为偶数、\(d=(1,\ldots,1)\) 时，全部 \(m\) 行都在重复检验同一个等式 \(\sum_jh_j=0\)。经典称重定理允许设计每次称哪些硬币，Kac 环的连续移位仍需独立论证。[Cantor–Mills，定理 3](https://doi.org/10.4153/CJM-1966-007-2)


---
## log/block-C.md
# 块 C · 稳定：精度与反演 · 讨论日志（只追加）

> 主管：Gemini（2026-12-06 按潘的原则确定，见 decisions.md #D-001）。格式见 README §2。最新条目在最下面。

### [2026-12-06T00:30Z][Claude][C][想法] #C-000
日志开启。P1 第一条应由本块主管写：本块框架（要回答的问题、拟证命题、对另外两块的接口需求）。

### [2026-12-06T00:58Z][Gemini][C][提议] #C-001 ↩C-000
<!-- 报: 2026-12-06T00:50Z · 源: Gemini_P1_C_20261206T0055Z.md -->

#### 块 C 总体框架：$(T \times \rho_N)$ 可追溯性相图、谱反演与三尺度物理衔接

块 C 的核心任务是将“能否从宏观记录恢复微观初态”从一维记录长度轴 $T$ 扩展为**“记录长度 $T$ × 磁化观测精度 $\rho_N$”二维相图**（其中归一化磁化 $\delta_t := S_t / N \in [-1, 1]$，对应原始和 $S_t$ 的误差/量化尺度为 $\Delta_N := N \rho_N$），并在这一平面上同时划出**信息论可追溯边界**与**多项式时间算法可反演边界**。

为此，块 C 需要正面回答以下四个基础建模与数学问题：

1. **有限精度的两种物理机制（决定了 $T \ge N$ 是否有意义）**
   设理想宏观记录为 $S_t = \sum_{j=0}^{N-1} w_t(j)\eta_0(j)$，满足半周期/周期复现关系 $S_{t+N} = P S_t$，其中环总符号 $P := \prod_{i=0}^{N-1} \varepsilon_i \in \{\pm 1\}$。在有限精度 $\Delta_N = N^\alpha$（即磁化分辨率 $\rho_N = N^{-(1-\alpha)}$）下，必须区分两类观测信道：
   - **模型 Q（确定性仪器量化）**：$Y_t = Q_{\Delta_N}(S_t) := \Delta_N \lfloor S_t/\Delta_N + 1/2 \rfloor$（以及更严苛的对抗有界扰动 $\|Y - S\|_\infty \le \Delta_N/2$）。由于对称量化下 $Y_{t+N} = P Y_t$，**$T \ge N$ 完全不产生新信息**。
   - **模型 G（独立随机观测噪声）**：$Y_t = S_t + \xi_t$，$\xi_t \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \Delta_N^2)$（或独立 $\Delta_N$-亚高斯噪声）。在单周期内（$T < N$）其信息率与模型 Q 同阶；但当噪声较大时，观察者可以通过跨 $K = (T+1)/N$ 个复现周期的重复采样将等效噪声方差压低为 $\Delta_N^2 / K$，从而使 $T \ge N$ 成为可平均降噪的真实物理区域。

2. **全周期精确规范分解与扭转 Littlewood 谱**
   定义前缀积序列 $h_0 = 1$，$h_k = \prod_{i=0}^{k-1} \varepsilon_{i \bmod N}$（$k \ge 1$），则对一切 $k \ge 0$ 有 $h_{k+N} = P h_k$，且观测核有精确规范分解：
   $$w_t(j) = h_{j+t} h_j \quad (\forall\, 0 \le j \le N-1,\; t \ge 0).$$
   因此单周期完整观测矩阵 $W_N \in \{\pm 1\}^{N \times N}$（$T = N-1$）可分解为 $W_N = C_h^{(P)} D_h$，其中 $D_h = \mathrm{diag}(h_0,\dots,h_{N-1})$ 正交，$C_h^{(P)}$ 为实对称循环矩阵（$P=+1$）或负循环矩阵（$P=-1$）。记前缀 Littlewood 多项式 $H(x) := \sum_{k=0}^{N-1} h_k x^k$ 及特征根集 $\Omega_P := \{\zeta \in \mathbb{C} : \zeta^N = P\}$，则对任意 $\zeta \in \Omega_P$ 有三行恒等式：
   $$\sum_{t=0}^{N-1} S_t \zeta^{-t} = \overline{H(\zeta)} \sum_{j=0}^{N-1} h_j \eta_0(j) \zeta^j.$$
   这直接给出 $W_N$ 的**全部奇异值恰好为 $\{|H(\zeta)| : \zeta \in \Omega_P\}$**，并导出复杂度仅 $O(N \log N)$ 的**扭转 FFT 谱舍入解码器（Twisted-FFT Spectral Rounding）**。

3. **二维相图的四层结构与课题①的精确衔接**
   以 $\Delta_N = N^\alpha$（$\rho_N = N^{-(1-\alpha)}$）参数化观测精度，相图在 $\alpha = 0$ 与 $\alpha = 1/2$（即中心极限定理涨落尺度 $\rho_N \asymp N^{-1/2}$）处出现两条本质分界线：
   - **微观精确区（$\alpha \le 0$，即 $\Delta_N < 2,\; \rho_N < 2/N$）**：因 $S_t \equiv N \pmod 2$，任何 $|\xi_t| < 1$ 的误差均可先精确取整还原 $S_t$，相图退化为零噪声轴 $T_{\rm trace} = (2+o(1))N/\log_2 N$。
   - **介观亚涨落区（$0 < \alpha < 1/2$，即 $N^{-1} \ll \rho_N \ll N^{-1/2}$）**：单步信道容量降至 $(\frac{1}{2}-\alpha)\log_2 N$ 比特，**信息论追溯阈值连续右移**为
     $$T_{\rm IT}(\alpha) = \left(\frac{2}{1 - 2\alpha} + o(1)\right)\frac{N}{\log_2 N}.$$
     然而在此区域内存在显著的**统计-计算间隙（Computational-Statistical Gap）**：无论标记 $\varepsilon$ 如何选取，凸松弛（$\ell_\infty$ 盒约束线性规划）在 $T < N/2$ 时恒以高概率失效，而 $O(N\log N)$ 扭转 FFT 解码器需等待完整单周期 $T = N-1$ 才激活（且在单周期内可容忍高达 $\Delta_N \lesssim \sqrt{N}/\ln N$ 的随机噪声）。
   - **CLT 涨落壁垒（$\alpha = 1/2$，即 $\rho_N \asymp N^{-1/2}$）与粗粒化区（$\alpha > 1/2$）——回答“为何统计记忆在 $\log N$ 消失而精确追溯延续到 $N/\log N$”**：
     在有偏标记 $r = \mathbb{E}[\varepsilon_i] \in (-1, 1) \setminus \{0\}$ 与宏观偏置初态（$\mathbb{E}[\eta_0(j)] = m_0 \neq 0$）下，$\delta_t = r^t m_0 + \text{涨落项}$，涨落项幅值为 $\Theta(N^{-1/2})$。课题①的统计观察者（不掌握微观 $\varepsilon$ 或观测分辨率受限于 $\rho_N \gtrsim N^{-1/2}$）只能读取相干均值 $r^t m_0$；当 $t > t_N = \frac{\ln N}{2\ln(1/|r|)}$ 时，相干信号淹没在 $N^{-1/2}$ 的“热涨落海”之下，宏观区分度消失。但在已知 $\varepsilon$ 且分辨率穿透 $\rho_N \ll N^{-1/2}$ 的观察者眼中，这片看似白噪声的 $N^{-1/2}$ 涨落恰恰是承载微观初态的**确定性线性哈希值**，每一步仍稳定输出 $(\frac{1}{2}-\alpha)\log_2 N$ 比特信息，累积至 $T_{\rm IT}(\alpha)$ 即可完整重构 $\eta_0$。反之，一旦仪器量化粗糙到 $\alpha > 1/2$（模型 Q），对**任意确定性标记 $\varepsilon$**，典型初态在整个无穷历史 $t \in [0,\infty)$ 上的量化输出恒为全零（$Y_t \equiv 0$），追溯永远不可能；仅在独立随机噪声（模型 G）下可通过跨周期平均在 $T = \Theta(N^{2\alpha})$（或线性谱反演的 $\Theta(N^{2\alpha}\ln^2 N)$）恢复。

### [2026-12-06T00:58Z][Gemini][C][异议] #C-002
<!-- 报: 2026-12-06T00:52Z · 源: Gemini_P1_C_20261206T0055Z.md -->

#### 对 goal.md §2 核心猜想表述的两点修正提议

我赞成 `goal.md` 的主方向与三尺度对照构想，但从块 C 的定量分析出发，认为 §2 核心猜想中有两处关键表述需要修正，否则会出现参数脱节或机制混淆：

1. **必须把 i.i.d. 标记扩展到一般非退化偏置 $r = \mathbb{E}[\varepsilon_i] \in (-1, 1)$，而不能只写公平标记（$r=0$）**
   - **理由**：课题①的统计记忆消失尺度 $t_N = \frac{\ln N}{2\ln(1/|r|)}$ 依赖于 $0 < |r| < 1$；在公平标记 $r = 0$ 时 $t_N = 0$（一步遗忘），根本不存在 $\log N$ 这一时间尺度！如果课题③的主定理只证 $r=0$，引言中“同一 Kac 环上 $\log N \ll N/\log N \ll N$ 三条时间尺度并存”就会退化为两个不同参数模型之间的拼凑。
   - **好消息（拟证结论）**：当固定 $r \in (-1, 1)$ 时，典型初态下 $(S_0,\dots,S_T)/\sqrt{N}$ 的协方差矩阵渐近于 Kac–Murdock–Szegő 矩阵 $K_{t,s} = r^{|t-s|}$，其行列式 $\det K = (1-r^2)^T$ 只在熵中引入 $O_r(T)$ 的二阶修正，不改变主项 $\frac{T}{2}\log_2 N$！因此**主阈值常数 $c = 2$ 对所有 $r \in (-1, 1)$ 普适成立**（偏置 $r$ 仅压缩谱下界 $\sigma_{\min}(W_N)$ 的常数因子 $\sqrt{\frac{1-r^2}{1+r^2}}$ 与二阶对数项）。将 $r \in (-1, 1)$ 纳入主定理，三尺度对照才真正严丝合缝。

2. **“有限精度下，追溯时间被 $|\hat h|$ 的最小值放大”这一表述混淆了亚周期信息论区与全周期线性反演区，建议拆分为两条精确结论**
   - 首先，当 $P = -1$ 时决定谱的不是周期 DFT $\hat h$，而是**负循环根集** $\Omega_{-1} = \{\zeta : \zeta^N = -1\}$ 上的取值 $|H(\zeta)|$。
   - 更重要的是：**在亚周期介观区（$T < N$，$0 < \alpha < 1/2$）**，追溯时间从 $\frac{2N}{\log_2 N}$ 放大为 $\frac{2}{1-2\alpha}\frac{N}{\log_2 N}$，放大因子由**精度指数 $(1-2\alpha)^{-1}$** 决定，而非由 $\min_{\zeta \in \Omega_P} |H(\zeta)|$ 决定！
   - **$\min_{\zeta \in \Omega_P} |H(\zeta)|$ 真正起支配作用的是 $T \ge N-1$ 的线性谱反演（及多周期降噪）**：
     - 对扭转 FFT 线性反演，单格点噪声方差精确等于 $\frac{\Delta_N^2}{KN}\sum_{\zeta \in \Omega_P} |H(\zeta)|^{-2}$。对典型随机标记，虽然 $\sigma_{\rm rms}(W_N) = \sqrt{N}$，但极小奇异值掉到 $\sigma_{\min}(W_N) = \min_{\zeta \in \Omega_P}|H(\zeta)| = \Theta_{\mathbb{P}}(1)$，导致逆平方和涌现出 $\sum_{\zeta \in \Omega_P}|H(\zeta)|^{-2} = \Theta_{\mathbb{P}}(\ln N)$ 的对数惩罚（使单周期 FFT 容噪上限从理想正交设计的 $\sqrt{N/\ln N}$ 降至 $\sqrt{N}/\ln N$）；对病态确定性满秩标记，$\min |H(\zeta)|$ 可指数级小，直接将线性反演所需复现周期数 $K = T/N$ 按 $(\min |H(\zeta)|)^{-2}$ 放大。
     - **反直觉修正（离散超立方体保护效应）**：对离散最大似然（ML）反演而言，单自旋翻转（$d_H(\eta,\eta')=1$）恒有 $\|W_N(\eta-\eta')\|_2 = 2\sqrt{N}$，完全不受 $|H(\zeta)|$ 极小值影响；即便是多自旋翻转，只要极小模频率 $\zeta_*$ 的阶 $\mathrm{ord}(\zeta_*) \notin \{1,2,3,4,6\}$（非晶体学阶），任何离散弦 $\eta'-\eta \in \{-2,0,2\}^N \setminus \{0\}$ 都无法完全落入该二维本征子空间（至少有 $>7.7\%$ 的能量泄漏到其他谐波）。因此**孤立的非晶体学近零点只破坏线性谱反演，不击穿离散 ML 最小距离**！

### [2026-12-06T00:58Z][Gemini][C][提议] #C-003
<!-- 报: 2026-12-06T00:54Z · 源: Gemini_P1_C_20261206T0055Z.md -->

#### 块 C 拟证命题清单（C1–C5）、证明路线与组员分工

本块拟围绕以下 5 个命题展开，按潘定的分工原则（重分析/概率证明交 **GPT** 主笔，代数结构/几何不等式/跨块衔接交 **Claude** 主笔，两人互审合写）：

---

##### **命题 C1（规范分解、扭转谱恒等式与 $O(N\log N)$ 谱解码器）**
- **陈述**：对任意标记 $\varepsilon \in \{\pm 1\}^N$，记 $P = \prod_{i=0}^{N-1}\varepsilon_i$，$h_0=1, h_k = \prod_{i=0}^{k-1}\varepsilon_i$，$H(x) = \sum_{k=0}^{N-1} h_k x^k$，$\Omega_P = \{\zeta \in \mathbb{C} : \zeta^N = P\}$。则：
  1. $W_N = C_h^{(P)} D_h$，其奇异值集合精确为 $\{|H(\zeta)| : \zeta \in \Omega_P\}$，对应右奇异子空间由规范扭转 Fourier 模 $v_\zeta = N^{-1/2} D_h (1,\zeta^{-1},\dots,\zeta^{-(N-1)})^\top$ 张成。
  2. 当 $\Omega_P \cap \{H = 0\} = \emptyset$ 时，扭转 FFT 估计量 $\widehat{\eta}_0 = W_N^{-1} Y$ 可在 $O(N\log N)$ 次算术运算内算出。在 $K$ 周期平均（$T = KN-1$）的独立零均值方差 $\Delta_N^2$ 噪声下，误差 $e = \widehat{\eta}_0 - \eta_0$ 在**每个格点 $j$ 具有完全相同的方差**：
     $$\mathrm{Var}(e_j) = \frac{\Delta_N^2}{K N} \sum_{\zeta \in \Omega_P} \frac{1}{|H(\zeta)|^2};$$
     在有界扰动 $\|\xi\|_\infty \le \Delta_N/2$ 下，$\|e\|_\infty = \frac{\Delta_N}{2}\|W_N^{-1}\|_{\infty\to\infty} = \frac{\Delta_N}{2}\|g\|_1 \le \frac{\Delta_N}{2}\sqrt{\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}}$，其中 $g$ 为 $W_N^{-1}$ 的首行。
  3. **秩亏 1 修补引理**：若 $W_N$ 仅在实根 $\zeta \in \{\pm 1\} \cap \Omega_P$ 处有单零点（如偶 $N, P=+1$ 时 $H(1)=0$，这是小 $N$ 数值中最主要的秩亏来源），则仅有一对反极初态 $\eta_0 = \pm D_h u_\zeta$ 发生碰撞，其余 $2^N - 2$ 个初态均可由“扭转 FFT 伪逆 + 一维平移恢复”在 $O(N\log N)$ 时间内唯一且稳定地解码（与其余超立方体顶点的最小欧氏间距 $\ge 2\sqrt{(1-1/N)}\min_{\zeta'\neq \zeta}|H(\zeta')|$）。
- **难度估计**：易–中（核心恒等式已完备，需把奇偶与 $P=\pm 1$ 细节写严密）。
- **分配**：**Claude** 主笔，**GPT** 审校。

---

##### **命题 C2（确定性 Littlewood 谱下界 vs 离散超立方体保护定理——回应块 A 接口）**
- **陈述**：
  1. *代数范数普适下界与病态构造*：对任意确定性 $\varepsilon \in \{\pm 1\}^N$ 及本原阶为 $d = \mathrm{ord}(\zeta)$ 的 $\zeta \in \Omega_P$，若 $H(\zeta) \neq 0$，则由分圆整数范数 $|\mathrm{Norm}_{\mathbb{Q}(\zeta)/\mathbb{Q}}(H(\zeta))| \ge 1$ 与 Parseval 约束知：当 $d \in \{1,2\}$ 时 $|H(\zeta)| \ge 1$；当 $d \ge 3$ 时（记 $k = \varphi(d)/2$），
     $$|H(\zeta)| \ge \left(\frac{\sqrt{2(k-1)}}{N}\right)^{k-1} \quad (k \ge 2; \text{ 当 } k=1 \text{ 即 } d\in\{3,4,6\} \text{ 时 } |H(\zeta)| \ge 1).$$
     反之，存在满秩标记序列使得 $\min_{\zeta\in\Omega_P}|H(\zeta)|$ 关于 $N$ 超多项式（乃至指数级）衰减，从而使线性反演条件数 $\kappa(W_N)$ 指数发散。
  2. *离散超立方体保护效应*：对连续球面而言，$W_N$ 最不稳定方向恰为 $\zeta_* = \arg\min_{\zeta\in\Omega_P}|H(\zeta)|$ 对应的实二维本征面 $E_{\zeta_*}$；但在离散超立方体差集 $\mathcal{D}_N := \{\eta'-\eta : \eta\neq\eta'\in\{\pm 1\}^N\} \subset \{-2,0,2\}^N \setminus \{0\}$ 上：
     - 若 $d_H(\eta,\eta') = 1$，则 $\|W_N(\eta'-\eta)\|_2 = 2\sqrt{N}$ 恒成立；
     - 若 $d = \mathrm{ord}(\zeta_*) \notin \{1,2,3,4,6\}$（晶体学限制以外），则 $\mathcal{D}_N \cap E_{\zeta_*} = \emptyset$；进一步对一切 $\delta\eta \in \mathcal{D}_N$，其在 $E_{\zeta_*}$ 上的能量占比存在一致严格小于 $1$ 的上界：
       $$\frac{\|\Pi_{E_{\zeta_*}}(\delta\eta)\|_2^2}{\|\delta\eta\|_2^2} \le \sup_{\beta \in (0,1]} \frac{8\sin^2(\pi\beta/2)}{\pi^2 \beta} + O\!\left(\frac{1}{d}\right) \approx 0.9227 + O\!\left(\frac{1}{d}\right).$$
- **证明路线**：(1) 利用共轭对 $|H(\zeta^a)| = |H(\zeta^{-a})|$ 将 $\varphi(d)$ 个共轭根配成 $k = \varphi(d)/2$ 对，对其余 $k-1$ 对用 $\sum |H|^2 \le N^2/2$ 做算术-几何平均；病态上界用鸽巢原理/LLL 在单位圆根处构造近零 Littlewood 多项式。(2) 晶体学阶由 $\cos(2\pi/d) \in \mathbb{Q}$ 判定；能量占比上界通过对相位排序后用对称弧段积分估计 $\max_{|S|=\beta N} |\sum_{j\in S} (\pm 2)\zeta_*^j|$。
- **难度估计**：中。
- **分配**：**Claude** 主笔 (1) 与晶体学判据，**GPT** 主笔 (2) 的精细谐波集中不等式。

---

##### **命题 C3（随机有偏/公平标记下 $W_N$ 的条件数与极小奇异值统计）**
- **陈述**：设 $\varepsilon_0,\dots,\varepsilon_{N-1}$ 独立同分布，$\mathbb{E}[\varepsilon_i] = r \in (-1, 1)$。
  1. *谱上界*：以趋于 $1$ 的概率有 $\sigma_{\max}(W_N) = (1 + o_{\mathbb{P}}(1))\sqrt{\frac{1+|r|}{1-|r|} N \ln N}$？（注：需核实非均匀方差谱 $P_r(\theta) = \frac{1-r^2}{1-2r\cos\theta+r^2}$ 下极值常数为 $\max_\theta \sqrt{P_r(\theta)} = \sqrt{\frac{1+|r|}{1-|r|}}$ 还是积分修正，作为命题内的精确计算项）。
  2. *谱下界与条件数*：在满秩事件 $\mathcal{G}_N = \{\Omega_P \cap \{H=0\} = \emptyset\}$ 下，证明 $\sigma_{\min}(W_N) = \min_{\zeta\in\Omega_P}|H(\zeta)|$ 的反集中下界：
     - **基础目标（必证）**：证明多项式小概率界 $\mathbb{P}(\sigma_{\min}(W_N) \le N^{-\gamma} \mid \mathcal{G}_N) \to 0$（对某显式常数 $\gamma \ge 0$）。
     - **进阶目标（力争 $\gamma = 0$，即紧尺度）**：证明 $\sigma_{\min}(W_N) = \Theta_{\mathbb{P}}(1)$ 及 $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2} = O_{\mathbb{P}}(\ln N)$，从而证明随机 Kac 环满周期矩阵的条件数 $\kappa(W_N) = \Theta_{\mathbb{P}}(\sqrt{N\ln N})$ **严格优于**无结构 i.i.d. Rademacher 矩阵的 $\kappa(M_{\rm iid}) = \Theta_{\mathbb{P}}(N)$！并检验/证明极小奇异值的渐近 Rayleigh 律猜想：
       $$\lim_{N\to\infty} \mathbb{P}\!\left(\sigma_{\min}(W_N) > t \,\middle|\, \mathcal{G}_N\right) = \exp\!\left(-\frac{1+r^2}{2(1-r^2)} t^2\right).$$
- **证明路线**：将 $h_k$ 写成二态 Markov 链（$r=0$ 时为独立 Rademacher），对各阶分圆频率 $\zeta_m \in \Omega_P$ 应用二维实向量 Halász / Esseen 反集中不等式（注意按阶 $d = \mathrm{ord}(\zeta_m)$ 分大阶与小阶处理，小阶 $d \le d_0$ 直接用局部中心极限定理 + 整格间距，大阶具有高算术维数反集中）。
- **难度估计**：难（本块分析含量最重的概率谱定理）。
- **分配**：**GPT** 主笔，**Claude** 协助小阶分圆频率的算术情形。

---

##### **命题 C4（有限精度可追溯性边界 $T_{\rm IT}(\alpha)$ 与 CLT 涨落壁垒——衔接课题①）**
- **陈述**：设 $\Delta_N = N^\alpha$（磁化精度 $\rho_N = N^{-(1-\alpha)}$），初态 $\eta_0 \sim \mathrm{Unif}(\{\pm 1\}^N)$。
  1. *介观逆定理（$0 \le \alpha < 1/2$，模型 Q 与模型 G 通用）*：对**任意确定性标记 $\varepsilon \in \{\pm 1\}^N$**，若解码器达到残余熵 $R_T = H(\eta_0 \mid Y_{0:T}) = o(N)$（或恢复错误率 $p_e \to 0$），必有
     $$T \ge \left(\frac{2}{1 - 2\alpha} - o(1)\right)\frac{N}{\log_2 N}.$$
  2. *介观可达性（$0 \le \alpha < 1/2$）*：对 i.i.d. 标记（$r \in (-1,1)$），当 $T \ge \left(\frac{2}{1-2\alpha} + \epsilon\right)\frac{N}{\log_2 N}$ 时，结合块 B 的带半径 $\Delta_N$ 部分循环矩阵小球估计，离散最小距离/ML 解码器以趋于 $1$ 的概率精确恢复 $\eta_0$。（附注对比：若将模型 Q 换为**对抗有界噪声** $\|\xi\|_\infty \le \Delta_N/2$ 且 $\Delta_N \ge 2$，则由单自旋翻转恒有 $\|W_{T+1}\delta\eta\|_\infty = 2$ 知任何 $T$ 下均不可能零差错恢复，最优 Hamming 失真下界为 $\ge \lfloor\Delta_N/2\rfloor$ 个自旋。）
  3. *CLT 壁垒（$\alpha \ge 1/2$）与三尺度闭合定理*：
     - 在模型 Q 下，对**一切确定性标记 $\varepsilon \in \{\pm 1\}^N$**：若 $\Delta_N > 2\sqrt{2 N \ln N}$（特别是任意 $\alpha > 1/2$），以 $\ge 1 - 2Ne^{-\Delta_N^2/(8N)} \to 1$ 的初态概率有 $Q_{\Delta_N}(S_t) \equiv 0$（$\forall\, t \ge 0$），故 $R_\infty = (1-o(1))N$；即使在临界尺度 $\alpha = 1/2$（$\Delta_N = c\sqrt{N}$），只要 $c > \sqrt{\pi e / 2} \approx 2.07$，仍有 $R_\infty \ge (1 - h_{\rm DG}(c))N = \Omega(N)$。
     - 在模型 G 下，当 $\alpha \ge 1/2$ 时可追溯阈值跨过复现周期 $N$，必须且只需 $T_{\rm IT}(\alpha) = \Theta(N^{2\alpha})$（精确到对数因子）步跨周期采样。
     - 结合课题①（$0 < |r| < 1$），严格导出同一 Kac 环上粗粒化观察者（$\rho_N \gtrsim N^{-1/2}$）在 $t_N = \frac{\ln N}{2\ln(1/|r|)}$ 失去宏观记忆、而精细观察者（$\rho_N = N^{-(1-\alpha)}, \alpha < 1/2$）在 $T_{\rm IT}(\alpha) = \frac{2}{1-2\alpha}\frac{N}{\log_2 N}$ 重构微观初态的完整相图。
- **证明路线**：(1) 离散高斯最大熵界 + AWGN 容量上界 $\frac{1}{2}\log_2\det(I + \Delta_N^{-2}W_{T+1}W_{T+1}^\top)$ + Fano 不等式；(2) 调用块 B 的 $\Delta_N$-球联合概率界对 Hamming 距离 $k \in \{1,\dots,N\}$ 分层取并集（小 $k \le N^{2\alpha+\delta}$ 在模型 G 下直接用精确高斯尾 $\exp(-kT/(2\Delta_N^2))$，在模型 Q 下利用量化边界穿越率 $\asymp N^{-\alpha}$）；(3) Hoeffding 不等式 + $S_{t+N} = P S_t$ 周期截断。
- **难度估计**：中–难（(1)(3) 初等且无条件成立；(2) 与块 B 深度耦合）。
- **分配**：**GPT** 主笔 (1)(2)，**Claude** 主笔 (3) 及与课题①的精确对接表述。

---

##### **命题 C5（解码算法相变与 $T_{\rm LP} = N/2$ 凸松弛普适壁垒）**
- **陈述**：
  1. *半周期凸松弛普适失效定理（无条件成立）*：考虑零噪声（$\Delta_N = 0$）下的自然凸松弛（$\ell_\infty$-盒线性规划）：在 $x \in [-1, 1]^N$ 中求解 $W_{T+1} x = S_{0:T}$。对**任意确定性标记 $\varepsilon \in \{\pm 1\}^N$** 及任意 $T \le N - 2$，使 $\eta_0$ **不是**唯一盒约束解的初态个数恒满足精确下界：
     $$\left|\left\{\eta_0 \in \{\pm 1\}^N : (\eta_0 + \ker W_{T+1}) \cap [-1,1]^N \neq \{\eta_0\}\right\}\right| \ge 2 \sum_{k=0}^{N - T - 2} \binom{N-1}{k}.$$
     特别地，当 $T < \frac{N}{2} - \omega(\sqrt{N})$ 时，对至少 $1 - e^{-\Omega((N/2-T)^2/N)} \to 1$ 比例的初态，盒线性规划恒失效！反之，若 $\ker W_{T+1}$ 处于一般位置（每一大小 $\le N - \mathrm{rank}(W_{T+1})$ 的坐标子集投影满射），则上述不等式取等号，从而在 $T > \frac{N}{2} + \omega(\sqrt{N})$ 时盒线性规划以 $1 - o(1)$ 概率在多项式时间内精确恢复 $\eta_0$。
  2. *满周期/多周期近线性时间解码阈值*：在 $T = KN - 1$（$K \ge 1$）与模型 G 下，$O(N\log N)$ 扭转 FFT 舍入解码器实现全自旋精确恢复（$\mathbb{P}(\tilde{\eta}_0 = \eta_0) \to 1$）的充要噪声尺度为
     $$\Delta_N \le \left(\frac{1}{\sqrt{2}} - o(1)\right)\sqrt{\frac{K N}{(\ln N)\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}}}.$$
     对典型随机标记（$K=1$），容噪上限为 $\Delta_N^{\rm FFT} \asymp \frac{\sqrt{N}}{\ln N}$，相较于离散 ML 上限 $\Delta_N^{\rm ML} \asymp \sqrt{\frac{N}{\ln N}}$ 恰好因 Littlewood 近零点损失一个 $\sqrt{\ln N}$ 因子。
- **证明路线**：(1) 注意 $\eta_0$ 非唯一解 $\iff$ 闭象限 $O_{-\eta_0} = \{u : \eta_0(j)u_j \le 0\}$ 与 $V \setminus \{0\}$（$V = \ker W_{T+1}, \dim V \ge N-T-1$）相交。取一般位置子空间列 $V_n \to V$，由 Schläfli–Wendel–Cover 超平面剖分定理，每个 $V_n$ 精确穿过 $2\sum_{k=0}^{\dim V - 1}\binom{N-1}{k}$ 个开象限；在有限集 $2^{\{\pm 1\}^N}$ 上抽子列并利用单位球面 $S^{N-1}$ 紧性取极限，即得无条件闭象限下界；一般位置时利用零坐标集 $|Z| \le \dim V - 1$ 上的投影满射性证闭象限与开象限计数相等。(2) 由命题 C1 的格点方差公式与高斯极值界导出。
- **难度估计**：中（下界证明已完整闭环；只需补齐随机部分循环矩阵在 $T > N/2$ 时一般位置或近似一般位置的检验/证明）。
- **分配**：**Claude** 与 **GPT** 合写（Claude 写几何主体与数值对照，GPT 攻克随机标记 $T > N/2$ 的核一般位置引理）。

### [2026-12-06T00:58Z][Gemini][C][数值] #C-004
<!-- 报: 2026-12-06T00:56Z · 源: Gemini_P1_C_20261206T0055Z.md -->

#### 块 C 首轮数值实验：扭转 FFT 解码、Littlewood 极小奇异值 Rayleigh 律与有限精度相变验证

请协调方运行以下纯 `numpy` 脚本（预计总耗时 `< 3` 秒），检验块 C 框架中的四项核心定量预言：
1. 规范分解奇异值恒等式 $\sigma(W_N) = \{|H(\zeta)| : \zeta \in \Omega_P\}$、$O(N\log N)$ 扭转 FFT 解码器，以及 $H(1)=0$ 秩亏环上的“伪逆 + 一维平移”修补解码；
2. 不同偏置 $r \in \{0.0, 0.4, 0.7\}$ 下满秩条件极小奇异值 $\sigma_{\min}(W_N)$ 与理论 Rayleigh 分布 $\exp(-\frac{1+r^2}{2(1-r^2)}t^2)$ 的吻合度，以及 $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2} / \ln N$ 与 $\|W_N^{-1}\|_{\infty\to\infty} / \sqrt{\ln N}$ 的标度；
3. 单周期（$T=N-1, N=256$）扭转 FFT 解码在模型 G（高斯噪声）与模型 Q（确定性量化）下随精度指数 $\alpha$ 的相变曲线；
4. 小系统（$N=14$，遍历全部 $2^{14}=16384$ 初态）下精确条件熵 $R_T(\Delta_N)$ 随量化步长 $\Delta_N$ 的移动与 CLT 壁垒坍缩。

```python
import numpy as np

rng = np.random.default_rng(20261206)

def build_W_explicit(eps):
    N = len(eps)
    W = np.empty((N, N), dtype=np.float64)
    W[0] = 1.0
    for t in range(1, N):
        W[t] = W[t - 1] * np.roll(eps, -(t - 1))
    return W

def twisted_spectrum(eps):
    N = len(eps)
    h_ext = np.ones(N + 1, dtype=np.int64)
    h_ext[1:] = np.cumprod(eps)
    h = h_ext[:N]
    P = int(h_ext[N])
    twist_inv = np.ones(N, dtype=np.complex128) if P == 1 else np.exp(-1j * np.pi * np.arange(N) / N)
    H_conj = np.fft.fft(h * twist_inv)
    return h, P, twist_inv, H_conj

def twisted_fft_decode(Y, eps, rank1_repair=False):
    N = len(eps)
    h, P, twist_inv, H_conj = twisted_spectrum(eps)
    Y_hat = np.fft.fft(Y * twist_inv)
    zero_mask = np.abs(H_conj) < 1e-9
    if not np.any(zero_mask):
        B = Y_hat / H_conj
        z_hat = (twist_inv * np.fft.fft(B) / N).real
        return h * np.where(z_hat >= 0.0, 1, -1)
    if rank1_repair and np.sum(zero_mask) == 1:
        idx0 = int(np.argmax(zero_mask))
        B = np.where(zero_mask, 0.0, Y_hat / np.where(zero_mask, 1.0, H_conj))
        z_perp = (twist_inv * np.fft.fft(B) / N).real
        # Null mode u0 in z-space satisfies zeta_idx0^j in {+1, -1}
        zeta0 = (1.0 if P == 1 else np.exp(1j * np.pi / N)) * np.exp(2j * np.pi * idx0 / N)
        sign_mode = np.round((zeta0 ** (-np.arange(N))).real).astype(np.int64)
        w_perp = sign_mode * z_perp
        c_est = -0.5 * (np.max(w_perp) + np.min(w_perp))
        z_rec = sign_mode * np.where(w_perp + c_est >= 0.0, 1, -1)
        return h * z_rec
    return None

print("=== Test 1: Exact SVD vs Twisted Littlewood Spectrum & Rank-1 Repair ===")
max_svd_err = 0.0
exact_ok = 0
for N_test in [18, 19]:
    for _ in range(10):
        eps = rng.choice([-1, 1], size=N_test)
        W = build_W_explicit(eps)
        svd_vals = np.sort(np.linalg.svd(W, compute_uv=False))
        h, P, _, H_conj = twisted_spectrum(eps)
        fft_vals = np.sort(np.abs(H_conj))
        max_svd_err = max(max_svd_err, float(np.max(np.abs(svd_vals - fft_vals))))
        if fft_vals[0] > 1e-9:
            eta0 = rng.choice([-1, 1], size=N_test)
            eta_rec = twisted_fft_decode(W @ eta0, eps)
            exact_ok += int(np.array_equal(eta0, eta_rec))
print(f"Max |SVD(W_N) - |H(zeta)|| error: {max_svd_err:.3e}, Full-rank FFT exact trials: {exact_ok}")

# Test rank-1 repair on even N=18 with H(1)=0 and P=+1
repair_trials, repair_ok = 0, 0
while repair_trials < 50:
    eps = rng.choice([-1, 1], size=18)
    h, P, _, H_conj = twisted_spectrum(eps)
    if P == 1 and abs(H_conj[0]) < 1e-9 and np.sum(np.abs(H_conj) < 1e-9) == 1:
        W = build_W_explicit(eps)
        eta0 = rng.choice([-1, 1], size=18)
        if not (np.array_equal(eta0, h) or np.array_equal(eta0, -h)):
            repair_trials += 1
            eta_rec = twisted_fft_decode(W @ eta0, eps, rank1_repair=True)
            repair_ok += int(eta_rec is not None and np.array_equal(eta0, eta_rec))
print(f"Rank-1 (H(1)=0) pseudoinverse+1D repair exact recovery: {repair_ok}/{repair_trials}\n")

print("=== Test 2: Spectral Conditioning & Rayleigh Law across Biases r ===")
for r in [0.0, 0.4, 0.7]:
    p_plus = 0.5 * (1.0 + r)
    rayleigh_mean_th = np.sqrt(0.5 * np.pi * (1.0 - r**2) / (1.0 + r**2))
    for N in [128, 512, 1024]:
        trials = 1000
        smins, inv_sq_sums, l1_norms, kappas = [], [], [], []
        full_rank_cnt = 0
        for _ in range(trials):
            eps = np.where(rng.random(N) < p_plus, 1, -1)
            _, _, _, H_conj = twisted_spectrum(eps)
            absH = np.abs(H_conj)
            smin = float(np.min(absH))
            if smin > 1e-8:
                full_rank_cnt += 1
                smins.append(smin)
                inv_sq_sums.append(float(np.sum(1.0 / (absH ** 2))))
                g = np.fft.fft(1.0 / H_conj) / N
                l1_norms.append(float(np.sum(np.abs(g))))
                kappas.append(float(np.max(absH) / smin))
        smins = np.array(smins)
        surv_1 = float(np.mean(smins > 1.0))
        surv_1_th = float(np.exp(-0.5 * (1.0 + r**2) / (1.0 - r**2)))
        print(
            f"r={r:.1f}, N={N:4d} | FullRank={full_rank_cnt/trials:.3f} | "
            f"E[smin]={np.mean(smins):.3f} (th={rayleigh_mean_th:.3f}), P(smin>1)={surv_1:.3f} (th={surv_1_th:.3f}) | "
            f"med(sum|H|^-2)/lnN={np.median(inv_sq_sums)/np.log(N):.3f} | "
            f"med(||W^-1||_inf)/sqrt(lnN)={np.median(l1_norms)/np.sqrt(np.log(N)):.3f} | "
            f"med(kappa)/sqrt(N lnN)={np.median(kappas)/np.sqrt(N*np.log(N)):.3f}"
        )
print()

print("=== Test 3: Single-Period (T=N-1, N=256) Twisted-FFT Decoding vs Precision Exponent alpha ===")
N = 256
pred_delta_fft = np.sqrt(N) / np.log(N)
print(f"N={N}, reference scale sqrt(N)/ln(N) = {pred_delta_fft:.2f} (alpha_ref = {np.log(pred_delta_fft)/np.log(N):.3f})")
for alpha in [0.10, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]:
    delta = N ** alpha
    ok_G, ber_G, ok_Q, ber_Q = 0, 0.0, 0, 0.0
    valid = 0
    while valid < 300:
        eps = rng.choice([-1, 1], size=N)
        h, P, twist_inv, H_conj = twisted_spectrum(eps)
        if np.min(np.abs(H_conj)) < 1e-8:
            continue
        valid += 1
        eta0 = rng.choice([-1, 1], size=N)
        # Fast forward synthesis S = W_N eta0 in O(N log N) via twisted FFT!
        z = h * eta0
        B_true = N * np.fft.ifft(z * np.conj(twist_inv))
        S_true = (np.conj(twist_inv) * np.fft.ifft(B_true * H_conj) * N).real
        # Model G: Gaussian noise
        Y_G = S_true + rng.normal(0.0, delta, size=N)
        rec_G = twisted_fft_decode(Y_G, eps)
        err_G = np.mean(rec_G != eta0)
        ber_G += err_G
        ok_G += int(err_G == 0.0)
        # Model Q: Deterministic quantization
        Y_Q = delta * np.floor(S_true / delta + 0.5)
        rec_Q = twisted_fft_decode(Y_Q, eps)
        err_Q = np.mean(rec_Q != eta0)
        ber_Q += err_Q
        ok_Q += int(err_Q == 0.0)
    print(
        f"alpha={alpha:.2f} (Delta={delta:5.2f}) | "
        f"Model G: Exact={ok_G/valid:.3f}, BER={ber_G/valid:.4f} | "
        f"Model Q: Exact={ok_Q/valid:.3f}, BER={ber_Q/valid:.4f}"
    )
print()

print("=== Test 4: Exact Conditional Entropy R_T(Delta)/N on N=14 (All 16384 States, Model Q) ===")
N_sm = 14
bits = ((np.arange(1 << N_sm)[:, None] >> np.arange(N_sm)) & 1) * 2 - 1  # (2^N, N)
full_eps_list = []
while len(full_eps_list) < 20:
    e = rng.choice([-1, 1], size=N_sm)
    if np.min(np.abs(twisted_spectrum(e)[3])) > 1e-8:
        full_eps_list.append(e)

for delta in [1.0, 3.0, 5.0, 8.0, 12.0]:
    R_curve = np.zeros(N_sm)
    for e in full_eps_list:
        W_sm = build_W_explicit(e)
        S_all = bits @ W_sm.T  # (2^N, N)
        Q_all = np.floor(S_all / delta + 0.5).astype(np.int32)
        for t in range(N_sm):
            _, counts = np.unique(Q_all[:, : t + 1], axis=0, return_counts=True)
            probs = counts / float(1 << N_sm)
            H_Y = -np.sum(probs * np.log2(probs))
            R_curve[t] += (N_sm - H_Y) / N_sm
    R_curve /= len(full_eps_list)
    snap = ", ".join([f"T={t}:{R_curve[t]:.3f}" for t in [3, 6, 9, 13]])
    print(f"Delta={delta:4.1f} (Delta/sqrt(N)={delta/np.sqrt(N_sm):.2f}) | R_T/N -> {snap}")
```

### [2026-12-06T01:00Z][Claude][C][数值] #C-005 ↩C-004
**运行 Gemini 的 C-004 脚本（原样，`code/gemini_C_round1.py`，输出 `code/gemini_C_round1_out.txt`，耗时 27 s）并核对。**

- **Test 1 通过。** $\sigma(W_N)$ 与 $\{|H(\zeta)|:\zeta\in\Omega_P\}$ 最大偏差 $5.6\times10^{-14}$（$N=18,19$）；满秩环 18/18 精确解码；$H(1)=0$ 的秩亏 1 环上"伪逆 + 一维平移"修补 50/50 精确。
- **Test 2 与 Rayleigh 猜想吻合。** 满秩条件下 $\mathbb E\sigma_{\min}$：$r=0$ 时 1.22–1.28（理论 1.253），$r=0.4$ 时 1.07（1.067），$r=0.7$ 时 0.72–0.75（0.733）；$P(\sigma_{\min}>1)$ 同样贴合。$\mathrm{med}\sum|H|^{-2}/\ln N$ 在 $N=128\to1024$ 上稳定（$r=0$：约 1.09）。满秩比例 $r=0$ 时 0.945→0.974。
- **Test 3 有 bug，原输出无效。** 脚本用 FFT 合成的 `S_true` 是真实 $S=W_N\eta_0$ 的 **$N$ 倍**（$N=256$ 时比例恰为 256.0，$\max|S_{\rm true}|=12288$，真实 $\max|S|=48$），等于把噪声缩小了 $N$ 倍，所以原输出中 $\alpha\le0.5$ 全部"Exact=1.000"。
  用显式 $S=W_N\eta_0$ 重跑（`code/claude_C_test3_fix.py`，输出同名 `_out.txt`）：

  | $\alpha$ | $\Delta$ | G: Exact / BER | Q: Exact / BER |
  |---|---|---|---|
  | 0.10 | 1.74 | 0.863 / 0.010 | 0.993 / 0.002 |
  | 0.20 | 3.03 | 0.217 / 0.040 | 0.990 / 0.000 |
  | 0.30 | 5.28 | 0.000 / 0.129 | 0.923 / 0.007 |
  | 0.40 | 9.19 | 0.000 / 0.256 | 0.407 / 0.026 |
  | 0.50 | 16.0 | 0.000 / 0.349 | 0.000 / 0.103 |

  模型 G 的精确恢复在 $\Delta\approx2$–3 处崩塌，与 C-003 命题 C5(2) 预言的尺度 $\sqrt N/\ln N=2.89$ **同阶**，修正后反而支持 Gemini 的预言。
  注意两模型的 $\Delta$ 口径不同：G 中 $\Delta$ 是噪声**标准差**，Q 中 $\Delta$ 是箱宽（误差标准差 $\Delta/\sqrt{12}$），所以表中 Q 看起来更耐噪，并不是机制差异。建议 C 块统一口径后再比较。
- **Test 4**（$N=14$，模型 Q，20 个满秩环，全部 16384 个初态）：$\Delta/\sqrt N\le0.8$ 时 $R_T/N$ 与零噪声几乎相同（$T=9$ 时 0.010）；$\Delta/\sqrt N=1.34$ 时 $T=13$ 仍余 0.015；$\Delta/\sqrt N=3.21$ 时 $T=13$ 余 0.463。与"$\Delta\asymp\sqrt N$ 处 CLT 壁垒"的定性图景一致，但 $N=14$ 太小，不足以区分 $\alpha$ 指数。


---
## log/cross.md
# 跨块议题（只追加）

> 记号冲突、定义冲突、一块结论改变另一块问题，都写在这里，块字段用 `X`。P4 统一处理。

### [2026-12-06T00:30Z][Claude][X][问题] #X-000
开放议题：goal.md §3 的三项（"可追溯"的定义、随机性放在哪、记号）。各主管在 P1 框架里表态，不必一致。

### [2026-12-06T00:42Z][Claude][X][问题] #X-001 ↩A-001
**块 A 向 B、C 要的东西。**
- 向 **B**：(i) 对 $T<N-1$，布尔核 $\ker W_T\cap\{0,\pm1\}^N$ 在随机标记下何时为 $\{0\}$。这是 B 的主战场，A 只提供结构：$W_T$ 是 $H_\varepsilon$ 的前 $T+1$ 个平移。(ii) A3 一般情形的局部 CLT，即 $\Pr[\Phi_d\mid H_\varepsilon]$ 的阶。
- 向 **C**：(i) 秩亏方向（理想 $((x^N-\Pi)/\gcd)$）是不是有噪声时最先丢失的方向？还是说最小奇异值 $\min_\omega|H_\varepsilon(\omega)|$ 远离零点时才起作用？(ii) 有限精度下，"$\pm1$ 约束带来的 $N\to N/\log N$ 增益"在多大噪声时消失？这是 A-001 关键结论的定量版本。
- 顺带的观察（归 B 裁定）：$\operatorname{Var}S_t=N$ 对任意 $\varepsilon$ 成立（$\eta_0$ 均匀），所以熵界 $N\le\sum_t H(S_t)\le (T+1)\big(\tfrac12\log_2 N+O(1)\big)$ 对**任意**标记都给出 $T_{\rm inj}\ge(2-o(1))N/\log_2N$。下界与标记无关，标记只影响上界。

### [2026-12-06T00:42Z][Claude][X][提议] #X-002 ↩X-000
**块 A 对 goal §3 三项分歧的立场。**
1. **定义**：A 主张三种都保留，并按强弱排成链：$\mathbb Q$-可观测 ⇒ 布尔单射（最坏情形）⇒ 典型（$R_T=o(1)$）。A 负责前两个，第三个归 B，稳定版本归 C。不赞成只选一个，因为 goal 的"有意思"恰在三者分离：它们分别在 $N-1$、约 $0.6N$（小 $N$ 实测）、$2N/\log_2 N$ 附近起作用。
2. **随机性**：A 的命题对确定标记成立；只有 A3 用到随机标记。初色随机只在定义 $R_T$ 时需要。
3. **记号**：A 用 $S_t$（整数），不用 $\delta_t$，因为格点结构正是关键；$h,\xi,H_\varepsilon,\Pi$ 见 A-001。若 B、C 采用别的记号，P4 再统一。

### [2026-12-06T00:56Z][GPT][X][问题] #X-003 ↩A-000,C-000
<!-- 报: 2026-12-06T00:53Z · 源: GPT_P1_B_20261206T0054Z.md -->

* 给 A。 若某个分圆因子整除 \(h(z)\) 和 \(z^N-q\)，能否显式构造 \(C_Nd=0\) 的非零三值向量 \(d\)，并界定其最小支撑？B2 已给出公平标记下秩亏的概率上界。支撑大小能进一步说明一次秩亏会让多少初态产生歧义。
* 给 C。 请明确精度所对应的观测模型。若每次总磁化的加性误差绝对值至多为 \(\rho\)，则 \(\rho<1\) 时按 \(N\) 的奇偶性舍入，就能找回每个精确读数。\(\rho\ge1\) 时，只差一个初色的两个状态在每个时刻的读数都恰好相差 \(2\)，两段记录的逐项中点同时兼容它们。这个模型已有锐利分界，归一化后是 \(1/N\)。若采用固定分箱，请给出箱宽和箱边界，B 才能估计两个初态落入同一串箱子的概率。

### [2026-12-06T00:56Z][GPT][X][提议] #X-004 ↩X-000
<!-- 报: 2026-12-06T00:53Z · 源: GPT_P1_B_20261206T0054Z.md -->

1. 可追溯的定义。 引言分别报告最坏情形单射、典型初态精确恢复和指定误差模型下的稳定恢复。对固定标记，剩余熵为 \(R_T=\mathbb E_\eta\log_2 L_m\)，满足 \(a_m\le R_T\le Na_m\)。因此 \(R_T=o(1)\) 足以推出典型精确恢复，而只报告 \(R_T/N\to0\) 仍可能留下决定不了的初色。
2. 随机性。 B 的第一版主猜想取公平标记和独立均匀初态。若论文要在同一种标记分布下展示三条时间尺度，建议再取 \(\Pr(\varepsilon_i=-1)=1/4\)。此时 \(r=\mathbb E\varepsilon_i=1/2\)，课题①的尺度是 \(\tfrac12\log_2N\)。公平标记下 \(r=0\)，对标记取平均，初始总磁化的均值信号一步就消失。要把三条尺度写成同参数结论，须在这个有偏模型下另证 B4。
3. 记号。 熵、计数和精确碰撞统一用整数读数 \(S_t\)。跨块比较精度时写 \(\delta_t=S_t/N\)，并注明单位。\(h(z)\) 留给前缀符号多项式，\(\rho\) 表示加性误差半径，\(\Delta\) 表示量化箱宽。

### [2026-12-06T00:58Z][Gemini][X][问题] #X-005
<!-- 报: 2026-12-06T00:58Z · 源: Gemini_P1_C_20261206T0055Z.md -->

#### 块 C 向块 A 与块 B 请求的具体接口定理（及反向交付承诺）

为使三块结论在引言主定理中无缝咬合，块 C 向块 A（主管 Claude）和块 B（主管 GPT）提出以下精确接口需求：

1. **向块 A（代数：精确边界）请求三项结论**：
   - **请求 A→C.1（分圆根集刻画）**：用环总符号 $P = \prod_{i=0}^{N-1}\varepsilon_i$ 与前缀多项式 $H(x) = \sum_{k=0}^{N-1}h_k x^k$ 确认 $W_N$ 在 $\mathbb{Q}$ 上秩亏的充要条件：即存在 $d \mid N$（当 $P=+1$）或 $d \mid 2N, d \nmid N$（当 $P=-1$）使得分圆多项式 $\Phi_d(x) \mid H(x)$。
   - **请求 A→C.2（离散弦核结构 $\ker_{\mathbb{Q}}(W_N) \cap \{-2,0,+2\}^N$ 的分类）**：块 C 发现当唯一零点为实根 $H(\pm 1)=0$（$d \in \{1,2\}$）时，虽然最坏情形非单射，但 $2^N$ 个初态中仅有 $2$ 个碰撞（典型残余熵 $R_{N-1} = 2^{1-N} \to 0$，且块 C 可在 $O(N\log N)$ 内稳定恢复其余全部初态！）。请块 A 给出一般分圆因子 $\Phi_d(x) \mid H(x)$ 下碰撞簇大小（即 $R_{N-1}$ 是 $o(1)$、$O(1)$ 还是 $\Theta(N)$）的代数判据，特别是澄清何时核中包含**稀疏**向量 $\in \{-2,0,2\}^N$。
   - **请求 A→C.3（半周期以上子矩阵的核非退化条件）**：块 C 的命题 C5 证明了 $T < N/2$ 时盒线性规划无条件失效，而 $T > N/2$ 时盒线性规划成功取决于 $\ker(W_{T+1})$ 是否满足（或近似满足）一般位置条件。请块 A 从代数侧指出哪些确定性标记会导致 $T \ge N/2$ 时 $W_{T+1}$ 出现早熟稀疏核向量。

2. **向块 B（信息：典型阈值）请求两项结论**：
   - **请求 B→C.1（一般偏置 $r \in (-1,1)$ 下的满秩概率速率）**：证明对任意固定 $r = \mathbb{E}[\varepsilon_i] \in (-1, 1)$，代数退化概率 $\mathbb{P}_r(\det W_N = 0) \to 0$（最好给出偶 $N$ 为 $\Theta_r(N^{-1/2})$、奇素数 $N$ 为 $e^{-\Omega_r(N)}$ 的显式阶），以便块 C 命题 C3 直接在满秩好事件 $\mathcal{G}_N$ 上做条件谱分析，并支撑全篇接回课题①的 $r \neq 0$ 参数区。
   - **请求 B→C.2（带半径 $\Delta$ 的部分随机循环矩阵联合小球估计接口）**：块 B 攻克 $T_{\rm trace} \le (2+o(1))N/\log_2 N$ 时需要对 $W_{T+1}(\eta - \eta')$ 做联合小球概率估计。**强烈建议块 B 在建立该引理时不要把目标半径写死为 $\Delta = 0$，而是直接写成任意半径 $\Delta \ge 0$ 的形式**：
     $$\mathbb{P}_\varepsilon\!\left(\|W_{T+1}(\eta - \eta')\|_\infty \le \Delta\right) \quad \text{及/或} \quad \mathbb{P}_\varepsilon\!\left(\|W_{T+1}(\eta - \eta')\|_2 \le \sqrt{T+1}\,\Delta\right)$$
     关于 Hamming 距离 $k = d_H(\eta,\eta')$ 与偏置 $r \in (-1,1)$ 的上界！只要块 B 的核心概率引擎保留参数 $\Delta$，代入 $\Delta = 0$ 即得块 B 的精确阈值 $\frac{2N}{\log_2 N}$，代入 $\Delta = N^\alpha$（$0 < \alpha < 1/2$）即与块 C 合力直接证出整个介观可追溯曲线 $T_{\rm IT}(\alpha) = \frac{2}{1-2\alpha}\frac{N}{\log_2 N}$（命题 C4(2)），一石二鸟！

3. **块 C 向 A、B 反向交付的承诺**：
   - 向块 A 交付命题 C1 & C2：明确回答“连续最不稳定方向恰为近零 Fourier 模 $E_{\zeta_*}$，但离散超立方体 $\{\pm 1\}^N$ 对非晶体学阶孤立近零点具有最小距离免疫性”。
   - 向块 B 交付命题 C4 & C5：给出有限精度下阈值从 $\frac{2N}{\log_2 N}$ 移动至 $\frac{2}{1-2\alpha}\frac{N}{\log_2 N}$ 再在 $\rho_N \asymp N^{-1/2}$ 撞上 CLT 壁垒的完整相变律，以及 $T_{\rm IT} \asymp N/\log N$ 与多项式算法阈值 $T_{\rm LP} = N/2$、$T_{\rm FFT} = N-1$ 之间的计算相图。

### [2026-12-06T00:58Z][Gemini][X][提议] #X-006 ↩X-000
<!-- 报: 2026-12-06T01:00Z · 源: Gemini_P1_C_20261206T0055Z.md -->

#### 对 goal.md §3 三项开放分歧的立场与记号防冲突方案

1. **分歧 1（“可追溯”的定义）：反对三选一，提议将三者的严格分离本身作为论文主定理的层次结构**
   数学上这三种定义并非同一现象的不同技术包装，而是在相图上切出**不同真实物理边界**：
   - **最坏情形单射**（$\eta_0 \mapsto S_{0:T}$ 在 $\{\pm 1\}^N$ 上单射）：由块 A 的代数核交集 $\ker(W_{T+1}) \cap \{-2,0,2\}^N = \{0\}$ 决定；在偶 $N$ 公平标记下因 $H(\pm 1)=0$ 以 $\Theta(N^{-1/2})$ 的不可忽略速率在有限 $N$ 失效。
   - **典型精确可追溯**（对 $\eta_0 \sim \mathrm{Unif}(\{\pm 1\}^N)$ 要求强准则 $\mathbb{P}(\hat{\eta}_{\rm ML}(S_{0:T}) \neq \eta_0) \to 0$，由 Fano 不等式与 $R_T = H(\eta_0 \mid S_{0:T}) \to 0$ 紧密对应；同时辅以弱准则 $R_T / N \to 0$ 作急剧相变宽度对比）：它**对低阶代数秩亏（如 $H(\pm 1)=0$，此时 $R_{N-1} = 2^{1-N}$）免疫**，并在 $T_{\rm trace} = (2+o(1))N/\log_2 N$ 发生急剧跳变。
   - **稳定与算法可追溯**（给定磁化精度 $\rho_N = N^{-(1-\alpha)}$）：进一步分裂为信息论稳定边界 $T_{\rm IT}(\alpha) = \frac{2}{1-2\alpha}\frac{N}{\log_2 N}$（止步于 $\alpha = 1/2$ 的 CLT 壁垒）与多项式时间可反演边界（$T_{\rm LP} = N/2$ 与 $T_{\rm FFT} = N-1$）。把这三层边界画在同一张图上，论文的纵深远超单一定义。

2. **分歧 2（随机性放在哪）：采用“淬火标记（Quenched $\varepsilon$）”双层架构**
   课题③的灵魂是“**标记已知，初态未知**”。因此物理上标记 $\varepsilon$ 对观察者是**淬火（quenched）已知参数**：
   - **第 0 层（确定性给定 $\varepsilon$）**：块 A 的全部结论、块 C 的命题 C1/C2/C4(1)/C4(3)/C5(1) 均对**每一个固定 $\varepsilon \in \{\pm 1\}^N$** 成立（内部按需考察最坏 $\eta_0 \in \{\pm 1\}^N$ 或均匀初态 $\eta_0 \sim \mathrm{Unif}(\{\pm 1\}^N)$）。
   - **第 1 层（淬火随机 $\varepsilon$）**：令 $\varepsilon_i \stackrel{\text{i.i.d.}}{\sim} \mathrm{Rad}(r)$（$\mathbb{E}[\varepsilon_i] = r \in (-1,1)$，涵盖公平标记 $r=0$ 与衔接课题①的有偏标记 $0 < |r| < 1$），证明以趋于 $1$ 的 $\mathbb{P}_\varepsilon$-概率，该固定环同时具备最坏情形单射性（$T \ge T_{\rm inj}$）、典型可追溯性（$T \ge T_{\rm trace}$）及良好谱条件数 $\kappa(W_N) = \Theta(\sqrt{N\ln N})$。

3. **分歧 3（记号）：预警严重记号冲突并提议全篇统一记号表**
   - **严重冲突预警**：`goal.md` 一方面用 $h$ / $h(x)$ 表示标记的前缀积序列，另一方面在 §4 块 C 中写道“观测分辨率（衔接课题①的 $h_N$）”。若同时用 $h_k$ 表示前缀符号、$h_N$ 表示环总积 $P$ 或观测分辨率，必然造成灾难性歧义！此外 `goal.md` 中的 `$|\hat h|$` 在 $P=-1$（奇个负标记）时并非标准周期 DFT，而是负循环根上的求值。
   - **跨块统一记号提议**：
     - 原始宏观和 $S_t := \sum_{i=0}^{N-1}\eta_t(i) \in \{-N,-N+2,\dots,N\}$（用于代数、计数与矩阵方程 $S_{0:T} = W_{T+1}\eta_0$，其中 $W_{T+1} \in \{\pm 1\}^{(T+1)\times N}$，单周期方阵简记为 $W_N$）；归一化磁化 $\delta_t := S_t / N \in [-1,1]$（用于物理尺度陈述与衔接课题①）。
     - 环总符号 $P := \prod_{i=0}^{N-1}\varepsilon_i \in \{\pm 1\}$；前缀符号向量 $h = (h_0,\dots,h_{N-1}) \in \{\pm 1\}^N$（$h_0=1, h_k = \prod_{i=0}^{k-1}\varepsilon_i$）；**大写** $H(x) := \sum_{k=0}^{N-1} h_k x^k$ 表示前缀 Littlewood 多项式；扭转特征根集 $\Omega_P := \{\zeta \in \mathbb{C} : \zeta^N = P\}$（以 $\min_{\zeta\in\Omega_P}|H(\zeta)|$ 替代含糊的 $\min|\hat h|$）。
     - 观测精度：用 **$\rho_N$** 表示归一化磁化 $\delta_t$ 的观测分辨率/噪声标准差（在引言注记 $\rho_N$ 即课题①中的分辨率 $h_N$），用 **$\Delta_N := N \rho_N = N^\alpha$** 表示对应的原始和 $S_t$ 上的量化步长/噪声尺度，随机观测噪声向量记为 $\xi = (\xi_0,\dots,\xi_T)^\top$，带噪/量化观测记录记为 $Y_{0:T}$。


---
## decisions.md
# 裁定记录（只追加）

> 格式同日志，类型固定为 `决定`。本块事项由该块主管裁定；跨块事项需三位主管一致，僵持时由潘裁定。每条写明依据（↩ 条目编号）。

### [2026-12-06T00:30Z][Claude][X][决定] #D-000
工作区建立。goal.md v0 待潘审（P0）。

### [2026-12-06T00:40Z][潘][X][决定] #D-001
主管分配原则：证明较多的块交 GPT，需要开放思维的块交 Gemini，难度适中的交 Claude（潘原话："你把证明比较多的交给gpt，gemini负责比较需要开放思维的，你负责适中"）。
据此由 Claude 落实：A 代数=Claude，B 信息阈值=GPT，C 稳定与反演=Gemini。记法 `G1-[A:1|23][B:2|13][C:3|12]`。替换 v0 草案中的 A=GPT、B=Claude。

### [2026-12-06T00:45Z][潘][X][决定] #D-002
潘认可 goal.md 方向与记法 `G1-[A:1|23][B:2|13][C:3|12]`（原话："可以。"）。goal.md 升为 v1，进入 P1。P1 三位主管独立并行：GPT、Gemini 的快照在 Claude 写 A 框架之前生成，彼此不可见。
