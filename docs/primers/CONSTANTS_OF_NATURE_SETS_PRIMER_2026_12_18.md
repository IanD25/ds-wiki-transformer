# The constants of nature as sets: patterns and anti-patterns (primer, 2026-12-18)

**For:** Ian. **Question (his):** look at the constants of nature critically, as natural sets; how do the categories break out, and are there patterns or anti-patterns? **Mode A** (established science); no conjecture, no wiki change.

**Chart:** `data/reports/constants_2026_12/constants_by_set.png`. **Numbers and checks:** `constants.json`, `pattern_checks.json` (same folder), made by `scripts/constants/constants_sets.py`.

**Sources for the values (checked this session):** CODATA 2022 (NIST pages: α, m_p/m_e, Planck mass); PDG 2024 summary tables and the QCD and electroweak reviews (lepton, quark, W, Z and Higgs masses, α_s, sin²θ_W, G_F); NuFIT 6.0 (arXiv:2410.05380, Table 1; normal ordering with Super-K atmospheric data); UTfit 2022 (arXiv:2212.03894; Wolfenstein λ and A); Planck 2018 VI (arXiv:1807.06209, abstract); neutron EDM (Abel et al. 2020, arXiv:2001.11966). **Named theory results below are from memory and not checked this session;** each is marked *(not checked)*.

---

## 1. First, the filter: which numbers count

- **Constants with units are partly our choice.** c, ħ, G, k_B and e change their numerical value when we change units, and since 2019 the SI simply *defines* most of them. They are conversion factors, not facts about nature. Only **unit-free** numbers are. *Established* (dimensional analysis).
- **Most listed constants are derived.** CODATA lists hundreds, but most are combinations of a few (the Rydberg constant is α² m_e c / 2h). Relations among derived constants are true by definition. These are left out.
- **What is left** is about 26 numbers for particle physics, about 19 in the Standard Model plus about 7 for neutrinos, and about 6 for cosmology. *Established*; the exact count depends on conventions.
- **One more filter: many of these numbers "run".** The force strengths and quark masses change with the energy at which you measure them. Values here are quoted at the Z-boson mass (91 GeV) or at 2 GeV. Any pattern has to say at which energy it holds.

The chart shows 32 of these numbers in 8 natural sets. A few are not independent of each other, such as m_H/v and the Higgs self-coupling.

## 2. The sets

| Set | What is in it | Range |
|---|---|---|
| **Force strengths** | α = 1/137.036; α_s = 0.118; sin²θ_W = 0.231; gravity for a proton α_G = 5.9 × 10⁻³⁹ | 10⁻³⁹ to 0.2 |
| **Matter masses** (as Yukawa couplings, mass ÷ the Higgs scale v = 246.2 GeV) | e 2.9 × 10⁻⁶, μ 6.1 × 10⁻⁴, τ 0.010; u 1.2 × 10⁻⁵, d 2.7 × 10⁻⁵, s 5.4 × 10⁻⁴, c 0.0073, b 0.024, **t 0.991** | 5½ orders |
| **Neutrinos** | only lower bounds from the mass differences: ≥ 3.5 × 10⁻¹⁴ and ≥ 2.0 × 10⁻¹³ of v | ~7 orders below the electron |
| **Mixing angles** | quarks: sin θ₁₂ = 0.225 (Cabibbo), sin θ₂₃ ≈ 0.042; leptons: sin θ₁₂ = 0.555, sin θ₂₃ = 0.686, sin θ₁₃ = 0.149 | 0.04 to 0.7 |
| **Higgs and weak bosons** | m_H/v = 0.509; Higgs self-coupling λ = 0.129; m_W/m_Z = 0.881 | near 1 |
| **Mass ratios and the gravity gap** | m_e/m_p = 1/1836.15; m_p/m_Planck = 7.7 × 10⁻²⁰; v/m_Planck = 2.0 × 10⁻¹⁷ | 10⁻²⁰ to 10⁻³ |
| **Unexplained near-zeros** | strong-CP angle θ̄ ≲ 10⁻¹⁰ (scale from the neutron EDM); dark-energy density in Planck units 1.1 × 10⁻¹²³ | the two smallest numbers in physics |
| **Cosmology** | baryon-to-photon ratio η = 6.1 × 10⁻¹⁰; dark matter / ordinary matter = 5.36; dark energy / matter today = 2.18; spectral tilt n_s = 0.965 | 10⁻⁹ to 5 |

## 3. Patterns

1. **Most constants are not "natural".** A physicist's default expectation is that a unit-free number should be roughly 0.1 to 10 (the shaded band on the chart). Only about a third of the numbers are. The rest are small, some absurdly so. *Established* as a fact; *open* as to why.
2. **The three famous small numbers are named open problems:**
   - the **hierarchy problem**: v/m_Planck = 2 × 10⁻¹⁷, the weakness of gravity seen from particle physics;
   - the **cosmological-constant problem**: 10⁻¹²³;
   - the **strong-CP problem**: θ̄ ≲ 10⁻¹⁰, a number that could be anything up to about 1 but seems to be zero.

   These are the main reason "naturalness" is a live research theme. *Established* as problems.
3. **Matter comes in three generations, each heavier than the last,** in all three families (charged leptons, up-type quarks, down-type quarks). *Established.*
4. **The top quark's coupling is 0.991,** within 1% of exactly 1. Of all the matter couplings only it is "natural", and why is unknown. Combined with the Higgs self-coupling (0.13), it puts our vacuum close to the edge of stability *(not checked: Degrassi et al. 2012)*. *Supported* as a calculation; its meaning is debated.
5. **Two striking mass–mixing coincidences, one explained and one not.**
   - **The Cabibbo angle equals √(m_d/m_s):** 0.2252 against 0.2242, within 0.4%. A known relation, and it follows from a particular simple form of the quark mass matrix *(not checked: Gatto–Sartori–Tonin 1968; Weinberg 1977; Fritzsch)*. *Supported.*
   - **The Koide relation** for the charged leptons. (m_e + m_μ + m_τ) / (√m_e + √m_μ + √m_τ)² = 0.666664, against 2/3. That is off by 2.2 × 10⁻⁶, well inside the τ-mass uncertainty (5 × 10⁻⁶) *(not checked: Koide 1981)*. It fails for the quarks (0.85 and 0.73). *Supported as a numerical fact; unexplained;* treat any "explanation" with caution.
6. **Gravity is the outlier force,** weaker by about 36 orders of magnitude. Together with α, it sets the sizes of atoms, planets and stars by derivation, not by fit *(not checked: Carr & Rees 1979)*. *Established.*

## 4. Anti-patterns (where the expected pattern fails)

1. **No single law spaces the generations.** The heavier-to-lighter mass ratios are 207 and 17 (leptons), 589 and 136 (up quarks), and 20 and 45 (down quarks). They differ between families and are not constant within one. So there is no clean "each generation is X times heavier" rule. Models like Froggatt–Nielsen write the masses as powers of one small number with chosen integer powers *(not checked: Froggatt & Nielsen 1979)*, but they fit; they do not predict.
2. **Quark mixing and lepton mixing look opposite.** Quark angles are small and graded (13°, 2.4°, about 0.2°); lepton angles are large (34°, about 43–48°, 8.6°). Any theory that treats quarks and leptons alike must explain why their mixing is so different. *Established* fact; open problem.
3. **Neutrinos break the matter pattern.** Their masses sit at least 7 orders of magnitude below the electron's, far below the other matter particles. This is the main reason most physicists think neutrino mass comes from a different mechanism, the "seesaw" idea *(not checked)*. *Supported* (mainstream view, not proven).
4. **The cosmology ratios depend on when you look.** Dark energy / matter = 2.2 *today*, but it was tiny in the past and will be huge later. So "why are they similar now?" is partly a fact about our epoch, not about the laws. Dark matter / ordinary matter = 5.4 does not change in this way and is a real open question. *Established* (the time dependence).
5. **The set as a whole shows no more simple relations than random numbers.** *(Exploratory test, run today, not pre-registered.)* I counted pairs of constants whose ratio of exponents is within 1% of a simple fraction (p/q with |p|, q ≤ 4). The real constants give **3.9%** of pairs. Sets of random numbers over the same range give **5.9%** on average (95% range 3.6–8.6%). So the constants are *not* richer in simple power relations than chance. Any single coincidence (Koide, the Cabibbo relation) must be judged on its own, with its own null test. This is the numerology guardrail in numbers.

## 5. What this means for your question

- **"Do the constants follow power laws as a set?"** No evidence beyond chance (anti-pattern 5). The structure that does exist lives inside particular sets, not across all of them.
- **The interesting structure is in three places,** all known to physics:
  - the **flavour puzzle**: the masses and mixings of matter (patterns 3–5, anti-patterns 1–3);
  - the **naturalness problems**: the tiny numbers (pattern 2);
  - **derived scales**: how α and gravity set the sizes of things (pattern 6).
- **Candidate questions to gate next,** if you want one:
  - **(a)** Is Koide's 2/3 more than chance? A null test like the one above is doable at home, and a literature already exists, so the gate would likely say FOLD.
  - **(b)** Is there structure in the masses and mixings beyond the known mass-matrix forms? This is the most crowded field in particle theory, so it is a likely FOLD.
  - **(c)** A primer on Carr–Rees: how a handful of constants set the size of atoms, stars and people. Established science, no gate needed, and probably the most rewarding read.

## Limits

- Values are rounded central values; uncertainties are in the source tables. Quark masses depend on the scheme and energy at which they are quoted.
- The neutrino points are lower bounds (lightest neutrino set to zero), and the θ̄ point is an order-of-magnitude scale from an upper limit, not a measurement.
- The numerology test used one rule, chosen without seeing its result, but it was not pre-registered; it is descriptive.
