# Semantic scan and logic-gap review after the verification pass (2026-12-14)

**Mode A, read-only.** Nothing was written to the wiki. Inputs:
- the rebuilt index (snapshot `snap_20261214_185312`);
- `src/analysis/hypothesis_generator.py` (sim ≥ 0.80, surprise ≥ 1.15, unlinked pairs only, top 60);
- `src/analysis/gap_analyzer.py`;
- the full texts read in today's verification pass.

**Charter status.** None of the candidates below is a conjecture or a Questions Raised Log entry. Each would need Gate 1 (prior art) and Gate 2 (worth asking) before being logged.

## 1. What the tools found

- **Hypothesis generator:** 500 surprising pairs, 244 of them unlinked. The top 60 unlinked pairs are almost all one of two kinds:
  - (a) a glossary page paired with the entry it defines (IT05 ↔ gloss_fisher_information_classical, surprise 1.44);
  - (b) textbook neighbours (Coulomb ↔ Biot–Savart; Gauss's law for magnetism ↔ Ampère's law; TD1 ↔ TD4).
- **No cross-domain pair survives a triviality check.** That is the expected behaviour of a cosine-similarity tool. It finds missing links, not discoveries.
- **Gap analyzer:** all 20 glossary disambiguation pages are isolated (no links). That is the existing open item "apply `[[g:slug]]` markup", not a new finding.

**Bottom line:** the semantic tools confirm the wiki has no hidden cross-domain links waiting to be found by similarity. The real gaps below come from reading the verified texts against the wiki's own structure.

## 2. Logic gaps exposed by the verified texts

**G1. One name, five objects: "Fisher information" (Mode A; high confidence it is real).**
- The glossary disambiguation lists two senses: classical parametric and quantum/Bures.
- The wiki actually uses five:
  1. the score-covariance Fisher matrix of a parametric family (IT05, Prokopenko, Zamir);
  2. the quantum/Bures form (IT11);
  3. the shift-invariant Fisher information of a fluctuation density, estimated by binning (EWS6, Karunanithi 2008; the QR-006b I5 estimator);
  4. Fath 2003's orbit-speed index on a noise-free cycle;
  5. the DFIG gap-position matrix: uncentred and finite-difference, not a score covariance (M6, T1, P5–P7).
- Theorems proved for (1) were applied to (5) (the T1/P7 DPI issue), and (3) was attributed to (4)'s paper.
- This is the same pattern the charter flags in the Fisher-gravity chain: one word stacked across different objects.
- **Proposed fix:** extend the glossary disambiguation to five senses, each pointing to its entries and to the theorems that do and don't apply.

**G2. T1's theorem doesn't cover the object T1's applications use (Mode A).**
- T1 is titled "Fisher Rank Monotonicity" and is a theorem for object (1). Every wiki application (Phase 1, P5–P7, CCA) uses object (5), for which rank was observed to *rise* (P7 falsified).
- So T1 is currently a correct textbook fact with no valid application in the wiki.
- **Proposed fix:** a scope note on T1, plus an explicit "no monotonicity result for the gap-position matrix" line.

**G3. The wiki records metabolic curvature but no mechanism that fits it (literature map, then probably fold-in).**
- **Data:** mammalian local slope 0.57 → 0.87 (C1, Kolokotrones; contested).
- **Wiki mechanisms:**
  - X1: wrong sign;
  - H5: right sign, but range 0.667–0.75;
  - WBE (BIO12): concave, the wrong direction.
- **Published convex mechanisms the wiki lacks:** Kolokotrones' PT model ("merits further investigation") and Zhao 2015 (single network, B = αM^x / log(M/β)).
- **Plain question:** "Which published single-network models reproduce the convex mammalian curvature, and does a two-process (λ) account add anything they don't?"
- **Prior art:** probably answered in part; Gate 1 should look at the post-2015 follow-ups to the PT model and Zhao.

**G4. The early-warning evidence base and the deployment case don't match (literature check).**
- Dai 2012's indicators are *ensemble* statistics across replicates. Hastings & Wysham argue a usable indicator must work on one trajectory, and QR-006b tested single-series rolling windows.
- **Plain question:** "Which experiments show critical slowing down in a *single* time series, and how many have a null or false-alarm control?"
- **Prior art:** likely partly answered (Carpenter 2011 lake; Drake & Griffen 2010; Veraart 2012). Gate 1 first. Possibly a fold-in for EWS2 only.

**G5. An information measure did well in Mormann 2005 but was absent from QR-006b (Gate 1, then Gate 2).**
- Surrogate-corrected Lempel–Ziv complexity was among the best univariate seizure predictors. QR-006b tested no compression/complexity measure.
- **Plain question:** "Does a surrogate-corrected compression measure (Lempel–Ziv) detect approaching tipping better than variance or AC1 in the QR-006b regimes?"
- **Cautions:**
  - Seizures are not CSD tipping, and Mormann chose each measure's parameters in-sample.
  - Dakos & Soler-Toscano 2017's complexity measure looked like an autocorrelation proxy.
  - Prior is low (Speculative).
  - It would be a QR-008-type extension and is runnable in-house on the frozen benchmark.

**G6. R-tipping: can a co-moving-frame indicator see what classical CSD misses? (Gate 1 first; probably already done.)**
- Ashwin 2012 says R-tipping reducible to a co-moving bifurcation "may be expected to be predictable". In QR-006b's S5, restoring rate was the best baseline, which is consistent with that.
- **Prior art likely:** Ritchie & Sieber 2016 (*Chaos* 26:093116, "Early-warning indicators for rate-induced tipping"), whose ramp QR-006b already used. Expected verdict: FOLD.

## 3. Status

- **G1 and G2: DONE 2026-12-14** (owner: "Yes, G1 and G2"). Applied by `scripts/migrations/fisher_glossary_2026_12_14.py` (`gsw-fisher-glossary-2026-12-14`):
  - three new defined-term senses: `gloss_fisher_information_location`, `_fath_index`, `_gap_position`, the last flagged as an internal construction;
  - additions to the disambiguation page and to the classical sense's Distinguished From;
  - two NOTE banners on T1;
  - 10 'disambiguates from' links and 3 anchors.
- All 587 tests pass.
- G3–G6 are open and ungated.
- **Update 2026-12-15:** G3 gated 2026-12-14 (FOLD; see its report). G5 gated 2026-12-15: **FOLD** (`G5_LZ_COMPLEXITY_GATES_2026_12_15.md`). G6 gated 2026-12-15 with QR-008: **FOLD** (`QR-008_GATES_2026_12_15.md`; the co-moving-frame indicator is Ritchie, Kachhara & Ashwin 2026's geometric R-tipping indicator). G4 remains ungated.

## 4. Recommended order

1. **G1 and G2:** curation that prevents repeat errors. No new claims; a short Mode A job.
2. **G3:** a literature map; it bears on C1/H5, which carry the most open problems in the scaling cluster.
3. **G5:** the only candidate runnable in-house. It needs both gates first, and the prior is low.
4. **G4 and G6:** literature checks; expect FOLD.
