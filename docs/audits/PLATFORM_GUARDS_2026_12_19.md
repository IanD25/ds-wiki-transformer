# Platform guards after the external review (2026-12-19)

**Trigger.** The owner had ChatGPT review the GitHub repo (static read, no execution). I checked its concrete claims against the code; nearly all held. This note records the four fixes the owner approved ("Do the fixes"). Mode A, software only: no wiki entries, links, labels or anchors changed.

## What the review found (confirmed in code)
1. **Similarity presented as confidence.** `add_link` and `config.py` called link tier 1 (cosine ≥ 0.90) "definitionally certain" and the tiers "objective". The 2026-12-18 analogy benchmark shows embedding similarity cannot tell shared maths from shared names (false-friend AUC 0.62).
2. **Unchecked link writes.** `add_link` did not check that its endpoints exist, accepted any description, allowed duplicates, and had no dry run.
3. **Stale MCP instructions.** The server's instructions said "199 entries, 1562 chunks, 16 conjectures, 10 gates", and its docstrings said queries use BGE-Small. The actual figures are 371 entries, 23 conjectures and 12 gates, and the model is bge-large.
4. **Model chosen by hardware, not recorded with the index.** A CPU-only machine would embed queries with bge-base (768-dim) against the bge-large (1024-dim) index.
5. **Destructive rebuild.** `embed_and_store` deleted the collection before building its replacement.

## What changed
- **Tiers** (`src/config.py`, `src/mcp_server.py`): reworded as embedding-similarity bands, "not scientific confidence" (`TIER_MEANING`). Thresholds and the `links.confidence_tier` column are unchanged (no schema change).
- **Link writes** (`src/mcp_server.py`): `add_link` and `add_links_batch` now:
  - **default to `dry_run=True`** and return the exact rows they would insert;
  - take link types from the `link_type_definitions` table, which adds the missing `disambiguates from`;
  - require endpoints that exist as an entry, gate or conjecture (an `(external)` node only with `allow_external=True`);
  - require a description of at least 20 characters stating the basis, and refuse self-links and duplicates.

  `add_links_batch` no longer resyncs when nothing is valid.
- **Instructions** (`src/mcp_server.py`): built at server start, with counts read live from `ds_wiki.db`, plus the rules: similarity is not evidence, tiers are not confidence, writes need the owner's approval.
- **Model/index guard** (new `src/index_guard.py`):
  - the index now records model, dimension, build time, snapshot id and a sha256 of `ds_wiki.db`;
  - every query path refuses a mismatch with a rebuild instruction: the MCP server, `anchor_query`, `cross_universe_query` and `result_validator`;
  - indexes built before today fall back to a dimension check;
  - new MCP tool `get_index_status` reports compatibility and whether the index is current, stale or unknown.
- **Staged rebuild** (`src/embedder.py`, `replace_collection`):
  - it refuses empty, ragged, non-finite, duplicate-id or wrong-dimension input;
  - it builds `ds_wiki__staging`, checks its count and a self-query, then swaps it in by renaming, with a rollback if the swap fails;
  - a failure before the swap leaves the last good index in place;
  - the history rows now use lookup tables instead of repeated list searches.

## Verification
- `tests/test_platform_guards.py`: 23 new tests. Full suite **617 passed** (was 594).
- Live checks:
  - the MCP server opens the real index (1,024-dim, compatible on this Mac);
  - a semantic search returns results;
  - the instructions show 371 entries, 1,024 links, 23 conjectures and 12 gates;
  - `get_index_status` reports freshness "unknown", because the current index predates the metadata.
- Full rebuild path, run twice on a throwaway copy (60 and then 40 real chunks):
  - the swap worked and only `ds_wiki` remained;
  - metadata was recorded, and the status read "current";
  - an empty rebuild was refused and the index kept its 40 vectors.

  The real index was not rebuilt.

## Not done (left for the owner)
- The real index gets its model and source metadata at the next normal `python3 -m src.sync`. Until then its freshness reads "unknown".
- `update_section` and `insert_triage_results` have not been changed. `insert_triage_results` already had a dry run; `update_section` has none.
- Snapshot ids keep their one-second resolution, since other code reads that format.
- The README, `pyproject.toml` (`pfd`) and `setup.sh` still describe the PFD product. Renaming touches the public repo and the editable install, so that is the owner's decision.
- History is still written after the index swap. If the history write fails, the index records a snapshot id that does not exist, which is detectable but not rolled back.
