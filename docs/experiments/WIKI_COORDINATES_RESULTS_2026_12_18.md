# Coordinates for the established wiki — results (2026-12-18)

The rules are in [WIKI_COORDINATES_PREREG_2026_12_18.md](WIKI_COORDINATES_PREREG_2026_12_18.md), written before any map was computed. Code: `scripts/coordinates/wiki_coordinates.py`; outputs in `data/reports/wiki_coordinates_2026_12/`. Read-only: no wiki writes.

## Headline

**Map 2a failed its pre-registered test, so no candidate pairs are produced from it.** The rule-based "mathematical form" coordinates do recover the wiki's known analogies better than chance (AUC 0.63), but not well enough to be trusted for finding new ones (the bar was AUC ≥ 0.70 with lower bound > 0.60).

## Held-out test

There are 77 positive pairs: unique `analogous to` pairs with both ends in the population and at least one form feature. There are 14,801 negative pairs. The intervals are 95% bootstrap intervals with seed 20261218.

| Map | AUC | 95% interval |
|---|---|---|
| 2a: equation-form features (rules) | 0.632 | 0.568 – 0.698 |
| 2b: the wiki's archetype label (circular) | 0.633 | 0.580 – 0.687 |
| 1: diffusion distance on recorded links | 0.587 | 0.510 – 0.664 |
| 1: hop count on recorded links | 0.623 | 0.547 – 0.697 |
| 3: language embedding | *pending*: the search index is being rebuilt; to run after it finishes | |

**Population facts:**
- 239 entries.
- Of the recorded-science graph, with analogies and disambiguations removed, the largest connected piece holds 210 entries; there are 22 pieces in all.
- Feature prevalence runs from 3 entries (inverse-square, partition function) to 49 (logarithm).

## Two things this shows (exploratory, not pre-registered)

1. **Even the wiki's own archetype labels only reach AUC 0.63.** This is the circular reference, which should have been easy. So the ceiling problem is likely the *answer key*, not only the features.
2. **The answer key is mixed.** Exploratory read of 24 `analogous to` pairs (random, seed 20261218):
   - **About 10 share real mathematics or proof structure:**
     - Darcy ~ Fick (flux ∝ −gradient);
     - Gauss for **B** ~ Gauss for **E**;
     - Fermat ~ least action;
     - Boyle / Charles ~ Avogadro (ideal-gas special cases);
     - halting problem ~ Gödel (diagonalisation);
     - Kolmogorov complexity ~ Shannon entropy (E[K] ≈ H);
     - Young's modulus ~ Fick (linear response);
     - Raoult ~ Henry;
     - marginal value theorem ~ BIO26 (gain meets cost).
   > **Note 2026-12-18 (after the blind audit).** Three of these ten were read too generously here. The two blind raters agreed on all three: Young's modulus ~ Fick is MET (elastic stress–strain vs dissipative flux–gradient; only linearity is shared), Kolmogorov ~ Shannon is REL (a related result, not the same form), and marginal value theorem ~ BIO26 is MET. The audit codes in `docs/audits/ANALOGY_LINK_AUDIT_2026_12_18.md` take precedence over this informal read. Flagged by the side-chat knowledge-base review.
   - **About 14 are loose metaphors or plain relatedness**, not shared mathematics: reductio ad absurdum ~ natural selection; Byzantine fault tolerance ~ homeostasis; Amdahl ~ Carnot ("both are ceilings"); time hierarchy ~ second law; Ashby ~ Liebig; Liebig ~ fundamental thermodynamic relation; Lotka–Volterra ~ Feigenbaum; and others.

   The link type is defined as "same mathematical structure, different domain". Many links don't meet that definition: they are the `vocabulary-stacking-analogy` pattern at link level. No rule-based map of equations can recover a metaphor, so a mixed answer key caps every map's score.

   **Also:** hop count (AUC 0.62) shows the wiki's analogies mostly join entries that are already near each other in recorded science. They are not long-range bridges.

## Options (owner decision)

- **(a) Clean the answer key first (recommended).** Classify all 115 `analogous to` pairs as:
  - shared equation;
  - shared proof or construction;
  - shared optimisation or bound form;
  - metaphor;
  - related but not analogous.

  This is a curation pass in its own right, since metaphor links mislabelled as analogies are a drift pattern. Then re-run the test on the shared-mathematics subset, as a declared, separately pre-registered re-test, not a silent change of answer key.
- **(b) A rubric-based map 2**, with features extracted by reading each equation against a fixed checklist rather than by pattern matching. More sensitive, less transparent.
- **(c) Stop here.** The coordinates exist; the test says they are not yet good enough to propose connections.

## Deviations

None from the rules. The 77 positive pairs are fewer than the 115 unique analogy pairs: 38 pairs drop out because at least one end matched none of the 24 feature rules (66 of the 239 entries have no feature, mostly logic, geology and other entries without equations), so map 2a cannot place them at all. Map 3 is not yet run (index rebuild in progress).

---

## Re-test on the cleaned answer key (2026-12-18)

Pre-registered in [WIKI_COORDINATES_RETEST_PREREG_2026_12_18.md](WIKI_COORDINATES_RETEST_PREREG_2026_12_18.md) after the [analogy-link audit](../audits/ANALOGY_LINK_AUDIT_2026_12_18.md) and before running.

| Answer key | Positive pairs | Map 2a AUC (95% interval) | Archetype (circular) | Diffusion distance | Hops |
|---|---|---|---|---|---|
| Primary: shared maths (EQ / CON / PAR / BND) | 26 | **0.744 (0.634 – 0.853): PASS** | 0.707 | 0.587 | 0.602 |
| Secondary: EQ only | 15 | 0.789 (0.650 – 0.922) | 0.757 | 0.533 | 0.534 |

The pass is weaker evidence than a first-time pass would be (stated in advance): it is a second look after a failure, with few positives.

**What did not work: the pre-registered candidate rule produced only trivial pairs.** All 46 candidates share exactly one feature, so their cosine similarity is 1.0. This happens because the top-1% cut on sparse binary vectors lands at "identical single feature". Every one of the 46 is a trivially shared form:
- both entries merely contain a sum sign;
- both contain a time derivative;
- both state an inequality.

One is a rule artefact: Gödel ~ Snell share "oscillation" only because ω-consistency contains ω. Under the review protocol, the top 20 are all "trivially shared form". **No candidate is worth a prior-art check.**

**Exploratory, not pre-registered:** pairs sharing ≥ 3 features, ranked by summed IDF. There are 59 such pairs (`exploratory_3plus_shared.json`). Their tops are known connections among the wiki's newer statistical-physics entries:
- sloppy-model spectra ~ correlation-matrix spectra: the Machta lineage the wiki already documents;
- critical slowing down ~ stochastic thermodynamics: both are Langevin / Ornstein–Uhlenbeck mathematics.

They also show an artefact: entries with long, symbol-rich form text match more features. Nothing new surfaced.

## Conclusion

- The coordinate scaffold now exists and recovers real shared-maths analogies better than chance.
- The analogy audit, not the map, produced the useful result: most of the wiki's analogies are metaphors.
- As a discovery engine, rule-based form features find nothing beyond known or trivial pairs.
- A future round would need two things before trying again: features that read equation structure (the rubric-based option), and a candidate rule pre-registered to require several shared features with a control for text length.
