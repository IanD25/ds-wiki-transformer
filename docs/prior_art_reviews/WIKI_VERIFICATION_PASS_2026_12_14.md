# Wiki verification pass: 11 newly obtained full texts (2026-12-14)

**Mode A (curation / grounding).** **APPLIED 2026-12-14** (owner: "Yes, apply them") by `scripts/migrations/verification_pass_2026_12_14.py`, audit ref `gsw-verification-pass-2026-12-14`. It changed:
- 21 text targets in `ds_wiki.db` (18 section banners and 3 P7 `conjectures` fields), original text preserved;
- 7 anchor updates and 4 new anchors in `wiki_history.db`;
- 5 calibration rows, labels unchanged;
- dated notes appended to 12 docs.

All 587 tests pass after the change. Items listed under "Not settled here" were **not** applied.

**Sources.** Ian obtained the full texts at Rutgers–Camden on 2026-12-14. They are stored outside the repo because they are copyrighted: Google Drive, `Saved from Chrome/12.14.26 Papers/`.

**Method.** Four parallel readers each compared one group of papers against the wiki text that cites it (entries, anchor notes, docs). The main session then re-checked every finding marked ERROR or high-confidence against the PDF text. Re-checked items are marked ✔.

**No promotions.** No claim changes label. Every proposed change is a correction, a scope narrowing, an anchor upgrade, or a new anchor.

---

## Summary

| Paper | Wiki use | Outcome |
|---|---|---|
| Kolokotrones et al. 2010, *Nature* 464:753 | C1 canonical; H5, X1 | Data claims correct; scope overstated (mammals only); **X1 curvature prediction has the wrong sign** ✔ |
| Deeds, Savage & Fontana 2011, *JTB* 280:197 | C1 (`cites`, "UNREAD") | Read. It rebuts two of MacKay's three points; the wiki's MacKay row is one-sided |
| Dai et al. 2012, *Science* 336:1175 | EWS2 | **The experiment was stationary replicates at fixed dilution, not a slow drift** ✔ |
| Hastings & Wysham 2010, *Ecol. Lett.* 13:464 | EWS3 | **The key shift occurs with parameters held fixed**; "slowly changing conditions" is the abstract's phrase, not what the body shows ✔ |
| Ashwin et al. 2012, *Phil. Trans. A* 370:1166 | EWS3 canonical; QR-006 docs; QR-006b | Taxonomy correct. **"Classical signals fail for R-tipping" overstates**: Ashwin says "no reason to assume" they work, and some R-tipping cases "may be expected to be predictable" ✔ |
| Fath, Cabezas & Pawlowski 2003, *JTB* 222:517 | EWS6 progenitor ("NOT READ") | **A different object from the index the wiki describes** (speed variation along a noise-free cycle) ✔. The QR-006b benchmark is unaffected (it implements and cites Karunanithi 2008) |
| Mormann et al. 2005, *Clin. Neurophysiol.* 116:569 | QR-006 docs | **Not a "negative result"**: it concludes there is "statistically significant evidence for the existence of a preictal state" ✔ |
| Dakos & Soler-Toscano 2017, *Ecol. Complex.* 32:144 | QR-006b docs | Thin evidence (one realization, no baselines). Closes the open "is this the study?" check: it is not |
| Wu 1982, *Rev. Mod. Phys.* 54:235 | CCA-1c/1b retirement reports | First-order for q > 4 in 2D and the latent heat are correct ✔. **The 2D magnetisation jump is Baxter 1982, not Wu** ✔ |
| Zamir 1998, *IEEE TIT* 44:1246 | P7 / T1 reasoning | The theorem is stated correctly. **P7's untouched fields still assert the falsified claim** ✔. T1's "monotonicity is a theorem" needs scoping |
| Prokopenko et al. 2011, *PRE* 84:041116 | Charter reading list; M0 compilation | Has nothing on spectra or rank, and **says Fisher terms "cannot be defined" at first-order transitions**, so M0's attributions are wrong ✔. It supports the CCA-1c retirement |
| (Machta 2013 citation) | STAT3 anchor 793 | **Note cites "Science 339, 933"; the correct reference is *Science* 342, 604–607** ✔ (the DOI was right) |

---

## 1. Metabolic scaling: Kolokotrones 2010 and Deeds 2011

**1.1 X1 Testable Predictions, item 3: ERROR, wrong sign (high ✔).**
- X1 says the curvature is "predicted by λ increasing systematically with body mass".
- X1's own formula is β = λ·d_f/(d_f+1) + (1−λ). There λ → 1 gives about 0.73 and λ → 0 gives 1, so λ rising with mass makes β *fall* with mass.
- Kolokotrones measured the local slope *rising* from 0.57 to 0.87 (p. 754, Fig. 1b), and 0.57 lies below the formula's floor anyway.
- **Fix:** dated banner: "contradicts the observed sign and range (Kolokotrones 2010); prediction withdrawn as stated".

**1.2 H5 "(b) λ may not be a constant": OVERSTATED (high).**
- With H5's settled endpoints (2/3 at λ = 0, 3/4 at λ = 1), λ rising with mass gives the right *sign*.
- But the range 0.667–0.75 cannot produce 0.57–0.87.
- **Fix:** replace "would reproduce the curvature automatically" with "reproduces the sign but only a fraction of the observed range (0.57–0.87 vs 0.667–0.75)".

**1.3 The "[curvature = λ variation hypothesis]" reference tag on Kolokotrones (H5, X1): MISATTRIBUTION (high).**
- The paper has no λ. Its explanations are body temperature and modified WBE vascular models.
- **Fix:** "[curvature data; the λ reading is the wiki's own]".

**1.4 C1 framing, and the C1 anchor note ("cross-taxon spread … sampling artifact of mass range"): OVERSTATED (high).**
- The paper explains the spread among *mammalian* datasets only (Fig. 2d).
- **Fix:** "among mammalian datasets"; mark any cross-taxon extension as the wiki's extrapolation.

**1.5 C1 "Revised status: curvature in *eutherian* mammals": NOT IN PAPER (medium).**
- The paper says "637 species of mammals" (McNab). **Fix:** "mammals".

**1.6 C1 replication table, "quadratic adds 0.3% of variance": CORRECT, but one-sided (high).**
- The figure comes from the text, not a figure. Add the paper's own framing: it is 7% of the *unexplained* variance, visible in the residuals, and needed to predict the orca and elephant.

**1.7 C1 MacKay row: INCOMPLETE (high).**
- Deeds 2011 replies:
  - curvature lives in b₂, which is scale-invariant (MacKay agrees);
  - MacKay's two-step test is "sub-optimal by construction";
  - curvature survives phylogenetic, temperature, food and habitat controls;
  - the quadratic is a detection device, not a physical model.
- The reply does **not** address MacKay's per-Order (Rodentia) result.
- **Fix:** add the rebuttal and mark the Order point unanswered. "Contested" still stands, because of later reanalyses (Griebeler, Hudson, Packard).

**1.8 H5 "Kolokotrones' own mechanism … a vascular pulsatile-to-smooth flow transition": OVERSTATED (medium-high).**
- Original WBE already contains that transition and predicts *concave* curvature.
- Two modified variants give convex curvature: FH fits "almost as poorly" as the original, and PT "merits further investigation". Both are offered "in principle".
- Also: PT is not an additive two-process decomposition. WBE's implicit sum M = c₀B + c₁B^{4/3} gives *concave* curvature, which undercuts the handover's "sums ⇒ convex" generalisation unless "B is the sum" is specified.
- The older H5 line "Kolokotrones' own proposed mechanism has not been read" is now stale.

**1.9 C1 Griebeler row ("charges Kolokotrones with using R² for model selection"): UNCLEAR (medium).**
- Kolokotrones selects on the significance of b₂ (P = 9.0 × 10⁻¹⁰), the residual plots, and higher-order tests.
- Either Griebeler or the wiki mischaracterises it. Check Griebeler before keeping the wording.

**1.10 C1 "power-law scaling confirmed across 18+ orders of magnitude": consistency flag (medium).** This conflicts with the headline "not a pure power law". It is not cited to these papers.

**Anchors:**
- Kolokotrones → "full text read (main text; SI not read)", keep high, strip the cross-taxon sentence.
- Deeds 2011 → retire the "PAYWALLED AND UNREAD" note; full text read; confidence medium → **high**.

## 2. Early-warning signals: Dai 2012, Hastings & Wysham 2010, Ashwin 2012

**2.1 EWS2 Mathematical Archetype / Constraint Category, "experimentally imposed slow drift … driven slowly towards a threshold": ERROR (high ✔).**
- Dai held replicate populations at fixed daily dilution factors. Indicators came from "an ensemble of at least 46 replicate populations over a span of 5 days".
- **Fix:** "stationary replicate populations at a series of fixed distances from an experimentally mapped fold". Keep "slow, deliberate approach" for Carpenter only.

**2.2 EWS2 Mathematical Form, "return rate → 0, lag-1 AC → 1": OVERSTATED (medium).**
- Dai measured *autocorrelation time* and *return time* increasing. **Fix** the wording.

**2.3 Text removed in the EWS fold-in report (§4 item 4, drafting note line 166) was CORRECT (high).**
- "Allee effect", "cooperative growth" and "diluted" are all in Dai's body text (pp. 1175–1176). They can be restored.

**2.4 Missing caveats on Dai, to add to EWS2 Limits (high):**
- the indicators are ensemble statistics, not single-series rolling windows;
- skewness showed "no systematic change", against EWS1's rising-skewness claim;
- there is no null or false-alarm control.

**2.5 EWS3 on Hastings & Wysham, "illustrate this numerically under slowly changing conditions": OVERSTATED (high ✔).**
- In the key simulation "No parameters were changed" (p. 467); the shift is crisis-induced intermittency at fixed parameters. The other figures vary noise strength.
- Only variance, skew and the spectrum were tested.
- The authors explicitly do not contradict smooth-potential systems (p. 470), and call the size of the no-warning class open.

**2.6 EWS3 Constraint Category, "only bifurcation-induced tipping under slow forcing carries the CSD signature": OVERSTATED (medium-high ✔).**
- Ashwin (p. 1182) says N- and R-tipping "require no change of stability", so there is "no reason to assume" Dakos-type methods work.
- But R-tipping cases reducible to a local bifurcation in a co-moving frame "may be expected to be predictable".
- **Fix:** "… R-tipping predictability is open (Ashwin 2012)".

**2.7 QR-006 map lines 102 and 109, and QUESTIONS_RAISED_LOG line 48 ("CSD fails … through noise- or rate-induced tipping … nucleation out of a metastable state"; "blind to N- and R-tipping"): ERROR for the R-tipping part (high ✔).**
- R-tipping is deterministic and needs no fold or metastability; nucleation applies to N-tipping only.
- **Fix:** dated banners.

**2.8 M3 Type VI ("R-tipping, rate-dependent damage — reperfusion injury"), with EWS3 as the term's source: NOT IN PAPER (high).**
- Ashwin's R-tipping is a failure to track a moving equilibrium. **Fix:** label it a DS-internal analogy.

**2.9 QR-006b pre-registration §2.2 / amendment A11 ("not in Ashwin et al. 2012"): PARTLY ERROR (high).**
- The S5(a) vector field is Ashwin's Eq. (3.1) with μ = 1, and r_c = μ comes from Eq. (3.3). Only the tanh ramp comes from Ritchie & Sieber.
- **Provenance inconsistency:** the pre-registration says Ashwin was "not read in full", A11 says "full text read", and anchor 941 says abstract plus front matter.
- **Fix:** a dated note on the pre-registration. The results are unaffected.

**2.10 QR-006b strata definitions: CORRECT.**
- S4 = N-tipping and S5 = R-tipping (strictly, noise-assisted R-tipping, which Ashwin allows).
- The S5 rationale "no slowing down to detect" is slightly overstated. In the co-moving frame, deviations can slow as the rate nears critical; the restoring-rate baseline is consistent with this. The INCONCLUSIVE verdict is unaffected.

**Anchors:**
- 940 (Dai) → full text (supplement not read), medium → **high**.
- 942 (Hastings & Wysham) → full text, medium → **high**.
- 941 (Ashwin) → full text; record the 2013 correction (Hobbs et al., *Phil. Trans. A* 371:20130098, doi 10.1098/rsta.2013.0098, which withdraws Eq. 2.10 and revises the §2b bound; the wiki uses neither).

## 3. Fisher-information index and the seizure literature: Fath 2003, Mormann 2005, Dakos & Soler-Toscano 2017

**3.1 EWS6 lineage: OVERSTATED (high ✔).**
- Fath 2003's index is computed along a *deterministic periodic* steady-state orbit: p(s) ∝ 1/speed (Eq. 6), I = (1/T)∫R″²/R′⁴ dt (Eq. 9).
- It measures speed variation along the cycle. Its derivatives come analytically from the model ODEs, with no noise.
- The ergodic-mean / s = y − ⟨y⟩ form the wiki describes starts with Karunanithi 2008.
- **Fix:** add the lineage sentence. "Earlier work computed I from time derivatives of the series" becomes "of the state trajectory, analytically from the model ODEs (2003)".
- Fath also says the theory is "not well defined for transient dynamics" and proposes a detector *during* transients, not a leading indicator. Correct QR-006 map §A's "proposed as early or better warning" accordingly (medium).

**3.2 "The Fisher index tracks variance" (QR-006b results doc and CLAUDE.md): OVERSTATED on our own data (medium-high ✔).**
- In S2 (α-stable noise), the Fisher index AUC is 0.791 against variance 0.674 (`data/reports/qr006b/results.json`).
- The pre-registration (A5) itself says the estimator "is not an estimator of 1/σ²".
- **Fix:** "tracks dispersion (near-ties with variance in S1 and S3; not in S2)".
- **The QR-006b verdict is unchanged:** MAD beat it in S2 (0.890), so no information indicator won.
- Minor: the pilot report credits the 1/σ² identity to Eason 2014. Eason reports correlations; the identity is the wiki's own derivation.

**3.3 The benchmark's I5 is not mislabelled.** It implements the Karunanithi / Ahmad 2016 estimator and cites Karunanithi. Only the EWS6 lineage sentence conflates the two objects.

**3.4 Mormann 2005 called a "seizure-prediction negative result" / "prior for NO": OVERSTATED (high ✔).**
- It is negative on nonlinear superiority and on earlier claims, but it concludes "statistically significant evidence for the existence of a preictal state" (p. 581).
- An information-type measure (surrogate-corrected Lempel–Ziv complexity) ranked among the top univariate performers.
- The secondary summary ("decorrelation time separated; correlation dimension, Lyapunov exponent and energy did not") is an **ERROR**: D* was significant in two schemes, and energy fell preictally. **Fix:** delete it, with a banner.
- "A nonlinear statistic must beat variance" is McSharry's criterion, not Mormann's.

**3.5 Dakos & Soler-Toscano 2017.**
- Quasi-static sweep, single realization, no AC1/variance comparison, no null, no ROC.
- The trend reverses under a different binarization, and the spatial results are non-monotone.
- "Decreased before all ecological transitions" is the abstract's wording, but overstated against the body.
- It closes QR-006b §8.3 / gap 1: it is not a matched-false-alarm comparison.

**Anchors and fold-ins:**
- 949 (Fath) → full text; medium → **high**; add the "different object from Karunanithi" note.
- Mormann and Dakos have no anchors. They are fold-in candidates only after Gates 1 and 2. Mormann has moderate value, framed as mixed; Dakos has low value.

## 4. Potts, Fisher DPI and Fisher-at-criticality: Wu 1982, Zamir 1998, Prokopenko 2011

**4.1 Wu: first-order for q > 4 in 2D, and the latent heat: CORRECT (✔ p. 256–257, Eq. 5.15).**
- This also closes the CCA-1b report's "venue not checked" item for Baxter 1973a (*J. Phys. C* 6, L445; doi 10.1088/0022-3719/6/23/005, Crossref-checked).

**4.2 CCA-1c report §1.2/§3.2 and its calibration row, "discontinuous order parameter (Wu 1982)": OVERSTATED attribution (high ✔).**
- For 2D, Wu derives the *energy* discontinuity. The order-parameter jump appears only in Wu's mean-field section.
- The 2D magnetisation discontinuity is **Baxter 1982, *J. Phys. A* 15:3329–3340, doi 10.1088/0305-4470/15/10/035** (Crossref-checked).
- **Fix:** a dated note in the report and a calibration-row correction under a `-wu-attribution` sub-ref. The label is unchanged.

**4.3 A better anchor for identity I2.** Wu Eq. (1.14), p. 237: the long-range two-point function tends to (q−1)(m₀/q)², which in the code's χ convention is (q−1)m₀². That is exactly λ₁ ≈ N(q−1)⟨M²⟩. Cite it in the CCA-1c report.

**4.4 q = 5 "jump": OVERSTATED (medium).**
- Wu Eq. (5.15) gives a latent heat that vanishes with an essential singularity as q → 4⁺, so at L ≤ 32 the q = 5 "discontinuity" is plausibly finite-size rounding.
- The reduction (I1, I2) is unaffected.
- **Fix:** add a limitation: the discontinuity is resolved only for q = 7 and 10.

**4.5 Zamir: the DFIG report's statement of the theorem is CORRECT (✔ Eq. 6–7, Lemma 3).**
- Close the "to verify" flag. The QR-001 map can drop "Loewner form inferred".
- Rank non-increase follows in one line from the matrix inequality; Zamir doesn't state it.

**4.6 P7: ERROR, stale unbannered text (high ✔).**
- P7's `sections` text still says "Phase 1 confirmed monotonicity on tori".
- These `conjectures` fields carry no 2026-10-19 banner: `phase1_results` ("non-increasing … rank drops only …"), `critical_gaps` ("DPI guarantee applies to rank") and `would_kill` ("… contradicting the Data Processing Inequality").
- Only `claim` is bannered. A recomputed-graph result cannot contradict the DPI.
- **Fix:** dated banners on all four, with the original text preserved.

**4.7 T1, "monotonicity is a theorem (Zamir 1998), so there is nothing left to test": OVERSTATED (medium-high).**
- That is true for the score-based Fisher information of a differentiable family.
- The Phase 1 matrix is an uncentred finite-difference analogue that Zamir does not cover, even under a θ-free kernel.
- **Fix:** add the scope clause. Also add the θ-independent-kernel condition to T1's "What's Established".

**4.8 Prokopenko 2011.**
- **What it shows:**
  - for Gibbs families, F = Hessian of free entropy = covariance of collective variables;
  - F_hh ∝ susceptibility and F_TT ∝ specific heat;
  - the diagonal elements diverge at **second-order** points.
- **What it does not contain:** "For first-order phase transitions, the Fisher information terms cannot be defined" (✔). Its experiments are random Boolean networks, with a per-node finite-difference scalar. There is nothing on spectra, eigenvalues, rank or participation ratio.
- **M0 compilation lines 25, 37 and 62: NOT IN PAPER (high).** They credit Prokopenko with first-order vs continuous discrimination, scalar-curvature divergence, and consistency with P8's "SV degeneracy swap". **Fix:** inline dated banners; M0's addendum softened these, but the lines are unmarked.
- **CCA-1c retirement: supported, not pre-empted.** The uniform-direction Rayleigh quotient of the per-site Fisher matrix is Prokopenko's F_hh, the order-parameter response.
- **EWS6 / QR-006b:** a different object (information about a control parameter vs shift-invariant information from one trajectory). The verdict is unaffected.
- **Minor:** the wiki says "Prokopenko-Lizier 2011"; there are four authors.

**New anchors proposed:**
- Zamir 1998 → **T1** `canonical_authority`, high.
- Prokopenko 2011 → **IT10** `adjacent_concept`, high; **IT05** `cites`, high; **BR04** `adjacent_concept`, medium.
- Baxter 1982 → the CCA-1c calibration source.
- Not on STAT3, P5–P8 or EWS6.

## 5. STAT3 anchor 793

- The note reads "Machta 2013 Science 339, 933". The paper (page header 604) and its DOI 10.1126/science.1238723 are **Science 342, 604–607** ✔.
- **Fix:** correct the note text (citation only; the link was right).

---

## Not settled here (owner or follow-up)

1. **Griebeler's critique** (item 1.9): read Griebeler before keeping the wording.
2. **The "sums ⇒ convex" generalisation** in the scaling handover (item 1.8). It holds only if B is the sum, and WBE's implicit sum gives concave. This needs a scoping note, and it bears on H5's two-process story.
3. **Mormann and Dakos fold-ins:** only after Gates 1 and 2.
4. **The CLAUDE.md status line** "the Fisher index tracks variance" should be updated once the correction is approved.

## Counts

Across 12 sources, about 30 findings:
- 8 errors (✔);
- about 15 overstatements or incomplete statements;
- 1 citation error;
- 6 anchor upgrades;
- 6 proposed new anchors.

No label changes.

New drift-tag candidates:
- `abstract-phrase-as-finding`: the abstract's summary was taken as the body's result. Applies to Hastings & Wysham and Dakos.
- `lineage-conflation`: a later reinterpretation credited to the progenitor. Applies to Fath → Karunanithi, and Wu → Baxter.
