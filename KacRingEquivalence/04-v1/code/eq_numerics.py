"""Numerical experiments for 'Macroscopic equivalence of Kac rings'.
Python 3 + NumPy (+ Matplotlib for figs.py). Deterministic except Part D/G (seeded).
Run:  python3 eq_numerics.py  -> ../figs/eq_results.json  (approx. 3-6 min)
Conventions: eps in {+1,-1}^N, eps_j=-1 = marker on edge j->j+1; x = initial colours;
V_i(t)=prod_{s<t} eps_{i+s}; S_t = sum_i x_i V_i(t).
"""
import numpy as np, itertools, collections, json, math, sys, time
R = {}
def allconf(N):
    M = 1 << N
    return 1 - 2 * ((np.arange(M)[:, None] >> np.arange(N)) & 1).astype(np.int8)
def rot_canon(e):
    b = tuple(int(v) for v in (1 - e) // 2); N = len(b)
    return min(b[k:] + b[:k] for k in range(N))
def dih_canon(e):
    return min(rot_canon(e), rot_canon(e[::-1].copy()))
def rot_reps(N):
    d = {}
    for e in allconf(N):
        d.setdefault(rot_canon(e), e)
    return list(d.values())
def Vmat(e, T):  # V[i,t], t=0..T
    N = len(e); V = np.ones((N, T + 1), np.int64)
    for t in range(1, T + 1):
        V[:, t] = V[:, t - 1] * e[(np.arange(N) + t - 1) % N]
    return V
def white_traj(e):
    return tuple(int(v) for v in Vmat(e, len(e)).sum(0))
def words(e, T):
    N = len(e); return collections.Counter(tuple(int(v) for v in e[(i + np.arange(T)) % N]) for i in range(N))
def wkey(e, T): return tuple(sorted(words(e, T).items()))
def classes(items, key):
    g = collections.defaultdict(list)
    for k, it in enumerate(items): g[key(it)].append(k)
    return sorted(sorted(v) for v in g.values())

# ---------------------------------------------------------------- A: all-white classes
t0 = time.time()
A = []
for N in range(3, 21):
    E = allconf(N); M = len(E)
    s = np.ones((M, N), np.int8); traj = []
    for t in range(1, N + 1):
        s = np.roll(E * s, 1, axis=1); traj.append(s.sum(1, dtype=np.int32))
    traj = np.stack(traj, 1)
    # check twisted autocorrelation dictionary
    h = np.cumprod(np.concatenate([np.ones((M, 1), np.int8), E[:, :-1]], 1), axis=1).astype(np.int32)
    Pi = E.prod(1).astype(np.int32)
    for t in range(1, N + 1):
        sh = np.concatenate([h[:, t:], h[:, :t] * Pi[:, None]], 1) if t < N else h * Pi[:, None]
        assert ((h * sh).sum(1) == traj[:, t - 1]).all()
    w = (1 << np.arange(N)).astype(np.int64); best = None
    for Rr in (E, E[:, ::-1]):
        b = ((1 - Rr) // 2).astype(np.int64)
        for k in range(N):
            c = np.roll(b, k, 1) @ w; best = c if best is None else np.minimum(best, c)
    key = np.unique(traj, axis=0, return_inverse=True)[1].ravel()
    orb_per_class = collections.defaultdict(set)
    for kk, o in zip(key, best): orb_per_class[kk].add(o)
    bad = set().union(*[v for v in orb_per_class.values() if len(v) > 1] or [set()])
    nonrig = np.isin(best, np.array(sorted(bad), dtype=np.int64)) if bad else np.zeros(M, bool)
    A.append(dict(N=N, orbits=int(len(np.unique(best))), classes=int(key.max() + 1),
                  nontrivial_classes=int(sum(len(v) > 1 for v in orb_per_class.values())),
                  nonrigid_fraction=float(nonrig.mean()),
                  nonrigid_fraction_Pi_plus=float(nonrig[Pi == 1].mean()),
                  nonrigid_fraction_Pi_minus=float(nonrig[Pi == -1].mean())))
    print("A", A[-1], round(time.time() - t0, 1), flush=True)
R["A_white_classes"] = A

# ---------------------------------------------------------------- B: ensemble hierarchy
B = []
for N in range(5, 11):
    reps = rot_reps(N)
    rowW = len(classes(reps, white_traj)); rowD = len(set(dih_canon(e) for e in reps))
    row = dict(N=N, rot_orbits=len(reps), dih_orbits=rowD, white_classes=rowW, I=[], C1_equals_I=True, shells={})
    for T in range(1, N):
        cI = classes(reps, lambda e: wkey(e, T))
        # single-black shell: law of S - computed exactly
        def c1key(e):
            V = Vmat(e, T); base = V.sum(0)
            return tuple(sorted(collections.Counter(tuple(int(v) for v in base - 2 * V[k]) for k in range(N)).items()))
        c1 = classes(reps, c1key)
        if c1 != cI: row["C1_equals_I"] = False
        # I-ensemble law exactly (for N<=9) to re-verify Theorem 3
        if N <= 9:
            X = allconf(N).astype(np.int64)
            def lawI(e):
                V = Vmat(e, T); return tuple(sorted(collections.Counter(map(tuple, X @ V)).items()))
            assert classes(reps, lawI) == cI
        row["I"].append(len(cI))
        for w in range(2, N // 2 + 1):
            subs = np.array([[1 if i in c else 0 for i in range(N)] for c in itertools.combinations(range(N), w)], np.int64)
            def skey(e):
                V = Vmat(e, T); return tuple(sorted(collections.Counter(map(tuple, V.sum(0) - 2 * subs @ V)).items()))
            cs = classes(reps, skey)
            row["shells"].setdefault(str(w), []).append([len(cs), cs == cI])
    B.append(row); print("B", N, row["I"], row["C1_equals_I"], {k: [a for a, b in v] for k, v in row["shells"].items()}, flush=True)
R["B_hierarchy"] = B

# cumulant formula check: exact joint cumulants vs kappa_r * W_J (N=10, random eps)
rng = np.random.default_rng(20261204)
X = allconf(10).astype(np.float64)
def jc4(a, b, c, d):  # zero-mean joint cumulant
    m = lambda *v: np.mean(np.prod(v, axis=0))
    return m(a, b, c, d) - m(a, b) * m(c, d) - m(a, c) * m(b, d) - m(a, d) * m(b, c)
maxerr = 0.0
for rep in range(20):
    e = np.where(rng.random(10) < 0.4, -1, 1)
    V = Vmat(e, 6).astype(np.float64); S = X @ V
    for ts in itertools.combinations(range(7), 4):
        c = jc4(*(S[:, t] for t in ts))
        Wt = np.prod(V[:, list(ts)], axis=1).sum()
        maxerr = max(maxerr, abs(c - (-2.0) * Wt))
    for s_, t_ in itertools.combinations(range(7), 2):
        maxerr = max(maxerr, abs(np.mean(S[:, s_] * S[:, t_]) - (V[:, s_] * V[:, t_]).sum()))
R["cumulant_formula_maxerr"] = maxerr; print("cumulant formula max err", maxerr)

# ---------------------------------------------------------------- C: optimal-order phase diagram
def walsh_low(e, T, maxord):
    N = len(e); out = []
    for mask in range(1, 1 << T):
        J = [j for j in range(T) if mask >> j & 1]
        runs = sum(1 for j in J if j - 1 not in J)
        if 2 * runs <= maxord:
            out.append(int(np.prod(e[(np.arange(N)[:, None] + np.array(J)[None, :]) % N], axis=1).sum()))
    return tuple(out)
C = {}
for T in (2, 3, 4, 5):
    rT = 2 * ((T + 1) // 2); C[str(T)] = {}
    for N in range(T + 1, 17):
        reps = rot_reps(N); ok = []
        for m in range(1, N // 2 + 1):
            G = collections.defaultdict(set)
            for e in reps:
                if int((e == -1).sum()) != m: continue
                G[walsh_low(e, T, rT - 2)].add(wkey(e, T))
            if any(len(v) > 1 for v in G.values()): ok.append(m)
        C[str(T)][str(N)] = ok
    print("C T", T, C[str(T)], flush=True)
R["C_phase"] = C

# Euler-circuit construction (2 +- chi_J), verify for T=2..6
def euler_ring(counts):
    # counts: dict word->multiplicity, words of length T; Hierholzer on (T-1)-word graph
    out = collections.defaultdict(list)
    for w, c in counts.items():
        out[w[:-1]] += [w] * c
    start = next(iter(out)); stack = [start]; path = []; used = {k: list(v) for k, v in out.items()}
    edges_stack = []
    cur = start; circuit = []
    st = [(start, None)]
    while st:
        v, e_in = st[-1]
        if used.get(v):
            w = used[v].pop(); st.append((w[1:], w))
        else:
            st.pop()
            if e_in is not None: circuit.append(e_in)
    circuit.reverse()
    return np.array([w[0] for w in circuit])
cons = []
for T in range(2, 7):
    J = sorted(set(range(0, T, 2)) | {T - 1})
    res = []
    for sgn in (1, -1):
        cnt = {w: 2 + sgn * int(np.prod([w[j] for j in J])) for w in itertools.product((1, -1), repeat=T)}
        ring = euler_ring(cnt); assert len(ring) == 2 ** (T + 1)
        assert words(ring, T) == collections.Counter(cnt)
        res.append(ring)
    rT = 2 * ((T + 1) // 2)
    low_eq = walsh_low(res[0], T, rT - 2) == walsh_low(res[1], T, rT - 2)
    full = [walsh_low(r, T, rT) for r in res]
    cons.append(dict(T=T, N=len(res[0]), m=int((res[0] == -1).sum()), low_equal=low_eq, top_differs=full[0] != full[1]))
print("Euler construction", cons)
R["C_construction"] = cons

# ---------------------------------------------------------------- D: N=12 example
A12 = {1, 3, 4, 5, 6, 11}; B12 = {1, 2, 3, 6, 7, 11}
def eps_of(S, N): return np.array([-1 if j in S else 1 for j in range(N)])
eA, eB = eps_of(A12, 12), eps_of(B12, 12)
D = dict(white_A=white_traj(eA), white_B=white_traj(eB), dihedral_equal=dih_canon(eA) == dih_canon(eB),
         cum4_0123_A=-2 * int((eA * np.roll(eA, -2)).sum()), cum4_0123_B=-2 * int((eB * np.roll(eB, -2)).sum()))
def tv(e1, e2, times, ens):
    N = len(e1); T = max(times)
    def law(e):
        V = Vmat(e, T)[:, list(times)]
        if ens == "I": Xs = allconf(N).astype(np.int64)
        else:
            w = ens; Xs = np.array([[ -1 if i in c else 1 for i in range(N)] for c in itertools.combinations(range(N), w)], np.int64)
        cnt = collections.Counter(map(tuple, Xs @ V)); n = len(Xs)
        return {k: v / n for k, v in cnt.items()}
    p, q = law(e1), law(e2)
    return 0.5 * sum(abs(p.get(k, 0) - q.get(k, 0)) for k in set(p) | set(q))
D["tv"] = {f"{ens}:{times}": tv(eA, eB, times, ens) for ens, times in
           [(1, (1, 2, 3)), (6, (1, 2, 3)), (6, (1, 4, 6)), (6, (0, 1, 2, 3)), ("I", (0, 1, 2, 3)), ("I", (1, 2)), (1, tuple(range(12)))]}
# sampling: estimate cum4(S0..S3) from M restarts
rng = np.random.default_rng(7)
samp = []
for Mrs in (100, 300, 1000, 3000, 10000, 30000):
    ests = {"A": [], "B": []}
    for lab, e in (("A", eA), ("B", eB)):
        V = Vmat(e, 3).astype(np.float64)
        for r in range(200):
            Xs = rng.choice([-1.0, 1.0], size=(Mrs, 12)); S = Xs @ V
            S = S - S.mean(0)
            ests[lab].append(jc4(*(S[:, t] for t in range(4))))
    samp.append(dict(M=Mrs, meanA=float(np.mean(ests["A"])), sdA=float(np.std(ests["A"])),
                     meanB=float(np.mean(ests["B"])), sdB=float(np.std(ests["B"]))))
D["sampling"] = samp; print("D", D, flush=True)
R["D_example12"] = D

# ---------------------------------------------------------------- E: constructions
def hset(N, S):
    h = np.ones(N, int); h[[s % N for s in S]] = -1; return h
def ac(h): return np.array([int((h * np.roll(h, -t)).sum()) for t in range(len(h))])
def eps_from_h(h): return h * np.roll(h, -1)
U = [0, 1, 4, 10, 12, 17]; Vb = [0, 1, 8, 11, 13, 17]
bl = []
for N in range(18, 101):
    a, b = hset(N, U), hset(N, Vb)
    ea, eb = eps_from_h(a), eps_from_h(b)
    bl.append(bool((ac(a) == ac(b)).all() and white_traj(ea) == white_traj(eb) and dih_canon(ea) != dih_canon(eb)))
R["E_bloom_all_ok_18_100"] = all(bl); print("Bloom", all(bl))
def singer(q):  # q prime: GF(q^3) via irreducible cubic, D={i: Tr(alpha^i)=0}
    for c in itertools.product(range(q), repeat=3):
        f = (1,) + c  # x^3 + c0 x^2 + c1 x + c2
        if any((x ** 3 + c[0] * x * x + c[1] * x + c[2]) % q == 0 for x in range(q)): continue
        # find primitive element: try alpha = x
        def mul(a, b):
            p = [0] * 5
            for i in range(3):
                for j in range(3): p[i + j] += a[i] * b[j]
            for k in (4, 3):  # reduce x^k, coefficients low->high
                co = p[k]; p[k] = 0
                p[k - 1] -= co * c[0]; p[k - 2] -= co * c[1]; p[k - 3] -= co * c[2]
            return [v % q for v in p[:3]]
        order = q ** 3 - 1; x = [0, 1, 0]; cur = [1, 0, 0]; powers = []
        for i in range(order):
            powers.append(cur); cur = mul(cur, x)
        if cur != [1, 0, 0] or len({tuple(p) for p in powers}) != order: continue
        v = q * q + q + 1
        # trace(a) = a + a^q + a^{q^2}; use: Tr(alpha^i)=0 iff ... compute via powers
        def tr(i):
            s = [0, 0, 0]
            for k in (1, q, q * q):
                p = powers[(i * k) % order]; s = [(s[j] + p[j]) % q for j in range(3)]
            return s
        D = sorted({i % v for i in range(order) if tr(i) == [0, 0, 0]})
        return v, D
    raise ValueError
sing = []
for q in (2, 3, 5, 7):
    v, Dd = singer(q)
    diffs = collections.Counter((a - b) % v for a in Dd for b in Dd if a != b)
    lam = set(diffs.values())
    mult = [a for a in range(1, v) if math.gcd(a, v) == 1 and any(sorted((a * d) % v for d in Dd) == sorted((d + s) % v for d in Dd) for s in range(v))]
    units = [a for a in range(1, v) if math.gcd(a, v) == 1]
    reps_ = []
    for a in units:
        e = eps_from_h(hset(v, [(a * d) % v for d in Dd]))
        k = dih_canon(e)
        if k not in reps_: reps_.append(k)
    pm = set(mult) | {(-a) % v for a in mult}
    sing.append(dict(q=q, v=v, k=len(Dd), lam=sorted(lam), traj_head=list(ac(hset(v, Dd))[:4]),
                     multipliers=len(mult), classes=len(reps_), predicted=len(units) // len(pm)))
print("Singer", sing); R["E_singer"] = sing

# ---------------------------------------------------------------- F: cyclic codes = uniform closures
def set_partitions(items):
    if not items: yield []; return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        for i in range(len(p)): yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p
def Tmap(e, x): return tuple(int(v) for v in np.roll(e * np.array(x), 1))
N = 3; states = [tuple(int(v) for v in s) for s in allconf(N)]; Es = allconf(N)
closed = []
for P in set_partitions(states):
    blk = {s: i for i, b in enumerate(P) for s in b}
    if all(len({blk[Tmap(e, s)] for s in b}) == 1 for e in Es for b in P): closed.append(P)
R["F_N3_uniform_closures"] = len(closed); print("F N=3 uniformly closed partitions:", len(closed))
def gf2_divisors_count(N):
    # count monic divisors of x^N-1 over GF(2) via cyclotomic cosets
    a = 0; n = N
    while n % 2 == 0: n //= 2; a += 1
    seen = set(); s = 0
    for i in range(n):
        if i in seen: continue
        j = i
        while j not in seen: seen.add(j); j = (2 * j) % n
        s += 1
    return (2 ** a + 1) ** s
def cyclic_codes(N):
    # enumerate shift-invariant subgroups as spans of shifts of generators (brute force N<=8)
    vecs = list(range(1 << N)); codes = set()
    def rot(v): return ((v << 1) | (v >> (N - 1))) & ((1 << N) - 1)
    for g in vecs:
        span = {0}; frontier = [g]
        basis = set()
        cur = g
        gens = []
        for _ in range(N): gens.append(cur); cur = rot(cur)
        S = {0}
        for gg in gens: S |= {s ^ gg for s in S}
        codes.add(frozenset(S))
    return codes
Fc = []
for N in range(2, 9):
    codes = cyclic_codes(N); Es = allconf(N)
    ok = True
    for K in codes:
        Kv = [np.array([1 - 2 * ((k >> i) & 1) for i in range(N)]) for k in K]
        rep = {}
        for x in allconf(N):
            coset = frozenset(int(sum(((1 - int(v)) // 2) << i for i, v in enumerate(x * kv))) for kv in Kv)
            rep[tuple(int(v) for v in x)] = coset
        for e in Es[:: max(1, len(Es) // 16)]:
            for x, c in list(rep.items())[:: max(1, len(rep) // 16)]:
                for y in [tuple(int(v) for v in np.array(x) * kv) for kv in Kv]:
                    if rep[Tmap(e, x)] != rep[Tmap(e, y)]: ok = False
    Fc.append(dict(N=N, codes=len(codes), predicted=gf2_divisors_count(N), all_closed=ok))
print("F codes", Fc); R["F_cyclic_codes"] = Fc

# ---------------------------------------------------------------- G: block parity
def nb(b, t):  # number of markers with odd multiplicity in prod_{q<b} V_{q}(t)
    mult = collections.Counter(q + s for q in range(b) for s in range(t))
    return sum(1 for v in mult.values() if v % 2)
G = {"nb": {str(b): [nb(b, t) for t in range(0, 41)] for b in range(1, 7)}}
rng = np.random.default_rng(31); Nsim = 1200; mu = 0.25; r = 1 - 2 * mu; sims = {}
for b in (1, 2, 3, 4):
    acc = np.zeros(41)
    for rep in range(200):
        e = np.where(rng.random(Nsim) < mu, -1, 1); x = np.ones(Nsim, np.int64)
        for t in range(41):
            acc[t] += x.reshape(-1, b).prod(1).mean()  # block parity magnetization (blocks fixed in lab frame)
            x = np.roll(e * x, 1)
    sims[str(b)] = list(acc / 200)
# lab-frame blocks: block I at time t contains balls from sites Ib-t..; parity = prod_q V_{Ib+q-t}(t); law same as nb
G["sim"] = sims; G["r"] = r
G["max_dev"] = {b: float(max(abs(sims[b][t] - r ** nb(int(b), t)) for t in range(41))) for b in sims}
print("G max dev", G["max_dev"]); R["G_block_parity"] = G
# exact renormalisation identity check
ok = True
for b in (2, 3, 4, 5):
    for rep in range(50):
        Nn = b * 7; e = np.where(rng.random(Nn) < 0.3, -1, 1); x = np.where(rng.random(Nn) < 0.5, -1, 1)
        y = x.copy()
        for _ in range(b): y = np.roll(e * y, 1)
        P0 = x.reshape(-1, b).prod(1); P1 = y.reshape(-1, b).prod(1)
        et = np.array([np.prod(e[(I * b + 2 * np.arange(b)) % Nn]) for I in range(Nn // b)])
        if not (P1 == np.roll(et * P0, 1)).all(): ok = False
R["G_identity_ok"] = ok; print("RG identity", ok)
json.dump(R, open("../figs/eq_results.json", "w"), indent=1, default=lambda o: o if not isinstance(o, np.generic) else o.item())
print("done", round(time.time() - t0, 1))
