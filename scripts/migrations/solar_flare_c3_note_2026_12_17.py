"""
Solar-flare power-law gate follow-up — 2026-12-17 (audit_ref gsw-solar-flare-gates-2026-12-17). Mode A, owner-approved
("Add the C3 note", 2026-12-17, for the optional change proposed in
docs/prior_art_reviews/SOLAR_FLARE_POWER_LAW_GATES_2026_12_17.md §4).

Appends one dated note to C3 ("What's Contested" section) giving the solar-flare instance of the power-law question,
and adds two anchors (Verbeeck et al. 2019; Ryan et al. 2016), both Crossref-checked 2026-12-17, abstract level.
No labels change.

Dry run by default; --apply writes. Idempotent: notes and anchors are checked for presence first; a partial state
aborts. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-solar-flare-gates-2026-12-17"
D = "2026-12-17"
HEAD = f"\n\n> **ADDED {D} (`{AUDIT_REF}`).** "
TAIL = " *The text above is unchanged.*"

NOTES = [
    ("C3", "sections", "What's Contested", "naive log-log regression overestimates", HEAD + (
        "**Solar-flare instance.** Soft X-ray flare peak fluxes (GOES, since 1975) are the classic astrophysical "
        "'power law' (index about 2, often read as self-organised criticality). Verbeeck, Kraaikamp, Ryan & "
        "Podladchikova (ApJ 884, 50, 2019), applying robust statistics to about 9,600 GOES and 6,900 SDO/AIA flares, "
        "found the raw GOES peak flux best fit by a power law but background-corrected peak flux and fluence better fit "
        "by a lognormal. Ryan et al. (A&A 592, A133, 2016) showed that the fitted exponent depends on the detection "
        "threshold and steepens with flux, and that the true exponent cannot be recovered from GOES data alone. A power "
        "law, where one holds, does not by itself establish self-organised criticality: several mechanisms give one "
        "(see What's Established). Abstract level. Gate report: "
        "`docs/prior_art_reviews/SOLAR_FLARE_POWER_LAW_GATES_2026_12_17.md`." + TAIL)),
]

ANCHORS = [
    dict(entry_id="C3", source="doi", identifier="10.3847/1538-4357/ab3425", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Verbeeck, Kraaikamp, Ryan & Podladchikova 2019 - Solar Flare Distributions: Lognormal Instead of Power Law? (ApJ 884, 50)",
         notes="Solar-flare instance of C3's contested question: raw GOES peaks fit a power law, background-corrected sizes a lognormal. Crossref-checked 2026-12-17; abstract level."),
    dict(entry_id="C3", source="doi", identifier="10.1051/0004-6361/201628130", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Ryan, Dominique, Seaton, Stegen & White 2016 - Effects of flare definitions on the statistics of derived flare distributions (A&A 592, A133)",
         notes="Fitted GOES flare exponent depends on detection threshold; true exponent not recoverable from GOES/XRS. Crossref-checked 2026-12-17; abstract level."),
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
