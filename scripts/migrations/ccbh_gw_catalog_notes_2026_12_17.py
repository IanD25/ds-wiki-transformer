"""
CCBH GW-catalog gate follow-up — 2026-12-17 (audit_ref gsw-ccbh-gw-gates-2026-12-17). Mode A, owner-approved
("Add the notes", 2026-12-17, for the change proposed in docs/prior_art_reviews/CCBH_GW_CATALOG_GATES_2026_12_17.md §4).

Appends one dated note each to GT11 ("What It Claims" section), P17 and P23 (conjectures.critical_gaps), citing
Wu, Sun & Li 2026 (arXiv:2612.06749, preprint, read in full 2026-12-17; checked on the arXiv API), and adds one
anchor per entry. No labels change: P17's relabel is left to the owner on publication.

Dry run by default; --apply writes. Idempotent: notes and anchors are checked for presence first; a partial state
aborts. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-ccbh-gw-gates-2026-12-17"
D = "2026-12-17"
HEAD = f"\n\n> **ADDED {D} (`{AUDIT_REF}`).** "
TAIL = " *The text above is unchanged.*"
SRC = ("Wu, Sun & Li 2026 (arXiv:2612.06749, preprint, read in full) analyse 259 binary-black-hole mergers from "
       "GWTC-5.0 (LVK, May 2026, 390 events through O4b) with a hierarchical population model that allows gas "
       "accretion and accounts for selection: the 95% upper limit on k falls from about 1.74 (O1-O3 alone, their model) "
       "to about 0.48; posterior median k = 0.22 (68%: 0.09-0.37). Model-dependent: coupling is assumed to add mass but "
       "not spin, with a power-law birth-to-merger delay and black holes born at least 1 Gyr after the Big Bang; masses "
       "and redshifts alone still strongly disfavour moderate k (log-likelihood drop about 8.7 from k = 0.125 to 0.75 "
       "without spins, 20.3 with). The paper gives an upper limit, not a significance for excluding k = 3 or k = 1. "
       "Gate report: `docs/prior_art_reviews/CCBH_GW_CATALOG_GATES_2026_12_17.md`.")

# (entry, table, field/section, check string, note)
NOTES = [
    ("GT11", "sections", "What It Claims", "further constrain the hypothesis.", HEAD + (
        "**Newer gravitational-wave constraint.** " + SRC + " This supersedes the GWTC-3 limits above (k < 2.1, or "
        "< 1.1 with the corrected delay time; Amendola et al. 2024) as the tightest stellar-mass constraint; within this "
        "model both k = 3 and Cadoni's k = 1 lie above the 95% limit." + TAIL)),
    ("P17", "conjectures", "critical_gaps", "8. JWST HIGH-z TENSION", HEAD + (
        "**GW CONSTRAINT TIGHTENED (GWTC-5.0).** " + SRC + " This is a non-elliptical-galaxy channel and puts k = 3 far "
        "outside the 95% interval, which bears on this entry's first kill condition (k != 3 at >3 sigma). Not applied as "
        "a falsification: the result is unreviewed, model-dependent and states no significance for k = 3. Label review "
        "on publication is the owner's decision. The D_eff = k bridge itself is not tested by this result." + TAIL)),
    ("P23", "conjectures", "critical_gaps", "4. STELLAR-MASS vs SMBH TENSION", HEAD + (
        "**Gap 4 sharpened (GWTC-5.0).** " + SRC + " Stellar-mass k <~ 0.5 against Farrah et al.'s supermassive "
        "k ~ 3 puts Prediction 1 (one universal k) under sharper tension. Letting k depend on mass to absorb it would "
        "meet this entry's first kill condition rather than rescue it." + TAIL)),
]

ANCHORS = [
    dict(entry_id=e, source="arxiv", identifier="arXiv:2612.06749", tier=2, stability="preprint-evolving",
         relationship=rel, confidence="medium",
         title="Wu, Sun & Li 2026 - Population Constraints on Cosmological Coupling and Gas Accretion from Binary Black Hole Mergers in GWTC-5.0 (arXiv:2612.06749, preprint)",
         notes=note)
    for e, rel, note in [
        ("GT11", "cites", "GWTC-5.0 population analysis: k < 0.48 at 95% (model-dependent). Read in full 2026-12-17; preprint; checked on the arXiv API."),
        ("P17", "contradicts", "Puts k = 3 far outside the 95% interval for stellar-mass BHs (k < 0.48, model-dependent); no significance stated for k = 3. Read in full 2026-12-17; preprint; checked on the arXiv API."),
        ("P23", "cites", "Stellar-mass k < 0.48 (95%) vs Farrah supermassive k ~ 3: sharpens the universal-k tension. Read in full 2026-12-17; preprint; checked on the arXiv API."),
    ]
]


def get(conn, eid, table, field):
    if table == "sections":
        r = conn.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name=?", (eid, field)).fetchone()
    else:
        r = conn.execute(f"SELECT id, {field} FROM conjectures WHERE id=?", (eid,)).fetchone()
    if r is None:
        raise SystemExit(f"ABORT — {eid} {field} not found")
    return r


def put(conn, table, field, key, value):
    if table == "sections":
        return conn.execute("UPDATE sections SET content=? WHERE id=?", (value, key)).rowcount
    return conn.execute(f"UPDATE conjectures SET {field}=? WHERE id=?", (value, key)).rowcount


def anchor_present(hc, x):
    return hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND source=? AND identifier=? AND relationship=?",
                      (x["entry_id"], x["source"], x["identifier"], x["relationship"])).fetchone() is not None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    conn = sqlite3.connect(DS_WIKI_DB); hc = sqlite3.connect(WIKI_HISTORY_DB)
    plan = []
    for eid, table, field, check, text in NOTES:
        key, content = get(conn, eid, table, field)
        done = text in content
        if not done and AUDIT_REF in content:
            raise SystemExit(f"ABORT — partial state in {eid}")
        if not done and check not in content:
            raise SystemExit(f"ABORT — {eid} check string missing: {check!r}")
        plan.append((eid, table, field, key, content, text, done))
        print(f"  {eid} ({table}.{field}): note {'already applied' if done else 'to add'} ({len(text)} chars)")
    todo = [x for x in ANCHORS if not anchor_present(hc, x)]
    print(f"  anchors: {len(ANCHORS) - len(todo)} present, {len(todo)} to add")
    if not a.apply:
        print("DRY RUN — nothing written. Re-run with --apply."); return
    try:
        for eid, table, field, key, content, text, done in plan:
            if not done and put(conn, table, field, key, content + text) != 1:
                raise SystemExit(f"rowcount != 1 for {eid}")
        for x in todo:
            hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                          source_stability_class, relationship, canonical_role, verified_date, verified_by_session,
                          confidence, notes) VALUES (?,?,?,NULL,?,?,?,?,NULL,?,?,?,?)""",
                       (x["entry_id"], x["source"], x["identifier"], x["title"], x["tier"], x["stability"],
                        x["relationship"], D, AUDIT_REF, x["confidence"], x["notes"]))
        conn.commit(); hc.commit()
    except BaseException:
        conn.rollback(); hc.rollback(); raise
    for eid, table, field, key, _, text, _ in plan:
        got = get(conn, eid, table, field)[1]
        if got.count(text) != 1:
            raise SystemExit(f"Post-write drift in {eid}")
    for x in ANCHORS:
        c = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                       (x["entry_id"], x["identifier"], x["relationship"])).fetchone()[0]
        if c != 1:
            raise SystemExit(f"Post-write drift: anchor {x['entry_id']} {x['identifier']} x{c}")
    print(f"  verified: {len(NOTES)} notes present once each; {len(ANCHORS)} anchors present once each")


if __name__ == "__main__":
    main()
