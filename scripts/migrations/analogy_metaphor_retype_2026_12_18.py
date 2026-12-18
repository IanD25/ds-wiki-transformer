"""
Analogy-link audit fix — 2026-12-18 (audit_ref gsw-analogy-audit-2026-12-18). Mode A, owner-approved
("Retype them", 2026-12-18, for the MET links in docs/audits/ANALOGY_LINK_AUDIT_2026_12_18.md).

The 'analogous to' link type is defined as "Same mathematical structure, different domain". The audit
(two blind raters, kappa = 0.90, rubric written first) coded 51 of 115 established-entry analogy links as
MET: the two entries share a theme or idea, not an equation, proof, parent law or bound form.

(1) Adds a new link type 'loosely parallels' to link_type_definitions (a data row; no schema change).
(2) Retypes the 51 MET links 'analogous to' -> 'loosely parallels'. Each description is kept word for word,
    with a dated note appended giving the audit's one-line reason.
(3) Updates the one Key Connections prose row that mirrors a retyped link.

Nothing is deleted. The other 64 audited links (36 shared maths, 28 related) are not touched.
Dry run by default; --apply writes. Idempotent; a partial state aborts. Read-back verified.
"""
import argparse
import json
import re
import sqlite3
from pathlib import Path

DS = Path("data/ds_wiki.db")
CODES = Path("data/reports/analogy_audit_2026_12/final_codes.json")
AUDIT_REF = "gsw-analogy-audit-2026-12-18"; D = "2026-12-18"
OLD, NEW = "analogous to", "loosely parallels"
MEANING = ("Source and Target share a qualitative idea or theme (for example, both describe a limit), but not an "
           "equation, proof or construction, parent law, or bound form. Not evidence of shared mathematical "
           f"structure. Introduced {D} by the analogy-link audit ({AUDIT_REF}; "
           "docs/audits/ANALOGY_LINK_AUDIT_2026_12_18.md).")
PROSE_OLD, PROSE_NEW = f"**{OLD} →**", f"**{NEW} →**"


def note(reason):
    reason = reason.strip().rstrip(".")
    return (f" [Retyped {D} from '{OLD}' (`{AUDIT_REF}`, pattern tag: vocabulary-stacking-analogy): "
            f"shares an idea, not mathematical structure. Audit reason: {reason}.]")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    ds = sqlite3.connect(DS)
    met = [r for r in json.load(open(CODES)) if r["code"] == "MET"]
    plan = [(lid, r) for r in met for lid in r["link_ids"]]
    if len(plan) != 51:
        raise SystemExit(f"ABORT — expected 51 MET links, found {len(plan)}")

    defn = ds.execute("SELECT meaning FROM link_type_definitions WHERE link_type=?", (NEW,)).fetchone()
    states = []
    for lid, r in plan:
        row = ds.execute("SELECT link_type, source_id, target_id, description FROM links WHERE id=?", (lid,)).fetchone()
        if row is None:
            raise SystemExit(f"ABORT — link {lid} missing")
        lt, s, t, desc = row
        if {s, t} != {r["a"], r["b"]}:
            raise SystemExit(f"ABORT — link {lid} joins {s}-{t}, audit says {r['a']}-{r['b']}")
        done = lt == NEW and desc.endswith(note(r["reason"]))
        fresh = lt == OLD and note(r["reason"]) not in desc
        if not (done or fresh):
            raise SystemExit(f"ABORT — link {lid} in unexpected state: {lt!r}")
        states.append(done)
    if len(set(states + [defn is not None])) > 1:
        raise SystemExit(f"ABORT — partial state: definition={defn is not None}, links done={sum(states)}/51")
    if defn is not None:
        print("Already applied; nothing to do."); return

    # prose rows mirroring a retyped link
    prose = []
    for lid, r in plan:
        s, t = ds.execute("SELECT source_id, target_id FROM links WHERE id=?", (lid,)).fetchone()
        sec = ds.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name='Key Connections'",
                         (s,)).fetchone()
        if not sec:
            continue
        lines = sec[1].split("\n")
        idx = [i for i, ln in enumerate(lines) if PROSE_OLD in ln and re.search(r"\[" + re.escape(t) + r"\]\(", ln)]
        if len(idx) > 1:
            raise SystemExit(f"ABORT — ambiguous prose row for link {lid}")
        if idx:
            prose.append((sec[0], idx[0], s, t))

    print(f"Will add link type {NEW!r}; retype {len(plan)} links; update {len(prose)} prose row(s).")
    for lid, r in plan[:3]:
        print(f"  e.g. link {lid} {r['a']}~{r['b']}: +{note(r['reason'])[:110]}…")
    for sid, i, s, t in prose:
        print(f"  prose: section {sid} ({s} → {t}), line {i}")
    if not a.apply:
        print("Dry run only. Re-run with --apply to write."); return

    with ds:
        ds.execute("INSERT OR IGNORE INTO link_type_definitions (link_type, meaning) VALUES (?, ?)", (NEW, MEANING))
        for lid, r in plan:
            ds.execute("UPDATE links SET link_type=?, description=description || ? WHERE id=? AND link_type=?",
                       (NEW, note(r["reason"]), lid, OLD))
        for sid, i, s, t in prose:
            content = ds.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0]
            lines = content.split("\n"); lines[i] = lines[i].replace(PROSE_OLD, PROSE_NEW, 1)
            ds.execute("UPDATE sections SET content=? WHERE id=?", ("\n".join(lines), sid))

    # read-back
    assert ds.execute("SELECT meaning FROM link_type_definitions WHERE link_type=?", (NEW,)).fetchone()[0] == MEANING
    for lid, r in plan:
        lt, desc = ds.execute("SELECT link_type, description FROM links WHERE id=?", (lid,)).fetchone()
        assert lt == NEW and desc.endswith(note(r["reason"])), lid
    for sid, i, s, t in prose:
        assert PROSE_NEW in ds.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0].split("\n")[i]
    n_old = ds.execute("SELECT count(*) FROM links WHERE link_type=?", (OLD,)).fetchone()[0]
    n_new = ds.execute("SELECT count(*) FROM links WHERE link_type=?", (NEW,)).fetchone()[0]
    print(f"Applied and read back. '{OLD}': {n_old} links; '{NEW}': {n_new} links.")


if __name__ == "__main__":
    main()
