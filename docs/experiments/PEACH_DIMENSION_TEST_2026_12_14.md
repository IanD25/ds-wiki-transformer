# Peach dimension test: does a validated diffusion dimension see the "+1"? (2026-12-14)

**Mode B, pre-registered.** §1–§3 are written before any test object is run. Results go in §4 only after the protocol is committed. Owner request: "Run the Peach test" (2026-12-14), following the recommendation in [`PEACH_2022_READING_NOTE_2026_12_14.md`](../prior_art_reviews/PEACH_2022_READING_NOTE_2026_12_14.md), item 3.

**No label depends on this test.** P5 is Speculative, P6 and P7 are Falsified, Ax2 is bannered, and the RGG "+1" is FOLDed (`known-estimator-artefact`, [gate report](../prior_art_reviews/RGG_PLUS_ONE_GATES_2026_12_14.md)). Whatever happens, any proposed label change goes to the owner.

## 1. The question

**Plain words:** the owner's D_eff intuition is "dimension = distinguishable directions at a given scale". The Phase 1 instrument for it, the gap position of an uncentred finite-difference matrix ([[g:fisher_information_gap_position]]), reads **d + 1** on periodic random geometric graphs (RGGs) and a **participation ratio of 1.61** on the kagome lattice (an ordinary 2D lattice). Peach, Arnaudon & Barahona 2022 give a published, validated measure of the same intuition, built from diffusion. **Does that measure read d on RGGs and 2 on kagome?**
- If yes, both anomalies belong to the Phase 1 construction, not to the graphs.
- If no, the graphs themselves carry something a diffusion dimension sees, and the RGG item reopens (prior-art gate first).

## 2. Protocol

**Measure.** Peach et al. 2022, Eqs. 4–7 and Methods, with the conventions of the authors' code (DynGDim, `dyngdim/dyngdim.py`, read and not run):
- L = K⁻¹(K − A); time τ in units of 1/λ₂;
- p(τ) = e^{−τL/λ₂} m with m = δ_i k̄/k_i;
- σ = 0.5/λ₂;
- d_ij = −2 ln p̂ / (1 + ln τ̂ + ln 4πσ);
- unreachable if p̂ < 1/N + 10⁻⁸;
- D_i(τ) = mean of d_ij over j with τ̂_ij < τ;
- 𝔇(τ) = mean of D_i over sources.

**The statistic** is max_τ 𝔇(τ), the paper's approximation to the Euclidean dimension. Implementation: [`scripts/peach_dimension_2026_12_14.py`](../../scripts/peach_dimension_2026_12_14.py). It uses exact spectral evaluation (dense `eigh`) instead of `expm_multiply`, and τ ∈ [10⁻⁶, 10] at 100 points per decade. Graph builders are imported unchanged from the DFIG reduction test.

**Calibration pilot (tori only, run before this document; not a test object).** One source per torus (vertex-transitive):

| torus | N | max 𝔇 |
|---|---|---|
| 1D ring, L = 500 | 500 | 0.999 |
| 2D, L = 31 / 51 / 71 | 961 / 2601 / 5041 | 1.769 / 1.803 / 1.820 |
| 3D, L = 11 / 17 | 1331 / 4913 | 2.306 / 2.416 |
| 4D, L = 6 / 8 | 1296 / 4096 | 2.625 / 2.794 |

No early peaks were missed. The measure reads **low at these sizes and rises with N**, as the paper's Fig. 1f shows. The levels are well separated. So the test compares each graph with **tori of dimension d and d + 1 of matched size**, not with the integer d.

**Objects** (pre-registered, built as in the DFIG reduction test, R.1 and K.2):
- **RGG (decisive):** periodic RGGs, d = 2 (N = 5000, r = 0.03) and d = 3 (N = 5000, r = 0.09); largest connected component; seeds 0, 1, 2; 50 random sources per graph (source seed 10000 + seed). R_d = mean over seeds of max_τ 𝔇.
- **Kagome (decisive):** the kagome torus with M = 80 (N = 4800); 10 random sources; compared with the square torus and the triangular torus at matched N (L = round √N).
- **Sierpiński gasket (descriptive only):** levels 5, 6 and 7 (N = 366, 1095, 3282); 30 random sources.

## 3. Decision rules and predictions

**RGG, for each d.**
- Calibrate with tori of dimension d and d + 1 under **two matchings**:
  - (a) **matched N:** L = round(N^{1/d′});
  - (b) **matched hop diameter:** L whose torus diameter d′·⌊L/2⌋ is closest to the RGG's mean hop diameter (ties go to the smaller L; tori capped at N ≤ 10,000).
- Under each matching, the reading is **"d"** if R_d < (T_d + T_{d+1})/2, and **"d + 1"** otherwise.
- **Verdict:** "d" or "d + 1" if both matchings agree; **INCONCLUSIVE** if they disagree; **UNCALIBRATED** if, under either matching, T_{d+1} − T_d < 0.15.

**Why two matchings.** An RGG with mean degree ≈ 14 is much shorter in hops than a torus with the same number of nodes. In the pilot, smaller tori read lower. So matching on N alone could bias the reading towards "d", the outcome I expect. Requiring agreement with the diameter matching guards against that bias.

**Kagome.**
- **PASS** (no 60° artefact) if |K − S| ≤ 0.10, where S is the square torus at matched N; otherwise **FAIL**.
- The triangular torus is reported alongside.
- 0.10 is about one sixth of the pilot's 2D–3D gap.

**Gasket.**
- Descriptive. Reported raw, and scaled by 2/T₂(N) (the 2D torus's bias at matched N).
- No verdict, because the downward size bias cannot be separated from the quantity of interest at these sizes.

**Predictions (Claude, written before running):**
1. **RGG d = 2 → "d"; RGG d = 3 → "d".** Probability ≈ 0.8 each.
   - Reason: graph Laplacians on random geometric graphs converge to the continuum Laplacian (the standard result behind Laplacian eigenmaps; Belkin & Niyogi; Hein, Audibert & von Luxburg). So diffusion on an RGG is approximately d-dimensional diffusion, and a diffusion dimension should not see an extra direction.
   - The likeliest way this fails is INCONCLUSIVE from the two matchings disagreeing, not "d + 1".
2. **Kagome → PASS.** Probability ≈ 0.85. Diffusion on the kagome lattice is ordinary 2D diffusion at large scales; the 60° geometry enters only at the scale of a single cell.
3. **Gasket (descriptive):** asymptotically, a heat-kernel-peak dimension reads the **spectral dimension** d_s = 2 ln 3 / ln 5 ≈ 1.365, not the Hausdorff dimension d_H = ln 3 / ln 2 ≈ 1.585. The reason: the peak height scales as t̂^{−d_s/2}. I expect the raw values below 1.585, and the scaled values nearer 1.365 than 1.585, with low confidence, since the size bias is uncontrolled.
   - If so, this matters for the intuition. "Directions at a scale" measured by diffusion is the spectral dimension, which on fractals differs from the geometric (Hausdorff) dimension. The Phase 1 claim P6 targeted d_H.

**What each outcome would mean:**
- **"d" on both RGGs and kagome PASS:** both Phase 1 anomalies are properties of the gap-position construction. This closes the RGG open item as construction-specific (no label change).
- **"d + 1" on an RGG:** the +1 is a property of the graph as a diffusive space. This is surprising; it reopens the item, prior-art gate first.
- **Kagome FAIL:** the diffusion measure also sees local geometry at these sizes. This is a caution on using it as a dimension at N ≈ 5000.

## 4. Results (added after running; §1–§3 unchanged from commit `9bb8d6c`, tag `peach-dim-prereg-frozen`)

**Run:** `python3 scripts/peach_dimension_2026_12_14.py test`. Outputs in `data/reports/peach_dimension_2026_12/` (`test_results.json`, `test_log.txt`). No early peaks were missed in any object.

### 4.1 Pre-registered verdicts

| Object | Statistic | Calibration, matched N | Calibration, matched hop diameter | Verdict | Prediction |
|---|---|---|---|---|---|
| **RGG d = 2** (N = 5000, diameter ≈ 31) | R = 2.067 (seeds 2.029, 2.119, 2.052) | T₂(71²) = 1.820, T₃(17³) = 2.416; midpoint 2.118 → **d** | T₂(30²) = 1.766, T₃(20³) = 2.449; midpoint 2.107 → **d** | **d** | Correct |
| **RGG d = 3** (N = 5000, diameter 13) | R = 2.476 (seeds 2.476, 2.476, 2.476) | T₃(17³) = 2.416, T₄(8⁴) = 2.794; midpoint 2.605 → **d** | T₃(8³) = 2.197, T₄(6⁴) = 2.625; midpoint 2.411 → **d + 1** | **INCONCLUSIVE** | Wrong as stated, in the failure mode named as likeliest |
| **Kagome** (N = 4800) | K = 1.788 | square torus 69²: S = 1.819; triangular 69²: 1.854 | — | **PASS** (\|K − S\| = 0.030 ≤ 0.10) | Correct |

**Gasket (descriptive):**

| Level | N | max 𝔇 (raw) | scaled by 2/T₂(N) |
|---|---|---|---|
| 5 | 366 | 1.318 | 1.532 |
| 6 | 1095 | 1.342 | 1.514 |
| 7 | 3282 | 1.346 | 1.489 |

Reference values: spectral dimension d_s = 1.365, Hausdorff dimension d_H = 1.585.
- **First half of prediction 3 correct:** the raw values are below d_H.
- **Second half wrong:** the scaled values are nearer d_H than d_s at every level (level 7: 0.096 from d_H, 0.124 from d_s), though they fall with size.
- The raw values sit within 0.02–0.05 of d_s and rise slowly. Given the uncontrolled size bias, no conclusion is drawn.

### 4.2 Deviation found after running (reported, verdicts unchanged)

**What differed.** In the authors' code, `compute_global_dimension` takes a plain mean over sources. So 𝔇(τ) is undefined until **every** source has a peaked node. The frozen script used `nanmean`, which averages only over the sources that have a value. The pre-registered "conventions copied from DynGDim" claim was therefore inaccurate on this point.

**Recomputed with the strict convention** (`scripts/peach_dimension_strict_mean.py` → `strict_mean.json`):
- **RGG d = 2:** 1.948, 1.952, 1.962, giving **R = 1.954**. That reads **d** under both matchings, with margins of 0.15 instead of 0.04–0.05.
- **RGG d = 3, kagome and gasket:** unchanged. Their maxima lie at scales where every source is already defined.

**So the deviation only affected the 2D RGG, and in the direction against the prediction.** The loose mean was inflated by an early transient (§4.3).

### 4.3 Post-hoc diagnostics (not pre-registered; no verdict rests on them)

`scripts/peach_dimension_posthoc_curves.py` → `posthoc_curves.json`.

**2D RGG.**
- The loose maximum (2.03 for seed 0) occurs at τ ≈ 0.0036, where only 14 of 50 sources have any peaked node (median 0 nodes per source). It is a small-sample transient.
- Once every source contributes, the curve sits at **1.93–1.95 for τ from 0.03 to 1**. That is closer to 2 than the 2D torus of matched size (1.82), plausibly because a graph with mean degree ≈ 14 discretises the plane more finely (Speculative).

**3D RGG.**
- The curve has the shape of the 3D torus of matched N, slightly higher: 2.40 vs 2.25 at τ = 0.3, and 2.48 vs 2.41 at τ = 1.
- It lies well above the 3D torus of matched diameter (8³: 2.18 at τ = 1) and below both 4D tori (6⁴: 2.61; 8⁴: 2.78).
- **The two matchings disagree because they disagree about what "the same size" means.** The RGG packs 5000 nodes into 13 hops; a 3D torus with 13 hops has 512 nodes. This test cannot say which matching is the fair one. Choosing now would mean picking the rule after seeing the answer.

## 5. Reading

1. **2D: Peach's measure reads the random geometric graph as two-dimensional,** where the Phase 1 gap rank read three. In 2D the "+1" is a property of the Phase 1 construction, not of the graph. (Supported: one measure, three seeds, one size; robust to the averaging deviation.)
2. **3D: undecided.** The RGG reads like a 3D torus of the same node count, but like something between 3D and 4D against a torus of the same hop width. A follow-up would need a matching justified independently of this result, for example a size series on the RGG itself to see where max 𝔇 converges. That is the owner's call; it is not urgent.
3. **Kagome: no 60° artefact.** The diffusion dimension of the kagome lattice matches the square and triangular lattices (1.79 vs 1.82 and 1.85). The kagome PR of 1.61 that falsified P6 is specific to the Phase 1 construction.
4. **Gasket: unresolved.** The diffusion measure reads about 1.35 at these sizes, near the spectral dimension, but the size correction pre-registered here points towards d_H instead. The point for the owner's intuition stands as theory only: a heat-kernel-peak dimension converges to d_s on fractals (peak height ∝ t̂^(−d_s/2)). Whether this implementation is close to its asymptote is not settled.

**Labels:** none changed and none proposed.
- The RGG "+1" FOLD stands. Its 2D half is now shown to be specific to the Phase 1 construction; its 3D half is inconclusive under the pre-registered rule.
- P6 stays Falsified, with its kagome counter-test corroborated by an independent measure.

**Calibration of my predictions:** 2 of 3 decisive predictions correct (RGG 2D, kagome). The third failed as INCONCLUSIVE, the mode named in advance as likeliest. The descriptive gasket prediction was half wrong.
