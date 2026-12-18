# Sense-masking test — results (2026-12-18)

Pre-registration: [SENSE_MASKING_PREREG_2026_12_18.md](SENSE_MASKING_PREREG_2026_12_18.md) (sha256 `76140ea7…94fb`, recorded by the script at run time). Benchmark: analogy benchmark v1. Code: `scripts/benchmarks/sense_masking.py`. Outputs: `data/reports/sense_masking_2026_12/` (`results.json`, `per_pair.json`). Snapshot `snap_20261218_174717`; 388 masked chunk texts re-embedded with the sync model. Mode A: measures a tool; no wiki data or labels change.

## Headline

- **Masking the shared ambiguous word fixes most of the false-friend problem.** The generator's score now separates shared maths from false friends at **0.75** [0.632, 0.854], up from 0.62, and still separates shared maths from metaphor (0.89) and from random pairs (0.98). Pre-set rule *masking fixes the trap*: **PASS**.
- **The "large drop flags a false friend" detector does not work** (0.625 [0.485, 0.756]; rule: fail). A third of the false-friend pairs share no listed word at all, so masking leaves them unchanged.
- **The biggest single effect was not the words but the glossary's own cross-references.** Also leaving out the glossary sense pages' "Distinguished From" sections (secondary variant) lifts the glossary false friends to **0.94** and the whole false-friend task to **0.87**.

Plain statement: *much of the score's confusion between "same equation" and "same name" comes from the shared name, and from glossary pages that describe each other; what remains is pairs about the same topic that make different claims.*

## Pre-registered results (AUC, 95% bootstrap range)

| Score | T1 SHARED vs MET | T2 SHARED vs FALSE_FRIEND | content (14) | glossary (20) | T3 SHARED vs UNRELATED |
|---|---|---|---|---|---|
| M1 unmasked (generator) | 0.902 | 0.623 [0.492, 0.749] | 0.758 | 0.528 | 0.982 |
| **M1m masked (P1)** | **0.894** | **0.750 [0.632, 0.854]** | 0.776 | 0.732 | **0.980** |
| M1m-DF (masked, no "Distinguished From") | 0.894 | 0.873 [0.789, 0.941] | 0.782 | 0.938 | 0.980 |
| M3 form chunk, unmasked | 0.889 | 0.537 | 0.703 | 0.470 | 0.945 |
| M3m form chunk, masked | 0.883 | 0.711 [0.577, 0.835] | 0.730 | 0.703 | 0.943 |

- **Guardrail** (masked T1 ≥ 0.85, T3 ≥ 0.90): held (0.894, 0.980). Masking did not damage the real shared-maths pairs.
- **P2 drop detector:** 0.625 [0.485, 0.756]. Mean drop in similarity on masking: FALSE_FRIEND 0.023, SHARED 0.002, MET 0.0004, UNRELATED −0.0001. False friends do drop ten times more on average, but the drops are small and a third of them are zero.
- **Pairs sharing at least one listed term:** FALSE_FRIEND 23/34, SHARED 9/36, REL 12/28, MET 14/51, UNRELATED 30/200. Most common shared terms: false friends "Fisher information" (8), "effective dimension" (7), "observer" (4); shared maths "entropy" (6), "fluctuation" (3).

### Predictions against outcomes

| Prediction | Outcome |
|---|---|
| ≥ 90% of false friends share a listed term | **Wrong:** 68% (23/34) |
| About 40% of shared-maths pairs do | **Wrong:** 25% (9/36) |
| P1 ≈ 0.68, narrowly failing | **Wrong:** 0.75, passes |
| Content false friends rise to ≈ 0.80; glossary stays ≈ 0.55 | **Wrong way round:** content barely moved (0.76 → 0.78); glossary rose (0.53 → 0.73) |
| P2 ≈ 0.75, passes | **Wrong:** 0.625, fails |
| Guardrail holds | Held |
| M1m-DF lifts glossary to ≈ 0.65 | **Much larger:** 0.94 |

Five of seven predictions were wrong. The direction of my error is consistent: I expected the trap to live in content entries and the template wording of glossary pages; it lives in the shared headword and in the sense pages' descriptions of each other.

## What the remaining false friends are (descriptive)

The 14 content false friends barely respond to masking. Their scores before → after:

- **No listed term shared, score unchanged:** B5 ~ BIO22 (Landauer vs neural signalling cost, 0.805), GT10 ~ GT12 (Jacobson 2016 vs the gravity-entanglement experiment, 0.808), GT13 ~ GT15 (classical-channel exclusion vs Diósi–Penrose bounds, 0.789), GT01 ~ GT12 (0.717), NET1 ~ the spectral-network-dimension sense page (0.821).
- **Small drops:** BIO16 ~ EWS6 (two Fisher-information uses, 0.802 → 0.731), EWS6 ~ X0 (0.802 → 0.775).

These are **same-topic pairs that make different claims**: the wiki marked them `disambiguates from` to stop one being read as support for the other, not because of a shared word. No word-level fix can separate them. They need what the side-chat report called a stated mapping on the link: what each entry actually asserts.

NET1 ~ STAT7 and NET1 ~ the spectral-network sense page are the hardest case: both read a dimension from diffusion on a graph, but one uses the long-time decay of the return probability at a site and the other the peak response between pairs of nodes. The link descriptions record this; they are different objects from the same family.

## What this means

1. **Binding ambiguous terms to their glossary sense is worth doing**, because removing the bare headword already moves the score from failing to passing on false friends without hurting real analogies. Real sense tags (`[[g:slug]]` markup) should do at least as well, since they also tell the embedding *which* sense is meant. That is a prediction for a future test, not a result.
2. **The glossary sense pages should not be embedded with their "Distinguished From" sections** in any similarity search, or they will keep surfacing each other as discoveries. This is a cheap change to the hypothesis generator's input.
3. **The drop is not a usable detector on its own;** a third of false friends are invisible to it.
4. **Limits:** small classes (14 and 20); deleting words leaves slightly broken sentences; all results are on pairs someone had already linked.

## Applied 2026-12-18 (owner: "Drop the Distinguished From sections from the generator")

`src/analysis/hypothesis_generator.py` now leaves glossary sense pages' `Distinguished_From` chunks out of entry centroids (23 chunks). Measured afterwards without masking (exploratory; `data/reports/analogy_benchmark_2026_12/generator_df_exclusion_check.txt`): shared maths vs false friend 0.62 → **0.78** [0.671, 0.883]; glossary false friends 0.53 → 0.80; content false friends 0.76 → 0.76; shared maths vs metaphor 0.90 → 0.90; vs random 0.98 → 0.98. Only pairs involving a glossary entry changed (67 of 349). At default thresholds the generator's surprising pairs fall from 913 to 886, and glossary-glossary pairs from 30 to 14. The search index (ChromaDB) and other tools are unchanged.

## Deviations

- The first run crashed while saving results (a numpy true/false value could not be written to JSON) after all embeddings were computed. The save step was fixed (`bool(...)`) and the deterministic run repeated; no analysis choice changed.
- The content false-friend list was added after scoring and is descriptive.
