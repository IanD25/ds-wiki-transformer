# Analogy-link audit — rubric (2026-12-18)

**Mode A (curation).** Written **before** any pair was rated. Read-only until the owner approves fixes.

## Why

The wiki defines `analogous to` as "same mathematical structure, different domain". An exploratory read on 2026-12-18 ([coordinates results](../experiments/WIKI_COORDINATES_RESULTS_2026_12_18.md)) suggested that roughly half of these links are metaphors instead. This audit classifies every `analogous to` link between two established, non-internal entries.

## Scope

- **Pairs:** the 115 unique unordered pairs joined by `analogous to` where both ends have wiki status `established` and are not internal constructions (2026-12-18).
- **Material per pair:** the two titles, the link's own description, and each entry's `Mathematical Form` (or `Formula`) section.

## Categories (choose exactly one)

| Code | Name | Rule |
|---|---|---|
| **EQ** | Shared equation | After renaming variables, the governing equations have the same form, e.g. flux = −k∇φ; ∇·X = source; F ∝ 1/r²; the same differential equation. |
| **CON** | Shared construction | The same proof technique or formal construction is used, e.g. diagonalisation, a variational (extremum) principle stated as an integral, the same fixed-point or renormalisation argument. |
| **PAR** | Shared parent | Both are special cases or limits of one common law (Boyle and Avogadro from the ideal gas law; Raoult and Henry as the two limits of dilute solutions). Real shared mathematics, but usually the same domain. |
| **BND** | Shared bound or optimum form | The same explicit mathematical form of a bound or optimisation, e.g. an efficiency of the form 1 − a/b, or "marginal gain = marginal cost" written as a derivative condition. **Both** entries must state the form; "both are limits" is not enough. |
| **MET** | Metaphor | The shared element is a word or idea ("both limit", "both maintain integrity", "both are irreversible"), with no shared equation, construction, parent or explicit bound form. |
| **REL** | Related, not analogous | A real connection of another kind: one uses, derives from, implements or tests the other (e.g. SAT is the canonical NP-complete problem). Another link type would fit. |
| **UNC** | Unclear | The material is not enough to decide. |

## Decision rules

1. Judge from the equations first, then the link description. A description that *asserts* a shared form does not count unless the forms on the page bear it out.
2. If a pair qualifies for more than one category, take the first that applies in the order EQ, CON, PAR, BND, REL, MET.
3. A shared word alone ("entropy", "information", "equilibrium", "critical") never makes EQ. That is the `vocabulary-stacking-analogy` pattern.
4. Use general physics, maths and biology knowledge to read the equations. Do not look up other wiki entries.

## Procedure

- **Two independent raters,** blind to each other: two separate subagents, each given only this rubric and the pair file. The coordinator (Claude, main session) does not rate first.
- **Agreement:** Cohen's κ over the seven codes, plus κ for the binary split "shared mathematics" (EQ / CON / PAR / BND) against the rest (MET / REL / UNC).
- **Disagreements:** settled by the coordinator, reading the pair, with a one-line reason each. The settled code is final for this audit.

## What the result is used for

1. **A curation proposal to the owner.** For MET: retype or annotate, never delete (falsifications are preserved). For REL: retype to the fitting link type.
2. **An answer key** for a separately pre-registered re-test of the coordinate maps:
   - primary key: EQ + CON + PAR + BND;
   - secondary key: EQ only.
