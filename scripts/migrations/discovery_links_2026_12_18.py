"""
Discovery-test link review — 2026-12-18 (audit_ref gsw-discovery-links-2026-12-18). Mode A. Owner-approved
("Add links and note", 2026-12-18) for items A1-A4 and N1 of docs/experiments/DISCOVERY_TEST_LINK_REVIEW_2026_12_18.md.

Writes (append-only; no text deleted):
  1. Four new links (A1-A4). confidence_tier is NULL: every pair's centroid cosine is below 0.82, the lowest
     cosine tier, so the tier convention gives none; the links rest on the cited sources, not on similarity.
  2. QM2 / What It Claims: one dated note on entropic uncertainty relations (N1).
No entries, anchors, calibration rows or labels. Dry run by default; --apply writes. Idempotent. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS = Path("data/ds_wiki.db")
AUDIT_REF = "gsw-discovery-links-2026-12-18"
SUFFIX = f" Found by the 2026-12-18 discovery test; added by {AUDIT_REF}."

LINKS = [
    ("implements", "CR1", "CHEM1",
     "Moseley (1913) measured characteristic X-ray wavelengths by Bragg diffraction (nλ = 2d sin θ), giving "
     "√ν ∝ (Z − σ) and fixing the order of the elements by atomic number."),
    ("constrains", "MATH4", "FL16",
     "No consistent, effectively axiomatised first-order theory that includes elementary arithmetic is complete, "
     "and none proves its own consistency (Gödel 1931). First-order logic's completeness for validity (Gödel "
     "1930) is not affected."),
    ("derives from", "HB01", "IT04",
     "Casini (2008, Class. Quantum Grav. 25:205021) derives a precise version of the bound, ΔS ≤ ΔK (the entropy "
     "change bounded by the change in the modular Hamiltonian's expectation), from positivity of the relative "
     "entropy between the excited and vacuum-reduced states. This reformulation resolves the species problem; it "
     "is not a derivation of S ≤ 2πER/ℏc as originally stated, and it adds no support to the Fisher–gravity chain. "
     "Crossref-checked; not read."),
    ("implements", "IT05", "NE09",
     "One derivation of the thermodynamic uncertainty relation applies the Cramér–Rao inequality to trajectory "
     "probabilities (Hasegawa & Van Vu 2019, Phys. Rev. E 99:062126); quantum versions use quantum Fisher "
     "information (Hasegawa 2020, Phys. Rev. Lett. 125:050601). The object is Fisher information, not relative "
     "entropy. Crossref-checked; not read."),
]
NOTE_ENTRY, NOTE_SECTION = "QM2", "What It Claims"
NOTE = (f"\n\n> **NOTE 2026-12-18 (`{AUDIT_REF}`).** The established information-theoretic form of the uncertainty "
        "principle is the entropic uncertainty relation: for two observables, the sum of the Shannon entropies of "
        "their measurement outcomes is bounded below by −2 log c, where c is the largest overlap between their "
        "eigenbases (Maassen & Uffink 1988, Phys. Rev. Lett. 60:1103). With a quantum memory the bound is stated in "
        "conditional von Neumann entropies and can be lowered by entanglement (Berta et al. 2010, Nat. Phys. 6:659). "
        "These are the standard results; the DS-framework reading of ℏ above is an internal construction, not part "
        "of them. Both papers Crossref-checked, not read. *The text above is unchanged.*")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    c = sqlite3.connect(DS)
    fn = dict(c.execute("SELECT id, filename FROM entries"))
    todo = []
    for lt, s, t, d in LINKS:
        assert c.execute("SELECT 1 FROM link_type_definitions WHERE link_type=?", (lt,)).fetchone(), lt
        assert s in fn and t in fn, (s, t)
        exists = c.execute("SELECT 1 FROM links WHERE source_id=? AND target_id=? AND link_type=?", (s, t, lt)).fetchone()
        if not exists:
            todo.append((lt, s, t, d + SUFFIX))
    content = c.execute("SELECT content FROM sections WHERE entry_id=? AND section_name=?",
                        (NOTE_ENTRY, NOTE_SECTION)).fetchone()[0]
    need_note = AUDIT_REF not in content
    if 0 < len(todo) < len(LINKS) or (len(todo) == 0) == need_note:
        raise SystemExit(f"ABORT — partial state: links to add {len(todo)}/{len(LINKS)}, note pending {need_note}")
    if not todo:
        print("Already applied; nothing to do."); return
    for lt, s, t, d in todo:
        print(f"  + {s} —{lt}→ {t}")
    print("  + QM2 What It Claims: dated note")
    if not a.apply:
        print("Dry run only. Re-run with --apply to write."); return
    n0 = c.execute("SELECT count(*) FROM links").fetchone()[0]
    with c:
        for i, (lt, s, t, d) in enumerate(todo):
            c.execute("INSERT INTO links (link_type, source_id, source_label, target_id, target_label, description, "
                      "link_order, confidence_tier) VALUES (?,?,?,?,?,?,?,NULL)",
                      (lt, s, f"[{s}](entries/{fn[s]})", t, f"[{t}](entries/{fn[t]})", d, i))
        cur = c.execute("UPDATE sections SET content=? WHERE entry_id=? AND section_name=?",
                        (content + NOTE, NOTE_ENTRY, NOTE_SECTION))
        assert cur.rowcount == 1
    for lt, s, t, d in todo:
        got = c.execute("SELECT description FROM links WHERE source_id=? AND target_id=? AND link_type=?", (s, t, lt)).fetchone()
        assert got and got[0] == d
    new = c.execute("SELECT content FROM sections WHERE entry_id=? AND section_name=?", (NOTE_ENTRY, NOTE_SECTION)).fetchone()[0]
    assert new == content + NOTE
    print(f"Applied and read back. Links {n0} -> {c.execute('SELECT count(*) FROM links').fetchone()[0]}.")


if __name__ == "__main__":
    main()
