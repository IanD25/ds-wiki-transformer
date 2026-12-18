# Analogy benchmark v1 — pre-registration (2026-12-18)

**Status:** written and frozen before any method was scored on the benchmark. Mode A (measuring the wiki's own tools). Owner request: "Build the analogy benchmark next" (2026-12-18); the "test first" item of the side-chat report *Semantic knowledge bases for research wiki*.

## Question

Can the wiki's similarity tools tell **shared mathematics** from **a shared idea** (metaphor) and from **a shared word** (false friend)? The hypothesis generator surfaces "surprising pairs" by embedding cosine. If it scores metaphors and false friends as high as real shared maths, its discoveries are mostly vocabulary.

Plain statement: *does the wiki's similarity score rank pairs that share an equation above pairs that only share a theme or a name?*

## The benchmark (fixed; `data/benchmarks/analogy_benchmark_v1.json`)

| Class | Source | Pairs |
|---|---|---|
| `SHARED` | analogy audit codes EQ, CON, PAR, BND (two blind raters, κ = 0.90) | 36 |
| `REL` | audit code REL (a real relation, not an analogy) | 28 |
| `MET` | audit code MET (shared idea, no shared maths) | 51 |
| `FALSE_FRIEND` | every `disambiguates from` link, unordered: same name or symbol, different object | 34 (20 glossary sense pages, 14 content entries) |
| `UNRELATED` | random unlinked pairs of entries drawn from the entries above, seed 20261218 | 200 |

The benchmark is versioned. Later corrections to codes produce v2, never an edit to v1.

## Methods scored

1. **M1 entry cosine:** the hypothesis generator's signal, cosine of the mean of each entry's chunk embeddings (latest snapshot, bge-large).
2. **M2 surprise factor:** M1 divided by the mean cosine of the pair's entity-type combination, as in `HypothesisGenerator.find_surprising_pairs`.
3. **M3 form-chunk cosine:** cosine of the `Mathematical_Form` chunk embeddings only (the never-run map 3). Pairs where either entry lacks the chunk are dropped and counted.
4. **M4 equation features:** cosine of the 24 IDF-weighted equation features (map 2a of the coordinates test). Pairs where either entry has no form text are dropped and counted.
5. **M5 archetype match (reference, circular):** 1 if the two entries share a `mathematical_archetype` value, else 0.

## Tasks and metric

AUC (probability a random pair of the first class outscores one of the second; ties count half), 95% bootstrap range, 2,000 resamples, seed 20261218.

- **T1 (primary): SHARED vs MET.** Real maths vs metaphor.
- **T2 (primary): SHARED vs FALSE_FRIEND.** Real maths vs shared vocabulary.
- **T3 (sanity): SHARED vs UNRELATED.**
- Secondary, descriptive: MET vs UNRELATED; REL vs MET; T2 split into glossary and content false friends.

**Rule for calling a method useful for discovery:** T1 and T2 both have point AUC ≥ 0.70 and lower bound > 0.50. Anything else is reported as "cannot tell shared maths from [metaphor / vocabulary]".

## Predictions (made before scoring)

- **M1 and M2:** T3 ≥ 0.80 (they find related things); **T1 between 0.45 and 0.65** (metaphor pairs are written about in similar words); **T2 ≤ 0.55** (false friends share their key term by construction). Fail the discovery rule.
- **M3:** a little better than M1 on T1, still below 0.70.
- **M4:** T1 ≥ 0.65 (it passed 0.744 against all negatives in the re-test); T2 mostly not scorable (glossary pages have no form text).
- **M5:** high on T1 (it is partly circular), reported as a ceiling, not a result.

## Known limits

- The SHARED/MET codes came from raters reading the same Mathematical Form text that M3 and M4 use. That is the intended comparison, but M4 may benefit from it.
- Glossary sense pages share template wording, which may inflate their M1 similarity; hence the split.
- Small classes (14 content false friends) give wide ranges; they are reported, not over-read.
- This measures the tools, not any claim. No labels change.

## Results

*(to be filled in after the run, in `docs/experiments/ANALOGY_BENCHMARK_RESULTS_2026_12_18.md`)*
