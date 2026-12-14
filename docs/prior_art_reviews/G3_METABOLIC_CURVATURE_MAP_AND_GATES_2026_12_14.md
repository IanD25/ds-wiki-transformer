# G3: metabolic-scaling curvature, literature map and gates (2026-12-14)

**Owner request:** "start G3, the metabolic scaling literature map". Origin: `SEMANTIC_GAP_SCAN_2026_12_14.md` G3.

Mode A, read-only: nothing was written to the wiki databases.

**Method:**
- Two parallel readers: (A) mechanisms and their slope ranges; (B) whether the curvature is real.
- The main session re-checked:
  - every computed slope (recomputed in Python from the published coefficients);
  - the Kolokotrones coefficients (PDF text, Table 1);
  - Zhao's fitted values (arXiv text);
  - Griebeler & Werner's text and their AICc table (Europe PMC full text, PMC5167101).
- Every DOI was checked on Crossref by the readers.

## 1. The question, in plain words

Mammalian basal metabolic rate bends upward on a log–log plot: the local slope rises with body size. Is that bend real, which published mechanisms reproduce it, and does the wiki's two-process "λ" formula (H5) add anything?

## 2. Is the bend real?

| Source | Data and method | Finding | Read |
|---|---|---|---|
| Kolokotrones et al. 2010, *Nature* 464:753 | 637 spp. (McNab); 447 spp. with body temperature; tests on P(b₂), residuals and higher-order terms | Convex; local slope 0.57 → 0.87 (temperature-corrected) | full |
| Clarke, Rothery & Isaac 2010, *J. Anim. Ecol.* 79:610 | Mammal BMR, mass plus body temperature | "the best fit model was quadratic" (independent, same year) | abstract |
| Bueno & López-Urrutia 2014, *Front. Ecol. Evol.* 2:61 | 746 spp., PGLS on a full phylogeny | Convex: b₂ = +0.0066, p = 0.0006; field metabolic rate and lifespan also convex | full |
| Hudson, Isaac & Reuman 2013, *J. Anim. Ecol.* 82:1009 | *Field* metabolic rate, 133 spp.; mixed models | Mammal FMR looks convex but fits best as linear plus a higher aquatic intercept; authors say "not real … in the sense that it can be explained best by linear models" | full |
| Packard 2015, 2017 (*J. Exp. Zool. A*) | McNab data, nonlinear fits on the arithmetic scale | Accepts that the log-scale bend has been "repeatedly documented"; argues it is M^0.75 plus a positive intercept, so the *variable exponent* reading is an artefact | abstract |
| Griebeler & Werner 2016, *Ecol. Evol.* 6:8352 | 519 spp. (Sieg 2009); OLS/PGLS ± temperature; AICc | Linear preferred in most orders; all-mammal PGLS+T: quadratic ΔAICc = 32.9 behind linear (Table 2) ✔ | full ✔ |
| Uyeda et al. 2017, *Am. Nat.* 190:185 | Bayesian shift models across vertebrates | A quadratic term explains some variation; shifts between clades dominate | abstract |
| Ballesteros et al. 2018, *Sci. Rep.* 8:1448 | McNab mammals | aM + bM^{2/3} fits "as good as" the quadratic with two parameters | full |
| Reviews: Glazier 2022 (*Proc. R. Soc. B*), Harrison 2018, Ilker et al. 2026 (arXiv) | — | No universal exponent; curvature treated as possible, not settled | mixed |

**Assessment (Supported):** the bend in *pooled* mammal BMR is robust. It is found independently three times, and even Packard concedes it. The *functional form* is underdetermined: a log-quadratic (Kolokotrones), M^0.75 plus a constant (Packard) and aM + bM^{2/3} (Ballesteros) fit the same ~640 species about equally. Within orders the bend mostly disappears, which is consistent with differences between clades (Uyeda; Hudson's intercepts). "Contested" stays the right label for C1; "robust in shape, unresolved in form and cause" is more precise.

**The Griebeler problem (two findings).**
1. **Their charge misdescribes Kolokotrones.** They write "Kolokotrones et al. (2010) applied R² for model selection, which is incorrect when comparing linear and nonlinear models" ✔. Kolokotrones selected on P(b₂), residual plots and higher-order tests, and used R² only as an effect size. Griebeler also credits the 0.958 → 0.961 figures to the Sieg dataset; Kolokotrones reported them on McNab's.
2. **Their AICc comparison looks invalid (Speculative, but strong).**
   - The quadratic model contains the linear one. Under maximum likelihood, adding one parameter cannot raise AICc by more than about 2.
   - Yet Table 2 has the quadratic 32.9 behind the linear model (PGLS+T), and about 160 behind in the plain PGLS row (198.0 vs 37.8) ✔. Those gaps are impossible for nested models fitted by ML.
   - The likely cause is REML fitting (the default in `nlme::gls`, which they cite), under which AIC cannot compare models with different fixed effects. The paper does not say which was used ✔.
   - Until their code is checked, their curvature rejection should not be relied on.

## 3. Which mechanisms reproduce it?

Reference: Kolokotrones' fit gives slope 0.57 at about 3.6 g and 0.87 at about 460 kg ✔. On the uncorrected data used by Zhao and Ballesteros: 0.56–0.96 over 2.2 g to 3.22 t.

| Model | Form | Local slope it produces | Reaches the low end? | Reaches the high end? |
|---|---|---|---|---|
| WBE finite-size (Savage et al. 2008; Kolokotrones Eq. 5) | M = c₀B + c₁B^{4/3} | **Concave**, the wrong sign (Savage: "opposite to what we observe") | — | — |
| DEB (Maino et al. 2014) | Structure + reserve | **Concave**: about 0.915 at small mass → 0.767 at large | — | — |
| Kolokotrones PT variant (modified WBE) | Transition a fixed fraction of levels from the heart | Convex; fits "nearly as well as the quadratic"; range in the SI (not read) | unknown | unknown |
| Kolokotrones FH variant | Fixed number of levels | Convex but fits "almost as poorly as the original WBE" | — | — |
| Ballesteros et al. 2018 | aM + bM^{2/3} | Convex, bounded to [2/3, 1]: **0.675 (2.2 g), 0.72 (1 kg), 0.87 (460 kg)** ✔ | **No** (floor 2/3) | Yes |
| Glazier (metabolic-level boundaries) | Qualitative | ~2/3 for small → ≥ 3/4 for large | No | not quantified |
| Zhao 2015 (arXiv only; PNAS-rejected) | αM^x / ln(M/β) | slope = x − 1/ln(M/β); with x = 0.868, β = 0.34 g: **0.33 (2.2 g), 0.74 (1 kg), 0.81 (3.22 t)** ✔ | overshoots | No |
| Banavar et al. 2010 (PNAS) | Velocity scaling | One exponent between 2/3 and 3/4; no curvature | No | No |
| **Wiki H5** (λ interpolation) | λ·¾ + (1−λ)·⅔ | 0.667–0.75 | **No** | **No** |

**Assessment (Supported):**
- No published mechanism is shown to reproduce 0.57–0.87.
- Half the candidates bend the wrong way.
- The surface-plus-volume sum (Ballesteros, Glazier) matches the shape and the top end with two parameters, but has a floor of 2/3.
- The 0.57 end is an extrapolation at the edge of the data. Kolokotrones' own small-mass windows are consistent with 2/3, so the floor may not be a problem.
- **H5 adds nothing.** It is Ballesteros's form with the M¹ term replaced by M^{3/4}, giving a narrower range that reaches neither end, and it supplies no mechanism for λ(M). The two-term structure was already flagged as a restatement of West et al. 2003.

## 4. Gates

**Gate 1 (prior art): answered in parts. FOLD (`found-under-other-vocabulary`).**
- Whether the bend is real: answered for the shape (Supported); open for form and cause.
- Which mechanisms reproduce it: mapped above. No mechanism is shown to cover the full range, but the surface-plus-volume sum covers the shape.
- Whether a two-process λ adds anything: no. It is a narrower special case of Ballesteros 2018, which is already anchored on H5.

**Gate 2 (worth asking, for the open residue: "which functional form and mechanism is true?").**
1. **Triviality:** not trivial, but the three forms are known to fit the existing data equally.
2. **Absence:** not absent. Actively debated (e) and limited by data (few very large mammals).
3. **Well-posed:** yes, in the narrow form "which of three published forms fits better at large mass".
4. **Expert view:** "The data can't distinguish them; you need more large-mammal BMR or a within-clade design."
5. **Should we ask it?** Neither answer changes a wiki label. It is decidable only with new large-mass data.

Verdict: **DROP in-house** (`undecidable-with-obtainable-data`). It is a watch item; resume if a new large-mammal BMR compilation or a published re-fit of Griebeler with ML appears.

## 5. Wiki corrections — APPLIED 2026-12-14

Owner: "Yes, apply them". Applied by `scripts/migrations/g3_curvature_corrections_2026_12_14.py` (`gsw-g3-curvature-2026-12-14`):
- 2 banners (C1 What's Established; H5 What The Math Says);
- 4 C1 anchors (titles Crossref-checked);
- 2 calibration rows, labels unchanged.

All 587 tests pass. The list below is the original proposal.


1. **C1 replication table:**
   - add rows for Clarke, Rothery & Isaac 2010 and Bueno & López-Urrutia 2014 (positive replications);
   - Hudson row: *field* metabolic rate, with the authors' qualifier;
   - Packard row: disputes the variable exponent, not the bend;
   - Griebeler row: the quote is accurate, but the charge misdescribes Kolokotrones, and the AICc gaps are impossible for nested ML fits (likely REML; Speculative).
2. **C1 summary line:** "Bend robust in pooled mammal BMR (three independent analyses); functional form and cause unresolved; mostly absent within orders."
3. **H5 banner:** the λ interpolation is a narrower special case of Ballesteros 2018 and cannot reach the observed range (0.667–0.75 vs 0.57–0.87). The curvature has no in-wiki mechanism.
4. **Anchors on C1:**
   - Clarke 2010, Bueno 2014 and Uyeda 2017 (`cites`; medium, since partly abstract-only);
   - Griebeler 2016 (`contradicts`, with the AICc caveat in the notes; high, read in full).

## Sources

DOIs as listed by the readers, all Crossref-checked:
- Kolokotrones 10.1038/nature08920
- Clarke 2010 10.1111/j.1365-2656.2010.01672.x
- Bueno 2014 10.3389/fevo.2014.00061
- Hudson 2013 10.1111/1365-2656.12086
- Packard 2015 10.1002/jez.1946; Packard 2017 10.1002/jez.2129
- Griebeler 2016 10.1002/ece3.2555
- Uyeda 2017 10.1086/692326
- Ballesteros 2018 10.1038/s41598-018-19853-6
- Savage 2008 10.1371/journal.pcbi.1000171
- Maino 2014 10.1111/1365-2656.12085
- Banavar 2010 10.1073/pnas.1009974107
- Glazier 2022 10.1098/rspb.2022.1605
- Zhao 2015 arXiv:1509.08912
