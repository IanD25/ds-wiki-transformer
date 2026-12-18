# Discovery test of the hypothesis generator — pre-registration (2026-12-18)

**Status:** written and frozen before any candidate pair was listed or read. Mode A (measuring a tool on established science; no conjectures involved). Owner request: "Run discovery test" (2026-12-18).

## Question

When the hypothesis generator's similarity score ranks pairs of established wiki entries that are **not linked** and come from **different fields**, how many of its top pairs share real mathematics? And are any of them not already standard knowledge?

Plain statement: *does the wiki's similarity score find cross-field connections that the wiki has not recorded, and are any of them new?*

The analogy benchmark tested pairs someone had already linked; this tests pairs nobody has.

## Population and candidates

- **Entries:** wiki status `established`, not glossary pages, not internal constructions, with embeddings in snapshot `snap_20261218_174717` (the population of the coordinates test).
- **Candidate pool:** every unordered pair with **no link of any type in either direction** and a **different first domain** (the first item of the `domain` field).
- **Score:** entry-centroid cosine as computed by `HypothesisGenerator._load_entry_centroids` (the generator's signal, with the 2026-12-18 glossary exclusion, which does not affect this population).
- **TOP:** the 40 highest-scoring pool pairs.
- **CONTROL:** 40 pairs drawn at random from the rest of the pool, seed 20261218.
- The 80 pairs are shuffled (same seed) and numbered. Raters do not know which group a pair is in, or that there are groups.

## Material per pair

The two titles, each entry's `What It Claims` section (first 700 characters) and its `Mathematical Form` or `Formula` section (first 900 characters).

## Codes (the analogy-audit rubric, extended for unlinked pairs)

`docs/audits/ANALOGY_LINK_AUDIT_RUBRIC_2026_12_18.md` applies, with two added codes:

| Code | Name | Rule |
|---|---|---|
| EQ, CON, PAR, BND | shared mathematics | as in the rubric |
| REL | related, not analogous | as in the rubric: one uses, derives from, implements, constrains or tests the other |
| **FF** | false friend | the pair shares a name, symbol or keyword but refers to different objects |
| MET | metaphor | as in the rubric |
| **NONE** | no meaningful relation | nothing beyond both being science |
| UNC | unclear | material not enough to decide |

Order when more than one applies: EQ, CON, PAR, BND, REL, FF, MET, NONE.

For every shared-mathematics code the rater also marks **STANDARD** (a specialist in either field would recognise the connection as textbook or well known) or **NOT_OBVIOUS**, with one line naming where it is standard if STANDARD.

**Raters:** two independent subagents, blind to each other and to the groups, given only the rubric, this code table and the pair file. Agreement: Cohen's κ over the codes and over the binary split shared maths vs the rest. Disagreements are settled by the coordinator (main session) with a one-line reason; settled codes are final.

## Outcomes

- **P1 (primary): shared-maths rate** (EQ/CON/PAR/BND, settled codes) in TOP vs CONTROL, with a one-sided Fisher exact test.
- **P2: missing-link rate**, shared maths + REL, in TOP vs CONTROL. These are connections the wiki should record.
- **P3: novelty.** TOP shared-maths pairs marked NOT_OBVIOUS by **both** raters each get a prior-art search before anything is said about them. Anything that survives is a lead for the question gates, never a finding.
- Descriptive: code distribution per group; FF and MET counts in TOP (the generator's false hits); score of each coded pair.

**Rules.**
- *The generator finds shared mathematics* if the TOP shared-maths rate is ≥ 20% (8 of 40) **and** P1's p < 0.01.
- *It finds missing links* if the TOP missing-link rate is ≥ 40% and P2's p < 0.01.
- *It finds something new* only if a P3 pair survives the prior-art search.

## Predictions (made before any pair was seen)

- TOP shared maths: **6–12 of 40** (15–30%). Most will be physics–chemistry or physics–earth-science pairs (the same law seen from two fields).
- TOP REL: **12–20 of 40**. Missing-link rate 45–75%, so that rule passes.
- TOP FF + MET: **5–12 of 40.**
- CONTROL: shared maths **0–2**, mostly NONE.
- NOT_OBVIOUS by both raters: **0–2**; after the prior-art search, **0** genuinely new.
- κ (binary) ≥ 0.7.

## Known limits

- **First domain is coarse.** Physics holds 116 of 247 entries, and a physics/chemistry split may join two views of the same law. That is what P2 measures, not a flaw.
- Raters judge STANDARD from their own knowledge; the prior-art search is the real check.
- 40 + 40 pairs give wide ranges. Descriptive beyond the pre-set rules.
- No labels change. Proposed links, if any, go to the owner.

## Results

*(in `docs/experiments/DISCOVERY_TEST_RESULTS_2026_12_18.md` after the run)*
