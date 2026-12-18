# Anchor identifier and retraction check — results (2026-12-18)

Rules: [ANCHOR_IDENTIFIER_CHECK_RULES_2026_12_18.md](ANCHOR_IDENTIFIER_CHECK_RULES_2026_12_18.md) (written before any record was fetched). Fetch: `scripts/audits/anchor_identifier_check.py`. Storage: table `anchor_identifier_checks` in `wiki_history.db`, by `scripts/migrations/anchor_identifier_check_2026_12_18.py` (`gsw-anchor-identifier-check-2026-12-18`). Raw records, flags and verdicts: `data/reports/anchor_identifier_check_2026_12/`. Mode A. **No identifier, label or confidence was changed.**

> **APPLIED 2026-12-18 (owner: "Apply the fixes").** All 12 corrections made by `scripts/migrations/anchor_identifier_fixes_2026_12_18.py` (`gsw-anchor-identifier-fixes-2026-12-18`); each anchor's notes keep the old value. Anchor 509 took the first option (DOI changed to the PRX paper named in its title and notes). Re-running the check afterwards: all 12 resolve to the intended paper; 3 residual flags are false alarms (358 short title; 362/833 original 1967 vs 2000 reprint), stored as re-check rows by `anchor_identifier_recheck_2026_12_18.py`. Files: `flags_run1_before_fixes.json`, `flags_run2_after_fixes.json`. Older anchor-proposal reports (`docs/prior_art_reviews/CLUSTER_*_2026_04_*.md`) still show the old values as historical record.

## Headline

- **No retractions, expressions of concern or withdrawals** among the 312 distinct DOIs and 55 arXiv numbers the wiki cites.
- **12 anchors have real errors** (out of 434 checked), touching 12 entries:
  - **7 wrong identifiers** (6 distinct sources): the DOI or arXiv number points at a different paper or does not resolve;
  - **5 wrong title fields:** the identifier is right but the anchor's title names another paper or an old title.
- **6 sources carry published corrections** (informational).
- The other 33 flags were false alarms, all read by hand: shortened, translated or descriptive title fields, and preprint vs journal years.

## Wrong identifiers (proposed fixes; owner decision)

| Anchor | Entry | Problem | Proposed identifier |
|---|---|---|---|
| 358 | GV4 (Hubble–Lemaître law) | arXiv:1310.4881 is a 2013 graphene paper, not Lemaître's translation | doi:10.1007/s10714-013-1548-3 (GRG 45:1635, 2013 republication) |
| 362 | GT06 | Sakharov reprint DOI has a one-digit typo and does not resolve | doi:10.1023/A:1001947813563 (GRG 32, 2000) |
| 833 | P22 | same Sakharov typo | doi:10.1023/A:1001947813563 |
| 633 | Q1 | 10.1214/17-PS101 does not resolve | doi:10.1214/19-PS331 (Kovchegov & Zaliapin, *Probability Surveys* 17, 2020; year 2020) |
| 860 | gloss: classical Fisher information | the DOI is Fisher 1925, not Rao 1945 | doi:10.1007/978-1-4612-0919-5_16 (1992 reprint; the 1945 original has no DOI) |
| 897 | gloss: regime-changing quantum corrections | arXiv:2104.12695 is a Petri-net paper | arXiv:2003.02860 / doi:10.1007/JHEP05(2021)145 (Iliesiu & Turiaci) |
| 509 | NE06 (England adaptation) | title and notes name Perunov, Marsland & England 2016, but the DOI is England 2015 (*Nat. Nanotechnol.*) | doi:10.1103/PhysRevX.6.021036, or keep England 2015 and retitle |

All proposed identifiers were checked against Crossref (and arXiv for 897).

## Wrong title fields (identifier right)

| Anchor | Entry | Fix |
|---|---|---|
| 657 | KC2 (microscopic reversibility) | Title and year name Tolman's 1924 *Phys. Rev.* paper; the DOI is the right paper for KC2, "The Principle of Microscopic Reversibility", *PNAS* 11:436 (1925) |
| 794 | STAT3 | The paper is "Spectral analysis of finite-time correlation matrices near equilibrium phase transitions" (Vinayak et al. 2014) |
| 845, 847 | P17, P23 | The paper is "DESI DR2 Results II: …Cosmological Constraints" (2025), not "DESI 2024 Year 3" |
| 1009 | BIO25 | Published title: "E. coli chemosensing accuracy is not limited by stochastic molecule arrivals" (*Nat. Phys.* 2026) |

None of these errors changes what the entries claim: every intended paper exists and was checked; only the pointer or its label was wrong.

## Published corrections (informational)

| Anchor | Entry | Source | Correction |
|---|---|---|---|
| 837 | GT04 | Bianconi 2025, *PRD* 111:066001 | two, 2025-07 and 2026-03 |
| 910 | H5 | Ballesteros et al. 2018, *Sci. Rep.* 8:1448 | 2018-08 |
| 941 | EWS3 | Ashwin et al. 2012, *Phil. Trans. A* | 2013-07 |
| 970 | NE09 | Horowitz & Gingrich 2020, *Nat. Phys.* | 2020-03 |
| 973 | NE09 | Pietzonka 2022, *PRL* 128:130606 | 2022-04 |
| 1044 | GT12 | Plávala 2026, *PRD* 113:085004 | 2026-09 (already noted as unread in CLAUDE.md) |

Whether any correction touches what the wiki cites the paper for is not known; none was read. Worth adding to the reading list, Bianconi and Plávala first, since GT04 and GT12 lean on them.

## Limits

- Only DOI and arXiv anchors are covered (434 of 1,121). The 435 ISBN and 235 Wikipedia anchors have no comparable public retraction record.
- Crossref's update notices depend on publishers and Retraction Watch; absence of a notice is not proof of soundness.
- The check is dated; re-running it later adds new rows for comparison.
