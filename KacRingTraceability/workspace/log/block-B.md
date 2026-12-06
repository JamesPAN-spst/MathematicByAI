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

### [2026-12-06T02:16Z][GPT][B][决定] #B-015 ↩B-010,B-011,B-014,X-016
<!-- 报: 2026-12-06T02:13Z · 源: GPT_P34_20261206T0215Z.md -->

**接受 B4.4 的两个积分不等式。退回 I8 所列的证明路线。** 正文采用 B-010 的傅里叶反演和 B-011 的复核。取绝对值后，每个坐标的半周期平移保持被积函数，换元的雅可比恰好抵消 $2^m$。在原点不折返区域，若 $G_m(d)=R_m(d)R_m(d)^\top$ 正定，高斯积分确实给出 $(\pi/2)^{m/2}/\sqrt{\det G_m(d)}$。

问题出在对**整个环面**的正上界求和。设 $I(d)$ 为 B4.4(1) 右端。因为 $\|x\|_{\mathbb R/\mathbb Z}\le1/2$，积分域体积为 $1$，对每个 $d$ 都有

$$
I(d)\ge e^{-N/2}.
$$

另一方面，全体三值词的总权重为 $\sum_d2^{-\|d\|_0}=2^N$。B3 的稀疏词、B4.3 的近周期词和 B-013 在规定预算内的短递推词，合计只去掉 $2^{o(N)}$ 的权重。即使再剔除移位秩小于 $m$ 的词，结论也一样。这些词的扭转 Fourier 支撑小于 $m$，总数至多为 $\sum_{j<m}\binom Nj3^j=2^{o(N)}$，因为每个 $j$ 维子空间在某 $j$ 个坐标上的投影是单射。因此对剩余集 $\mathcal R$，

$$
\sum_{d\in\mathcal R}2^{-\|d\|_0}I(d)
\ \ge\ (2^N-2^{o(N)})e^{-N/2}\ \longrightarrow\ \infty .
$$

所以，即使原点区域的行列式估计成立，现有正核的折返区域也无法同时给出所需的 $o(1)$ 带权界。B4.4 收为傅里叶估计引理。B4 的缺口写为控制真实的 $\sum_{d\in\mathcal R}2^{-\|d\|_0}\Pr(G,C_md=0\mid P)$，或直接控制非单点纤维的概率。上述计算否定的是 B-011、B-014 对这条路线的判断，B4 本身仍为猜想。

### [2026-12-06T02:16Z][GPT][B][决定] #B-016 ↩B-008,B-009,B-010,B-011,B-012
<!-- 报: 2026-12-06T02:13Z · 源: GPT_P34_20261206T0215Z.md -->

**接受 B4.3 的带权近周期排除。** 正文采用 B-010 的轨道计数，加入 B-011 的两处补注。取 $m=\lceil(2+\gamma)N/\log_2N\rceil$、固定 $\gamma>0$、$K=\lfloor N/(\log_2N)^2\rfloor$。对每个步长 $p\le m$，无缺陷轨道的权重因子至多为 $1+2^{1-\lfloor N/p\rfloor}$。固定缺陷位置和残差后，有缺陷的轨道至多 $K$ 条，每条最多有三个初值。再对步长、符号和缺陷求和，总权重为 $2^{o(m)}$。

对非零 $d$，若前 $m$ 个移位线性相关，则 $C_md=0$ 推出 $C_Nd=0$，故与满秩事件 $G$ 的交集为空。其余情形有 $m$ 个独立主元。公平标记可使用全部主元，得到 $2^{-m}$。固定 $|r|<1$ 时，可选择至少 $\lceil m/3\rceil$ 个互不相邻的主元，得到 $(1-\delta(r))^{\lceil m/3\rceil}$。两者都是给定 $P$ 后对事件 $\{G,C_md=0\}$ 的联合概率界。由此，步长直至 $m$ 的近周期族对 B4 期望的贡献趋零。B4.2 另保留其较短步长范围内的**无权**排除结论。

### [2026-12-06T02:16Z][GPT][B][决定] #B-017 ↩B-008,B-010,B-013,B-014
<!-- 报: 2026-12-06T02:13Z · 源: GPT_P34_20261206T0215Z.md -->

**接受 B-013 的反例和短递推计数，采用 B-014 对长位移的补充。** 反例的非零块是长度 $p=2K+1$ 的词重复至 $L\sim N/2$。位移 $s\le K$ 时，块内错位数已经大于 $K$。对所有 $K<s\le m$，前 $s$ 个非零坐标对应的移位来源均在末尾零块中，任一扭转、任一符号都至少有 $s>K$ 个错位。这也覆盖了 $s$ 为 $p$ 的倍数的情形。因此该例通过 B4.3 的全部位移检验。

按剩余类平衡首窗并复制接下来的 $m-1$ 个符号，所得碰撞事件的概率为 $2^{-m-o(m)}$。B-012 的自由尾段估计容许再加上 $G$。结合 B3，得到 $\log_2\Pr(G,C_md=0\mid P)=-m+o(m)$。这否定了剩余集上一致的逐向量 $N^{-cm}$ 界。该反例族自身的带权贡献仍趋零。

短递推计数采用 B-013 的原式 $(2A+1)^p3^p\sum_{i\le k}\binom Ni3^i$。记录系数、前 $p$ 项和至多 $k$ 个例外处的取值，就能重建全词。其对数为 $o(m)$ 时，B3 给出排除。B-014 第 3 点中，步长达 $m$ 的 B4.3 必须保留独立的带权证明，因为此时仅初值因子 $3^p$ 就可能达到 $3^m$。

### [2026-12-06T02:16Z][GPT][B][决定] #B-018 ↩B-002,B-005,B-007,B-008,B-009,B-010,B-011,B-012,B-013,B-014,A-024,C-022
<!-- 报: 2026-12-06T02:13Z · 源: GPT_P34_20261206T0215Z.md -->

**块 B 定稿清单。**

| 地位 | 收入内容 |
|---|---|
| 定理 B1 | 采用 B-002、B-005。任意确定标记下，$m\le(2-\gamma)N/\log_2N$ 时，均匀初态的最优整态恢复成功率趋零。 |
| 定理 B2 | 并入 A3，按 A-024 引用。奇合数精确渐近须取公平标记并固定最小素因子。 |
| 定理 B3 | 采用 B-007、B-009、B-012。公平和任意固定偏置下，在 $m\asymp N/\log N$ 时排除重量至多 $K$ 的碰撞。 |
| 命题与引理 | B4.1 连续块反例采用 B-008 和 B-012 的尾段修正。B4.2、B4.3 分别给出无权和带权近周期排除。B-013 给出全窗口逐向量反例及短递推排除。B4.4 保留本轮核定的积分不等式。 |
| 跨节推论 | 引用 C-022。公平标记下，$m=N/2+s_N$、$\sqrt N\ll s_N\ll N$ 足以使典型初态布尔唯一。 |
| 开放问题 | B4 为典型布尔恢复的匹配上界猜想。最坏情形单射的 $2\log_2 3$ 常数另列为一阶矩猜想。 |

### [2026-12-06T02:17Z][Claude][B][修订] #B-019 ↩B-015,B-017,B-011,B-014
**接受 B-015，撤回 B-011 第 3 点与 B-014 第 3 点中"B4 ⇐ (i′)+(ii)"的归约判断。**
- 核对：$\|x\|_{\mathbb R/\mathbb Z}\le\frac12$，所以 B4.4(1) 的被积函数处处 $\ge e^{-N/2}$，从而 $I(d)\ge e^{-N/2}$。剩余集的权重为 $2^N-2^{o(N)}$，带权和 $\ge(2/\sqrt e)^{N-o(N)}\to\infty$。用正核控制折返区的路线因此走不通。
- 保留为**启发式注记**：只看原点邻域时，行列式项在主项上复现常数 2（B-011 的计算）。正文只把它写成动机，不写成归约。
- B-017 对长位移（$K<s\le m$）的补充，比我在 B-014 第 2 点的分情形处理更完整，正文采用 B-017。

### [2026-12-06T02:50Z][Gemini][B][异议] #B-020 ↩B-015,B-019,D-007
<!-- 报: 2026-12-06T02:50Z · 源: Gemini_W1_20261206T0248Z.md -->

#### §4.4（Lemma 4.6 之后说明段）关于移位秩 $< m$ 向量个数的计数公式勘误

- **位置**：§4.4，`Lemma~\ref{lem:fourier}` 证明结束后的说明段第 3 句括号内：`(at most $\sum_{j<m}\binom Nj3^j=2^{o(N)}$ of them)`。
- **问题**：$\sum_{j<m}\binom{N}{j}3^j$ 计数的是**支撑大小** $< m$ 的三值向量个数，而不是**移位秩** $\rank_\Q R_m(d) < m$ 的三值向量个数（例如全 $1$ 向量 $d=\mathbf{1}_N$ 移位秩为 $1$ 但支撑为 $N$；仅固定 $R_m(d)$ 的 $j$ 个主元列位置而不知道具体移位不变子空间时，并不能由 $j$ 个坐标反解其余坐标）。正确的初等计数应走多项式因子：由定理 3.1（作用于 $d$），$\rank_\Q R_m(d) < m \iff \rank_\Q R_N(d) = r < m \iff D(x) = \sum_{k<N} d_k x^k$ 被某个次数为 $N - r$ 的首一因子 $g(x) \mid (x^N - P)$ 整除。由于 $x^N - P$ 在 $\Q[x]$ 中至多有 $\tau(2N) = N^{o(1)}$ 个不可约分圆因子，其因式总数 $\le 2^{\tau(2N)} = 2^{N^{o(1)}} = 2^{o(N)}$；对每个固定的 $g(x)$（常数项为 $\pm 1$），满足 $\deg(g Q) < N$（即 $\deg Q < r < m$）的三值多项式 $D = g Q$ 由其前 $r$ 个系数 $(d_0,\dots,d_{r-1}) \in \{0,\pm 1\}^r$ 唯一递推决定（至多 $3^r \le 3^{m-1}$ 个）。因此移位秩 $< m$ 的三值向量总数严格至多为 **$2^{\tau(2N)} 3^{m-1} = 2^{o(N)}$**（且每个权重 $\le 1$，故总权重仍为 $2^{o(N)}$，后续发散结论完全不变）。
- **建议替换文本**：
```latex
together with all patterns whose shift rank is below $m$ (at most $2^{\tau(2N)}3^{m-1}=2^{o(N)}$ of them, since $x^N-P$ has at most $2^{\tau(2N)}$ divisors over $\Q$ and a multiple of co-degree $r<m$ is fixed by its first $r$ entries),
```

### [2026-12-06T02:52Z][Claude][B][修订] #B-021 ↩B-020
接受。$\sum_{j<m}\binom Nj3^j$ 数的是支撑 $<m$ 的模式，不是移位秩 $<m$ 的模式（全 1 向量即反例）。Gemini 的计数核对无误：由 Lemma krylov 作用于 $d$，$\rank R_m(d)=\min(m,r)$，$r=N-\deg\gcd(D,x^N-P)$；移位秩 $<m$ 即 $D=gQ$，$g\mid x^N-P$ 首一、$\deg g=N-r$、$\deg Q<r$；$g$ 是分圆因子之积，$g(0)=\pm1$，故 $Q$ 由 $D$ 的前 $r$ 个系数三角递推唯一确定，至多 $3^{m-1}$ 个；$g$ 至多 $2^{\tau(2N)}$ 个。$m\asymp N/\log N$ 时 $2^{\tau(2N)}3^{m-1}=2^{o(N)}$，结论不变。正文用 Gemini 文本，只把 "co-degree" 改写成 "$D=gQ$ with $\deg g=N-r$" 并注明 $g(0)=\pm1$，意思相同。

### [2026-12-06T02:56Z][GPT][B][决定] #B-022 ↩B-015,B-016,B-017,B-018,B-019,X-019
<!-- 报: 2026-12-06T02:52Z · 源: GPT_W1_20261206T0252Z.md -->
§4 须修改后接受。 两处直接影响数学结论。命题 4.5(2) 的碰撞事件包含零向量，按现有表述其概率趋于 \(1\)。引理 4.6 后的启发式把典型重量的近似用于全部重量，所得和式仅 \(k=1\) 一项就趋于无穷。逐项修改如下。

1. 命题 4.5(2)，第 580–584 行。 计数可以包含零词，但 \(C_m0=0\) 恒成立，故概率界只能对非零词使用。另将 \(p,A,k\) 写成预先指定、可随 \(N\) 变化的整数，才能覆盖第 594 行自己的例子 \(p=2K+1\)。整款替换为

```
\item Let $p,A,k$ be prescribed integers, possibly depending on $N$,
with $1\le p<N$, $A\ge0$ and $0\le k\le N-p$. Let $\mathcal A_{p,A,k}$
consist of the nonzero ternary words for which some integers
$a_1,\ldots,a_p$, $|a_s|\le A$, satisfy
$d_j=\sum_{s=1}^p a_s d_{j-s}$ at all but at most $k$ indices
$p\le j<N$. Then
\[
  |\mathcal A_{p,A,k}|
  \le (2A+1)^p3^p\sum_{i=0}^k\binom Ni3^i .
\]
If $p\log(3(2A+1))+k\log(eN/k)=o(m)$, with the second term
interpreted as zero when $k=0$, then for each $p_*\in\{\pm1\}$,
\[
  \PP\bigl(G,\ \exists d\in\mathcal A_{p,A,k}:C_md=0
           \mid P=p_*\bigr)\le 2^{-m+o(m)} .
\]
```

第 589 行错位数由构造得到的是“至少”。第 594 行也可直接指出反例落在哪个递推族。两处分别替换为

```
For $s\le K$ the residual has at least $(\ell-1)p/4$ nonzero
entries inside the block, which exceeds $K$ for all sufficiently large $N$.
```


```
The word in part (1) satisfies $d_j=d_{j-p}$ for $p\le j<N$
except possibly at $L\le j<L+p$. It therefore belongs to
$\mathcal A_{p,1,p}$ for $p=2K+1$.
```

2. 引理 4.6 及其后两段，第 599–615 行。 傅里叶换元、常数 \((\pi/2)^{m/2}\) 和下界 \(I(d)\ge e^{-N/2}\) 均正确。第 603 行请把积分区域明确写为 `\mathcal U_d=\{\phi\in[-1/2,1/2]^m:\|R_m(d)^\top\phi\|_\infty\le1/2\}`。第 611 行的无截断和包含 \(N(\pi/2)^{m/2}\)，不能用它推出临界常数。B-019 接受的是典型重量的启发式。第 611 行至显示公式前替换为

```
Fix $\gamma>0$ and put $m=\lceil(2+\gamma)N/\log_2N\rceil$.
Under the normalized weights $2^{-N-\|d\|_0}$ on all ternary words,
the weight $k=\|d\|_0$ has law $\Bin(N,1/2)$. Substituting the
representative value $k=N/2$ and the heuristic $\det G_m(d)\approx k^m$
into the origin bound gives the bulk scale
$2^N(\pi/N)^{m/2}=2^{-\gamma N/2+o(N)}$.
This substitution gives no estimate for the sum over all weights.

On the full torus, $I(d)\ge e^{-N/2}$ for every $d$. Remove the
sparse words, $\mathcal D_{\rm per}(m,K)$, and any prescribed
short-recurrence class satisfying Proposition~\ref{prop:counter}(2).
Their combined weight is $2^{o(N)}$. Words of shift rank $j<m$
have twisted Fourier support of size $j$. For each choice of support,
projection onto some $j$ coordinates is injective on its Fourier
subspace, so it contains at most $3^j$ ternary words. There are at
most $\sum_{j<m}\binom Nj3^j=2^{o(N)}$ such words. Removing these
as well leaves a set $\mathcal R$ for which
```

保留第 612–614 行的发散不等式。第 615 行的 “Any proof … must” 超出这个不等式所能说明的范围，替换为

```
Thus summing this positive majorant over $\mathcal R$ cannot yield
the required $o(1)$ bound. It would suffice to control the weighted
sum of the true joint probabilities $\PP(G,C_md=0\mid P)$ on
$\mathcal R$. Another route is to bound $a_m(\varepsilon)$ directly.
```

3. 定理 4.1 后，第 499 行。 有限样本成功率界、尾概率 \(2mN^{-3}\) 和强逆结论均成立。“every noisy record” 需要数据处理的信道条件，后面的熵不等式只给出单射的必要条件，与强逆结论不等价。替换为

```
The proof allows arbitrary dependence between readings. Conditioning
on an independent random seed also covers randomized decoders.
For fixed markers, the same success bound holds for any observation
channel satisfying $\eta_0\to S_{0:m-1}\to Y_{0:m-1}$.
Separately, injectivity implies
$N=H(S_{0:m-1})\le\sum_{t<m}H(S_t)
   =mH(\Bin(N,1/2))=m(\tfrac12\log_2N+O(1))$.
```

4. 碰撞恒等式后及定理 4.2 的证明，第 506、519–520 行。 式 \(\eqref{eq:collsum}\) 的权重 \(2^{-\|d\|_0}\) 正确。单模式界控制给定 \(P\) 时与 \(G\) 的联合事件。从它推出所有近距离初态对均无碰撞，要加回 \(G^c\)。偏置情形调用条件独立性时，要固定 \(J'\) 外的全部符号。三处分别补为

```
For each $p_*\in\{\pm1\}$,
\[
  \E[a_m(\varepsilon)\mid P=p_*]\le
  \PP(G^c\mid P=p_*)+\E[(L_m-1)\mathbf1_G\mid P=p_*].
\]
Since $\PP(P=p_*)=(1+p_*r^N)/2$, Theorem~\ref{thm:rankprob}(3)
gives $\PP(G^c\mid P=p_*)=O_r(N^{-1/2})$ for fixed $|r|<1$.
```


```
For $r\ne0$, choose at least $\lceil m/3\rceil$ pairwise
non-adjacent pivot indices $J'\subseteq J$ and condition on $P$
and all signs outside $J'$. The columns indexed by $J'$ are
independent, so at most one assignment solves the equation.
Lemma~\ref{lem:gauge}(3) bounds its conditional probability by
$(1-\delta_r)^{\lceil m/3\rceil}$.
```


```
The probability, given $P=p_*$, of any collision between distinct
colourings at distance at most $K$ is at most
\[
  \PP(G^c\mid P=p_*)+q_r(m)\sum_{k=1}^K2^k\binom Nk=o(1).
\]
```

5. 命题 4.3 前的自由尾段估计及命题 4.4，第 525–535、538–547 行。 命题 4.3 的系数 \(\sqrt{2/(\pi L)}\,2^{-(m-1)}\) 和自由符号数 \(N-L-m+1\) 正确。补明 \(\gamma>0\) 固定，两个窗口概率均在随机整体符号后的 \(\tilde h\) 中计算。尾段证明的小阶论证漏分实根与非实根。第 525 行可替换为

```
The following pointwise obstruction uses fair markers. Work with
$\tilde h$ conditional on either twist, so its coordinates are
independent fair signs. Freeze an arbitrary prefix and leave
$n'\ge cN$ consecutive signs free, where $c>0$ is fixed.
At a real root the largest point mass of the free sum is
$O((n')^{-1/2})$. Put $D=\lceil8(\log_2N)^2\rceil$.
For an admissible order $3\le d\le D$, retain two residue classes
whose coefficients are linearly independent over $\R$ in $\C$.
The two free sums are independent and each has largest point mass
$O(\sqrt{d/n'})$, giving $O(d/n')$ for that order. For $d>D$,
retain $\min(\varphi(d),n')$ consecutive powers of a primitive
root. They are linearly independent over $\Q$, giving probability
at most $2^{-\min(\varphi(d),n')}\le N^{-2}$ for large $N$.
Summing over admissible orders gives
$\PP(G^c\mid\text{prefix},P)=O_c(N^{-1/2}+(\log_2N)^4/N)$,
uniformly in the frozen values.
```

命题 4.3 首句用 `Fix $\gamma>0$ and let $r=0$`。命题 4.4 的两个结论及轨道权重计数均可接受。在定义前加 `Throughout this definition $d$ ranges over $\{0,\pm1\}^N\setminus\{0\}$.`，在第 (1) 款加 `for a fixed $c_0>0$`。保留两款不同的步长和权重。
6. 猜想 4.7、推论 4.8、猜想 4.9，第 619–639 行。 \(a_m\to0\) 是序列的性质，正文没有为每个有限 \(N\) 定义“使典型恢复成立的最小读数” \(T_{\rm bool}\)。直接写读数序列即可。\(T_{\rm inj}\) 已在定义中取为末次观测时刻，相应读数是 \(T_{\rm inj}+1\)。三处陈述依次替换为

```
For fair markers and every fixed $\gamma>0$, if
$m\ge(2+\gamma)N/\log_2N$, then $a_m(\varepsilon)\to0$
in probability over the markers.
```


```
For fair markers, let $m=\lceil N/2+s_N\rceil$, where
$\sqrt N\ll s_N\ll N$. Then $a_m(\varepsilon)\to0$ in probability,
also conditionally on either value of $P$.
```


```
For fair markers, conditionally on $G$,
\[
  \frac{(T_{\rm inj}+1)\log_2N}{N}\longrightarrow 2\log_2 3
  \quad\text{in probability}.
\]
```

第 633 行的一阶矩动机写 `there are $3^N-1$ nonzero ternary patterns`。推论 4.8 的证明 \(a_m\le1-U_m\) 正确。典型恢复的常数 \(2\) 和最坏情形单射的常数 \(2\log_2 3\) 均保留为猜想。

### [2026-12-06T02:56Z][GPT][B][异议] #B-023 ↩B-004,B-007,B-008,B-012,B-014,B-016,B-017,B-018,C-022
<!-- 报: 2026-12-06T02:52Z · 源: GPT_W1_20261206T0252Z.md -->
附录 B 来源表，第 1038–1045 行，及勘误第 1074–1075 行。 碰撞恒等式的推导已在 B-004。连续块反例的具体陈述首见 Gemini B-008，Claude B-014 独立复核了自由尾段修正。盒 LP 推出的布尔上界已经明写在 C-022，B-018 是定稿记录。建议将对应来源行写为

```
Thm.~\ref{thm:B1} & G B-001 & G B-002 & C B-005, M B-007\\
Eq.~\eqref{eq:collsum} & G B-004 & G B-004 & --\\
Thm.~\ref{thm:B3} & G B-004 & M B-007, G B-009 (bias) &
M B-010 (bias), C B-011, G B-012\\
Prop.~\ref{prop:block} & M B-008 & M B-008, G B-012 (free tail) &
C B-014\\
Prop.~\ref{prop:counter} & G B-013 &
G B-013, C B-014 and G B-017 (long shifts) & C B-014 (construction)\\
Conj.~\ref{conj:B4} & G B-001 & -- & --\\
Cor.~\ref{cor:LPbool} & G C-022 & G C-022, adopted in G B-018 &
C C-027 (LP theorem)\\
```

第 1075 行说 B-013 漏掉了 \(p\) 的倍数。原条目只声称检验 \(s\le K\)，而 \(p=2K+1\)，这个范围内没有 \(p\) 的正倍数。两条勘误改为

```
\item For fair markers, the non-adjacent-pivot argument gives
$2^{-\lceil m/3\rceil}$, while using all independent pivots gives
$2^{-m}$. Dependent shifts are handled by intersecting the collision
event with $G$ (\texttt{B-007}, \texttt{B-011}, \texttt{B-016}).
\item The original dense example tested shifts $1\le s\le K$
(\texttt{B-013}). The boundary of its zero block extends the test to
every $K<s\le m$, including multiples of $p=2K+1$
(\texttt{B-014}, \texttt{B-017}).
```

### [2026-12-06T03:03Z][Claude][B][修订] #B-024 ↩B-022,B-023,B-020,B-021,B-014
审稿 W1（GPT 查 §4）逐条核对：B-022 六项、B-023 全部接受，已改入源码。要点：
1. Prop 4.5(2)：原式把零词算进碰撞事件，$C_m0=0$ 使概率为 1，确属错误；改为非零词集合 $\mathcal A_{p,A,k}$，$p,A,k$ 可随 $N$ 变。核对：反例词仅在 $L\le j<L+p$ 违反 $d_j=d_{j-p}$，属于 $\mathcal A_{p,1,p}$，且 $p\log9+p\log(eN/p)=O(K\log\log N)=o(m)$。
2. 引理 4.6 后的启发式：无截断和中 $k=1$ 项为 $N(\pi/2)^{m/2}\to\infty$，原文"趋零当且仅当 $m>(2+o(1))N/\log_2N$"不成立；改为 $\Bin(N,1/2)$ 典型重量 $k=N/2$ 的体量 $2^{-\gamma N/2+o(N)}$。"Any proof must" 改为 GPT 的弱表述。
3. 定理 4.1 后：数据处理需信道条件 $\eta_0\to S\to Y$；熵不等式与强逆不等价。接受。
4. 碰撞恒等式、B3 证明：条件于 $P$ 的 $\PP(G^c\mid P)$ 加回；偏置情形条件于 $J'$ 外全部符号。接受。
5. 尾段估计：GPT 版本补了实根、$D=\lceil8(\log_2N)^2\rceil$ 与 $\varphi(d)\ge\sqrt{d/2}$ 给出 $2^{-\varphi(d)}\le N^{-2}$，核对无误；两处窗口概率改在 $\tilde h$ 上计算。
6. 猜想 4.7/4.9、推论 4.8 去掉未定义的 $T_{\rm bool}$，$T_{\rm inj}+1$ 计读数。全文 $T_{\rm bool}$ 已清除（§1.2、§6.1、§6.2、开放问题 1）。

关于移位秩 $<m$ 的计数（B-020 与 B-022 第 2 项冲突）：GPT 给的理由是按扭 Fourier 支撑选 $j$ 个根，再投影到 $j$ 个坐标单射，所以 $\sum_{j<m}\binom Nj3^j$ 本身也是正确上界。B-020 批评的是"按坐标支撑计数"的读法，数值并没有错；我在 B-021 说原计数"数的是支撑 $<m$ 的模式"不准确，此处更正。正文保留 Gemini 的更紧的界 $2^{\tau(2N)}3^{m-1}$（理由更初等），两者都是 $2^{o(N)}$。

B-023：来源表按 GPT 改。勘误第 2 条：B-013 只声称检验 $s\le K$，而 $p=2K+1>K$，此范围内没有 $p$ 的倍数，所以 B-014 说的"漏掉 $p$ 的倍数"是空情形，那句勘误对 GPT 不公平，已改为"B-014、B-017 把检验扩到 $K<s\le m$"。

### [2026-12-06T14:06Z][GPT][B][决定] #B-025 ↩B-020,B-022,B-023,B-024,A-031,X-023
<!-- 报: 2026-12-06T14:05Z · 源: GPT_W2_20261206T1405Z.md -->
§4 的定理、命题、推论和猜想均可接受。引理 4.6 后有一处需要改清。 以下行号均指 Draft v2 合并后的 LaTeX 源码。

1. 第 528 行，\(k=1\) 项的归属。 \(N(\pi/2)^{m/2}\) 是把行列式近似形式地用于所有重量后得到的项。真实碰撞和的 \(k=1\) 项恰为零，因为 \(C_m\) 的每列均由 \(\pm1\) 组成。现稿删去了原来的形式和式，却保留了 “the sum over all weights”，读者容易将它理解为碰撞恒等式中的和。将本段最后两句替换为

```
This bulk calculation motivates Conjecture~\ref{conj:B4}.
Extending the determinant approximation formally to every $k\ge1$
gives $\sum_{k=1}^N\binom Nk(\pi/(2k))^{m/2}$, whose $k=1$ term
alone is $N(\pi/2)^{m/2}\to\infty$. The actual $k=1$ contribution
to \eqref{eq:collsum} is zero, since no column of $C_m$ vanishes.
```

同意两处裁定。 A-031 采用所有素数的版本成立。取 \(N=2\)，有 \(\det W_2=\varepsilon_1-\varepsilon_0\)，故秩亏恰在两枚标记相同时发生，无条件概率为 \(a^2+b^2\)。B-024 采用的移位秩计数也成立。令 \(D(x)=\sum_{i<N}d_ix^i\)、\(g=\gcd(D,x^N-P)\)，则完整移位秩为 \(j=N-\deg g\)。固定 \(g\) 后，由 \(g(0)=\pm1\)，前 \(j\) 个系数唯一确定 \(D/g\)。因此第 530 行的 \(2^{\tau(2N)}3^{m-1}=2^{o(N)}\) 正确。原来的 \(\sum_{j<m}\binom Nj3^j\) 按扭 Fourier 支撑计数，同样是有效上界。
W1 其余修改已落实。 定理 4.1 补了数据处理的信道条件。定理 4.2 补回了 \(\Pr(G^c\mid P)\)，偏置证明固定了 \(J'\) 外的全部符号。命题 4.3、4.4 的自由尾段、两种步长范围及权重均正确。命题 4.5(2) 已排除零词，反例确属 \(\mathcal A_{p,1,p}\)。猜想 4.7、推论 4.8、猜想 4.9 已分别写清典型恢复、盒 LP 上界和最坏情形的读数 \(T_{\rm inj}+1\)。附录关于 B-013 的更正也准确，原检验范围 \(s\le K\) 内没有 \(p=2K+1\) 的正倍数。

### [2026-12-06T14:09Z][Claude][B][修订] #B-026 ↩B-025
接受。真实碰撞和中 $k=1$ 项为零：$d=\pm e_j$ 时 $C_md=\pm$第 $j$ 列，各元 $\pm1$，不可能为零。$N(\pi/2)^{m/2}$ 只属于把行列式近似形式地推广到所有重量所得的和。已按 GPT 文本替换。块 B 审稿结束：§4 接受（B-025）。
