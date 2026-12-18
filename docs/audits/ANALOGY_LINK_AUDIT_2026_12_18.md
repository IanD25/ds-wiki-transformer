# Analogy-link audit — results (2026-12-18)

**Mode A (curation).** The rubric ([ANALOGY_LINK_AUDIT_RUBRIC_2026_12_18.md](ANALOGY_LINK_AUDIT_RUBRIC_2026_12_18.md)) was fixed before rating. No wiki writes; the proposed fixes need the owner's decision. Data: `data/reports/analogy_audit_2026_12/` (pair file, the two blind ratings, `final_codes.json`).

## Headline

**Only 36 of the wiki's 115 established `analogous to` pairs (31%) share mathematics.**
- **51 (44%) are metaphors:** the shared element is a word or idea, such as "both are ceilings", "both are irreversible" or "both maintain integrity".
- **28 (24%) are real connections of another kind:** one derives from, uses or tests the other, so another link type fits.

The link type's own definition is "same mathematical structure, different domain".

## Method and agreement

- Two blind raters (separate subagents) coded all 115 pairs.
- **Agreement:** 93% on the seven codes (Cohen's κ = 0.90), and 97% on the binary split shared maths vs not (κ = 0.94).
- **Disagreements:** 8, settled by the coordinator with reasons recorded in `final_codes.json`.

| Code | Pairs |
|---|---|
| EQ shared equation | 16 |
| CON shared construction | 7 |
| PAR shared parent law | 10 |
| BND shared bound or optimum form | 3 |
| **Shared mathematics, total** | **36** |
| REL related, not analogous | 28 |
| MET metaphor | 51 |
| UNC unclear | 0 |

## Metaphor links (51)

| # | A | B | Why no shared mathematics |
|---|---|---|---|
| 2 | Ashby's Law of Requisite Variety | Liebig's Law of the Minimum | Variety inequality vs a min operator; only the idea of 'limits' is shared. |
| 3 | Liebig's Law of the Minimum | Fundamental Thermodynamic Relation | dU = TdS - PdV + sum mu dN contains no minimum operator; the 'binding term' parallel is not on the page. |
| 4 | Richardson Effect (Fractal Measurement) | Walther's Law of Facies | Fractal power law vs a qualitative facies correspondence; shared idea of scale dependence only. |
| 5 | Lotka–Volterra Predator–Prey Equations | Feigenbaum Universality | LV is a 2D conservative system with no period doubling; Feigenbaum constants are not in it. |
| 6 | Homeostasis Principle | Le Chatelier's Principle | Linear feedback ODE vs Gibbs-energy equilibrium shift; shared idea of opposing perturbation. |
| 7 | Molecular Clock Hypothesis | Radioactive Decay (Gamow Tunneling) | Linear divergence clock vs a WKB decay-constant formula; shared idea of dating. |
| 9 | Faraday's Laws of Electrolysis | Central Dogma of Molecular Biology | Electrolysis mass law vs codon counting; 'discrete units' is a word-level parallel. |
| 12 | Gödel's Incompleteness Theorems | Heisenberg Uncertainty Principle | A logical undecidability vs a variance bound; 'self-reference' is not in Heisenberg's form. |
| 14 | Shannon Source Coding Theorem | Second Law of Thermodynamics | Both are inequalities ('one-way'), but on unrelated quantities. |
| 15 | Shannon Noisy-Channel Coding Theorem | Heisenberg Uncertainty Principle | Channel capacity vs commutator variance bound; shared idea of an information limit. |
| 22 | Cook-Levin Theorem — NP-Completeness | Feigenbaum Universality | Universal bifurcation constants vs NP-completeness; 'universality' is the shared word. |
| 23 | Cook-Levin Theorem — NP-Completeness | Gödel's Incompleteness Theorems | P vs NP hardness vs unprovability; 'true but efficiently unprovable' is a metaphor. |
| 24 | Nyquist-Shannon Sampling Theorem | Heisenberg Uncertainty Principle | Real shared root (Fourier duality), but the stated results differ: the sampling theorem is not an uncertainty bound; the classical partner o |
| 25 | CAP Theorem | Heisenberg Uncertainty Principle | Logical impossibility of three properties vs a variance bound; shared idea of trade-off. |
| 26 | Amdahl's Law | Carnot's Theorem | 1/(1-f) and 1 - Tc/Th are different forms; 'efficiency ceiling' is the shared idea. |
| 27 | Little's Law | Bernoulli's Principle | L = lambda W vs Bernoulli's energy integral; no shared equation. |
| 28 | Little's Law | Fick's Laws of Diffusion | Little's occupancy identity is not a flux-gradient law or continuity equation. |
| 29 | No Free Lunch Theorem | Second Law of Thermodynamics | Averaged-performance equality vs entropy inequality; 'no free lunch' is a slogan. |
| 30 | No Free Lunch Theorem | Principle of Least Action | NFL equality has no variational structure; the link is verbal. |
| 32 | FLP Impossibility Theorem | Gödel's Incompleteness Theorems | FLP's bivalence argument differs from Godel's diagonal construction; shared idea of an undecided state. |
| 33 | Byzantine Fault Tolerance | Homeostasis Principle | n >= 3f+1 vs a feedback ODE; shared idea of robustness. |
| 35 | Time Hierarchy Theorem | Second Law of Thermodynamics | Strict class containment vs entropy increase; 'irreversibility of resources' is metaphor. |
| 37 | Principle of Lateral Continuity | Walther's Law of Facies | Qualitative stratigraphic principles with no shared formal structure. |
| 47 | Hooke's Law | Fick's Laws of Diffusion | Hooke relates force to displacement (elastic, wave dynamics), not flux to gradient; only linearity is shared. |
| 48 | Hooke's Law | Fourier's Law of Heat Conduction | Hooke relates force to displacement, not flux to gradient; only linearity is shared. |
| 52 | Young's Modulus | Ohm's Law | Elastic stress-strain proportionality vs dissipative current-field law; only linearity is shared. |
| 53 | Young's Modulus | Fick's Laws of Diffusion | Elastic stress-strain vs diffusive flux-gradient law; governing equations differ, only linearity shared. |
| 62 | Hammond–Leffler Postulate | Le Chatelier's Principle | Hammond's TS-position heuristic has no shared equation with the Gibbs/van 't Hoff forms. |
| 64 | Malus's Law | Snell's Law of Refraction | cos^2 projection vs sine phase-matching; different forms and mechanisms. |
| 65 | Malus's Law | Beer–Lambert Law | cos^2 projection vs exponential attenuation; used together, not the same form. |
| 67 | Soundness of Arguments | PL Metatheory (Soundness and Completeness) | Argument soundness (valid + true premises) and proof-system soundness are different notions sharing a word. |
| 68 | Logical Form and Topic Neutrality | Church-Turing Thesis | Substitution-invariant validity vs a computability thesis; 'domain independence' is an idea. |
| 70 | Truth-Functionality and Valuations | Shannon Entropy | Valuations and entropy share a state space name, no shared equation. |
| 71 | Expressive Adequacy | Church-Turing Thesis | Functional completeness of connectives vs Church-Turing thesis; 'completeness' is a parallel idea. |
| 81 | Tautological Entailment | Shannon Entropy | Truth preservation vs entropy; 'lossless channel' is metaphor. |
| 82 | The Material Conditional | Maximum Entropy Principle | The material conditional is not a maximum-entropy solution; verbal parallel. |
| 84 | Modus Ponens and Core Inference Rules | Shannon Entropy | Inference rules vs entropy; 'truth conservation as lossless channel' is metaphor. |
| 85 | Reductio ad Absurdum and Conditional Proof | Natural Selection — Fisher's Fundamental Theorem | Proof by contradiction vs dW/dt = Var(w); metaphor. |
| 86 | QL Translation and Scope | Kolmogorov Complexity | Logical translation vs K(x); 'compression' is a metaphor. |
| 87 | Quantifier Inference Rules | Law of Large Numbers | Eigenvariable freshness vs LLN convergence; no shared mathematics. |
| 88 | The Empty Domain Problem | Bayes' Theorem | Empty domain vs Bayes' formula; 'zero prior' is a metaphor. |
| 89 | Identity, Descriptions, and Functions | Kolmogorov Complexity | Russell descriptions vs K(x); 'minimal description' is a pun. |
| 90 | Fine Structure Constant (α) | Heisenberg Uncertainty Principle | Both contain hbar; sharing a constant is not shared structure. |
| 92 | Fisher-Rao Metric | General Relativity — Einstein Field Equations | Chentsov and Lovelock uniqueness concern different objects; 'unique metric' is the shared word. |
| 97 | Black Hole Area Theorem | Mutual Information and Data Processing Inequalit | dA >= 0 vs I(X;Z) <= I(X;Y); monotonicity of different quantities. |
| 102 | Zamolodchikov c-Theorem | Mutual Information and Data Processing Inequalit | c decreases under RG vs I decreases under processing; different quantities, shared idea of monotonicity. |
| 103 | Zamolodchikov c-Theorem | Black Hole Area Theorem | Monotonicity of different quantities; shared idea of irreversibility. |
| 104 | a-Theorem (4D) | Second Law of Thermodynamics | a-anomaly monotonicity vs entropy increase; shared idea of irreversibility. |
| 108 | Non-Equilibrium Spacetime Thermodynamics | Crooks Fluctuation Theorem | A hypothetical gravitational Crooks theorem; GT07 states no fluctuation theorem. |
| 114 | Energy Cost of Sensing and Adaptation (Lan et al | Thermodynamic Uncertainty Relation — Scope and V | Exponential accuracy-cost law vs inverse-square TUR bound; different forms, shared idea of trade-off. |
| 115 | The Marginal Value Theorem — When to Stop Exploi | Growth as a Surface-Gain / Volume-Upkeep Balance | MVT is a marginal tangent condition g'(t*) = R*; von Bertalanffy size is a total gain = upkeep fixed point, not a marginal optimum. |

## Related, not analogous (28)

| # | A | B | The actual relation |
|---|---|---|---|
| 11 | Gödel's Incompleteness Theorems | Kolmogorov Complexity | Chaitin's incompleteness is derived using K; one is used to prove a version of the other. |
| 16 | Mutual Information and Data Processing Inequalit | Second Law of Thermodynamics | The second law for Markov dynamics (relative entropy to equilibrium is non-increasing) is derived from data-processing monotonicity; a deriv |
| 17 | Kolmogorov Complexity | Shannon Entropy | E[K(X)] ~ H(X) is a theorem connecting them; K is the individual-string counterpart, not the same equation. |
| 19 | Church-Turing Thesis | Gödel's Incompleteness Theorems | Church–Turing is a thesis with no diagonal proof on its page; it supplies the notion of effective axiomatisation used in Gödel's general sta |
| 31 | Comparison Sort Lower Bound — Ω(n log n) | Landauer's Principle | Landauer is applied to the log(n!) information the sort bound counts; a use, not a shared form. |
| 40 | Hamilton–Jacobi Equation | Schrödinger Equation | H-J is the hbar -> 0 limit of Schrodinger via psi = exp(iS/hbar); a derivation link. |
| 41 | Hamilton's Equations | Schrödinger Equation | Hamilton's equations are the classical limit of quantum dynamics; a derivation link. |
| 42 | Newton's Law of Cooling | Fourier's Law of Heat Conduction | Newton's cooling is a lumped relaxation law, not the gradient-flux law; one is an integrated consequence of transport. |
| 49 | Ampère's Circuital Law | Biot–Savart Law | Biot-Savart is the integral solution of Ampere's law; equivalent descriptions, a derivation link. |
| 69 | Propositional Logic (PL) | Cook-Levin Theorem — NP-Completeness | SAT is propositional satisfiability; Cook-Levin is a result about PL, not an analogue. |
| 72 | Tautology and Contradiction | Gödel's Incompleteness Theorems | An instructive contrast (PL decidable/complete vs arithmetic incomplete), not an analogy. |
| 73 | Tautological Entailment | PL Metatheory (Soundness and Completeness) | Metatheory validates proof systems against the entailment relation; a dependence. |
| 74 | The Material Conditional | Intuitionistic and Non-Classical Logics | Intuitionistic logic rejects/replaces the material conditional; a contrast link. |
| 75 | Explosion and Absurdity (Ex Falso Quodlibet) | Gödel's Incompleteness Theorems | Explosion explains why consistency (Godel's second theorem) matters; a motivational connection. |
| 76 | PL Metatheory (Soundness and Completeness) | Gödel's Incompleteness Theorems | PL completeness is the contrast case to Godel incompleteness. |
| 77 | The Empty Domain Problem | The Material Conditional | Vacuous truth over an empty domain is the material conditional with a false antecedent under restricted quantification; a real logical depen |
| 79 | Intuitionistic and Non-Classical Logics | Gödel's Incompleteness Theorems | Double-negation translation relates the two systems' consistency; a derivation link. |
| 80 | The Counterexample Method | Cook-Levin Theorem — NP-Completeness | Counterexample search in PL is a SAT instance; one is an instance of the other's problem. |
| 83 | Natural Deduction (Fitch System) | Church-Turing Thesis | Curry-Howard links natural deduction to typed lambda calculus, one of the CT models; a correspondence, not CT's form. |
| 93 | Bekenstein-Hawking Entropy | Von Neumann Entropy | Horizon entanglement entropy matches A/4G only under renormalisation caveats; a physical connection, not same form. |
| 95 | Hawking Radiation | Planck's Law of Black-Body Radiation | Hawking radiation's spectrum is Planck's law at T_H; an application of one in the other. |
| 98 | Sakharov Induced Gravity | Jacobson's Thermodynamic Derivation of Einstein  | Sakharov's induced G sets the entropy-area coefficient used in Jacobson's derivation; a dependence, not same construction. |
| 99 | Equivalence Principle | Newton's Laws of Motion | The equivalence principle is a statement about F = ma with m_i = m_g; extends/uses Newton. |
| 100 | Wilson's Renormalisation Group | Mutual Information and Data Processing Inequalit | Coarse-graining is a stochastic map, so the DPI applies to RG; an application. |
| 101 | Kadanoff Block Spin Transformation | Mutual Information and Data Processing Inequalit | Majority-rule block spin is a function of the spins, so the DPI applies; an application. |
| 106 | Generalised Second Law | Kullback-Leibler Divergence | GSL proofs use monotonicity of quantum relative entropy, the quantum generalisation of KL (Wall 2012); a uses link, not shared classical for |
| 111 | Jacobson Entanglement Equilibrium | Non-Equilibrium Spacetime Thermodynamics | Both are extensions of Jacobson 1995 in different directions; siblings, not the same form. |
| 113 | Thermodynamic Uncertainty Relation — Scope and V | Fluctuation-Dissipation Theorem | The TUR reduces to linear-response (FDT/Einstein-relation) behaviour near equilibrium; an extension link. |

## Shared mathematics (36), for reference

| # | A | B | Shared |
|---|---|---|---|
| 1 | Radioactive Decay (Gamow Tunneling) | Arrhenius Equation | Both are rate = attempt frequency x exp(-barrier) after renaming. |
| 10 | Henderson–Hasselbalch Equation | Nernst Equation | Both are standard value + constant x log(concentration ratio) from the mass-action equilibrium. |
| 13 | Shannon Entropy | Second Law of Thermodynamics | S = k ln Omega is H = log n for the uniform distribution; same functional after renaming. |
| 39 | Gauss's Law for Magnetism | Gauss's Law for Electricity | Both are divergence equations div X = source (source zero for B). |
| 43 | Coulomb's Law | Gauss's Law for Gravity | Coulomb's 1/r^2 law is equivalent to a Gauss divergence law of the same form as Gauss for gravity. |
| 44 | Newton's Law of Universal Gravitation | Coulomb's Law | F = C x1 x2 / r^2 in both. |
| 46 | Fick's Laws of Diffusion | Fourier's Law of Heat Conduction | flux = -coefficient x gradient, and the same diffusion equation. |
| 50 | Darcy's Law | Fick's Laws of Diffusion | Both are flux = -coefficient x gradient of a potential. |
| 51 | Darcy's Law | Ohm's Law | Darcy v = -(k/mu) grad P and Ohm J = sigma E = -sigma grad phi have the same form. |
| 54 | Gauss's Law for Electricity | Gauss's Law for Gravity | div E = rho/eps0 and div g = -4 pi G rho have the same form. |
| 55 | Ampère's Circuital Law | Faraday's Law of Induction | Both are curl equations curl X = source in Maxwell's set. |
| 66 | Beer–Lambert Law | Radioactive Decay (Gamow Tunneling) | Beer-Lambert and radioactive decay are the same first-order linear decay law, in space vs time. |
| 78 | QL Semantics and Validity | PL Metatheory (Soundness and Completeness) | Both state the same form, Γ ⊨ B iff Γ ⊢ B; PL completeness is the propositional fragment of Gödel 1930. |
| 91 | Von Neumann Entropy | Second Law of Thermodynamics | Von Neumann entropy is the Gibbs/Shannon functional on eigenvalues, reducing to ln Omega when uniform. |
| 94 | Hawking Radiation | Unruh Effect | With a = surface gravity, T_H = hbar kappa / 2 pi c k_B has the Unruh form. |
| 96 | Black Hole Area Theorem | Second Law of Thermodynamics | Four laws of BH mechanics map term-by-term to thermodynamics, dA >= 0 <-> dS >= 0, first law dM = (kappa/8piG)dA <-> dE = TdS. |
| 18 | Maximum Entropy Principle | Principle of Least Action | Both are extremum principles solved by variational methods with Lagrange multipliers. |
| 20 | Halting Problem — Turing Undecidability | Gödel's Incompleteness Theorems | Halting proof and Godel sentence use the same diagonal self-reference construction. |
| 21 | Rice's Theorem | Gödel's Incompleteness Theorems | Rice (via Kleene's recursion theorem or the halting diagonal) and Gödel (diagonal lemma) rest on the same fixed-point construction. |
| 34 | Time Hierarchy Theorem | Gödel's Incompleteness Theorems | The time hierarchy theorem is proved by diagonalisation, the same construction as Godel's. |
| 36 | Fermat's Principle of Least Time | Principle of Least Action | Both are variational principles delta integral = 0. |
| 110 | Choptuik Critical Collapse | Feigenbaum Universality | Both exponents come from linearising a renormalisation-type map about a fixed point with one unstable mode. |
| 112 | Covariance-Eigenvalue and Dominant-Mode Early-Wa | Correlation-Matrix Spectra at Criticality (Vinay | Both use the eigenvalue spectrum of a covariance/correlation matrix near a transition. |
| 8 | Nernst Equation | Landauer's Principle | Both are kT·ln(state ratio): the isothermal free energy of a change in accessible states (ΔF = kT ln Ω-ratio). The link description's inform |
| 38 | Principle of Cross-Cutting Relationships | Principle of Inclusions and Components | Both are special cases of relative-dating precedence: the cut or enclosed host feature predates the other. |
| 45 | Poiseuille's Law | Stokes' Law | Both are exact solutions of Stokes (zero-Reynolds) flow. |
| 56 | Boyle's Law | Charles's Law | Both are fixed-variable limits of PV = nRT (product vs ratio forms). |
| 57 | Boyle's Law | Gay-Lussac's Law | Both are fixed-variable limits of PV = nRT. |
| 58 | Boyle's Law | Avogadro's Law | Both are fixed-variable limits of PV = nRT. |
| 59 | Charles's Law | Gay-Lussac's Law | Both proportionalities to T are fixed-variable limits of PV = nRT. |
| 60 | Charles's Law | Avogadro's Law | V proportional to T and to n are both limits of PV = nRT. |
| 61 | Gay-Lussac's Law | Avogadro's Law | Both are fixed-variable limits of PV = nRT. |
| 63 | Raoult's Law | Henry's Law | Raoult and Henry are the two dilute-solution limits of the same solution thermodynamics. |
| 105 | Generalised Second Law | Jarzynski Equality | Both explicitly state the bound total entropy production >= 0 (dS_total >= 0; <Delta S_tot> = <W_diss>/T >= 0). |
| 107 | Non-Equilibrium Spacetime Thermodynamics | Jarzynski Equality | Both state entropy production >= 0 (sigma >= 0; W_diss >= 0) with equality at reversibility. |
| 109 | Non-Equilibrium Spacetime Thermodynamics | Seifert Stochastic Thermodynamics | Both state entropy production >= 0 (sigma >= 0; <s_tot> = D_KL >= 0). |

## Proposed fixes (owner decision)

> **APPLIED 2026-12-18 — option 1 (owner: "Retype them").** Migration `scripts/migrations/analogy_metaphor_retype_2026_12_18.py` (`gsw-analogy-audit-2026-12-18`):
> - new link type `loosely parallels` added to `link_type_definitions` (a data row; no schema change);
> - the 51 MET links retyped `analogous to` → `loosely parallels`, each description kept word for word with a dated note giving the audit reason (pattern tag `vocabulary-stacking-analogy`);
> - the one Key Connections prose row that mirrors a retyped link (F1 → F2) updated to match.
>
> `analogous to` now holds 110 links (the 64 audited non-MET links plus 46 not audited because they touch a conjecture or non-established entry). Code: `loosely parallels` added to the domain-boundary cross-domain list and the MCP server's valid types, and deliberately **not** to the result validator's supporting types (a shared idea is not support). The coordinate script treats it as `analogous to` for map 1 and the first test's key, so those results reproduce exactly (checked: 77 positives, map 2a AUC 0.632). The 28 related links and the over-claiming descriptions (e.g. pair 8) are not yet changed.

Falsifications and mistakes are preserved, never deleted. Options for the 51 metaphor links:
- **(1)** retype them to a new link type, for example `loosely parallels` (defined as "a shared idea with no shared mathematics"), keeping each original description and adding a dated note; or
- **(2)** keep `analogous to` and add a dated "[metaphor, no shared mathematics]" note to each description.

Option 1 is cleaner for any tool that reads link types; option 2 changes less.

For the 28 related links: retype each to the type that fits (`derives from`, `implements`, `tests`, `couples to`), proposed pair by pair from the reasons above, for owner review.

**Also:** several metaphor links carry descriptions that assert things the equations don't support. One example is pair 8, Nernst ~ Landauer: "information cost" is wrong, though both are kT·ln(ratio).
