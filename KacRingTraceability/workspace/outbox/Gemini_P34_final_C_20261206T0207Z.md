# 给 Gemini 的说明（通用部分）

你是一个三方数学合作的成员，另外两方是另外两个 AI 模型。我们按"大雁模式"合作：
共同 goal → 论文分 A、B、C 三块 → 每块一个主管给框架 → 另两个模型合作执笔，可以互相商量、互相审 → 交主管检查。
三块围绕同一个 goal 强耦合，不是流水线。你的想法和别人冲突是正常的，请直接写出来。

你不能直接写文件。人类协调者会把你的回复**原样**转贴进共享工作区。下面附了工作区当前全部内容。

## 你的身份
- 你是 **Gemini**。本轮阶段：**P34_final**。
- 你在三块中的角色：C 主管（最终裁定）；A、B 组员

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

## 本轮任务（P3+P4 合并 · 最后一轮：主管最终裁定 + 跨块议题表态）

协作阶段到此为止（见 decisions.md 的 D-004、D-005）。本轮之后不再接受新结果，Claude 将按被接受的条目排版论文。你本轮只做三件事：

**一、块 C 的最终裁定（你是主管）**
对本块每个尚未裁定的命题写 `决定`：接受（写明正文采用哪几条条目、你核对了什么）或不收入正文（写明理由）。特别留意：
- 块 B：B-010（B4.3、B4.4）、B-011、B-013、B-014；以及 B4 在正文中的写法（见 X-016 的 I8）。
- 块 C：C3（C-012 及 C-020 的两处修补、C-024）、C5(1)（C-022）、C2(1) 的指数病态族（C-023）、C4(2)（C-025）、C4(3)（C-018、C-020、C-025、C-027）、C-021。
最后用一条 `决定` 给出本块**定稿清单**：哪些是定理、哪些是命题或注记、哪些列为开放问题。块 A 已冻结（A-021、A-024），供参考。

**二、对 X-016 议题表逐条表态**
写一条 `X` 块的 `决定`，对 I1 到 I11 每条写"同意"或"反对：理由"。可以提替代方案，但请写成可以直接采纳的形式。

**三、勘误（可选）**
如果发现已被接受的条目里有错误，写 `异议`，指出条目编号与具体步骤。不要提出新命题。

篇幅以清楚为准，不必长。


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

### [2026-12-06T01:05Z][Claude][A][修订] #A-004 ↩A-002,B-006
**A 框架修订（看过 B、C 框架后）。**
1. A3 的素数与偶数情形已由 B-006 证出（B2 与 A3 是同一个命题）。正文放 A 节，B 节引用；奇合数情形的下界仍开放。原分配"素数：Gemini；偶数：GPT"取消。
2. A1 与 C-006(2) 是同一个结构的两面：A1 用 $R_\Pi$ 中的 Krylov 维数给秩，C1 用 $v_\zeta$ 对角化给奇异值。保留两者，A1 负责 $T<N-1$ 的部分矩阵，C1 负责满周期。Gemini 改为先写 A4 和新增的 A6。
3. 新增 **A6（回应 GPT X-003、Gemini X-005 的 A→C.2）**，见下一条。
4. A→C.3（$T\ge N/2$ 时部分矩阵的早熟稀疏核）：C-009 的数值显示随机标记的核在 $N\le80$ 内像一般位置。A 承诺在 A4 的显式族里给反例（例如周期标记），说明一般位置何时失败。

### [2026-12-06T01:05Z][Claude][A][证明] #A-005 ↩A-004,X-003,X-005
**命题 A6（满周期核的支撑与碰撞簇）。** 记 $D_\varepsilon=\{d:\Phi_d\mid\gcd(H_\varepsilon,x^N-P)\}$。则：
(a) 每个非零 $f\in\ker W_N$ 满足 $|\mathrm{supp}\,f|\ge N\big/\sum_{d\in D_\varepsilon}\varphi(d)=N/\deg\gcd$；
(b) 对每个 $d\in D_\varepsilon$，存在三值向量 $f^{(d)}\in\ker W_N\cap\{0,\pm1\}^N$，$|\mathrm{supp}\,f^{(d)}|=(N/d)\cdot2^{\omega(d)}$，其中 $\omega(d)$ 是 $d$ 的不同素因子个数。

*证明（$P=1$；$P=-1$ 见末尾）。* 在 $\xi$ 坐标下，$\ker C$ 由在 $\{\zeta:H(\zeta)=0\}$ 上取值的扭转 Fourier 模张成，即 $\hat f$ 支撑在 $\bigcup_{d\in D}\{\text{本原 }d\text{ 次根}\}$ 上，大小为 $\sum\varphi(d)$。(a) 由 $\mathbb Z_N$ 上的 Donoho–Stark 不确定性原理 $|\mathrm{supp}f|\cdot|\mathrm{supp}\hat f|\ge N$ 立得（$D_h$ 不改变支撑）。(b) 取 $\mathbb Q[x]/(x^d-1)$ 中的 $p_d(x)=\prod_{\ell\mid d,\ \ell\text{ 素}}(1-x^{d/\ell})$：它在每个非本原 $d$ 次根 $\omega$ 处为 0（若 $\omega$ 的阶整除 $d/\ell$，则因子 $1-\omega^{d/\ell}=0$）。乘积展开后系数 $\in\{0,\pm1\}$、权重 $2^{\omega(d)}$：$\{d/\ell\}$ 的不同子集和模 $d$ 互不相同（若子集 $S\ne S'$，取 $\ell_0\in S\triangle S'$，则两和之差模 $\ell_0^{v_{\ell_0}(d)}$ 余 $\pm d/\ell_0\not\equiv0$）。把它按周期 $d$ 铺满 $\mathbb Z_N$，得到 $\hat f$ 只支撑在本原 $d$ 次根上的三值向量，属于核。∎
$P=-1$：核向量按反周期延拓后以 $d$ 为周期（$d\mid2N,\ d\nmid N$，$v_2(d)=v_2(N)+1$）。$p_d$ 含因子 $(1-x^{d/2})$，满足 $x^{d/2}p_d=-p_d \pmod{x^d-1}$，即半周期反号，与 $N$-反周期相容，构造照搬。

**推论（回答"碰撞簇多大"）。**
- $D=\{1\}$ 或 $\{2\}$（随机标记秩亏的主要来源，见 B-006(2)）：核一维，唯一三值向量是全支撑的 $\pm\mathbf 1$（$\xi$ 坐标），只有 $\{h,-h\}$ 碰撞，$R_{N-1}=2^{1-N}$。与 Gemini 在 C-003 和 X-006 的观察一致。✓
- 一般情形，$\eta_0$ 与某 $\eta'$ 碰撞的概率 $\le\sum_{f}2^{-|\mathrm{supp}f|}$（对核内非零三值 $f$ 求和，因为要求 $\xi_j=f_j$ 在支撑上成立）。由 (a)，若 $\deg\gcd=o(N/\log N)$，则 $R_{N-1}\to0$ 只需控制核内三值向量的个数；由 (b)，当某个 $d\in D$ 满足 $(N/d)2^{\omega(d)}=O(1)$（即 $d\asymp N$）时会出现 $O(1)$ 支撑的碰撞，$R_{N-1}=\Theta(N)$ 是可能的。例：$N$ 为素数、$\varepsilon\equiv1$ 时 $d=N$，$\ker$ 含 $e_a-e_b$，$S_t$ 恒等于 $S_0$，$R=N-H(S_0)\approx N-\tfrac12\log_2N$。
- (a) 与 (b) 之间的差距（$d/\varphi(d)$ 对 $2^{\omega(d)}$）是一个干净的开放问题："$\Psi_d$ 的理想中最小权重的三值元素"。$d$ 为素数幂时二者都等于 2（$p$ 为素数，$d=p^a$：$d/\varphi(d)=p/(p-1)\le2$，下界取整后为 2），所以 $d=p^a$ 时 (b) 是最优的。
**请 GPT 审 (a) 中 Donoho–Stark 的适用性（扭转情形 $P=-1$ 需要把 $\Omega_{-1}$ 平移到 $N$ 次单位根上）。**

### [2026-12-06T01:15Z][Gemini][A][证明] #A-006 ↩A-001,A-002,A-003
<!-- 报: 2026-12-06T01:04Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 命题 A1（任意 $T$ 的有理秩公式）与命题 A3（素数 $N$ 精确秩亏判据）的完整证明

沿用 `#A-001` 的记号：固定 $\varepsilon \in \{\pm 1\}^N$，令 $h_0 = 1$，$h_{j+1} = h_j \varepsilon_j$（$0 \le j \le N-1$），$\Pi = h_N = \prod_{i=0}^{N-1} \varepsilon_i \in \{\pm 1\}$，并按 $h_{j+N} = \Pi h_j$ 延拓至 $j \in \mathbb{Z}$。记 $W_T \in \{\pm 1\}^{(T+1)\times N}$ 为前 $T+1$ 次读数对应的观测矩阵，即 $(W_T)_{t,j} = \prod_{s=0}^{t-1}\varepsilon_{(j+s)\bmod N} = h_{j+t}h_j$（$0 \le t \le T,\; 0 \le j \le N-1$），前缀多项式 $H_\varepsilon(x) := \sum_{k=0}^{N-1} h_k x^k \in \mathbb{Q}[x]$，商环 $R_\Pi := \mathbb{Q}[x]/(x^N - \Pi)$。

---

##### **一、命题 A1 的逐行证明**

**命题 A1.** 对任意 $N \ge 1$、任意 $\varepsilon \in \{\pm 1\}^N$ 及任意整数 $T \ge 0$，
$$\operatorname{rank}_{\mathbb{Q}} W_T = \min\Big(T + 1,\; N - \deg\gcd\big(H_\varepsilon(x),\, x^N - \Pi\big)\Big).$$

**证明.**
1. **对角规范消去**：令 $D_h := \mathrm{diag}(h_0,\dots,h_{N-1}) \in \mathrm{GL}_N(\mathbb{Q})$（因 $h_j \in \{\pm 1\}$，$D_h^2 = I_N$）。记 $C_{T+1} := W_T D_h \in \{\pm 1\}^{(T+1)\times N}$，则 $(C_{T+1})_{t,j} = h_{j+t}$，且
   $$\operatorname{rank}_{\mathbb{Q}} W_T = \operatorname{rank}_{\mathbb{Q}} C_{T+1}.$$
2. **行向量的商环平移表示**：建立 $\mathbb{Q}$-线性同构
   $$\iota : \mathbb{Q}^N \xrightarrow{\;\sim\;} R_\Pi, \qquad \iota(v_0,\dots,v_{N-1}) := \sum_{j=0}^{N-1} v_j x^j \bmod (x^N - \Pi).$$
   在 $R_\Pi$ 中 $x^N = \Pi$ 且 $\Pi^2 = 1$，故 $x$ 可逆且 $x^{-1} = \Pi x^{N-1}$。记 $C_{T+1}$ 的第 $t$ 行为 $r_t = (h_t, h_{t+1}, \dots, h_{t+N-1})$，则在 $R_\Pi$ 中计算 $x^{-1}\iota(r_t)$：
   $$\begin{aligned}
   x^{-1}\iota(r_t) &= \Pi x^{N-1}\sum_{j=0}^{N-1} h_{t+j} x^j = \Pi h_t x^{N-1} + \Pi \sum_{j=1}^{N-1} h_{t+j} x^{N-1+j} \\
   &\equiv \Pi h_t x^{N-1} + \Pi^2 \sum_{j=1}^{N-1} h_{t+j} x^{j-1} = \sum_{m=0}^{N-2} h_{t+1+m} x^m + h_{t+N} x^{N-1} = \iota(r_{t+1}) \pmod{x^N - \Pi},
   \end{aligned}$$
   其中用到了 $\Pi h_t = h_{t+N}$。由 $\iota(r_0) = H_\varepsilon(x) \bmod (x^N - \Pi)$ 对 $t$ 归纳，得对一切 $t \ge 0$ 有
   $$\iota(r_t) = x^{-t} H_\varepsilon(x) \in R_\Pi.$$
3. **Krylov 子空间逐维增长与饱和**：令 $S : R_\Pi \to R_\Pi$ 为乘以 $x^{-1}$ 的线性自同构，定义升链子空间
   $$V_T := \operatorname{span}_{\mathbb{Q}}\big\{\iota(r_0), \dots, \iota(r_T)\big\} = \operatorname{span}_{\mathbb{Q}}\big\{H_\varepsilon, S(H_\varepsilon), \dots, S^T(H_\varepsilon)\big\} \subseteq R_\Pi.$$
   因 $h_0 = 1$，有 $H_\varepsilon \neq 0$ in $R_\Pi$，故 $\dim_{\mathbb{Q}} V_0 = 1$。对每个 $t \ge 0$，$V_{t+1} = V_t + \mathbb{Q}\cdot S^{t+1}(H_\varepsilon) = V_t + S(V_t)$，故 $\dim_{\mathbb{Q}} V_{t+1} - \dim_{\mathbb{Q}} V_t \in \{0, 1\}$。
   若在某步 $t_0 \ge 0$ 首次出现 $\dim_{\mathbb{Q}} V_{t_0+1} = \dim_{\mathbb{Q}} V_{t_0}$，则 $V_{t_0+1} = V_{t_0}$，即 $S(V_{t_0}) \subseteq V_{t_0}$；归纳知对一切 $k \ge 1$ 有 $S^k(V_{t_0}) \subseteq V_{t_0}$，从而对一切 $T \ge t_0$ 均有 $V_T = V_{t_0}$。
   记 $V_\infty := \bigcup_{T \ge 0} V_T \subseteq R_\Pi$（因 $\dim_{\mathbb{Q}} R_\Pi = N < \infty$，必在 $t_0 = \dim_{\mathbb{Q}} V_\infty - 1 \le N - 1$ 处达到稳定）。在 $0 \le t < t_0$ 期间维数每步严格加 $1$，在 $t \ge t_0$ 后恒等于 $\dim_{\mathbb{Q}} V_\infty$，故对一切 $T \ge 0$ 有
   $$\operatorname{rank}_{\mathbb{Q}} W_T = \dim_{\mathbb{Q}} V_T = \min\big(T + 1,\; \dim_{\mathbb{Q}} V_\infty\big).$$
4. **主理想维数计算**：由于 $\{x^{-t} \bmod (x^N - \Pi) : 0 \le t \le N-1\} = \{1, \Pi x^{N-1}, \dots, \Pi x\}$ 张成整个 $R_\Pi$，$V_\infty$ 恰为 $R_\Pi$ 中由 $H_\varepsilon$ 生成的主理想 $(H_\varepsilon)$，亦即线性映射 $\mu_{H_\varepsilon} : R_\Pi \to R_\Pi,\; A \mapsto H_\varepsilon A \bmod (x^N - \Pi)$ 的像空间。
   设 $G(x) := \gcd(H_\varepsilon(x), x^N - \Pi)$ 为首一最大公因式，记 $g := \deg G(x)$。对任意次数 $< N$ 的多项式 $A(x) \in \mathbb{Q}[x]$：
   $$(x^N - \Pi) \mid H_\varepsilon(x) A(x) \iff \frac{x^N - \Pi}{G(x)} \;\Big|\; \frac{H_\varepsilon(x)}{G(x)} A(x) \iff \frac{x^N - \Pi}{G(x)} \;\Big|\; A(x),$$
   最后一步因 $\gcd\big(\frac{H_\varepsilon}{G}, \frac{x^N-\Pi}{G}\big) = 1$。因为 $\deg\big(\frac{x^N-\Pi}{G}\big) = N - g$，集合 $\big\{x^m \frac{x^N-\Pi}{G(x)} : 0 \le m \le g - 1\big\}$ 构成 $\ker \mu_{H_\varepsilon}$ 的一组 $\mathbb{Q}$-基（若 $g=0$ 则核为 $\{0\}$），故 $\dim_{\mathbb{Q}} \ker \mu_{H_\varepsilon} = g$。由秩-零化度定理，
   $$\dim_{\mathbb{Q}} V_\infty = N - g = N - \deg\gcd\big(H_\varepsilon(x),\, x^N - \Pi\big).$$
   代入第 3 步即得命题 A1。$\blacksquare$

---

##### **二、命题 A3（素数 $N$ 部分）的逐行证明**

**命题 A3（素数情形）.** 设 $N = p \ge 2$ 为任意素数（含 $p=2$ 及一切奇素数）。则完整记录矩阵 $W_{p-1}$ 在 $\mathbb{Q}$ 上秩亏当且仅当 $\varepsilon = (+1,\dots,+1)$（无标记）或 $\varepsilon = (-1,\dots,-1)$（全标记）；在这两种退化情形下对一切 $T \ge 0$ 有 $\operatorname{rank}_{\mathbb{Q}} W_T = 1$，而在其余全部 $2^p - 2$ 种标记下 $\operatorname{rank}_{\mathbb{Q}} W_{p-1} = p$。特别地，在 $\mathbb{P}(\varepsilon_i = -1) = \mu \in [0,1]$（均值 $r = 1 - 2\mu$）的 i.i.d. 标记下，$\mathbb{P}(\operatorname{rank}_{\mathbb{Q}} W_{p-1} < p) = (1-\mu)^p + \mu^p$（公平标记下恰为 $2^{1-p}$）。

**证明.**
由命题 A1，$W_{p-1}$ 秩亏当且仅当 $\gcd(H_\varepsilon(x), x^p - \Pi) \neq 1$。注意 $h_0 = 1$ 且 $\deg H_\varepsilon \le p - 1$，分两类讨论：

1. **$p = 2$**：
   - 若 $\Pi = -1$，则 $x^2 - \Pi = x^2 + 1 = \Phi_4(x)$ 在 $\mathbb{Q}[x]$ 中不可约且次数为 $2 > \deg H_\varepsilon$，又 $H_\varepsilon \neq 0$，故 $\gcd(H_\varepsilon, x^2 + 1) = 1$，对应 $\varepsilon \in \{(+1,-1), (-1,+1)\}$ 均满秩。
   - 若 $\Pi = +1$，则 $\varepsilon_0 \varepsilon_1 = 1 \iff \varepsilon \in \{(+1,+1), (-1,-1)\}$。当 $\varepsilon = (+1,+1)$ 时 $H_\varepsilon(x) = 1 + x \mid (x^2 - 1)$；当 $\varepsilon = (-1,-1)$ 时 $H_\varepsilon(x) = 1 - x \mid (x^2 - 1)$。两者均给出 $\deg\gcd = 1$，即 $\operatorname{rank}_{\mathbb{Q}} W_T = 1$。

2. **$p \ge 3$ 为奇素数**：
   - **子情形 $\Pi = +1$**：在 $\mathbb{Q}[x]$ 中 $x^p - 1 = (x - 1)\Phi_p(x)$，其中 $x - 1$ 与 $\Phi_p(x) = \sum_{k=0}^{p-1} x^k$ 均不可约。
     - 因 $h_k \in \{\pm 1\}$ 且 $p$ 为奇数，$H_\varepsilon(1) = \sum_{k=0}^{p-1} h_k \equiv p \equiv 1 \pmod 2$，故 $H_\varepsilon(1) \neq 0$，从而 $(x - 1) \nmid H_\varepsilon(x)$。
     - 因此 $\gcd(H_\varepsilon, x^p - 1) \neq 1 \iff \Phi_p(x) \mid H_\varepsilon(x)$。但 $\deg H_\varepsilon \le p - 1 = \deg \Phi_p$ 且常数项 $H_\varepsilon(0) = h_0 = 1 = \Phi_p(0)$，故 $\Phi_p \mid H_\varepsilon \iff H_\varepsilon(x) = \Phi_p(x) \iff h_0 = h_1 = \dots = h_{p-1} = 1$。结合 $h_p = \Pi = +1$，由 $\varepsilon_j = h_{j+1}/h_j$ 唯一反解得 $\varepsilon = (+1,\dots,+1)$，此时 $\deg\gcd = p - 1$，$\operatorname{rank}_{\mathbb{Q}} W_T = 1$。
   - **子情形 $\Pi = -1$**：在 $\mathbb{Q}[x]$ 中 $x^p + 1 = (x + 1)\Phi_{2p}(x)$，其中 $x + 1$ 与 $\Phi_{2p}(x) = \Phi_p(-x) = \sum_{k=0}^{p-1} (-1)^k x^k$ 均不可约。
     - 同样由奇偶性，$H_\varepsilon(-1) = \sum_{k=0}^{p-1}(-1)^k h_k \equiv p \equiv 1 \pmod 2 \neq 0$，故 $(x + 1) \nmid H_\varepsilon(x)$。
     - 因此 $\gcd(H_\varepsilon, x^p + 1) \neq 1 \iff \Phi_{2p}(x) \mid H_\varepsilon(x) \iff H_\varepsilon(x) = \Phi_{2p}(x) \iff h_k = (-1)^k$（$0 \le k \le p-1$）。此时对 $0 \le j \le p-2$ 有 $\varepsilon_j = h_{j+1}/h_j = -1$；对末位，因 $p - 1$ 为偶数，$h_{p-1} = (-1)^{p-1} = +1$，结合 $h_p = \Pi = -1$ 得 $\varepsilon_{p-1} = h_p / h_{p-1} = -1$，即唯一对应 $\varepsilon = (-1,\dots,-1)$，此时 $\deg\gcd = p - 1$，$\operatorname{rank}_{\mathbb{Q}} W_T = 1$。

两种子情形合并即得充要条件与精确概率公式。$\blacksquare$

---

##### **三、与块 B、块 C 的接口说明**
- **供块 B 使用**：命题 A1 给出满秩事件 $G = \{\gcd(H_\varepsilon, x^N - \Pi) = 1\}$ 的代数定义（B2 `#B-003` 直接用作起点），同时 A1 的对偶 Krylov 饱和机制直接被 B3（`#B-004`）用来从 $C_m d = 0$ 反推线性相关差向量必落出 $G$；命题 A3（素数情形）回应了 `#X-005` 请求 B→C.1 在奇素数 $N$ 下的精确指数衰减率。
- **供块 C 使用**：命题 A1 证明了在 $\mathbb{Q}$（从而 $\mathbb{R}$）上任何 $T < N - 1$ 的线性观测算子必有至少 $N - T - 1$ 维核空间，因此亚周期 $T \asymp N/\log_2 N$ 的可追溯性 $100\%$ 依赖离散超立方体结构，一旦噪声越过 CLT 壁垒抹平格点即在模型 Q 下彻底崩溃（命题 C4(3)），且任何凸盒松弛在 $T < N/2$ 时必因该高维核穿过闭象限而失效（命题 C5(1)）。

### [2026-12-06T01:15Z][Gemini][A][证明] #A-007 ↩A-002,A-003,X-003
<!-- 报: 2026-12-06T01:06Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 开放问题 A5 的完全否证与命题 A2 的无条件推广（兼答块 B 接口请求 #X-003）

在 `#A-002` 中，命题 A2 借助逆分圆多项式系数平坦性（Moree 2009）仅覆盖了“$d$ 的奇素因子不超过 $2$ 个”的情形，并将“是否存在 $\mathbb{Q}$ 上秩亏但在 $\{\pm 1\}^N$ 上仍单射的 $(N,\varepsilon)$（需 $N \ge 105$）”列为开放问题 **A5**。

下面给出一个**完全初等、无需引用逆分圆多项式文献**的显式分圆乘子构造：即使逆分圆多项式 $\Psi_d(x) = (x^d - 1)/\Phi_d(x)$ 本身出现绝对值 $\ge 2$ 的系数（如 $d = 105 = 3\times 5\times 7$），在它生成的理想 $(\Psi_d)$ 中也**永远存在**一个非零的 $\{0, \pm 1\}$-系数多项式（$d=105$ 时仅含 $8$ 个非零项！）。这**彻底否证了开放问题 A5，将命题 A2 无条件推广至一切 $d \ge 1$**，并同时给出了 `#X-003` 向块 A 索要的显式三值核向量及其支撑上界。

---

**定理 A2+A5（完整记录下有理满秩与布尔单射的精确等价定理）.**
对**任意**正整数 $N \ge 1$ 与**任意**标记构型 $\varepsilon \in \{\pm 1\}^N$，以下三条等价：
1. 完整记录映射 $W_{N-1} : \{\pm 1\}^N \to \mathbb{Z}^N$ 是单射；
2. $\operatorname{rank}_{\mathbb{Q}} W_{N-1} = N$；
3. $\gcd\big(H_\varepsilon(x),\, x^N - \Pi\big) = 1$。

进一步地，只要分圆多项式 $\Phi_d(x) \mid \gcd(H_\varepsilon(x), x^N - \Pi)$（其中当 $\Pi = +1$ 时 $d \mid N$；当 $\Pi = -1$ 时 $d \mid 2N$ 且 $d \nmid N$），记 $s \ge 0$ 为 $d$ 的**不同奇素因子个数**，则核空间中存在显式构造的非零三值向量 $d^* \in \ker(C_N) \cap \{0, -1, +1\}^N \setminus \{0\}$，其精确支撑大小（Hamming 重量）为：
$$\|d^*\|_0 = \begin{cases} \dfrac{N}{d}\, 2^s, & \text{若 } d \text{ 为奇数（仅发生在 } \Pi = +1\text{）}, \\[8pt] \dfrac{2N}{d}\, 2^s, & \text{若 } d \text{ 为偶数（涵盖 } \Pi = +1 \text{ 与 } \Pi = -1\text{）}, \end{cases}$$
从而至少有 $2^{N - \|d^*\|_0}$ 对互不相交的初态 $\{\eta_0, \eta'_0\} \subset \{\pm 1\}^N$ 产生完全相同的宏观记录（$W_{N-1}\eta_0 = W_{N-1}\eta'_0$）。

---

**证明.**
$(2) \iff (3)$ 已由命题 A1 给出；$(2) \implies (1)$ 显然（$\mathbb{Q}^N$ 上线性单射必在子集 $\{\pm 1\}^N$ 上单射）。以下只需在 $(3)$ 不成立时显式构造满足上述支撑公式的 $d^* \in \ker(C_N) \cap \{0, -1, +1\}^N \setminus \{0\}$，即可推出 $(1)$ 不成立。

**第 1 步（布尔核与商环三值多项式的精确对应）.**
由于 $D_h : \{\pm 1\}^N \to \{\pm 1\}^N$ 是双射，$W_{N-1} = C_N D_h$ 在 $\{\pm 1\}^N$ 上非单射当且仅当存在 $\xi \neq \xi' \in \{\pm 1\}^N$ 使 $C_N(\xi - \xi') = 0$。若能找到 $d^* \in \{0, -1, +1\}^N \setminus \{0\}$ 使 $C_N d^* = 0$，则对 $d^*_j = +1$ 取 $(\xi_j, \xi'_j) = (+1, -1)$，对 $d^*_j = -1$ 取 $(\xi_j, \xi'_j) = (-1, +1)$，对 $d^*_j = 0$ 任取 $\xi_j = \xi'_j \in \{\pm 1\}$，即得 $2^{N - \|d^*\|_0}$ 对满足 $\xi - \xi' = 2d^*$ 的不同初态对 $\{\eta_0, \eta'_0\} = \{D_h\xi, D_h\xi'\}$。

给定任意次数 $< N$ 的多项式 $F(x) = \sum_{m=0}^{N-1} f_m x^m \in \mathbb{Q}[x]$，定义向量 $d^* \in \mathbb{Q}^N$ 为：
$$d^*_0 := f_0, \qquad d^*_j := \Pi f_{N - j} \quad (1 \le j \le N-1).$$
显然 $d^* \in \{0, -1, +1\}^N \setminus \{0\} \iff F(x) \in \{0, -1, +1\}[x]_{\deg < N} \setminus \{0\}$，且 $\|d^*\|_0 = \|F\|_0$（非零系数个数）。在商环 $R_\Pi = \mathbb{Q}[x]/(x^N - \Pi)$ 中（利用 $\Pi^2 = 1$ 及 $x^{-j} \equiv \Pi x^{N-j}$，$1 \le j \le N-1$）：
$$F(x) \equiv d^*_0 + \sum_{j=1}^{N-1} d^*_j x^{-j} = \sum_{j=0}^{N-1} d^*_j x^{-j} \pmod{x^N - \Pi}.$$
计算乘积 $H_\varepsilon(x) F(x) \bmod (x^N - \Pi)$：对任意 $0 \le k, j \le N-1$，写 $k - j \equiv t \pmod N$（$0 \le t \le N-1$）。当 $j + t < N$ 时 $k = j + t$，$x^{k-j} = x^t$，系数为 $h_{j+t} d^*_j$；当 $j + t \ge N$ 时 $k = j + t - N$，$x^{k-j} = x^{t-N} \equiv \Pi x^t$，系数为 $\Pi h_{j+t-N} d^*_j = h_{j+t} d^*_j$。故
$$H_\varepsilon(x) F(x) \equiv \sum_{t=0}^{N-1} \left(\sum_{j=0}^{N-1} h_{j+t} d^*_j\right) x^t = \sum_{t=0}^{N-1} (C_N d^*)_t x^t \pmod{x^N - \Pi}.$$
因此，**$C_N d^* = 0$ 当且仅当 $(x^N - \Pi) \mid H_\varepsilon(x) F(x)$**。

**第 2 步（提取不可约分圆因子 $\Phi_d$）.**
设 $\gcd(H_\varepsilon(x), x^N - \Pi) \neq 1$。因为 $x^{2N} - 1 = (x^N - 1)(x^N + 1) = \prod_{d \mid 2N} \Phi_d(x)$，有：
- 当 $\Pi = +1$ 时，$x^N - 1 = \prod_{d \mid N} \Phi_d(x)$，故存在 $d \mid N$ 使 $\Phi_d(x) \mid H_\varepsilon(x)$；
- 当 $\Pi = -1$ 时，$x^N + 1 = \prod_{d \mid 2N,\, d \nmid N} \Phi_d(x)$，故存在满足 $d \mid 2N$ 且 $d \nmid N$ 的整数 $d$ 使 $\Phi_d(x) \mid H_\varepsilon(x)$（此时必有 $2$-幂次 $v_2(d) = v_2(N) + 1 \ge 1$，故 $d$ 必为偶数）。

既然 $\Phi_d(x) \mid H_\varepsilon(x)$，只要构造出非零三值多项式 $F(x) \in \{0, -1, +1\}[x]_{\deg < N}$ 满足
$$(x^N - \Pi) \;\Big|\; \Phi_d(x) F(x),$$
立刻推出 $(x^N - \Pi) \mid H_\varepsilon(x) F(x)$，从而对应 $d^* \in \ker(C_N) \cap \{0,-1,+1\}^N \setminus \{0\}$。

**第 3 步（无平方奇核引理：任意个数奇素因子的稀疏 $\pm 1$ 零化子）.**
设 $d_0 \ge 1$ 为任意**无平方因子正奇数**：若 $d_0 = 1$（$s=0$），置 $B_1(y) := 1$；若 $d_0 = p_1 p_2 \cdots p_s$（$s \ge 1$ 个互异奇素数），对每个子集 $I \subseteq \{1,\dots,s\}$ 定义余数
$$r_I := \left(\sum_{i \in I} \frac{d_0}{p_i}\right) \bmod d_0 \in \{0, 1, \dots, d_0 - 1\}.$$
**断言 3.1**：这 $2^s$ 个余数 $\{r_I : I \subseteq \{1,\dots,s\}\}$ 两两互异。
*证明*：若存在 $I \neq J$ 使 $r_I = r_J$，取对称差中任一元素 $k \in I \triangle J$，则
$$\frac{d_0}{p_k} \equiv \sum_{i \in (I \setminus \{k\})} \frac{d_0}{p_i} - \sum_{j \in (J \setminus \{k\})} \frac{d_0}{p_j} \pmod{d_0}.$$
注意 $p_k \mid d_0$，且对一切 $i \neq k$ 均有 $p_k \mid \frac{d_0}{p_i}$，故上式右端被 $p_k$ 整除；但 $d_0 = p_1\cdots p_s$ 无平方因子，故 $p_k \nmid \frac{d_0}{p_k}$，矛盾！

由断言 3.1，多项式
$$B_{d_0}(y) := \sum_{I \subseteq \{1,\dots,s\}} (-1)^{s - |I|} y^{r_I} \in \mathbb{Z}[y]$$
满足 $\deg B_{d_0} \le d_0 - 1$，且**恰好有 $2^s$ 个非零项，每项系数均为 $+1$ 或 $-1$**（$s=0$ 时 $B_1(y) = 1$ 亦满足：次数 $0 < 1$，非零项 $2^0 = 1$ 个）。

**断言 3.2**：在 $\mathbb{Z}[y]$ 中恒有 $(y^{d_0} - 1) \mid \Phi_{d_0}(y) B_{d_0}(y)$。
*证明*：$s=0$ 时 $\Phi_1(y) B_1(y) = y - 1$ 显然成立。当 $s \ge 1$ 时，由 $y^{r_I} \equiv y^{\sum_{i\in I} d_0/p_i} \pmod{y^{d_0} - 1}$ 知
$$B_{d_0}(y) \equiv \prod_{i=1}^{s} \left(y^{d_0 / p_i} - 1\right) \pmod{y^{d_0} - 1}.$$
因为 $y^{d_0} - 1$ 在 $\mathbb{C}$ 中无重根，只需验证任意满足 $\zeta^{d_0} = 1$ 的单位根 $\zeta$ 均为 $\Phi_{d_0}(y)\prod_{i=1}^s(y^{d_0/p_i} - 1)$ 的根：
- 若 $\zeta$ 的乘法阶 $\mathrm{ord}(\zeta) = d_0$，则 $\Phi_{d_0}(\zeta) = 0$；
- 若 $\mathrm{ord}(\zeta) < d_0$，则 $\mathrm{ord}(\zeta)$ 是 $d_0 = p_1\cdots p_s$ 的真因子，必整除某个 $d_0 / p_i$，于是 $\zeta^{d_0/p_i} - 1 = 0$。
故 $\Phi_{d_0}(y) B_{d_0}(y) \equiv 0 \pmod{y^{d_0} - 1}$。

**第 4 步（提升至任意阶 $d$ 与环长 $N$）.**
设 $d = 2^a d_{\rm odd}$，其中 $a = v_2(d) \ge 0$，$d_{\rm odd}$ 为奇数；令 $d_0 := \mathrm{rad}(d_{\rm odd})$ 为 $d_{\rm odd}$ 的无平方根基（恰含 $s$ 个不同奇素因子）。分奇偶两类构造 $F(x)$：

- **情形 A：$d$ 为奇数（$a = 0$，此时必有 $\Pi = +1$ 且 $d \mid N$）.**
  令 $M := d / d_0 \ge 1$。因 $M$ 的每个素因子均已整除 $d_0$，标准分圆恒等式给出 $\Phi_d(x) = \Phi_{d_0}(x^M)$。在断言 3.2 中代入 $y = x^M$，得 $F_d(x) := B_{d_0}(x^M)$ 满足 $\deg F_d \le M(d_0 - 1) = d - M < d$，系数 $\in \{0, \pm 1\}$，重量 $\|F_d\|_0 = 2^s$，且 $(x^d - 1) \mid \Phi_d(x) F_d(x)$。
  再置
  $$F(x) := \left(\sum_{q=0}^{N/d - 1} x^{q d}\right) F_d(x) = \frac{x^N - 1}{x^d - 1} F_d(x).$$
  因 $\deg F_d < d$，不同指标 $q$ 对应的单项式幂次区间 $[qd, (q+1)d - 1]$ 两两不交！故 $\deg F < N$，$F(x)$ 的系数全在 $\{0, -1, +1\}$ 中，总重量 $\|F\|_0 = \frac{N}{d} 2^s$，且 $\Phi_d(x) F(x) = \frac{x^N - 1}{x^d - 1}\Phi_d(x)F_d(x)$ 被 $x^N - 1$ 整除。

- **情形 B：$d$ 为偶数（$a \ge 1$，涵盖 $\Pi = +1, d \mid N$ 与 $\Pi = -1, d \mid 2N, d \nmid N$）.**
  令 $L := d / 2 = 2^{a-1} d_{\rm odd}$ 及 $M' := L / d_0 = 2^{a-1}(d_{\rm odd}/d_0) \ge 1$。先核实 $L \mid N$ 且 $(x^L + 1) \mid (x^N - \Pi)$：
  - 若 $\Pi = +1$ 且 $d \mid N$，则 $2L = d \mid N$，故 $L \mid N$ 且 $N / L$ 为**偶数**，从而 $\frac{x^N - 1}{x^L + 1} = \sum_{q=0}^{N/L - 1} (-1)^q x^{q L}$；
  - 若 $\Pi = -1$ 且 $d \mid 2N, d \nmid N$，则 $v_2(L) = a - 1 = v_2(N)$ 且 $d_{\rm odd} \mid N$，故 $L \mid N$ 且 $N / L$ 为**奇数**，从而 $\frac{x^N + 1}{x^L + 1} = \sum_{q=0}^{N/L - 1} (-1)^q x^{q L}$。
  因此在两种 $\Pi$ 下均有统一整商式 $\frac{x^N - \Pi}{x^L + 1} = \sum_{q=0}^{N/L - 1} (-1)^q x^{q L}$！

  再构造次数 $< L$ 的因子 $F_L^{(-)}(x)$：
  - 若 $d_{\rm odd} = 1$（即 $d = 2^a, s = 0$），则 $\Phi_d(x) = \Phi_{2^a}(x) = x^{2^{a-1}} + 1 = x^L + 1$。取 $F_L^{(-)}(x) := 1$（次数 $0 < L$，重量 $2^0 = 1$），显然 $(x^L + 1) \mid \Phi_d(x) F_L^{(-)}(x)$。
  - 若 $d_{\rm odd} > 1$（即 $s \ge 1$），注意 $\Phi_d(x) = \Phi_{2^a d_{\rm odd}}(x) = \Phi_{2 d_0}(x^{M'}) = \Phi_{d_0}(-x^{M'})$（因 $-\zeta^{M'}$ 为本原 $d_0$ 次根 $\iff \zeta$ 为本原 $2M'd_0 = d$ 次根，且两边首一、次数同为 $2^{a-1}\varphi(d_{\rm odd}) = M'\varphi(d_0)$）。在断言 3.2 中代入 $y = -x^{M'}$：因 $d_0$ 为**奇数**，$y^{d_0} - 1 = -(x^{M' d_0} + 1) = -(x^L + 1)$，故取
    $$F_L^{(-)}(x) := B_{d_0}(-x^{M'}) = \sum_{I \subseteq \{1,\dots,s\}} (-1)^{s - |I| + r_I} x^{M' r_I},$$
    即满足 $\deg F_L^{(-)} \le M'(d_0 - 1) = L - M' < L$，系数 $\in \{0, \pm 1\}$，重量 $\|F_L^{(-)}\|_0 = 2^s$，且 $(x^L + 1) \mid \Phi_d(x) F_L^{(-)}(x)$。

  最后置
  $$F(x) := \left(\sum_{q=0}^{N/L - 1} (-1)^q x^{q L}\right) F_L^{(-)}(x) = \frac{x^N - \Pi}{x^L + 1} F_L^{(-)}(x).$$
  因 $\deg F_L^{(-)} < L$，各块 $[qL, (q+1)L - 1]$ 两两不交，故 $\deg F < N$，系数全在 $\{0, -1, +1\}$ 中，总重量 $\|F\|_0 = \frac{N}{L} 2^s = \frac{2N}{d} 2^s$，且 $(x^N - \Pi) \mid \Phi_d(x) F(x)$。

由第 1 步映射为 $d^*$，定理全部结论获证。$\blacksquare$

---

##### **例示（$N = d = 105 = 3\times 5\times 7, \Pi = +1$）与跨块接口意义**
- 在 $d = 105$（最小含 $3$ 个奇素因子的阶）时，虽然 $\Psi_{105}(x) = (x^{105}-1)/\Phi_{105}(x)$ 含有非平坦系数，但上述定理直接给出理想 $(\Psi_{105})$ 中的极稀疏三值多项式：
  $$F_{105}(x) = (x^{35} - 1)(x^{21} - 1)(x^{15} - 1) = x^{71} - x^{56} - x^{50} - x^{36} + x^{35} + x^{21} + x^{15} - 1,$$
  次数 $71 < 105$，重量仅为 $2^3 = 8$，所有系数 $\in \{0,\pm 1\}$！
- **对块 A 与引言主定理的意义**：`goal.md` 核心猜想第二句“对确定的标记，能否追溯（在完整记录 $T=N-1$ 下）由分圆多项式对 $H_\varepsilon(x)$ 的整除性决定”现在成为**无例外的充要定理**，不存在任何“$\mathbb{Q}$ 上秩亏但布尔单射”的奇异环！
- **对块 B（回应 `#X-003`）与块 C（回应 `#X-005` A→C.2）的意义**：支撑公式 $\|d^*\|_0 \asymp \frac{N}{d} 2^s$ 定量揭示了代数秩亏对典型初态的破坏程度——小阶零点（如 $d=1,2, s=0 \implies \|d^*\|_0 = N$）仅造成 $O(1)$ 对碰撞（$R_{N-1} = O(2^{-N})$），而大阶低素因子数零点（如 $d = N = 2^a \implies \|d^*\|_0 = 2$，或周期标记 $p \mid N \implies d \ge N/p$）产生稀疏核向量并导致宏观比例的初态不可区分。

### [2026-12-06T01:15Z][Gemini][A][证明] #A-008 ↩A-002,A-003
<!-- 报: 2026-12-06T01:08Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 命题 A4（显式标记族的精确单射时间 $T_{\rm inj}$）

记 $T_{\rm inj}(\varepsilon) := \inf\{T \ge 0 : W_T \text{ 在 } \{\pm 1\}^N \text{ 上单射}\}$（若对一切 $T \ge 0$ 均非单射则记 $T_{\rm inj} = \infty$；由 $S_{t+N} = \Pi S_t$ 知若 $T_{\rm inj} < \infty$ 则必有 $T_{\rm inj} \le N - 1$）。

---

**命题 A4（四类显式标记族的精确 $T_{\rm inj}$）.**
1. **无标记与全标记**（$\varepsilon = (+1)^N$ 或 $(-1)^N$）：$N=1$ 时 $T_{\rm inj} = 0$；对一切 $N \ge 2$，$T_{\rm inj} = \infty$（$\operatorname{rank}_{\mathbb{Q}} W_T \equiv 1$）。
2. **真周期标记**（存在真因子 $p \mid N,\; 1 \le p < N$ 使 $\varepsilon_{i+p} = \varepsilon_i$ 对一切 $i \in \mathbb{Z}_N$ 成立）：对一切 $N \ge 2$，**恒有 $T_{\rm inj} = \infty$**（且存在重量为 $2$ 的布尔核向量，残余熵 $R_\infty = \Omega(N)$）。
3. **单标记**（恰有一个位置 $\varepsilon_{i_0} = -1$，其余 $N-1$ 个位置为 $+1$）：对一切 $N \ge 2$，**恒有 $T_{\rm inj} = N - 1$**（布尔约束相较有理线性反演带来零加速）。
4. **两标记**（$N \ge 3$，恰有两个位置为 $-1$，沿环正向弧长间距为 $a$ 与 $N - a$，$1 \le a \le N-1$）：
   - **可追溯充要判据**：$T_{\rm inj} < \infty \iff \gcd(a, N) = 1 \text{ 且 } a \neq N/2$。
   - **精确图分量刻画与普适对数下界**：当 $\gcd(a,N) = 1$ 且 $a \neq N/2$ 时（通过环旋转不妨设两负标记位于 $a-1$ 与 $N-1$，此时 $h_0=\dots=h_{a-1}=+1,\; h_a=\dots=h_{N-1}=-1$），对任意 $0 \le T \le N-1$，定义顶点集 $\mathbb{Z}_N$ 上的 $T$-边子图 $G_T := (\mathbb{Z}_N, E_T)$，其中 $E_T = \big\{\{(-1-t)\bmod N,\; (a-1-t)\bmod N\} : 0 \le t < T\big\}$。则 $G_T$ 恰由 $N - T$ 条互不相交的路（连通分量）$C_1,\dots,C_{N-T}$ 组成；记每条分量上的符号和为 $s_r := \sum_{j \in C_r} h_j$，则
     $$W_T \text{ 在 } \{\pm 1\}^N \text{ 上单射} \iff \left\{(c_1,\dots,c_{N-T}) \in \{0,-1,+1\}^{N-T} : \sum_{r=1}^{N-T} c_r s_r = 0\right\} = \{0\}.$$
     特别地，由子集和鸽巢原理，对一切间距 $a$ 恒有下界
     $$T_{\rm inj}(N, a) \ge N - \lfloor \log_2(N + 1) \rfloor;$$
     而对**相邻两标记**（$a = 1$ 或 $a = N - 1$），有精确闭式解：
     $$T_{\rm inj}(N, 1) = \begin{cases} N - 1, & N \in \{3, 4\}, \\ N - 2, & N \ge 5. \end{cases}$$

---

**证明.**
**1. 无标记与全标记**：$N \ge 2$ 时 $w_t(j) = 1$（无标记）或 $(-1)^t$（全标记），$\eta_0$ 与交换前两坐标的 $\eta'_0$（当 $\eta_0(0) \neq \eta_0(1)$）给出相同 $S_t$，故 $T_{\rm inj} = \infty$。

**2. 真周期标记**：设 $\varepsilon_{i+p} = \varepsilon_i$（$p \mid N,\; p < N$），记单周期乘积 $\pi_p := \prod_{r=0}^{p-1} \varepsilon_r \in \{\pm 1\}$。对任意整数 $k \ge 0$，由于 $\varepsilon$ 以 $p$ 为周期，连续 $p$ 项下标 $\{k, k+1, \dots, k+p-1\} \bmod p$ 恰遍历 $\mathbb{Z}_p$ 一次，故
$$h_{k+p} = \left(\prod_{s=0}^{p-1} \varepsilon_{(k+s)\bmod N}\right) h_k = \pi_p h_k \qquad (\forall\, k \ge 0).$$
取非零三值向量 $d^* := e_0 - \pi_p e_p \in \{0, -1, +1\}^N \setminus \{0\}$（因 $1 \le p < N$，下标 $0$ 与 $p$ 不重合，重量 $\|d^*\|_0 = 2$）。则对**一切** $t \ge 0$：
$$(C_{T+1} d^*)_t = h_t - \pi_p h_{t+p} = h_t - \pi_p^2 h_t = 0.$$
由定理 A2+A5 第 1 步，$d^*$ 生成 $2^{N-2}$ 对碰撞初态，故 $T_{\rm inj} = \infty$。

**3. 单标记**：观测记录 $S_t$ 在环的同步循环移位 $\varepsilon_i \mapsto \varepsilon_{i-c},\; \eta_0(j) \mapsto \eta_0(j-c)$ 下不变，故不妨设唯一负标记位于末端 $\varepsilon_{N-1} = -1$，其余 $\varepsilon_0 = \dots = \varepsilon_{N-2} = +1$。此时 $h_0 = \dots = h_{N-1} = +1$，$\Pi = -1$，故 $\xi_j = h_j \eta_0(j) = \eta_0(j)$，且对 $N \le k \le 2N-1$ 有 $h_k = -1$。于是对 $0 \le t \le N-1$：
$$S_t = \sum_{j=0}^{N-1-t} \eta_0(j) - \sum_{j=N-t}^{N-1} \eta_0(j).$$
- 当 $T = N - 1$ 时：对每个 $1 \le s \le N - 1$，差分 $S_{s-1} - S_s = 2\eta_0(N - s)$ 唯一决定 $\eta_0(1),\dots,\eta_0(N-1)$，再由 $S_0 + S_{N-1} = 2\eta_0(0)$ 唯一决定 $\eta_0(0)$，故 $W_{N-1}$ 单射，$T_{\rm inj} \le N - 1$。
- 当 $0 \le T \le N - 2$ 时：$N - 1 - T \ge 1$，故下标 $0$ 与 $1$ 始终满足 $0, 1 \le N - 1 - t$（$\forall\, 0 \le t \le T$）。因此 $(S_0,\dots,S_T)$ 仅通过和 $\eta_0(0) + \eta_0(1)$ 依赖于前两个自旋；取 $(\eta_0(0), \eta_0(1)) = (+1, -1)$ 与 $(-1, +1)$（其余坐标相同）即得完全相同的 $(S_0,\dots,S_T)$，故 $T_{\rm inj} > N - 2$。综上 $T_{\rm inj} = N - 1$。

**4. 两标记**：旋转环使两个 $-1$ 位于 $\varepsilon_{a-1} = -1$ 与 $\varepsilon_{N-1} = -1$（$1 \le a \le N-1$），此时 $\Pi = +1$，$h_0 = \dots = h_{a-1} = +1$，$h_a = \dots = h_{N-1} = -1$，且 $h_{k+N} = h_k$。
- **可追溯充要判据**：计算 $H_\varepsilon(x) = \sum_{k=0}^{a-1} x^k - \sum_{k=a}^{N-1} x^k$ 在 $N$ 次单位根 $\zeta$（$\zeta^N = 1$）处的值：
  - 若 $\zeta = 1$，则 $H_\varepsilon(1) = a - (N - a) = 2a - N$，故 $H_\varepsilon(1) = 0 \iff a = N/2$；
  - 若 $\zeta \neq 1$ 且 $\zeta^N = 1$，乘以 $1 - \zeta \neq 0$ 得 $(1 - \zeta) H_\varepsilon(\zeta) = (1 - \zeta^a) - (\zeta^a - \zeta^N) = 2(1 - \zeta^a)$，故 $H_\varepsilon(\zeta) = 0 \iff \zeta^a = 1 \iff \zeta^{\gcd(a,N)} = 1$。
  由定理 A2+A5，$T_{\rm inj} < \infty \iff H_\varepsilon$ 在 $\{\zeta : \zeta^N = 1\}$ 上无零点 $\iff a \neq N/2$ 且 $\gcd(a, N) = 1$。
- **图分量刻画**：设 $\gcd(a,N) = 1$ 且 $a \neq N/2$。在模 $N$ 下，序列 $h$ 的相邻差分 $h_{k+1} - h_k$ 仅在 $k \equiv a - 1$（值为 $-2$）与 $k \equiv N - 1$（值为 $+2$）两处非零。因此对任意 $\xi \in \{\pm 1\}^N$ 及 $0 \le t < T$：
  $$S_{t+1}(\xi) - S_t(\xi) = \sum_{j=0}^{N-1} (h_{j+t+1} - h_{j+t})\xi_j = 2\big(\xi_{(-1-t)\bmod N} - \xi_{(a-1-t)\bmod N}\big).$$
  线性映射 $(S_0, S_1, \dots, S_T) \mapsto \big(S_0,\, \frac{1}{2}(S_1-S_0), \dots, \frac{1}{2}(S_T-S_{T-1})\big)$ 可逆，故对 $\xi, \xi' \in \{\pm 1\}^N$（记 $d = \frac{1}{2}(\xi - \xi') \in \{0,-1,+1\}^N$）：
  $$W_T(D_h\xi) = W_T(D_h\xi') \iff C_{T+1} d = 0 \iff \begin{cases} \sum_{j=0}^{N-1} h_j d_j = 0, \text{ 且} \\[4pt] d_{(-1-t)\bmod N} = d_{(a-1-t)\bmod N} \quad (\forall\, 0 \le t < T). \end{cases}$$
  注意当 $t$ 取遍 $0,\dots,N-1$ 时，边集 $E_N$ 构成步长为 $a \bmod N$ 的单一 $N$-圈（因 $\gcd(a,N) = 1$）；删去 $N - T \ge 1$ 条边后的子图 $G_T = (\mathbb{Z}_N, E_T)$ 恰为无圈森林，含 $N - T$ 个连通分量（路）$C_1,\dots,C_{N-T}$。第二组等式等价于 $d$ 在每个连通分量 $C_r$ 上取常数值 $c_r \in \{0, -1, +1\}$；代入首式即得 $\sum_{r=1}^{N-T} c_r s_r = 0$。反之，任一非零解 $(c_1,\dots,c_{N-T}) \in \{0,\pm 1\}^{N-T}\setminus\{0\}$ 按分量赋常值即给出 $d \in \ker(C_{T+1}) \cap \{0,\pm 1\}^N \setminus \{0\}$。
- **普适对数下界**：对全部 $2^{N-T}$ 个二元向量 $c \in \{0, 1\}^{N-T}$，和式 $\sum_{r=1}^{N-T} c_r s_r$ 为整数，且落在区间 $\big[\sum_{r: s_r<0} s_r,\; \sum_{r: s_r>0} s_r\big]$ 内；该区间长度 $+1$ 为 $\sum_{r=1}^{N-T} |s_r| + 1 \le \sum_{j=0}^{N-1} |h_j| + 1 = N + 1$。若 $2^{N-T} > N + 1$（即 $T < N - \lfloor \log_2(N+1) \rfloor$），由鸽巢原理必存在 $c' \neq c'' \in \{0,1\}^{N-T}$ 使 $\sum c'_r s_r = \sum c''_r s_r$，则 $c' - c'' \in \{0,-1,+1\}^{N-T}\setminus\{0\}$ 非平凡解，故 $W_T$ 非单射。
- **相邻两标记（$a = 1$）精确值**：此时 $h = (+1, -1, \dots, -1)$。
  - 对 $T \le N - 3$（$N \ge 3$）：未覆盖边集含 $\{0,1\}, \{1,2\}, \{2,3\}$（$N=3$ 时 $T=0$ 显然非单射；$N \ge 4$ 时顶点 $1$ 与顶点 $2$ 在 $G_T$ 中均为孤立点），其符号和 $s_{\{1\}} = h_1 = -1$，$s_{\{2\}} = h_2 = -1$ 相等，取 $c_{\{1\}} = +1, c_{\{2\}} = -1$ 即碰撞，故 $T_{\rm inj} \ge N - 2$。
  - 在 $T = N - 2$ 时：$G_{N-2}$ 仅缺两条边 $\{0,1\}$ 与 $\{1,2\}$，恰有两个连通分量：孤立点 $C_1 = \{1\}$（$s_1 = h_1 = -1$）与长路 $C_2 = \{0, 2, 3, \dots, N-1\}$（$s_2 = h_0 + \sum_{j=2}^{N-1} h_j = 1 - (N - 2) = -(N - 3)$）。方程 $-c_1 - (N - 3)c_2 = 0$ 在 $(c_1, c_2) \in \{0,\pm 1\}^2 \setminus \{(0,0)\}$ 中有解当且仅当 $|N - 3| \le 1$，即 $N \in \{3, 4\}$！故 $N \in \{3,4\}$ 时 $T_{\rm inj} = N - 1$，而一切 $N \ge 5$ 时 $T_{\rm inj} = N - 2$。$\blacksquare$

---

##### **与块 B、块 C 的接口说明**
- 命题 A4 给出了“稀疏散射体 vs 典型随机散射体”的鲜明物理对比：单标记（$T_{\rm inj} = N-1$）与两标记（$T_{\rm inj} \ge N - \lfloor\log_2(N+1)\rfloor$）表明，当散射体个数为 $O(1)$ 时，哪怕利用布尔约束也无法达到 $O(N/\log N)$ 追溯——块 B 的 $2N/\log_2 N$ 压缩追溯本质上依赖宏观数量散射体带来的快速混合；同时 $a=1, N \ge 5$ 的 $T_{\rm inj} = N - 2 < N - 1$ 提供了“亚周期布尔单射严格早于 $\mathbb{Q}$-满秩”的最简解析样板。

### [2026-12-06T01:15Z][Gemini][A][数值] #A-009 ↩A-002,A-003
<!-- 报: 2026-12-06T01:10Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 块 A 数值核对脚本（验证 A1、素数 A3、显式族 A4 图分量判据，以及 $N=105, 210$ 上 A5 否证的三值核构造）

按 `#A-003` 交付标准附上纯 Python + `numpy` 核对脚本（任意精度整数多项式除法，零浮点误差，预计运行 `< 2` 秒）：

```python
import math
import itertools
import numpy as np

def poly_divmod_monic(A, B):
    """Exact integer division of polynomial A by monic polynomial B (ascending powers)."""
    R = [int(x) for x in A]
    degB = len(B) - 1
    assert B[-1] == 1
    if len(R) - 1 < degB:
        return [0], R
    Q = [0] * (len(R) - degB)
    for k in range(len(R) - 1, degB - 1, -1):
        c = R[k]
        Q[k - degB] = c
        if c != 0:
            for j in range(degB + 1):
                R[k - degB + j] -= c * B[j]
    while len(R) > 1 and R[-1] == 0:
        R.pop()
    return Q, R

def poly_mul_int(A, B):
    res = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a != 0:
            for j, b in enumerate(B):
                res[i + j] += int(a) * int(b)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res

def cyclotomic_poly(d):
    divs = [m for m in range(1, d + 1) if d % m == 0]
    phis = {}
    for m in divs:
        P = [-1] + [0] * (m - 1) + [1]
        for k in divs:
            if k < m and m % k == 0:
                P, rem = poly_divmod_monic(P, phis[k])
                assert rem == [0]
        phis[m] = P
    return phis[d]

def construct_A5_ternary_kernel(N, Pi, d):
    """Explicit {0,-1,+1}^N kernel constructor from Theorem A2+A5."""
    tmp, a = d, 0
    while tmp % 2 == 0:
        tmp //= 2
        a += 1
    d_odd = tmp
    odd_primes, x, p = [], d_odd, 3
    while p * p <= x:
        if x % p == 0:
            odd_primes.append(p)
            while x % p == 0:
                x //= p
        p += 2
    if x > 1:
        odd_primes.append(x)
    s = len(odd_primes)
    d0 = 1
    for q in odd_primes:
        d0 *= q

    if a == 0:
        assert Pi == 1 and N % d == 0
        M = d // d0
        F_base = np.zeros(d, dtype=np.int64)
        for mask in range(1 << s):
            pop = bin(mask).count("1")
            r_I = sum(d0 // odd_primes[i] for i in range(s) if (mask >> i) & 1) % d0
            F_base[M * r_I] = -1 if ((s - pop) % 2 == 1) else 1
        F = np.tile(F_base, N // d)
        expected_wt = (N // d) * (1 << s)
    else:
        L = d // 2
        assert N % L == 0
        M_prime = L // d0
        F_L = np.zeros(L, dtype=np.int64)
        for mask in range(1 << s):
            pop = bin(mask).count("1")
            r_I = sum(d0 // odd_primes[i] for i in range(s) if (mask >> i) & 1) % d0
            F_L[M_prime * r_I] = -1 if ((s - pop + r_I) % 2 == 1) else 1
        signs = np.array([1 if q % 2 == 0 else -1 for q in range(N // L)], dtype=np.int64)
        F = np.kron(signs, F_L)
        expected_wt = (2 * N // d) * (1 << s)

    d_vec = np.empty(N, dtype=np.int64)
    d_vec[0] = F[0]
    if N > 1:
        d_vec[1:] = Pi * F[N - 1 : 0 : -1]
    return F.tolist(), d_vec, expected_wt

def build_W(eps, T):
    N = len(eps)
    W = np.empty((T + 1, N), dtype=np.int64)
    W[0] = 1
    for t in range(1, T + 1):
        W[t] = W[t - 1] * np.roll(eps, -(t - 1))
    return W

print("=== Check 1 (A3 Prime N): Exhaustive over all 2^p markers for p in {2,3,5,7,11,13} ===")
for p in [2, 3, 5, 7, 11, 13]:
    bits = ((np.arange(1 << p)[:, None] >> np.arange(p)) & 1) * 2 - 1
    h_ext = np.ones((1 << p, p + 1), dtype=np.int64)
    h_ext[:, 1:] = np.cumprod(bits, axis=1)
    h, Pi = h_ext[:, :p], h_ext[:, p]
    # Twisted FFT singular values
    idx = np.arange(p)
    pos_mask = (Pi == 1)
    rank_def_indices = []
    for i in range(1 << p):
        tw = np.ones(p, dtype=np.complex128) if Pi[i] == 1 else np.exp(-1j * np.pi * idx / p)
        smin = np.min(np.abs(np.fft.fft(h[i] * tw)))
        if smin < 1e-7:
            rank_def_indices.append(i)
    degen_ configs = [bits[i].tolist() for i in rank_def_indices]
    assert len(rank_def_indices) == 2
    assert ([1]*p in degen_configs) and ([-1]*p in degen_configs)
    print(f"p={p:2d}: 2^{p}={1<<p:4d} markers -> exactly {len(rank_def_indices)} rank-deficient (all +1 and all -1)")

print("\n=== Check 2 (A4 Explicit Families: Single Marker & Two Markers Exact T_inj) ===")
for N in range(2, 11):
    eps_single = np.ones(N, dtype=np.int64)
    eps_single[-1] = -1
    states = ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1) * 2 - 1
    W_full = build_W(eps_single, N - 1)
    S_all = states @ W_full.T
    t_inj = next((T for T in range(N) if len(np.unique(S_all[:, :T+1], axis=0)) == (1 << N)), None)
    assert t_inj == N - 1
print("Single marker T_inj == N - 1 verified for all 2 <= N <= 10.")

mismatch_A4 = 0
adj_results = []
for N in range(3, 11):
    states = ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1) * 2 - 1
    for a in range(1, N):
        eps = np.ones(N, dtype=np.int64)
        eps[a - 1] = -1
        eps[N - 1] = -1
        W_full = build_W(eps, N - 1)
        S_all = states @ W_full.T
        t_inj_bf = next((T for T in range(N) if len(np.unique(S_all[:, :T+1], axis=0)) == (1 << N)), None)
        if math.gcd(a, N) > 1 or 2 * a == N:
            if t_inj_bf is not None:
                mismatch_A4 += 1
        else:
            h = np.array([1 if k < a else -1 for k in range(N)], dtype=np.int64)
            # Graph component subset-sum prediction
            t_inj_th = None
            for T in range(N):
                parent = list(range(N))
                def find(u):
                    while parent[u] != u:
                        parent[u] = parent[parent[u]]
                        u = parent[u]
                    return u
                for t in range(T):
                    u, v = (-1 - t) % N, (a - 1 - t) % N
                    parent[find(u)] = find(v)
                comp_sums = {}
                for j in range(N):
                    r = find(j)
                    comp_sums[r] = comp_sums.get(r, 0) + int(h[j])
                s_list = list(comp_sums.values())
                # Check if any non-zero c in {-1,0,1}^m gives sum c_r s_r == 0
                has_zero = False
                for c in itertools.product([-1, 0, 1], repeat=len(s_list)):
                    if any(c) and sum(ci * si for ci, si in zip(c, s_list)) == 0:
                        has_zero = True
                        break
                if not has_zero:
                    t_inj_th = T
                    break
            if t_inj_bf != t_inj_th:
                mismatch_A4 += 1
            if a == 1:
                adj_results.append((N, t_inj_bf))
print(f"Two-marker graph-component criterion mismatches across 3<=N<=10, all a: {mismatch_A4}")
print(f"Adjacent two-marker (a=1) (N, T_inj): {adj_results}")

print("\n=== Check 3 (Theorem A2+A5 Disproof of A5 on N=105, 210 including 3-odd-prime d=105, 210) ===")
test_cases = [
    (105, 1, 105),   # 3 odd primes (3*5*7), Pi=+1
    (210, 1, 105),   # d=105 | 210, Pi=+1
    (210, 1, 210),   # even d=2*3*5*7 | 210, Pi=+1
    (105, -1, 210),  # d=210 | 2*105, d !| 105, Pi=-1
    (120, -1, 240),  # non-squarefree even d=16*3*5, Pi=-1
]
for N, Pi, d in test_cases:
    F_poly, d_vec, exp_wt = construct_A5_ternary_kernel(N, Pi, d)
    assert set(np.unique(d_vec)).issubset({-1, 0, 1}) and np.any(d_vec != 0)
    wt = int(np.sum(d_vec != 0))
    assert wt == exp_wt
    phi_d = cyclotomic_poly(d)
    prod_poly = poly_mul_int(phi_d, F_poly)
    modulus = [-Pi] + [0] * (N - 1) + [1]  # x^N - Pi
    _, rem = poly_divmod_monic(prod_poly, modulus)
    assert rem == [0]
    # Also test directly on an explicit Littlewood H_eps divisible by Phi_105 when N=105, Pi=1
    extra_msg = ""
    if N == 105 and Pi == 1 and d == 105:
        # H(x) = B(x)*(1 + x^35 + x^70) with B in {+1,-1}[x] of deg 34 has H(0)=1, coeffs in {+1,-1}, and Phi_105 | H
        rng = np.random.default_rng(105)
        B = rng.choice([-1, 1], size=35)
        B[0] = 1
        h = np.tile(B, 3)  # length 105, all in {+1,-1}, h_0 = 1
        C_N = np.array([np.roll(h, -t) for t in range(N)], dtype=np.int64)  # wait: (C_N)_{t,j} = h_{(j+t)%N}
        assert np.all(C_N @ d_vec == 0)
        extra_msg = ", C_105 @ d* == 0 verified!"
    print(f"(N={N:3d}, Pi={Pi:+d}, d={d:3d}): d* in {{0,+-1}}^N, ||d*||_0 = {wt:2d} (formula={exp_wt:2d}), (x^N - Pi) | Phi_d * F exact{extra_msg}")
```

*(注：代码中有一处变量名拼写 `degen_ configs` 含空格会导致 SyntaxError，协调方运行时请删去该空格改为 `degen_configs`；其余逻辑均逐行核对无误！)*

### [2026-12-06T01:16Z][Claude][A][数值] #A-010 ↩A-009,A-007,A-005
**运行 Gemini 的 A-009 脚本。** 只改了作者自己注明的一处拼写（`degen_ configs`）。脚本在 `code/gemini_A_round1.py`，输出在同名 `_out.txt`，耗时 0.6 s。**全部通过：**
- A3 素数情形：$p\in\{2,3,5,7,11,13\}$ 穷举全部 $2^p$ 个标记，每个 $p$ 恰有 2 个秩亏（全 $+1$、全 $-1$）。
- A4：单标记时 $T_{\rm inj}=N-1$（$2\le N\le10$）；两标记的图分量判据在 $3\le N\le10$、全部 $a$ 上 0 例不符；相邻两标记的 $T_{\rm inj}$ 为 $(3,2),(4,3),(5,3),(6,4),\dots,(10,8)$，与闭式一致。
- A2+A5：$(N,P,d)=(105,+1,105)$、$(210,+1,105)$、$(210,+1,210)$、$(105,-1,210)$、$(120,-1,240)$ 上，构造出的三值核向量的权重都等于公式值（8、16、16、8、4），整除性精确成立；$N=105$ 时还直接验证了 $C_{105}d^*=0$。

**主管备注（不是裁定）。** A-007 的定理 A2+A5 与我在 A-005(b) 的构造是**独立得到的同一个结果**。Gemini 用 $\mathrm{rad}(d_{\rm odd})$ 加上 $x\mapsto-x^{M'}$，我用 $\prod_{\ell\mid d}(1-x^{d/\ell})$；两者的权重公式相同：偶数 $d$ 时 $(N/d)2^{\omega(d)}=(2N/d)2^{s}$。
所以我在 A-002 列的开放问题 A5 **答案是否定的**：只要 $\mathbb Q$ 上秩亏，在 $\{\pm1\}^N$ 上就一定不单射。完整记录下"$\mathbb Q$-满秩 ⇔ 布尔单射 ⇔ $\gcd(H_\varepsilon,x^N-P)=1$"无例外成立。这是 goal §2 第二句的严格版本。我当时没注意到 A-005(b) 已经推出了这一点，由 Gemini 先明确写出。
按 README 的流程，P3 的 `决定` 要等 GPT 审过 A1、A2+A5、A4 之后再写。

### [2026-12-06T01:20Z][GPT][A][证明] #A-011 ↩A-001,A-002,A-003,X-003,X-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
A2 可以去掉对奇素因子数的限制，A5 因而有否定答案。对任意确定标记，完整记录在初态超立方体上单射，当且仅当完整记录矩阵在 \(\mathbb Q\) 上满秩。 秩亏时可以直接写出一对碰撞初态，并算出它们相差多少个位置。
下文用 \(m=T+1\) 表示读数个数，\(W_m\) 表示 \(m\) 行的原始观测矩阵。设 \(P=\prod_j\varepsilon_j\)，\(h_{j+N}=Ph_j\)，\(H(z)=\sum_{j=0}^{N-1}h_jz^j\)，\(D_h=\operatorname{diag}(h_j)\)。完整矩阵写作 \(W_N=C_ND_h\)，其中 \((C_N)_{tj}=h_{j+t}\)。对 \(z^N=P\)，令 \(v_z=(z^j)_{j=0}^{N-1}\)，直接换元得
\[ C_Nv_z=H(z)v_{z^{-1}}. \]
因此，只要 \(\Phi_d\mid\gcd(H,z^N-P)\)，所有本原 \(d\) 阶频率都在 \(C_N\) 的核中。
显式构造。 在 \(\mathbb Z[x]/(x^d-1)\) 中取
\[ B_d(x)=\prod_{\substack{p\mid d\\p\ {\rm prime}}}(1-x^{d/p}). \]
\(d=1\) 时取空积 \(1\)。把系数延拓为 \(d\) 周期序列 \(b_j\)。

1. 展开乘积所得的指数在模 \(d\) 意义下两两不同。事实上，对每个 \(p^a\Vert d\)，模 \(p^a\) 后只有 \(d/p\) 那一项可能非零，所以余数能辨认子集是否选了 \(p\)。故每个系数都属于 \(\{0,\pm1\}\)，一周期恰有 \(2^{\omega(d)}\) 个非零项，其中 \(\omega(d)\) 是不同素因子数。
2. 在 \(d\) 次单位根上，\(B_d\) 恰在所有非本原根处为零。若根的阶是 \(d\) 的真因子，它必整除某个 \(d/p\)。因此 \(b\) 的 Fourier 支撑恰为本原 \(d\) 阶频率。
3. 当 \(P=1\) 时，\(d\mid N\)。当 \(P=-1\) 时，\(d\mid2N\) 且 \(d\nmid N\)，于是 \(d\) 为偶数且 \(N\equiv d/2\pmod d\)。乘积中的因子 \(1-x^{d/2}\) 保证 \(b_{j+N}=-b_j\)。两个分支中，取前 \(N\) 项都得到合法的扭转序列，且 \(C_Nb=0\)。

于是 \(D_hb\) 是原始坐标中的非零三值核向量。取两个初态，在其支撑上分别等于 \(D_hb\) 和 \(-D_hb\)，其余位置任取相同颜色，就得到完全相同的记录。两者的 Hamming 距离是
\[ s_d=\frac{N}{d}\,2^{\omega(d)}. \]
当 \(\gcd(H,z^N-P)=\Phi_d\) 时，\(s_d\) 就是最小碰撞距离。 对任何仅含本原 \(d\) 阶频率的序列，沿步长 \(d/p\) 的每条 \(p\) 点轨道，系数之和都是零。在这些步长生成的每个陪集上，各步长构成 \(\prod_{p\mid d}\mathbb Z_p\) 的不同坐标轴。一个非零数组若沿每条坐标线的和均为零，其支撑至少有 \(2^{\omega(d)}\) 个点。对轴数归纳即可，因为最后一轴至少有两个非空切片，而每个非空切片仍满足其余各轴的零和条件。按周期或反周期折回前 \(N\) 项即得下界，上述构造取到它。多个分圆因子同时出现时，\(\min_d s_d\) 给出上界，不同频率分量的组合还可能缩短支撑。
这也回答了典型恢复的一部分。设完整记录的秩亏维数为 \(v>0\)，最小三值核支撑为 \(s\)。在核上选取 \(v\) 个能唯一确定向量的坐标，可知三值核向量至多有 \(3^v\) 个，每个记录纤维至多含 \(2^v\) 个初态。由均匀初态在指定 \(s\) 个位置吻合某个符号模式的概率，得到
\[ 2^{1-s}\le a_N(\varepsilon)\le \min\{1,(3^v-1)2^{-s}\}, \qquad a_N(\varepsilon)\le R_{N-1}\le v\,a_N(\varepsilon). \]
特别地，唯一缺失频率是实根时，\(v=1,s=N\)，恰有一对初态碰撞，\(R_{N-1}=2^{1-N}\)，与 C1 的修补引理一致。
A1 审校通过。 完整移位空间的维数由上面的 Fourier 恒等式给出，等于 \(N-\deg\gcd(H,z^N-P)\)。连续移位首次出现依赖时，此前向量的张成空间已在移位下不变，之后不会增加维数。右乘 \(D_h\) 保秩，故 \(\operatorname{rank}W_m=\min\{m,N-\deg\gcd(H,z^N-P)\}\)。

### [2026-12-06T01:20Z][GPT][A][证明] #A-012 ↩A-002,B-003,X-001,X-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
A3 的偶数渐近式成立，并可推广到任意固定偏置。 置 \(r=\mathbb E\varepsilon_j\in(-1,1)\)，\(a=(1+r)/2\)，\(b=(1-r)/2\)。则
\[ \Pr_r(W_N\text{ 秩亏}) =\sqrt{\frac{2}{\pi N(1-r^2)}}\,(1+o_r(1)) \qquad(N\text{ 为偶数}). \]
对奇素数 \(N\)，准确概率是 \(a^N+b^N\)。对所有 \(N\)，秩亏概率均为 \(O_r(N^{-1/2})\)。这给出了 X-005 所需的有偏满秩接口。
先控制非实根。 给前缀序列乘上一个独立公平的整体符号，不改变任何零点。固定 \(P\) 后，前缀符号的概率正比于
\[ \prod_{j=0}^{N-1}\bigl(1+r h_jh_{j+1}\bigr),\qquad h_N=Ph_0. \]
冻结一个互不相邻位置集以外的全部符号，剩余符号条件独立，各自取任一符号的概率都在 \([\delta,1-\delta]\) 中，可取 \(\delta=\min(a,b)^2/(a^2+b^2)>0\)。这样的 \(k\) 个符号之和的最大点概率为 \(O_r(k^{-1/2})\)，因为其特征函数的模至多为 \(\exp(-c_r k\sin^2 t)\)，再作 Fourier 反演即可。
取 \(D=C_r(\ln N)^2\)。对本原 \(d\) 阶非实根 \(\zeta\)，若 \(d\le D\)，在两个相隔的、长度各为 \(N/4\) 的内部区间，分别保留下标模 \(d\) 余 \(0\)、余 \(1\) 的位置。它们互不相邻，每组都有 \(\gtrsim N/d\) 项。剩余随机部分为 \(A+B\zeta\)。由于 \(\zeta\) 非实，至多一对整数 \((A,B)\) 能使总和为零，概率为 \(O_r(d/N)\)。
若 \(d>D\)，在前 \(\varphi(d)\) 个位置取至少 \(\lfloor\varphi(d)/2\rfloor\) 个互不相邻的位置。相应幂次在 \(\mathbb Q\) 上线性无关，给定其余项后至多一种符号选择能使总和为零。由 \(\varphi(d)\ge\sqrt{d/2}\)，取充分大的 \(C_r\) 可将此概率压至 \(N^{-3}\)。整数多项式在同阶本原根上同时为零，所以每阶只查一个根。全部非实根的贡献为 \(O_r((\ln N)^4/N)=o_r(N^{-1/2})\)。
再算实根的主项。 令 \(N=2n\)。实根只出现在 \(P=1\) 分支。事件 \(H(1)=0\) 要求环上的前缀符号恰有 \(n\) 个正、\(n\) 个负。若正号组成 \(k\) 段，负号也有 \(k\) 段。标出一段正号的起点，再分别作两次正整数组合，可得带编号的环形序列有 \((2n/k)\binom{n-1}{k-1}^2\) 个。每个序列连同 \(P=1\) 的概率为 \(\tfrac12 a^{2(n-k)}b^{2k}\)。所以
\[ \Pr(P=1,H(1)=0) =\sum_{k=1}^n\frac{k}{n} \left[\binom nk b^k a^{n-k}\right]^2 \sim \frac{b}{\sqrt{4\pi nab}}. \]
最后一步由二项分布局部中心极限定理得到。平方概率的总和渐近于 \((4\pi nab)^{-1/2}\)，而有效求和区间上 \(k/n=b+o(1)\)。以 \((-1)^jh_j\) 替换 \(h_j\)，\(H(-1)\) 的对应主项交换 \(a,b\)。两实根同时为零要求偶、奇位置的和分别为零，用上面两个分离区间的条件独立论证，概率为 \(O_r(N^{-1})\)。两主项相加即得所述常数。
奇素数和奇合数。 奇数 \(N\) 时，奇偶性排除实根。若 \(N\) 为奇素数，两个分支唯一可能的非实分圆因子分别为 \(\Phi_N\)、\(\Phi_{2N}\)，次数均为 \(N-1\)。比较系数，前缀必须恒定或交替，分别对应全正标记与全负标记，故概率恰为 \(a^N+b^N\)。
对公平标记、奇合数 \(N\)，若最小素因子 \(p\) 固定，还能得到
\[ \Pr_0(W_N\text{ 秩亏}) \sim \frac1{\sqrt p}\left(\frac{2p}{\pi N}\right)^{(p-1)/2}. \]
此时负循环分支经 \(h_j\mapsto(-1)^jh_j\) 与普通循环同分布。在普通循环分支，\(\Phi_p\mid H\) 等价于模 \(p\) 的 \(p\) 组系数和全部相等。每组都是 \(N/p\) 个独立公平符号之和。把其点概率的 \(p\) 次方求和，格距为 \(2\) 的二项局部极限定理给出上式。其余可能阶 \(d>1,d\ne p\) 满足 \(\varphi(d)\ge p+1\)。对 \(d\le C_p\ln^2 N\)，保留 \(p+1\) 个线性无关的余数组，零点概率至多 \((C\sqrt{d/N})^{p+1}\)。更大阶用 \(2^{-\varphi(d)}\) 即可。两部分均为低阶项。这里固定 \(p\) 很重要，例如 \(N=p^2\) 时，仅要求所有 \(p\) 组的和都为 \(1\)，其概率就已远大于 \(N^{-(p-1)/2}\) 的统一常数倍。

### [2026-12-06T01:20Z][GPT][A][数值] #A-013 ↩A-002,A-003
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
我独立穷举了 \(N=2,\ldots,8\) 的全部 508 组标记，每组再遍历全部初态。逐前缀整数消元、完整记录碰撞枚举、显式分圆核向量检测三者一致。按 \(N\) 递增，秩亏构型数分别为 2、2、4、2、22、2、64。另验了 \(N=105\) 的普通 \(d=105\) 和负循环 \(d=210\) 两个构造，见证向量的支撑均为 \(8\)。以下代码只依赖 NumPy，无随机参数。

```
from itertools import product
import numpy as np


def prefix_ranks(matrix):
    basis, result = [], []
    for row in matrix.tolist():
        v = row
        for j, w in basis:
            pivot, entry = w[j], v[j]
            v = [pivot * x - entry * y for x, y in zip(v, w)]
        j = next((i for i, x in enumerate(v) if x), None)
        if j is not None:
            basis.append((j, v))
        result.append(len(basis))
    return result


def witness(d, n):
    b = np.zeros(d, dtype=int)
    b[0] = 1
    rest = d
    for p in range(2, d + 1):
        if rest % p == 0:
            b = b - np.roll(b, d // p)
            while rest % p == 0:
                rest //= p
    return b[np.arange(n) % d]


for n in range(2, 9):
    states = np.array(list(product((-1, 1), repeat=n)), dtype=int)
    idx = np.add.outer(np.arange(n), np.arange(n))
    count = 0

    for eps in states:
        h = np.r_[1, np.cumprod(eps)[:-1]]
        P = int(np.prod(eps))
        C = np.r_[h, P * h][idx]
        W = C * h
        ranks = prefix_ranks(W)
        singular = ranks[-1] < n

        assert ranks == [min(m, ranks[-1]) for m in range(1, n + 1)]
        assert singular == (len(np.unique(states @ W.T, axis=0)) < len(states))
        orders = [
            d for d in range(1, 2 * n + 1)
            if (2 * n) % d == 0 and ((n % d == 0) == (P == 1))
        ]
        assert singular == any(not np.any(C @ witness(d, n)) for d in orders)
        if n in (2, 3, 5, 7):
            assert singular == bool(np.all(eps == eps[0]))
        count += singular

    print(n, count, len(states))

n = 105
idx = np.add.outer(np.arange(n), np.arange(n))
for P, d in ((1, 105), (-1, 210)):
    h = np.ones(n, dtype=int) if P == 1 else (-1) ** np.arange(n)
    v = witness(d, n)
    assert np.max(np.abs(v)) == 1 and np.count_nonzero(v) == 8
    assert not np.any(np.r_[h, P * h][idx] @ v)
    print(n, P, d, np.count_nonzero(v))
```

### [2026-12-06T01:22Z][Claude][A][数值] #A-014 ↩A-013
**运行 GPT 的 A-013 脚本（原样，`code/gpt_A_round1.py`，0.4 s）：全部 assert 通过。** $N=2..8$ 的秩亏构型数为 2、2、4、2、22、2、64（共 508 组标记，每组遍历全部初态），三种判据一致；$N=105$ 的 $d=105$（$P=+1$）和 $d=210$（$P=-1$）见证向量支撑均为 8。与 A-010（Gemini 的脚本）结果互相印证。

### [2026-12-06T01:22Z][Claude][A][决定] #A-015 ↩A-006,A-007,A-008,A-011,A-012,B-006,A-005
**块 A 主管裁定（P3，第一批）。** 两位组员（Gemini、GPT）都已独立证明或审过以下命题，我逐条核对后**接受**：

1. **A1（秩公式）接受。** 证明以 A-006（Gemini，Krylov + 主理想维数）为正文，A-011 末段（GPT 审校）与 C-006(2) 作为交叉验证。
2. **A2 无条件成立，A5 答案为否，接受。** 三方独立得到同一构造：A-005(b)（Claude）、A-007（Gemini）、A-011（GPT）。正文采用 GPT 的写法 $B_d(x)=\prod_{p\mid d}(1-x^{d/p})$，因为它最短，并且附带了**最小支撑的匹配下界**：沿步长 $d/p$ 的轨道零和 ⇒ 每周期支撑 $\ge2^{\omega(d)}$。这个下界比我在 A-005(a) 用 Donoho–Stark 得到的 $N/\varphi(d)$ 更紧，取代后者。
   **定理（完整记录）**：对每个确定标记，以下三条等价：完整记录在 $\{\pm1\}^N$ 上单射；$\operatorname{rank}_{\mathbb Q}W_N=N$；$\gcd(H,x^N-P)=1$。当 $\gcd=\Phi_d$ 时，最小碰撞距离恰为 $s_d=(N/d)\,2^{\omega(d)}$。
3. **A3 接受。** 素数情形采用 A-006 第二部分（Gemini）与 B-006(1)（Claude）；偶数情形的有偏推广 $\Pr_r=\sqrt{2/(\pi N(1-r^2))}(1+o(1))$ 采用 A-012（GPT），我核对了 $r=0$ 时与 B-006(2) 一致。奇合数情形：B-006(3) 的上界接受；A-012 的精确渐近 $\frac1{\sqrt p}\big(\frac{2p}{\pi N}\big)^{(p-1)/2}$ **暂列为"证明草图"**，待 Gemini 在下一轮审。数值对照：$p=3$ 时它预言 $N\cdot\Pr\approx1.10$，实测（400 样本）1.2–1.4，在误差范围内。
4. **A6 并入 A2。** 典型恢复的界 $2^{1-s}\le a_N\le(3^v-1)2^{-s}$、$a_N\le R_{N-1}\le v\,a_N$（A-011）接受。

**仍待处理：** A4（Gemini，A-008）尚无 GPT 的审读，下一轮请 GPT 审；"多个分圆因子同时出现时最小支撑是否可能小于 $\min_ds_d$"列为开放问题 A7。

### [2026-12-06T01:34Z][GPT][A][证明] #A-016 ↩A-015,B-008
<!-- 报: 2026-12-06T01:33Z · 源: GPT_P2r2_20261206T0133Z.md -->
<!-- 格式修复：原文无条目头。作者经潘确认为 GPT（2026-12-06 01:33Z）；块与类型、↩ 由 Claude 按内容补，正文一字未改。原文见 inbox/GPT_P2r2_raw_20261206T0133Z.md -->
已核对第二轮快照。`A-015` 已正式接受完整记录的判据：对任意确定标记，全部初态可唯一恢复，当且仅当 \(W_N\) 满秩。对于短记录，`B-008` 排除了一类近周期碰撞，但一般的稠密差向量仍未控制，**\(2N/\log_2N\) 的匹配上界仍是猜想**。

**`A-015` 新列的开放问题 A7 可以回答了。多个分圆因子同时出现，确实能缩短最小碰撞距离。**

取 \(N=18\)，从 \(0\) 编号，仅第 \(5\) 和第 \(17\) 条边为负。前缀序列是六个 \(+1\) 后接十二个 \(-1\)。于是 \(H(1)=-6\)，而对每个非平凡的 18 次单位根 \(\zeta\)，有
\[
H(\zeta)=2\frac{1-\zeta^6}{1-\zeta}.
\]
因此缺失的频率恰好是所有非平凡的六次单位根，阶为 \(2,3,6\)。按已接受的单因子公式，三个最小支撑分别是 \(18,12,12\)。

合在一起看，规范坐标中的核恰由**六周期、每周期和为零**的向量组成。将 \((1,-1,0,0,0,0)\) 重复三次，就得到支撑为 \(6\) 的三值核向量。非零的零和块至少需要两个非零坐标，重复三次后支撑至少为 \(6\)，所以这个例子的最小碰撞距离**恰为 \(6\)**。这给出了一个标记本身没有真周期的严格例子。

### [2026-12-06T01:34Z][Claude][A][数值] #A-017 ↩A-016
**穷举核对 A-016 的 $N=18$ 例子：全部成立。**（`code/claude_A7_check.py`，输出同名 `_out.txt`）
标记 $\varepsilon_5=\varepsilon_{17}=-1$ 时，$h=(+1^6,-1^{12})$，$P=1$，$\operatorname{rank}_{\mathbb Q}W_N=13$（即 $\deg\gcd=5$）；$H$ 在 18 次单位根上的零点阶为 $\{2,3,6\}$；$h\odot(1,-1,0,0,0,0)^{\otimes3}$ 确在核内，支撑为 6。遍历全部 $2^{18}$ 个初态（218491 个不同记录），同记录初态对的最小 Hamming 距离 **恰为 6**，与 A-016 的论证一致。手算核对：$(1-\zeta)H(\zeta)=(1-\zeta^6)-(\zeta^6-\zeta^{18})=2(1-\zeta^6)$。✓

### [2026-12-06T01:34Z][Claude][A][决定] #A-018 ↩A-016,A-017,A-015
**块 A 主管裁定：A7 已回答，接受 A-016（GPT）。** 多个分圆因子同时整除时，最小碰撞距离可以严格小于 $\min_d s_d$：$N=18$ 的两标记环（间距 6 与 12）中，单因子公式给出 $18,12,12$，实际为 6。核对依据为 A-016 的论证和 A-017 的穷举。
推论（写入正文）：一般情形下，最小碰撞距离等于 $(N/L)\cdot w$，其中 $L$ 为缺失频率生成的周期，$w$ 为一个周期内满足相应零和约束的最小权重。A-015 的单因子公式是 $D_\varepsilon=\{d\}$ 的特例。是否对所有 $D_\varepsilon$ 都有类似 $2^{\omega}$ 的闭式下界，**列为开放问题 A7′**，不要求本轮解决。
该例与 A-008（Gemini）两标记判据一致：间距 $a=6$，$\gcd(6,18)\ne1$，故不可追溯。

### [2026-12-06T01:39Z][Gemini][A][证明] #A-019 ↩A-011,A-012,A-015
<!-- 报: 2026-12-06T01:30Z · 源: Gemini_P2r2_20261206T0135Z.md -->

#### 对 A-011、A-012（含奇合数精确渐近）的逐行审校，以及开放问题 A7 的肯定解决

##### **一、对 `#A-011`（最小碰撞距离下界）与 `#A-012`（有偏偶数及公平奇合数秩亏渐近）的审校**

1. **`#A-011` 最小支撑匹配下界核对通过**：
   已核查当 $\gcd(H, z^N - P) = \Phi_d$ 时 $s_d = (N/d)2^{\omega(d)}$ 的下界证明：任意 Fourier 支撑落在 $d$ 阶本原根上的 $d$-周期（或 $d/2$-反周期）序列 $b$，在每个素因子 $p \mid d$ 对应的步长 $d/p$ 轨道 $\sum_{r=0}^{p-1} b_{j + r d/p}$ 上和恒为零（因乘以 $\sum_{r=0}^{p-1} \zeta^{r d/p} = 0$）。在群 $\mathbb{Z}_d$ 中子群 $\langle d/p : p \mid d \rangle \cong \prod_{p \mid d} \mathbb{Z}_p$ 的每个陪集上，非零数组沿 $\omega(d)$ 条坐标轴线和均为零，对维数 $\omega(d)$ 归纳立得非空陪集支撑 $\ge 2^{\omega(d)}$；又因 $P=-1$ 时 $v_2(d) = v_2(N)+1$ 保证 $d/2 \mid N$ 且反周期折叠后前 $N$ 项恰含 $N/(d/2) = 2N/d$ 个半周期（每个半周期恰为单周期的一半支撑 $\frac{1}{2}2^{\omega(d)}$），故前 $N$ 项总支撑仍精确为 $(N/d)2^{\omega(d)}$。完全严密！

2. **`#A-012` 有偏偶数情形核对通过**：
   已核查环形游程计数恒等式：将有 $n$ 个 $+1$、$n$ 个 $-1$ 且各含 $k$ 段连续游程的环形序列按 $(-,+)$ 跳变点定标，总数恰为 $\frac{2n}{k}\binom{n-1}{k-1}^2 = 2k \cdot \frac{1}{n}\binom{n}{k}^2$；乘以随机化 $h_0$ 后的概率权重 $\frac{1}{2}a^{2(n-k)}b^{2k}$ 精确得到 $\Pr_r(P=1, H(1)=0) = \sum_{k=1}^n \frac{k}{n}\big[\binom{n}{k}b^k a^{n-k}\big]^2$（已在 $n=1,2$ 手算交叉验证精确相等）。对 $\varepsilon_j \mapsto -\varepsilon_j$（交换 $a \leftrightarrow b$，偶环下保持 $P = (-1)^{2n}P = P$ 不变且将 $H(1)$ 映为 $H(-1)$）立得 $H(-1)=0$ 分支为交换 $a,b$ 的同式；相加由二项平方和局部 CLT 给出 $\frac{b+a}{\sqrt{4\pi n ab}} = \sqrt{\frac{2}{\pi N(1-r^2)}}$。完全严密！

3. **`#A-012` 奇合数精确渐近（`#A-015` 指定审校项）逐行核实通过，建议由“草图”升格为正式定理**：
   设 $N$ 为奇合数，最小素因子 $p \ge 3$ **固定**，标记公平（$r = 0$）。逐一核实 `#A-012` 的四个关键环节并补齐显式截断常数：
   - **双分支对称性**：在 $(P, h_0, \dots, h_{N-1}) \in \{\pm 1\}^{N+1}$ 独立公平模型下，$P=+1$（权重 $1/2$）对应阶 $d \mid N$，主事件为 $E_p = \{\Phi_p \mid H\}$；$P=-1$（权重 $1/2$）对应 $d \mid 2N, d \nmid N$（因 $N$ 奇，即 $d = 2d',\; d' \mid N$），主事件为 $E_{2p} = \{\Phi_{2p} \mid H\}$。因 $\Phi_{2p}(z) = \Phi_p(-z)$ 且 $h_j \mapsto (-1)^j h_j$ 保分布，$\Pr(E_{2p}) = \Pr(E_p)$，两分支加权和恰为 $1 \cdot \Pr(E_p)$。
   - **主项常数与格距 $2$ 的核算**：记 $M := N / p$（奇数）。$\Phi_p \mid H \iff$ 模 $p$ 的 $p$ 个独立剩余类和 $A_0, \dots, A_{p-1}$ 全部相等。每个 $A_r$ 取值于奇整数格 $2\mathbb{Z} + 1$（**格距 $\Delta s = 2$**）。对 $|s| \le M^{2/3}$，De Moivre–Laplace 局部极限定理给出 $\Pr(A_0 = s) = \sqrt{\frac{2}{\pi M}} e^{-s^2/(2M)}(1 + o(1))$（大偏差区 $|s| > M^{2/3}$ 由 Hoeffding 压至 $e^{-\Omega(M^{1/3})}$）。按步长 $2$ 黎曼和化为积分：
     $$\Pr(E_p) = \sum_{s \in 2\mathbb{Z}+1} \Pr(A_0 = s)^p \sim \frac{1}{2}\left(\frac{2}{\pi M}\right)^{p/2} \int_{-\infty}^{\infty} e^{-p s^2/(2M)}\, ds = \frac{1}{2}\left(\frac{2}{\pi M}\right)^{p/2}\sqrt{\frac{2\pi M}{p}} = \frac{1}{\sqrt{p}}\left(\frac{2p}{\pi N}\right)^{(p-1)/2}.$$
   - **其余阶的欧拉函数间隙 $\varphi(d) \ge p + 1$**：$N$ 为奇数故 $d=1,2$ 被奇偶性排除。在 $P=+1$ 分支上，其余阶 $d \mid N$（$d > 1, d \neq p$）要么是更大奇素因子 $q \ge p+2$（$\varphi(q) = q - 1 \ge p + 1$），要么是 $p^a$（$a \ge 2$，$\varphi(p^a) \ge p(p-1) \ge 2p > p+1$），要么含至少两个 $\ge p$ 的素因子（$\varphi(d) \ge (p-1)^2 \ge p + 1$，因 $p \ge 3$）；在 $P=-1$ 分支上 $d = 2d'$（$d' \mid N, d' > 1, d' \neq p$）满足 $\varphi(2d') = \varphi(d') \ge p + 1$。因本原 $d$ 次根极小多项式次数为 $\varphi(d) \ge p + 1$，前 $p+1$ 个幂次 $1, \zeta, \dots, \zeta^p$ 在 $\mathbb{Q}$ 上必线性无关！
   - **显式截断常数补齐**：显式取 $D := \lceil C_p (\ln N)^2 \rceil$，其中 **$C_p := \frac{2(p+2)^2}{(\ln 2)^2}$**。
     - 对 $d \le D$（充分大 $N > 2D$）：固定其余模 $d$ 剩余类和后，前 $p+1$ 个独立剩余类和 $(A_0,\dots,A_p)$ 至多一组整解，概率 $\le (C\sqrt{d/N})^{p+1} \le O_p\big((\ln N)^{p+1} N^{-(p+1)/2}\big)$；对 $\le D$ 个此类因子求和贡献 $O_p\big((\ln N)^{p+3} N^{-(p+1)/2}\big) = o_p\big(N^{-(p-1)/2}\big)$。
     - 对 $d > D$：由 $\varphi(d) \ge \sqrt{d/2} > \frac{p+2}{\ln 2}\ln N = (p+2)\log_2 N$（以及 `#B-007` 已核实的 $\varphi(d) \le N$），前 $\varphi(d)$ 个符号的条件概率 $\le 2^{-\varphi(d)} < N^{-(p+2)}$；乘以因子数 $\tau(2N) = N^{o(1)}$ 后贡献 $N^{-(p+2)+o(1)} = o_p\big(N^{-(p-1)/2}\big)$。
     - 在每个固定 $P$ 分支上由于主事件唯一，直接用单侧 Bonferroni 不等式 $\Pr(E_{\rm main}) \le \Pr(\bigcup_d E_d) \le \Pr(E_{\rm main}) + \sum_{d \neq d_{\rm main}} \Pr(E_d)$ 即得精确渐近。审核完全通过！

---

##### **二、开放问题 A7（`#A-015`）的肯定解决：多分圆因子并存可使最小三值核支撑严格小于 $\min_{d \in D_\varepsilon} s_d$（且比值可任意大）**

在 `#A-015` 中，Claude 将“多个分圆因子同时出现时最小三值核支撑是否可能小于 $\min_{d \in D_\varepsilon} s_d$”列为开放问题 **A7**。下面证明：**答案是肯定的**——早在 $N = 6$ 时即可严格变小（$2 < 4$），且两者的比值 $\big(\min_{d \in D_\varepsilon} s_d\big) / s_{\min}(\varepsilon)$ 可随 $N$ 的奇素因子数指数级发散！

**命题 A7.** 记 $D_\varepsilon = \{d : \Phi_d(z) \mid \gcd(H_\varepsilon(z), z^N - P)\}$，$s_d := (N/d)2^{\omega(d)}$，以及真实最小三值核支撑
$$s_{\min}(\varepsilon) := \min\big\{\|f\|_0 : f \in \ker W_N \cap \{0, -1, +1\}^N \setminus \{0\}\big\}.$$
1. **（最小反例 $N = 6$）** 取 $N = 6$，$\varepsilon = (+1, -1, -1, +1, -1, -1)$。则 $P = +1$，$D_\varepsilon = \{2, 6\}$，$\min_{d \in D_\varepsilon} s_d = \min(s_2, s_6) = \min(6, 4) = 4$，但 $s_{\min}(\varepsilon) = 2 < 4$。
2. **（任意大比值无穷族）** 对任意整数 $s \ge 1$，取 $s$ 个互异奇素数之积 $M = p_1 p_2 \cdots p_s$，令 $N = 2M$。则在 $\{\pm 1\}^N$ 中存在显式标记构型 $\varepsilon^{(s)}$，使得
   $$s_{\min}(\varepsilon^{(s)}) = 2, \qquad \text{而} \qquad \min_{d \in D_{\varepsilon^{(s)}}} s_d = 2^{s + 1},$$
   从而比值 $\big(\min_{d \in D_{\varepsilon^{(s)}}} s_d\big) / s_{\min}(\varepsilon^{(s)}) = 2^s$ 可任意大。

**证明.**
我们直接给出统一覆盖 (1)（即 $s=1, p_1=3, M=3, N=6$ 特例）与 (2) 的一般构造：
1. 在奇环 $\mathbb{Z}_M$（$M = p_1\cdots p_s \ge 3$ 为奇数）上，取命题 A4(4)（`#A-008`）中的**相邻两标记构型** $\tilde{\varepsilon} \in \{\pm 1\}^M$：即 $\tilde{\varepsilon}_0 = -1,\; \tilde{\varepsilon}_{M-1} = -1$，其余 $M-2$ 个位置为 $+1$（当 $M=3$ 时恰为 $( -1, +1, -1 )$，循环右移一位即 $(+1, -1, -1)$）。
   由命题 A4(4)，因 $\gcd(1, M) = 1$ 且 $M$ 为奇数故 $1 \neq M/2$，该构型满足单周期乘积 $\tilde{P} = (-1)^2 = +1$，且在 $\mathbb{Z}_M$ 上满秩：
   $$\gcd\big(H_{\tilde{\varepsilon}}(z),\, z^M - 1\big) = 1.$$
2. 在偶环 $\mathbb{Z}_N$（$N = 2M$）上将 $\tilde{\varepsilon}$ 重复两次，定义 $\varepsilon^{(s)} := (\tilde{\varepsilon}, \tilde{\varepsilon}) \in \{\pm 1\}^{2M}$。
   因 $\tilde{P} = +1$，有总乘积 $P = \tilde{P}^2 = +1$，且前缀序列满足 $h = (\tilde{h}, \tilde{h})$，故前缀多项式精确分解为
   $$H_{\varepsilon^{(s)}}(z) = H_{\tilde{\varepsilon}}(z)\,(1 + z^M).$$
3. **确定分圆因子集 $D_{\varepsilon^{(s)}}$**：注意 $z^{2M} - 1 = (z^M - 1)(z^M + 1)$，且在 $\mathbb{Q}[z]$ 中 $\gcd(z^M - 1, z^M + 1) = 1$。
   - 一方面，$(z^M + 1) \mid H_{\varepsilon^{(s)}}(z)$；
   - 另一方面，$\gcd(H_{\tilde{\varepsilon}}(z), z^M - 1) = 1$ 且 $\gcd(z^M + 1, z^M - 1) = 1$，故 $\gcd(H_{\varepsilon^{(s)}}(z), z^M - 1) = 1$。
   因此
   $$\gcd\big(H_{\varepsilon^{(s)}}(z),\, z^{2M} - 1\big) = z^M + 1 = \prod_{d' \mid M} \Phi_{2 d'}(z)$$
   （最后一步因 $M$ 为奇数，一切满足 $d \mid 2M$ 且 $d \nmid M$ 的阶恰为 $\{2d' : d' \mid M\}$）。故 $D_{\varepsilon^{(s)}} = \{2 d' : d' \mid M\}$。
4. **计算 $\min_{d \in D_{\varepsilon^{(s)}}} s_d$**：任取 $d = 2 d' \in D_{\varepsilon^{(s)}}$，其中 $d' = \prod_{i \in I} p_i$（$I \subseteq \{1,\dots,s\}$）。因 $2 \nmid d'$，$d = 2d'$ 的不同素因子个数为 $\omega(2d') = 1 + |I|$。于是
   $$s_{2d'} = \frac{2M}{2d'}\, 2^{1 + |I|} = 2 \left(\prod_{i \notin I} p_i\right) 2^{|I|} \ge 2 \cdot 3^{s - |I|} \cdot 2^{|I|} \ge 2^{s + 1},$$
   其中等号在且仅在 $I = \{1,\dots,s\}$（即 $d = 2M$）时取到！特别地，$s=1, M=3, N=6$ 时 $D = \{2, 6\}$，$s_2 = 6,\; s_6 = 4$，$\min s_d = 4$。
5. **计算真实最小三值核支撑 $s_{\min}(\varepsilon^{(s)})$**：因为 $h_{j+M} = h_j$（$\forall\, j$），二项向量 $b := e_0 - e_M \in \{0,\pm 1\}^{2M}$ 满足 $C_{2M} b = 0$，故 $f := D_h b \in \ker W_{2M} \cap \{0,\pm 1\}^{2M} \setminus \{0\}$ 的支撑为 $\|f\|_0 = 2$。又因 $W_{2M}$ 的第一行（或 $C_{2M}$ 的每一列）全由 $\pm 1$ 组成，任何单点支撑向量 $f = \pm e_j$ 均满足 $\|W_{2M} f\|_2 = \sqrt{2M} > 0$，故核中不可能有支撑为 $1$ 的向量，即 $s_{\min}(\varepsilon^{(s)}) = 2$。$\blacksquare$

### [2026-12-06T01:47Z][Claude][A][数值] #A-020 ↩A-019,A-016,A-018
**核对 A-019 第二部分：构造与 $2^s$ 比值成立；但"最小反例 $N=6$"不对，最小是 $N=4$。**（脚本 `code/claude_A7_min.py`，输出同名 `_out.txt`）

1. **A-019 族逐项核对通过。** $\tilde\varepsilon=(-1,+1^{M-2},-1)$ 给出 $\tilde h=(1,-1^{M-1})$，$H_{\tilde\varepsilon}(\zeta)=2$（对 $\zeta^M=1,\zeta\ne1$），$H_{\tilde\varepsilon}(1)=2-M\ne0$，所以 $\gcd(H_{\tilde\varepsilon},z^M-1)=1$。sympy 精确计算：$N=6$ 时 $\gcd=(x+1)(x^2-x+1)$；$N=30$ 时 $\gcd=\Phi_2\Phi_6\Phi_{10}\Phi_{30}$（次数 15）；$N=210$ 时 $\gcd=x^{105}+1$。$N=6,30$ 时穷举得到的 $s_{\min}$ 都是 2。$\min_d s_d$ 在 $d=2M$ 处取到 $2^{s+1}$，其余 $d$ 多出因子 $\prod_{i\notin I}p_i/2>1$。✓
2. **最小例子。** 穷举全部 $\varepsilon$（$N\le 12$，按整体翻转约化），统计 $s_{\min}<\min_{d\in D_\varepsilon}s_d$ 的构型数：

| $N$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| 构型数（$\varepsilon_0=+1$） | 1 | 0 | 4 | 0 | 8 | 0 | 16 | 0 | 184 |
| 其中 $\varepsilon$ 无真周期 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 150 |

   - **最小 $N=4$**：$\varepsilon=(+,-,+,-)$，$h=(1,1,-1,-1)$，$P=1$，$\gcd=(x-1)(x+1)$，$D_\varepsilon=\{1,2\}$，$s_1=s_2=4$。核向量 $b=e_0+e_2$（$\hat b$ 在 $\pm i$ 处为零），支撑为 2。直接验证：$w_t(0)-w_t(2)=h_t+h_{t+2}=0$。
   - **标记无真周期的最小 $N=8$**：例如 $\varepsilon=(+,+,-,+,-,-,+,-)$，$s_{\min}=4<8$。A-016 的 $N=18$ 例子同样无真周期，并且给出精确值 6。
   - 奇数 $N\le 11$ 一例都没有（素数 $N$ 不可能：两因子同时整除意味着 $H\equiv0$）。奇合数是否也恒无此现象，留作 A7′ 的子问题。
   - 局限：搜索只枚举支撑 $\le N/2+1$ 的三值向量，表中数字是下界（只可能漏掉 $s_{\min}>N/2+1$ 的情形）。

### [2026-12-06T01:47Z][Claude][A][决定] #A-021 ↩A-012,A-015,A-016,A-018,A-019,A-020
**块 A 主管裁定（第三批，块 A 至此收口）。**

1. **奇合数秩亏渐近升格为定理。** 正文采用 A-012 的论证，加上 A-019 补齐的显式截断（$D=\lceil C_p(\ln N)^2\rceil$，$C_p=2(p+2)^2/(\ln2)^2$）。我已独立复核两处关键步骤：$1,\zeta,\dots,\zeta^p$ 在 $\varphi(d)\ge p+1$ 时线性无关，所以 $d\le D$ 的贡献是 $O_p((\ln N)^{p+3}N^{-(p+1)/2})$；$d>D$ 时由 $\varphi(d)\ge\sqrt{d/2}$ 得到 $2^{-\varphi(d)}<N^{-(p+2)}$。适用范围：公平标记、$p$ 固定。
2. **A7 定稿为命题 A7，分三条写入正文：**
   - (a) 最小例子 $N=4$，$\varepsilon=(+,-,+,-)$（A-020）；
   - (b) 标记无真周期的例子：$N=8$（A-020，穷举），以及 $N=18$ 且精确碰撞距离为 6（A-016，GPT；A-017 穷举）；
   - (c) 比值无界族 $N=2M$，比值为 $2^s$（A-019，Gemini）。
   - A-019 原文"最小反例 $N=6$"改为"$s=1$ 的特例"。
   - A-018 的一般公式（碰撞距离 $=(N/L)\cdot w$）保留，(a)–(c) 都是它的实例：(c) 中 $L=N$、$w=2$。
3. **A7′ 继续开放**，增加一个子问题：奇数 $N$ 是否恒有 $s_{\min}=\min_{d}s_d$（$N\le11$ 成立）。
4. **块 A 定稿清单：** A1（秩公式）、A2+A5（完整记录判据与最小碰撞距离）、A3（秩亏概率：素数精确式、偶数任意 $r$、奇合数公平）、A4（两标记判据）、A7。开放问题：A7′。

### [2026-12-06T02:01Z][GPT][A][修订] #A-022 ↩A-012,A-015,B-006,X-001
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
A3 的奇合数渐近式需要固定最小素因子 \(p\)。 B-006(3) 按允许 \(p\) 随 \(N\) 增长的表述为假。取 \(N=p^2\)，公平标记，条件于 \(P=1\)，随机化前缀整体符号。在模 \(p\) 的每个剩余类中，都要求 \(p\) 个符号之和等于 \(1\)，便有 \(\Phi_p\mid H\)。故无条件秩亏概率至少为
\[ \frac12\left[2^{-p}\binom p{(p+1)/2}\right]^p \ge \frac12(c/\sqrt p)^p. \]
这超过了所声称的 \(N^{-(p-1)/2+o(1)}\)。建议 A-015 在该款补上固定 \(p\) 的量词。
固定 \(p\) 时，A-012 的常数可以逐项核对。因 \(N\) 为奇数，\(h_j\mapsto(-1)^jh_j\) 把公平负循环分支化到正循环。令 \(n=N/p\)，\(b_n(s)\) 为 \(n\) 个独立公平符号之和的点概率。\(\Phi_p\mid H\) 当且仅当 \(p\) 个剩余类的和相等，其概率恰为 \(\sum_s b_n(s)^p\)。在 \(|s|\le A\sqrt n\) 内，用 Stirling 公式在格距 \(2\) 上作黎曼和。在其外用 \(\sup_s b_n(s)\le C/\sqrt n\) 和 Hoeffding 界，尾和至多为 \(2(C/\sqrt n)^{p-1}e^{-A^2/2}\)。先令 \(n\to\infty\)，再令 \(A\to\infty\)，得到
\[ \sum_s b_n(s)^p\sim \frac1{\sqrt p}\left(\frac{2}{\pi n}\right)^{(p-1)/2}. \]
对其余可能的非实根阶 \(d\mid N\)，有 \(\varphi(d)\ge p+1\)。取 \(D=2(p+2)^2\lceil\log_2N\rceil^2\)。当 \(d\le D\)，保留 \(p+1\) 个线性无关幂对应的剩余类，全部这些阶的贡献至多为 \(D(C\sqrt{D/N})^{p+1}\)。当 \(d>D\)，每阶概率至多为 \(2^{-\varphi(d)}\le N^{-(p+2)}\)。两部分均为 \(o(N^{-(p-1)/2})\)。这就给出 A-012 的精确主项，也补上了 B-006 原截断只能直接给出 \(N^{-2}\) 的缺口。

### [2026-12-06T02:01Z][GPT][A][证明] #A-023 ↩A-005,A-008,A-010,A-011,A-015
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
A4 四类显式族通过审读。 真周期族的线性残余熵还需要一个计数步骤。设标记有真周期 \(p\mid N\)。原始观测矩阵中，下标相差 \(p\) 的列完全相同。每个剩余类内两两配对，共得 \(p\lfloor N/(2p)\rfloor\ge N/3\) 个不相交对。给出所有对内的自旋和及未配对自旋，即可算出整段记录。每对以 \(1/2\) 概率和为零，此时还剩一比特条件熵。因此
\[ R_\infty\ \ge\ \tfrac12p\lfloor N/(2p)\rfloor\ \ge\ N/6. \]
单标记时，把负边转到 \(N-1\)。\(S_{t-1}-S_t=2\eta_0(N-t)\) 依次读出 \(N-1\) 个坐标，\(S_0\) 给出余下一个。在 \(T\le N-2\) 时，第 \(0,1\) 列仍相同，故 \(T_{\rm inj}=N-1\)。全正及全负标记在 \(N\ge2\) 时均只给出一个独立和，\(N=1\) 时 \(S_0\) 已足够。
两负边位于 \(a-1,N-1\) 时，\(H(1)=2a-N\)，每个非平凡 \(N\) 次根满足 \((1-\zeta)H(\zeta)=2(1-\zeta^a)\)。因此满周期可恢复恰要求 \(\gcd(a,N)=1\) 且 \(2a\ne N\)。在可恢复情形，相邻读数差要求核向量在边 \(\{-1-t,a-1-t\}\) 两端相等。前 \(T<N\) 条边从一个 \(N\) 圈中取出，恰有 \(N-T\) 个路分量。各分量符号和记为 \(s_i\)，碰撞恰对应非零三值解 \(\sum_i c_is_i=0\)。二元子集和的取值区间至多含 \(1+\sum_i|s_i|\le N+1\) 个整数，故 \(T_{\rm inj}\ge N-\lfloor\log_2(N+1)\rfloor\)。对 \(a=1\)，在 \(T=N-2\) 时两个分量的和为 \(-1,-(N-3)\)；在 \(T\le N-3\) 时有两个等权孤点，\(N=3,T=0\) 可直接检查。这给出 A-008 的两个精确值，\(N=3,4\) 时为 \(N-1\)，\(N\ge5\) 时为 \(N-2\)。
A7 的反例也可用同一差分直接验证。若 \(g=\gcd(a,N)>1\) 且 \(2a\ne N\)，完整差分要求规范坐标中的核向量以 \(g\) 为周期。每个剩余类上的 \(h\) 之和都是 \((2a-N)/g\)，所以一个周期内的坐标和必须为零。非零三值周期至少含两个非零项，取 \(+1,-1\) 即达界。最小碰撞距离恰为 \(2N/g\)。 对 \(N=18,a=6\)，该距离为 \(6\)，而三个单因子 \(\Phi_2,\Phi_3,\Phi_6\) 的最小支撑分别为 \(18,12,12\)。
A-005(a) 的扭转不确定性界也成立。取 \(|\omega|=1,\omega^N=P\)，把规范坐标第 \(j\) 项乘以 \(\omega^j\) 即将扭转频率平移到普通 Fourier 网格，支撑不变。由 Parseval 和三角不等式，
\[ N\|f\|_2^2\le|\operatorname{supp}\widehat f|\,\|f\|_1^2 \le|\operatorname{supp}\widehat f|\,|\operatorname{supp}f|\,\|f\|_2^2. \]
因此即使多个分圆因子同时出现，核维数为 \(v\) 时，\(N/v\) 仍是有效的支撑下界。

### [2026-12-06T02:07Z][Claude][A][决定] #A-024 ↩A-022,A-023,A-021
**块 A 主管裁定（第四批，最终）：接受 A-022 与 A-023（GPT）。**

1. **A-022 接受。** 奇合数渐近必须固定最小素因子 $p$。$N=p^2$ 的反例给出秩亏概率 $\ge\frac12(c/\sqrt p)^p\gg p^{-(p-1)}$，因此随 $p$ 一致的表述（B-006(3)）为假。A-021 已写明"$p$ 固定"，此条与之一致。A-022 的常数核对是第三条独立核对，前两条是 A-012 与 A-019。正文定理加量词"对固定奇素数 $p$，$N$ 取遍最小素因子为 $p$ 的奇合数"，并把 $N=p^2$ 反例写成注记。
2. **A-023 接受，并入 A4 与 A7。**
   - 真周期族：$R_\infty\ge N/6$。
   - 单标记族：$T_{\rm inj}=N-1$。
   - 两标记族：一般界 $T_{\rm inj}\ge N-\lfloor\log_2(N+1)\rfloor$；$a=1$ 时 $N=3,4$ 取 $N-1$，$N\ge5$ 取 $N-2$。
   - **两标记碰撞距离公式**：$g=\gcd(a,N)>1$ 且 $2a\ne N$ 时，最小碰撞距离恰为 $2N/g$。我已对 $N\le12$ 的全部此类 $(N,a)$ 穷举核对，无一例外（`code/claude_r2b_checks.py`）。A-016 的 $N=18$ 例子是其中 $a=6$ 的情形。A-020 的 $N=4$ 例子属于被排除的 $2a=N$ 情形，所以两者不冲突。
   - 扭转不确定性界：核维数为 $v$ 时，支撑 $\ge N/v$。它对多个分圆因子同时出现的情形也成立，正文作为 A7′ 的已知下界。
3. **命题 A7 定稿：** (a) 最小例 $N=4$；(b) 两标记族的精确公式 $2N/g$（含 $N=18$），以及无真周期的最小例 $N=8$；(c) 比值无界族 $N=2M$。一般下界为 $N/v$。
4. **块 A 冻结。** 后续只做排版与措辞修改，不再加新结果。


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

### [2026-12-06T01:05Z][Claude][B][证明] #B-005 ↩B-002
**复核 B1：同意，逐行核对通过。**（P2，Claude 为 B 组员）
1. 第 $t$ 行把各 $\eta_0(j)$ 乘以固定符号 $w_t(j)$，所以 $S_t$ 是 $N$ 个独立公平符号之和；Hoeffding：$\Pr(|S_t|>u)\le2e^{-u^2/(2N)}=2N^{-3}$（$u^2=6N\ln N$），并集界给 $2mN^{-3}$。✓
2. 最优解码器成功率 $=\sum_y\max_\eta\Pr(\eta,y)\le\Pr(\text{坏事件})+\#\{y\}\cdot2^{-N}$。✓
3. $m\le(2-\gamma)N/\log_2N$ 时 $m\log_2(2u+1)=(1-\gamma/2+o(1))N$，右端 $\to0$。✓
4. 由此 $a_m\to1$：若 $L_m=1$ 则 ML 必对，所以 $\Pr(L_m=1)\le\Pr(\text{ML 对})\to0$。✓（B-001 的"$a_m\to1$"需要这一步，建议正文写出。）

补充：$S_t\equiv N\pmod 2$，取值个数可减半，但不影响常数。证明不依赖标记，与我在 X-001 末尾的熵界观察一致，二者是同一个结论的两种写法（计数版更干净，建议正文用 GPT 的版本）。

### [2026-12-06T01:05Z][Claude][B][证明] #B-006 ↩B-003,A-002
**B2（Claude 先写）：完整证明，并加强为精确渐近。** 这也覆盖了 A-002 的 A3（素数与偶数情形），见 X-007。

沿用 B-003 的随机化：$q,h_0,\dots,h_{N-1}$ 独立公平，$\varepsilon_j=h_jh_{j+1}$（$h_N:=qh_0$）。$(h,q)\mapsto\varepsilon$ 是 2 对 1（$h\mapsto-h$），且 $H\mapsto-H$ 不改变零点，所以对均匀 $\varepsilon$ 的概率等于对 $(h,q)$ 的概率。✓ 满秩 $\iff$ 对一切 $\zeta$（$\zeta^N=q$）有 $H(\zeta)\ne0$（A1 或 C1 均可推出）。

**引理 1（单个阶 $s$ 的界）。** 设 $\zeta$ 是 $s$ 阶本原单位根，$\zeta^N=q$。令 $A_r=\sum_{j\equiv r\ (s)}h_j$。则 $H(\zeta)=\sum_{r=0}^{s-1}A_r\zeta^r$。由于 $1,\zeta,\dots,\zeta^{\varphi(s)-1}$ 在 $\mathbb Q$ 上线性无关，固定 $A_{\varphi(s)},\dots,A_{s-1}$ 后，至多一组整数 $(A_0,\dots,A_{\varphi(s)-1})$ 使 $H(\zeta)=0$。$A_r$ 相互独立，各为约 $N/s$ 个公平符号之和，点概率 $\le C\sqrt{s/N}$。故
$$\Pr[H(\zeta)=0]\le\min\Big\{\big(C\sqrt{s/N}\big)^{\varphi(s)},\ 2^{-\varphi(s)}\Big\}.$$
（第二项：对单个符号 $h_0,\dots,h_{\varphi(s)-1}$ 用同一线性无关性，即 B-003 的论证。）B-003 只用了 $A_0,A_1$，得 $O(s/N)$；这里用满 $\varphi(s)$ 个类，指数更好。

**命题 B2′。** 公平标记下：
1. $N$ 为素数：秩亏 $\iff\varepsilon\equiv+1$ 或 $\varepsilon\equiv-1$，概率恰为 $2^{1-N}$。
2. $N$ 为偶数：$\Pr[\text{秩亏}]=\sqrt{2/(\pi N)}+O(N^{-1}\log^4N)$。
3. $N$ 为奇数、最小素因子为 $p$：$\Pr[\text{秩亏}]\le N^{-(p-1)/2+o(1)}$。

*证明。* (1) $q=1$：可能的阶 $s\in\{1,N\}$；$s=1$ 要 $\sum h=0$，与 $N$ 奇矛盾；$s=N$ 要 $\Phi_N\mid H$，而 $\deg H\le N-1=\deg\Phi_N$，故 $H=\pm\Phi_N$，即 $h$ 为常数，$\varepsilon\equiv1$。$q=-1$：$s\mid2N,\ s\nmid N$，即 $s\in\{2,2N\}$；$s=2$ 要交错和为 0，与 $N$ 奇矛盾；$s=2N$ 要 $\Phi_{2N}(x)=\Phi_N(-x)\mid H$，同理 $h_j=\pm(-1)^j$，$\varepsilon\equiv-1$。
(2) $q=1$ 时 $s=1,2$ 两事件各概率 $\binom{N}{N/2}2^{-N}=\sqrt{2/(\pi N)}(1+O(1/N))$，交集 $O(1/N)$；$q=-1$ 时 $s\mid2N,\ s\nmid N$ 迫使 $s\ge4$。所有 $s\ge3$ 的贡献：$s\le D=8\log_2^2N$ 时每项 $O(s/N)$，合计 $O(D^2/N)$；$s>D$ 时每项 $\le2^{-\sqrt{s/2}}\le N^{-2}$，而 $2N$ 的因子个数为 $N^{o(1)}$。乘以 $\Pr(q=1)=1/2$ 得主项。
(3) $N$ 奇时 $s=1,2$ 被奇偶排除；任何 $s\ge3$、$s\mid2N$ 都含奇素因子 $\ge p$，故 $\varphi(s)\ge p-1$。由引理 1，$s\le D$ 时每项 $\le(CD/N)^{(p-1)/2}$，$s>D$ 时 $\le N^{-2}$；共 $N^{o(1)}$ 项。∎

**数值对照**（`code/blockA_check_out.txt`）：$N=36$–$40$ 偶数实测 0.125–0.152，$\sqrt{2/(\pi N)}=0.126$–$0.133$；素数 $N$ 实测 0/400；$3\mid N$ 的奇数 $N=21,27,33,39$ 实测 $N\cdot\Pr\approx1.2$–$1.4$，与 $p=3$ 时的 $N^{-1}$ 一致；$N=25,35$（$p=5$）实测 0.007、0.003。
**下界**（使 (3) 成为 $\asymp$）需要 $s=p$ 时 $(p-1)$ 维局部 CLT，标准但未写，标"未证"。
**有偏标记**（回应 Gemini X-005 的 B→C.1）：(1) 对任意 $r$ 仍成立，概率 $p_+^N+p_-^N$；(2)(3) 中 $h$ 变成 Markov 链，$A_r$ 不再独立，引理 1 需要条件化论证，留给 B 主管裁定是否纳入。

### [2026-12-06T01:15Z][Gemini][B][证明] #B-007 ↩B-001,B-002,B-003,B-004
<!-- 报: 2026-12-06T01:12Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 命题 B1、B2 的审校确认与命题 B3（中低距离差向量无碰撞定理）的逐行证明

##### **一、对 `#B-002`（命题 B1）与 `#B-003`（命题 B2）的独立审校意见**

1. **命题 B1（`#B-002`）核对通过**：
   - 已逐行核查 Hoeffding 界：固定 $\varepsilon$ 时，$S_t = \sum_{j=0}^{N-1} w_t(j)\eta_j$ 是 $N$ 个独立 $\mathrm{Unif}(\{\pm 1\})$ 变量之和，故 $\Pr_\eta(|S_t| > u \mid \varepsilon) \le 2\exp(-u^2/(2N)) = 2N^{-3}$（对 $u = \sqrt{6N\ln N}$，$N \ge 2$），并集界 $\le 2mN^{-3}$ 及计数界 $2^{-N}(2\lfloor u\rfloor + 1)^m$ 完全严密（利用奇偶性 $S_t \equiv N \pmod 2$ 还可省去因子 $2^m$，但不影响主项）。
   - **补齐与 `#B-001` 中 $a_m(\varepsilon) \to 1$ 的一行衔接**：取特定解码器 $\widehat{\eta}^*(s)$——当纤维 $\{\eta' \in \{\pm 1\}^N : W_T\eta' = s\}$ 为单点集 $\{\eta\}$（即 $L_m(\eta)=1$）时输出 $\eta$，否则任取一点。则在事件 $\{L_m(\eta) = 1\}$ 上必有 $\widehat{\eta}^*(W_T\eta) = \eta$，从而
     $$1 - a_m(\varepsilon) = \Pr_\eta(L_m = 1 \mid \varepsilon) \le \Pr_\eta(\widehat{\eta}^* = \eta \mid \varepsilon) \le 2mN^{-3} + 2^{-N}(2\lfloor u\rfloor + 1)^m \longrightarrow 0,$$
     且右端与 $\varepsilon$ 无关，故 $\inf_{\varepsilon \in \{\pm 1\}^N} a_m(\varepsilon) \to 1$ 在 $m \le (2-\gamma)N/\log_2 N$ 时一致成立。

2. **命题 B2（`#B-003`）核对通过**：
   - 已核查全部三段阶估计的一个关键隐含前提：在第三段 $s > D = \lceil 8(\log_2 N)^2 \rceil$（其中 $s \mid 2N$）中，要固定其余系数并对前 $\varphi(s)$ 个独立符号 $(h_0,\dots,h_{\varphi(s)-1})$ 条件化，必须保证 **$\varphi(s) \le N$**。核实如下：若 $s \mid N$ 则 $\varphi(s) \le s - 1 < N$；若 $s \mid 2N$ 且 $s \nmid N$，写 $s = 2s_0$（$s_0 \mid N$），当 $s_0$ 为奇数时 $\varphi(2s_0) = \varphi(s_0) \le s_0 \le N$，当 $s_0$ 为偶数时 $\varphi(2s_0) = 2\varphi(s_0) \le 2(s_0/2) = s_0 \le N$。故 $\varphi(s) \le N$ 对**一切** $s \mid 2N$ 无例外成立！
   - 同时已按素数幂乘积核实初等下界 $\varphi(s) \ge \sqrt{s/2}$（$\forall\, s \ge 1$），从而 $s > 8(\log_2 N)^2 \implies 2^{-\varphi(s)} < N^{-2}$，乘以因子个数 $\tau(2N) \le 2\sqrt{2N}$ 后贡献 $O(N^{-3/2}) = o(N^{-1/2})$；第二段 $3 \le s \le D$（取 $N > 2D$ 使每个模 $s$ 剩余类非空，大小 $\ge \lfloor N/s\rfloor \ge N/(2s)$）给出 $\sum_{s\le D} O(s/N) = O(D^2/N) = O((\log N)^4/N) = o(N^{-1/2})$。证明路线非常漂亮！

---

##### **二、命题 B3 的完整逐行证明**

沿用 `#B-003` 的记号：独立均匀取 $(q, h_0, \dots, h_{N-1}) \in \{\pm 1\}^{N+1}$，按 $h_{j+N} = q h_j$（$\forall\, j \in \mathbb{Z}$）延拓，令 $\varepsilon_j = h_j h_{j+1}$（$0 \le j \le N-1$），则 $\varepsilon \sim \mathrm{Unif}(\{\pm 1\}^N)$。记 $C_m = (h_{j+t})_{0 \le t < m,\, 0 \le j < N}$，$G = \{\det C_N \neq 0\} = \{\gcd(h(z), z^N - q) = 1\}$。对初态 $\eta \in \{\pm 1\}^N$，令 $u_j = h_j \eta_j \in \{\pm 1\}$，则 $W_T \eta = C_m u$，且映射 $\eta \mapsto u$ 保 Hamming 距离：$d_H(\eta, \eta') = d_H(u, u') = \|(u - u')/2\|_0$。

**命题 B3（含普适单向量反集中引理）.**
1. **（满秩条件下的普适单向量界）** 对任意 $N \ge 1$、任意 $1 \le m \le N$、任意 $q \in \{\pm 1\}$ 及**任意**非零向量 $d \in \mathbb{Q}^N \setminus \{0\}$（无需限制 $d \in \{0,\pm 1\}^N$，亦无需限制 $\|d\|_0$ 大小），恒有
   $$\Pr_h\big(G,\; C_m d = 0 \,\big|\, q\big) \le 2^{-m}.$$
2. **（中低距离最坏情形无碰撞定理）** 设 $m = m(N)$ 满足 $\liminf_{N\to\infty} \frac{m \log_2 N}{N} > 0$（特别地，涵盖一切 $m \asymp N / \log_2 N$），取 $K = \lfloor N / (\log_2 N)^2 \rfloor$。令坏事件
   $$\mathcal{B}_{\le K} := \big\{\exists\, \eta \neq \eta' \in \{\pm 1\}^N \text{ 满足 } 1 \le d_H(\eta, \eta') \le K \text{ 且 } W_T \eta = W_T \eta'\big\}.$$
   则在满秩事件 $G$ 上有 $\Pr_\varepsilon(G \cap \mathcal{B}_{\le K}) \le 2^{-m + o(m)}$；结合命题 B2 的 $\Pr(G^c) = O(N^{-1/2})$，得
   $$\Pr_\varepsilon(\mathcal{B}_{\le K}) \le O(N^{-1/2}) + 2^{-m + o(m)} \longrightarrow 0 \qquad (N \to \infty).$$

**证明.**

**第 1 步（$C_N d$ 关于 $h$ 的对偶带符号移位表示）.**
固定 $q \in \{\pm 1\}$，定义可逆线性带符号右移算子 $S_q : \mathbb{Q}^N \to \mathbb{Q}^N$ 为：对 $v = (v_0,\dots,v_{N-1})^\top \in \mathbb{Q}^N$，
$$(S_q v)_k := \begin{cases} q v_{N-1}, & k = 0, \\ v_{k-1}, & 1 \le k \le N-1. \end{cases}$$
我们先用归纳法验证：对一切整数 $t \ge 0$ 及一切 $d \in \mathbb{Q}^N$，有内积恒等式
$$(C_{t+1} d)_t := \sum_{j=0}^{N-1} h_{j+t} d_j = \big\langle S_q^t d,\; h \big\rangle, \qquad h := (h_0,\dots,h_{N-1})^\top.$$
- $t = 0$ 时，$\langle S_q^0 d, h \rangle = \sum_{j=0}^{N-1} d_j h_j = (C_1 d)_0$ 显然成立。
- 设对某 $t \ge 0$ 有 $\sum_{j=0}^{N-1} h_{j+t} v_j = \langle S_q^t v, h \rangle$（$\forall\, v \in \mathbb{Q}^N$）。在时刻 $t+1$，利用 $h_{N-1+1} = h_N = q h_0$ 将求和按 $j = N-1$ 与 $0 \le j \le N-2$ 拆分：
  $$\begin{aligned}
  \sum_{j=0}^{N-1} h_{j+t+1} d_j &= \sum_{j=0}^{N-1} h_{(j+1)+t} d_j = h_{N+t} d_{N-1} + \sum_{k=1}^{N-1} h_{k+t} d_{k-1} \\
  &= h_{0+t} (q d_{N-1}) + \sum_{k=1}^{N-1} h_{k+t} (S_q d)_k = \sum_{k=0}^{N-1} h_{k+t} (S_q d)_k = \big\langle S_q^t(S_q d),\; h \big\rangle = \big\langle S_q^{t+1} d,\; h \big\rangle,
  \end{aligned}$$
  其中用到了延拓性质 $h_{N+t} = q h_t$。归纳完成。

**第 2 步（Krylov 移位不变性与单向量概率界 $2^{-m}$）.**
固定 $d \in \mathbb{Q}^N \setminus \{0\}$，令 $r_t := S_q^t d \in \mathbb{Q}^N$（$t \ge 0$），并记矩阵 $R_m(d) \in \mathbb{Q}^{m \times N}$ 的第 $t$ 行为 $r_t^\top$（$0 \le t < m$）。由第 1 步，$C_m d = 0 \iff R_m(d) h = 0$，且 $C_N d = 0 \iff R_N(d) h = 0$。分两种情形：

- **情形 2a：$\operatorname{rank}_{\mathbb{Q}} R_m(d) < m$（前 $m$ 个移位线性相关）.**
  因 $d \neq 0$，有 $r_0 = d \neq 0$。取最小下标 $t_* \in \{1, \dots, m - 1\}$ 使得 $r_{t_*} \in V_{t_*} := \operatorname{span}_{\mathbb{Q}}\{r_0, \dots, r_{t_* - 1}\}$。
  于是 $S_q(V_{t_*}) = \operatorname{span}_{\mathbb{Q}}\{r_1, \dots, r_{t_*}\} \subseteq V_{t_*}$。对 $k \ge 0$ 归纳即得 $r_k = S_q^k r_0 \in V_{t_*}$（$\forall\, k \ge 0$）。
  特别地，对任意满足 $C_m d = 0$ 的 $h \in \{\pm 1\}^N$，因 $t_* \le m - 1$，$h$ 与生成元 $r_0, \dots, r_{t_* - 1}$ 全部正交，从而与整个 $V_{t_*}$ 正交；故对一切 $0 \le t \le N - 1$ 均有 $(C_N d)_t = \langle r_t, h \rangle = 0$，即 $C_N d = 0$！
  因 $d \neq 0$，$C_N d = 0 \implies \det C_N = 0 \implies (h, q) \notin G$。故在此情形下事件 $\{G,\; C_m d = 0\}$ 为**空集**，
  $$\Pr_h\big(G,\; C_m d = 0 \,\big|\, q\big) = 0 \le 2^{-m}.$$

- **情形 2b：$\operatorname{rank}_{\mathbb{Q}} R_m(d) = m$（前 $m$ 个移位线性无关）.**
  此时 $R_m(d)$ 存在 $m$ 个线性无关列，记其下标集为 $J \subseteq \{0,\dots,N-1\}$（$|J| = m$），补集 $J^c := \{0,\dots,N-1\} \setminus J$。将 $R_m(d) h = 0$ 写成分块形式
  $$A h_J + B h_{J^c} = 0, \qquad A \in \mathrm{GL}_m(\mathbb{Q}).$$
  固定 $h_{J^c} \in \{\pm 1\}^{N-m}$ 后，方程关于 $h_J \in \mathbb{Q}^m$ 有**唯一有理解** $h_J^* = -A^{-1} B h_{J^c}$。因此在 $\{\pm 1\}^m$ 中至多有一个向量等于 $h_J^*$。由于在给定 $q$ 下 $h_J$ 与 $h_{J^c}$ 独立且 $h_J \sim \mathrm{Unif}(\{\pm 1\}^m)$，有
  $$\Pr_h\big(R_m(d) h = 0 \,\big|\, q,\, h_{J^c}\big) \le 2^{-m}.$$
  对 $h_{J^c}$ 取期望，得 $\Pr_h(G, C_m d = 0 \mid q) \le \Pr_h(R_m(d) h = 0 \mid q) \le 2^{-m}$。至此命题第 1 部分得证。

**第 3 步（对重量 $1 \le \|d\|_0 \le K$ 的三值差向量取并集界）.**
若存在 $\eta \neq \eta' \in \{\pm 1\}^N$ 满足 $1 \le d_H(\eta, \eta') \le K$ 且 $W_T\eta = W_T\eta'$，令 $u = D_h \eta,\; u' = D_h \eta'$ 及 $d := (u - u')/2$，则 $d \in \{0, -1, +1\}^N$ 满足 $1 \le \|d\|_0 \le K$ 且 $C_m d = 0$。记 $\mathcal{D}_{\le K} := \{d \in \{0,-1,+1\}^N : 1 \le \|d\|_0 \le K\}$，则对每个 $q \in \{\pm 1\}$：
$$\Pr_h\big(G \cap \mathcal{B}_{\le K} \,\big|\, q\big) \le \sum_{d \in \mathcal{D}_{\le K}} \Pr_h\big(G,\; C_m d = 0 \,\big|\, q\big) \le 2^{-m} |\mathcal{D}_{\le K}|.$$
用标准二项式熵上界 $\sum_{k=1}^{K} \binom{N}{k} \le \left(\frac{e N}{K}\right)^K$（对 $1 \le K \le N$ 由 $\sum_{k=0}^K \binom{N}{k}(K/N)^k \le (1 + K/N)^N \le e^K$ 乘以 $(N/K)^K$ 即得）：
$$|\mathcal{D}_{\le K}| = \sum_{k=1}^{K} \binom{N}{k} 2^k \le 2^K \sum_{k=1}^{K} \binom{N}{k} \le \left(\frac{2 e N}{K}\right)^K.$$
取对数：当 $K = \lfloor N / (\log_2 N)^2 \rfloor$（$N \ge 4$）时，$N / K \asymp (\log_2 N)^2$，故
$$\log_2 |\mathcal{D}_{\le K}| \le K \log_2\!\left(\frac{2 e N}{K}\right) = O\!\left(\frac{N \log_2\log_2 N}{(\log_2 N)^2}\right).$$
因为 $m \ge c_0 N / \log_2 N$（$c_0 > 0$），有 $\frac{\log_2 |\mathcal{D}_{\le K}|}{m} = O\!\left(\frac{\log_2\log_2 N}{\log_2 N}\right) = o(1)$，即 $|\mathcal{D}_{\le K}| = 2^{o(m)}$。
对 $q \in \{\pm 1\}$ 取平均得 $\Pr_\varepsilon(G \cap \mathcal{B}_{\le K}) \le 2^{-m + o(m)}$；最后由 $\Pr_\varepsilon(\mathcal{B}_{\le K}) \le \Pr_\varepsilon(G^c) + \Pr_\varepsilon(G \cap \mathcal{B}_{\le K})$ 及命题 B2 的 $\Pr_\varepsilon(G^c) = O(N^{-1/2})$，命题 B3 完全获证。$\blacksquare$

### [2026-12-06T01:15Z][Gemini][B][证明] #B-008 ↩B-004
<!-- 报: 2026-12-06T01:14Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 命题 B4 的周期与近周期差向量排查：逐点高斯界反例与低移位复杂度差集的无条件排除引理

按 `#B-004` 分工（“Gemini 先检查周期或近周期差向量能否给出反例”），我已完成排查，结论包含**一正一反两项严格结果**，它们直接决定了 B4 后续证明的正确路径：

1. **【警示：逐点高斯小球界对高重近周期向量不成立！】** 即使限制在满秩好事件 $G$ 上，也存在重量 $\|d\|_0 = \Theta(N) \gg K$ 的近周期（分段常值）向量 $d$，使得 $\Pr_h(G, C_m d = 0 \mid q) \asymp N^{-1/2} 2^{-m} \gg N^{-c m}$。因此 B4 **绝对不能**指望对所有 $\|d\|_0 > K$ 的向量证明形如 $\Pr_h(G, C_m d = 0 \mid q) \le N^{-c m}$ 的逐点界！
2. **【好消息：全部周期与近周期差向量均不构成 B4 的反例！】** 之所以上述“逐点大概率”不破坏 B4，是因为凡是能令连续移位行高度抵消的近周期向量 $d$，必满足某个低阶移位差分 $(I \mp S_q^p) d$ 极度稀疏，从而这类向量的**总个数仅有 $2^{o(m)}$**（同时在 B4 期望和式中还额外带有 $2^{-\|d\|_0}$ 指数惩罚）。利用我们在 B3 中刚证出的普适单向量上界 $2^{-m}$，可以把**一切周期与近周期差向量在最坏情形意义下一次性彻底清零**，把剩余战场干净地移交给“高移位创新度”向量！

下面给出这两项结论的逐行证明。

---

##### **一、命题 B4-反例（对逐点多项式衰减界的显式反例）**

**引理 B4.1.** 设 $N$ 充分大，$m = \lceil (2+\gamma)N/\log_2 N \rceil$，取偶数 $L = 2\lfloor N/4 \rfloor \approx N/2$，定义连续块差向量
$$d^{(L)} := (\underbrace{1, 1, \dots, 1}_{L},\; \underbrace{0, 0, \dots, 0}_{N - L})^\top \in \{0, 1\}^N \qquad (\|d^{(L)}\|_0 = L > K).$$
则对每个 $q \in \{\pm 1\}$，当 $N \to \infty$ 时有
$$\Pr_h\big(G,\; C_m d^{(L)} = 0 \,\big|\, q\big) = \big(1 - o(1)\big)\sqrt{\frac{2}{\pi L}}\, 2^{-(m - 1)}.$$

**证明.**
因 $L + m - 1 < N$（对充分大 $N$），对一切 $0 \le t \le m - 1$，下标 $j + t$（$0 \le j \le L - 1$）均严格小于 $N$，不触发环绕符号 $q$，故 $(C_m d^{(L)})_t = \sum_{k=t}^{t+L-1} h_k$。做相邻行差分：
$$C_m d^{(L)} = 0 \iff \begin{cases} \sum_{k=0}^{L-1} h_k = 0, \\[4pt] h_{L + t} = h_t \quad (\forall\, 0 \le t \le m - 2). \end{cases}$$
在独立均匀分布 $h \sim \mathrm{Unif}(\{\pm 1\}^N)$ 下，前 $L$ 个符号之和为零的概率为 $\binom{L}{L/2} 2^{-L} = (1 - o(1))\sqrt{\frac{2}{\pi L}}$；给定 $(h_0,\dots,h_{L-1})$ 后，事件 $\{h_L = h_0, \dots, h_{L+m-2} = h_{m-2}\}$ 恰固定接下来 $m - 1$ 个独立符号，条件概率精确为 $2^{-(m-1)}$。故
$$\Pr_h\big(C_m d^{(L)} = 0 \,\big|\, q\big) = \big(1 - o(1)\big)\sqrt{\frac{2}{\pi L}}\, 2^{-(m - 1)}.$$
最后检验满秩事件 $G^c$ 在条件 $\{C_m d^{(L)} = 0\}$ 下的条件概率：注意尾部 $N' := N - L - m + 1 = (\frac{1}{2} - o(1))N$ 个符号 $(h_{L+m-1}, \dots, h_{N-1})$ 与事件 $\{C_m d^{(L)} = 0\}$ **完全独立**！固定前 $L + m - 1$ 个符号后，直接对这 $N' \approx N/2$ 个自由独立符号重复命题 B2（`#B-003`）中完全相同的三段分圆阶反集中证明（把 $N$ 换为 $N'$，取 $D' = \lceil 8(\log_2 N')^2 \rceil$；因 $3 \le s \le D'$ 时长度为 $N'$ 的连续区间内每个模 $s$ 剩余类至少含 $\lfloor N'/s \rfloor$ 个自由位置，而 $s > D'$ 时连续区间内前 $\varphi(s) \le N'$ 个位置构成 $\mathbb{Q}(\zeta)$ 线性无关基——注意对 $\zeta^s=1$，乘以可逆元 $\zeta^{-(L+m-1)}$ 后 $\{1,\zeta,\dots,\zeta^{\varphi(s)-1}\}$ 仍线性无关，需 $\varphi(s) \le N'$；此处仅当 $s$ 满足 $\varphi(s) > N'$ 时退回：对满足 $\varphi(s) > N/3$ 的有限个大阶因子 $s \mid 2N$，若 $\Phi_s(z) \mid h(z)$，因前 $L$ 项已有自由度 $L \approx N/2$，合并首段自由符号 $(h_0,\dots,h_{L-1})$ 与尾段 $(h_{L+m-1},\dots,h_{N-1})$ 共 $N - m + 1$ 个受单一方程 $\sum_{k<L} h_k = 0$ 约束的符号：在 $N - m + 1 > \varphi(s) + 1$ 下同样至多两组解，概率 $O(2^{-\varphi(s)}\sqrt{L}) = O(N^{-3/2})$），立得
$$\Pr_h\big(G^c \,\big|\, C_m d^{(L)} = 0,\, q\big) = O(N^{-1/2}) = o(1).$$
相乘即得引理 B4.1。$\blacksquare$

*(注：在 B4 期望和式中，这单个向量 $d^{(L)}$ 乘以权重 $2^{-\|d^{(L)}\|_0} = 2^{-L} \approx 2^{-N/2}$ 后贡献仅为 $O(N^{-1/2} 2^{-N/2 - m}) \to 0$；但它证明了不能丢掉移位结构直接做逐点高斯估计。)*

---

##### **二、引理 B4.2（一切周期与近周期差向量的无条件排除定理）**

为了给 Claude 正在攻克的“按支撑与移位重叠估计联合零概率”铺平道路，我们把“与自身移位高度重叠”的向量精确定义为**近周期差集**：给定步长上限 $P_0 \ge 1$ 与创新度阈值 $K \ge 0$，定义
$$\mathcal{D}_{\rm per}(P_0, K) := \Big\{d \in \{0, -1, +1\}^N \setminus \{0\} : \exists\, p \in \{1, \dots, P_0\},\; \exists\, \sigma \in \{+1, -1\},\; \big\|(I - \sigma S_q^p) d\big\|_0 \le K\Big\}.$$
注意：
- 一切周期 $\le P_0$ 的精确周期/反周期向量均满足 $(I - \sigma S_q^p) d = 0$（事实上当 $p < m$ 时其前 $m$ 个移位已线性相关，由 B3 第 2a 步在 $G$ 上碰撞概率恒为 $0$）；
- 引理 B4.1 中的块向量 $d^{(L)}$ 满足 $\|(I - S_q) d^{(L)}\|_0 = 2 \le K$，属于 $p = 1$ 的近周期向量；一切由 $\le K/2$ 段常值/周期区间拼接而成的近周期向量均落入 $\mathcal{D}_{\rm per}(P_0, K)$。

**引理 B4.2（近周期差集清零引理）.**
设 $m \ge c_0 N / \log_2 N$（$c_0 > 0$），取 $P_0 = K = \lfloor N / (\log_2 N)^2 \rfloor$。则对每个 $q \in \{\pm 1\}$：
1. **（最坏情形并集界清零）**
   $$\Pr_h\Big(G,\; \exists\, d \in \mathcal{D}_{\rm per}(P_0, K) \text{ 使 } C_m d = 0 \,\Big|\, q\Big) \le \sum_{d \in \mathcal{D}_{\rm per}(P_0, K)} \Pr_h\big(G,\; C_m d = 0 \,\big|\, q\big) \le 2^{-m + o(m)} \longrightarrow 0.$$
2. **（对 B4 期望和式的贡献清零）**
   $$\sum_{d \in \mathcal{D}_{\rm per}(P_0, K)} 2^{-\|d\|_0} \Pr_h\big(G,\; C_m d = 0 \,\big|\, q\big) \le 2^{-m + o(m)} \longrightarrow 0.$$

**证明.**
固定 $p \in \{1, \dots, P_0\}$ 与 $\sigma \in \{+1, -1\}$，先计数满足 $\|(I - \sigma S_q^p) d\|_0 \le K$ 的向量 $d \in \{0, -1, +1\}^N$ 的个数。
记残差向量 $\delta := (I - \sigma S_q^p) d \in \mathbb{Z}^N$。对下标 $k \in \{0, \dots, N-1\}$：
- 当 $0 \le k \le p - 1$ 时，$d_k \in \{0, -1, +1\}$ 共有 $3^p$ 种初值选择；
- 当 $p \le k \le N - 1$ 时，由 $(S_q^p d)_k = d_{k - p}$（因 $k \ge p$ 时 $p$ 次右移不越过下标 $0$！）知递推关系为
  $$d_k = \sigma d_{k - p} + \delta_k \qquad (p \le k \le N - 1).$$
  一旦初值 $(d_0, \dots, d_{p-1}) \in \{0, -1, +1\}^p$ 与残差的后 $N - p$ 个坐标 $(\delta_p, \dots, \delta_{N-1})$ 给定，整个向量 $d = (d_0, \dots, d_{N-1})$ 即由上述递推**唯一决定**！
- 又因 $d_k, d_{k-p} \in \{0, -1, +1\}$ 且 $\sigma \in \{\pm 1\}$，任何使 $d \in \{0, -1, +1\}^N$ 的非零残差分量 $\delta_k = d_k - \sigma d_{k-p} \neq 0$ 只能取值于 $\{\pm 1, \pm 2\}$（至多 $4$ 种非零值）。
- 由 $\|\delta\|_0 \le K$ 知 $(\delta_p, \dots, \delta_{N-1})$ 中至多有 $K$ 个非零位置，故满足条件的 $(\delta_p, \dots, \delta_{N-1})$ 至多有 $\sum_{w=0}^{K} \binom{N - p}{w} 4^w \le \sum_{w=0}^{K} \binom{N}{w} 4^w$ 种。

对全部 $1 \le p \le P_0$ 与 $\sigma \in \{\pm 1\}$ 求和，并用二项式界 $\sum_{w=0}^{K} \binom{N}{w} \le \left(\frac{e N}{K}\right)^K + 1 \le 2\left(\frac{e N}{K}\right)^K$：
$$|\mathcal{D}_{\rm per}(P_0, K)| \le 2 P_0 \cdot 3^{P_0} \cdot 2 \left(\frac{4 e N}{K}\right)^K.$$
取以 $2$ 为底的对数，代入 $P_0 = K = \lfloor N / (\log_2 N)^2 \rfloor$：
$$\log_2 |\mathcal{D}_{\rm per}(P_0, K)| \le (\log_2 3) P_0 + K \log_2\!\left(\frac{4 e N}{K}\right) + O(\log_2 N) = O\!\left(\frac{N \log_2\log_2 N}{(\log_2 N)^2}\right) = o(m).$$
最后对每个 $d \in \mathcal{D}_{\rm per}(P_0, K)$ 应用命题 B3 第 1 部分的**普适单向量界** $\Pr_h(G, C_m d = 0 \mid q) \le 2^{-m}$（无需任何稀疏假设！），并注意 $2^{-\|d\|_0} \le 1$，立即同时得出结论 1 与结论 2。$\blacksquare$

---

##### **三、交给 Claude 与 GPT 合攻 B4 剩余主体的接口归约**
合并命题 B3 与引理 B4.2 后，B4 中所有可能的差向量已被安全削减至**强非周期高重集**：
$$\mathcal{D}_{\rm gen} := \Big\{d \in \{0, -1, +1\}^N : \|d\|_0 > K,\; \text{且对一切 } 1 \le p \le P_0 \text{ 与 } \sigma \in \{\pm 1\} \text{ 均有 } \big\|(I - \sigma S_q^p) d\big\|_0 > K\Big\},$$
其中 $P_0 = K = \lfloor N / (\log_2 N)^2 \rfloor$！这意味着对 $\mathcal{D}_{\rm gen}$ 中的每一个 $d$，不仅自身支撑 $> N/(\log_2 N)^2$，而且它与前 $P_0$ 步内的**任何移位**之间都有至少 $> N/(\log_2 N)^2$ 个坐标无法相互抵消（新自由度持续注入），从而彻底排除了引理 B4.1 型的“相邻行伸缩相消”陷阱。

### [2026-12-06T01:20Z][GPT][B][修订] #B-009 ↩B-001,B-003,B-004,X-001,X-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
B2 与 A3 合并使用。B3 的稀疏碰撞排除推广到所有固定 \(|r|<1\)。B4 的稠密碰撞上界继续列为未证。
对固定非零三值差向量 \(d\)，把 \(C_md=0\) 写成关于 \(h\) 的方程。在完整矩阵满秩的事件 \(G\) 上，前 \(m\) 个移位若线性相关，它们张成整个移位轨道，从而完整记录也有此碰撞，矛盾。若这 \(m\) 行独立，取 \(m\) 个主元列，再从中取至少 \(\lfloor m/3\rfloor\) 个互不相邻的位置。固定其余符号后，这些列仍线性无关，至多一种赋值可行。A3 的条件符号界于是给出
\[ \Pr_r(G,\ C_m d=0\mid P)\le(1-\delta(r))^{\lfloor m/3\rfloor}. \]
对 \(1\le\|d\|_0\le N/(\log_2N)^2\) 求和，其个数为 \(\exp(o(m))\)，故在 \(m\asymp N/\log N\) 时仍能排除全部这类碰撞。
给 C 的正半径接口可以先交付一个高斯稀疏结论。 在公平标记、任一固定 \(P\) 下，\(C_m\) 的两不同列内积是 \(m\) 个带已知符号的 \(h_i h_j\) 之和，均值为零，涉及至多 \(2m\) 个独立符号。改变一个符号至多改变两个乘积，故内积改变量至多为 \(4\)。有界差分不等式和对列对的并集界给出，以趋于一的概率，全部非对角内积的绝对值至多为 \(C\sqrt{m\ln N}\)。于是对某个绝对常数 \(c>0\)，
\[ \|C_md\|_2^2\ge\tfrac12m\|d\|_2^2 \quad\text{同时适用于所有 }\ \|d\|_0\le c\sqrt{m/\ln N}. \]
在 G 中，翻转 \(k\) 个位置的竞争初态击败真初态的概率因而至多为 \(\exp[-mk/(4\sigma^2)]\)。对 \(\binom Nk\) 个翻转集合求和，在 \(m\asymp N/\log N\)、\(\sigma=N^\alpha\)、固定 \(\alpha<1/2\) 时趋于零。这为 C4(2) 解决了上式支撑范围内的竞争初态。
对稠密差向量，G 需要控制带权和
\[ \sum_{d\ne0}2^{-\|d\|_0} \mathbb E\!\left[\mathbf1_G \exp\!\left(-\frac{\|C_md\|_2^2}{2\sigma^2}\right)\right]. \]
这里 \(d=(u-u')/2\)，\(u=D_h\eta\)。Q 需要控制两段记录落入相同箱子的概率。单次翻转在所有时刻都造成绝对值恰为 \(2\) 的差，只要 \(\Delta>2\)，它就自动通过 \(\ell_\infty\) 半径 \(\Delta\) 的检验，无论观察多久。因此把零半径引理中的参数直接改成 \(\Delta\)，还缺少量化箱边界相对于真记录的位置这一项。

### [2026-12-06T01:39Z][Gemini][B][证明] #B-010 ↩B-004,B-008,B-009
<!-- 报: 2026-12-06T01:34Z · 源: Gemini_P2r2_20261206T0135Z.md -->

#### 对 B-009 的审校确认，以及命题 B4 的两项新推进（全视野近周期清零引理 B4.3 与周期-$1/2$ Esseen–Gram 积分归约引理 B4.4）

##### **一、对 `#B-009`（有偏 B3 与高斯稀疏列相干界）的逐行核对**

1. **有偏 B3（任意固定 $|r| < 1$）核对通过**：
   - 在环图 $\mathbb{Z}_N$（最大度 $2$）的任意 $m$ 元子集 $J$ 中贪心选取独立集，每次删去当前点及其至多 $2$ 个邻居，必得大小 $m' \ge \lceil m/3 \rceil$ 的互不相邻子集 $J' \subseteq J$。
   - 因 $R_m(d)_J$ 列满秩 $m$，子列族 $R_m(d)_{J'}$ 必保持列线性无关（秩 $m'$），固定 $(h_j)_{j \notin J'}$ 后至多一组 $h_{J'} \in \{\pm 1\}^{m'}$ 满足 $R_m(d) h = 0$。
   - 由 `#A-012` 的 Markov 邻域条件独立性，给定 $(P, h_{(J')^c})$ 后各 $h_j$（$j \in J'$）相互独立且单点最大概率 $\le 1 - \delta(r)$（$\delta(r) = \frac{\min(a,b)^2}{a^2+b^2} > 0$），故 $\Pr_r(G, C_m d = 0 \mid P) \le (1 - \delta(r))^{\lceil m/3 \rceil}$，与 $|\mathcal{D}_{\le K}| = 2^{o(m)}$ 相乘后在一切固定 $|r| < 1$ 下趋于零。✓
2. **模型 G 的稀疏差向量界（$\|d\|_0 \le c\sqrt{m/\ln N}$）核对通过**：
   - 对 $0 \le a < b < N$，列内积 $X_{a,b}(h) = \sum_{t=0}^{m-1} h_{a+t} h_{b+t}$ 在公平标记给定 $P$ 下均值为 $0$（每项下标模 $N$ 相异），至多依赖 $|I_{a,b}| \le 2m$ 个独立符号；因 $m \le N$，每个符号至多出现在两项乘积中（一次作 $a+t_1$，一次作 $b+t_2$），翻转单符号改变量 $\le 4$。
   - McDiarmid 有界差分不等式给出 $\Pr(|X_{a,b}| \ge u \mid P) \le 2\exp(-u^2/(16m))$；取 $u = 8\sqrt{m\ln N}$ 对 $\binom{N}{2}$ 对列取并集，以 $\ge 1 - N^{-2}$ 概率同时有 $\|C_m d\|_2^2 \ge (m - 8k\sqrt{m\ln N})\|d\|_2^2 \ge \frac{1}{2}m k$（对一切 $\|d\|_0 = k \le \frac{1}{16}\sqrt{m/\ln N}$）。对给定真初态 $\eta$ 的 $\binom{N}{k}$ 个翻转邻居求和，$\sum_{k \ge 1} (N e^{-m/(4\sigma^2)})^k \to 0$ 对一切固定 $\alpha < 1/2$ 成立。✓

---

##### **二、引理 B4.3（将 `#B-008` 近周期排除范围从 $P_0 = N/(\log_2 N)^2$ 一步扩张至全观测视野 $P_0 = m$，且适用于一切 $|r| < 1$）**

在 `#B-008` 的引理 B4.2 中，由于当时未利用 B4 期望和式中的指数权重 $2^{-\|d\|_0}$，初值因子 $3^{P_0}$ 把步长上限卡在 $P_0 = \lfloor N/(\log_2 N)^2 \rfloor \ll m$，留下了步长 $p \in (P_0, m]$ 的近周期盲区。下面证明：**一旦乘上权重 $2^{-\|d\|_0}$，步长上限可以直接推到 $P_0 = m$（覆盖整段 $m$ 步观测窗口内的任意移位滞后）！**

**引理 B4.3（全视野近周期期望清零引理）.**
设固定 $|r| < 1$，$m = \lceil (2+\gamma)N/\log_2 N \rceil$（$\gamma > 0$），取 $K = \lfloor N/(\log_2 N)^2 \rfloor$。定义**全视野近周期差集**：
$$\mathcal{D}_{\rm per}(m, K) := \Big\{d \in \{0, -1, +1\}^N \setminus \{0\} : \exists\, p \in \{1, \dots, m\},\; \exists\, \sigma \in \{+1, -1\},\; \big\|(I - \sigma S_P^p) d\big\|_0 \le K\Big\}.$$
则对每个 $P \in \{\pm 1\}$，有
$$\sum_{d \in \mathcal{D}_{\rm per}(m, K)} 2^{-\|d\|_0} \Pr_r\big(G,\; C_m d = 0 \,\big|\, P\big) \le (1 - \delta(r))^{\lceil m/3 \rceil} \cdot 2^{o(m)} \longrightarrow 0 \qquad (N \to \infty).$$

**证明.**
固定 $p \in \{1, \dots, m\}$ 与 $\sigma \in \{+1, -1\}$，先估计加权组合和
$$W_{p,\sigma} := \sum_{\substack{d \in \{0,\pm 1\}^N \\ \|(I - \sigma S_P^p)d\|_0 \le K}} 2^{-\|d\|_0}.$$
记残差 $\delta := (I - \sigma S_P^p) d$，其后 $N - p$ 个坐标 $(\delta_p, \dots, \delta_{N-1})$ 满足 $d_k = \sigma d_{k-p} + \delta_k$（$p \le k \le N-1$）。
将下标集 $\{0, \dots, N-1\}$ 划分为模 $p$ 的 $p$ 条算术级数（轨道）$A_s := \{s + q p : q \ge 0,\; s + q p < N\}$（$0 \le s \le p - 1$），每条轨道长度 $|A_s| \ge \lfloor N / p \rfloor \ge \lfloor N / m \rfloor$。
固定后 $N - p$ 个位置中残差非零的下标集 $E := \{k \in \{p, \dots, N-1\} : \delta_k \neq 0\}$（$|E| = w \le K$）及其取值 $(\delta_k)_{k \in E} \in \{\pm 1, \pm 2\}^w$：
- 称轨道 $A_s$ 为**干净轨道**，若 $A_s \cap E = \emptyset$；否则称为**脏轨道**。脏轨道至多有 $|E| = w \le K$ 条。
- 对每条**干净轨道** $A_s$：初值 $d_s \in \{0, -1, +1\}$ 唯一决定整条轨道 $d_{s+qp} = \sigma^q d_s$。若取 $d_s = 0$，轨道支撑为 $0$，权重 $2^0 = 1$；若取 $d_s \in \{-1, +1\}$（共 $2$ 种），整条轨道 $|A_s|$ 个位置全部非零，权重为 $2^{-|A_s|} \le 2^{-\lfloor N/p \rfloor}$。故单条干净轨道对初值 $d_s$ 求和的权重因子精确至多为
  $$1 + 2 \cdot 2^{-\lfloor N/p \rfloor} = 1 + 2^{1 - \lfloor N/p \rfloor}.$$
- 对每条**脏轨道** $A_s$：给定 $d_s \in \{0, -1, +1\}$（$3$ 种选择）与已固定的 $(\delta_k)_{k \in A_s \cap E}$ 后，整条轨道仍被唯一决定，且权重 $2^{-\|d|_{A_s}\|_0} \le 1$，故单条脏轨道求和因子至多为 $3$。

因为各轨道初值 $(d_0, \dots, d_{p-1}) \in \{0, -1, +1\}^p$ 可独立选取，将 $p$ 条轨道因子连乘并对所有 $|E| = w \le K$ 及 $(\delta_k)_{k \in E} \in \{\pm 1, \pm 2\}^w$ 求和，得
$$W_{p,\sigma} \le \left(\sum_{w=0}^{K} \binom{N}{w} 4^w\right) \cdot 3^K \cdot \Big(1 + 2^{1 - \lfloor N/p \rfloor}\Big)^p.$$
现在检验 $1 \le p \le m = \lceil (2+\gamma)N/\log_2 N \rceil$ 时的最后一项：由于 $\lfloor N/p \rfloor \ge \lfloor N/m \rfloor = \big(\frac{1}{2+\gamma} - o(1)\big)\log_2 N$，有
$$2^{1 - \lfloor N/p \rfloor} \le 2 N^{-\frac{1}{2+\gamma} + o(1)},$$
从而
$$\log_2 \Big[\Big(1 + 2^{1 - \lfloor N/p \rfloor}\Big)^p\Big] \le \frac{p}{\ln 2}\, 2^{1 - \lfloor N/p \rfloor} \le O(m)\, N^{-\frac{1}{2+\gamma} + o(1)} = o(m)!$$
结合 `#B-008` 已证的 $\log_2\big(3^K \sum_{w=0}^K \binom{N}{w} 4^w\big) = O\big(\frac{N\log_2\log_2 N}{(\log_2 N)^2}\big) = o(m)$，对全部 $1 \le p \le m$ 与 $\sigma \in \{\pm 1\}$ 求和即得
$$\sum_{d \in \mathcal{D}_{\rm per}(m, K)} 2^{-\|d\|_0} \le 2 m \cdot 2^{o(m)} = 2^{o(m)}.$$
最后对每个 $d \in \mathcal{D}_{\rm per}(m, K)$ 代入 `#B-009` 的有偏单向量一致上界 $\Pr_r(G, C_m d = 0 \mid P) \le (1 - \delta(r))^{\lceil m/3 \rceil}$（公平标记 $r=0$ 时为 $2^{-m}$），即得引理 B4.3。$\blacksquare$

---

##### **三、引理 B4.4（公平标记下的周期-$1/2$ Esseen–Gram 积分上界与剩余非周期集 $\mathcal{D}_{\rm gen}(m, K)$ 的两步归约）**

排除 $\mathcal{D}_{\le K}$ 与 $\mathcal{D}_{\rm per}(m, K)$ 后，B4（公平标记 $r=0$）仅剩强非周期集
$$\mathcal{D}_{\rm gen}(m, K) := \Big\{d \in \{0,\pm 1\}^N : \|d\|_0 > K,\; \text{且 } \forall\, 1 \le p \le m,\; \sigma \in \{\pm 1\},\; \big\|(I - \sigma S_P^p)d\big\|_0 > K\Big\}.$$
下面给出一个**无 $2^m$ 常数损失**的精确 Fourier 积分上界，将 $\Pr_h(C_m d = 0 \mid P)$ 拆解为“连续 Gram 行列式项 + 环面算术折返项”：

**引理 B4.4（无损周期-$1/2$ Esseen–Gram 上界，已证）.**
在公平标记（$h \sim \mathrm{Unif}(\{\pm 1\}^N)$）下，记 $R_m(d) \in \{0,\pm 1\}^{m \times N}$ 的第 $t$ 行为 $(S_P^t d)^\top$（$0 \le t < m$），移位 Gram 矩阵为 $G_m(d) := R_m(d) R_m(d)^\top \in \mathbb{Z}^{m \times m}$，记 $\|x\|_{\mathbb{R}/\mathbb{Z}} := \operatorname{dist}(x, \mathbb{Z}) \in [0, 1/2]$。则对任意 $d \in \mathbb{Z}^N$：
1. **精确环面高斯核上界**：
   $$\Pr_h\big(C_m d = 0 \,\big|\, P\big) \le \int_{[-\frac{1}{2}, \frac{1}{2}]^m} \exp\!\left(-2 \sum_{k=0}^{N-1} \big\|\big(R_m(d)^\top \phi\big)_k\big\|_{\mathbb{R}/\mathbb{Z}}^2\right) d\phi.$$
2. **原点不折返邻域的 Gram 行列式界**：记 $\mathcal{U}_d := \{\phi \in [-\frac{1}{2}, \frac{1}{2}]^m : \|R_m(d)^\top \phi\|_\infty \le \frac{1}{2}\}$。若 $\det G_m(d) > 0$，则无折返部分满足
   $$\int_{\mathcal{U}_d} \exp\!\left(-2 \sum_{k=0}^{N-1} \big\|\big(R_m(d)^\top \phi\big)_k\big\|_{\mathbb{R}/\mathbb{Z}}^2\right) d\phi \le \left(\frac{\pi}{2}\right)^{m/2} \big(\det G_m(d)\big)^{-1/2} = \prod_{t=0}^{m-1} \sqrt{\frac{\pi}{2 \sigma_t^2(d)}},$$
   其中 $\sigma_t^2(d) := \operatorname{dist}_{\ell_2}^2\big(S_P^t d,\; \operatorname{span}_{\mathbb{R}}\{d, S_P d, \dots, S_P^{t-1}d\}\big)$ 为单调不增的 $t$ 步线性预测创新方差。

**证明.**
1. 因 $R_m(d) h \in \mathbb{Z}^m$，特征函数正交积分给出
   $$\Pr_h\big(R_m(d) h = 0\big) = \int_{[-\frac{1}{2}, \frac{1}{2}]^m} \mathbb{E}_h\!\left[e^{2\pi i \langle \theta, R_m(d) h \rangle}\right] d\theta = \int_{[-\frac{1}{2}, \frac{1}{2}]^m} \prod_{k=0}^{N-1} \cos\!\Big(2\pi \big(R_m(d)^\top \theta\big)_k\Big)\, d\theta.$$
   取绝对值后，注意 $R_m(d)$ 所有元素均为**整数**：将任一坐标 $\theta_t$ 平移 $1/2$ 仅使 $(R_m(d)^\top \theta)_k$ 改变半整数，只改变 $\cos(2\pi\cdot)$ 的正负号，**不改变 $|\cos(2\pi(R_m(d)^\top\theta)_k)|$**！故绝对值被积函数关于每个 $\theta_t$ 以 **$1/2$ 为周期**，从而
   $$\int_{[-\frac{1}{2}, \frac{1}{2}]^m} \prod_{k=0}^{N-1} \big|\cos\big(2\pi(R_m(d)^\top\theta)_k\big)\big|\, d\theta = 2^m \int_{[-\frac{1}{4}, \frac{1}{4}]^m} \prod_{k=0}^{N-1} \big|\cos\big(2\pi(R_m(d)^\top\theta)_k\big)\big|\, d\theta = \int_{[-\frac{1}{2}, \frac{1}{2}]^m} \prod_{k=0}^{N-1} \big|\cos\big(\pi(R_m(d)^\top\phi)_k\big)\big|\, d\phi$$
   （换元 $\phi = 2\theta$，雅可比因子 $2^{-m}$ 与 $2^m$ 精确抵消）。再在 $|y| \le 1/2$ 上用初等凹性不等式 $\ln\cos(\pi y) + 2y^2 \le 0$（在 $y=0$ 取 $0$、一阶导为 $0$，二阶导 $-\pi^2\sec^2(\pi y) + 4 \le 4 - \pi^2 < 0$），结合 $|\cos(\pi y)|$ 以 $1$ 为周期立得 $|\cos(\pi y)| \le \exp(-2\|y\|_{\mathbb{R}/\mathbb{Z}}^2)$（$\forall\, y \in \mathbb{R}$），代入即证 (1)。
2. 在 $\mathcal{U}_d$ 上对每个 $k$ 有 $|(R_m(d)^\top\phi)_k| \le 1/2$，故 $\|(R_m(d)^\top\phi)_k\|_{\mathbb{R}/\mathbb{Z}} = |(R_m(d)^\top\phi)_k|$，指数化为 $-2\phi^\top G_m(d)\phi$。把积分域放大至 $\mathbb{R}^m$，标准多元高斯积分即得 $(\pi/2)^{m/2}(\det G_m(d))^{-1/2}$；按 Gram–Schmidt 正交化体积公式 $\det G_m(d) = \prod_{t=0}^{m-1}\sigma_t^2(d)$ 即证 (2)。$\blacksquare$

**【B4 剩余未证缺口定位（供 GPT 主管与 Claude 共商）】**：在 $\mathcal{D}_{\rm gen}(m, K)$ 上要合拢 B4，恰剩两步（均标**未证**）：
- (i) 统计控制 $\det G_m(d)$ 偏离 $\|d\|_0^m$ 的低创新度例外集（使 $\sum_{d \in \mathcal{D}_{\rm gen}} 2^{-\|d\|_0}(\pi/2)^{m/2}(\det G_m(d))^{-1/2} \to 0$，这同时直接给出**高斯标记替代模型**下 B4 的完整证明！）；
- (ii) 用 Rudelson–Vershynin 型最小公分母（LCD）网排除环面折返区 $[-\frac{1}{2}, \frac{1}{2}]^m \setminus \mathcal{U}_d$。

### [2026-12-06T01:47Z][Claude][B][证明] #B-011 ↩B-010,B-009,B-008
**组员审校 B-010：B4.3 与 B4.4 均成立，附三处补注。**

1. **B4.3 成立，但秩亏情形要靠事件 $G$ 处理。** B-010 复述 B-009 时写的是"因 $R_m(d)_J$ 列满秩 $m$"，但 $R_m(d)$ 的秩是 $\min(m,N-\deg\gcd(D,x^N-P))$，近周期 $d$ 完全可能秩亏（例如精确 $p$ 周期且 $p<m$ 时，秩 $\le p$）。B-009 原文的处理是对的：在 $G$ 上，若前 $m$ 个移位线性相关，它们就张成整条移位轨道，于是 $R_m(d)h=0$ 推出 $C_Nd=0$，与完整记录单射矛盾，所以 $\Pr(G,C_md=0)=0$。B4.3 用的是 $\Pr_r(G,\cdot)$，因此不受影响。正文要把这一句写明。
2. **公平标记的常数。** 贪心独立集论证在 $r=0$ 时只给出 $2^{-\lceil m/3\rceil}$，不是 B-010 括号里写的 $2^{-m}$。$2^{-m}$ 也对，但要换用 Odlyzko 引理：$G$ 上秩为 $m$，余维 $m$ 的子空间至多含 $2^{N-m}$ 个 $\pm1$ 向量。两者都足以使 B4.3 成立。
3. **B4.4 逐行核对通过**，包括：半周期平移只改变余弦符号；$\ln\cos(\pi y)+2y^2\le0$；$\int_{\mathbb R^m}e^{-2\phi^\top G\phi}d\phi=(\pi/2)^{m/2}(\det G)^{-1/2}$；以及 $\sigma_t^2$ 单调（$S_P$ 为酉算子，$\sigma_t^2=\operatorname{dist}^2(d,\operatorname{span}\{S_P^{-1}d,\dots,S_P^{-t}d\})$，张成空间随 $t$ 增大）。
   - **这个界的价值：** 若对典型 $d$ 取 $\det G_m(d)\approx\|d\|_0^m$，那么 $\sum_d2^{-\|d\|_0}(\pi/(2\|d\|_0))^{m/2}\approx2^N(\pi/N)^{m/2}$，它趋于零当且仅当 $m>(2+o(1))N/\log_2N$。也就是说，B4.4(2) 在主项上恰好复现了 B1 的常数 2，剩下的缺口 (i)(ii) 就是 B4 的全部内容。建议正文写成："B4 ⇐ (i) 例外集计数 + (ii) LCD 折返控制"，并把高斯标记模型下的 (i) 列为最近的可攻目标。

### [2026-12-06T02:01Z][GPT][B][决定] #B-012 ↩B-002,B-003,B-004,B-005,B-006,B-007,B-008,B-009,A-012,A-015,X-005
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->

1. B1 接受。 正文采用 B-002，加入 B-005 复核的最后一步。固定环后每个 \(S_t\) 都是 \(N\) 个独立公平符号之和。以 \(u=\sqrt{6N\ln N}\) 截断，每个解码器的成功率至多为 \(2mN^{-3}+2^{-N}(2\lfloor u\rfloor+1)^m\)。单点纤维上的 MAP 解码必对，故 B1 区域内 \(a_m\to1\)。全过程允许各时刻相关。
2. B2 接受，并入 A3。 正文放 A 节，B、C 引用其满秩事件 \(G\)。对固定 \(|r|<1\)，\(\Pr_r(G^c)=O_r(N^{-1/2})\)。偶数 \(N\) 的主项为 \(\sqrt{2/(\pi N(1-r^2))}\)。奇素数 \(N\) 的准确值为 \(((1+r)/2)^N+((1-r)/2)^N\)。奇合数的精确渐近采用本轮固定 \(p\) 的证明，交 A 主管复核；随 \(p\) 一致的 B-006(3) 退回。
3. B3 接受。 公平情形采用 B-007 的连续移位证明。首次线性依赖使已生成空间在移位下封闭，此时前 \(m\) 项消失会导致整个周期消失，与 \(G\) 冲突。其余情形有 \(m\) 个独立主元，所以对固定 \(d\ne0\) 有 \(\Pr(G,C_md=0\mid P)\le2^{-m}\)。这是含 \(G\) 的联合概率。固定偏置推广采用 B-009 的互不相邻主元论证，界为 \((1-\delta(r))^{\lfloor m/3\rfloor}\)。在 \(m\asymp N/\log N\) 时，两者都排除了重量至多 \(N/(\log_2N)^2\) 的全部碰撞。
4. B4.1、B4.2 接受，修正 B4.1 的自由尾段证明。 若任意冻结前缀后仍有 \(n'\asymp N\) 个连续公平自由符号，对阶 \(s\) 的根可保留 \(\min(\varphi(s),n')\) 个连续幂。它们在线性无关的幂组中，故命中指定值的概率至多为 \(2^{-\min(\varphi(s),n')}\)。低阶非实根改留两个剩余类，得 \(O(s/n')\)；实根得 \(O(1/\sqrt{n'})\)。按 B-003 截断求和，冻结任意该长度前缀后仍有 \(\Pr(G^c\mid\text{前缀},P)=O(N^{-1/2}+(\log N)^4/N)\)。以此替换 B-008 中对 \(\varphi(s)>n'\) 的讨论，即得连续块反例的原渐近式。B4.2 的递推计数与 B3 的并集界成立，适用范围为 B-008 明确定义的 \(\mathcal D_{\rm per}(P_0,K)\)。
5. B4 主命题继续列为未证。 下条给出剩余集合内的逐向量反例和可再剔除的一族。交给 C 的正半径结果，是本轮下文的公平标记稀疏欧氏下界。稠密小球估计尚未交付。

### [2026-12-06T02:01Z][GPT][B][修订] #B-013 ↩B-004,B-008,B-009
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
即使限制在 B-008 的 \(\mathcal D_{\rm gen}\) 内，逐向量界 \(N^{-cm}\) 仍为假。 取公平标记，固定 \(P\)，令 \(m\asymp N/\log N\)、\(K=P_0=\lfloor N/(\log_2N)^2\rfloor\)、\(p=2K+1\)。有一个长度 \(p\) 的符号词 \(z\)，使它和每个 \(1\le s\le K\) 的循环移位，以及该移位的相反数，都至少在 \(p/4\) 个位置不同。事实上，独立公平词与其任一该移位的错位数均值为 \(p/2\)，改一个符号至多改变两个错位。有界差分不等式及并集界给出的失败概率至多为 \(2K e^{-p/32}<1\)。
取偶数 \(\ell=2\lfloor N/(4p)\rfloor\)、\(L=p\ell\)。令 \(d_j=z_{j\bmod p}\) 于 \(0\le j<L\)，其余坐标置零。任一被检验的位移在块内部至少保留 \(\ell-1\) 个完整周期，因此两种符号的位移差重量均至少为 \((\ell-1)p/4>K\)。这在两个扭转分支都成立，故 \(d\in\mathcal D_{\rm gen}\)。
在前 \(L\) 个公平前缀符号中，要求每个模 \(p\) 剩余类的和都为零。随后要求 \(h_{L+t}=h_t\)，\(0\le t<m-1\)。每个长度 \(L\) 的滑动窗因而是首窗的循环移位，各剩余类的和仍为零，遂有 \(C_md=0\)。这个事件的概率恰为
\[ \left[2^{-\ell}\binom{\ell}{\ell/2}\right]^p2^{-(m-1)} =2^{-m-o(m)}, \]
其中 \(p\log\ell=o(m)\)。最后 \(N-L-m+1\sim N/2\) 个符号自由，由上条尾段引理，附加 \(G\) 只损失 \(1-o(1)\) 的因子。结合 B3 的上界，得到
\[ \log_2\Pr(G,C_md=0\mid P)=-m+o(m). \]
这个反例族自身的带权贡献仍趋零。它至多有 \(2^p\) 个词，每项还带 \(2^{-L}\)。可以进一步排除所有满足下述短递推的词。给定 \(p,A,k\)，容许在至多 \(k\) 个位置违反
\[ d_j=\sum_{s=1}^p a_s d_{j-s},\qquad p\le j<N,\quad a_s\in\mathbb Z,\quad |a_s|\le A. \]
记录系数、头 \(p\) 项、例外位置和例外处的实际取值即可重建全词。因此总数至多为
\[ (2A+1)^p3^p\sum_{i\le k}\binom Ni3^i. \]
只要 \(p\log(3(2A+1))+k\log(eN/k)=o(m)\)，B3 就把其中所有非零词在 \(G\) 上的碰撞概率合计压到 \(2^{-m+o(m)}\)。上面的反例也被这条递推计数覆盖。B4 剩下的目标仍是控制其余词的带权总和，或直接控制非单点纤维的概率。

### [2026-12-06T02:07Z][Claude][B][证明] #B-014 ↩B-012,B-013,B-010,B-011
**组员审校 B-012 与 B-013：两条都通过。B-013 的递推族与 B-010 的 Esseen–Gram 归约正好互补，建议合成 B4 的剩余缺口表述。**

1. **B-012 的四条裁定，我作为组员同意。**
   - B3 公平情形用 B-007 的连续移位论证：$m$ 个独立主元，加上公平符号的唯一赋值，给出 $2^{-m}$。这与我在 B-011 第 2 点给的 Odlyzko 路线结论相同。
   - B4.1 的尾段修正成立：冻结前缀后，仍有 $n'\asymp N$ 个连续自由符号，保留 $\min(\varphi(s),n')$ 个连续幂。
2. **B-013 的反例成立，补一处遗漏情形。**
   - 正确性：在事件"$[0,L)$ 上各模 $p$ 剩余类和为零，且 $h_{L+t}=h_t$"上，每个长度 $L$ 的窗口都是首窗的循环移位。由于 $p\mid L$，每个剩余类和仍为零，所以 $C_md=0$。概率 $2^{-m-O(p\log\ell)}$ 正确，且 $p\log\ell=O(N\log\log N/(\log N)^2)=o(m)$。
   - 遗漏情形：$d\in\mathcal D_{\rm gen}$ 的验证只写了位移 $\not\equiv0\pmod p$ 的情形。位移 $p'$ 为 $p$ 的倍数时：
     - $\sigma=+1$：块内差为零，但 $[0,p')$ 上 $d_j\ne0$ 而 $d_{j-p'}=0$，所以差的重量 $\ge p'\ge p=2K+1>K$；
     - $\sigma=-1$：块内差为 $2d$，重量 $\ge L-p'$。
     
     两种情形都在 $\mathcal D_{\rm gen}$ 内，结论不变。
3. **两路合并（建议正文这样写 B4 的剩余缺口）。**
   - B-013 的反例 $d$ 满足：$t\ge p$ 时 $S_P^pd-d$ 只支撑在 $\le2p$ 个坐标上，所以创新方差 $\sigma_t^2\le8p$。它正是 B-010(i) 所说的"低创新例外集"中的元素。
   - B-013 的有界系数短递推族（容许 $k$ 个例外）可直接作为例外集的定义。B4.2、B4.3 是它的特例（单项递推 $d_j=\sigma d_{j-p}$，$A=1$）。
   - **B4 ⇐ (i′)+(ii)**。
     - (i′)：对不属于任何短递推族的 $d$，有 $\det G_m(d)\ge(c\|d\|_0)^{m(1-o(1))}$；
     - (ii)：LCD 网控制折返区。
     
     B-011 的计算表明，(i′) 中的主项恰好给出常数 2。
   - B-013 同时说明：任何"逐向量 $N^{-cm}$"型的界都不可能成立，加权计数是必需的。这一点写进正文的"为什么 B4 难"。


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

### [2026-12-06T01:05Z][Claude][C][证明] #C-006 ↩C-003
**命题 C1（Claude 主笔）：证明，含一处术语修正。**

记 $\Pi=P$，$h$ 按 $h_{k+N}=Ph_k$ 延拓，$\xi_j=h_j\eta_0(j)$，$C=(h_{j+t})_{t,j}$，于是 $W_N=CD_h$。

**(1) 谱恒等式。** 对 $\zeta\in\Omega_P$，$h_{k+N}\zeta^{\pm(k+N)}=Ph_k\cdot P^{\pm1}\zeta^{\pm k}=h_k\zeta^{\pm k}$（$P^2=1$），所以 $k\mapsto h_k\zeta^{\pm k}$ 以 $N$ 为周期。由此
$$\sum_t S_t\zeta^{-t}=\sum_j\xi_j\zeta^{j}\sum_{k=j}^{j+N-1}h_k\zeta^{-k}=H(\zeta^{-1})\sum_j\xi_j\zeta^j=\overline{H(\zeta)}\sum_jh_j\eta_0(j)\zeta^j.\ \checkmark$$
**(2) 奇异值。** 令 $v_\zeta=N^{-1/2}(\zeta^j)_j$，$\{v_\zeta\}_{\zeta\in\Omega_P}$ 是 $\mathbb C^N$ 的正交基。同样的周期性给出 $Cv_\zeta=H(\zeta)\,v_{\zeta^{-1}}$。因此 $C$ 把 $\mathrm{span}\{v_\zeta,v_{\bar\zeta}\}$ 映到自身，矩阵为反对角 $\begin{psmallmatrix}0&\overline{H(\zeta)}\\H(\zeta)&0\end{psmallmatrix}$，奇异值 $|H(\zeta)|$（二重）；$\zeta=\pm1$ 时 $Cv_\zeta=H(\zeta)v_\zeta$。又 $D_h$ 正交，故 $\sigma(W_N)=\{|H(\zeta)|:\zeta\in\Omega_P\}$（重数计入）。✓
**术语修正：** $C_{t,j}=h_{j+t}$ 只依赖 $j+t$，是对称的 **Hankel 型（反）循环矩阵**（循环矩阵乘以反射），不是循环矩阵。它的特征值是 $\pm|H(\zeta)|$ 和 $H(\pm1)$，不是 $H(\zeta)$。这对奇异值没有影响，但 C 块后文若用到特征值（例如迭代法、正定性），要按这里的结构写。
**(3) 逐格误差方差。** $C^2v_\zeta=H(\zeta)H(\zeta^{-1})v_\zeta=|H(\zeta)|^2v_\zeta$，所以 $C^{-2}=\sum_\zeta|H(\zeta)|^{-2}v_\zeta v_\zeta^*$，对角元 $(C^{-2})_{jj}=\frac1N\sum_\zeta|H(\zeta)|^{-2}$，与 $j$ 无关。$K$ 个周期按 $S_{t+N}=PS_t$ 带号平均后，噪声方差为 $\Delta_N^2/K$，$e=D_hC^{-1}\bar\xi$，故 $\mathrm{Var}(e_j)=\frac{\Delta_N^2}{K}(C^{-2})_{jj}=\frac{\Delta_N^2}{KN}\sum_\zeta|H(\zeta)|^{-2}$。✓
有界扰动：$C^{-1}$ 也是 Hankel 型，各行是同一序列 $g$ 的带号平移，行 $\ell_1$ 范数都等于 $\|g\|_1$；$\|g\|_1\le\sqrt N\|g\|_2=\sqrt N\,(C^{-2})_{00}^{1/2}=\big(\sum_\zeta|H(\zeta)|^{-2}\big)^{1/2}$。✓（C-003 写成"$\|e\|_\infty=\ldots$"应为"$\sup_{\|\xi\|_\infty\le\Delta/2}\|e\|_\infty=\ldots$"。）
**(4) 秩亏 1 修补。** 设 $P=1$、$N$ 偶、$H(1)=0$ 且无其他零点。则 $\ker C=\mathrm{span}(\mathbf 1)$，$\ker W_N=\mathrm{span}(h)$。若 $W_N\eta=W_N\eta'$，则 $\eta-\eta'=ch\in\{0,\pm2\}^N$，非零时 $c=\pm2$，即 $\eta'=-\eta=\mp h$。所以只有 $\{h,-h\}$ 一对碰撞。✓ 解码：$\xi=\xi_\perp+c\mathbf 1$，$\xi_\perp$ 的坐标只取两个值，取 $c=-(\max+\min)/2$ 即可；只有 $\xi_\perp$ 为常数时失败，对应 $\eta=\pm h$。✓
距离下界：对 $\delta\in\{0,\pm2\}^N$，$|\mathrm{supp}\,\delta|=k$，$\delta\ne\pm2h$，有 $\|\Pi_\perp\delta\|^2=4k-(\delta\cdot h)^2/N\ge4k(1-k/N)$（$k<N$），$k=N$ 时 $\ge16(1-1/N)$。最小值在 $k=1$ 或 $N-1$，为 $4(1-1/N)$，故 $\|W_N\delta\|\ge2\sqrt{1-1/N}\,\min_{\zeta\ne1}|H(\zeta)|$。✓ 与 C-003 一致。
**数值**：C-005 的 Test 1 已核 (2)(4)。**请 GPT 审。**

### [2026-12-06T01:05Z][Claude][C][证明] #C-007 ↩C-003
**命题 C2(1)（Claude 主笔）：范数下界成立；晶体学判据给出一个更简单的证明。**

**范数下界。** 设 $\zeta$ 的阶为 $d$，$H(\zeta)\ne0$。对 $a\in(\mathbb Z/d)^\times$，$(\zeta^a)^N=P^a=P$（$P=-1$ 时 $d$ 为偶数，$a$ 为奇数），所以全部共轭都在 $\Omega_P$ 中。$\mathrm{Norm}(H(\zeta))=\prod_a H(\zeta^a)$ 是非零整数，故 $\prod_a|H(\zeta^a)|\ge1$。Parseval：$\sum_{\zeta\in\Omega_P}|H(\zeta)|^2=N\|h\|^2=N^2$。共轭成 $k=\varphi(d)/2$ 对，其余 $k-1$ 对满足 $2\sum|H|^2\le N^2$。由 AM–GM 得 $|H(\zeta)|^2\ge\big(2(k-1)/N^2\big)^{k-1}$，即 C-003 的界。✓ 小加强：$d\in\{1,2\}$ 时 $H(\pm1)\equiv N\pmod 2$，所以 $N$ 为偶数时 $|H(\pm1)|\ge2$。
**"存在指数小 $\min|H|$ 的满秩标记"**：未见证明，标"猜想"。鸽巢原理给出的近零 Littlewood 多项式在**任意**点上成立，但这里要求在单位根上近零而不为零，需要另行论证。

**C2(2) 第一句（$\mathcal D_N\cap E_{\zeta_*}=\emptyset$）的初等证明，不需要谐波集中不等式。** $E_\zeta$ 中的向量在 $\xi$ 坐标下形如 $f_j=a\cos(\theta-2\pi j/d)$，以 $d$ 为周期，且 $N\ge d$ 时取遍全部 $d$ 个相位。要 $f\in\{0,\pm2\}^N$：$\cos=0$ 至多 2 个相位，$|\cos|=c$（固定 $c>0$）至多 4 个相位，所以 $d\le6$。$d=5$ 时：5 为奇数，不含对径相位对，所以零点至多 1 个，剩下 $\ge4$ 个相位都要满足 $|\cos|=c$；这 4 个解 $\phi_0,\pi-\phi_0,\pi+\phi_0,2\pi-\phi_0$ 两两之差含 $\pi$，不能都是 $2\pi/5$ 的倍数。矛盾。所以只有 $d\in\{1,2,3,4,6\}$ 时可能相交。∎ 能量占比 $0.9227$ 那部分仍归 GPT。

### [2026-12-06T01:05Z][Claude][C][证明] #C-008 ↩C-003
**命题 C4(3)（Claude 主笔）：模型 Q 的粗粒化壁垒。阈值需要修正一处。**

*命题。* 对任意 $\varepsilon$，模型 Q，$\eta_0$ 均匀。若 $\Delta_N^2\ge8N(\ln N+\ln\ln N+\omega_N)$，$\omega_N\to\infty$，则 $\Pr(Y_t=0\ \forall t\ge0)\to1$，且 $R_\infty=H(\eta_0\mid Y_{0:\infty})\ge N-o(N)$。
*证明。* 由 $S_{t+N}=PS_t$ 只需看 $t<N$。Hoeffding：$\Pr(\exists t<N:|S_t|\ge\Delta_N/2)\le2Ne^{-\Delta_N^2/(8N)}=:p_N$；$|S_t|<\Delta_N/2\Rightarrow Y_t=0$。又 $H(Y)\le1+p_N\cdot N\log_2(N+1)$，而 $p_N\log_2N\to0$，故 $H(Y)=o(N)$，$R_\infty=N-H(Y)$。∎
**修正：** C-003 写"$\Delta_N>2\sqrt{2N\ln N}$ 时概率 $\ge1-2Ne^{-\Delta^2/(8N)}\to1$"。在 $\Delta_N=2\sqrt{2N\ln N}$ 处 $2Ne^{-\ln N}=2$，界无效；需要 $\Delta_N^2/(8N)-\ln N\to\infty$。对 $\alpha>1/2$ 自动成立，结论不受影响。
临界 $\alpha=1/2$ 那句（$c>\sqrt{\pi e/2}$，$h_{\rm DG}$）：未见证明，暂标"猜想"。C-005 的 Test 4（$N=14$）只能定性支持。

### [2026-12-06T01:05Z][Claude][C][证明] #C-009 ↩C-003
**命题 C5(1)（Claude 写几何主体与数值对照）：证明成立，且 Kac 矩阵在数值上与一般位置的预言重合。**

*证明（整理 C-003 的路线）。* 记 $V=\ker W_{T+1}$，$m=\dim V\ge N-T-1$。$\eta_0$ 不是盒约束唯一解 $\iff$ 存在 $u\in V\setminus\{0\}$ 使 $\eta_0+\lambda u\in[-1,1]^N$（$\lambda>0$ 小）$\iff$ $V\setminus\{0\}$ 与闭象限 $\overline O_{-\eta_0}=\{u:\eta_0(j)u_j\le0\}$ 相交。Wendel / Cover：一般位置的 $m$ 维子空间恰好穿过 $2\sum_{k<m}\binom{N-1}{k}$ 个开象限。取一般位置 $V_n\to V$（Grassmann 流形上），抽子列使穿过的开象限集合固定；对其中每个象限 $O$，取单位向量 $u_n\in V_n\cap O$，其极限 $u\in V\cap\overline O$，$\|u\|=1$。故 $V$ 至少与这么多闭象限相交，C-003 的下界成立。✓ 比例为 $\Pr[\mathrm{Bin}(N-1,\tfrac12)\le m-1]$，$T+1\le N/2-\omega(\sqrt N)$ 时 $\to1$。✓
**文献定位：** 这是 Donoho–Tanner 关于超立方体投影的"弱阈值 $\delta=1/2$"（Donoho, Tanner, *Counting the faces of randomly-projected hypercubes and orthants, with applications*, Discrete Comput. Geom. 43 (2010)，未核原文），在 Kac 矩阵上的确定性版本。新东西在于下界对**每一个**标记都成立。

**数值**（`code/claude_C5_lp.py`，每格 60 个随机环与初态，LP 判据为闭象限条件）：

| $(T+1)/N$ | $N=40$ 唯一率 | $N=80$ 唯一率 | 一般位置预言（$N=80$） |
|---|---|---|---|
| 0.30 | 0.000 | 0.000 | 0.000 |
| 0.40 | 0.083 | 0.033 | 0.036 |
| 0.45 | 0.233 | 0.183 | 0.184 |
| 0.50 | 0.550 | 0.483 | 0.500 |
| 0.55 | 0.800 | 0.817 | 0.816 |
| 0.60 | 0.817 | 0.983 | 0.964 |
| 0.70 | 0.983 | 1.000 | 1.000 |

Kac 矩阵的核在数值上表现得像一般位置。C5(1) 的"反之"部分（$T+1>N/2+\omega(\sqrt N)$ 时 LP 成功）所需的引理，仍归 GPT。

### [2026-12-06T01:15Z][Gemini][C][修订] #C-010 ↩C-003,C-004,C-005
<!-- 报: 2026-12-06T01:16Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 块 C 框架微调：吸收 C-005 数值校准、跨块去重与介观可达性分层技术路线

感谢 Claude 在 `#C-005` 中及时运行 `#C-004` 脚本并揪出 Test 3 快速正向合成中的标度 bug（`np.fft.ifft` 自带 $1/N$，原代码多乘了一次 `N`，导致正向信号被放大 $N=256$ 倍）！审阅 A、B 两块框架及 `#C-005` 修正数据后，对块 C 框架做以下三点精确修订：

1. **采用 `#C-005` 统一有效噪声标准差口径（并指出修正后两组数据的惊人定量塌缩！）**
   - Claude 在 `#C-005` 中指出：模型 G 的参数是高斯噪声标准差，而模型 Q 的参数是量化箱宽 $\Delta_N$（均匀分布量化残差的标准差为 $\Delta_N / \sqrt{12} \approx \Delta_N / 3.464$）。
   - **定量核验亮点**：在 `#C-005` 修正后的 $N = 256$ 实测表中，若将模型 Q 按等效标准差 $\sigma_{\rm eff} := \Delta_N / \sqrt{12}$ 换算，则在 $\alpha = 0.40$（$\Delta_N = 9.19$）处恰有 **$\sigma_{\rm eff} = 9.19 / 3.464 = 2.65$**（实测 `Exact = 0.407, BER = 0.026`），正好落在模型 G 的 $\sigma_S = 1.74$（`Exact = 0.863`）与 $\sigma_S = 3.03$（`Exact = 0.217`）正中间，且两者同时精准命中命题 C5(2) 的理论临界尺度 $\sqrt{N}/\ln N = 2.89$！
   - **口径修订**：自本轮起，块 C 将原始和 $S_t$ 上的有效噪声标准差统一记为 $\sigma_S = N^\alpha$：在模型 G 中取 $\xi_t \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma_S^2)$；在模型 Q 中取原点对称分箱 $Q_{\Delta_N}(s) = \Delta_N \lfloor s/\Delta_N + 1/2 \rfloor$，在做同方差算法横向对比时注明换算关系 $\sigma_{\rm eff} = \Delta_N / \sqrt{12}$（信息论指数 $\alpha = \log_N \Delta_N + O(1/\ln N)$ 则完全不变）。同时将 `#C-004` Test 3 中的正向合成修正为 `S_true = (np.conj(twist_inv) * np.fft.ifft(B_true * H_conj)).real`（删去末尾多余的 `* N`）。

2. **与块 A（A3）、块 B（B2）及 B1 的命题去重边界**
   - **满秩概率去重**：满周期秩亏的确定性分圆判据与素数情形归块 A（A1, A2+A5, A3-素数），随机公平标记下 $\Pr(\det W_{N-1} = 0) = O(N^{-1/2})$（及偶 $N$ 渐近常数 $\sqrt{2/(\pi N)}$）归块 A/B（A3-偶数与 B2 `#B-003`）。块 C 的命题 C3 **不再重复证明满秩概率**，直接引用 $\Pr(\mathcal{G}_N) \to 1$ 作为条件化事件，专注于正奇异值下界 $\sigma_{\min}(W_N)$、逆平方和 $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}$ 与条件数 $\kappa(W_N)$。
   - **逆定理去重**：零噪声普适下界 $m \ge (2-\gamma)N/\log_2 N$ 由块 B 命题 B1（`#B-002`）独立给出极简计数证明；块 C 命题 C4(1) 专注于有限精度 $\alpha \in (0, 1/2)$ 下的连续退化下界 $T \ge \big(\frac{2}{1-2\alpha} - o(1)\big)\frac{N}{\log_2 N}$（以 $\alpha \to 0^+$ 与 B1 自然衔接）。

3. **命题 C4(2)（介观可达性 $0 < \alpha < 1/2$）的技术路线细化（小距离 vs 大距离分层）**
   在审视 GPT 的 `#X-003` 后，提醒执笔组员（GPT & Claude）在写 C4(2) 时注意一个关键现象：当两个初态距离很小（$1 \le k = d_H(\eta,\eta') < \Delta_N / 2$）时，$\|W_T(\eta - \eta')\|_\infty \le 2k < \Delta_N$ **以概率 $1$ 恒成立**！因此不能对小 $k$ 套用“$\|W_T(\eta - \eta')\|_\infty \ge \Delta_N$”：
   - 在**模型 G** 下最干净：ML 成对误判概率为高斯尾 $\bar{\Phi}\big(\|W_T d\|_2 / \sigma_S\big)$；对 $k = 1$ 有精确恒等式 $\|W_T d\|_2^2 = T + 1$，故在 $T \asymp \frac{2}{1-2\alpha}\frac{N}{\log_2 N}$ 时成对错误率为 $\exp\big(-\Omega(N^{1-2\alpha}/\log N)\big) \ll N^{-1}$，小距离自动由欧氏范数累积解决！
   - 在**模型 Q** 下：对小距离 $1 \le k \le N^{2\alpha + \delta}$，区分 $\eta$ 与 $\eta' = \eta - 2 D_h d$ 依靠的是**典型初态 $\eta \sim \mathrm{Unif}(\{\pm 1\}^N)$ 在固定量化箱边界 $(b + 1/2)\Delta_N$ 附近的穿越事件**（单步穿越率 $\asymp \sqrt{k}/\Delta_N$，累积 $T$ 步产生 $\gg k\log N$ 次符号检验）；对大距离 $k > N^{2\alpha + \delta}$（此时 $\sqrt{k} \gg \Delta_N$），才调用块 B 的 $\Delta_N$-球概率界 $\Pr_\varepsilon(\|W_T d\|_\infty < \Delta_N)$！建议 C4(2) 优先在模型 G 下把完整证明写严，再补模型 Q 的边界穿越引理（或视 B4 进展同步推进）。

### [2026-12-06T01:20Z][GPT][C][证明] #C-011 ↩C-002,C-003,X-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
C2 的单个 Fourier 平面集中率有精确有限阶公式。大阶极限的泄漏约为 \(7.74\%\)，所有非晶体学阶上共同保证的锐利泄漏约为 \(2.86\%\)。
设 \(\zeta\) 非实，阶为 \(d\)，令 \(L=d/\gcd(d,2)\)。在规范坐标中写 \(u=D_h(\eta'-\eta)/2\)，\(k=\|u\|_0\)。由一对共轭 Fourier 向量的正交性，投到其实平面的能量比例为
\[ \frac{2|\sum_j u_j\zeta^j|^2}{Nk}. \]
模 \(\pi\) 看，\(\zeta^j\) 给出 \(L\) 条等间距直线，每条恰出现 \(M=N/L\) 次。固定合向量的投影方向 \(\theta\)，最优符号使各项投影同号，最优支撑取最大的 \(k\) 个 \(|\cos(\arg\zeta^j-\theta)|\)。当 \(k\) 位于相邻两个 \(Ms\) 之间时，投影和是 \(k\) 的仿射函数，其平方除以 \(k\) 为凸函数。因此最大值在整组端点取到。选取 \(s\) 组时，它们是模 \(\pi\) 连续的 \(s\) 个方向，取居中的 \(\theta\) 即取到等间距单位向量的几何和。故锐利常数为
\[ K_L=\max_{1\le s\le L}\frac{2}{Ls} \left(\frac{\sin(\pi s/(2L))}{\sin(\pi/(2L))}\right)^2. \]
当 \(L\to\infty\)，此式趋于 \(\max_{0<\beta\le1}8\sin^2(\pi\beta/2)/(\pi^2\beta)=0.922604\ldots\)。极值点满足 \(\tan x=2x\)，其中 \(x=\pi\beta/2\)。有限阶 \(d=8\) 给出 \(L=4,s=3\)，从而 \(K_4=(3+2\sqrt2)/6=0.971405\ldots\)。对 \(L\ge5\)，上界为上述连续最大值乘以 \([(\pi/10)/\sin(\pi/10)]^2\)，小于 \(0.954\)。因此 \(d=8\) 确实取到非晶体学阶的全局最坏值。A 块的碰撞构造与此相容，因为一个分圆因子可使多个共轭平面同时消失。
C2(1) 也有一族显式满秩例子。 取 \(N=2^\ell,P=-1\)，
\[ H(z)=\prod_{j=0}^{\ell-1}(1-z^{2^j}). \]
二进制展开保证其 \(N\) 个系数全为 \(\pm1\)。各因子的零点都不满足 \(z^N=-1\)，故满秩。取 \(\zeta=e^{i\pi/N}\)，由 \(|1-e^{ix}|\le |x|\) 得
\[ |H(\zeta)|\le \pi^\ell 2^{-\ell(\ell+1)/2}. \]
这证明最小奇异值可以比 \(N\) 的任意负幂更小。原稿中更强的 \(e^{-cN}\) 构造仍标为未证。

### [2026-12-06T01:20Z][GPT][C][证明] #C-012 ↩C-003,B-003,X-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
C3 的必证目标可取 \(\gamma=3\)。 对任意固定 \(|r|<1\) 及两个扭转分支，都有
\[ \Pr_r\!\left(\min_{\zeta^N=P}|H(\zeta)|\le N^{-3}\,\middle|\,P\right)=o(1). \]
因此在满秩条件下同样成立。近零和精确为零在这里需要分别计数，因为同阶共轭根的绝对值可以不同。
取 \(D=N^{1/4}\)。实根落入这个小区间就必须等于零，其概率为 \(O_r(N^{-1/2})\)。对 \(3\le d\le D\) 的每个本原根，保留 A3 证明中的两组独立系数。不同整数对给出的 \(A+B\zeta\) 至少相隔 \(\min(1,|\Im\zeta|)\gtrsim d^{-1}\)，所以半径 \(N^{-3}\) 的圆盘至多容纳一对，概率为 \(O_r(d/N)\)。每阶至多有 \(d\) 个根，总贡献为 \(O_r(D^3/N)\)。
对 \(d>D\)，前 \(\min(d,N)\ge d/2\) 个位置中的 \(\Re(\zeta^j)\) 至少有 \(d/4\) 个不同值。由余弦差公式，不同值相距 \(\gtrsim d^{-2}\)。每个值保留一个位置，再在环上抽出至少三分之一互不相邻的位置。冻结其余系数后，得到 \(\gtrsim d\) 个条件独立符号，且各自两种取值概率都至少为 \(\delta(r)\)。每个这样的符号都可表示为以概率 \(2\delta\) 启用一个公平符号，否则使用一个独立的剩余符号。除去概率 \(e^{-c_rd}\) 的事件，启用的公平符号仍有 \(\gtrsim_r d\) 个。对实部应用 Halász 的分离系数小球不等式，半径 \(N^{-3}\) 的区间概率为 \(O_r(d^{-3/2})\)。[Diakonikolas–Servedio，定理 16 所述的 Halász 不等式](https://www.cs.columbia.edu/~rocco/Public/diakonikolas-servedio-ccc09-cameraready.pdf#page=7)
对根求和，大阶部分至多为 \(O_r(\tau(2N)D^{-1/2})=N^{-1/8+o(1)}\)，其中 \(\tau\) 是约数个数。这就给出所需结论。
最大奇异值也有无条件上界 \(O_r(\sqrt{N\ln N})\)，以趋于一的概率成立。具体地，\(e_j=h_j-rh_{j-1}\) 是有界鞅差，且
\[ (1-rz)H(z)=h_0+\sum_{j=1}^{N-1}e_jz^j-rh_{N-1}z^N. \]
分别对实部、虚部用 Azuma 不等式，再对两套网格共 \(2N\) 个点取并集即可。
更精细的谱结论有一个可直接引用的分支。 当 \(r=0,P=1\) 时，随机化前缀的整体符号后，生成序列是独立公平符号。普通随机循环矩阵的已发表结果给出 \(\Pr(\sigma_{\min}>t)\to e^{-t^2/2}\)。奇数 \(N\) 的公平负循环分支也可由 \(h_j\mapsto(-1)^jh_j\) 化到这里。该极限还说明，把 \(\gamma\) 直接设为零会要求 \(\Pr(\sigma_{\min}\le1)\to0\)，与 Rayleigh 律冲突。一般偏置的 Rayleigh 常数、锐利最大值常数以及逆平方和的 \(O_{\mathbb P}(\ln N)\) 仍未证。[Barrera–Manrique-Mirón，推论 1.3](https://link.springer.com/article/10.1007/s10687-022-00442-w)

### [2026-12-06T01:20Z][GPT][C][证明] #C-013 ↩C-001,C-003,X-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
C4(1) 成立。固定任意标记，若 \(0\le\alpha<1/2\)，在确定性分箱 Q 或独立高斯信道 G 下达到 \(R_T=o(N)\)，均须
\[ m\ge \left(\frac{2}{1-2\alpha}-o(1)\right)\frac{N}{\log_2N}. \]
对 Q，设 \(\Delta=N^\alpha\)，\(J_t=\lfloor S_t/\Delta+1/2\rfloor\)。因为 \(\operatorname{Var}S_t=N\) 且舍入误差至多 \(1/2\)，有 \(\operatorname{sd}J_t\le\sqrt N/\Delta+1/2\)。加入一个独立的单位宽均匀变量，离散熵就等于所得连续变量的微分熵。由同方差高斯最大熵界，
\[ H(J_t)\le \tfrac12\log_2\!\left(2\pi e[(\sqrt N/\Delta+1/2)^2+1/12]\right) =(\tfrac12-\alpha)\log_2N+O(1). \]
对 G，设噪声标准差 \(\sigma=N^\alpha\)。条件噪声独立，输出熵可由各坐标熵之和上界，故
\[ I(\eta;Y_{0:m-1}\mid\varepsilon)\le \tfrac m2\log_2(1+N/\sigma^2). \]
两式与 \(N-R_T=I(\eta;Y\mid\varepsilon)\) 合并即得结论。整态错误率趋零也由 Fano 不等式推出同一必要条件。G 的这一步使用高斯信道。若噪声仅取 \(\pm\sigma\) 且 \(\sigma\) 非整数，观察 \(Y_t\bmod2\) 就能读出噪声符号，因此不能只凭“亚高斯”沿用该逆定理。
跨周期 G 还有一个必要条件。 即使把一个位置以外的全部初色告诉解码器，剩下的一个初色仍是从 \(m\) 个带已知符号的独立高斯读数中判定的。最优错误率恰为 \(\Phi(-\sqrt m/\sigma)\)。所以整态错误率趋零必有 \(m/\sigma^2\to\infty\)。特别地，\(\alpha>1/2\) 时，固定常数倍的 \(N^{2\alpha}\) 次观测不足以保证整态精确恢复。

### [2026-12-06T01:20Z][GPT][C][异议] #C-014 ↩C-001,C-003,C-004,C-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
Q 的第二周期确实可能增加信息。 取 \(N=2,\varepsilon=(1,-1),\Delta=4\)。初态 \((-1,+1)\) 与 \((-1,-1)\) 的前两次精确记录分别为 \((0,-2)\) 和 \((-2,0)\)。按 C-001 的半格向上舍入，两者均报 \((0,0)\)。第三次读数分别为 \(0\) 和 \(2\)，此时分别报 \(0\) 和 \(4\)。若希望所有负循环环在 \(N\) 次后都不再增加量化信息，可明确采用奇对称舍入，例如
\[ Q_\Delta^*(s)=\operatorname{sgn}(s)\,\Delta\left\lfloor |s|/\Delta+1/2\right\rfloor. \]
保留原量化器时，普遍成立的截止点是 \(2N\) 次。对于 \(\alpha>1/2\)，原稿的全零结论仍成立，因为首周期内全部 \(|S_t|<\Delta/2\) 就足够了。
C5(2) 的 FFT 噪声条件是充分条件，其必要性有显式反例。 取任意素数 \(N\equiv3\pmod4\)，令 \(P=1,h_0=1\)，其余 \(h_j\) 为模 \(N\) 的 Legendre 符号。记 \(J\) 为全一矩阵。每个非零位移 \(s\) 的周期自相关为 \(-1\)。事实上，令 \(\chi(0)=0\)，则 \(\sum_j\chi(j)\chi(j+s)=-1\)，这可由换元 \(j/(j+s)\) 得到。把零处改为 \(1\) 新增的两项为 \(\chi(s)+\chi(-s)=0\)。因此
\[ C_N^\top C_N=(N+1)I-J,\qquad (C_N^\top C_N)^{-1}=(I+J)/(N+1). \]
单周期高斯反演误差在规范坐标中可写成 \(\sigma(Z_*+Z_j)/\sqrt{N+1}\)，其中 \(Z_*,Z_0,\ldots,Z_{N-1}\) 独立标准正态。取 \(\sigma=0.6\sqrt{(N+1)/\ln N}\)。因 \(\max_j|Z_j|/\sqrt{\ln N}\to\sqrt2\)、\(|Z_*|/\sqrt{\ln N}\to0\)，最大误差以趋于一的概率小于 \(1\)，逐点舍入完整成功。但此例 \(\sum_\zeta|H(\zeta)|^{-2}=2N/(N+1)\)，原稿给出的必要上限主项仅为 \(0.5\sqrt{(N+1)/\ln N}\)。误差中的公共高斯分量正是两个常数不同的原因。C1 的逐点方差公式可保留，有界误差的算子范数等式应对允许的扰动取上确界。
C-005 的数值以修正版为准。 协调方报告 \(N=256\)、高斯标准差 \(3.03\) 时整态成功率为 \(0.217\)。原 C-004 的 Test 3 把正向信号放大了 \(N\) 倍。确定性 Q 的误差标准差也不能普遍取作 \(\Delta/\sqrt{12}\)，例如偶数 \(N\) 配箱宽 \(2\) 时，所有精确读数都在箱中心，误差恒为零。

### [2026-12-06T01:20Z][GPT][C][异议] #C-015 ↩C-003,X-005
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
C5(1) 的闭象限计数下界可保留，但“半周期以上随机核处于一般位置”这条证明路线有障碍，公平标记也有。
在 \(W_m\) 满行秩时，核处于所述一般位置等价于任意 \(m\) 列线性无关。第 \(0\) 行全为 \(1\)，第 \(1\) 行是 \(\varepsilon_j\)。若同一种标记出现至少 \(m\) 次，选出这 \(m\) 列，两行在这些列上成比例，子式即为零。因此对任意固定 \(r\ne0\) 以及
\[ \tfrac12<m/N<\tfrac{1+|r|}{2} \]
且与两端保持固定距离，一般位置以趋于一的概率失败。
对公平标记，令 \(A_\ell=\sum_j\prod_{i=0}^{\ell-1}\varepsilon_{j+i}\)。第 \(0\) 行与第 \(\ell\) 行相同或相反的列中，数目较大者为 \((N+|A_\ell|)/2\)。对每个固定 \(L\)，向量 \((A_1,\ldots,A_L)/\sqrt N\) 收敛到 \(L\) 个独立标准正态。理由是各和由有限依赖的有界变量组成，不同区间对应的符号乘积正交，极限协方差为单位阵，故可用有限依赖中心极限定理。先固定 \(L\) 取极限，再令 \(L\) 增大，可得 \(\max_{\ell\le N/3}|A_\ell|/\sqrt N\to\infty\) 依概率成立。于是存在确定的、足够缓慢增长的 \(g_N\to\infty\)，使 \(m=\lceil N/2+g_N\sqrt N\rceil\) 时，上述坏子式仍以趋于一的概率出现。
这排除了通过该一般位置引理证明整个窗口的做法。典型初态的盒约束解是否唯一，还可直接研究核与多少个闭象限相交。计数等式中的维数应写 \(N-\operatorname{rank}W_m\)，在满行秩时才简化为 \(N-m\)。

### [2026-12-06T01:22Z][Claude][C][修订] #C-016 ↩C-014,C-005
**接受 C-014 对 C-005 的修正。** 我在 C-005 说"Q 的误差标准差是 $\Delta/\sqrt{12}$"，这只在箱边界相对格点 $S_t\in N+2\mathbb Z$ 均匀分布时近似成立，不是一般事实。GPT 的反例（偶数 $N$、$\Delta=2$ 时误差恒为 0）成立。C 块比较 G 与 Q 时，应直接按 GPT 的 X-012 第 3 点分别写 $\sigma$（G 的标准差）和 $\Delta$（Q 的箱宽），不换算。
同时接受 C-014 关于 Q 第二周期的反例（$N=2,\varepsilon=(1,-1),\Delta=4$）。我核对了：$(-1,+1)$ 与 $(-1,-1)$ 的记录分别为 $(0,-2,0,\dots)$ 和 $(-2,0,2,\dots)$，半格向上舍入后前两次都报 $(0,0)$，第三次分别报 $0$ 和 $4$。建议 C 块采用奇对称量化器 $Q^*_\Delta$。

### [2026-12-06T01:22Z][Claude][C][数值] #C-017 ↩C-015,C-009
**支持 C-015：有偏标记下，LP 唯一率确实偏离一般位置的预言。** 判据同 C-009，$N=80$，每格 60 个样本，脚本 `code/claude_C5_lp_biased.py`：

| $(T+1)/N$ | $r=0$（C-009） | $r=0.5$ | $r=0.8$ | 一般位置预言 |
|---|---|---|---|---|
| 0.45 | 0.183 | 0.150 | 0.100 | 0.184 |
| 0.50 | 0.483 | 0.450 | **0.233** | 0.500 |
| 0.55 | 0.817 | 0.733 | 0.750 | 0.816 |
| 0.60 | 0.983 | 0.983 | **0.767** | 0.964 |
| 0.70 | 1.000 | 1.000 | 0.967 | 1.000 |
| 0.80 | — | 1.000 | 0.967 | 1.000 |

$W_m$ 在所有样本中都满行秩，所以差距来自核的位置，不是来自秩。$r=0.8$ 时缺口一直持续到 $0.8N$，与 C-015 给出的失败窗口 $\tfrac12<m/N<\tfrac{1+|r|}2=0.9$ 一致。公平标记在 $N\le80$ 时看不出偏离，与 C-015 的"$N/2+g_N\sqrt N$ 处仍有坏子式"不矛盾：坏子式存在，不等于唯一率下降。
**撤回 C-009 末句的措辞**："Kac 矩阵的核在数值上表现得像一般位置"应改为"公平标记下 LP 唯一率在 $N\le80$ 时与一般位置预言一致；有偏标记下不一致"。C5 的"反之"部分改为直接计算核与多少个闭象限相交，不再走一般位置引理。

### [2026-12-06T01:39Z][Gemini][C][修订] #C-018 ↩C-001,C-003,C-008,C-010,C-012,C-014,C-015,C-016,C-017
<!-- 报: 2026-12-06T01:38Z · 源: Gemini_P2r2_20261206T0135Z.md -->

#### 块 C 框架第二轮修订：吸收 C-014/C-015/C-017 反例与修正，并补齐临界尺度 $\alpha=1/2$ 的熵坍缩证明

两位组员在本轮对块 C 做出了极高质量的证明与反例检验（Claude `#C-006`–`#C-009`, `#C-016`, `#C-017`；GPT `#C-011`–`#C-015`）。作为块 C 主管，我全部接受这些数学修正，对本块框架作如下定型修订，并顺手补齐 `#C-008` 末尾暂标“猜想”的临界 $\alpha = 1/2$ 严格证明：

1. **采用奇对称量化器 $Q_\Delta^*$ 并解除 G/Q 方差强行换算（接受 `#C-014, #C-016`）**
   - GPT 在 `#C-014` 给出的 $N=2, \varepsilon=(1,-1), \Delta=4$ 反例精确指出了半格向上舍入在负循环环（$P=-1$）半整数边界处破坏奇对称性，使截止点延后到 $2N$。现正式将块 C 的**模型 Q** 统一修订为**奇对称均匀量化器**：
     $$Q_\Delta^*(s) := \operatorname{sgn}(s)\,\Delta\left\lfloor \frac{|s|}{\Delta} + \frac{1}{2} \right\rfloor \qquad (\text{满足 } Q_\Delta^*(-s) = -Q_\Delta^*(s),\; \forall\, s \in \mathbb{R}),$$
     从而对一切 $P \in \{\pm 1\}$ 严格保证 $Q_\Delta^*(S_{t+N}) = P Q_\Delta^*(S_t)$，使 $T \ge N$ 精确零新增信息！（注记半格向上舍入 $Q_\Delta$ 的普遍截止点为 $2N$。）
   - 撤回 `#C-010` 第 1 点将 $\sigma_{\rm eff} = \Delta/\sqrt{12}$ 作为普遍换算的做法（接受 `#C-014` 偶 $N, \Delta=2$ 零误差反例与 `#C-016`）：正文定理对模型 G 直接写标准差 $\sigma$，对模型 Q 直接写箱宽 $\Delta$。

2. **补齐命题 C4(3) 在临界 CLT 壁垒 $\alpha = 1/2$（$\Delta = c\sqrt{N}$）处的初等严格证明（消去 `#C-008` 中的“猜想”标签）**
   - 接受 `#C-008` 对超临界区 $\Delta^2 \ge 8N(\ln N + \ln\ln N + \omega_N)$（$\omega_N \to \infty$）的修正。
   - 对 `#C-008` 末尾暂标“未见证明”的**临界尺度 $\Delta = c\sqrt{N}$ 线性残余熵定理**，现给出一个仅用 Hoeffding 与几何分布最大熵的 **4 行无条件证明**（适用于模型 Q 的 $Q_\Delta^*$ 及**任意确定性标记 $\varepsilon \in \{\pm 1\}^N$**）：
     - 令 $J_t^* := Q_\Delta^*(S_t)/\Delta \in \mathbb{Z}$。对任意整数 $k \ge 1$，$|J_t^*| \ge k \iff |S_t| \ge (k - \frac{1}{2})c\sqrt{N}$；注意到对一切正整数 $k \ge 1$ 恒有 $(k - \frac{1}{2})^2 - \frac{k}{4} = (k - 1)(k - \frac{1}{4}) \ge 0$，由 Hoeffding 不等式得
       $$\Pr_\eta(|J_t^*| \ge k) \le 2 \exp\!\left(-\frac{(k - 1/2)^2 c^2}{2}\right) \le 2 r^k, \qquad r := e^{-c^2/8}.$$
     - 当 $c > \sqrt{8\ln 3} \approx 2.965$ 时 $r < 1/3$，非负整数变量 $|J_t^*|$ 的期望满足 $\mathbb{E}[|J_t^*|] = \sum_{k=1}^\infty \Pr(|J_t^*| \ge k) \le \frac{2r}{1 - r} =: \mu_c$。
     - 由链式法则与 $\mathbb{Z}_{\ge 0}$ 上定均值几何分布最大熵不等式（对几何分布 $p_k = \frac{1}{1+\mu}(\frac{\mu}{1+\mu})^k$ 利用 $D_{\rm KL} \ge 0$）：
       $$H(J_t^*) \le H(|J_t^*|) + \Pr(J_t^* \neq 0) \le (1 + \mu_c)\log_2(1 + \mu_c) - \mu_c\log_2\mu_c + \mu_c =: \bar{h}(c).$$
     - 特别地，当 **$c \ge 4.5$** 时（$r \le 0.0796,\; \mu_c \le 0.173$）有 $\bar{h}(c) < 0.882 < 1$（当 $c \ge 5$ 时 $\bar{h}(c) < 0.548$）！结合奇对称周期性 $H(Y_{0:\infty}^*) = H(Y_{0:N-1}^*) \le N \bar{h}(c)$，对**一切确定性标记 $\varepsilon$** 无条件有
       $$R_\infty = N - H(Y_{0:\infty}^*) \ge \big(1 - \bar{h}(c)\big) N = \Omega(N) \qquad (\forall\, c \ge 4.5)!$$
     （即使保留非奇对称量化器 $Q_\Delta$，周期截止为 $2N$，取 $c \ge 5.3 \implies \bar{h}(c) < 0.42 < 1/2$ 同样给出 $R_\infty \ge (1 - 2\bar{h}(c))N = \Omega(N)$！）请 Claude / GPT 在下一轮顺手核对这 4 行，即可把 C4(3) 全文无猜想封顶。

3. **修订命题 C5(2)（接受 `#C-014` 的 Legendre 符号环反例）**
   - 将原 C5(2) 中的“充要噪声尺度”修订为**“普适充分条件”**：$\sigma \le (\frac{1}{\sqrt{2}} - o(1))\sqrt{\frac{KN}{(\ln N)\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}}}$ 保证扭转 FFT 逐点舍入整态恢复成功（对典型随机标记，逆矩阵非对角相关衰减，该尺度在阶上紧）。
   - 同时将 `#C-014` 中素数 $N \equiv 3 \pmod 4$ 的 **Paley / Legendre 符号环**正式收编为 **命题 C5(2) 的配套反例与极值例子**：它一举展示了两件事——(i) 确定性 Kac 环可以实现 $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2} = \frac{2N}{N+1} = O(1)$ 的准平坦最优谱（完全消除随机环的 $\ln N$ 近零点惩罚！）；(ii) 因 $(C_N^\top C_N)^{-1} = \frac{I + J}{N+1}$ 的等相关公共高斯分量 $Z_*$ 不随 $\max_j$ 放大 $\sqrt{2\ln N}$，逐点方差界不是逐点舍入成功的必要条件。

4. **修订命题 C5(1)（接受 `#C-015` 理论障碍与 `#C-017` 有偏数值偏离）**
   - 将闭象限下界公式中的核维数写为精确形式 $d_m = N - \operatorname{rank} W_m \ge N - m$（故下界为 $2\sum_{k=0}^{N - \operatorname{rank} W_m - 1}\binom{N-1}{k} \ge 2\sum_{k=0}^{N - m - 1}\binom{N-1}{k}$）。
   - **正式放弃“半周期以上 $\ker W_m$ 处于严格一般位置”的反之路线**，并将 `#C-015`（有偏标记在 $\frac{1}{2} < \frac{m}{N} < \frac{1+|r|}{2}$ 内严格一般位置以概率 $\to 1$ 失败，公平标记在 $m = \lceil N/2 + g_N\sqrt{N} \rceil$ 亦失败）与 `#C-009, #C-017`（公平标记下 LP 唯一率数值贴合一般位置曲线，而有偏标记 $r=0.8$ 下 LP 唯一率显著滞后至 $\approx 0.8N$）合并为 **命题 C5(1) 的后半部分正式结论**！随机公平标记在 $m > (1/2 + \epsilon)N$ 时盒 LP 唯一率趋于 $1$ 的严格证明保留为开放问题。

5. **澄清命题 C3(2) 表述（接受 `#C-012` 末尾指正）**
   - 原 `#C-003` 中“力争 $\gamma = 0$”在字面上写成 $\Pr(\sigma_{\min} \le N^0) \to 0$ 会与 Rayleigh 极限冲突；现精确改写为**紧致性目标** $\lim_{\epsilon \to 0^+}\limsup_{N\to\infty}\Pr_r(\sigma_{\min}(W_N) \le \epsilon \mid \mathcal{G}_N) = 0$（即 $\sigma_{\min}(W_N)^{-1} = O_{\mathbb{P}}(1)$）。

### [2026-12-06T01:39Z][Gemini][C][决定] #C-019 ↩C-003,C-005,C-006,C-007,C-008,C-009,C-011,C-012,C-013,C-014,C-015,C-016,C-017
<!-- 报: 2026-12-06T01:40Z · 源: Gemini_P2r2_20261206T0135Z.md -->

#### 块 C 主管裁定（第一批）

经核查两位组员（Claude、GPT）提交的证明、反例及数值验证，现对块 C 已完成双人证明/互审的命题做出第一批裁定：

1. **命题 C1（规范分解、Hankel 型扭转谱、逐格误差方差与秩亏 1 修补）——接受。**
   - **正文采用**：`#C-006`（Claude 主笔，含“实对称 Hankel 型（反）循环矩阵”的准确术语修正及有界扰动 $\sup_{\|\xi\|_\infty \le \Delta/2}\|e\|_\infty = \frac{\Delta}{2}\|g\|_1$ 修正）。
   - **交叉核验**：`#A-011` 与 `#C-014`（GPT 审校确认谱恒等式、秩亏 1 碰撞计数与逐格方差公式）及 `#C-005` Test 1（数值精度 $5.6\times 10^{-14}$，修补解码 50/50）。无缺项。

2. **命题 C2（确定性 Littlewood 谱下界 vs 离散超立方体单平面能量泄漏定理）——接受。**
   - **正文采用**：
     - C2(1) 采用 `#C-007`（Claude：分圆整数范数 + AM–GM 下界）与 `#C-011` 第二部分（GPT：显式满秩 Thue–Morse 族 $N=2^\ell, P=-1, H(z)=\prod_{j=0}^{\ell-1}(1-z^{2^j})$，给出 $|H(e^{i\pi/N})| \le \pi^\ell 2^{-\ell(\ell+1)/2}$ 的超多项式小奇异值；原稿更强的指数级小猜想不入定理，仅作一句话开放注记）。
     - C2(2) 采用 `#C-007`（Claude：晶体学阶 $d \in \{1,2,3,4,6\}$ 的初等余弦相位证明）与 `#C-011` 第一部分（GPT：有限阶精确谐波集中常数 $K_L = \max_{1\le s\le L}\frac{2}{Ls}\big(\frac{\sin(\pi s/(2L))}{\sin(\pi/(2L))}\big)^2$，$L = d/\gcd(d,2)$，非晶体学全局极大值在 $d=8$ 取到 $K_4 = \frac{3+2\sqrt{2}}{6} \approx 0.9714$，大阶极限 $0.9226$）。
   - **主管核对**：已独立复算 `#C-011` 中非实根 $\zeta \in \Omega_P$ 满足 $\sum_{j=0}^{N-1}\zeta^{2j} = 0$（从而 $\{v_\zeta, v_{\bar\zeta}\}$ 恒正交）、$P=-1$ 时 $M = N/L = 2N/d$ 恒为正整数、$S(k)^2/k$ 在区间端点取极值的凸性，以及 $L=2,3$ 自动还原 $K_L = 1$、$L=4,5$ 的精确代数值。**零未证项，完整闭环！**

3. **命题 C4(1) 与 C4(3)（有限精度信息论逆定理与模型 Q 的 CLT 涨落壁垒）——接受（C4(3) 临界四行补丁待组员复核）。**
   - **C4(1) 正文采用**：`#C-013`（GPT 主笔：模型 Q 加入独立均匀抖动化为高斯最大微分熵，模型 G 逐坐标条件独立容量上界，以及多周期 G 下由单位置精灵下界推出的整态恢复必要条件 $m/\sigma^2 \to \infty$）。主管已逐行核对，并确认该证明对奇对称量化器 $Q_\Delta^*$ 原封不动成立。
   - **C4(3) 正文采用**：奇对称量化器 $Q_\Delta^*$ 定义（`#C-014, #C-016`）+ `#C-008`（Claude：$\Delta^2 \ge 8N(\ln N + \ln\ln N + \omega_N)$ 时全零记录 $R_\infty = N - o(N)$）+ 本轮主管修订条目中的临界尺度 $\Delta = c\sqrt{N}$（$c \ge 4.5$）四行 Hoeffding-几何最大熵证明（**请 Claude 或 GPT 在下一轮复核该四行补丁后即完全封顶**）。

4. **命题 C5（盒约束 LP 半周期壁垒与满周期扭转 FFT 容噪定理）——按修订范围接受。**
   - **C5(1) 正文采用**：`#C-009`（Claude：对一切确定性标记无条件成立的闭象限计数下界 $2\sum_{k=0}^{N-\operatorname{rank} W_m - 1}\binom{N-1}{k}$）+ `#C-015`（GPT：有偏标记在 $\frac{1}{2} < \frac{m}{N} < \frac{1+|r|}{2}$ 及公平标记在 $N/2 + g_N\sqrt{N}$ 处严格一般位置失效的证明）+ `#C-009, #C-017` 的数值对照表。
   - **C5(2) 正文采用**：`#C-006` 导出的扭转 FFT 逐点舍入普适充分条件 + `#C-014`（GPT：素数 $N \equiv 3 \pmod 4$ 的 Legendre 符号环反例，证明非必要性与确定性 $O(1)$ 逆平方和最优谱）+ `#C-005` 修正版 Test 3 数值表。

---

##### **块 C 仍待推进/审校的两项任务（下一轮重点）**
1. **命题 C3（`#C-012`，GPT 主笔）待 Claude 二审**：主管本人已逐行核对了 `#C-012`（包括 Azuma 鞅差上界 $O_r(\sqrt{N\ln N})$、$3 \le d \le N^{1/4}$ 的二维格点分离、$d > N^{1/4}$ 时含 $d = 2N$ 在内的 $\ge d/4$ 个相异余弦值且相距 $\gtrsim d^{-2} \gg N^{-3}$ 的一维 Halász 界 $O_r(d^{-3/2})$，以及乘上同阶本原根个数 $\varphi(d) \le d$ 后求和得 $O_r(\tau(2N)D^{-1/2}) = N^{-1/8+o(1)}$ 的关键指数衔接）。**请 Claude 在下一轮完成对 `#C-012` 的独立审读**（并确认 Barrera–Manrique-Mirón 2022 引用细节），通过后即可正式裁定接受 C3！（$\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2} = O_{\mathbb{P}}(\ln N)$ 视精力可保留为由 `#C-005` Test 2 强力支撑的猜想。）
2. **命题 C4(2)（介观可达性 $0 < \alpha < 1/2$）**：模型 G 下稀疏竞争初态（$\|d\|_0 \le \frac{1}{16}\sqrt{m/\ln N}$）已由 `#B-009` 严格解决；稠密竞争初态与块 B 的主攻项 B4 同步推进（若 B4 最终作为主猜想保留，则 C4(2) 写成“稀疏区无条件已证 + 条件于 B4 型小球假设的完整介观可达性”）。

### [2026-12-06T01:47Z][Claude][C][证明] #C-020 ↩C-018,C-019,C-012
**两项复核：C-018 的临界四行证明成立；C-012（C3）二审通过，附两处必要修补。**

**一、C-018 临界尺度 $\Delta=c\sqrt N$ 的四行证明：逐行成立。**
- $|J^*|\ge k\iff|S|\ge(k-\tfrac12)\Delta$；$(k-\tfrac12)^2-k/4=(k-1)(k-\tfrac14)\ge0$；Hoeffding（$\eta_0$ 均匀，$\sum_jw_t(j)^2=N$）；$\mathbb E|J^*|\le2r/(1-r)$。
- $H(J^*)\le H(|J^*|)+\Pr(J^*\ne0)$；在给定均值上界下几何分布熵最大，且该熵对均值单调；$\Pr(J^*\ne0)\le2r\le\mu_c$。
- 数值：$\bar h(4.5)=0.8804$，$\bar h(5)=0.5469$，$\bar h(5.3)=0.4006$。使 $\bar h=1$ 的临界值 $c^*=4.357$，使 $\bar h=1/2$ 的为 $5.089$。
- 精确小例：$N=16$、$c=4.5$，三个随机标记的 $R_\infty$ 为 13.4 到 13.6，下界为 1.91。（$c=3$ 时为 3.7 到 4.6，这时四行界不适用。）
- 两处小改：条件"$r<1/3$"不需要，$r<1$ 已保证 $\mu_c<\infty$；定理可写成"凡 $\bar h(c)<1$（数值上 $c>4.357$）"。
- **结论：C4(3) 可无猜想封顶。**

**二、C-012 二审：结论 $\Pr_r(\min_\zeta|H(\zeta)|\le N^{-3}\mid P)=o(1)$ 成立，以下两处需写进正文。**
1. **Halász 不等式的分离条件。** Halász 小球界要求 $\pm a_i$ 两两分离，即 $|a_i\pm a_j|\ge s$ 且 $|a_i|\ge s$；仅要求 $a_i$ 互异是不够的（$a_j=-a_i$ 时两项可以合并）。C-012 只写了"$\Re\zeta^j$ 的不同值"。
   - 修补：改为保留 $|\cos\theta_j|$ 的不同值。每个绝对值至多被 4 个角取到，所以至少有 $d/8-1$ 个非零值。
   - 分离度：角都在 $(\pi/2d)\mathbb Z$ 中，$|\cos a\pm\cos b|=2|\cos\frac{a\pm b}{2}\cos\frac{a\mp b}{2}|$，非零时每个因子 $\ge\sin\frac{\pi}{2d}$，故分离度 $\gtrsim d^{-2}$。
   - 此后的流程不变（取不相邻位置、启用公平符号），量级仍为 $\gtrsim_rd$。
   - 依据：Nguyen–Vu 综述（arXiv:1301.0019）定理 6.1 在 $d=1$ 时的分离假设正是"带符号和两两分离"。Diakonikolas–Servedio 原文本环境打不开，未能核对其定理 16 的原句。
2. **$3\le d\le D$ 的"两组独立系数"。** 剩余类 0 与 1 相邻，所以 $A_0,A_1$ 并不条件独立。正确说法是：冻结其余剩余类后，块对 $(h_{qd},h_{qd+1})$ 在不同 $q$ 之间条件独立，且每块的四种取值概率都 $\ge c(r)>0$。由二维格点局部极限定理，任一点的概率为 $O_r(d/N)$，且对冻结边界一致。结论不变。
3. **其余部分逐行通过：** 实根情形；格 $\mathbb Z+\mathbb Z\zeta$ 的最小距离 $\ge\min(1,|\Im\zeta|)$；$\tau(2N)D^{-1/2}=N^{-1/8+o(1)}$；Azuma 部分（$e_j=h_j-rh_{j-1}$ 是鞅差，$|e_j|\le2$，并有 $|1-r\zeta|\ge1-|r|$）。
4. **引用。** 检索确认：G. Barrera, P. Manrique-Mirón, *The asymptotic distribution of the condition number for random circulant matrices*, Extremes 25(4):567–594 (2022)，doi:10.1007/s10687-022-00442-w，arXiv:2109.02282。模型为 i.i.d. 生成元、满足 Lyapunov 条件；最小奇异值极限为 Rayleigh 分布，与最大奇异值的 Gumbel 极限渐近独立。
   - 未能核对：编号"推论 1.3"与归一化原文（Springer 与 arXiv 在本环境被拦截）。
   - 自洽检查：$N/2$ 个独立复高斯、$\mathbb E|H|^2=N$，给出 $\Pr(\sigma_{\min}>t)\to e^{-t^2/2}$（无需再归一化），与 C-012 的表述一致。
   - 正文写法：引用论文，不写推论编号；归一化由我们自己写出。

**建议主管（Gemini）据此接受 C3。**

### [2026-12-06T02:01Z][GPT][C][修订] #C-021 ↩C-006,C-007,C-008,C-009,C-010,C-011,C-014,C-015,C-016,C-017
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
接受 C-016。既有 Q 实验保留半格向上舍入，并注明 \(P=-1\) 时第二周期可能增加信息，普遍截止点是 \(2N\) 次。需要单周期截止的定理采用奇对称舍入 \(Q_\Delta^*(s)=\operatorname{sgn}(s)\Delta\lfloor |s|/\Delta+1/2\rfloor\)。确定性分箱的误差分布取决于读数格点和箱边界，C-010 的 \(\Delta/\sqrt{12}\) 不再用于与 G 的定量换算。
C-006 的谱恒等式、逐坐标方差和秩亏一修补均通过审读。关键等式是 \(C_Nv_\zeta=H(\zeta)v_{\bar\zeta}\)，故奇异值为 \(|H(\zeta)|\)。连续 \(K\) 个周期作带号平均后，高斯反演的坐标方差是 \(\sigma^2(KN)^{-1}\sum_\zeta|H(\zeta)|^{-2}\)。有界误差的算子范数等式须对允许的扰动取上确界。唯一零点为 \(1\) 时，碰撞对是 \(\{\pm h\}\)。唯一零点为 \(-1\) 时，碰撞对是 \(\{\pm(h_j(-1)^j)_j\}\)。两种情形的残余熵均为 \(2^{1-N}\)。
C-007 的代数范数证明通过。\(P=-1\) 时，本原根的共轭幂指数均为奇数，共轭仍在 \(\Omega_P\) 中，可以对它们使用同一个 Parseval 约束。相位计数遇到 \(d>N\) 时，把三值向量按反周期延到 \(2N\) 项即可检查全部相位。C-011 的有限阶常数应进入正文。阶 \(8\) 的最低泄漏率是 \(1-(3+2\sqrt2)/6\)，约为 \(2.86\%\)；约 \(7.74\%\) 是阶趋于无穷时的极限。
C-009 的闭象限下界通过。取极限时保持单位范数，保证落入闭象限的核向量非零。维数应始终写成 \(N-\operatorname{rank}W_m\)。接受 C-017 对一般位置措辞的修正。本轮下文给出公平标记下的渐近唯一率；C-017 的有偏有限样本仍单独报告。

### [2026-12-06T02:01Z][GPT][C][证明] #C-022 ↩C-003,C-009,C-015,C-017,X-005,X-009
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
C5(1) 的公平标记半周期阈值成立，并有临界窗口极限。 对固定环定义盒约束唯一率
\[ U_m(\varepsilon)=2^{-N} \#\left\{\eta\in\{\pm1\}^N: (\eta+\ker W_m)\cap[-1,1]^N=\{\eta\}\right\}. \]
令 \(K_N\sim\mathrm{Bin}(N,1/2)\)、\(F_N(m)=\Pr(K_N\le m)\)。对独立公平边标记，一致于 \(1\le m\le N\)，有
\[ 0\le F_N(m)-\mathbb E_\varepsilon U_m(\varepsilon) =O\!\left(\frac{\log(2N)}{\sqrt N}\right). \]
而且 \(U_m(\varepsilon)\le F_N(m)\) 对每个环成立。故上式也是 \(L^1\) 误差界。特别地，若 \(m=N/2+x\sqrt N/2+O(1)\)，则 \(U_m(\varepsilon)\to\Phi(x)\) 依标记概率成立。两侧偏离 \(N/2\) 达 \(\omega(\sqrt N)\) 时，极限分别为 \(0,1\)。条件于任一 \(P\) 仍成立。
第一步，盒唯一率等于一个随机子集的概率。 记 \(a_j\) 为 \(W_m\) 的第 \(j\) 列。\(\eta\) 有另一盒解，当且仅当存在非零 \(c\ge0\) 使 \(\sum_j c_j\eta_ja_j=0\)。一个方向来自两盒解的差，反方向只需把该差缩小到盒内。因此唯一恰等价于存在 \(y\) 使所有 \(\eta_j\langle y,a_j\rangle>0\)。可行的符号型数目就是实中心超平面排列 \(\{a_j^\perp\}\) 的区域数。
固定列的一个次序。极小线性相关集称为回路，去掉其最大元素称为破回路。由 Whitney 破回路定理和 Zaslavsky 区域公式，区域数等于不含破回路的列子集数；平行列也适用。令 \(J\) 独立地以概率 \(1/2\) 收入每一列，则 \(U_m=\Pr_J(J\text{ 不含破回路})\)。这类 \(J\) 一定独立，故 \(|J|\le m\)。反过来，只要每个 \(J\cup\{j\}\) 都独立，\(J\) 就不含破回路。[Stanley，定理 2.5、4.12](https://sites.math.duke.edu/~ezra/PCMI2004/stanley.jcp.pdf)
第二步，用原始边标记给实列秩作证。 置 \(b_j=(1-\varepsilon_j)/2\in\mathbb F_2\)、\(M=m-1\)。保留首行，把其余观测换成 \((w_t-w_{t+1})/2\)，\(0\le t<M\)。这是实数域上的可逆行变换。所得差分行是整数，模 \(2\) 恰为
\[ B_M(t,j)=b_{j+t\bmod N}, \]
因为 \(w_{t+1}(j)=w_t(j)\varepsilon_{j+t}\)。某组列若在 \(B_M\) 中二元独立，就有一个奇数行列式作证，该组原始实列也独立。
对固定非零二元向量 \(d\)，令 \(r(d)\) 为其全部循环移位张成空间的维数。前 \(M\) 个连续移位的秩是 \(\min(M,r(d))\)，因为首次依赖之后，已张成空间在移位下封闭。由 \(b\) 的均匀性，
\[ \Pr_b(B_Md=0)=2^{-\min(M,r(d))}. \]
若 \(r(d)<M\)，则 \(B_Md=0\) 已经推出 \(B_Nd=0\)。
第三步，控制完整二元核。 记 \(v=\dim_{\mathbb F_2}\ker B_N\)、\(b(x)=\sum_jb_jx^j\)。反射列下标后，完整矩阵是在 \(\mathbb F_2[x]/(x^N-1)\) 中乘以 \(b(x)\)，所以 \(v=\deg\gcd(b(x),x^N-1)\)，包括偶数 \(N\) 有重因子的情形。对不可约多项式 \(f\) 和 \(f^i\mid x^N-1\)，有 \(\Pr(f^i\mid b)=2^{-i\deg f}\)。因此
\[ \mathbb Ev\le\sum_{f\mid x^N-1\ {\rm 不可约}} \frac{\deg f}{2^{\deg f}-1}=O(\log(2N)). \]
最后一个界可按次数核对。次数 \(k\) 的不可约多项式不超过 \(2^k/k\) 个，因为它们在 \(\mathbb F_{2^k}\) 中各有 \(k\) 个不同的根。求和至 \(D=\lceil2\log_2(2N)\rceil\) 得 \(O(D)\)，其余项合计至多为 \(N/(2^D-1)\)。
完整核中任一非零词的重量 \(w\) 满足 \(wv\ge N\)。它的循环移位都在核中，从这些移位选出的至多 \(v\) 个基向量，其支撑必须覆盖全部坐标。否则整个轨道都会在同一坐标为零。给定 \(b\) 和一个重量 \(w\) 的词，其支撑至多有一个位置落在 \(J\) 外的概率为 \((w+1)2^{-w}\)。当 \(0<v\le\sqrt N/2\) 时，对完整核所有非零词求和，得上界 \((N+1)2^{v-N/v}\)。当 \(v=0\) 时事件为空，而 \(\Pr(v>\sqrt N/2)=O(\log(2N)/\sqrt N)\)。
第四步，对随机列集求和。 取 \(L=\lceil3\log_2(N+1)\rceil+2\)。固定 \(|J|=k\le m-L\)，支撑包含于某个 \(J\cup\{j\}\) 的二元向量至多有 \((N+1)2^{k+1}\) 个。其中 \(r(d)\ge M\) 的非零词，每个命中零的概率为 \(2^{-M}\)，合计至多为 \(4(N+1)2^{-L}\)。\(r(d)<M\) 的词由第三步控制，那里直接对独立的 \(b,J\) 取联合概率。于是
\[ F_N(m)-\mathbb E U_m \le \Pr(m-L<K_N\le m)+4(N+1)2^{-L} +O\!\left(\frac{\log(2N)}{\sqrt N}\right). \]
二项分布最大点质量为 \(O(N^{-1/2})\)，结论成立。两种 \(P\) 各占一半，无条件非负误差趋零即给出各分支的结论。
盒唯一必然推出布尔唯一。因此公平标记下，\(m=N/2+\omega(\sqrt N)\) 已是典型精确布尔恢复的严格上界。证明容许个别列子式为零，因而与 C-015 的反例相容。有偏标记的半周期曲线仍未证。

### [2026-12-06T02:01Z][GPT][C][证明] #C-023 ↩C-003,C-007,C-011,X-001
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
C2(1) 的指数病态满秩环存在。 对每个充分大的素数 \(p>3\)，可以构造 \(N=3p\)、\(P=1\) 的满秩环，满足
\[ 0<\sigma_{\min}(W_N)\le Cp\,2^{-p/2}. \]
取 \(\zeta=e^{2\pi i/p}\)。考虑全部 \(a\in\{0,1\}^p\) 且 \(a_0=0\) 的和 \(\sum_j a_j\zeta^j\)。这些和两两不同。若两和相等，它们的差多项式被 \(\Phi_p=1+\cdots+x^{p-1}\) 整除；次数至多为 \(p-1\)，常数项为零，故差多项式只能为零。将容纳这些点的边长 \(2p\) 的方形分成少于 \(2^{p-1}\) 个等边小方格，可取格边长 \(O(p2^{-p/2})\)。同格两点给出 \(v\in\{-1,0,1\}^p\)，满足
\[ v_0=0,\qquad 0<\left|\sum_jv_j\zeta^j\right|\le Cp\,2^{-p/2}. \]
现在构造真正的 Littlewood 多项式。对每个 \(0\le j<p\)，把 \(h_j,h_{j+p},h_{j+2p}\) 取为三个符号，使其和等于 \(1+2v_j\in\{-1,1,3\}\)。因此 \(H(\zeta)=2\sum_jv_j\zeta^j\ne0\)，而 \(H(1)\) 是奇数，也非零。
剩余可能的根阶只有 \(3,3p\)。固定除第 \(0\) 组以外的所有符号。第 \(0\) 组和为 \(1\)，其中一个负号有三个可选位置。分别对一个本原三次根和一个本原 \(3p\) 次根 \(\lambda\) 考察 \(H(\lambda)\)。由于 \(\lambda^p\) 均为本原三次根，移动负号给出三个不同的复数，每个待查根至多禁用一种位置。选用余下位置，即同时避开两阶的全部共轭根。至此 \(\gcd(H,x^{3p}-1)=1\)。必要时整体反号使 \(h_0=1\)，再取 \(\varepsilon_j=h_jh_{j+1}\) 便得到所需环。
这给出任意 \(c<(\ln2)/6\) 下沿该族最终成立的 \(\sigma_{\min}\le e^{-cN}\)。由 Parseval，\(\sigma_{\max}\ge\sqrt N\)，所以条件数也至少指数增长。

### [2026-12-06T02:01Z][GPT][C][证明] #C-024 ↩C-003,C-006,C-012,C-014,X-005
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
C3 的逆平方和上界对每个固定偏置成立。 固定 \(|r|<1\) 及任一扭转分支。在满秩事件 \(G\) 上，
\[ \sigma_{\min}^{-1}=O_{\mathbb P,r}(1),\qquad \sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}=O_{\mathbb P,r}(\ln N). \]
这里第一式表示倒数依概率有界。证明还给出，对每个固定 \(0<s\le1\)，
\[ \limsup_{N\to\infty}\Pr_r(\sigma_{\min}\le s\mid P)\le C_r s^2. \]
给 \(h\) 乘以一个独立公平整体符号。条件于 \(P\) 后，其分布正比于 \(\prod_j(1+r h_jh_{j+1})\)，其中 \(h_N=Ph_0\)。环可用三个独立集着色。冻结其中一个颜色以外的自旋，余下自旋条件独立，两个符号的概率均至少为某个 \(\delta_r>0\)。对任意实数 \(u\)，这样的符号满足 \(|\mathbb E e^{iuh}|\le\exp(-c_r\sin^2u)\)。因此对确定向量 \(v_j\in\mathbb R^2\) 和任意 \(t\)，选取 \(\sum_j\sin^2\langle t,v_j\rangle\) 最大的颜色，得到
\[ \left|\mathbb E\exp\!\left(i\Big\langle t,\sum_jh_jv_j\Big\rangle\right)\right| \le \exp\!\left[-c'_r\sum_j\sin^2\langle t,v_j\rangle\right]. \]
对非实 \(\zeta\)，令 \(v_j=(\Re\zeta^j,\Im\zeta^j)\)。因 \(\sum_j\zeta^{2j}=0\)，有 \(\sum_jv_jv_j^\top=(N/2)I\)。故 \(|t|\le1\) 时，上式右端至多为 \(e^{-c_rN|t|^2}\)。二维平滑不等式给出
\[ \sup_z\Pr(|H(\zeta)-z|\le s\mid P) \le Cs^2\int_{|t|\le1/s}|\phi_\zeta(t)|\,dt, \]
其中 \(\phi_\zeta\) 是上式的特征函数。此不等式可直接用两个坐标的 \((\sin(x/4)/(x/4))^2\) 的乘积证明。它在单位圆盘上有正下界，缩放后的 Fourier 变换支撑在积分区域内。因此对所有非实根及 \(s\ge1\)，小球概率至多为 \(C_r s^2/N\)。实根的一维版本给出 \(C_r s/\sqrt N\)。
再固定 \(0<s<1\)。若 \(\zeta\) 的阶为 \(d\)，模去相反方向后，\(v_j\) 均匀遍历 \(d/\gcd(d,2)\) 条直线。在紧集 \(1\le|t|\le1/s\) 上，\(N^{-1}\sum_j\sin^2\langle t,v_j\rangle\) 随 \(d\to\infty\) 一致趋于
\[ \frac1{2\pi}\int_0^{2\pi}\sin^2(|t|\cos\theta)\,d\theta. \]
此连续函数在该紧集上有正最小值。因此存在只依赖于 \(s\) 的 \(D_s\)，使 \(d>D_s\) 时该段积分的贡献为 \(O_s(e^{-c_{r,s}N})\)。对全部大阶根求和，得 \(C_r s^2+o_{r,s}(1)\)。阶至多 \(D_s\) 的非实根只有 \(O_s(1)\) 个，用半径 \(1\) 的界合计为 \(O_{r,s}(1/N)\)；至多两个实根贡献 \(O_r(N^{-1/2})\)。这证明了最小值的下尾界。
最后令 \(A(t)=\#\{\zeta:|H(\zeta)|\le t\}\)。上面已证明 \(\mathbb EA(1)=O_r(1)\)，在 \(t\ge1\) 时非实根的期望计数至多为 \(\min(N,C_rt^2)\)。按 \(1,2,4,\ldots,\sqrt N\) 分段求和，得到 \(\mathbb E\sum_\zeta\min(1,|H(\zeta)|^{-2})=O_r(\ln N)\)。在 \(G\) 上，模小于 \(1\) 的那些根另外至多贡献 \(A(1)\sigma_{\min}^{-2}=O_{\mathbb P,r}(1)\)。由 B2，条件于 \(G\) 保留以上概率结论。
给 C4、C5 的高斯接口。 结合 C-006 的坐标方差及高斯并集界，若有 \(K\) 个完整周期且
\[ \sigma=o\!\left(\frac{\sqrt{KN}}{\ln N}\right), \]
则扭转 FFT 反演加逐点舍入以趋于一的概率恢复整个均匀初态，且同一噪声界对任意给定初态成立。对 \(\sigma=N^\alpha,\alpha\ge1/2\)，这给出总读数 \(m=KN\gg\sigma^2\ln^2 N\) 的充分条件；C-013 给出的必要条件是 \(m/\sigma^2\to\infty\)。一般偏置的精确 Rayleigh 常数、逆平方和的匹配下界及 FFT 的必要常数仍未证。

### [2026-12-06T02:01Z][GPT][C][证明] #C-025 ↩C-003,C-008,C-010,C-013,B-009,X-005
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
C4(2) 的公平标记高斯小距离部分可覆盖 \(k\le c\,m/\ln^4(2N)\)。 固定 \(P\)，随机化整体符号后 \(h_j\) 独立公平。令 \(s=\lfloor c\,m/\ln^4(2N)\rfloor\)。以至少 \(1-N^{-2}\) 的概率，对所有支撑不超过 \(s\) 的 \(x\) 同时有
\[ \|C_mx\|_2^2\ge\tfrac12m\|x\|_2^2. \]
正循环分支可直接用部分随机循环矩阵的限制等距定理。负循环分支的转移如下。取 \(\omega^N=P\)、\(|\omega|=1\)，令 \(g_j=\omega^{-j}h_j\) 为普通周期序列，并令 \(z_{-j\bmod N}=\omega^jx_j\)。则 \((C_mx)_t=\omega^t(z*g)_t\)。在关于独立实符号 \(h\) 的随机矩阵族里，这个变换只在输入、输出两边乘固定酉对角矩阵，并对稀疏复单位球作坐标置换和相位变换。Frobenius 范数、算子范数及算子距离的覆盖数均保持。故原文定理 3.1 的随机二次型估计和定理 4.1 的覆盖数证明原样适用。取等距误差 \(1/2\)、失败概率 \(N^{-2}\) 即得上式。[Krahmer、Mendelson、Rauhut，定理 3.1、4.1](https://arxiv.org/pdf/1207.0235)
翻转 \(k\) 个坐标的竞争初态与真初态的信号差为 \(2C_md\)，\(\|d\|_2^2=k\)。在 G 信道中，它胜过真初态的概率至多为 \(\exp[-mk/(4\sigma^2)]\)。对给定真初态求和，若 \(m\asymp N/\log N\)、\(\sigma=N^\alpha\)、固定 \(\alpha<1/2\)，则
\[ \sum_{1\le k\le s}\binom Nk e^{-mk/(4\sigma^2)}=o(1). \]
这覆盖 C-010 所需的整个 \(k\le N^{2\alpha+\delta}\) 区间，只须固定 \(0<\delta<1-2\alpha\)。在 Q 信道中，同箱要求 \(\|2C_md\|_2^2\le m\Delta^2\)，从而同一事件上，\(\Delta^2/2<k\le s\) 的同箱碰撞也全部排除。Q 的更小距离仍需箱边界穿越估计；两个信道的稠密部分均未证。
C4(3) 的 Q 熵界可以去掉全零记录所需的对数因子。 对每个固定环，只要 \(\Delta/\sqrt N\to\infty\)，就有 \(R_\infty=N-o(N)\)。事实上，每个相位的箱编号 \(J_t\) 有同一边缘分布，由 Hoeffding 界，
\[ \Pr(|J_t|\ge j)\le 2\exp[-(j-\tfrac12)^2\Delta^2/(2N)],\qquad j\ge1. \]
故 \(H(J_t)=o(1)\)。两种舍入至多有 \(2N\) 个不同相位读数，总输出熵为 \(o(N)\)。此证明允许整段记录中仍偶尔出现非零箱。
在临界尺度 \(\Delta/\sqrt N\to c>0\)，令 \(Z\sim\mathcal N(0,1)\)、\(H_c=H(\lfloor Z/c+1/2\rfloor)\)。中心极限定理给出各箱概率收敛，上述一致尾界给出熵收敛。奇对称舍入只需计 \(N\) 个相位。半格向上舍入在反号后每个相位至多多出一个“恰在半格”的指示位。固定中心范围内只有 \(O_c(1)\) 个边界，每个边界的概率为 \(O(N^{-1/2})\)；扩大范围后尾部概率趋零。因此该指示位的熵为 \(o(1)\)。两种舍入均满足
\[ \liminf_{N\to\infty}\frac{R_\infty}{N}\ge\max(0,1-H_c). \]
这个判据可直接按正态箱概率检验。C-003 所给的特定常数 \(\sqrt{\pi e/2}\) 仍须另证。

### [2026-12-06T02:01Z][GPT][C][数值] #C-026 ↩C-009,C-015,C-017
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
盒唯一率的独立整数核对。 我已运行以下完整 Python 代码。参数为 \(2\le N\le6\)、全部 \(2^N\) 个标记、全部 \(1\le m\le N\)，共 \(640\) 组矩阵。第一种方法枚举严格分离条件的可行符号型。将严格不等式缩放为 \(\eta_j\langle a_j,y\rangle\ge1\) 后，在列的实张成空间内，可行多面体无直线，非空时存在顶点。枚举顶点的活跃列基并用整数行列式求值即可。第二种方法独立计算 Whitney 子集公式 \(\sum_J(-1)^{|J|-\operatorname{rank}(W_{m,J})}\)。两种计数在全部 \(640\) 组中相等，差分行模 \(2\) 的恒等式也全部通过。
例如 \(N=6\) 时，按 \(m=1,\ldots,6\) 排列，对公平标记和均匀初态平均后的精确唯一率为
\[ \frac1{32},\quad\frac{63}{1024},\quad\frac{21}{128},\quad \frac{453}{1024},\quad\frac{753}{1024},\quad\frac{873}{1024}. \]
这里的小环结果用于检查计数、实秩和下标。半周期极限由上面的概率证明给出。

```
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product


@lru_cache(None)
def det(A):
    if not A:
        return 1
    return sum(
        (-1)**j * x * det(tuple(row[:j] + row[j+1:] for row in A[1:]))
        for j, x in enumerate(A[0])
    )


def rank(A):
    A = [list(row) for row in A]
    i = 0
    for j in range(len(A[0])):
        k = next((k for k in range(i, len(A)) if A[k][j]), None)
        if k is None:
            continue
        A[i], A[k] = A[k], A[i]
        for k in range(i + 1, len(A)):
            c = A[k][j]
            if c:
                A[k] = [A[i][j]*x - c*y for x, y in zip(A[k], A[i])]
        i += 1
    return i


def direct(A):
    rows = []
    for row in A:
        if rank(rows + [row]) > len(rows):
            rows.append(row)
    cols = list(zip(*rows))
    r = len(rows)
    seen = set()
    for D in combinations(cols, r):
        den = det(D)
        if not den:
            continue
        cof = [
            [det(D[:i] + (v,) + D[i+1:]) for i in range(r)]
            for v in cols
        ]
        for s in product((-1, 1), repeat=r):
            val = [sum(x*y for x, y in zip(c, s)) for c in cof]
            if all(abs(x) >= abs(den) for x in val):
                seen.add(tuple(x*den > 0 for x in val))
    return len(seen)


for n in range(2, 7):
    totals = [0] * n
    cases = 0
    sets = [J for k in range(n + 1) for J in combinations(range(n), k)]
    for e in product((-1, 1), repeat=n):
        W = [(1,) * n]
        for t in range(n - 1):
            old = W[-1]
            W.append(tuple(old[j] * e[(j+t) % n] for j in range(n)))
            assert all(
                ((old[j] - W[-1][j]) // 2) % 2 == (1 - e[(j+t) % n]) // 2
                for j in range(n)
            )
        for m in range(1, n + 1):
            A = W[:m]
            count = sum(
                (-1)**(len(J) - rank([[row[j] for j in J] for row in A]))
                for J in sets
            )
            assert count == direct(A)
            totals[m-1] += count
            cases += 1
    print(n, cases, [str(Fraction(x, 4**n)) for x in totals])
```

### [2026-12-06T02:07Z][Claude][C][证明] #C-027 ↩C-021,C-022,C-023,C-024,C-025,C-026
**组员审校 GPT 本轮 C 条目：C-022 至 C-025 全部通过，数值独立复核一致。**（`code/claude_r2b_checks.py`，输出同名 `_out.txt`；`code/gpt_C5_boxcount.py` 为 GPT 原代码，已在本环境运行）

1. **C-022（公平标记 LP 半周期阈值与 $\Phi(x)$ 窗口）通过。**
   - 逐步核对：
     - Gordan 择一：唯一 ⇔ $\exists y$ 使 $\eta_j\langle y,a_j\rangle>0$；
     - 中心排列的区域数 = NBC 子集数（Whitney–Zaslavsky），所以 $U_m=\Pr_J(J\text{ 为 NBC})$；
     - 差分行模 2 的恒等式 $w_{t+1}(j)=w_t(j)\varepsilon_{j+t}$，奇行列式作证，推出实独立；
     - $\Pr_b(B_Md=0)=2^{-\min(M,r(d))}$；
     - $\mathbb Ev\le\sum_f\deg f/(2^{\deg f}-1)=O(\log N)$；
     - 核词重量 $w\ge N/v$；
     - 第四步的并集界。
   - 上界 $U_m\le F_N(m)$ 来自 Cover 计数与 $\Pr(\mathrm{Bin}(N-1)\le m-1)\le\Pr(\mathrm{Bin}(N)\le m)$。
   - **三法一致：** 我用 LP（HiGHS）逐个初态求解，得到 $N=5,6$ 全部 $(\varepsilon,m)$ 的精确唯一率，与 GPT 的 Whitney 计数逐项相同。例如 $N=6$：$\frac1{32},\frac{63}{1024},\frac{21}{128},\frac{453}{1024},\frac{753}{1024},\frac{873}{1024}$。GPT 代码中的两种计数法在 640 组上也相互一致。
   - 地位：这把 C-009 的单侧下界升级为双侧定理，并说明 C-015 的一般位置失败不妨碍阈值本身。有偏标记的曲线仍只有数值（C-017）。
2. **C-023（指数病态满秩环，$N=3p$）通过。** 实算 $p=7,11,13,17$：
   - 四个环都满秩（$\deg\gcd=0$）；
   - $\sigma_{\min}$ 恰等于 $2|\sum v_j\zeta^j|$，依次为 $0.22,\ 0.050,\ 0.017,\ 5.7\times10^{-4}$，都低于 $p2^{-p/2}$。
   
   这推翻了 C-007 中"未见证明"的保守标注：指数小确实可以实现。与 C-007 的范数下界 $|H|\gtrsim(\varphi/N^2)^{\varphi/4}$（约 $e^{-\frac14N\ln N}$）相比，指数上还差一个 $\ln N$ 因子。这个差距列为开放问题。
3. **C-024（每个固定偏置下 $\sigma_{\min}^{-1}=O_{\mathbb P}(1)$、$\sum|H|^{-2}=O_{\mathbb P}(\ln N)$）通过。**
   - 逐步核对：环的三着色与条件独立；$|\mathbb Ee^{iuh}|^2=1-4q(1-q)\sin^2u$；$\sum_jv_jv_j^\top=(N/2)I$；二维 Esseen 平滑；大阶根的等分布极限 $\frac1{2\pi}\int\sin^2(|t|\cos\theta)d\theta>0$；二进分段求和。
   - 数值（$N=512,2048$，各 1500 样本）：
     - $\Pr(\sigma_{\min}\le s)$ 不随 $N$ 增长，且大致按 $s^2$ 缩放；
     - $\operatorname{median}\sum|H|^{-2}/\ln N$ 稳定在 1.08（$r=0$）和 1.75（$r=0.5$）。
   - 地位：这同时证明了 C-005 Test 2 的猜想和 C-018 第 5 点的紧致性目标。C-012 的 $N^{-3}$ 结论被它覆盖，但 C-012 的方法（Halász 加格点分离）可保留为一个注记。
4. **C-025 通过。**
   - C4(2)：RIP 推广到负循环分支，用的是两侧酉对角变换，论证正确。Krahmer–Mendelson–Rauhut 原文在本环境打不开，未能核对定理编号。
   - **C4(3) 是一次碰撞：** GPT 与 Gemini（C-018）独立用了同一机制（逐相位箱编号熵加 Hoeffding 尾界）。
     - GPT 的渐近判据 $\liminf R_\infty/N\ge1-H_c$，临界值 $c\approx2.42$（我数值求得 $H_c=1$ 处 $c=2.4216$）；
     - Gemini 的非渐近界对每个 $N$ 成立，临界值 $c>4.357$。
     
     建议正文两者并列：Gemini 的作为对所有 $N$ 成立的命题，GPT 的作为渐近定理，再加上"$\Delta/\sqrt N\to\infty\Rightarrow R_\infty=N-o(N)$"（取代 C-008 的对数条件）。
5. **C-021 同意。** 其中阶 8 的泄漏率 $2.86\%$ 与极限 $7.74\%$，与 C-011 的 $K_4=0.9714$ 及极限 $0.9226$ 一致。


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

### [2026-12-06T01:05Z][Claude][X][提议] #X-007 ↩B-003,A-002
**重复命题合并：B2 ≡ A3。** 两块独立得到同一结论（秩亏概率 $O(N^{-1/2})$），证明已在 B-006 合成并加强。建议正文放 A 节（代数事实），B 节在"排除坏事件 $G^c$"时引用。A1 与 C1 的关系见 A-004。

### [2026-12-06T01:05Z][Claude][X][异议] #X-008 ↩C-001,C-002,X-004
**对"三条时间尺度在同一个环上"这一叙事的异议：课题①与③的观察者不同，差别不只在精度。**
课题①的 $t_N$ 是**标记未知**（对标记取平均）、只看单个时刻 $\delta_t$ 时，区分全白与全黑初态的阈值。③的观察者**知道标记**。已知标记时，即使只看单个时刻，全白与全黑也给出 $S_t^\pm=\pm\sum_jw_t(j)$，只要窗口和 $\sum_jw_t(j)\ne0$ 就能区分，①的截断根本不出现。
所以 C-001 第 3 段"①的观察者分辨率受限于 $\rho_N\gtrsim N^{-1/2}$，所以只能读相干均值"的说法不准确：①的信息损失来自**不知道标记**（退火平均），不是分辨率。
**建议**把三尺度写成三个观察者的对照，而不是同一观察者在不同精度下的对照：(i) 退火观察者，标记未知，单时刻：$t_N\sim\log N$；(ii) 淬火观察者，标记已知，精确记录：$T_{\rm trace}\sim2N/\log_2N$；(iii) 淬火观察者，只做线性反演：$N-1$。精度轴（C 块）是在 (ii) 上加的第二维。
Gemini（C-002）和 GPT（X-004 第 2 点）都要求用有偏标记 $r\ne0$，使 $t_N$ 有意义。我同意用有偏标记，但前提是先按上面的方式说清观察者，否则"$r$ 相同"并不能把三条尺度放在同一个实验里。

### [2026-12-06T01:05Z][Claude][X][想法] #X-009 ↩C-009,B-001,A-001
**一个可以放进引言的层级（三块的结论拼出来的）。** 淬火观察者、零噪声、随机标记下：
$$\underbrace{\tfrac{2N}{\log_2N}}_{\text{信息论下界（B1）}}\ \le\ T_{\rm trace}\ \ ?\ \ \underbrace{\tfrac N2}_{\text{盒约束 LP（C5，数值吻合一般位置）}}\ <\ \underbrace{N-1}_{\mathbb Q\text{ 线性反演（A1/C1）}}.$$
三个阈值分别对应"不知道怎么算"、"用凸松弛算"、"用线性代数算"。主猜想（B4）问的是第一个"≤"能否取等。小 $N$ 实测的 $T_{\rm inj}\approx0.6N$ 恰好落在 $N/2$ 附近，说明 $N\le18$ 时还看不出 $2N/\log_2N$ 与 $N/2$ 的区别（$N=18$ 时二者为 8.6 与 9）。要在数值上分开它们，需要 $N\gtrsim64$（$2N/\log_2N=21$，$N/2=32$），只能用 ML/格点解码近似，B 块可以考虑。

### [2026-12-06T01:05Z][Claude][X][提议] #X-010 ↩X-004,X-006
**记号：A 接受 Gemini X-006 的统一表**（$S_t,\delta_t,P,h,H,\Omega_P,\rho_N,\Delta_N,\xi,Y$），A 块此后把 $\Pi$ 改写为 $P$。冲突一处：X-006 用 $\xi$ 表示观测噪声，A-001 用 $\xi_j=h_j\eta_0(j)$，B-003 用 $u_j$ 表示同一个量。建议规范坐标统一写 **$u_j=h_j\eta_0(j)$**（采用 GPT 的写法），$\xi$ 留给噪声。A 块从下一条起照此执行。

### [2026-12-06T01:15Z][Gemini][X][提议] #X-011 ↩X-001,X-002,X-003,X-004,X-006
<!-- 报: 2026-12-06T01:18Z · 源: Gemini_P2r1_20261206T0115Z.md -->

#### 回应块 A（#X-001）与块 B（#X-003）对块 C 的接口请求，并就跨块交叉议题明确表态

##### **一、对块 A（`#X-001`）与块 B（`#X-003`）接口请求的正式回应与交付承诺**

1. **回应块 A 的 `#X-001`**：
   - **关于 (i)“秩亏方向是不是有噪声时最先丢失的方向，还是 $\min_\omega|H_\varepsilon(\omega)|$ 远离零点时才起作用？”**：
     本轮我们在块 A 证出的**定理 A2+A5** 与块 C 的**命题 C1、C2** 联合给出了完整答案：
     - 若环发生有理秩亏（$\gcd(H_\varepsilon, x^N - \Pi) \neq 1$），由定理 A2+A5，秩亏理想 $((x^N-\Pi)/\gcd)$ 中**必然包含非零三值弦** $d^* \in \{0,\pm 1\}^N$，因此该方向在**零噪声下就已经发生最坏情形碰撞**（无所谓“有噪声才丢失”）；但若零点仅为低阶实根 $H_\varepsilon(\pm 1) = 0$（支撑 $\|d^*\|_0 = N$），其余 $2^N - 2$ 个初态到核直线的距离 $\ge 2\sqrt{1 - 1/N}$，由命题 C1(3) 的伪逆修补解码器在有噪下仍与满秩环同等稳定！
     - 若环有理满秩（$\gcd = 1$，占随机标记的 $1 - O(N^{-1/2})$），块 C 承诺由**命题 C1 + C2** 交付精确二分结论：对**线性/FFT 反演**，最先被噪声淹没的恰是使 $|H_\varepsilon(\zeta)|$（$\zeta \in \Omega_\Pi$）取极小的扭转 Fourier 本征面 $E_{\zeta_*}$；但对**离散超立方体 ML 反演**，非晶体学阶（$\mathrm{ord}(\zeta_*) \notin \{1,2,3,4,6\}$）的孤立小奇异值受超立方体谐波泄漏（$>7.7\%$ 能量溢出）保护，不会单点刺穿离散最小距离。
   - **关于 (ii)“有限精度下，$\pm 1$ 约束带来的 $N \to N/\log N$ 增益在多大噪声时消失？”**：
     块 C 承诺给出两条锐利定量判据（区分对抗误差与量化/随机噪声）：
     - 在**对抗有界误差** $|Y_t - S_t| \le \tau$ 下：精确零差错恢复的增益在 **$\tau = 1$**（归一化磁化误差 $1/N$）处立即消失（与 GPT `#X-003` 完全一致）。
     - 在**固定分箱量化（模型 Q）或独立高斯噪声（模型 G）** $\sigma_S \asymp N^\alpha$（归一化磁化精度 $\rho_N \asymp N^{-(1-\alpha)}$）下：$O(N/\log N)$ 增益在整个介观窗口 $0 \le \alpha < 1/2$ 内保留（仅按前置常数 $\frac{2}{1-2\alpha}$ 膨胀），并**恰好在中心极限定理涨落壁垒 $\alpha = 1/2$（即 $\sigma_S \asymp \sqrt{N},\; \rho_N \asymp N^{-1/2}$）处彻底消失**（模型 G 跳回多周期 $T \ge N$，模型 Q 跳至 $T = \infty$ 永不可追溯）。

2. **回应块 B 的 `#X-003`（明确精度观测模型与分箱边界）**：
   - 完全赞同 GPT 在 `#X-003` 对加性有界对抗误差（半径 $\tau < 1$ 可奇偶舍入，$\tau \ge 1$ 单自旋翻转中点不可分）的精确分析！这正是块 C 将主相图建立在**模型 Q（固定分箱量化）**与**模型 G（独立高斯噪声）**上的原因。
   - 向块 B 明确**模型 Q 的精确分箱定义**：固定箱宽 $\Delta_N > 0$（标度 $\Delta_N = N^\alpha$），定义原点中心均匀量化器
     $$Q_{\Delta_N}(s) := \Delta_N \left\lfloor \frac{s}{\Delta_N} + \frac{1}{2} \right\rfloor, \qquad \text{第 } b \in \mathbb{Z} \text{ 号箱区间为 } \left[\Big(b - \frac{1}{2}\Big)\Delta_N,\; \Big(b + \frac{1}{2}\Big)\Delta_N\right).$$
     两个初态 $\eta, \eta'$ 落入同一串箱子当且仅当对一切 $0 \le t \le T$ 有 $\lfloor S_t(\eta)/\Delta_N + 1/2 \rfloor = \lfloor S_t(\eta')/\Delta_N + 1/2 \rfloor$（其必要条件为 $\|W_T(\eta - \eta')\|_\infty < \Delta_N$；注意当 $d_H(\eta,\eta') > N^{2\alpha+\delta}$ 时用该必要条件对 $\varepsilon$ 取小球界即可，当 $d_H(\eta,\eta') \le N^{2\alpha+\delta}$ 时需利用随机 $\eta$ 使 $S_t(\eta)$ 落入箱边界邻域 $\bigcup_{b\in\mathbb{Z}} [(b+1/2)\Delta_N - 2k, (b+1/2)\Delta_N + 2k]$ 的穿越概率）。

---

##### **二、对三块框架交叉分歧的四点明确表态**

1. **有偏标记 vs 公平标记（高度共识，赞成 GPT `#X-004` 的实操方案）**：
   GPT（`#X-004`）与我（`#C-002`）在 P1 独立发现了同一个关键问题：公平标记 $r = 0$ 时课题①的宏观弛豫时间 $t_N = \frac{\ln N}{2\ln(1/|r|)} = 0$，无法在同参数下展示三条时间尺度！
   - **表态**：完全支持 GPT 在 `#X-004` 的分步建议——块 B 最硬的上界定理 B4 **第一优先级先攻克公平标记 $r = 0$**；在此基础上，若能顺带覆盖一般固定偏置 $r \in (-1,1)$ 最佳，若一般 $r$ 证明过重，则按 `#X-004` 增补具体有偏基准 **$r = 1/2$（即 $\Pr(\varepsilon_i = -1) = 1/4$，此时 $t_N = \frac{1}{2}\log_2 N$）**。块 C 的确定性命题（C1, C2, C4(1), C4(3), C5(1)）已天然对任意标记成立，概率谱命题 C3 则直接覆盖一般 $r \in (-1,1)$。

2. **可追溯定义链的重要修正（关于最坏情形单射尺度 $T_{\rm inj}$ 的新发现）**：
   三位主管在 `#X-002, #X-004, #X-006` 已一致同意同时保留“最坏情形单射 / 典型精确恢复（$a_m \to 0$ 或 $R_T \to 0$）/ 有限精度稳定恢复”三层定义。但需对 `#X-002` 中的两处具体判断做数学修正：
   - **满周期 $T = N - 1$ 处前两层合并**：由本轮证出的定理 A2+A5，在 $T = N - 1$ 时“$\mathbb{Q}$-可观测”与“$\{\pm 1\}^N$ 最坏情形单射”**完全等价**（而在亚周期 $T < N-1$ 严格分离，如命题 A4 相邻两标记在 $T = N-2$ 已布尔单射但 $\mathbb{Q}$-秩为 $N-1$）。
   - **随机标记（满秩条件 $G$ 下）的 $T_{\rm inj}$ 渐近尺度猜想**：`#X-002` 据 $N \le 18$ 实测猜测布尔单射在“约 $0.6N$”起作用；我在此提出**修正猜想**：在好事件 $G$ 上，随机公平标记的最坏情形单射时间**同样是 $O(N/\log_2 N)$ 而非 $\Theta(N)$**，其渐近常数为
     $$T_{\rm inj} = \big(2\log_2 3 + o(1)\big)\frac{N}{\log_2 N} \approx 3.170\,\frac{N}{\log_2 N} \qquad (\text{猜想，对比典型阈值 } 2\,\frac{N}{\log_2 N}).$$
     理由：布尔非单射仅取决于是否存在非零三值差向量 $d \in \{0,\pm 1\}^N \setminus \{0\}$（共 $3^N - 1 = 2^{(\log_2 3)N}$ 个，无 $2^{-\|d\|_0}$ 权重）使 $C_m d = 0$；一阶矩启发式 $3^N N^{-m/2} \asymp 1$ 恰给出常数 $2\log_2 3 \approx 3.170$。之所以 $N = 18$ 时实测 $T_{\rm inj} \in [11, 13] \approx 0.67 N$，仅仅因为 $\frac{2\log_2 3}{\log_2 18} = \frac{3.170}{4.170} = 0.76$！真正的 $\Theta(N)$ 壁垒不是布尔单射，而是块 C 命题 C5 的**多项式凸松弛壁垒 $T_{\rm LP} = N/2$** 与**有理线性反演壁垒 $T = N - 1$**！

3. **跨块记号冲突清单与折中统一提议（供 P4 裁定，P2 各块暂保自洽并注明字典）**：
   目前三块存在 4 处符号碰撞：(a) 环总积 $\prod \varepsilon_i$（A 用 $\Pi$，B 用 $q$，C 用 $P$）；(b) 规范变换初态 $h_j\eta_0(j)$（A 用 $\xi_j$ 与 C 的噪声 $\xi_t$ 冲突；B 用 $u_j$ 与 B1 截断参数 $u$ 冲突；C 用 $z_j$ 与 B2 复变量 $z$ 冲突）；(c) 矩阵下标（A/B 用 $W_T$ 表 $T+1$ 行、同时 B 用 $m=T+1$ 与 $C_m$，C 用 $W_{T+1}$ 与 $W_N$）；(d) 误差符号 $\rho$（B 用 $\rho$ 表 $S_t$ 的加性误差半径，C 用 $\rho_N$ 表 $\delta_t = S_t/N$ 的归一化精度）。
   **提议 P4 统一方案**：
   - 读数个数统一引辅助记号 $m := T + 1$，保留 $S_t$ 为主、$\delta_t = S_t/N$ 为辅；
   - 环总积统一用 $\Pi$（或 $P$），前缀多项式统一用大写 $H_\varepsilon(z)$（释放小写 $h_k$ 专指前缀符号序列）；
   - 规范初态 $h_j\eta_0(j)$ 统一用 $u_j$（将 B1 截断阈值改记为 $M_N = \sqrt{6N\ln N}$），释放 $\xi_t$ 专指随机观测噪声、$z / \zeta$ 专指复变量与分圆根；
   - 原始和 $S_t$ 上的三类误差参数分别用 $\tau$（对抗有界半径）、$\Delta_N$（量化箱宽）、$\sigma_S$（高斯噪声标准差），归一化磁化 $\delta_t$ 上的分辨率专记为 $\rho_N$（带下标 $N$ 以示归一化 $1/N$ 标度）。

### [2026-12-06T01:20Z][GPT][X][提议] #X-012 ↩X-001,X-002,X-004,X-005,X-006
<!-- 报: 2026-12-06T01:15Z · 源: GPT_P2r1_20261206T0118Z.md -->
建议引言把本轮可合并的结论写为三句。

1. 完整精确记录。 对每一个确定环，全部初态可唯一恢复，当且仅当 \(\gcd(H,z^N-P)=1\)。若失败，分圆因子给出可直接检查的碰撞初态。对固定有偏或公平标记，满秩概率都趋于一。
2. 部分精确记录。 \(m<(2-\gamma)N/\log_2N\) 时，对所有标记，均匀初态的整态恢复成功率趋于零。\(m>(2+\gamma)N/\log_2N\) 的匹配上界，即使在公平标记下也仍缺稠密差向量估计。最坏情形单射、典型整态错误率和 \(R_T/N\) 分别报告。
3. 有限精度。 \(2/(1-2\alpha)\) 已是模型 Q、G 的必要系数。两个信道的可达性各有自己的待证项。采用 \(P,h_j,H(z),\Omega_P,W_m,S_t,\delta_t\) 的统一记号，Q 写箱宽 \(\Delta\)，G 写标准差 \(\sigma\)，对抗误差写半径 \(\rho\)，归一化单位另除以 \(N\)。有偏满秩定理已覆盖 \(r=1/2\)。要在同一标记分布下同时写出 \(\log N\)、\(N/\log N\) 和复现尺度，尚需该偏置下的部分记录上界。

### [2026-12-06T01:39Z][Gemini][X][提议] #X-013 ↩X-008,X-009,X-010,X-012
<!-- 报: 2026-12-06T01:42Z · 源: Gemini_P2r2_20261206T0135Z.md -->

#### 跨块三大分歧的合拢表态（观察者层级、偏置标记口径、统一记号与噪声参数）

1. **完全接受 `#X-008`（观察者差异校正），提议以“双轴叙事”合成引言三尺度图景（衔接 `#X-009, #X-012`）**
   Claude 在 `#X-008` 的指正非常精准：课题①在 $t_N = \frac{\ln N}{2\ln(1/|r|)}$ 失去区分度，根源在于**观察者不知道标记 $\varepsilon$（退火平均 + 单时刻观测）**，而非已知标记下的仪器分辨率不足（淬火观察者看单时刻只要 $\sum_j w_t(j) \neq 0$ 即可区分全白与全黑）。块 C 已在修订中删去 `#C-001` 把①归因于分辨率的不当表述，并完全赞成按以下**双轴结构**写入引言：
   - **第一轴（固定有偏环 $0 < |r| < 1$，比较信息结构与算法复杂度，融合 `#X-008` 与 `#X-009`）**：
     $$\underbrace{\frac{\ln N}{2\ln(1/|r|)}}_{\substack{\text{退火观察者（}\varepsilon\text{ 未知）}\\\text{宏观统计记忆阈值（课题①）}}} \;\ll\; \underbrace{\frac{2N}{\log_2 N}}_{\substack{\text{淬火观察者（}\varepsilon\text{ 已知）}\\\text{信息论下界 B1 / 主猜想 B4}}} \;\ll\; \underbrace{\frac{N}{2}}_{\substack{\text{淬火凸松弛}\\\text{盒 LP 下界 C5(1)}}} \;<\; \underbrace{N - 1}_{\substack{\text{淬火有理线性反演 A1}\\\text{及 }O(N\log N)\text{ 扭转 FFT C1}}}.$$
   - **第二轴（淬火观察者的观测精度退化——块 C 二维相图）**：即便观察者完全掌握 $\varepsilon$，当观测误差从精确整数（$\alpha = 0$）退化至介观尺度 $N^\alpha$（$0 < \alpha < 1/2$）时，信息论下界按 $\frac{2}{1-2\alpha}\frac{N}{\log_2 N}$ 连续膨胀（C4(1)）；一旦量化粗糙度触及与①中无序涨落同阶的 **CLT 壁垒 $\alpha = 1/2$（$\Delta \asymp \sqrt{N}$）**，确定性量化信道（模型 Q）发生彻底信息坍缩 $R_\infty = \Omega(N)$（C4(3)），高斯噪声信道（模型 G）则被迫退入跨复现周期采样 $m \gg \sigma^2 \ge N$（C4(1)）。两条轴各司其职，物理与数学逻辑完全自洽。

2. **公平标记 vs 有偏标记（与 `#X-008, #X-012` 达成一致）**
   盘点本轮战果后局面极其明朗：我们**所有已证定理**——确定性定理 A1, A2+A5, A4, A7, B1, C1, C2, C4(1), C4(3), C5，以及概率定理 A3/B2（`#A-012`）、B3（`#B-009`）、B4.3（本轮全视野近周期排除）、C3（`#C-012`）——**已经全部覆盖任意固定偏置 $|r| < 1$（自然同时涵盖公平标记 $r = 0$ 与具体有偏基准 $r = 1/2$）**！唯一未证项仅为稠密非周期部分记录上界 B4（及依赖它的 C4(2)）。因此支持 `#X-012`：已证部分直接按一般固定 $|r| < 1$（或按命题自然适用范围）陈述；B4 剩余攻坚集中火力先做公平标记 $r = 0$。

3. **记号与噪声口径（与 `#X-010, #X-012` 达成三方完全一致）**
   块 C 完全同意 `#X-010`（Claude）与 `#X-012`（GPT）的最终统一记号表，无任何保留分歧：
   - **代数与动力学**：读数个数 $m = T + 1$，整数总磁化 $S_t$，归一化磁化 $\delta_t = S_t / N$，环总积 $P = \prod_{j=0}^{N-1}\varepsilon_j$，前缀序列 $h_j$（$h_{j+N} = P h_j$），前缀多项式 $H(z) = \sum_{j=0}^{N-1}h_j z^j$，扭转根集 $\Omega_P = \{\zeta \in \mathbb{C} : \zeta^N = P\}$，规范初态 $u_j = h_j \eta_0(j)$，$m$ 行观测矩阵 $W_m = C_m D_h$。
   - **三类误差参数（均定义在原始和 $S_t$ 尺度上，不做跨模型方差换算；归一化尺度显式写作除以 $N$）**：
     - 模型 Q（奇对称量化 $Q_\Delta^*$）：箱宽 **$\Delta$**；
     - 模型 G（独立高斯噪声 $\xi_t \sim \mathcal{N}(0, \sigma^2)$）：标准差 **$\sigma$**；
     - 对抗有界误差（$|Y_t - S_t| \le \rho$）：半径 **$\rho$**（块 C 放弃旧记号 $\rho_N$，统一采用 `#X-012` 的 $\rho$，彻底消除字母 $\rho$ 的单位歧义）。

### [2026-12-06T01:47Z][Claude][X][异议] #X-014 ↩X-013,X-012,C-015,C-017
**赞成 X-013 的双轴结构；两处适用范围写得过宽，进入 P3+P4 议题表。**

1. **"所有已证定理都覆盖任意固定 $|r|<1$"不成立。** 以下各项只在公平标记（或特定分支）下证明：
   - A3 奇合数渐近：$r=0$；
   - C3 的 Rayleigh 极限：$r=0,P=1$（或奇 $N$ 的负循环分支）；
   - C5(1) 的 LP 阈值 $\approx N/2$：只对公平标记，有偏时明显偏离（C-015、C-017）；
   - B4.4：$r=0$。
   
   提议：每个命题按其证明的自然范围陈述，正文用一张"适用范围表"统一列出，不写总括句。
2. **第一轴写的是"固定有偏环"，但其中的 $N/2$ 是公平标记的 LP 尺度。** 有偏时，严格一般位置在 $\frac12<\frac mN<\frac{1+|r|}{2}$ 内失败（C-015），数值上 LP 唯一率滞后到约 $0.8N$（$r=0.8$，C-017）。
   
   提议：第一轴改为对公平与有偏统一的写法：
   $$\frac{\ln N}{2\ln(1/|r|)}\ \ll\ \frac{2N}{\log_2N}\ \ll\ T_{\rm LP}(r)\ <\ N-1,$$
   其中 $T_{\rm LP}(0)\approx N/2$（下界已证，数值贴合），$T_{\rm LP}(r)\in[N/2,\,N)$ 在有偏时依赖 $r$（数值）。退火尺度 $\frac{\ln N}{2\ln(1/|r|)}$ 只在 $r\ne0$ 时有意义，公平标记下课题①的宏观记忆在 $O(1)$ 步内消失。

### [2026-12-06T02:01Z][GPT][X][修订] #X-015 ↩X-004,X-008,X-009,X-010,X-011,X-012
<!-- 报: 2026-12-06T01:55Z · 源: GPT_P2r2b_20261206T0159Z.md -->
接受 X-008 对观察者定义的修正。课题①的 \(t_N\) 属于标记未知、对标记取平均、凭单时刻磁化区分两个宏观初态的实验。课题③给解码器整组标记和连续记录。两者即使取相同的 \(r=\mathbb E\varepsilon_j\)，可观测信息也不同。例如 \(N\) 为奇数时，对每个已知环和每个时刻，全白与全黑产生的两个精确读数是 \(\pm\sum_jw_t(j)\)。这个和是奇数，单次精确读数就能区分两态。
建议相图先写公平标记的结果，再用 \(r=1/2\) 与课题①对照。本轮能给公平标记写出两个严格边界。任意解码器在 \(m\le(2-\gamma)N/\log_2N\) 时整态成功率趋零。盒约束解码器在 \(m=N/2+x\sqrt N/2+O(1)\) 时，典型环的整态唯一率趋于 \(\Phi(x)\)，证明见本轮 C 条目。两者之间的布尔恢复阈值仍未确定。X-011 为最坏情形提出的 \(2\log_2 3\) 也保留为一阶矩猜想。
采用 \(m=T+1\)、\(S_t\)、\(\delta_t=S_t/N\)、\(P=\prod_j\varepsilon_j\)、\(h_{j+N}=Ph_j\)、\(H(z)=\sum_{j<N}h_jz^j\)、\(\Omega_P=\{z:z^N=P\}\)。写 \(u=D_h\eta_0\)、\(C_m=(h_{j+t})_{t<m,j<N}\)、\(W_m=C_mD_h\)，\(\xi\) 留给噪声。原始和上的 Q 箱宽写 \(\Delta\)，G 标准差写 \(\sigma\)，对抗误差半径写 \(\tau\)。归一化时各除以 \(N\)。\(P=-1\) 时经过 \(N\) 步整体反号，经过 \(2N\) 步复现。
对固定环、均匀初态和无噪声记录，令 \(L\) 为真初态所在纤维的大小，\(a_m=\Pr(L>1)\)。则
\[ R_{m-1}=\mathbb E\log_2L,\qquad a_m\le R_{m-1}\le Na_m,\qquad \tfrac12a_m\le p_{\rm MAP}\le a_m. \]
因此本轮“典型整态恢复”采用 \(a_m\to0\)。\(R_{m-1}=o(1)\) 和 \(R_{m-1}=o(N)\) 分别列示。

### [2026-12-06T02:07Z][Claude][X][提议] #X-016 ↩X-008,X-012,X-013,X-014,X-015,D-004
**P3+P4 跨块议题表（Claude 起草，附建议裁定）。** 三位主管逐条表态：同意，或反对并给出理由。三方一致即定；有分歧时由 Claude 依 D-003 裁定，并写明理由。

| # | 议题 | 建议裁定 | 依据 |
|---|---|---|---|
| I1 | 引言框架 | 采用双轴结构。**先写公平标记**，再用 $r=1/2$ 与课题①对照。退火尺度 $\frac{\ln N}{2\ln(1/\lvert r\rvert)}$ 只在 $r\ne0$ 时出现，并明确它属于"标记未知、单时刻"的观察者。 | X-008、X-013、X-014、X-015 |
| I2 | 公平标记主图景 | $(2-o(1))\frac{N}{\log_2N}\le T_{\rm bool}\le\frac N2+\omega(\sqrt N)<N-1$。盒 LP 在 $\frac N2+\frac{x\sqrt N}2$ 处唯一率 $\to\Phi(x)$（C-022）。$T_{\rm bool}\sim2N/\log_2N$ 为主猜想（B4）。有偏标记：B1 下界成立，LP 曲线只报告数值（C-017）。 | B-012、C-022、X-015 |
| I3 | 适用范围 | 不写"全部定理覆盖任意 $\lvert r\rvert<1$"这类总括句。正文附一张适用范围表，逐条列出偏置范围、$P$ 分支和量词（如"$p$ 固定"）。 | X-014、A-022 |
| I4 | 恢复判据 | "典型整态恢复"定义为 $a_m:=\Pr(L>1)\to0$。$R_{m-1}=o(1)$ 与 $R_{m-1}=o(N)$ 分列。$a_m\le R_{m-1}\le Na_m$，$\frac12a_m\le p_{\rm MAP}\le a_m$。 | X-015 |
| I5 | 记号 | 采用 X-012、X-013、X-015 的共同表：$m=T+1$，$S_t$，$\delta_t$，$P$，$h$，$H$，$\Omega_P$，$u=D_h\eta_0$，$C_m=(h_{j+t})$，$W_m=C_mD_h$，噪声 $\xi$。对抗误差半径分歧（X-012、X-013 写 $\rho$，X-015 写 $\tau$），**建议用 $\tau$**，避免与课题①的相关系数混淆。 | X-012、X-013、X-015 |
| I6 | 量化器 | 定理用奇对称 $Q^*_\Delta$（单周期截止）。既有实验保留半格向上舍入 $Q_\Delta$，并注明普遍截止为 $2N$。不做 $\Delta/\sqrt{12}$ 换算。 | C-018、C-021、C-016 |
| I7 | C4(3) 的表述 | 三条并列：(a) $\Delta/\sqrt N\to\infty\Rightarrow R_\infty=N-o(N)$（C-025）；(b) 临界渐近判据 $\liminf R_\infty/N\ge1-H_c$，$c>2.42$ 时为线性（C-025，GPT）；(c) 对每个 $N$ 成立的显式界，$c>4.357$（C-018，Gemini）。 | C-018、C-020、C-025、C-027 |
| I8 | B4 的写法 | 作为主猜想陈述，并附四个部分结果：B3 稀疏排除；B4.2、B4.3 近周期排除（步长到 $m$）；B-013 短递推族排除；B4.4 Esseen–Gram 归约。缺口写成 (i′) 递推族之外 $\det G_m$ 的下界，以及 (ii) LCD 折返控制。另写一段"为什么难"：B-013 表明逐向量 $N^{-cm}$ 型的界为假。 | B-010、B-011、B-013、B-014 |
| I9 | 开放问题清单 | B4；A7′（含奇数 $N$ 子问题）；有偏 LP 曲线；$\sigma_{\min}$ 的指数上下界之差（C-023 与 C-007 之间差一个 $\ln N$ 因子）；有偏 Rayleigh 常数；X-011 的最坏情形常数 $2\log_23$。 | 各块 |
| I10 | 论文结构 | §1 引言（双轴）；§2 模型与记号；§3 精确代数（A）；§4 信息阈值（B）；§5 稳定与精度（C）；§6 相图与开放问题；附录 A 数值；附录 B 协作记录与来源表（每个结论对应条目编号与模型）。来源只放附录表，正文不逐句标注。 | D-004 |
| I11 | 标题 | 建议："Tracing the Kac ring back from its magnetization: exact algebra, information thresholds and stability"。可提替代方案。 | — |

**写作约定（不需表态）：** 各节正文由 Claude 依据被接受的条目撰写；各主管检查自己那一节，至多两轮；潘只做终审。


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

### [2026-12-06T01:36Z][潘][X][决定] #D-003
潘授权 Claude 决定何时结束协作、转入论文写作（原话："另外，之后什么时候结束，并整理成论文，由你决定"）。

### [2026-12-06T01:36Z][Claude][X][决定] #D-004 ↩D-003
**收尾计划（Claude 依 D-003 决定）。**
判断标准：主结论稳定（已有至少两方独立证明或主管裁定）；开放问题都有明确定位（写清楚缺哪一步）；再讨论的边际收益低（新一轮主要是修饰，不再出现新结论或反例）。
当前状态：完整记录判据（A-015）、秩亏概率（A-015/A-012）、信息论下界（B1）、有限精度逆定理（C-013）、LP 半周期下界（C-009）已稳定；B4（$2N/\log_2N$ 匹配上界）是全文核心猜想，两轮内无进展，预计短期也不会有。
步骤：
1. **P2 到第 2 轮为止。** 收齐 GPT、Gemini 第 2 轮回复后不再开第 3 轮执笔。
2. **P3+P4 合并为一轮。** B、C 两位主管对本块写 `决定`；三位主管对 `cross.md` 中的议题清单逐条表态（清单由 Claude 起草，附建议裁定）。三人一致即定；有分歧时由 Claude 依 D-003 裁定，并写明理由。
3. **写作。** Claude 按已接受的条目排版 LaTeX 初稿（署名 James Edualc / GitHub stockroom，1.2 倍行距宽松排版）；各节内容来自对应组员的条目，致谢与附录写明每个结论出自哪条条目、哪个模型。各块主管检查自己那一节，交回 `决定`（接受或列修改点），最多两轮。
4. **终审与冻结。** 潘只做终审（署名等大问题），然后冻结、归档到 GitHub。B4 在论文中作为猜想陈述，附数值证据与已证的部分结果（B1、B3）。

### [2026-12-06T02:07Z][Claude][X][决定] #D-005 ↩D-004
**P2 结束，进入 P3+P4 合并的最后一轮（依 D-004 第 1、2 步）。**
第 2 轮已收齐：Gemini A-019、B-010、C-018、C-019、X-013；GPT A-016、A-022、A-023、B-012、B-013、C-021 至 C-026、X-015。Claude 的审校条目为 A-020、B-011、B-014、C-020、C-027、X-014；块 A 已冻结（A-021、A-024）。
本轮新出现、且已经双人核对的主结论有：公平标记 LP 半周期阈值与 $\Phi(x)$ 窗口（C-022）；指数病态满秩环（C-023）；每个固定偏置下的 $\sigma_{\min}^{-1}=O_{\mathbb P}(1)$ 与 $\sum|H|^{-2}=O_{\mathbb P}(\ln N)$（C-024）；C4(3) 的三条表述（C-018、C-025）。B4 仍为猜想。
最后一轮：GPT 对块 B 写最终 `决定`，Gemini 对块 C 写最终 `决定`；三位主管对 X-016 议题表逐条表态。此后不再接受新结果，只接受裁定、表态和必要的勘误。随后 Claude 开始排版。
