# Anchor read depth — back-fill rules (2026-12-18)

**Status:** rules written before the back-fill was run. Mode A. Owner request: "Anchor read-depth field" (2026-12-18), the first "borrow now" item of the side-chat report *Semantic knowledge bases for research wiki* (private; borrowed from the Evidence & Conclusion Ontology's "assertion method").

## Why

Every anchor says a source supports an entry, but not how much of the source anyone read. Many wiki corrections came from sources read only as abstracts (the reading list exists for this reason). The field makes that visible. It never changes a label or an anchor's confidence.

## Where it lives

A new table `anchor_read_depth` in `data/wiki_history.db` (not `ds_wiki.db`; `external_anchors` is not altered). One dated row per assessment, so later readings add rows rather than overwrite. A view `anchor_read_depth_latest` gives the newest row per anchor.

Columns: `anchor_id`, `read_depth`, `reader`, `basis`, `method` (`rule` or `manual`), `assessed_date`, `audit_ref`, `evidence` (the note fragment the value rests on).

## Values

| `read_depth` | Meaning |
|---|---|
| `full_text` | The main text was read (supplements may be unread). |
| `partial_text` | Named parts of the full text were read: sections, passages, tables, a stated fraction. |
| `abstract` | Only the abstract (or an abstract plus a quoted line) was read. |
| `metadata` | Only the record was checked: Crossref, arXiv API, DOI resolves, title and authors. Content not read. |
| `not_read` | The record says the text was not read (known only from secondary sources, a search or press summary). *Added during review; see Deviations.* |
| `not_recorded` | Nothing in the record says how, or whether, the source was read. |

`reader`: `session` (the working session itself), `subagent` (a research sub-agent or "reader"), or `unknown`. The wiki's charter treats sub-agent readings as less reliable (several notes say "equations missed"), so this is kept separate.

## Rules (applied to each anchor's `notes`)

1. **Latest statement wins.** Notes accumulate (`||`-separated, dated segments; phrases like "supersedes 'NOT READ'"). Use the last segment that says anything about reading.
2. **The deepest reading by anyone sets `read_depth`;** `reader` is whoever did it. Example: "Abstract read by this session; full text read by a sub-agent" → `full_text`, `subagent`.
3. **Negations first.** "Not read in full", "full text not read", "full text not available", "paywalled and unread" cap the value at `abstract` (if an abstract read is stated) or `metadata` (if only a record check is stated), else `not_recorded`.
4. **Partial.** A full-text reading limited to named parts ("passages", "§1–2", "results", "Table 1", "first two-thirds", "~80%", "introduction and model", "selected sections", "pp. 4135–4137" of a longer work) → `partial_text`. "Main text; SI not read" counts as `full_text`.
5. **Full.** "Full text read", "read in full", "verified against the full text", "published full text read" → `full_text`.
6. **Abstract.** "Abstract read", "abstract level", "abstract only" → `abstract`.
7. **Metadata.** "Crossref-checked", "DOI verified", "arXiv record resolved", "checked on the arXiv API", with no reading stated → `metadata`.
8. **Default.** Anything else → `not_recorded`. No inference from source type: an ISBN textbook or a Wikipedia page is not assumed read or unread.

## Checks

- Every anchor gets exactly one back-fill row (1,121 expected).
- **Every non-default row is reviewed by hand** against its note before applying; any rule output I change is stored with `method = 'manual'` and a reason in `evidence`.
- The rule outputs and the manual changes are counted in the results section below.
- A standing test checks that every anchor has a latest read-depth row, so new anchors must declare one.

## Results (applied 2026-12-18)

Migration `scripts/migrations/anchor_read_depth_2026_12_18.py`; rule pass `scripts/audits/anchor_read_depth_backfill.py`; outputs and the 96 hand corrections (each with a reason) in `data/reports/anchor_read_depth_2026_12/`. Test: `tests/test_anchor_read_depth.py`.

| `read_depth` | Anchors |
|---|---|
| `full_text` | 90 |
| `partial_text` | 37 |
| `abstract` | 76 |
| `metadata` | 14 |
| `not_read` | 7 |
| `not_recorded` | 897 |
| **Total** | **1,121** |

- **80% of anchors (897) carry no record of reading.** These are mostly the April 2026 cluster batches: 435 ISBN textbooks, 235 Wikipedia pages and 177 DOIs attached as canonical sources without a reading note. This is a gap in the record, not proof that nothing was read.
- **Of the 217 anchors with a recorded reading,** 159 were read by the working session, 38 by a research sub-agent, 20 by a reader not recorded.
- **By entry:** of the 329 entries with anchors, 52 have at least one source read in full, 11 at best a partial reading, 3 an abstract, 2 a record check, and **261 have no recorded reading of any source.**
- Labels, anchor confidence and every other table are unchanged.

## Deviations

1. **Rule pass refined by hand, not by editing the rules.** The first pass misread common phrasings ("Read by this session (abstract)" was classed as `metadata`; numbers in results such as "95%" or "~80% at 2 pN" were read as a fraction of the text read). Rather than iterate the patterns, every row the rule pass classified (211), plus the 35 unclassified rows whose notes mention reading, was reviewed against its note, and 96 were corrected by hand with a stated reason (`method = 'manual'`).
2. **A sixth value, `not_read`,** was added during review for notes that explicitly say the source was not read. Folding these into `not_recorded` would have hidden a recorded fact.
3. **Readings through a web-fetch summary** (anchors 1105, 1107) are recorded as `partial_text` by a sub-agent, with the summary noted in `evidence`.
