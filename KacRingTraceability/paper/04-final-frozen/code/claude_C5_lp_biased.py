"""Claude：C5 LP 唯一率在有偏标记 r=0.5 下是否偏离一般位置预言（回应 C-015）。
与 claude_C5_lp.py 相同判据；标记 P(eps=-1)=(1-r)/2。用法: python3 -I claude_C5_lp_biased.py
"""
import numpy as np
from scipy.optimize import linprog
from math import comb
rng = np.random.default_rng(7)
def Wmat(eps, T):
    N = len(eps); W = np.zeros((T + 1, N)); m = np.ones(N); pos = np.arange(N)
    for t in range(T + 1):
        W[t] = m; m = m * eps[pos % N]; pos = pos + 1
    return W
def unique(W, eta):
    N = W.shape[1]
    res = linprog(c=eta, A_eq=W, b_eq=np.zeros(W.shape[0]), A_ub=np.diag(eta), b_ub=np.zeros(N),
                  bounds=[(-1, 1)] * N, method="highs")
    return res.status == 0 and res.fun > -1e-7
N = 80
for r in [0.5, 0.8]:
    print(f"N={N}, r={r}")
    for frac in [0.40, 0.45, 0.50, 0.55, 0.60, 0.70, 0.80]:
        T = int(round(frac * N)) - 1; ok = 0; tr = 60; rk = []
        for _ in range(tr):
            eps = np.where(rng.random(N) < (1 + r) / 2, 1, -1); eta = rng.choice([-1, 1], size=N).astype(float)
            W = Wmat(eps, T); rk.append(np.linalg.matrix_rank(W)); ok += unique(W, eta)
        m = N - int(np.median(rk)); wend = sum(comb(N - 1, k) for k in range(m, N)) / 2 ** (N - 1)
        print(f"  m=T+1={T+1:3d} ({frac:.2f}N): unique {ok/tr:.3f}  generic-position prediction {wend:.3f}  median rank {int(np.median(rk))}")
