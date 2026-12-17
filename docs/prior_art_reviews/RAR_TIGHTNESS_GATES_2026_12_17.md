# Is the tightness of the galaxy radial acceleration relation a law, or built in? Gates (2026-12-17)

**Mode A, gate pass.** Owner request: "Gate the rotation curves next", the third of five public-astronomy-data candidates offered on 2026-12-17. Not logged as a QR. No wiki entry mentions the radial acceleration relation.

## 1. The question, in plain words

In spiral galaxies, the acceleration measured from how fast gas and stars orbit (g_obs) follows the acceleration their visible matter alone would produce (g_bar) along one tight curve, the radial acceleration relation (RAR). It bends at MOND's scale a₀ ≈ 1.2 × 10⁻¹⁰ m s⁻². McGaugh, Lelli & Schombert (*PRL* 117, 201101, 2016) called it "tantamount to a natural law". **The proposed home project:** using the public SPARC set (175 galaxies, about 1 MB), ask whether the tightness is real or partly a by-product of how the relation is built (both axes divide by the same radius; mass-to-light ratios, distances and inclinations are fitted).

## 2. Gate 1: prior art

**The search** (2026-12-17): four web searches (two extended) and the arXiv API. All sources at abstract level.

**Answered, from several directions, over ten years.**

| Source | What it shows |
|---|---|
| McGaugh, Lelli & Schombert, *PRL* 117, 201101 (2016), arXiv:1609.05917 | The RAR: 2,693 points in 153 galaxies; observed scatter small and "largely dominated by observational uncertainties". |
| Li, Lelli, McGaugh & Schombert, *A&A* 615, A3 (2018), arXiv:1803.00022 | Galaxy-by-galaxy fits marginalising mass-to-light ratio, distance and inclination: residual rms 0.057 dex; letting a₀ vary by galaxy does not improve fits. |
| Rodrigues, Marra, del Popolo & Davari, *Nat. Astron.* 2, 668 (2018), arXiv:1806.06803 | The opposite reading: a single a₀ for all galaxies rejected at >10σ; disputed on priors and method (McGaugh et al. 2018; Kroupa et al.; a 2021 *A&A* "cautionary tale"), and followed up by Marra et al. 2020 (>5σ, Monte Carlo). |
| Stone & Courteau, arXiv:1908.06105 (2019) | 2,500 spirals (PROBES), Monte Carlo error model: intrinsic scatter of the stellar RAR 0.11 ± 0.02 dex, in line with ΛCDM simulations (0.06–0.08 dex predicted). |
| Desmond, *MNRAS* 526, 3342 (2023), arXiv:2303.11314 | Full joint inference with galaxy parameters free: a₀ = 1.19 ± 0.04 (stat) ± 0.09 (sys) × 10⁻¹⁰ m s⁻²; intrinsic scatter 0.034 dex, conditional on the SPARC error model. |
| Stiskalek & Desmond, *MNRAS* (2023), arXiv:2305.19978 | "Fundamentality" test with mocks: the RAR explains the other dynamical correlations in SPARC; a rival relation does not. |
| Keller & Wadsley 2017; Ludlow et al. 2017; Navarro et al. 2017 (not re-checked here) | ΛCDM simulations reproduce an RAR, so its existence alone does not pick MOND; the scatter is where the theories differ. |
| Júlio, Read, Pawlowski, Li, Vaz & Brinchmann, *A&A* 704, A330 (2025), arXiv:2510.06905 | 12 low-mass dwarfs (10⁴–10⁷·⁵ M☉) lie systematically above the RAR, with galaxy-to-galaxy scatter; the RAR does not extend there. ΛCDM simulations behave the same way. |
| Ciocan et al. (MUSE-DARK III), *A&A* 709, L16 (2026), arXiv:2604.22613 | 79 galaxies at z = 0.33–1.44: the RAR persists but a₀ rises with redshift (≈ 2.4 × 10⁻¹⁰ at z ≈ 1) with larger scatter (≈ 0.17 dex). |
| Sosna, arXiv:2608.08945 and 2608.22505 (Aug 2026, preprints) | **Identifiability audits of SPARC**: what a structural correction must beat (a 0.106 dex per-galaxy nuisance floor, a mass-only baseline, data-quality stratification); the lowest-quality tier is offset by −0.39 dex; one surviving residual–compactness signal in gas-dominated dwarfs. This is the "what is built in by the analysis" project in its most recent form. |

**Triviality check run here (gate only, seconds).** Because g = V²/R on both axes, a shared radius builds in some correlation (the classic common-denominator effect). Simulating 2,700 points with orbital and visible-matter speeds drawn independently of each other and of radius, over SPARC-like ranges, gives a correlation of only 0.34 and a scatter of 0.81 dex about the best line, against the RAR's observed ~0.13 dex (0.06 dex after fitting). The shared radius makes the axes correlate somewhat but **cannot make the relation tight**. The tightness is a statement about the mass discrepancy, (V_obs/V_bar)², depending on g_bar alone. That was McGaugh's original "mass discrepancy–acceleration" finding (2004) and is what the fundamentality tests above probe.

## 3. Gate 2: worth asking

1. **Is the "built in" question open?** No. The shared-radius effect is too weak to matter (check above), and the fitted-parameter question (mass-to-light, distance, inclination) is what Li 2018 and Desmond 2023 marginalise over; the remaining disagreement is about the error model and intrinsic scatter (0.034 to 0.11 dex), which needs better data, not a reanalysis of the same 175 galaxies.
2. **Is there an open edge?** Yes, three, all active and all beyond a home reanalysis: whether the scatter is truly near zero (error-model dependent); whether the RAR holds in the smallest dwarfs (Júlio 2025 says no) and at higher redshift (Ciocan 2026 says a₀ evolves); and what structural corrections SPARC can even identify (Sosna 2026).
3. **Value to the owner.** Good as a learning dataset and a reading cluster on "law or by-product?". A home SPARC reanalysis would reproduce published numbers.
4. **Drift risk: medium.** "A universal acceleration scale" invites numerology (a₀ ≈ cH₀/2π is a famous coincidence). Treat it as an empirical regularity whose universality is itself disputed (Rodrigues 2018; Ciocan 2026).

## 4. Verdict

**FOLD (`answered`).** The relation's tightness is not an artefact of shared radius (gate check) and has been tested against fitted galaxy parameters (Li 2018; Desmond 2023), mock-based fundamentality tests (Stiskalek & Desmond 2023) and identifiability audits (Sosna 2026). The open questions (the size of the intrinsic scatter, dwarfs, redshift evolution) need new data. DROP in-house beyond using SPARC as a learning set.

**Labels.** Verdict Supported (abstract level; the gate check is a toy null). No wiki entries are affected and no labels change.
