# G5: a Lempel–Ziv complexity early-warning indicator, gates (2026-12-15)

**Owner request:** "Start G5". Origin: `SEMANTIC_GAP_SCAN_2026_12_14.md` G5.

Mode A, read-only: nothing was written to the wiki databases. One in-house simulation (`scripts/g5_lz_triviality_2026_12_15.py`, exploratory, not pre-registered).

## 1. The question, in plain words

Does a compression-based complexity measure, Lempel–Ziv (LZ) complexity, optionally corrected against surrogates as in Mormann 2005, warn of an approaching tipping point better than the classical indicators? Specifically: in QR-006b's regimes, does it beat the best baseline by ΔAUC ≥ 0.05?

Why it was raised: QR-006b's NO ("no information indicator beats the best baseline") tested permutation entropy and sample entropy but no compression measure. Mormann 2005 found surrogate-corrected LZ among the best univariate seizure predictors.

## 2. Gate 1: prior art

**Searches.** Five web searches (extended where marked) plus the wiki's own records:
- LZ complexity as an early-warning signal (extended);
- Kolmogorov complexity / compression vs variance and autocorrelation (extended);
- LZ in seizure prediction against critical-slowing-down markers;
- permutation entropy / LZ benchmarks for ecological regime shifts;
- statistical complexity / entropy–complexity plane for tipping.

**What exists.** Each row is marked with how much of the source was read.

| Source | What it shows | Read |
|---|---|---|
| Harris et al. 2024 (arXiv:2310.14791), Supplemental Table S1 | LZ complexity scored on the same footing as 7,873 hctsa features. Supercritical Hopf normal form, additive noise. **Fixed noise:** \|ρ\| 0.958, below SD (0.977). **Variable noise:** 0.638 (rank 345 of 7,637), above AC1 (0.482) and SD (0.233), but far below distribution-shape features (RAD 0.927; 74 features above 0.8, none information-theoretic) | data file in full (QR-006b second search §7) |
| Mormann et al. 2005 | Surrogate-corrected LZ among the top univariate seizure predictors. Seizures are not CSD tipping, and parameters were chosen in-sample | full (verification pass §3.4) |
| Dakos & Soler-Toscano 2017, *Ecol. Complex.* 32:144 | Algorithmic complexity before ecological transitions. One realization, no AC1/variance comparison, no null, no ROC; the trend reverses under a different binarization | full (verification pass §3.5) |
| Aarabi & He 2017, *Clin. Neurophysiol.* | LZ as one of six seizure-prediction features; good sensitivity in one cohort. No CSD baseline | search summary only |
| Kolmogorov-entropy early warning, *Sci. China Earth Sci.* 2026 (doi 10.1360/s11430-026-2099-4) | Kolmogorov (correlation) entropy falls before fold tipping in three models; reported more noise-robust than variance and AR(1), but window-sensitive. Compared with variance and AR(1) only. A different quantity from LZ | search summary only; publisher page blocked |

**Verdict: ADJACENT, partly answered.**
- No study runs LZ through a matched-null, ROC benchmark with distributional baselines, which is what QR-006b does.
- But the one large like-for-like comparison (Harris 2024) puts LZ well behind distribution-shape features. Where LZ beats AC1 there, it is under variable noise amplitude, which QR-006b's rank and distributional baselines (B2, B4–B9) were added to handle.

## 3. Gate 2: worth asking

### 3.1 Triviality: largely trivial (in-house check)

LZ is computed on a symbol sequence, usually the series cut at its median into 0/1. Two facts follow without new work:
- **Scale invariance.** Cutting at the median throws away amplitude, so binarised LZ cannot see variance. It can see only the ordering of values in time.
- **It is a persistence measure.** Normalised LZ estimates the entropy rate of the symbol sequence (Ziv & Lempel 1978; Kaspar & Schuster 1987). For a Gaussian AR(1), the chance that consecutive signs agree is a fixed function of the lag-1 autocorrelation, ½ + arcsin(φ)/π. As critical slowing down raises φ, signs persist longer and LZ falls. In the linear-Gaussian CSD regime, binarised LZ is therefore an autocorrelation proxy.

**Simulation** (AR(1), n = 500, 40 series per φ; `scripts/g5_lz_triviality_2026_12_15.py`):

| φ | LZ, SD 1 | LZ, SD 10 | LZ, Cauchy noise | rank AC1 (Gaussian) | surrogate-corrected LZ (z) |
|---|---|---|---|---|---|
| 0.30 | 1.062 | 1.054 | 0.999 | 0.277 | −0.04 |
| 0.50 | 1.010 | 0.996 | 0.898 | 0.487 | +0.27 |
| 0.70 | 0.883 | 0.878 | 0.715 | 0.679 | −0.25 |
| 0.80 | 0.775 | 0.768 | 0.581 | 0.775 | +0.17 |
| 0.90 | 0.624 | 0.627 | 0.413 | 0.878 | −0.35 |
| 0.95 | 0.511 | 0.525 | 0.303 | 0.928 | −0.02 |

- LZ is unchanged by a tenfold change in noise amplitude and falls steadily with φ.
- Pooled over φ = 0.3–0.95, its rank correlation with rank AC1 (QR-006b baseline B2) is −0.96.
- **The surrogate-corrected form carries nothing in the linear regime.** Phase-randomised surrogates keep the linear autocorrelation, so the corrected value sits near zero at every φ. By construction it removes exactly the information CSD consists of; it can respond only to nonlinear or non-Gaussian structure, which baselines B5–B9 target directly.

### 3.2 Absence: why has nobody run this benchmark?

| | Explanation | Finding |
|---|---|---|
| a | Wrong words or field | Searched "Lempel–Ziv", "Kolmogorov complexity", "compression", "statistical complexity", "permutation entropy". Found the work above; no matched-null benchmark |
| b | Done, but not as a paper | Harris 2024's hctsa table is in effect that comparison for one model |
| c | Too obvious | Partly: in the standard (linear) setting binarised LZ is a coarse autocorrelation measure (§3.1) |
| d | Premise false or ill-posed | The *surrogate-corrected* form is ill-posed for CSD, since its correction removes the CSD signal (§3.1) |
| e | Experts avoid it for a known reason | Consistent with (c): Dakos & Soler-Toscano's own trend depends on the binarisation; Harris 2024 ranks LZ far below shape features |
| f | New data or tools | No |
| g | Genuinely unasked | Only the narrow residue: LZ in strongly non-Gaussian regimes against rank AC1 and shape baselines |

Explanations c, d and e account for the absence. Neither f nor g carries it.

### 3.3 Obvious or erroneous

- The plain form is well-posed, and its expected answer is largely forced: a rank-AC1 proxy cannot beat rank AC1 by 0.05 where the two coincide.
- The surrogate-corrected form is ill-posed for CSD (`answer-forced-by-definition`).

### 3.4 The expert view

Likely one-line reply: *"Binarised LZ is a crude entropy-rate estimate; near a tipping point it reports rising persistence, which autocorrelation measures directly."* Evidence: the arcsine relation and simulation (§3.1); Harris 2024's ranking; Dakos & Soler-Toscano's binarisation-dependent trend. No source states the sentence in these words; it is a reconstruction.

### 3.5 Should it be asked?

- **What would each answer forbid?**
  - A "no" adds a seventh information indicator to QR-006b's NO; it forbids little that the NO does not already forbid.
  - A "yes" would require LZ to beat rank AC1 *and* the distributional baselines by 0.05 in S1–S3. §3.1 and Harris 2024 make that improbable.
- **Decidable?** Yes, on the frozen benchmark in-house.
- **Cost:** one pre-registration plus a benchmark run (about a session), for a low-prior result.

## 4. Verdict

**FOLD**, with tags `trivial-from-known-result` (binarised LZ is a persistence, i.e. rank-autocorrelation, proxy in the linear regime) and `answer-forced-by-definition` (the surrogate-corrected form removes the CSD signal).

- **Residue, a watch item, not run:** whether binarised LZ adds anything beyond rank AC1 and the shape baselines under strongly non-Gaussian noise (S1–S3). Prior: low. Runnable in-house on the frozen benchmark if the owner wants the gap closed empirically. If run, pre-register it as a QR-006b add-on, with B2 (rank AC1) as the named comparator.
- **Effect on QR-006b's NO:** unchanged. The "no compression measure tested" gap is now explained, not merely open: the plain measure is an autocorrelation proxy in the linear regime, and the corrected one is blind to CSD.
- **For the wiki (owner's call; nothing written):** a one-line note on EWS8's linear-Gaussian equivalence, that binarised LZ joins the measures reducing to autocorrelation. Mormann 2005 remains a moderate-value fold-in candidate (verification pass §3.4).
