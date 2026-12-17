# A minimum entropy cost per coherent oscillation (the OBS conjecture): gates (2026-12-16)

**Mode A, gate pass.** Candidate #4 of the owner's private scoping report "Open questions for home computation" (2026-12-16). Owner request: "Gate the next one". Not logged as a QR.

## 1. The question, in plain words

In any noisy network of chemical states that oscillates, must each coherent cycle cost a minimum amount of dissipated entropy, in proportion to how many cycles stay in phase?

The precise form is Oberreiter, Seifert & Barato's conjecture ("OBS", *Phys. Rev. E* 106, 014106, 2022; arXiv:2112.01607): the entropy produced per period is at least 4π²𝒩, where 𝒩 = λ_I / (2π λ_R) is the "coherent number" read off the second-largest eigenvalue λ = −λ_R ± iλ_I of the rate matrix. It came from numerics, not a proof.

**The proposed home project** was an adversarial search: optimise the rates of small networks (3–30 states), aiming at networks whose slow oscillating mode is *localised*, to find one where the inequality fails.

The wiki already records the conjecture in **NE10** as "CONJECTURE … not established".

## 2. Gate 1: prior art

**The search** (2026-12-16): two extended web searches, one standard, plus the arXiv API for six papers. Shiraishi 2026 was read in full (arXiv HTML); the others at abstract level.

**Answered: the conjecture is disproved, and the home project has already been done twice.**

| Source | What it shows | Status | Read |
|---|---|---|---|
| **Shiraishi**, "Second largest eigenvalue does not bound stationary entropy production", arXiv:2609.34352 (28 Sep 2026) | An explicit, analytically provable counterexample. A three-layer network with one rare, strongly driven oscillating layer has a finite coherent number while its steady-state entropy production → 0 (σ_ss = O(ε)). It also rules out *any* bound of the form "entropy production ≥ function of the second eigenvalue's real and imaginary parts". | preprint | full text |
| **K. S. Jason**, "Current-Weighted Localization and Dynamic Spectral Spacing in a Certified Counterexample to the Dissipation–Coherence Conjecture", Zenodo 21461547 (2026) | A 12-state numerical counterexample, "certified"; Shiraishi says it rests on different ideas. | not peer-reviewed | cited by Shiraishi only; not opened |
| Blog post (Casual Physics Enjoyer, 2026), cited by Shiraishi as ref. 40 | A candidate numerical violation, offered cautiously. Shiraishi borrows its "rare oscillating layer" idea. | blog | cited only |
| **Gu**, *Phys. Rev. E* 113, 064130 (Jun 2026), arXiv:2606.05498 | A weaker, rigorous bound with a mode-uniformity factor η ∈ (0, 1]; equals OBS for translation-invariant rings. Says an eigenvalue-only bound "can fail when the dominant oscillatory mode is localized". | peer-reviewed | abstract (full text read for the scoping report) |
| **Kolchinsky**, *Phys. Rev. E* 114, L012104 (2026), arXiv:2510.14101 | The *current-based* dissipation–coherence bound (Santolin & Falasco, *PRL* 135, 057101, 2025) follows from a higher-order TUR plus a condition on phase-current fluctuations; elementary proof in the weak-noise Gaussian regime. Contrasts the current-based and spectral forms. | peer-reviewed | abstract |
| Kolchinsky, Ohga & Ito, arXiv:2605.15884 (May 2026) | Complex eigenvalues are confined by cycle affinity and eigenvector winding; proves the Uhl–Seifert ellipse conjecture. | preprint | abstract |
| Jia, arXiv:2610.23310 (Oct 2026); Zheng, arXiv:2612.03519 (Dec 2026) | New dissipation bounds on oscillation *efficiency* (spectral peak) and from a *spectral current*; both stay positive where eigenvalue-only estimates vanish. | preprints | abstract |

**Why the counterexample works, in plain words.** The second eigenvalue can describe a mode that almost no probability visits. Shiraishi's network has a strongly driven, highly coherent oscillation in a layer the system occupies with probability O(ε²), so it contributes almost nothing to dissipation; the rest of the network is near equilibrium. The eigenvalue looks coherent, but the system as a whole barely oscillates (the amplitude of that mode in any correlation function vanishes). This is exactly the localised-mode regime the home project was going to probe, and the one Gu flagged.

**Labels.** "The spectral OBS conjecture is false for general Markov jump processes": **Supported** (an analytic counterexample, preprint, read in full; a second, independent numerical one, unreviewed). Not verified in-house.

## 3. Gate 2: worth asking

The candidate as worded is answered, so Gate 2 applies only to what is left.

1. **Is a home counterexample search still worth running?** No. Two independent counterexamples exist, one analytic. A third would add nothing.
2. **The residue: the current-based bound.** Santolin–Falasco's bound uses correlation time and mean phase velocity of an actual observable, not the second eigenvalue. Shiraishi's network does not obviously violate it (its coherent mode has vanishing amplitude), and Shiraishi says the counterexample "does not suggest that the stationary oscillation does not bound the entropy production". The current-based form is proven only in the weak-noise or Gaussian regimes and for one-dimensional cyclic systems. So "does the current-based bound hold for all finite Markov networks?" is open in the literature.
   - **But it is crowded and moving monthly.** Seven groups published on it in 2026 (Gu; Kolchinsky; Kolchinsky–Ohga–Ito; Nagayama–Ito; Shiraishi; Jia; Zheng). A home numerical search would race them, with high scoop risk.
   - **It is harder to search for.** The current-based quantities need an optimised observable, so each network costs an inner optimisation, not one eigenvalue.
   - Verdict on the residue: **DROP in-house; watch item.**
3. **Drift check (high for this owner).** This is the formal home of the wiki's P15 / Q5 "cost of coherence". The disproof does *not* bear on P15 either way: OBS concerns steady-state entropy production in a Markov network, not erasure (no Landauer: `landauer-scope-overreach`), and 𝒩 is not Zhang 2020's order parameter r (NE10). Q5's "Current Status" text still motivates its scaling with "each incurring a Landauer cost"; that is the known QR-004 issue, not new.

## 4. Verdict

**FOLD (`answered`).** The conjecture the home project would have tested was disproved in September 2026, by an analytic counterexample built in the localised-mode regime the project targeted, with a second, numerical counterexample alongside. The current-based form remains open but is a crowded, fast-moving mathematical race: DROP in-house, kept as a watch item.

**Wiki follow-up (applied 2026-12-16, owner: "Add the NE10 note"; `gsw-obs-gates-2026-12-16`, migration `scripts/migrations/obs_gates_ne10_note_2026_12_16.py`):** a dated note on **NE10**. Its "Oberreiter et al. 2022 (CONJECTURE)" line would gain: *disproved in its spectral form for general Markov jump processes by Shiraishi 2026 (arXiv:2609.34352, preprint; analytic counterexample with a rare driven layer); a weaker rigorous bound with a mode-uniformity factor is Gu 2026 (PRE 113:064130); the current-based form (Santolin & Falasco 2025; Kolchinsky 2026) is proven only in weak-noise / Gaussian regimes.* Plus anchors for Shiraishi, Gu and Kolchinsky (abstract level, except Shiraishi). No label changes; NE10 already treats OBS as unestablished.
