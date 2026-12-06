"""Claude：核对 A7 的 N=18 例子（第 5、17 条边为负）。穷举 2^18 个初态，求同记录初态对的最小 Hamming 距离。
用法: python3 -I claude_A7_check.py
"""
import numpy as np
from collections import defaultdict
N = 18; eps = np.ones(N, int); eps[[5, 17]] = -1
h = np.r_[1, np.cumprod(eps)[:-1]]; P = int(np.prod(eps))
W = np.zeros((N, N), int); m = np.ones(N, int); pos = np.arange(N)
for t in range(N): W[t] = m; m = m * eps[pos % N]; pos += 1
print("h =", h.tolist(), " P =", P, " rank_Q =", np.linalg.matrix_rank(W))
z = np.exp(2j * np.pi * np.arange(N) / N); Hz = np.array([np.sum(h * zz ** np.arange(N)) for zz in z])
print("zeros of H at 18th roots, orders:", sorted({N // np.gcd(k, N) for k in range(N) if abs(Hz[k]) < 1e-9}))
d = h * np.tile([1, -1, 0, 0, 0, 0], 3); print("W @ (h*(1,-1,0,0,0,0)^3) == 0 :", not np.any(W @ d), " support", np.count_nonzero(d))
X = 1 - 2 * ((np.arange(2 ** N)[:, None] >> np.arange(N)) & 1); S = X @ W.T
key = (S + N) @ (37 ** np.arange(N, dtype=np.int64)) % (2 ** 61 - 1)
groups = defaultdict(list)
for i, k in enumerate(key): groups[k].append(i)
best = N + 1
for g in groups.values():
    if len(g) > 1:
        A = X[g]; D = (A[:, None, :] != A[None, :, :]).sum(-1); D[np.diag_indices(len(g))] = N + 1
        best = min(best, D.min())
print("fibres:", len(groups), " min collision Hamming distance:", best)
