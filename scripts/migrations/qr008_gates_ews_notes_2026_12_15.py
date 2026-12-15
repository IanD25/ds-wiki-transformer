"""
QR-008 gates follow-up — 2026-12-15 (audit_ref gsw-qr008-gates-2026-12-15). Mode A, owner-approved
("Apply them", 2026-12-15, for the changes proposed in docs/prior_art_reviews/QR-008_GATES_2026_12_15.md §5).

Appends one dated note to the end of the "What It Claims" section of EWS9 (deep-learning warnings: successors)
and EWS3 (tipping types: mechanism classification reframed as tipping probability; rate-tipping indicators),
and adds 7 `cites` anchors at medium confidence. Every citation was checked on Crossref or arXiv on 2026-12-15;
papers were read at the abstract level only. No labels change; no new entries.

Dry run by default; --apply writes. Idempotent: notes and anchors are checked for presence first; a
partial state aborts. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-qr008-gates-2026-12-15"
D = "2026-12-15"
HEAD = f"\n\n> **ADDED {D} (`{AUDIT_REF}`).** "
TAIL = " *The text above is unchanged.*"

NOTES = {
    "EWS9": dict(check="Single study: contested until reproduced.", text=HEAD + (
        "Successors, from the QR-008 gates (`docs/prior_art_reviews/QR-008_GATES_2026_12_15.md`; abstracts only). "
        "Classifiers that warn and name the bifurcation type have since been extended and partly reproduced by other "
        "groups: to the five codimension-one discrete-time bifurcations, with chick-heart data (Bury et al. 2023, "
        "Nat. Commun. 14:6331; best at period-doubling, Neimark-Sacker and fold); to irregularly sampled series "
        "(Zhuge, Li & Chen 2025, R. Soc. Open Sci. 12:242240); and to red (coloured) noise, AUC 0.9-1 on model "
        "series (Babazadeh Maghsoodlo et al. 2025, Mathematics 13:2782). Deb et al. 2022 (R. Soc. Open Sci. "
        "9:211475) also predict whether the coming transition is catastrophic or non-catastrophic. A preprint "
        "(Sanders, Kuehn, Hilder & Bastiaansen 2026, arXiv:2610.38866) reads supercritical vs subcritical from noisy "
        "pre-transition data, with a trade-off: the conditions that make the type readable also raise the risk of "
        "noise-induced tipping first. Bifurcation-type classification is therefore prior art for QR-008's first "
        "stage. The 'single study' caveat above now applies to the empirical tests, which remain few." + TAIL)),
    "EWS3": dict(check="(Report: `docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md`.)", text=HEAD + (
        "From the QR-008 gates (`docs/prior_art_reviews/QR-008_GATES_2026_12_15.md`; abstracts only). "
        "(1) **The mechanism is not read from the data.** No classifier that labels tipping as bifurcation-, noise- "
        "or rate-induced from pre-transition data was found. The literature predicts the probability that a given "
        "trajectory tips instead: Huang, Bathiany, Ashwin & Boers 2024 (Nat. Mach. Intell. 6:1556) for rate-induced "
        "tipping, noting that slowing-down indicators generally cannot tell noise-induced tipping from no tipping; "
        "Zhang et al. 2026 (Chaos Solitons Fractals 209:118374) for an AMOC box model in which identical forcing "
        "tips some ensemble members and not others. "
        "(2) **Rate-induced tipping now has a dedicated indicator:** Ritchie, Kachhara & Ashwin 2026 (J. Phys. "
        "Complexity 7:035015) use the signed distance to an approximate R-tipping threshold, which embeds knowledge "
        "of the system and of the future forcing; its skill compares favourably with simple thresholds. This is the "
        "published form of the co-moving-frame idea above. Slowing-down indicators rise late under rate-induced "
        "tipping (Ritchie & Sieber 2016, Chaos 26:093116), consistent with QR-006b's near-chance stratum S5." + TAIL)),
}

V = "Verified on Crossref 2026-12-15."

ANCHORS = [
    dict(entry_id="EWS9", source="doi", identifier="10.1038/s41467-023-42020-z", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Bury, Dylewsky, Bauch, Anand, Glass et al. 2023 - Predicting discrete-time bifurcations with deep learning (Nat. Commun. 14:6331)",
         notes="Classifier for the five codimension-one discrete-time bifurcations; beats common indicators; chick-heart period-doubling data. Abstract read 2026-12-15. " + V),
    dict(entry_id="EWS9", source="doi", identifier="10.1098/rsos.242240", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Zhuge, Li & Chen 2025 - Deep learning for predicting the occurrence of tipping points (R. Soc. Open Sci. 12:242240; arXiv:2407.18693)",
         notes="Normal-form-trained deep learning; outperforms traditional indicators on model series and works on irregularly sampled and empirical series. Abstract read 2026-12-15. " + V),
    dict(entry_id="EWS9", source="doi", identifier="10.3390/math13172782", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Babazadeh Maghsoodlo, Dylewsky, Anand & Bauch 2025 - Deep learning for bifurcation detection: extending early warning signals to dynamical systems with coloured noise (Mathematics 13:2782)",
         notes="Fold / transcritical / Hopf / null classifier trained on red noise; white-noise-trained classifier also works on coloured series (AUC 0.9-1, model series). Abstract read 2026-12-15. " + V),
    dict(entry_id="EWS9", source="doi", identifier="10.1098/rsos.211475", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Deb, Sidheekh, Clements, Krishnan & Dutta 2022 - Machine learning methods trained on simple models can predict critical transitions in complex natural systems (R. Soc. Open Sci. 9:211475)",
         notes="EWSNet: warns and predicts whether a transition is catastrophic or non-catastrophic. Abstract read 2026-12-15. " + V),
    dict(entry_id="EWS3", source="doi", identifier="10.1038/s42256-024-00937-0", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Huang, Bathiany, Ashwin & Boers 2024 - Deep learning for predicting rate-induced tipping (Nat. Mach. Intell. 6:1556-1565)",
         notes="Predicts transition probabilities ahead of rate-induced tipping; states slowing-down indicators generally cannot distinguish noise-induced tipping from no tipping. Abstract read 2026-12-15. " + V),
    dict(entry_id="EWS3", source="doi", identifier="10.1016/j.chaos.2026.118374", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Zhang, Huang, Bathiany, Shin, Ben-Yami, Zhou et al. 2026 - Probabilistic anticipation of AMOC transitions under critical forcing magnitudes and rates via deep learning (Chaos Solitons Fractals 209:118374; arXiv:2509.06450)",
         notes="AMOC box model under B-, R- and N-tipping: identical forcing tips some ensemble members and not others; CNN predicts per-trajectory tipping probability. Abstract read 2026-12-15. " + V),
    dict(entry_id="EWS3", source="doi", identifier="10.1088/2632-072X/aea2ff", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Ritchie, Kachhara & Ashwin 2026 - Evaluating the skill of a geometric early warning for tipping in a rapidly forced nonlinear system (J. Phys. Complexity 7:035015; arXiv:2605.16128)",
         notes="Geometric R-tipping indicator: signed distance to an approximate R-tipping threshold, embedding knowledge of the system and future forcing; skill compares favourably with simple thresholds (AMOC 3-box model). Abstract read 2026-12-15. " + V),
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
    print(f"  verified: {len(NOTES)} notes present once each; {len(ANCHORS)} anchors present once each")


if __name__ == "__main__":
    main()
