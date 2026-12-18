# Discovery test of the hypothesis generator — results (2026-12-18)

Pre-registration: [DISCOVERY_TEST_PREREG_2026_12_18.md](DISCOVERY_TEST_PREREG_2026_12_18.md) (sha256 `d8b6d772…dc04`, unchanged at scoring, checked by the script). Code: `scripts/benchmarks/discovery_test.py`. Outputs: `data/reports/discovery_test_2026_12/` (pair file, both raters, settled codes, the group key, results). Mode A: measures a tool on established entries only; no wiki data or labels change.

## Headline

- **The generator finds no new science.** Of its 40 best unlinked cross-field pairs, 4 share real mathematics, and both raters called all 4 textbook-standard. Nothing reached the prior-art check.
- **It fails the pre-set "finds shared mathematics" rule:** 4 of 40 (10%) against a bar of 8, with p = 0.058 against the random controls (0 of 40).
- **It passes the "finds missing links" rule clearly:** 20 of 40 top pairs (50%) are real connections the wiki has not recorded (4 shared maths + 16 other relations), against 0 of 40 random pairs (p = 4 × 10⁻⁸).
- **12 of the 40 are false hits** of the kinds the benchmark predicted: 11 metaphors and 1 false friend (Faraday's law of electrolysis vs Faraday's law of induction).

Plain statement: *the similarity score is a good finder of links the wiki forgot to record, and a poor finder of shared mathematics; it found nothing new.*

## Method as run

- Population: 239 established, non-glossary, non-internal entries; pool of 20,803 unlinked pairs with different first domains.
- TOP: the 40 highest entry-centroid cosines (0.812–0.892). CONTROL: 40 random pool pairs (0.591–0.746). Shuffled; the group key was kept outside the project folder until coding was settled.
- Two blind raters (separate subagents, rubric and pair file only). Agreement: 87.5% on codes, **κ = 0.78**; 97.5% on shared maths vs the rest, **κ = 0.79**. All four shared-maths codes were agreed by both raters.
- 10 disagreements settled by the coordinator **before unblinding**, each with a reason in `final_codes.json`: 8 were MET vs NONE (no effect on either outcome), 2 MET vs shared-maths or REL (HB09 ~ IT06 → MET, following the wiki's own 2026-10-19 correction; Cell theory ~ Hubble → MET).

## Results

| | TOP (40) | CONTROL (40) |
|---|---|---|
| Shared maths (EQ, CON, PAR, BND) | **4** | 0 |
| Related, not analogous (REL) | **16** | 0 |
| Metaphor (MET) | 11 | 2 |
| False friend (FF) | 1 | 0 |
| No relation (NONE) | 8 | 38 |

**The 4 shared-maths pairs** (all STANDARD by both raters):
- Landauer's principle (B5) ~ BIO19, biochemical copying: both bound work by kT × an information measure.
- BIO19 ~ NE08, generalised Landauer: BIO19's kT·I bound is an instance of NE08's form.
- Dalton's law ~ Boyle's law: both follow from PV = nRT.
- Ruppeiner metric (BR04) ~ KL divergence (IT03): the thermodynamic metric is the Fisher metric of the Gibbs family, the Hessian of KL (already stated in BR04's own anchor notes).

**The 16 missing relations** include: four pairs among the early-warning entries EWS2, EWS3, EWS4 and EWS7, which say how each other's tests, limits and indicators apply; Hess's law ~ the fundamental relation and ~ conservation of energy; Gibbs–Helmholtz ~ the second law; IT06 ~ the second law; Gödel ~ first-order logic; Moseley's law ~ Bragg's law; the Bekenstein bound ~ quantum relative entropy (Casini 2008); von Neumann entropy ~ the uncertainty principle (entropic uncertainty relations); quantum relative entropy ~ the TUR. Full list with reasons in `results.json`.

### Predictions against outcomes

| Prediction | Outcome |
|---|---|
| TOP shared maths 6–12 | **Wrong:** 4 |
| TOP REL 12–20; missing-link rule passes | Held (16; passes) |
| TOP FF + MET 5–12 | Held (12, at the top of the range) |
| CONTROL shared maths 0–2, mostly NONE | Held (0; 38 NONE) |
| NOT_OBVIOUS by both raters 0–2; 0 new after search | Held (0; no search needed) |
| κ (binary) ≥ 0.7 | Held (0.79) |

## What this shows

1. **"Cross-field" here mostly means "differently labelled".** The top pairs are near neighbours whose `domain` field differs: gas laws (physics) vs solution laws (chemistry), the early-warning entries (labelled biology, networks, statistics, earth sciences), thermodynamics vs chemistry. The generator is finding the edges of topics the wiki split across labels, not distant fields. A real long-range test would need a stricter distance rule (for example, the diffusion distance of the coordinates test).
2. **The physical chemistry cluster is the main metaphor source:** six of the 11 metaphors are pairs of ideal-limit laws (Boyle, Charles, Raoult, Henry) that look alike in words but share no equation.
3. **The generator's main use is curation, not discovery.** Half its top suggestions are links the wiki should have. That is worth having; it is not what the generator was built to claim.
4. **Base rate for future claims:** in this sample, 0 of 40 top-ranked pairs were new. Any future "hidden connection" from the generator should be judged against that.

## Proposed curation (owner decision; nothing applied)

The 20 missing-link pairs could be added as links: shared-maths pairs as `analogous to` with the stated mapping, REL pairs with the fitting type (`derives from`, `implements`, `tests`, `constrains`). Before any is added:
- three REL reasons rest on rater or settler knowledge, not on the wiki's material, and need a source check: Casini 2008 (HB01 ~ IT04), entropic uncertainty relations (IT02 ~ QM2), information-theoretic TUR derivations (IT04 ~ NE09);
- each new link needs its direction, type and a one-line description reviewed pair by pair.

## Deviations

None from the plan. Settling was done before unblinding, as planned.
