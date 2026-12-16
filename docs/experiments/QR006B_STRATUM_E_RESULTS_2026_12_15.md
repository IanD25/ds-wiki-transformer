# QR-006b stratum E: results on real tipping data (2026-12-15)

**Protocol:** pre-registration §11, deviation **D4** (frozen at tag `qr006b-stratumE-frozen`, commit `e19123b`); plan `QR006B_STRATUM_E_PLAN_2026_12_15.md`. Stratum E is **descriptive only** (A16): it cannot change QR-006b's answer.
**Code:** `scripts/qr006b/stratum_e/run_e.py` (the frozen QR-006b pipeline, unchanged). **Output:** `data/reports/qr006b_stratum_e/stepE_results.json`. Per-series Kendall τ values are cached outside the repo (`external/derived/stratum_e/`), since they derive from CC BY-NC-SA data.

## 1. Answer in plain words

On three sets of real transitions (ancient ocean oxygen collapses, abrupt climate shifts, a lab tube tipping into loud oscillation), **no information-theory warning sign beat the two classic ones, autocorrelation and variance.** The pre-declared flag (beat both by at least 0.05 AUC in 2 of 3 records, under both kinds of null) was **not raised for any indicator**: under either null, no information indicator beat both classics by that margin in even one record.

The only information indicator that came close was the **Fisher index**, in the oxygen-collapse record: 0.93 against variance's 0.88. That margin vanishes against the second null (0.90 vs 0.89), and across series the Fisher index's trend tracks variance's closely (|ρ| 0.87). It is a variance copy, as it was in the simulations.

This is **consistent with QR-006b's NO** (Supported, 2026-10-19). Nothing changes in the wiki's labels.

## 2. What was run (as frozen)

| Record | Transitions | Bury nulls | IAAFT surrogates | Independent units |
|---|---|---|---|---|
| Anoxia (Mo, U; sapropels) | 26 | 26 AR(1) | 260 | 8 events |
| Paleoclimate (Dakos 2008 set) | 7 | 70 AR(1) | 70 | 7 events |
| Thermoacoustic (Rijke tube) | 19 | 20 real fixed-voltage segments | 190 | 19 ramps; 10 fixed-voltage runs |

- **Step 1:** frozen preprocessing (Lowess 0.20, window 0.25), Kendall τ over the full pre-transition segment (headline) and the 80% cut; AUC against Bury's nulls; cluster bootstrap by event, 10,000 resamples.
- **Step 2:** the same against each transition's own surrogates (its Lowess trend plus an IAAFT shuffle of its residuals: same spectrum and same values, no build-up).
- **Step 3:** Bury's own per-record settings; no detrending. Bury nulls only.
- **Learned directions** (I6, B5, B6, B12) were taken from C0, never fitted on E.

**One implementation note, logged in D4 before anything was computed:** the frozen Kramers–Moyal baselines (B10–B12) cannot run on windows under 21 points, which occurs only for the shortest paleoclimate series (98 points) at the 80% cut. There they count as undefined (ties, A20). No information indicator is affected.

**One bug fixed after the run, before any result was read:** the summary code dropped a ΔAUC label when AC1 or variance was itself the best baseline, and crashed. Only the labelling changed; the τ values were reused.

## 3. Headline results (full segment; AUC with 95% cluster-bootstrap interval)

ΔAUC is the information indicator's AUC minus AC1's (B1) or variance's (B3). **Bold** marks the best information indicator in each record.

### Anoxia (8 events)

| Indicator | Bury null AUC | Δ vs AC1 | Δ vs variance | IAAFT AUC | Δ vs variance (IAAFT) |
|---|---|---|---|---|---|
| AC1 (B1) | 0.65 [0.44, 0.81] | | | 0.63 | |
| Variance (B3) | 0.88 [0.74, 0.98] | | | 0.89 | |
| I1 lagged MI | 0.48 | −0.17 | −0.40 | 0.52 | −0.37 |
| I3 permutation entropy | 0.49 | −0.16 | −0.39 | 0.55 | −0.34 |
| I4 sample entropy | 0.62 | −0.03 | −0.26 | 0.56 | −0.34 |
| **I5 Fisher index** | **0.93 [0.80, 1.00]** | +0.28 [0.17, 0.39] | **+0.05 [−0.01, 0.09]** (0.047) | 0.90 | +0.00 [−0.04, 0.05] |
| I6 RPDE | 0.46 | −0.19 | −0.42 | 0.56 | −0.33 |

The Fisher index beats AC1 but only ties variance; the 0.047 margin rounds to 0.05 but is below the threshold, and it disappears under the surrogate null.

### Paleoclimate (7 events)

| Indicator | Bury null AUC | Δ vs AC1 | Δ vs variance | IAAFT AUC | Δ vs AC1 (IAAFT) |
|---|---|---|---|---|---|
| AC1 (B1) | 0.64 [0.46, 0.81] | | | 0.66 | |
| Variance (B3) | 0.40 [0.16, 0.63] | | | 0.44 | |
| I1 lagged MI | 0.59 | −0.05 | +0.19 | 0.57 | −0.09 |
| **I3 permutation entropy** | **0.60** | −0.03 | +0.20 | **0.65** | −0.01 |
| I4 sample entropy | 0.60 | −0.04 | +0.20 | 0.63 | −0.03 |
| I5 Fisher index | 0.49 | −0.15 | +0.09 | 0.47 | −0.19 |
| I6 RPDE | 0.48 | −0.16 | +0.08 | 0.50 | −0.16 |

Variance does badly on this record (0.40), so several information indicators beat it; none beats AC1. Every interval is wide (7 events).

### Thermoacoustic (19 ramps)

| Indicator | Bury null AUC | Δ vs AC1 | Δ vs variance | IAAFT AUC | Δ vs AC1 (IAAFT) |
|---|---|---|---|---|---|
| AC1 (B1) | 0.98 [0.93, 1.00] | | | 0.97 | |
| Variance (B3) | 0.94 [0.83, 1.00] | | | 0.93 | |
| I1 lagged MI | 0.45 | −0.53 | −0.49 | 0.42 | −0.54 |
| I3 permutation entropy | 0.57 | −0.41 | −0.37 | 0.55 | −0.42 |
| I4 sample entropy | 0.47 | −0.51 | −0.47 | 0.60 | −0.37 |
| **I5 Fisher index** | **0.91 [0.80, 0.99]** | −0.07 | −0.03 | **0.78** | −0.19 |
| I6 RPDE | 0.27 (0.73 reversed) | −0.71 | −0.67 | 0.30 | −0.66 |

The tube is the classic indicators' best case (AC1 0.98). The information indicators other than the Fisher index sit near or below chance. RPDE's direction learned on C0 is wrong for this record, but even reversed (0.73–0.78) it loses to AC1 by 0.2.

## 4. Secondary results

- **80% cut (D1).** Same picture. Anoxia: AC1 falls to 0.45, so most information indicators beat AC1, but none beats variance (0.82); the Fisher index ties it (−0.01). Paleoclimate: best baseline is bimodality (B7, 0.82); lagged MI beats AC1 by +0.05 [−0.03, 0.12] and variance by +0.12, in this one record only, and trails bimodality by 0.23. Thermoacoustic: every information indicator loses to AC1 (0.89) by at least 0.08.
- **Bury's own settings (Step 3a).** Anoxia: the Fisher index 0.87 vs variance 0.92. Paleoclimate: AC1 rises to 0.84; lagged MI reaches 0.82, a near-copy of AC1 on this record (trend correlation ρ = +0.82, exploratory). Thermoacoustic: unchanged.
- **No detrending (Step 3b).** The only margin above 0.05 against variance: the Fisher index in anoxia, +0.08 [0.02, 0.16]; it still needs a second record, and gets none. Paleoclimate: sample entropy beats AC1 by +0.11 [−0.02, 0.26] in one record only.
- **Best of the 12 baselines (optimistic).** It is variance (anoxia), bimodality B7 (paleoclimate) or AC1 (tube); every information indicator is below it under both nulls, except the Fisher index tying variance in anoxia (+0.05 Bury, +0.00 IAAFT).
- **Undefined values.** Sample entropy is undefined on 2% of paleoclimate series (the shortest record); counted as ties.

## 5. Why the Fisher index tracks variance here too (exploratory, not pre-registered)

Across all series of each record, the Spearman correlation between the Fisher index's Kendall τ and variance's is −0.87 (anoxia), −0.77 (paleoclimate) and −0.85 (thermoacoustic); the sign is negative because the Fisher index falls as variance rises. Its margins over AC1 in anoxia are variance's margins. Lagged MI tracks AC1 in paleoclimate (+0.82) but not in the other two records. These match the near-copy reading in the QR-006b confirmatory report.

## 6. Predictions (frozen with D4)

| Prediction | Probability | Outcome |
|---|---|---|
| Step 0 passes | 85% | **Right** (exact reproduction) |
| No information indicator flagged | 85% | **Right** |
| Against Bury's nulls only, some information indicator beats AC1 and variance by ≥ 0.05 in 2 of 3 records | 30% | **Did not happen** (no record qualified for any indicator) |
| Thermoacoustic is where information indicators do least badly | 50% | **Wrong.** It was where they did worst (best margin −0.07 over the better of AC1 and variance). Anoxia was least bad (+0.05, the Fisher index). |

How the last one was scored: the record with the largest best-information-indicator margin over the better of AC1 and variance, headline score, Bury nulls. This reading was fixed in the code before the run, but not in D4. Under the IAAFT null the ranking is the same.

## 7. What this does and does not show

- **Does:** on the three real records the field uses as its standard test, the frozen information indicators add nothing over autocorrelation and variance, with both a weak null and a fair one. This extends QR-006b's NO from simulation to real data, descriptively.
- **Does not:** decide anything. Effective samples are tiny (8, 7, 19), intervals are wide (±0.15–0.25), and the records were chosen because classic indicators worked on them (selection bias, EWS4), so the test leans towards the baselines. A different window, detrending or scoring band could move single AUCs by 0.1 or more (compare §3 and §4).
- **Agreement with Bury.** Our AC1 and variance AUCs differ from Bury's published ones (e.g. paleoclimate AC1 0.64 here, 0.75 late band in his paper) because the frozen pipeline scores τ over the whole segment with a 25% window; Bury scores τ at ten time points in a band with a 50% window. Step 0 reproduced his numbers exactly with his method.

## 8. Status

- QR-006b stays **NO in all decidable regimes (Supported)**. Stratum E: **consistent with NO, descriptive.**
- No wiki entry or calibration row changes. A dated note goes on QR-006b in the questions log.
- Remaining QR-006b sensitivities (§5.7 detrending, buffer 50, observation noise, Null-B on the simulated strata) are still not run.
