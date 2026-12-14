# Reading note: Peach, Arnaudon & Barahona 2022, and the D_eff concept (2026-12-14)

**Source:** R. Peach, A. Arnaudon & M. Barahona, "Relative, local and global dimension in complex networks", *Nature Communications* 13:3088 (2022), doi [10.1038/s41467-022-30705-w](https://doi.org/10.1038/s41467-022-30705-w). Open access (CC BY 4.0).
- Read in full from the Europe PMC full text (PMC9163155): main text and figure captions. The supplement was not read.
- Read-only; nothing was written to the wiki.
- It surfaced as a by-product of the RGG +1 gate (`RGG_PLUS_ONE_GATES_2026_12_14.md` §5).

## What the paper does

**1. Relative dimension, d_ij.**
- Start diffusion as a delta at node i: p(t) = e^{−tL}, with L the random-walk-normalised graph Laplacian.
- Find the time t̂_ij and height p̂_ij of the peak in node j's transient response.
- In ℝ^d the heat kernel's peak satisfies t̂ = ‖x‖²/(2dσ) and p̂ = (4eπσt̂)^{−d/2}. Invert that relation:
  d_ij = −2 ln p̂_ij / ln(4eπσ t̂_ij) (Eq. 6).
- On ℝ^d this returns exactly d, everywhere. On graphs it is intrinsic: no embedding and no fit, just "directly observed".
- Nodes whose response never peaks (because of boundaries) get no value.

**2. Local dimension, D_i(τ).** The mean of d_ij over the nodes that peak before time τ (Eq. 7). It is scale-dependent by construction.

**3. Global dimension, 𝔇(τ).** The mean of D_i(τ) over nodes. Its maximum over τ approximates the Euclidean dimension of grid-like graphs and converges as size grows, faster for periodic grids. Its large-τ value reflects boundaries and topology.

**4. Results.**
- **Inhomogeneities:** extra nodes in a Delaunay mesh bend diffusion and change relative dimension behind them. The authors describe this "with a clear analogy" to gravitational lensing (an analogy only).
- **Proteins:**
  - low relative dimension marks direct allosteric communication paths;
  - local dimension correlates with rigidity, log(1/RMSF): mean Pearson ≈ 0.55 across 12 proteins;
  - global dimension correlates with mean rigidity, r = 0.73 (values 1.36–1.5).
- **Networks:**
  - trade (core/semi-periphery/periphery separate);
  - *C. elegans* (neuron classes differ; top nodes include the AVA/AVB command neurons);
  - ocean drifters and a collaboration network (node rank changes with scale).
- **Epidemics:**
  - on Watts–Strogatz graphs, local dimension predicts a node's infectiousness below criticality;
  - the scale link fades as graphs become random.

**5. Lineage the paper itself cites.** Erdős's embedding dimension; fractal and box-counting network dimension; node-centric local fractal dimension; dimension from diffusion decay (spectral dimension); random-walk embeddings. The authors' stated advance over these is **relative** dimension (defined between pairs), so no homogeneity assumption or single chosen scale is needed.

## Comparison with the wiki's D_eff (Ax2, M6, T1, P5)

| | D_eff, Phase 1 (D_eff-Test-1.0) | Peach et al. 2022 |
|---|---|---|
| Intuition | Dimension = distinguishable directions at an observation scale (owner, 2026-12-14) | Dimension = how a diffusive signal spreads, relative to a source, at a scale |
| Object | [[g:fisher_information_gap_position]]: an uncentred finite-difference matrix of neighbour scores; *not* a Fisher matrix | Heat-kernel peak time and height, inverted through the d-dimensional Green's function |
| Output | An integer (singular-value gap position) or participation ratio | A real number, per pair, per node and per graph, at every scale |
| On regular grids | d by lattice symmetry; d + 1 in a σ window | ≈ d near the source; boundary and topology effects explicit |
| On random geometric graphs | d + 1 (unexplained; FOLD, known class) | Not reported for RGGs in the main text |
| Validated against an external quantity | No | Yes: protein rigidity, allostery, infectiousness, roles in trade and neural networks |
| Theory it inherits | None valid (Fisher theorems don't apply to the object) | The exact ℝ^d heat-kernel identity; graph diffusion |

**Verdict (Gate 1 style, for Ax2 as a concept): ADJACENT, close to RESTATEMENT.**
- "A local, scale-dependent dimension of a network node, intrinsic to the graph" is published, with Peach et al. 2022 as the clearest modern form and older node-dimension and spectral-dimension work behind it. (Confidence: Supported.)
- What Ax2 adds is the claim that the right object is a **Fisher rank**. That is the part the 2026-12-14 sorting showed is not realised by the Phase 1 construction.
- So the D_eff *intuition* is known, and the D_eff *construction* is an unvalidated alternative to a validated published one.

**The lensing analogy (a caution for the owner).** Peach et al. compare their inhomogeneity effect to gravitational lensing only to build intuition. It is not evidence for any link between network dimension and gravity, and the wiki should not cite it as one. This is exactly the vocabulary-stacking pattern flagged in the Fisher–gravity chain.

## Status

**Item 1 DONE 2026-12-14** (owner: "Yes, fold it in"), by `scripts/migrations/peach_fold_in_2026_12_14.py` (`gsw-peach-fold-in-2026-12-14`):
- NET1 added (reference_law);
- Ax2 anchor (`adjacent_concept`, high) and banner;
- a new sense line on the effective-dimension disambiguation page;
- 5 links and 2 domain tags.

All 587 tests pass. M6 was not anchored. Item 3 has not been run.

## Recommendation (owner's decision)

1. **Fold in (Mode A):** add Peach 2022 as a reference entry in the networks domain. Anchor it on **Ax2** as `adjacent_concept` (high confidence: read in full) and, optionally, on **M6**. Banner Ax2's Grounding section: "the concept has a published, validated realisation (Peach 2022); the Fisher-rank realisation does not".
2. **No new conjecture.** Any future D_eff work would start from Peach's relative dimension (and its lineage), not from the gap-position matrix, and would go through both gates first.
3. **Optional, later (Mode B):** a two-hour check of Peach's local dimension on the same tori and random geometric graphs used in Phase 1. Does it give d where the gap rank gives d + 1? That would show the RGG +1 is specific to our construction. It is informative but not urgent.
