"""
P14a parked — 2026-12-18 (audit_ref gsw-p14a-data-check-2026-12-18). Mode A, owner-approved ("Yes, park it",
2026-12-18, for the change proposed in docs/prior_art_reviews/P14A_DATA_CHECK_2026_12_18.md, Options §1).

Appends a dated note to P14's critical_gaps and to its three_state (label prefix unchanged: Speculative), and adds
one calibration row for P14a (Speculative, parked, `undecidable-with-obtainable-data`). No label changes.

Dry run by default; --apply writes. Idempotent: notes and row are checked for presence first; a partial state
aborts. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-p14a-data-check-2026-12-18"
D = "2026-12-18"
REPORT = "docs/prior_art_reviews/P14A_DATA_CHECK_2026_12_18.md"

GAPS_CHECK = "**Recommendation:** run the cross-taxon version first"
GAPS_NOTE = (
    f"\n\n> **ADDED {D} (`{AUDIT_REF}`).** **P14a PARKED — not runnable with obtainable data "
    "(`undecidable-with-obtainable-data`).** A data check (abstract level) corrects \"runnable now\" and \"the data "
    "largely exist\". (1) Vessel-level branching statistics exist for mammals only (mouse lung, human head and torso, "
    "rat and human kidney, mouse coronary; Tekin et al. 2016; Brummer et al. 2021, J R Soc Interface 18:20200624) "
    "plus plants; none comparable for birds, fish, reptiles or insects, and within mammals the value depends on organ "
    "and resolution. (2) Each regression point is a taxon, and only about 3-6 taxa have both a resting and a maximum "
    "exponent (mammals, birds via Bishop 1999, teleosts via Killen et al. 2016, scattered others). With no true "
    "relation, R^2 > 0.6 occurs by chance in about 23% of samples at n = 4 and 12% at n = 5 (simulation), and "
    "phylogenetic correction over so few taxa is not meaningful. Today there is one usable point (mammals). No direct "
    "prior test was found. Rival accounts of the gap without branching variance: muscle aerobic capacity (Weibel et "
    "al. 2004), heart mass and haemoglobin (Bishop 1999), metabolic-level boundaries (Glazier 2005, 2008); and "
    "asymmetric networks can still give 3/4 (Brummer, Savage & Enquist 2017). The within-species design above remains "
    "the clean test, but it needs a lab. Resume if cross-taxon vascular branching data for at least ~8 taxa appear. "
    f"Report: `{REPORT}`. *The text above is unchanged.*")
TS_NOTE = f" | {D}: P14a parked, not runnable with obtainable data [undecidable-with-obtainable-data] ({AUDIT_REF})"

CAL = ("P14a", "conjecture", "Speculative", D, AUDIT_REF,
       "Parked: not runnable with obtainable data [undecidable-with-obtainable-data]",
       "Branching-variance data exist for mammals only; only ~3-6 taxa have both exponents, so R^2 > 0.6 is reached by "
       "chance 12-23% of the time at n = 4-5 and phylogenetic correction is not meaningful. Corrects the 2026-07-25 "
       "'runnable now / data largely exist'. Label unchanged. Resume if cross-taxon vascular branching data for ~8+ "
       f"taxa appear; within-species design needs a lab. Report: {REPORT}.")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    conn = sqlite3.connect(DS_WIKI_DB); hc = sqlite3.connect(WIKI_HISTORY_DB)
    gaps, ts = conn.execute("SELECT critical_gaps, three_state FROM conjectures WHERE id='P14'").fetchone()
    gaps_done, ts_done = GAPS_NOTE in gaps, TS_NOTE in ts
    if not gaps_done and GAPS_CHECK not in gaps:
        raise SystemExit("ABORT — P14 critical_gaps check string missing")
    if not ts.startswith("Speculative"):
        raise SystemExit("ABORT — P14 three_state prefix is not Speculative")
    cal_done = hc.execute("SELECT 1 FROM confidence_calibration WHERE entity_id=? AND calibration_date=? AND audit_ref=?",
                          (CAL[0], D, AUDIT_REF)).fetchone() is not None
    states = {gaps_done, ts_done, cal_done}
    if len(states) > 1:
        raise SystemExit(f"ABORT — partial state: gaps={gaps_done} three_state={ts_done} calibration={cal_done}")
    print(f"  P14 critical_gaps note: {'already applied' if gaps_done else 'to add'} ({len(GAPS_NOTE)} chars)")
    print(f"  P14 three_state note:   {'already applied' if ts_done else 'to add'}")
    print(f"  P14a calibration row:   {'present' if cal_done else 'to add'}")
    if not a.apply:
        print("DRY RUN — nothing written. Re-run with --apply."); return
    if gaps_done:
        print("  nothing to do"); return
    try:
        n = conn.execute("UPDATE conjectures SET critical_gaps=?, three_state=? WHERE id='P14'",
                         (gaps + GAPS_NOTE, ts + TS_NOTE)).rowcount
        if n != 1:
            raise SystemExit("rowcount != 1")
        hc.execute("""INSERT INTO confidence_calibration (entity_id, entity_type, confidence, calibration_date, audit_ref,
                      short_status, rationale) VALUES (?,?,?,?,?,?,?)""", CAL)
        conn.commit(); hc.commit()
    except BaseException:
        conn.rollback(); hc.rollback(); raise
    g2, t2 = conn.execute("SELECT critical_gaps, three_state FROM conjectures WHERE id='P14'").fetchone()
    if g2.count(GAPS_NOTE) != 1 or t2.count(TS_NOTE) != 1:
        raise SystemExit("Post-write drift in P14")
    row = hc.execute("SELECT confidence, audit_ref FROM claim_status_latest WHERE entity_id='P14a'").fetchone()
    if row != ("Speculative", AUDIT_REF):
        raise SystemExit(f"Post-write drift: claim_status_latest P14a = {row}")
    print("  verified: P14 notes present once each; P14a latest = Speculative under", AUDIT_REF)


if __name__ == "__main__":
    main()
