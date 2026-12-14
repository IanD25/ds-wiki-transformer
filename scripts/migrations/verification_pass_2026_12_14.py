"""
Verification pass: corrections from 11 newly obtained full texts. 2026-12-14
(audit_ref gsw-verification-pass-2026-12-14). Mode A: corrections, scope narrowing, anchor upgrades and new
anchors only. No promotions and no label changes. Owner-approved 2026-12-14 ("Yes, apply them").

WHY
---
Ian obtained the full texts at Rutgers–Camden on 2026-12-14. Four parallel readers compared them against the wiki,
and the main session re-checked every ERROR against the PDFs.
Report: docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md (section numbers below refer to it).

WHAT THIS DOES
--------------
1. sections (ds_wiki.db): dated CORRECTION/NOTE banners appended after the text; the original text is unchanged.
2. conjectures (ds_wiki.db): P7 phase1_results / critical_gaps / would_kill gain banners (label unchanged, Falsified).
3. external_anchors (wiki_history.db):
   - notes appended and confidence raised where the full text now supports it (900, 902, 940, 941, 942, 949);
   - the citation in anchor 793's note corrected;
   - four anchors added (Zamir 1998 on T1; Prokopenko et al. 2011 on IT10, IT05, BR04).
4. confidence_calibration (wiki_history.db): append-only rows, labels unchanged, for C1, H5, X1, P7 and CCA-1c.
5. docs: a dated verification-pass note appended to the end of each affected doc.

SAFETY
------
Dry run by default; --apply writes. Idempotent: a target already carrying the audit_ref is skipped. Every check
string must occur exactly once in a pending target. Writes are read back afterwards.

Run:  python3 scripts/migrations/verification_pass_2026_12_14.py
      python3 scripts/migrations/verification_pass_2026_12_14.py --apply
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-verification-pass-2026-12-14"
D = "2026-12-14"
REPORT = "docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md"


def banner(body, kind="CORRECTION", tail="The text above is unchanged."):
    return f"\n\n> **{kind} {D} (`{AUDIT_REF}`).** {body} *{tail}* (Report: `{REPORT}`.)"


KOLO = "Kolokotrones et al. 2010 (Nature 464:753)"

# (entry_id, section_name, [check strings], banner text)
SECTIONS = [
    ("X1", "Testable Predictions", ["increasing systematically with body mass"],
     banner("Item 3 has the wrong sign. Under this entry's formula β = λ·d_f/(d_f+1) + (1−λ), λ → 1 gives β ≈ 0.73 and "
            "λ → 0 gives β = 1, so λ rising with body mass makes the local exponent *fall* with mass. " + KOLO +
            " measured it *rising*, from 0.57 to 0.87 (p. 754, Fig. 1b), and 0.57 lies below the formula's floor. "
            "Item 3 is withdrawn as stated. (H5's later endpoints, 2/3 to 3/4, fix the sign but not the range; see "
            "H5.)")),
    ("X1", "Key References", ["[Curvature = $\\lambda$ variation hypothesis]"],
     banner("Misattribution: Kolokotrones et al. 2010 contains no λ. Its explanations are body temperature and "
            "modified WBE vascular models. Read the tag as 'curvature data; the λ reading is the wiki's own'.")),
    ("H5", "References", ["[curvature = $\\lambda$ variation hypothesis]"],
     banner("Misattribution: Kolokotrones et al. 2010 contains no λ. Its explanations are body temperature and "
            "modified WBE vascular models. Read the tag as 'curvature data; the λ reading is the wiki's own'.")),
    ("H5", "What's Conjectured",
     ["would reproduce the curvature automatically", "Kolokotrones' own mechanism has since been read",
      "Kolokotrones' own proposed mechanism has not been read"],
     banner("Three corrections from the full text of " + KOLO + ". "
            "(1) With the settled endpoints (2/3 at λ = 0, 3/4 at λ = 1), λ rising with mass gives the right sign, but "
            "the range 0.667–0.75 cannot reproduce the measured 0.57–0.87. 'Would reproduce the curvature "
            "automatically' should read 'reproduces the sign but only part of the observed range'. "
            "(2) The pulsatile-to-smooth transition is already in original WBE, which predicts *concave* "
            "curvature. Kolokotrones offers two modified variants 'in principle': FH fits 'almost as poorly' as "
            "WBE, and PT 'merits further investigation'. So it is not an asserted mechanism. PT is also not an "
            "additive two-process decomposition, and WBE's implicit sum M = c₀B + c₁B^{4/3} gives concave curvature, "
            "so the 'sums ⇒ convex' resolution in (c) holds only if B is the sum. "
            "(3) The sentence 'has not been read' is now stale: the paper was read in full on " + D + ".")),
    ("C1", "What's Established", ["cross-taxon spread", "eutherian", "0.3%", "Griebeler", "18+ orders"],
     banner("Corrections from the full texts of " + KOLO + " and its reply to MacKay (Deeds, Savage & Fontana 2011, "
            "JTB 280:197). "
            "(1) Kolokotrones explains the exponent spread among *mammalian* datasets only (Fig. 2d). Any "
            "cross-taxon reading is the wiki's extrapolation. "
            "(2) 'Eutherian' is not in the paper, which uses 637 species of mammals (McNab). "
            "(3) The 0.3% figure is from the text, not a figure. It is 7% of the unexplained variance, visible in "
            "the residuals, and the authors say it is needed to predict the orca and elephant. The 0.57–0.87 range "
            "is the temperature-corrected fit on 447 species. "
            "(4) The MacKay row is one-sided. Deeds et al. 2011 reply that curvature lives in b₂, which is "
            "scale-invariant (MacKay agrees). They also say MacKay's two-step test is 'sub-optimal by "
            "construction', that curvature survives phylogenetic, temperature, food and habitat controls, and that "
            "the quadratic is a detection device, not a physical model. The reply does not address MacKay's "
            "per-Order (Rodentia) result. 'Contested' stands because of the later reanalyses. "
            "(5) The Griebeler row says Kolokotrones selected models by R². In fact, Kolokotrones selects on the "
            "significance of b₂ (P = 9.0 × 10⁻¹⁰), the residual plots, and a test that higher-order terms add "
            "nothing. Check Griebeler before relying on that row. "
            "(6) 'Power-law scaling confirmed across 18+ orders' sits uneasily with Kolokotrones' headline that "
            "the mammalian relation is 'not a pure power law'.", tail="The text above is unchanged; label unchanged.")),
    ("EWS2", "What It Claims", ["slow, deliberate"],
     banner("Dai et al. 2012 (Science 336:1175), now read in full, was not a slow approach. Replicate populations "
            "were held at fixed daily dilution factors, at a series of distances from an experimentally mapped "
            "fold. The indicators are ensemble statistics over 'at least 46 replicate populations over a span of 5 "
            "days', not single-series rolling windows. So 'slow, deliberate approaches' holds for Carpenter et al. "
            "only. Caveats the full text adds: skewness showed 'no systematic change'; there is no null or "
            "false-alarm control; and the yeast model's mechanism (a strong Allee effect from cooperative sucrose "
            "breakdown, with daily dilutions) is in the body, so the wording removed in the 2026-10 fold-in can be "
            "restored.")),
    ("EWS2", "Mathematical Form", ["return rate"],
     banner("Dai et al. measured autocorrelation time and return time *increasing* (and the coefficient of "
            "variation and SD rising). 'Return rate → 0, lag-1 AC → 1' is the theory's limit, not what the "
            "experiment reports.", kind="NOTE")),
    ("EWS2", "Constraint Category", ["driven slowly"],
     banner("For Dai et al. 2012 the system was not driven: replicates were held at fixed dilution factors and "
            "compared across distances from the fold. 'Driven slowly' applies to Carpenter et al. only.")),
    ("EWS2", "Mathematical Archetype", ["slow drift"],
     banner("No control parameter was drifted in Dai et al. 2012; populations sat at fixed dilution factors. "
            "'Imposed slow drift' applies to Carpenter et al.'s lake manipulation only.")),
    ("EWS3", "What It Claims", ["slowly changing conditions"],
     banner("Hastings & Wysham 2010 (Ecol. Lett. 13:464), now read in full. 'Slowly changing conditions' is the "
            "abstract's phrase. In the key simulation 'No parameters were changed' (p. 467): the shift is "
            "crisis-induced intermittency at fixed parameters, and the other figures vary noise strength. Only "
            "variance, skew and the power spectrum were tested. The authors explicitly do not contradict "
            "smooth-potential systems (p. 470), and call the size of the no-warning class open.")),
    ("EWS3", "Constraint Category", ["only bifurcation-induced"],
     banner("This overstates Ashwin et al. 2012. Ashwin et al. say N- and R-tipping 'require no change of "
            "stability', so there is 'no reason to assume' Dakos-type methods work. They add that R-tipping cases "
            "reducible to a local bifurcation in a co-moving frame 'may be expected to be predictable' (p. 1182). "
            "Read: 'CSD is guaranteed only for B-tipping through a local bifurcation under slow forcing; for "
            "R-tipping, predictability is open.'")),
    ("M3", "How the Framework Uses It", ["Type VI (R-tipping, rate-dependent damage — reperfusion injury)"],
     banner("Ashwin et al. 2012 (the R-tipping source, EWS3) define R-tipping as a failure to track a moving "
            "equilibrium. Hysteresis, damage and biomedicine do not appear. 'Type VI' is a DS-internal analogy, "
            "not Ashwin's concept.", kind="NOTE")),
    ("EWS6", "What It Claims", ["Earlier work computed I from first and second time derivatives"],
     banner("Fath, Cabezas & Pawlowski 2003 (JTB 222:517), now read in full, compute a *different object*. Their "
            "index is the Fisher information of the time-in-state density along a deterministic periodic "
            "steady-state orbit (p(s) ∝ 1/speed, Eq. 6; I = (1/T)∫R″²/R′⁴ dt, Eq. 9). It measures how much the speed "
            "varies along the cycle. The derivatives come analytically from the model ODEs, with no noise and "
            "non-overlapping 48-month windows. The ergodic-mean / s = y − ⟨y⟩ form described above starts with "
            "Karunanithi 2008. Fath call the theory 'not well defined for transient dynamics' and propose a "
            "detector *during* transients, not a leading indicator. They also report the index rising as well as "
            "falling. The QR-006b benchmark is unaffected: it implements and cites the Karunanithi / Ahmad "
            "estimator.")),
    ("EWS6", "Mathematical Form", ["ergodic mean"],
     banner("The ergodic-mean parameterisation is Karunanithi 2008's. Fath et al. 2003's object is the "
            "time-in-state density along a noise-free periodic orbit (see What It Claims). The 1/σ² identity "
            "applies to the continuous Karunanithi form only.", kind="NOTE")),
    ("P7", "States 1→2→3 — RG Flow Monotonicity", ["Phase 1 confirmed monotonicity"],
     banner("Stale since 2026-10-19 (`gsw-dfig-reduction-2026-10-19`): P7 is **Falsified**. At fixed physical "
            "scale the gap-position rank rises d → d + 1 under block-spin. Zamir 1998 (IEEE TIT 44:1246; read in "
            "full " + D + ") proves the Fisher data-processing inequality for the score-based Fisher information of "
            "one parametric family whose data pass through a parameter-independent kernel (Eqs. 6–7). Phase 1 "
            "recomputes an uncentred finite-difference matrix on a new graph, so the theorem is not engaged, and "
            "'This is the DPI' does not apply.", tail="The text above is unchanged; label Falsified.")),
    ("T1", "Phase 1 Results (Darling, 2026 — preprint)", ["nothing left to test"],
     banner("Scope: 'monotonicity is a theorem (Zamir 1998)' holds for the score-based Fisher information of a "
            "differentiable family (Zamir Eqs. 4, 6–7). The Phase 1 gap-position matrix is an uncentred "
            "finite-difference analogue (F = C + μμᵀ) that Zamir's theorem does not cover, even under a θ-free "
            "kernel.", kind="NOTE")),
    ("T1", "What The Math Says", ["This is a consequence of the Dat"],
     banner("Condition missing above: the DPI gives monotonicity only when coarse-graining is a parameter-independent "
            "kernel applied to data from one fixed family, and only for the score-based Fisher information (Zamir "
            "1998). Recomputing a matrix on a new graph is not covered.", kind="NOTE")),
    ("T1", "What's Established", ["The Data Processing Inequality is a proven"],
     banner("Precise form (Zamir 1998, Eqs. 6–7, read in full " + D + "): if f(x,y|θ) = f(x|θ)·f(y|x), then "
            "J(Y;θ) ⪯ J(X;θ), with equality for sufficient statistics. The condition is that the post-processing "
            "kernel f(y|x) does not depend on θ. Rank non-increase follows in one line (ker J(X) ⊆ ker J(Y)) but "
            "is not stated by Zamir.", kind="NOTE")),
]

P7_FIELDS = {
    "phase1_results": ("Gap-based Fisher rank is non-increasing",
                       "Superseded 2026-10-19 (`gsw-dfig-reduction-2026-10-19`): at fixed physical scale the rank "
                       "rises d → d + 1, and P7 is Falsified. 'DPI-compatible' does not apply: the recomputed "
                       "finite-difference matrix is outside Zamir's theorem."),
    "critical_gaps": ("Validated for gap-based rank",
                      "The 'DPI guarantee' holds only for the score-based Fisher information under a "
                      "parameter-independent kernel (Zamir 1998). It does not apply to the Phase 1 matrix recomputed "
                      "on a new graph."),
    "would_kill": ("contradicting the Data Processing Inequality",
                   "This kill condition was met (rank rises d → d + 1; Falsified 2026-10-19). Recomputed-graph data "
                   "cannot contradict the DPI, because the theorem is not engaged (Zamir 1998)."),
}

# (anchor_id, expected identifier fragment, new confidence or None, note to append)
ANCHOR_UPDATES = [
    (900, "nature08920", None,
     "Full text read " + D + " (main text; SI not read). The mammalian data claims check out. The paper explains the "
     "exponent spread among *mammalian* datasets only; any cross-taxon reading is the wiki's extrapolation."),
    (902, "jtbi.2011.03.036", "high",
     "Full text read " + D + "; supersedes 'PAYWALLED AND UNREAD'. It rebuts MacKay on scale invariance (curvature is "
     "in b₂, which is scale-invariant) and on the two-step test ('sub-optimal by construction'), and restates the "
     "controls. It does not address the per-Order (Rodentia) result."),
    (940, "science.1219805", "high",
     "Full text read " + D + " (supplement not read). The design is stationary replicates at fixed dilution factors "
     "(≥ 46 replicates over 5 days), not a slow drift; the indicators are ensemble statistics; skewness showed no "
     "systematic change."),
    (941, "rsta.2011.0306", None,
     "Full text read " + D + " (body definitions included). Correction: Hobbs, Ashwin, Wieczorek, Vitolo & Cox 2013, "
     "Phil. Trans. A 371:20130098, doi 10.1098/rsta.2013.0098 (withdraws Eq. 2.10, revises the §2b bound; neither "
     "is used by the wiki). Ashwin: 'no reason to assume' CSD methods work for N-/R-tipping; some R-tipping 'may be "
     "expected to be predictable'."),
    (942, "1461-0248.2010.01439", "high",
     "Full text read " + D + ". The key shift is crisis-induced intermittency at fixed parameters ('No parameters were "
     "changed', p. 467); only variance, skew and spectrum were tested; smooth-potential systems are explicitly not "
     "contradicted."),
    (949, "00067-5", "high",
     "Full text read " + D + "; supersedes 'NOT READ'. The progenitor of the *name* only: Fath 2003's index is the "
     "Fisher information of the time-in-state density along a noise-free periodic orbit (Eqs. 6, 9), computed "
     "analytically from model ODEs. The fluctuation-density form is Karunanithi 2008."),
    (793, "science.1238723", None,
     "Citation correction " + D + ": the note's 'Science 339, 933' is wrong. Machta, Chachra, Transtrum & Sethna "
     "2013 is Science 342(6158), 604–607 (page header checked against the PDF). The DOI was already correct."),
]

NEW_ANCHORS = [
    ("T1", "doi", "10.1109/18.669301",
     "Zamir 1998 - A proof of the Fisher information inequality via a data processing argument (IEEE Trans. Inf. "
     "Theory 44:1246-1250)", 1, "canonical", "canonical_authority", "axiomatic_foundation", "high",
     "Full text read " + D + ". Eq. 6: f(x,y|θ) = f(x|θ)f(y|x) ⇒ J(Y;θ) ⪯ J(X;θ); Eq. 7 / Lemma 3: the deterministic "
     "case, with equality for sufficient statistics. It applies to the score-based Fisher information; it does not "
     "cover the Phase 1 finite-difference matrix. Added by " + AUDIT_REF + "."),
    ("IT10", "doi", "10.1103/PhysRevE.84.041116",
     "Prokopenko, Lizier, Obst & Wang 2011 - Relating Fisher information to order parameters (Phys. Rev. E "
     "84:041116)", 1, "active-literature", "adjacent_concept", None, "high",
     "Full text read " + D + ". The same programme by the element-wise route, not the curvature route: F_hh ∝ "
     "susceptibility, F_TT ∝ specific heat, divergent at second-order points. It says Fisher terms 'cannot be "
     "defined' at first-order transitions. Experiments are random Boolean networks; there is nothing on spectra or "
     "rank. Added by " + AUDIT_REF + "."),
    ("IT05", "doi", "10.1103/PhysRevE.84.041116",
     "Prokopenko, Lizier, Obst & Wang 2011 - Relating Fisher information to order parameters (Phys. Rev. E "
     "84:041116)", 1, "active-literature", "cites", None, "high",
     "Full text read " + D + ". For Gibbs families, F = Hessian of the free entropy = covariance of the collective "
     "variables, and F_ij = β ∂φ_i/∂θ_j (Eq. 21). Added by " + AUDIT_REF + "."),
    ("BR04", "doi", "10.1103/PhysRevE.84.041116",
     "Prokopenko, Lizier, Obst & Wang 2011 - Relating Fisher information to order parameters (Phys. Rev. E "
     "84:041116)", 1, "active-literature", "adjacent_concept", None, "medium",
     "Full text read " + D + ". Identifies the thermodynamic metric with the Fisher matrix of the Gibbs family. "
     "Added by " + AUDIT_REF + "."),
]

# (entity_id, short_status, rationale). Labels unchanged; confidence copied from the latest row.
CALIBRATIONS = [
    ("C1", "Established (unchanged): the curvature data are confirmed in full text; scope narrowed to mammals; the "
           "MacKay row is completed with Deeds 2011 [scope-overreach]",
     "Verification pass, full texts of Kolokotrones 2010 and Deeds 2011. Cross-taxon framing and 'eutherian' are not "
     "in the paper; Deeds rebuts two of MacKay's three points. Label unchanged. Report §1."),
    ("H5", "Speculative (unchanged): λ(M) reproduces the curvature's sign but not its range; the pulsatile-flow "
           "'mechanism' is offered in principle; 'sums ⇒ convex' needs scoping [scope-overreach]",
     "Verification pass, full text of Kolokotrones 2010. With 2/3–3/4 endpoints, β spans 0.667–0.75 against an "
     "observed 0.57–0.87. Label unchanged. Report §1."),
    ("X1", "Speculative (unchanged): testable prediction 3 has the wrong sign under X1's own formula; withdrawn as "
           "stated [internal-inconsistency]",
     "Verification pass. β = λ·d_f/(d_f+1) + (1−λ) falls with rising λ, but the observed local slope rises "
     "(Kolokotrones 2010). Label unchanged. Report §1.1."),
    ("P7", "Falsified (unchanged): stale unbannered text in sections and three conjectures fields now bannered; "
           "Zamir 1998 read in full [stale-text]",
     "Verification pass. Only the claim field carried the 2026-10-19 falsification banner. Zamir's theorem is "
     "confirmed first-hand and does not cover the recomputed finite-difference matrix. Label unchanged. Report "
     "§4.5–4.6."),
    ("CCA-1c", "Retired (unchanged): 2D first-order for q > 4 and the latent heat are Wu 1982 §V.B; the 2D "
               "magnetisation jump is Baxter 1982, not Wu [lineage-conflation]",
     "Verification pass, Wu 1982 read in full. Wu derives the 2D energy discontinuity (Eq. 5.15); the order-"
     "parameter jump appears in Wu only in mean field. 2D magnetisation discontinuity: Baxter 1982, J. Phys. A "
     "15:3329, doi 10.1088/0305-4470/15/10/035 (Crossref-checked). Wu Eq. 1.14 anchors identity I2. The q = 5 "
     "'jump' is plausibly finite-size (latent heat → 0 as q → 4⁺). Label unchanged. Report §4.1–4.4."),
]

DOC_NOTES = {
    "docs/experiments/CCA1C_LAMBDA1_REDUCTION_TEST_2026_10_18.md":
        "- §1.2/§3.2 'discontinuous order parameter (Wu 1982)': Wu derives the 2D *energy* discontinuity (latent "
        "heat, §V.B, Eq. 5.15). The order-parameter jump appears in Wu only in mean field (p. 239). The 2D "
        "magnetisation jump is Baxter 1982, J. Phys. A 15:3329, doi 10.1088/0305-4470/15/10/035.\n"
        "- A precise anchor for identity I2: Wu Eq. (1.14), p. 237. The long-range two-point function → "
        "(q−1)(m₀/q)², which is (q−1)m₀² in the code's χ convention.\n"
        "- Limitation: the latent heat vanishes with an essential singularity as q → 4⁺, so at L ≤ 32 the q = 5 "
        "'discontinuity' is plausibly finite-size rounding. Read 'discontinuity resolved' as q = 7 and 10 only. "
        "The reduction (I1, I2) is unaffected.",
    "docs/experiments/CCA1B_CCA2_REDUCTION_TEST_2026_10_18.md":
        "- Limitation item 4 ('venues not checked') is closed for Baxter 1973a: J. Phys. C 6, L445 (doi "
        "10.1088/0022-3719/6/23/005; Crossref-checked; confirmed by Wu 1982's reference list). First-order for "
        "q > 4 in 2D and the latent heat are confirmed in Wu 1982 §V.B.",
    "docs/experiments/DFIG_REDUCTION_TEST_2026_10_19.md":
        "- (D3) The statement of Zamir 1998 is confirmed against the full text (Eqs. 6–7, Lemma 3): close the "
        "'to verify' flag. Rank non-increase follows in one line from the Loewner inequality; Zamir does not state "
        "it. A second reason the theorem is not engaged: the Phase 1 matrix is an uncentred finite-difference "
        "matrix, not the score covariance Zamir treats.",
    "docs/prior_art_reviews/QR-006_EWS_LITERATURE_MAP_2026_10_18.md":
        "- Lines ~102 and ~109 ('CSD fails … through noise- or rate-induced tipping … nucleation'; 'blind to N- and "
        "R-tipping'): wrong for R-tipping. R-tipping is deterministic and needs no fold or metastability, and "
        "Ashwin et al. 2012 leave its predictability open (some cases 'may be expected to be predictable'). "
        "Nucleation applies to N-tipping only.\n"
        "- §A, Fisher Information index 'proposed as early or better warning': Fath 2003 proposes a detector "
        "*during* transients, not a leading indicator. The early-warning use comes from later work by the same "
        "group.\n"
        "- Mormann 2005 is mixed, not negative. It is negative on nonlinear superiority, but concludes "
        "'statistically significant evidence for the existence of a preictal state', and an information-type "
        "measure (surrogate-corrected Lempel–Ziv) was among the best univariate measures.",
    "docs/prior_art_reviews/QR-006b_SECOND_SEARCH_2026_10_18.md":
        "- §8.3: Dakos & Soler-Toscano 2017 read in full. It is *not* the study: a quasi-static sweep with one "
        "realization, no AC1/variance comparison, no null and no ROC; the trend reverses under a different "
        "binarization. Mormann 2005: mixed, not negative (see the QR-006 map note).",
    "docs/prior_art_reviews/EWS_FOLD_IN_2026_10.md":
        "- §4 item 4 and the drafting note (line ~166): 'Allee effect', 'cooperative growth' and 'diluted' are in "
        "Dai et al.'s body text (pp. 1175–1176). They were correct and can be restored. Dai's design is stationary "
        "replicates at fixed dilution factors, not a slow approach (EWS2 bannered).",
    "docs/experiments/QR006B_BENCHMARK_PREREGISTRATION.md":
        "- §2.2 / amendment A11 ('not in Ashwin et al. 2012'): partly wrong. The S5(a) vector field is Ashwin's "
        "Eq. (3.1) with μ = 1, and r_c = μ comes from Eq. (3.3); only the tanh ramp and r_c = 2 come from Ritchie & "
        "Sieber.\n"
        "- Provenance: §2.2/§10 say Ashwin was 'not read in full', A11 says 'full text read', and anchor 941 said "
        "abstract plus front matter. Ashwin was read in full on " + D + ".\n"
        "- S4 = N-tipping and S5 = noise-assisted R-tipping are confirmed against Ashwin's definitions. Results "
        "are unaffected.",
    "docs/experiments/QR006B_CONFIRMATORY_RESULTS_2026_10_19.md":
        "- 'The Fisher index tracks variance' overstates. In S2 (α-stable noise) the Fisher index's AUC is 0.791 "
        "against variance 0.674 (results.json), and A5 itself says the estimator 'is not an estimator of 1/σ²'. "
        "Read it as 'tracks dispersion (near-ties with variance in S1 and S3; not in S2)'. **The verdict is "
        "unchanged:** MAD (0.890) beat it in S2, so no information indicator won.",
    "docs/experiments/QR006B_PREDICTIONS_2026_10_18.md":
        "- S5 rationale 'no slowing down to detect': slightly overstated. In the co-moving frame, deviations from the "
        "moving equilibrium can slow as the rate nears critical (Ashwin §3a). The INCONCLUSIVE result is "
        "unaffected.",
    "docs/M0_MILESTONE_COMPILATION.md":
        "- Lines ~25, ~37 and ~62 credit Prokopenko et al. 2011 with first-order vs continuous FIM discrimination, "
        "scalar-curvature divergence and consistency with P8's 'SV degeneracy swap'. **None is in the paper** (read "
        "in full " + D + "). It says Fisher terms 'cannot be defined' at first-order transitions, computes no "
        "curvature, and has nothing on spectra or rank. Its four authors are Prokopenko, Lizier, Obst & Wang.",
    "docs/QUESTIONS_RAISED_LOG.md":
        "- Line ~48 ('They fail for noise- and rate-induced tipping'): Ashwin et al. 2012 leave R-tipping "
        "predictability open; only N-tipping is called intrinsically unpredictable (a view Ashwin credits to "
        "Ditlevsen & Johnsen).",
    "docs/SCALING_RESEARCH_QUEUE_2026_05_04.md":
        "- Kolokotrones 2010 read in full. Its pulsatile-to-smooth variants (FH, PT) are offered 'in principle'; FH "
        "fits about as poorly as WBE. PT is not an additive two-process decomposition, and WBE's implicit sum gives "
        "*concave* curvature, so 'sums ⇒ convex' holds only if B is the sum. Griebeler's R² charge does not match "
        "how Kolokotrones selected the model; check Griebeler.",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    wc = sqlite3.connect(DS_WIKI_DB)
    hc = sqlite3.connect(WIKI_HISTORY_DB)
    plan = []

    for eid, name, checks, text in SECTIONS:
        rows = wc.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name=?", (eid, name)).fetchall()
        if len(rows) != 1:
            raise SystemExit(f"ABORT — {eid}/{name}: expected 1 section, found {len(rows)}")
        sid, content = rows[0]
        if AUDIT_REF in content:
            print(f"skip (applied)  {eid} / {name}")
            continue
        for c in checks:
            n = content.count(c)
            if n != 1:
                raise SystemExit(f"ABORT — {eid}/{name}: check string found {n}x : {c[:60]!r}")
        plan.append(("section", sid, None, content + text, f"{eid} / {name}"))
        print(f"pending         {eid} / {name}")

    for field, (check, body) in P7_FIELDS.items():
        (val,) = wc.execute(f"SELECT {field} FROM conjectures WHERE id='P7'").fetchone()
        if AUDIT_REF in (val or ""):
            print(f"skip (applied)  P7.{field}")
            continue
        if (val or "").count(check) != 1:
            raise SystemExit(f"ABORT — P7.{field}: check string not found once")
        plan.append(("conj", "P7", field, val + banner(body, kind="NOTE", tail="The text above is unchanged; label "
                                                        "Falsified."), f"P7.{field}"))
        print(f"pending         P7.{field}")

    anc_upd = []
    for aid, frag, conf, note in ANCHOR_UPDATES:
        row = hc.execute("SELECT identifier, notes, confidence FROM external_anchors WHERE id=?", (aid,)).fetchone()
        if not row or frag.lower() not in row[0].lower():
            raise SystemExit(f"ABORT — anchor {aid}: identifier mismatch")
        if AUDIT_REF in (row[1] or ""):
            print(f"skip (applied)  anchor {aid}")
            continue
        anc_upd.append((aid, (row[1] or "") + f" || {D} ({AUDIT_REF}): {note}", conf or row[2]))
        print(f"pending         anchor {aid} update" + (f" (confidence {row[2]} → {conf})" if conf and conf != row[2] else ""))

    anc_new = [a for a in NEW_ANCHORS if not hc.execute(
        "SELECT 1 FROM external_anchors WHERE entry_id=? AND source=? AND lower(identifier)=lower(?) AND relationship=?",
        (a[0], a[1], a[2], a[6])).fetchone()]
    for a in anc_new:
        if not wc.execute("SELECT 1 FROM entries WHERE id=?", (a[0],)).fetchone():
            raise SystemExit(f"ABORT — entry {a[0]} not found")
    print(f"pending         {len(anc_new)} new anchor(s)")

    cal = []
    for eid, short, rat in CALIBRATIONS:
        if hc.execute("SELECT 1 FROM confidence_calibration WHERE entity_id=? AND calibration_date=? AND audit_ref=?",
                      (eid, D, AUDIT_REF)).fetchone():
            continue
        last = hc.execute("SELECT entity_type, confidence FROM confidence_calibration WHERE entity_id=? "
                          "ORDER BY calibration_date DESC, id DESC LIMIT 1", (eid,)).fetchone()
        if not last:
            raise SystemExit(f"ABORT — no calibration history for {eid}")
        cal.append((eid, last[0], last[1], D, AUDIT_REF, short, rat))
    print(f"pending         {len(cal)} calibration row(s): " + ", ".join(f"{c[0]}={c[2]}" for c in cal))

    docs = []
    for path, body in DOC_NOTES.items():
        p = Path(path)
        if not p.exists():
            raise SystemExit(f"ABORT — doc missing: {path}")
        if AUDIT_REF in p.read_text():
            print(f"skip (applied)  {path}")
            continue
        docs.append((p, body))
        print(f"pending         doc note: {path}")

    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply.")
        return

    with wc, hc:
        for kind, key, field, new, _ in plan:
            if kind == "section":
                wc.execute("UPDATE sections SET content=? WHERE id=?", (new, key))
            else:
                wc.execute(f"UPDATE conjectures SET {field}=? WHERE id=?", (new, key))
        for aid, notes, conf in anc_upd:
            hc.execute("UPDATE external_anchors SET notes=?, confidence=?, verified_date=?, verified_by_session=? "
                       "WHERE id=?", (notes, conf, D, AUDIT_REF, aid))
        for (eid, src, ident, title, tier, stab, rel, role, conf, notes) in anc_new:
            hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                          source_stability_class, relationship, canonical_role, verified_date, verified_by_session,
                          confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                       (eid, src, ident, None, title, tier, stab, rel, role, D, AUDIT_REF, conf, notes))
        for c in cal:
            hc.execute("""INSERT INTO confidence_calibration (entity_id, entity_type, confidence, calibration_date,
                          audit_ref, short_status, rationale) VALUES (?,?,?,?,?,?,?)""", c)
    for p, body in docs:
        p.write_text(p.read_text().rstrip("\n") + f"\n\n---\n\n> **VERIFICATION-PASS NOTE {D} (`{AUDIT_REF}`).** "
                     f"Corrections from full texts obtained {D}; report `{REPORT}`. Text above unchanged.\n\n{body}\n")

    # read-back
    for kind, key, field, new, label in plan:
        q = "SELECT content FROM sections WHERE id=?" if kind == "section" else f"SELECT {field} FROM conjectures WHERE id=?"
        assert wc.execute(q, (key,)).fetchone()[0] == new, label
    for aid, notes, conf in anc_upd:
        assert hc.execute("SELECT notes, confidence FROM external_anchors WHERE id=?", (aid,)).fetchone() == (notes, conf)
    n_new = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE verified_by_session=? AND id NOT IN (%s)"
                       % ",".join(str(a[0]) for a in ANCHOR_UPDATES), (AUDIT_REF,)).fetchone()[0]
    n_cal = hc.execute("SELECT COUNT(*) FROM confidence_calibration WHERE audit_ref=?", (AUDIT_REF,)).fetchone()[0]
    print(f"\nApplied: {len(plan)} text targets, {len(anc_upd)} anchor updates, {n_new} new anchors total, "
          f"{n_cal} calibration rows total, {len(docs)} doc notes. Read-back OK.")


if __name__ == "__main__":
    main()
