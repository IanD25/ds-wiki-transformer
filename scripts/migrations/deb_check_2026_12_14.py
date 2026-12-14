"""
DEB check follow-up: link BIO15 (DEB) to BIO26 (von Bertalanffy growth balance) and add the caveat that
DEB's own interspecific derivation bends the other way. 2026-12-14 (audit_ref gsw-deb-check-2026-12-14).
Mode A. Owner-approved 2026-12-14 ("Apply both"). Report: docs/prior_art_reviews/DEB_CHECK_2026_12_14.md

Writes (append-only; no text deleted):
  1. New link BIO15 —generalizes→ BIO26 (tier 1.5; Sousa, Domingos & Kooijman 2008 abstract, read directly).
  2. Link BIO26 → C1 (added by gsw-growth-balance-mvt-2026-12-14): one sentence appended.
  3. BIO26 / DS Cross-References: one dated paragraph appended (names BIO15, states the caveat).

No entries, anchors, calibration rows or labels. Dry run by default; --apply writes. Idempotent.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
AUDIT_REF = "gsw-deb-check-2026-12-14"

NEW_LINK = ("generalizes", "BIO15", "BIO26", "1.5",
            "DEB builds the surface-gain / volume-upkeep balance into a reserve-structure energy budget; "
            "von Bertalanffy growth is among the stylised facts it is shown to reproduce (Sousa, Domingos & "
            f"Kooijman 2008, Phil. Trans. R. Soc. B 363:2453, abstract). Added by {AUDIT_REF}.")

LINK_1065_APPEND = (f" [2026-12-14, {AUDIT_REF}] The convex sum is Ballesteros et al. 2018's phenomenological form; "
                    "DEB's own interspecific derivation (Maino et al. 2014, BIO15) gives the WBE-type form, which bends "
                    "the other way (concave).")

XREF_APPEND = (f"\n\n**Note (2026-12-14, {AUDIT_REF}).** BIO15 (Dynamic Energy Budget theory) is the developed theory "
               "that contains this balance: assimilation through surfaces, maintenance of structure, plus a reserve; "
               "von Bertalanffy growth is one of the patterns it reproduces. But DEB does not supply the convex sum "
               "above: its interspecific derivation (Maino et al. 2014) gives the WBE-type form, which is concave. "
               "The convex sum is Ballesteros et al. 2018's phenomenological fit. Which structure organisms have "
               "across species is the open residue of the G3 report.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    c = sqlite3.connect(DS_WIKI_DB)
    lt, s, t, tier, desc = NEW_LINK
    assert c.execute("SELECT 1 FROM link_type_definitions WHERE link_type=?", (lt,)).fetchone()
    need_link = not c.execute("SELECT 1 FROM links WHERE source_id=? AND target_id=? AND link_type=?",
                              (s, t, lt)).fetchone()
    row = c.execute("SELECT id, description FROM links WHERE source_id='BIO26' AND target_id='C1' "
                    "AND description LIKE '%gsw-growth-balance-mvt-2026-12-14%'").fetchall()
    assert len(row) == 1, row
    lid, ldesc = row[0]
    need_ldesc = AUDIT_REF not in ldesc
    xref = c.execute("SELECT content FROM sections WHERE entry_id='BIO26' AND section_name='DS Cross-References'"
                     ).fetchone()[0]
    need_xref = AUDIT_REF not in xref
    print(f"pending: new link {need_link}; link {lid} append {need_ldesc}; BIO26 cross-ref append {need_xref}")
    if not a.apply:
        print("Dry run — nothing written. Re-run with --apply.")
        return
    fn = lambda x: c.execute("SELECT filename FROM entries WHERE id=?", (x,)).fetchone()[0]
    with c:
        if need_link:
            c.execute("""INSERT INTO links (link_type, source_id, source_label, target_id, target_label, description,
                         link_order, confidence_tier) VALUES (?,?,?,?,?,?,?,?)""",
                      (lt, s, f"[{s}](entries/{fn(s)})", t, f"[{t}](entries/{fn(t)})", desc, 0, tier))
        if need_ldesc:
            cur = c.execute("UPDATE links SET description=? WHERE id=?", (ldesc + LINK_1065_APPEND, lid))
            assert cur.rowcount == 1
        if need_xref:
            cur = c.execute("UPDATE sections SET content=? WHERE entry_id='BIO26' AND section_name='DS Cross-References'",
                            (xref + XREF_APPEND,))
            assert cur.rowcount == 1
    assert c.execute("SELECT 1 FROM links WHERE source_id=? AND target_id=? AND link_type=?", (s, t, lt)).fetchone()
    assert c.execute("SELECT description FROM links WHERE id=?", (lid,)).fetchone()[0].startswith(ldesc.split(" [2026-12-14")[0])
    assert AUDIT_REF in c.execute("SELECT description FROM links WHERE id=?", (lid,)).fetchone()[0]
    new_x = c.execute("SELECT content FROM sections WHERE entry_id='BIO26' AND section_name='DS Cross-References'").fetchone()[0]
    assert new_x.startswith(xref.split("\n\n**Note (2026-12-14, gsw-deb")[0]) and AUDIT_REF in new_x
    print("Applied and read back OK.")


if __name__ == "__main__":
    main()
