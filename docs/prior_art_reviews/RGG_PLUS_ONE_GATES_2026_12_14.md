# Gates: the "+1" of the gap-position matrix on random geometric graphs (2026-12-14)

**Owner request:** "Gate the RGG anomaly." Both gates are run below. Read-only: nothing was written to the wiki databases.

**Verdict: FOLD (`known-estimator-artefact`, a new tag).** The anomaly belongs to a known class: spectral estimates of dimension pick up extra directions that are nonlinear functions (harmonics) of the true d coordinates, or that come from graph-metric distortion. The specific mechanism here is not identified (Speculative). An optional test, costing about an hour, would settle it but would change no label.

**By-product:** Peach, Arnaudon & Barahona 2022 (*Nat. Commun.* 13:3088) is unanchored prior art for the wiki's *whole* D_eff concept (Ax2): a local, scale-dependent dimension of network nodes defined from diffusion relative to a source node. It is recommended for a fold-in (§5).

## 1. The question, in plain words

The glossary sense is [[g:fisher_information_gap_position]].
- **Construction:** on a periodic random geometric graph (RGG) in d dimensions, each vertex's neighbours define finite-difference "scores" from exponential hop-distance distributions.
- **Observation:** the matrix of their second moments has its largest singular-value gap after **d + 1** values, not d. This holds for 83% of vertices in 2D and 71% in 3D, and it survives centring (DFIG reduction test §2.3).
- **Question:** *Why d + 1?*

**What is already known (DFIG report §2.3, post-hoc, no claim rests on it):**
- The top d modes are mostly the neighbours' displacement directions.
- In 2D the extra mode is roughly the "all neighbours in phase" (radial) combination, |cos| 0.81. In 3D it is not (0.36).
- It is not the neighbours' Euclidean distance (|corr| ≈ 0.2), and only weakly tied to degree.

## 2. Gate 1: prior art

Four search angles: the obvious one (Fisher matrix on graphs), and three adjacent fields (manifold learning, intrinsic-dimension estimation, RGG metric geometry).

| Angle | Finding | Bearing |
|---|---|---|
| This exact object | None. The matrix is a project-internal construction (`internal_constructions`, 2026-12-14); nobody else computes it. | The absence is explained (§3, test 2) |
| Manifold learning | **Dsilva, Talmon, Coifman & Kevrekidis 2018**, *Appl. Comput. Harmon. Anal.* 44:759 ([arXiv:1505.06118](https://arxiv.org/abs/1505.06118)). "Repeated eigendirections" are inherent to Laplacian-based embeddings: higher eigenvectors are often harmonics of earlier ones. They propose local linear regression to detect and remove them. | **The same class of artefact:** an extra spectral direction that is a nonlinear function of the true coordinates. Directly suggests a test (§4) |
| Intrinsic-dimension estimation | Curvature and nonlinearity bias local PCA upwards (Gilbert & O'Neill, CA-PCA, [arXiv:2309.13478](https://arxiv.org/pdf/2309.13478); Bi & Lafaye de Micheaux 2025, [arXiv:2510.15141](https://arxiv.org/html/2510.15141v2)). No source claims exactly +1. | The same class (second-order terms inflate linear dimension counts) |
| RGG metric geometry | Hop distance ≥ Euclidean/r, and ≤ K·Euclidean/r w.h.p. (Díaz, Mitsche, Perarnau & Pérez-Giménez 2016, *Adv. Appl. Prob.*, [arXiv:1404.4757](https://arxiv.org/abs/1404.4757)). Hop distance is a quantised, distorted version of Euclidean distance. | The first suspect named in the DFIG report: quantisation gives a radial "sawtooth" term common to all neighbours |
| Fisher information on graphs | Fisher information along graph heat flow (monotonicity results), and Fisher matrices of absorbing random walks (rank one per seed). Neither addresses dimension. | Not the same object |
| Network dimension (by-product) | **Peach, Arnaudon & Barahona 2022**, *Nat. Commun.* 13:3088, doi [10.1038/s41467-022-30705-w](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9163155/): relative, local and global dimension of network nodes from the transient diffusive response to a source node; scale-dependent. | **Prior art for Ax2 / D_eff as a concept**, not for the +1 (§5). Abstract-level only so far |

**Gate 1 verdict: ADJACENT.** The exact artefact is unreported (the object is internal), but its class is well known: harmonic or repeated eigendirections, and nonlinearity bias in dimension estimates. Gate 2 follows.

## 3. Gate 2: is it worth asking?

1. **Triviality.** No clean five-minute derivation was found. Two candidate mechanisms, both Speculative:
   - **(M1) Hop-count quantisation.** h(v₀,u) − h(w_j,u) ∈ {−1, 0, +1}. Its average over v₀'s neighbours depends on where u falls relative to v₀'s hop shells, which gives a radial term in u common to all neighbours: an in-phase mode. On lattices the symmetric neighbour set cancels most of it. This fits the 2D diagnostic (in-phase, |cos| 0.81) but not 3D (0.36).
   - **(M2) Broken inversion symmetry.** Lattice neighbour sets are symmetric under w → −w, which suppresses even-order (quadratic) terms. RGG neighbour sets are not, so one second-order harmonic joins the top group. Dsilva's class.
   - Neither is "obvious from a known result" without a test.
2. **Absence.**
   - (a) Wrong words: checked across three adjacent vocabularies; the class is found under "repeated eigendirections" and "curvature bias".
   - (b) and (c): the class is folklore in manifold learning. An expert would answer in a line (test 4).
   - (e) Nobody uses this estimator, so nobody would report its artefacts.
   - Not (f) or (g).
3. **Well-posed, premise and scope.**
   - Well-posed now that the sense is pinned ([[g:fisher_information_gap_position]]).
   - The premise is true (reproduced on fresh graphs).
   - Not vacuous. Scoped to periodic RGGs at σ = 2–3.
4. **The expert's likely one-line reply:** *"An extra eigen-direction in a spectral dimension estimate on a random geometric graph is the usual harmonic or nonlinearity artefact, or hop-metric distortion. Regress it on the first d modes and it will go away."* The evidence is Dsilva 2018 and the CA-PCA literature.
5. **Should it be asked?**
   - **Would either answer change anything?** No label moves either way:
     - "Artefact X" closes an open item and confirms that the gap rank does not measure dimension on RGGs. That is already the conclusion: P5 is Speculative, and Ax2 is bannered.
     - "Not an artefact" would still not rescue D_eff as a Fisher dimension, because the object is not a Fisher matrix.
   - **Decidable?** Yes, cheaply (§4).
   - **Worth it?** Low value compared with G3 (scaling mechanisms) or the Peach fold-in.

**Gate 2 verdict: FOLD** (`known-estimator-artefact`). Record the anomaly as an instance of a known class, with the mechanism unidentified. Nothing is filed as an open question.

## 4. Optional closure test (about an hour; pre-register before running)

Each prediction would discriminate between the mechanisms if the owner wants the item closed:
- **Honeycomb lattice** (d = 2; neighbour set *not* inversion-symmetric, all steps equal length, exact hop metric): M2 predicts gap rank 3. M1 predicts 2, because there is no hop-shell disorder.
- **The RGG with Euclidean distance in place of hop distance** in p_v: M1 predicts the +1 disappears. M2 predicts it stays.
- **Dsilva's local-linear-regression test** on the (d+1)-th mode: if the mode is well predicted by the first d (small residual), it is a harmonic, which settles the class directly.

## 5. By-product: Peach et al. 2022 and the D_eff concept

- Ax2 defines D_eff as the rank of a Fisher matrix at an observation scale. The 2026-12-14 sorting of the owner's intuition is "dimension = distinguishable directions at a given scale".
- Peach, Arnaudon & Barahona 2022 define **local, scale-dependent dimensions of network nodes** from diffusion relative to a source. They apply them to protein flexibility, allostery, epidemic spreading, neuronal, trade and social networks, and ocean flows.
- This is the closest published home for the D_eff *idea* on networks, and it is not in the wiki.
- **Recommended:** read the full text (open access, PMC9163155), then a Mode A fold-in as a reference entry with an anchor on Ax2 (relationship to be decided after reading: likely `adjacent_concept` or `reframing_of`). Gates apply.

## Sources

- [Dsilva et al. 2018 (arXiv:1505.06118)](https://arxiv.org/abs/1505.06118)
- [CA-PCA, Gilbert & O'Neill (arXiv:2309.13478)](https://arxiv.org/pdf/2309.13478)
- [Bi & Lafaye de Micheaux (arXiv:2510.15141)](https://arxiv.org/html/2510.15141v2)
- [Díaz et al. 2016 (arXiv:1404.4757)](https://arxiv.org/abs/1404.4757)
- [Peach, Arnaudon & Barahona 2022 (PMC9163155)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9163155/)
