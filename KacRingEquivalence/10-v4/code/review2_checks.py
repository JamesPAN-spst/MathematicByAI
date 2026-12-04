"""Round-2 review checks (written by the author, independent of the reviewers' scripts)."""
import itertools, collections, numpy as np
from fractions import Fraction
out = {}
def words(e, T):
    N = len(e); return collections.Counter(tuple(int(e[(i + s) % N]) for s in range(T)) for i in range(N))
def nhat(e, J):
    N = len(e); return int(sum(np.prod([e[(i + j) % N] for j in J]) for i in range(N)))
def boundary(J, T):
    return [s for s in range(T + 1) if (s in J) != ((s - 1) in J)]
# (a) T=5 extremal pair with N=26, m=13 (1 = marker, i.e. eps=-1)
wp, wm = "00001011011110011110001010", "00001100001001011111010111"
A = np.array([1 - 2 * int(c) for c in wp]); B = np.array([1 - 2 * int(c) for c in wm])
T = 5; rT = 6
diff = [(J, nhat(A, J) - nhat(B, J)) for r in range(1, T + 1) for J in itertools.combinations(range(T), r) if nhat(A, J) != nhat(B, J)]
out["a_N,mA,mB"] = (len(A), int((A == -1).sum()), int((B == -1).sum()))
out["a_differing_J (J, diff, |dJ|)"] = [(J, d, len(boundary(set(J), T))) for J, d in diff]
dw = {w: words(A, T)[w] - words(B, T)[w] for w in itertools.product([1, -1], repeat=T)}
out["a_word_diff_is_chi_024"] = all(dw[w] == w[0] * w[2] * w[4] for w in dw)
# (b) exhaustive search: no 5-extremal pair with m <= 12 for N <= 2? is too big; check structure lemma pieces instead
chi = lambda w: w[0] * w[2] * w[4]          # w in {+1,-1}^5, -1 = marker
Ep = [w for w in itertools.product([1, -1], repeat=5) if chi(w) == 1]
succ = {w[:-1]: w[1:] for w in Ep}           # E+ is a permutation of 4-letter vertices
def comp(v):
    c, x = [v], succ[v]
    while x != v: c.append(x); x = succ[x]
    return c
s = lambda st: tuple(1 - 2 * int(c) for c in st)
out["b_E+_component_of_0110"] = ["".join("1" if a == -1 else "0" for a in v) for v in comp(s("0110"))]
out["b_E+_component_of_0000"] = ["".join("1" if a == -1 else "0" for a in v) for v in comp(s("0000"))]
# (c) even-b coarse markers: U_I U_{I+1} structure and product = 1
res = {}
for b in (2, 4, 6):
    for q in (1, 2, 3, 4):
        N = q * b
        mult = collections.Counter((I * b + 2 * a) % N for I in range(q) for a in range(b))
        per = [collections.Counter((I * b + 2 * a) % N for a in range(b)) for I in range(q)]
        odd0 = sorted(k for k, c in per[0].items() if c % 2)
        res[f"b={b},q={q}"] = dict(odd_support_of_tilde0=odd0, total_mult_all_even=all(c % 2 == 0 for c in mult.values()))
out["c_even_b"] = res
# (d) plateau range: N=12, b=4, r=1/2, all-white, iid markers: E p_t = r^{#odd multiplicities mod N}
def Ep(N, b, t, r):
    mult = collections.Counter((q + s) % N for q in range(b) for s in range(t))
    return r ** sum(1 for c in mult.values() if c % 2)
out["d_N12_b4_Ep_t=0..12"] = [str(Fraction(Ep(12, 4, t, Fraction(1, 2)))) for t in range(13)]
# (e) Remark 2.4 boundary: S^W_{N-s} = Pi S^W_s (random rings)
rng = np.random.default_rng(5); ok = True
for _ in range(200):
    N = int(rng.integers(3, 30)); e = rng.choice([1, -1], N); Pi = int(np.prod(e))
    SW = [sum(int(np.prod([e[(i + k) % N] for k in range(t)])) for i in range(N)) for t in range(N + 1)]
    ok &= all(SW[N - t] == Pi * SW[t] for t in range(N + 1))
out["e_SW_reflection_identity"] = ok
# second-moment bound E(A_t/N)^2 <= (1+r^2)/(N(1-r^2)) + r^(2 min(t,N-t)), 0<=t<=N.
def EA2(N, t, r):  # returns E[(A_t/N)^2] = (1/N) sum_k r^{|W_0 symdiff W_k|} (exact for i.i.d. markers)
    tot = 0.0
    for k in range(N):
        W0 = {s % N for s in range(t)}; Wk = {(k + s) % N for s in range(t)}
        tot += r ** len(W0 ^ Wk)
    return tot / N
okb = True; nchk = 0
for N in (20, 40, 81):
    for r in (0.3, 0.5, -0.7):
        for t in range(0, N + 1):
            lhs = EA2(N, t, r); rhs = (1 + r * r) / (N * (1 - r * r)) + abs(r) ** (2 * min(t, N - t))
            okb &= lhs <= rhs + 1e-12; nchk += 1
# exact check of EA2 against all environments, 3<=N<=9 (markers -1 with prob (1-r)/2)
okx = True
for N in range(3, 10):
    for r in (Fraction(1, 2), Fraction(-1, 3)):
        p_m = (1 - r) / 2
        for t in range(0, N + 1):
            tot = Fraction(0)
            for e in itertools.product([1, -1], repeat=N):
                w = Fraction(1)
                for v in e: w *= p_m if v == -1 else 1 - p_m
                A = sum(int(np.prod([e[(i + s) % N] for s in range(t)])) for i in range(N))
                tot += w * Fraction(A * A, N * N)
            W = sum(r ** len({s % N for s in range(t)} ^ {(k + s) % N for s in range(t)}) for k in range(N)) / N
            okx &= tot == W
out["e_EA2_exact_vs_enumeration_N3..9"] = okx
out["e_second_moment_bound_checks"] = nchk
out["e_second_moment_bound"] = okb
# (f) Theorem 5.2(2) proof case: N=8, T=3, d=3 vs d'=4 have equal 3-word counts
e3 = np.array([1 - 2 * (j in (0, 3)) for j in range(8)]); e4 = np.array([1 - 2 * (j in (0, 4)) for j in range(8)])
out["f_N8_T3_d3_d4_equal_words"] = words(e3, 3) == words(e4, 3)
for k, v in out.items(): print(k, "=>", v)
