# 课题②"等价结构"：Claude 独立路线方案

作者：Claude Opus 5.5 · 2026-12-03 · 未参考 GPT/Gemini 方案

## 0. 共同设定与一个关键观察

沿用课题①记号：环 $\mathbb Z_N$，标记 $\varepsilon\in\{\pm1\}^N$，动力学 $\eta_{i+1}(t+1)=\varepsilon_i\eta_i(t)$，$T_\varepsilon$ 为一步映射，$\Pi=\prod_j\varepsilon_j$，$\delta_t=\frac1N\sum_i\eta_i(t)$，$r=1-2\mu$。

"等价结构"在本方案中有三种可严格化的读法，对应三条路线：

| 路线 | 被等价的对象 | 等价关系 |
|---|---|---|
| A | 系统（标记构型 $\varepsilon$） | 从同一宏观初态出发，宏观轨道 $(\delta_t)_t$ 完全相同 |
| B | 微观态（颜色构型 $\eta$） | 存在与动力学精确交换、且不依赖标记细节的粗粒化（精确闭合） |
| C | 微观初态（已知标记时） | 宏观轨道不能区分的初态（可观测性） |

**关键观察（引理 0，已证并穷举验证）。** 令前缀奇偶序列 $\sigma_j=\prod_{k<j}\varepsilon_k$（$\sigma_0=1$），并按 $\sigma_{j+N}=\Pi\,\sigma_j$ 延拓。则从全白初态出发
$$N\delta_t=\sum_{j\in\mathbb Z_N}\sigma_j\sigma_{j+t}=:C_\sigma^{\Pi}(t),$$
即 **Kac 环的宏观轨道恰为 $\sigma$ 的周期（$\Pi=1$）或反周期（$\Pi=-1$）自相关函数**。证明：$\prod_{k=1}^t\varepsilon_{i-k}=\sigma_i\sigma_{i-t}$（延拓规则处理绕圈）。$\varepsilon\mapsto(\sigma,\Pi)$ 是 $\{\pm1\}^N$ 与 $\{\sigma:\sigma_0=1\}\times\{\pm1\}$ 的双射。
验证：对 $3\le N\le21$ 的全部 $2^N$ 个标记构型，直接模拟与自相关公式逐项相等（`code/homometry.py`）。

直接推论（均为一行证明）：
- 课题①的奇偶定理 $N\delta_t\equiv N\pmod4$（$t$ 偶）是二元序列自相关的经典同余 $C(t)\equiv N\pmod 4$ 的特例。
- 当 $\Pi=1$：$\delta_t=\frac1{N^2}\sum_k|\hat\sigma(k)|^2\omega^{kt}$，宏观轨道 $\Leftrightarrow$ 功率谱 $|\hat\sigma|^2$。宏观观测丢失的恰好是傅里叶相位：**宏观观测 = 二元相位恢复问题**。
- 求和律：$\Pi=1$ 时 $\sum_{t=0}^{N-1}N\delta_t=(\sum_j\sigma_j)^2$。
- $\mu=\tfrac12$ 时 $\sigma$ 为均匀随机 $\pm1$ 序列；一般 $\mu$ 时 $\sigma$ 为翻转概率 $\mu$ 的平稳两态 Markov 链。于是课题①的全部分布结果都可改写为"随机二元序列自相关"的结果，反之亦然（可接 Mercer、Schmidt 等关于随机序列自相关的文献）。

此观察我未在 Kac 环文献中见过（**未系统检索，需核实**）。它是三条路线的公共地基。

---

## 路线 A（推荐）：宏观等价的 Kac 环 = 同度量（homometric）二元序列

### A.1 问题陈述
**定义 A.1.** $\varepsilon\sim_{\rm mac}\varepsilon'$ 当且仅当对所有 $t\ge0$，$\delta_t(\varepsilon)=\delta_t(\varepsilon')$（全白初态）。二面体群 $D_N$（转动环、反转方向）作用在 $\varepsilon$ 上保持 $\sim_{\rm mac}$，称其轨道为**平凡等价类**。称 $\varepsilon$ **宏观刚性**，若其 $\sim_{\rm mac}$ 类恰为一个 $D_N$ 轨道。

**待证命题。**
1. （字典定理）$\varepsilon\sim_{\rm mac}\varepsilon'\iff\Pi=\Pi'$ 且 $C^{\Pi}_\sigma=C^{\Pi}_{\sigma'}$（已证）。
2. （非平凡等价的构造）若 $N=N_1N_2$，$\gcd(N_1,N_2)=1$，取 $\sigma=u\otimes v$（CRT 下 $\mathbb Z_N\cong\mathbb Z_{N_1}\times\mathbb Z_{N_2}$），则 $u\otimes v$ 与 $u\otimes\bar v$（$\bar v(y)=v(-y)$）同度量；给出它们不在同一 $D_N$ 轨道的充分条件（$u,v$ 均非对称）。由此：对含两个互素因子 $\ge3$ 的 $N$，非刚性环存在，并给出数量下界。
3. （素数情形）$N$ 为素数时非平凡等价仍存在（数值上 $N=13$ 已出现），需要另一类构造，目标是至少解释最小例子；若找不到一般构造，则作为开放问题报告。
4. （刚性比例，主要开放问题）记 $\rho_N$ 为 Bernoulli($\mu$) 标记下环为宏观刚性的概率。问 $\rho_N\to1$、$\to0$ 还是有正极限；至少对 $\mu=\tfrac12$ 给出数值标度与猜想。
5. （与课题①衔接）观察者不知 $\varepsilon$ 时，宏观轨道携带的关于 $\varepsilon$ 的信息 $I(\varepsilon;(\delta_t)_t)=H(\varepsilon)-H(\varepsilon\mid\text{轨道})$；平凡对称给出上界 $H(\varepsilon)-\log_2 (2N)+o(1)$（对一般位置构型），非平凡同度量是对此上界的修正。

### A.2 已有数值（$\mu=\tfrac12$，全构型穷举）

| $N$ | $D_N$ 轨道数 | $\sim_{\rm mac}$ 类数 | 含 ≥2 轨道的类 | 非刚性环比例 |
|---|---|---|---|---|
| 3–11 | — | = 轨道数 | 0 | 0 |
| 12 | 224 | 214 | 10 | 0.108 |
| 13 | 380 | 374 | 6 | 0.032 |
| 15 | 1224 | 1144 | 80 | 0.146 |
| 16 | 2250 | 2105 | 138 | 0.133 |
| 17 | 4112 | 3928 | 184 | 0.089 |
| 18 | 7685 | 6797 | 815 | 0.230 |
| 19 | 14310 | 13662 | 648 | 0.092 |
| 20 | 27012 | 24357 | 2478 | 0.195 |
| 21 | 50964 | 46242 | 4546 | 0.185 |

要点：$N\le11$ 全部刚性；$N=12$ 起出现非平凡等价；合数 $N$ 的非刚性比例明显高于素数，且在此范围内**未呈下降趋势**。这与"一般位置下相位恢复唯一"的直觉相反，是值得写的现象。

### A.3 证明思路
- 字典定理：见引理 0。
- 构造：CRT 张量积 + 自相关在张量积下分解 $C_{u\otimes v}=C_u\otimes C_v$，$C_{\bar v}=C_v$；非平凡性用 $D_N$ 作用在张量结构上的轨道分析。还要处理"$\sigma$ 对应的 $\varepsilon$ 合法"（任何 $\pm1$ 序列经全局变号后满足 $\sigma_0=1$，不影响自相关）。
- 反周期情形（$\Pi=-1$）：用 $\sigma_j\zeta^j$（$\zeta=e^{i\pi/N}$）化为周期情形的扭转版本，结论平行。
- 刚性比例：严格部分只追求下界/上界之一（例如用构造 2 给出 $1-\rho_N\ge c_N>0$ 对特定 $N$ 族），渐近行为作为猜想 + 数值。

### A.4 数值实验
1. 穷举推到 $N\approx26$（改用 C++/Rust 或 numba + 规范形去重，$2^{26}$ 可行）。
2. $N=30\text{–}64$：Monte Carlo 抽样 $\sigma$，对每个样本用 SAT/整数规划或分支定界在 $\{\pm1\}^N$ 中搜同功率谱的其他解，估计 $\rho_N$。
3. 按 $N$ 的素因子结构分组（素数、$2^k$、互素乘积）画 $1-\rho_N$。
4. 有偏标记 $\mu\neq\tfrac12$ 下的 $\rho_N(\mu)$（按 Markov 权重加权）。

### A.5 难点与风险
- **主要风险**：素数 $N$ 的非平凡同度量可能没有简洁构造；刚性比例的渐近可能证不出。缓解：论文定位为"字典定理 + 构造 + 精确计数 + 猜想"，严格部分已够支撑 15–20 页。
- 文献风险：二元序列同度量问题在序列设计/晶体学中可能已有完整的小 $N$ 分类或构造（需查），若已有，则我们的贡献收缩为"Kac 环 ↔ 相位恢复的字典"及其物理解读，仍可成文但新颖度降低。

### A.6 相关文献（**均凭记忆，须逐条核对**）
- A. L. Patterson (1944), Ambiguities in the X-ray analysis of crystal structures, Phys. Rev. 65.（同度量概念起源）
- J. Rosenblatt, P. D. Seymour (1982), The structure of homometric sets, SIAM J. Algebraic Discrete Methods 3.（$A+B$ 与 $A-B$ 型构造）
- P. Lemke, S. Skiena, W. D. Smith (2003), Reconstructing sets from interpoint distances（beltway / turnpike 问题）.
- F. A. Grünbaum, C. C. Moore (1995), The use of higher-order invariants in the determination of generalized Patterson cyclotomic sets, Acta Cryst. A 51.
- K.-U. Schmidt (2014+), 随机二元序列的自相关/峰值旁瓣（具体题目待查）；R. Mercer (2006), Autocorrelations of random binary sequences, Combin. Probab. Comput.（待核）.
- 相位恢复综述：Y. Shechtman 等 (2015), Phase retrieval with application to optical imaging, IEEE Signal Process. Mag.
- Kac 环：Kac (1959)；Gottwald–Oliver (2009)；课题①论文。

---

## 路线 B：精确闭合（宏观律）的分类：循环码定理

### B.1 问题陈述
**定义 B.1.** 满射 $\pi:\{\pm1\}^N\to Y$ 称为 **一致精确闭合**，若对每个 $\varepsilon$ 存在 $g_\varepsilon:Y\to Y$ 使 $\pi\circ T_\varepsilon=g_\varepsilon\circ\pi$（宏观律存在且对任意标记成立，即"与微观细节无关的普适宏观律"）。

**定理 B（已有证明草稿）.** $\pi$ 一致精确闭合 $\iff$ $\pi$ 的纤维是某个**循环码** $K\subseteq\mathbb F_2^N$（即 $\mathbb F_2[x]/(x^N-1)$ 的理想）的陪集。于是一致精确闭合与 $x^N-1$ 在 $\mathbb F_2$ 上的因子一一对应，宏观律 $g_\varepsilon$ 是商空间上的仿射 Kac 型映射。
证明要点：取 $\varepsilon=\mathbf 1$ 得纤维划分平移不变，有限置换故 $S^{-1}$ 亦然；于是划分对乘任意 $\varepsilon$ 不变；令 $K$ 为 $\mathbf 1$ 所在纤维，可证 $\eta\sim\eta'\iff\eta\eta'\in K$，且 $K$ 是平移不变子群。

**推论/待证.**
1. 课题①的所有精确不变量（总奇偶、模 $g$ 剩余类奇偶）恰是定理 B 中 $K$ = 偶重码及其推广的情形；黑球数 $B_t$ 不是一致闭合，故 Stosszahlansatz 只能近似成立。
2. 时间尺度 $k$ 版本：$T_\varepsilon^k=S^k\circ(\text{乘 }E^{(k)})$，$E^{(k)}$ 取遍课题①中 $A_k$ 的像 $V_k$。分类在 $V_k\rtimes\langle S^k\rangle$ 下不变的划分（比定理 B 粗，需新证明）。
3. 块奇偶粗粒化 + 时间尺度 $b$ 把 Kac 环精确映为 $N/b$ 点的 Kac 环，新标记有效偏差 $r\mapsto r^b$：一个精确的重整化映射；研究 i.i.d. 标记在该映射下流向的 $b$-依赖测度族及其不动点（$r=0,\pm1$）。
4. 近似闭合：对 $\pi=\delta$，最佳与 $\varepsilon$ 无关的线性宏观律的闭合缺陷 $\min_\rho\mathbb E(\delta_{t+1}-\rho\delta_t)^2$，用课题①的精确协方差算出主项，最优 $\rho\to r$。

### B.2 数值实验
穷举 $N\le 10$ 的所有块粗粒化（或 $N\le5$ 的全部划分）验证定理 B；时间尺度版本对 $N\le12$ 穷举；RG 映射下标记相关函数的模拟。

### B.3 风险
定理 B 证明短（约 2 页），单独撑不起 15 页；第 2、3 点能否给出干净结果不确定。适合作为路线 A 论文中的一节，或与第 4 点合成一篇偏"宏观律结构"的短文。文献：Kemeny–Snell (1960) 可合并性；Israeli–Goldenfeld (2006) CA 粗粒化；循环码标准教材（MacWilliams–Sloane 1977）。

---

## 路线 C：已知标记时的宏观可观测性（微观初态的等价类）

### C.1 问题陈述
固定 $\varepsilon$，初态 $\eta(0)$ 任意。称 $\eta(0)\sim\eta'(0)$ 若二者宏观轨道相同。由引理 0 的推广，$N\delta_t=\sum_j u_j\sigma_{j+t}$，$u_j=\eta_j(0)\sigma_j$，即互相关。

**命题 C（$\Pi=1$；$\Pi=-1$ 换成奇数阶 $2N$ 次单位根）.** 观测映射 $\eta(0)\mapsto(\delta_t)_{t<N}$ 作为 $\mathbb R$-线性映射单射 $\iff\hat\sigma(k)\ne0\ \forall k\iff$ 对所有 $d\mid N$ 有 $\Phi_d(x)\nmid\sigma(x)$。
- 推论：$N$ 为素数时，恰有 2 个标记构型不可观测（无标记、全标记）。
- 推论：$N$ 偶数时不可观测概率 $\asymp N^{-1/2}$（主导项 $\Phi_2\mid\sigma$，即交错和为 0，局部 CLT），奇数合数时更小。
数值（全构型穷举，线性秩）：$N=5,7,11,13$ 不可观测数恰为 2；$N=8,10,12,14$ 比例 0.25, 0.248, 0.218, 0.210，与 $\sqrt{2/(\pi N)}$ 量级吻合。

### C.2 风险与定位
数学干净、可完全严格，但本质是**可追溯性**（课题③）而非等价结构；且二元约束下的真实等价类（而非线性核）更难。建议**留给课题③**，此处列出只为避免三方路线互评时被重复提出而无人说明归属。文献：Kalman 可观测性；Martin–Odlyzko–Wolfram (1984)；分圆多项式整除 $\pm1$ 多项式的概率（Littlewood 型多项式文献，待查）。

---

## 推荐：路线 A（以定理 B 为附节）

理由：
1. **新颖且有一个"啊哈"点**：宏观观测 Kac 环 = 二元序列相位恢复。它把课题①的奇偶不变量降格为一个经典同余，并把"哪些微观世界在宏观上无法区分"变成一个有具体答案（和具体反例）的组合问题，直接回应"等价结构"。
2. **严格性与可复现性兼顾**：字典定理、构造、精确计数都可严格证明或穷举验证；渐近部分诚实地作为猜想 + 数值，不需要冒险。
3. **规模合适**：字典与推论（4 页）+ 同度量构造与素数例子（5 页）+ 穷举与抽样数值（4 页）+ 定理 B 精确闭合（3 页）+ 讨论（2 页）≈ 18–20 页。
4. **与系列衔接**：课题①讲"统计阈值"，A 讲"哪些系统宏观等价"，B 讲"哪些宏观律精确"，C 自然留给课题③"可追溯性"，三篇共用一个字典。

主要风险是素数 $N$ 的非平凡同度量缺乏一般构造，以及文献中可能已有小 $N$ 分类；两者都只削弱结论强度，不会让论文写不成。

## 附：复现
`research/equivalence/code/homometry.py`（`python3 homometry.py 21 3`，约 1 分钟；断言字典与模 4 同余对全部构型成立）；`obs.py`（`python3 obs.py 5 7 8 ... 14`，路线 C 秩计算）。
