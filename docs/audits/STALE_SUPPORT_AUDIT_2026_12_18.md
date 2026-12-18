# Stale-support audit — 2026-12-18

**Mode A (wiki diagnostics).** Read-only: no wiki writes, no labels changed. The rules below were written **before** the audit was run, so that the results cannot shape the definition. Any change made after seeing results is listed under "Deviations".

## Question

Which wiki entries rest on something that has since been falsified, retired, downgraded or corrected, but whose own text has never caught up?

**Why it matters:** this is the charter's worst failure mode in its most mechanical form. A claim can look grounded because it cites something in the wiki, after that something has quietly stopped supporting it.

## Rules (fixed before running)

### 1. Support edges — "D relies on B"

| Source of the edge | Direction |
|---|---|
| `links`, type `derives from` (source is derived from target) | D = source, B = target |
| `links`, type `implements` (source is the method target uses) | D = target, B = source |
| `links`, type `tests` (source gives evidence for or against target) | D = target, B = source |
| `conjectures.depends_on` | D = the conjecture, B = each entry ID it lists |

Other link types (`couples to`, `analogous to`, `generalizes`, `constrains`, `predicts for`, `tensions with`, `disambiguates from`) are not support and are left out. Glossary entries are left out on both ends.

### 2. Weakened bases — what happened to B, and when

Strongest first; B takes the most recent event of its strongest kind.

- **Strong:**
  - latest status (`claim_status_latest`) is Falsified or Retired; date = that calibration row;
  - downgraded: the latest label ranks below an earlier label for the same entity (Established > Supported > Speculative), or the entity carries a `DOWNGRADED` banner; date = the latest such event.
- **Correction:** B's text carries a dated banner headed `CORRECTION`, `CITATION CORRECTED`, `RETIRED AS A QUANTITY`, `SCOPE CAVEAT`, `CONFLATION RECORDED`, `REFRAMED` or `CURRENT STATUS`; date = the latest such banner.

### 3. Acknowledged or stale

D **acknowledges** B's weakening if either:
- (a) D's text (all sections, plus conjecture fields for a conjecture) contains B's ID within 400 characters of a weakening word (`falsif`, `retire`, `withdr`, `downgrad`, `fold`, `correct`, `supersed`, `parked`, `vacuous`, `restatement`, `banner`); or
- (b) D carries a dated banner, dated on or after B's weakening date, whose paragraph mentions B's ID.

Otherwise D is a **stale-support candidate**.

### 4. Review

Every strong-kind candidate is read by hand and classified:
- **stale:** D's text repeats or relies on the weakened content;
- **harmless:** the edge doesn't use the weakened part, or D already says it some other way;
- **moot:** D is itself Falsified or Retired.

Correction-kind candidates are counted and sampled, not all read, unless there are 30 or fewer.

Nothing gets fixed in this pass: fixes are proposed to the owner.

## Outputs

- `scripts/audits/stale_support_audit.py`: the audit; it also exports the graph for the visualization.
- `data/reports/stale_support_2026_12/`: `candidates.json`, `graph.json`.
- This note: results, review and deviations, added below after the run.

---

## Results (run 2026-12-18)

**Counts:**
- 416 support edges.
- 79 weakened bases: 13 strong, 66 correction-only.
- 140 edges point onto a weakened basis. Of those, 38 are acknowledged in the dependent's text, leaving **102 candidates**:
  - **11 strong;**
  - **91 correction-kind.**

### Strong candidates (all 11 read)

| Dependent | Relies on | What happened to the basis | Verdict |
|---|---|---|---|
| X0_FIM_Regimes | P2, P6, P7, P8, P11, P12 | Falsified or Retired | **stale** (see below) |
| X0_FIM_Regimes | P5 | Downgraded to Speculative | **stale**: P5 is called "the measurement foundation of the X0 three-state classifier" |
| P18, P19, P20 | P5 | Downgraded to Speculative | **harmless**: their evidence is AlphaEntropy backtests of a participation ratio, which P5's downgrade (torus rank = d is a textbook location-family fact) does not touch |
| P17 | P5 | Downgraded to Speculative | **harmless, low stakes**: P17 is already Speculative (high risk), and its D_eff = k bridge does not use the torus result |

### Correction-kind candidates (91; 15 sampled with seed 20261218)

| Verdict | Count | Cases |
|---|---|---|
| Harmless | 9 | the dependent cites a part the correction did not touch: IT03←IT05, IT03←INFO1, INFO2←INFO1, BIO19←INFO4, BIO5←INFO4, P20←B5, RD2←TD3, FM4←X1, GT01←HB02 |
| Moot | 2 | the dependent is itself Falsified: P8←T5, P11←C2 |
| X0 hub | 3 | X0←P10, X0←P15, X0←P20: the same finding as above |
| Possible | 1 | P22←IT06: P22's "lockout" mechanism leans on Crooks suppression, and IT06's correction (a) concerns how Crooks and Jarzynski relate to the Δs_tot fluctuation theorem. P22 needs reading; it is Speculative already |

Across all 91: 13 have X0 as the dependent, and 5 have a dependent that is Falsified or Retired. The correction-kind test is **mostly noise**. Corrections in this wiki are local, so a dependent that cites an entry usually cites an untouched part of it. This tier is not worth a full read; the strong tier is.

### The main finding: X0_FIM_Regimes

X0, "Three Information-Geometric States (FIM Regime Classification)", has the following properties:
- wiki status **`established`**;
- **zero external anchors**; it is an internal construction (owner-aware);
- 23 links: it is the hub that 19 of the 23 conjectures link to with `implements`.

Its text says the three regimes "classify any correlated system" and lists them as "**Validated in**: 2D Ising …, 3D Ising …, Potts q = 5 / q = 10 (1st-order transitions) … confirmed for rank and η observables".

Since that text was written:
- the **rank and η observables** behind those validations were reduction-tested: CCA-2 Retired (forced by definition), CCA-1c and CCA-1b magnitude Retired (folded into Wu 1982 and latent heat), CCA-1 and CCA-1b scaling Falsified;
- the **measurement foundation**, P5, was downgraded to Speculative;
- **six of its listed instances** are Falsified or Retired: P2, P6, P7, P8, P11, P12;
- STAT3 (the CCA class) was downgraded to Speculative.

None of this appears in X0's text. X0 also contains live trading-system production details (AlphaEntropy V28.x). That is outside the wiki's scope and is private material sitting in a public repo.

**This is a clean example of the charter's worst failure mode.** An entry marked `established` in the wiki's own status field rests on a validation record that the wiki has since dismantled. Every conjecture that `implements` X0 inherits an apparently established frame.

**Not covered by the rules:** the CCA claim IDs (CCA-1, -1b, -1c, -2) are not graph nodes, so the audit could not see X0's dependence on them. They were found by reading X0. This is a gap in the rules, not a deviation, and it is noted for any re-run.

### Proposed fixes (owner decision; nothing applied)

1. **X0:**
   - add a dated banner listing the weakening above;
   - change its wiki status from `established` to `conjectured` (it has no anchors and its validation was retired), and add a calibration row recording the change — that is a label change, so the owner's call;
   - decide whether the AlphaEntropy production details stay in a public entry.
2. **P22:** read it against IT06's correction (a).
3. **Rules:** add claim IDs that are not entries (CCA-*) as nodes, linked through STAT3 and X0, if the audit is re-run.

## Deviations

None from the rules. The CCA gap above was found during the hand review of X0, and is reported, not folded into the counts.

## Fix applied (2026-12-18, owner-approved: "Yes, fix X0")

Migration `scripts/migrations/x0_stale_support_correction_2026_12_18.py`, audit_ref `gsw-stale-support-audit-2026-12-18`:
- X0's Overview has a dated CORRECTION banner listing the withdrawn support (CCA reductions, P5, P2/P6/P7/P8/P11/P12). Pattern tag `contradicted-by-own-tests`.
- Wiki status `established` → `conjectured`; confidence "Tier 1 (Phase 2 validated on Ising/Potts)" → "Tier 3 ‡_p (Phase 2 validation retired …)".
- New calibration row: X0 is now tracked as a claim (Speculative). Claim counts go from 47 to 48 (Speculative 25 → 26).
- **Not done:** fix 1c (the AlphaEntropy production details in a public entry) is still the owner's decision; fix 2 (read P22) not started.

The audit outputs in `data/reports/stale_support_2026_12/` and the map in `docs/viz/` are the **pre-fix snapshot** and are kept as the record. A re-run of the audit would now find X0's links acknowledged by the banner (rule 3b).
