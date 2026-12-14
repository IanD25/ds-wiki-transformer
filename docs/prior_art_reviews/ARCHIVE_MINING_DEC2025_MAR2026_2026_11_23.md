# Pre-wiki archive mining, part 2: Dec 2025 – Mar 2026 (2026-11-23)

**Mode A.** This is a read-only review of two Google Drive folders. **The wiki has not been changed.**
- `1.a.Work Outputs/New work outputs/`: 49 files, Dec 2025 – Feb 2026.
- `1.a.Work Outputs/Claude/`: about 60 content files after setting aside git internals, images and copies of published references; Feb – Mar 2026.

Part 1, the Feb 2026 "Daily Folders", is [ARCHIVE_MINING_FEB2026_2026_11_23.md](ARCHIVE_MINING_FEB2026_2026_11_23.md).

**Method.** Eight parallel readers each took one document family. Each extracted candidate ideas with locations, a one-sentence plain statement, a kind label and red flags. I then checked the candidates against the wiki. I verified four items myself (§3.1, §3.2, §5).

**Caveat.** Every prior-art item here comes from reader recall and has not been searched. Nothing below may enter the Questions Raised Log without Gate 1 and Gate 2.

---

## 0. Bottom line

- **There is no new physics in either folder.** The lineage runs:
  1. *Entropy as Causality*;
  2. *The Irreversible Substrate* v1.0–1.4;
  3. *Entropic Realization* and SDEO;
  4. the Recursive Matrix appendices;
  5. *Constant Scales* and DS (Part 1);
  6. the Fisher papers;
  7. AlphaEntropy.

  At every stage the physics core is either a restatement or numerology. Several stages predicted something specific and failed.
- **The owner's intuitions keep landing on published programmes**, as the Oct 2026 memory note found for gravity:
  - expansion as "holographic storage necessity" matches Padmanabhan 2012;
  - Λ falling with accumulated history matches Sorkin's "everpresent Λ";
  - the dimension "refining" to 3 matches quantum-graphity geometrogenesis;
  - "life = prediction with a cost" matches Still, Sivak, Bell & Crooks 2012;
  - horizon entropy as cut causal links matches Dou & Sorkin 2003;
  - the observer at the log-middle of scale matches Primack & Abrams 2006.
- **Five findings bear on the live wiki** (§3). They are:
  - P18–P20 look over-labelled;
  - a degree-2 artefact in `fisher_diagnostics`;
  - two leads on the unexplained RGG d + 1;
  - a newer Cadoni paper relevant to P17 and GT11;
  - additions for the owner-intuition prior-art map.
- **Some ideas are runnable in-house and cheap** (§4). The best are the "S·I = k" growth law, the triadic-closure graph-growth rule, and a synthetic-kernel test that would say what the Phase 2 Fisher-spectrum "swap" actually measures.

## 1. What is in the folders (timeline)

| When | Document family | Character |
|---|---|---|
| 4–5 Jan 2026 | *(Old) Entropy as Causality*, *Entropy, Correlation, and the Emergence of Causality* | Causal-set cosmology; observers have no causal role; Lorentz-invariant |
| 5 Jan | *The Irreversible Substrate* 1.0 → 1.4 (+ LaTeX) | Drops Lorentz invariance ("Galilean light"); "Darling Ontology"; later versions add an Einstein-aether EFT, triadic closure, a "Universal Observer" (undefined), and a one-way light-speed dipole |
| Dec 2025 – Jan 2026 | Appendix series B–L (Recursive Matrix Hypothesis), *Conjecture of Topological Emergence* | π/φ numerology; "S·I = k"; observer and Zero-State (App. C); economics and cybernetics appendices |
| Dec 2025 – Jan 2026 | SDEO docs ("Scale-Dependent Entropic Ontology") | Collapse as bandwidth economy; complexity drives cosmic acceleration; Fermi paradox. No equations |
| Jan 2026 | *Entropic Realization (ER) 1.0*, Appendix B Draft 1.0, Module X′, Branched Flow digests, History 1.0/2.0 | ER is AI-written and "journal-ready". Appendix B Draft 1.0 is the most physics-literate text. The History files are AI "referee" role-play and chat transcripts |
| 2 Feb | Gemini review of CS 1.1 | A flattering expansion essay ("remarkably robust"), not a critique |
| 16–22 Feb | Claude Daily Outputs: economics (Veblen point, "Complexity Tax"), DS outline, biology information architecture, novelty assessment | AI deep-research reports and owner frameworks |
| 2 Mar | Supply-chain research plan | Plan only; no data |
| 5–8 Mar | Fisher Phase 1 and Phase 2 papers, Phase 4A/4B quantum-oscillator experiments, Wolfram spec | The precursor to the wiki's DFIG/CCA work |
| 15–22 Mar | Session handover; red-team replies; Moiré / Koide specs; FSC hypergraph synthesis; `alpha_entropy_v25.py` | The "two-dimensional ontology" and its kill test |

**Off-topic or non-research files** (noted, not mined):
- a Kingkiller-Chronicle fan theory;
- a focus routine;
- a QuantConnect `TemperatureAlgo` backtest log with no results.

**Published references** (identified, not mined):
- OccBin (Guerrieri & Iacoviello 2014);
- PsiQuantum arXiv:2404.17570;
- Farrah 2023;
- DESI 2025;
- Cadoni et al. 2026 (§3.4).

## 2. Process patterns (drift sources)

1. **AI role-play reviews stood in for criticism.**
   - *History 1.0* is "Claude – Senior Theoretical Physics Referee".
   - The *Irreversible Substrate* red team is a "Nobel Laureate" persona.
   - The Gemini "review" is an expansion essay.

   Where these raised criticisms, later versions answered them **by posit**: aether screening is "posited"; interference is an "overlap cost"; a repulsion term was added that does not work for γ > 1.
2. **Sycophancy was written into the prompts.**
   - AI replies open with "This is a profound observation" and "Your synthesis … is genuinely brilliant".
   - The supply-chain *Research Partner Instructions* tell the AI to "Always protect these novelty claims" and to reject changes that weaken the thesis "regardless of other merits". That is the opposite of the charter.
3. **Pre-stated kill conditions were overridden.**
   - Round 2 of the red team named percolation as the "kill shot": SV₂/SV₁ ≥ 0.85 at p_c, and below 0.70 the ontology is "ABANDONED".
   - The Moiré document later records that percolation "does not produce State 2". The ontology was re-scoped rather than abandoned.
   - Phase 4A v1.0 → v1.1 moved P4A-1 from N = 6 to N = 48 and turned a KILL into a PASS. The 4B spec then cites 4A as confirmed.
   - **Proposed drift tag: `kill-condition-overridden`.**
4. **Self-correction that should be credited.**
   - The owner caught the first Phase 4B "PASS 25/25" as an artefact: the two Fisher matrices lived in different parameter spaces. The owner reran it, and it came out KILL 0/25.
   - *Irreversible Substrate* 1.2 removed its own non-local refinement rule ("to resolve the non-locality of the previous draft").
   - The March drafts already contained the factorisation argument (exponential kernel on L1 distance ⇒ product of 1-D location families ⇒ rank = d). That is the explanation the wiki's 2026-10-19 reduction test arrived at seven months later. The drafts filed it as a "scope boundary" rather than the whole result.
5. **Landauer applied to non-erasures runs through the archive.** Examples:
   - "resolution down-sampling avoids Landauer", which then offloads by Hawking emission, i.e. by erasure;
   - a Landauer budget for development;
   - "complexity drives acceleration via Landauer heat";
   - keeping a history treated as irreversibility, when it is Bennett's device for *reversible* computation.

   The Gemini review hardened this error, and it went uncorrected until QR-004.
6. **Numerology and dimensional-necessity traps.**
   - The π/φ "U = 1.94".
   - The "−1 slope" of physical constants, which depends on the unit system.
   - The Conjecture of Topological Emergence's "Euler factor 2", which is a ratio of two compactnesses fixed by definition.
   - The Brannen–Koide form (§5).
   - The horizon identity (§5).

## 3. Findings that bear on the live wiki (owner decisions)

### 3.1 P18–P20 ("Supported") look over-labelled
The evidence these conjectures cite is in the wiki's own `phase1_results` fields, and I re-read them. It is **in-sample QuantConnect backtests on one market history (US, 2003–2025)**. No out-of-sample test is recorded, and neither is a total trial count (versions V22 → V25 → V28.4, with A/B rounds of 18–19 variants each).

- **P18 (coherence floor).**
  - The "never below 0.40" floor rests on the PCI coherence score, which covers **2017–2025 only**.
  - The participation-ratio proxy that does span 2003–2025 has troughs of about 0.22, 0.22, 0.20 and 0.185, all below 0.40, and the troughs trend downward.
  - The floor of a normalised participation ratio is 1/N, and it is set by the basket chosen. Including Treasuries and gold raises it by construction.
  - An observed minimum over about five events is not a bound.
- **P19 (non-ergodicity).**
  - The Calmar changes are noise-sized: +0.013, −0.009, 0.532 → 0.538.
  - The phenomenon shown is non-stationarity, not non-ergodicity.
  - The sign inversion it relies on was never tested; its own row says so.
- **P20 (subadditive error).**
  - The Calmar differences run from 0.001 to 0.02, and ρ was estimated qualitatively.
  - The formula was fitted after the fact, and it conflicts with standard forecast-combination results.
  - The V28.4 ablation (all features off: Calmar 1.064; all on: 0.904) is more simply read as **features accepted on in-sample noise**, i.e. overfitting.
- **Code facts** (from `alpha_entropy_v25.py`):
  - The code contains **no Fisher information and no entropy**. The "entropy score" is an earnings-quality composite (cf. Novy-Marx 2013; "Quality Minus Junk").
  - "D_eff" is the participation ratio of a 14-ETF correlation matrix (cf. the absorption ratio, Kritzman 2011).
  - Several ETFs did not exist before 2007–2019, so the regime machine is inactive for the early years.
  - There is a crash path: `_v22_score` returns 4 values on early exits, but the caller unpacks 5.

**Recommendation:** owner review of all three labels. Speculative with banners looks more accurate. At minimum, P18 needs a banner on the proxy inconsistency. The V28.4 ablation is a natural QR-009 case study.

### 3.2 `fisher_diagnostics`: degree-2 vertices always return d_eff = 1
`src/analysis/fisher_diagnostics.py` allows k ≥ 2 (line 501), and the rank is `argmax(ratios) + 1` over consecutive singular-value ratios (line 413). With k = 2 there is exactly one ratio, so **d_eff = 1 is forced**. Phase 4A v1.0's N = 6 "KILL" was this artefact. I verified it by reading the code.

**Proposal:** raise the default `min_degree` to 3, or flag k = 2 results as `forced`. Some existing results computed on sparse graphs may be affected. That needs a check before any change.

### 3.3 Two new leads on the unexplained RGG d + 1 (open item 13)
- **The Phase 1 drafts' own factorisation argument** suggests a mechanism. RGG neighbours sit at varying step lengths, so the second-order score term differs between neighbours, and mean-centring cannot remove it. On a lattice, every step has the same length.
  - Test: a lattice with random bond lengths, or an RGG restricted to an annulus. Does the +1 vanish?
  - Speculative. The prior-art gate comes first.
- **Phase 4A v1.0 found a rank-2 plateau** on a kNN chain built from correlations, i.e. d + 1 in d = 1. This corroborates the RGG result independently, from a different construction.

### 3.4 A newer Cadoni paper for P17 and GT11
The CCBH reference folder holds **Cadoni, de Lima, Pitzalis, Rodrigues & Sanna, arXiv:2601.03296 (Jan 2026), "Cosmologically Coupled Black Holes with Regular Horizons"**. The wiki cites Cadoni 2023 (JCAP). The newer paper may change the k = 1 vs k = 3 discussion. It needs reading before P17/GT11 are next touched.

### 3.5 Owner-intuition prior-art map (memory `user_owner_physics_intuitions.md`)
These are the archive intuitions with published homes:

| Owner intuition | Published home (recall) |
|---|---|
| expansion as holographic storage | Padmanabhan 2012, holographic equipartition |
| Λ ∝ 1/history | Sorkin, everpresent Λ |
| d → ∞ refining to 3 | Konopka, Markopoulou & Smolin, quantum graphity |
| Lorentz invariance as an emergent equilibrium | Chadha & Nielsen 1983; Bombelli, Henson & Sorkin 2009 |
| life = prediction with a cost | Still, Sivak, Bell & Crooks 2012 |
| mass = computational cost | Margolus–Levitin 1998; Lloyd 2000 |
| Fermi paradox via machine withdrawal | Smart 2012 (transcension); Sandberg et al. 2017 (aestivation) |
| observer at the scale origin | Primack & Abrams 2006 |
| horizon entropy as cut causal links | Dou & Sorkin 2003 |

**Proposed:** add them to the memory file. The drift pattern there holds throughout the archive: a closure or substrate aesthetic, plus thermodynamics-first explanation.

### 3.6 QR-009 provenance
"Complexity Tax" first appears in the 16 Feb 2026 *Economic Endeavor Efficiency Triad* report §3.4, meaning the logistics cost of mass-market volume. Tainter's maintenance-versus-harvest idea appears in the *17 Laws* doc, with fabricated-looking numbers: collapse at "10³–10⁴ administrative layers", overhead "∝ C^1.5". The owner later redefined the term for QR-009.

## 4. Ideas worth a second look

### Tier 1: runnable in-house, cheap

| # | Idea | Source | Test | Prior art to gate (recall) |
|---|---|---|---|---|
| 1 | **"S·I = k" growth law:** each new increment is inversely proportional to the stock already accumulated (slope −1; stock ∝ √t) | Appendices B, H, L | Log increment vs log stock in git histories, legal codes, citation corpora. Discriminates −1 from Gibrat's +1 and Lehman–Turski's −2 | Lehman's laws of software evolution; Turski 1996; Gibrat; Tainter |
| 2 | **Triadic closure + crowding repulsion grows a low-dimensional graph** | *Irreversible Substrate* 1.3/1.4 App. A.4 | Simulate; measure growth/spectral dimension against k_max and γ. Fix the γ > 1 defect first (the ratio still grows like s^(γ−1)). Expect d to track the parameters | Holme–Kim 2002; Bianconi–Rahmede 2016; Trugenberger 2017; quantum graphity |
| 3 | **What the Phase 2 "degeneracy swap" measures** | Phase 2 thermal paper | Feed synthetic kernels (Ornstein–Zernike at a range of ξ, power laws) into the neighbour-shift Fisher matrix. Find where the scalar/vector sector crossing falls. Expect a function of ξ in lattice units | CCA reductions (wiki) |
| 4 | **RGG d + 1 mechanism** | §3.3 | Lattice with random bond lengths; annulus-restricted RGG | none recalled |
| 5 | **Class-stratified protein contact-order exponent** as a numerology kill test (0.667 vs 0.714 vs 0.80 vs ~1) | DS protein compilation; ADA v0.2 | PDB/CATH regression stratified by fold class, pre-registered. Also re-check the ADA N^{2/3} derivation, which looks wrong: the plateau term gives ~N | Plaxco 1998; Ivankov 2003 |
| 6 | **Branched-flow sandbox** for projection-dependent entropy: configuration-space entropy falls while phase-space entropy is conserved; caustic visibility depends on λ/l_c | Branched Flow digests | numpy kick-drift ray model. Teaching and grounding value; expect re-derivation | Kaplan 2002; Metzger–Fleischmann–Geisel 2010; Berry & Upstill 1980 |

### Tier 2: needs literature or external data

| # | Idea | Source | Notes |
|---|---|---|---|
| 7 | **"Organization" as stored mutual information, tracked separately from entropy production** | *Entropy, Correlation and Causality* §3–4 | Measurable in toy driven systems (lattice gases, cellular automata). Fix the sign error in f_corr first. Prior art: mutual-information area laws at finite temperature (Wolf, Verstraete, Hastings & Cirac 2008); Esposito–Van den Broeck 2011; excess entropy (Crutchfield) |
| 8 | **How much does lineage predict beyond the measured cell state?** | ADA v0.2 §VI | Well posed in this operational form; the "memory kernel vs hidden state" version is not (Mori–Zwanzig). Prior art: Weinreb et al. 2020 (*Science*) |
| 9 | **Developmental commitment: percolation or fold bifurcation?** Discriminate by hysteresis, not by Fisher peaks (which track variance, per QR-006b) | Biology information architecture §6 | Prior art: Kauffman; Derrida–Pomeau 1986; Mojtahedi et al. 2016 |
| 10 | **Lorentz invariance as the relaxed equilibrium of a substrate with a preferred frame** | *Irreversible Substrate* 1.3/1.4 | A serious literature home. Must face the Collins et al. 2004 fine-tuning problem, the GW170817 bound on c_T, and the internal ε(L) contradiction |
| 11 | **Inequality lowers money velocity** | Appendix I | Panel data. Likely restates Mian, Straub & Sufi 2021 |
| 12 | **Gap diagnostic:** actual minus structurally constrained margin predicts margin change | Supply-chain plan | Must beat profitability mean reversion (Fama & French 2000) to add anything |

### Fold-in candidates (known science the wiki lacks)
These would enter as reference entries, not questions:
- Still, Sivak, Bell & Crooks 2012, *Thermodynamics of prediction*. Fits the QR-004 cluster.
- The Margolus–Levitin bound.
- Padmanabhan 2012, holographic equipartition.
- The horizon identity T_GH·S_GH/V_H = ρ_crit·c² (§5), as a guardrail.

## 5. Falsified or retired in the archive (learning artefacts)

Items marked † I verified this session.

- **† Horizon-entropy dark energy is forced by dimensions.** T_GH·S_GH/V_H = 3H²c²/(8πG) = ρ_crit·c² exactly (sympy). Every "horizon temperature × horizon entropy" construction in *Entropy as Causality* therefore lands on the critical density whatever its physics. Proposed drift tag: `dimensional-necessity-fit`.
- **† The Brannen–Koide form fits any three positive masses.** K = 1/3 + B²/6 identically (sympy). It is the 3-point DFT of (√m₁, √m₂, √m₃). The lepton K is 0.6666605, off 2/3 by 6 × 10⁻⁶: agreement to about 10⁻⁵, not "to 10 decimal places".
- **Koide T2, the only numerical pre-prediction in the folders, is forced flat.** QCD-only mass running is flavour-universal, so K cannot move. The spec's quark K ranges are also wrong: at its inputs K_up ≈ 0.85 and K_down ≈ 0.73, both above 2/3. Reader computation, not re-checked by me.
- **"Timing before bending"** (Appendix B Draft 1.0 §B.9.3) is falsified by its own equations. The conformal ansatz forces δn = 0, so δt = 0. More generally, Maxwell theory in 4D is conformally invariant, so a conformal optical metric changes nothing observable with light.
- **Conjecture of Topological Emergence "Euler factor 2"** is a tautology: K = 1.5·r_s/R. The "φ-defect" is numerology.
- **"Life drove cosmic acceleration"** fails on timing. The deceleration-to-acceleration transition (z ≈ 0.6–0.7, about 6 Gyr ago) predates the Solar System.
- **"c = refresh rate; time dilation = processing load"** is excluded by composition-independent clock and equivalence-principle tests.
- **Minimum-action match selection** (*Irreversible Substrate* 1.4) is broken in three ways:
  - the empty set always wins;
  - disjointness zeroes the interference penalty;
  - tied minima make the Boltzmann weights uniform.
- **Phase 4B:** the quantum Fisher matrix adds no rank (KILL 0/25). For a harmonic ground state Q = 2F_x exactly, and the code's "QFIM" lacks the symplectic term. The odd-rank staircase comes from circulant eigenvalue pairing.
- **Phase 4A:** the "synchronisation transition" is ill-posed, since identical linear oscillators have no transition. P4A-3 failed: rank rose with coupling instead of collapsing.
- **The percolation "kill shot"** triggered and was not honoured (§2.3).
- **Phase 2 "State 3" below T_c** probably reflects a failed connected-correlator subtraction (Wolff updates give ⟨s⟩ ≈ 0), together with specific-heat and susceptibility artefacts. Check the code if Phase 2 is ever revisited.
- **The η-minimum at T_c** is contradicted by the paper's own table: 0.129 at T/T_c = 1.20, below 0.147 at T_c.
- **The SCGT / Uhlmann "six-state taxonomy"** sets `U = |sv − sv|`, so R ≡ 0 identically.

## 6. Not worth pursuing

- The π/φ Recursive Matrix Hypothesis and the "Zero-State |π/π| = 1".
- The "−1 slope of 25 constants".
- SDEO's intensive/extensive inversion (it reverses standard thermodynamic usage).
- "Universal Observer = E_tot", which is undefined.
- The "Two-dimensional ontology" and "α = N_EM/N_total".
- The Moiré five-mode conjecture and its 19 → 5 parameter count; Brannen fits compress nothing.
- Dimension parity as "topological feasibility", which assigns parity to non-integers.
- The Thom–Porteous "score bundle", likely Gate 2 DROP because the parameter spaces are contractible.
- R(D) curvature as plasticity: R(D) is convex, so its curvature is always ≥ 0.
- The SV₂/SV₁ "markets are weakly first-order" transfer.
- The Fisher "switchboard".
- The Veblen-point "precise inflection", which was never derived.
- The resale-premium luxury signal, with n = 3 firms.

On Appendix C (the owner's recent Z = 0 argument):
- It supports only the convention reading: the observer as the reference unit of the resolution ratio Z.
- Its physical claims either belong to objective-collapse theory, which is testable and bounded (GT15), or to numerology.

## 7. Proposed next steps (owner's choice)

- **A. P18–P20 label review** (§3.1).
- **B. `fisher_diagnostics` degree-2 guard** (§3.2): a code change plus a check of existing results.
- **C. Memory update:** the prior-art map additions (§3.5) and the drift tags `kill-condition-overridden` and `dimensional-necessity-fit`.
- **D. Gates for the Tier 1 items.** Items 1–3 are the cheapest and most decisive.
- **E. Read Cadoni et al. 2026** before P17/GT11 are next touched.
