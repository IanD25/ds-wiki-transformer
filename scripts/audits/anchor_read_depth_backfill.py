"""
Anchor read-depth back-fill — rule pass (2026-12-18). Rules: docs/audits/ANCHOR_READ_DEPTH_RULES_2026_12_18.md.
Reads external_anchors.notes and writes proposals to data/reports/anchor_read_depth_2026_12/proposed.json.
Writes nothing to any database. Manual corrections go in manual_overrides.json (same folder), applied by the migration.
"""
import json
import re
import sqlite3
from collections import Counter
from pathlib import Path

HIST = Path("data/wiki_history.db")
OUT = Path("data/reports/anchor_read_depth_2026_12"); OUT.mkdir(parents=True, exist_ok=True)

NEG = re.compile(r"not read in full|full text not (?:read|available)|paywalled and unread|full text was not read|"
                 r"not available to this session", re.I)
PARTIAL = re.compile(r"passages|selected sections|§\s?\d|first two-thirds|~?\d{2}\s?%|introduction and model|"
                     r"results(?: and| only|\))|assumptions, conclusions|Table \d+ and|\bpp\. \d|"
                     r"sections? \d|equations missed|\(main text\)", re.I)
FULL = re.compile(r"full[- ]text(?: and supplementary materials)? (?:\([^)]*\) )?read|read in full|"
                  r"verified against the (?:\w+ )*full text|published full text read|full text of [^ ]+ (?:v\d )?read|"
                  r"full text[^.;]{0,40}\bread\b|read by [^.;]{0,40}\(full text|full[- ]text reading|"
                  r"sub-agent full text|sub-agent reading \([^)]*full text", re.I)
ABSTRACT = re.compile(r"abstract[- ]level|abstract only|abstract read|abstract and discussion|abstract-level|"
                      r"read abstract", re.I)
META = re.compile(r"crossref[- ]checked|crossref-verified|verified on crossref|doi verified|doi resolves|"
                  r"arxiv record resolved|checked on the arxiv api|verified on the arxiv", re.I)
SUB = re.compile(r"sub-?agent|research agent|\breader\)|map main session", re.I)
SIGNAL = re.compile("|".join(p.pattern for p in (NEG, PARTIAL, FULL, ABSTRACT, META)), re.I)


def classify(note):
    if not note:
        return "not_recorded", "unknown", ""
    segs = [s for s in re.split(r"\s*\|\|\s*", note) if s.strip()]
    seg = next((s for s in reversed(segs) if SIGNAL.search(s)), None)
    if seg is None:
        return "not_recorded", "unknown", ""
    full_m = FULL.search(seg)
    if NEG.search(seg) and not (full_m and full_m.start() > NEG.search(seg).end()):
        if ABSTRACT.search(seg):
            return "abstract", "session", seg
        return ("metadata" if META.search(seg) else "not_recorded"), "unknown", seg
    if full_m:
        depth = "partial_text" if PARTIAL.search(seg) else "full_text"
        reader = "subagent" if SUB.search(seg[max(0, full_m.start() - 60):full_m.end() + 60]) else "session"
        return depth, reader, seg
    if ABSTRACT.search(seg):
        return "abstract", "session", seg
    if META.search(seg):
        return "metadata", "unknown", seg
    return "not_recorded", "unknown", seg


def main():
    h = sqlite3.connect(HIST)
    rows = h.execute("SELECT id, entry_id, source, identifier, notes FROM external_anchors ORDER BY id").fetchall()
    out = []
    for aid, eid, src, ident, notes in rows:
        depth, reader, seg = classify(notes or "")
        out.append({"anchor_id": aid, "entry_id": eid, "source": src, "identifier": ident,
                    "read_depth": depth, "reader": reader, "evidence": seg[:400]})
    json.dump(out, open(OUT / "proposed.json", "w"), indent=1, ensure_ascii=False)
    print(len(out), Counter(r["read_depth"] for r in out).most_common(),
          Counter(r["reader"] for r in out if r["read_depth"] != "not_recorded").most_common())


if __name__ == "__main__":
    main()
