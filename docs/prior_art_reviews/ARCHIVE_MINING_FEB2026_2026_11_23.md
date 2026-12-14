# Pre-wiki archive mining: the Feb 2026 "Daily Folders" (2026-11-23)

**Mode A.** This is a read-only review of the owner's pre-wiki work: `Google Drive/1.a.Work Outputs/Daily Folders/`, 2.1.26 to 2.10.26. **Nothing in the wiki was changed.** Every prior-art item below comes from reader recall. **None was searched or verified.** Each idea in §3 must pass Gate 1 (prior art) and Gate 2 (worth asking) before it enters the Questions Raised Log.

Method: five parallel readers each took one document family and extracted candidate ideas, with locations. Each idea got a one-sentence plain statement, a kind label, and red flags. I then checked the candidates against the wiki's conjectures, entries and `claim_status_latest`, and verified two findings myself (§4).

---

## 0. Bottom line

- **No new physics.** Nothing in the archive is a new physical result. Across the three DS 2.3 case studies, **no number was predicted in advance and then compared with data.** Every fitted quantity is back-solved or chosen: urban D values, θ = 0.9, α = 0.5, γ, λ.
- **The useful material is in physiology and in method, not in the dimensional-scaling core.** The best leads are mitochondrial oxygen handling (reperfusion rate, ROS temperature dependence), constraint-binding analysis restated as metabolic control analysis, and a few portable predictions such as skewness at hard limits.
- **The dimensional core is already in the wiki and already tested.** That is Ω_D, D_eff as Fisher rank, α = D/(D+1), and redshift as a dimension gradient; it became P1–P23, and most of it is Falsified, Retired or Speculative. Mining it found no idea the audits missed. It did find **three live wiki errors** (§4).
- **Several of the owner's later threads start here:**
  - the "complexity tax", borrowed from Tainter in Appendix F4 (2.1.26), which became QR-009;
  - the confidence tiers, which became the wiki's calibration labels;
  - the regime specification standard, which became the entry template;
  - the source ledger and pre-registered kill conditions, which became the gates.

## 1. What is in the archive

| Folder | Content | Notes |
|---|---|---|
| 2.1.26 | "Universal Scaling & Viability Framework": laws typed A–F, a three-phase technology-trend model | Earliest layer, before Ω_D and D_eff. The three "updated" PDFs are change-only documents with "[Previous content retained]" gaps. `special_irrationals.md` is a 16-row table of constants with no claims attached. |
| 2.2.26, 2.7.26 | Constant Scales 1.1 / 1.1.2; "Regime Interactions and Law Echoes" (1.2.1, PDF) | The echoes PDF has no reference list, only source tags such as "Grokipedia" and "Fiveable". The 1.1.2 file is labelled 1.2 inside. |
| 2.4.26 | Constant Scales 1.2 (a PDF misnamed `…Ap B FW Update.md`); CS 1.2.2 Complete Framework; the mitochondrial oxygen framework; the ln(2) bridge | The CS 1.2.2 PDF is byte-identical in 2.4 and 2.7, and its maths `.md` is the same document. |
| 2.7.26 | DS 2.n drafts; ln(2) md; "Deep Literature Review Methodology" | **Mislabelled:** both "methodology" files are a report titled *Bioenergetic Chronometry*. |
| 2.9.26 | DS 2.x Verification Program (gates G1–G7); Source Search Prompt | The Verification Program flags several of its own foundations as unfindable or non-peer-reviewed. |
| 2.10.26 | DS 2.0 to 2.3 "Active" versions | The latest versions. They differ from 2.7 mainly by removing the CS lineage, adding the S1–S4 classes, the "dual-Arrhenius" corridor, and adding an unchecked novelty claim to the Executive Summary. |

## 2. Patterns worth recording (drift sources, not ideas)

1. **A mandatory "Thermodynamic Connection" field generated filler.** The CS template required a thermodynamic story for every law. That produced "short wavelengths thermalize faster" for Rayleigh scattering, "entropy production in traffic" for urban scaling, and "minimizes energy per bit" for Stevens' law. This is a documented origin of the thermodynamics-first drift the October corrections had to remove (`landauer-scope-overreach`).
2. **Landauer charged to non-erasures**, the same error in three places:
   - the ln(2) note's Brillouin passage: "gaining 1 bit … requires … k_B ln 2";
   - the CS 1.2 list of irreversible operations, which includes measurement;
   - the Koomey endpoint. Its arithmetic is also inconsistent: 10⁴ is about 13 doublings, not "~20", and the gap to Landauer is quoted as anywhere from 3,500× to 10⁹× across files.
3. **Novelty claims made without a search.** "No prior framework systematically distinguishes…" appears in CS 1.1, CS 1.2 and DS 2.0 (2.10). Prior art the readers recalled: Mitchell 2000 on degrees of lawhood; Lange 2017.
4. **Post-hoc fits presented as predictions:**
   - the 18 → 36-month Moore doubling time;
   - "5 compartments ✓" in the oxygen cascade (the atmosphere is counted as a filter stage);
   - PO₂_min ≈ 2.2 mmHg, where θ = 0.9 sets the answer;
   - snail exponents of 1.22 and 1.03 said to "track" D/(D+1), which can never exceed 1.
5. **Circular validation.** Parameters were "validated" against the same unnamed PDF they were taken from (CS 1.1.2 / 1.2, Appendix B).
6. **Fringe or unfindable sources** carry the cosmology and quantum claims: Gaconnet (self-flagged as unfindable), Liashkov (viXra), Thompson (Zenodo), Seriacopi (Research Square), Pitkänen (TGD), Meijer & Geesink (*NeuroQuantology*). One citation, "Wang, Jin & Liu (2024)", carries a September 2025 arXiv identifier.

## 3. Shortlist: ideas worth a second look

Kinds: **(c)** testable claim · **(d)** cross-domain mapping · **(e)** method or organising idea. Each idea also gets an expected gate outcome: **likely FOLD** means probably already in the literature.

### Tier 1: concrete, falsifiable, cheap to gate

| # | Idea (plain statement) | Source | Kind | Prior art to check first (recall) | Expected gate outcome |
|---|---|---|---|---|---|
| 1 | **Reperfusion injury depends on how fast oxygen returns.** Damage ∝ (succinate accumulated during ischaemia) × (dPO₂/dt)^γ. | CS 1.1.2 §1.7; CS 1.2 B.5; DS 2.0 App. B.5. Flagged independently by 3 of the 5 readers. | (c) | Chouchani et al. 2014 (succinate → reverse electron transport); gradual-reperfusion and postconditioning studies (Zhao, Vinten-Johansen 2003); null clinical postconditioning trials. | Likely FOLD for the rate dependence. The **multiplicative form with a fitted γ** may be unmeasured. Gate it. |
| 2 | **ROS production has a higher activation energy than ROS removal**, so the safe oxygen window narrows as temperature rises (fever, heat stress). | DS 2.0 C1/F5 ("dual-Arrhenius") | (c) | Thermal-biology work on mitochondrial H₂O₂ emission against temperature; Barja and Ku & Sohal on bird ROS. | Drop the post-hoc bird-exponent link; the activation-energy claim alone is clean and measurable. |
| 3 | **When several limits act at once, is control concentrated in one limit (a sharp switch) or shared?** Restate the framework's dominance index Dᵢ = λᵢ/Σλⱼ as elasticities, which gives the metabolic-control summation theorem. | CS 1.2.2 Def 1.3 (now wiki M1); CS 1.1 §1.4 | (e) → (c) | Kacser & Burns 1973; Wagner 1996 (no single step limits VO₂max); Harpole 2011 (co-limitation); Glazier's metabolic-level boundaries; **wiki BIO13** (West et al. 2003 corrected Darveau's unit error, the same error Dᵢ makes). | The framework's "transitions should be sharp" rule is probably **false** (control is shared). Worth recording as a falsification. Real shadow prices could be computed on `data/rrp/ecoli_core`, but that needs an LP solver; scipy is not installed. |
| 4 | **A system pressed against a hard limit reacts more to shocks towards the limit, so its fluctuations become skewed.** | CS 1.2.2 §2.3, §2.7, §5.6 (from occasionally-binding-constraint economics) | (c) | Guttal & Jayaprakash 2008 (skewness as an early-warning signal); the zero-lower-bound and borrowing-constraint literature. | Portable and simple; ties into the EWS fold-ins and QR-008. Likely FOLD as a known signal, but **the "hard limit ⇒ skew" mechanism** may be new to ecology or physiology. |
| 5 | **Are "rate, cumulative dose, hysteresis" the only ways exposure history matters?** | CS 1.2 §1.7, Open Question §6.4; DS 2.0 §1.8 | (c) | Haber's rule; Miner's rule and its load-sequence failures; GUTS toxicodynamics (Jager 2011); Clark–Lambertsen UPTD; ischaemic preconditioning (Murry 1986); hormesis. | **Already falsified by known phenomena**: preconditioning and hormesis (prior exposure *reduces* damage) fit none of the three modes. Record as a falsified framework claim; useful against F5's mode list. |

### Tier 2: empirical questions the literature may already answer

| # | Idea | Source | Kind | Notes |
|---|---|---|---|---|
| 6 | Does measured vascular-network geometry predict the metabolic exponent across species? | Verification Program G2 | (c) | Separate from the falsified D/(D+1) formula (P11/P2). Savage et al. 2008 and Huo & Kassab 2012 did vascular morphometry against WBE (recall). Cross-taxon data are probably the bottleneck. |
| 7 | Do supernova Hubble residuals correlate with the fraction of cosmic void along the line of sight? | Verification Program G4; wiki T4 | (c) | Public data; runnable in-house. **Its motivation is undercut** by §4.2 (the formula depends only on endpoints) and by supernova time dilation (tired light is excluded). The ΛCDM null is *not* zero: lensing de-magnification and peculiar velocities must be modelled (Jönsson 2010; Kenworthy, Scolnic & Riess 2019; recall). It has value only as a pre-registration exercise. |
| 8 | Does the *mechanism* behind a trend predict how well it extrapolates? Tag historical trends by mechanism and check out-of-sample forecast error. | 2.1.26 framework §10; matrix Part 4 | (e) → (c) | The Santa Fe performance-curve database exists. Nagy, Farmer et al. 2013 and Farmer & Lafond 2016 (recall) are the gate. |
| 9 | Does the intrinsic dimensionality of neural activity fall before structural damage in neuroinflammation? Do inflamed tissues recover from perturbations more slowly? | DS 2.3 C.3.3; *Bioenergetic Chronometry* | (c) | The recovery-time part is critical slowing down (Olde Rikkert 2016; recall), which links to QR-006. The 0.7 s vs >4 s figures rest on one unverified reference. Also check EEG-complexity work in Alzheimer's (Abásolo 2006). |
| 10 | The oxygen cascade as a series of fluctuation filters: how many stages does a given tolerance need? | CS 1.2 B.6; DS 2.0 B.6 | (d) | The current version is a post-hoc fit with mixed units and an assumed α. A restated comparative version (tracheal vs vascular delivery) could be testable. Symmorphosis (Taylor & Weibel 1981) and the limits of noise suppression (Lestas, Vinnicombe & Paulsson 2010) are the gate. |

### Organising and method ideas worth keeping (mostly already absorbed)

- **Parameter-level confidence tiers.** Tag each *number* by how well it is grounded and measured. The wiki labels claims, not parameters. One correction to the archive's rule: "no output more precise than its worst input" is wrong as stated. Output precision depends on sensitivity, so propagate the uncertainty instead.
- **The source ledger** (Source Search Prompt): one status per citation, automatic flags for unfindable or non-peer-reviewed sources, "do not hallucinate DOIs", a register of counter-evidence. These are now the wiki's anchor and gate practices.
- **Pre-registered kill conditions per gate** (Verification Program). Good, except for its escape hatches: "G5 failure only weakens if G1 passes" and "two domain failures needed".
- **Design principle: sensor unsaturated, supplier saturated.** Oxygen sensors (PHDs, Km ≈ 230 µM) work far from saturation, so their output tracks O₂. Cytochrome c oxidase (Km < 1 µM) is saturated, so it keeps working as O₂ falls (mitochondrial note). This is known biochemistry stated as a portable principle; a candidate for a cross-domain fold-in, not a discovery.
- **"Echoes" sorted by shared cost function rather than shared form.** These echoes share a cost function: Murray's exponent shifts from 3 to 7/3 when flow turns turbulent, and Kesten-type growth gives Zipf's law for firm sizes. These share only a functional form: urban vs metabolic scaling, Dunbar layers, and the "γ = 3 / α = 3" coincidence. This is the podcast's "same math or same mechanism?" test, applied to the archive.

## 4. Live wiki errors the mining exposed (correction candidates; owner approval needed)

1. **F5 (Oxygen Viability Corridor), "What's Established":** "Quantum yield of 2 (two protons per electron) cannot be explained classically." **This is wrong.** Per electron, cytochrome c oxidase takes up one *chemical* proton, which goes into water, and pumps one more. That is textbook stoichiometry (Wikström 1977 onward), not a quantum effect. Two readers flagged it independently. The same section's "KIE ~7.7 … confirms proton tunneling" should be softened to "is consistent with". Proposed: banner plus correction, `gsw-archive-mining-2026-11-23`.
2. **G1 / T4 (dimensional redshift law and redshift–structure test).**
   - The stated formula z = exp(∫ (1/D_eff)(dD_eff/dr) dr) − 1 integrates exactly to **D_eff(r)/D_eff(0) − 1**. So the redshift depends only on the endpoints, and T4's test (residuals tracking the structure traversed along the path) **does not follow from the formula**.
   - G1's prose is also internally inverted: "where D_eff decreases (more structure, higher effective dimensionality locally)". DS 2.3 Profile 1 uses the inverse ratio.
   - I verified this myself from the wiki text; it is a one-line calculation. Proposed: banners on G1 and T4. P1 is already Speculative and stays so, but its `would_kill` should note the endpoint dependence.
3. **M1 (KKT constraint binding).** It calls the "binding dominance index" a "framework innovation". As written, Dᵢ = λᵢ/Σλⱼ adds shadow prices that carry different units, so it is not unit-invariant. That is the error West et al. 2003 caught in Darveau 2002 (wiki BIO13). Made dimensionless, as elasticities, it is the metabolic-control summation theorem (Kacser & Burns 1973). Proposed: banner plus a BIO13 link and an anchor to Kacser & Burns.
4. **Reinforces open item 11** (Ω_D acting on k_B and ħ). The archive is where "k_B is dimension-dependent" began. It is a unit conversion, and equipartition holds in any dimension. No new action; the existing item covers it.

## 5. Not worth pursuing

- The A–F law typology and the "irreducible" constraint types: vocabulary.
- The constants × laws matrix: mild numerology.
- `special_irrationals.md`: a reference table with no claims.
- The constraint-propagation equation C_eff(ℓ+1) = …: undefined objects plus an unfalsifiable residual term.
- Pareto-front curvature "predicting" β = 0.75: a name collision between the allometric and critical β.
- The universality-correspondence table.
- The OccBin and Blanchard–Kahn transplant to biology: hybrid and complementarity systems already cover the domain-neutral version.
- The "Acoustic Quantum Code" and 1.5 ms CcO "refresh rate" (P4): numerology. "667 Hz sits between gamma and ripples" is false; it is above both.
- Nested respiratory "clocks".
- ln 2 as a "signature of binary distinction": vacuous, since ln 2 appears wherever anything halves or doubles.
- Cross-scale propagation from Landauer through Wright's law: it runs through a constraint that is not binding.
- The dimensional core (Ω_D, redshift as a gradient, running G/h/m), the Fisher-rank monotonicity claim, and fractal-dimension exponent interpolation: already in the wiki and already Falsified, Retired or Speculative.

## 6. Proposed next steps (owner's choice)

- **A. Corrections (§4):** three banners (F5, G1/T4, M1) under one audit ref. Mode A; quick.
- **B. Gates:** Tier 1 items 1–5 through Gate 1 and Gate 2. Item 5 is already effectively decided (falsified by preconditioning and hormesis), so record it, not research it. Items 1, 2 and 4 are the realistic candidates for the Questions Raised Log.
- **C. Archive housekeeping:** rename the two mislabelled files in the Drive folder (the "methodology" file that is really *Bioenergetic Chronometry*, and the PDF named `.md`). This is the owner's folder, so the owner's call.
