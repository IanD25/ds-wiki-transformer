"""
Move AlphaEntropy production details out of X0 — 2026-12-18 (audit_ref gsw-alphaentropy-private-2026-12-18).
Owner decision ("Move them out", 2026-12-18; fix 1c of docs/audits/STALE_SUPPORT_AUDIT_2026_12_18.md).

Replaces the 'PRODUCTION ARCHITECTURE (V28.4.1 ...)' block and its 'Architecture principle' paragraph in X0's Overview
with a dated note. A verbatim private copy is kept outside the repository (Primary Work Outputs, iCloud). No other
entry is changed; no labels change. Not a falsification: this is private operational data, not a claim.

Dry run by default; --apply writes. Idempotent. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS = Path("data/ds_wiki.db"); EID = "X0_FIM_Regimes"
AUDIT_REF = "gsw-alphaentropy-private-2026-12-18"
START, END = "PRODUCTION ARCHITECTURE (V28.4.1", "performance on stability-scored portfolios."
NOTE = (f"> **MOVED 2026-12-18 (`{AUDIT_REF}`).** Live trading-system production details (the V28.x architecture, its "
        "returns, drawdowns and hedging) were moved out of the public wiki at the owner's request; a verbatim copy is "
        "kept privately outside the repository. This is the only change to the text above the 2026-12-18 correction "
        "below.")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    ds = sqlite3.connect(DS)
    sid, c = ds.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name='Overview'", (EID,)).fetchone()
    if NOTE in c:
        if START in c:
            raise SystemExit("ABORT — partial state")
        print("  already applied"); return
    if c.count(START) != 1 or c.count(END) != 1:
        raise SystemExit("ABORT — block markers not found exactly once")
    i = c.index(START); j = c.index(END) + len(END)
    new = c[:i] + NOTE + c[j:]
    print(f"  removing {j - i} chars; adding note ({len(NOTE)} chars)")
    if not a.apply:
        print("DRY RUN — nothing written. Re-run with --apply."); return
    if ds.execute("UPDATE sections SET content=? WHERE id=?", (new, sid)).rowcount != 1:
        raise SystemExit("rowcount != 1")
    ds.commit()
    c2 = ds.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0]
    if START in c2 or c2.count(NOTE) != 1 or "CAGR" in c2 or "Calmar" in c2:
        raise SystemExit("Post-write drift")
    print("  verified: block gone, note present once, no CAGR/Calmar left in X0 Overview")


if __name__ == "__main__":
    main()
