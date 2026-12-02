# Kac ring cutoff — v5-final — historical snapshot before the KS fix

> **Not the final version.** This directory is the v5-final snapshot *before* the KS floating-point fix (step 12).
> Its code is kept unchanged for the record: `code/kac_sim.py:42`, `code/figs.py` and `code/parity.py` still compute the empirical KS distance on floating-point `delta_t`.
> The frozen final version, with KS computed on the integer lattice `N*delta_t`, is in [`../13-v5-final-frozen/`](../13-v5-final-frozen/).


- `kac_cutoff.tex` / `kac_cutoff_v5-final.pdf` — paper (Python sources also embedded in the PDF as attachments; `pdfdetach -saveall`).
- `code/` — Python 3 + NumPy + Matplotlib. Run from `code/` in order:
  1. `python3 kac_sim.py`  (seed 20261202; Figs 2-3 for mu=0.1, Table; writes ../figs/kac_results.json)
  2. `python3 figs.py`     (seed 7; Figs 1-3)
  3. `python3 parity.py`   (seed 31; Fig 4, odd N)
  4. `python3 audit2_check.py`, `python3 audit3_check.py` (exhaustive small-N checks)
- `figs/` — figures and JSON outputs.
- Build: `pdflatex kac_cutoff.tex` twice.
