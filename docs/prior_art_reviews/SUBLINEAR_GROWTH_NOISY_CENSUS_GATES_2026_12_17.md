# Does sublinear population growth survive noisy censuses? Gates (2026-12-17)

**Mode A, gate pass.** Candidate #7, the last, of the owner's private scoping report "Open questions for home computation" (2026-12-16). Owner request: "Gate the last one". Not logged as a QR.

## 1. The question, in plain words

Hatton, Mazzarisi, Altieri & Smerlak (*Science* 383, eadg8488, 2024) argue that populations slow their growth "sublinearly" as they get denser: per-head growth falls off faster at low density and flattens near the ceiling, unlike the textbook logistic curve. They use this to explain how many competing species can coexist. Is that pattern real, or does counting error in census data make it appear?

**The proposed home project:** simulate logistic populations with realistic counting error, run the same estimator, and see whether it "finds" sublinearity; then refit real census series (Global Population Dynamics Database, GPDD) with a state-space model that separates real fluctuations from counting error.

**Exponent warning (drift).** The θ in this debate is the shape exponent of density dependence. It is *not* the production–biomass exponent (≈ 2/3–3/4) Hatton reports across ecosystems, and neither is Kleiber's 3/4. Do not read a match into them.

## 2. Gate 1: prior art

**The search** (2026-12-17): five web searches (two extended), Europe PMC and the bioRxiv API. Read in full: the Mazzarisi et al. preprint v3 (main text and Methods, via the browser), the Orr et al. *PLOS Biology* paper (main text), and Ian Hatton's 2025 Dynamic Ecology interview with its comment thread. Abstract level only: Knape & de Valpine 2012, Barker & Sibly 2008, Doncaster 2008, Clark et al. 2010. Hatton et al. 2024 itself was not read: the copy found was a corrupt PDF.

### 2a. The census (GPDD) version: answered, and conceded by the claim's own side

| Source | What it shows |
|---|---|
| Sibly et al., *Science* 309, 607 (2005), and the 2006 technical comments (Ross; Doncaster; Getz & Lloyd-Smith) | The first "concave density dependence is the rule" claim from 1,780 GPDD series, and the pushback that statistics, not biology, could make it. |
| Barker & Sibly, *Ecol. Model.* 219, 170 (2008) | Large counting errors **bias θ toward zero**, the sublinear direction, unless the environment varies strongly. |
| Doncaster, *Theor. Popul. Biol.* 73, 483 (2008) | Non-linear density dependence in time series "is not evidence of non-logistic growth"; mismatched sampling intervals mimic it. |
| Clark, Brook, Delean, Akçakaya & Bradshaw, *Methods Ecol. Evol.* 1, 253 (2010) | "The theta-logistic is unreliable for modelling most census data" (title; full text not read). |
| Knape & de Valpine, *Ecol. Lett.* 15, 17 (2012), DOI 10.1111/j.1461-0248.2011.01702.x | **The state-space refit the home project proposed, already done**: 627 GPDD series, Gompertz models, observation error through a Kalman filter. Ignoring uncertainty makes density dependence look strong; accounting for it, it is weak and hard to detect in a large fraction. |
| Jeremy Fox, Dynamic Ecology (Jan and Nov 2025), and Adam Clark's comment | Hatton et al. use a rescaled θ-logistic to cut parameter trade-offs but **do not model observation error**. Clark gives two simple ways (piecewise-exponential fitting; dropping zero counts) that make logistic growth look sublinear. Blog, not peer-reviewed. |
| Mazzarisi, Droghetti, Barton, Carmichael, Ciandrini, Cosentino Lagomarsino, Dal Bello, Fant, Ghedini, Grilli, Yvon-Durocher & Reuman, bioRxiv 10.64898/2025.12.30.697033 (v1 30 Dec 2025; v3 16 Nov 2026; preprint) | Hatton's co-author and colleagues show **analytically and by simulation that undersampled stationary series bias θ toward 0** (Gompertz), state that GPDD estimates "are not free from" this bias (lag-1 autocorrelation ≈ 0.44; shuffled series go to θ → 0), and **move to laboratory growth curves to avoid it**. |

So the census version of the question is settled as far as it can be: GPDD-type series cannot decide the shape, and the claim's own side now says so.

### 2b. The laboratory version: live, contested, crowded

Mazzarisi et al. now rest the claim on 3,995 laboratory batch-culture growth curves (median θ = −0.36; 90% sublinear) and on new high-resolution *E. coli* experiments showing a sublinear phase followed by a superlinear one only near saturation.

| Source | What it shows |
|---|---|
| Orr, Davis, Williams, Engelstädter, Stouffer & Letten, *PLoS Biol.* 24(7), e3003898 (16 Jul 2026), DOI 10.1371/journal.pbio.3003898; preprint EcoEvoRxiv 10.32942/x2f948 (Jul 2025) | **Peer-reviewed rebuttal.** A continuous-culture "growth–density inversion" design that sidesteps time-series fitting finds **superlinear** density dependence in *E. coli*, as resource-competition theory predicts. Cites Doncaster 2008: sublinearity "readily" emerges from regressing a noisy variable upon itself. |
| "Shifting resource limitation explains multiphasic patterns", bioRxiv 10.64898/2026.07.16.738797 (Jul 2026, preprint; authors not checked) | Argues resource limitation alone can produce the observed sublinear signature; flags measurement error and coarse sampling as sources of spurious patterns (search snippet only). |
| "Geometric scaling of non-consumptive interactions generates sublinear density dependence…", bioRxiv 10.64898/2026.08.30.748073 (Aug 2026, preprint; not read) | A mechanism paper on the sublinear side. |

**One gap found in the Mazzarisi robustness checks (read in full).** Their synthetic tests add Gaussian noise to the *growth-rate increments*, the structure their likelihood assumes. They do **not** simulate error in the *measured density* itself, which enters both the regressor and the increments, and which also drives their fitting-window rule ("last positive increment before the first negative").

**Triviality check run here (gate only, about five minutes, not pre-registered).** `scripts/gate_checks/sublinear_obs_error_check_2026_12_17.py` approximates their estimator from the Methods text (rescaled θ-logistic, exact finite-interval increments, their window rule, least squares). Truly logistic curves (θ = 1), no process noise, only multiplicative counting error on density, 400 curves per row:

| Sampling | Counting error | Median fitted θ | Share θ < 1 | Share θ < 0 |
|---|---|---|---|---|
| Δt = 1 (their Fig. S3 set-up) | 0 | 1.00 | 0.49 | 0.00 |
| | 2% | 0.95 | 0.71 | 0.00 |
| | 5% | 0.81 | 0.82 | 0.00 |
| | 10% | 0.55 | 0.86 | 0.15 |
| Δt = 0.25 (denser) | 0 | 1.00 | 0.50 | 0.00 |
| | 2% | 0.87 | 0.93 | 0.01 |
| | 5% | 0.12 | 0.96 | 0.45 |
| | 10% | −0.43 | 0.99 | 0.94 |

Counting error alone pushes this estimator toward sublinearity, and **denser sampling makes it worse**. At 5–10% error with dense sampling it reproduces numbers like their headline. Two cautions: the estimator is my reconstruction, not their code; and lab optical-density error near saturation may well be nearer 1–2% than 10%, where the effect is a lean, not the headline. Their argument that "sublinearity becomes more prevalent among the most precisely estimated curves" does not exclude the artefact, because in this check longer, denser windows are both more precise and more biased. **Speculative.**

The mechanism is not new: it is Barker & Sibly 2008 and Doncaster 2008 applied to a new estimator. What is unchecked, as far as this search found, is whether the 3,995-curve result survives it.

## 3. Gate 2: worth asking

1. **The census question as worded: no.** It is answered (Knape & de Valpine 2012 did the state-space refit; Mazzarisi et al. concede the GPDD bias). Re-running it would be a re-derivation.
2. **The lab-curve residue: a real gap, but a narrow methods check in a crowded fight.** Three or more groups published on it in 2026, one in a peer-reviewed rebuttal, and the preprint is under review, where a referee may well ask for exactly this check. A home check would need the authors' public data repository (a download needing the owner's approval) and per-dataset error levels; with those it is days, not weeks.
3. **Is it trivial?** The bias direction is a known result. Its *size* for this estimator at realistic error levels is not trivial, and is the only thing that would decide anything.
4. **Value to the owner.** Moderate. It is a clean example of the platform's recurring lesson (a striking pattern that may be the estimator's) and the answer would be a number either way. But it does not touch any wiki entry or owner conjecture.
5. **Drift risk: medium.** The 3/4 confusion above, and the temptation to treat "my five-minute script reproduces their headline" as a refutation. It is not one until their own code and real error levels are used.

## 4. Verdict

**FOLD (`answered`) for the census version.** Counting error in GPDD-type series biases θ toward sublinearity (Barker & Sibly 2008; Doncaster 2008); the state-space refit is Knape & de Valpine 2012; and Hatton's own co-authors now concede the GPDD bias and have moved to laboratory curves (Mazzarisi et al. 2025–26).

**Residue, optional: RE-SCOPE to a narrow check.** "Does the Mazzarisi et al. laboratory-curve result survive observation error on measured density at the error levels of their own datasets?" Their robustness tests omit it, and the gate check above suggests it could matter. Doable at home in days with their public data and code, but the field is active and a reviewer or the Orr–Letten group may do it first. **Not started; would need a pre-registration and the owner's approval for the data download.** Otherwise a watch item: the published version of Mazzarisi et al.

**Labels.** The census verdict is Supported (abstract level for the older papers; the preprint and the *PLOS Biology* paper read in full). The gate-check numbers are Speculative. No wiki entry mentions Hatton, the θ-logistic or density dependence, so no wiki entries are affected and no labels change.
