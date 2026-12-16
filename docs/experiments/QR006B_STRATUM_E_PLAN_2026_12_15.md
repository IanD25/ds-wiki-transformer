# QR-006b stratum E: real tipping data, draft plan (2026-12-15)

**Status: FROZEN 2026-12-15 (owner: "Freeze and run"), tag `qr006b-stratumE-frozen`.** The design (§4, made exact) and the predictions (§5) are deviation D4 in the pre-registration's §11, which governs where the two differ. Step 0 passed (§9).

**Owner request:** "plan the stratum E real-data test". Context: the 2026-12-15 side-chat direction (favour work we can compute here, whose result could come out either way), which suggested stratum E as the first pick.

## 0. In plain words

QR-006b asked whether information-theory warning signs (mutual information, entropies, the Fisher index and others) warn of a tipping point better than the classical ones (autocorrelation, variance and others). On simulated data the answer was **NO** in every stratum that could be decided (Supported, 2026-10-19).

Stratum E runs the same frozen indicators on **real** transitions, the three records Bury et al. 2021 used:
- oxygen collapses in ancient Mediterranean sediments;
- a lab thermoacoustic tube tipping into loud oscillation;
- seven abrupt climate shifts in the geological record.

The pre-registration made E **descriptive only** (§2.1; amendment A16): it is reported, never decisive. This plan keeps that, and says why it has to.

## 1. What the pre-registration already fixed

- E uses the **frozen** preprocessing and indicators (§3, §4: I1, I3–I6 and B1–B12; transfer entropy I2 is multivariate only and drops out).
- E's nulls follow Bury's `test_empirical` scripts (A16, code read in October):
  - AR(1) nulls fitted to the first 20% for anoxia and paleoclimate;
  - real fixed-voltage segments for the thermoacoustic tube.
- **Any E-specific choice is logged in §11 before E's results are opened** (A16). Section 4 of this plan is that list, in draft. On approval it becomes deviation D4, committed and tagged before any E series is scored.

## 2. The data (Bury et al. 2021, *PNAS*, Materials and Methods; read 2026-12-15 from the PMC full text)

| Record | Transitions | Nulls (Bury) | Length analysed | Notes |
|---|---|---|---|---|
| **Anoxia** (Mediterranean sapropels; Hennekam et al. 2020) | 26 series = **8 anoxic events** × 3 cores × 2 proxies (Mo, U); some events appear in several cores | AR(1) fitted to the first 20%; same length | 10 ky before each transition; ~10–50 y resolution | Not 26 independent cases: about 8 |
| **Thermoacoustic** (Rijke tube; Pavithran / Sujith lab) | **19** voltage ramps, 2 to 24,000 mV/s | **20** real segments: 2 random 1,500-point pieces from each of 10 fixed-voltage runs | 1,500 points before the transition, at 2 kHz | Subcritical Hopf; transition times picked by eye; one rig |
| **Paleoclimate** (Dakos et al. 2008's set, minus North African desertification) | **7** | 70 AR(1) nulls (10 per series), fitted to the first 20% of residuals | per Dakos 2008, linear interpolation | Per-series detrending bandwidths |

**What would be downloaded** (needs the owner's OK; nothing fetched yet). Only the data and Bury's scripts for these three records, by sparse checkout of the repository already cloned at `external/bury2021/` (git-ignored; pinned commit `d56b5df`), with sizes from the GitHub tree API:
- `test_empirical/anoxia/`: the data files, AR(1) nulls, Kendall-τ and ROC tables and scripts, about **3.0 MB** (the `df_ews_*` rolling-indicator tables left out);
- `test_empirical/paleoclimate/`: raw records (Cariaco, deMenocal, Vostok deuterium, GISP2, Tripati), transition table, Kendall-τ and ROC tables, scripts, about **2.7 MB**;
- `test_empirical/thermoacoustic/`: the processed transition and null series and the property table, Kendall-τ and ROC tables, scripts, about **7.8 MB**. The raw experiment files (about 300 MB) are **not** needed.

Total about **13.5 MB**. Licence: the repository's README declares CC BY-NC-SA 4.0. Personal non-commercial use is compatible; nothing is copied into this repo (§2.6). Original sources (PANGAEA 923197, NOAA WDC) are recorded in `external/README`.

## 3. Why E can only be descriptive (the honest limits)

1. **Tiny effective sample.** About 8 independent events (anoxia), 7 (paleoclimate) and 19 runs on one rig (thermoacoustic). The simulated strata had 800 + 800 per stratum. Here a single AUC has a standard error of roughly 0.1, so the benchmark's minimum effect (ΔAUC 0.05) **cannot be detected**. Uncertainty is bootstrapped by event (cluster bootstrap), not by series.
2. **Selection favours the classical indicators.** Bury chose these records *because* they "have been previously argued to show critical slowing down", which was judged with variance and autocorrelation. So the test is tilted towards the baselines: a loss by the information indicators is partly expected; a win would be notable. (This is the selection bias of EWS4: Boettiger & Hastings 2012.)
3. **AR(1) nulls are weak.** They are stationary, Gaussian and linear. Any indicator that trends on real records for reasons unrelated to tipping (sampling-resolution changes in sediment cores, slow climate drift) beats them. Real data are not Gaussian, so measures sensitive to the shape of the distribution can look good for the wrong reason. Hence the second null type in §4.
4. **The thermoacoustic transitions were picked by eye,** with the record in hand, and the fastest ramps (up to 24,000 mV/s) may be closer to rate-induced tipping than to a slow approach.
5. **Mixed regimes.** Real records mix the simulated strata's regimes (noise type, nonlinearity, rate), so E cannot be mapped to any one of them.

## 4. Design (draft of deviation D4)

**Step 0, fidelity check (must pass before Step 1).** Recompute Bury's own classical results (variance and lag-1 autocorrelation, Kendall τ, ROC) with Bury's per-record settings, and compare with the ROC tables in his repository.
- *Pass:* our AUCs match his to ±0.01 per record.
- *Fail:* stop and report; nothing else is run.
This confirms we read and process the real data as he did. Results stay closed until it passes.

**Step 1, primary analysis.**
- **Indicators and scoring as frozen:** Kendall τ of each windowed indicator over the pre-transition segment, AUC by Mann–Whitney, directions as frozen. Indicators whose direction was learned (I6, B5, B6, B12) take the direction learned on C0's calibration split, the textbook case, and are never re-learned on E. Both directions are shown for those four as a secondary.
- **Preprocessing:** the frozen QR-006b settings (Lowess span 0.20, window 0.25) on each record's segment, after Bury's resampling (interpolation for paleoclimate, none for anoxia, downsampling to 2 kHz for the tube).
- **Nulls:** Bury's, per record.
- **Score cut:** the full pre-transition segment (comparable with Bury) as headline; the 80% cut (D1) reported alongside.

**Step 2, second null (pre-declared secondary).** For every transition series, 10 **IAAFT surrogates** of its pre-transition segment: same power spectrum and same distribution of values, temporal order otherwise scrambled. Every indicator is re-scored against these. This asks the fair question: does the indicator trend more than a stationary series with the same spectrum and the same non-Gaussian values would? It removes point 3's advantage for distribution-sensitive measures.

**Step 3, sensitivity (reported, not headline).**
- Bury's per-record preprocessing (anoxia: Gaussian kernel 900 y, window 0.5; paleoclimate: Dakos's per-series bandwidths, window 0.5; tube: Lowess 0.2, window 0.5).
- No detrending.

**Reporting.**
- Per record and per null type: every indicator's AUC with a cluster-bootstrap 95% interval.
- Each information indicator's ΔAUC against **AC1 and variance** (Bury's generic pair, chosen in advance), and against the **best of all 12 baselines** (labelled optimistic, since "best" is chosen after the fact).
- **Pre-declared flag, not a decision:** an information indicator is flagged if it beats both AC1 and variance by ΔAUC ≥ 0.05 in at least 2 of the 3 records **under both null types**. A flag triggers a write-up and a check for artefacts, not a change to QR-006b's answer.

**No decision rules.** QR-006b's NO (Supported) stands whatever E shows. E can add a note: consistent, or a flagged exception worth a closer look.

## 5. Predictions (to be fixed in the freeze commit, before any run)

Frozen with D4 (drafted before Step 0 ran; unchanged by the owner):
- **Step 0 passes:** 85% (the processed series and scripts are in the repository; the risk is in reading the paleoclimate preprocessing).
- **No information indicator is flagged:** 85%. Reasons: QR-006b's NO, the selection bias towards classical indicators, and the second null.
- **Against AR(1) nulls only, at least one information indicator beats AC1 and variance in 2 of 3 records:** 30%. If that happens, the prediction is that the IAAFT null removes it (an artefact of the weak null).
- **Thermoacoustic is the record where information indicators do least badly:** 50% (high-rate sampled, oscillatory precursors, real nulls).

## 6. Effort and compute

- **New code:** a loader for the three records, Bury-mode preprocessing for Step 0, IAAFT surrogates, a cluster bootstrap, and a report. The indicator and scoring code is reused unchanged from `scripts/qr006b/`.
- **Compute:** a few CPU-minutes to under an hour (about 50 transition series, about 110 Bury nulls, about 500 IAAFT surrogates). No GPU, so no clash with the BZ runs.
- **Writing:** the results report and a dated note on QR-006b's entry in the questions log. No wiki entry changes are planned.

## 7. Steps and approvals

1. Owner approves or edits this plan.
2. Owner approves the download (§2: about 13.5 MB from GitHub, Bury's repository, CC BY-NC-SA).
3. Write the code; run Step 0 only. Report Step 0.
4. Commit §4 as deviation D4 and §5 as predictions; tag `qr006b-stratumE-frozen`.
5. Run Steps 1–3; write `QR006B_STRATUM_E_RESULTS_<date>.md`.

## 8. Later, each needing its own approval

- **O'Brien et al. 2023** (*Nat. Commun.*, lake monitoring data; from memory, to be checked): a large real-data set with a negative result for classical indicators. It would add many more events, but needs its own null design.
- **Chick-heart aggregates** (Bury et al. 2023, *Nat. Commun.* 14:6331): period-doubling transitions with repeat recordings.

## 9. Step 0 result (2026-12-15): PASS

Owner approved the plan and the download ("Approve both"). About 13 MB was fetched by sparse checkout (`external/README.md`). Code: `scripts/qr006b/stratum_e/` (`data.py` loader, `step0_fidelity.py`). Output: `data/reports/qr006b_stratum_e/step0_fidelity.json`. Only Step 0 was run; no information indicator has been computed on these records.

- **Published AUCs reproduced exactly:** all 12 (3 records × variance / lag-1 AC × late / early). The worst difference is 2 × 10⁻¹⁶, against a ±0.01 tolerance.

  | Record | Variance late / early | Lag-1 AC late / early |
  |---|---|---|
  | Anoxia | 0.899 / 0.796 | 0.594 / 0.451 |
  | Paleoclimate | 0.588 / 0.636 | 0.749 / 0.675 |
  | Thermoacoustic | 0.933 / 0.809 | 0.952 / 0.849 |

- **Bury's tau tables regenerate exactly** (difference 0), including his AR(1) and segment nulls, because his scripts fix `np.random.seed(0)`.
- **Our loader rebuilds his transition segments** to within 6 × 10⁻¹⁴.
- **One environment shim:** Bury's paleoclimate interpolation relies on pandas < 2 behaviour (interpolate numeric columns, leave an object column alone). pandas 3 raises instead. `step0_fidelity.py` restores the old behaviour for that call; his script is not edited. The loader interpolates the numeric columns explicitly, with the same result.
- **Found in Bury's code (read, not inferred):** for anoxia, the transition series are detrended with Gaussian bandwidth 0.2 (`compute_ews.py`) but the AR(1) nulls with 0.09 (`generate_nulls_ar1.py`, commented "BW used in paper = 900yr"). The paper states 900 years for both. So the transitions and nulls in his anoxia ROC were processed differently. Our Step 1 applies identical preprocessing to both classes, so this does not carry over; the Step 3 "Bury settings" sensitivity will use 0.09 for both and say so.
