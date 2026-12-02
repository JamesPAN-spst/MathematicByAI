"""Odd N: Kolmogorov distance vs exact parity test (residue of N*delta_t mod 4)."""
import numpy as np, json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import log
from kac_sim import sample_deltas, ks_sym
plt.rcParams.update({"font.size": 9, "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False})
rng = np.random.default_rng(31)
mu = 0.1; r = 1-2*mu
out = []
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.5), sharey=True)
for ax, (N, M) in zip(axs, [(10**4+1, 3000), (10**5+1, 1500)]):
    tN = log(N)/(2*log(1/r)); tmax = 60
    D = sample_deltas(N, mu, tmax, M, rng)
    K = np.rint(N*D).astype(np.int64)          # N*delta_t under H+, exact integer
    rows = []
    for t in range(1, tmax+1):
        kp = K[:, t]; km = -kp                  # paired samples: H- is the reflection
        acc = 0.5*(np.mean((kp - N) % 4 == 0) + np.mean((km - N) % 4 != 0))
        rows.append(dict(t=t, ks=ks_sym(D[:, t]), parity_acc=acc))
    out.append(dict(N=N, M=M, tN=tN, rows=rows))
    s = np.array([x["t"] for x in rows]) - tN
    ks = np.array([x["ks"] for x in rows]); pa = np.array([x["parity_acc"] for x in rows])
    ev = np.array([x["t"] % 2 == 0 for x in rows])
    ax.plot(s, ks, "o", ms=2.5, mfc="none", color="C0", label=r"$\widehat D_N(t)$ (threshold tests)")
    ax.plot(s[ev], 2*pa[ev]-1, "s", ms=3, color="C3", label=r"parity test, $t$ even")
    ax.plot(s[~ev], 2*pa[~ev]-1, "^", ms=3, mfc="none", color="C2", label=r"parity test, $t$ odd")
    ax.set_title(r"$N=%d$" % N); ax.set_xlabel(r"$s=t-t_N$")
    print(N, "even-t parity acc min:", pa[ev].min(), " odd-t parity acc range:", pa[~ev].min(), pa[~ev].max())
axs[0].set_ylabel("normalised advantage"); axs[0].legend(frameon=False, fontsize=7, loc="center left")
fig.tight_layout(); fig.savefig("../figs/fig4_parity.pdf")
json.dump(out, open("../figs/parity_results.json", "w"), indent=1)
