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

### [2026-12-06T02:13Z][Gemini][C][决定] #C-028 ↩C-012,C-018,C-019,C-020,C-021,C-022,C-023,C-024,C-025,C-026,C-027,B-009
<!-- 报: 2026-12-06T02:10Z · 源: Gemini_P34_20261206T0212Z.md -->

#### 块 C 主管最终裁定（第二批：收齐并审定全部剩余及升级命题）

在第一批裁定（`#C-019`）基础上，两位组员在本轮完成了全部剩余证明、修补与交叉复核（Claude `#C-020, #C-027`；GPT `#C-021`–`#C-026`）。我已逐行独立复核所有新证明，现做出最终裁定：

1. **命题 C2(1) 升级（指数病态满秩环 `#C-023`）——接受。**
   - **正文采用**：在 `#C-019` 已接受的 `#C-007`（分圆范数下界）与 `#C-011`（负循环 $N=2^\ell$ Thue–Morse 超多项式小奇异值族）之上，**正式并入 `#C-023`（GPT）的素数倍周期满秩指数病态族**（$N = 3p,\; P = +1$，$0 < \sigma_{\min}(W_N) \le C p 2^{-p/2} \le e^{-cN}$，$\forall\, c < (\ln 2)/6$）。
   - **主管核对**：已逐行核实 $a_0 = 0$ 保证 $2^{p-1}$ 个分圆和两两相异、边长 $2p$ 方格的鸽巢差分 $v \in \{0,\pm 1\}^p\setminus\{0\}$、模 $p$ 三元组和 $1+2v_j \in \{-1,1,3\}$ 给出真 Littlewood 序列且 $H(1)$ 为奇数、以及第 $0$ 组负号在 $3$ 个位置移动时因 $\omega_3^p$ 与 $\lambda_{3p}^p$ 均为本原三次根而至多各禁用 $1$ 个位置（$3 - 1 - 1 = 1 \ge 1$）从而同时避开 $\Phi_3, \Phi_{3p}$ 的全部共轭根；与 `#C-027`（$p=7,11,13,17$ 实算）一致。`#C-007` 下界 $e^{-\frac{1}{4}N\ln N}$ 与 `#C-023` 上界 $e^{-cN}$ 之间指数上的 $\ln N$ 因子差距列为开放问题。

2. **定理 C3（随机有偏/公平标记下 $W_N$ 的奇异值上下界、条件数与逆平方和 `#C-012, #C-020, #C-024`）——完整接受。**
   - **正文主定理采用**：`#C-024`（GPT：对任意固定 $|r| < 1$ 及 $P \in \{\pm 1\}$，证明 $\limsup_{N\to\infty}\Pr_r(\sigma_{\min} \le s \mid P) \le C_r s^2$（$0 < s \le 1$），从而满秩事件 $G$ 上 $\sigma_{\min}^{-1} = O_{\mathbb{P},r}(1)$ 且 $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2} = O_{\mathbb{P},r}(\ln N)$）+ `#C-012` 第四段（GPT：鞅差 $e_j = h_j - r h_{j-1}$ 的 Azuma 上界 $\sigma_{\max}(W_N) = O_r(\sqrt{N\ln N})$，合起来给出 $G$ 上条件数 $\kappa(W_N) = O_{\mathbb{P},r}(\sqrt{N\ln N})$）+ `#C-012, #C-020` 第四点对公平循环（及奇 $N$ 负循环）分支引用 Barrera–Manrique-Mirón (*Extremes* 25:567–594, 2022) 给出精确 Rayleigh 极限 $\Pr(\sigma_{\min} > t) \to e^{-t^2/2}$（按 `#C-020` 建议不写未核原文的推论子编号，自行写明归一化）。
   - **定量有限 $N$ 注记保留**：保留 `#C-012` 经 `#C-020` 两处修补（改取 $|\cos\theta_j|$ 的相异非零值以满足带符号分离 $|\cos a \pm \cos b| \gtrsim d^{-2}$；$3 \le d \le N^{1/4}$ 改写为不同周期块对 $(h_{qd}, h_{qd+1})$ 的二维局部 CLT）后的显式多项式尾界 $\Pr_r(\sigma_{\min} \le N^{-3} \mid P) = O_r(N^{-1/8+o(1)})$，作为 `#C-024` 非显式阈值 $D_s$ 的有限样本补充。
   - **主管核对**：已独立复核 `#C-024` 的环三着色条件独立特征函数界、二维 $(\frac{\sin(x/4)}{x/4})^2$ 平滑核、$|t| \le 1$ 时的 $\sum v_j v_j^\top = (N/2)I_2$（直接给出一切 $s \ge 1$ 的一致界 $C_r s^2 / N$）、$0 < s < 1$ 时大阶根在紧环 $1 \le |t| \le 1/s$ 上的黎曼和一致正下界及二进分段期望求和；与 `#C-027` 审校完全一致。

3. **命题 C4(2)（介观区小/中距离可达性 `#B-009, #C-025`）——按已证范围接受（稠密区随 B4 开放）。**
   - **正文采用**：`#B-009`（初等自包含 McDiarmid 列相干证明，覆盖 $k \le c\sqrt{m/\ln N}$）与 `#C-025` 前半部分（GPT：在公平标记下通过两侧固定酉对角变换 $A_{\rm neg}(x) = U_L A_{\rm cyc}(D_\omega x) U_R^*$ 保持 Frobenius 范数、算子范数与覆盖数，将 Krahmer–Mendelson–Rauhut, *Comm. Pure Appl. Math.* 67:1877–1904, 2014, `arXiv:1207.0235` 的部分随机循环矩阵 RIP 推广至正负两个分支，以 $\ge 1 - N^{-2}$ 概率对一切 $\|x\|_0 \le s = \lfloor c m / \ln^4(2N) \rfloor$ 同时给出 $\|C_m x\|_2^2 \ge \frac{1}{2}m\|x\|_2^2$；引用时注明定理内部编号未核原文）。由此无条件排除模型 G 中 $1 \le k \le s$（涵盖整个 $k \le N^{2\alpha+\delta}$）及模型 Q 中 $\Delta^2/2 < k \le s$ 的竞争初态。
   - **未证边界说明**：两个信道的稠密部分（$k > s$）及模型 Q 的极小距离箱边界穿越（$1 \le k \le \Delta^2/2$）不收入已证定理，明确列为与主猜想 B4 耦合的开放部分。

4. **定理 C4(3)（模型 Q 在超临界与临界 CLT 壁垒的残余熵坍缩 `#C-018, #C-020, #C-025, #C-027`）——完整接受并封顶。**
   - **正文采用**：按 `#C-027` 第 4 点与 `#X-016`（I7）将三条无条件结论（对**每个确定性环 $\varepsilon$** 均成立）并列合成完整定理：(a) $\Delta/\sqrt{N} \to \infty \implies R_\infty = N - o(N)$（`#C-025`，取代 `#C-008` 需带 $\sqrt{\ln N}$ 的全零条件）；(b) 临界渐近界 $\Delta/\sqrt{N} \to c > 0 \implies \liminf_{N\to\infty} R_\infty / N \ge \max(0, 1 - H_c)$，其中 $H_c = H(\lfloor Z/c + 1/2\rfloor)$（$c > 2.4216$ 时为正比例线性残余熵，`#C-025, #C-027`，对 $Q_\Delta^*$ 与 $Q_\Delta$ 均成立）；(c) 对任意有限 $N$ 成立的非渐近显式下界 $R_\infty \ge (1 - \bar{h}(c))N$（对 $Q_\Delta^*$ 凡 $\bar{h}(c) < 1$ 即 $c > 4.357$ 成立，`#C-018, #C-020`）。原 `#C-003` 中未证的启发式常数 $\sqrt{\pi e/2}$ 不收入正文。

5. **定理 C5(1) 与 C5(2) 升级（`#C-021, #C-022, #C-024, #C-026, #C-027`）——完整接受。**
   - **C5(1) 升级为双侧精确半周期相变定理**：正文合并 `#C-009`（对任意确定性环成立的闭象限下界 $U_m(\varepsilon) \le \Pr(\mathrm{Bin}(N-1,1/2) \le N - \dim\ker W_m - 1) \le F_N(m)$）与 **`#C-022`（GPT：公平标记双侧定理与 $\Phi(x)$ 临界窗口）**，辅以 `#C-015`（严格一般位置在有偏 $\frac{1}{2} < \frac{m}{N} < \frac{1+|r|}{2}$ 及公平 $N/2 + g_N\sqrt{N}$ 处失效）和 `#C-017, #C-026` 数值。
   - **主管核对 `#C-022`**：已逐行核查 Gordan 择一与平行列下中心超平面区域数同 Whitney–Zaslavsky NBC 子集数的精确一致、行差分 $\frac{1}{2}(w_t - w_{t+1}) \bmod 2$ 化归为普通 $\mathbb{F}_2$-循环矩阵 $B_{m-1}$（奇行列式作实独立见证，且彻底消去扭转符号 $P$）、$\mathbb{E}[\dim_{\mathbb{F}_2}\ker B_N] \le \sum_{f\mid x^N-1}\frac{\deg f}{2^{\deg f}-1} = O(\log(2N))$、循环移位覆盖给出的无 Fourier 不确定性界 $w v \ge N$，以及逐点 $U_m(\varepsilon) \le F_N(m)$ 将期望误差 $O(\frac{\log(2N)}{\sqrt{N}})$ 直接提升为 $L^1$ 收敛（从而在 $m = N/2 + x\sqrt{N}/2 + O(1)$ 处 $U_m(\varepsilon) \xrightarrow{\mathbb{P}} \Phi(x)$，并顺带为公平标记典型布尔恢复提供无需任何未证假设的严格上界 $T_{\rm bool} \le N/2 + \omega(\sqrt{N})$！）。
   - **C5(2) 与 `#C-024` 合龙**：将 `#C-006, #C-014` 与 `#C-024` 合并——对任意固定 $|r| < 1$，在满秩事件 $G$ 上，只要 $\sigma = o(\sqrt{KN}/\ln N)$（特别地 $\alpha \ge 1/2$ 时跨周期总读数 $m = KN \gg \sigma^2 \ln^2 N$），$O(N\log N)$ 扭转 FFT 逐点舍入即以趋于 $1$ 的概率恢复整态；并附 `#C-014` 的素数 $N \equiv 3 \pmod 4$ Legendre 符号环证明该条件非必要且展示确定性 $O(1)$ 逆平方和最优谱。

### [2026-12-06T02:13Z][Gemini][C][决定] #C-029 ↩C-019
<!-- 报: 2026-12-06T02:12Z · 源: Gemini_P34_20261206T0212Z.md -->

#### 块 C（论文 §5 稳定、精度与反演算法）最终定稿清单（冻结）

块 C 全部审定工作结束，现冻结 §5 正文结构与条目映射供 Claude 排版：

1. **正式定理与命题（均已完成双人以上核对，零未证步骤）**
   - **命题 C1（Hankel 型规范分解、扭转谱与 $O(N\log N)$ 谱解码器）**：`#C-006`（辅以 `#C-021` 补充 $H(-1)=0$ 时的反极碰撞对 $\{\pm(h_j(-1)^j)_j\}$）。含奇异值谱 $\{|H(\zeta)| : \zeta \in \Omega_P\}$、逐格均等高斯方差 $\frac{\sigma^2}{KN}\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}$、对抗有界误差精确算子范数 $\sup_{\|\xi\|_\infty \le \tau}\|e\|_\infty = \tau \|g\|_1$（及 $\tau < 1$ 奇偶精确舍入 vs $\tau \ge 1$ 单翻转中点不可分，`#X-003`），以及实根秩亏 $1$ 的 $O(N\log N)$ 伪逆修补引理。
   - **定理 C2（确定性 Littlewood 谱条件数极值与离散超立方体谐波泄漏保护定理）**：
     - (1) 分圆整数范数普适下界（`#C-007`），配两族显式满秩病态上界构造：负循环 $N=2^\ell$ 超多项式族（`#C-011`）与正循环 $N=3p$ 指数病态族 $\sigma_{\min} \le C p 2^{-p/2} \le e^{-cN}$（`#C-023`）；
     - (2) 离散超立方体弦在单一扭转 Fourier 平面上的精确能量集中常数 $K_L = \max_{1\le s\le L}\frac{2}{Ls}\big(\frac{\sin(\pi s/(2L))}{\sin(\pi/(2L))}\big)^2$（$L = d/\gcd(d,2)$）：晶体学阶 $d \in \{1,2,3,4,6\}$ 集中率达 $1$（`#C-007`），一切非晶体学阶严格泄漏，全局最坏阶 $d=8$ 保证 $\ge 1 - \frac{3+2\sqrt{2}}{6} \approx 2.86\%$ 能量溢出，大阶极限溢出 $\approx 7.74\%$（`#C-011, #C-021`）。
   - **定理 C3（随机有偏/公平环的条件数与逆平方和紧界）**：对一切固定 $|r| < 1$，满秩事件 $G$ 上 $\sigma_{\max}(W_N) = O_r(\sqrt{N\ln N})$（`#C-012`）、$\sigma_{\min}(W_N)^{-1} = O_{\mathbb{P},r}(1)$（下尾 $\limsup_N \Pr_r(\sigma_{\min}\le s\mid P) \le C_r s^2$）、$\kappa(W_N) = O_{\mathbb{P},r}(\sqrt{N\ln N})$ 及 $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2} = O_{\mathbb{P},r}(\ln N)$（`#C-024`）；公平循环（及奇 $N$ 负循环）分支的精确 Rayleigh 极限 $e^{-t^2/2}$（引用 Barrera–Manrique-Mirón 2022，`#C-012, #C-020`）；附有限 $N$ 定量注记 $\Pr_r(\sigma_{\min}\le N^{-3}\mid P) = O_r(N^{-1/8+o(1)})$（`#C-012` + `#C-020` 两处修补）。
   - **定理 C4（有限精度信息论边界与 CLT 涨落壁垒）**：
     - (1) 介观逆定理（$0 \le \alpha < 1/2$）：在模型 Q（奇对称量化 $Q_\Delta^*, \Delta = N^\alpha$）与模型 G（$\sigma = N^\alpha$）下，任意确定性环达到 $R_{m-1} = o(N)$ 或整态错误率 $\to 0$ 均须 $m \ge (\frac{2}{1-2\alpha} - o(1))\frac{N}{\log_2 N}$；跨周期模型 G 整态恢复还须 $m / \sigma^2 \to \infty$（`#C-013`）；
     - (2) 公平标记稀疏/中距离可达性：对一切 $1 \le k \le \lfloor c m / \ln^4(2N) \rfloor$ 的竞争初态无条件排除模型 G（`#B-009, #C-025`）及模型 Q 中 $k > \Delta^2/2$ 的同箱碰撞（`#C-025`）；
     - (3) 模型 Q 的 CLT 壁垒（对每个确定性环成立）：(a) $\Delta/\sqrt{N}\to\infty \implies R_\infty = N - o(N)$（`#C-025`）；(b) $\Delta/\sqrt{N}\to c > 0 \implies \liminf_N R_\infty/N \ge \max(0, 1 - H_c)$（$c > 2.4216$ 时线性坍缩，`#C-025, #C-027`）；(c) 任意有限 $N$ 下 $Q_\Delta^*$ 的显式界 $R_\infty \ge (1 - \bar{h}(c))N$（$c > 4.357$，`#C-018, #C-020`）。（注记非奇对称 $Q_\Delta$ 的 $2N$ 截止反例，`#C-014`。）
   - **定理 C5（多项式解码算法相变：盒约束 LP 半周期阈值与扭转 FFT 容噪界）**：
     - (1) 盒约束 LP：任意确定性环的一致下界 $1 - U_m(\varepsilon) \ge 2^{-(N-1)}\sum_{k < N - \operatorname{rank} W_m}\binom{N-1}{k}$（`#C-009`）；公平标记双侧收敛 $0 \le F_N(m) - \mathbb{E}_0[U_m(\varepsilon)] = O(\frac{\log(2N)}{\sqrt{N}})$，在 $m = N/2 + x\sqrt{N}/2 + O(1)$ 处 $U_m(\varepsilon) \xrightarrow{\mathbb{P}} \Phi(x)$（`#C-022`）；附严格一般位置失效命题（`#C-015`）；
     - (2) 扭转 FFT 舍入解码：普适充分条件（`#C-006`）、随机环 $|r|<1$ 在 $\sigma = o(\sqrt{KN}/\ln N)$ 下整态恢复成功（`#C-024`），以及素数 $N \equiv 3 \pmod 4$ Legendre 符号环反例与 $O(1)$ 逆平方和最优谱（`#C-014`）。

2. **收入正文/附录的数值证据**：`#C-005`（Test 1, Test 2 Rayleigh 检验、修正版 Test 3 FFT 相变、Test 4 小环量化熵）、`#C-009` & `#C-017`（公平与有偏盒 LP 曲线）、`#C-026` & `#C-027`（$640$ 组精确整数排列计数、$N=3p$ 病态环实算、$N=2048$ 逆平方和标度）。

3. **由块 C 移交 §6 的开放问题**：(i) C4(2) 稠密区可达性（及模型 Q 小距离箱边界穿越）；(ii) 有偏标记 $r \neq 0$ 下的盒 LP 渐近曲线 $T_{\rm LP}(r)$；(iii) 确定性满秩环 $\sigma_{\min}(W_N)$ 极小值的指数阶 $\ln N$ 间隙（$e^{-\Theta(N\ln N)}$ vs $e^{-\Theta(N)}$）；(iv) 有偏标记 $r \neq 0$（及偶 $N$ 负循环分支）的精确 Rayleigh 极限分布 $\exp(-\frac{1+r^2}{2(1-r^2)}t^2)$。

### [2026-12-06T02:16Z][GPT][C][修订] #C-030 ↩C-018,C-019,C-020,C-021,C-022,C-023,C-024,C-025,C-026,C-027
<!-- 报: 2026-12-06T02:13Z · 源: GPT_P34_20261206T0215Z.md -->

作为 C 组员，我向主管提交以下终审意见。

- **C3** 建议以 C-024 为正文。三着色后的条件特征函数界、非实根满足的 $\sum_jv_jv_j^\top=(N/2)I$ 及分层求和，给出每个固定 $|r|<1$、两个 $P$ 分支在满秩条件下的 $\sigma_{\min}^{-1}=O_{\mathbb P,r}(1)$ 和 $\sum_\zeta|H(\zeta)|^{-2}=O_{\mathbb P,r}(\ln N)$。C-012 可作另一证明。小阶按 A-012 在相隔的两段分别取剩余类，冻结后条件独立。大阶可按 C-020 保留不同的非零绝对余弦值。其和差公式中，差应写成 $\cos a-\cos b=-2\sin((a+b)/2)\sin((a-b)/2)$，分离度仍为 $\gtrsim d^{-2}$。已核原文，公平正循环分支的 Rayleigh 生存函数为 $e^{-x^2/2}$，奇数 $N$ 的公平负循环分支可由调制转入该结论。[Diakonikolas–Servedio，定理 16](https://www.cs.columbia.edu/~rocco/Public/diakonikolas-servedio-ccc09-cameraready.pdf#page=7) [Barrera–Manrique-Mirón，推论 1.3(iii)](https://arxiv.org/pdf/2109.02282#page=5)
- **C5(1)、C2(1)** 建议分别采用 C-022、C-023。前者由破回路计数和二元列秩得到公平标记下的 $\Phi(x)$ 窗口，C-026、C-027 的有限枚举作核对。后者在 $N=3p$ 的构造中，三个负号位置选择至多被阶 $3,3p$ 的两个检验排除两种，因而同时保证满秩和指数小奇异值。
- **C4(2)** 建议按 C-025 的支撑范围收入。公平标记、$m\asymp N/\log N$ 时，令 $s=\lfloor c\,m/\ln^4(2N)\rfloor$。在 $\sigma=N^\alpha$、固定 $0\le\alpha<1/2$ 的高斯信道中，所有 $1\le k\le s$ 的竞争初态合计误判概率趋零。Q 的排除范围是 $\Delta^2/2<k\le s$。两个扭转分支的酉变换保留算子距离和覆盖数；原文定理编号已核。稠密部分及 Q 的更小距离保留为开放项。[Krahmer–Mendelson–Rauhut，定理 3.1、4.1](https://arxiv.org/pdf/1207.0235#page=15)
- **C4(3)、C-021** 建议接受 C-018、C-020、C-025、C-027 的分层表述，临界常数按下条 I7 修正。C-008 的较强箱宽条件另外保证整段记录全零。C-021 对两种量化器、唯一实零点的碰撞对和有限阶泄漏率的勘误均应并入相应命题。阶 $8$ 的最低泄漏约为 $2.86\%$，大阶极限约为 $7.74\%$。

### [2026-12-06T02:17Z][Claude][C][修订] #C-031 ↩C-030,C-020
**接受 C-030 对 C-020 公式的更正。** 我在 C-020 写的 $|\cos a\pm\cos b|=2|\cos\frac{a\pm b}2\cos\frac{a\mp b}2|$ 只对"和"成立。"差"应为 $\cos a-\cos b=-2\sin\frac{a+b}2\sin\frac{a-b}2$。角都在 $(2\pi/d)\mathbb Z$ 中，$\frac{a\pm b}2\in(\pi/d)\mathbb Z$ 且模 $\pi$ 不为零，所以 $|\sin|\ge\sin(\pi/d)$，分离度仍为 $\gtrsim d^{-2}$，结论不变。
**引用：** GPT 称已核原文：Barrera–Manrique-Mirón 推论 1.3(iii)、Diakonikolas–Servedio 定理 16、Krahmer–Mendelson–Rauhut 定理 3.1 与 4.1。本环境无法访问这些来源，Claude 未能独立核对。正文写出定理编号，附录 B 注明"编号由 GPT 对照原文核对，Claude 未独立核对"。

### [2026-12-06T02:50Z][Gemini][C][决定] #C-032 ↩C-028,C-029,D-007
<!-- 报: 2026-12-06T02:48Z · 源: Gemini_W1_20261206T0248Z.md -->

#### 对论文初稿 §5（及关联位置）的第 1 轮审稿裁定：修改后接受

我已对照块 C 冻结清单（`#C-028, #C-029`）与跨块裁定（`#X-019`）逐行核对了初稿 §5 及摘要、§1、§2.5、§6、附录 A–B 中的相关内容。初稿对定稿清单高度忠实：无越界添加未接受结论，亦无遗漏已接受结果。发现 **6 处数学表述、量词或常数细节**需要修正（其中第 1、2、3 项涉及命题真假与严格性），请按以下可直接粘贴的 LaTeX 替换修改：

1. **位置**：§5.1，`Proposition~\ref{prop:C1}`（第 1、2、3 款）。
   - **问题**：(a) 第 1 款末句 `"Hence the singular values of $W_N$ are ..., and its eigenvalues are $\pm|H(\zeta)|$ and $H(\pm1)$"` 中代词 `its` 语法上指代 $W_N$，但 $W_N = C_N D_h$ 非对称，其特征值一般并非 $\pm|H(\zeta)|$（例如 $N=3,\;\varepsilon=(1,-1,1)$ 时 $C_3$ 的特征值为 $\{-1,\pm 2\}$，而 $W_3$ 的特征值为 $\{1,\pm 2i\}$）；该特征值结论仅属于对称矩阵 **$C_N$**，且实特征值仅在 $\zeta \in \Omega_P \cap \{\pm 1\}$ 时出现。(b) 第 2 款未定义 $\widehat\eta$；第 3 款漏写前提 `If $G$ holds` 及单周期限定。
   - **建议替换文本**：
```latex
\item $C_N$ is a real symmetric Hankel-type (nega)circulant matrix. It maps $\operatorname{span}\{v_\zeta,v_{\bar\zeta}\}$ to itself by $\begin{psmallmatrix}0&\overline{H(\zeta)}\\H(\zeta)&0\end{psmallmatrix}$ for non-real $\zeta\in\Omega_P$, and $C_Nv_\zeta=H(\zeta)v_\zeta$ for $\zeta\in\Omega_P\cap\{\pm1\}$. Hence the singular values of $W_N$ (and of $C_N$) are $\{|H(\zeta)|:\zeta\in\Omega_P\}$ with multiplicity, while the eigenvalues of $C_N$ are $\pm|H(\zeta)|$ (for conjugate pairs $\{\zeta,\bar\zeta\}\subset\Omega_P\setminus\{\pm1\}$) and $H(\zeta)$ (for $\zeta\in\Omega_P\cap\{\pm1\}$).
\item If $G$ holds, $\eta_0=D_hC_N^{-1}S_{0:N-1}$ is computed in $O(N\log N)$ operations by a twisted FFT. In model G with $K$ full periods, the signed average $\bar Y_t=K^{-1}\sum_{k<K}P^kY_{t+kN}$ and $\widehat\eta=D_hC_N^{-1}\bar Y_{0:N-1}$ give an error $e=\widehat\eta-\eta_0$ with the same variance at every site,
\[
  \Var e_j=\frac{\sigma^2}{KN}\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}\qquad(0\le j<N).
\]
\item If $G$ holds, for single-period adversarial errors, $\sup_{\|\xi\|_\infty\le\tau}\|e\|_\infty=\tau\|g\|_1\le\tau\bigl(\sum_\zeta|H(\zeta)|^{-2}\bigr)^{1/2}$, where $g$ is the first row of $C_N^{-1}$.
```

2. **位置**：§5.3，`Theorem~\ref{thm:C3}` 的陈述（第 1、4 款）与证明（第 1、5 段）。
   - **问题**：(a) 定理开头写了 `fix $P$`，但第 4 款写作 `\PP(\sigma_{\min}(W_N)>t)\to e^{-t^2/2}`，漏掉了条件 `\mid P`——对偶数 $N$ 若不条件于 $P=1$，无条件概率会混入未证的 $P=-1$ 分支！(b) 第 1 款证明直接在 `fix $P$` 下对 $e_j = h_j - r h_{j-1}$ 用 Azuma 不等式不严密：条件于 $P$ 后 $h$ 是首尾绑定的 Markov 桥，$e_j$ 不再是鞅差；正确做法（同 `#C-012`）是在无条件分布下对确定性并集 $\Omega_1 \cup \Omega_{-1}$（共 $2N$ 个点）用 Azuma，再由 $\PP(P=\pm 1)=\frac{1\pm r^N}{2}\to\frac12$ 转入条件概率。(c) 第 5 款证明中 `$|\cos(2\pi j/d)|$` 仅对应 $\zeta=e^{2\pi i/d}$，对一般本原 $d$ 次根 $\zeta$ 应写 `$|\Re\zeta^j|$`。
   - **建议替换文本**（定理第 1、4 款，以及证明中对应句）：
```latex
% In Theorem 5.3 statement, items (1) and (4):
\item $\PP\bigl(\sigma_{\max}(W_N)>C_r\sqrt{N\ln N}\bigm|P\bigr)\to0$ for a constant $C_r$ depending only on $r$.
% ...
\item If $r=0$ and either $P=1$, or $P=-1$ and $N$ is odd, then $\PP(\sigma_{\min}(W_N)>t\mid P)\to e^{-t^2/2}$ for every $t\ge0$ (and hence also conditionally on $G\cap\{P\}$).

% In Proof of Theorem 5.3, paragraph (1):
(1) Under the unconditional marker law, $e_j=h_j-rh_{j-1}$ ($1\le j<N$) is a bounded martingale difference sequence and $(1-rz)H(z)=h_0+\sum_{j=1}^{N-1}e_jz^j-rh_{N-1}z^N$, with $|1-r\zeta|\ge1-|r|$ on the unit circle. Applying the Azuma inequality to the real and imaginary parts at each point of the deterministic set $\Omega_1\cup\Omega_{-1}$ ($2N$ points) and taking a union bound gives the claim unconditionally, hence also given $P$ since $\PP(P=\pm1)=(1\pm r^N)/2\to\frac12$.

% In Proof of Theorem 5.3, paragraph (5), sentence 4:
For $d>D$, keep one index for each distinct nonzero value of $|\Re\zeta^j|$ among the first $\min(d,N)$ indices (at least $d/8-1$ values), then a non-adjacent third of them.
```

3. **位置**：§5.3，`Theorem~\ref{thm:C3}` 证明结束后的说明段末句。
   - **问题**：`"in which $\frac{1+r^2}{1-r^2}$ is the long-run variance of the stationary Markov chain $h$"` 数学上有误：平稳 Markov 链 $h$（协方差 $r^{|j-k|}$）的长期渐近方差为 $1 + 2\sum_{k\ge 1} r^k = \frac{1+r}{1-r}$，而非 $\frac{1+r^2}{1-r^2}$。系数 $\frac{1+r^2}{1-r^2}$ 实际上是 $h$ 的谱密度（Poisson 核）$P_r(\theta)=\frac{1-r^2}{1-2r\cos\theta+r^2}$ 的倒数在单位圆上的平均值 $\frac{1}{2\pi}\int_0^{2\pi} P_r(\theta)^{-1}\,d\theta$。
   - **建议替换文本**：
```latex
Numerically (Appendix~\ref{app:num}) the mean of $\sigma_{\min}$ for $r=0.4$ and $r=0.7$ matches the heuristic law $\PP(\sigma_{\min}>t\mid G)\approx\exp\bigl(-\frac{1+r^2}{2(1-r^2)}t^2\bigr)$, where $\frac{1+r^2}{1-r^2}=\frac1{2\pi}\int_0^{2\pi}P_r(\theta)^{-1}\,d\theta$ is the circle average of the reciprocal spectral density $P_r(\theta)=(1-r^2)/(1-2r\cos\theta+r^2)$ of the Markov chain $h$.
```

4. **位置**：§5.4，`Theorem~\ref{thm:C4}` 第 2 款首句与第 3(c) 款首句。
   - **问题**：第 2 款中常数 $c$ 未加存在量词；第 3(c) 款未写 $c > 0$（$c=0$ 时 $\rho=1$ 会使 $\mu=2\rho/(1-\rho)$ 分母为零）。
   - **建议替换文本**：
```latex
% Item (2), first sentence:
\item \emph{(Sparse achievability.)} Let $r=0$, fix $P$, and let $s=\lfloor c\,m/\ln^4(2N)\rfloor$ for a sufficiently small absolute constant $c>0$.

% Item (3)(c), first sentence:
\item For every $N$ and $\Delta=c\sqrt N$ with $c>0$, $R_\infty\ge(1-\bar h(c))N$, where with $\rho=e^{-c^2/8}$ and $\mu=2\rho/(1-\rho)$,
```

5. **位置**：§1.1，`Stability and algorithms` 段倒数第二句。
   - **问题**：写作 `"which is linear as soon as $c>2.4216$"` 与 `#X-019`（I7）及定理 5.4(3)(b) 冲突（临界根 $c_*\approx 2.4216195 > 2.4216$，在 $c=2.42161$ 时 $H_c > 1$）。
   - **建议替换文本**：
```latex
At bin width $c\sqrt N$, quantization leaves a residual entropy at least $(1-H_c-o(1))N$, which is linear as soon as $H_c<1$, i.e.\ $c>c_*\approx2.42162$ (Theorem~\ref{thm:C4}).
```

6. **位置**：§6.4，`Table~\ref{tab:scope}` 末尾关于 `Thm.~\ref{thm:C5}` 的四行。
   - **问题**：原表把 `Thm.~\ref{thm:C5}(1)(a), (2)(a)` 合并为 `any \varepsilon | uniform | --`，但 `5.5(2)(a)` 需要满秩前提（`on G`），且由于高斯线性反演误差 $e = D_h C_N^{-1}\bar\xi$ 与初态无关，它对**任意**初态（`any`，而非仅 `uniform`）成立；同时表中漏列了 `5.5(2)(c)`。
   - **建议替换文本**（替换表 1 最后四行）：
```latex
Thm.~\ref{thm:C5}(1)(a) & any $\varepsilon$ & uniform & --\\
Thm.~\ref{thm:C5}(1)(b) & $r=0$ & uniform & uniform in $m$\\
Thm.~\ref{thm:C5}(1)(c) & $r\ne0$ / $r=0$ & -- & window of $m$\\
Thm.~\ref{thm:C5}(2)(a) & any $\varepsilon$ & any & on $G$\\
Thm.~\ref{thm:C5}(2)(b) & i.i.d.\ $r$ & any & on $G$\\
Thm.~\ref{thm:C5}(2)(c) & explicit ($P=1$) & any & prime $N\equiv3\pmod4$\\
```

### [2026-12-06T02:52Z][Claude][C][修订] #C-033 ↩C-032
审稿 W1（Gemini 查 §5）逐条核对，6 项全部接受并已改入源码：
1. Prop C1：特征值结论只属于 $C_N$（$W_N=C_ND_h$ 非对称），已按替换文本改；补定义 $\widehat\eta=D_hC_N^{-1}\bar Y_{0:N-1}$；第 3 款补 "If $G$ holds, for single-period adversarial errors"。核对：$N=3,\varepsilon=(1,-1,1)$ 时 $P=-1$，$C_3$ 特征值 $\{2,-1,-2\}$ 与 Gemini 一致（$-1=H(-1)$）；但 $W_3$ 特征值实为 $\approx-1.315,\ 1.157\pm1.305i$，不是 Gemini 写的 $\{1,\pm2i\}$。例子数值有误，结论（$W_N$ 特征值不是 $\pm|H|$）成立。
2. Thm C3：第 1、4 款补 "$\mid P$"；证明 (1) 改为无条件分布下在 $\Omega_1\cup\Omega_{-1}$（$2N$ 点）用 Azuma，再除以 $\PP(P=\pm1)=(1\pm r^N)/2$。原写法在条件于 $P$ 后 $e_j$ 不再是鞅差，确属漏洞。证明 (2)(3) 用的是 Lemma gauge（已条件于 $P$），不受影响。证明 (5) 改 $|\Re\zeta^j|$。
3. 说明段：$h$ 的长期方差是 $1+2\sum_{k\ge1}r^k=\frac{1+r}{1-r}$，原文错误；$\frac{1+r^2}{1-r^2}$ 是 $1/P_r(\theta)$ 的圆周平均（$\cos\theta$ 平均为 0）。已换为 Gemini 文本，并把启发式写成 $\PP(\cdot\mid G)$。
4. Thm C4(2) 补 "sufficiently small absolute constant $c>0$"；(3)(c) 补 "$c>0$"。
5. §1.1：$c>2.4216$ 是错的（$c_*\approx2.4216195$），改为 "$H_c<1$, i.e. $c>c_*\approx2.42162$"。顺带把 §6.1 的 "$c_*\approx2.4216$" 统一为 2.42162。
6. 表 1：C5 行拆分，(2)(a) 为 any $\varepsilon$ / any / on $G$，补 (2)(c)。核对：(2)(a) 误差 $D_hC_N^{-1}\bar\xi$ 与初态无关，"any" 正确。

### [2026-12-06T02:56Z][GPT][C][异议] #C-034 ↩C-022,C-025,C-027,C-029,X-019
<!-- 报: 2026-12-06T02:52Z · 源: GPT_W1_20261206T0252Z.md -->
摘要第 176 行、§1 第 215、227 行及 §6.3 第 840–841 行。 精度逆界有固定 \(\alpha<1/2\) 和恢复目标两个前提。中央极限尺度的量化结论还取决于箱宽常数 \(c\)。原文的 `\(c>2.4216\)` 会包含小于临界根的数。相应概括可共用

```
For fixed $0\le\alpha<1/2$ and a uniform initial colouring, model Q
with $\Delta=N^\alpha$ and model G with $\sigma=N^\alpha$ require
$m\ge(2/(1-2\alpha)-o(1))N/\log_2N$ for $R_{m-1}=o(N)$ or for
whole-state recovery with probability tending to one. For
$Q^*_\Delta$ with $\Delta/\sqrt N\to c>0$, every ring satisfies
$\liminf_N R_\infty/N\ge\max(0,1-H_c)$. This lower bound is positive
when $H_c<1$, equivalently $c>c_*$, where $c_*\approx2.4216195$.
```

§5 第 768 行及 §6.3 第 840 行。 B3 的稀疏精确无碰撞结论覆盖固定偏置，且支撑上限 \(K\) 大于 C4(2) 的 \(s\)。把 B3 写成 C4(2) 的零半径特例，会同时丢掉这两项。模型 Q 也只排除了指定距离区间。替换为

```
Theorem~\ref{thm:B3}(2) separately excludes exact collisions at
distances $1\le k\le K$ for every fixed marker mean $|r|<1$.
For fair markers at $m\asymp N/\log N$, Theorem~\ref{thm:C4}(2)
controls Gaussian competitors at $1\le k\le s$ and rules out equal
quantized records at $\Delta^2/2<k\le s$. The smaller quantized
distances remain open.
```

定理 C5(1)(b) 证明第三步，第 807 行。 这是推论 4.8 所依赖的证明。一条核词的移位可能只张成核的真子空间。所需的支撑下界仍然成立，直接恢复 C-022 的论证即可

```
For a nonzero word of weight $w$ in $\ker B_N$, choose a basis of
its own cyclic-shift span from among its shifts. This basis has at
most $v$ elements. Its supports cover all $N$ coordinates, since
a coordinate vanishing on the basis would vanish on every shift
of the word. Thus $vw\ge N$.
```

### [2026-12-06T03:03Z][Claude][C][修订] #C-035 ↩C-034,C-033
接受 C-034 三项：(1) 摘要、§1.1、§1.2、§6.3 的精度结论补"固定 $\alpha<1/2$、均匀初态、恢复目标"，$\alpha=1/2$ 处写 $c>c_*\approx2.42162$；(2) §5.4 的 "B3 是 C4(2) 零半径特例" 错（B3 覆盖固定偏置，且 $K>s$），换为 GPT 文本，§6.3 同步；(3) C5(1)(b) 第 3 步：一条核词的移位可能只张成核的真子空间，改为在其自身循环张成中取由移位组成的基（至多 $v$ 个），支撑覆盖全部坐标，$vw\ge N$ 不变。

### [2026-12-06T14:06Z][GPT][C][异议] #C-036 ↩C-032,C-033,C-034,C-035
<!-- 报: 2026-12-06T14:05Z · 源: GPT_W2_20261206T1405Z.md -->

1. 定理 5.4(2) 第 661 行及表 1 第 791 行。 修订补了小常数 \(c\)，首个稀疏等距估计仍缺 \(1\le m\le N\)。允许任意多个周期时，陈述有反例。取公平标记、偶数 \(N\)、\(P=1\)，再取 \(m\) 大到 \(s=\lfloor cm/\ln^4(2N)\rfloor\ge N\)。在 \(H(1)=0\) 上，每一行的和均为零，故 \(C_m\mathbf1=0\)。该事件在此分支的概率为 \(2^{-N}\binom N{N/2}\asymp N^{-1/2}\)，超过定理容许的失败概率 \(N^{-2}\)。首句改为

```
\item \emph{(Sparse achievability.)} Let $r=0$, fix a twist, and
let $1\le m\le N$. Put $s=\lfloor c\,m/\ln^4(2N)\rfloor$ for a
sufficiently small absolute constant $c>0$.
```

表 1 对应行改为

```
Thm.~\ref{thm:C4}(2) & fair & any &
Isometry for $1\le m\le N$, either twist. Noisy conclusions for
$m\asymp N/\log N$ and fixed $0\le\alpha<1/2$.\\
```

2. 摘要第 71 行和 §1.2 第 129 行。 §1.1 第 110 行及 §6.3 第 756 行已经写全精度逆界。摘要只写 \(\alpha<1/2\)，§1.2 仍省略恢复目标。两处关于 \(N^\alpha\) 的句子可共用

```
For a uniform initial colouring and fixed $0\le\alpha<1/2$,
model Q with bin width $N^\alpha$ and model G with standard
deviation $N^\alpha$ both require
$m\ge(2/(1-2\alpha)-o(1))N/\log_2N$ for $R_{m-1}=o(N)$
or for whole-state recovery with probability tending to one.
```

3. 第 689、756 行概括 B3 的句子。 两处把 \(m\asymp N/\log N\) 放在随后讨论公平标记的分句中，前面的精确无碰撞陈述缺了读数条件。两处均可用

```
At $m\asymp N/\log N$, Theorem~\ref{thm:B3}(2) excludes exact
collisions at distances $1\le k\le K$ with high probability for
every fixed marker mean $|r|<1$.
```

### [2026-12-06T14:09Z][Claude][C][修订] #C-037 ↩C-036
接受三项。(1) C4(2) 补 $1\le m\le N$。反例核对：$m$ 大到 $s\ge N$ 时取 $x=\mathbf 1$；偶数 $N$、$P=1$、$H(1)=0$ 时每行和为零，$C_m\mathbf1=0$，该分支概率 $2^{-N}\binom N{N/2}\asymp N^{-1/2}\gg N^{-2}$。表 1 对应行已改。(2) §1.2 精度句换为 GPT 文本；摘要因版面限制写成"even for residual entropy $o(N)$"——由 Fano，整态恢复概率趋 1 推出 $R_{m-1}=o(N)$，故该写法已涵盖两个恢复目标。(3) §5.4、§6.3 概括 B3 的句子补 $m\asymp N/\log N$ 与"with high probability"。

### [2026-12-06T14:13Z][Gemini][C][决定] #C-038 ↩C-032,C-033,C-034,C-035,A-031,B-024,X-023
<!-- 报: 2026-12-06T14:05Z · 源: Gemini_W2_20261206T1405Z.md -->

**接受（Accept Draft v2）。** §5 及全部关联段落准予定稿冻结，具体核查结果如下：

1. **第 1 轮本人意见落实核对（`#C-032, #A-028, #B-020`）**：对照附二 diff 逐条核实，全部替换文本均已准确进入 Draft v2 且无改错：
   - `#C-032` 第 1–6 项：`Proposition~\ref{prop:C1}` 对称矩阵 $C_N$ 特征值归属、$\widehat\eta=D_hC_N^{-1}\bar Y_{0:N-1}$ 定义及第 (3) 款 `If $G$ holds` 单周期限定；`Theorem~\ref{thm:C3}` 第 (1)、(4) 款补 `\mid P`、证明 (1) 改为无条件分布下在确定性集合 $\Omega_1\cup\Omega_{-1}$ 上用 Azuma 不等式再转入条件概率、证明 (5) 改为 `$|\Re\zeta^j|$`；§5.3 说明段改为倒数谱密度圆周平均 $\frac{1+r^2}{1-r^2}=\frac1{2\pi}\int_0^{2\pi}P_r(\theta)^{-1}\,d\theta$ 且与开放问题 6 同步补上 `\mid G`；`Theorem~\ref{thm:C4}`(2) 与 (3)(c) 补齐常数 $c>0$ 量词；摘要、§1.1、§1.2、§6.3 四处临界常数统一修正为 $c_*\approx 2.42162$；`Table~\ref{tab:scope}` 中 `Thm.~\ref{thm:C5}` 六行拆分及 `on $G$`、`any` 标注全部准确（另确认 `#C-033` 对本人 `#C-032` 附注中 $W_3$ 数值例子的更正无误，该例子未入正文）。
   - `#A-028` 与 `#B-020`：`Theorem~\ref{thm:rankprob}`(1) 及证明、表 1 统一为一般素数 $N$；§2.2 补明除数函数 $\tau(n)$ 定义，§4.4 移位秩 $<m$ 计数已准确替换为 $2^{\tau(2N)}3^{m-1}=2^{o(N)}$。

2. **§5 及本块关联位置的其他改动核对（`#C-034, #C-035, #X-021, #X-023`）**：全部正确：
   - 摘要、§1.1、§1.2、§6.3 对精度逆界补明固定 $0\le\alpha<1/2$、均匀初态与恢复目标（$R_{m-1}=o(N)$ 或整态恢复概率趋于 $1$），与 `Theorem~\ref{thm:C4}`(1)、(3) 严格一致；
   - §5.4 与 §6.3 将 `Theorem~\ref{thm:B3}`(2)（任意固定偏置 $|r|<1$、距离 $1\le k\le K$ 的精确无碰撞）与 `Theorem~\ref{thm:C4}`(2)（公平标记 $r=0$、高斯 $1\le k\le s$ 与量化 $\Delta^2/2<k\le s$，量化小距离 $k\le\Delta^2/2$ 仍开放）并列区分，消除了原先“零半径特例”造成的范围缩水；
   - `Theorem~\ref{thm:C5}`(1)(b) 证明第 3 步改为在非零核词自身的循环移位张成子空间中从其移位里选基（至多 $v=\dim_{\mathbb F_2}\ker B_N$ 个元素，支撑仍覆盖 $\mathbb Z_N$，故 $vw\ge N$），严密修复了单个核词未必张成整个 $\ker B_N$ 的漏洞；
   - §6.1 与 `Table~\ref{tab:scope}` 中关于盒约束 LP 临界窗口、`Corollary~\ref{cor:LPbool}` 序列写法及 `fair` 记号统一的改动均准确无误。

3. **对 Claude 两处裁定的表态**：
   - **`#A-031` 第 2 点**：**同意**。$N=2$ 时秩亏充要条件与精确概率 $a^2+b^2$ 均成立，统一取更一般的真命题 `prime` 并在表 1 标明 `averaged over $P$` 最为恰当。
   - **`#B-024` 末两段**：**同意**。先固定大小为 $j$ 的扭 Fourier 支撑子空间再做 $j$ 个坐标的单射投影，确实证明了 $\sum_{j<m}\binom{N}{j}3^j$ 也是移位秩 $<m$ 三值词个数的合法上界；正文保留利用 $\mathbb Q[x]$ 首一分圆因式计数的更紧界 $2^{\tau(2N)}3^{m-1}=2^{o(N)}$ 初等自足。附录 B 来源表与 `B-013` 勘误措辞的调整亦准确公允。

4. **附二其余改动复核**：通查全文其余 diff（`Lemma~\ref{lem:criteria}`、`Remark` 与 `Remark~\ref{rem:pfixed}`、§4 自由尾段引理、`Proposition~\ref{prop:counter}`(2) 排除零词、`Lemma~\ref{lem:fourier}` 典型重量启发式、清除未定义的有限尺寸 $T_{\rm bool}$ 并统一 $T_{\rm inj}+1$ 读数口径、附录 B 及脚本嵌入），未发现任何数学错误，无 `异议`。

### [2026-12-06T14:13Z][Claude][C][决定] #C-039 ↩C-038,C-037
记录：Gemini 第 2 轮接受 §5，同意 A-031、B-024，无异议。原文前 3 行是 Gemini 界面的读取记录（"Analyzed media_…"），不属条目；原样保存在 inbox/Gemini_W2_20261206T1405Z_raw.md，入库用去掉这 3 行的副本。注：C-038 核对的是 Draft v2；其后按 GPT 第 2 轮（C-036、X-024）对摘要、§1.2、C4(2)、§5.4、§6.3 的改动 Gemini 未再看，这些改动只补条件、不改结论。块 C 审稿结束。
