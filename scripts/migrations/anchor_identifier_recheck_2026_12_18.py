"""
Re-check rows for the 12 anchors corrected by anchor_identifier_fixes_2026_12_18.py (audit_ref
gsw-anchor-identifier-fixes-2026-12-18). Reads data/reports/anchor_identifier_check_2026_12/flags_run2_after_fixes.json
(the check re-run after the fixes) and adds one dated anchor_identifier_checks row per corrected anchor.
358 (short title field) and 362/833 (1967 original vs 2000 reprint, title says 'reissue') are false alarms, read by hand.
Dry run by default; --apply writes. Idempotent.
"""
import argparse, json, sqlite3
from pathlib import Path
HIST = Path("data/wiki_history.db"); AUDIT_REF = "gsw-anchor-identifier-fixes-2026-12-18"; D = "2026-12-18"
IDS = (358, 362, 833, 633, 860, 897, 509, 657, 794, 845, 847, 1009)
FA = {358: "Short title field for the GRG 2013 republication; right paper.",
      362: "Year 1967 is the original; the DOI is the 2000 GRG reprint (title says reissue).",
      833: "Year 1967 is the original; the DOI is the 2000 GRG reprint (title says reissue)."}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    f = {r["anchor_id"]: r for r in json.load(open("data/reports/anchor_identifier_check_2026_12/flags_run2_after_fixes.json"))}
    rows = []
    for i in IDS:
        r = f[i]; fl = r["flags"]
        if i in FA:
            v, n = "false_alarm", FA[i]
        elif fl == ["ok"]:
            v, n = "ok", "Corrected value resolves to the intended paper."
        else:
            raise SystemExit(f"ABORT — anchor {i} still flagged: {fl}")
        rows.append((i, D, "crossref" if r["source"] == "doi" else "arxiv", ",".join(fl), r["resolved_title"],
                     r["resolved_year"], json.dumps(r["updates"]), v, n, AUDIT_REF))
    h = sqlite3.connect(HIST)
    n = h.execute("SELECT count(*) FROM anchor_identifier_checks WHERE audit_ref=?", (AUDIT_REF,)).fetchone()[0]
    if n == len(rows):
        print("Already applied; nothing to do."); return
    if n:
        raise SystemExit(f"ABORT — partial state {n}/{len(rows)}")
    print(f"Will insert {len(rows)} re-check rows.")
    if not a.apply:
        print("Dry run only."); return
    with h:
        h.executemany("INSERT INTO anchor_identifier_checks (anchor_id, checked_date, resolver, flags, resolved_title, "
                      "resolved_year, update_notices, verdict, verdict_note, audit_ref) VALUES (?,?,?,?,?,?,?,?,?,?)", rows)
    assert h.execute("SELECT count(*) FROM anchor_identifier_checks WHERE audit_ref=?", (AUDIT_REF,)).fetchone()[0] == len(rows)
    print("Applied and read back.")


if __name__ == "__main__":
    main()
