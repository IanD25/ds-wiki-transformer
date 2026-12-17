# How spiral-wave chaos lifetime diverges near the single-spiral threshold: gates (2026-12-16)

**Mode A, gate pass.** Candidate #5 of the owner's private scoping report "Open questions for home computation" (2026-12-16). Owner request: "Gate the next one". Not logged as a QR.

## 1. The question, in plain words

Chaotic spiral waves in an excitable medium (as in atrial fibrillation) eventually die out by themselves. As a model parameter approaches the value where a single spiral becomes stable, how fast does the mean time to die-out blow up, and is the law the same across models?

**The proposed home project:** a batched GPU simulation of two or three excitable models, several hundred chaotic starts per parameter value at three domain sizes, then fit the divergence (power law or exponential). The pre-registered null: the divergence is the known exponential size-scaling in disguise.

## 2. Gate 1: prior art

**The search** (2026-12-16): the arXiv API (a direct ID query and a keyword query, 25 results), two web searches. Mulimani & Rappel 2025 was read in full (arXiv HTML v1); the rest at abstract level.

| Source | What it shows | Status | Read |
|---|---|---|---|
| **Mulimani & Rappel**, "Spiral defect chaos with intermittency increases mean termination time", *Phys. Rev. E* 112, 034203 (Sep 2025), arXiv:2505.06427 | One model (Fenton–Karma), one domain size, one control parameter (τ_w⁻). Continuous chaos: termination times exponentially distributed, mean rising linearly with τ_w⁻. Intermittent regime: the mean rises almost **three orders of magnitude between τ_w⁻ = 150 and 200 ms**; time spent in chaos grows exponentially (their fit). A single spiral is stable at τ_w⁻ ≥ 330 ms. **They could not compute beyond 200 ms "due to the computational expense".** Their explanation: the rise is "not due to the system spending more and more time in the non-SDC state" but to "the significant reduction in the probability of having a small number of tips", with non-SDC intervals mattering more at larger τ_w⁻. They plan other cardiac models. No divergence law is fitted. | peer-reviewed | full text |
| **Vidmar & Rappel**, "Extinction dynamics of cardiac fibrillation", *Phys. Rev. E* 99, 012407 (2019), arXiv:1808.01991 | Treats the number of spirals as a birth–death population; a master equation gives the mean termination time from measured birth and annihilation rates, cheaply, for any geometry; exponential in tissue size. | peer-reviewed | abstract |
| Tyree, Murphy & Rappel 2024, arXiv:2402.10308 | Spiral tips as diffusing, attracting particles reproduce annihilation rates and mean termination time; stronger attraction sharply shortens it. | preprint (at search time) | abstract |
| Sugimura & Kori, *Phys. Rev. E* 92, 062915 (2015); Aron et al., *PLOS ONE* 2019; Strain & Greenside 1997 | Lifetime grows exponentially with system size (supertransients), with an analytic form from a Gaussian spiral-number distribution. | peer-reviewed | abstracts (scoping report) |
| APS March Meeting 2026 abstract (Mulimani & Rappel) | Same result, no new model or law. | abstract | abstract |

No follow-up to Mulimani & Rappel was found, and none fitting a divergence law, using a second model, or varying domain size in the intermittent regime.

**What is answered and what is open.**
- **The mechanism is answered, by the authors, in the known framework.** The rise in termination time comes from the tip-number distribution moving away from small numbers. That is exactly the quantity the Vidmar–Rappel birth–death master equation turns into a mean termination time. So a home "reduction test" (do measured birth and death rates predict the curve?) would most likely confirm the authors' own reading.
- **The form of the divergence, its size dependence and its model dependence are open.** The authors stopped at 200 of 330 ms because the runs got too long.

## 3. Gate 2: worth asking

1. **Is it trivial?** Partly. Textbook candidates already exist for each piece:
   - a nearly stable spiral lingering before it breaks up suggests the generic slow passage near a loss of stability ("ghost" of a saddle-node, mean time ∝ ε^(−1/2)), or noise-driven escape (exponential in a barrier);
   - extinction of a birth–death population gives times exponential in the mean population (Vidmar–Rappel), and therefore in system size.

   A fitted law would most likely land on one of these, i.e. a known mechanism with parameter-dependent rates. That is a re-derivation, not a discovery.
2. **Can we decide it here?** Not directly. The authors' own limit was compute: the mean time already rose ~1,000-fold by 200 ms, a third of the way to the threshold, and it keeps rising toward infinity at 330 ms. Several hundred starts per point at three sizes, near the threshold, is far beyond a single RTX 2000. The cheap route (measure birth and death rates, use the master equation) answers the *mechanism*, which the authors already state, not the direct divergence.
3. **Is anyone avoiding it?** No; the Rappel group says it is extending the work to other models, so a scoop is likely on the multi-model question.
4. **Value to the owner.** Low to moderate. It would reuse simulation skills from the BZ work, but the likely answer is "a known extinction mechanism with rates that change", and the clinically motivated framing belongs to the cardiac-modelling field.
5. **Drift risk:** low. A termination-time law is not an early-warning indicator; QR-006b's findings neither help nor hinder it.

## 4. Verdict

**FOLD (mechanism) / DROP in-house (divergence law).**
- The mechanism of the intermittent rise is already given by the authors and sits inside the Vidmar–Rappel birth–death framework (`answered`).
- The functional form near the threshold, its size scaling and universality across models are open in the literature, but compute-bound (`undecidable-with-obtainable-data`): the authors could not go past 200 of 330 ms, and the termination time had already risen about a thousand-fold.
- **Watch item:** the Rappel group's planned multi-model extension.

No wiki entries are affected; the wiki has no entry on spiral-defect-chaos termination. No labels changed.
