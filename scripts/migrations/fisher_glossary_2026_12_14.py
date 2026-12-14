"""
Fisher-information disambiguation and T1 scope (G1 + G2). 2026-12-14
(audit_ref gsw-fisher-glossary-2026-12-14). Mode A: glossary senses and scope notes only. No new claims and no
label changes. Owner-approved 2026-12-14 ("Yes, G1 and G2").

WHY
---
docs/prior_art_reviews/SEMANTIC_GAP_SCAN_2026_12_14.md, items G1 and G2. The glossary lists two senses of
"Fisher information" (classical parametric; quantum/Bures). The wiki uses at least three more, and today's
verification pass (gsw-verification-pass-2026-12-14) found errors caused by conflating them:
  - a theorem for the score-based matrix (Zamir 1998) was applied to the gap-position matrix (T1/P7);
  - Karunanithi 2008's index was credited to Fath 2003 (EWS6).
T1's monotonicity theorem covers none of the objects T1's wiki applications compute.

WHAT THIS DOES
--------------
1. ds_wiki.db entries + sections: three new defined_term senses, in the same format as the 2026-05-04 glossary
   seed:
     gloss_fisher_information_location      shift-invariant (location) Fisher information of a density; EWS6
     gloss_fisher_information_fath_index    Fath, Cabezas & Pawlowski 2003 orbit-speed index
     gloss_fisher_information_gap_position  the D_eff-Test-1.0 Phase 1 matrix (uncentred, finite-difference)
2. ds_wiki.db sections, appended text only (nothing removed):
     - the disambiguation page's Senses and Why sections;
     - the classical sense's Distinguished From;
     - T1's Why It Matters Here and What's Conjectured.
3. ds_wiki.db links: 'disambiguates from' links (both directions) between each new sense and the senses it is most
   often confused with.
4. wiki_history.db: anchors for the location and Fath senses; an internal_constructions row for the gap-position
   sense (the project's own construction).

SAFETY
------
Dry run by default; --apply writes. Idempotent (INSERT OR IGNORE; appended text is skipped if the audit_ref is
already present). Check strings must occur exactly once. Writes are read back afterwards.

Run:  python3 scripts/migrations/fisher_glossary_2026_12_14.py
      python3 scripts/migrations/fisher_glossary_2026_12_14.py --apply
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-fisher-glossary-2026-12-14"
D = "2026-12-14"
SCAN = "docs/prior_art_reviews/SEMANTIC_GAP_SCAN_2026_12_14.md"
VERIF = "docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md"
DOMAIN = "information_theory.shannon · mathematics"

SENSES = [
    {
        "id": "gloss_fisher_information_location",
        "title": "Fisher information (shift-invariant / location, of a density): the early-warning 'Fisher index'",
        "sections": {
            "Definition": (
                "The Fisher information of a location family p(x − θ) about the shift θ. It depends only on the "
                "shape of the density, not on where it sits, so it can be read as a property of the fluctuation "
                "distribution of one time series. This is the object behind the ecological 'Fisher information "
                "index' (Karunanithi et al. 2008; EWS6). In practice it is estimated by binning points in a moving "
                "window into discrete states (Karunanithi 2008; Ahmad et al. 2016, the QR-006b estimator I5). That "
                "discrete estimator is a different statistic from the continuous integral: it is not an estimator "
                "of 1/σ² (QR-006b pre-registration A5)."),
            "Mathematical Form": (
                "Continuous form: I = ∫ p′(x)² / p(x) dx, with I ≥ 1/Var(X) and equality iff p is Gaussian (the "
                "Cramér–Rao bound for a location parameter; Zamir 1998 Eq. 10). Karunanithi 2008 writes the "
                "continuous form as I = 4∫(dq/ds)² ds with q = √p. Binned form (Ahmad et al. 2016 Eq. 2.4; QR-006b "
                "I5): FI = 4 Σ_i (q_i − q_{i+1})², q_i = √p_i, with states one unit apart in time order."),
            "Regime": (
                "A single stationary-ish time series, windowed; a regime-shift and early-warning indicator. The "
                "1/σ² identity holds for the continuous form only. Fat tails or multimodality break the link to "
                "variance: in QR-006b's α-stable stratum the binned index beat variance (AUC 0.791 vs 0.674)."),
            "Distinguished From": (
                "- [[g:fisher_information_classical|Classical Fisher information]]: the general parametric case. "
                "The location form is its special case for one shift parameter. Theorems for the continuous form "
                "do not automatically carry over to the binned estimator.\n"
                "- [[g:fisher_information_fath_index|Fath 2003 orbit-speed index]]: same name and same research "
                "group, but a different density (time spent along a noise-free periodic orbit). Karunanithi 2008's "
                "fluctuation-density form is not Fath's object (verification pass " + D + ").\n"
                "- Fisher information about a control parameter (Prokopenko et al. 2011): that needs ensembles at "
                "neighbouring parameter values; this sense uses one trajectory."),
        },
    },
    {
        "id": "gloss_fisher_information_fath_index",
        "title": "Fisher information index (Fath, Cabezas & Pawlowski 2003: speed variation along a periodic orbit)",
        "sections": {
            "Definition": (
                "The 'Fisher information' of the time-in-state density along a deterministic, periodic steady-state "
                "trajectory of a dynamical system. The density is p(s) ∝ 1/(speed at arc-length s), so the index "
                "measures how unevenly the system moves around its cycle: zero for constant speed, infinite at an "
                "equilibrium. Fath et al. computed it from model equations, with no noise, over non-overlapping "
                "windows of whole forcing periods. They proposed it as a detector of transients *as they happen*, "
                "not as a leading indicator. It can fall or rise during a regime change."),
            "Mathematical Form": (
                "p(s) = 1/(T·R′(s)) (Fath 2003 Eq. 6); I = (1/T) ∫ R″(t)² / R′(t)⁴ dt (Eq. 9), with R′ the speed and "
                "R″ the acceleration along the trajectory (Eq. 10)."),
            "Regime": (
                "Deterministic, periodically forced ecosystem models with limit cycles. The authors note the theory "
                "is 'not well defined for transient dynamics'; noise is left open."),
            "Distinguished From": (
                "- [[g:fisher_information_location|Location / fluctuation-density Fisher information]] (Karunanithi "
                "2008; EWS6; QR-006b I5): uses the distribution of fluctuations in a noisy series, not the speed "
                "profile of a noise-free orbit.\n"
                "- [[g:fisher_information_classical|Classical Fisher information]]: Fath's construction borrows the "
                "integral form, but there is no parametric family of distributions and no score."),
        },
    },
    {
        "id": "gloss_fisher_information_gap_position",
        "title": "Gap-position 'Fisher' matrix (D_eff-Test-1.0 Phase 1: uncentred, finite-difference; M6/T1/P5–P7)",
        "sections": {
            "Definition": (
                "The matrix the wiki's Phase 1 work called a Fisher information matrix (owner repo D_eff-Test-1.0; "
                "M6, T1, P5–P7, Ax2, and the CCA d_eff). On a graph, each vertex v carries a distribution "
                "p_v(u) ∝ exp(−d(v,u)/σ). For a centre v₀ with neighbours w_j, the 'scores' are finite differences "
                "s_j(u) = log p_{w_j}(u) − log p_{v₀}(u). The matrix is their *uncentred* second moment under "
                "p_{v₀}. Its 'rank' is the position of the largest singular-value gap. It is not the score "
                "covariance of a differentiable parametric family, so Fisher-information theorems (Chentsov "
                "uniqueness, Cramér–Rao, the Fisher data-processing inequality) do not apply to it as such."),
            "Mathematical Form": (
                "F_ij = Σ_u p_{v₀}(u) s_i(u) s_j(u) = C_ij + μ_i μ_j, with C = Cov(s) and μ_j = −KL(p_{v₀} ‖ p_{w_j}) "
                "(DFIG reduction test, D4). Rank := argmin_i(σ_{i+1}/σ_i) + 1 over the singular values of F; "
                "PR := (Σσ_i)²/Σσ_i²."),
            "Regime": (
                "Graphs and lattices (tori, random geometric graphs). On tori every recorded rank and PR is a closed "
                "form fixed by lattice symmetry. Under block-spin coarse-graining at fixed physical scale the rank "
                "*rises* d → d + 1 (P7 Falsified, 2026-10-19). No monotonicity theorem is known for this object."),
            "Distinguished From": (
                "- [[g:fisher_information_classical|Classical Fisher information]]: the score covariance of a "
                "differentiable family. Zamir 1998's data-processing inequality covers that object under a "
                "parameter-independent kernel, not this one (verification pass " + D + "). This is the error behind "
                "T1/P7's 'DPI guarantees monotonicity'.\n"
                "- [[g:effective_dimension_pr_fim|PR_FIM]]: the participation ratio applied to *this* matrix's "
                "spectrum is the CCA d_eff.\n"
                "- Machta et al. 2013's sloppy-model Fisher matrix: a true parametric Fisher matrix; a vocabulary "
                "anchor only (DFIG reduction test)."),
        },
    },
]

SENSES_APPEND = (
    "\n\n> **Senses added " + D + " (`" + AUDIT_REF + "`).** The wiki uses at least three more objects under this "
    "name:\n"
    "- **[[g:fisher_information_location|Location / fluctuation-density Fisher information]]**: the ecological "
    "early-warning 'Fisher index'; the shift-invariant Fisher information of a density, estimated by binning.  "
    "*(used in: EWS6, QR-006b indicator I5)*\n"
    "- **[[g:fisher_information_fath_index|Fath 2003 orbit-speed index]]**: speed variation along a noise-free "
    "periodic orbit; the progenitor of the *name* only.  *(used in: EWS6 lineage)*\n"
    "- **[[g:fisher_information_gap_position|Gap-position 'Fisher' matrix]]**: the uncentred finite-difference "
    "matrix of D_eff-Test-1.0 Phase 1; not a score covariance.  *(used in: M6 Phase 1, T1, P5–P7, Ax2, the CCA "
    "d_eff)*\n"
    "- Fisher information about a thermodynamic control parameter (Prokopenko et al. 2011) is the classical sense "
    "applied to Gibbs families. F = covariance of the collective variables; undefined at first-order transitions.  "
    "*(used in: IT05, IT10, BR04 anchors)*")

WHY_APPEND = (
    "\n\n> **NOTE " + D + " (`" + AUDIT_REF + "`).** Six objects now, not three. The 2026-12-14 verification pass "
    "found two errors caused by exactly this collision:\n"
    "1. A theorem for the classical (score) sense, Zamir 1998's Fisher DPI, was applied to the gap-position matrix "
    "(T1, P7).\n"
    "2. The location / fluctuation-density form was credited to Fath 2003, whose object is different (EWS6).\n"
    "Pin the sense before citing any Fisher-information theorem. Reports: `" + SCAN + "` (G1), `" + VERIF + "`.")

CLASSICAL_DF_APPEND = (
    "\n\n> **Added " + D + " (`" + AUDIT_REF + "`).**\n"
    "- [[g:fisher_information_location|Location / fluctuation-density form]]: the special case of a single shift "
    "parameter; the binned estimator used in EWS6 is a different statistic.\n"
    "- [[g:fisher_information_gap_position|Gap-position matrix]]: not a score covariance; this sense's theorems "
    "(Chentsov, Cramér–Rao, Fisher DPI) do not cover it. M6's *textbook* content is this sense; its Phase 1 "
    "application used the gap-position matrix.")

T1_BANNERS = [
    ("Why It Matters Here", "the DPI guarantees monotonicity for exact computation",
     "The 'theorem' half of this bridge covers only the score-based Fisher information of a parametric family under "
     "a parameter-independent kernel (Zamir 1998; [[g:fisher_information_classical]]). Every wiki application of T1 "
     "(Phase 1, P5–P7, CCA) computes the [[g:fisher_information_gap_position|gap-position matrix]], which no "
     "monotonicity theorem covers, and whose rank was observed to *rise* under coarse-graining at fixed scale (P7 "
     "Falsified, 2026-10-19). So T1 is a correct textbook statement with no valid application in the wiki as it "
     "stands."),
    ("What's Conjectured", "monotonic rank de",
     "Scope: as written, the conjecture concerns rank(𝓕) for a true Fisher matrix. The Phase 1 tests measured the "
     "[[g:fisher_information_gap_position|gap-position matrix]] instead, so they neither confirm nor refute T1's "
     "statement about 𝓕. The theorem part needs no test (it is Zamir 1998); the empirical part has not been run on "
     "a genuine parametric Fisher matrix."),
]

LINKS = [  # (a, b): 'disambiguates from' in both directions
    ("gloss_fisher_information_location", "gloss_fisher_information_classical"),
    ("gloss_fisher_information_location", "gloss_fisher_information_fath_index"),
    ("gloss_fisher_information_fath_index", "gloss_fisher_information_classical"),
    ("gloss_fisher_information_gap_position", "gloss_fisher_information_classical"),
    ("gloss_fisher_information_gap_position", "gloss_effective_dimension_pr_fim"),
]

ANCHORS = [
    ("gloss_fisher_information_location", "doi", "10.5751/ES-02318-130122",
     "Karunanithi, Cabezas, Frieden & Pawlowski 2008 - Detection and assessment of ecosystem regime shifts from "
     "Fisher information (Ecol. Soc. 13(1):22)", 1, "active-literature", "canonical_authority", "progenitor",
     "high",
     "Progenitor of the fluctuation-density form (continuous I = 4∫(dq/ds)² ds). Read in full for the QR-006b "
     "pre-registration (2026-10-18). The discrete estimator is Ahmad et al. 2016. Added by " + AUDIT_REF + "."),
    ("gloss_fisher_information_location", "doi", "10.1109/18.669301",
     "Zamir 1998 - A proof of the Fisher information inequality via a data processing argument (IEEE Trans. Inf. "
     "Theory 44:1246-1250)", 1, "canonical", "cites", None, "high",
     "Eq. 10: J(N) ⪰ Cov(N)⁻¹ with equality iff Gaussian, i.e. the location-parameter Cramér–Rao bound behind "
     "'I ≈ 1/variance'. Full text read 2026-12-14. Added by " + AUDIT_REF + "."),
    ("gloss_fisher_information_fath_index", "doi", "10.1016/S0022-5193(03)00067-5",
     "Fath, Cabezas & Pawlowski 2003 - Regime changes in ecological systems: an information theory approach (J. "
     "Theor. Biol. 222:517-530)", 1, "active-literature", "canonical_authority", "progenitor", "high",
     "Full text read 2026-12-14. Eqs. 6, 9, 10 define the index. Added by " + AUDIT_REF + "."),
]

INTERNAL = ("gloss_fisher_information_gap_position",
            "Project-internal construction: the uncentred finite-difference matrix of owner repo D_eff-Test-1.0 "
            "(compute_fisher_dimension), named a 'Fisher information matrix' in the wiki. No external source defines "
            "this object.",
            "DFIG reduction test 2026-10-19 (docs/experiments/DFIG_REDUCTION_TEST_2026_10_19.md); QR-001 sloppy-"
            "models map; Zamir 1998 and Prokopenko et al. 2011 read in full 2026-12-14 (neither covers it).",
            "owner-aware",
            "Glossary sense added so that wiki prose can name the object precisely. Added by " + AUDIT_REF + ".")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    wc = sqlite3.connect(DS_WIKI_DB)
    hc = sqlite3.connect(WIKI_HISTORY_DB)

    new_entries = [s for s in SENSES if not wc.execute("SELECT 1 FROM entries WHERE id=?", (s["id"],)).fetchone()]
    print(f"pending         {len(new_entries)} new sense entr(ies)")

    appends = []
    def plan_append(eid, sec, check, text):
        rows = wc.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name=?", (eid, sec)).fetchall()
        if len(rows) != 1:
            raise SystemExit(f"ABORT — {eid}/{sec}: expected 1 section, found {len(rows)}")
        sid, content = rows[0]
        if AUDIT_REF in content:
            print(f"skip (applied)  {eid} / {sec}")
            return
        if content.count(check) != 1:
            raise SystemExit(f"ABORT — {eid}/{sec}: check string found {content.count(check)}x")
        appends.append((sid, content + text, f"{eid} / {sec}"))
        print(f"pending         append {eid} / {sec}")

    plan_append("gloss_fisher_information", "Senses", "fisher_information_quantum_bures", SENSES_APPEND)
    plan_append("gloss_fisher_information", "Why this disambig exists", "Three distinct mathematical objects", WHY_APPEND)
    plan_append("gloss_fisher_information_classical", "Distinguished From", "Mattingly d_eff", CLASSICAL_DF_APPEND)
    for sec, check, body in T1_BANNERS:
        plan_append("T1", sec, check, f"\n\n> **NOTE {D} (`{AUDIT_REF}`).** {body} *The text above is unchanged.* "
                                      f"(Report: `{SCAN}`, G2.)")

    targets = {s["id"] for s in SENSES} | {"gloss_fisher_information_classical", "gloss_effective_dimension_pr_fim"}
    for t in targets - {s["id"] for s in SENSES}:
        if not wc.execute("SELECT 1 FROM entries WHERE id=?", (t,)).fetchone():
            raise SystemExit(f"ABORT — link target {t} missing")

    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply.")
        return

    with wc, hc:
        for s in new_entries:
            wc.execute("""INSERT OR IGNORE INTO entries (id, title, filename, entry_type, scale, domain, status,
                          confidence, type_group, authoring_status, formality_tier)
                          VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                       (s["id"], s["title"], f"{s['id']}.md", "defined_term", "—", DOMAIN, "glossary", "established",
                        "GL", "complete", 2))
            for i, (name, content) in enumerate(s["sections"].items()):
                wc.execute("INSERT OR IGNORE INTO sections (entry_id, section_name, section_order, content) "
                           "VALUES (?,?,?,?)", (s["id"], name, i, content))
        for sid, new, _ in appends:
            wc.execute("UPDATE sections SET content=? WHERE id=?", (new, sid))
        for a, b in LINKS:
            for src, tgt in ((a, b), (b, a)):
                if not wc.execute("SELECT 1 FROM links WHERE link_type='disambiguates from' AND source_id=? AND "
                                  "target_id=?", (src, tgt)).fetchone():
                    wc.execute("""INSERT INTO links (link_type, source_id, source_label, target_id, target_label,
                                  description, link_order, confidence_tier) VALUES (?,?,?,?,?,?,?,?)""",
                               ("disambiguates from", src, f"[{src}](entries/{src}.md)", tgt,
                                f"[{tgt}](entries/{tgt}.md)",
                                "Glossary disambiguates_from link: same name, different mathematical object. "
                                "Inserted by " + AUDIT_REF + ".", 0, "1"))
        for (eid, src, ident, title, tier, stab, rel, role, conf, notes) in ANCHORS:
            if not hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                              (eid, ident, rel)).fetchone():
                hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                              source_stability_class, relationship, canonical_role, verified_date,
                              verified_by_session, confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                           (eid, src, ident, None, title, tier, stab, rel, role, D, AUDIT_REF, conf, notes))
        eid, reason, searched, level, notes = INTERNAL
        hc.execute("""INSERT OR IGNORE INTO internal_constructions (entry_id, reason, searched_sources, flagged_date,
                      flagged_by_session, scrutiny_level, notes) VALUES (?,?,?,?,?,?,?)""",
                   (eid, reason, searched, D, AUDIT_REF, level, notes))

    for sid, new, label in appends:
        assert wc.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0] == new, label
    n_e = wc.execute("SELECT COUNT(*) FROM entries WHERE id IN (?,?,?)", tuple(s["id"] for s in SENSES)).fetchone()[0]
    n_l = wc.execute("SELECT COUNT(*) FROM links WHERE description LIKE ?", (f"%{AUDIT_REF}%",)).fetchone()[0]
    n_a = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE verified_by_session=?", (AUDIT_REF,)).fetchone()[0]
    print(f"\nApplied: {n_e}/3 sense entries present, {len(appends)} appends, {n_l} links, {n_a} anchors, "
          f"internal-construction row for {INTERNAL[0]}. Read-back OK.")


if __name__ == "__main__":
    main()
