"""Claude（块 C 组员，命题 C5）：盒约束 LP 在 Kac 环部分记录上的唯一恢复率（2026-12-06）。
eta0 是 {W x = S, x in [-1,1]^N} 的唯一解  <=>  max eta0·x = N 只在 x=eta0 取到
<=>  LP  min -eta0·x  的最优值为 -N 且  对每个坐标 j  x_j 被钉死。这里用充要的等价判据：
eta0 唯一  <=>  不存在 u≠0, W u = 0, eta0_j u_j <= 0 （闭象限条件）
<=>  LP  max  sum_j (-eta0_j u_j)  s.t. W u = 0, eta0_j u_j <= 0, -1<=u<=1  的最优值为 0。
输出：每个 (N,T) 的唯一率，并与 Wendel/Cover 对一般位置子空间的预言 P(Bin(N-1,1/2) >= N-T-1) 比较。
用法: python3 -I claude_C5_lp.py
"""
import numpy as np
from scipy.optimize import linprog
from math import comb
rng = np.random.default_rng(5)
def Wmat(eps, T):
    N = len(eps); W = np.zeros((T + 1, N)); m = np.ones(N); pos = np.arange(N)
    for t in range(T + 1):
        W[t] = m; m = m * eps[pos % N]; pos = pos + 1
    return W
def unique(W, eta):
    N = W.shape[1]
    res = linprog(c=eta, A_eq=W, b_eq=np.zeros(W.shape[0]),
                  A_ub=np.diag(eta), b_ub=np.zeros(N), bounds=[(-1, 1)] * N, method="highs")
    return res.status == 0 and res.fun > -1e-7     # min eta·u = -max(-eta·u); 0 => only u=0
for N in [40, 80]:
    print(f"N={N}")
    for frac in [0.30, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70]:
        T = int(round(frac * N)) - 1; ok = 0; tr = 60
        for _ in range(tr):
            eps = rng.choice([-1, 1], size=N); eta = rng.choice([-1, 1], size=N).astype(float)
            ok += unique(Wmat(eps, T), eta)
        m = N - (T + 1); wend = sum(comb(N - 1, k) for k in range(m, N)) / 2 ** (N - 1)  # P(Bin(N-1,1/2) >= m)
        print(f"  m=T+1={T+1:3d} ({frac:.2f}N): unique {ok/tr:.3f}   generic-position prediction {wend:.3f}")
