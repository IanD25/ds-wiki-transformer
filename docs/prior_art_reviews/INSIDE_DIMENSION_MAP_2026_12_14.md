# Literature map: measuring dimension from inside, and where Fisher fits (2026-12-14)

**Owner request:** "Check the literature."

**Context.** The owner clarified that his D_eff intuition is the *spreading* view: "can you measure dimensionality from inside the system while you are subject to that system", not the *room* view that Phase 1 pursued.

**My unchecked guess, being tested here:** the number of Fisher-distinguishable directions seen by an inside observer scales with the spectral dimension.

**Scope.** Read-only; nothing written to the wiki. Abstract-level unless marked otherwise.

## 1. Sanity check before searching (done in my head; easy to verify)

Take a single observer at one point in flat ℝ^d, watching a diffusing signal from an unknown source arrive over time.
- The arrival curve depends only on the source's **distance**: the heat kernel is radially symmetric.
- So the Fisher information about source position has **rank 1, whatever d is**.

**A single inside point cannot count directions by watching arrivals.** Counting directions from inside needs one of three things:
- (a) the observer's own movement;
- (b) several observers;
- (c) counting modes that decay at different rates.

**The guess as stated is wrong.** §4 checks whether a reformulated version survives.

## 2. What the literature has

| Angle | Source | What it says | Bearing |
|---|---|---|---|
| **(a) Dimension from the walker's own movement** | Burioni & Cassi 2005, *J. Phys. A* 38:R45 ([arXiv:cond-mat/0507142](https://arxiv.org/abs/cond-mat/0507142)), the review of random walks on graphs | Spectral dimension d_s = −2 lim ln P(0,t)/ln t, from the walker's return probability. Local vs average spectral dimension are distinguished. | **The established home of the owner's intuition.** A walker that is subject to the graph measures its dimension with no map and no outside view. (Established) |
| (a), generalised | Kondor, Mátray, Csabai & Vattay 2013, *Physica A* 392:4160 ([arXiv:1308.6075](https://arxiv.org/abs/1308.6075)) | "A generalization of the spectral dimension, that grasps the network's large-scale structure through local observations made by a random walker while traversing the links." No global embedding is needed. Applied to road maps, the Internet and Gowalla. | **Nearly the owner's sentence, in print.** (Abstract) |
| (a), via diffusion peaks | Peach, Arnaudon & Barahona 2022 (NET1; tested in-house 2026-12-14) | Relative / local / global dimension from transient diffusion | Already in the wiki; behaves like dimension where Phase 1 did not |
| (a), in physics | Spectral dimension in causal dynamical triangulations (Ambjørn, Jurkiewicz & Loll 2005, and later work) | A random walker inside a model spacetime finds about 4 dimensions at large scales and about 2 at small | The same inside measurement applied to spacetime. **Not evidence for the Fisher–gravity chain.** |
| **(b, c) Fisher / observability from a single inside point** | Yan, Tsekenis, Barzel, Slotine, Liu & Barabási 2015, *Nat. Phys.* 11:779 ([arXiv:1503.01160](https://arxiv.org/abs/1503.01160)); Pasqualetti, Zampieri & Bullo 2014 ([arXiv:1308.1201](https://arxiv.org/abs/1308.1201)) | Through a single node, control in some directions costs energy that grows exponentially with system size, and Yan et al. give the matching result for observational uncertainty. Pasqualetti: the smallest eigenvalue of the observability Gramian falls exponentially in N/(number of sensors). | The Fisher-type count from one inside point is **small, noise-limited and not a dimension**. More observers are needed. (Abstract) |
| (b) Several observers | The metric dimension of graphs (resolving sets): 2 for 2D grids; at most d for d-dimensional grids, with the exact value open in general | The minimum number of observers who, from distances alone, can pin down any node; used for diffusion-source detection | Counts *observers needed*, a room-type (distance) quantity. Adjacent only |
| **Fisher at a scale, done rigorously** | Chow & Koirala 2026, "The Fisher Metric of the Ricci Flow Heat Kernel", [arXiv:2608.14478](https://arxiv.org/abs/2608.14478) (preprint, Aug 2026) | A Fisher-information metric of the heat kernel, measuring "at a fixed scale, how the pointed heat-kernel measure changes when the base point is moved". It is monotone in scale, satisfies g^F ≤ g, and builds "heat-kernel splitting maps from large eigenvalues of the Fisher endomorphism". | **The closest published form of Ax2's specific claim:** a Fisher matrix of a diffusion, at a scale, whose large eigenvalues pick out directions. But it is the **outside** view (the whole heat-kernel measure), on smooth manifolds, not graphs. (Abstract; preprint) |
| My guess, directly | Searched: Fisher × spectral dimension × Weyl × mode counting | Nothing found that states it. The pieces exist separately. | See §4 |

## 3. What this says about the owner's intuition

1. **"Dimension measured from inside, by something subject to the system" is the spectral dimension.** It is established, with network versions that use only local, link-by-link observations (Kondor 2013) and diffusion versions (Peach 2022). The owner's clarified intuition is a known idea with a mature literature. Verdict: **RESTATEMENT** (Established).
2. **Fisher is not the natural tool for the inside view.**
   - A single inside observer watching arrivals has Fisher rank 1 in isotropic space, and an exponentially ill-conditioned count of modes on networks (Yan 2015).
   - The inside view gets its dimension from a *rate*: how fast the return chance falls. It does not come from counting distinguishable directions.
3. **Fisher is natural for the outside view at a scale,** and that has now been done rigorously (Chow & Koirala 2026, for smooth spaces). This is a useful home for the *Phase 1-style* question, "distinguishable directions at a scale", but it is the room view, not the spreading view.

## 4. My guess, reformulated, and the triviality check

**Reformulated:** "the number of decay modes still visible after time t falls like t^(−d_s/2)".
- **This is not a Fisher result; it is the definition of d_s.** The return probability P(0,t) = Σ_n e^(−λ_n t) |φ_n(0)|² is, up to normalisation, that count. **TRIVIAL (restatement of the definition).**
- The versions that are genuinely Fisher (one observer, finite noise) do not produce a dimension (§2).

**Verdict on the guess:** wrong as first stated; trivial when reformulated. **No new question to log.**

## 5. Recommendation (owner's decision)

- **No conjecture, no new entry needed for the intuition itself.**
  - The wiki has no entry titled for the spectral dimension; it is mentioned in nine entries (BR05 most, then Q2, NET1, X4, X6, C2, H5, P11, URB1). Checked 2026-12-14. A reference entry would give those mentions a home. Burioni & Cassi 2005 is the anchor; Kondor 2013 is a network-measurement method.
  - Chow & Koirala 2026 is a candidate `adjacent_concept` anchor on Ax2 (preprint, abstract only; it should be read first).
- **For the owner:** the primer offered earlier (return probability, walk dimension, the Sierpiński worked example) is the natural next step for understanding rather than building.
