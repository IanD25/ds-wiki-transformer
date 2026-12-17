"""
OBS gates follow-up — 2026-12-16 (audit_ref gsw-obs-gates-2026-12-16). Mode A, owner-approved
("Add the NE10 note", 2026-12-16, for the change proposed in docs/prior_art_reviews/OBS_COHERENCE_COST_GATES_2026_12_16.md §4).

Appends one dated note to the end of NE10's "What It Claims" section (the Oberreiter–Seifert–Barato conjecture is
disproved in its spectral form), and adds 4 `cites` anchors. Shiraishi was read in full (arXiv HTML); Gu, Kolchinsky
and Santolin–Falasco at abstract level. DOIs checked on Crossref 2026-12-16; Shiraishi checked on the arXiv API.
No labels change; no new entries.

Dry run by default; --apply writes. Idempotent: the note and anchors are checked for presence first; a
partial state aborts. Read-back verified.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-obs-gates-2026-12-16"
D = "2026-12-16"
HEAD = f"\n\n> **ADDED {D} (`{AUDIT_REF}`).** "
TAIL = " *The text above is unchanged.*"

NOTES = {
    "NE10": dict(check="No study compares a clock's measured dissipation with its measured coherence against a bound.", text=HEAD + (
        "**The Oberreiter–Seifert–Barato conjecture is disproved in its spectral form** (gate report "
        "`docs/prior_art_reviews/OBS_COHERENCE_COST_GATES_2026_12_16.md`). Shiraishi 2026 (arXiv:2609.34352, preprint, "
        "read in full) constructs an analytically provable counterexample for Markov jump processes: a rare, strongly "
        "driven oscillating layer (stationary weight O(epsilon^2)) beside near-equilibrium layers gives a finite coherent "
        "number from the second-largest eigenvalue while the stationary entropy production vanishes (O(epsilon)). It also "
        "rules out any bound of entropy production by the real and imaginary parts of that eigenvalue alone. The eigenvalue "
        "can describe a mode that carries almost no probability, so it need not measure how coherently the system "
        "actually oscillates. A separate 12-state numerical counterexample is on Zenodo (Jason 2026, not peer-reviewed). "
        "What survives: Gu 2026 (Phys. Rev. E 113:064130) proves a weaker bound, entropy per period >= 4 pi^2 eta N, "
        "with a mode-uniformity factor eta in (0, 1] (eta = 1 for translation-invariant rings); the current-based "
        "dissipation-coherence bound of Santolin & Falasco 2025 (Phys. Rev. Lett. 135:057101), built from an observable's "
        "correlation time and phase velocity, is proven in the weak-noise / Gaussian regime (Kolchinsky 2026, Phys. Rev. E "
        "114:L012104) and is open in general. Neither bears on P15 / Q5: these concern steady-state entropy production in "
        "a Markov network, not erasure, and N is not Zhang 2020's order parameter r." + TAIL)),
}

V = "Verified on Crossref 2026-12-16."

ANCHORS = [
    dict(entry_id="NE10", source="arxiv", identifier="arXiv:2609.34352", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Shiraishi 2026 - Second largest eigenvalue does not bound stationary entropy production (arXiv:2609.34352, preprint)",
         notes="Analytic counterexample to the spectral OBS dissipation-coherence conjecture: rare driven oscillating layer, vanishing entropy production. Read in full (arXiv HTML) 2026-12-16. Preprint; checked on the arXiv API."),
    dict(entry_id="NE10", source="doi", identifier="10.1103/zxw1-zdb7", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Gu 2026 - Dissipation-coherence tradeoff for stochastic oscillations (Phys. Rev. E 113:064130; arXiv:2606.05498)",
         notes="Rigorous weaker bound with mode-uniformity factor eta; reduces to OBS for translation-invariant rings; warns eigenvalue-only bounds can fail for localized modes. Abstract read 2026-12-16 (full text read for the scoping report). " + V),
    dict(entry_id="NE10", source="doi", identifier="10.1103/yj2t-frgz", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Kolchinsky 2026 - Elementary derivation of the dissipation-coherence bound for stochastic oscillators (Phys. Rev. E 114:L012104; arXiv:2510.14101)",
         notes="Current-based bound from a higher-order TUR plus a phase-current condition; elementary proof in the weak-noise Gaussian regime; contrasts current-based and spectral forms. Abstract read 2026-12-16. " + V),
    dict(entry_id="NE10", source="doi", identifier="10.1103/vfdp-sdfm", tier=1, stability="active-literature",
         relationship="cites", confidence="medium",
         title="Santolin & Falasco 2025 - Dissipation bounds the coherence of stochastic limit cycles (Phys. Rev. Lett. 135:057101; arXiv:2501.18469)",
         notes="Current-based dissipation-coherence bound (correlation time and mean phase velocity), overdamped Langevin limit cycles. Abstract level 2026-12-16. " + V),
]

def anchor_present(hc, x):
    return hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND source=? AND identifier=? AND relationship=?",
                      (x["entry_id"], x["source"], x["identifier"], x["relationship"])).fetchone() is not None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    conn = sqlite3.connect(DS_WIKI_DB); hc = sqlite3.connect(WIKI_HISTORY_DB)
    plan = {}
    for eid, n in NOTES.items():
        row = conn.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name='What It Claims'",
                           (eid,)).fetchone()
        if row is None:
            raise SystemExit(f"ABORT — {eid} What It Claims not found")
        sid, content = row
        done = n["text"] in content
        if not done and AUDIT_REF in content:
            raise SystemExit(f"ABORT — partial state in {eid}")
        if not done and n["check"] not in content:
            raise SystemExit(f"ABORT — {eid} check string missing: {n['check']!r}")
        plan[eid] = (sid, content, done)
        print(f"  {eid}: note {'already applied' if done else 'to add'} ({len(n['text'])} chars)")
    todo = [x for x in ANCHORS if not anchor_present(hc, x)]
    print(f"  anchors: {len(ANCHORS) - len(todo)} present, {len(todo)} to add")
    if not a.apply:
        print("DRY RUN — nothing written. Re-run with --apply."); return
    try:
        for eid, (sid, content, done) in plan.items():
            if not done:
                n = conn.execute("UPDATE sections SET content=? WHERE id=?", (content + NOTES[eid]["text"], sid)).rowcount
                if n != 1: raise SystemExit(f"rowcount {n} for {eid}")
        for x in todo:
            hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                          source_stability_class, relationship, canonical_role, verified_date, verified_by_session,
                          confidence, notes) VALUES (?,?,?,NULL,?,?,?,?,NULL,?,?,?,?)""",
                       (x["entry_id"], x["source"], x["identifier"], x["title"], x["tier"], x["stability"],
                        x["relationship"], D, AUDIT_REF, x["confidence"], x["notes"]))
        conn.commit(); hc.commit()
    except BaseException:
        conn.rollback(); hc.rollback(); raise
    for eid, (sid, _, _) in plan.items():
        got = conn.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0]
        if got.count(NOTES[eid]["text"]) != 1:
            raise SystemExit(f"Post-write drift in {eid}")
    for x in ANCHORS:
        c = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                       (x["entry_id"], x["identifier"], x["relationship"])).fetchone()[0]
        if c != 1:
            raise SystemExit(f"Post-write drift: anchor {x['entry_id']} {x['identifier']} x{c}")
    print(f"  verified: {len(NOTES)} notes present once each; {len(ANCHORS)} anchors present once each")


if __name__ == "__main__":
    main()
