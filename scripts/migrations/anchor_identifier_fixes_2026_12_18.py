"""
Anchor identifier and title fixes — 2026-12-18 (audit_ref gsw-anchor-identifier-fixes-2026-12-18). Mode A, owner-approved
("Apply the fixes", 2026-12-18) for the 12 anchors listed in docs/audits/ANCHOR_IDENTIFIER_CHECK_2026_12_18.md.

For each anchor: checks the current (source, identifier, title) match what the check found, then sets the corrected
values and appends a dated note giving the old values (nothing is lost). Anchor 509 takes the first proposed option:
the DOI is changed to match the title and notes (Perunov, Marsland & England 2016, PRX). No labels, confidence,
relationships or entries change. Dry run by default; --apply writes. Idempotent; a partial state aborts.
"""
import argparse
import sqlite3
from pathlib import Path

HIST = Path("data/wiki_history.db")
AUDIT_REF = "gsw-anchor-identifier-fixes-2026-12-18"; D = "2026-12-18"
# anchor_id: (old_source, old_identifier, old_title, new_source, new_identifier, new_title or None, reason)
FIXES = {
    358: ("arxiv", "1310.4881", "Lemaitre 1927 (English translation, 2013)",
          "doi", "10.1007/s10714-013-1548-3", "Lemaitre 1927 (English translation, 2013; Gen. Rel. Grav. 45:1635)",
          "arXiv:1310.4881 is an unrelated 2013 graphene paper; the 2013 English republication is GRG 45:1635"),
    362: ("doi", "10.1023/A:1001947813463", None, "doi", "10.1023/A:1001947813563", None,
          "one-digit typo; the old DOI does not resolve"),
    833: ("doi", "10.1023/A:1001947813463", None, "doi", "10.1023/A:1001947813563", None,
          "one-digit typo; the old DOI does not resolve"),
    633: ("doi", "10.1214/17-PS101", "Kovchegov-Zaliapin 2019 Random self-similar trees (Probability Surveys)",
          "doi", "10.1214/19-PS331", "Kovchegov-Zaliapin 2020 Random self-similar trees: A mathematical theory of Horton laws (Probability Surveys 17)",
          "the old DOI does not resolve; published 2020"),
    860: ("doi", "10.1017/S0305004100009580", None, "doi", "10.1007/978-1-4612-0919-5_16",
          "Rao 1945 - Information and accuracy attainable in the estimation of statistical parameters (Bull. Calcutta Math. Soc. 37:81; 1992 reprint, Breakthroughs in Statistics)",
          "the old DOI is Fisher 1925, 'Theory of Statistical Estimation'; Rao 1945 has no DOI, so the 1992 reprint is used"),
    897: ("arxiv", "2104.12695", None, "arxiv", "2003.02860",
          "Iliesiu, Turiaci 2021 - The statistical mechanics of near-extremal black holes (representative; JHEP 05 (2021) 145, doi:10.1007/JHEP05(2021)145)",
          "arXiv:2104.12695 is an unrelated Petri-net paper"),
    509: ("doi", "10.1038/nnano.2015.250", None, "doi", "10.1103/PhysRevX.6.021036", None,
          "the old DOI is England 2015 (Nat. Nanotechnol. 10:919), not the Perunov, Marsland & England 2016 paper named in the title and notes"),
    657: ("doi", "10.1073/pnas.11.7.436", "Tolman 1924 Duration of molecules in upper quantum states",
          "doi", "10.1073/pnas.11.7.436", "Tolman 1925 - The Principle of Microscopic Reversibility (PNAS 11:436)",
          "title field named Tolman's 1924 Phys. Rev. paper; the DOI is the 1925 PNAS paper, the right source for KC2"),
    794: ("arxiv", "1403.7218", "Vinayak-Prosen-Buca-Seligman 2014 Spectral statistics of corrected Wishart-like ensembles",
          "arxiv", "1403.7218", "Vinayak-Prosen-Buca-Seligman 2014 Spectral analysis of finite-time correlation matrices near equilibrium phase transitions (EPL 108:20006)",
          "title field named a different paper"),
    845: ("arxiv", "2503.14738", "DESI Collaboration 2025 - DESI 2024 Year 3 Cosmological Constraints",
          "arxiv", "2503.14738", "DESI Collaboration 2025 - DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints (PRD 112:083515)",
          "title field was not the paper's title"),
    847: ("arxiv", "2503.14738", "DESI Collaboration 2025 - DESI 2024 Year 3 Cosmological Constraints",
          "arxiv", "2503.14738", "DESI Collaboration 2025 - DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints (PRD 112:083515)",
          "title field was not the paper's title"),
    1009: ("doi", "10.1038/s41567-025-03111-4",
           "Mattingly, Kamino, Ong, Kottou, Emonet & Machta 2026 - Chemotaxing E. coli do not count single molecules (Nat. Phys.; arXiv:2407.07264)",
           "doi", "10.1038/s41567-025-03111-4",
           "Mattingly, Kamino, Ong, Kottou, Emonet & Machta 2026 - E. coli chemosensing accuracy is not limited by stochastic molecule arrivals (Nat. Phys.; arXiv:2407.07264)",
           "title field held a different (likely preprint) title; published title from Crossref"),
}


def note(old_src, old_id, old_title, reason):
    t = f"; old title '{old_title}'" if old_title else ""
    return (f" || [{D}, {AUDIT_REF}] Corrected: {reason}. Old value {old_src}:{old_id}{t}. "
            "Found by gsw-anchor-identifier-check-2026-12-18; new value checked on Crossref/arXiv.")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    h = sqlite3.connect(HIST)
    todo, done = [], 0
    for aid, (os_, oi, ot, ns, ni, nt, why) in FIXES.items():
        src, ident, title, notes, eid, rel = h.execute(
            "SELECT source, identifier, title, notes, entry_id, relationship FROM external_anchors WHERE id=?", (aid,)).fetchone()
        nt_eff = nt if nt is not None else title
        if AUDIT_REF in (notes or ""):
            assert (src, ident, title) == (ns, ni, nt_eff), aid; done += 1; continue
        if (src, ident) != (os_, oi) or (ot is not None and title != ot):
            raise SystemExit(f"ABORT — anchor {aid} not in the expected state: {src}:{ident} / {title!r}")
        clash = h.execute("SELECT id FROM external_anchors WHERE entry_id=? AND source=? AND identifier=? AND relationship=? AND id<>?",
                          (eid, ns, ni, rel, aid)).fetchone()
        if clash:
            raise SystemExit(f"ABORT — anchor {aid}: corrected value already exists as anchor {clash[0]}")
        todo.append((aid, ns, ni, nt_eff, (notes or "") + note(os_, oi, ot if nt else None, why)))
    if done and todo:
        raise SystemExit(f"ABORT — partial state: {done} done, {len(todo)} pending")
    if not todo:
        print("Already applied; nothing to do."); return
    for aid, ns, ni, nt, _ in todo:
        print(f"  {aid}: -> {ns}:{ni} | {nt[:90]}")
    if not a.apply:
        print("Dry run only. Re-run with --apply to write."); return
    with h:
        for aid, ns, ni, nt, nn in todo:
            cur = h.execute("UPDATE external_anchors SET source=?, identifier=?, title=?, notes=? WHERE id=?",
                            (ns, ni, nt, nn, aid))
            assert cur.rowcount == 1
    for aid, ns, ni, nt, nn in todo:
        assert h.execute("SELECT source, identifier, title, notes FROM external_anchors WHERE id=?", (aid,)).fetchone() == (ns, ni, nt, nn)
    print(f"Applied and read back: {len(todo)} anchors.")


if __name__ == "__main__":
    main()
