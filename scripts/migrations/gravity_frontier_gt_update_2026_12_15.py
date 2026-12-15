"""
Gravity frontier update — 2026-12-15 (audit_ref gsw-gravity-frontier-2026-12-15). Mode A, owner-approved
("update the GT entries", 2026-12-15).

A literature scan of "is gravity quantum?" (docs/prior_art_reviews/GRAVITY_FRONTIER_SCAN_2026_12_15.md) found facts in
GT12, GT14, GT15 and GT17 that are now out of date. This appends one dated note to the end of each entry's
"What It Claims" section (the text above it is unchanged) and adds `cites` / `open_in_literature` anchors.
Every citation was checked on Crossref, arXiv or DataCite on 2026-12-15. Papers were read at the abstract
or metadata level only, as each note and anchor says. No labels change; no new entries.

Dry run by default; --apply writes. Idempotent: notes and anchors are checked for presence first; a
partial state aborts. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-gravity-frontier-2026-12-15"
D = "2026-12-15"
HEAD = f"\n\n> **ADDED {D} (`{AUDIT_REF}`).** "
TAIL = " *The text above is unchanged.*"

NOTES = {
    "GT12": dict(check="No such experiment has been done.", text=HEAD + (
        "Status from a literature scan (`docs/prior_art_reviews/GRAVITY_FRONTIER_SCAN_2026_12_15.md`; abstracts and metadata "
        "only unless stated). Still no experiment, positive or null, has reported gravity-mediated entanglement. "
        "(1) **Smallest measured source mass:** An et al. 2026 (Nat. Commun. 17:11425) measured the gravity "
        "between two 7.6 mg silicon wafers at 0.654–1.554 mm, in agreement with Newton (abstract read); the "
        "previous smallest was ~90 mg (Westphal et al. 2021). Against a BMV-scale mass of 10⁻¹⁴ kg, the ~10-order "
        "shortfall above is now ~9 orders. The ~7.5-order gap in superposed mass is unchanged (Pedalino et al. "
        "2026, Nature 649:866, sodium clusters above 170,000 amu; press summary only). "
        "(2) **Aziz & Howl 2025:** three peer-reviewed papers now argue that the entanglement they find is not "
        "mediated by classical gravity: Lin & Mondal 2026 (PRD 113:L061901; title only), Schneider, Huggett & "
        "Linnemann 2026 (CQG 43:177001; title only) and Tang et al. 2026 (PRD 114:106023; per its abstract the "
        "effect is exponentially short-ranged in bound matter). No reply by Aziz & Howl was found in print as of "
        "2026-12-15. "
        "(3) **What a positive witness would show:** Di Biagio 2026 (PRD 114:084050) argues that detecting "
        "entanglement is not a theory-independent witness that the field is non-classical; Mitrakos et al. 2026 "
        "(PRD 114:025019) that it points to gravitons only if retardation effects are detected. Both narrow the "
        "claims above; neither settles them. "
        "(4) **Plávala 2026:** the PRD paper received a correction on 11 Sep 2026 (Crossref). Its content is "
        "unread, and the note above was written from arXiv v4 before it. The test has not been performed." + TAIL)),
    "GT14": dict(check="so this should be checked kernel by kernel.", text=HEAD + (
        "Status from a literature scan (`docs/prior_art_reviews/GRAVITY_FRONTIER_SCAN_2026_12_15.md`). (1) The covariant form "
        "of the theory is now peer-reviewed: Oppenheim & Weller-Davies 2026, PRX 16:031007 (15 Jul 2026; "
        "Crossref links it to arXiv:2302.07283; abstract read). (2) Oppenheim & Sajjad 2026 (preprint, "
        "arXiv:2605.05375) bound the theory's linearised stochastic modes using gravitational-wave and LISA "
        "Pathfinder data, in the covariant couplings. Oppenheim's own summary (a blog post, not peer-reviewed) "
        "says about five orders of magnitude remain open. That figure uses a different parameterisation from "
        "Janse et al.'s ~9 and ~11 orders above, so the two are not comparable, and it depends on whether LISA "
        "Pathfinder and gravitational-wave data legitimately bound the couplings, which Oppenheim himself "
        "questions. (3) A second minimum-noise argument from this group (Braccini et al. 2026, preprint) is "
        "recorded in GT17." + TAIL)),
    "GT15": dict(check="so the model also makes a prediction for the entanglement test (GT12).", text=HEAD + (
        "Status from a literature scan (`docs/prior_art_reviews/GRAVITY_FRONTIER_SCAN_2026_12_15.md`). (1) The XENONnT paper "
        "is published as PRL 136:120201 (23 Mar 2026; Crossref); the R₀ numbers above were read from arXiv v2 on "
        "2026-10-19. (2) **Convention:** Diósi's and Penrose's normalisations of the model differ, and a bound on "
        "R₀ shifts by a factor of about 3 between them. Per a review by Curceanu et al. 2026 (preprint, "
        "arXiv:2610.35608, read through a summary only; several of its authors built the emission model), the "
        "numbers above are in Diósi's normalisation. Any R₀ quoted elsewhere should carry its convention. "
        "(3) **Coloured noise:** relativistic collapse theory is moving to non-Markovian noise (Gundhi, Diósi & "
        "Carlesso 2026, PRA 114:012203). Its abstract gives no gravitational (DP) version and no bounds, none was "
        "found elsewhere, and the bounds above do not reach such models." + TAIL)),
    "GT17": dict(check="The threshold's generality rests on one group's preprint so far.", text=HEAD + (
        "Status from a literature scan (`docs/prior_art_reviews/GRAVITY_FRONTIER_SCAN_2026_12_15.md`). (1) A second group now "
        "argues for a noise floor: Braccini, Panella, Serafini, Bose & Oppenheim 2026 (preprint, "
        "arXiv:2611.38148; abstract read). For all continuous, Markovian theories coupling classical gravity to "
        "quantum matter, the decoherence–diffusion trade-off (GT14) forbids entangling two masses that a plane "
        "can separate, unless each mass density is smeared on the scale of their separation. That smearing "
        "weakens the Newtonian force by about an order of magnitude, so a force measurement at the "
        "entanglement-experiment separation, accurate to tens of percent, could exclude the mechanism. They say "
        "existing short-range tests imply an acceleration-noise floor about five orders below LISA Pathfinder's "
        "sensitivity. (2) Fabiano et al. 2026 is still a preprint (v2, 13 May 2026; no journal reference as of "
        "2026-12-15), and no rebuttal was found. So 'one group's preprint' above now reads 'two groups, both "
        "preprints'. The ~10⁻¹⁸ m s⁻²/√Hz threshold has still not been read off the paper." + TAIL)),
}

V = "Verified on Crossref 2026-12-15."
VA = "Verified on arXiv 2026-12-15."
ANCHORS = [
    dict(entry_id="GT12", source="doi", identifier="10.1038/s41467-026-78187-4", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="An et al. 2026 - Test of the gravitational interaction between milligram masses using a miniature torsion pendulum (Nat. Commun. 17:11425)",
         notes="Gravity between two 7.6 mg silicon wafers at 0.654-1.554 mm agrees with Newton; smallest measured gravitational source (was ~90 mg, Westphal 2021). Abstract read 2026-12-15. " + V),
    dict(entry_id="GT12", source="doi", identifier="10.1038/s41586-025-09917-9", tier=1, stability="active-literature",
         relationship="cites", confidence="low",
         title="Pedalino et al. 2026 - Probing quantum mechanics with nanoparticle matter-wave interferometry (Nature 649:866-870)",
         notes="Sodium clusters above 170,000 amu in a matter-wave interferometer: the record mass in a demonstrated superposition, behind GT12's ~7.5-order gap. Press summary only. " + V),
    dict(entry_id="GT12", source="doi", identifier="10.1103/fv38-kgkb", tier=1, stability="active-literature",
         relationship="cites", confidence="low",
         title="Lin & Mondal 2026 - Can Newtonian gravity produce quantum entanglement? (PRD 113:L061901)",
         notes="Peer-reviewed critique of Aziz & Howl 2025. Title and metadata only. " + V),
    dict(entry_id="GT12", source="doi", identifier="10.1088/1361-6382/ae6f62", tier=1, stability="active-literature",
         relationship="cites", confidence="low",
         title="Schneider, Huggett & Linnemann 2026 - A demonstration that classical gravity does not produce entanglement (CQG 43:177001)",
         notes="Peer-reviewed critique of Aziz & Howl 2025. Title and metadata only. " + V),
    dict(entry_id="GT12", source="doi", identifier="10.1103/bg9v-ln16", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Tang, Yang, Xue, Yu & Han 2026 - Matter-mediated entanglement by classical gravity under realistic matter dynamics (PRD 114:106023)",
         notes="Peer-reviewed critique of Aziz & Howl 2025: the effect is exponentially short-ranged in bound matter and negligible in unbound matter until wave packets overlap. Abstract read by the 2026-12-15 scan. " + V),
    dict(entry_id="GT12", source="doi", identifier="10.1103/r8ry-sp35", tier=1, stability="active-literature",
         relationship="open_in_literature", confidence="medium",
         title="Di Biagio 2026 - Gravity-induced entanglement is not a theory-independent witness of nonclassicality of the gravitational field (PRD 114:084050; arXiv:2511.02683)",
         notes="Argues detecting gravity-induced entanglement alone does not rule out a classical field, because the no-go theorems' locality is informational. Abstract read by the 2026-12-15 scan. " + V),
    dict(entry_id="GT12", source="doi", identifier="10.1103/lq47-1hfg", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Mitrakos, Papageorgiou, Perche & Christodoulou 2026 - When does entanglement through gravity imply gravitons? (PRD 114:025019; arXiv:2601.03214)",
         notes="A positive witness supports gravitons only if retardation effects are detected. Abstract read by the 2026-12-15 scan. " + V),
    dict(entry_id="GT14", source="doi", identifier="10.1103/2rcd-dzcf", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Oppenheim & Weller-Davies 2026 - Covariant path integrals for quantum fields backreacting on classical space-time (PRX 16:031007; arXiv:2302.07283)",
         notes="Covariant path-integral form of classical-quantum gravity, proven completely positive directly. Crossref lists arXiv:2302.07283 as its preprint. Abstract read 2026-12-15. " + V),
    dict(entry_id="GT14", source="arxiv", identifier="2605.05375", tier=3, stability="preprint-evolving",
         relationship="cites", confidence="low",
         title="Oppenheim & Sajjad 2026 - Stochastic modes in postquantum classical gravity (arXiv:2605.05375, v2 17 Sep 2026)",
         notes="Bounds linearised stochastic spin-2/spin-0 modes with gravitational-wave and LISA Pathfinder data. Preprint; first half of the HTML read by the 2026-12-15 scan via a summary. The 'about five orders open' figure is Oppenheim's blog, not this paper as read. " + VA),
    dict(entry_id="GT15", source="doi", identifier="10.1103/g7xn-bwfs", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Gundhi, Diósi & Carlesso 2026 - Toward relativistic generalization of collapse models (PRA 114:012203; arXiv:2507.06954)",
         notes="Relativistic collapse master equation with Lorentz-invariant non-Markovian (coloured) noise. Abstract has no gravitational (DP) version and no bounds. Abstract read by the 2026-12-15 scan. " + V),
    dict(entry_id="GT15", source="arxiv", identifier="2610.35608", tier=3, stability="preprint-evolving",
         relationship="cites", confidence="low",
         title="Curceanu, Bortolotti, Diósi, Manti & Piscicchia 2026 - review of underground collapse tests (arXiv:2610.35608)",
         notes="States XENONnT's R0 bounds in Diosi's normalisation and the Diosi/Penrose convention difference. Preprint; read through a fetch summary only. Several authors built the emission model. " + VA),
    dict(entry_id="GT17", source="arxiv", identifier="2611.38148", tier=3, stability="preprint-evolving",
         relationship="cites", confidence="medium",
         title="Braccini, Panella, Serafini, Bose & Oppenheim 2026 - Millimetre-scale experiments can test the quantum nature of spacetime (arXiv:2611.38148)",
         notes="For all continuous Markovian classical-quantum theories, the decoherence-diffusion trade-off forbids entangling plane-separable masses unless densities are smeared at the separation scale; force tests at tens of percent could exclude this; noise floor ~5 orders below LISA Pathfinder. Preprint (v1, 27 Nov 2026). Abstract read 2026-12-15. " + VA),
]


def anchor_present(hc, x):
    return hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND source=? AND identifier=? AND relationship=?",
                      (x["entry_id"], x["source"], x["identifier"], x["relationship"])).fetchone() is not None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    conn = sqlite3.connect(DS_WIKI_DB); hc = sqlite3.connect(WIKI_HISTORY_DB)
    plan = {}
    for eid, n in NOTES.items():
        row = conn.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name='What It Claims'",
                           (eid,)).fetchone()
        if row is None:
            raise SystemExit(f"ABORT — {eid} What It Claims not found")
        sid, content = row
        done = n["text"] in content
        if not done and AUDIT_REF in content:
            raise SystemExit(f"ABORT — partial state in {eid}")
        if not done and n["check"] not in content:
            raise SystemExit(f"ABORT — {eid} check string missing: {n['check']!r}")
        plan[eid] = (sid, content, done)
        print(f"  {eid}: note {'already applied' if done else 'to add'} ({len(n['text'])} chars)")
    todo = [x for x in ANCHORS if not anchor_present(hc, x)]
    print(f"  anchors: {len(ANCHORS) - len(todo)} present, {len(todo)} to add")
    if not a.apply:
        print("DRY RUN — nothing written. Re-run with --apply."); return
    try:
        for eid, (sid, content, done) in plan.items():
            if not done:
                n = conn.execute("UPDATE sections SET content=? WHERE id=?", (content + NOTES[eid]["text"], sid)).rowcount
                if n != 1: raise SystemExit(f"rowcount {n} for {eid}")
        for x in todo:
            hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                          source_stability_class, relationship, canonical_role, verified_date, verified_by_session,
                          confidence, notes) VALUES (?,?,?,NULL,?,?,?,?,NULL,?,?,?,?)""",
                       (x["entry_id"], x["source"], x["identifier"], x["title"], x["tier"], x["stability"],
                        x["relationship"], D, AUDIT_REF, x["confidence"], x["notes"]))
        conn.commit(); hc.commit()
    except BaseException:
        conn.rollback(); hc.rollback(); raise
    for eid, (sid, _, _) in plan.items():
        got = conn.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0]
        if got.count(NOTES[eid]["text"]) != 1:
            raise SystemExit(f"Post-write drift in {eid}")
    for x in ANCHORS:
        c = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                       (x["entry_id"], x["identifier"], x["relationship"])).fetchone()[0]
        if c != 1:
            raise SystemExit(f"Post-write drift: anchor {x['entry_id']} {x['identifier']} x{c}")
    print("  verified: 4 notes present once each; 12 anchors present once each")


if __name__ == "__main__":
    main()
