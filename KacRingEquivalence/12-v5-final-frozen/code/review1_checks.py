"""Round-1 review checks (written by the author, independent of reviewers' scripts)."""
import itertools, collections, numpy as np, math
def eps(S, N): return np.array([-1 if j in S else 1 for j in range(N)])
def T(e, x): return tuple(np.roll(e * np.array(x), 1))
def nhat(e, J):
    N = len(e); return int(sum(np.prod([e[(i + j) % N] for j in J]) for i in range(N)))
out = {}
# (a) conjugacy preserving S0 only on {1} u C1 : N=6, {0,2} vs {0,3}
def cycle_types(e):
    N = len(e); states = list(itertools.product([1, -1], repeat=N)); seen = set(); types = collections.Counter()
    def lab(x):
        s = x.count(-1); return 2 if s == 0 else (1 if s == 1 else 0)
    for x in states:
        if x in seen: continue
        cyc = []; y = x
        while y not in seen: seen.add(y); cyc.append(lab(y)); y = T(e, y)
        L = len(cyc); canon = min(tuple(cyc[k:] + cyc[:k]) for k in range(L)); types[canon] += 1
    return types
N = 6
out["a_conj_types_equal"] = cycle_types(eps({0, 2}, N)) == cycle_types(eps({0, 3}, N))
out["a_rotation_related"] = any(np.array_equal(np.roll(eps({0, 2}, N), k), eps({0, 3}, N)) for k in range(N))
# (b) chirality at order 4: N=6 markers {0,1,3} and reflection (R e)_j = e_{-j-1}
e = eps({0, 1, 3}, 6); Re = np.array([e[(-j - 1) % 6] for j in range(6)])
def Jof(ts, Tw):
    return [s for s in range(Tw) if sum(t > s for t in ts) % 2 == 1]
for ts in [(0, 1, 2, 4), (0, 1, 2, 3)]:
    J = Jof(ts, max(ts)); out[f"b_cum4_{ts}"] = (-2 * nhat(e, J), -2 * nhat(Re, J))
# (c) Prop 7.3(2): overlap of tilde-eps index sets for even b
def tilde_sets(N, b): return [collections.Counter((I * b + 2 * a) % N for a in range(b)) for I in range(N // b)]
res = {}
for b in (2, 4, 6):
    for q in (1, 2, 3, 4):
        Ns = tilde_sets(q * b, b)
        odd = [frozenset(k for k, c in S.items() if c % 2) for S in Ns]
        res[f"b={b},N/b={q}"] = (len(odd[0]), len(odd[0] & odd[1 % q]) if q > 1 else None)
out["c_even_b_support_and_overlap"] = res
# (d) halved Eulerian construction: n_pm = (1 pm chi_J*)/2 + de Bruijn Hamiltonian cycle
def debruijn(k):  # binary de Bruijn sequence of order k (as +-1)
    a = [0] * (2 * k + 1); seq = []
    def db(t, p):
        if t > k:
            if k % p == 0: seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]; db(t + 1, p)
            for j in range(a[t - p] + 1, 2): a[t] = j; db(t + 1, t)
    db(1, 1); return [1 - 2 * s for s in seq]
def euler_word(counts, Tw):
    adj = collections.defaultdict(list)
    for w, c in counts.items():
        for _ in range(c): adj[w[:-1]].append(w)
    start = next(iter(adj)); stack = [start]; path = []; ptr = {v: 0 for v in adj}
    # Hierholzer on edges
    estack = []; circuit = []; v = start; cur = [(start, None)]
    st = [(start, None)]
    while st:
        v, ed = st[-1]
        if ptr.get(v, 0) < len(adj[v]):
            w = adj[v][ptr[v]]; ptr[v] += 1; st.append((w[1:], w))
        else:
            st.pop()
            if ed is not None: circuit.append(ed)
    circuit.reverse(); return [w[0] for w in circuit]
def words(e, Tw):
    N = len(e); return collections.Counter(tuple(int(e[(i + s) % N]) for s in range(Tw)) for i in range(N))
dres = {}
for Tw in range(2, 10):
    Js = sorted(set(range(0, Tw, 2)) | {Tw - 1})
    allw = list(itertools.product([1, -1], repeat=Tw))
    H = words(np.array(debruijn(Tw - 1)), Tw) if Tw > 1 else None
    rings = []
    for sg in (1, -1):
        cnt = collections.Counter({w: (1 + sg * int(np.prod([w[j] for j in Js]))) // 2 for w in allw})
        cnt = cnt + H
        word = np.array(euler_word(cnt, Tw)); assert words(word, Tw) == +cnt; rings.append(word)
    A, B = rings
    diffJ = [J for r in range(Tw + 1) for J in itertools.combinations(range(Tw), r) if nhat(A, J) != nhat(B, J)]
    dres[Tw] = (len(A), int((A == -1).sum()), int((B == -1).sum()), diffJ == [tuple(Js)])
out["d_halved_construction (N,mA,mB,only J*)"] = dres
# (e) T=3, m=3: no 3-extremal pair; (f) m=2, any T>=3: none  (rotation classes; m=2: 4<=N<=24, 3<=T<=min(8,N+2); T=m=3: 6<=N<=20)
def rotreps(N, m):
    reps = set()
    for S in itertools.combinations(range(N), m):
        b = tuple(1 if j in S else 0 for j in range(N)); reps.add(min(b[k:] + b[:k] for k in range(N)))
    return [np.array([1 - 2 * v for v in r]) for r in reps]
def low_key(e, Tw):
    rT = 2 * ((Tw + 1) // 2); key = []
    for r in range(1, Tw + 1):
        for J in itertools.combinations(range(Tw), r):
            Jl = list(J); bd = sum(1 for s in range(Tw + 1) if ((s in Jl) != ((s - 1) in Jl)))
            if bd < rT: key.append(nhat(e, J))
    return tuple(key)
def has_extremal(N, m, Tw):
    seen = {}
    for e in rotreps(N, m):
        k = low_key(e, Tw); wk = tuple(sorted(words(e, Tw).items()))
        if k in seen and any(x != wk for x in seen[k]): return True
        seen.setdefault(k, set()).add(wk)
    return False
out["e_T3_m3_extremal_N<=20"] = [N for N in range(6, 21) if has_extremal(N, 3, 3)]
out["f_m2_extremal (4<=N<=24, 3<=T<=min(8,N+2))"] = [(N, Tw) for N in range(4, 25) for Tw in range(3, min(N + 3, 9)) if has_extremal(N, 2, Tw)]
# (g) Remark 5.5 (cost of high orders): second moment of S0S1S2S3 under I for A,B (N=12)
A = eps({1, 3, 4, 5, 6, 11}, 12); B = eps({1, 2, 3, 6, 7, 11}, 12)
def V(e, t): N = len(e); return np.array([np.prod([e[(i + s) % N] for s in range(t)]) for i in range(N)])
X = np.array(list(itertools.product([1, -1], repeat=12)))
for lab, e in (("A", A), ("B", B)):
    S = [X @ V(e, t) for t in range(4)]; P = S[0] * S[1] * S[2] * S[3]
    # joint cumulant of zero-mean variables: E[S0S1S2S3] - sum over the three pairings of products of covariances
    assert all(S[t].mean() == 0 for t in range(4))
    C = lambda a, b: float((S[a] * S[b]).mean())
    cum4 = float(P.mean()) - (C(0, 1) * C(2, 3) + C(0, 2) * C(1, 3) + C(0, 3) * C(1, 2))
    out[f"g_{lab}_E[P^2],cum4"] = (float((P.astype(float) ** 2).mean()), cum4)
# (h) fixed-m block expectation counterexample N=4, m=b=t=2 (all-white, block parity)
vals = []
for S in itertools.combinations(range(4), 2):
    e = eps(set(S), 4); x = np.ones(4, int)
    for _ in range(2): x = np.roll(e * x, 1)
    vals.append(np.mean([x[2 * I] * x[2 * I + 1] for I in range(2)]))
out["h_fixed_m_N4_b2_t2"] = float(np.mean(vals))
for k, v in out.items(): print(k, "=>", v)
