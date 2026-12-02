import numpy as np, json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import erf, sqrt, log
from kac_sim import sample_deltas, ks_sym, sigma2
plt.rcParams.update({"font.size": 9, "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False})
Phi = lambda x: 0.5*(1+erf(x/sqrt(2)))
res = json.load(open("../figs/kac_results.json"))
mu = res["mu"]; r = 1-2*mu; sinf = sqrt((1+r*r)/(1-r*r))
rng = np.random.default_rng(7)

# Fig 1: sample paths
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.4), sharey=True)
for ax, N in zip(axs, [10**4, 10**6]):
    D = sample_deltas(N, mu, 60, 5, rng)
    t = np.arange(61)
    for k in range(5): ax.semilogy(t, np.abs(D[k]), lw=0.7, alpha=0.8)
    ax.semilogy(t, r**t, "k--", lw=1, label=r"$r^t$")
    ax.axhline(sinf/sqrt(N), color="gray", lw=0.8, ls=":", label=r"$\sigma_\infty/\sqrt{N}$")
    ax.axvline(log(N)/(2*log(1/r)), color="k", lw=0.8, ls="-.", label=r"$t_N$")
    ax.set_title(r"$N=10^{%d}$" % round(np.log10(N))); ax.set_xlabel("$t$"); ax.set_ylim(1e-5, 1.5)
axs[0].set_ylabel(r"$|\delta_t|$"); axs[0].legend(frameon=False, fontsize=7, loc="lower left")
fig.tight_layout(); fig.savefig("../figs/fig1_paths.pdf")

# Fig 2: variance
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for run, m in zip(res["runs"], "os^"):
    rows = run["rows"]
    ax.plot([x["t"] for x in rows], [x["var_emp"] for x in rows], m, ms=2.5, mfc="none", label=r"$N=10^{%d}$" % round(np.log10(run["N"])))
tt = np.arange(1, 81); ax.plot(tt, [sigma2(r, t) for t in tt], "k-", lw=1, label=r"$\sigma_t^2$ (exact)")
ax.set_xlabel("$t$"); ax.set_ylabel(r"$N\,\mathrm{Var}(\delta_t)$"); ax.legend(frameon=False, fontsize=7)
fig.tight_layout(); fig.savefig("../figs/fig2_variance.pdf")

# Fig 3: collapse of D_N(t) vs t - t_N, two values of mu
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.5), sharey=True)
extra = {}
for ax, mu_ in zip(axs, [0.1, 0.25]):
    r_ = 1-2*mu_; s_ = sqrt((1+r_*r_)/(1-r_*r_))
    if mu_ == 0.1:
        runs = [(run["N"], run["tN"], [(x["t"], x["ks"]) for x in run["rows"]]) for run in res["runs"]]
    else:
        runs = []
        for N, M in [(10**4, 4000), (10**5, 2000), (10**6, 400)]:
            tN = log(N)/(2*log(1/r_)); tmax = int(tN)+14
            D = sample_deltas(N, mu_, tmax, M, rng)
            runs.append((N, tN, [(t, ks_sym(np.rint(N*D[:, t]).astype(np.int64))) for t in range(1, tmax+1)]))
        extra = [(N, tN, pts) for N, tN, pts in runs]
    for (N, tN, pts), m in zip(runs, "os^"):
        ax.plot([t-tN for t, _ in pts], [k for _, k in pts], m, ms=3, mfc="none", label=r"$N=10^{%d}$" % round(np.log10(N)))
    s = np.linspace(-12, 14, 400)
    ax.plot(s, [2*Phi(r_**x/s_)-1 for x in s], "k-", lw=1, label=r"$2\Phi(r^{s}/\sigma_\infty)-1$")
    ax.set_xlim(-12, 14); ax.set_xlabel(r"$s=t-t_N$"); ax.set_title(r"$\mu=%.2f,\ r=%.1f$" % (mu_, r_))
axs[0].set_ylabel(r"$\widehat D_N(t)$"); axs[0].legend(frameon=False, fontsize=7)
fig.tight_layout(); fig.savefig("../figs/fig3_cutoff.pdf")
json.dump([(N, tN, pts) for N, tN, pts in extra], open("../figs/mu025.json", "w"))
print("done")
