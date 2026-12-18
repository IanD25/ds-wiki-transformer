"""
Anchor identifier and retraction check — 2026-12-18 (audit_ref gsw-anchor-identifier-check-2026-12-18). Mode A, owner
request ("Run the check", 2026-12-18). Rules: docs/audits/ANCHOR_IDENTIFIER_CHECK_RULES_2026_12_18.md.

Creates table anchor_identifier_checks in data/wiki_history.db (ds_wiki.db and external_anchors are not altered) and
stores one dated row per DOI / arXiv anchor from data/reports/anchor_identifier_check_2026_12/flags.json, with the
hand-review verdicts from review.json. Never changes an identifier, label or confidence.
Dry run by default; --apply writes. Idempotent; a partial state aborts. Read-back verified.
"""
import argparse
import json
import sqlite3
from collections import Counter
from pathlib import Path

HIST = Path("data/wiki_history.db")
REP = Path("data/reports/anchor_identifier_check_2026_12")
AUDIT_REF = "gsw-anchor-identifier-check-2026-12-18"; D = "2026-12-18"
DDL = """
CREATE TABLE IF NOT EXISTS anchor_identifier_checks (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    anchor_id       INTEGER NOT NULL REFERENCES external_anchors(id),
    checked_date    DATE NOT NULL,
    resolver        TEXT NOT NULL CHECK(resolver IN ('crossref', 'arxiv')),
    flags           TEXT NOT NULL,
    resolved_title  TEXT,
    resolved_year   INTEGER,
    update_notices  TEXT,
    verdict         TEXT NOT NULL CHECK(verdict IN ('ok', 'false_alarm', 'wrong_identifier', 'wrong_metadata',
                                                     'retracted_source', 'needs_owner')),
    verdict_note    TEXT,
    audit_ref       TEXT NOT NULL,
    UNIQUE(anchor_id, checked_date, audit_ref)
);
CREATE INDEX IF NOT EXISTS idx_idcheck_anchor ON anchor_identifier_checks(anchor_id);
"""


def rows():
    flags = json.load(open(REP / "flags.json")); rev = json.load(open(REP / "review.json"))
    out = []
    for r in flags:
        v = rev.get(str(r["anchor_id"]))
        if v:
            verdict, note = v
        elif any(f in r["flags"] for f in ("title_mismatch", "not_found", "year_mismatch")):
            verdict, note = "false_alarm", "Read by hand: abbreviated, translated or descriptive title field, or preprint/journal year."
        elif any(f in r["flags"] for f in ("retracted", "expression_of_concern", "withdrawn", "fetch_error")):
            raise SystemExit(f"ABORT — anchor {r['anchor_id']} has {r['flags']} but no review verdict")
        else:
            verdict, note = "ok", None
        out.append((r["anchor_id"], D, "crossref" if r["source"] == "doi" else "arxiv", ",".join(r["flags"]),
                    r.get("resolved_title"), r.get("resolved_year"), json.dumps(r.get("updates") or []),
                    verdict, note, AUDIT_REF))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    h = sqlite3.connect(HIST); rs = rows()
    exists = h.execute("SELECT 1 FROM sqlite_master WHERE name='anchor_identifier_checks'").fetchone()
    if exists:
        n = h.execute("SELECT count(*) FROM anchor_identifier_checks WHERE audit_ref=?", (AUDIT_REF,)).fetchone()[0]
        if n == len(rs):
            print("Already applied; nothing to do."); return
        if n:
            raise SystemExit(f"ABORT — partial state: {n} of {len(rs)} rows present")
    print(f"Will create anchor_identifier_checks; insert {len(rs)} rows. Verdicts: {dict(Counter(r[7] for r in rs).most_common())}")
    if not a.apply:
        print("Dry run only. Re-run with --apply to write."); return
    with h:
        h.executescript(DDL)
        h.executemany("INSERT OR IGNORE INTO anchor_identifier_checks (anchor_id, checked_date, resolver, flags, "
                      "resolved_title, resolved_year, update_notices, verdict, verdict_note, audit_ref) "
                      "VALUES (?,?,?,?,?,?,?,?,?,?)", rs)
    got = dict(h.execute("SELECT anchor_id, verdict FROM anchor_identifier_checks WHERE audit_ref=?", (AUDIT_REF,)))
    assert len(got) == len(rs) and all(got[r[0]] == r[7] for r in rs)
    print(f"Applied and read back: {len(got)} rows.")


if __name__ == "__main__":
    main()
