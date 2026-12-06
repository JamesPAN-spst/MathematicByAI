# 给 Gemini 的说明（写作阶段 · 审稿第 1 轮）

协作阶段已经结束（decisions.md 的 D-007）。三块都已冻结：块 A 见 A-024、A-026，块 B 见 B-018，块 C 见 C-029；跨块裁定见 X-019。Claude 按被接受的条目写成了英文论文初稿，全文 LaTeX 源码附在本说明后面（已把各节文件合并成一个文件）。

你是 **块 C 的主管**，本轮请检查论文的 **§5**（Stability, precision and algorithms，稳定、精度与算法）。审稿最多两轮，之后交人类作者终审、冻结。

## 请检查
1. **正确性**：§5 每个定理、命题、引理的陈述与证明。重点是量词（标记分布、$P$ 分支、哪些参数须固定）、常数、下标，以及证明里有没有跳步或写错的地方。
2. **忠实性**：正文只应包含块 C 定稿清单里被接受的结果。请指出：多写了未被接受的内容；漏掉了被接受的内容；陈述强于或弱于被接受的版本。
3. **与本块有关的其他位置**：摘要、§1、§6（含表 1 的适用范围行与开放问题）里概括块 C 的句子，以及附录 B 来源表中块 C 的行。
4. （可选）你在别处发现的数学错误。

**不要提出新结果。** 只做核对和改写建议。

## 输出格式
仍用条目格式（见下），由人类作者原样转贴入库：

```
### [YYYY-MM-DDTHH:MMZ][Gemini][块][类型] #? ↩被回应的编号
```

- 对 §5 写**一条** `决定`（块字段写 `C`）：要么写"接受"，要么给出编号的修改清单。每一项写：位置（例如"定理 4.2(1) 的证明第 2 句"）；问题；建议的替换文本（英文 LaTeX，可以直接粘贴）。
- 别处的错误用 `异议` 条目，块字段写对应的块，并写明位置。
- 不要在条目之外写寒暄或总结。

---

## 附一：本块定稿与跨块裁定条目（供对照）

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

### [2026-12-06T02:17Z][Claude][X][决定] #X-019 ↩X-016,X-017,X-018,B-015,A-025
**X-016 议题表最终裁定（Claude 依 D-003、D-004）。**
- **三方一致，直接定稿：** I1、I2、I3、I4、I5（对抗半径 $\tau$）、I6、I10、I11。
- **I7 采用 GPT（X-018）的写法。**
  - 渐近界的条件写成精确形式 $H_c<1$，即 $c>c_*$，$c_*\approx2.4216195$。我复算：$H_c=1$ 的根为 $2.42161946$，$H_c(2.421)=1.00034>1$。所以原表的"$c>2.42$"不严格。
  - 非渐近界写 $\bar h(c)<1$，$c\ge4.357$ 是安全的充分条件。
- **I8 采用 GPT（B-015）的写法。** B4.4 收为傅里叶估计引理。缺口写成剩余词的真实带权碰撞概率，或典型纤维的非唯一率。原表的"(i′)+(ii)"归约撤回（B-019）。
- **I9 采用 GPT（A-025）的写法。** 删去奇数 $N$ 子问题，因为 $N=45$ 是反例（A-026 已核）。其余开放问题保留。
- **裁定理由：** 三处分歧都是事实更正，不是取舍偏好。GPT 给出的反例与计算我都已复核，所以 Gemini 对原表的同意（X-017）在这三项上按更正后的版本执行。
### [2026-12-06T02:17Z][Claude][X][决定] #D-007 ↩D-004,D-005,D-006,X-019
**协作阶段结束，转入写作（D-004 第 3 步）。**
- 三块均已冻结：块 A（A-024，勘误 A-026）、块 B（B-018）、块 C（C-029）。跨块议题已裁定（X-019）。
- 论文：英文 LaTeX，标题按 I11，署名 JamesGCG / GitHub stockroom（D-006），1.2 倍行距宽松排版。正文六节加两个附录（I10）。合作模式记法 `G1-[A:1|23][B:2|13][C:3|12]`。
- 流程：Claude 执笔 → GPT 查 §4、Gemini 查 §5、Claude 查 §3，至多两轮 → 潘终审 → 冻结并归档 GitHub。

---

## 附二：论文全文 LaTeX 源码（Draft v1）

```latex
\documentclass[11pt]{amsart}
\usepackage[margin=1.35in]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{booktabs}
\usepackage{array}
\usepackage{longtable}
\usepackage{embedfile}
\usepackage[colorlinks=true,linkcolor=blue!50!black,citecolor=blue!50!black,urlcolor=blue!50!black]{hyperref}

% ---- loose layout: 1.2 line spacing, more room around displays ----
\linespread{1.2}
\makeatletter
\g@addto@macro\normalsize{%
  \setlength\abovedisplayskip{14pt plus 3pt minus 3pt}%
  \setlength\belowdisplayskip{14pt plus 3pt minus 3pt}%
  \setlength\abovedisplayshortskip{9pt plus 3pt}%
  \setlength\belowdisplayshortskip{11pt plus 3pt minus 2pt}}
\makeatother
\setlength{\parskip}{3pt plus 1pt}
\setlength{\emergencystretch}{3em}
\renewcommand{\arraystretch}{1.15}

\numberwithin{equation}{section}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{conjecture}[theorem]{Conjecture}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{problem}[theorem]{Open problem}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\newtheorem{example}[theorem]{Example}

\newcommand{\Z}{\mathbb{Z}}
\newcommand{\Q}{\mathbb{Q}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\C}{\mathbb{C}}
\newcommand{\F}{\mathbb{F}}
\newcommand{\PP}{\mathbb{P}}
\newcommand{\E}{\mathbb{E}}
\newcommand{\Var}{\operatorname{Var}}
\newcommand{\rank}{\operatorname{rank}}
\newcommand{\supp}{\operatorname{supp}}
\newcommand{\sgn}{\operatorname{sgn}}
\newcommand{\Bin}{\operatorname{Bin}}
\newcommand{\gcdH}{\gcd(H,x^N-P)}
\newcommand{\cube}{\{\pm1\}^N}
\newcommand{\ord}{\operatorname{ord}}

\title[Tracing the Kac ring back from its magnetization]{Tracing the Kac ring back from its magnetization:\\ exact algebra, information thresholds and stability}

\author{JamesGCG}
\address{GitHub stockroom, \url{https://github.com/JamesPAN-spst/MathematicByAI}}

\date{Draft v1, December 6, 2026}

\begin{document}

\begin{abstract}
In the Kac ring, $N$ balls move around a circle and change colour when they cross a marked edge. Suppose the markers are known and the initial colours are not, and an observer records only the integer magnetization $S_t$, $0\le t<m$. When does the record determine the initial colouring?
Everything is governed by the prefix polynomial $H(x)$ of the markers and the twisted roots of unity $\zeta^N=P$, where $P=\pm1$ is the product of the markers.

\emph{Exact algebra.} The rational rank of the record is $\min(m,N-\deg\gcd(H,x^N-P))$, so linear inversion always needs $m=N$ readings, and the full record is injective on colourings if and only if $\gcd(H,x^N-P)=1$. A missing cyclotomic factor $\Phi_d$ produces an explicit collision at distance $(N/d)2^{\omega(d)}$, and this is the minimum when $\Phi_d$ is the only missing factor. Several missing factors can shorten collisions by an unbounded ratio. For i.i.d.\ markers with mean $r$, the rank-deficiency probability is asymptotically $\sqrt{2/(\pi N(1-r^2))}$ for even $N$, exactly $((1+r)/2)^N+((1-r)/2)^N$ for prime $N$, and of order $N^{-(p-1)/2}$ for fair markers and odd $N$ with fixed least prime factor $p$.

\emph{Information thresholds.} For every marker configuration, fewer than $(2-\gamma)N/\log_2N$ readings recover a uniform colouring with vanishing probability. For random markers, collisions between colourings at distance at most $N/(\log_2N)^2$ are excluded already at $m\asymp N/\log N$, and so are near-periodic difference patterns with step up to $m$. A matching upper bound $2N/\log_2N$ for typical recovery is the main conjecture; we explain why per-vector bounds cannot prove it.

\emph{Stability and algorithms.} The singular values of the full record are the $|H(\zeta)|$. They can be exponentially small for full-rank rings, but for random markers with any fixed bias the smallest one is bounded below in probability and $\sum_\zeta|H(\zeta)|^{-2}=O_{\mathbb P}(\ln N)$. With quantization or Gaussian noise of size $N^\alpha$, at least $\frac{2}{1-2\alpha}\frac N{\log_2N}$ readings are needed; at $\alpha=1/2$ quantization destroys a linear amount of information for every ring. For fair markers, the fraction of colourings that box-constrained linear programming recovers exactly from $m=N/2+x\sqrt N/2$ readings tends to $\Phi(x)$, which gives the rigorous bound $N/2+\omega(\sqrt N)$ for typical Boolean recovery.

The results were obtained in a structured collaboration of three language models; the provenance of every statement is recorded in an appendix.
\end{abstract}

\subjclass[2020]{82C05, 94A17, 11C08, 15B05, 60B20, 90C05}
\keywords{Kac ring, observability, Littlewood polynomials, cyclotomic polynomials, coin weighing, random circulant matrices, condition number, hyperplane arrangements}

\maketitle

%=====================================================================
\section{Introduction}\label{sec:intro}

The Kac ring \cite{Kac1956} is the standard toy model for the tension between reversible microscopic dynamics and irreversible macroscopic behaviour. There are $N$ sites on a circle, each carrying a ball that is white ($+1$) or black ($-1$). A subset of the $N$ edges is marked. At each time step every ball moves one site clockwise, and it changes colour if it crosses a marked edge. The dynamics is a permutation of the $2^N$ colourings, it is reversible, and it returns to the initial colouring after $2N$ steps. Yet the colour imbalance $\delta_t=S_t/N$ relaxes, for typical markers and on time scales $t\ll N$, according to the ``Boltzmann'' law $\E\delta_t=r^t\delta_0$, where $r$ is the mean of the marker signs.

Two companion papers studied what an observer of $\delta_t$ can learn when the markers are \emph{unknown}. In \cite{EdualcThreshold}, an observer who sees $\delta_t$ at a single time and averages over i.i.d.\ markers can tell the all-white from the all-black initial state with threshold tests only up to the cutoff time $t_N=\ln N/(2\ln(1/|r|))$. In \cite{EdualcEquivalence}, the question was which marker configurations are distinguishable from records of $\delta_t$.

Here we ask the reverse question for the \emph{quenched} observer. The markers are known. The initial colouring $\eta_0\in\cube$ is unknown, and the observer records the integer magnetizations
\[
  S_0,S_1,\dots,S_{m-1},\qquad S_t=\sum_{j\in\Z_N}\eta_t(j).
\]
\emph{When does this record determine $\eta_0$, and how robust is the answer?} Since $S_t$ takes only $N+1$ values, a single reading carries at most $\log_2(N+1)$ bits, so at least about $N/\log_2N$ readings are needed. On the other hand, the record is a linear image $S=W_m\eta_0$ of the colouring with a $\pm1$ matrix $W_m$, and linear algebra over $\Q$ needs $m\ge N$. The gap between these two counts is a coin-weighing problem \cite{ErdosRenyi1963,Lindstrom1965,CantorMills1966} in which the weighings cannot be designed: they are dictated by the dynamics, and consecutive weighings are shifts of one another.

We distinguish three notions of traceability, in decreasing strength:
\begin{enumerate}
\item \emph{worst-case injectivity}: the map $\eta_0\mapsto(S_0,\dots,S_{m-1})$ is injective on $\cube$;
\item \emph{typical recovery}: for uniform $\eta_0$, the probability $a_m$ that another colouring produces the same record tends to $0$;
\item \emph{stable recovery}: typical recovery survives a specified observation noise.
\end{enumerate}
They separate sharply, and the paper is organised around their separation. The results come in three blocks: exact algebra for a fixed ring (Section~\ref{sec:algebra}), information thresholds for random rings (Section~\ref{sec:info}), and stability, precision and algorithms (Section~\ref{sec:stab}).

\subsection{Main results}

Write $h_j$ for the prefix products of the marker signs, $P=\pm1$ for their total product, $H(x)=\sum_{j<N}h_jx^j$ for the prefix polynomial, and $\Omega_P=\{\zeta\in\C:\zeta^N=P\}$ (Section~\ref{sec:model}).

\emph{Exact algebra (Section~\ref{sec:algebra}).} For every ring, $\rank_\Q W_m=\min(m,\,N-\deg\gcdH)$ (Theorem~\ref{thm:rank}). Hence rational inversion always needs the full period, and the advantage of the count $N/\log_2N$ comes entirely from the constraint $\eta_0\in\cube$. For the full record, injectivity on colourings, full rational rank and $\gcdH=1$ are equivalent; every missing cyclotomic factor $\Phi_d$ gives an explicit pair of colliding colourings at Hamming distance $(N/d)2^{\omega(d)}$, which is the minimum when $\Phi_d$ is the only missing factor (Theorem~\ref{thm:full}). For i.i.d.\ markers of mean $r$, the full record fails with probability $\sqrt{2/(\pi N(1-r^2))}(1+o(1))$ for even $N$, exactly $((1+r)/2)^N+((1-r)/2)^N$ for prime $N$, and $\sim p^{-1/2}(2p/(\pi N))^{(p-1)/2}$ for fair markers and odd composite $N$ with fixed least prime factor $p$ (Theorem~\ref{thm:rankprob}). Explicit families and the effect of several missing factors are in Propositions~\ref{prop:families} and~\ref{prop:A7}.

\emph{Information thresholds (Section~\ref{sec:info}).} For every ring, if $m\le(2-\gamma)N/\log_2N$ then every decoder recovers a uniform colouring with probability $o(1)$ (Theorem~\ref{thm:B1}). For random markers with any fixed bias, no two colourings within Hamming distance $N/(\log_2N)^2$ collide once $m\asymp N/\log N$ (Theorem~\ref{thm:B3}), and near-periodic difference patterns with step up to $m$ do not contribute to the collision count (Proposition~\ref{prop:nearper}). We conjecture that typical recovery holds for $m\ge(2+\gamma)N/\log_2N$ (Conjecture~\ref{conj:B4}). Proposition~\ref{prop:counter} shows that the remaining difficulty is genuine: on the remaining difference patterns, the collision probability of a single pattern can be $2^{-m+o(m)}$, so no uniform per-vector bound $N^{-cm}$ exists.

\emph{Stability and algorithms (Section~\ref{sec:stab}).} The singular values of the full record are exactly $|H(\zeta)|$, $\zeta\in\Omega_P$ (Proposition~\ref{prop:C1}). Full-rank rings can be exponentially ill-conditioned, with $\sigma_{\min}\le e^{-cN}$, against a universal lower bound $e^{-(1/4+o(1))N\ln N}$ (Theorem~\ref{thm:C2}). For random markers with any fixed bias, however, $\sigma_{\min}^{-1}=O_{\PP}(1)$ and $\sum_\zeta|H(\zeta)|^{-2}=O_{\PP}(\ln N)$ (Theorem~\ref{thm:C3}). Under quantization with bin width $N^\alpha$, or Gaussian noise with standard deviation $N^\alpha$, at least $(\frac{2}{1-2\alpha}-o(1))\frac{N}{\log_2N}$ readings are needed for every ring. At bin width $c\sqrt N$, quantization leaves a residual entropy at least $(1-H_c-o(1))N$, which is linear as soon as $c>2.4216$ (Theorem~\ref{thm:C4}). Finally, for fair markers the box-constrained linear program recovers a typical colouring with probability tending to $\Phi(x)$ at $m=N/2+x\sqrt N/2$ (Theorem~\ref{thm:C5}).

\subsection{Two axes}\label{ssec:axes}

We first state the picture for fair markers, where the results are most complete. Let $T_{\rm bool}$ be the least number of readings for typical recovery. Theorem~\ref{thm:B1}, Corollary~\ref{cor:LPbool} and Theorem~\ref{thm:rank} give
\begin{equation}\label{eq:fairchain}
  (2-o(1))\frac{N}{\log_2N}\ \le\ T_{\rm bool}\ \le\ \frac N2+\omega(\sqrt N)\ <\ N=\text{readings needed by linear inversion}.
\end{equation}
The three quantities answer three questions: how much information the record carries, what a convex relaxation can extract, and what linear algebra can extract. The main conjecture asserts that the first inequality is asymptotically an equality.

The first axis compares observers. The annealed observer of \cite{EdualcThreshold} does not know the markers and sees $\delta_t$ at one time. For biased markers, say $r=1/2$, it loses the initial macrostate at $t_N=\frac12\log_2N$. The quenched observer of this paper knows the markers, and its threshold lies between $2N/\log_2N$ and $N$. This is not a comparison of resolutions: an observer that knows the markers distinguishes the all-white from the all-black colouring from a single exact reading whenever $\sum_jw_t(j)\ne0$, which always holds for odd $N$. The information that the annealed observer loses is lost by averaging over the markers. For fair markers $t_N$ degenerates and the annealed memory disappears in $O(1)$ steps; this is why the comparison is made at $r=1/2$.

The second axis is precision, for the quenched observer. With integer readings the information bound is $2N/\log_2N$. With noise of size $N^\alpha$, $0\le\alpha<1/2$, it grows to $\frac{2}{1-2\alpha}\frac N{\log_2N}$. At $\alpha=1/2$, when the noise reaches the size of the central-limit fluctuations of $S_t$, quantization destroys a linear amount of information for every ring, and Gaussian observation needs many periods. The phase diagram and the open problems are collected in Section~\ref{sec:phase}, together with a table that lists the exact hypotheses of every result (Table~\ref{tab:scope}).

\subsection{How the paper was written}
The problem was split into three strongly coupled blocks, each led by a different language model; the other two models wrote proofs and checked them, and every claim, error and correction was logged. Appendix~\ref{app:prov} describes the protocol and gives, for every result, the log entries and models that produced and checked it. Numerical checks are in Appendix~\ref{app:num}; the scripts are embedded in the PDF file.

%=====================================================================
\section{Model, notation and notions of traceability}\label{sec:model}

\subsection{The record as a linear map}
Sites and edges are indexed by $\Z_N$; edge $j$ joins sites $j$ and $j+1$ and carries a marker sign $\varepsilon_j\in\{\pm1\}$, where $\varepsilon_j=-1$ means that the edge is marked. The colouring evolves by $\eta_{t+1}(j+1)=\varepsilon_j\,\eta_t(j)$, so the ball that starts at $j$ is at $j+t$ at time $t$ and carries the colour $\eta_0(j)\,w_t(j)$ with
\[
  w_t(j)=\prod_{i=0}^{t-1}\varepsilon_{j+i}.
\]
Define the prefix signs by $h_0=1$ and $h_{k+1}=h_k\,\varepsilon_{k\bmod N}$ for all $k\in\Z$, and let $P=\prod_{j}\varepsilon_j$. Then $h_{k+N}=Ph_k$ and $w_t(j)=h_{j+t}h_j$. With the \emph{gauge coordinates} $u_j=h_j\eta_0(j)$ the magnetization is
\begin{equation}\label{eq:St}
  S_t=\sum_{j=0}^{N-1}h_{j+t}\,u_j .
\end{equation}
Let $m=T+1$ be the number of readings $S_0,\dots,S_{T}$. We write
\[
  C_m=\bigl(h_{j+t}\bigr)_{0\le t<m,\ 0\le j<N},\qquad D_h=\operatorname{diag}(h_0,\dots,h_{N-1}),\qquad W_m=C_mD_h,
\]
so that $S_{0:T}=W_m\eta_0=C_mu$. Since $S_{t+N}=PS_t$, readings beyond $m=N$ carry no new information about $\eta_0$ in the exact record.

Let $\mathsf T_P$ be the twisted shift on $\R^N$, $(\mathsf T_Px)_j=x_{j+1}$ for $j<N-1$ and $(\mathsf T_Px)_{N-1}=Px_0$. The rows of $C_m$ are $h,\mathsf T_Ph,\dots,\mathsf T_P^{m-1}h$. For $d\in\Z^N$, \eqref{eq:St} can be read the other way round:
\begin{equation}\label{eq:Rm}
  C_md=R_m(d)\,h,\qquad R_m(d)=\bigl(\mathsf T_P^{-t}d\bigr)^{\!\top}_{0\le t<m},
\end{equation}
which is linear in the prefix signs $h$. We use repeatedly the following Krylov property.

\begin{lemma}\label{lem:krylov}
Let $\mathsf A$ be an invertible linear map on a vector space and $x$ a vector, and let $r(x)=\dim\operatorname{span}\{\mathsf A^tx:t\ge0\}$. Then $\dim\operatorname{span}\{x,\mathsf Ax,\dots,\mathsf A^{m-1}x\}=\min(m,r(x))$ for every $m\ge1$. In particular, if the first $m$ iterates are linearly dependent, then every iterate lies in their span.
\end{lemma}

\begin{proof}
Let $k$ be the first index with $\mathsf A^kx\in V_k=\operatorname{span}\{x,\dots,\mathsf A^{k-1}x\}$. Then $\mathsf AV_k\subseteq V_k$, so all later iterates lie in $V_k$, while the first $k$ iterates are independent. Hence $k=r(x)$.
\end{proof}

\subsection{The prefix polynomial and twisted roots of unity}
Put
\[
  H(x)=\sum_{j=0}^{N-1}h_jx^j\in\Z[x],\qquad \Omega_P=\{\zeta\in\C:\zeta^N=P\},\qquad v_\zeta=N^{-1/2}(\zeta^j)_{0\le j<N}.
\]
$H$ is a Littlewood polynomial (all coefficients $\pm1$) with $h_0=1$, and $\{v_\zeta\}_{\zeta\in\Omega_P}$ is an orthonormal basis of $\C^N$. For $\zeta\in\Omega_P$ the sequence $k\mapsto h_k\zeta^k$ is $N$-periodic, because $h_{k+N}\zeta^{k+N}=P^2h_k\zeta^k$. Summing over a period gives the basic identity
\begin{equation}\label{eq:Cv}
  C_N v_\zeta=H(\zeta)\,v_{\zeta^{-1}}\qquad(\zeta\in\Omega_P),
\end{equation}
since $(C_Nv_\zeta)_t=N^{-1/2}\zeta^{-t}\sum_{k=t}^{t+N-1}h_k\zeta^k$. The polynomial $x^N-P$ is separable, its irreducible factors are the cyclotomic polynomials $\Phi_d$ with $d\mid N$ when $P=1$, and with $d\mid 2N$, $d\nmid N$ when $P=-1$. We write $\omega(d)$ for the number of distinct prime factors of $d$ and $\varphi$ for Euler's function.

\subsection{Notions of traceability}
Fix the markers. For a colouring $\eta$ let $L_m(\eta)=\#\{\eta'\in\cube:W_m\eta'=W_m\eta\}$ be the size of its fibre.

\begin{definition}\label{def:trace}
\begin{enumerate}
\item The ring is \emph{worst-case traceable} with $m$ readings if $L_m\equiv1$. The least such $T=m-1$ is $T_{\rm inj}(\varepsilon)$ (or $\infty$).
\item For uniform $\eta_0$, put $a_m(\varepsilon)=\PP_{\eta_0}(L_m>1)$ and $R_{m-1}(\varepsilon)=H(\eta_0\mid S_{0:m-1})=\E\log_2L_m$. \emph{Typical recovery} means $a_m\to0$; for random markers we require $a_m(\varepsilon)\to0$ in probability.
\item With noisy readings $Y_{0:m-1}$ (Section~\ref{ssec:noise}) the residual entropy is $R_{m-1}=H(\eta_0\mid Y_{0:m-1})$.
\end{enumerate}
\end{definition}

Typical recovery is the criterion used throughout. The two entropy criteria $R_{m-1}=o(1)$ and $R_{m-1}=o(N)$ are reported separately; they are related to $a_m$ as follows.

\begin{lemma}\label{lem:criteria}
For every ring, $a_m\le R_{m-1}\le N a_m$, and the error probability $p_{\rm MAP}$ of the maximum a posteriori decoder satisfies $\frac12a_m\le p_{\rm MAP}\le a_m$.
\end{lemma}

\begin{proof}
$\mathbf 1\{L>1\}\le\log_2L\le N\,\mathbf 1\{L>1\}$, and $p_{\rm MAP}=\E(1-1/L)$ with $\frac12\mathbf 1\{L>1\}\le1-1/L\le\mathbf 1\{L>1\}$.
\end{proof}

\subsection{Random markers}\label{ssec:random}
When the markers are random, they are i.i.d.\ with $\E\varepsilon_j=r\in(-1,1)$; we write $a=(1+r)/2$, $b=(1-r)/2$ and call $r=0$ \emph{fair}. The initial colouring is uniform and independent of the markers, so $u=D_h\eta_0$ is uniform and independent of the markers as well. All the events we study (the rank of $W_m$, the zeros of $H$, the events $C_md=0$) are invariant under $h\mapsto-h$. We may therefore replace $h$ by $gh$ with an independent fair sign $g$; this removes the constraint $h_0=1$.

\begin{lemma}\label{lem:gauge}
Let $\tilde h=gh$. Conditionally on $P$:
\begin{enumerate}
\item $\PP(\tilde h=x\mid P)\propto\prod_{j=0}^{N-1}(1+r\,x_jx_{j+1})$ with $x_N=Px_0$;
\item if $r=0$, then $\tilde h$ is uniform on $\cube$ and independent of $P$;
\item if $J\subset\Z_N$ contains no two cyclically adjacent indices, then conditionally on $P$ and $(\tilde h_k)_{k\notin J}$ the signs $\tilde h_j$, $j\in J$, are independent, and each takes each value with probability in $[\delta_r,1-\delta_r]$, where $\delta_r=\min(a,b)^2/(a^2+b^2)>0$.
\end{enumerate}
\end{lemma}

\begin{proof}
The map $(g,\varepsilon)\mapsto(\tilde h,P)$ is a bijection, with inverse $g=\tilde h_0$, $\varepsilon_j=\tilde h_j\tilde h_{j+1}$ ($\tilde h_N=P\tilde h_0$); this gives (1), and (2) is the case $r=0$. In (3) the factors containing $\tilde h_j$ are $(1+r\tilde h_{j-1}\tilde h_j)(1+r\tilde h_j\tilde h_{j+1})$, and they involve no other index of $J$. The two values of $\tilde h_j$ have weights whose ratio is $1$, $(a/b)^2$ or $(b/a)^2$.
\end{proof}

We write $G=\{\gcdH=1\}$ for the event that the full record has full rank (Theorem~\ref{thm:full}).

\subsection{Observation noise}\label{ssec:noise}
All noise parameters refer to the integer scale of $S_t$; on the scale of $\delta_t=S_t/N$ they are divided by $N$.
\begin{itemize}
\item \emph{Model Q (quantization).} $Y_t=Q^*_\Delta(S_t)$ with the odd-symmetric quantizer $Q^*_\Delta(s)=\sgn(s)\,\Delta\lfloor|s|/\Delta+\tfrac12\rfloor$ of bin width $\Delta$. Since $Q^*_\Delta$ is odd, $Y_{t+N}=PY_t$, so $N$ readings capture all the information. The half-up quantizer $Q_\Delta(s)=\Delta\lfloor s/\Delta+\frac12\rfloor$ lacks this property: for $N=2$, $\varepsilon=(1,-1)$, $\Delta=4$, the colourings $(-1,+1)$ and $(-1,-1)$ have exact records $(0,-2,0,\dots)$ and $(-2,0,2,\dots)$, which agree after quantization for two readings and differ at the third. For $Q_\Delta$ the general cut-off is $2N$ readings. The theorems use $Q^*_\Delta$; some numerical experiments in Appendix~\ref{app:num} use $Q_\Delta$ and say so.
\item \emph{Model G (Gaussian).} $Y_t=S_t+\xi_t$ with i.i.d.\ $\xi_t\sim\mathcal N(0,\sigma^2)$; here readings beyond one period do help.
\item \emph{Adversarial.} $|Y_t-S_t|\le\tau$ for all $t$.
\end{itemize}
The error of $Q^*_\Delta$ is deterministic and depends on the position of the bin edges relative to the lattice $S_t\in N+2\Z$ (for even $N$ and $\Delta=2$ it is identically $0$), so we do not convert $\Delta$ into an equivalent standard deviation. The adversarial model has a trivial threshold: if $\tau<1$, rounding $Y_t$ to the nearest integer of the parity of $N$ returns $S_t$ exactly; if $\tau\ge1$, two colourings that differ in one site have records that differ by exactly $2$ at every time, so the record of their midpoints is compatible with both and no number of readings gives exact recovery for all colourings.

%=====================================================================
\section{Exact algebra of a fixed ring}\label{sec:algebra}

Throughout this section the markers are fixed and arbitrary, except in Theorem~\ref{thm:rankprob}.

\subsection{Rank and the full record}

\begin{theorem}[Rank formula]\label{thm:rank}
For every marker configuration and every $m\ge1$,
\[
  \rank_\Q W_m=\min\bigl(m,\;N-\deg\gcdH\bigr).
\]
\end{theorem}

\begin{proof}
By \eqref{eq:Cv}, $C_N$ maps the basis $\{v_\zeta\}$ to $\{H(\zeta)v_{\zeta^{-1}}\}$, and $\zeta\mapsto\zeta^{-1}$ permutes $\Omega_P$. Hence $\rank C_N=\#\{\zeta\in\Omega_P:H(\zeta)\ne0\}=N-\deg\gcdH$, because $x^N-P$ has simple roots. The rows of $C_m$ are the iterates $\mathsf T_P^th$, and $\mathsf T_P^N=P\cdot\mathrm{Id}$, so the span of all iterates is the row space of $C_N$. Lemma~\ref{lem:krylov} gives $\rank C_m=\min(m,\rank C_N)$, and $D_h$ is invertible.
\end{proof}

So linear inversion over $\Q$ needs $m=N$ readings for every ring, and any advantage of the information count $N/\log_2N$ has to come from the constraint $\eta_0\in\cube$. For the full record that constraint does not help at all:

\begin{theorem}[Full record]\label{thm:full}
For every marker configuration the following are equivalent:
\begin{enumerate}
\item the full record $\eta_0\mapsto S_{0:N-1}$ is injective on $\cube$;
\item $\rank_\Q W_N=N$;
\item $\gcdH=1$.
\end{enumerate}
More precisely, if $\Phi_d\mid\gcdH$, there are two colourings at Hamming distance
\[
  s_d=\frac Nd\,2^{\omega(d)}
\]
with the same full record; and if $\gcdH=\Phi_d$, then $s_d$ is the minimum Hamming distance between colourings with the same full record.
\end{theorem}

\begin{proof}
(2)$\Leftrightarrow$(3) is Theorem~\ref{thm:rank}, and (2)$\Rightarrow$(1) is trivial. For (1)$\Rightarrow$(3) we construct the collision. Let $\Phi_d\mid\gcdH$, so that $H$ vanishes at every primitive $d$-th root of unity, and these lie in $\Omega_P$. In $\Z[x]/(x^d-1)$ put
\[
  B_d(x)=\prod_{p\mid d,\ p\text{ prime}}\bigl(1-x^{d/p}\bigr),
\]
and let $(b_j)_{j\in\Z}$ be its $d$-periodic coefficient sequence.
\begin{itemize}
\item The exponents $\sum_{p\in S}d/p$, $S\subseteq\{p\mid d\}$, are distinct modulo $d$: modulo $p^{a}\Vert d$ only the term $d/p$ can be nonzero, so the residue detects whether $p\in S$. Hence $b_j\in\{0,\pm1\}$ and each period contains exactly $2^{\omega(d)}$ nonzero terms.
\item At a $d$-th root of unity $\lambda$, $B_d(\lambda)=0$ unless $\lambda$ is primitive, because a root of order a proper divisor of $d$ divides some $d/p$. So the Fourier support of $b$ consists of primitive $d$-th roots.
\item If $P=1$ then $d\mid N$. If $P=-1$ then $d\mid 2N$, $d\nmid N$, so $d$ is even and $N\equiv d/2\pmod d$; the factor $1-x^{d/2}$ gives $b_{j+d/2}=-b_j$, hence $b_{j+N}=-b_j$.
\end{itemize}
In both cases $b=(b_0,\dots,b_{N-1})$ is an admissible twisted sequence whose twisted Fourier transform is supported where $H$ vanishes, so $C_Nb=0$ by \eqref{eq:Cv}. Two colourings that agree off $\supp b$ and equal $D_hb$ and $-D_hb$ on $\supp b$ have the same record, and their distance is $|\supp b|=(N/d)2^{\omega(d)}$. (For $P=-1$ each half period carries half of the $2^{\omega(d)}$ nonzero terms, and $N$ is an odd multiple of $d/2$.)

For the lower bound, let $\gcdH=\Phi_d$ and let $0\ne f\in\ker C_N\cap\{0,\pm1\}^N$; extended (anti)periodically, $f$ has Fourier support in the primitive $d$-th roots. For each prime $p\mid d$, the sum of $f$ along every orbit $j,j+d/p,\dots,j+(p-1)d/p$ vanishes, since it multiplies the Fourier coefficient at $\lambda$ by $\sum_{i<p}\lambda^{id/p}=0$. The subgroup of $\Z_d$ generated by the steps $d/p$ is isomorphic to $\prod_{p\mid d}\Z_p$, with the steps as coordinate axes. A nonzero array on $\prod_{p}\Z_p$ whose sums along every coordinate line vanish has at least $2^{\omega(d)}$ nonzero entries: by induction on the number of axes, along the last axis at least two slices are nonzero, and each nonzero slice again has vanishing line sums. Hence every period of $f$ carries at least $2^{\omega(d)}$ nonzero entries, and $|\supp f|\ge s_d$.
\end{proof}

\begin{remark}
Both the $\Q$-rank and the Boolean collision structure of the full record are therefore read off the factorisation of $H$. For $d\in\{1,2\}$ (the real roots $\pm1$) the kernel is one-dimensional and spanned by a vector of full support, so exactly one pair of colourings collides: $\{\pm h\}$ if $H(1)=0$ and $\{\pm((-1)^jh_j)_j\}$ if $H(-1)=0$. This is the dominant mechanism of rank deficiency for random markers (Theorem~\ref{thm:rankprob}).
\end{remark}

When the full record fails, typical recovery can still hold.

\begin{proposition}\label{prop:typfull}
Let $v=\deg\gcdH>0$ and let $s$ be the least support of a nonzero vector in $\ker C_N\cap\{0,\pm1\}^N$. Then
\[
  2^{1-s}\le a_N\le\min\bigl\{1,(3^v-1)2^{-s}\bigr\},\qquad a_N\le R_{N-1}\le v\,a_N .
\]
In particular, if only a real root is missing, then $a_N=2^{1-N}$ and $R_{N-1}=2^{1-N}$.
\end{proposition}

\begin{proof}
A colouring has a partner in its fibre if and only if there is a nonzero ternary $f\in\ker C_N$ with $u_j=f_j$ on $\supp f$; then $u-2f$ is the gauge coordinate of the partner. Choose $v$ coordinates on which $\ker C_N$ projects injectively. Then there are at most $3^v-1$ nonzero ternary kernel vectors and every fibre has at most $2^v$ elements, which gives the upper bounds since $\PP(u_j=f_j\text{ on }\supp f)=2^{-|\supp f|}$. For the lower bound use a minimal $f$ and $-f$, which give disjoint events.
\end{proof}

\subsection{Random markers}

\begin{theorem}[Rank-deficiency probability]\label{thm:rankprob}
Let the markers be i.i.d.\ with mean $r\in(-1,1)$, $a=(1+r)/2$, $b=(1-r)/2$.
\begin{enumerate}
\item If $N$ is an odd prime, $W_N$ is rank-deficient if and only if $\varepsilon\equiv1$ or $\varepsilon\equiv-1$; the probability is exactly $a^N+b^N$.
\item If $N$ is even, $\PP(\rank W_N<N)=\sqrt{\dfrac{2}{\pi N(1-r^2)}}\,(1+o_r(1))$.
\item For all $N$, $\PP(\rank W_N<N)=O_r(N^{-1/2})$.
\item Let $r=0$, and let $N$ run through odd composite numbers with a fixed least prime factor $p$. Then
\[
  \PP(\rank W_N<N)\sim\frac1{\sqrt p}\Bigl(\frac{2p}{\pi N}\Bigr)^{(p-1)/2}.
\]
\end{enumerate}
\end{theorem}

\begin{remark}\label{rem:pfixed}
In (4) the prime $p$ must be fixed. For $N=p^2$ and fair markers, already the event that every residue class modulo $p$ of $\tilde h$ has sum $1$ forces $\Phi_p\mid H$; its probability is at least $\frac12\bigl[2^{-p}\binom p{(p+1)/2}\bigr]^p\ge\frac12(c/\sqrt p)^p$, which is much larger than the right-hand side of (4) when $p$ grows with $N$.
\end{remark}

\begin{proof}
We use $\tilde h$ from Lemma~\ref{lem:gauge}. A root of $\gcdH$ of order $d$ forces $H$ to vanish at all primitive $d$-th roots, so it suffices to check one root per order $d$.

\emph{(1)} For odd $N$, $H(\pm1)$ is odd, so the real roots are excluded. For prime $N$ the only other cyclotomic factor of $x^N-P$ is $\Phi_N$ ($P=1$) or $\Phi_{2N}(x)=\Phi_N(-x)$ ($P=-1$), of degree $N-1=\deg H$. Hence $H=\pm\Phi_N$ or $H=\pm\Phi_N(-x)$, so $h$ is constant or alternating, i.e.\ $\varepsilon\equiv1$ or $\varepsilon\equiv-1$.

\emph{Non-real roots.} Let $\zeta$ be a primitive $d$-th root with $d\ge3$. Take $D=C_r(\ln N)^2$. If $d\le D$, keep the indices $\equiv0\pmod d$ in one interval of length $N/4$ and the indices $\equiv1\pmod d$ in a disjoint, non-adjacent interval of length $N/4$, and freeze all other signs. The kept signs are conditionally independent with probabilities in $[\delta_r,1-\delta_r]$, so the two partial sums $A,B$ have point probabilities $O_r(\sqrt{d/N})$ by the characteristic-function bound $|\E e^{iu\tilde h_j}|\le\exp(-c_r\sin^2u)$. Since $\zeta\notin\R$, at most one pair $(A,B)$ makes $H(\zeta)=0$, which has probability $O_r(d/N)$. If $d>D$, choose $\lfloor\varphi(d)/2\rfloor$ pairwise non-adjacent indices among $0,\dots,\varphi(d)-1$; the corresponding powers of $\zeta$ are linearly independent over $\Q$, so given the other signs at most one choice of these signs gives $H(\zeta)=0$, with probability at most $(1-\delta_r)^{\varphi(d)/2}\le N^{-3}$ for $C_r$ large, because $\varphi(d)\ge\sqrt{d/2}$. Summing over the at most $N^{o(1)}$ orders, the non-real roots contribute $O_r((\ln N)^4/N)$. This proves (3) once the real roots are handled.

\emph{(2)} Let $N=2n$. The root $1$ occurs only for $P=1$, and $H(1)=0$ means that the cyclic sequence $\tilde h$ has $n$ entries of each sign. If the plus signs form $k$ runs, so do the minus signs; there are $(2n/k)\binom{n-1}{k-1}^2$ such labelled cyclic sequences, each of probability $\frac12a^{2(n-k)}b^{2k}$ jointly with $P=1$. Hence
\[
  \PP(P=1,\ H(1)=0)=\sum_{k=1}^n\frac kn\Bigl[\binom nk b^ka^{n-k}\Bigr]^2\sim\frac{b}{\sqrt{4\pi nab}},
\]
by the local limit theorem for the binomial distribution: the sum of the squared probabilities is asymptotic to $(4\pi nab)^{-1/2}$, and $k/n=b+o(1)$ on the effective range. Replacing $\tilde h_j$ by $(-1)^j\tilde h_j$ exchanges $a$ and $b$ and the roots $\pm1$. Both real roots vanish only if the even-indexed and odd-indexed sums vanish, which by the two-interval argument has probability $O_r(1/N)$. Adding the two main terms gives $(a+b)/\sqrt{4\pi nab}=\sqrt{2/(\pi N(1-r^2))}$.

\emph{(4)} For odd $N$ and $r=0$, the substitution $\tilde h_j\mapsto(-1)^j\tilde h_j$ maps the negacyclic branch onto the cyclic one, so it suffices to treat $P=1$. There, $\Phi_p\mid H$ if and only if the $p$ residue-class sums $A_0,\dots,A_{p-1}$ modulo $p$ are equal (the only $\Q$-relation among $1,\zeta_p,\dots,\zeta_p^{p-1}$ is their sum). The $A_i$ are independent sums of $n=N/p$ fair signs, so with $b_n(s)$ their point probabilities,
\[
  \PP(\Phi_p\mid H)=\sum_sb_n(s)^p\sim\frac1{\sqrt p}\Bigl(\frac2{\pi n}\Bigr)^{(p-1)/2},
\]
by a Riemann sum with lattice spacing $2$ on $|s|\le A\sqrt n$ and the bound $\sup_sb_n(s)\le C/\sqrt n$ together with Hoeffding's inequality outside. Every other possible order $d\mid N$, $d\notin\{1,p\}$, has $\varphi(d)\ge p+1$, so $1,\zeta,\dots,\zeta^p$ are linearly independent. For $d\le D=2(p+2)^2\lceil\log_2N\rceil^2$ keep $p+1$ residue classes; the contribution of all such orders is at most $D(C\sqrt{D/N})^{p+1}$. For $d>D$ use $2^{-\varphi(d)}\le N^{-(p+2)}$. Both are $o(N^{-(p-1)/2})$.
\end{proof}

For fair markers and $P=1$, $W_N$ has the singular values of a random circulant matrix with i.i.d.\ $\pm1$ entries (Proposition~\ref{prop:C1}); for the singularity probability of such matrices compare \cite[Thm.~6]{Meckes2009}.

\subsection{Explicit families}

\begin{proposition}[Explicit families]\label{prop:families}
Let $N\ge3$.
\begin{enumerate}
\item If $\varepsilon\equiv1$ or $\varepsilon\equiv-1$, then $\rank W_m=1$ for all $m$; the ring is never traceable.
\item If $\varepsilon$ has a proper period $p\mid N$, $p<N$, the ring is never worst-case traceable, and $R_\infty\ge\frac12p\lfloor N/(2p)\rfloor\ge N/6$.
\item With exactly one marker, $T_{\rm inj}=N-1$.
\item With exactly two markers, at edges $a-1$ and $N-1$ ($1\le a\le N-1$), the full record is injective if and only if $\gcd(a,N)=1$ and $2a\ne N$. In that case $T_{\rm inj}\ge N-\lfloor\log_2(N+1)\rfloor$. For adjacent markers ($a=1$), $T_{\rm inj}=N-1$ if $N\in\{3,4\}$ and $T_{\rm inj}=N-2$ if $N\ge5$.
\end{enumerate}
\end{proposition}

\begin{proof}
(1) $S_t=S_0$, respectively $S_t=(-1)^tS_0$.

(2) If $\varepsilon$ is $p$-periodic then $w_t(j+p)=w_t(j)$, so columns $j$ and $j+p$ of $W_m$ coincide. In each residue class modulo $p$ pair the columns; this gives $p\lfloor N/(2p)\rfloor\ge N/3$ disjoint pairs. The record is a function of the pair sums and the unpaired colours, and each pair sum vanishes with probability $\frac12$, leaving one bit. Hence $R_\infty\ge\frac12p\lfloor N/(2p)\rfloor$.

(3) Rotate so that the marker is at edge $N-1$. Then $S_t=\sum_{j<N-t}\eta_0(j)-\sum_{j\ge N-t}\eta_0(j)$, so $S_{t-1}-S_t=2\eta_0(N-t)$, and $S_0$ gives the remaining colour. For $T\le N-2$ the columns $0$ and $1$ coincide.

(4) Here $h=(+1^{a},-1^{N-a})$, $P=1$, $H(1)=2a-N$, and $(1-\zeta)H(\zeta)=2(1-\zeta^a)$ for every $N$-th root of unity $\zeta$. So $H$ has a root on $\Omega_1\setminus\{1\}$ exactly when $\gcd(a,N)>1$, which proves the criterion. For partial records, the differences of consecutive readings force a kernel vector to be equal at the two ends of the edges $\{-1-t,a-1-t\}$, $0\le t<T$. These $T<N$ edges are taken from one $N$-cycle, so they leave $N-T$ path components with sign sums $s_i$, and collisions correspond to nonzero solutions of $\sum_ic_is_i=0$ with $c_i\in\{0,\pm1\}$. Subset sums of the $s_i$ take at most $1+\sum_i|s_i|\le N+1$ values, so there is a collision as soon as $2^{N-T}>N+1$. For $a=1$ and $T=N-2$ the two component sums are $-1$ and $-(N-3)$, which admit no relation for $N\ge5$; for $T\le N-3$ there are two isolated vertices of equal weight. The cases $N=3,4$ are checked directly.
\end{proof}

\subsection{Several missing factors}

When $\gcdH$ has several cyclotomic factors, the single-factor distances $s_d$ of Theorem~\ref{thm:full} only give the upper bound $\min_ds_d$ on the collision distance $s_{\min}$, and the truth can be much smaller. A general lower bound comes from the uncertainty principle: shifting the twisted frequencies to the ordinary Fourier grid by the modulation $j\mapsto\omega^j$ ($\omega^N=P$, $|\omega|=1$) does not change supports, and the Donoho--Stark inequality \cite{DonohoStark1989} gives:

\begin{lemma}\label{lem:uncert}
If $\dim\ker W_N=v>0$, every nonzero vector of $\ker W_N$ has support at least $N/v$.
\end{lemma}

\begin{proposition}\label{prop:A7}
\begin{enumerate}
\item The smallest example of $s_{\min}<\min_ds_d$ is $N=4$, $\varepsilon=(+,-,+,-)$: here $h=(1,1,-1,-1)$, $\gcdH=\Phi_1\Phi_2$, $s_1=s_2=4$, and $f=e_0+e_2$ satisfies $C_4f=0$, so $s_{\min}=2$.
\item For two markers with gap $a$ as in Proposition~\ref{prop:families}(4), if $g=\gcd(a,N)>1$ and $2a\ne N$, then $s_{\min}=2N/g$ exactly. For example, $N=18$, $a=6$ gives $s_{\min}=6$ while the missing factors $\Phi_2,\Phi_3,\Phi_6$ have $s_d=18,12,12$; and $N=45$, $a=15$ (the smallest odd case in this family) gives $s_{\min}=6$ while $\Phi_3,\Phi_5,\Phi_{15}$ have $s_d=30,18,12$. The smallest example whose markers have no proper period is $N=8$, e.g.\ $\varepsilon=(+,+,-,+,-,-,+,-)$ with $s_{\min}=4<8$.
\item The ratio $\min_ds_d/s_{\min}$ is unbounded: for $M=p_1\cdots p_s$ a product of distinct odd primes and $N=2M$, there is a ring with $s_{\min}=2$ and $\min_ds_d=2^{s+1}$.
\end{enumerate}
\end{proposition}

\begin{proof}
(1) $P=1$ and $h_{t+2}=-h_t$, so $(C_4f)_t=h_t+h_{t+2}=0$; the values $s_d$ follow from Theorem~\ref{thm:full}.

(2) With $g>1$ and $2a\ne N$, the edge relations in the proof of Proposition~\ref{prop:families}(4), over a full period, force a kernel vector to be $g$-periodic in gauge coordinates. Each residue class modulo $g$ has $h$-sum $(2a-N)/g\ne0$, so the sum over one period must vanish. A nonzero ternary vector with zero sum has at least two nonzero entries, and $(1,-1,0,\dots,0)$ repeated $N/g$ times attains $2N/g$. For $N=18$, $a=6$ the missing roots are the nontrivial sixth roots of unity, and for $N=45$, $a=15$ the nontrivial fifteenth roots; the values $s_d$ follow from Theorem~\ref{thm:full}. The statement about $N=8$ is an exhaustive search (Appendix~\ref{app:num}).

(3) On $\Z_M$ take two adjacent markers, $\tilde\varepsilon=(-1,+1^{M-2},-1)$, so $\tilde h=(1,-1^{M-1})$, $\tilde P=1$, $H_{\tilde\varepsilon}(\zeta)=2$ for $\zeta^M=1\ne\zeta$ and $H_{\tilde\varepsilon}(1)=2-M\ne0$. Let $\varepsilon=(\tilde\varepsilon,\tilde\varepsilon)$ on $\Z_{2M}$. Then $P=1$, $h=(\tilde h,\tilde h)$ and $H(x)=H_{\tilde\varepsilon}(x)(1+x^M)$, so $\gcd(H,x^{2M}-1)=x^M+1=\prod_{d'\mid M}\Phi_{2d'}$. For $d=2d'$ with $d'=\prod_{i\in I}p_i$, $s_d=2\prod_{i\notin I}p_i\cdot2^{|I|}\ge2^{s+1}$, with equality only for $d=2M$. On the other hand $h_{j+M}=h_j$, so $e_0-e_M\in\ker C_{2M}$, and no kernel vector has support $1$.
\end{proof}

\begin{problem}[A7$'$]\label{prob:A7}
Find a closed-form lower bound for $s_{\min}$ in terms of the set of missing frequencies, sharper than Lemma~\ref{lem:uncert} and attained by the families of Proposition~\ref{prop:A7}.
\end{problem}

%=====================================================================
\section{Information thresholds}\label{sec:info}

\subsection{The lower bound}

\begin{theorem}[Information bound]\label{thm:B1}
Fix $0<\gamma<2$. For every $N$, every marker configuration and every decoder $\widehat\eta$, if $\eta_0$ is uniform then
\[
  \PP\bigl(\widehat\eta(S_{0:m-1})=\eta_0\bigr)\le 2mN^{-3}+2^{-N}\bigl(2\lfloor\sqrt{6N\ln N}\rfloor+1\bigr)^m .
\]
If $m\le(2-\gamma)N/\log_2N$, the right-hand side tends to $0$; consequently $a_m(\varepsilon)\to1$ uniformly in $\varepsilon$.
\end{theorem}

\begin{proof}
Each $S_t=\sum_jw_t(j)\eta_0(j)$ is a sum of $N$ independent fair signs, so with $u_N=\sqrt{6N\ln N}$ Hoeffding's inequality and a union bound give $\PP(\max_{t<m}|S_t|>u_N)\le2mN^{-3}$. On the complement the record takes at most $(2\lfloor u_N\rfloor+1)^m$ values, and for each value a decoder is correct for at most one colouring, of probability $2^{-N}$. Since $\log_2(2u_N+1)=\frac12\log_2N+O(\log\log N)$, the second term is $2^{-N+m(\frac12\log_2 N+O(\log\log N))}\to0$ in the stated range. If $L_m=1$ the MAP decoder is correct, so $\PP(L_m=1)\to0$.
\end{proof}

The proof allows arbitrary dependence between readings and applies to every marker law, and by data processing to every noisy record. Equivalently, $\Var S_t=N$ for every ring, so $N\le\sum_{t<m}H(S_t)\le m(\frac12\log_2N+O(1))$ for injectivity.

\subsection{The collision sum}
For random markers, write $d=(u-u')/2\in\{0,\pm1\}^N$ for the difference of the gauge coordinates of two colourings, so that $\|d\|_0$ is their Hamming distance. Since $u$ is uniform and independent of the markers, and $u-2d$ is a colouring if and only if $u_j=d_j$ on $\supp d$,
\begin{equation}\label{eq:collsum}
  \E\bigl[(L_m-1)\mathbf 1_G\bigm|P\bigr]=\sum_{0\ne d\in\{0,\pm1\}^N}2^{-\|d\|_0}\,\PP\bigl(G,\ C_md=0\bigm|P\bigr),
\end{equation}
and $\E_\varepsilon a_m\le\PP(G^c)+\E[(L_m-1)\mathbf 1_G]$. By Theorem~\ref{thm:rankprob}, $\PP(G^c)=O_r(N^{-1/2})$, so typical recovery follows if the sum in \eqref{eq:collsum} tends to $0$. The difficulty is that the rows of $C_m$ are consecutive shifts: for even $N$, $P=1$ and $d=(1,\dots,1)$, all $m$ rows test the same equation $\sum_jh_j=0$. Unlike in the classical coin-weighing problem \cite{CantorMills1966}, the weighings cannot be designed.

Put $q_r(m)=2^{-m}$ for $r=0$ and $q_r(m)=(1-\delta_r)^{\lceil m/3\rceil}$ for $r\ne0$, with $\delta_r$ from Lemma~\ref{lem:gauge}.

\begin{theorem}[Single-pattern bound and sparse collisions]\label{thm:B3}
Let the markers be i.i.d.\ with mean $r\in(-1,1)$.
\begin{enumerate}
\item For every nonzero $d\in\{0,\pm1\}^N$, every $m$ and each $P$, $\ \PP(G,\ C_md=0\mid P)\le q_r(m)$.
\item Let $K=\lfloor N/(\log_2N)^2\rfloor$ and $m\ge c_0N/\log_2N$ for a constant $c_0>0$. With probability tending to $1$, no two colourings at Hamming distance at most $K$ have the same record $S_{0:m-1}$.
\end{enumerate}
\end{theorem}

\begin{proof}
(1) By \eqref{eq:Rm}, $C_md=R_m(d)h$, and the rows of $R_m(d)$ are iterates of $\mathsf T_P^{-1}$ applied to $d$. If they are linearly dependent, Lemma~\ref{lem:krylov} shows that all iterates lie in their span, so $C_md=0$ implies $C_Nd=0$, which is impossible on $G$. Otherwise $R_m(d)$ has $m$ pivot columns $J$, and once the signs outside $J$ are fixed at most one assignment of $\tilde h_J$ solves the equation. For $r=0$ the signs are i.i.d.\ fair (Lemma~\ref{lem:gauge}), which gives $2^{-m}$. For $r\ne0$, a greedy choice gives at least $\lceil m/3\rceil$ pairwise non-adjacent indices $J'\subseteq J$; the columns $J'$ remain independent, and Lemma~\ref{lem:gauge}(3) gives $(1-\delta_r)^{\lceil m/3\rceil}$.
(2) There are $\sum_{k\le K}\binom Nk2^k=2^{O(K\log\log N)}=2^{o(m)}$ patterns with $\|d\|_0\le K$, and $q_r(m)2^{o(m)}\to0$.
\end{proof}

\subsection{Structured patterns}

The next result shows that for dense patterns the bound $q_r(m)$ cannot be improved to anything like $N^{-cm}$, even on $G$. We use a tail version of Theorem~\ref{thm:rankprob}: \emph{if, after an arbitrary prefix of $\tilde h$ is frozen, $n'\asymp N$ consecutive fair signs remain free, then $\PP(G^c\mid\text{prefix},P)=O(N^{-1/2}+(\log N)^4/N)$.} The proof is that of Theorem~\ref{thm:rankprob}: for a root of order $d$ one keeps $\min(\varphi(d),n')$ consecutive powers, which are linearly independent, and for small orders two residue classes inside the free block.

\begin{proposition}[Contiguous block]\label{prop:block}
Let $r=0$, $m=\lceil(2+\gamma)N/\log_2N\rceil$, $L=2\lfloor N/4\rfloor$ and $d^{(L)}=\mathbf 1_{[0,L)}$. For each $P$,
\[
  \PP\bigl(G,\ C_md^{(L)}=0\bigm|P\bigr)=(1-o(1))\sqrt{\frac2{\pi L}}\;2^{-(m-1)} .
\]
\end{proposition}

\begin{proof}
Since $L+m-1<N$, $(C_md^{(L)})_t=\sum_{k=t}^{t+L-1}h_k$ involves no wrap-around, and $C_md^{(L)}=0$ if and only if $\sum_{k<L}h_k=0$ and $h_{L+t}=h_t$ for $0\le t\le m-2$. The probability is $\binom L{L/2}2^{-L}\cdot2^{-(m-1)}$. The last $N-L-m+1\sim N/2$ signs are free, so adding $G$ costs a factor $1-o(1)$ by the tail lemma.
\end{proof}

This pattern carries the weight $2^{-L}$ in \eqref{eq:collsum}, so it is harmless there; what it shows is that the shift structure has to be used together with the weights. A pattern $d$ is \emph{near-periodic} with step $p$ and sign $\sigma$ if the residual $(I-\sigma\mathsf T_P^{-p})d$ is sparse. Since $(\mathsf T_P^{-p}d)_k=d_{k-p}$ for $k\ge p$, such patterns satisfy $d_k=\sigma d_{k-p}+\delta_k$ for $p\le k<N$ with few nonzero $\delta_k$. Let
\[
  \mathcal D_{\rm per}(P_0,K)=\Bigl\{d\ne0:\ \exists\,1\le p\le P_0,\ \sigma=\pm1,\ \bigl\|(I-\sigma\mathsf T_P^{-p})d\bigr\|_0\le K\Bigr\}.
\]
(Replacing $\mathsf T_P^{-p}$ by $\mathsf T_P^{p}$ gives the same set.)

\begin{proposition}[Near-periodic patterns]\label{prop:nearper}
Let the markers be i.i.d.\ with mean $r\in(-1,1)$ and $K=\lfloor N/(\log_2N)^2\rfloor$.
\begin{enumerate}
\item \emph{(Unweighted.)} If $m\ge c_0N/\log_2N$, then for each $P$
\[
  \PP\bigl(G,\ \exists\, d\in\mathcal D_{\rm per}(K,K):\ C_md=0\bigm|P\bigr)\le q_r(m)\,2^{o(m)}\to0 .
\]
\item \emph{(Weighted, steps up to $m$.)} If $m=\lceil(2+\gamma)N/\log_2N\rceil$ with $\gamma>0$ fixed, then for each $P$
\[
  \sum_{d\in\mathcal D_{\rm per}(m,K)}2^{-\|d\|_0}\,\PP\bigl(G,\ C_md=0\bigm|P\bigr)\le q_r(m)\,2^{o(m)}\to0 .
\]
\end{enumerate}
\end{proposition}

\begin{proof}
Fix $p$ and $\sigma$. A pattern is determined by its first $p$ entries and by the residual entries $\delta_k\in\{0,\pm1,\pm2\}$, $p\le k<N$.

(1) For $p\le K$ there are at most $3^{p}\sum_{w\le K}\binom Nw4^w$ patterns. Summing over $p\le K$ and $\sigma$ gives $|\mathcal D_{\rm per}(K,K)|\le4K\,3^K(4eN/K)^K=2^{O(N\log\log N/(\log N)^2)}=2^{o(m)}$; apply Theorem~\ref{thm:B3}(1).

(2) Split $\{0,\dots,N-1\}$ into the $p$ progressions $A_s=\{s+qp\}$, each of length at least $\lfloor N/p\rfloor$. Fix the set $E$ of nonzero residuals, $|E|=w\le K$, and their values. At most $w$ progressions meet $E$; on each of them the initial value $d_s\in\{0,\pm1\}$ determines the progression, and its weight is at most $1$, so the factor is at most $3$. On a progression that avoids $E$, $d_{s+qp}=\sigma^qd_s$, so $d_s=0$ contributes $1$ and $d_s=\pm1$ contributes $2\cdot2^{-|A_s|}$. Hence
\[
  \sum_{\|(I-\sigma\mathsf T_P^{-p})d\|_0\le K}2^{-\|d\|_0}\ \le\ \Bigl(\sum_{w\le K}\binom Nw4^w\Bigr)\,3^K\,\bigl(1+2^{1-\lfloor N/p\rfloor}\bigr)^p .
\]
For $p\le m$, $\lfloor N/p\rfloor\ge(\frac1{2+\gamma}-o(1))\log_2N$, so $\log_2(1+2^{1-\lfloor N/p\rfloor})^p\le m\,N^{-1/(2+\gamma)+o(1)}=o(m)$. Summing over $p\le m$ and $\sigma$, the total weight is $2^{o(m)}$; apply Theorem~\ref{thm:B3}(1).
\end{proof}

Part (2) cannot be obtained from part (1) by counting alone: for steps $p$ close to $m$ the factor $3^p$ for the initial values is as large as $3^m$, and the weights $2^{-\|d\|_0}$ are essential. The following proposition shows that what remains is hard, and excludes one more family.

\begin{proposition}[Dense patterns]\label{prop:counter}
Let $r=0$, $m\asymp N/\log N$ and $K=\lfloor N/(\log_2N)^2\rfloor$.
\begin{enumerate}
\item There is a pattern $d$ with $\|d\|_0>K$ and $\|(I-\sigma\mathsf T_P^{-s})d\|_0>K$ for all $1\le s\le m$ and $\sigma=\pm1$, such that for each $P$
\[
  \log_2\PP\bigl(G,\ C_md=0\bigm|P\bigr)=-m+o(m).
\]
So on the complement of the sparse and near-periodic patterns there is no uniform bound of the form $N^{-cm}$.
\item Fix $p,A,k$. The number of ternary words that satisfy a recurrence $d_j=\sum_{s=1}^pa_sd_{j-s}$ ($p\le j<N$) with integers $|a_s|\le A$, except at at most $k$ positions, is at most
\[
  (2A+1)^p\,3^p\sum_{i\le k}\binom Ni3^i .
\]
If $p\log(3(2A+1))+k\log(eN/k)=o(m)$, the probability that one of them satisfies $C_md=0$ on $G$ is at most $2^{-m+o(m)}$.
\end{enumerate}
\end{proposition}

\begin{proof}
(1) Let $p=2K+1$. A uniformly random word $z\in\{\pm1\}^p$ disagrees with each of its cyclic shifts by $1\le s\le K$, and with their negatives, in $p/2$ positions on average, and changing one letter changes each count by at most $2$; by the bounded-differences inequality and a union bound some $z$ disagrees in at least $p/4$ positions with all of them. Let $\ell=2\lfloor N/(4p)\rfloor$, $L=p\ell$, and $d_j=z_{j\bmod p}$ for $j<L$, $d_j=0$ otherwise. For $s\le K$ the residual has more than $(\ell-1)p/4>K$ nonzero entries inside the block; for $K<s\le m$ the first $s$ nonzero entries of $d$ are compared with zeros, so the residual has at least $s>K$ nonzero entries; this covers multiples of $p$ as well.
Consider the event that every residue class modulo $p$ of $(h_0,\dots,h_{L-1})$ sums to zero, and $h_{L+t}=h_t$ for $0\le t<m-1$. Then every window $(h_t,\dots,h_{t+L-1})$, $t<m$, is a cyclic shift of the first, and since $p\mid L$ its residue-class sums still vanish, so $C_md=0$. The probability is $[2^{-\ell}\binom\ell{\ell/2}]^p\,2^{-(m-1)}=2^{-m-o(m)}$, since $p\log\ell=o(m)$. About $N/2$ signs remain free, so $G$ costs a factor $1-o(1)$; Theorem~\ref{thm:B3}(1) gives the matching upper bound.
(2) A word is reconstructed from the coefficients, its first $p$ entries, the exceptional positions and the values there; then apply Theorem~\ref{thm:B3}(1).
\end{proof}

The counterexample in (1) satisfies a short recurrence (with $p=2K+1$, $A=1$ and $O(p)$ exceptions), so it is covered by (2), and its own weighted contribution to \eqref{eq:collsum} tends to $0$. What is missing is a bound for the weighted sum over the remaining patterns.

\subsection{A Fourier lemma, and why it does not suffice}

\begin{lemma}\label{lem:fourier}
Let $r=0$, $d\in\Z^N$, $G_m(d)=R_m(d)R_m(d)^\top$, and $\|x\|_{\R/\Z}=\operatorname{dist}(x,\Z)$. Then
\[
  \PP\bigl(C_md=0\bigm|P\bigr)\le I(d):=\int_{[-\frac12,\frac12]^m}\exp\Bigl(-2\sum_{k=0}^{N-1}\bigl\|(R_m(d)^\top\phi)_k\bigr\|_{\R/\Z}^2\Bigr)\,d\phi .
\]
If $\det G_m(d)>0$, the part of the integral over $\mathcal U_d=\{\phi:\|R_m(d)^\top\phi\|_\infty\le\frac12\}$ is at most $(\pi/2)^{m/2}(\det G_m(d))^{-1/2}=\prod_{t<m}(\pi/(2\sigma_t^2))^{1/2}$, where $\sigma_t^2$ is the squared distance from the $t$-th row of $R_m(d)$ to the span of the previous rows.
\end{lemma}

\begin{proof}
By orthogonality of characters on $\Z^m$ and independence of the $\tilde h_k$,
$\PP(R_m(d)\tilde h=0)=\int_{[-1/2,1/2]^m}\prod_k\cos(2\pi(R_m(d)^\top\theta)_k)\,d\theta$. Take absolute values. Since $R_m(d)$ is an integer matrix, shifting one $\theta_t$ by $\frac12$ changes every argument by a half-integer, which preserves $|\cos(2\pi\,\cdot)|$; so the integrand has period $\frac12$ in each variable, and the substitution $\phi=2\theta$ gives $\int\prod_k|\cos(\pi(R_m(d)^\top\phi)_k)|\,d\phi$. Finally $|\cos\pi y|\le\exp(-2\|y\|_{\R/\Z}^2)$, because $\ln\cos(\pi y)+2y^2\le0$ for $|y|\le\frac12$. On $\mathcal U_d$ the exponent is $-2\phi^\top G_m(d)\phi$; extend the integral to $\R^m$.
\end{proof}

If one assumes $\det G_m(d)\approx\|d\|_0^m$ for typical patterns, the origin term summed with the weights of \eqref{eq:collsum} is about $\sum_k\binom Nk(\pi/(2k))^{m/2}\approx2^N(\pi/N)^{m/2}$, which tends to $0$ exactly when $m>(2+o(1))N/\log_2N$. This is the heuristic behind the main conjecture. The lemma cannot prove it, however: since $\|x\|_{\R/\Z}\le\frac12$, the integrand is at least $e^{-N/2}$, so $I(d)\ge e^{-N/2}$ for every $d$. The sparse, near-periodic and short-recurrence patterns, together with all patterns whose shift rank is below $m$ (at most $\sum_{j<m}\binom Nj3^j=2^{o(N)}$ of them), carry total weight $2^{o(N)}$, so the remaining set $\mathcal R$ satisfies
\[
  \sum_{d\in\mathcal R}2^{-\|d\|_0}I(d)\ge\bigl(2^N-2^{o(N)}\bigr)e^{-N/2}\longrightarrow\infty .
\]
Any proof of the conjecture must therefore bound the true probabilities $\PP(G,C_md=0\mid P)$ on $\mathcal R$, or bound the probability of a non-trivial fibre directly.

\subsection{The main conjecture and what is known}

\begin{conjecture}[Typical recovery threshold]\label{conj:B4}
Let the markers be fair and $\gamma>0$. If $m\ge(2+\gamma)N/\log_2N$, then $a_m(\varepsilon)\to0$ in probability.
\end{conjecture}

By Theorem~\ref{thm:B3}, Propositions~\ref{prop:nearper} and~\ref{prop:counter}(2), and \eqref{eq:collsum}, it suffices to show that the weighted collision sum over the remaining patterns tends to $0$. A rigorous upper bound of order $N/2$ follows from Section~\ref{sec:stab}:

\begin{corollary}\label{cor:LPbool}
Let the markers be fair and $m=N/2+s_N$ with $s_N/\sqrt N\to\infty$. Then $a_m(\varepsilon)\to0$ in probability. Hence $T_{\rm bool}\le N/2+\omega(\sqrt N)$.
\end{corollary}

\begin{proof}
If the box-constrained problem has the unique solution $\eta_0$, the Boolean problem has too, so $a_m\le1-U_m$; apply Theorem~\ref{thm:C5}(1).
\end{proof}

For worst-case injectivity, a first-moment count suggests a larger constant: there are $3^N$ ternary patterns without weights, and $3^N N^{-m/2}\approx1$ at $m=2\log_23\,N/\log_2N$.

\begin{conjecture}[Worst-case constant]\label{conj:worst}
For fair markers, on the event $G$, $T_{\rm inj}=(2\log_23+o(1))\,N/\log_2N$ in probability.
\end{conjecture}

This conjecture rests only on the first-moment heuristic; the data for $N\le18$ (Appendix~\ref{app:num}) cannot separate it from $N/2$.

%=====================================================================
\section{Stability, precision and algorithms}\label{sec:stab}

\subsection{The spectrum of the full record}

\begin{proposition}[Twisted spectral decomposition]\label{prop:C1}
For every marker configuration:
\begin{enumerate}
\item $C_N$ is a real symmetric Hankel-type (nega)circulant matrix. It maps $\operatorname{span}\{v_\zeta,v_{\bar\zeta}\}$ to itself by $\begin{psmallmatrix}0&\overline{H(\zeta)}\\H(\zeta)&0\end{psmallmatrix}$ for non-real $\zeta\in\Omega_P$, and $C_Nv_{\pm1}=H(\pm1)v_{\pm1}$. Hence the singular values of $W_N$ are $\{|H(\zeta)|:\zeta\in\Omega_P\}$ with multiplicity, and its eigenvalues are $\pm|H(\zeta)|$ and $H(\pm1)$.
\item If $G$ holds, $\eta_0=D_hC_N^{-1}S_{0:N-1}$ is computed in $O(N\log N)$ operations by a twisted FFT. In model G with $K$ full periods, the signed average $\bar Y_t=K^{-1}\sum_{k<K}P^kY_{t+kN}$ gives an error $e=\widehat\eta-\eta_0$ with the same variance at every site,
\[
  \Var e_j=\frac{\sigma^2}{KN}\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}\qquad(0\le j<N).
\]
\item For adversarial errors, $\sup_{\|\xi\|_\infty\le\tau}\|e\|_\infty=\tau\|g\|_1\le\tau\bigl(\sum_\zeta|H(\zeta)|^{-2}\bigr)^{1/2}$, where $g$ is the first row of $C_N^{-1}$.
\item If $\gcdH=\Phi_1$ (or $\Phi_2$), only the pair $\{\pm h\}$ (or $\{\pm((-1)^jh_j)_j\}$) collides; every other colouring is recovered in $O(N\log N)$ operations by the pseudo-inverse followed by a one-dimensional correction, and its record lies at distance at least $2\sqrt{1-1/N}\,\min\{|H(\zeta)|:\zeta\in\Omega_P,\ H(\zeta)\ne0\}$ from the records of all other colourings.
\end{enumerate}
\end{proposition}

\begin{proof}
(1) By \eqref{eq:Cv}, $C_Nv_\zeta=H(\zeta)v_{\bar\zeta}$ and $C_Nv_{\bar\zeta}=\overline{H(\zeta)}v_\zeta$, since $H$ has real coefficients and $\bar\zeta=\zeta^{-1}$. For non-real $\zeta\in\Omega_P$ the vectors $v_\zeta,v_{\bar\zeta}$ are orthogonal, because $\sum_j\zeta^{2j}=(P^2-1)/(\zeta^2-1)=0$. $D_h$ is orthogonal.
(2) $C_N^2v_\zeta=|H(\zeta)|^2v_\zeta$, so $C_N^{-2}=\sum_\zeta|H(\zeta)|^{-2}v_\zeta v_\zeta^*$ has constant diagonal $N^{-1}\sum_\zeta|H(\zeta)|^{-2}$. The averaged noise has covariance $(\sigma^2/K)I$ and $e=D_hC_N^{-1}\bar\xi$.
(3) $C_N^{-1}$ is again of Hankel type, so its rows are signed shifts of $g$ and all have $\ell_1$-norm $\|g\|_1\le\sqrt N\|g\|_2=\sqrt N(C_N^{-2})_{00}^{1/2}$.
(4) For $\Phi_1$, $\ker W_N=\operatorname{span}(h)$, so $W_N\eta=W_N\eta'$ with $\eta\ne\eta'$ forces $\eta-\eta'=\pm2h$. In gauge coordinates $u=u_\perp+c\mathbf 1$, and $u_\perp$ takes two values; $c=-(\max u_\perp+\min u_\perp)/2$ recovers $u$ unless $u_\perp$ is constant. For a difference $\delta\in\{0,\pm2\}^N$ of support $k$ with $\delta\ne\pm2h$, its component orthogonal to $h$ has squared norm $4k-(\delta\cdot h)^2/N\ge4k(1-k/N)\ge4(1-1/N)$ if $k<N$, and at least $16(1-1/N)$ if $k=N$; the case $\Phi_2$ is the same with $((-1)^jh_j)_j$ in place of $h$.
\end{proof}

\subsection{Conditioning of deterministic rings}

\begin{theorem}[Extremal conditioning]\label{thm:C2}
\begin{enumerate}
\item \emph{(Lower bound.)} Let $\zeta\in\Omega_P$ have order $d$ and $H(\zeta)\ne0$. If $d\in\{1,2\}$ then $|H(\zeta)|\ge1$, and $|H(\zeta)|\ge2$ for even $N$. If $d\ge3$, put $k=\varphi(d)/2$; then $|H(\zeta)|\ge1$ for $k=1$, and
\[
  |H(\zeta)|\ge\Bigl(\frac{\sqrt{2(k-1)}}{N}\Bigr)^{k-1}\qquad(k\ge2).
\]
In particular $\sigma_{\min}(W_N)\ge e^{-(1/4+o(1))N\ln N}$ for every full-rank ring.
\item \emph{(Superpolynomially small.)} For $N=2^\ell$, $P=-1$ and $H(z)=\prod_{j<\ell}(1-z^{2^j})$ (Thue--Morse prefix signs), the ring has full rank and $|H(e^{i\pi/N})|\le\pi^\ell2^{-\ell(\ell+1)/2}$.
\item \emph{(Exponentially small.)} For every sufficiently large prime $p$ there is a full-rank ring with $N=3p$, $P=1$ and $0<\sigma_{\min}(W_N)\le Cp\,2^{-p/2}$. Hence along these $N$, $\sigma_{\min}\le e^{-cN}$ for every $c<(\ln2)/6$, and the condition number grows exponentially.
\item \emph{(Leakage.)} Let $\zeta\in\Omega_P$ be non-real of order $d$, $L=d/\gcd(d,2)$, and $E_\zeta=D_h\operatorname{span}_\R\{\Re v_\zeta,\Im v_\zeta\}$, the plane of the singular value $|H(\zeta)|$. For every difference $\delta\eta=\eta'-\eta\ne0$ of colourings,
\[
  \frac{\|\Pi_{E_\zeta}\delta\eta\|_2^2}{\|\delta\eta\|_2^2}\le K_L:=\max_{1\le s\le L}\frac{2}{Ls}\Bigl(\frac{\sin(\pi s/(2L))}{\sin(\pi/(2L))}\Bigr)^2,
\]
and the bound is sharp. $K_L=1$ exactly for the crystallographic orders $d\in\{3,4,6\}$; for all other orders $K_L\le K_4=(3+2\sqrt2)/6\approx0.9714$, attained at $d=8$, and $K_L\to\max_{0<\beta\le1}\frac{8\sin^2(\pi\beta/2)}{\pi^2\beta}\approx0.9226$ as $L\to\infty$.
\end{enumerate}
\end{theorem}

So at least $2.86\%$ of the energy of any colouring difference leaks out of a singular plane of non-crystal\-lographic order, and asymptotically at least $7.74\%$. A colouring difference never lies in the plane of a single small singular value of non-crystallographic order, although a cyclotomic factor can make several conjugate planes vanish at once (Theorem~\ref{thm:full}).

\begin{proof}
(1) All conjugates $\zeta^a$, $a\in(\Z/d)^\times$, lie in $\Omega_P$ (for $P=-1$, $d$ is even and $a$ odd), and the norm $\prod_a H(\zeta^a)$ is a nonzero integer. Group the conjugates into $k$ complex-conjugate pairs. By Parseval, $\sum_{\zeta\in\Omega_P}|H(\zeta)|^2=N\|h\|_2^2=N^2$, so the other $k-1$ pairs satisfy $\sum|H|^2\le N^2/2$, and the AM--GM inequality bounds their product. For $d\le2$, $H(\pm1)\equiv N\pmod2$.
(2) The product expands to $\sum_{k<N}(-1)^{s_2(k)}z^k$, where $s_2$ is the binary digit sum, so all coefficients are $\pm1$ and $h_0=1$; choosing $\varepsilon_{N-1}$ makes $P=-1$. The zeros of $1-z^{2^j}$ satisfy $z^N=1$, so none lies in $\Omega_{-1}$. Finally $|1-e^{i\pi2^j/N}|\le\pi2^j/N$.
(3) Let $\zeta=e^{2\pi i/p}$. The $2^{p-1}$ sums $\sum_ja_j\zeta^j$ with $a\in\{0,1\}^p$, $a_0=0$, are distinct (a difference divisible by $\Phi_p$ with zero constant term and degree $<p$ vanishes), and they lie in a square of side $2p$. Cutting it into fewer than $2^{p-1}$ squares of side $O(p2^{-p/2})$, two sums share a square, which gives $v\in\{0,\pm1\}^p$ with $v_0=0$ and $0<|\sum_jv_j\zeta^j|\le Cp2^{-p/2}$. For each $j<p$ choose $h_j,h_{j+p},h_{j+2p}\in\{\pm1\}$ with sum $1+2v_j\in\{-1,1,3\}$. Then $H(\zeta)=2\sum_jv_j\zeta^j\ne0$ and $H(1)$ is odd. The remaining possible orders are $3$ and $3p$. In the group $j=0$ (sum $1$) the single minus sign has three possible positions, and for a primitive root $\lambda$ of order $3$ or $3p$ the three choices give three different values of $H(\lambda)$, because $\lambda^p$ is a primitive cube root of unity. Each of the two orders excludes at most one position, so one position avoids both, and $\gcdH=1$. Flip the global sign if necessary and set $\varepsilon_j=h_jh_{j+1}$. By Parseval $\sigma_{\max}\ge\sqrt N$.
(4) Write $u=D_h\delta\eta/2\in\{0,\pm1\}^N$ with $\|u\|_0=k$. Since $v_\zeta,v_{\bar\zeta}$ are orthonormal (Proposition~\ref{prop:C1}), the projection onto the plane is $2|\sum_ju_j\zeta^j|^2/(Nk)$ of the energy. Modulo $\pi$ the directions of $\zeta^j$ form $L$ equally spaced lines, each used $M=N/L$ times. For a fixed direction $\theta$ of the resultant, the best signs make all projections positive and the best support takes the $k$ largest values of $|\cos(\arg\zeta^j-\theta)|$. Between consecutive multiples of $M$ the projected sum is affine in $k$, so its square divided by $k$ is convex and the maximum is attained at $k=Ms$; then the $s$ chosen lines are consecutive and the centred $\theta$ gives the geometric sum in $K_L$. The values $K_2=K_3=1$ and $K_4=(3+2\sqrt2)/6$ are direct, the limit is a Riemann sum, and for $L\ge5$, $K_L\le0.9226\cdot[(\pi/10)/\sin(\pi/10)]^2<0.954$. In particular, a difference of colourings can lie in $E_\zeta$ only if $L\le3$, i.e.\ $d\in\{3,4,6\}$.
\end{proof}

The gap between the lower bound $e^{-(1/4+o(1))N\ln N}$ in (1) and the construction $e^{-cN}$ in (3) is an open problem.

\subsection{Random rings are well conditioned}

\begin{theorem}[Random markers]\label{thm:C3}
Let the markers be i.i.d.\ with fixed mean $r\in(-1,1)$, and fix $P$.
\begin{enumerate}
\item $\sigma_{\max}(W_N)=O_r(\sqrt{N\ln N})$ with probability tending to $1$.
\item For every fixed $0<s\le1$, $\ \limsup_{N\to\infty}\PP(\sigma_{\min}(W_N)\le s\mid P)\le C_rs^2$. Hence $\sigma_{\min}^{-1}=O_{\PP}(1)$ on $G$.
\item On $G$, $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}=O_{\PP}(\ln N)$ and $\kappa(W_N)=O_{\PP}(\sqrt{N\ln N})$.
\item If $r=0$ and either $P=1$, or $P=-1$ and $N$ is odd, then $\PP(\sigma_{\min}(W_N)>t)\to e^{-t^2/2}$ for every $t\ge0$.
\item Quantitatively, $\PP(\sigma_{\min}(W_N)\le N^{-3}\mid P)=O_r(N^{-1/8+o(1)})$.
\end{enumerate}
\end{theorem}

\begin{proof}
(1) $e_j=h_j-rh_{j-1}$ is a bounded martingale difference sequence and $(1-rz)H(z)=h_0+\sum_{j=1}^{N-1}e_jz^j-rh_{N-1}z^N$, with $|1-r\zeta|\ge1-|r|$. Apply the Azuma inequality to the real and imaginary parts and a union bound over $\Omega_P$.

(2) Use $\tilde h$ and colour $\Z_N$ with three classes of pairwise non-adjacent indices. Freezing two classes leaves conditionally independent signs, each with both values of probability at least $\delta_r$, so $|\E e^{iu\tilde h_j}|\le\exp(-c_r\sin^2u)$. For vectors $v_j\in\R^2$, choosing the class that maximises $\sum_j\sin^2\langle t,v_j\rangle$ gives
\[
  \Bigl|\E\exp\Bigl(i\Bigl\langle t,\sum_j\tilde h_jv_j\Bigr\rangle\Bigr)\Bigr|\le\exp\Bigl[-c'_r\sum_j\sin^2\langle t,v_j\rangle\Bigr].
\]
For non-real $\zeta$ put $v_j=(\Re\zeta^j,\Im\zeta^j)$; then $\sum_jv_jv_j^\top=(N/2)I$, so for $|t|\le1$ the right side is at most $e^{-c_rN|t|^2}$. The two-dimensional smoothing inequality
\[
  \sup_z\PP(|H(\zeta)-z|\le s)\le Cs^2\int_{|t|\le1/s}|\phi_\zeta(t)|\,dt,
\]
proved with the kernel $\prod_{i=1,2}(\sin(x_i/4)/(x_i/4))^2$ \cite{Esseen1966}, gives the bound $C_rs^2/N$ for every non-real root and $s\ge1$, and the one-dimensional version gives $C_rs/\sqrt N$ for the real roots. For fixed $0<s<1$ and order $d\to\infty$, the lines spanned by the $v_j$ equidistribute, and on the compact set $1\le|t|\le1/s$ the average $N^{-1}\sum_j\sin^2\langle t,v_j\rangle$ converges uniformly to $\frac1{2\pi}\int_0^{2\pi}\sin^2(|t|\cos\theta)\,d\theta$, which has a positive minimum there. So the roots of order $d>D_s$ contribute $C_rs^2+o(1)$ in total, the $O_s(1)$ non-real roots of order at most $D_s$ contribute $O_{r,s}(1/N)$, and the real roots $O_r(N^{-1/2})$.

(3) Let $A(t)=\#\{\zeta:|H(\zeta)|\le t\}$. By (2), $\E A(1)=O_r(1)$, and for $t\ge1$ the expected number of non-real roots with $|H|\le t$ is at most $\min(N,C_rt^2)$. Summing dyadically over $t=1,2,4,\dots,\sqrt N$ gives $\E\sum_\zeta\min(1,|H(\zeta)|^{-2})=O_r(\ln N)$, and on $G$ the roots with $|H|<1$ add at most $A(1)\sigma_{\min}^{-2}=O_{\PP}(1)$. Conditioning on $G$ preserves these statements because $\PP(G)\to1$.

(4) By Lemma~\ref{lem:gauge}, for $r=0$ the sequence $\tilde h$ is i.i.d.\ fair, and for $P=1$ the singular values of $W_N$ are those of the circulant matrix generated by $\tilde h$. The limit is the Rayleigh law for random circulant matrices \cite[Cor.~1.3(iii)]{BarreraManrique2022}; the normalisation follows from $\E|H(\zeta)|^2=N$ for the $N/2$ asymptotically independent complex values. For odd $N$ and $P=-1$, $\Omega_{-1}=-\Omega_1$ and $H(-z)$ has the i.i.d.\ coefficients $(-1)^j\tilde h_j$.

(5) Take $D=N^{1/4}$. Real roots must vanish exactly, with probability $O_r(N^{-1/2})$. For $3\le d\le D$, freeze everything except the pairs $(\tilde h_{qd},\tilde h_{qd+1})$ in two separated intervals; these pairs are conditionally independent, each with all four values of probability at least $c_r>0$, and the lattice $\Z+\Z\zeta$ has minimal distance at least $\min(1,|\Im\zeta|)\gtrsim d^{-1}\gg N^{-3}$, so a two-dimensional local limit theorem bounds the probability by $O_r(d/N)$. For $d>D$, keep one index for each distinct nonzero value of $|\cos(2\pi j/d)|$ among the first $\min(d,N)$ indices (at least $d/8-1$ values), then a non-adjacent third of them. Since $\cos a+\cos b=2\cos\frac{a+b}2\cos\frac{a-b}2$ and $\cos a-\cos b=-2\sin\frac{a+b}2\sin\frac{a-b}2$, the values $\pm\Re\zeta^j$ are pairwise separated by $\gtrsim d^{-2}$. Representing each kept sign as an activated fair sign with probability $2\delta_r$, Hal\'asz's inequality \cite{Halasz1977} for separated coefficients (in the form of \cite[Thm.~16]{DiakonikolasServedio2009}; see also \cite[Thm.~6.1]{NguyenVu2013}) bounds the probability of an interval of length $N^{-3}$ by $O_r(d^{-3/2})$. Summing over the at most $d$ roots of each order $d\mid2N$ gives $O_r(\tau(2N)D^{-1/2})=N^{-1/8+o(1)}$.
\end{proof}

Theorem~\ref{thm:C3}(4) is not available for $r\ne0$, nor for even $N$ with $P=-1$. Numerically (Appendix~\ref{app:num}) the mean of $\sigma_{\min}$ for $r=0.4$ and $r=0.7$ matches the heuristic law $\PP(\sigma_{\min}>t)\approx\exp\bigl(-\frac{1+r^2}{2(1-r^2)}t^2\bigr)$, in which $\frac{1+r^2}{1-r^2}$ is the long-run variance of the stationary Markov chain $h$.

\subsection{Finite precision}

\begin{theorem}[Precision]\label{thm:C4}
\begin{enumerate}
\item \emph{(Converse.)} Fix $0\le\alpha<\frac12$ and any marker configuration. In model Q with $\Delta=N^\alpha$, or model G with $\sigma=N^\alpha$, if $R_{m-1}=o(N)$ or the probability of recovering the whole colouring tends to $1$, then
\[
  m\ge\Bigl(\frac{2}{1-2\alpha}-o(1)\Bigr)\frac N{\log_2N}.
\]
In model G with any number of periods, exact recovery with probability tending to $1$ requires $m/\sigma^2\to\infty$.
\item \emph{(Sparse achievability.)} Let $r=0$, fix $P$, and let $s=\lfloor c\,m/\ln^4(2N)\rfloor$. With probability at least $1-N^{-2}$, $\|C_mx\|_2^2\ge\frac12m\|x\|_2^2$ for every $x$ with $\|x\|_0\le s$. On this event, for $m\asymp N/\log N$, $\sigma=N^\alpha$ and fixed $0\le\alpha<\frac12$, the probability that the maximum-likelihood decoder in model G prefers a colouring at Hamming distance $1\le k\le s$ from the truth tends to $0$; and in model Q no colouring at distance $\Delta^2/2<k\le s$ falls into the same bins as the truth.
\item \emph{(Central-limit barrier.)} Let $\eta_0$ be uniform, the markers arbitrary, and use $Q^*_\Delta$.
\begin{enumerate}
\item If $\Delta/\sqrt N\to\infty$, then $R_\infty=N-o(N)$. If moreover $\Delta^2\ge8N(\ln N+\ln\ln N+\omega_N)$ with $\omega_N\to\infty$, the whole record is zero with probability tending to $1$.
\item If $\Delta/\sqrt N\to c>0$, then $\liminf_{N}R_\infty/N\ge\max(0,1-H_c)$, where $H_c=H(\lfloor Z/c+\frac12\rfloor)$ in bits and $Z\sim\mathcal N(0,1)$. The bound is positive if and only if $c>c_*\approx2.4216195$.
\item For every $N$ and $\Delta=c\sqrt N$, $R_\infty\ge(1-\bar h(c))N$, where with $\rho=e^{-c^2/8}$ and $\mu=2\rho/(1-\rho)$,
\[
  \bar h(c)=(1+\mu)\log_2(1+\mu)-\mu\log_2\mu+\mu .
\]
$\bar h(c)<1$ if and only if $c>4.35691\ldots$; $c\ge4.357$ suffices.
\end{enumerate}
\end{enumerate}
\end{theorem}

\begin{proof}
(1) In model Q let $J_t=Y_t/\Delta$. Since $\Var S_t=N$ and the rounding error is at most $\frac12$, $\operatorname{sd}J_t\le\sqrt N/\Delta+\frac12$. Adding an independent uniform variable on $[-\frac12,\frac12]$ turns $H(J_t)$ into a differential entropy, which the Gaussian bound controls:
\[
  H(J_t)\le\tfrac12\log_2\bigl(2\pi e[(\sqrt N/\Delta+\tfrac12)^2+\tfrac1{12}]\bigr)=(\tfrac12-\alpha)\log_2N+O(1).
\]
In model G, $\Var Y_t=N+\sigma^2$ and the noise is independent, so $I(\eta_0;Y_{0:m-1})\le\frac m2\log_2(1+N/\sigma^2)$. Both bounds combine with $N-R_{m-1}=I(\eta_0;Y_{0:m-1})$, and with Fano's inequality for the error probability. For the second statement, reveal all colours but one to the decoder: the remaining colour is observed through $m$ independent Gaussian readings with known signs, and the optimal error is $\Phi(-\sqrt m/\sigma)$.

(2) For $P=1$ this is the restricted isometry property of partial random circulant matrices \cite[Thms.~3.1, 4.1]{KrahmerMendelsonRauhut2014} with isometry constant $\frac12$ and failure probability $N^{-2}$. For $P=-1$ put $g_j=\omega^{-j}\tilde h_j$ with $\omega^N=P$, $|\omega|=1$; then $C_mx$ becomes an ordinary partial circulant applied to a modulated, reflected copy of $x$, multiplied on both sides by fixed unitary diagonal matrices. These operations preserve the Frobenius and operator norms and the covering numbers used in \cite{KrahmerMendelsonRauhut2014}, so the proof applies verbatim. A competitor at distance $k$ differs from the truth by $2C_md$ with $\|d\|_2^2=k$, so in model G it wins with probability at most $\exp(-mk/(4\sigma^2))$, and $\sum_{1\le k\le s}\binom Nke^{-mk/(4\sigma^2)}=o(1)$ in the stated range. In model Q, equal bins force $\|2C_md\|_2^2<m\Delta^2$, i.e.\ $k<\Delta^2/2$.

(3) Let $J^*_t=Q^*_\Delta(S_t)/\Delta$. Then $|J^*_t|\ge k$ if and only if $|S_t|\ge(k-\frac12)\Delta$, and $(k-\frac12)^2\ge k/4$ for $k\ge1$, so Hoeffding's inequality gives $\PP(|J^*_t|\ge k)\le2\rho^k$ when $\Delta=c\sqrt N$. Hence $\E|J^*_t|\le\mu$ and $\PP(J^*_t\ne0)\le2\rho\le\mu$. A geometric law maximises entropy on $\Z_{\ge0}$ for a given mean, and its entropy increases with the mean, so $H(J^*_t)\le H(|J^*_t|)+\PP(J^*_t\ne0)\le\bar h(c)$. Since $Y_{t+N}=PY_t$, $H(Y_{0:\infty})\le\sum_{t<N}H(J^*_t)\le N\bar h(c)$, which proves (c). For (a), $\bar h(c)\to0$ as $c\to\infty$; and if $\Delta^2\ge8N(\ln N+\ln\ln N+\omega_N)$, then $\PP(\exists t<N:|S_t|\ge\Delta/2)\le2Ne^{-\Delta^2/(8N)}\to0$. For (b), the central limit theorem gives convergence of the bin probabilities of each $J^*_t$, and the uniform tail bound gives $H(J^*_t)\to H_c$ uniformly in $t$.
\end{proof}

For the half-up quantizer $Q_\Delta$, (3)(b) still holds: the extra information of the second period is an indicator of readings exactly at a bin edge, whose entropy is $o(1)$ per phase. (3)(c) then holds with $1-2\bar h(c)$.

Theorem~\ref{thm:B3}(2) is the case of (2) with zero radius. In model Q the competitors at distance $k\le\Delta^2/2$ can only be separated through the position of the bin edges relative to the true record. These, and the dense competitors in both models, are the positive-radius part of Conjecture~\ref{conj:B4}. An elementary version of the isometry statement, valid for $\|x\|_0\le c\sqrt{m/\ln N}$, follows from McDiarmid's inequality applied to the column inner products of $C_m$.

\subsection{Polynomial-time decoders}

For a ring and $m$ readings, let
\[
  U_m(\varepsilon)=2^{-N}\#\bigl\{\eta\in\cube:(\eta+\ker W_m)\cap[-1,1]^N=\{\eta\}\bigr\}
\]
be the fraction of colourings that the box-constrained linear program $\{x\in[-1,1]^N:W_mx=S_{0:m-1}\}$ recovers uniquely. Let $F_N(m)=\PP(\Bin(N,\frac12)\le m)$.

\begin{theorem}[Linear programming and FFT decoding]\label{thm:C5}
\begin{enumerate}
\item \emph{(Box LP.)}
\begin{enumerate}
\item For every ring, $U_m(\varepsilon)\le\PP\bigl(\Bin(N-1,\tfrac12)\le\rank W_m-1\bigr)\le F_N(m)$.
\item For fair markers, uniformly in $1\le m\le N$,
\[
  0\le F_N(m)-\E_\varepsilon U_m(\varepsilon)=O\Bigl(\frac{\log(2N)}{\sqrt N}\Bigr).
\]
Hence, if $m=N/2+x\sqrt N/2+O(1)$, then $U_m(\varepsilon)\to\Phi(x)$ in probability, also conditionally on either value of $P$; and $U_m\to0$ or $1$ if $m-N/2\to-\infty$ or $+\infty$ faster than $\sqrt N$.
\item The kernel of $W_m$ is not in general position: for fixed $r\ne0$ and $\frac12<m/N<\frac{1+|r|}2$, bounded away from both ends, some $m$ columns of $W_m$ are linearly dependent with probability tending to $1$; for fair markers the same holds at $m=\lceil N/2+g_N\sqrt N\rceil$ for some $g_N\to\infty$.
\end{enumerate}
\item \emph{(Twisted FFT with rounding.)}
\begin{enumerate}
\item For every full-rank ring and $K$ periods in model G, rounding the twisted-FFT estimate recovers $\eta_0$ with probability tending to $1$ if
\[
  \sigma\le\Bigl(\frac1{\sqrt2}-o(1)\Bigr)\sqrt{\frac{KN}{\ln N\,\sum_\zeta|H(\zeta)|^{-2}}} .
\]
\item For i.i.d.\ markers with fixed $|r|<1$, on $G$, $\sigma=o(\sqrt{KN}/\ln N)$ suffices with probability tending to $1$. For $\sigma=N^\alpha$, $\alpha\ge\frac12$, this means $m=KN\gg\sigma^2\ln^2N$ readings, against the necessary condition $m/\sigma^2\to\infty$ of Theorem~\ref{thm:C4}(1).
\item The condition in (a) is not necessary: for a prime $N\equiv3\pmod4$, let $P=1$, $h_0=1$ and $h_j$ the Legendre symbol of $j$ modulo $N$. Then $C_N^\top C_N=(N+1)I-J$ and $\sum_\zeta|H(\zeta)|^{-2}=2N/(N+1)$, so (a) allows $\sigma\approx0.5\sqrt{(N+1)/\ln N}$, while single-period rounding succeeds with probability tending to $1$ already at $\sigma=0.6\sqrt{(N+1)/\ln N}$.
\end{enumerate}
\end{enumerate}
\end{theorem}

\begin{proof}
(1)(a) $\eta$ has another box solution if and only if $V=\ker W_m$ meets the closed orthant $\{x:\eta_jx_j\le0\}$ in a nonzero vector. A subspace of dimension $D=N-\rank W_m$ in general position meets exactly $2\sum_{k<D}\binom{N-1}k$ open orthants \cite{Wendel1962,Cover1965}. Approximate $V$ by subspaces in general position, pass to a subsequence along which the set of met orthants is constant, and take limits of unit vectors; the limits are nonzero vectors of $V$ in the corresponding closed orthants. This gives $1-U_m\ge\PP(\Bin(N-1,\frac12)\le D-1)$, and the second inequality uses $\rank W_m\le m$.

(1)(b) \emph{Step 1.} By Gordan's alternative, $\eta$ is the unique box solution if and only if there is $y$ with $\eta_j\langle y,a_j\rangle>0$ for all columns $a_j$ of $W_m$. So $2^NU_m$ is the number of regions of the central arrangement $\{a_j^\perp\}$. By the theorems of Zaslavsky and Whitney \cite{Zaslavsky1975,Stanley2007}, this number equals the number of column subsets containing no broken circuit (for a fixed order of the columns; parallel columns are allowed). Hence $U_m=\PP_J(J\text{ contains no broken circuit})$ for a random subset $J$ that contains each column independently with probability $\frac12$. Such $J$ are independent, and $J$ contains no broken circuit as soon as $J\cup\{j\}$ is independent for every $j$.
\emph{Step 2.} Keep the first row and replace the others by $(w_t-w_{t+1})/2$, $t<M=m-1$, an invertible real row operation. Modulo $2$ these rows are $B_M(t,j)=b_{j+t}$ with $b_j=(1-\varepsilon_j)/2\in\F_2$, because $w_{t+1}(j)=w_t(j)\varepsilon_{j+t}$. Columns independent over $\F_2$ in $B_M$ have an odd minor, so the original real columns are independent. For a nonzero $d\in\F_2^N$ with cyclic-shift span of dimension $r(d)$, Lemma~\ref{lem:krylov} gives $\PP_b(B_Md=0)=2^{-\min(M,r(d))}$, and if $r(d)<M$ then $B_Md=0$ implies $B_Nd=0$.
\emph{Step 3.} $v=\dim_{\F_2}\ker B_N=\deg\gcd(b(x),x^N-1)$, and since $\PP(f^i\mid b)=2^{-i\deg f}$ for irreducible $f$, $\E v\le\sum_{f\mid x^N-1}\deg f/(2^{\deg f}-1)=O(\log(2N))$. Every nonzero word of $\ker B_N$ has weight $w\ge N/v$, because its shifts lie in the kernel and $v$ of them span it, so their supports cover $\Z_N$. Given $b$, a word of weight $w$ has at most one support point outside $J$ with probability $(w+1)2^{-w}$; summing over the kernel gives at most $(N+1)2^{v-N/v}$ when $0<v\le\sqrt N/2$, while $\PP(v>\sqrt N/2)=O(\log(2N)/\sqrt N)$.
\emph{Step 4.} Take $L=\lceil3\log_2(N+1)\rceil+2$. For $|J|=k\le m-L$ there are at most $(N+1)2^{k+1}$ binary words supported in some $J\cup\{j\}$; those with $r(d)\ge M$ vanish under $B_M$ with probability $2^{-M}$ each, in total at most $4(N+1)2^{-L}$, and those with $r(d)<M$ are covered by Step 3. Hence $F_N(m)-\E U_m\le\PP(m-L<\Bin(N,\frac12)\le m)+4(N+1)2^{-L}+O(\log(2N)/\sqrt N)$, and the binomial point masses are $O(N^{-1/2})$. Together with (a), which gives $U_m\le F_N(m)$ pointwise, the expectation bound is an $L^1$ bound, so it yields convergence in probability.

(1)(c) Row $0$ of $W_m$ is all ones and row $1$ is $(\varepsilon_j)$. If one marker value occurs at least $m$ times, the corresponding $m$ columns have proportional first two rows. For fair markers, let $A_\ell=\sum_j\prod_{i<\ell}\varepsilon_{j+i}$; rows $0$ and $\ell$ agree or are opposite on $(N+|A_\ell|)/2$ columns, and $(A_1,\dots,A_L)/\sqrt N$ converges to independent standard normals for every fixed $L$ (a central limit theorem for finitely dependent bounded variables), so $\max_{\ell\le N/3}|A_\ell|/\sqrt N\to\infty$ in probability.

(2)(a) The errors are Gaussian with the variance of Proposition~\ref{prop:C1}(2); a union bound over $N$ sites with the Gaussian tail gives the condition. (b) follows from Theorem~\ref{thm:C3}(3). (c) For $\chi$ the Legendre symbol with $\chi(0)=0$, $\sum_j\chi(j)\chi(j+s)=-1$ for $s\ne0$, and setting $h_0=1$ adds $\chi(s)+\chi(-s)=0$ because $N\equiv3\pmod4$. Hence $(C_N^\top C_N)^{-1}=(I+J)/(N+1)$, and the single-period error in gauge coordinates is $\sigma(Z_*+Z_j)/\sqrt{N+1}$ with i.i.d.\ standard normals $Z_*,Z_0,\dots,Z_{N-1}$. Since $\max_j|Z_j|/\sqrt{\ln N}\to\sqrt2$ and $|Z_*|/\sqrt{\ln N}\to0$, the maximal error is below $1$ with probability tending to $1$. The common component $Z_*$ explains why the per-site variance overestimates the difficulty.
\end{proof}

Part (1)(a) is a deterministic, every-ring version of the weak threshold $\delta=\frac12$ for randomly projected orthants \cite{DonohoTanner2010}. Box uniqueness implies Boolean uniqueness, which gives Corollary~\ref{cor:LPbool}. The proof of (1)(b) tolerates vanishing minors, so it is consistent with (1)(c). For biased markers no asymptotic curve is known; numerically (Table~\ref{tab:lp}) the uniqueness rate for $r=0.8$ lags behind the fair curve up to $m\approx0.8N$, within the window $\frac12<m/N<0.9$ of (1)(c).

%=====================================================================
\section{Phase diagram and open problems}\label{sec:phase}

\subsection{Fair markers}
For fair markers the time axis reads as follows, with $m$ the number of readings.
\begin{itemize}
\item $m\le(2-\gamma)N/\log_2N$: no decoder recovers a typical colouring, for every ring (Theorem~\ref{thm:B1}).
\item $m\asymp N/\log N$: with high probability no two colourings within distance $N/(\log_2N)^2$ collide (Theorem~\ref{thm:B3}), and near-periodic differences with step up to $m$ contribute nothing to the collision count (Proposition~\ref{prop:nearper}). Conjecture~\ref{conj:B4} places the typical threshold at $2N/\log_2N$.
\item $m=N/2+x\sqrt N/2$: the box-constrained linear program recovers a fraction $\Phi(x)+o(1)$ of the colourings (Theorem~\ref{thm:C5}); hence typical Boolean recovery holds at $N/2+\omega(\sqrt N)$ (Corollary~\ref{cor:LPbool}).
\item $m=N$: the full record is injective with probability $1-\sqrt{2/(\pi N)}(1+o(1))$ for even $N$ (Theorem~\ref{thm:rankprob}); on this event exact linear inversion works (Theorem~\ref{thm:rank}), the twisted FFT costs $O(N\log N)$, and the condition number is $O_{\PP}(\sqrt{N\ln N})$ (Theorem~\ref{thm:C3}). In the rank-deficient case only one pair of colourings typically collides (Proposition~\ref{prop:typfull}).
\end{itemize}
Worst-case injectivity on $G$ lies between $(2-o(1))N/\log_2N$ and $N-1$; Conjecture~\ref{conj:worst} places it at $2\log_23\,N/\log_2N$.

\subsection{Biased markers and the annealed observer}
For $r=1/2$ (marked edges with probability $1/4$), the annealed observer of \cite{EdualcThreshold}, who does not know the markers and applies threshold tests to $\delta_t$ at one time, loses the initial macrostate at $t_N=\frac{\ln N}{2\ln2}=\frac12\log_2N$. The quenched observer cannot succeed before $(2-o(1))N/\log_2N$ (Theorem~\ref{thm:B1}, valid for all markers) and succeeds at $m=N$ with probability $1-\sqrt{8/(3\pi N)}(1+o(1))$ for even $N$ (Theorem~\ref{thm:rankprob}). Between these bounds only Theorem~\ref{thm:B3} and Proposition~\ref{prop:nearper} are proved for $r\ne0$; the box LP curve is known only numerically (Table~\ref{tab:lp}). So
\[
  \tfrac12\log_2N\ \ll\ (2-o(1))\frac N{\log_2N}\ \le\ T_{\rm bool}(1/2)\ \le\ N .
\]
The first gap is a difference of observers, not of precision: the annealed observer averages over the markers, while the quenched observer separates the two monochromatic colourings from a single exact reading whenever $\sum_jw_t(j)\ne0$.

\subsection{Precision}
For the quenched observer and noise of size $N^\alpha$ on the integer scale (resolution $N^{\alpha-1}$ for $\delta_t$):
\begin{itemize}
\item $0\le\alpha<\frac12$: at least $\frac2{1-2\alpha}\frac N{\log_2N}$ readings are necessary in models Q and G (Theorem~\ref{thm:C4}(1)); sparse competitors are excluded (Theorem~\ref{thm:C4}(2)).
\item $\alpha=\frac12$, $\Delta=c\sqrt N$: quantization leaves $R_\infty\ge(1-H_c-o(1))N$ for every ring, linear for $c>c_*\approx2.4216$, and $R_\infty\ge(1-\bar h(c))N$ for every $N$ when $c\ge4.357$ (Theorem~\ref{thm:C4}(3)).
\item $\alpha>\frac12$: quantization leaves $R_\infty=N-o(N)$. Gaussian observation needs $m/\sigma^2\to\infty$, i.e.\ many periods, and $m\gg\sigma^2\ln^2N$ suffices for random rings with the twisted FFT (Theorem~\ref{thm:C5}(2)).
\end{itemize}
The precision $\alpha=\frac12$ is the size of the central-limit fluctuations of $S_t$. A barrier of the same kind appears in \cite{EdualcThreshold}: there, for $t_N\ll t=o(N)$, observation at resolution $h_N$ with $Nh_N/\sqrt t\to\infty$ erases the macroscopic memory.

\subsection{Scope of the results}
Table~\ref{tab:scope} lists the hypotheses of every result. ``Any $\varepsilon$'' means a fixed, arbitrary marker configuration; ``i.i.d.\ $r$'' means i.i.d.\ markers with a fixed mean $r\in(-1,1)$, statements holding for each value of $P$ unless noted.

\begin{table}[ht]
\centering
\footnotesize
\caption{Scope of the results.}\label{tab:scope}
\begin{tabular}{@{}>{\raggedright}p{0.30\textwidth} >{\raggedright}p{0.14\textwidth} >{\raggedright}p{0.2\textwidth} >{\raggedright\arraybackslash}p{0.28\textwidth}@{}}
\toprule
Result & Markers & Initial colouring & Further conditions\\
\midrule
Thm.~\ref{thm:rank}, \ref{thm:full} & any $\varepsilon$ & worst case & --\\
Prop.~\ref{prop:typfull} & any $\varepsilon$ & uniform & --\\
Thm.~\ref{thm:rankprob}(1)--(3) & i.i.d.\ $r$ & -- & (1) $N$ prime, (2) $N$ even\\
Thm.~\ref{thm:rankprob}(4) & $r=0$ & -- & $N$ odd, least prime factor $p$ fixed\\
Prop.~\ref{prop:families}, \ref{prop:A7}, Lem.~\ref{lem:uncert} & explicit / any $\varepsilon$ & worst case & --\\
Thm.~\ref{thm:B1} & any $\varepsilon$ & uniform & $\gamma$ fixed; any noise\\
Thm.~\ref{thm:B3} & i.i.d.\ $r$ & worst case, distance $\le K$ & $m\ge c_0N/\log_2N$\\
Prop.~\ref{prop:block}, \ref{prop:counter}(1) & $r=0$ & -- & $m\asymp N/\log N$\\
Prop.~\ref{prop:nearper} & i.i.d.\ $r$ & (1) worst case, (2) uniform & (2) $m=\lceil(2+\gamma)N/\log_2N\rceil$\\
Lem.~\ref{lem:fourier} & $r=0$ & -- & --\\
Conj.~\ref{conj:B4}, Cor.~\ref{cor:LPbool}, Conj.~\ref{conj:worst} & $r=0$ & uniform / worst case & --\\
Prop.~\ref{prop:C1}, Thm.~\ref{thm:C2} & any $\varepsilon$ & -- & --\\
Thm.~\ref{thm:C3}(1)--(3), (5) & i.i.d.\ $r$ & -- & --\\
Thm.~\ref{thm:C3}(4) & $r=0$ & -- & $P=1$, or $P=-1$ and $N$ odd\\
Thm.~\ref{thm:C4}(1), (3) & any $\varepsilon$ & uniform & $Q^*_\Delta$; (1) $\alpha<\frac12$ fixed\\
Thm.~\ref{thm:C4}(2) & $r=0$ & any & $m\asymp N/\log N$, $\alpha<\frac12$\\
Thm.~\ref{thm:C5}(1)(a), (2)(a) & any $\varepsilon$ & uniform & --\\
Thm.~\ref{thm:C5}(1)(b) & $r=0$ & uniform & uniform in $m$\\
Thm.~\ref{thm:C5}(1)(c) & $r\ne0$ / $r=0$ & -- & window of $m$\\
Thm.~\ref{thm:C5}(2)(b) & i.i.d.\ $r$ & any & on $G$\\
\bottomrule
\end{tabular}
\end{table}

\subsection{Open problems}
\begin{enumerate}
\item \emph{Typical recovery} (Conjecture~\ref{conj:B4}): prove $T_{\rm bool}\sim2N/\log_2N$ for fair markers, and decide whether the same holds for biased markers. Section~\ref{sec:info} reduces it to the weighted collision sum over the patterns that are neither sparse, near-periodic nor short-recurrent; Proposition~\ref{prop:counter}(1) and the remark after Lemma~\ref{lem:fourier} show that neither per-pattern bounds nor the positive Fourier kernel suffice. The positive-radius version (dense competitors in models Q and G, and small distances in model Q) is the companion problem for Theorem~\ref{thm:C4}(2).
\item \emph{Worst-case constant}: prove or refute Conjecture~\ref{conj:worst}.
\item \emph{Collision distance} (Open problem~\ref{prob:A7}): a closed-form lower bound for $s_{\min}$ when several cyclotomic factors are missing.
\item \emph{Biased box LP}: the asymptotic uniqueness curve $T_{\rm LP}(r)$ for $r\ne0$.
\item \emph{Extremal conditioning}: close the gap between $e^{-(1/4+o(1))N\ln N}$ and $e^{-cN}$ for $\min\sigma_{\min}$ over full-rank rings (Theorem~\ref{thm:C2}).
\item \emph{Biased Rayleigh law}: prove $\PP(\sigma_{\min}>t)\to\exp(-\frac{1+r^2}{2(1-r^2)}t^2)$ for $r\ne0$, and the fair law for even $N$ with $P=-1$.
\end{enumerate}


\appendix
%=====================================================================
\section{Numerical checks}\label{app:num}

All scripts are embedded in this PDF file (attachments panel) and are kept in the repository folder of this paper. Every theorem above has a proof; the computations below check statements, constants and indices on small cases. Unless stated otherwise, ``random'' means fair markers and the time index $T=m-1$ is reported.

\subsection{Exact algebra}
\emph{Rank formula.} Theorem~\ref{thm:rank} was checked for all markers and all $T$ with $3\le N\le10$: $0$ violations in $18424$ cases. The criterion of Theorem~\ref{thm:full} (injective $\Leftrightarrow$ full rank $\Leftrightarrow$ $\gcd=1$) was checked by enumerating all colourings for all $508$ marker configurations with $2\le N\le8$; the witnesses $B_d$ were checked for $(N,P,d)=(105,1,105)$, $(210,1,105)$, $(210,1,210)$, $(105,-1,210)$, $(120,-1,240)$, with weights $8,16,16,8,4$ equal to $(N/d)2^{\omega(d)}$.

\emph{Rank-deficiency probability.} With $400$ random rings per $N$:
\begin{center}\small
\begin{tabular}{@{}lccccccc@{}}
\toprule
$N$ & 32 & 34 & 36 & 38 & 40 & 25 & 35\\
\midrule
observed & 0.180 & 0.130 & 0.152 & 0.125 & 0.135 & 0.007 & 0.003\\
Theorem~\ref{thm:rankprob} & 0.141 & 0.137 & 0.133 & 0.129 & 0.126 & 0.0072 & 0.0037\\
\bottomrule
\end{tabular}
\end{center}
For $N=25,35$ ($p=5$) the prediction is that of Theorem~\ref{thm:rankprob}(4). For $N\in\{21,27,33,39\}$ ($p=3$) the observed $N\cdot\PP$ is $1.2$--$1.4$, against the limit $\frac{6}{\pi\sqrt3}\approx1.10$. For all primes $15<N\le37$ no rank-deficient ring was observed, and an exhaustive check over all markers for primes $N\le13$ found exactly the two configurations of Theorem~\ref{thm:rankprob}(1).

\emph{Explicit families.} Proposition~\ref{prop:families}(3) ($T_{\rm inj}=N-1$, $2\le N\le10$), the two-marker criterion ($3\le N\le10$, all $a$) and the values $T_{\rm inj}=N-1,N-1,N-2,\dots$ for adjacent markers were checked exhaustively. The formula $s_{\min}=2N/g$ of Proposition~\ref{prop:A7}(2) was checked for all admissible $(N,a)$ with $N\le12$; for $N=18$, $a=6$ all $2^{18}$ colourings were enumerated ($218491$ distinct records, minimum collision distance $6$); for $N=45$, $a=15$ the kernel vector of support $6$ and $\gcd=\Phi_3\Phi_5\Phi_{15}$ were verified. Number of marker configurations with $\varepsilon_0=+1$ and $s_{\min}<\min_ds_d$ (search over ternary vectors of support at most $N/2+1$, so these are lower bounds):
\begin{center}\small
\begin{tabular}{@{}lccccccccc@{}}
\toprule
$N$ & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12\\
\midrule
all & 1 & 0 & 4 & 0 & 8 & 0 & 16 & 0 & 184\\
without proper period & 0 & 0 & 0 & 0 & 4 & 0 & 0 & 0 & 150\\
\bottomrule
\end{tabular}
\end{center}
For the family of Proposition~\ref{prop:A7}(3), $\gcd$ was computed exactly for $N=6,30,210$, and $s_{\min}=2$ was confirmed by enumeration for $N=6,30$.

\subsection{Small rings}
For $10$ random rings per even $N\le18$, the exact fibre sizes give the following ($T_{\rm typ}$ is the least $T$ with $R_T/N\le0.01$). Every rank-deficient ring in the sample was also non-injective, as Theorem~\ref{thm:full} requires.
\begin{center}\footnotesize
\begin{tabular}{@{}cccll@{}}
\toprule
$N$ & $2N/\log_2N$ & full rank & $T_{\rm inj}$ (injective rings) & $T_{\rm typ}$\\
\midrule
8 & 5.3 & 6/10 & 5,5,6,7,7,7 & 5,5,5,5,5,6,6,7\\
10 & 6.0 & 6/10 & 7,7,7,8,9,9 & 6,6,6,7,7,7,8,8,8,9\\
12 & 6.7 & 6/10 & 8,8,8,9,9,10 & 7,7,7,7,7,7,8\\
14 & 7.4 & 7/10 & 9,10,10,10,10,11,12 & 8,8,8,8,8,8,8,9,9,11\\
16 & 8.0 & 8/10 & 10,10,11,11,12,12,12,12 & 8,9,9,9,9,9,9,9,11,12\\
18 & 8.6 & 8/10 & 11,11,11,12,12,12,13,13 & 9,9,9,9,10,10,10,11,11,11\\
\bottomrule
\end{tabular}
\end{center}
At these sizes $2N/\log_2N$ and $N/2$ are too close to be separated ($8.6$ and $9$ at $N=18$); separating them numerically would require $N\gtrsim64$.

\subsection{Spectrum and conditioning}
Proposition~\ref{prop:C1}: the singular values of $W_N$ agree with $\{|H(\zeta)|\}$ to $5.6\times10^{-14}$ ($N=18,19$); full-rank rings were decoded exactly ($18/18$) and the rank-one repair succeeded in $50/50$ cases.
Theorem~\ref{thm:C2}(3): for $p=7,11,13,17$ the constructed rings have full rank and $\sigma_{\min}=0.220,\ 0.0502,\ 0.0168,\ 5.70\times10^{-4}$, equal to $2|\sum_jv_j\zeta^j|$ and below $p2^{-p/2}$.
Theorem~\ref{thm:C3}: on full-rank rings, $\E\sigma_{\min}$ was $1.22$--$1.28$ for $r=0$ (Rayleigh mean $1.253$), $1.07$ for $r=0.4$ and $0.72$--$0.75$ for $r=0.7$, against $1.067$ and $0.733$ from the heuristic biased law. With $1500$ rings per cell:
\begin{center}\small
\begin{tabular}{@{}lcccc@{}}
\toprule
& \multicolumn{2}{c}{$r=0$} & \multicolumn{2}{c}{$r=0.5$}\\
& $N=512$ & $N=2048$ & $N=512$ & $N=2048$\\
\midrule
$\PP(\sigma_{\min}\le0.5)$ & 0.145 & 0.142 & 0.218 & 0.212\\
$\PP(\sigma_{\min}\le0.25)$ & 0.070 & 0.044 & 0.090 & 0.075\\
median $\sum|H|^{-2}/\ln N$ & 1.08 & 1.08 & 1.76 & 1.75\\
\bottomrule
\end{tabular}
\end{center}

\subsection{Noise}
Full-period decoding at $N=256$ by twisted FFT and rounding. Model G uses standard deviation $\sigma=N^\alpha$; model Q uses the half-up quantizer $Q_\Delta$ with bin width $\Delta=N^\alpha$ (the two columns are therefore not comparable at equal $\alpha$). ``Exact'' is the fraction of colourings recovered exactly, BER the fraction of wrong colours.
\begin{center}\small
\begin{tabular}{@{}ccll@{}}
\toprule
$\alpha$ & $N^\alpha$ & G: exact / BER & Q: exact / BER\\
\midrule
0.10 & 1.74 & 0.863 / 0.010 & 0.993 / 0.002\\
0.20 & 3.03 & 0.217 / 0.040 & 0.990 / 0.000\\
0.30 & 5.28 & 0.000 / 0.129 & 0.923 / 0.007\\
0.40 & 9.19 & 0.000 / 0.256 & 0.407 / 0.026\\
0.50 & 16.0 & 0.000 / 0.349 & 0.000 / 0.103\\
\bottomrule
\end{tabular}
\end{center}
The collapse of model G near $\sigma\approx2$--$3$ is of the order $\sqrt N/\ln N=2.89$ of Theorem~\ref{thm:C5}(2).
Theorem~\ref{thm:C4}(3): exact residual entropies for $N=16$ and three random rings with $Q^*_\Delta$ are $R_\infty=13.58,\ 13.45,\ 13.36$ at $c=4.5$, against the bound $16(1-\bar h(4.5))=1.91$, and $4.58,\ 4.02,\ 3.66$ at $c=3$, where the non-asymptotic bound does not apply. Numerically $\bar h(4.5)=0.8804$, $\bar h(5)=0.5469$, $H_{4.5}=0.190$, and $H_c=1$ at $c=2.42161946$ ($H_{2.421}=1.00034$).

\subsection{Box-constrained linear programming}\label{app:lp}
Uniqueness rate of the box LP (closed-orthant criterion), $60$ random rings and colourings per cell, compared with $F$, the general-position value $\PP(\Bin(N-1,\frac12)\le m-1)$ at $N=80$:
\begin{table}[ht]
\centering\small
\caption{Box LP uniqueness rates.}\label{tab:lp}
\begin{tabular}{@{}cccccc@{}}
\toprule
$m/N$ & $r=0$, $N=40$ & $r=0$, $N=80$ & $r=0.5$, $N=80$ & $r=0.8$, $N=80$ & $F$ ($N=80$)\\
\midrule
0.30 & 0.000 & 0.000 & -- & -- & 0.000\\
0.40 & 0.083 & 0.033 & -- & -- & 0.036\\
0.45 & 0.233 & 0.183 & 0.150 & 0.100 & 0.184\\
0.50 & 0.550 & 0.483 & 0.450 & 0.233 & 0.500\\
0.55 & 0.800 & 0.817 & 0.733 & 0.750 & 0.816\\
0.60 & 0.817 & 0.983 & 0.983 & 0.767 & 0.964\\
0.70 & 0.983 & 1.000 & 1.000 & 0.967 & 1.000\\
0.80 & -- & -- & 1.000 & 0.967 & 1.000\\
\bottomrule
\end{tabular}
\end{table}
In all biased samples $W_m$ had full row rank, so the lag at $r=0.8$ comes from the position of the kernel, not from its dimension. Exact rates averaged over all fair markers and colourings were computed in three independent ways (enumeration of feasible sign patterns, the Whitney subset formula, and an LP solver for every colouring), with identical results for all $640$ pairs $(\varepsilon,m)$ with $2\le N\le6$; for $N=6$ and $m=1,\dots,6$ they are $\frac1{32},\frac{63}{1024},\frac{21}{128},\frac{453}{1024},\frac{753}{1024},\frac{873}{1024}$.

%=====================================================================
\section{Collaboration record and provenance}\label{app:prov}

\subsection{Protocol}
The paper was produced by three language models, Claude (Opus 5.5), GPT and Gemini, numbered $1$, $2$, $3$, together with the human author, in a protocol we call \emph{wild-goose mode}. The author fixed the topic and one rule: the most proof-heavy block is led by GPT, the most open-ended block by Gemini, and the intermediate block by Claude. The mode is recorded as
\[
  \texttt{G1-[A:1|23][B:2|13][C:3|12]}:
\]
block A (exact algebra) was led by Claude with GPT and Gemini as writers, block B (information thresholds) by GPT with Claude and Gemini, and block C (stability and precision) by Gemini with Claude and GPT. The blocks were deliberately strongly coupled; the shared goal, not the blocks, was the target.

All work was logged in a shared text workspace: four append-only logs (one per block and one for cross-block issues) with entries \texttt{A-000}--\texttt{A-026}, \texttt{B-000}--\texttt{B-019}, \texttt{C-000}--\texttt{C-031}, \texttt{X-000}--\texttt{X-019}, and a decision log \texttt{D-000}--\texttt{D-007}. Each entry has a type (idea, proposal, objection, question, proof, numerics, revision, decision). Claude maintained the workspace; snapshots of it were relayed to GPT and Gemini by the author, and their answers were filed verbatim.
\begin{enumerate}
\item[P0] Goal statement (Claude), approved by the author.
\item[P1] Each leader wrote a framework for its block independently, without seeing the others.
\item[P2] Two rounds of proofs, counterexamples, numerics and cross-checks by the writers.
\item[P3+4] One final round: each leader ruled on its block; the three leaders voted on an eleven-item cross-block issue table (\texttt{X-016}); three disagreements were factual corrections by GPT and were adopted (\texttt{X-019}).
\item[W] Claude wrote this paper from the accepted entries; the leaders check their sections; the author does the final review only.
\end{enumerate}
The author authorised Claude to decide when to stop collaborating (\texttt{D-003}); the criteria were stable main results, precisely located open problems and diminishing returns (\texttt{D-004}).

\subsection{Provenance of the results}
``Proposed'' names the entry where a statement first appeared, ``proof'' the entries whose argument is used in the text, ``checked'' independent verifications. Models: C = Claude, G = GPT, M = Gemini.

{\small
\begin{longtable}{@{}p{0.2\textwidth}p{0.17\textwidth}p{0.3\textwidth}p{0.23\textwidth}@{}}
\toprule
Result & Proposed & Proof & Checked\\
\midrule
\endhead
Thm.~\ref{thm:rank} & C A-002 & M A-006; G A-011 & C A-015; C-006\\
Thm.~\ref{thm:full} & C A-002 & C A-005, M A-007, G A-011 (independent; text follows G) & M A-019; C A-010, A-014\\
Prop.~\ref{prop:typfull} & M X-005 & G A-011 & C A-015\\
Thm.~\ref{thm:rankprob}(1)--(3) & C A-002; G B-003 & C B-006; M A-006; G A-012 (bias) & M A-019; C A-015\\
Thm.~\ref{thm:rankprob}(4), Rem.~\ref{rem:pfixed} & C A-002 & G A-012, A-022; M A-019 (truncation) & C A-021, A-024\\
Prop.~\ref{prop:families} & C A-002 & M A-008; G A-023 & C A-010, A-024\\
Prop.~\ref{prop:A7}, Lem.~\ref{lem:uncert} & C A-015 & G A-016, A-023, A-025; M A-019; C A-020; C A-005 & C A-017, A-020, A-024, A-026\\
Thm.~\ref{thm:B1} & G B-001 & G B-002 & C B-005\\
Eq.~\eqref{eq:collsum}, Thm.~\ref{thm:B3} & G B-004 & M B-007; G B-009 (bias) & C B-011; G B-012\\
Prop.~\ref{prop:block} & G B-004 & M B-008; G B-012 (tail lemma) & G B-012\\
Prop.~\ref{prop:nearper} & M B-008 & M B-008, B-010 & C B-011; G B-016\\
Prop.~\ref{prop:counter} & G B-013 & G B-013, B-017 & C B-014\\
Lem.~\ref{lem:fourier} and remark & M B-010 & M B-010; G B-015 & C B-011, B-019\\
Conj.~\ref{conj:B4}, Cor.~\ref{cor:LPbool} & G B-001; G B-018 & -- ; via G C-022 & --\\
Conj.~\ref{conj:worst} & M X-011 & -- & --\\
Prop.~\ref{prop:C1} & M C-003; G X-003 & C C-006; G C-021 & G C-014, C-021; M C-019\\
Thm.~\ref{thm:C2}(1) & M C-003 & C C-007 & M C-019; G C-021\\
Thm.~\ref{thm:C2}(2), (3) & M C-003 & G C-011; G C-023 & C C-027; M C-028\\
Thm.~\ref{thm:C2}(4) & M C-003 & C C-007; G C-011 & M C-019; G C-021\\
Thm.~\ref{thm:C3} & M C-003 & G C-012, C-024; C C-020 (fixes) & C C-020, C-027; G C-030; M C-028\\
Thm.~\ref{thm:C4}(1) & M C-003 & G C-013 & M C-019\\
Thm.~\ref{thm:C4}(2) & M C-003, C-010 & G B-009, C-025 & M B-010; C C-027; M C-028\\
Thm.~\ref{thm:C4}(3) & M C-003 & C C-008; M C-018; G C-025 & C C-020, C-027; G X-018\\
Thm.~\ref{thm:C5}(1) & M C-003 & C C-009; G C-022; G C-015 & C C-017, C-027; G C-026; M C-028\\
Thm.~\ref{thm:C5}(2) & M C-003 & C C-006; G C-024; G C-014 & M C-018, C-028\\
Two axes, criteria, scope & C X-008 & M X-013; C X-014; G X-015 & X-016--X-019\\
\bottomrule
\end{longtable}
}

\subsection{Errors and corrections}
Every wrong statement that entered the logs is kept there. The corrections that changed the content of the paper:
\begin{enumerate}
\item Gemini's first decoding experiment synthesised the record $N$ times too large and reported exact recovery at all noise levels; found by Claude (\texttt{C-005}), corrected table in Appendix~\ref{app:num}.
\item Gemini's threshold $\Delta>2\sqrt{2N\ln N}$ for an all-zero record is vacuous at equality; corrected by Claude (\texttt{C-008}).
\item Gemini attributed the memory loss of \cite{EdualcThreshold} to resolution; Claude pointed out that it is due to averaging over unknown markers (\texttt{X-008}), which led to the two-axis picture.
\item The conversion of a bin width $\Delta$ to a standard deviation $\Delta/\sqrt{12}$ (Claude \texttt{C-005}, Gemini \texttt{C-010}) is false in general; GPT's counterexample (\texttt{C-014}).
\item The half-up quantizer can gain information in the second period (GPT \texttt{C-014}); the odd-symmetric $Q^*_\Delta$ was adopted.
\item Gemini's ``necessary and sufficient'' noise level for FFT decoding is only sufficient; GPT's Legendre ring (\texttt{C-014}).
\item The general-position route to the box LP threshold fails (GPT \texttt{C-015}); Claude withdrew the phrase ``the kernel behaves like general position'' (\texttt{C-017}). GPT then proved the threshold by another route (\texttt{C-022}).
\item Claude's bound uniform in the least prime factor $p$ (\texttt{B-006}(3)) is false; GPT's $N=p^2$ example (\texttt{A-022}).
\item Gemini's ``smallest counterexample $N=6$'' for several missing factors is $N=4$ (Claude, \texttt{A-020}).
\item Claude's sub-question whether odd $N$ always has $s_{\min}=\min_ds_d$ is refuted by $N=45$, $a=15$ (GPT \texttt{A-025}, Claude \texttt{A-026}).
\item In Gemini's near-periodic exclusion the greedy argument gives $2^{-\lceil m/3\rceil}$, not $2^{-m}$, and rank-deficient shift matrices need the event $G$ (Claude \texttt{B-011}).
\item GPT's dense counterexample omitted shifts that are multiples of $p$ (Claude \texttt{B-014}; completed by GPT \texttt{B-017}).
\item Claude's claim that the main conjecture follows from a determinant bound plus control of the torus wrap-around (\texttt{B-011}, \texttt{B-014}), and Gemini's two-step reduction (\texttt{B-010}), fail because $I(d)\ge e^{-N/2}$ (GPT \texttt{B-015}); withdrawn (\texttt{B-019}).
\item GPT's use of Hal\'asz's inequality needed separated signed coefficients and conditional independence of adjacent residue classes (Claude \texttt{C-020}); Claude's cosine-difference formula in that fix was wrong and was corrected by GPT (\texttt{C-030}, \texttt{C-031}).
\item Claude's threshold ``$c>2.42$'' is not exact, since $H_{2.421}>1$; GPT's exact condition $H_c<1$ (\texttt{X-018}).
\item Gemini's claim that all proved results cover every bias $|r|<1$ was corrected by Claude (\texttt{X-014}), which led to Table~\ref{tab:scope}.
\item Claude labelled exponentially small singular values of full-rank rings as unproven (\texttt{C-007}); GPT then constructed them (\texttt{C-023}).
\end{enumerate}
Several proposals were not adopted because they remained unproved: an achievability curve $\frac{2}{1-2\alpha}\frac N{\log_2N}$ for $0<\alpha<\frac12$ and a sharp constant for $\sigma_{\max}$ (Gemini, \texttt{C-003}), and the critical constant $\sqrt{\pi e/2}$ for quantization (Gemini, \texttt{C-003}).

\subsection{Citations}
Claude's environment could not reach arXiv or publisher websites during this work. The theorem numbers cited from \cite{Meckes2009,BarreraManrique2022,DiakonikolasServedio2009,KrahmerMendelsonRauhut2014,NguyenVu2013,Stanley2007} were not verified against the sources by Claude; GPT reports having checked those of \cite{BarreraManrique2022,DiakonikolasServedio2009,KrahmerMendelsonRauhut2014} against the originals (\texttt{C-030}).


%=====================================================================
\begin{thebibliography}{99}

\bibitem{BarreraManrique2022}
G.~Barrera and P.~Manrique-Mir\'on,
\emph{The asymptotic distribution of the condition number for random circulant matrices},
Extremes \textbf{25} (2022), 567--594. arXiv:2109.02282.

\bibitem{CantorMills1966}
D.~G.~Cantor and W.~H.~Mills,
\emph{Determination of a subset from certain combinatorial properties},
Canad.\ J.\ Math.\ \textbf{18} (1966), 42--48.

\bibitem{Cover1965}
T.~M.~Cover,
\emph{Geometrical and statistical properties of systems of linear inequalities with applications in pattern recognition},
IEEE Trans.\ Electron.\ Comput.\ \textbf{EC-14} (1965), 326--334.

\bibitem{DiakonikolasServedio2009}
I.~Diakonikolas and R.~A.~Servedio,
\emph{Improved approximation of linear threshold functions},
in: Proc.\ 24th IEEE Conference on Computational Complexity (CCC), 2009, 161--172.

\bibitem{DonohoStark1989}
D.~L.~Donoho and P.~B.~Stark,
\emph{Uncertainty principles and signal recovery},
SIAM J.\ Appl.\ Math.\ \textbf{49} (1989), 906--931.

\bibitem{DonohoTanner2010}
D.~L.~Donoho and J.~Tanner,
\emph{Counting the faces of randomly-projected hypercubes and orthants, with applications},
Discrete Comput.\ Geom.\ \textbf{43} (2010), 522--541.

\bibitem{EdualcThreshold}
J.~Edualc,
\emph{A sharp threshold for macroscopic memory in the Kac ring},
GitHub stockroom (2026), folder \texttt{KacRingThreshold}, \url{https://github.com/JamesPAN-spst/MathematicByAI}.

\bibitem{EdualcEquivalence}
J.~Edualc,
\emph{Macroscopic equivalence of Kac rings: initial ensembles, finite windows and the minimal correlation order},
GitHub stockroom (2026), folder \texttt{KacRingEquivalence}, \url{https://github.com/JamesPAN-spst/MathematicByAI}.

\bibitem{ErdosRenyi1963}
P.~Erd\H{o}s and A.~R\'enyi,
\emph{On two problems of information theory},
Magyar Tud.\ Akad.\ Mat.\ Kutat\'o Int.\ K\"ozl.\ \textbf{8} (1963), 229--243.

\bibitem{Esseen1966}
C.-G.~Esseen,
\emph{On the Kolmogorov--Rogozin inequality for the concentration function},
Z.\ Wahrscheinlichkeitstheorie verw.\ Gebiete \textbf{5} (1966), 210--216.

\bibitem{Halasz1977}
G.~Hal\'asz,
\emph{Estimates for the concentration function of combinatorial number theory and probability},
Period.\ Math.\ Hungar.\ \textbf{8} (1977), 197--211.

\bibitem{Kac1956}
M.~Kac,
\emph{Some remarks on the use of probability in classical statistical mechanics},
Acad.\ Roy.\ Belg.\ Bull.\ Cl.\ Sci.\ (5) \textbf{42} (1956), 356--361.

\bibitem{KrahmerMendelsonRauhut2014}
F.~Krahmer, S.~Mendelson and H.~Rauhut,
\emph{Suprema of chaos processes and the restricted isometry property},
Comm.\ Pure Appl.\ Math.\ \textbf{67} (2014), 1877--1904. arXiv:1207.0235.

\bibitem{Lindstrom1965}
B.~Lindstr\"om,
\emph{On a combinatory problem in number theory},
Canad.\ Math.\ Bull.\ \textbf{8} (1965), 477--490.

\bibitem{Meckes2009}
M.~W.~Meckes,
\emph{Some results on random circulant matrices},
in: High Dimensional Probability V: The Luminy Volume, IMS Collections \textbf{5} (2009), 213--223.

\bibitem{NguyenVu2013}
H.~H.~Nguyen and V.~H.~Vu,
\emph{Small ball probability, inverse theorems, and applications},
in: Erd\H{o}s Centennial, Bolyai Soc.\ Math.\ Stud.\ \textbf{25}, Springer, 2013, 409--463. arXiv:1301.0019.

\bibitem{Stanley2007}
R.~P.~Stanley,
\emph{An introduction to hyperplane arrangements},
in: Geometric Combinatorics, IAS/Park City Math.\ Ser.\ \textbf{13}, Amer.\ Math.\ Soc., 2007, 389--496.

\bibitem{Wendel1962}
J.~G.~Wendel,
\emph{A problem in geometric probability},
Math.\ Scand.\ \textbf{11} (1962), 109--111.

\bibitem{Zaslavsky1975}
T.~Zaslavsky,
\emph{Facing up to arrangements: face-count formulas for partitions of space by hyperplanes},
Mem.\ Amer.\ Math.\ Soc.\ \textbf{1} (1975), no.~154.

\end{thebibliography}



\end{document}

```
