# Are solar-flare size distributions really power laws, and what would that say about self-organised criticality? Gates (2026-12-17)

**Mode A, gate pass.** Owner request: "Gate the solar flares next", the fourth of five public-astronomy-data candidates offered on 2026-12-17. Not logged as a QR. Related wiki holdings: C3 (heavy-tailed distributions; cites Clauset, Shalizi & Newman 2009 under "What's Contested") and the parked QR-002 (criticality in living systems). No wiki entry discusses solar flares.

## 1. The question, in plain words

Count solar flares by how bright they get at their peak in soft X-rays (the GOES 1–8 Å record, continuous since 1975). The counts fall off steeply with brightness, and since Hudson (1991) and Lu & Hamilton (1991) this has been read as a power law with index α ≈ 2, which in turn has been read as a sign of self-organised criticality (SOC), and, if α exceeds 2 at small energies, as evidence that tiny "nanoflares" heat the corona. **The proposed home project:** use the public GOES flare catalogue and Clauset-style statistics (maximum-likelihood fits, a principled lower cut-off, likelihood-ratio tests against lognormal and tapered alternatives) to ask whether the power law survives, and whether it says anything about SOC.

## 2. Gate 1: prior art

**The search** (2026-12-17): five web searches (four extended) and the arXiv API; one Crossref check. All sources at abstract level.

**Answered, repeatedly, and the hard part is known to be undecidable from GOES alone.**

| Source | What it shows |
|---|---|
| Aschwanden & Freeland, *ApJ* 754, 112 (2012), arXiv:1205.6712 | Automated detection of >300,000 GOES flares, 1975–2011: background-subtracted peak-flux slope α = 1.98 ± 0.11, invariant over three cycles; read as confirming their fractal-diffusive SOC model (predicts 2.0) and ruling out nanoflare heating. Rise-time slopes steepen at solar maximum, which they model as flare pile-up. |
| Ryan, Dominique, Seaton, Stegen & White, *A&A* 592, A133 (2016), arXiv:1606.04472 | The fitted exponent depends on the detection algorithm's start threshold, and it steepens with peak flux, so the distribution "may not be a power law at all". The deviation can come from flares missed by the detection algorithms; **"it is not possible [to] determine the true exponent from GOES/XRS observations."** |
| Verbeeck, Kraaikamp, Ryan & Podladchikova, *ApJ* 884, 50 (2019) (Crossref-checked) | This is the proposed project, done: robust statistics on 6,924 SDO/AIA 9.4 nm flares and 9,601 GOES/XRS flares (2010–2018). Background-corrected peak flux and fluence are better described by a **lognormal**; the **raw** GOES peak flux is best described by a power law, which "may explain the success of power-law fits in flare studies using uncorrected data". |
| Hudson, Cliver, White, Machol & Peck, arXiv:2310.11457 (2023; cited as Hudson et al. 2024 in later work, journal not checked) | The complete GOES sample 1975–2022 above C1, including re-estimated peaks of the 12 saturated flares: α = 1.973 ± 0.014 from M1 to X3, with a **downward break above X10**; a tapered power law fits the high end. |
| Pietrow, arXiv:2608.04537 (Aug 2026, preprint) | GOES, HEK and the new Solar Orbiter STIX catalogue all fit α = 2.02 ± 0.01 globally, but class-by-class ratios show the distribution **steepening towards high energies**; fitted as a lognormal tail, a Carrington-class X100 flare recurs every ~370 years (versus ~26 from a single power law). |
| Wheatland (2000); Aschwanden & McTiernan (2010) | Flare waiting times follow a time-varying Poisson process, so power-law-like waiting times neither confirm nor rule out SOC. |
| Aschwanden, arXiv:2510.23825 (Oct 2025) | Review of astrophysical SOC literature 2015–2025, solar flares first; the SOC reading remains the reviewer's own framework, contested elsewhere (e.g. Boffetta et al. 1999 on turbulence). |
| Clauset, Shalizi & Newman, *SIAM Rev.* 51, 661 (2009) (already wiki anchor material via C3) | The method itself; solar-flare intensity was one of its 24 worked datasets. |
| *A&A* 708, A302 (2026), arXiv:2510.15453 (stellar analogue) | TESS + CHEOPS stellar flares: equivalent-duration distributions are power laws; bolometric energies look lognormal, attributed to convolving with the stars' lognormal luminosities. The same model-comparison question, answered for stars. |
| Nanoflare index (e.g. arXiv:2203.11625, 2022; arXiv:2203.12484, 2022) | Small-event EUV studies give α from below 2 to about 3 depending on method; the field itself notes that direct detection cannot recover the true small-event energy distribution. |

**Triviality check run here (gate only, minutes;** `scripts/gate_checks/flare_background_lognormal_check_2026_12_17.py`**).** Toy model: a pure power law (α = 2) of true peak fluxes; a background varying over two decades (roughly GOES A5 to C2); a flare is listed only if it exceeds half the background; "raw" peak = flare + background; "subtracted" = flare + background-estimation error. With Clauset's lower cut-off and a Vuong test against a truncated lognormal:

| Sample (≈4,000–20,000 listed flares) | Fitted α | Vuong R (positive favours power law) |
|---|---|---|
| Control: true fluxes, no background | 2.00 | +2.66 (power law, significant) |
| Raw, background error 15% | 1.89 | **−6.68 (lognormal, significant)** |
| Subtracted, background error 15% | 1.95 | −0.79 (not significant) |
| Raw, background error 50% | 2.03 | −1.05 (not significant) |
| Subtracted, background error 50% | 1.95 | +0.08 (not significant) |

So the background and the detection threshold alone can flip a model comparison on a true power law, while the fitted α stays near 2. This toy does **not** reproduce Verbeeck's pattern (there raw looked power-law and subtracted looked lognormal), so it cannot say whether their lognormal is an artefact; it only illustrates Ryan et al.'s point that the verdict depends on the unmodelled detection process. **Speculative** (assumed background range, threshold rule and error model).

## 3. Gate 2: worth asking

1. **Is the power-law question open?** Not in the form proposed. The robust-statistics comparison on GOES has been done (Verbeeck 2019), the threshold dependence documented (Ryan 2016), the high-end break measured on the complete sample (Hudson 2024) and confirmed on three catalogues this year (Pietrow 2026). The authors themselves state that GOES cannot fix the true exponent at small fluxes.
2. **Is the SOC reading open?** Yes, but data cannot settle it this way: an α ≈ 2 power law has several generative routes (C3 lists three), and waiting-time statistics are compatible with SOC and non-SOC readings alike. A better-fitted exponent would not move the question. This is QR-002's general problem in a solar setting.
3. **Is there a narrow residue?** One: forward-modelling the detection process (background, threshold, pile-up) inside the model comparison, instead of comparing fits on the listed flares. The toy above suggests this matters. But it is the stated agenda of the Ryan/Verbeeck group, needs GOES light curves rather than the event list, and would end where Ryan ended: the low-flux end is not identifiable from GOES. Not worth a home project.
4. **Value to the owner.** Good as a worked example for C3's "true power laws are rarer than claimed", and a fourth instance of the pattern seen in the sublinear-growth gate: measurement and detection processes can change which law a fit prefers.
5. **Drift risk: high.** "α = 2, therefore self-organised criticality" and "α > 2, therefore nanoflares heat the corona" are both one-step inferences the literature disputes. Neither should enter the wiki as a consequence of an exponent.

## 4. Verdict

**FOLD (`answered`) / DROP in-house.** The model comparison is done (Verbeeck 2019: lognormal after background correction; Hudson 2024 and Pietrow 2026: global α ≈ 2 with a high-energy deficit), the small-flux end is unidentifiable from GOES (Ryan 2016), and the SOC interpretation is not decidable from size distributions. Watch item: publication of Pietrow 2026.

**Optional wiki change (not applied):** a dated note on C3 under "What's Contested" citing Verbeeck et al. 2019 and Ryan et al. 2016 as the solar-flare instance (power law in raw data, lognormal after background correction; exponent not identifiable at low flux), with two anchors. Owner's call.

**Labels.** Verdict Supported (abstract level; the gate check is a toy). No wiki entries changed and no labels change.
