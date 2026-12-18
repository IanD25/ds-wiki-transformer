"""
X0 stale-support correction — 2026-12-18 (audit_ref gsw-stale-support-audit-2026-12-18). Mode A, owner-approved
("Yes, fix X0", 2026-12-18, for fixes 1a-1b proposed in docs/audits/STALE_SUPPORT_AUDIT_2026_12_18.md).

(1) Appends a dated CORRECTION banner to X0's Overview section listing the withdrawn support.
(2) Changes X0's wiki status established -> conjectured and its confidence tier to Tier 3 (owner-approved label change).
(3) Adds a calibration row for X0_FIM_Regimes (Speculative), so it is tracked in claim_status_latest.
The AlphaEntropy production details in X0 are NOT touched (fix 1c is still the owner's open decision).

Dry run by default; --apply writes. Idempotent; a partial state aborts. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS = Path("data/ds_wiki.db"); HIST = Path("data/wiki_history.db")
AUDIT_REF = "gsw-stale-support-audit-2026-12-18"; D = "2026-12-18"; EID = "X0_FIM_Regimes"
CHECK = "**Validated in**"
OLD_STATUS, NEW_STATUS = "established", "conjectured"
OLD_CONF, NEW_CONF = "Tier 1 (Phase 2 validated on Ising/Potts)", "Tier 3 ‡_p (Phase 2 validation retired; see 2026-12-18 correction)"
BANNER = (
    f"\n\n> **CORRECTION {D} (`{AUDIT_REF}`).** **Wiki status changed from `established` to `conjectured` "
    "(owner-approved).** X0 has no external anchors (internal construction, owner-aware), and the record behind "
    "'Validated in' above has since been withdrawn by the wiki's own tests. "
    "(1) The rank and η observables of the Ising/Potts validations were reduction-tested on 2026-10-18: CCA-2 Retired "
    "(gap-position d_eff ∈ {1, d, d+1} is forced by lattice symmetry plus the uncentred estimator); CCA-1c Retired "
    "(the first-order d_eff jump is the Potts order-parameter jump read through λ₁; Wu 1982); CCA-1b magnitude Retired "
    "(η is a function of the nearest-neighbour bond energy); CCA-1 and CCA-1b scaling Falsified. STAT3 (the CCA class) "
    "was downgraded to Speculative. "
    "(2) Its measurement foundation, P5 (FIM rank = D_eff), was downgraded to Speculative on 2026-10-19: torus rank = d "
    "is the Fisher rank of a d-dimensional location family, fixed by lattice symmetry, and random geometric graphs give "
    "d + 1. "
    "(3) Six conjectures listed as X0 instances are Falsified or Retired: P2 (Retired, folded into WBE 1997), P6, P7, P8, "
    "P11 and P12 (Falsified). "
    "Read 'classify any correlated system' and 'Validated in' as the original claim, not as current support. The "
    "financial-market figures are single-domain AlphaEntropy observations (see P18–P20). "
    "Pattern tag: contradicted-by-own-tests. Audit: `docs/audits/STALE_SUPPORT_AUDIT_2026_12_18.md`. "
    "*The text above is unchanged.*")
CAL = (EID, "entry", "Speculative", D, AUDIT_REF,
       "Wiki status established -> conjectured: validation retired, foundation (P5) downgraded, 6 listed instances "
       "Falsified/Retired [contradicted-by-own-tests]",
       "Stale-support audit 2026-12-18: X0 (no anchors; hub that 19 conjectures 'implement') said 'Validated in' Ising/"
       "Potts via rank and eta observables, which the 2026-10-18 reduction tests retired (CCA-2, CCA-1c, CCA-1b "
       "magnitude) or falsified (CCA-1, CCA-1b scaling); P5 downgraded 2026-10-19; P2 Retired and P6, P7, P8, P11, P12 "
       "Falsified. None of this appeared in X0's text. Owner approved the banner and the status change.")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    ds = sqlite3.connect(DS); hc = sqlite3.connect(HIST)
    sid, content = ds.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name='Overview'", (EID,)).fetchone()
    status, conf = ds.execute("SELECT status, confidence FROM entries WHERE id=?", (EID,)).fetchone()
    b_done = BANNER in content
    s_done = (status, conf) == (NEW_STATUS, NEW_CONF)
    c_done = hc.execute("SELECT 1 FROM confidence_calibration WHERE entity_id=? AND calibration_date=? AND audit_ref=?",
                        (EID, D, AUDIT_REF)).fetchone() is not None
    if len({b_done, s_done, c_done}) > 1:
        raise SystemExit(f"ABORT — partial state: banner={b_done} status={s_done} calibration={c_done}")
    if not b_done and (CHECK not in content or (status, conf) != (OLD_STATUS, OLD_CONF)):
        raise SystemExit(f"ABORT — unexpected starting state: status={status!r} conf={conf!r}")
    print(f"  banner: {'applied' if b_done else 'to add'} ({len(BANNER)} chars); status: {status!r} -> {NEW_STATUS!r}; "
          f"calibration row: {'present' if c_done else 'to add'}")
    if not a.apply:
        print("DRY RUN — nothing written. Re-run with --apply."); return
    if b_done:
        print("  nothing to do"); return
    try:
        if ds.execute("UPDATE sections SET content=? WHERE id=?", (content + BANNER, sid)).rowcount != 1:
            raise SystemExit("rowcount != 1 (section)")
        if ds.execute("UPDATE entries SET status=?, confidence=? WHERE id=?", (NEW_STATUS, NEW_CONF, EID)).rowcount != 1:
            raise SystemExit("rowcount != 1 (entry)")
        hc.execute("""INSERT INTO confidence_calibration (entity_id, entity_type, confidence, calibration_date, audit_ref,
                      short_status, rationale) VALUES (?,?,?,?,?,?,?)""", CAL)
        ds.commit(); hc.commit()
    except BaseException:
        ds.rollback(); hc.rollback(); raise
    c2 = ds.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0]
    s2 = ds.execute("SELECT status, confidence FROM entries WHERE id=?", (EID,)).fetchone()
    l2 = hc.execute("SELECT confidence, audit_ref FROM claim_status_latest WHERE entity_id=?", (EID,)).fetchone()
    if c2.count(BANNER) != 1 or s2 != (NEW_STATUS, NEW_CONF) or l2 != ("Speculative", AUDIT_REF):
        raise SystemExit(f"Post-write drift: {s2} {l2}")
    print("  verified: banner once; status conjectured; claim_status_latest X0 = Speculative")


if __name__ == "__main__":
    main()
