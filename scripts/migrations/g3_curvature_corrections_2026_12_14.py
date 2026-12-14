"""
G3 metabolic-curvature corrections. 2026-12-14 (audit_ref gsw-g3-curvature-2026-12-14). Mode A: corrections,
scope notes and anchors only. No label changes. Owner-approved 2026-12-14 ("Yes, apply them").

Report: docs/prior_art_reviews/G3_METABOLIC_CURVATURE_MAP_AND_GATES_2026_12_14.md §5.

WHAT THIS DOES
--------------
1. ds_wiki.db sections: appended CORRECTION / NOTE banners (original text unchanged):
     - C1 / What's Established (replication table and summary);
     - H5 / What The Math Says (range and special-case note).
2. wiki_history.db external_anchors on C1: Clarke, Rothery & Isaac 2010; Bueno & López-Urrutia 2014;
   Uyeda et al. 2017 (cites); Griebeler & Werner 2016 (contradicts, with the AICc caveat).
3. wiki_history.db confidence_calibration: rows for C1 (Established) and H5 (Speculative), labels unchanged.

Dry run by default; --apply writes. Idempotent. Check strings must occur exactly once. Writes are read back
afterwards.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-g3-curvature-2026-12-14"
D = "2026-12-14"
REPORT = "docs/prior_art_reviews/G3_METABOLIC_CURVATURE_MAP_AND_GATES_2026_12_14.md"


def banner(body, kind="CORRECTION", tail="The text above is unchanged; label unchanged."):
    return f"\n\n> **{kind} {D} (`{AUDIT_REF}`).** {body} *{tail}* (Report: `{REPORT}`.)"


SECTIONS = [
    ("C1", "What's Established",
     ["charges Kolokotrones with using $R^2$ for model selection", "Hudson, Isaac & Reuman 2013",
      "Packard 2016/2017"],
     banner(
         "Replication table, corrected after the G3 literature map. "
         "(1) **Missing positive replications:** Clarke, Rothery & Isaac 2010 (*J. Anim. Ecol.* 79:610; 'the best "
         "fit model was quadratic'; abstract read) and Bueno & López-Urrutia 2014 (*Front. Ecol. Evol.* 2:61; 746 "
         "species, PGLS on a full phylogeny, b₂ = +0.0066, p = 0.0006; full text). "
         "(2) **Hudson et al. 2013** analysed *field* metabolic rate of individuals, not BMR, and qualify 'not real' "
         "as 'in the sense that it can be explained best by linear models' with group intercepts. "
         "(3) **Packard** disputes the *variable exponent* reading (he fits M^0.75 plus a positive intercept), not "
         "the log-scale bend, which he calls 'repeatedly documented'. "
         "(4) **Griebeler & Werner 2016** do write that Kolokotrones 'applied R² for model selection', but that "
         "misdescribes Kolokotrones, who selected on P(b₂), residual plots and higher-order tests and used R² only as "
         "an effect size. Their Table 2 also reports a quadratic model 32.9 AICc behind the linear model it contains "
         "(PGLS+T) and about 160 behind in the PGLS row. Gaps that large are impossible for nested models fitted by "
         "maximum likelihood (at most about +2), which suggests REML fitting (the `nlme` default; the paper does not "
         "say which was used). Their rejection of curvature should not be relied on until that is checked "
         "(Speculative). "
         "**Summary:** the convex bend in *pooled* mammal BMR is robust (three independent analyses; conceded by "
         "Packard). Its functional form is underdetermined: a log-quadratic, M^0.75 plus a constant, and aM + bM^{2/3} "
         "fit the same data about equally. It mostly disappears within orders (consistent with between-clade "
         "differences; Uyeda et al. 2017). No published mechanism is shown to reproduce the full 0.57–0.87 slope "
         "range; the 0.57 end is an extrapolation at the edge of the data.")),
    ("H5", "What The Math Says", ["The unified scaling exponent beta interpolates linearly"],
     banner(
         "Scope (G3 literature map). With the settled endpoints, β(λ) = λ·¾ + (1−λ)·⅔ spans only 0.667–0.75. The "
         "observed mammalian local slope runs about 0.57–0.87 (Kolokotrones et al. 2010), so H5 reaches neither end. "
         "The two-term form is a narrower special case of Ballesteros et al. 2018 (B = aM + bM^{2/3}; local slope "
         "λ + (1−λ)·⅔ with λ = aM/B; already anchored here), which reaches the top end (about 0.87 at 460 kg) and "
         "has a floor of 2/3. H5 supplies no mechanism for λ(M). So the curvature has no in-wiki mechanism, and "
         "published mechanisms either bend the wrong way (finite-size WBE, DEB) or cover only part of the range.",
         kind="NOTE")),
]

ANCHORS = [
    ("C1", "10.1111/j.1365-2656.2010.01672.x",
     "Clarke, Rothery & Isaac 2010 - Scaling of basal metabolic rate with body mass and temperature in mammals "
     "(J. Anim. Ecol. 79:610-619)", "cites", "medium",
     "Abstract read 2026-12-14 (G3): 'the best fit model was quadratic', an independent positive replication of the "
     "convex bend, with body temperature. Added by " + AUDIT_REF + "."),
    ("C1", "10.3389/fevo.2014.00061",
     "Bueno & López-Urrutia 2014 - Scaling up the curvature of mammalian metabolism (Front. Ecol. Evol. 2:61)",
     "cites", "high",
     "Full text read 2026-12-14 (G3 reader): 746 spp., PGLS, b₂ = +0.0066 (p = 0.0006); FMR and lifespan also "
     "convex. Added by " + AUDIT_REF + "."),
    ("C1", "10.1086/692326",
     "Uyeda, Pennell, Miller, Maia & McClain 2017 - The evolution of energetic scaling across the vertebrate tree "
     "of life (Am. Nat. 190:185-199)", "cites", "medium",
     "Abstract read 2026-12-14 (G3): a quadratic term explains some variation, but shifts between clades dominate. "
     "Added by " + AUDIT_REF + "."),
    ("C1", "10.1002/ece3.2555",
     "Griebeler & Werner 2016 - Mass, phylogeny, and temperature are sufficient to explain differences in metabolic "
     "scaling across mammalian orders? (Ecol. Evol. 6:8352-8365)", "contradicts",
     "high",
     "Full text read 2026-12-14 (Europe PMC, PMC5167101). Linear preferred in most orders by AICc. Caveats: "
     "(i) the charge that Kolokotrones 'applied R² for model selection' misdescribes Kolokotrones; (ii) Table 2's "
     "quadratic-vs-linear AICc gaps (32.9 for PGLS+T, ~160 for PGLS) are impossible for nested ML fits, suggesting "
     "REML (not stated). Treat the rejection as unverified. Added by " + AUDIT_REF + "."),
]

CALIBRATIONS = [
    ("C1", "Established (unchanged): the bend in pooled mammal BMR is robust (Kolokotrones; Clarke 2010; Bueno "
           "2014); form and cause unresolved; mostly absent within orders [scope-overreach]",
     "G3 literature map. Replication table completed and corrected (Hudson = FMR; Packard disputes the exponent, "
     "not the bend; Griebeler's charge misdescribes Kolokotrones and their AICc gaps look like REML artefacts, "
     "Speculative). Label unchanged. Report §2, §5."),
    ("H5", "Speculative (unchanged): the λ interpolation (0.667–0.75) is a narrower special case of Ballesteros "
           "2018 and reaches neither end of the observed 0.57–0.87 [found-under-other-vocabulary]",
     "G3 literature map: no in-wiki mechanism for the curvature; the published two-term surface+volume form covers "
     "the shape and the top end. Label unchanged. Report §3–4."),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    wc = sqlite3.connect(DS_WIKI_DB)
    hc = sqlite3.connect(WIKI_HISTORY_DB)
    plan = []
    for eid, sec, checks, text in SECTIONS:
        sid, content = wc.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name=?",
                                  (eid, sec)).fetchone()
        if AUDIT_REF in content:
            print(f"skip (applied)  {eid} / {sec}")
            continue
        for c in checks:
            if content.count(c) != 1:
                raise SystemExit(f"ABORT — {eid}/{sec}: check string found {content.count(c)}x: {c[:50]!r}")
        plan.append((sid, content + text, f"{eid} / {sec}"))
        print(f"pending         {eid} / {sec}")
    anc = [a for a in ANCHORS if not hc.execute(
        "SELECT 1 FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
        (a[0], a[1], a[3])).fetchone()]
    cal = []
    for eid, short, rat in CALIBRATIONS:
        if hc.execute("SELECT 1 FROM confidence_calibration WHERE entity_id=? AND audit_ref=?",
                      (eid, AUDIT_REF)).fetchone():
            continue
        et, conf = hc.execute("SELECT entity_type, confidence FROM confidence_calibration WHERE entity_id=? "
                              "ORDER BY calibration_date DESC, id DESC LIMIT 1", (eid,)).fetchone()
        cal.append((eid, et, conf, D, AUDIT_REF, short, rat))
    print(f"pending         {len(anc)} anchors, {len(cal)} calibration rows: "
          + ", ".join(f"{c[0]}={c[2]}" for c in cal))
    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply.")
        return
    with wc, hc:
        for sid, new, _ in plan:
            wc.execute("UPDATE sections SET content=? WHERE id=?", (new, sid))
        for (eid, ident, title, rel, conf, notes) in anc:
            hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                          source_stability_class, relationship, canonical_role, verified_date, verified_by_session,
                          confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                       (eid, "doi", ident, None, title, 1, "active-literature", rel, None, D, AUDIT_REF, conf, notes))
        for c in cal:
            hc.execute("""INSERT INTO confidence_calibration (entity_id, entity_type, confidence, calibration_date,
                          audit_ref, short_status, rationale) VALUES (?,?,?,?,?,?,?)""", c)
    for sid, new, label in plan:
        assert wc.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0] == new, label
    n_a = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE verified_by_session=?", (AUDIT_REF,)).fetchone()[0]
    n_c = hc.execute("SELECT COUNT(*) FROM confidence_calibration WHERE audit_ref=?", (AUDIT_REF,)).fetchone()[0]
    print(f"\nApplied: {len(plan)} banners, {n_a} anchors, {n_c} calibration rows. Read-back OK.")


if __name__ == "__main__":
    main()
