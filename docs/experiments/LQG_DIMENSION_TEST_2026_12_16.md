# The dimension of 2D random-surface quantum gravity at small γ: an independent, calibrated replication at larger sizes (2026-12-16)

> **STATUS: PARKED 2026-12-16, NEVER FROZEN.** The §5 power check failed its pre-set go/no-go rule (σ_total = 0.062 against the 0.03 limit), so the full test was not run. No test or calibration γ was ever run. The draft is kept as a record. Earlier status: draft v2, not frozen.

**Mode B, pre-registered.** Owner requests: "Draft it", then "Yes, redesign" (2026-12-16). This follows the gate verdict PROCEED (RE-SCOPED) in [`LQG_DIMENSION_GATES_2026_12_16.md`](../prior_art_reviews/LQG_DIMENSION_GATES_2026_12_16.md).

**No label depends on this test.** The wiki has no entry for d_γ. Any wiki note after the result goes to the owner first.

## 0. Change log before the freeze

- **v1 (ball growth on whole-plane windows) withdrawn after the timing pilot.** Every window's boundary passes within a few steps of typical points. At n = 2¹⁸ the nearest boundary cell was 20 (γ = 0.1) and 5 (γ = 1.8) steps from the root, against a median distance of about 200–250. So v1's exact-radius rule left almost no range.
  - Details: [`data/reports/lqg_dimension_2026_12/PILOT_NOTES_2026_12_16.md`](../../data/reports/lqg_dimension_2026_12/PILOT_NOTES_2026_12_16.md).
  - Only the pilot values γ = 0.1 and 1.8 were used.
- **v2 (this document)** uses a closed surface with no boundary.
  - Consequence: on a closed surface, ball volume per cell is the distance distribution. The observable is therefore the same kind as Budd & Castro's.
  - What is independent: the construction (a Brownian bridge on a cycle, not their cone excursion), the code, and sizes 8–32 times larger.

- **v2.1: the primary estimator was changed after an end-to-end practice run** (γ = 0.1 and 1.8, sizes 2¹²–2¹⁸, `pilot_e2e/`).
  - **Problem.** The Budd–Castro curve collapse with a free shift was unstable on our data. The fitted shift drifted with size (from −4 to −15 at γ = 0.1, and from +4 to +25 at γ = 1.8), dragging the scale factors with it. The four-parameter fit then hit its bounds in most batches.
  - **The raw distance scales were well behaved.** The local exponent from mean-distance ratios was 2.0–2.2 at γ = 0.1 and 3.7–4.3 at γ = 1.8.
  - **Change.** The primary estimator is now finite-size scaling of the mean distance (§2.3); the collapse is kept as a descriptive secondary.
  - **Practice-run precision** was σ_total ≈ 0.21 (γ = 0.1) and 0.34 (γ = 1.8), dominated by the choice of finite-size correction. The test needs about 0.012, so §5 adds a power check before the full run.

## 1. The question

**Plain words.** In Liouville quantum gravity (LQG), a model of 2D quantum gravity, space is a random surface with no background, controlled by one coupling γ in (0, 2). From a typical point, the number of points within distance r grows like r^(d_γ). The exponent d_γ is the surface's dimension measured from inside.
- It is proven only at γ = √(8/3), where d = 4.
- The leading guess elsewhere is Ding–Gwynne's d_DG = 2 + γ²/2 + γ/√6. It is fitted to rigorous bounds, not derived.
- Below γ = 1 the two simulation studies miss the guess in opposite directions:
  - Barkley & Budd 2019 (arXiv:1908.09469) are below it. They suspect their own lattice method there (§4.3).
  - Budd & Castro 2022 (arXiv:2207.05355) are about 2σ above it at γ = 3/8, 1/2, 5/8.

**What this test asks.** Rebuilt independently and run at sizes 8–32 times beyond Budd & Castro's largest, after calibration against known values, do the small-γ dimensions agree with d_DG, or do they reproducibly depart from it?

**What it cannot do.** Settle the formula; only a proof can. It is a replication at scale, not a new kind of measurement.

## 2. Protocol

### 2.1 The object: a closed "bridge-cycle" mated-CRT map

**Construction.**
- **Cells and the bridge.** Take n unit cells on a cycle, and a two-sided correlated 2D Brownian *bridge* (L, R) of duration n, returning to its start. It has equal variances and correlation ρ = −cos(πγ²/4) (Gwynne, Miller & Sheffield, arXiv:1705.11161, eq. 1.1; checked).
- **Edges.** For each coordinate, cells i and j are joined if one of the two arcs of the cycle between them has every cell minimum at or above the larger of the two cells' minima. This is GMS eq. 1.2, read cyclically. The graph is the union for L and R. Cyclic neighbours are always joined.
- **Cell minima.** Each cell has m = 32 substeps. On each substep, each coordinate's minimum is drawn exactly from the Brownian-bridge minimum law given its endpoints; the bridge's linear correction is applied to the endpoints exactly, in two passes over the same random stream.
  - The only approximation: within one substep, L and R are drawn independently given the endpoints. Check C4 tests it.

**Status of the construction: an assumption under test.** The graph has no boundary, and its local structure is that of correlated Brownian increments, as in the whole-plane map. That it lies in the γ-LQG universality class is **unproven (Speculative)**. Calibration checks C1–C3 are the test of that assumption; if they fail, nothing else is read.

**Code.** [`scripts/lqg_dimension_2026_12/lqg_dim.py`](../../scripts/lqg_dimension_2026_12/lqg_dim.py) (`cell_minima_bridge`, `cyclic_edges`, `build_closed`, `full_ball_profile`). Correctness checks are in `test_lqg_dim.py`: cyclic visibility against brute force, and the cell-minimum law against the reflection principle. The implementation may be sped up before the freeze; the frozen code is what runs.

### 2.2 The observable: the distance distribution from typical roots

**Sampling.** Each surface (window) has 8 roots, spaced evenly around the cycle. Cells are typical LQG points. From each root, a full breadth-first search gives the distance to every cell.

**Primary curve.** For each size n, F_n(r) is the fraction of cells within distance r, averaged over all roots and windows. This is the cumulative form of Budd & Castro's two-point function.

*(The runner also stores the typical-volume curve, the mean of ln(fraction within r). It is not analysed; it is kept for possible later use.)*

### 2.3 Estimating d: finite-size scaling of the distance scale (v2.1)

**Distance scale.** For each size n, m(n) is the mean distance from a typical root to a uniform cell. It equals the sum over r of 1 − F_n(r).

**Fit.** ln m(n) = c + ln(n)/d + ln(1 + B·n^(−δ)), by least squares over sizes n ≥ 2¹⁴.
- **Primary:** δ = 0.5.

**Errors.**
- **Systematic:** half the range of d over the primary and these variants:
  - δ = 0.25;
  - δ = 1.0;
  - no correction term;
  - smallest size 2¹⁶;
  - smallest size 2¹⁸;
  - the median distance instead of the mean.
- **Statistical:** batching. Windows at each size are split into 8 independent batches, the primary fit is rerun per batch, and the error is the standard error across batches.
- **σ_total** = √(σ_stat² + σ_syst²).

**Secondary, descriptive only:**
- the Budd–Castro collapse of the whole curve F_n (their eqs. 44–45, applied to the cumulative curve, with the shift averaged over sizes);
- the local exponent from the two largest sizes four times apart.

**Code:** [`analysis.py`](../../scripts/lqg_dimension_2026_12/analysis.py).

### 2.4 Values of γ, sizes and compute

| Role | γ | Reference value |
|---|---|---|
| Calibration | 1 | 2.9074 ± 0.0009 (Barkley & Budd 2019, Table 5) |
| Calibration | √2 | 3.5791 ± 0.0033 (same) |
| Calibration | √(8/3) | 4 (exact) |
| Test | 1/4, 3/8, 1/2, 5/8, 3/4 | d_DG = 2.1333, 2.2234, 2.3291, 2.4505, 2.5874 |

**Budget rule** (applied from the second timing pilot, which uses γ = 0.1 and 1.8 only):
- n_max is the largest of {2²², 2²³, 2²⁴} for which every value of γ gets at least 32 windows at n_max, within 72 hours on the M4 (24 GB, 10 cores).
- W_n = min(4096, W_max · n_max/n) windows at each smaller size, so every size costs about the same.
- **If n_max = 2²² is not affordable, the test is not run.** Below that, it is too close to Budd & Castro's 2¹⁹ to add anything.

**Values set by the rule, from the second timing pilot** ([`pilot2_timing.json`](../../data/reports/lqg_dimension_2026_12/pilot2_timing.json); γ = 0.1 and 1.8 only):
- **Measured throughput:** about 1,250 windows per hour at 2²⁰ (8 workers), 320 at 2²² (8 workers), and 75 at 2²⁴ (5 workers, limited by memory). Median eccentricity at 2²⁴ was 2,130 steps (γ = 0.1) and 264 (γ = 1.8).
- **n_max = 2²⁴.** This is the largest option and 32 times Budd & Castro's largest size.
- **W_max = 48**, so W_n = min(4096, 48 · 2²⁴/n), with 11 sizes from 2¹⁴ to 2²⁴.
- **Estimated cost:** about 41 hours for the eight values of γ plus about 5 hours for C4, leaving roughly 25 hours of the 72 for overheads.
- **Workers:** 5 at 2²⁴, 8 below.

**Running.** [`runner.py`](../../scripts/lqg_dimension_2026_12/runner.py), with a fixed seed per (γ, size, m, window). No downloads.

## 3. Decision rules and predictions

### 3.1 Calibration (must pass before any test γ is read)

- **C1:** at γ = 1, |d̂ − 2.9074| ≤ max(2σ_total, 0.015).
- **C2:** at γ = √2, |d̂ − 3.5791| ≤ max(2σ_total, 0.03).
- **C3:** at γ = √(8/3), |d̂ − 4| ≤ max(2σ_total, 0.10).
- **C4, resolution:** at γ = 1/4 (ρ = −0.9988, the most demanding case) and γ = 1, using sizes 2¹⁴–2²⁰ only, d̂ with m = 32 and with m = 128 agree within 1.5 combined σ. Both sides use a quarter of the main run's W_n at each size: the m = 32 side uses the first quarter of the main-run windows, and the m = 128 side has its own seeds. If C4 fails, the whole run uses m = 128, with n_max reset by the same budget rule. If that makes n_max < 2²², the test is not run.

**If C1, C2 or C3 fails,** the verdict is **NOT CALIBRATED**: the construction is not shown to be in the LQG class (or the analysis is biased). Test-γ numbers are reported descriptively, with no verdict.

### 3.2 Primary verdict (test γ)

For each test γ, z_γ = (d̂_γ − d_DG(γ)) / σ_total.

- **DEVIATES:** |z| ≥ 3 at two or more test values of γ, with the same sign.
- **CONSISTENT:** |z| < 2 at every test γ, and σ_total ≤ 0.012 at every γ ≤ 5/8.
- **INCONCLUSIVE:** anything else.

**Secondary, descriptive only:**
- the difference from Budd & Castro 2022's Table 1 at each shared γ;
- the Budd–Castro collapse and the top-size local exponent (§2.3);
- the local power p in d − 2 ∝ γ^p across 1/4 … 3/4.

### 3.3 What each outcome would mean

| Outcome | Meaning |
|---|---|
| CONSISTENT | An independent construction at larger sizes agrees with the guess where the published studies split. Budd & Castro's small-γ excess was then likely finite-size. The formula is still unproven |
| DEVIATES | A calibrated, independent replication departs from the guess. It needs a prior-art check (has it already been reported?) and, with the owner's OK, could be shared with the experts. A number, not a theorem |
| INCONCLUSIVE / NOT CALIBRATED | Not precise enough at reachable sizes, or the bridge-cycle surface is not in the LQG class. Both are worth recording |

### 3.4 Predictions (recorded before any run)

**Claude** (Speculative):
- C1–C3 pass: 55% (lower than v1's 70%, because the bridge-cycle construction is untested).
- If calibrated: CONSISTENT 45%, INCONCLUSIVE 40%, DEVIATES 15%.
- If DEVIATES, the deviation is upward, as in Budd & Castro: 60%.

**Owner** (optional, in plain words: above, below or on the guess at small γ?): ______

## 4. Results

*(None. The test was parked at the §5 power check before any freeze; see §5 item 5.)*

## 5. Pre-freeze checklist

1. ~~Check the construction against the sources~~: done. The adjacency rule, the correlation and the boundary notion match GMS eqs. 1.1–1.3, and Ding & Gwynne's Theorem 1.6 states almost-sure ball growth from the root.
2. ~~First timing pilot~~: done; it found the v1 problem (§0).
3. ~~Second timing pilot~~: done. The code now runs windows in parallel; all six correctness checks pass, including cyclic visibility and the bridge-minimum law. n_max = 2²⁴ and W_max = 48 are filled in by the §2.4 rule.
4. ~~Finish the code~~: done. The run mode and analysis were tested end to end on γ = 0.1 and 1.8; the estimator was changed to v2.1 (§0).
5. ~~Power check, run before the freeze~~: **done 2026-12-16; NO-GO.** See the result below.

   Original text: γ = 0.1 only (a practice value), at the planned window counts, with sizes 2¹⁴–2²² (about 5 hours). **Go/no-go rule, fixed now:** if σ_total at γ = 0.1 with sizes up to 2²² is above 0.03, the full test is not run and the question is parked. Reaching about 0.012 by 2²⁴ would then be implausible.
   **Result (γ = 0.1, a practice value; sizes 2¹⁴–2²², 4,096 down to 192 windows; about 3.4 hours of computing):**

   | Quantity | Value |
   |---|---|
   | d (primary, mean-distance scaling) | 2.073 |
   | statistical error (8 batches) | 0.026 |
   | systematic error (spread over estimator variants) | 0.057 |
   | **σ_total** | **0.062** |
   | variants (δ = 0.5 / 0.25 / 1.0 / none / n_min 2¹⁶ / n_min 2¹⁸ / median) | 2.073, 2.033, 2.111, 2.112, 2.088, 1.999, 2.101 |
   | local exponent over the top 4× in size | 2.078 |
   | Budd–Castro-style collapse (secondary) | 2.68 (unstable, as in the practice run) |
   | Ding–Gwynne guess at γ = 0.1 | 2.046 |

   σ_total is about twice the 0.03 limit, and five times the 0.012 the verdict needs. The systematic part dominates: the answer depends on how the finite-size correction is modelled, and going four times larger (to 2²⁴) would not plausibly halve it. Even the statistical part alone (0.026) is twice 0.012. **By the rule fixed in advance, the full test is not run and the question is parked.**

   The point estimate agrees with the Ding–Gwynne guess (0.4σ), but γ = 0.1 is a practice value outside the test set, and this is not a result about d_γ.

   **Why it failed:** with this observable, the corrections to scaling at sizes reachable on one Mac are as large as the effect being tested (about 0.02–0.05 in d). Budd & Castro reached ±0.01 with 80,000 graphs per size and a collapse fit; our steadier mean-distance estimator trades their fitting instability for a larger model-dependence. A future attempt would need either a far larger compute budget or an observable with weaker finite-size corrections. Neither is in reach here.

6. **Owner** reviews, and adds a prediction if wanted. *(Not reached.)*
7. **Commit and tag** `lqg-dim-prereg-frozen`. *(Not reached; no freeze tag was made.)*

## 6. Drift guardrails

- d = 4 at γ = √(8/3) is the dimension of a random 2D surface measured along its own distances. It does not explain four-dimensional spacetime.
- A DEVIATES outcome is a numerical disagreement with a guess, not a discovery.
