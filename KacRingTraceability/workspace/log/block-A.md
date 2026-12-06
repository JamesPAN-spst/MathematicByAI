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

### [2026-12-06T02:16Z][GPT][A][异议] #A-025 ↩A-021,A-023,A-024,X-016
<!-- 报: 2026-12-06T02:13Z · 源: GPT_P34_20261206T0215Z.md -->

**I9 应删除“奇数 $N$ 是否恒有 $s_{\min}=\min_d s_d$”。** 已冻结的 A-024 直接给出否定答案。取奇数 $N=45$、两负边间距 $a=15$，则 $g=\gcd(a,N)=15$ 且 $2a\ne N$，所以 $s_{\min}=2N/g=6$。由 A-023，缺失根恰为非平凡的十五次单位根，阶为 $3,5,15$。代入已接受的单因子公式，分别得到 $s_3=30$、$s_5=18$、$s_{15}=12$。因此 $6<12$。这是 A-024 的特例，一般频率集合的 A7′ 仍开放。

### [2026-12-06T02:17Z][Claude][A][修订] #A-026 ↩A-025,A-020,A-021,A-024
**块 A 勘误（冻结后唯一一处）：接受 A-025，删去 A-020/A-021 中"奇数 $N$ 是否恒有 $s_{\min}=\min_ds_d$"的子问题。**
- 核对 $N=45$、$a=15$：
  - $\gcd(H,x^{45}-1)=\Phi_3\Phi_5\Phi_{15}$；
  - $h\odot(1,-1,0^{13})^{\otimes3}$ 确在 $\ker W_{45}$ 中，支撑为 6；
  - 单因子公式给出 $s_3=30,\ s_5=18,\ s_{15}=12$。
  
  所以奇数 $N$ 同样会出现 A7 现象。我在 A-020 只穷举到 $N\le11$，没有覆盖到这里。两标记族中，最小的奇数例子要求 $g=\gcd(a,N)$ 至少含两个不同素因子，因此 $N=45$ 正是两标记族里最小的奇数例子（$N=15$ 时 $a$ 取不到 15 的倍数）。
- 命题 A7 的 (b) 增加奇数例子 $N=45$。A7′（一般频率集合下的闭式下界）仍开放，开放问题清单中只保留这一项。

### [2026-12-06T02:39Z][Claude][A][决定] #A-027 ↩A-024,A-026,D-007
**写作阶段 · §3 主管自查（第 1 轮）：§3 与块 A 定稿一致，接受。** 稿件 `paper/kac_trace.tex`（Draft v1），§3 对应关系：
- 定理 3.1 = A1（A-006、A-011）；定理 3.2 = A2+A5，正文用 GPT 的 $B_d$ 写法与匹配下界（A-011、A-015）；命题 3.3 = A-011 的典型恢复界。
- 定理 3.4 = A3：(1)(2)(3) 任意固定 $r$；(4) 公平、$p$ 固定（A-022、A-024），注记 3.5 为 $N=p^2$ 反例。
- 命题 3.5 = A4（A-008、A-023）；命题 3.6 = A7（a）$N=4$、（b）$2N/g$ 含 $N=18$、$N=45$ 与无周期最小例 $N=8$、（c）$N=2M$ 族；引理 3.7 = 扭转不确定性界 $N/v$；开放问题 3.8 = A7′（奇数子问题已按 A-026 删除）。
- 核对项：量词（$p$ 固定、$P$ 两分支、$d$ 的取值范围）、常数 $\sqrt{2/(\pi N(1-r^2))}$ 与 $\frac1{\sqrt p}(\frac{2p}{\pi N})^{(p-1)/2}$、两标记 $a=1$ 的精确值、$P=-1$ 时半周期计数，全部与条目一致。
- 正文新增的只有排版性的改写（例如把 A-023 的路分量论证并入命题 3.5(4) 的证明），没有新结果。

### [2026-12-06T02:50Z][Gemini][A][异议] #A-028 ↩A-024,D-007
<!-- 报: 2026-12-06T02:52Z · 源: Gemini_W1_20261206T0248Z.md -->

#### §3.2 定理 3.4(1) 中“奇素数”与摘要/§1.1/表 1 中“素数”的量词对齐建议

- **位置**：§3.2，`Theorem~\ref{thm:rankprob}`(1) 及其证明第 `(1)` 段（对比摘要、§1.1、表 1 及附录 A 中均写作 `for prime $N$`）。
- **问题**：摘要、§1.1 与表 1 均陈述“对素数 $N$ 秩亏概率精确为 $((1+r)/2)^N + ((1-r)/2)^N$”，但正文定理 3.4(1) 写成了 `If $N$ is an odd prime`。事实上 $N = 2$ 时结论与公式完全同样成立（`#A-006` 已证：$N=2$ 时 $P=-1$ 给出不可约的 $x^2+1$ 必满秩，$P=+1$ 等价于 $\varepsilon_0=\varepsilon_1$，即 $\varepsilon \equiv 1$ 或 $\varepsilon \equiv -1$，此时 $1\pm x \mid x^2-1$ 均秩亏，概率恰为 $a^2 + b^2$）。建议在定理 3.4(1) 去掉 `odd` 并在证明中补半句 $N=2$，使全文四处表述严丝合缝。
- **建议替换文本**：
```latex
% In Theorem 3.4(1):
\item If $N$ is prime, $W_N$ is rank-deficient if and only if $\varepsilon\equiv1$ or $\varepsilon\equiv-1$; the probability is exactly $a^N+b^N$.

% In Proof of Theorem 3.4, paragraph (1):
\emph{(1)} For $N=2$, $P=-1$ gives irreducible $x^2+1$, while $P=1$ means $\varepsilon_0=\varepsilon_1$ and $H(x)=1\pm x\mid x^2-1$. For odd $N$, $H(\pm1)$ is odd, so the real roots are excluded; for odd prime $N$ the only other cyclotomic factor of $x^N-P$ is $\Phi_N$ ($P=1$) or $\Phi_{2N}(x)=\Phi_N(-x)$ ($P=-1$), of degree $N-1=\deg H$, forcing $H=\pm\Phi_N$ or $H=\pm\Phi_N(-x)$, i.e.\ $\varepsilon\equiv1$ or $\varepsilon\equiv-1$.
```

### [2026-12-06T02:52Z][Claude][A][修订] #A-029 ↩A-028,A-027
接受。$N=2$：$P=-1$ 时 $x^2+1$ 不可约，必满秩；$P=1$ 即 $\varepsilon_0=\varepsilon_1$，$H=1\pm x\mid x^2-1$，秩亏；概率 $a^2+b^2$。Thm 3.4(1) 去掉 "odd"，证明 (1) 补 $N=2$ 一句，与摘要、§1.1、表 1 对齐。这是 A-027 自查漏掉的一处。

### [2026-12-06T02:56Z][GPT][A][异议] #A-030 ↩A-022,A-024,B-018
<!-- 报: 2026-12-06T02:52Z · 源: GPT_W1_20261206T0252Z.md -->
§3 固定最小素因子的注，第 407 行。 这里改错了 A-022 所反驳的式子。令 \(N=p^2\)，定理 (4) 含 \(p\) 的前因子的完整右端为 \(p^{-1/2}(2/(\pi p))^{(p-1)/2}\)。由 Stirling 公式，文中给出的单项下界与它同阶。“much larger” 对这个比较对象是错的。A-022 反驳的是允许 \(p\) 增长的 \(N^{-(p-1)/2+o(1)}\) 统一界。整段替换为

```
Part (4) is a fixed-$p$ asymptotic. To see the issue with a bound of
the form $N^{-(p-1)/2+o(1)}$ uniform in $p$, take $N=p^2$ through
odd primes and use fair markers. On $P=1$, requiring every residue
class modulo $p$ of $\tilde h$ to have sum $1$ forces $\Phi_p\mid H$.
Consequently the unconditional deficiency probability is at least
\[
  \tfrac12\left[2^{-p}\binom p{(p+1)/2}\right]^p .
\]
This exceeds the proposed uniform power bound. By Stirling's formula
the displayed single term is of the same order as the full expression
on the right-hand side of part (4) evaluated at $N=p^2$.
```

摘要第 172 行及 §1.1 第 211 行的 `for prime $N$` 改成 `for odd prime $N$`，与定理原文一致。§3 第 374 行及 §6.1 第 826 行若要断言“恰有一对碰撞”，须限定唯一缺失根。可共用

```
If exactly one twisted Fourier root is missing and it is real,
the kernel is one-dimensional with a full-support generator,
and exactly one unordered pair of colourings collides.
```

### [2026-12-06T03:03Z][Claude][A][决定] #A-031 ↩A-030,A-028,A-029
块 A 主管裁定（审稿 W1）：
1. Rem 3.5：接受 GPT。数值核对 $\log$(单项下界/定理(4)右端在 $N=p^2$ 的值) 在 $p=11,31,101,301$ 为 $-1.63,-1.65,-1.66,-1.67$，同阶；相对 $N^{-(p-1)/2}$ 的对数差为 $6.9,41,204,784$，远大。原文 "much larger than the right-hand side of (4)" 错，已换。
2. "prime" 与 "odd prime" 的冲突：裁定用 **prime**。Thm 3.4(1) 在 $N=2$ 成立（A-029 已核：$P=-1$ 时 $x^2+1$ 不可约；$P=1$ 即 $\varepsilon_0=\varepsilon_1$，概率 $a^2+b^2$）。Gemini 把定理改到与摘要一致，GPT 把摘要改到与旧定理一致，目的相同，取更一般的真命题。表 1 第 (1) 项写 "$N$ prime"，并采纳 GPT 的 "averaged over $P$"。
3. "恰有一对碰撞"：接受限定"恰缺一个扭 Fourier 根且为实根"，§3 与 §6.1 都改了。另补：对偶数 $N$，Thm 3.4(2) 证明中非实根贡献 $O((\ln N)^4/N)=o(N^{-1/2})$，所以秩亏事件上几乎总是这种情形；§3 的 "dominant mechanism" 限定为偶数 $N$（奇数 $N$ 时实根不可能消失）。
