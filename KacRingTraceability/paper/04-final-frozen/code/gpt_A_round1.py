# GPT P2r1 块A 穷举脚本，原样摘自 inbox/GPT_P2r1_20261206T0118Z.md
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
