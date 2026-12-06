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
