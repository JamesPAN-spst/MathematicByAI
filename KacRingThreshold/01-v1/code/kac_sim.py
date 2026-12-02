"""Kac ring: Monte Carlo over iid markers. delta_t = (1/N) sum_i prod_{j=i-t}^{i-1} eps_j  (all-white start)."""
import numpy as np, json, sys
from math import erf, sqrt, log

def sigma2(r, t):
    return 1 + 2*sum(r**(2*d) for d in range(1, t)) - (2*t-1)*r**(2*t)

def sample_deltas(N, mu, tmax, M, rng):
    """returns array (M, tmax+1) of delta_t, t=0..tmax"""
    out = np.empty((M, tmax+1))
    for m in range(M):
        b = (rng.random(N) < mu).astype(np.int8)
        bb = np.concatenate([b, b[:tmax]])          # wrap-around
        p = np.concatenate([[0], np.cumsum(bb) & 1]).astype(np.int8)  # parity prefix, len N+tmax+1
        base = p[:N]
        for t in range(tmax+1):
            odd = np.count_nonzero(p[t:t+N] ^ base)
            out[m, t] = 1 - 2*odd/N
    return out

def ks_sym(x):
    """two-sample KS distance between samples x and -x"""
    a = np.sort(x); b = np.sort(-x)
    z = np.concatenate([a, b])
    Fa = np.searchsorted(a, z, side='right')/len(a)
    Fb = np.searchsorted(b, z, side='right')/len(b)
    return np.abs(Fa-Fb).max()

if __name__ == "__main__":
    rng = np.random.default_rng(20261202)
    mu = 0.1; r = 1-2*mu
    s_inf = sqrt((1+r*r)/(1-r*r))
    Phi = lambda x: 0.5*(1+erf(x/sqrt(2)))
    res = {"mu": mu, "runs": []}
    for N, M, tmax in [(10**4, 4000, 60), (10**5, 2000, 70), (10**6, 400, 80)]:
        D = sample_deltas(N, mu, tmax, M, rng)
        tN = log(N)/(2*log(1/r))
        rows = []
        for t in range(1, tmax+1):
            x = D[:, t]
            rows.append(dict(t=t, mean=x.mean(), var_emp=N*x.var(ddof=1), var_th=sigma2(r, t),
                             ks=ks_sym(x), profile=2*Phi(r**t*sqrt(N)/sqrt(sigma2(r, t)))-1,
                             p_pos=(x > 0).mean()))
        # quenched persistence: fraction of rings with delta_t > r^t/2 for all t <= tN - w
        pers = {}
        for w in [0, 2, 4, 6, 8]:
            T = int(np.floor(tN - w))
            ok = np.all(D[:, 1:T+1] > 0.5*r**np.arange(1, T+1), axis=1).mean() if T >= 1 else 1.0
            pers[w] = dict(T=T, frac=ok, bound=max(0.0, 1-4*s_inf**2*r**(2*w)/(1-r*r)))
        res["runs"].append(dict(N=N, M=M, tN=tN, rows=rows, persistence=pers))
        print(N, "tN=%.2f" % tN, flush=True)
        for row in rows[::5]:
            print("  t=%2d mean=%.4f th=%.4f  Nvar=%.3f th=%.3f  KS=%.3f prof=%.3f" % (
                row['t'], row['mean'], r**row['t'], row['var_emp'], row['var_th'], row['ks'], row['profile']))
        print("  persistence", pers)
    json.dump(res, open("../figs/kac_results.json", "w"), indent=1)
