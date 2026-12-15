# Classical-gravity and gravity-related-collapse models: experimental bounds and theory, December 2026

Compiled 2026-12-15 from a web search pass of about 22 tool calls. **Reading depth:** nearly all items were read as an arXiv abstract page, a journal landing page, or a fetched-HTML summary. Exceptions: the Janse et al. 2024 full text (ar5iv, read in part through a fetch summary); the Curceanu et al. Oct 2026 review (HTML, read in part); the first ~100k characters of Oppenheim & Sajjad 2026 v2 HTML; and Oppenheim's Oct 2026 Substack post (full). No PDFs were read line by line. The fetch tool paraphrases, so **check every number below against the primary PDF before it enters the wiki.**

Convention warnings in brief:
1. **Diósi–Penrose (DP).** The Diósi and Penrose normalisations of the collapse rate differ by **8π**. Because the X-ray emission rate scales as R₀⁻³, a bound on R₀ moves by **(8π)^{1/3} ≈ 2.93** between the two. Majorana printed its bound in its own normalisation.
2. **Postquantum classical gravity (PQCG).** The "~9 / ~11 orders" windows (Janse 2024) use the *Newtonian-limit kernels* of Oppenheim et al. 2023. The "~5 orders open" (Oppenheim, Oct 2026) uses the *covariant path-integral* formulation with two dimensionless couplings (α, β). These are different parameterisations, so the two figures are **not directly comparable.**

---

## Q1. Oppenheim's postquantum classical gravity (PQCG): trade-off, bounds, covariant formulation, criticism

### Takeaway
**Two parameterisations, two windows.**
- **Newtonian-limit kernels** (wiki baseline confirmed): the ultra-local continuous ("noise everywhere") kernel is excluded. About **9 orders** remain for the ultra-local discrete kernel and about **11 orders** for the non-local continuous kernel (Janse et al. 2024, conservative bounds). Disputed differential and atom-interferometer data could close much of this.
- **Covariant path-integral formulation:** Oppenheim's own Oct 2026 summary of Oppenheim & Sajjad (arXiv:2605.05375) says **"about five orders of magnitude remain open."** That window sits between a matter-wave decoherence floor and LIGO/Virgo/KAGRA and LISA Pathfinder diffusion ceilings, both expressed in that formulation's couplings.

**What 2025–2026 did and did not produce.** No new dedicated experiment closed the window. The new items are re-analyses and reformulations: the covariant LIGO tensor-diffusion ceiling, the LPF Newtonian-potential ceiling, torsion-balance noise mapping, and neutron-star heating for a related hybrid model.

### Cited Findings

**Baseline (2023–2024, older):**
- **The trade-off.** Oppenheim, Sparaciari, Šoda & Weller-Davies, *Nat. Commun.* (2023), "Gravitationally induced decoherence vs space-time diffusion: testing the quantum nature of gravity." In any classical–quantum dynamics, keeping decoherence of a quantum system weak forces stochastic diffusion of the classical metric to be large. This bounds the theory from both sides. — [PMC10696068](https://pmc.ncbi.nlm.nih.gov/articles/PMC10696068/) (search snippet only; the paper was not re-read this pass. Oppenheim's post links it as s41467-023-43348-2.)
- **Original theory.** Oppenheim, "A Postquantum Theory of Classical Gravity?", *Phys. Rev. X* 13, 041040 (2023). — [APS Physics](https://physics.aps.org/featured-article-pdf/10.1103/PhysRevX.13.041040) (title and venue only)
- **Janse et al. 2024, the main compilation of direct force-noise data.** Janse, Uitenbroek, van Everdingen, Plugge, Hensen, Oosterkamp, "Current experimental upper bounds on spacetime diffusion," *Phys. Rev. Research* 6, 033076 (2024), arXiv:2403.08912. Read: abstract, plus the ar5iv full text through a fetch summary. — [arXiv](https://arxiv.org/abs/2403.08912); [ar5iv](https://ar5iv.labs.arxiv.org/html/2403.08912)
  - The diffusion upper bound is "at least 15 orders of magnitude lower" than Oppenheim et al.'s initial Cavendish-based bounds.
  - **Ultra-local continuous kernel:** already ruled out in the original Oppenheim et al. paper by comparison with experiment. Janse et al. restate this.
  - **Ultra-local discrete kernel:** 10⁻¹⁶ ≥ (l_P³/m_P)·D₂ ≥ 10⁻²⁵, a window of **~9 orders**. The original gap was 26 orders.
  - **Non-local continuous kernel:** 10⁻²⁴ ≥ l_P²·D₂ ≥ 10⁻³⁵, a window of **~11 orders**. The original gap was 24 orders.
  - **Lower ends** come from fullerene interferometry (Gerlich et al.) decoherence. Janse et al. note newer interferometry could raise them.
  - **Figures of merit** (FOM_D2, m²/s³, Table I):

    | Experiment | FOM | Note |
    |---|---|---|
    | Gisler et al. nanowire (9.3×10⁻¹⁵ kg) | 0.298 | best absolute on-Earth acceleration measurement; ~15 orders better than Cavendish |
    | Martynov et al. (LIGO, kg-scale mirror) | 1.85 | |
    | Fuchs et al. (magnetic levitation) | 5.92 | |
    | Liang et al. (optical levitation) | 121 | |
    | LISA Pathfinder | 1.78×10⁻⁵ | differential measurement |
    | Asenbaum et al. 2017 (atom interferometer) | 2.41×10⁻¹¹ | phase measurement; falls below the ultra-local discrete lower bound |

  - **The last two are excluded from the conservative bounds.** For Asenbaum, the authors question whether a phase measurement bounds D₂ at all. Including these "open-marker" measurements could improve the bound "by up to 25 orders." With Asenbaum, about 1 order would remain for the non-local continuous kernel.
  - **Kilogram-scale data:** the "kilogram" entry in the literature is the LIGO-mirror force noise (Martynov), not mass-standard variability. **No kilogram-standard / mass-variability bound was found this pass** (see Gaps).
- **Discrepancy flag (from the wiki's own records).** The wiki earlier resolved an Oppenheim/Janse window discrepancy (S5) as arXiv v1 vs the published version. The ar5iv text read here is the arXiv rendering; the 9/11-order figures above match the wiki baseline.

**2026 developments:**
- **Covariant formulation, peer-reviewed.** Oppenheim & Weller-Davies, "Covariant path integrals for quantum fields backreacting on classical space-time," *Phys. Rev. X* 16, 031007. Accepted 31 Mar 2026, published 15 Jul 2026; DOI 10.1103/2rcd-dzcf. — [PRX accepted page](https://journals.aps.org/prx/accepted/10.1103/2rcd-dzcf); [PRX gravitation listing](https://journals.aps.org/prx/subjects/gravitation). **Read: title, venue and dates only (search results).**
  - The arXiv preprint appears to be arXiv:2302.07283; Oppenheim's post cites "arXiv:2302.07283" for the "covariant path integral formulation." The ID-to-PRX match is an inference from title and author overlap, not confirmed on the arXiv page.
  - Related: Grudka, Morris, Oppenheim, Russo, Sajjad, "Renormalisation of postquantum-classical gravity," arXiv:2402.17844. It claims the pure-gravity sector is formally renormalisable. — [arXiv PDF](https://arxiv.org/pdf/2402.17844) (title only); Oppenheim's characterisation in [Substack](https://superposer.substack.com/p/postquantum-gravity-a-status-update).
- **Oppenheim & Sajjad, "Stochastic modes in postquantum classical gravity," arXiv:2605.05375.** v1 6 May 2026, v2 17 Sep 2026 (expanded experimental section); hep-th / gr-qc; **preprint, no journal ref.** Read: abstract, plus the first half of the v2 HTML through a fetch summary. — [arXiv abs](https://arxiv.org/abs/2605.05375); [HTML v2](https://arxiv.org/html/2605.05375v2)
  - **Modes:** linearising about Minkowski space gives stochastic spin-2 and spin-0 modes, plus a non-dynamical vector and scalar. The action is positive semi-definite on the dynamical modes.
  - **What each data set constrains:** LISA Pathfinder excess noise bounds one combination of the two dimensionless couplings (α, β). The stochastic-GW energy density in FLRW bounds a different combination. Table-top decoherence experiments bound a combination of Newtonian-potential (Φ) and curvature (ψ) fluctuations.
  - **Numbers visible** (figure caption): **D₂,tensor = α⁻¹ ≲ 3.3×10⁻⁶⁷** (LIGO). This carries over to the scalar sector as **D₂,scalar ≲ 4×10⁻⁶⁶** under full ten-component positivity.
  - **Positivity constraints:** transverse positivity requires α > 3β; full ten-component positivity requires α > 4β ("forbidden if β ≤ α/4"). D₂,scalar / D₂,tensor = (1+8x)/(3x), with x = (α−3β)/α, confined to (8/3, 4] under full positivity.
  - **Not read:** the LPF and decoherence-floor numbers sit in the unread second half of the HTML.
  - **Unverified:** a search-engine snippet of the PDF attributed "a lower bound on the dimensionless diffusion coefficient of about 10⁻⁷¹" to molecular coherence experiments. I did not see this in the fetched text — [arXiv PDF](https://arxiv.org/pdf/2605.05375).
- **Oppenheim's own status summary.** "Postquantum gravity: a status update (part II)," Substack *Post Quantum*, 1 Oct 2026. Blog, not peer-reviewed; read in full via fetch. — [Substack](https://superposer.substack.com/p/postquantum-gravity-a-status-update)
  - The chart is adapted from Oppenheim & Sajjad 2026. It shows a forbidden region (the trade-off), a tabletop-coherence floor, an LVK stochastic-GW-background ceiling, and an LISA Pathfinder ceiling. Oppenheim conjectures that the LPF-only grey region violates general covariance.
  - The chart states "About five orders of magnitude remain open." Closing them would rule out these classical-spacetime models.
  - **Open objections he lists:**
    - an argument attributed to Penington that decoherence terms would be visible at the LHC; if it holds, "the window closes";
    - an unstable vector mode, which Sajjad argues is non-dynamical;
    - an analogy with the conformal-factor problem;
    - Banks–Peskin–Susskind heating ("whether PQG heats is unclear");
    - energy non-conservation;
    - Fuentes on the unexplained source of randomness;
    - Rovelli's bet against the theory;
    - "fix-proliferation."
- **Penington's LHC argument: no paper found.** Searches turned up no Penington arXiv paper. The argument is known here only through Oppenheim's blog. — [Substack](https://superposer.substack.com/p/postquantum-gravity-a-status-update); [search showing only the bet](https://www.ucl.ac.uk/news/2023/dec/new-theory-unites-einsteins-gravity-quantum-mechanics)
- **Torsion-balance noise mapping, peer-reviewed 2026.** Mohanta & Shikano, "Torsion balances as operational probes of semiclassical gravity: matched-filter bounds, torque-diffusion constraints, and quantum-noise benchmarks," *Phys. Rev. D* 114, 124052 (2026); arXiv:2608.26096 (v1 26 Aug 2026); DOI 10.1103/q63f-c85h. Read: abstract. — [arXiv](https://arxiv.org/abs/2608.26096)
  - Gives a conservative white torque-noise bound **D_τ ≲ 2.4×10⁻²³ N² m² s** from the Yan et al. torsion balance (0.3 µrad/√Hz at 2.5 mHz).
  - A single D_τ is meaningful only in the Markovian white-noise limit; coloured models need the full residual spectrum.
  - Room-temperature Cavendish benchmarks: thermal angle ASD 1.36×10⁻⁴ rad/√Hz; SQL 3.25×10⁻¹² rad/√Hz.
  - The abstract does not mention Oppenheim's PQCG. Converting D_τ to Oppenheim's D₂ is **not done in the abstract.**
- **Related hybrid model: neutron-star bounds.** Piccione, "Gravitational Poissonian Spontaneous Localization model of hybrid quantum-classical Newtonian gravity: energy increase and experimental bounds," *Class. Quantum Grav.* 43, 165005 (2026); arXiv:2602.19377 (v1 22 Feb, v2 13 Sep 2026); DOI 10.1088/1361-6382/ae92e5. Read: abstract. — [arXiv](https://arxiv.org/abs/2602.19377)
  - GPSL is a Tilloy–Diósi-type hybrid, not Oppenheim's PQCG.
  - Allowing separate smearing lengths r_G ≠ r_C can cut feedback heating by **>60 orders of magnitude** when r_G = 10 r_C, "in some situations."
  - New lower bounds on parameters come from neutron-star temperature, radius and mass. **The numbers are not in the abstract.**
- **Criticism: Diósi on divergences (2024).** Diósi, "The classical-quantum hybrid canonical dynamics and its difficulties with special and general relativity," *Phys. Rev. D* 110, 084052 (2024); arXiv:2404.07723 (v2 22 Oct 2024). Read: abstract. — [arXiv](https://arxiv.org/abs/2404.07723)
  - The mandatory decoherence and diffusion terms "are divergent in special and general relativistic extensions."
  - It is unknown whether any renormalisation can reconcile Markovian decoherence and diffusion with relativity.
  - It refers to "the recently proposed general relativistic postquantum theory" without naming Oppenheim, and argues its pending problems will not be solved if Markovian diffusion and decoherence are incompatible with relativity.
- **Criticism: Diósi on the 2026 PRX paper. No specific reply found.** I found no Diósi paper or comment specifically on Oppenheim & Weller-Davies PRX 2026. The 2024 PRD is the closest documented criticism. It predates the PRX publication but post-dates the 2023 arXiv version.
- **Adjacent dispute (late 2025): does classical gravity entangle quantum fields?**
  - **Diósi**, "No, classical gravity does not entangle quantized matter fields," arXiv:2511.00852 (Nov 2025). A comment on Aziz & Howl (*Nature* 2025), arguing that a quantum-field re-calculation shows no entangling effect.
  - **Marletto, Oppenheim, Vedral & Wilson**, arXiv:2511.07348. In the non-relativistic limit used, the interaction is ultra-local and produces no entanglement.
  - Read: search snippets only. — [arXiv 2511.00852](https://arxiv.org/abs/2511.00852v1); [arXiv 2511.20717 (Sienicki comment)](https://arxiv.org/pdf/2511.20717)
  - **Relevance:** this bears on whether a BMV entanglement witness (wiki GT12) cleanly excludes classical gravity.

### Inferences
- The visible ceiling (D₂,tensor ≲ 3.3×10⁻⁶⁷, D₂,scalar ≲ 4×10⁻⁶⁶) and the unverified ~10⁻⁷¹ floor would put the window at roughly 4–5 orders, consistent with Oppenheim's "about five." **This is arithmetic on partly unverified numbers.**
- **"~9 / ~11 orders" vs "~5 orders" is not a contradiction.**
  - "~9 / ~11" is Janse's conservative, Newtonian-kernel, direct-force-noise result, which excludes differential (LPF) and atom-interferometer data.
  - "~5" is the covariant model with LIGO and LPF ceilings included.
  - For the wiki, record both, each with its parameterisation.
- **Two of the strongest ceilings rest on disputed inputs.** LPF is differential, and Oppenheim himself conjectures that its grey region violates covariance. The LHC argument is unpublished. So whether PQCG is nearly closed depends on contested inputs, not on a clean measurement.
- **The 2025–2026 gains are theoretical.** They come from mapping existing data into the covariant model, not from new dedicated experiments. Neither the torsion-balance PRD nor GPSL tests Oppenheim's PQCG directly.

### Gaps
- **Mass-standard variability.** No 2025–2026 bound on PQCG from kilogram-standard / mass-measurement variability was found. The searches turned up only the LIGO-mirror (Martynov) entry in Janse's table. If a specific "kilogram variability" paper exists, it was not located.
- **Covariant-model floor and LPF numbers.** The numerical decoherence floor and the LPF ceiling in Oppenheim & Sajjad v2 were not read (second half of the HTML, offset ≥100000).
- **PRX 2026 content.** The abstract and full text were not read; the arXiv ID match to 2302.07283 is unconfirmed.
- **Penington's LHC argument.** No written source found.
- **Unverified preprints (excluded).**
  - A Zenodo preprint ("exact profile-robust diffusion-decoherence product bound in two-coupling PQCG", attributed to Mikhail Petrov, 2026).
  - An aggregator item claiming that "the volume in the matter-wave bound on PQCG is set by a smearing length" (l < 2 nm excluded against the GW tensor ceiling; a possible XENONnT exclusion of larger lengths if decoherence stays Markovian up to X-ray frequencies).
  - Neither could be traced to a primary arXiv record: [Zenodo listing](https://globalresearchspace.com/space?star=W7202282162); [aggregator](https://mail.scholarbro.com/p/476538-the-volume-in-the-matter-wave-bound-on-postquantum-classical-gravity-i). **Do not cite without locating the primary source.**
- **Bassi-group diffusion paper.** arXiv:2501.13030 was mentioned by a search summary as a 2025 Bassi diffusion paper; not opened, contents unknown.

---

## Q2. Diósi–Penrose (DP) gravity-related collapse: latest lower bound on R₀

### Takeaway
**Bounds (Diósi convention):**
- **XENONnT (PRL 2026)** gives the current best Markovian DP bound: **R₀ > 4.9×10⁻¹⁰ m (90% CL)** and **R₀ > 4.5×10⁻¹⁰ m (95% CL)**. That is about 8× Gran Sasso 2021, and the collaboration calls it a factor of ~5 over the previous best (Majorana).

**What survives:**
- The parameter-free Penrose prescription (R₀ = nuclear zero-point spread) stays excluded (Gran Sasso 2021).
- Coloured-noise, dissipative and relativistic variants are **not** generically excluded.
- A 2024 analysis puts a soft upper bound R₀ ≲ 10⁻⁴ m from requiring effective macroscopic collapse. That leaves about **6 orders** open for Markovian DP.

### Cited Findings
- **XENONnT 2026, primary.** XENON Collaboration (E. Aprile et al., 176 authors), "Challenging Spontaneous Quantum Collapse with the XENONnT Dark Matter Detector," *Phys. Rev. Lett.* 136, 120201 (pub. 23 Mar 2026); DOI 10.1103/2jm3-4976; arXiv:2506.05507 (v1 5 Jun 2025, v2 24 Mar 2026). Read: abstract. — [arXiv](https://arxiv.org/abs/2506.05507); [PRL](https://journals.aps.org/prl/abstract/10.1103/2jm3-4976); [PubMed](https://pubmed.ncbi.nlm.nih.gov/41964993/)
  - **Data:** low-energy electronic recoils, 1–140 keV, first science run. The emission model includes electron–proton cancellation effects.
  - **Abstract:** new limits on **Markovian** CSL and DP. CSL improves by two orders of magnitude and, for the first time, excludes the originally proposed CSL parameter values. DP improves by a factor of five.
  - **Exact numbers are not in the abstract.** They come from the Curceanu et al. review below.
- **Curceanu et al. 2026 review, which supplies the numbers and conventions.** Curceanu, Bortolotti, Diósi, Manti, Piscicchia, "Did the Gran Sasso Experiment Rule Out the Diósi-Penrose Theory? Musing on the 2021 Result and the Present Experimental Status," arXiv:2610.35608 (v1 26 Oct 2026; preprint, journal not named). Read: HTML via fetch summary. — [arXiv HTML](https://arxiv.org/html/2610.35608)

  | Experiment | Bound | CL | Convention / details |
  |---|---|---|---|
  | Gran Sasso 2021 (Donadi et al., *Nat. Phys.* 17, 74–78) | R₀ > 0.54×10⁻¹⁰ m (5.4×10⁻¹¹ m) | 95% posterior | Ge, 1.0–3.8 MeV, ~62 days |
  | Majorana Demonstrator 2022 (Arnquist et al., *PRL* 129, 080401; erratum *PRL* 130, 239902 (2023)) | R_DP > (2.54 ± 0.03)×10⁻¹⁰ m | 95% | Majorana normalisation; ≈ 8.7×10⁻¹¹ m in Diósi convention. 37.5 kg·yr, 19–100 keV |
  | XENONnT 2026 | R₀ > 4.9×10⁻¹⁰ m | 90% | Diósi convention; 1.16 t·yr, 1–140 keV; low-energy emission theory (Piscicchia et al. 2024); local significance 0.2σ |
  | XENONnT 2026 | R₀ > 4.5×10⁻¹⁰ m | 95% | Diósi convention; ≈ 8.3× the Gran Sasso 95% bound |

  - **Penrose's parameter-free value** for Ge at liquid-nitrogen temperature: R_P ≈ 0.05×10⁻¹⁰ m ≈ 5×10⁻¹² m (Debye–Waller). Excluded by Gran Sasso.
  - **Conventions:** Diósi vs Penrose normalisations differ by 8π in the emission rate. With rate ∝ R₀⁻³, the cutoff shifts by (8π)^{1/3}. Majorana and XENONnT values "cannot be read off the printed numbers directly"; compare only in the Diósi convention. Atomic-correlation corrections: Manti et al., arXiv:2608.07205 (not read).
  - **Survivors:** coloured / non-Markovian noise is "not ruled out generically," since high-frequency suppression can weaken MeV/keV photon bounds, but such models must be specified quantitatively. Dissipative and relativistic extensions are likewise not generically ruled out. Penrose's lifetime criterion alone is untestable this way, because it predicts no radiation without a dynamics.
- **Earlier XENONnT-data analysis (different convention).** arXiv:2209.15082 ("New Limits on Spontaneous Wave Function Collapse Models with the XENONnT Data," 2022) quoted R_DP > 2.8×10⁻⁹ m (95%), "a factor of 5.7 improvement over 4.94×10⁻¹⁰ m." That convention is not comparable with the 2026 Diósi-convention figure. — [arXiv PDF](https://arxiv.org/pdf/2209.15082) (search snippet only; not read)
- **Upper side of the window.** Figurato, Dirindin, Gaona-Reyes, Carlesso, Bassi, Donadi, "On the effectiveness of the collapse in the Diósi–Penrose model," *New J. Phys.* 26, 113004 (2024); arXiv:2406.18494; DOI 10.1088/1367-2630/ad8c77. Read: abstract. — [arXiv](https://arxiv.org/abs/2406.18494)
  - Requiring effective macroscopic collapse shows "not all macroscopic systems collapse effectively." A relaxed requirement gives **R₀ ≲ 10⁻⁴ m**, which the authors call "reasonable but somewhat arbitrary."
  - The experimental lower bound quoted there is R₀ ≳ 4×10⁻¹⁰ m. It pre-dates XENONnT 2026, so its convention is unclear (see Inferences).
- **Wiki baseline check.** The wiki's GT15 records R₀ > 4.5×10⁻¹⁰ m, which matches the XENONnT 95% figure. The 4.9×10⁻¹⁰ m (90%) figure also matches. **Consistent.**
- **Unreliable secondary source.** A GitHub pull request from an unrelated personal "ledger" project repeats the 4.9 (90%) figure and notes a 4.4×10⁻¹⁰ (95%) value from a ResearchGate excerpt. Not a primary source — [GitHub PR](https://github.com/ejhong/aletheia/pull/484).

### Inferences
- **Open Markovian-DP window, Diósi convention:** ~4.5×10⁻¹⁰ m ≲ R₀ ≲ 10⁻⁴ m, about 5–6 orders, with a soft upper end.
- **Figurato's "4×10⁻¹⁰ m" is most likely Majorana's original, pre-erratum number** in Majorana's own normalisation, not the Diósi convention (Diósi-convention Majorana ≈ 0.87×10⁻¹⁰ m per Curceanu). Wiki text citing a 2024 "4×10⁻¹⁰" bound should be checked for convention.
- **Possible 95% discrepancy.** Curceanu reports **4.5×10⁻¹⁰ m (95%)**; a ResearchGate excerpt gave 4.4×10⁻¹⁰ m. Treat 4.5 (95%) / 4.9 (90%) as authoritative pending a read of the PRL supplement.
- **X-ray bounds cannot test coloured DP.** All the strongest DP bounds are radiation (X-ray / γ) bounds. They constrain only the white-noise / Markovian model, and are exactly the bounds a coloured-noise cutoff would weaken. So "DP survives above 4.5×10⁻¹⁰ m" holds only for Markovian DP. For coloured DP, low-frequency mechanical or heating tests are the relevant ones, and they are much weaker for DP (see Q5).

### Gaps
- No 2026 DP bound newer than XENONnT PRL (Mar 2026) was found: none from underground, X-ray or heating data. A search for late-2026 Majorana, LEGEND or PandaX collapse analyses was not done.
- The XENONnT PRL full text and supplement were not read. The 90% and 95% numbers come through the Curceanu et al. review, which has Diósi and Piscicchia as co-authors and is the same group that built the emission theory.
- Manti et al. arXiv:2608.07205 (atomic correlation effects) was not read. It might shift the bound.

---

## Q3. Coloured-noise / non-Markovian collapse models (Gundhi–Diósi–Carlesso 2025; Diósi 2024 divergences)

### Takeaway
Gundhi, Diósi & Carlesso (now *Phys. Rev. A* 114, 012203, 2026) give a relativistic collapse master equation with a local field collapse operator and Lorentz-invariant **non-Markovian** noise. Locality preserves microcausality; non-Markovianity plus normal ordering gives a finite energy rate and no vacuum particle creation or tachyonic behaviour. **No gravitational (DP) version or experimental re-analysis is in its abstract.** Diósi's 2024 PRD is the companion negative result: Markovian decoherence and diffusion diverge in relativistic extensions.

### Cited Findings
- **Gundhi, Diósi, Carlesso, "Towards relativistic generalization of collapse models."** arXiv:2507.06954 (v1 9 Jul 2025, v2 9 Jul 2026); *Phys. Rev. A* 114, 012203 (pub. 9 Jul 2026); DOI 10.1103/g7xn-bwfs. **Peer-reviewed.** Read: abstract, introduction snippet. — [arXiv](https://arxiv.org/abs/2507.06954); [HTML v1](https://arxiv.org/html/2507.06954v1)
  - Earlier attempts hit microcausality violation, an infinite energy rate, and vacuum particle production. The proposed model avoids all three and "behaves well in the non-relativistic limit." A specific noise correlation function is introduced.
  - **Gravity and bounds:** the abstract does not mention a DP / gravitational extension, nor any consequence for X-ray bounds.
- **Parallel independent model.** Pei Wang, "Relativistic model of spontaneous wave-function localization induced by non-Hermitian colored noise," arXiv:2501.07050. Reports a vanishing energy-production rate. Read: search snippet only. — [arXiv PDF](https://arxiv.org/pdf/2501.07050)
- **Diósi 2024, the Markovian no-go side.** *Phys. Rev. D* 110, 084052; arXiv:2404.07723 (covered under Q1). Markovian decoherence and diffusion terms diverge in special- and general-relativistic extensions. — [arXiv](https://arxiv.org/abs/2404.07723)
- **Implication for X-ray bounds, stated by the experimentalists.** High-frequency noise suppression can weaken MeV/keV photon bounds. Coloured models "must be specified quantitatively and tested at other frequencies." — [Curceanu et al. 2026](https://arxiv.org/html/2610.35608)
- **Mechanical-test caveat.** Mohanta & Shikano 2026: torque-noise data reduce to one diffusion coefficient only for white noise; coloured models need the full residual spectrum. — [arXiv 2608.26096](https://arxiv.org/abs/2608.26096)

### Inferences
- **The theory direction (2024–2026) is converging on non-Markovian noise** as the only route to relativistic collapse, or relativistic hybrid classical–quantum dynamics. This undercuts the *scope* of the strongest experimental bounds (XENONnT, LIGO/LPF ceilings via Markovian modelling), which assume white noise up to keV or audio frequencies.
- **A cutoff adds a free parameter.** A coloured DP with a frequency cutoff below ~keV would escape XENONnT but adds a parameter, the noise correlation time. The model then becomes less falsifiable, which matches Oppenheim's own "fix-proliferation" worry for PQCG.
- **Whether the Gundhi–Diósi–Carlesso construction extends to gravity is unknown** from what was read.

### Gaps
- No paper was found that applies the Gundhi–Diósi–Carlesso framework to the DP / gravitational case or derives new bounds from it.
- The full text was not read, so its noise correlation function and the resulting cutoff frequency (which decides which experiments still bite) are unknown here.

---

## Q4. Schrödinger–Newton (semiclassical self-gravity) tests, 2025–2026

### Takeaway
**One experimental result was found: Yan et al., *Phys. Rev. D* 111, 082007 (2025).** A cavity-coupled torsion pendulum reached 0.3 µrad/√Hz at the 2.5 mHz Schrödinger–Newton frequency over ~3 months and found "no evidence supporting semiclassical gravity." The abstract gives **no exclusion limit**, so the S–N prediction is not yet excluded as far as this pass could verify. Mohanta & Shikano 2026 turn the same data into a white-torque-noise bound.

### Cited Findings
- **Yan et al. 2025.** Tianliang Yan, Yubao Liu, Leonid Prokhorov, Jiri Smetana, Haixing Miao, Yiqiu Ma, Vincent Boyer, Denis Martynov et al. (~20 authors), "First result for testing semiclassical gravity effect with a torsion balance," *Phys. Rev. D* 111, 082007 (2025); DOI 10.1103/PhysRevD.111.082007; arXiv:2411.17817 (v1 26 Nov 2024, v2 5 Aug 2025). Read: abstract. — [arXiv](https://arxiv.org/abs/2411.17817)
  - **Setup:** cavity finesse >350,000; torsion pendulum eigenfrequency 0.6 mHz, Q > 50,000.
  - **Result:** "no evidence supporting semiclassical gravity was found." The abstract lists challenges and proposes new approaches.
- **Re-analysis of the same data.** Mohanta & Shikano, *PRD* 114, 124052 (2026): D_τ ≲ 2.4×10⁻²³ N² m² s (white torque noise). They argue the Page–Geilker and Fedida–Kent semiclassical tests reduce to the same matched-filter problem, and state the work is not "a direct test of the full relativistic semiclassical Einstein equation." — [arXiv](https://arxiv.org/abs/2608.26096)
- **Proposals (2015–2016, older).** Großardt, Bateman, Ulbricht, Bassi, arXiv:1510.01696 (optomechanical spectral-shift test); Gan, arXiv:1512.04183 (double-peak signature; favours low-frequency, dense materials such as W and Os). — [arXiv 1510.01696](https://arxiv.org/pdf/1510.01696); [arXiv 1512.04183](https://arxiv.org/pdf/1512.04183)
- **Distinction from PQCG.** Oppenheim stresses that PQCG is not mean-field gravity, unlike the semiclassical Einstein / S–N equations. So S–N bounds do not transfer to PQCG. — [Substack](https://superposer.substack.com/p/postquantum-gravity-a-status-update)
- **Related 2025 work:** "Testing the weak equivalence principle for nonclassical matter with torsion balances," arXiv:2512.06333. Title only (search result), not read. — [arXiv HTML](https://arxiv.org/html/2512.06333v1)

### Inferences
- The Yan et al. sensitivity is presumably still above the S–N signal; the authors' emphasis on "challenges" and "new approaches" suggests this. **Not verified:** the abstract gives no signal-to-sensitivity ratio.

### Gaps
- No quantitative 2025–2026 S–N exclusion was found. The full text of Yan et al. 2025 (how far the S–N prediction sits from the reached sensitivity) was not read.
- No levitated-particle or BEC S–N test from 2025–2026 was found.

---

## Q5. Spontaneous heating / force-noise bounds from cold mechanical systems (LISA Pathfinder, cantilevers, levitated particles)

### Takeaway
**Collapse (CSL / DP):**
- Mechanical and heating tests matter mainly for **CSL** and for **coloured / dissipative** variants. For Markovian DP they are not competitive with XENONnT.
- A 2026 two-nanosphere proposal reaches X-ray-comparable CSL bounds but explicitly **cannot improve DP in the near future.**

**Classical gravity:**
- **LISA Pathfinder** is the strongest "ceiling" input for PQCG in both the Janse (excluded as differential) and Oppenheim–Sajjad (included) analyses.
- Neutron-star heating bounds a related hybrid model (GPSL).

### Cited Findings
- **Two-nanosphere CSL proposal, 2026.** arXiv:2604.21705 (April 2026; authors not recorded). Proposes bounding the CSL rate through Coulomb-mediated reduction of the thermal variance of two nanospheres' differential motion. Bounds would be "comparable to those obtained from X-ray emission experiments" and "surpass those set by bulk-heating ones"; the setup "cannot provide improved constraints for the Diósi–Penrose model in the near future." **Preprint; proposal, not a measurement.** Read: search snippet only. — [arXiv PDF](https://arxiv.org/pdf/2604.21705)
- **Dissipative collapse from levitated optomechanics (older, 2024).** "Experimental bounds on linear-friction dissipative collapse models from levitated optomechanics," arXiv:2401.04665. Title only. — [arXiv](https://arxiv.org/abs/2401.04665v1)
- **Micromagnet experiment (older, 2020, *Phys. Rev. Research*).** Bounds on dissipative CSL and DP; dissipative CSL with collapse-noise temperature below 1 nK ruled out. Search summary only; citation details not recorded. — [Glasgow eprint](https://eprints.gla.ac.uk/251557/1/251557.pdf)
- **LISA Pathfinder in PQCG.**
  - Janse 2024: FOM 1.78×10⁻⁵ m²/s³, ~19 orders better than Cavendish, but excluded from conservative bounds as a differential measurement. — [ar5iv](https://ar5iv.labs.arxiv.org/html/2403.08912)
  - Oppenheim–Sajjad 2026: the LPF excess noise bounds one combination of (α, β). — [arXiv](https://arxiv.org/abs/2605.05375)
- **Levitated and mechanical FOMs in PQCG** (Janse 2024): Gisler nanowire 0.298; Fuchs magnetic levitation 5.92; Liang optical levitation 121; LIGO mirror 1.85 (m²/s³). — [ar5iv](https://ar5iv.labs.arxiv.org/html/2403.08912)
- **Torsion balances.** D_τ ≲ 2.4×10⁻²³ N² m² s (Mohanta & Shikano 2026, from Yan et al.). — [arXiv](https://arxiv.org/abs/2608.26096)
- **Neutron-star heating** for the GPSL hybrid gravity model (Piccione 2026, *CQG*). Numbers not in the abstract. — [arXiv](https://arxiv.org/abs/2602.19377)
- **Heating in PQCG itself is unresolved.** Oppenheim: "whether PQG heats is unclear," with the Banks–Peskin–Susskind objection cited. — [Substack](https://superposer.substack.com/p/postquantum-gravity-a-status-update)

### Inferences
- **For DP, mechanical tests are a secondary channel.** Their value is in constraining coloured DP, where X-ray bounds are weakened, but no 2025–2026 paper was found that does this quantitatively for gravitational collapse.
- **For PQCG, the open question is whether differential measurements (LPF) and phase measurements (atom interferometry) legitimately bound D₂.** Janse says "questionable"; Oppenheim–Sajjad use LPF but conjecture its exclusive region is non-covariant. That interpretive choice, not new data, moves the window by many orders.

### Gaps
- No 2025–2026 cantilever (e.g., Vinante-type) or LISA Pathfinder re-analysis specific to CSL / DP heating was located this pass.
- The CSL numerical bounds from XENONnT 2026 (λ at r_C = 10⁻⁷ m) were not extracted; only "two orders of magnitude improvement" and "originally proposed values excluded" are confirmed.
- Authors, venue and numbers for arXiv:2604.21705 were not read.
