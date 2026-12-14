# Q5 toy results (2026-11-23)

Expectations were written first: `PRESTATED_EXPECTATIONS.md`. Code: `q5_growth.py` (model and measures), `run_grid.py` (90 runs),
`q5_extra.py` (LOC protocol, 24 runs, plus a 2D-lattice densification test, added after the first grid), `analyse.py`, `aggregate.py`.
Raw: `grid_results.json`, `loc_results.json`, `lattice_results.json`, `calib.json`. Tables: `summary_table.txt`, `aggregate.txt`, `extra_log.txt`.
Compute: about 422 s (grid) + about 110 s (follow-up), single core.

Estimator calibration (tori): spectral d (window t = 10-40) gives 0.99 / 2.03 / 3.14 for d = 1 / 2 / 3. Ball growth with r ≥ 2 is biased low
on small tori (0.98 / 1.80 / 2.51).

## Main numbers (N = 500 → 16 000; m = 2 rule links per birth, r = 1 closure per step unless stated)
- UA (uniform anchor), 25 rule settings (γ ∈ {0, 0.5, 1, 2, 3} × {no repulsion, orig α=10 k=2/6, corr α=1 k=2/6}):
  mean distance ℓ = 3.75 ± 0.05 at N=1k, 4.88 ± 0.06 at N=16k, so ℓ ≈ 0.50 ln N: a small world for every setting.
  No ball-growth window exists until N ≥ 8k (N(r=2) is already > N/10). Where one exists, the fitted "d" rises with N (5.2 → 5.7).
  The rule parameters barely move the large-scale metric: ℓ@16k spans 4.74-5.00 across all 25.
- Random-recursive-tree baseline (m = r = 0): ball-growth "d" rises 2.1 → 3.3 with N. A tree is infinite-dimensional, so a finite fitted
  value proves nothing.
- Spectral estimator on UA graphs: about 4.2 (3.7-4.7 at N=16k), nearly flat in N, so it *looks* settled. But it is set by link density,
  not by the copying rule: m=1, r=0 gives 1.5; m=2, r=1 gives 3.9-4.4; m=4, r=2 gives 9.9. On a small world this window measures mixing, not dimension.
- WL (anchor by L-step walk from the previous anchor; walk-based attachment acts like preferential attachment): also a small world
  (ℓ@16k = 5.17 ± 0.71 for L=2, 4.40 ± 0.07 for L=4); hubs up to degree 670. Spectral window about 4.0 (L=2) or 5.0 (L=4): it tracks L.
- LOC (anchor = previous newborn; uniform long-range birth with probability p), 6 rule settings per p:
  - p = 0: ℓ ∝ N (12 → 437-586); ball-growth d → 1.03-1.08. A thick 1-D band for every rule setting.
  - p = 0.001: still close to 1-D up to 16k (d_ball 1.1-1.2).
  - p = 0.01: d_ball 1.5 → 1.9, still rising.
  - p = 0.1: d_ball 2.7 → 3.6, still rising; it passes about 3 near N = 8k. A transient, not a settled value.
  At fixed p, the rule settings change d_ball by ≤ 0.3. **The large-scale dimension is set by p, the non-copying part.**
- Densifying a 40×40 torus by closure only: d_spec stays 2.1-2.35 up to 2 closures per node (ℓ 20 → 8.4). By 8 closures per node the small
  torus has collapsed (ℓ ≈ 4) and the estimators drift to 3.2-3.9: finite-size saturation, not new geometry.
- Clustering tracks γ (UA: C ≈ 0.46 at γ=0, ≈ 0.55 at γ=3). Mean shared neighbours per edge is 2.6-3.6, so at link time the repulsion
  (k_max = 2 or 6) seldom binds in this sparse regime. The orig-form defect is real algebra but was barely exercised here. Edge s_max
  (14-36) grows *after* links form, because later links add triangles. **The rule caps s only at creation, not afterwards** (second defect).

## Verdict against expectations
E1 confirmed. E2 partly wrong: WL did not give finite exponents; it is a small world (walk anchoring ≈ preferential attachment).
LOC, added afterwards, shows the intended point more cleanly. E3 only weakly tested: the repulsion was rarely engaged. E4 confirmed,
with a twist: the spectral estimator looks settled at about 4 but tracks link density. E5 confirmed: nothing settles near 3 across
parameters; d is inherited from the birth geometry (p), and closure only rescales distances.
Limits: one seed for most settings (3 for four settings); N ≤ 16k; 40 BFS sources and 20 walk sources per snapshot; growth protocol is
my construction because the source text does not fully specify one.
