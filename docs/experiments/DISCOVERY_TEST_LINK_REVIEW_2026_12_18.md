# Discovery test — review of the 20 proposed missing links (2026-12-18)

Follows [the discovery test](DISCOVERY_TEST_RESULTS_2026_12_18.md). Owner request: "Review the 20 links". Mode A.

> **APPLIED 2026-12-18 (owner: "Add links and note")** — A1–A4 and N1, by `scripts/migrations/discovery_links_2026_12_18.py` (`gsw-discovery-links-2026-12-18`). Links 1,018 → 1,022, confidence tier left empty (all four cosines are below 0.82, the lowest tier). C1 (NE08 → BIO19) is still waiting on a reading of Ouldridge et al. 2017; the 14 skips stand.

## How each pair was judged

1. **Is the relation already implied?** If both entries already link to the same hub entry with fitting types (for example both to EWS1, or both to the ideal gas law GL1), a direct link adds clutter, not information.
2. **Is the stated relation right, and between these two objects?** Checked against the entries' own text and, for the three relations that rested on rater knowledge, against Crossref.
3. **Would the link invite a known error?** The wiki's drift tags (`landauer-scope-overreach`, `vocabulary-stacking-analogy`) are checked for each.

## Summary

| Decision | Pairs |
|---|---|
| **Add** (3 as proposed, 1 redirected to the right entry) | 4 |
| **Check first** | 1 |
| **Dated note instead of a link** | 1 |
| **Skip** (implied by a hub, or weak) | 14 |

## Add

| # | Proposed link | Description | Basis |
|---|---|---|---|
| A1 | **CR1 (Bragg's law) `implements` CHEM1 (Periodic law)** | Moseley (1913) measured characteristic X-ray wavelengths by Bragg diffraction (nλ = 2d sin θ), giving √ν ∝ (Z − σ) and fixing the order of the elements by atomic number, which CHEM1 states. | Standard history of physics; Moseley's paper not surfaced by Crossref search |
| A2 | **MATH4 (Gödel) `constrains` FL16 (first-order logic)** | No consistent, effectively axiomatised first-order theory that includes elementary arithmetic is complete, and none proves its own consistency (Gödel 1931). FL16's own completeness for validity (Gödel 1930) is not affected. | Textbook logic |
| A3 | **HB01 (Bekenstein bound) `derives from` IT04 (quantum relative entropy)** | Casini (2008, *CQG* 25:205021) derives a precise version of the bound, ΔS ≤ ΔK (entropy change bounded by the change in the modular Hamiltonian's expectation), from positivity of the relative entropy between the vacuum-reduced and excited states. This is a reformulation that resolves the species problem; it is not a derivation of S ≤ 2πER/ℏc as originally stated. | Crossref-checked; not read |
| A4 | **IT05 (Fisher information) `implements` NE09 (TUR)** — *redirected from IT04* | One derivation of the thermodynamic uncertainty relation applies the Cramér–Rao inequality to trajectory probabilities (Hasegawa & Van Vu 2019, *PRE* 99:062126); quantum versions use quantum Fisher information (Hasegawa 2020, *PRL* 125:050601). | Crossref-checked; not read |

**Why A4 is redirected.** The raters linked the TUR to *quantum relative entropy* (IT04). The derivations use *Fisher information*, a different object. Linking IT04 would be the `vocabulary-stacking-analogy` pattern the wiki has corrected before ("relative entropy" across different objects). IT05 is the right entry.

**Caution on A3.** HB01 and IT04 sit next to the Fisher–gravity chain, which is a conceptual analogy. This link is Casini's specific theorem about quantum relative entropy and should say so; it adds no support to the chain.

## Check first

| # | Proposed link | What needs checking |
|---|---|---|
| C1 | **NE08 (generalised Landauer) `generalizes` BIO19 (biochemical copying)** | Both bound work by kT times an information measure, and mutual information is a relative entropy, so BIO19's kT·I cost of *persistent* correlations looks like a case of NE08's non-equilibrium free-energy bound. Whether Ouldridge, Govern & ten Wolde (2017) derive it that way needs reading: BIO19's source was read only in part, by a sub-agent. |

## Dated note instead of a link

| # | Pair | Proposal |
|---|---|---|
| N1 | IT02 (von Neumann entropy) ~ QM2 (uncertainty principle) | The relation runs through *entropic uncertainty relations*, which the wiki has no entry for. A link between these two entries would be indirect. Proposed instead: a dated note on QM2 that the established information-theoretic form of the uncertainty principle is the entropic uncertainty relation (Maassen & Uffink 1988, *PRL* 60:1103; with quantum memory, Berta et al. 2010, *Nat. Phys.* 6:659, which uses conditional von Neumann entropy). Both Crossref-checked; not read. QM2 also carries a DS-framework reading of ħ, so the note would give the established version next to it. |

## Skip

| Pair | Reason |
|---|---|
| EWS2 ~ EWS4, EWS2 ~ EWS7, EWS2 ~ EWS3, EWS3 ~ EWS4, EWS4 ~ EWS7 | All five already join through EWS1 (critical slowing down), which each tests, constrains or generalises. |
| GL5 (Avogadro) ~ TD14 (van der Waals); DM4 (Dalton) ~ GL2 (Boyle) | Implied through GL1, the ideal gas law. |
| KC4 (Hess) ~ TD5; CM11 (energy conservation) ~ KC4 | Implied through TD2, the first law (KC4's own text says it follows from TD2). |
| KC5 (Gibbs–Helmholtz) ~ TD3 (second law) | Implied through TD5. |
| IT06 (stochastic thermodynamics) ~ TD3 | Five shared neighbours already carry the relation. |
| BR04 (Ruppeiner) ~ IT03 (KL) | Implied through IT05 (Fisher information), which both already link to. |
| B5 (Landauer) ~ BIO19 | Implied through NE07, and a direct `analogous to Landauer` link would invite the `landauer-scope-overreach` error: copying is not erasure (NE07). C1 is the right home for the relation. |
| GL1 (ideal gas) ~ KC7 (Henry) | Weak: Henry's law uses the ideal-gas chemical potential, but its content is the ideal-dilute solution assumption. |

## What this adds to the discovery test

Of the 20 "missing links", only 4 to 6 are worth adding once hub-implied relations are removed, and one of those needed redirecting to the right entry. The generator is a useful curation prompt, but its suggestions need this kind of review before any is applied.
