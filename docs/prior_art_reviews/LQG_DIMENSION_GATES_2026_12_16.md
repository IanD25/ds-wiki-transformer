# The dimension of 2D random-surface quantum gravity at small γ: gates (2026-12-16)

**Owner request:** "Gate the next one". The source is candidate #3 of the private scoping report *Open questions for home computation* (2026-12-16), card A of its emergent-geometry notes.

This is Mode A and read-only: nothing was written to the wiki databases and nothing was simulated. One in-house comparison of published numbers against the published formulas and bounds is in §3.1.

## 1. The question, in plain words

Two-dimensional quantum gravity can be modelled as a random surface with no background space: Liouville quantum gravity (LQG), with one coupling γ between 0 and 2. Stand at a point on it and count how many points lie within distance r. The count grows like r^(d_γ), and d_γ is the surface's dimension measured from inside.

What is d_γ? It is known exactly only at γ = √(8/3), where d = 4 (Miller–Sheffield; the Brownian map). Elsewhere there is no proven formula.

Why it was raised: it is the cleanest available case of "dimension from inside" on a geometry with no background space, with a known calibration point.

## 2. Gate 1: prior art

**Searches.** Four web searches (three extended), plus arXiv API abstracts and two full texts:
- Budd & Castro 2022, §§4.1–4.3;
- Cardoso-Perelló & Contreras-Hip 2026, introduction, Theorem 1.1 and §4.

| Source | What it shows | Read |
|---|---|---|
| Ding & Gwynne 2018/2020, *CMP*, doi 10.1007/s00220-019-03487-4 (arXiv:1807.01072) | d_γ exists, is the same exponent for ball growth in random planar maps, the Liouville heat kernel and LFPP, and is continuous and strictly increasing. Proves bounds; e.g. 3.4641 ≤ d_√2 ≤ 3.63299 | abstract |
| Ding & Goswami 2019, *CPAM*, doi 10.1002/cpa.21846 (arXiv:1610.09998) | For small γ the LFPP exponent rules out Watabiki's formula: the lower bound on d_γ − 2 is of order γ^(4/3)/log(1/γ) | search summary |
| Gwynne survey (arXiv:1908.05573) | Lists finding d_γ for γ ≠ √(8/3) as Problem 1 | via scoping notes |
| **Barkley & Budd 2019**, *CQG* 36:244001 (arXiv:1908.09469) | Precision finite-size scaling from planar maps (γ ≥ 1) and a numerical LQG (LFPP) implementation. Rules out Watabiki for all simulated c < 0. "Very good agreement" with the Ding–Gwynne guess for c in [−12.5, 0), i.e. γ in [1, √(8/3)). For c < −12.5, **i.e. γ < 1**, the estimates show a **negative deviation** from Ding–Gwynne, "but the scaling is seen to be less accurate in this regime" | abstract |
| **Budd & Castro 2022/2023**, *PRD* 107:026010 (arXiv:2207.05355) | Mated-CRT maps, built from correlated 2D Brownian excursions with C₁₂ = −cos(πγ²/4), make any γ simulable. Finite-size scaling of the two-point distance distribution, n = 2¹¹ … 2¹⁹ vertices, 80,000 graphs per size, with systematic and batch errors. Table 1: d = 2.24(1), 2.35(1), 2.47(1), 2.60(2), 2.90(4), 3.13(5), 3.59(7), 4.07(14) at γ = 3/8, 1/2, 5/8, 3/4, 1, √(4/3), √2, √(8/3). Authors: "still statistically consistent" with Ding–Gwynne; small γ is "where some proposed formulas … deviate substantially" | full text §§4.1–4.3 |
| **Cardoso-Perelló & Contreras-Hip, 4 Dec 2026** (arXiv:2612.08222) | Strict improvements on the Gwynne–Pfeffer bounds for all γ ≠ √(8/3). The improvement constants τ and τ_γ are **non-explicit**, so the paper gives no numbers. Restates "no exact formula for d_γ is known" | full text, intro and §4 |
| Budd 2024 review (arXiv:2401.16248); later numerics | No newer simulation of d_γ at small γ found (two extended searches). That is a search gap, not proof of absence | title / search summary |

**Verdict: OPEN in the literature, with a numerical tension at small γ.**
- The number is unproven for γ ≠ √(8/3).
- The only proposed closed form still standing is Ding–Gwynne's guess, d = 2 + γ²/2 + γ/√6. It is fitted to bounds, not derived.
- The two numerical studies that reach γ < 1 deviate from it in **opposite directions**:
  - Barkley–Budd's LFPP estimates fall below it.
  - Budd–Castro's mated-CRT estimates sit above it.

## 3. Gate 2: worth asking

### 3.1 Triviality: no (in-house comparison)

The table compares Budd–Castro 2022's estimates with the Ding–Gwynne (DG) guess, Watabiki's formula, and the best published rigorous bounds (Ding–Gwynne 2020, Gwynne–Pfeffer 2019, Ang 2019, as collected in arXiv:2612.08222 §1, before the new non-explicit improvement).

| γ | lower bound | upper bound | DG | Watabiki | Budd–Castro | (BC − DG)/error |
|---|---|---|---|---|---|---|
| 0.375 | 2.070 | 2.601 | 2.223 | 2.136 | 2.24 ± 0.01 | +1.7 |
| 0.500 | 2.125 | 2.773 | 2.329 | 2.237 | 2.35 ± 0.01 | +2.1 |
| 0.625 | 2.195 | 2.835 | 2.450 | 2.361 | 2.47 ± 0.01 | +2.0 |
| 0.750 | 2.281 | 2.913 | 2.587 | 2.506 | 2.60 ± 0.02 | +0.6 |
| 1.000 | 2.500 | 3.120 | 2.908 | 2.851 | 2.90 ± 0.04 | −0.2 |
| 1.414 | 3.000 | 3.633 | 3.577 | 3.562 | 3.59 ± 0.07 | +0.2 |
| 1.633 | 3.333 | 4.000 | 4.000 | 4.000 | 4.07 ± 0.14 | +0.5 |

Points to take from it:
- **The rigorous bounds are far too wide to decide anything at small γ.** At γ = 3/8 the window is 2.07–2.60, about 50 times Budd–Castro's error bar.
- **The new bounds cannot be used as a numerical check,** because their improvement is non-explicit. This corrects the scoping card, which said estimates "must fall inside the 2026 bounds" as an added test.
- **Three of Budd–Castro's four small-γ points sit about 2σ above DG,** all in the same direction. They come from one method and one analysis, so they are correlated: weak evidence, not three independent hints.
- **Which way the deviation goes depends on the method used.** That is the classic finite-size-systematics signature, so the question is not settled by "consistent within errors".

### 3.2 Absence: why so little work at small γ?

Small γ is numerically hard:
- d is close to 2, so the signal (d − 2 ≈ 0.2–0.4) is small against finite-size corrections.
- The mated-CRT correlation −cos(πγ²/4) approaches −1, so the two Brownian coordinates are nearly opposite and the cell adjacencies need fine time resolution.
- Few groups do numerics here; essentially Budd's group (Radboud). Mathematicians work on bounds.

The scarcity reflects difficulty and a small field, not a known flaw in the question.

### 3.3 Obvious or erroneous

- **Obvious:** no. d_γ is a named open problem.
- **Erroneous framing in the scoping card:** one point. The new bounds give no numbers to test against (§3.1).
- **Drift tripwire:** d = 4 at γ = √(8/3) is the dimension of a random 2D surface's own distance, not an explanation of four-dimensional spacetime. Any "dimension emerges" reading must stay inside that scope.

### 3.4 The expert view

Mathematicians want the formula; physicists want precision numerics to choose between guesses. Budd–Castro explicitly flag small γ as the region where more accurate estimates matter.

### 3.5 Should it be asked in-house? Yes, re-scoped

What a laptop can add is **a second observable at larger size, with a calibration**, not a new method:

1. **Calibrate** at γ = √(8/3) (d = 4, proven) and γ = √2 (Barkley–Budd's precision value).
2. **Use whole-plane mated-CRT maps** (unconditioned correlated Brownian motion), not the sphere excursions. They avoid Budd–Castro's cone-excursion sampler, and ball-volume growth around a root, |B_r| ∝ r^(d_γ), is the statement proved for mated-CRT maps (Ding & Gwynne 2018). That makes this an independent observable and an independent geometry from Budd–Castro's two-point function on the sphere.
3. **Measure** at γ ∈ {1/4, 3/8, 1/2, 5/8, 3/4}, up to 10⁷–10⁸ vertices: one to two orders of magnitude beyond Budd–Castro's 5 × 10⁵. Compiled breadth-first search on the M4; weeks of effort, days of compute (my estimate; no benchmark yet).
4. **Decide** using a criterion frozen in advance (§4).

**Limits.** Ball-growth estimates have their own notorious corrections. The likeliest outcome (Speculative, recorded before any run) is "consistent with Ding–Gwynne within about ±0.01", which narrows the tension but does not settle the formula. A result can inform the question; only a proof can close it.

## 4. Verdict

**PROCEED (RE-SCOPED)**: an independent, calibrated, larger-size measurement of d_γ at γ ≤ 3/4 via ball growth on whole-plane mated-CRT maps. It tests whether Budd–Castro's upward deviation from Ding–Gwynne persists, shrinks or reverses.

**Before any code,** a pre-registration is to be frozen, as for the Peach test. It should fix:
- the construction and its time resolution;
- the sizes, and the fit ansatz (with a leading correction, as in Budd–Castro eq. 45);
- the calibration pass criteria at √(8/3) and √2;
- the decision rule: e.g. "deviation from DG of at least 3 combined σ at two or more γ values, with calibration passed";
- predictions.

**Labels.** All of this is Speculative until run. No wiki entry is affected yet. A STAT7 note or a new reference entry for d_γ would come only after a result and the owner's say.


## 5. Dated note, 2026-12-16 (same day): parked after the power check

The in-house project was designed and pre-registered in draft ([`LQG_DIMENSION_TEST_2026_12_16.md`](../experiments/LQG_DIMENSION_TEST_2026_12_16.md)), but never frozen.
- The whole-plane design in §4 failed its first timing pilot (the boundary lies within a few steps of typical points), and was replaced by a closed "bridge-cycle" surface.
- The pre-freeze power check at a practice γ gave σ_total = 0.062, against a pre-set limit of 0.03 and the 0.012 a verdict needs. The finite-size systematic dominates.
- **Parked: not decidable in-house with this observable and compute** (`undecidable-with-obtainable-data`). The literature question stays open. No wiki entries or labels changed.
