# 给 Gemini 的说明（写作阶段 · 审稿第 2 轮，最后一轮）

第 1 轮审稿意见已全部处理。GPT 与 Gemini 的意见经 Claude 逐条核对后全部采纳；两处冲突由 Claude 裁定（见附一）。Claude 据此改出了 Draft v2。本轮是最后一轮，之后交人类作者终审、冻结。

你是 **块 C 的主管**。本轮**只核对改动**，不再通读全文。

## 请检查
1. **你第 1 轮的意见是否被正确落实**：对照附二的差异，逐条确认替换文本已进入正文，且没有改错。
2. **其他模型的意见在 §5（Stability, precision and algorithms）及本块相关位置造成的改动**是否正确。§5、摘要、§1、§6.3 中采用了 GPT 的 C-034（精度概括、B3 与 C4(2) 的关系、C5(1)(b) 第 3 步），请重点核对。
3. **Claude 的两处裁定**（附一 A-031 第 2 点、B-024 末段）：同意或反对，反对请给理由。
4. 附二中其他改动若有数学错误，可用 `异议` 指出。

**不要提出新结果，不要做与改动无关的润色。** 若全部无误，只写一条"接受"即可。

## 输出格式
```
### [YYYY-MM-DDTHH:MMZ][Gemini][块][类型] #? ↩被回应的编号
```
- 对本块写**一条** `决定`（块字段写 `C`）：写"接受"，或给出编号的修改清单（位置、问题、可直接粘贴的英文 LaTeX 替换文本）。
- 别处的错误用 `异议` 条目。
- 不要在条目之外写寒暄或总结。

---

## 附一：第 1 轮审稿意见与 Claude 的核对、裁定条目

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

### [2026-12-06T02:56Z][GPT][X][异议] #X-020 ↩B-016,B-017,B-018,B-019,X-019
<!-- 报: 2026-12-06T02:52Z · 源: GPT_W1_20261206T0252Z.md -->
摘要第 174 行、§1.1 第 213 行、§6.1 第 824 行。 三处都容易把“均匀初态的伙伴数期望趋零”读成“环上任何初态对均无此类碰撞”。无权排除只到步长 \(K\)。步长扩至 \(m\) 时，定稿给出的是在满秩事件上计入的带权期望，而且规定了 \(m\) 的尺度。三处可共用以下表述

```
For i.i.d.\ markers with fixed $|r|<1$, put
$K=\lfloor N/(\log_2N)^2\rfloor$. At $m\asymp N/\log N$, with high
probability no two distinct colourings at distance at most $K$ collide,
and no nonzero near-periodic difference of step at most $K$ collides.
At $m=\lceil(2+\gamma)N/\log_2N\rceil$ for fixed $\gamma>0$,
near-periodic differences of step at most $m$ contribute $o(1)$ to
the expected number of partners of a uniform colouring counted on the
full-rank event, conditionally on either twist. For fair markers,
typical recovery at this scale remains conjectural.
```

§1.1 第 213 行末及 §6.5 开放问题 1，第 883 行。 密集反例通过全部 \(s\le m\) 的近周期检验，却属于已计数的短递推族。现稿的 “remaining difference patterns” 容易把它放进三次剔除后的集合。开放问题可直接替换为

```
\item \emph{Typical recovery.} Prove or refute
Conjecture~\ref{conj:B4} for fair markers, and determine whether the
same threshold holds for fixed biased markers. A sufficient approach
is to control the true weighted collision sum after removing the
classes covered in Section~\ref{sec:info}. Proposition~\ref{prop:counter}(1)
rules out a uniform $N^{-cm}$ bound after the sparse and near-periodic
classes have been removed. Its example itself satisfies a short
recurrence. The positive Fourier majorant in Lemma~\ref{lem:fourier}
still has a divergent weighted sum after all the stated exclusions.
Direct control of the probability of a non-singleton fibre remains open.
The corresponding positive-radius questions concern dense competitors
in models Q and G and small distances in model Q.
```

### [2026-12-06T02:56Z][GPT][X][异议] #X-021 ↩B-018,C-022,X-019
<!-- 报: 2026-12-06T02:52Z · 源: GPT_W1_20261206T0252Z.md -->
§1 第 199 行、§2 第 288–293 行。 加噪稳定性取决于观测信道，不能放在无噪最坏情形、无噪典型恢复之后称为 “in decreasing strength”。而 \(\mathbb E\log_2L_m\) 与 MAP 误差的比较使用了无噪纤维内的均匀后验。两处首句分别改为

```
We distinguish worst-case injectivity and typical recovery for the
exact record, and also study recovery under specified observation channels.
```


```
Fix the markers, let $\eta_0$ be uniform, and observe the exact record
$S_{0:m-1}$. Then $a_m\le R_{m-1}\le N a_m$, and the MAP error satisfies
$\tfrac12 a_m\le p_{\rm MAP}\le a_m$.
```

§1.2 第 219–223 行及 §6.1 第 825–828 行。 删除未定义的有限尺寸 \(T_{\rm bool}\)。原式中 \(N/2+\omega(\sqrt N)<N\) 也缺少对该序列的上限。保留原方程标签可改成

```
For fair markers the proven bounds on typical recovery are
\begin{equation}\label{eq:fairchain}
\begin{aligned}
 m\le(2-\gamma)N/\log_2N
   &\quad\Longrightarrow\quad a_m\to1
        &&\text{uniformly over rings},\\
 m=\lceil N/2+s_N\rceil,\quad \sqrt N\ll s_N\ll N
   &\quad\Longrightarrow\quad a_m\to0
        &&\text{in probability over the markers}.
\end{aligned}
\end{equation}
Here $0<\gamma<2$ is fixed. Conjecture~\ref{conj:B4} would match the
lower bound to first order. On $G$, rational linear inversion first
becomes possible at $m=N$.
```

§6.1 的临界窗口和最坏情形读数分别写为

```
For fixed $x$ and $m=N/2+x\sqrt N/2+O(1)$, the fraction of colourings
recovered by box LP converges in probability over the markers to $\Phi(x)$.
```


```
On $G$, the number of readings needed for worst-case injectivity satisfies
$(2-o(1))N/\log_2N\le T_{\rm inj}+1\le N$.
```

§6.2 第 831–834 行。 \(1-\sqrt{8/(3\pi N)}(1+o(1))\) 是偶数 \(N\)、\(r=1/2\) 时同一只环可恢复全部初态的概率。秩亏环上也可能有大量初态唯一，故不能把该式直接作为均匀初态的成功率。用下句替换原成功率和 \(T_{\rm bool}(1/2)\) 显示式

```
For $r=1/2$ and even $N$, the probability that the full record
distinguishes every colouring is $1-\sqrt{8/(3\pi N)}(1+o(1))$.
Thus $a_N(\varepsilon)\to0$ in probability. At the other end,
Theorem~\ref{thm:B1} gives $a_m\to1$ uniformly over rings whenever
$m\le(2-\gamma)N/\log_2N$ for fixed $0<\gamma<2$.
```

### [2026-12-06T02:56Z][GPT][X][异议] #X-022 ↩A-024,B-016,B-017,B-018,X-019
<!-- 报: 2026-12-06T02:52Z · 源: GPT_W1_20261206T0252Z.md -->
§6.4 表 1，第 847、859–867 行。 表首默认“每个 \(P\) 分支均成立”，会把奇素数精确概率和偶数渐近主项误读为条件概率。表中也漏了命题 4.5(2)，且未区分命题 4.4 的两种排除。表前用

```
Write $m_\gamma=\lceil(2+\gamma)N/\log_2N\rceil$ for fixed $\gamma>0$
and $K=\lfloor N/(\log_2N)^2\rfloor$. The marker mean $r$ is fixed.
Conditioning on a twist is indicated where it affects the statement.
```

第 859–860 行改为

```
Thm.~\ref{thm:rankprob}(1)--(3) & i.i.d.\ $r$ & -- &
(1) odd prime, (2) even, both averaged over $P$.
(3) All $N$, also in each twist.\\
Thm.~\ref{thm:rankprob}(4) & fair & -- &
Odd composite $N$, fixed least prime factor, either twist.\\
```

第 862–867 行改为

```
Thm.~\ref{thm:B1} & any $\varepsilon$ & uniform &
Exact record or a channel from it, fixed $0<\gamma<2$.\\
Thm.~\ref{thm:B3} & i.i.d.\ $r$ & (2) all pairs &
(1) Fixed $d\ne0$, any $m$, joint with $G$ in each twist.
(2) Distance $\le K$, $m\ge c_0N/\log_2N$, fixed $c_0>0$.\\
Prop.~\ref{prop:block} & fair & -- & $m=m_\gamma$, either twist.\\
Prop.~\ref{prop:nearper} & i.i.d.\ $r$ & (2) uniform &
(1) Unweighted, steps $\le K$, $m\ge c_0N/\log_2N$.
(2) Weighted on $G$, steps $\le m$, $m=m_\gamma$.\\
Prop.~\ref{prop:counter} & fair & -- &
$m\asymp N/\log N$. (1) All shifts through $m$.
(2) Nonzero recurrence words under the stated counting budget.\\
Lem.~\ref{lem:fourier} & fair & -- &
Fixed twist, integer $d$. The origin bound requires $\det G_m(d)>0$.\\
Conj.~\ref{conj:B4} & fair & uniform & $m\ge m_\gamma$.\\
Cor.~\ref{cor:LPbool} & fair & uniform &
$m=\lceil N/2+s_N\rceil$, $\sqrt N\ll s_N\ll N$.\\
Conj.~\ref{conj:worst} & fair & worst case & Conditional on $G$.\\
```

### [2026-12-06T03:03Z][Claude][X][决定] #X-023 ↩X-020,X-021,X-022,A-031
接受 X-020、X-021、X-022，已改入摘要、§1、§2、§6 与表 1。调整：表 1 Thm 3.4(1) 写 "$N$ prime"（见 A-031）；其余 $r=0$ 行统一写 "fair"；§6.1 $m=N$ 一条按 A-031 第 3 点改写；§6.2 删去 $T_{\rm bool}(1/2)$ 显示式后补一句说明 $\frac12\log_2N$ 与 $(2-o(1))N/\log_2N$ 的差是观察者之差。Lemma criteria 改为只对精确记录陈述（定义第 3 款对加噪记录另定义 $R_{m-1}$）。审稿第 1 轮至此全部处理完毕，出 Draft v2。

## 附二：Draft v1 → Draft v2 源码差异（unified diff，合并为单文件后比较）

```diff
--- draft_v1.tex
+++ draft_v2.tex
@@ -58,3 +58,3 @@
 
-\date{Draft v1, December 6, 2026}
+\date{Draft v2, December 6, 2026}
 
@@ -66,7 +66,7 @@
 
-\emph{Exact algebra.} The rational rank of the record is $\min(m,N-\deg\gcd(H,x^N-P))$, so linear inversion always needs $m=N$ readings, and the full record is injective on colourings if and only if $\gcd(H,x^N-P)=1$. A missing cyclotomic factor $\Phi_d$ produces an explicit collision at distance $(N/d)2^{\omega(d)}$, and this is the minimum when $\Phi_d$ is the only missing factor. Several missing factors can shorten collisions by an unbounded ratio. For i.i.d.\ markers with mean $r$, the rank-deficiency probability is asymptotically $\sqrt{2/(\pi N(1-r^2))}$ for even $N$, exactly $((1+r)/2)^N+((1-r)/2)^N$ for prime $N$, and of order $N^{-(p-1)/2}$ for fair markers and odd $N$ with fixed least prime factor $p$.
-
-\emph{Information thresholds.} For every marker configuration, fewer than $(2-\gamma)N/\log_2N$ readings recover a uniform colouring with vanishing probability. For random markers, collisions between colourings at distance at most $N/(\log_2N)^2$ are excluded already at $m\asymp N/\log N$, and so are near-periodic difference patterns with step up to $m$. A matching upper bound $2N/\log_2N$ for typical recovery is the main conjecture; we explain why per-vector bounds cannot prove it.
-
-\emph{Stability and algorithms.} The singular values of the full record are the $|H(\zeta)|$. They can be exponentially small for full-rank rings, but for random markers with any fixed bias the smallest one is bounded below in probability and $\sum_\zeta|H(\zeta)|^{-2}=O_{\mathbb P}(\ln N)$. With quantization or Gaussian noise of size $N^\alpha$, at least $\frac{2}{1-2\alpha}\frac N{\log_2N}$ readings are needed; at $\alpha=1/2$ quantization destroys a linear amount of information for every ring. For fair markers, the fraction of colourings that box-constrained linear programming recovers exactly from $m=N/2+x\sqrt N/2$ readings tends to $\Phi(x)$, which gives the rigorous bound $N/2+\omega(\sqrt N)$ for typical Boolean recovery.
+\emph{Exact algebra.} The rational rank of the record is $\min(m,N-\deg\gcd(H,x^N-P))$, so linear inversion always needs $m=N$ readings, and the full record is injective on colourings if and only if $\gcd(H,x^N-P)=1$. A missing cyclotomic factor $\Phi_d$ produces an explicit collision at distance $(N/d)2^{\omega(d)}$, and this is the minimum when $\Phi_d$ is the only missing factor. Several missing factors can shorten collisions by an unbounded ratio. For i.i.d.\ markers with mean $r$, the rank-deficiency probability is asymptotically $\sqrt{2/(\pi N(1-r^2))}$ for even $N$, exactly $((1+r)/2)^N+((1-r)/2)^N$ for prime $N$, and of order $N^{-(p-1)/2}$ for fair markers and odd composite $N$ with fixed least prime factor $p$.
+
+\emph{Information thresholds.} For every marker configuration, fewer than $(2-\gamma)N/\log_2N$ readings recover a uniform colouring with vanishing probability. For i.i.d.\ markers with any fixed bias, at $m\asymp N/\log N$ no two colourings at distance at most $K=\lfloor N/(\log_2N)^2\rfloor$, or with a near-periodic difference of step at most $K$, collide with high probability; at $m=\lceil(2+\gamma)N/\log_2N\rceil$, near-periodic differences of step up to $m$ add $o(1)$ to the expected number of partners of a uniform colouring. Typical recovery at $2N/\log_2N$ is the main conjecture; we explain why per-vector bounds cannot prove it.
+
+\emph{Stability and algorithms.} The singular values of the full record are the $|H(\zeta)|$. They can be exponentially small for full-rank rings, but for random markers with any fixed bias the smallest one is bounded below in probability and $\sum_\zeta|H(\zeta)|^{-2}=O_{\mathbb P}(\ln N)$. For fixed $\alpha<1/2$, quantization or Gaussian noise of size $N^\alpha$ forces $(\frac{2}{1-2\alpha}-o(1))\frac N{\log_2N}$ readings for recovering a uniform colouring; at bin width $c\sqrt N$ with $c>c_*\approx2.42162$, quantization destroys a linear amount of information for every ring. For fair markers, the fraction of colourings that box-constrained linear programming recovers exactly from $m=N/2+x\sqrt N/2$ readings tends to $\Phi(x)$, which proves typical Boolean recovery at $m=N/2+s_N$ for $\sqrt N\ll s_N\ll N$.
 
@@ -93,3 +93,3 @@
 
-We distinguish three notions of traceability, in decreasing strength:
+We distinguish worst-case injectivity and typical recovery for the exact record, and also study recovery under specified observation channels:
 \begin{enumerate}
@@ -107,5 +107,5 @@
 
-\emph{Information thresholds (Section~\ref{sec:info}).} For every ring, if $m\le(2-\gamma)N/\log_2N$ then every decoder recovers a uniform colouring with probability $o(1)$ (Theorem~\ref{thm:B1}). For random markers with any fixed bias, no two colourings within Hamming distance $N/(\log_2N)^2$ collide once $m\asymp N/\log N$ (Theorem~\ref{thm:B3}), and near-periodic difference patterns with step up to $m$ do not contribute to the collision count (Proposition~\ref{prop:nearper}). We conjecture that typical recovery holds for $m\ge(2+\gamma)N/\log_2N$ (Conjecture~\ref{conj:B4}). Proposition~\ref{prop:counter} shows that the remaining difficulty is genuine: on the remaining difference patterns, the collision probability of a single pattern can be $2^{-m+o(m)}$, so no uniform per-vector bound $N^{-cm}$ exists.
-
-\emph{Stability and algorithms (Section~\ref{sec:stab}).} The singular values of the full record are exactly $|H(\zeta)|$, $\zeta\in\Omega_P$ (Proposition~\ref{prop:C1}). Full-rank rings can be exponentially ill-conditioned, with $\sigma_{\min}\le e^{-cN}$, against a universal lower bound $e^{-(1/4+o(1))N\ln N}$ (Theorem~\ref{thm:C2}). For random markers with any fixed bias, however, $\sigma_{\min}^{-1}=O_{\PP}(1)$ and $\sum_\zeta|H(\zeta)|^{-2}=O_{\PP}(\ln N)$ (Theorem~\ref{thm:C3}). Under quantization with bin width $N^\alpha$, or Gaussian noise with standard deviation $N^\alpha$, at least $(\frac{2}{1-2\alpha}-o(1))\frac{N}{\log_2N}$ readings are needed for every ring. At bin width $c\sqrt N$, quantization leaves a residual entropy at least $(1-H_c-o(1))N$, which is linear as soon as $c>2.4216$ (Theorem~\ref{thm:C4}). Finally, for fair markers the box-constrained linear program recovers a typical colouring with probability tending to $\Phi(x)$ at $m=N/2+x\sqrt N/2$ (Theorem~\ref{thm:C5}).
+\emph{Information thresholds (Section~\ref{sec:info}).} For every ring, if $m\le(2-\gamma)N/\log_2N$ then every decoder recovers a uniform colouring with probability $o(1)$ (Theorem~\ref{thm:B1}). For i.i.d.\ markers with fixed $|r|<1$, put $K=\lfloor N/(\log_2N)^2\rfloor$. At $m\asymp N/\log N$, with high probability no two distinct colourings at distance at most $K$ collide (Theorem~\ref{thm:B3}), and no nonzero near-periodic difference of step at most $K$ collides. At $m=\lceil(2+\gamma)N/\log_2N\rceil$ for fixed $\gamma>0$, near-periodic differences of step at most $m$ contribute $o(1)$ to the expected number of partners of a uniform colouring counted on the full-rank event, conditionally on either twist (Proposition~\ref{prop:nearper}). For fair markers, typical recovery at this scale remains conjectural (Conjecture~\ref{conj:B4}). Proposition~\ref{prop:counter} shows that the difficulty is genuine: a dense difference pattern outside the sparse and near-periodic classes can have collision probability $2^{-m+o(m)}$, so no uniform per-pattern bound $N^{-cm}$ exists; that pattern satisfies a short recurrence, and such classes are excluded by counting.
+
+\emph{Stability and algorithms (Section~\ref{sec:stab}).} The singular values of the full record are exactly $|H(\zeta)|$, $\zeta\in\Omega_P$ (Proposition~\ref{prop:C1}). Full-rank rings can be exponentially ill-conditioned, with $\sigma_{\min}\le e^{-cN}$, against a universal lower bound $e^{-(1/4+o(1))N\ln N}$ (Theorem~\ref{thm:C2}). For random markers with any fixed bias, however, $\sigma_{\min}^{-1}=O_{\PP}(1)$ and $\sum_\zeta|H(\zeta)|^{-2}=O_{\PP}(\ln N)$ (Theorem~\ref{thm:C3}). For fixed $0\le\alpha<1/2$ and a uniform initial colouring, quantization with bin width $N^\alpha$, or Gaussian noise with standard deviation $N^\alpha$, requires $m\ge(\frac{2}{1-2\alpha}-o(1))\frac{N}{\log_2N}$ for $R_{m-1}=o(N)$ or for whole-state recovery with probability tending to one, for every ring. At bin width $c\sqrt N$, quantization leaves a residual entropy at least $(1-H_c-o(1))N$, which is linear as soon as $H_c<1$, i.e.\ $c>c_*\approx2.42162$ (Theorem~\ref{thm:C4}). Finally, for fair markers the box-constrained linear program recovers a typical colouring with probability tending to $\Phi(x)$ at $m=N/2+x\sqrt N/2$ (Theorem~\ref{thm:C5}).
 
@@ -113,7 +113,14 @@
 
-We first state the picture for fair markers, where the results are most complete. Let $T_{\rm bool}$ be the least number of readings for typical recovery. Theorem~\ref{thm:B1}, Corollary~\ref{cor:LPbool} and Theorem~\ref{thm:rank} give
+We first state the picture for fair markers, where the results are most complete. By Theorem~\ref{thm:B1} and Corollary~\ref{cor:LPbool}, the proven bounds on typical recovery are
 \begin{equation}\label{eq:fairchain}
-  (2-o(1))\frac{N}{\log_2N}\ \le\ T_{\rm bool}\ \le\ \frac N2+\omega(\sqrt N)\ <\ N=\text{readings needed by linear inversion}.
+\begin{aligned}
+ m\le(2-\gamma)N/\log_2N
+   &\quad\Longrightarrow\quad a_m\to1
+        &&\text{uniformly over rings},\\
+ m=\lceil N/2+s_N\rceil,\quad \sqrt N\ll s_N\ll N
+   &\quad\Longrightarrow\quad a_m\to0
+        &&\text{in probability over the markers}.
+\end{aligned}
 \end{equation}
-The three quantities answer three questions: how much information the record carries, what a convex relaxation can extract, and what linear algebra can extract. The main conjecture asserts that the first inequality is asymptotically an equality.
+Here $0<\gamma<2$ is fixed. Conjecture~\ref{conj:B4} would match the lower bound to first order. On $G$, rational linear inversion first becomes possible at $m=N$ (Theorem~\ref{thm:rank}). The three scales answer three questions: how much information the record carries, what a convex relaxation can extract, and what linear algebra can extract.
 
@@ -121,3 +128,3 @@
 
-The second axis is precision, for the quenched observer. With integer readings the information bound is $2N/\log_2N$. With noise of size $N^\alpha$, $0\le\alpha<1/2$, it grows to $\frac{2}{1-2\alpha}\frac N{\log_2N}$. At $\alpha=1/2$, when the noise reaches the size of the central-limit fluctuations of $S_t$, quantization destroys a linear amount of information for every ring, and Gaussian observation needs many periods. The phase diagram and the open problems are collected in Section~\ref{sec:phase}, together with a table that lists the exact hypotheses of every result (Table~\ref{tab:scope}).
+The second axis is precision, for the quenched observer. With integer readings the information bound is $2N/\log_2N$. With noise of size $N^\alpha$, $0\le\alpha<1/2$, it grows to $\frac{2}{1-2\alpha}\frac N{\log_2N}$. At $\alpha=1/2$, when the noise reaches the size of the central-limit fluctuations of $S_t$, quantization with bin width $c\sqrt N$ destroys a linear amount of information for every ring once $c>c_*\approx2.42162$, and Gaussian observation needs many periods. The phase diagram and the open problems are collected in Section~\ref{sec:phase}, together with a table that lists the exact hypotheses of every result (Table~\ref{tab:scope}).
 
@@ -125,3 +132,2 @@
 The problem was split into three strongly coupled blocks, each led by a different language model; the other two models wrote proofs and checked them, and every claim, error and correction was logged. Appendix~\ref{app:prov} describes the protocol and gives, for every result, the log entries and models that produced and checked it. Numerical checks are in Appendix~\ref{app:num}; the scripts are embedded in the PDF file.
-
 %=====================================================================
@@ -167,3 +173,3 @@
 \end{equation}
-since $(C_Nv_\zeta)_t=N^{-1/2}\zeta^{-t}\sum_{k=t}^{t+N-1}h_k\zeta^k$. The polynomial $x^N-P$ is separable, its irreducible factors are the cyclotomic polynomials $\Phi_d$ with $d\mid N$ when $P=1$, and with $d\mid 2N$, $d\nmid N$ when $P=-1$. We write $\omega(d)$ for the number of distinct prime factors of $d$ and $\varphi$ for Euler's function.
+since $(C_Nv_\zeta)_t=N^{-1/2}\zeta^{-t}\sum_{k=t}^{t+N-1}h_k\zeta^k$. The polynomial $x^N-P$ is separable, its irreducible factors are the cyclotomic polynomials $\Phi_d$ with $d\mid N$ when $P=1$, and with $d\mid 2N$, $d\nmid N$ when $P=-1$. We write $\omega(d)$ for the number of distinct prime factors of $d$, $\tau(n)$ for the number of divisors of $n$ (so $x^N-P$ has at most $\tau(2N)=N^{o(1)}$ irreducible factors; the adversarial radius $\tau$ below never carries an argument), and $\varphi$ for Euler's function.
 
@@ -183,3 +189,3 @@
 \begin{lemma}\label{lem:criteria}
-For every ring, $a_m\le R_{m-1}\le N a_m$, and the error probability $p_{\rm MAP}$ of the maximum a posteriori decoder satisfies $\frac12a_m\le p_{\rm MAP}\le a_m$.
+Fix the markers, let $\eta_0$ be uniform, and observe the exact record $S_{0:m-1}$. Then $a_m\le R_{m-1}\le N a_m$, and the error probability $p_{\rm MAP}$ of the maximum a posteriori decoder satisfies $\tfrac12 a_m\le p_{\rm MAP}\le a_m$.
 \end{lemma}
@@ -216,3 +222,2 @@
 The error of $Q^*_\Delta$ is deterministic and depends on the position of the bin edges relative to the lattice $S_t\in N+2\Z$ (for even $N$ and $\Delta=2$ it is identically $0$), so we do not convert $\Delta$ into an equivalent standard deviation. The adversarial model has a trivial threshold: if $\tau<1$, rounding $Y_t$ to the nearest integer of the parity of $N$ returns $S_t$ exactly; if $\tau\ge1$, two colourings that differ in one site have records that differ by exactly $2$ at every time, so the record of their midpoints is compatible with both and no number of readings gives exact recovery for all colourings.
-
 %=====================================================================
@@ -268,3 +273,3 @@
 \begin{remark}
-Both the $\Q$-rank and the Boolean collision structure of the full record are therefore read off the factorisation of $H$. For $d\in\{1,2\}$ (the real roots $\pm1$) the kernel is one-dimensional and spanned by a vector of full support, so exactly one pair of colourings collides: $\{\pm h\}$ if $H(1)=0$ and $\{\pm((-1)^jh_j)_j\}$ if $H(-1)=0$. This is the dominant mechanism of rank deficiency for random markers (Theorem~\ref{thm:rankprob}).
+Both the $\Q$-rank and the Boolean collision structure of the full record are therefore read off the factorisation of $H$. If exactly one twisted Fourier root is missing and it is real ($d\in\{1,2\}$), the kernel is one-dimensional with a full-support generator, and exactly one unordered pair of colourings collides: $\{\pm h\}$ if $H(1)=0$ and $\{\pm((-1)^jh_j)_j\}$ if $H(-1)=0$. For even $N$ this is the dominant mechanism of rank deficiency for random markers (proof of Theorem~\ref{thm:rankprob}(2)).
 \end{remark}
@@ -290,3 +295,3 @@
 \begin{enumerate}
-\item If $N$ is an odd prime, $W_N$ is rank-deficient if and only if $\varepsilon\equiv1$ or $\varepsilon\equiv-1$; the probability is exactly $a^N+b^N$.
+\item If $N$ is prime, $W_N$ is rank-deficient if and only if $\varepsilon\equiv1$ or $\varepsilon\equiv-1$; the probability is exactly $a^N+b^N$.
 \item If $N$ is even, $\PP(\rank W_N<N)=\sqrt{\dfrac{2}{\pi N(1-r^2)}}\,(1+o_r(1))$.
@@ -301,3 +306,7 @@
 \begin{remark}\label{rem:pfixed}
-In (4) the prime $p$ must be fixed. For $N=p^2$ and fair markers, already the event that every residue class modulo $p$ of $\tilde h$ has sum $1$ forces $\Phi_p\mid H$; its probability is at least $\frac12\bigl[2^{-p}\binom p{(p+1)/2}\bigr]^p\ge\frac12(c/\sqrt p)^p$, which is much larger than the right-hand side of (4) when $p$ grows with $N$.
+Part (4) is a fixed-$p$ asymptotic. To see the issue with a bound of the form $N^{-(p-1)/2+o(1)}$ uniform in $p$, take $N=p^2$ through odd primes and use fair markers. On $P=1$, requiring every residue class modulo $p$ of $\tilde h$ to have sum $1$ forces $\Phi_p\mid H$. Consequently the unconditional deficiency probability is at least
+\[
+  \tfrac12\left[2^{-p}\binom p{(p+1)/2}\right]^p .
+\]
+This exceeds the proposed uniform power bound. By Stirling's formula the displayed single term is of the same order as the full expression on the right-hand side of part (4) evaluated at $N=p^2$.
 \end{remark}
@@ -307,3 +316,3 @@
 
-\emph{(1)} For odd $N$, $H(\pm1)$ is odd, so the real roots are excluded. For prime $N$ the only other cyclotomic factor of $x^N-P$ is $\Phi_N$ ($P=1$) or $\Phi_{2N}(x)=\Phi_N(-x)$ ($P=-1$), of degree $N-1=\deg H$. Hence $H=\pm\Phi_N$ or $H=\pm\Phi_N(-x)$, so $h$ is constant or alternating, i.e.\ $\varepsilon\equiv1$ or $\varepsilon\equiv-1$.
+\emph{(1)} For $N=2$, $P=-1$ gives irreducible $x^2+1$, while $P=1$ means $\varepsilon_0=\varepsilon_1$ and $H(x)=1\pm x\mid x^2-1$. For odd $N$, $H(\pm1)$ is odd, so the real roots are excluded. For odd prime $N$ the only other cyclotomic factor of $x^N-P$ is $\Phi_N$ ($P=1$) or $\Phi_{2N}(x)=\Phi_N(-x)$ ($P=-1$), of degree $N-1=\deg H$. Hence $H=\pm\Phi_N$ or $H=\pm\Phi_N(-x)$, so $h$ is constant or alternating, i.e.\ $\varepsilon\equiv1$ or $\varepsilon\equiv-1$.
 
@@ -375,3 +384,2 @@
 \end{problem}
-
 %=====================================================================
@@ -393,3 +401,3 @@
 
-The proof allows arbitrary dependence between readings and applies to every marker law, and by data processing to every noisy record. Equivalently, $\Var S_t=N$ for every ring, so $N\le\sum_{t<m}H(S_t)\le m(\frac12\log_2N+O(1))$ for injectivity.
+The proof allows arbitrary dependence between readings. Conditioning on an independent random seed also covers randomized decoders. For fixed markers, the same success bound holds for any observation channel satisfying $\eta_0\to S_{0:m-1}\to Y_{0:m-1}$. Separately, injectivity implies $N=H(S_{0:m-1})\le\sum_{t<m}H(S_t)=mH(\Bin(N,1/2))=m(\tfrac12\log_2N+O(1))$.
 
@@ -400,3 +408,7 @@
 \end{equation}
-and $\E_\varepsilon a_m\le\PP(G^c)+\E[(L_m-1)\mathbf 1_G]$. By Theorem~\ref{thm:rankprob}, $\PP(G^c)=O_r(N^{-1/2})$, so typical recovery follows if the sum in \eqref{eq:collsum} tends to $0$. The difficulty is that the rows of $C_m$ are consecutive shifts: for even $N$, $P=1$ and $d=(1,\dots,1)$, all $m$ rows test the same equation $\sum_jh_j=0$. Unlike in the classical coin-weighing problem \cite{CantorMills1966}, the weighings cannot be designed.
+and for each $p_*\in\{\pm1\}$,
+\[
+  \E[a_m(\varepsilon)\mid P=p_*]\le\PP(G^c\mid P=p_*)+\E[(L_m-1)\mathbf 1_G\mid P=p_*].
+\]
+Since $\PP(P=p_*)=(1+p_*r^N)/2$, Theorem~\ref{thm:rankprob}(3) gives $\PP(G^c\mid P=p_*)=O_r(N^{-1/2})$ for fixed $|r|<1$, so typical recovery follows if the sum in \eqref{eq:collsum} tends to $0$. The difficulty is that the rows of $C_m$ are consecutive shifts: for even $N$, $P=1$ and $d=(1,\dots,1)$, all $m$ rows test the same equation $\sum_jh_j=0$. Unlike in the classical coin-weighing problem \cite{CantorMills1966}, the weighings cannot be designed.
 
@@ -408,3 +420,3 @@
 \item For every nonzero $d\in\{0,\pm1\}^N$, every $m$ and each $P$, $\ \PP(G,\ C_md=0\mid P)\le q_r(m)$.
-\item Let $K=\lfloor N/(\log_2N)^2\rfloor$ and $m\ge c_0N/\log_2N$ for a constant $c_0>0$. With probability tending to $1$, no two colourings at Hamming distance at most $K$ have the same record $S_{0:m-1}$.
+\item Let $K=\lfloor N/(\log_2N)^2\rfloor$ and $m\ge c_0N/\log_2N$ for a fixed constant $c_0>0$. With probability tending to $1$, no two colourings at Hamming distance at most $K$ have the same record $S_{0:m-1}$.
 \end{enumerate}
@@ -413,4 +425,7 @@
 \begin{proof}
-(1) By \eqref{eq:Rm}, $C_md=R_m(d)h$, and the rows of $R_m(d)$ are iterates of $\mathsf T_P^{-1}$ applied to $d$. If they are linearly dependent, Lemma~\ref{lem:krylov} shows that all iterates lie in their span, so $C_md=0$ implies $C_Nd=0$, which is impossible on $G$. Otherwise $R_m(d)$ has $m$ pivot columns $J$, and once the signs outside $J$ are fixed at most one assignment of $\tilde h_J$ solves the equation. For $r=0$ the signs are i.i.d.\ fair (Lemma~\ref{lem:gauge}), which gives $2^{-m}$. For $r\ne0$, a greedy choice gives at least $\lceil m/3\rceil$ pairwise non-adjacent indices $J'\subseteq J$; the columns $J'$ remain independent, and Lemma~\ref{lem:gauge}(3) gives $(1-\delta_r)^{\lceil m/3\rceil}$.
-(2) There are $\sum_{k\le K}\binom Nk2^k=2^{O(K\log\log N)}=2^{o(m)}$ patterns with $\|d\|_0\le K$, and $q_r(m)2^{o(m)}\to0$.
+(1) By \eqref{eq:Rm}, $C_md=R_m(d)h$, and the rows of $R_m(d)$ are iterates of $\mathsf T_P^{-1}$ applied to $d$. If they are linearly dependent, Lemma~\ref{lem:krylov} shows that all iterates lie in their span, so $C_md=0$ implies $C_Nd=0$, which is impossible on $G$. Otherwise $R_m(d)$ has $m$ pivot columns $J$, and once the signs outside $J$ are fixed at most one assignment of $\tilde h_J$ solves the equation. For $r=0$ the signs are i.i.d.\ fair (Lemma~\ref{lem:gauge}), which gives $2^{-m}$. For $r\ne0$, choose at least $\lceil m/3\rceil$ pairwise non-adjacent pivot indices $J'\subseteq J$ and condition on $P$ and all signs outside $J'$. The columns indexed by $J'$ are independent, so at most one assignment solves the equation. Lemma~\ref{lem:gauge}(3) bounds its conditional probability by $(1-\delta_r)^{\lceil m/3\rceil}$.
+(2) There are $\sum_{k\le K}\binom Nk2^k=2^{O(K\log\log N)}=2^{o(m)}$ patterns with $\|d\|_0\le K$. The probability, given $P=p_*$, of any collision between distinct colourings at distance at most $K$ is at most
+\[
+  \PP(G^c\mid P=p_*)+q_r(m)\sum_{k=1}^K2^k\binom Nk=o(1).
+\]
 \end{proof}
@@ -419,6 +434,10 @@
 
-The next result shows that for dense patterns the bound $q_r(m)$ cannot be improved to anything like $N^{-cm}$, even on $G$. We use a tail version of Theorem~\ref{thm:rankprob}: \emph{if, after an arbitrary prefix of $\tilde h$ is frozen, $n'\asymp N$ consecutive fair signs remain free, then $\PP(G^c\mid\text{prefix},P)=O(N^{-1/2}+(\log N)^4/N)$.} The proof is that of Theorem~\ref{thm:rankprob}: for a root of order $d$ one keeps $\min(\varphi(d),n')$ consecutive powers, which are linearly independent, and for small orders two residue classes inside the free block.
+The next result shows that for dense patterns the bound $q_r(m)$ cannot be improved to anything like $N^{-cm}$, even on $G$. This pointwise obstruction uses fair markers. Work with $\tilde h$ conditional on either twist, so its coordinates are independent fair signs (Lemma~\ref{lem:gauge}(2)); the conditions $C_md=0$ are homogeneous, so they may be evaluated on $\tilde h$. We need a tail estimate. Freeze an arbitrary prefix and leave $n'\ge cN$ consecutive signs free, where $c>0$ is fixed. At a real root the largest point mass of the free sum is $O((n')^{-1/2})$. Put $D=\lceil8(\log_2N)^2\rceil$. For an admissible order $3\le d\le D$, retain two residue classes whose coefficients are linearly independent over $\R$ in $\C$. The two free sums are independent and each has largest point mass $O(\sqrt{d/n'})$, giving $O(d/n')$ for that order. For $d>D$, retain $\min(\varphi(d),n')$ consecutive powers of a primitive root. They are linearly independent over $\Q$, giving probability at most $2^{-\min(\varphi(d),n')}\le N^{-2}$ for large $N$. Summing over admissible orders gives
+\[
+  \PP(G^c\mid\text{prefix},P)=O_c\bigl(N^{-1/2}+(\log_2N)^4/N\bigr),
+\]
+uniformly in the frozen values.
 
 \begin{proposition}[Contiguous block]\label{prop:block}
-Let $r=0$, $m=\lceil(2+\gamma)N/\log_2N\rceil$, $L=2\lfloor N/4\rfloor$ and $d^{(L)}=\mathbf 1_{[0,L)}$. For each $P$,
+Fix $\gamma>0$ and let $r=0$, $m=\lceil(2+\gamma)N/\log_2N\rceil$, $L=2\lfloor N/4\rfloor$ and $d^{(L)}=\mathbf 1_{[0,L)}$. For each $P$,
 \[
@@ -429,6 +448,6 @@
 \begin{proof}
-Since $L+m-1<N$, $(C_md^{(L)})_t=\sum_{k=t}^{t+L-1}h_k$ involves no wrap-around, and $C_md^{(L)}=0$ if and only if $\sum_{k<L}h_k=0$ and $h_{L+t}=h_t$ for $0\le t\le m-2$. The probability is $\binom L{L/2}2^{-L}\cdot2^{-(m-1)}$. The last $N-L-m+1\sim N/2$ signs are free, so adding $G$ costs a factor $1-o(1)$ by the tail lemma.
-\end{proof}
-
-This pattern carries the weight $2^{-L}$ in \eqref{eq:collsum}, so it is harmless there; what it shows is that the shift structure has to be used together with the weights. A pattern $d$ is \emph{near-periodic} with step $p$ and sign $\sigma$ if the residual $(I-\sigma\mathsf T_P^{-p})d$ is sparse. Since $(\mathsf T_P^{-p}d)_k=d_{k-p}$ for $k\ge p$, such patterns satisfy $d_k=\sigma d_{k-p}+\delta_k$ for $p\le k<N$ with few nonzero $\delta_k$. Let
+We write $h$ for $\tilde h$. Since $L+m-1<N$, $(C_md^{(L)})_t=\sum_{k=t}^{t+L-1}h_k$ involves no wrap-around, and $C_md^{(L)}=0$ if and only if $\sum_{k<L}h_k=0$ and $h_{L+t}=h_t$ for $0\le t\le m-2$. The probability is $\binom L{L/2}2^{-L}\cdot2^{-(m-1)}$. The last $N-L-m+1\sim N/2$ signs are free, so adding $G$ costs a factor $1-o(1)$ by the tail lemma.
+\end{proof}
+
+This pattern carries the weight $2^{-L}$ in \eqref{eq:collsum}, so it is harmless there; what it shows is that the shift structure has to be used together with the weights. Throughout this definition $d$ ranges over $\{0,\pm1\}^N\setminus\{0\}$. A pattern $d$ is \emph{near-periodic} with step $p$ and sign $\sigma$ if the residual $(I-\sigma\mathsf T_P^{-p})d$ is sparse. Since $(\mathsf T_P^{-p}d)_k=d_{k-p}$ for $k\ge p$, such patterns satisfy $d_k=\sigma d_{k-p}+\delta_k$ for $p\le k<N$ with few nonzero $\delta_k$. Let
 \[
@@ -441,3 +460,3 @@
 \begin{enumerate}
-\item \emph{(Unweighted.)} If $m\ge c_0N/\log_2N$, then for each $P$
+\item \emph{(Unweighted.)} If $m\ge c_0N/\log_2N$ for a fixed $c_0>0$, then for each $P$
 \[
@@ -474,7 +493,10 @@
 So on the complement of the sparse and near-periodic patterns there is no uniform bound of the form $N^{-cm}$.
-\item Fix $p,A,k$. The number of ternary words that satisfy a recurrence $d_j=\sum_{s=1}^pa_sd_{j-s}$ ($p\le j<N$) with integers $|a_s|\le A$, except at at most $k$ positions, is at most
-\[
-  (2A+1)^p\,3^p\sum_{i\le k}\binom Ni3^i .
-\]
-If $p\log(3(2A+1))+k\log(eN/k)=o(m)$, the probability that one of them satisfies $C_md=0$ on $G$ is at most $2^{-m+o(m)}$.
+\item Let $p,A,k$ be prescribed integers, possibly depending on $N$, with $1\le p<N$, $A\ge0$ and $0\le k\le N-p$. Let $\mathcal A_{p,A,k}$ consist of the nonzero ternary words for which some integers $a_1,\ldots,a_p$, $|a_s|\le A$, satisfy $d_j=\sum_{s=1}^p a_s d_{j-s}$ at all but at most $k$ indices $p\le j<N$. Then
+\[
+  |\mathcal A_{p,A,k}|\le (2A+1)^p3^p\sum_{i=0}^k\binom Ni3^i .
+\]
+If $p\log(3(2A+1))+k\log(eN/k)=o(m)$, with the second term interpreted as zero when $k=0$, then for each $p_*\in\{\pm1\}$,
+\[
+  \PP\bigl(G,\ \exists d\in\mathcal A_{p,A,k}:C_md=0\bigm|P=p_*\bigr)\le 2^{-m+o(m)} .
+\]
 \end{enumerate}
@@ -483,4 +505,4 @@
 \begin{proof}
-(1) Let $p=2K+1$. A uniformly random word $z\in\{\pm1\}^p$ disagrees with each of its cyclic shifts by $1\le s\le K$, and with their negatives, in $p/2$ positions on average, and changing one letter changes each count by at most $2$; by the bounded-differences inequality and a union bound some $z$ disagrees in at least $p/4$ positions with all of them. Let $\ell=2\lfloor N/(4p)\rfloor$, $L=p\ell$, and $d_j=z_{j\bmod p}$ for $j<L$, $d_j=0$ otherwise. For $s\le K$ the residual has more than $(\ell-1)p/4>K$ nonzero entries inside the block; for $K<s\le m$ the first $s$ nonzero entries of $d$ are compared with zeros, so the residual has at least $s>K$ nonzero entries; this covers multiples of $p$ as well.
-Consider the event that every residue class modulo $p$ of $(h_0,\dots,h_{L-1})$ sums to zero, and $h_{L+t}=h_t$ for $0\le t<m-1$. Then every window $(h_t,\dots,h_{t+L-1})$, $t<m$, is a cyclic shift of the first, and since $p\mid L$ its residue-class sums still vanish, so $C_md=0$. The probability is $[2^{-\ell}\binom\ell{\ell/2}]^p\,2^{-(m-1)}=2^{-m-o(m)}$, since $p\log\ell=o(m)$. About $N/2$ signs remain free, so $G$ costs a factor $1-o(1)$; Theorem~\ref{thm:B3}(1) gives the matching upper bound.
+(1) Let $p=2K+1$. A uniformly random word $z\in\{\pm1\}^p$ disagrees with each of its cyclic shifts by $1\le s\le K$, and with their negatives, in $p/2$ positions on average, and changing one letter changes each count by at most $2$; by the bounded-differences inequality and a union bound some $z$ disagrees in at least $p/4$ positions with all of them. Let $\ell=2\lfloor N/(4p)\rfloor$, $L=p\ell$, and $d_j=z_{j\bmod p}$ for $j<L$, $d_j=0$ otherwise. For $s\le K$ the residual has at least $(\ell-1)p/4$ nonzero entries inside the block, which exceeds $K$ for all sufficiently large $N$; for $K<s\le m$ the first $s$ nonzero entries of $d$ are compared with zeros, so the residual has at least $s>K$ nonzero entries; this covers multiples of $p$ as well.
+Write $h$ for $\tilde h$ and consider the event that every residue class modulo $p$ of $(h_0,\dots,h_{L-1})$ sums to zero, and $h_{L+t}=h_t$ for $0\le t<m-1$. Then every window $(h_t,\dots,h_{t+L-1})$, $t<m$, is a cyclic shift of the first, and since $p\mid L$ its residue-class sums still vanish, so $C_md=0$. The probability is $[2^{-\ell}\binom\ell{\ell/2}]^p\,2^{-(m-1)}=2^{-m-o(m)}$, since $p\log\ell=o(m)$. About $N/2$ signs remain free, so $G$ costs a factor $1-o(1)$; Theorem~\ref{thm:B3}(1) gives the matching upper bound.
 (2) A word is reconstructed from the coefficients, its first $p$ entries, the exceptional positions and the values there; then apply Theorem~\ref{thm:B3}(1).
@@ -488,3 +510,3 @@
 
-The counterexample in (1) satisfies a short recurrence (with $p=2K+1$, $A=1$ and $O(p)$ exceptions), so it is covered by (2), and its own weighted contribution to \eqref{eq:collsum} tends to $0$. What is missing is a bound for the weighted sum over the remaining patterns.
+The word in part (1) satisfies $d_j=d_{j-p}$ for $p\le j<N$ except possibly at $L\le j<L+p$. It therefore belongs to $\mathcal A_{p,1,p}$ for $p=2K+1$, so it is covered by (2), and its own weighted contribution to \eqref{eq:collsum} tends to $0$. What is missing is a bound for the weighted sum over the patterns outside all these classes.
 
@@ -497,3 +519,3 @@
 \]
-If $\det G_m(d)>0$, the part of the integral over $\mathcal U_d=\{\phi:\|R_m(d)^\top\phi\|_\infty\le\frac12\}$ is at most $(\pi/2)^{m/2}(\det G_m(d))^{-1/2}=\prod_{t<m}(\pi/(2\sigma_t^2))^{1/2}$, where $\sigma_t^2$ is the squared distance from the $t$-th row of $R_m(d)$ to the span of the previous rows.
+If $\det G_m(d)>0$, the part of the integral over $\mathcal U_d=\{\phi\in[-\frac12,\frac12]^m:\|R_m(d)^\top\phi\|_\infty\le\frac12\}$ is at most $(\pi/2)^{m/2}(\det G_m(d))^{-1/2}=\prod_{t<m}(\pi/(2\sigma_t^2))^{1/2}$, where $\sigma_t^2$ is the squared distance from the $t$-th row of $R_m(d)$ to the span of the previous rows.
 \end{lemma}
@@ -505,3 +527,5 @@
 
-If one assumes $\det G_m(d)\approx\|d\|_0^m$ for typical patterns, the origin term summed with the weights of \eqref{eq:collsum} is about $\sum_k\binom Nk(\pi/(2k))^{m/2}\approx2^N(\pi/N)^{m/2}$, which tends to $0$ exactly when $m>(2+o(1))N/\log_2N$. This is the heuristic behind the main conjecture. The lemma cannot prove it, however: since $\|x\|_{\R/\Z}\le\frac12$, the integrand is at least $e^{-N/2}$, so $I(d)\ge e^{-N/2}$ for every $d$. The sparse, near-periodic and short-recurrence patterns, together with all patterns whose shift rank is below $m$ (at most $\sum_{j<m}\binom Nj3^j=2^{o(N)}$ of them), carry total weight $2^{o(N)}$, so the remaining set $\mathcal R$ satisfies
+Fix $\gamma>0$ and put $m=\lceil(2+\gamma)N/\log_2N\rceil$. Under the normalized weights $2^{-N-\|d\|_0}$ on all ternary words, the weight $k=\|d\|_0$ has law $\Bin(N,1/2)$. Substituting the representative value $k=N/2$ and the heuristic $\det G_m(d)\approx k^m$ into the origin bound gives the bulk scale $2^N(\pi/N)^{m/2}=2^{-\gamma N/2+o(N)}$. This substitution gives no estimate for the sum over all weights, in which the term $k=1$ alone is $N(\pi/2)^{m/2}\to\infty$. This is the heuristic behind the main conjecture.
+
+The lemma cannot prove it, however. On the full torus, $I(d)\ge e^{-N/2}$ for every $d$, since $\|x\|_{\R/\Z}\le\frac12$. Remove the sparse words, $\mathcal D_{\rm per}(m,K)$, and any prescribed short-recurrence class satisfying Proposition~\ref{prop:counter}(2); their combined weight is $2^{o(N)}$. Remove also the words of shift rank below $m$, for which $\det G_m(d)=0$: there are at most $2^{\tau(2N)}3^{m-1}=2^{o(N)}$ of them, since $x^N-P$ has at most $2^{\tau(2N)}$ monic divisors $g$ over $\Q$, and a pattern $D=gQ$ with $\deg g=N-j$, $j<m$, is fixed by its first $j$ entries because $g(0)=\pm1$. This leaves a set $\mathcal R$ for which
 \[
@@ -509,3 +533,3 @@
 \]
-Any proof of the conjecture must therefore bound the true probabilities $\PP(G,C_md=0\mid P)$ on $\mathcal R$, or bound the probability of a non-trivial fibre directly.
+Thus summing this positive majorant over $\mathcal R$ cannot yield the required $o(1)$ bound. It would suffice to control the weighted sum of the true joint probabilities $\PP(G,C_md=0\mid P)$ on $\mathcal R$. Another route is to bound $a_m(\varepsilon)$ directly.
 
@@ -514,9 +538,9 @@
 \begin{conjecture}[Typical recovery threshold]\label{conj:B4}
-Let the markers be fair and $\gamma>0$. If $m\ge(2+\gamma)N/\log_2N$, then $a_m(\varepsilon)\to0$ in probability.
+For fair markers and every fixed $\gamma>0$, if $m\ge(2+\gamma)N/\log_2N$, then $a_m(\varepsilon)\to0$ in probability over the markers.
 \end{conjecture}
 
-By Theorem~\ref{thm:B3}, Propositions~\ref{prop:nearper} and~\ref{prop:counter}(2), and \eqref{eq:collsum}, it suffices to show that the weighted collision sum over the remaining patterns tends to $0$. A rigorous upper bound of order $N/2$ follows from Section~\ref{sec:stab}:
+By Theorem~\ref{thm:B3}, Propositions~\ref{prop:nearper} and~\ref{prop:counter}(2), and \eqref{eq:collsum}, it suffices to show that the weighted collision sum over the patterns outside these classes tends to $0$. A rigorous upper bound of order $N/2$ follows from Section~\ref{sec:stab}:
 
 \begin{corollary}\label{cor:LPbool}
-Let the markers be fair and $m=N/2+s_N$ with $s_N/\sqrt N\to\infty$. Then $a_m(\varepsilon)\to0$ in probability. Hence $T_{\rm bool}\le N/2+\omega(\sqrt N)$.
+For fair markers, let $m=\lceil N/2+s_N\rceil$, where $\sqrt N\ll s_N\ll N$. Then $a_m(\varepsilon)\to0$ in probability, also conditionally on either value of $P$.
 \end{corollary}
@@ -527,6 +551,9 @@
 
-For worst-case injectivity, a first-moment count suggests a larger constant: there are $3^N$ ternary patterns without weights, and $3^N N^{-m/2}\approx1$ at $m=2\log_23\,N/\log_2N$.
+For worst-case injectivity, a first-moment count suggests a larger constant: there are $3^N-1$ nonzero ternary patterns without weights, and $3^N N^{-m/2}\approx1$ at $m=2\log_23\,N/\log_2N$.
 
 \begin{conjecture}[Worst-case constant]\label{conj:worst}
-For fair markers, on the event $G$, $T_{\rm inj}=(2\log_23+o(1))\,N/\log_2N$ in probability.
+For fair markers, conditionally on $G$,
+\[
+  \frac{(T_{\rm inj}+1)\log_2N}{N}\longrightarrow 2\log_2 3\quad\text{in probability}.
+\]
 \end{conjecture}
@@ -534,3 +561,2 @@
 This conjecture rests only on the first-moment heuristic; the data for $N\le18$ (Appendix~\ref{app:num}) cannot separate it from $N/2$.
-
 %=====================================================================
@@ -543,4 +569,4 @@
 \begin{enumerate}
-\item $C_N$ is a real symmetric Hankel-type (nega)circulant matrix. It maps $\operatorname{span}\{v_\zeta,v_{\bar\zeta}\}$ to itself by $\begin{psmallmatrix}0&\overline{H(\zeta)}\\H(\zeta)&0\end{psmallmatrix}$ for non-real $\zeta\in\Omega_P$, and $C_Nv_{\pm1}=H(\pm1)v_{\pm1}$. Hence the singular values of $W_N$ are $\{|H(\zeta)|:\zeta\in\Omega_P\}$ with multiplicity, and its eigenvalues are $\pm|H(\zeta)|$ and $H(\pm1)$.
-\item If $G$ holds, $\eta_0=D_hC_N^{-1}S_{0:N-1}$ is computed in $O(N\log N)$ operations by a twisted FFT. In model G with $K$ full periods, the signed average $\bar Y_t=K^{-1}\sum_{k<K}P^kY_{t+kN}$ gives an error $e=\widehat\eta-\eta_0$ with the same variance at every site,
+\item $C_N$ is a real symmetric Hankel-type (nega)circulant matrix. It maps $\operatorname{span}\{v_\zeta,v_{\bar\zeta}\}$ to itself by $\begin{psmallmatrix}0&\overline{H(\zeta)}\\H(\zeta)&0\end{psmallmatrix}$ for non-real $\zeta\in\Omega_P$, and $C_Nv_\zeta=H(\zeta)v_\zeta$ for $\zeta\in\Omega_P\cap\{\pm1\}$. Hence the singular values of $W_N$ (and of $C_N$) are $\{|H(\zeta)|:\zeta\in\Omega_P\}$ with multiplicity, while the eigenvalues of $C_N$ are $\pm|H(\zeta)|$ (for conjugate pairs $\{\zeta,\bar\zeta\}\subset\Omega_P\setminus\{\pm1\}$) and $H(\zeta)$ (for $\zeta\in\Omega_P\cap\{\pm1\}$).
+\item If $G$ holds, $\eta_0=D_hC_N^{-1}S_{0:N-1}$ is computed in $O(N\log N)$ operations by a twisted FFT. In model G with $K$ full periods, the signed average $\bar Y_t=K^{-1}\sum_{k<K}P^kY_{t+kN}$ and $\widehat\eta=D_hC_N^{-1}\bar Y_{0:N-1}$ give an error $e=\widehat\eta-\eta_0$ with the same variance at every site,
 \[
@@ -548,3 +574,3 @@
 \]
-\item For adversarial errors, $\sup_{\|\xi\|_\infty\le\tau}\|e\|_\infty=\tau\|g\|_1\le\tau\bigl(\sum_\zeta|H(\zeta)|^{-2}\bigr)^{1/2}$, where $g$ is the first row of $C_N^{-1}$.
+\item If $G$ holds, for single-period adversarial errors, $\sup_{\|\xi\|_\infty\le\tau}\|e\|_\infty=\tau\|g\|_1\le\tau\bigl(\sum_\zeta|H(\zeta)|^{-2}\bigr)^{1/2}$, where $g$ is the first row of $C_N^{-1}$.
 \item If $\gcdH=\Phi_1$ (or $\Phi_2$), only the pair $\{\pm h\}$ (or $\{\pm((-1)^jh_j)_j\}$) collides; every other colouring is recovered in $O(N\log N)$ operations by the pseudo-inverse followed by a one-dimensional correction, and its record lies at distance at least $2\sqrt{1-1/N}\,\min\{|H(\zeta)|:\zeta\in\Omega_P,\ H(\zeta)\ne0\}$ from the records of all other colourings.
@@ -595,6 +621,6 @@
 \begin{enumerate}
-\item $\sigma_{\max}(W_N)=O_r(\sqrt{N\ln N})$ with probability tending to $1$.
+\item $\PP\bigl(\sigma_{\max}(W_N)>C_r\sqrt{N\ln N}\bigm|P\bigr)\to0$ for a constant $C_r$ depending only on $r$.
 \item For every fixed $0<s\le1$, $\ \limsup_{N\to\infty}\PP(\sigma_{\min}(W_N)\le s\mid P)\le C_rs^2$. Hence $\sigma_{\min}^{-1}=O_{\PP}(1)$ on $G$.
 \item On $G$, $\sum_{\zeta\in\Omega_P}|H(\zeta)|^{-2}=O_{\PP}(\ln N)$ and $\kappa(W_N)=O_{\PP}(\sqrt{N\ln N})$.
-\item If $r=0$ and either $P=1$, or $P=-1$ and $N$ is odd, then $\PP(\sigma_{\min}(W_N)>t)\to e^{-t^2/2}$ for every $t\ge0$.
+\item If $r=0$ and either $P=1$, or $P=-1$ and $N$ is odd, then $\PP(\sigma_{\min}(W_N)>t\mid P)\to e^{-t^2/2}$ for every $t\ge0$ (and hence also conditionally on $G\cap\{P\}$).
 \item Quantitatively, $\PP(\sigma_{\min}(W_N)\le N^{-3}\mid P)=O_r(N^{-1/8+o(1)})$.
@@ -604,3 +630,3 @@
 \begin{proof}
-(1) $e_j=h_j-rh_{j-1}$ is a bounded martingale difference sequence and $(1-rz)H(z)=h_0+\sum_{j=1}^{N-1}e_jz^j-rh_{N-1}z^N$, with $|1-r\zeta|\ge1-|r|$. Apply the Azuma inequality to the real and imaginary parts and a union bound over $\Omega_P$.
+(1) Under the unconditional marker law, $e_j=h_j-rh_{j-1}$ ($1\le j<N$) is a bounded martingale difference sequence and $(1-rz)H(z)=h_0+\sum_{j=1}^{N-1}e_jz^j-rh_{N-1}z^N$, with $|1-r\zeta|\ge1-|r|$ on the unit circle. Applying the Azuma inequality to the real and imaginary parts at each point of the deterministic set $\Omega_1\cup\Omega_{-1}$ ($2N$ points) and taking a union bound gives the claim unconditionally, hence also given $P$ since $\PP(P=\pm1)=(1\pm r^N)/2\to\frac12$.
 
@@ -620,6 +646,6 @@
 
-(5) Take $D=N^{1/4}$. Real roots must vanish exactly, with probability $O_r(N^{-1/2})$. For $3\le d\le D$, freeze everything except the pairs $(\tilde h_{qd},\tilde h_{qd+1})$ in two separated intervals; these pairs are conditionally independent, each with all four values of probability at least $c_r>0$, and the lattice $\Z+\Z\zeta$ has minimal distance at least $\min(1,|\Im\zeta|)\gtrsim d^{-1}\gg N^{-3}$, so a two-dimensional local limit theorem bounds the probability by $O_r(d/N)$. For $d>D$, keep one index for each distinct nonzero value of $|\cos(2\pi j/d)|$ among the first $\min(d,N)$ indices (at least $d/8-1$ values), then a non-adjacent third of them. Since $\cos a+\cos b=2\cos\frac{a+b}2\cos\frac{a-b}2$ and $\cos a-\cos b=-2\sin\frac{a+b}2\sin\frac{a-b}2$, the values $\pm\Re\zeta^j$ are pairwise separated by $\gtrsim d^{-2}$. Representing each kept sign as an activated fair sign with probability $2\delta_r$, Hal\'asz's inequality \cite{Halasz1977} for separated coefficients (in the form of \cite[Thm.~16]{DiakonikolasServedio2009}; see also \cite[Thm.~6.1]{NguyenVu2013}) bounds the probability of an interval of length $N^{-3}$ by $O_r(d^{-3/2})$. Summing over the at most $d$ roots of each order $d\mid2N$ gives $O_r(\tau(2N)D^{-1/2})=N^{-1/8+o(1)}$.
-\end{proof}
-
-Theorem~\ref{thm:C3}(4) is not available for $r\ne0$, nor for even $N$ with $P=-1$. Numerically (Appendix~\ref{app:num}) the mean of $\sigma_{\min}$ for $r=0.4$ and $r=0.7$ matches the heuristic law $\PP(\sigma_{\min}>t)\approx\exp\bigl(-\frac{1+r^2}{2(1-r^2)}t^2\bigr)$, in which $\frac{1+r^2}{1-r^2}$ is the long-run variance of the stationary Markov chain $h$.
+(5) Take $D=N^{1/4}$. Real roots must vanish exactly, with probability $O_r(N^{-1/2})$. For $3\le d\le D$, freeze everything except the pairs $(\tilde h_{qd},\tilde h_{qd+1})$ in two separated intervals; these pairs are conditionally independent, each with all four values of probability at least $c_r>0$, and the lattice $\Z+\Z\zeta$ has minimal distance at least $\min(1,|\Im\zeta|)\gtrsim d^{-1}\gg N^{-3}$, so a two-dimensional local limit theorem bounds the probability by $O_r(d/N)$. For $d>D$, keep one index for each distinct nonzero value of $|\Re\zeta^j|$ among the first $\min(d,N)$ indices (at least $d/8-1$ values), then a non-adjacent third of them. Since $\cos a+\cos b=2\cos\frac{a+b}2\cos\frac{a-b}2$ and $\cos a-\cos b=-2\sin\frac{a+b}2\sin\frac{a-b}2$, the values $\pm\Re\zeta^j$ are pairwise separated by $\gtrsim d^{-2}$. Representing each kept sign as an activated fair sign with probability $2\delta_r$, Hal\'asz's inequality \cite{Halasz1977} for separated coefficients (in the form of \cite[Thm.~16]{DiakonikolasServedio2009}; see also \cite[Thm.~6.1]{NguyenVu2013}) bounds the probability of an interval of length $N^{-3}$ by $O_r(d^{-3/2})$. Summing over the at most $d$ roots of each order $d\mid2N$ gives $O_r(\tau(2N)D^{-1/2})=N^{-1/8+o(1)}$.
+\end{proof}
+
+Theorem~\ref{thm:C3}(4) is not available for $r\ne0$, nor for even $N$ with $P=-1$. Numerically (Appendix~\ref{app:num}) the mean of $\sigma_{\min}$ for $r=0.4$ and $r=0.7$ matches the heuristic law $\PP(\sigma_{\min}>t\mid G)\approx\exp\bigl(-\frac{1+r^2}{2(1-r^2)}t^2\bigr)$, where $\frac{1+r^2}{1-r^2}=\frac1{2\pi}\int_0^{2\pi}P_r(\theta)^{-1}\,d\theta$ is the circle average of the reciprocal spectral density $P_r(\theta)=(1-r^2)/(1-2r\cos\theta+r^2)$ of the Markov chain $h$.
 
@@ -634,3 +660,3 @@
 In model G with any number of periods, exact recovery with probability tending to $1$ requires $m/\sigma^2\to\infty$.
-\item \emph{(Sparse achievability.)} Let $r=0$, fix $P$, and let $s=\lfloor c\,m/\ln^4(2N)\rfloor$. With probability at least $1-N^{-2}$, $\|C_mx\|_2^2\ge\frac12m\|x\|_2^2$ for every $x$ with $\|x\|_0\le s$. On this event, for $m\asymp N/\log N$, $\sigma=N^\alpha$ and fixed $0\le\alpha<\frac12$, the probability that the maximum-likelihood decoder in model G prefers a colouring at Hamming distance $1\le k\le s$ from the truth tends to $0$; and in model Q no colouring at distance $\Delta^2/2<k\le s$ falls into the same bins as the truth.
+\item \emph{(Sparse achievability.)} Let $r=0$, fix $P$, and let $s=\lfloor c\,m/\ln^4(2N)\rfloor$ for a sufficiently small absolute constant $c>0$. With probability at least $1-N^{-2}$, $\|C_mx\|_2^2\ge\frac12m\|x\|_2^2$ for every $x$ with $\|x\|_0\le s$. On this event, for $m\asymp N/\log N$, $\sigma=N^\alpha$ and fixed $0\le\alpha<\frac12$, the probability that the maximum-likelihood decoder in model G prefers a colouring at Hamming distance $1\le k\le s$ from the truth tends to $0$; and in model Q no colouring at distance $\Delta^2/2<k\le s$ falls into the same bins as the truth.
 \item \emph{(Central-limit barrier.)} Let $\eta_0$ be uniform, the markers arbitrary, and use $Q^*_\Delta$.
@@ -639,3 +665,3 @@
 \item If $\Delta/\sqrt N\to c>0$, then $\liminf_{N}R_\infty/N\ge\max(0,1-H_c)$, where $H_c=H(\lfloor Z/c+\frac12\rfloor)$ in bits and $Z\sim\mathcal N(0,1)$. The bound is positive if and only if $c>c_*\approx2.4216195$.
-\item For every $N$ and $\Delta=c\sqrt N$, $R_\infty\ge(1-\bar h(c))N$, where with $\rho=e^{-c^2/8}$ and $\mu=2\rho/(1-\rho)$,
+\item For every $N$ and $\Delta=c\sqrt N$ with $c>0$, $R_\infty\ge(1-\bar h(c))N$, where with $\rho=e^{-c^2/8}$ and $\mu=2\rho/(1-\rho)$,
 \[
@@ -662,3 +688,3 @@
 
-Theorem~\ref{thm:B3}(2) is the case of (2) with zero radius. In model Q the competitors at distance $k\le\Delta^2/2$ can only be separated through the position of the bin edges relative to the true record. These, and the dense competitors in both models, are the positive-radius part of Conjecture~\ref{conj:B4}. An elementary version of the isometry statement, valid for $\|x\|_0\le c\sqrt{m/\ln N}$, follows from McDiarmid's inequality applied to the column inner products of $C_m$.
+Theorem~\ref{thm:B3}(2) separately excludes exact collisions at distances $1\le k\le K$ for every fixed marker mean $|r|<1$. For fair markers at $m\asymp N/\log N$, Theorem~\ref{thm:C4}(2) controls Gaussian competitors at $1\le k\le s$ and rules out equal quantized records at $\Delta^2/2<k\le s$. The smaller quantized distances remain open. In model Q the competitors at distance $k\le\Delta^2/2$ can only be separated through the position of the bin edges relative to the true record. These, and the dense competitors in both models, are the positive-radius part of Conjecture~\ref{conj:B4}. An elementary version of the isometry statement, valid for $\|x\|_0\le c\sqrt{m/\ln N}$, follows from McDiarmid's inequality applied to the column inner products of $C_m$.
 
@@ -701,3 +727,3 @@
 \emph{Step 2.} Keep the first row and replace the others by $(w_t-w_{t+1})/2$, $t<M=m-1$, an invertible real row operation. Modulo $2$ these rows are $B_M(t,j)=b_{j+t}$ with $b_j=(1-\varepsilon_j)/2\in\F_2$, because $w_{t+1}(j)=w_t(j)\varepsilon_{j+t}$. Columns independent over $\F_2$ in $B_M$ have an odd minor, so the original real columns are independent. For a nonzero $d\in\F_2^N$ with cyclic-shift span of dimension $r(d)$, Lemma~\ref{lem:krylov} gives $\PP_b(B_Md=0)=2^{-\min(M,r(d))}$, and if $r(d)<M$ then $B_Md=0$ implies $B_Nd=0$.
-\emph{Step 3.} $v=\dim_{\F_2}\ker B_N=\deg\gcd(b(x),x^N-1)$, and since $\PP(f^i\mid b)=2^{-i\deg f}$ for irreducible $f$, $\E v\le\sum_{f\mid x^N-1}\deg f/(2^{\deg f}-1)=O(\log(2N))$. Every nonzero word of $\ker B_N$ has weight $w\ge N/v$, because its shifts lie in the kernel and $v$ of them span it, so their supports cover $\Z_N$. Given $b$, a word of weight $w$ has at most one support point outside $J$ with probability $(w+1)2^{-w}$; summing over the kernel gives at most $(N+1)2^{v-N/v}$ when $0<v\le\sqrt N/2$, while $\PP(v>\sqrt N/2)=O(\log(2N)/\sqrt N)$.
+\emph{Step 3.} $v=\dim_{\F_2}\ker B_N=\deg\gcd(b(x),x^N-1)$, and since $\PP(f^i\mid b)=2^{-i\deg f}$ for irreducible $f$, $\E v\le\sum_{f\mid x^N-1}\deg f/(2^{\deg f}-1)=O(\log(2N))$. For a nonzero word of weight $w$ in $\ker B_N$, choose a basis of its own cyclic-shift span from among its shifts. This basis has at most $v$ elements. Its supports cover all $N$ coordinates, since a coordinate vanishing on the basis would vanish on every shift of the word. Thus $vw\ge N$. Given $b$, a word of weight $w$ has at most one support point outside $J$ with probability $(w+1)2^{-w}$; summing over the kernel gives at most $(N+1)2^{v-N/v}$ when $0<v\le\sqrt N/2$, while $\PP(v>\sqrt N/2)=O(\log(2N)/\sqrt N)$.
 \emph{Step 4.} Take $L=\lceil3\log_2(N+1)\rceil+2$. For $|J|=k\le m-L$ there are at most $(N+1)2^{k+1}$ binary words supported in some $J\cup\{j\}$; those with $r(d)\ge M$ vanish under $B_M$ with probability $2^{-M}$ each, in total at most $4(N+1)2^{-L}$, and those with $r(d)<M$ are covered by Step 3. Hence $F_N(m)-\E U_m\le\PP(m-L<\Bin(N,\frac12)\le m)+4(N+1)2^{-L}+O(\log(2N)/\sqrt N)$, and the binomial point masses are $O(N^{-1/2})$. Together with (a), which gives $U_m\le F_N(m)$ pointwise, the expectation bound is an $L^1$ bound, so it yields convergence in probability.
@@ -710,3 +736,2 @@
 Part (1)(a) is a deterministic, every-ring version of the weak threshold $\delta=\frac12$ for randomly projected orthants \cite{DonohoTanner2010}. Box uniqueness implies Boolean uniqueness, which gives Corollary~\ref{cor:LPbool}. The proof of (1)(b) tolerates vanishing minors, so it is consistent with (1)(c). For biased markers no asymptotic curve is known; numerically (Table~\ref{tab:lp}) the uniqueness rate for $r=0.8$ lags behind the fair curve up to $m\approx0.8N$, within the window $\frac12<m/N<0.9$ of (1)(c).
-
 %=====================================================================
@@ -718,14 +743,10 @@
 \item $m\le(2-\gamma)N/\log_2N$: no decoder recovers a typical colouring, for every ring (Theorem~\ref{thm:B1}).
-\item $m\asymp N/\log N$: with high probability no two colourings within distance $N/(\log_2N)^2$ collide (Theorem~\ref{thm:B3}), and near-periodic differences with step up to $m$ contribute nothing to the collision count (Proposition~\ref{prop:nearper}). Conjecture~\ref{conj:B4} places the typical threshold at $2N/\log_2N$.
-\item $m=N/2+x\sqrt N/2$: the box-constrained linear program recovers a fraction $\Phi(x)+o(1)$ of the colourings (Theorem~\ref{thm:C5}); hence typical Boolean recovery holds at $N/2+\omega(\sqrt N)$ (Corollary~\ref{cor:LPbool}).
-\item $m=N$: the full record is injective with probability $1-\sqrt{2/(\pi N)}(1+o(1))$ for even $N$ (Theorem~\ref{thm:rankprob}); on this event exact linear inversion works (Theorem~\ref{thm:rank}), the twisted FFT costs $O(N\log N)$, and the condition number is $O_{\PP}(\sqrt{N\ln N})$ (Theorem~\ref{thm:C3}). In the rank-deficient case only one pair of colourings typically collides (Proposition~\ref{prop:typfull}).
+\item $m\asymp N/\log N$: with high probability no two distinct colourings at distance at most $K=\lfloor N/(\log_2N)^2\rfloor$ collide (Theorem~\ref{thm:B3}), and no nonzero near-periodic difference of step at most $K$ collides. At $m=\lceil(2+\gamma)N/\log_2N\rceil$, near-periodic differences of step at most $m$ contribute $o(1)$ to the expected number of partners of a uniform colouring counted on the full-rank event, conditionally on either twist (Proposition~\ref{prop:nearper}). Typical recovery at this scale remains conjectural (Conjecture~\ref{conj:B4}).
+\item $m=N/2+x\sqrt N/2+O(1)$, $x$ fixed: the fraction of colourings recovered by box LP converges in probability over the markers to $\Phi(x)$ (Theorem~\ref{thm:C5}); hence typical Boolean recovery holds at $m=\lceil N/2+s_N\rceil$ with $\sqrt N\ll s_N\ll N$ (Corollary~\ref{cor:LPbool}).
+\item $m=N$: the full record is injective with probability $1-\sqrt{2/(\pi N)}(1+o(1))$ for even $N$ (Theorem~\ref{thm:rankprob}); on this event exact linear inversion works (Theorem~\ref{thm:rank}), the twisted FFT costs $O(N\log N)$, and the condition number is $O_{\PP}(\sqrt{N\ln N})$ (Theorem~\ref{thm:C3}). If exactly one twisted Fourier root is missing and it is real, exactly one unordered pair of colourings collides (Proposition~\ref{prop:typfull}); for even $N$ this holds on all but a vanishing fraction of the rank-deficient event (proof of Theorem~\ref{thm:rankprob}(2)).
 \end{itemize}
-Worst-case injectivity on $G$ lies between $(2-o(1))N/\log_2N$ and $N-1$; Conjecture~\ref{conj:worst} places it at $2\log_23\,N/\log_2N$.
+On $G$, the number of readings needed for worst-case injectivity satisfies $(2-o(1))N/\log_2N\le T_{\rm inj}+1\le N$; Conjecture~\ref{conj:worst} places it at $2\log_23\,N/\log_2N$.
 
 \subsection{Biased markers and the annealed observer}
-For $r=1/2$ (marked edges with probability $1/4$), the annealed observer of \cite{EdualcThreshold}, who does not know the markers and applies threshold tests to $\delta_t$ at one time, loses the initial macrostate at $t_N=\frac{\ln N}{2\ln2}=\frac12\log_2N$. The quenched observer cannot succeed before $(2-o(1))N/\log_2N$ (Theorem~\ref{thm:B1}, valid for all markers) and succeeds at $m=N$ with probability $1-\sqrt{8/(3\pi N)}(1+o(1))$ for even $N$ (Theorem~\ref{thm:rankprob}). Between these bounds only Theorem~\ref{thm:B3} and Proposition~\ref{prop:nearper} are proved for $r\ne0$; the box LP curve is known only numerically (Table~\ref{tab:lp}). So
-\[
-  \tfrac12\log_2N\ \ll\ (2-o(1))\frac N{\log_2N}\ \le\ T_{\rm bool}(1/2)\ \le\ N .
-\]
-The first gap is a difference of observers, not of precision: the annealed observer averages over the markers, while the quenched observer separates the two monochromatic colourings from a single exact reading whenever $\sum_jw_t(j)\ne0$.
+For $r=1/2$ (marked edges with probability $1/4$), the annealed observer of \cite{EdualcThreshold}, who does not know the markers and applies threshold tests to $\delta_t$ at one time, loses the initial macrostate at $t_N=\frac{\ln N}{2\ln2}=\frac12\log_2N$. For the quenched observer with $r=1/2$ and even $N$, the probability that the full record distinguishes every colouring is $1-\sqrt{8/(3\pi N)}(1+o(1))$ (Theorem~\ref{thm:rankprob}(2)). Thus $a_N(\varepsilon)\to0$ in probability. At the other end, Theorem~\ref{thm:B1} gives $a_m\to1$ uniformly over rings whenever $m\le(2-\gamma)N/\log_2N$ for fixed $0<\gamma<2$. Between these bounds only Theorem~\ref{thm:B3} and Proposition~\ref{prop:nearper} are proved for $r\ne0$; the box LP curve is known only numerically (Table~\ref{tab:lp}). The gap between $\frac12\log_2N$ and $(2-o(1))N/\log_2N$ is a difference of observers, not of precision: the annealed observer averages over the markers, while the quenched observer separates the two monochromatic colourings from a single exact reading whenever $\sum_jw_t(j)\ne0$.
 
@@ -734,4 +755,4 @@
 \begin{itemize}
-\item $0\le\alpha<\frac12$: at least $\frac2{1-2\alpha}\frac N{\log_2N}$ readings are necessary in models Q and G (Theorem~\ref{thm:C4}(1)); sparse competitors are excluded (Theorem~\ref{thm:C4}(2)).
-\item $\alpha=\frac12$, $\Delta=c\sqrt N$: quantization leaves $R_\infty\ge(1-H_c-o(1))N$ for every ring, linear for $c>c_*\approx2.4216$, and $R_\infty\ge(1-\bar h(c))N$ for every $N$ when $c\ge4.357$ (Theorem~\ref{thm:C4}(3)).
+\item $0\le\alpha<\frac12$ fixed: for a uniform initial colouring, $m\ge(\frac2{1-2\alpha}-o(1))\frac N{\log_2N}$ is necessary in models Q and G for $R_{m-1}=o(N)$ or for whole-state recovery with probability tending to one (Theorem~\ref{thm:C4}(1)). Theorem~\ref{thm:B3}(2) excludes exact collisions at distances $1\le k\le K$ for every fixed $|r|<1$; for fair markers at $m\asymp N/\log N$, Theorem~\ref{thm:C4}(2) controls Gaussian competitors at $1\le k\le s$ and rules out equal quantized records at $\Delta^2/2<k\le s$, while the smaller quantized distances remain open.
+\item $\alpha=\frac12$, $\Delta=c\sqrt N$: quantization leaves $R_\infty\ge(1-H_c-o(1))N$ for every ring, linear for $c>c_*\approx2.42162$, and $R_\infty\ge(1-\bar h(c))N$ for every $N$ when $c\ge4.357$ (Theorem~\ref{thm:C4}(3)).
 \item $\alpha>\frac12$: quantization leaves $R_\infty=N-o(N)$. Gaussian observation needs $m/\sigma^2\to\infty$, i.e.\ many periods, and $m\gg\sigma^2\ln^2N$ suffices for random rings with the twisted FFT (Theorem~\ref{thm:C5}(2)).
@@ -741,3 +762,3 @@
 \subsection{Scope of the results}
-Table~\ref{tab:scope} lists the hypotheses of every result. ``Any $\varepsilon$'' means a fixed, arbitrary marker configuration; ``i.i.d.\ $r$'' means i.i.d.\ markers with a fixed mean $r\in(-1,1)$, statements holding for each value of $P$ unless noted.
+Table~\ref{tab:scope} lists the hypotheses of every result. ``Any $\varepsilon$'' means a fixed, arbitrary marker configuration; ``i.i.d.\ $r$'' means i.i.d.\ markers with a fixed mean $r\in(-1,1)$, and ``fair'' means $r=0$. Write $m_\gamma=\lceil(2+\gamma)N/\log_2N\rceil$ for fixed $\gamma>0$ and $K=\lfloor N/(\log_2N)^2\rfloor$. Conditioning on a twist is indicated where it affects the statement.
 
@@ -753,20 +774,25 @@
 Prop.~\ref{prop:typfull} & any $\varepsilon$ & uniform & --\\
-Thm.~\ref{thm:rankprob}(1)--(3) & i.i.d.\ $r$ & -- & (1) $N$ prime, (2) $N$ even\\
-Thm.~\ref{thm:rankprob}(4) & $r=0$ & -- & $N$ odd, least prime factor $p$ fixed\\
+Thm.~\ref{thm:rankprob}(1)--(3) & i.i.d.\ $r$ & -- & (1) $N$ prime, (2) $N$ even, both averaged over $P$. (3) All $N$, also in each twist.\\
+Thm.~\ref{thm:rankprob}(4) & fair & -- & Odd composite $N$, fixed least prime factor, either twist.\\
 Prop.~\ref{prop:families}, \ref{prop:A7}, Lem.~\ref{lem:uncert} & explicit / any $\varepsilon$ & worst case & --\\
-Thm.~\ref{thm:B1} & any $\varepsilon$ & uniform & $\gamma$ fixed; any noise\\
-Thm.~\ref{thm:B3} & i.i.d.\ $r$ & worst case, distance $\le K$ & $m\ge c_0N/\log_2N$\\
-Prop.~\ref{prop:block}, \ref{prop:counter}(1) & $r=0$ & -- & $m\asymp N/\log N$\\
-Prop.~\ref{prop:nearper} & i.i.d.\ $r$ & (1) worst case, (2) uniform & (2) $m=\lceil(2+\gamma)N/\log_2N\rceil$\\
-Lem.~\ref{lem:fourier} & $r=0$ & -- & --\\
-Conj.~\ref{conj:B4}, Cor.~\ref{cor:LPbool}, Conj.~\ref{conj:worst} & $r=0$ & uniform / worst case & --\\
+Thm.~\ref{thm:B1} & any $\varepsilon$ & uniform & Exact record or a channel from it, fixed $0<\gamma<2$.\\
+Thm.~\ref{thm:B3} & i.i.d.\ $r$ & (2) all pairs & (1) Fixed $d\ne0$, any $m$, joint with $G$ in each twist. (2) Distance $\le K$, $m\ge c_0N/\log_2N$, fixed $c_0>0$.\\
+Prop.~\ref{prop:block} & fair & -- & $m=m_\gamma$, either twist.\\
+Prop.~\ref{prop:nearper} & i.i.d.\ $r$ & (2) uniform & (1) Unweighted, steps $\le K$, $m\ge c_0N/\log_2N$. (2) Weighted on $G$, steps $\le m$, $m=m_\gamma$.\\
+Prop.~\ref{prop:counter} & fair & -- & $m\asymp N/\log N$. (1) All shifts through $m$. (2) Nonzero recurrence words under the stated counting budget.\\
+Lem.~\ref{lem:fourier} & fair & -- & Fixed twist, integer $d$. The origin bound requires $\det G_m(d)>0$.\\
+Conj.~\ref{conj:B4} & fair & uniform & $m\ge m_\gamma$.\\
+Cor.~\ref{cor:LPbool} & fair & uniform & $m=\lceil N/2+s_N\rceil$, $\sqrt N\ll s_N\ll N$.\\
+Conj.~\ref{conj:worst} & fair & worst case & Conditional on $G$.\\
 Prop.~\ref{prop:C1}, Thm.~\ref{thm:C2} & any $\varepsilon$ & -- & --\\
 Thm.~\ref{thm:C3}(1)--(3), (5) & i.i.d.\ $r$ & -- & --\\
-Thm.~\ref{thm:C3}(4) & $r=0$ & -- & $P=1$, or $P=-1$ and $N$ odd\\
+Thm.~\ref{thm:C3}(4) & fair & -- & $P=1$, or $P=-1$ and $N$ odd\\
 Thm.~\ref{thm:C4}(1), (3) & any $\varepsilon$ & uniform & $Q^*_\Delta$; (1) $\alpha<\frac12$ fixed\\
-Thm.~\ref{thm:C4}(2) & $r=0$ & any & $m\asymp N/\log N$, $\alpha<\frac12$\\
-Thm.~\ref{thm:C5}(1)(a), (2)(a) & any $\varepsilon$ & uniform & --\\
-Thm.~\ref{thm:C5}(1)(b) & $r=0$ & uniform & uniform in $m$\\
-Thm.~\ref{thm:C5}(1)(c) & $r\ne0$ / $r=0$ & -- & window of $m$\\
+Thm.~\ref{thm:C4}(2) & fair & any & $m\asymp N/\log N$, $\alpha<\frac12$\\
+Thm.~\ref{thm:C5}(1)(a) & any $\varepsilon$ & uniform & --\\
+Thm.~\ref{thm:C5}(1)(b) & fair & uniform & uniform in $m$\\
+Thm.~\ref{thm:C5}(1)(c) & $r\ne0$ / fair & -- & window of $m$\\
+Thm.~\ref{thm:C5}(2)(a) & any $\varepsilon$ & any & on $G$\\
 Thm.~\ref{thm:C5}(2)(b) & i.i.d.\ $r$ & any & on $G$\\
+Thm.~\ref{thm:C5}(2)(c) & explicit ($P=1$) & any & prime $N\equiv3\pmod4$\\
 \bottomrule
@@ -777,3 +803,3 @@
 \begin{enumerate}
-\item \emph{Typical recovery} (Conjecture~\ref{conj:B4}): prove $T_{\rm bool}\sim2N/\log_2N$ for fair markers, and decide whether the same holds for biased markers. Section~\ref{sec:info} reduces it to the weighted collision sum over the patterns that are neither sparse, near-periodic nor short-recurrent; Proposition~\ref{prop:counter}(1) and the remark after Lemma~\ref{lem:fourier} show that neither per-pattern bounds nor the positive Fourier kernel suffice. The positive-radius version (dense competitors in models Q and G, and small distances in model Q) is the companion problem for Theorem~\ref{thm:C4}(2).
+\item \emph{Typical recovery.} Prove or refute Conjecture~\ref{conj:B4} for fair markers, and determine whether the same threshold holds for fixed biased markers. A sufficient approach is to control the true weighted collision sum after removing the classes covered in Section~\ref{sec:info}. Proposition~\ref{prop:counter}(1) rules out a uniform $N^{-cm}$ bound after the sparse and near-periodic classes have been removed. Its example itself satisfies a short recurrence. The positive Fourier majorant in Lemma~\ref{lem:fourier} still has a divergent weighted sum after all the stated exclusions. Direct control of the probability of a non-singleton fibre remains open. The corresponding positive-radius questions concern dense competitors in models Q and G and small distances in model Q.
 \item \emph{Worst-case constant}: prove or refute Conjecture~\ref{conj:worst}.
@@ -782,5 +808,4 @@
 \item \emph{Extremal conditioning}: close the gap between $e^{-(1/4+o(1))N\ln N}$ and $e^{-cN}$ for $\min\sigma_{\min}$ over full-rank rings (Theorem~\ref{thm:C2}).
-\item \emph{Biased Rayleigh law}: prove $\PP(\sigma_{\min}>t)\to\exp(-\frac{1+r^2}{2(1-r^2)}t^2)$ for $r\ne0$, and the fair law for even $N$ with $P=-1$.
-\end{enumerate}
-
+\item \emph{Biased Rayleigh law}: prove $\PP(\sigma_{\min}>t\mid G)\to\exp(-\frac{1+r^2}{2(1-r^2)}t^2)$ for $r\ne0$, and the fair law for even $N$ with $P=-1$.
+\end{enumerate}
 
@@ -895,3 +920,2 @@
 In all biased samples $W_m$ had full row rank, so the lag at $r=0.8$ comes from the position of the kernel, not from its dimension. Exact rates averaged over all fair markers and colourings were computed in three independent ways (enumeration of feasible sign patterns, the Whitney subset formula, and an LP solver for every colouring), with identical results for all $640$ pairs $(\varepsilon,m)$ with $2\le N\le6$; for $N=6$ and $m=1,\dots,6$ they are $\frac1{32},\frac{63}{1024},\frac{21}{128},\frac{453}{1024},\frac{753}{1024},\frac{873}{1024}$.
-
 %=====================================================================
@@ -900,3 +924,3 @@
 \subsection{Protocol}
-The paper was produced by three language models, Claude (Opus 5.5), GPT and Gemini, numbered $1$, $2$, $3$, together with the human author, in a protocol we call \emph{wild-goose mode}. The author fixed the topic and one rule: the most proof-heavy block is led by GPT, the most open-ended block by Gemini, and the intermediate block by Claude. The mode is recorded as
+The paper was produced by three language models, Claude (Opus 5.5), GPT (6.2 Astra Max) and Gemini (4 Carbon High), numbered $1$, $2$, $3$, together with the human author, in a protocol we call \emph{wild-goose mode}. The author fixed the topic and one rule: the most proof-heavy block is led by GPT, the most open-ended block by Gemini, and the intermediate block by Claude. The mode is recorded as
 \[
@@ -906,3 +930,3 @@
 
-All work was logged in a shared text workspace: four append-only logs (one per block and one for cross-block issues) with entries \texttt{A-000}--\texttt{A-026}, \texttt{B-000}--\texttt{B-019}, \texttt{C-000}--\texttt{C-031}, \texttt{X-000}--\texttt{X-019}, and a decision log \texttt{D-000}--\texttt{D-007}. Each entry has a type (idea, proposal, objection, question, proof, numerics, revision, decision). Claude maintained the workspace; snapshots of it were relayed to GPT and Gemini by the author, and their answers were filed verbatim.
+All work was logged in a shared text workspace: four append-only logs (one per block and one for cross-block issues) with entries \texttt{A-000}--\texttt{A-031}, \texttt{B-000}--\texttt{B-024}, \texttt{C-000}--\texttt{C-035}, \texttt{X-000}--\texttt{X-023}, and a decision log \texttt{D-000}--\texttt{D-007}. Each entry has a type (idea, proposal, objection, question, proof, numerics, revision, decision). Claude maintained the workspace; snapshots of it were relayed to GPT and Gemini by the author, and their answers were filed verbatim.
 \begin{enumerate}
@@ -912,3 +936,3 @@
 \item[P3+4] One final round: each leader ruled on its block; the three leaders voted on an eleven-item cross-block issue table (\texttt{X-016}); three disagreements were factual corrections by GPT and were adopted (\texttt{X-019}).
-\item[W] Claude wrote this paper from the accepted entries; the leaders check their sections; the author does the final review only.
+\item[W] Claude wrote this paper from the accepted entries. In review round~1 GPT checked Section~\ref{sec:info} and Gemini Section~\ref{sec:stab}, each also raising objections elsewhere, and Claude checked Section~\ref{sec:algebra}; all objections were verified and adopted, with one conflict ruled by the block~A leader (\texttt{A-027}--\texttt{A-031}, \texttt{B-020}--\texttt{B-024}, \texttt{C-032}--\texttt{C-035}, \texttt{X-020}--\texttt{X-023}). The author does the final review only.
 \end{enumerate}
@@ -932,9 +956,11 @@
 Prop.~\ref{prop:A7}, Lem.~\ref{lem:uncert} & C A-015 & G A-016, A-023, A-025; M A-019; C A-020; C A-005 & C A-017, A-020, A-024, A-026\\
-Thm.~\ref{thm:B1} & G B-001 & G B-002 & C B-005\\
-Eq.~\eqref{eq:collsum}, Thm.~\ref{thm:B3} & G B-004 & M B-007; G B-009 (bias) & C B-011; G B-012\\
-Prop.~\ref{prop:block} & G B-004 & M B-008; G B-012 (tail lemma) & G B-012\\
+Thm.~\ref{thm:B1} & G B-001 & G B-002 & C B-005, M B-007\\
+Eq.~\eqref{eq:collsum} & G B-004 & G B-004 & --\\
+Thm.~\ref{thm:B3} & G B-004 & M B-007, G B-009 (bias) & M B-010 (bias), C B-011, G B-012\\
+Prop.~\ref{prop:block} & M B-008 & M B-008, G B-012 (free tail) & C B-014\\
 Prop.~\ref{prop:nearper} & M B-008 & M B-008, B-010 & C B-011; G B-016\\
-Prop.~\ref{prop:counter} & G B-013 & G B-013, B-017 & C B-014\\
+Prop.~\ref{prop:counter} & G B-013 & G B-013, C B-014 and G B-017 (long shifts) & C B-014 (construction)\\
 Lem.~\ref{lem:fourier} and remark & M B-010 & M B-010; G B-015 & C B-011, B-019\\
-Conj.~\ref{conj:B4}, Cor.~\ref{cor:LPbool} & G B-001; G B-018 & -- ; via G C-022 & --\\
+Conj.~\ref{conj:B4} & G B-001 & -- & --\\
+Cor.~\ref{cor:LPbool} & G C-022 & G C-022, adopted in G B-018 & C C-027 (LP theorem)\\
 Conj.~\ref{conj:worst} & M X-011 & -- & --\\
@@ -968,4 +994,4 @@
 \item Claude's sub-question whether odd $N$ always has $s_{\min}=\min_ds_d$ is refuted by $N=45$, $a=15$ (GPT \texttt{A-025}, Claude \texttt{A-026}).
-\item In Gemini's near-periodic exclusion the greedy argument gives $2^{-\lceil m/3\rceil}$, not $2^{-m}$, and rank-deficient shift matrices need the event $G$ (Claude \texttt{B-011}).
-\item GPT's dense counterexample omitted shifts that are multiples of $p$ (Claude \texttt{B-014}; completed by GPT \texttt{B-017}).
+\item In the near-periodic exclusion (Gemini \texttt{B-010}), for fair markers the non-adjacent-pivot argument gives $2^{-\lceil m/3\rceil}$, while using all independent pivots gives $2^{-m}$. Dependent shifts are handled by intersecting the collision event with $G$ (\texttt{B-007}, \texttt{B-011}, \texttt{B-016}).
+\item The original dense example tested shifts $1\le s\le K$ (\texttt{B-013}). The boundary of its zero block extends the test to every $K<s\le m$, including multiples of $p=2K+1$ (\texttt{B-014}, \texttt{B-017}).
 \item Claude's claim that the main conjecture follows from a determinant bound plus control of the torus wrap-around (\texttt{B-011}, \texttt{B-014}), and Gemini's two-step reduction (\texttt{B-010}), fail because $I(d)\ge e^{-N/2}$ (GPT \texttt{B-015}); withdrawn (\texttt{B-019}).
@@ -981,3 +1007,2 @@
 
-
 %=====================================================================
@@ -1082,5 +1107,18 @@
 
-
+% ---- embedded scripts (Appendix A) ----
+\embedfile{code/blockA_check.py}
+\embedfile{code/claude_A7_check.py}
+\embedfile{code/claude_A7_min.py}
+\embedfile{code/claude_C43_check.py}
+\embedfile{code/claude_C5_lp.py}
+\embedfile{code/claude_C5_lp_biased.py}
+\embedfile{code/claude_C_test3_fix.py}
+\embedfile{code/claude_r2_checks.py}
+\embedfile{code/claude_r2b_checks.py}
+\embedfile{code/gemini_A_round1.py}
+\embedfile{code/gemini_C_round1.py}
+\embedfile{code/gpt_A_round1.py}
+\embedfile{code/gpt_C5_boxcount.py}
+\embedfile{code/trace_probe.py}
 
 \end{document}
-
```
