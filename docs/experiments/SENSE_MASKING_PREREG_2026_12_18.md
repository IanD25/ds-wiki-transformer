# Sense-masking test on the analogy benchmark — pre-registration (2026-12-18)

**Status:** written and frozen before any masked embedding was computed. Mode A (measuring the wiki's tools). Owner request: "Start the sense-tagging test next" (2026-12-18). Follows [the analogy benchmark](ANALOGY_BENCHMARK_RESULTS_2026_12_18.md), where the generator's embedding score could not tell shared maths from false friends (T2 = 0.62).

## Question

If the ambiguous words two entries share are removed before embedding, do false friends stop looking like shared maths, while real shared-maths pairs keep their similarity?

Plain statement: *is the embedding score's false-friend problem caused by the shared ambiguous word itself?*

**Why masking and not sense tags.** Full sense-tagging needs every content entry's ambiguous terms bound to a glossary sense (the lint punch list of 611 flags, not yet applied). Masking is the cheap, assumption-free version: if removing the shared word fixes the score, binding senses is worth doing; if it does not, sense tags would not help either.

## Fidelity check (done before writing this)

Re-embedding the 1,004 unchanged chunks of the benchmark's 197 entries with the same model (bge-large-en-v1.5, MPS) reproduced every stored vector of snapshot `snap_20261218_174717` (cosine minimum 1.000000). Any change below is caused by the masking.

## Ambiguous terms (fixed list)

The headwords of the wiki's 21 glossary disambiguation pages, case-insensitive, whole words, plural forms included:

anomalous dimension · η / \eta · coarse-graining (coarse graining) · connection · criticality · duality · effective dimension / effective dimensionality / d_eff / D_eff / d_{eff} · emergent spacetime · entropy · Fisher information · fluctuation · holography / holographic · information geometry / information-geometric · λ / \lambda / lambda · modular Hamiltonian · monotonicity · observer · participation ratio · phase transition · quantum correction · relative entropy · symmetry.

## Procedure

For each benchmark pair (a, b):
1. Find the listed terms that occur in **both** entries' text (all chunks, titles included).
2. Delete those terms from every chunk of both entries (titles included). Pairs that share no listed term are unchanged.
3. Re-embed the changed chunks with the same model and settings; recompute the entry-centroid cosine (**M1m**) and the Mathematical Form chunk cosine (**M3m**).

Secondary variant **M1m-DF:** as M1m, and in addition the `Distinguished From` chunk of glossary sense pages is left out of their centroid (those sections describe the other sense by name).

## Outcomes (AUC, 95% bootstrap, 2,000 resamples, seed 20261218; same classes as the benchmark)

- **P1 (primary):** masked M1m, T2 SHARED vs FALSE_FRIEND.
- **P2 (primary):** the drop detector: drop = M1 − M1m; AUC of drop for FALSE_FRIEND (positive) vs SHARED. A high value means "a large drop on masking flags a false friend".
- **Guardrail G:** masked M1m keeps T1 SHARED vs MET ≥ 0.85 and T3 SHARED vs UNRELATED ≥ 0.90.
- Secondary: T2 split into content and glossary false friends; M3m; M1m-DF; share of pairs in each class that share any listed term.

**Rules.** *Masking fixes the trap* if P1 ≥ 0.70 with lower bound > 0.5 **and** G holds. *The drop works as a detector* if P2 ≥ 0.70 with lower bound > 0.5.

## Predictions (made before running)

- Pairs sharing at least one listed term: FALSE_FRIEND ≥ 90%; SHARED about 40%.
- **P1 ≈ 0.68:** content false friends rise to about 0.80, glossary sense pages stay near 0.55 (template wording and the Distinguished From sections keep them similar). So *masking fixes the trap* narrowly fails.
- **P2 ≈ 0.75:** the drop detector passes.
- G holds.
- M1m-DF raises the glossary split to about 0.65.

## Known limits

- Deleting a word changes grammar; the embedding sees slightly broken sentences in masked pairs only. That bias pushes masked pairs apart in general, which is why the guardrail checks shared-maths pairs too.
- Masking `entropy`, `λ` and `symmetry` also touches real shared-maths pairs (thermodynamics, symmetry laws). That is intended: a fix that destroys real analogies is not a fix.
- Small classes (14 content, 20 glossary false friends). No labels change.

## Results

*(in `docs/experiments/SENSE_MASKING_RESULTS_2026_12_18.md` after the run)*
