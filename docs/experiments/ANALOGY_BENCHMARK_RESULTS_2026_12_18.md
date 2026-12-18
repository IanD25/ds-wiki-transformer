# Analogy benchmark v1 — results (2026-12-18)

Pre-registration: [ANALOGY_BENCHMARK_PREREG_2026_12_18.md](ANALOGY_BENCHMARK_PREREG_2026_12_18.md) (sha256 `e6b6bb91…0a10`, unchanged at scoring time, checked by the script). Benchmark: `data/benchmarks/analogy_benchmark_v1.json` (36 SHARED, 28 REL, 51 MET, 34 FALSE_FRIEND, 200 UNRELATED). Code: `scripts/benchmarks/analogy_benchmark.py`. Outputs: `data/reports/analogy_benchmark_2026_12/`. Embedding snapshot `snap_20261218_174717`. Mode A: measures the wiki's tools; no labels change.

## Headline

- **No method passes the pre-set discovery rule** (T1 and T2 both ≥ 0.70 with lower bound > 0.5).
- **My main prediction was wrong.** I predicted the embedding score (M1, the hypothesis generator's signal) could *not* tell shared maths from metaphor (T1 between 0.45 and 0.65). It can: **T1 = 0.90**.
- **It fails on false friends instead** (T2 = 0.62, range reaching below 0.5). Pairs that share a name but not a mathematical object score as high as real shared maths. The glossary's same-name sense pages are the worst case (0.53).

Plain statement: *the wiki's similarity score is good at telling "same equation" from "same theme", but it cannot tell "same equation" from "same word".*

## Pre-registered results (AUC, 95% bootstrap range)

| Method | T1 SHARED vs MET | T2 SHARED vs FALSE_FRIEND | T3 SHARED vs UNRELATED | Rule |
|---|---|---|---|---|
| M1 entry cosine (generator) | **0.902** [0.834, 0.955] | 0.623 [0.492, 0.749] | 0.982 | fail (T2) |
| M2 surprise factor (generator) | 0.894 [0.824, 0.950] | 0.567 [0.434, 0.698] | 0.971 | fail (T2) |
| M3 Mathematical Form chunk cosine | 0.889 [0.809, 0.953] | 0.537 [0.381, 0.690] | 0.945 | fail (T2) |
| M4 equation features (map 2a) | 0.714 [0.577, 0.835] | 0.606 [0.440, 0.766] | 0.698 | fail (T1 lower bound, T2) |
| M5 archetype match (circular) | 0.658 | 0.568 | 0.762 | fail |

M3 drops 4 SHARED and 6 MET pairs with no form chunk; M4 drops 10 SHARED and 17 MET pairs with no form text; M5 drops pairs without an archetype (most false friends). Full table, including the secondary tasks, in `results.json`.

Secondary (descriptive):
- **False friends split:** M1 scores content false friends 0.758 [0.607, 0.885] but glossary sense pages only 0.528 [0.378, 0.683]. The sense pages share template wording as well as the name, so part of this is the template.
- **MET vs UNRELATED:** M1 0.81, so metaphor pairs are still more similar than random pairs, just much less than shared maths.
- **REL vs MET:** M1 0.83. Real relations (one derives from or uses the other) also score well above metaphors.

### Predictions against outcomes

| Prediction | Outcome |
|---|---|
| M1/M2 T3 ≥ 0.80 | Held (0.98, 0.97) |
| **M1/M2 T1 between 0.45 and 0.65** | **Wrong** (0.90, 0.89) |
| M1/M2 T2 ≤ 0.55 | M2 near (0.57); M1 above (0.62), driven by content false friends; glossary half held (0.53, 0.46) |
| M1/M2 fail the discovery rule | Held, but for T2, not T1 |
| M3 a little better than M1 on T1, below 0.70 | Wrong: about equal (0.89), well above 0.70 |
| M4 T1 ≥ 0.65 | Held (0.71) |
| M4 T2 mostly not scorable | Partly: 20 of 34 scorable |
| M5 high on T1 | Wrong: 0.66; archetype labels are coarser than expected |

## Exploratory check (not pre-registered): is T1 a same-field effect?

The obvious worry: shared-maths pairs are often same-field neighbours (Boyle ~ Charles, Gauss for E ~ Gauss for B), while metaphors cross fields. Same first domain: SHARED 22/36, MET 12/51. Restricting to one kind of pair at a time (`exploratory_domain_check.txt`):

| | Cross-field pairs only | Same-field pairs only |
|---|---|---|
| M1 T1 | 0.934 [0.857, 0.985], n = 14/39 | 0.814 [0.655, 0.943], n = 22/12 |
| M3 T1 | 0.909 [0.795, 0.988] | 0.794 [0.623, 0.939] |
| M4 T1 | 0.623 [0.444, 0.808] | 0.719 [0.467, 0.943] |

The separation survives on cross-field pairs, so it is not just "same field". Small samples; descriptive only.

**The generator's likely false hits.** Of the MET and FALSE_FRIEND pairs scoring above the median SHARED pair under M1 (0.831), nine are glossary sense pages (classical vs quantum Fisher information, perturbative vs non-perturbative quantum corrections, the four "observer" senses, classical KL vs modular-Hamiltonian relative entropy, Hausdorff vs spectral dimension) and one is a metaphor that shares a key word: FL2 (soundness of arguments) ~ FL15 (soundness and completeness of propositional logic).

## What this means

1. **The vocabulary trap is real and measurable.** It is exactly the error pattern the wiki has repeatedly corrected by hand (`vocabulary-stacking-analogy`; the six senses of "Fisher information"). The generator would surface those pairs as discoveries.
2. **The metaphor trap is smaller than I thought.** On the wiki's own linked pairs, embeddings already rank shared maths well above shared themes. Some of the 51 metaphor links probably came from people (or earlier sessions), not from the generator.
3. **The simple equation features are the weakest scorer here** (T1 0.71, T3 0.70). The text embedding of the Mathematical Form section beats them on everything. Hand-written keyword rules are not worth extending; structural equation comparison would have to beat 0.89 to matter.
4. **Limit on what T1 shows.** These are pairs someone already linked. A high T1 does not mean the generator can find *new* shared maths among the ~28,000 unlinked pairs, where most high-similarity pairs are simply same-topic entries.

## Next steps this suggests (not started)

- **Fix the false-friend weakness first:** the side-chat report's sense-tagging idea (apply `[[g:slug]]` markup, then check whether similarity collapses when the shared term is masked). The 34 false-friend pairs are now its test set.
- **A discovery test would need unlinked pairs:** sample high-scoring unlinked cross-field pairs, have two blind raters code them with the same rubric, and measure the hit rate. That is the honest base rate for the generator.

## Deviations

None from the scoring plan. The domain check and the false-hit list were added after scoring and are labelled exploratory.
