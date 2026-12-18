"""
Anchor read depth — 2026-12-18 (audit_ref gsw-anchor-read-depth-2026-12-18). Mode A, owner request
("Anchor read-depth field", 2026-12-18). Rules: docs/audits/ANCHOR_READ_DEPTH_RULES_2026_12_18.md.

Creates, in data/wiki_history.db (ds_wiki.db and external_anchors are not altered):
  - table anchor_read_depth: one dated row per assessment of how much of an anchor's source was read;
  - view anchor_read_depth_latest: the newest row per anchor.
Back-fills one row per anchor from the rule pass (data/reports/anchor_read_depth_2026_12/proposed.json)
with the hand corrections in manual_overrides.json applied (method = 'manual').
Never changes a label, an anchor's confidence, or any other table.

Dry run by default; --apply writes. Idempotent; a partial state aborts. Read-back verified.
"""
import argparse
import json
import sqlite3
from collections import Counter
from pathlib import Path

HIST = Path("data/wiki_history.db")
REP = Path("data/reports/anchor_read_depth_2026_12")
AUDIT_REF = "gsw-anchor-read-depth-2026-12-18"; D = "2026-12-18"
DEPTHS = ("full_text", "partial_text", "abstract", "metadata", "not_read", "not_recorded")
READERS = ("session", "subagent", "owner", "unknown")

DDL = f"""
CREATE TABLE IF NOT EXISTS anchor_read_depth (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    anchor_id     INTEGER NOT NULL REFERENCES external_anchors(id),
    read_depth    TEXT NOT NULL CHECK(read_depth IN {DEPTHS}),
    reader        TEXT NOT NULL CHECK(reader IN {READERS}),
    method        TEXT NOT NULL CHECK(method IN ('rule', 'manual', 'reading')),
    assessed_date DATE NOT NULL,
    audit_ref     TEXT NOT NULL,
    evidence      TEXT,
    UNIQUE(anchor_id, assessed_date, audit_ref)
);
CREATE INDEX IF NOT EXISTS idx_read_depth_anchor ON anchor_read_depth(anchor_id);
CREATE VIEW IF NOT EXISTS anchor_read_depth_latest AS
SELECT r.* FROM anchor_read_depth r
WHERE r.id = (SELECT r2.id FROM anchor_read_depth r2 WHERE r2.anchor_id = r.anchor_id
              ORDER BY r2.assessed_date DESC, r2.id DESC LIMIT 1);
"""


def build_rows(h):
    proposed = json.load(open(REP / "proposed.json"))
    over = json.load(open(REP / "manual_overrides.json"))
    ids = {i for (i,) in h.execute("SELECT id FROM external_anchors")}
    if {r["anchor_id"] for r in proposed} != ids:
        raise SystemExit("ABORT — proposals do not cover exactly the current anchors; re-run the rule pass")
    rows = []
    for r in proposed:
        o = over.get(str(r["anchor_id"]))
        if o:
            ev = f"[manual: {o['why']}] {r['evidence']}".strip()
            rows.append((r["anchor_id"], o["read_depth"], o["reader"], "manual", D, AUDIT_REF, ev[:600]))
        else:
            rows.append((r["anchor_id"], r["read_depth"], r["reader"], "rule", D, AUDIT_REF, r["evidence"][:600] or None))
    return rows


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    h = sqlite3.connect(HIST)
    exists = h.execute("SELECT 1 FROM sqlite_master WHERE name='anchor_read_depth'").fetchone() is not None
    rows = build_rows(h)
    if exists:
        n = h.execute("SELECT count(*) FROM anchor_read_depth WHERE audit_ref=?", (AUDIT_REF,)).fetchone()[0]
        if n == len(rows):
            print("Already applied; nothing to do."); return
        if n:
            raise SystemExit(f"ABORT — partial state: {n} of {len(rows)} back-fill rows present")
    c = Counter(r[1] for r in rows)
    print(f"Will create anchor_read_depth + view; back-fill {len(rows)} rows "
          f"({sum(r[3] == 'manual' for r in rows)} manual).")
    print("  read_depth:", dict(c.most_common()))
    print("  reader (read rows):", dict(Counter(r[2] for r in rows if r[1] not in ('not_recorded', 'not_read')).most_common()))
    if not a.apply:
        print("Dry run only. Re-run with --apply to write."); return
    with h:
        h.executescript(DDL)
        h.executemany("INSERT OR IGNORE INTO anchor_read_depth (anchor_id, read_depth, reader, method, assessed_date, "
                      "audit_ref, evidence) VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
    # read-back
    got = {aid: (d, rd) for aid, d, rd in h.execute("SELECT anchor_id, read_depth, reader FROM anchor_read_depth_latest")}
    assert len(got) == len(rows)
    for r in rows:
        assert got[r[0]] == (r[1], r[2]), r[0]
    missing = h.execute("SELECT count(*) FROM external_anchors e LEFT JOIN anchor_read_depth_latest l "
                        "ON l.anchor_id = e.id WHERE l.id IS NULL").fetchone()[0]
    assert missing == 0
    print(f"Applied and read back: {len(got)} anchors, none missing.")


if __name__ == "__main__":
    main()
