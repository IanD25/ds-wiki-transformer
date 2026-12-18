# P14a data check — 2026-12-18

**Mode A (feasibility and prior art).** No wiki writes, no labels changed. Searches were abstract-level; no paper was read in full.

## The question

P14a, from the scaling queue (`docs/SCALING_RESEARCH_QUEUE_2026_05_04.md` ①, "runnable now"):

> Does vascular branching-ratio variance correlate with the BMR/MMR metabolic exponent gap across taxa?

**In plain words:** resting and maximum metabolism scale differently with body size. Do groups of animals whose blood-vessel branching is more irregular show a bigger gap between the two scalings?

The pass/fail rule is in P14's `would_confirm` / `would_kill`: confirmed if a phylogenetically corrected regression gives R² > 0.6; killed if there is no significant correlation after controlling for body mass.

The queue says the exponent gaps "are already published for multiple taxa" and that "the data largely exist". This note checks that claim.

## Verdict

**Not runnable with obtainable data.** Suggested tag: `undecidable-with-obtainable-data`. The queue's "runnable now" is too strong, for two independent reasons.

### 1. The branching side exists for one taxon only (mammals)

Published vascular-network geometry, with vessel-level radii, lengths and branching that could give a branching-variance number, covers:
- mammals: mouse lung, human head and torso, rat and human kidney, mouse coronary trees (Tekin et al. 2016; Brummer et al. 2021, 58 networks, about 8,000 vessels; kidney micro-CT and synchrotron studies);
- plants: trees and roots (Brummer et al. 2021).

For birds, fish, reptiles, amphibians and insects I found micro-CT imaging (alligator and ostrich bronchial trees; dogfish, bullfrog and iguana cerebral arteries; bird bone canals), but **no vessel-level branching statistics** comparable to the mammal data. Brummer et al. 2021 state that a systematic cross-taxon comparison of branching had not been made before their study, and theirs is mammals and plants only.

Even within mammals, "branching-ratio variance" is not one number per species. It depends on the organ, the imaging resolution and how far down the tree you measure. A cross-taxon value would need a common protocol that nobody has applied.

### 2. The exponent side gives very few data points

The exponent gap belongs to a *group* of species, not to one species, so each point in the regression is a whole taxon. Taxa with both a resting and a maximum exponent from broad comparative data:

| Taxon | Resting exponent | Maximum exponent | Source (abstract level) |
|---|---|---|---|
| Mammals | ~0.72 (BMR) | ~0.86–0.88 | Weibel et al. 2004; Glazier's reviews quote 0.86–0.88 |
| Birds (with mammals) | ~0.67 (BMR) | ~0.88 (birds and mammals pooled) | Bishop 1999, *Proc R Soc B* |
| Teleost fish | reported | reported | Killen et al. 2016, *Am Nat*, 131 species (values not checked) |
| Others (squamates, amphibians, flying insects) | scattered | scattered | not checked |

Realistically that is 3–6 taxa, measured under different protocols. A simulation (this note, numpy) shows how weak R² > 0.6 is at that size, when there is truly no relation:

| Taxa (n) | Chance of R² > 0.6 with no relation |
|---|---|
| 3 | 44% |
| 4 | 23% |
| 5 | 12% |
| 6 | 7% |
| 8 | 2% |

With 4–5 taxa the "confirm" rule would be passed by chance one time in five to ten. A phylogenetic correction over 4–6 taxa cannot be done in any meaningful way.

**Combined:** today the regression has one usable point (mammals) on the branching side. That is no test at all.

## Prior art and rival explanations

No study was found that tests branching variance or asymmetry against the resting/maximum exponent gap. That absence fits reason 1 (no data), not a sign of an overlooked idea. What the literature does have:

- **Theory says asymmetry need not move the exponent.** Brummer, Savage & Enquist 2017 (*PLoS Comput Biol*) extend the WBE model to asymmetric branching and find that many asymmetric networks still give 3/4. So a link from branching variance to the exponent is not automatic. This is theory, not a falsification.
- **Three established accounts already explain the gap without branching variance:**
  - Weibel et al. 2004: maximum metabolism is set by muscle aerobic capacity (mitochondria and capillaries), "explained by features and mechanisms different from those determining basal metabolic rate".
  - Bishop 1999: maximum rate and aerobic scope track heart mass and haemoglobin; aerobic scope scales as about M^0.15.
  - Glazier's metabolic-level boundaries hypothesis (2005, 2008): the exponent varies systematically with activity level, between 2/3 and 1.

  P14a would need to explain something these do not. That is Gate 2 territory if it is ever revived.
- **Not relevant:** Marchesi 2026 (arXiv:2604.10476, single-author preprint) derives β from wave-impedance matching. It concerns branching exponents, not their variance, and not maximum metabolism.

## Options

1. **Park P14a** (recommended), with the reason recorded: no cross-taxon branching data; too few taxa for the confirm rule to mean anything. Correct the queue's "runnable now". Label stays Speculative. This needs the owner's OK, since it writes to P14's `critical_gaps`, the queue document and a calibration row.
2. **Within-species design** (already in the wiki as the confirmatory test): micro-CT and V̇O₂max on the same animals. It is clean, but it is a lab protocol, not home computing.
3. **Species-level re-scope:** branching variance against factorial aerobic scope across mammal species that have network data. Only a handful of species (mouse, rat, human, maybe pig or dog) have it, and from different organs, so n is too small. Not recommended.

## Sources (abstract level)

- Brummer, Savage & Enquist 2017, *PLoS Comput Biol* — https://pmc.ncbi.nlm.nih.gov/articles/PMC5378416
- Tekin, Hunt, Newberry & Savage 2016, *PLoS Comput Biol* — https://pmc.ncbi.nlm.nih.gov/articles/PMC5130167
- Brummer et al. 2021, *J R Soc Interface* 18:20200624 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7879751
- Weibel, Bacigalupe, Schmitt & Hoppeler 2004, *Respir Physiol Neurobiol* 140:115 — https://www.bioblast.at/index.php/Weibel_2004_Respir_Physiol_Neurobiol
- Bishop 1999, *Proc R Soc B* — https://pmc.ncbi.nlm.nih.gov/articles/PMC1690458
- Glazier 2005, *Biol Rev* — https://www.cambridge.org/core/journals/biological-reviews/article/beyond-the-34power-law-variation-in-the-intra-and-interspecific-scaling-of-metabolic-rate-in-animals/6C9D9E6F4FF72E84A1E82B733EB0CEA3
- Glazier 2008, *Proc R Soc B* — https://pmc.ncbi.nlm.nih.gov/articles/PMC2602708
- Killen et al. 2016, *Am Nat* (doi 10.1086/685893) — https://livrepository.liverpool.ac.uk/3001408/
- Painter 2005, *Theor Biol Med Model* — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1236962/
- Marchesi 2026, arXiv:2604.10476 (preprint) — https://arxiv.org/abs/2604.10476
- The non-mammal imaging studies (alligator/ostrich bronchi; dogfish/bullfrog/iguana cerebral arteries; bird bone canals) came from search snippets only; their citations were not checked.
