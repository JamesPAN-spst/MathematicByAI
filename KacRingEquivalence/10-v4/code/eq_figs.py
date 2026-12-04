"""Figures for the equivalence paper. Reads ../figs/eq_results.json (run eq_numerics.py first)."""
import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = json.load(open("../figs/eq_results.json"))
plt.rcParams.update({"font.size": 9, "figure.dpi": 150})
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))

# Fig 1: non-rigid fraction (all-white classes)
A = R["A_white_classes"]
fig, ax = plt.subplots(figsize=(4.2, 2.8))
Ns = [a["N"] for a in A]; fr = [a["nonrigid_fraction"] for a in A]
ax.plot(Ns, fr, color="0.6", lw=0.8, zorder=1)
for n, f in zip(Ns, fr):
    ax.scatter(n, f, marker="o" if isprime(n) else "s", color="C0" if isprime(n) else "C3", s=18, zorder=2)
ax.scatter([], [], marker="o", color="C0", label="$N$ prime"); ax.scatter([], [], marker="s", color="C3", label="$N$ composite")
ax.set_xlabel("$N$"); ax.set_ylabel("fraction of non-rigid rings"); ax.legend(frameon=False); ax.set_xticks(range(3, 21, 2))
fig.tight_layout(); fig.savefig("../figs/fig1_nonrigid.pdf")

# Fig 2: hierarchy for N=10
B = {b["N"]: b for b in R["B_hierarchy"]}[10]
T = np.arange(1, 10)
fig, ax = plt.subplots(figsize=(4.2, 2.8))
ax.plot(T, B["I"], "o-", label="independent colours / single black ball", color="C0")
ax.plot(T, [x[0] for x in B["shells"]["5"]], "s--", label="equilibrium shell $w=5$", color="C1", ms=4)
ax.axhline(B["rot_orbits"], color="0.3", ls=":", lw=1); ax.text(6.2, B["rot_orbits"] - 7, "rotation orbits", fontsize=8, color="0.3")
ax.axhline(B["white_classes"], color="C2", ls="-.", lw=1); ax.text(1.0, B["white_classes"] + 3, "all-white classes (full period)", fontsize=8, color="C2")
ax.set_xlabel("window $T$"); ax.set_ylabel("number of classes ($N=10$)"); ax.legend(frameon=False, loc="lower right", fontsize=7)
fig.tight_layout(); fig.savefig("../figs/fig2_hierarchy.pdf")

# Fig 3: phase diagram of the optimal order
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.5), sharey=True)
for ax, Tk in zip(axs, ("2", "3", "4")):
    d = R["C_phase"][Tk]; Nmax = 16
    G = np.full((Nmax + 1, Nmax // 2 + 1), np.nan)
    for N in range(2, Nmax + 1):
        if N <= int(Tk): continue  # not computed (T < N only): left blank
        for m in range(1, N // 2 + 1):
            G[N, m] = 0
        for m in d.get(str(N), []): G[N, m] = 1
    ax.imshow(G[3:, 1:], origin="lower", cmap="Blues", vmin=-0.3, vmax=1.2, aspect="auto",
              extent=(0.5, Nmax // 2 + 0.5, 2.5, Nmax + 0.5))
    ax.set_title(f"$T={Tk}$, $r_T={2*((int(Tk)+1)//2)}$"); ax.set_xlabel("markers $m$")
axs[0].set_ylabel("$N$")
fig.tight_layout(); fig.savefig("../figs/fig3_phase.pdf")

# Fig 4: block-parity magnetisation
Gd = R["G_block_parity"]; r = Gd["r"]
fig, ax = plt.subplots(figsize=(4.2, 2.8))
t = np.arange(41)
for b, c in zip(("1", "2", "3", "4"), ("C0", "C1", "C2", "C3")):
    y = np.array(Gd["sim"][b]); k = y > 5e-3; ax.plot(t[k], y[k], "o", ms=2.5, color=c, label=f"$b={b}$")
    ax.plot(t, [r ** k for k in Gd["nb"][b]], "-", lw=0.8, color=c)
ax.set_yscale("log"); ax.set_ylim(5e-3, 1.2); ax.set_xlabel("$t$"); ax.set_ylabel("block-parity magnetisation")
ax.legend(frameon=False, ncol=2, fontsize=8)
fig.tight_layout(); fig.savefig("../figs/fig4_blockparity.pdf")
print("figs ok")
