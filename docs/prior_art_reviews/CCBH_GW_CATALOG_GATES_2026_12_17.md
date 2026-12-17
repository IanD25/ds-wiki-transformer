# Testing black-hole cosmological coupling with the newest gravitational-wave catalog: gates (2026-12-17)

**Mode A, gate pass.** Owner request: "Black-hole coupling", the first of five public-astronomy-data candidates offered on 2026-12-17. Bears on wiki entries GT11 (Farrah–Croker coupling), P17 and P23. Not logged as a QR.

## 1. The question, in plain words

If black holes gain mass as the universe expands (mass ∝ a^k, with k = 3 the value needed for them to act as dark energy), then black holes that merged long after they formed should be heavier, and should have had their spins diluted, compared with what was born. Does the newest gravitational-wave catalog allow k = 3? The proposed home project: rerun the Amendola et al. (2024) style test, which used the older GWTC-3 catalog, on the current public LVK catalog.

**What this does and does not test.** It tests GT11's k for stellar-mass black holes. It does not test P17's specific bridge (k equals the Fisher effective dimension D_eff), which rests on P5, now Speculative with its support reduced to a textbook fact (2026-10-19).

## 2. Gate 1: prior art

**The search** (2026-12-17): five web searches (two extended) and the arXiv API. Read in full: Wu, Sun & Li 2026. Abstract level: the rest.

**Answered, two weeks ago, with a newer catalog than the one we planned to use.**

| Source | What it shows |
|---|---|
| LVK, GWTC-5.0 (arXiv:2605.27225, 26 May 2026; submitted) | The current cumulative catalog: 390 events through O4b (161 new). Open data. Supersedes GWTC-4.0. |
| **Wu, Sun & Li, arXiv:2612.06749 (4 Dec 2026, preprint; read in full)** | **The planned project, done.** Hierarchical Bayesian population analysis of 259 binary-black-hole mergers from GWTC-5.0 (69 from O1–O3, 190 from O4a/O4b), with detection selection, masses, spins and redshifts, and gas accretion allowed as a rival source of growth. Adding O4 lowers the **95% upper limit on k from about 1.74 to about 0.48**; posterior median k = 0.22 (68%: 0.09–0.37). Prior k ∈ [0, 3]. |
| Amendola, Rodrigues, Kumar & Quartin, *MNRAS* 528, 2377 (2024) | The GWTC-3 test the wiki already cites: 2σ upper limits k < 2.1 (or < 1.1 with the corrected delay time), about 3σ tension with k = 3. |
| GWTC-4.0 population paper (LVK 2025) and a dedicated *PRD* evolution test | No evidence that the black-hole mass spectrum shifts with redshift at current sensitivity, which is what coupling would produce. |
| Lacy, Engholm, Farrah & Ejercito, *ApJL* 961 (2024), arXiv:2312.12344 | Supermassive black holes: the mass-density budget gives 0 < k ≲ 2 with standard local densities; k = 3 survives only if the pulsar-timing background implies a much higher density. |

**How robust is the 0.48?** Model-dependent, and a preprint:
- It assumes coupling adds mass without adding spin (from Ghodla et al. 2023), so coupling dilutes spin. Spins carry much of the constraint: moving k from 0.125 to 0.75 lowers the log-likelihood by about 20.3 with spins, and still by about 8.7 without them. So masses and redshifts alone already strongly disfavour moderate coupling.
- It assumes a power-law delay between birth and merger, black holes born at least 1 Gyr after the Big Bang, and a particular birth-mass function. A coupling advocate could contest those.
- It reports an upper limit, not the significance at which k = 3 (or k = 1) is excluded. Within this model both lie well above the 95% limit.

## 3. Gate 2: worth asking

1. **Is the in-house version still worth doing?** No. Rerunning it would reproduce a two-week-old analysis on the same public data (gigabytes of posterior samples plus the selection injections), with a home-built population model less careful than theirs.
2. **Is there a narrower open edge?** A model-light check without the spin assumption is partly answered by their own mass-only likelihood comparison. The remaining disputes are about population-model assumptions, which needs a population-inference specialist, not a weekend.
3. **Value to the owner.** High as a reading item: it is the most direct current answer to whether stellar-mass black holes couple at k = 3, and it bears on three wiki entries.
4. **Drift risk: low for the test itself.** The tension between "stellar-mass k ≲ 0.5" and Farrah's "supermassive k ≈ 3" is exactly P23's Prediction 1 (one universal k). Resist rescuing it by letting k depend on mass after the fact; P23 lists that as a kill condition.

## 4. Verdict

**FOLD (`answered`).** The test was run on GWTC-5.0 by Wu, Sun & Li (preprint, 4 Dec 2026): k < 0.48 at 95% within a population model that allows gas accretion. No in-house residue worth the compute; DROP. Watch item: the published version, and any reply from the Croker–Farrah group.

**Wiki follow-up (applied 2026-12-17, owner: "Add the notes"; `scripts/migrations/ccbh_gw_catalog_notes_2026_12_17.py`, audit_ref `gsw-ccbh-gw-gates-2026-12-17`).** Dated notes and one anchor each (P17's as `contradicts`): Dated notes on GT11, P17 and P23 citing Wu, Sun & Li 2026, with an anchor (preprint, medium confidence):
- **GT11:** the GW constraint tightens from k < 2.1 (GWTC-3) to k < 0.48 (GWTC-5.0, 95%, model-dependent).
- **P17:** its kill condition reads "independent k measurement yields k ≠ 3 at >3σ from non-elliptical-galaxy channel". This is such a channel and puts k = 3 far outside the 95% interval, but the paper does not state a significance for k = 3, and it is unreviewed. **Whether to relabel P17 is the owner's call**; my recommendation is a note now and a label review when it is published or a k = 3 exclusion level is available.
- **P23:** Prediction 1 (a universal k across black-hole masses) is now in sharper tension: stellar-mass k ≲ 0.5 against Farrah's supermassive k ≈ 3. Also k = 1, the Cadoni regular-black-hole value, lies above the 95% limit in this model.

**Labels.** Verdict Supported (key source read in full; preprint). No labels change in this pass.
