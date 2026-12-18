# Anchor identifier and retraction check — rules (2026-12-18)

**Status:** rules written before any record was fetched. Mode A. Owner request: "Run the check" (2026-12-18), the third "borrow now" item of the side-chat report *Semantic knowledge bases for research wiki*.

## Why

Anchors cite papers by DOI or arXiv number. Wrong identifiers have been found by hand several times (HB09's Wall 2009 DOI resolved to the Kerr/CFT paper; P5's anchor held the wrong DOI). Retractions and expressions of concern would never be noticed at all. This check finds both, for every DOI and arXiv anchor at once.

## Scope

- **DOI anchors:** 368 rows (312 distinct DOIs), checked against Crossref.
- **arXiv anchors:** 66 rows (55 distinct numbers), checked against the arXiv API.
- ISBN, Wikipedia and the other sources are not checked here (no comparable public record of retractions).

## What is fetched (public, no personal data sent)

- Crossref `works/{doi}`: does the DOI resolve; its title, first authors, year and type.
- Crossref `works?filter=updates:{doi}`: every notice that updates the DOI, including Retraction Watch records, with type (retraction, expression of concern, correction, erratum, withdrawal and so on).
- arXiv API `id_list`: does the number resolve; its title, first authors, first-version year; whether the abstract or comment says *withdrawn*.

Requests are sent one at a time with a pause, under a generic client name.

## Flags

| Flag | Rule |
|---|---|
| `not_found` | The identifier does not resolve. |
| `title_mismatch` | Fewer than 60% of the resolved title's meaningful words (lower case, four letters or more) appear in the anchor's `title` field. Translations, reprints and anchors whose title field is a description are expected to trip this; every one is read by hand. |
| `year_mismatch` | The anchor title states a year and the resolved record's year differs by more than 2 (allows preprint vs journal year and online vs print). |
| `retracted` / `expression_of_concern` / `withdrawn` | A Crossref update notice of that type, or an arXiv withdrawal. |
| `correction_noted` | A correction or erratum notice. Informational, not a problem in itself. |
| `ok` | None of the above. |

## Review

- **Every flag except `ok` and `correction_noted` is read by hand** against the anchor's notes and the resolved record, and given a verdict: `false_alarm` (translation, reprint, descriptive title, preprint year), `wrong_identifier`, `retracted_source` or `needs_owner`.
- Retractions and expressions of concern go to the owner with the entries that cite the source. **No label, anchor or confidence is changed by this check.** Fixing a wrong identifier is a separate, owner-approved correction.

## Storage

A new table `anchor_identifier_checks` in `wiki_history.db` (not `ds_wiki.db`; `external_anchors` is not altered): one dated row per anchor checked, with resolver, flag, resolved title and year, update notices (JSON), review verdict and audit ref. Dated rows, so the check can be re-run later and compared.

## Results

*(in `docs/audits/ANCHOR_IDENTIFIER_CHECK_2026_12_18.md` after the run)*
