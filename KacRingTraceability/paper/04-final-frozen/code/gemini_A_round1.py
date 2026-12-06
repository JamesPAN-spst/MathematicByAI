# Gemini P2r1 块A 数值脚本，摘自 inbox/Gemini_P2r1_20261206T0115Z.md（条目 A-009）。
# 唯一改动：按作者注释把 'degen_ configs' 改为 'degen_configs'。
import math
import itertools
import numpy as np

def poly_divmod_monic(A, B):
    """Exact integer division of polynomial A by monic polynomial B (ascending powers)."""
    R = [int(x) for x in A]
    degB = len(B) - 1
    assert B[-1] == 1
    if len(R) - 1 < degB:
        return [0], R
    Q = [0] * (len(R) - degB)
    for k in range(len(R) - 1, degB - 1, -1):
        c = R[k]
        Q[k - degB] = c
        if c != 0:
            for j in range(degB + 1):
                R[k - degB + j] -= c * B[j]
    while len(R) > 1 and R[-1] == 0:
        R.pop()
    return Q, R

def poly_mul_int(A, B):
    res = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a != 0:
            for j, b in enumerate(B):
                res[i + j] += int(a) * int(b)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res

def cyclotomic_poly(d):
    divs = [m for m in range(1, d + 1) if d % m == 0]
    phis = {}
    for m in divs:
        P = [-1] + [0] * (m - 1) + [1]
        for k in divs:
            if k < m and m % k == 0:
                P, rem = poly_divmod_monic(P, phis[k])
                assert rem == [0]
        phis[m] = P
    return phis[d]

def construct_A5_ternary_kernel(N, Pi, d):
    """Explicit {0,-1,+1}^N kernel constructor from Theorem A2+A5."""
    tmp, a = d, 0
    while tmp % 2 == 0:
        tmp //= 2
        a += 1
    d_odd = tmp
    odd_primes, x, p = [], d_odd, 3
    while p * p <= x:
        if x % p == 0:
            odd_primes.append(p)
            while x % p == 0:
                x //= p
        p += 2
    if x > 1:
        odd_primes.append(x)
    s = len(odd_primes)
    d0 = 1
    for q in odd_primes:
        d0 *= q

    if a == 0:
        assert Pi == 1 and N % d == 0
        M = d // d0
        F_base = np.zeros(d, dtype=np.int64)
        for mask in range(1 << s):
            pop = bin(mask).count("1")
            r_I = sum(d0 // odd_primes[i] for i in range(s) if (mask >> i) & 1) % d0
            F_base[M * r_I] = -1 if ((s - pop) % 2 == 1) else 1
        F = np.tile(F_base, N // d)
        expected_wt = (N // d) * (1 << s)
    else:
        L = d // 2
        assert N % L == 0
        M_prime = L // d0
        F_L = np.zeros(L, dtype=np.int64)
        for mask in range(1 << s):
            pop = bin(mask).count("1")
            r_I = sum(d0 // odd_primes[i] for i in range(s) if (mask >> i) & 1) % d0
            F_L[M_prime * r_I] = -1 if ((s - pop + r_I) % 2 == 1) else 1
        signs = np.array([1 if q % 2 == 0 else -1 for q in range(N // L)], dtype=np.int64)
        F = np.kron(signs, F_L)
        expected_wt = (2 * N // d) * (1 << s)

    d_vec = np.empty(N, dtype=np.int64)
    d_vec[0] = F[0]
    if N > 1:
        d_vec[1:] = Pi * F[N - 1 : 0 : -1]
    return F.tolist(), d_vec, expected_wt

def build_W(eps, T):
    N = len(eps)
    W = np.empty((T + 1, N), dtype=np.int64)
    W[0] = 1
    for t in range(1, T + 1):
        W[t] = W[t - 1] * np.roll(eps, -(t - 1))
    return W

print("=== Check 1 (A3 Prime N): Exhaustive over all 2^p markers for p in {2,3,5,7,11,13} ===")
for p in [2, 3, 5, 7, 11, 13]:
    bits = ((np.arange(1 << p)[:, None] >> np.arange(p)) & 1) * 2 - 1
    h_ext = np.ones((1 << p, p + 1), dtype=np.int64)
    h_ext[:, 1:] = np.cumprod(bits, axis=1)
    h, Pi = h_ext[:, :p], h_ext[:, p]
    # Twisted FFT singular values
    idx = np.arange(p)
    pos_mask = (Pi == 1)
    rank_def_indices = []
    for i in range(1 << p):
        tw = np.ones(p, dtype=np.complex128) if Pi[i] == 1 else np.exp(-1j * np.pi * idx / p)
        smin = np.min(np.abs(np.fft.fft(h[i] * tw)))
        if smin < 1e-7:
            rank_def_indices.append(i)
    degen_configs = [bits[i].tolist() for i in rank_def_indices]
    assert len(rank_def_indices) == 2
    assert ([1]*p in degen_configs) and ([-1]*p in degen_configs)
    print(f"p={p:2d}: 2^{p}={1<<p:4d} markers -> exactly {len(rank_def_indices)} rank-deficient (all +1 and all -1)")

print("\n=== Check 2 (A4 Explicit Families: Single Marker & Two Markers Exact T_inj) ===")
for N in range(2, 11):
    eps_single = np.ones(N, dtype=np.int64)
    eps_single[-1] = -1
    states = ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1) * 2 - 1
    W_full = build_W(eps_single, N - 1)
    S_all = states @ W_full.T
    t_inj = next((T for T in range(N) if len(np.unique(S_all[:, :T+1], axis=0)) == (1 << N)), None)
    assert t_inj == N - 1
print("Single marker T_inj == N - 1 verified for all 2 <= N <= 10.")

mismatch_A4 = 0
adj_results = []
for N in range(3, 11):
    states = ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1) * 2 - 1
    for a in range(1, N):
        eps = np.ones(N, dtype=np.int64)
        eps[a - 1] = -1
        eps[N - 1] = -1
        W_full = build_W(eps, N - 1)
        S_all = states @ W_full.T
        t_inj_bf = next((T for T in range(N) if len(np.unique(S_all[:, :T+1], axis=0)) == (1 << N)), None)
        if math.gcd(a, N) > 1 or 2 * a == N:
            if t_inj_bf is not None:
                mismatch_A4 += 1
        else:
            h = np.array([1 if k < a else -1 for k in range(N)], dtype=np.int64)
            # Graph component subset-sum prediction
            t_inj_th = None
            for T in range(N):
                parent = list(range(N))
                def find(u):
                    while parent[u] != u:
                        parent[u] = parent[parent[u]]
                        u = parent[u]
                    return u
                for t in range(T):
                    u, v = (-1 - t) % N, (a - 1 - t) % N
                    parent[find(u)] = find(v)
                comp_sums = {}
                for j in range(N):
                    r = find(j)
                    comp_sums[r] = comp_sums.get(r, 0) + int(h[j])
                s_list = list(comp_sums.values())
                # Check if any non-zero c in {-1,0,1}^m gives sum c_r s_r == 0
                has_zero = False
                for c in itertools.product([-1, 0, 1], repeat=len(s_list)):
                    if any(c) and sum(ci * si for ci, si in zip(c, s_list)) == 0:
                        has_zero = True
                        break
                if not has_zero:
                    t_inj_th = T
                    break
            if t_inj_bf != t_inj_th:
                mismatch_A4 += 1
            if a == 1:
                adj_results.append((N, t_inj_bf))
print(f"Two-marker graph-component criterion mismatches across 3<=N<=10, all a: {mismatch_A4}")
print(f"Adjacent two-marker (a=1) (N, T_inj): {adj_results}")

print("\n=== Check 3 (Theorem A2+A5 Disproof of A5 on N=105, 210 including 3-odd-prime d=105, 210) ===")
test_cases = [
    (105, 1, 105),   # 3 odd primes (3*5*7), Pi=+1
    (210, 1, 105),   # d=105 | 210, Pi=+1
    (210, 1, 210),   # even d=2*3*5*7 | 210, Pi=+1
    (105, -1, 210),  # d=210 | 2*105, d !| 105, Pi=-1
    (120, -1, 240),  # non-squarefree even d=16*3*5, Pi=-1
]
for N, Pi, d in test_cases:
    F_poly, d_vec, exp_wt = construct_A5_ternary_kernel(N, Pi, d)
    assert set(np.unique(d_vec)).issubset({-1, 0, 1}) and np.any(d_vec != 0)
    wt = int(np.sum(d_vec != 0))
    assert wt == exp_wt
    phi_d = cyclotomic_poly(d)
    prod_poly = poly_mul_int(phi_d, F_poly)
    modulus = [-Pi] + [0] * (N - 1) + [1]  # x^N - Pi
    _, rem = poly_divmod_monic(prod_poly, modulus)
    assert rem == [0]
    # Also test directly on an explicit Littlewood H_eps divisible by Phi_105 when N=105, Pi=1
    extra_msg = ""
    if N == 105 and Pi == 1 and d == 105:
        # H(x) = B(x)*(1 + x^35 + x^70) with B in {+1,-1}[x] of deg 34 has H(0)=1, coeffs in {+1,-1}, and Phi_105 | H
        rng = np.random.default_rng(105)
        B = rng.choice([-1, 1], size=35)
        B[0] = 1
        h = np.tile(B, 3)  # length 105, all in {+1,-1}, h_0 = 1
        C_N = np.array([np.roll(h, -t) for t in range(N)], dtype=np.int64)  # wait: (C_N)_{t,j} = h_{(j+t)%N}
        assert np.all(C_N @ d_vec == 0)
        extra_msg = ", C_105 @ d* == 0 verified!"
    print(f"(N={N:3d}, Pi={Pi:+d}, d={d:3d}): d* in {{0,+-1}}^N, ||d*||_0 = {wt:2d} (formula={exp_wt:2d}), (x^N - Pi) | Phi_d * F exact{extra_msg}")
