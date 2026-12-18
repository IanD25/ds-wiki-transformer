# Coordinates re-test on a cleaned answer key — pre-registration (2026-12-18)

Written after the analogy-link audit had been settled, and **before** the re-test was run. It amends [WIKI_COORDINATES_PREREG_2026_12_18.md](WIKI_COORDINATES_PREREG_2026_12_18.md) in one respect only: the answer key.

**Why a re-test:** the first test failed (map 2a AUC 0.632). The audit then found that 79 of the 115 `analogous to` pairs are metaphors (51) or other relations (28), not shared mathematics ([audit](../audits/ANALOGY_LINK_AUDIT_2026_12_18.md)). A map of mathematical form should be judged against pairs that actually share mathematics.

## Unchanged

The maps, the features, the population, the bootstrap (2,000 resamples, seed 20261218), the pass rule (map 2a AUC ≥ 0.70 **and** lower bound > 0.60), the candidate rule and the review procedure are all unchanged. The code is unchanged except for a flag that reads the answer key.

## Answer keys

- **Primary:** positives are pairs the audit coded EQ, CON, PAR or BND (36 pairs, before the requirement that both ends have form features). Negatives are every other pair in the population, including pairs linked as `analogous to` but coded MET or REL.
- **Secondary (reported, does not decide):** positives are EQ pairs only.

## Honesty notes, stated in advance

- This is a second look at the same map after a failure. Passing it is weaker evidence than passing first time. Any candidates it produces are leads, not findings, and each still goes through Gate 1.
- The positives are now far fewer, so the interval will be wide. If the lower bound misses 0.60 because the sample is small, that counts as a FAIL, not a near pass.
