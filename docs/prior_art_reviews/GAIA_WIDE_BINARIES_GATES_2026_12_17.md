# Which analysis choices make or break the Gaia wide-binary gravity signal? Gates (2026-12-17)

**Mode A, gate pass.** Owner request: "Gate the Gaia wide binaries next", the second of five public-astronomy-data candidates offered on 2026-12-17. Not logged as a QR. No wiki entry covers wide binaries or MOND directly (GT02 mentions MOND only through Verlinde's emergent gravity).

## 1. The question, in plain words

Pairs of stars thousands of times farther apart than the Earth and Sun orbit each other in a pull weaker than the acceleration scale where galaxies start to misbehave (MOND's a₀ ≈ 1.2 × 10⁻¹⁰ m s⁻²). MOND predicts these pairs move about 20% faster than Newton allows; dark matter predicts no change. Groups using the same Gaia DR3 catalogue reach opposite verdicts. **The proposed home project:** find which analysis choices (sample cuts, hidden third stars, eccentricity handling, de-projection, the estimator) create or remove the signal, as a "forensics" check on the estimators, then apply it to Gaia DR4.

## 2. Gate 1: prior art

**The search** (2026-12-17): three web searches (one extended), the arXiv API, and ESA's Gaia site. All sources at abstract level.

**Answered: the forensics project has been done, and a pre-registered DR4 protocol already exists.**

| Source | What it shows |
|---|---|
| Banik, Pittordis, Sutherland, Famaey, Ibata & Mieske, *MNRAS* 527, 4573 (2024), arXiv:2311.03436 | 8,611 DR3 pairs within 250 pc, orbits integrated with the Galactic external field, contamination and hidden companions modelled: Newton preferred at 19σ; MOND excluded at 16σ. |
| Hernandez, Chae & Aguayo-Ortiz, arXiv:2312.03162 (2023) | Critical review: two groups find a MOND-like departure, two find Newton; argues the Newtonian-side analyses share design and statistical flaws. |
| Chae, arXiv:2502.09373 (2025) | Bayesian 3D orbit modelling of 312 DR3 pairs with radial velocities: Newtonian at high acceleration; γ = 1.48 (+0.33/−0.23) in the MOND regime. |
| Saglia et al., *A&A* 699, A151 (2025), arXiv:2506.05049 | HARPS radial velocities for 44 pairs; 27% show multiplicity or are unsuitable; the 32 clean pairs are consistent with Newton. |
| Chae, Lee, Hernandez et al., arXiv:2601.21728 (Jan 2026, preprint) | 36 pairs with accurate 3D velocities: γ = 1.60 (+0.24/−0.14), but dominated by two systems moving faster than their Newtonian escape speed; without them the anomaly drops to about 1.5–2σ. |
| Cookson, Banik, El-Badry, Sutherland, Penoyre & Pittordis, *MNRAS* 547, stag342 (2026), arXiv:2602.24035 | A quality framework and checklist: undetected close binaries, chance alignments and bad de-projection **mimic** MOND. Clean sample within 130 pc: no 20% boost; **meta-analysis: the apparent MOND signal shrinks as methodological rigour rises.** |
| Saad & Ting, *Open J. Astrophys.* 9 (2026), arXiv:2603.11015 | Reanalyses Chae's 36 pairs with hierarchical forward modelling: γ = 1.00 (+0.24/−0.19). **Localises the disagreement:** replacing the forward-modelled semi-major axis with a geometric de-projection reproduces Chae's 1.56. |
| Chae & Yoon, arXiv:2607.14450 (Jul 2026, preprint) | Reply: the anomaly survives proper quality control and reasonable multiple-star modelling; the Cookson sample (61 pairs in the relevant regime) is too small to decide. |
| **Boufourou, arXiv:2608.24556 (Aug 2026, preprint, single author)** | **The planned project, done.** A generative model (Keplerian binaries plus hierarchical triples, photocentre and time-averaging effects), validated against Pittordis et al. 2025, feeds synthetic catalogues of known truth to three estimator families. A full-median estimator returns γ = 1.08–1.13 **from purely Newtonian universes** with 20–30% residual triples (the eccentricity–triple coupling manufactures a pseudo-signal); robust estimators return ≤ 1.04 and 1.00, and all recover an injected γ = 1.4 at ≥ 1.26. On Chae's 81,088-pair sample: γ = 1.045 (1.025–1.068); γ = 1.4 rejected at about 16σ. **Freezes a pre-registered protocol for Gaia DR4 on Zenodo**, where statistical error falls below 0.005 and estimator systematics dominate. |
| ESA Gaia DR4 (planned release 2 Dec 2026) | ESA's site now lists DR4 papers, known issues and tools, so DR4 appears to be out; no DR4 wide-binary result was found. |

**State of play.** The weight of the published, peer-reviewed analyses (Banik 2024; Cookson 2026; Saad & Ting 2026) is Newtonian, and two independent groups have now pinned the opposite verdict on specific estimator choices (de-projection; full-median estimators with residual triples). Chae's side disputes this in preprints. DR4 will be decisive, and the main groups plus a pre-registered outside protocol are already positioned for it.

## 3. Gate 2: worth asking

1. **Is the home forensics project still worth doing?** No. Boufourou did it with a validated generative model, and Saad & Ting and Cookson et al. located the same levers independently. A home version would re-derive their findings.
2. **Is running DR4 ourselves worth it?** Only as an independent execution of Boufourou's pre-registered protocol, if its code is public. The DR4 wide-binary analysis is a race among groups with years of pipeline work (hidden-companion vetting, selection functions, epoch astrometry); an outside run would add little and could not be done carefully in weeks. DROP in-house.
3. **Value to the owner.** High as a reading cluster: it is a textbook case of the platform's recurring lesson, an apparent anomaly that tracks estimator choices, here with a pre-registered test about to settle it.
4. **Drift risk: medium.** MOND is adjacent to the owner's gravity interests (emergent gravity; Verlinde in GT02). Two cautions: wide binaries sit in the Milky Way's external field, so MOND's local prediction depends on the external-field effect and interpolating function; and Verlinde's emergent gravity makes a different, contested prediction (GT02's Hossenfelder critique). Neither question is settled by this test alone.

## 4. Verdict

**FOLD (`answered`) for the estimator forensics; DROP in-house for DR4.** The levers are identified (Saad & Ting 2026: de-projection; Boufourou 2026: eccentricity–triple coupling in median estimators; Cookson et al. 2026: quality cuts and contamination), the corrected DR3 answer is near-Newtonian (γ ≈ 1.05), and a pre-registered DR4 protocol is frozen. **Watch items:** the first DR4 wide-binary results, Boufourou's protocol outcome, and Chae–Yoon's reply.

**Labels.** Verdict Supported (abstract level throughout; three of the key sources peer-reviewed). No wiki entries are affected and no labels change. Optional later: a reading note or a reference entry on the wide-binary test once DR4 results land.
