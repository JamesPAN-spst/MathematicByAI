# Kac ring cutoff — v5-final (frozen 2026-12-02)

- `kac_cutoff.tex` / `kac_cutoff_v5-final.pdf` — paper (Python sources also embedded in the PDF as attachments; `pdfdetach -saveall`).
- `code/` — Python 3 + NumPy + Matplotlib. Run from `code/` in order:
  1. `python3 kac_sim.py`  (seed 20261202; Figs 2-3 for mu=0.1, Table; writes ../figs/kac_results.json)
  2. `python3 figs.py`     (seed 7; Figs 1-3)
  3. `python3 parity.py`   (seed 31; Fig 4, odd N)
  4. `python3 audit2_check.py`, `python3 audit3_check.py` (exhaustive small-N checks)
- `figs/` — figures and JSON outputs.
- Build: `pdflatex kac_cutoff.tex` twice.
