# Pairs to rate (80)

Each pair: two entries, each entry's 'What It Claims' text and its mathematical form.

## Pair 1

**A:** Hamilton's Equations

**B:** Euler's Identity and Formula

**A — what it claims:**
```
A symplectic reformulation of mechanics using generalized coordinates q and momenta p. The Hamiltonian H (total energy) generates time evolution: ṗ = −∂H/∂q, q̇ = ∂H/∂p. Phase-space (q, p) has a natural geometric structure (symplectic form) preserved by Hamiltonian flow, making it the natural home of statistical mechanics and quantum mechanics.
```

**A — mathematical form:**
```
∂p/∂t = −∂H/∂q  |  ∂q/∂t = ∂H/∂p
```

**B — what it claims:**
```
Euler's formula: e^{iθ} = cos θ + i sin θ for all real θ. This connects the complex exponential to circular motion in the plane. The special case θ = π gives Euler's identity: e^{iπ} + 1 = 0, relating the five most fundamental constants of mathematics (e, i, π, 1, 0). Euler's formula is not merely a curiosity — it is the foundation of Fourier analysis, wave mechanics, quantum theory, signal processing, and all of complex analysis.
```

**B — mathematical form:**
```
e^{iθ} = cos θ + i sin θ  (Euler's formula)
e^{iπ} + 1 = 0  (Euler's identity, θ = π)
e^{i2π} = 1  (unit circle: period 2π)
Fourier: f(t) = Σ_n c_n e^{inωt}  (decomposition into complex exponentials)
Quantum: ψ(x,t) = A · e^{i(kx − ωt)}  (plane wave = complex exponential)
```

## Pair 2

**A:** BIO17: Kinetic Proofreading (Hopfield 1974; Ninio 1975)

**B:** Euler's Laws of Motion (Rigid Body)

**A — what it claims:**
```
A single equilibrium discrimination between a right substrate C and a wrong one D, differing in binding free energy ΔG, gives an error fraction no lower than f₀ = exp(−ΔG/RT). Hopfield (1974; independently Ninio 1975) showed how to do better. Add a nonspecific intermediate step, driven out of equilibrium by nucleoside triphosphate hydrolysis, from which either substrate can drop off. The same off-rate discrimination then acts twice, and the error falls to about f₀²; n proofreading stages give about f₀^(n+1). The driving step must be pushed out of equilibrium by a factor of at least ~1/f₀; triphosphate hydrolysis provides up to ~10⁸. Hopfield describes the mechanism as an effective delay, whi
```

**A — mathematical form:**
```
Equilibrium discrimination (Hopfield 1974):  f ≥ f₀ = K_D/K_C = exp(−ΔG_CD / RT)
One driven proofreading step:               f ≈ f₀²   (n steps: f ≈ f₀^(n+1))
Driving requirement:                         (m′/m) ≳ (1/f₀)·(m′/m)_equilibrium
Sartori & Pigolotti 2015: error reduction bounded by the chemical driving of the proofreading reaction
```

**B — what it claims:**
```
Extension of Newton's laws to rigid bodies: net force equals rate of change of linear momentum of the center of mass; net torque about the center of mass equals rate of change of angular momentum. Together they fully describe the translational and rotational motion of any rigid body.
```

**B — mathematical form:**
```
F = dp/dt  |  τ = dL/dt  (for rigid body about center of mass)
```

## Pair 3

**A:** Continuity Equation (Charge Conservation)

**B:** Dalton's Law of Multiple Proportions

**A — what it claims:**
```
Charge is locally conserved: the rate of decrease of charge in any volume equals the outward flux of current density. ∂ρ/∂t = −∇·J. This follows from Maxwell's equations and is equivalent to the gauge symmetry of electrodynamics — a Noether consequence (AM5). The same mathematical form applies to mass, energy, probability, and particle number in appropriate contexts.
```

**A — mathematical form:**
```
∂ρ/∂t + ∇·J = 0
```

**B — what it claims:**
```
When two elements form more than one compound, the masses of one element that combine with a fixed mass of the other are in small integer ratios. This is direct evidence that atoms combine in discrete packets — a precursor to quantum discretization.
```

**B — mathematical form:**
```
m_A : m_A' = small integer ratio  (for two different compounds of A and B)
```

## Pair 4

**A:** Homeostasis Principle

**B:** Maximum Entropy Principle

**A — what it claims:**
```
Living organisms actively maintain their internal environment (milieu intérieur) within narrow bounds despite external perturbations, through negative feedback mechanisms (Bernard, 1865; Cannon, 1932). Homeostasis is not equilibrium but a dynamically maintained steady state requiring continuous energy expenditure. The set-point is defended against perturbations; deviations trigger compensatory responses proportional to the error.
```

**A — mathematical form:**
```
Generic feedback controller: dX/dt = −k(X − X_set) + d(t)
Steady state: X_ss = X_set + d/k  (error proportional to disturbance d and inversely to gain k)
Energy cost of homeostasis ∝ k · σ²(d)  (maintaining tighter control of larger disturbances costs more)
```

**B — what it claims:**
```
Among all probability distributions consistent with known constraints, the one with maximum Shannon entropy is the least-biased choice — it incorporates exactly the available information without assuming anything beyond it (Jaynes, 1957). This is the principle of maximum ignorance: MaxEnt selects the distribution that makes the fewest unjustified assumptions. Jaynes showed this is the unique rational inference procedure consistent with the available information.
```

**B — mathematical form:**
```
max H(p) = −Σ p_i log p_i
subject to: Σ p_i = 1  and  Σ p_i f_k(x_i) = ⟨f_k⟩  (constraint moments)

Solution (exponential family): p_i = exp(−Σ_k λ_k f_k(x_i)) / Z
where Z = Σ_i exp(−Σ_k λ_k f_k(x_i))  (partition function)

Examples:
  No constraints → uniform distribution
  Fixed mean → exponential distribution
  Fixed mean and variance → Gaussian distribution
```

## Pair 5

**A:** Gibbs–Helmholtz Equation

**B:** Boltzmann Equation

**A — what it claims:**
```
Relates the temperature dependence of Gibbs free energy to enthalpy: (∂(G/T)/∂T)_P = −H/T². Equivalently, ΔG = ΔH − TΔS sets the criterion for spontaneous processes (ΔG < 0). Free energy is the thermodynamic potential that determines chemical equilibrium and spontaneity at constant T and P.
```

**A — mathematical form:**
```
(∂(ΔG/T)/∂T)_P = −ΔH/T²  |  ΔG = ΔH − TΔS
```

**B — what it claims:**
```
Describes the statistical evolution of a gas's phase-space distribution function f(r, p, t) due to streaming and collisions: ∂f/∂t + p/m · ∇f + F · ∂f/∂p = (∂f/∂t)_coll. The H-theorem (Boltzmann) shows this implies entropy increases: the bridge from microscopic reversibility to macroscopic irreversibility. All of hydrodynamics (Navier-Stokes) and kinetic theory derive from its moments.
```

**B — mathematical form:**
```
∂f/∂t + (p/m)·∇f + F·(∂f/∂p) = C[f]  (C = collision operator)
```

## Pair 6

**A:** Gibbs–Helmholtz Equation

**B:** Second Law of Thermodynamics

**A — what it claims:**
```
Relates the temperature dependence of Gibbs free energy to enthalpy: (∂(G/T)/∂T)_P = −H/T². Equivalently, ΔG = ΔH − TΔS sets the criterion for spontaneous processes (ΔG < 0). Free energy is the thermodynamic potential that determines chemical equilibrium and spontaneity at constant T and P.
```

**A — mathematical form:**
```
(∂(ΔG/T)/∂T)_P = −ΔH/T²  |  ΔG = ΔH − TΔS
```

**B — what it claims:**
```
The total entropy of an isolated system never decreases: ΔS ≥ 0. Entropy S measures the number of microstates consistent with a macrostate (Boltzmann: S = k_B ln Ω). The second law is the master thermodynamic constraint: it defines the arrow of time, sets the limit on engine efficiency (Carnot), and — in its information-theoretic reading — sets the cost of erasing information (Landauer). It applies at every scale from molecular collisions to cosmological structure formation.
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 7

**A:** Avogadro's Law

**B:** van der Waals Equation

**A — what it claims:**
```
Equal volumes of all ideal gases at the same temperature and pressure contain equal numbers of molecules: V ∝ n at fixed T, P. This established that molecular count — not molecular type — determines volume, a profound insight into the nature of matter.
```

**A — mathematical form:**
```
V/n = RT/P = const  (at fixed T, P)
```

**B — what it claims:**
```
Real gases deviate from ideal behaviour because molecules have finite volume and exert attractive forces on each other. Van der Waals (1873) corrected the Ideal Gas Law by subtracting the excluded volume (b per mole) and adding a pressure correction for intermolecular attraction (a/V²). The equation predicts gas-liquid phase transitions and the critical point (Tc, Pc, Vc) — phenomena entirely absent from the Ideal Gas Law. At low density (a→0, b→0), it reduces exactly to PV=nRT.
```

**B — mathematical form:**
```
(P + n²a/V²)(V − nb) = nRT

Per-mole form:  (P + a/Vm²)(Vm − b) = RT

Critical point:  Tc = 8a/27Rb,   Pc = a/27b²,   Vc = 3nb
Reduced variables:  Pr = P/Pc,  Tr = T/Tc,  Vr = V/Vc
Law of Corresponding States:  (Pr + 3/Vr²)(3Vr − 1) = 8Tr
```

## Pair 8

**A:** BIO21: Energy Cost of Sensing and Adaptation (Lan et al. 2012; Govern & ten Wolde 2014)

**B:** Sakharov Induced Gravity

**A — what it claims:**
```
Adaptation. Lan, Sartori, Neumann, Sourjik & Tu (2012) analysed a stochastic model of the minimal negative-feedback network behind many sensory adaptation systems: adaptation is necessarily dissipative, and continuous energy consumption is needed to keep the adapted state. They derive an energy–speed–accuracy relation: the dissipation rate is proportional to the adaptation speed times the logarithm of the inverse adaptation error. In E. coli one fuel molecule (SAM, ~29 kT) is hydrolysed per methylation–demethylation cycle; for ~10⁴ receptors and a ~10 s adaptation time the cost is ~3 × 10⁴ kT/s (~10³ ATP/s), about 5–10% of the cost of driving one flagellar motor. As cells de-energise, adapta
```

**A — mathematical form:**
```
Energy–speed–accuracy (Lan et al. 2012, Eq. 7):  Ẇ ≈ (c₀ σ_a²) · ω_m · ln(ε₀ / ε)
  equivalently ε ≈ ε₀ exp(−α ΔW) below a critical ΔW_c (ΔW = dissipation per methylation time)
E. coli: ~3 × 10⁴ kT/s ≈ 10³ ATP/s for ~10⁴ receptors, adaptation time ~10 s
Sartori et al. 2014: cost ≥ new information written; E. coli ≈ 2× the minimum
Govern & ten Wolde 2014: beating the equilibrium receptor limit needs ≳ 1 kT per receptor
```

**B — what it claims:**
```
Sakharov's induced gravity proposes that the Einstein-Hilbert action of general relativity — and hence gravity itself — is not a fundamental interaction but is induced by quantum fluctuations of matter fields in curved spacetime (Sakharov, Soviet Physics Doklady 12, 1040, 1968). Just as the elasticity of a metal is not a fundamental property but emerges from the electromagnetic interactions between atoms, the curvature of spacetime is not fundamental but emerges from the quantum vacuum energy of matter fields. The gravitational constant G is determined by the ultraviolet cutoff of the quantum field theory — it is a derived quantity, not a free parameter. Sakharov's proposal is the earliest v
```

**B — mathematical form:**
```
Induced action: S_grav = (1/16πG_ind) ∫ R √(-g) d⁴x + ...

where:
  1/G_ind = (c³/ℏ) · Σ_s N_s ∫ (dk/16π²)  (sum over species s,
    N_s = number of fields, k = momentum cutoff)

Modern (entanglement): G_ind determined by the entanglement entropy
  of quantum fields across a horizon:
  S_ent = (A/4G_ind) + finite terms

> **CORRECTION 2026-10-19 (`gsw-qr005-corrections-2026-10-19`).** (1) The formula is linear in the cutoff, which is wrong: the heat-kernel coefficient of R is quadratic in the cutoff κ (Visser 2002, Eq. 9: the a₁ term carries κ²), so 1/G_ind ∝ N_s κ² in natural units, with O(1), spin-dependent factors. (2) S_ent = A/4G_ind holds for minimally coupled spin-0 and spin-½ fields; for spin 1 the black-hole entropy and the entanglement entropy differ by a contact term at the horizon (Kabat 1995, NPB 453:281; abstract read 2026-10-19). *The text above is unchanged.*
```

## Pair 9

**A:** Master Theorem — Divide and Conquer Recurrences

**B:** Ampère's Circuital Law

**A — what it claims:**
```
The Master Theorem gives asymptotic solutions to recurrences of the form T(n) = aT(n/b) + f(n), which arise from divide-and-conquer algorithms that split a problem of size n into a subproblems of size n/b with f(n) work at each level (Cormen, Leiserson, Rivest, Stein). The solution depends on whether the recursive work (n^{log_b a}) dominates, equals, or is dominated by the non-recursive work f(n). This covers merge sort, binary search, FFT, Strassen matrix multiplication, and hundreds of other algorithms.
```

**A — mathematical form:**
```
T(n) = aT(n/b) + f(n),  a ≥ 1, b > 1

Case 1: f(n) = O(n^{log_b a − ε})  →  T(n) = Θ(n^{log_b a})  [recursion dominates]
Case 2: f(n) = Θ(n^{log_b a})      →  T(n) = Θ(n^{log_b a} log n)  [equal work]
Case 3: f(n) = Ω(n^{log_b a + ε})  →  T(n) = Θ(f(n))  [work dominates]

Examples: Merge sort T(n)=2T(n/2)+n → Θ(n log n); Strassen T(n)=7T(n/2)+n² → Θ(n^{log_2 7})
```

**B — what it claims:**
```
The line integral of the magnetic field B around any closed loop equals μ₀ times the total current enclosed by that loop (Ampère, 1826). This is the static (magnetostatic) form; it applies when the electric field is not changing in time. Maxwell extended it by adding the displacement current term (EM4), which is essential for electromagnetic wave propagation. Ampère's circuital law enables calculation of magnetic fields for symmetric current configurations without integrating over source elements.
```

**B — mathematical form:**
```
∮ B · dl = μ₀ I_enc          (magnetostatic form)

Differential form: ∇ × B = μ₀ J   (static)

For an infinite straight wire: B = μ₀I / 2πr
For a solenoid (n turns/length): B = μ₀nI (inside)
For a toroid: B = μ₀NI / 2πr
```

## Pair 10

**A:** BIO19: Thermodynamics of Biochemical Copying (Ouldridge, Govern & ten Wolde 2017)

**B:** NE10: Free-Energy Cost of Biochemical Oscillations and Synchronization (Cao et al. 2015; Zhang et al. 2020)

**A — what it claims:**
```
Copying is logically reversible and has no minimum dissipation in principle (NE07). What copying does require is set by persistence. Ouldridge, Govern & ten Wolde (2017, PRX): a canonical biochemical readout network, like a measurement, generates correlations between readout and receptor; generating correlations that persist after the direct interaction ends requires free energy kT × I (I = mutual information, in nats), and if those correlations are not used to extract work but lost, that amount sets a lower bound on dissipation. For general input such networks cannot reach this bound even with arbitrarily slow reactions or weak driving; they face an accuracy–dissipation trade-off worse than
```

**A — mathematical form:**
```
Persistent correlation (PRX 2017):  free energy required ≥ kT · I(copy; source)
  dissipated only if the correlation is lost without use;  stored (recoverable in principle) otherwise
Readout networks (PRX 2017):  w_chem / n_copy ≥ kT · I   (efficiency η = kT·I / (w_chem/n_copy) ≤ 1)
Copying itself:  y := y + x  is logically reversible (NE07) — no floor in principle
```

**B — what it claims:**
```
Coherence of a single oscillator. Cao, Wang, Ouyang & Tu (2015) studied four types of biochemical oscillator covering three basic motifs and found the same inverse dependence of the phase-diffusion constant on the free energy dissipated per period; the number of phase-coherent periods is proportional to the free energy consumed per period (shown analytically in a noisy-oscillator model, with supporting data). Barato & Seifert (2017) bounded the number of coherent oscillations of any Markov process by the thermodynamic force (cycle affinity) and the topology of the network of states, and conjectured an eigenvalue constraint; Ohga, Ito & Kolchinsky (2023) proved that coherence bound. Oberreite
```

**B — mathematical form:**
```
Cao et al. 2015:  phase diffusion D ∝ 1 / ΔW  (ΔW = free energy dissipated per period, above a threshold)
                 number of coherent periods ∝ ΔW
Barato–Seifert 2017 (proved by Ohga et al. 2023): coherence ≤ f(cycle affinity, number of states)
Oberreiter et al. 2022 (CONJECTURE): ΔW per oscillation ≥ 4π² 𝒩 k_BT
Zhang et al. 2020 (mean-field, optimal design):  W − W₀ ≈ π / [e_g (1 − r)]  → ∞ as r → 1;
                 no synchrony below a critical dissipation
Terauchi et al. 2007: KaiC ATPase ≈ 15 ATP per monomer per day; activity ∝ circadian frequency
```

## Pair 11

**A:** Euler's Identity and Formula

**B:** Jarzynski Equality

**A — what it claims:**
```
Euler's formula: e^{iθ} = cos θ + i sin θ for all real θ. This connects the complex exponential to circular motion in the plane. The special case θ = π gives Euler's identity: e^{iπ} + 1 = 0, relating the five most fundamental constants of mathematics (e, i, π, 1, 0). Euler's formula is not merely a curiosity — it is the foundation of Fourier analysis, wave mechanics, quantum theory, signal processing, and all of complex analysis.
```

**A — mathematical form:**
```
e^{iθ} = cos θ + i sin θ  (Euler's formula)
e^{iπ} + 1 = 0  (Euler's identity, θ = π)
e^{i2π} = 1  (unit circle: period 2π)
Fourier: f(t) = Σ_n c_n e^{inωt}  (decomposition into complex exponentials)
Quantum: ψ(x,t) = A · e^{i(kx − ωt)}  (plane wave = complex exponential)
```

**B — what it claims:**
```
The Jarzynski equality ⟨e^{−W/k_BT}⟩ = e^{−ΔF/k_BT} relates the exponential average of the work W performed in many repetitions of a non-equilibrium process to the equilibrium free energy difference ΔF between the initial and final states (Jarzynski, PRL 78, 2690, 1997). This is an exact identity — not an inequality or approximation — valid arbitrarily far from equilibrium. The equality recovers the second law as a special case: by Jensen's inequality, ⟨W⟩ ≥ ΔF (the average work is at least the free energy change). But it goes further: it allows the exact reconstruction of equilibrium free energy differences from non-equilibrium work measurements. The Jarzynski equality, along with the Crook
```

**B — mathematical form:**
```
⟨e^{−W/k_BT}⟩ = e^{−ΔF/k_BT}

where:
  W = work performed on the system (varies between realisations)
  ΔF = F_final − F_initial  (equilibrium free energy difference)
  k_BT = thermal energy
  ⟨·⟩ = average over many realisations of the process

Second law recovery (Jensen's inequality):
  ⟨W⟩ ≥ ΔF  (average work ≥ free energy change)

Dissipated work: W_diss = W − ΔF ≥ 0  (on average)

Entropy production: ⟨ΔS_tot⟩ = ⟨W_diss⟩/T ≥ 0
```

## Pair 12

**A:** Hess's Law

**B:** Fundamental Thermodynamic Relation

**A — what it claims:**
```
The total enthalpy change of a reaction is independent of the path taken — it depends only on the initial and final states. This is a direct consequence of energy conservation (TD2): enthalpy H is a state function. Hess's law allows calculation of reaction enthalpies from tabulated values without direct measurement.
```

**A — mathematical form:**
```
ΔH_total = Σ ΔH_steps  (path-independent)
```

**B — what it claims:**
```
The master equation linking all thermodynamic state variables: dU = TdS − PdV + Σ μᵢ dNᵢ. It combines the first and second laws with chemical potential, giving the complete differential of internal energy. All other thermodynamic relations (Maxwell relations, Gibbs-Helmholtz, etc.) are derived from this by Legendre transformations.
```

**B — mathematical form:**
```
dU = TdS − PdV + Σ μᵢ dNᵢ
```

## Pair 13

**A:** Charles's Law

**B:** Gibbs–Helmholtz Equation

**A — what it claims:**
```
At constant pressure, the volume of an ideal gas is proportional to its absolute temperature: V/T = const. A direct consequence of kinetic energy increasing with temperature.
```

**A — mathematical form:**
```
V₁/T₁ = V₂/T₂  (isobaric)
```

**B — what it claims:**
```
Relates the temperature dependence of Gibbs free energy to enthalpy: (∂(G/T)/∂T)_P = −H/T². Equivalently, ΔG = ΔH − TΔS sets the criterion for spontaneous processes (ΔG < 0). Free energy is the thermodynamic potential that determines chemical equilibrium and spontaneity at constant T and P.
```

**B — mathematical form:**
```
(∂(ΔG/T)/∂T)_P = −ΔH/T²  |  ΔG = ΔH − TΔS
```

## Pair 14

**A:** Hammond–Leffler Postulate

**B:** Carnot's Theorem

**A — what it claims:**
```
The transition state of a reaction resembles the species (reactant or product) that is closest to it in free energy. For exothermic reactions, the transition state is reactant-like; for endothermic, product-like. An empirical rule relating reaction mechanism to thermodynamics — the geometry of the energy landscape.
```

**A — mathematical form:**
```
δ‡ ≈ 0 for exothermic (early TS) | δ‡ ≈ 1 for endothermic (late TS)
```

**B — what it claims:**
```
No heat engine operating between two thermal reservoirs at temperatures T_hot and T_cold can be more efficient than a Carnot engine: η ≤ 1 − T_cold/T_hot. The Carnot engine is reversible and achieves this maximum efficiency. The theorem is a direct consequence of the second law and establishes the thermodynamic ceiling on all energy conversion.
```

**B — mathematical form:**
```
η_max = 1 − T_cold / T_hot  (Carnot efficiency)
```

## Pair 15

**A:** Faraday's Laws of Electrolysis

**B:** Modus Ponens and Core Inference Rules

**A — what it claims:**
```
(1) The mass of a substance deposited or dissolved at an electrode is directly proportional to the total electric charge passed. (2) For the same total charge, the masses of different substances deposited are proportional to their equivalent masses (molar mass M divided by valence z). These laws (Faraday, 1833–1834) established the quantised nature of charge and the relationship between electricity and chemistry before the electron was discovered.
```

**A — mathematical form:**
```
m = (Q · M) / (z · F)  where Q = ∫I dt, F = 96485 C/mol
First law: m ∝ Q  (at fixed M and z)
Second law: m₁/m₂ = (M₁/z₁) / (M₂/z₂)  (at fixed Q)
```

**B — what it claims:**
```
Modus ponens is the fundamental inference rule: from A and A→B, derive B. It is the elimination rule for the conditional. Beyond modus ponens, the core rule set includes conjunction introduction/elimination, disjunction introduction/elimination, biconditional introduction/elimination, and reiteration. Each rule is locally truth-preserving: applying any rule to true premises always yields a true conclusion.
```

**B — mathematical form:**
```
→E (MP): A, A→B / B. ∧I: A, B / A∧B. ∧E: A∧B / A; A∧B / B. ∨I: A / A∨B. ∨E: A∨B, [A]⊢C, [B]⊢C / C. ↔I: [A]⊢B, [B]⊢A / A↔B. ↔E: A↔B, A / B. Reit: A / A (copies accessible formula into current scope).
```

## Pair 16

**A:** Faraday's Laws of Electrolysis

**B:** Ohm's Law

**A — what it claims:**
```
(1) The mass of a substance deposited or dissolved at an electrode is directly proportional to the total electric charge passed. (2) For the same total charge, the masses of different substances deposited are proportional to their equivalent masses (molar mass M divided by valence z). These laws (Faraday, 1833–1834) established the quantised nature of charge and the relationship between electricity and chemistry before the electron was discovered.
```

**A — mathematical form:**
```
m = (Q · M) / (z · F)  where Q = ∫I dt, F = 96485 C/mol
First law: m ∝ Q  (at fixed M and z)
Second law: m₁/m₂ = (M₁/z₁) / (M₂/z₂)  (at fixed Q)
```

**B — what it claims:**
```
The voltage across a conductor is proportional to the current through it: V = IR, where R is resistance. Microscopically, resistance arises from scattering of charge carriers — it is a dissipative, irreversible process. Ohm's law is a linear approximation that holds in a vast range of materials but breaks down in semiconductors, superconductors, and nonlinear elements.
```

**B — mathematical form:**
```
V = IR  |  J = σE  (σ = conductivity, microscopic form)
```

## Pair 17

**A:** No Free Lunch Theorem

**B:** Perron-Frobenius Theorem

**A — what it claims:**
```
For any two optimisation algorithms A and B, when their performance is averaged uniformly over all possible objective functions, they perform identically (Wolpert & Macready, 1997). Any algorithm that outperforms random search on some functions must underperform on equally many others. There is no universally best optimisation algorithm — performance above average on one class of problems must be paid for by below-average performance on others.
```

**A — mathematical form:**
```
NFL: Σ_f P(d^m_y | f, m, a₁) = Σ_f P(d^m_y | f, m, a₂)  for all a₁, a₂

where d^m_y is the sequence of objective values encountered in m steps,
f is the objective function, a is the algorithm.

Implication: E_f[performance(a₁)] = E_f[performance(a₂)]
for any two algorithms a₁, a₂ when averaged over all f uniformly.

Machine learning version: no classifier is universally best across all data-generating distributions.
```

**B — what it claims:**
```
For any square matrix A with strictly positive real entries (Perron, 1907), and more generally for non-negative irreducible matrices (Frobenius, 1912): (1) The spectral radius r(A) = max|λᵢ| is a simple eigenvalue — the Perron root. (2) The corresponding Perron eigenvector has all strictly positive components. (3) All other eigenvalues satisfy |λᵢ| < r(A). The Perron root dominates the long-run behaviour of A^n: the iteration converges to the Perron eigenvector direction. This theorem underlies PageRank, Leslie population matrices, Markov chain stationary distributions, and network centrality measures.
```

**B — mathematical form:**
```
For non-negative irreducible matrix A:
  ∃ unique r > 0  s.t.  Av = rv,  v > 0  (Perron root and vector)
  |λᵢ| ≤ r  for all eigenvalues λᵢ,  with equality only for λ = r
  A^n / r^n → v · uᵀ  as n → ∞  (convergence to rank-1 matrix)
  
PageRank: p = (1−d)/n · 1 + d · A · p  (fixed point of Perron-Frobenius iteration)
Markov: stationary distribution π satisfies πᵀP = πᵀ  (π = Perron vector of P)
```

## Pair 18

**A:** Euler–Lagrange Equations

**B:** Intuitionistic and Non-Classical Logics

**A — what it claims:**
```
The equations of motion derived from the action principle for a system with generalized coordinates q_i. They state: d/dt(∂L/∂q̇_i) = ∂L/∂q_i. Every classical field theory — mechanics, electrodynamics, general relativity — is summarized by specifying a Lagrangian and applying these equations.
```

**A — mathematical form:**
```
d/dt(∂L/∂q̇ᵢ) = ∂L/∂qᵢ  for each generalized coordinate qᵢ
```

**B — what it claims:**
```
Classical logic assumes bivalence (every proposition is determinately true or false) and the law of excluded middle (A ∨ ¬A). Intuitionistic logic (Brouwer, Heyting) rejects LEM: a disjunction is assertable only when one disjunct is constructively established. Double negation elimination (¬¬A → A) fails intuitionistically. Many-valued logics assign truth values beyond {T,F}. Relevant logic requires premises to be relevant to conclusions. Paraconsistent logic rejects explosion, allowing localized inconsistencies.
```

**B — mathematical form:**
```
Classical: v(A) ∈ {T,F} (bivalence); ⊨ A ∨ ¬A (LEM). Intuitionistic (BHK interpretation): a proof of A∨B is a proof of A or a proof of B; ¬¬A → A fails. Kripke semantics: formulas evaluated at worlds in a partial order; A holds at w iff A holds at all accessible worlds. Many-valued: truth values in [0,1] or {T,F,I}. Paraconsistent: A, ¬A ⊭ B.
```

## Pair 19

**A:** Neutral Theory of Molecular Evolution

**B:** Euler's Laws of Motion (Rigid Body)

**A — what it claims:**
```
The majority of molecular evolutionary changes (amino acid and nucleotide substitutions) are selectively neutral — neither advantageous nor deleterious — and spread through populations by random genetic drift rather than natural selection (Kimura, 1968). The rate of neutral molecular evolution k equals the neutral mutation rate μ_n, independent of population size N. This generates the molecular clock: sequence divergence accumulates linearly with time.
```

**A — mathematical form:**
```
Rate of substitution: k = μ_n  (independent of N)
Fixation probability of neutral mutation: P_fix = 1/(2N)
Mutation rate neutrally fixed per generation: k = μ_n = 2N · μ_total · f_0 · (1/2N) = μ_total · f_0
Sequence divergence: d = 2μ_n · t
```

**B — what it claims:**
```
Extension of Newton's laws to rigid bodies: net force equals rate of change of linear momentum of the center of mass; net torque about the center of mass equals rate of change of angular momentum. Together they fully describe the translational and rotational motion of any rigid body.
```

**B — mathematical form:**
```
F = dp/dt  |  τ = dL/dt  (for rigid body about center of mass)
```

## Pair 20

**A:** BIO16: Natural Selection and Fisher Information (Frank 2009)

**B:** Principle of Original Horizontality

**A — what it claims:**
```
Frank (2009, *J. Evol. Biol.* 22:231–244) shows that the variances in Fisher's fundamental theorem of natural selection are Fisher information. With p_y the frequency of type y and ṗ_y its rate of change, the total variance in fitness is P = Σ p_y (ṗ_y/p_y)² — the Fisher information in the population's frequency changes (Eq. 5). The part captured by the hereditary particles is G = Σ p_y g_y², the additive genetic variance (Eq. 14). The fundamental theorem, ṁ_f = ṁ_G = G (Eq. 17), then reads in his words: "the rate of change in fitness caused by natural selection is equal to the Fisher information about the environment captured by the hereditary particles." He states the novelty precisely: "T
```

**A — mathematical form:**
```
Total Fisher information in frequency change (Eq. 5):
  P = Σ_y p_y (ṗ_y / p_y)² = Σ_y p_y a_y²      (P = total variance in fitness)

Captured by hereditary particles (Eq. 14):
  G = Σ_y p_y g_y² = g · g                    (G = additive genetic variance)
  P = G + E                                    (E = information lost; environmental variance)

Fundamental theorem (Eq. 17):
  ṁ_f = ṁ_G = G

Standard Fisher information for comparison (IT05): I(θ) = E[(∂ log p(y|θ)/∂θ)²]
```

**B — what it claims:**
```
Sedimentary layers are originally deposited horizontally. Tilted or folded strata have been deformed after deposition. Gravity + fluid mechanics of deposition enforce horizontal bedding as the minimum energy configuration.
```

**B — mathematical form:**
```
Initial deposition plane ⊥ gravity vector  (minimum potential energy state)
```

## Pair 21

**A:** HB09: Generalised Second Law

**B:** IT06: Seifert Stochastic Thermodynamics

**A — what it claims:**
```
The Generalised Second Law (GSL) states that the total entropy S_total = S_matter + S_BH never decreases: dS_total/dt ≥ 0, where S_BH = A/4l_P² is the Bekenstein-Hawking black hole entropy and S_matter is the von Neumann entropy S(ρ) = −Tr(ρ log ρ) of quantum fields outside the event horizon. The GSL unifies Hawking's classical area theorem dA/dt ≥ 0 (which governs isolated black holes) with the ordinary second law: even when matter falls into a black hole reducing the visible entropy, the event horizon area grows to compensate. The GSL is the irreversibility constraint that links gravitational geometry to non-equilibrium thermodynamics — the same directional asymmetry expressed by the Jarzy
```

**A — mathematical form:**
```
dS_total/dt ≥ 0
S_total = S_matter + A / (4 l_P²)

where:
  S_matter = −Tr(ρ log ρ)  — von Neumann entropy of exterior quantum fields
  A         — event horizon area (Hawking's classical area theorem: dA/dt ≥ 0)
  l_P = √(ℏG/c³)  — Planck length

Bekenstein entropy bound: S_matter ≤ 2πER/ℏc
(matter entropy bounded by energy E and linear size R)

Limiting cases:
  GSL → Hawking area theorem  (S_matter = 0, vacuum)
  GSL → Second Law            (A fixed, flat spacetime)

Fluctuation theorem parallel:
  Crooks: P_F(W) / P_R(−W) = exp((W − ΔF)/k_BT)
  Jarzynski: ⟨e^{−W/k_BT}⟩ = e^{−ΔF/k_BT}  →  ⟨W_diss⟩ ≥ 0
Both follow from D_KL(p_forward || p_reverse) ≥ 0.

> **CORRECTION 2026-10-19 (`gsw-qr005-corrections-2026-10-19`).** Only the fluctuation theorems rest on forward/reverse KL divergence; the GSL proofs do not (see What It Claims). *The text above is unchanged.*
```

**B — what it claims:**
```
Seifert's stochastic thermodynamics (Seifert, Rep. Prog. Phys. 75, 126001, 2012) provides the microscopic framework unifying all non-equilibrium fluctuation theorems under a single information-theoretic identity. For any stochastic process described by a trajectory x(t), the trajectory-level entropy production is s_tot[x(t)] = log[P_F[x(t)] / P_R[x̃(t)]], where P_F is the probability of the forward trajectory and P_R is the probability of the time-reversed trajectory under the reverse protocol. The integral fluctuation theorem ⟨e^{−s_tot}⟩ = 1 holds exactly for any stochastic process, and the Jarzynski equality and Crooks fluctuation theorem follow as special cases by setting s_tot = β(W − Δ
```

**B — mathematical form:**
```
Trajectory entropy production:
  s_tot[x(t)] = log[ P_F[x(t)] / P_R[x̃(t)] ]

Integral fluctuation theorem (master identity):
  ⟨e^{−s_tot}⟩ = 1   (exact, any protocol, any initial condition)

Second law from Jensen's inequality:
  ⟨s_tot⟩ = D_KL(P_F || P_R) ≥ 0

Special cases:
  Jarzynski:  s_tot = β(W − ΔF)
              → ⟨e^{−β(W−ΔF)}⟩ = 1
              → ⟨W_diss⟩ = ⟨W⟩ − ΔF ≥ 0

  Crooks:     P_F(s_tot = a) / P_R(s_tot = −a) = e^a
              (detailed fluctuation theorem / time-reversal symmetry)

Minimum dissipation (thermodynamic geometry):
  ⟨W_diss⟩ ≥ (1/τ) ∫ g_ij λ̇^i λ̇^j dt
  where g_ij = Fisher-Rao metric on parameter space
  Equality: minimum-dissipation path is a geodesic on Fisher-Rao manifold

> **CORRECTION 2026-10-18 (`gsw-it06-geodesic-check-2026-10-18`).** Jarzynski (equilibrium start at λ₀): ⟨e^{−β(W−ΔF)}⟩ = 1, the master fluctuation theorem with R = β(W − ΔF), a
```

## Pair 22

**A:** Ampère's Circuital Law

**B:** Quantifier Inference Rules

**A — what it claims:**
```
The line integral of the magnetic field B around any closed loop equals μ₀ times the total current enclosed by that loop (Ampère, 1826). This is the static (magnetostatic) form; it applies when the electric field is not changing in time. Maxwell extended it by adding the displacement current term (EM4), which is essential for electromagnetic wave propagation. Ampère's circuital law enables calculation of magnetic fields for symmetric current configurations without integrating over source elements.
```

**A — mathematical form:**
```
∮ B · dl = μ₀ I_enc          (magnetostatic form)

Differential form: ∇ × B = μ₀ J   (static)

For an infinite straight wire: B = μ₀I / 2πr
For a solenoid (n turns/length): B = μ₀nI (inside)
For a toroid: B = μ₀NI / 2πr
```

**B — what it claims:**
```
The quantifier inference rules extend PL's rule set to handle universal and existential statements. Universal elimination (∀E): from ∀x Fx, derive Fa for any term a. Universal introduction (∀I): from Fa where a is arbitrary (not in any undischarged assumption), derive ∀x Fx. Existential introduction (∃I): from Fa, derive ∃x Fx. Existential elimination (∃E): from ∃x Fx, assume Fa for fresh a, derive a conclusion not mentioning a. Strict freshness restrictions prevent logical fallacies.
```

**B — mathematical form:**
```
∀E: ∀x A(x) / A(t) for any term t. ∀I: A(a) / ∀x A(x), where a is not in any undischarged assumption or the conclusion. ∃I: A(t) / ∃x A(x). ∃E: ∃x A(x), [A(a)]⊢C / C, where a is fresh (new to the proof) and does not appear in C or any undischarged assumption outside the subproof.
```

## Pair 23

**A:** B5: Landauer's Principle

**B:** BIO19: Thermodynamics of Biochemical Copying (Ouldridge, Govern & ten Wolde 2017)

**A — what it claims:**
```
(none)
```

**A — mathematical form:**
```
$$E_{\min} = k_B T \ln 2$$

per bit erased. The entropy floor for irreversible computation is $\Delta S \geq k_B \ln 2$ per bit.
```

**B — what it claims:**
```
Copying is logically reversible and has no minimum dissipation in principle (NE07). What copying does require is set by persistence. Ouldridge, Govern & ten Wolde (2017, PRX): a canonical biochemical readout network, like a measurement, generates correlations between readout and receptor; generating correlations that persist after the direct interaction ends requires free energy kT × I (I = mutual information, in nats), and if those correlations are not used to extract work but lost, that amount sets a lower bound on dissipation. For general input such networks cannot reach this bound even with arbitrarily slow reactions or weak driving; they face an accuracy–dissipation trade-off worse than
```

**B — mathematical form:**
```
Persistent correlation (PRX 2017):  free energy required ≥ kT · I(copy; source)
  dissipated only if the correlation is lost without use;  stored (recoverable in principle) otherwise
Readout networks (PRX 2017):  w_chem / n_copy ≥ kT · I   (efficiency η = kT·I / (w_chem/n_copy) ≤ 1)
Copying itself:  y := y + x  is logically reversible (NE07) — no floor in principle
```

## Pair 24

**A:** Hamilton–Jacobi Equation

**B:** Truth-Functionality and Valuations

**A — what it claims:**
```
A first-order PDE for the action function S(q, t): H(q, ∂S/∂q, t) = −∂S/∂t. Its solutions give classical trajectories as characteristics. In the limit ℏ → 0, the Schrödinger equation reduces to the Hamilton–Jacobi equation, making it the classical–quantum bridge.
```

**A — mathematical form:**
```
H(q, ∂S/∂q, t) = −∂S/∂t
```

**B — what it claims:**
```
A logical connective is truth-functional if and only if the truth value of the compound formula it forms is determined entirely by the truth values of its immediate components — with no dependence on meanings, modal status, or epistemic properties. A valuation is a function from atomic propositions to {T,F} that extends to all compound formulas by applying the truth-table rules for each connective. This compositional determination enables mechanical evaluation and is the basis for decidability of propositional logic.
```

**B — mathematical form:**
```
v: Atoms→{T,F} extended compositionally: v(¬A)=T iff v(A)=F. v(A∧B)=T iff v(A)=T and v(B)=T. v(A∨B)=T iff v(A)=T or v(B)=T. v(A→B)=F iff v(A)=T and v(B)=F. v(A↔B)=T iff v(A)=v(B). Each binary connective defines a function {T,F}²→{T,F}; there are exactly 2⁴=16 such functions.
```

## Pair 25

**A:** Le Chatelier's Principle

**B:** Zeroth Law of Thermodynamics

**A — what it claims:**
```
If an external stress is applied to a system in chemical equilibrium, the system will shift in the direction that partially counteracts the stress. Increase pressure → equilibrium shifts to fewer moles of gas. Add heat → equilibrium shifts endothermically. It is the thermodynamic principle of homeostasis — every equilibrium system resists perturbation. EM8 (Lenz's law) is the electromagnetic analog; F4 (Saturation Dynamics) generalizes it to kinetic saturation.
```

**A — mathematical form:**
```
dG = 0 at equilibrium; perturbation → sign(dG) < 0 restoring shift
ΔG = ΔG° + RT ln Q  (Q = reaction quotient; K = equilibrium constant)
At equilibrium (ΔG = 0):  ΔG° = −RT ln K
Direction of shift: Q < K ⇒ reaction proceeds forward; Q > K ⇒ reaction proceeds in reverse
van 't Hoff equation:  d(ln K)/dT = ΔH° / RT²
  (endothermic reaction, ΔH° > 0: K increases with T, equilibrium shifts toward products)
  (exothermic reaction,  ΔH° < 0: K decreases with T, equilibrium shifts toward reactants)
```

**B — what it claims:**
```
If system A is in thermal equilibrium with system B, and system B with system C, then A is in equilibrium with C. This transitivity defines temperature as an equivalence class of thermal states — it is what makes thermometry possible. It is logically prior to the other laws but was named last.
```

**B — mathematical form:**
```
T_A = T_B ∧ T_B = T_C ⟹ T_A = T_C
```

## Pair 26

**A:** ML1: Double Descent, Benign and Tempered Overfitting — When Fitting the Noise Is Cheap

**B:** Stefan–Boltzmann Law

**A — what it claims:**
```
Classical bias–variance reasoning says out-of-sample error rises as the number of fitted parameters p approaches the number of observations n. For least squares on random isotropic features the variance term is σ²γ/(1−γ) with γ = p/n < 1, which diverges at the interpolation threshold p = n (Hastie, Montanari, Rosset & Tibshirani 2022). Past that threshold the minimum-norm interpolant's risk can fall again as p keeps growing: 'double descent'.

**History.** Learning-curve peaks of the minimum-norm ('pseudo-inverse') solution were shown in experiments by Vallet, Cailton & Refregier 1989 and derived by Opper et al. 1990 in statistical-physics models of learning (both via Loog et al. 2020). Belk
```

**A — mathematical form:**
```
Isotropic least squares, γ = p/n < 1 (Hastie et al. 2022):
  variance term  R_var = σ² · γ / (1 − γ)   → ∞ as γ → 1
  least squares beats the zero predictor only if γ < SNR / (SNR + 1)

Minimum-norm interpolant (p > n):
  β̂ = X⁺y = lim_{λ→0⁺} (XᵀX + λI)⁻¹ Xᵀy

Effective ranks of the covariance tail (Bartlett et al. 2020, Definition 3), eigenvalues λ₁ ≥ λ₂ ≥ …:
  r_k(Σ) = Σ_{i>k} λ_i / λ_{k+1},    R_k(Σ) = (Σ_{i>k} λ_i)² / Σ_{i>k} λ_i²
  with k* = min{k ≥ 0 : r_k(Σ) ≥ b n}: if k* ≥ n/c₁ the excess risk is bounded below by a constant (not benign); benign requires k*/n → 0 and large tail ranks relative to n

Overfitting taxonomy with label noise, as n → ∞ (Mallinar et al. 2022):
  benign: R → R_Bayes;  tempered: R → R_Bayes + finite excess;  catastrophic: R → ∞
```

**B — what it claims:**
```
The total power radiated per unit area by a black body is proportional to the fourth power of its temperature: P/A = σ T⁴. The exponent 4 = D + 1 for D = 3 spatial dimensions — it is a direct signature of geometry. In D spatial dimensions, this becomes P/A ∝ T^(D+1). Stefan-Boltzmann is obtained by integrating Planck's law (RD1) over all frequencies.
```

**B — mathematical form:**
```
P/A = σT⁴  |  σ = 2π⁵k_B⁴/(15h³c²) ≈ 5.67×10⁻⁸ W·m⁻²·K⁻⁴
```

## Pair 27

**A:** Principle of Inclusions and Components

**B:** EWS2: Experimental Tests of Early-Warning Signals (Carpenter et al. 2011; Dai et al. 2012)

**A — what it claims:**
```
Any rock fragment — xenolith, clast, or mineral xenocryst — enclosed within a host rock must have existed as solid material before the host rock formed around it: enclosure requires prior existence. The inclusion is therefore always older than the containing rock. This applies to xenoliths in igneous intrusions, pebbles in sedimentary conglomerates, and mineral inclusions in metamorphic rocks, providing relative age constraints between plutonic, sedimentary, and metamorphic sequences.
```

**A — mathematical form:**
```
If fragment B ⊂ rock A: Age(B) > Age(A)
```

**B — what it claims:**
```
Two independent experiments observed the signals of critical slowing down (EWS1) before a transition that the experimenters induced.

Whole lake (Carpenter et al. 2011, *Science* 332:1079–1082). Top predators (largemouth bass) were added to a lake dominated by planktivorous fish over three summers (2008–2010); a nearby lake dominated by adult bass was left unmanipulated as a reference. In the abstract's words, warning signals were evident in the manipulated lake "more than a year before the food web transition was complete". The indicators were high variance and coefficient of variation, return rates near zero, lag-1 autocorrelations near one, high skewness, and a shift of spectral power to 
```

**B — mathematical form:**
```
No new mathematics. Both test the EWS1 predictions:
  as the control parameter approaches the threshold,  return rate → 0,  lag-1 autocorrelation → 1,
  variance ↑  (Carpenter et al. compare against a simultaneously monitored reference lake)

> **NOTE 2026-12-14 (`gsw-verification-pass-2026-12-14`).** Dai et al. measured autocorrelation time and return time *increasing* (and the coefficient of variation and SD rising). 'Return rate → 0, lag-1 AC → 1' is the theory's limit, not what the experiment reports. *The text above is unchanged.* (Report: `docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md`.)
```

## Pair 28

**A:** Cell Theory

**B:** Conservation of Energy

**A — what it claims:**
```
All living organisms are composed of one or more cells. The cell is the fundamental unit of structure and function in all life. All cells arise from pre-existing cells (omnis cellula e cellula — Virchow, 1855). This unifies the discontinuous, discrete structure of life: biological organisation is quantised at the cell.
```

**A — mathematical form:**
```
Cell number N(t) = N₀ · 2^(t/T_d) under binary fission, where T_d = ln(2)/μ is the doubling time and μ is the specific growth rate.
```

**B — what it claims:**
```
The total energy of an isolated system — summed across all forms (kinetic, potential, rest-mass, thermal, electromagnetic, etc.) — is constant in time. Energy can be transformed between forms but cannot be created or destroyed. By Noether's Theorem, this is the consequence of time-translation symmetry: physical laws that do not change with time imply energy conservation. The First Law of Thermodynamics (TD2) is the thermodynamic form; Einstein's E=mc² extends it to include rest-mass energy.
```

**B — mathematical form:**
```
E_total = KE + PE + E_internal + ... = const  (isolated system)

dE/dt = P_ext  (power from external sources)

Mechanics:     E = ½mv² + V(x)
Thermodynamics: ΔU = Q − W          (TD2)
Relativity:    E² = (pc)² + (mc²)²  (rest-mass included)
Quantum:       d⟨H⟩/dt = 0  when ∂H/∂t = 0
```

## Pair 29

**A:** Quantum Relative Entropy

**B:** NE09: Thermodynamic Uncertainty Relation — Scope and Violations (Barato & Seifert 2015; Gingrich et al. 2016)

**A — what it claims:**
```
Quantum relative entropy S(ρ||σ) = Tr(ρ log ρ − ρ log σ) is the quantum generalisation of Kullback-Leibler divergence, measuring the distinguishability between two quantum states ρ and σ (Umegaki, 1962). Like its classical counterpart, it is non-negative (Klein's inequality: S(ρ||σ) ≥ 0) and equals zero only when ρ = σ. It is monotonically non-increasing under completely positive trace-preserving maps — the quantum data processing inequality. This monotonicity is the deepest formulation of the second law of quantum thermodynamics: quantum operations can only destroy the distinguishability between states. The quantum Fisher information emerges as the Hessian of quantum relative entropy, linki
```

**A — mathematical form:**
```
S(ρ||σ) = Tr(ρ log ρ − ρ log σ)

Properties:
  S(ρ||σ) ≥ 0  (Klein's inequality)
  S(ρ||σ) = 0  iff ρ = σ
  S(Φ(ρ)||Φ(σ)) ≤ S(ρ||σ)  (monotonicity under CPTP maps)

Pinsker's inequality: ||ρ − σ||₁² ≤ 2 S(ρ||σ)

Quantum Fisher information: g_ij^Q = −∂²S(ρ_θ||ρ_{θ₀})/∂θ^i∂θ^j |_{θ=θ₀}
```

**B — what it claims:**
```
For any current J (steps of a motor, molecules produced) in a non-equilibrium steady state, the relative uncertainty times the total entropy produced is at least 2k_B: an uncertainty ε requires a cost of at least 2k_BT/ε², independent of how long the output takes to generate (Barato & Seifert 2015, who proved it near equilibrium and conjectured it in general). Gingrich, Horowitz, Perunov & England (2016) proved it for long times by a linear-response-like bound on the large-deviation function of currents in Markov jump processes; Horowitz & Gingrich (2017) proved the finite-time version. It is vacuous at equilibrium.

SCOPE (Horowitz & Gingrich 2020): continuous-time jump or diffusion process
```

**B — mathematical form:**
```
TUR:  [Var(J_τ) / ⟨J_τ⟩²] · Σ_τ ≥ 2 k_B      (Σ_τ = total entropy produced in time τ)
Cost form (Barato & Seifert 2015):  cost ≥ 2 k_BT / ε²,  ε = relative uncertainty of the output
Quality factor:  Q ≡ Σ · Var(J)/⟨J⟩² ≥ 2 k_B
Valid: continuous-time Markov jump / overdamped diffusion, NESS, time-independent time-symmetric driving
Violated: inertia (Pietzonka 2022), time-dependent driving, magnetic fields, quantum transport, discrete time
```

## Pair 30

**A:** Hardy–Weinberg Principle

**B:** Bekenstein-Hawking Entropy

**A — what it claims:**
```
In an infinitely large, randomly mating population with no selection, mutation, migration, or genetic drift, allele and genotype frequencies remain constant across generations. The Hardy-Weinberg equilibrium (p² + 2pq + q² = 1 for two alleles) is the population genetic null model — deviations signal the forces of evolution. It is the genetic analog of chemical equilibrium (KC1 Le Chatelier): the baseline from which perturbations are measured.
```

**A — mathematical form:**
```
p² + 2pq + q² = 1  (p + q = 1 = allele frequencies)
```

**B — what it claims:**
```
The Bekenstein-Hawking entropy S_BH = A/4l_P² = Ak_Bc³/4Gℏ states that the entropy of a black hole is proportional to the area of its event horizon measured in Planck units, not its volume (Bekenstein, 1973; Hawking, 1975). This is the most remarkable formula in theoretical physics because it contains all four fundamental constants (c, G, ℏ, k_B), uniting general relativity, quantum mechanics, and thermodynamics in a single equation. The entropy counts the number of microscopic quantum states consistent with the macroscopic black hole — but the area-proportionality means these states live on the two-dimensional boundary, not in the three-dimensional interior. This is the origin of the hologr
```

**B — mathematical form:**
```
S_BH = A / 4l_P²  =  Ak_Bc³ / 4Gℏ

where:
  A = area of the event horizon
  l_P = √(ℏG/c³) ≈ 1.616 × 10⁻³⁵ m  (Planck length)
  G = Newton's gravitational constant
  k_B = Boltzmann constant

For a Schwarzschild black hole of mass M:
  A = 16πG²M²/c⁴
  S_BH = 4πGM²k_B / ℏc
```

## Pair 31

**A:** Ampère–Maxwell Law

**B:** PL Metatheory (Soundness and Completeness)

**A — what it claims:**
```
A magnetic field is produced both by electric currents and by changing electric fields (displacement current): ∇×B = μ₀J + (μ₀ε₀)∂E/∂t. Maxwell's addition of the displacement current term was the theoretical prediction of electromagnetic waves. Together the four Maxwell equations give c = 1/√(ε₀μ₀), unifying electricity, magnetism, and light.
```

**A — mathematical form:**
```
∇×B = μ₀J + (1/c²)∂E/∂t  |  c = 1/√(ε₀μ₀)
```

**B — what it claims:**
```
Propositional logic is metatheoretically complete in both directions: every semantically valid argument has a syntactic proof, and every syntactic proof preserves semantic truth. Soundness (if Γ ⊢ B then Γ ⊨ B) ensures no proof yields a false conclusion from true premises. Completeness (Kalmár 1935: if Γ ⊨ B then Γ ⊢ B) ensures no valid argument escapes formal proof. Together: ⊢ iff ⊨. PL is also decidable, compact, and has the finite model property.
```

**B — mathematical form:**
```
Soundness: if Γ ⊢ B then Γ ⊨ B. Completeness (Kalmár 1935): if Γ ⊨ B then Γ ⊢ B. Combined: Γ ⊢ B iff Γ ⊨ B. Decidability: TAUT is co-NP-complete (2^n rows). Compactness: Γ ⊨ B iff some finite Γ₀ ⊆ Γ has Γ₀ ⊨ B. Finite model property: if satisfiable, satisfiable in a finite model.
```

## Pair 32

**A:** Boyle's Law

**B:** Henry's Law

**A — what it claims:**
```
At constant temperature, the pressure of an ideal gas is inversely proportional to its volume: PV = const. Discovered empirically and now a special case of GL1 (ideal gas law).
```

**A — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

**B — what it claims:**
```
The amount of gas dissolved in a liquid is proportional to the partial pressure of that gas above the liquid: C = k_H · P. Henry's law governs blood gas exchange in physiology, carbonation in beverages, and ocean CO₂ absorption. Breaks down at high concentrations — a saturation effect analogous to F4.
```

**B — mathematical form:**
```
C = k_H · P  (C = dissolved concentration, P = partial pressure)
```

## Pair 33

**A:** Quantificational Logic (First-Order)

**B:** Gödel's Incompleteness Theorems

**A — what it claims:**
```
Quantificational logic (QL, first-order logic) extends propositional logic with quantifiers ∀x (for all) and ∃x (there exists), individual variables and constants, and predicates expressing properties and relations. QL can formalize statements about objects in a domain: 'all humans are mortal', 'some number is prime'. It is the standard logic for mathematics and science. QL is semi-decidable (valid formulas can be enumerated) but undecidable in general (Church 1936, Turing 1936).
```

**A — mathematical form:**
```
Syntax: constants a,b,...; variables x,y,...; predicates F,G,R,...; quantifiers ∀,∃. ∀x Fx: every individual has property F. ∃x Fx: some individual has F. Models: M = (D, I) where D is a non-empty domain and I maps constants to objects, predicates to relations over D. Satisfaction: M ⊨ ∀x A(x) iff for all d∈D, M[x↦d] ⊨ A(x).
```

**B — what it claims:**
```
First theorem: Any consistent formal system F capable of expressing elementary arithmetic contains statements that are true but unprovable within F (Gödel, 1931). Second theorem: Such a system F cannot prove its own consistency. These theorems establish an absolute ceiling on formal knowledge: no finite set of axioms can capture all mathematical truth, and no sufficiently powerful system can bootstrap its own validation. The proofs use diagonalisation — a self-referential construction that encodes 'this statement is unprovable'.
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 34

**A:** BIO19: Thermodynamics of Biochemical Copying (Ouldridge, Govern & ten Wolde 2017)

**B:** NE08: Generalised and Finite-Time Landauer Bounds, and Their Experimental Tests

**A — what it claims:**
```
Copying is logically reversible and has no minimum dissipation in principle (NE07). What copying does require is set by persistence. Ouldridge, Govern & ten Wolde (2017, PRX): a canonical biochemical readout network, like a measurement, generates correlations between readout and receptor; generating correlations that persist after the direct interaction ends requires free energy kT × I (I = mutual information, in nats), and if those correlations are not used to extract work but lost, that amount sets a lower bound on dissipation. For general input such networks cannot reach this bound even with arbitrarily slow reactions or weak driving; they face an accuracy–dissipation trade-off worse than
```

**A — mathematical form:**
```
Persistent correlation (PRX 2017):  free energy required ≥ kT · I(copy; source)
  dissipated only if the correlation is lost without use;  stored (recoverable in principle) otherwise
Readout networks (PRX 2017):  w_chem / n_copy ≥ kT · I   (efficiency η = kT·I / (w_chem/n_copy) ≤ 1)
Copying itself:  y := y + x  is logically reversible (NE07) — no floor in principle
```

**B — what it claims:**
```
Landauer's kT ln 2 per bit (B5) is the special case of a general second-law statement. Esposito & Van den Broeck (2011): the work needed to take a system in contact with a heat bath between given non-equilibrium states is at least the equilibrium free-energy difference plus kT times the change in the relative entropy of the state with respect to equilibrium. Erasing a symmetric one-bit memory is the case that gives kT ln 2.

Sagawa & Ueda (2009) derive lower bounds on the work cost of measurement and of erasure separately. Their erasure bound reproduces Landauer's principle for a symmetric memory; for other memories it departs from it (the principle breaks down as a statement about erasure a
```

**B — mathematical form:**
```
Esposito–Van den Broeck 2011:
  W ≥ ΔF_eq + kT [ D(ρ_final‖ρ_eq,final) − D(ρ_initial‖ρ_eq,initial) ]
  symmetric double-well erasure: ΔF_eq = 0, ρ_initial = ρ_eq, D(ρ_final‖ρ_eq) = ln 2 ⇒ W ≥ kT ln 2
Finite time: for slow protocols the excess work falls off as 1/τ (the form Jun et al. 2014 fit);
  Proesmans et al. 2020 give the minimum and a short-time closed form
Jun et al. 2014 (asymptotic, from a 1/τ fit): full erasure 0.71 ± 0.03 kT; no erasure 0.05 ± 0.03 kT
```

## Pair 35

**A:** Gibbs–Helmholtz Equation

**B:** Carnot Efficiency and Thermodynamic Temperature

**A — what it claims:**
```
Relates the temperature dependence of Gibbs free energy to enthalpy: (∂(G/T)/∂T)_P = −H/T². Equivalently, ΔG = ΔH − TΔS sets the criterion for spontaneous processes (ΔG < 0). Free energy is the thermodynamic potential that determines chemical equilibrium and spontaneity at constant T and P.
```

**A — mathematical form:**
```
(∂(ΔG/T)/∂T)_P = −ΔH/T²  |  ΔG = ΔH − TΔS
```

**B — what it claims:**
```
The thermodynamic (Kelvin) temperature scale is defined operationally through Carnot cycle efficiency: T_cold/T_hot = Q_cold/Q_hot for a reversible cycle. This makes temperature a fundamental ratio, independent of any working substance. It is the absolute definition of temperature that underpins all of thermodynamics.
```

**B — mathematical form:**
```
T_cold / T_hot = Q_cold / Q_hot  (for reversible Carnot cycle)
```

## Pair 36

**A:** Propositional Logic (PL)

**B:** Law of Definite Composition

**A — what it claims:**
```
Propositional logic is the truth-functional calculus over atomic propositions connected by the logical connectives ¬, ∧, ∨, →, ↔. It is the foundational fragment of formal logic: decidable, sound, and complete. Every formula has a determinate truth value under any valuation of its atomic components, and every tautology is provable. PL captures the Boolean structure of reasoning and serves as the base layer on which all richer logics are built.
```

**A — mathematical form:**
```
Syntax: atoms p, q, r ∈ Atoms; formulas built by ¬A, A∧B, A∨B, A→B, A↔B. Semantics: valuation v: Atoms→{T,F} extended to all formulas by truth tables. A formula A is a tautology iff v(A)=T for all v. Decidability: truth-table method runs in O(2ⁿ) for n atoms. Satisfiability is NP-complete (Cook-Levin).
```

**B — what it claims:**
```
A chemical compound always contains the same elements in the same mass ratio, regardless of its source or preparation. This is the empirical foundation of atomic theory — discrete atoms combine in fixed integer ratios. It implies that matter has a discrete, not continuous, structure.
```

**B — mathematical form:**
```
Mass fraction of element i = constant for any sample of compound C
```

## Pair 37

**A:** Henderson–Hasselbalch Equation

**B:** Archie's Law

**A — what it claims:**
```
The pH of a buffer solution is determined by the pKa of the weak acid and the logarithm of the ratio of conjugate base to acid concentrations (Henderson, 1908; Hasselbalch, 1916). Buffers resist pH change most effectively when pH = pKa, where [A⁻] = [HA]. This equation quantifies the pH of biological fluids, blood, and biochemical buffers with high precision.
```

**A — mathematical form:**
```
pH = pKa + log([A⁻]/[HA])
Derivation: Ka = [H⁺][A⁻]/[HA] → pH = pKa + log([A⁻]/[HA])
Buffer capacity: β = 2.303 · C · Ka[H⁺] / (Ka + [H⁺])²  (maximum at pH = pKa)
```

**B — what it claims:**
```
Empirical law relating electrical resistivity of a saturated porous rock to its porosity φ and water resistivity: ρ_rock = a·ρ_water·φ^(−m)·S_w^(−n). The exponent m (cementation factor) encodes the geometric complexity of the pore network — a fractal-dimension signature.
```

**B — mathematical form:**
```
ρ_rock = a · ρ_water · φ^(−m) · S_w^(−n)
```

## Pair 38

**A:** Ideal Gas Law

**B:** Henry's Law

**A — what it claims:**
```
For an ideal gas (no intermolecular forces, point particles), pressure, volume, temperature, and amount are related by PV = nRT. This unifies Boyle's law (GL2), Charles's law (GL3), Gay-Lussac's law (GL4), and Avogadro's law (GL5) into a single equation. The ideal gas is the reference state for all real-gas thermodynamics — deviations from it signal intermolecular interactions.
```

**A — mathematical form:**
```
PV = nRT  (R ≈ 8.314 J·mol⁻¹·K⁻¹)
```

**B — what it claims:**
```
The amount of gas dissolved in a liquid is proportional to the partial pressure of that gas above the liquid: C = k_H · P. Henry's law governs blood gas exchange in physiology, carbonation in beverages, and ocean CO₂ absorption. Breaks down at high concentrations — a saturation effect analogous to F4.
```

**B — mathematical form:**
```
C = k_H · P  (C = dissolved concentration, P = partial pressure)
```

## Pair 39

**A:** EWS2: Experimental Tests of Early-Warning Signals (Carpenter et al. 2011; Dai et al. 2012)

**B:** EWS3: Tipping-Point Types and Transitions Without Warning (Ashwin et al. 2012; Hastings & Wysham 2010; Ditlevsen & Johnsen 2010)

**A — what it claims:**
```
Two independent experiments observed the signals of critical slowing down (EWS1) before a transition that the experimenters induced.

Whole lake (Carpenter et al. 2011, *Science* 332:1079–1082). Top predators (largemouth bass) were added to a lake dominated by planktivorous fish over three summers (2008–2010); a nearby lake dominated by adult bass was left unmanipulated as a reference. In the abstract's words, warning signals were evident in the manipulated lake "more than a year before the food web transition was complete". The indicators were high variance and coefficient of variation, return rates near zero, lag-1 autocorrelations near one, high skewness, and a shift of spectral power to 
```

**A — mathematical form:**
```
No new mathematics. Both test the EWS1 predictions:
  as the control parameter approaches the threshold,  return rate → 0,  lag-1 autocorrelation → 1,
  variance ↑  (Carpenter et al. compare against a simultaneously monitored reference lake)

> **NOTE 2026-12-14 (`gsw-verification-pass-2026-12-14`).** Dai et al. measured autocorrelation time and return time *increasing* (and the coefficient of variation and SD rising). 'Return rate → 0, lag-1 AC → 1' is the theory's limit, not what the experiment reports. *The text above is unchanged.* (Report: `docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md`.)
```

**B — what it claims:**
```
Not every abrupt transition is the slow approach to a bifurcation that critical slowing down (EWS1) assumes.

Ashwin, Wieczorek, Vitolo & Cox (2012, *Phil. Trans. R. Soc. A* 370:1166–1184) separate three mechanisms. B-tipping is associated with a bifurcation of the quasi-static system. N-tipping is induced by noise. R-tipping (rate-dependent) happens when a parameter changes fast enough that the system fails to track a moving attractor; it "need not be associated with either bifurcations or noise" (abstract). They show all three in a simple global energy-balance climate model.

Hastings & Wysham (2010, *Ecol. Lett.* 13:464–472; abstract only) argue that nonlinearity combined with environment
```

**B — mathematical form:**
```
Langevin picture used by Ditlevsen & Johnsen (author draft):
  ẋ = −∂ₓU_μ(x) + σ η,   test potential U_μ(x) = x⁴/4 − x²/2 − μx,  fold at μ₀ = −2√3/9
  B-tipping: μ(t) drifts to μ₀ — variance and autocorrelation rise before the jump
  N-tipping: μ fixed, a large fluctuation crosses the barrier — no rise

R-tipping (Ashwin et al. 2012, as stated in the abstract): a sufficiently rapid change of an input or parameter makes the system move away from a branch of attractors that, at each frozen parameter value, is still stable.
```

## Pair 40

**A:** Hess's Law

**B:** Second Law of Thermodynamics

**A — what it claims:**
```
The total enthalpy change of a reaction is independent of the path taken — it depends only on the initial and final states. This is a direct consequence of energy conservation (TD2): enthalpy H is a state function. Hess's law allows calculation of reaction enthalpies from tabulated values without direct measurement.
```

**A — mathematical form:**
```
ΔH_total = Σ ΔH_steps  (path-independent)
```

**B — what it claims:**
```
The total entropy of an isolated system never decreases: ΔS ≥ 0. Entropy S measures the number of microstates consistent with a macrostate (Boltzmann: S = k_B ln Ω). The second law is the master thermodynamic constraint: it defines the arrow of time, sets the limit on engine efficiency (Carnot), and — in its information-theoretic reading — sets the cost of erasing information (Landauer). It applies at every scale from molecular collisions to cosmological structure formation.
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 41

**A:** Raoult's Law

**B:** van der Waals Equation

**A — what it claims:**
```
The vapor pressure of an ideal solution component is proportional to its mole fraction: P_A = x_A P°_A. Deviations from Raoult's law signal non-ideal behavior (intermolecular interactions). An additive mixing rule — the simplest thermodynamic model of solution behavior.
```

**A — mathematical form:**
```
P_A = x_A · P°_A  (x_A = mole fraction of A, P°_A = pure vapor pressure)
```

**B — what it claims:**
```
Real gases deviate from ideal behaviour because molecules have finite volume and exert attractive forces on each other. Van der Waals (1873) corrected the Ideal Gas Law by subtracting the excluded volume (b per mole) and adding a pressure correction for intermolecular attraction (a/V²). The equation predicts gas-liquid phase transitions and the critical point (Tc, Pc, Vc) — phenomena entirely absent from the Ideal Gas Law. At low density (a→0, b→0), it reduces exactly to PV=nRT.
```

**B — mathematical form:**
```
(P + n²a/V²)(V − nb) = nRT

Per-mole form:  (P + a/Vm²)(Vm − b) = RT

Critical point:  Tc = 8a/27Rb,   Pc = a/27b²,   Vc = 3nb
Reduced variables:  Pr = P/Pc,  Tr = T/Tc,  Vr = V/Vc
Law of Corresponding States:  (Pr + 3/Vr²)(3Vr − 1) = 8Tr
```

## Pair 42

**A:** BIO17: Kinetic Proofreading (Hopfield 1974; Ninio 1975)

**B:** The Counterexample Method

**A — what it claims:**
```
A single equilibrium discrimination between a right substrate C and a wrong one D, differing in binding free energy ΔG, gives an error fraction no lower than f₀ = exp(−ΔG/RT). Hopfield (1974; independently Ninio 1975) showed how to do better. Add a nonspecific intermediate step, driven out of equilibrium by nucleoside triphosphate hydrolysis, from which either substrate can drop off. The same off-rate discrimination then acts twice, and the error falls to about f₀²; n proofreading stages give about f₀^(n+1). The driving step must be pushed out of equilibrium by a factor of at least ~1/f₀; triphosphate hydrolysis provides up to ~10⁸. Hopfield describes the mechanism as an effective delay, whi
```

**A — mathematical form:**
```
Equilibrium discrimination (Hopfield 1974):  f ≥ f₀ = K_D/K_C = exp(−ΔG_CD / RT)
One driven proofreading step:               f ≈ f₀²   (n steps: f ≈ f₀^(n+1))
Driving requirement:                         (m′/m) ≳ (1/f₀)·(m′/m)_equilibrium
Sartori & Pigolotti 2015: error reduction bounded by the chemical driving of the proofreading reaction
```

**B — what it claims:**
```
The counterexample method demonstrates that an argument form is invalid by exhibiting a single interpretation in which all premises are true and the conclusion is false. Because validity requires truth-preservation across all interpretations, a single failure refutes the universal claim. The method is constructive: it produces explicit evidence of invalidity. One counterexample suffices.
```

**B — mathematical form:**
```
To show P₁,...,Pₙ ⊭ C: exhibit a valuation v (for PL) or a model M (for QL) such that v(Pᵢ)=T for all i and v(C)=F. For propositional logic: find a truth-table row with all premises true and conclusion false. For predicate logic: specify a domain D with interpretations of predicates and constants such that all Pᵢ evaluate to true and C to false.
```

## Pair 43

**A:** Bekenstein Bound

**B:** Quantum Relative Entropy

**A — what it claims:**
```
The Bekenstein bound S ≤ 2πER/ℏc states that the maximum entropy (equivalently, the maximum information content) of any physical system contained within a sphere of radius R and total energy E is finite and proportional to the product of energy and size (Bekenstein, 1981). This is not merely a limit on our ability to measure — it is a fundamental bound on the number of distinguishable quantum states a region of spacetime can contain. The bound implies that nature has a finite information density: there is a maximum number of bits per unit volume, set by the Planck scale. This connects information theory directly to gravitational physics: the bound arises from requiring that the system not fo
```

**A — mathematical form:**
```
S ≤ 2πER / ℏc  (in natural units: S ≤ 2πER)

where:
  S = entropy (in nats; divide by ln 2 for bits)
  E = total energy of the system
  R = radius of the smallest enclosing sphere
  ℏ = reduced Planck constant
  c = speed of light

Equivalently: number of bits ≤ 2πER / (ℏc ln 2)
```

**B — what it claims:**
```
Quantum relative entropy S(ρ||σ) = Tr(ρ log ρ − ρ log σ) is the quantum generalisation of Kullback-Leibler divergence, measuring the distinguishability between two quantum states ρ and σ (Umegaki, 1962). Like its classical counterpart, it is non-negative (Klein's inequality: S(ρ||σ) ≥ 0) and equals zero only when ρ = σ. It is monotonically non-increasing under completely positive trace-preserving maps — the quantum data processing inequality. This monotonicity is the deepest formulation of the second law of quantum thermodynamics: quantum operations can only destroy the distinguishability between states. The quantum Fisher information emerges as the Hessian of quantum relative entropy, linki
```

**B — mathematical form:**
```
S(ρ||σ) = Tr(ρ log ρ − ρ log σ)

Properties:
  S(ρ||σ) ≥ 0  (Klein's inequality)
  S(ρ||σ) = 0  iff ρ = σ
  S(Φ(ρ)||Φ(σ)) ≤ S(ρ||σ)  (monotonicity under CPTP maps)

Pinsker's inequality: ||ρ − σ||₁² ≤ 2 S(ρ||σ)

Quantum Fisher information: g_ij^Q = −∂²S(ρ_θ||ρ_{θ₀})/∂θ^i∂θ^j |_{θ=θ₀}
```

## Pair 44

**A:** Charles's Law

**B:** Henry's Law

**A — what it claims:**
```
At constant pressure, the volume of an ideal gas is proportional to its absolute temperature: V/T = const. A direct consequence of kinetic energy increasing with temperature.
```

**A — mathematical form:**
```
V₁/T₁ = V₂/T₂  (isobaric)
```

**B — what it claims:**
```
The amount of gas dissolved in a liquid is proportional to the partial pressure of that gas above the liquid: C = k_H · P. Henry's law governs blood gas exchange in physiology, carbonation in beverages, and ocean CO₂ absorption. Breaks down at high concentrations — a saturation effect analogous to F4.
```

**B — mathematical form:**
```
C = k_H · P  (C = dissolved concentration, P = partial pressure)
```

## Pair 45

**A:** Fisher-Rao Metric

**B:** Law of Microscopic Reversibility

**A — what it claims:**
```
The Fisher-Rao metric ds² = g_ij dθ^i dθ^j, where g_ij = E[∂_i log f · ∂_j log f], is the unique Riemannian metric on the space of probability distributions that is invariant under sufficient statistics (Chentsov's theorem, 1972). It endows the manifold of parametric probability distributions with a natural geometry where geodesic distance measures statistical distinguishability. This is the foundational object of information geometry (Amari, 1985). The Fisher-Rao metric on thermodynamic state space IS the Ruppeiner metric, connecting information geometry to thermodynamic geometry. The Fisher-Rao metric on quantum state space IS the Fubini-Study metric (for pure states) or the Bures metric (
```

**A — mathematical form:**
```
ds² = g_ij(θ) dθ^i dθ^j

where g_ij(θ) = E[∂_i log f(x;θ) · ∂_j log f(x;θ)] = ∫ (∂_i log f)(∂_j log f) f dx

Chentsov uniqueness: g_ij is the ONLY Riemannian metric invariant under
Markov morphisms (sufficient statistics)

Geodesic distance: d(p,q) = arccos(∫ √(p(x)q(x)) dx)  (for statistical manifolds)

Ruppeiner metric: ds² = −∂²S/∂X^i∂X^j dX^i dX^j  (Hessian of entropy)
```

**B — what it claims:**
```
At equilibrium, the rate of every elementary process is exactly balanced by its reverse (detailed balance). No microscopic pathway can have a net flux at equilibrium. This follows from time-reversal symmetry in microscopic dynamics and is the molecular foundation of TD6 (Onsager reciprocal relations).
```

**B — mathematical form:**
```
k_forward [A][B] = k_reverse [C][D]  at equilibrium  (for A + B ⇌ C + D)
```

## Pair 46

**A:** IT06: Seifert Stochastic Thermodynamics

**B:** Second Law of Thermodynamics

**A — what it claims:**
```
Seifert's stochastic thermodynamics (Seifert, Rep. Prog. Phys. 75, 126001, 2012) provides the microscopic framework unifying all non-equilibrium fluctuation theorems under a single information-theoretic identity. For any stochastic process described by a trajectory x(t), the trajectory-level entropy production is s_tot[x(t)] = log[P_F[x(t)] / P_R[x̃(t)]], where P_F is the probability of the forward trajectory and P_R is the probability of the time-reversed trajectory under the reverse protocol. The integral fluctuation theorem ⟨e^{−s_tot}⟩ = 1 holds exactly for any stochastic process, and the Jarzynski equality and Crooks fluctuation theorem follow as special cases by setting s_tot = β(W − Δ
```

**A — mathematical form:**
```
Trajectory entropy production:
  s_tot[x(t)] = log[ P_F[x(t)] / P_R[x̃(t)] ]

Integral fluctuation theorem (master identity):
  ⟨e^{−s_tot}⟩ = 1   (exact, any protocol, any initial condition)

Second law from Jensen's inequality:
  ⟨s_tot⟩ = D_KL(P_F || P_R) ≥ 0

Special cases:
  Jarzynski:  s_tot = β(W − ΔF)
              → ⟨e^{−β(W−ΔF)}⟩ = 1
              → ⟨W_diss⟩ = ⟨W⟩ − ΔF ≥ 0

  Crooks:     P_F(s_tot = a) / P_R(s_tot = −a) = e^a
              (detailed fluctuation theorem / time-reversal symmetry)

Minimum dissipation (thermodynamic geometry):
  ⟨W_diss⟩ ≥ (1/τ) ∫ g_ij λ̇^i λ̇^j dt
  where g_ij = Fisher-Rao metric on parameter space
  Equality: minimum-dissipation path is a geodesic on Fisher-Rao manifold

> **CORRECTION 2026-10-18 (`gsw-it06-geodesic-check-2026-10-18`).** Jarzynski (equilibrium start at λ₀): ⟨e^{−β(W−ΔF)}⟩ = 1, the master fluctuation theorem with R = β(W − ΔF), a
```

**B — what it claims:**
```
The total entropy of an isolated system never decreases: ΔS ≥ 0. Entropy S measures the number of microstates consistent with a macrostate (Boltzmann: S = k_B ln Ω). The second law is the master thermodynamic constraint: it defines the arrow of time, sets the limit on engine efficiency (Carnot), and — in its information-theoretic reading — sets the cost of erasing information (Landauer). It applies at every scale from molecular collisions to cosmological structure formation.
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 47

**A:** Avogadro's Law

**B:** Zeroth Law of Thermodynamics

**A — what it claims:**
```
Equal volumes of all ideal gases at the same temperature and pressure contain equal numbers of molecules: V ∝ n at fixed T, P. This established that molecular count — not molecular type — determines volume, a profound insight into the nature of matter.
```

**A — mathematical form:**
```
V/n = RT/P = const  (at fixed T, P)
```

**B — what it claims:**
```
If system A is in thermal equilibrium with system B, and system B with system C, then A is in equilibrium with C. This transitivity defines temperature as an equivalence class of thermal states — it is what makes thermometry possible. It is logically prior to the other laws but was named last.
```

**B — mathematical form:**
```
T_A = T_B ∧ T_B = T_C ⟹ T_A = T_C
```

## Pair 48

**A:** Kirchhoff's Laws

**B:** IT09: Sloppy Models and Parameter-Space Compression (Machta et al. 2013)

**A — what it claims:**
```
Two rules for electrical circuits: (1) Current law (KCL): the sum of currents entering any node equals currents leaving — charge conservation. (2) Voltage law (KVL): the sum of voltages around any closed loop is zero — energy conservation. These are network-level expressions of the more fundamental EM5 (continuity) and TD2 (first law).
```

**A — mathematical form:**
```
KCL: Σ Iᵢₙ = Σ Iₒᵤₜ  |  KVL: Σ Vᵢ = 0 (around loop)
```

**B — what it claims:**
```
Many multiparameter models are "sloppy": the eigenvalues of their Fisher information matrix (FIM) are spread roughly evenly on a log scale over many decades, so a few stiff parameter combinations control behaviour and the rest barely matter (Transtrum et al. 2015, *J. Chem. Phys.* 143:010901). Machta, Chachra, Transtrum & Sethna (2013, *Science* 342:604–607) trace this to coarse-graining. In a hopping (diffusion) model and in the 2D Ising model, the FIM at the microscopic scale is not sloppy: "neither the diffusion model nor the Ising model are sloppy at their microscopic scales." When observables are coarsened — several time steps, or a decimated subset of sites — the eigenvalues of irrelev
```

**B — mathematical form:**
```
FIM (Machta 2013 Eq. 1):  g_μν = −Σ_x P_θ(x) ∂² log P_θ(x) / ∂θ^μ ∂θ^ν,   ds² = g_μν δθ^μ δθ^ν

Exponential family (Ising):  g_μν = ∂_μ∂_ν log Z = ⟨Φ_μ Φ_ν⟩ − ⟨Φ_μ⟩⟨Φ_ν⟩

Hopping model, n-th eigenvalue after time τ:  λ_n ∼ τ² (Dτ/a²)^{−n−1/2}

Irrelevant directions under coarse-graining by b (Quinn 2023 Eq. 16):
  d log(ds²)/db = −D + 2y_i      (y_i < 0, the RG exponent)
Relevant directions: the metric does not contract.

Sloppy spectrum: log λ_i roughly uniformly spaced over many decades.
```

## Pair 49

**A:** Dalton's Law of Partial Pressures

**B:** Boyle's Law

**A — what it claims:**
```
The total pressure of a mixture of non-reacting ideal gases equals the sum of the partial pressures of each component: P_total = Σ P_i. Each gas behaves independently, contributing pressure proportional to its mole fraction. A superposition principle for ideal gas mixtures.
```

**A — mathematical form:**
```
P_total = P₁ + P₂ + ... + Pₙ  |  Pᵢ = xᵢ · P_total
```

**B — what it claims:**
```
At constant temperature, the pressure of an ideal gas is inversely proportional to its volume: PV = const. Discovered empirically and now a special case of GL1 (ideal gas law).
```

**B — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

## Pair 50

**A:** D2: Feigenbaum Universality

**B:** Hess's Law

**A — what it claims:**
```
(none)
```

**A — mathematical form:**
```
$$\frac{a_n - a_{n-1}}{a_{n+1} - a_n} \to \delta \approx 4.669201...$$

$$\frac{d_n}{d_{n+1}} \to \alpha \approx 2.502907...$$

where $a_n$ is the parameter value at the $n$-th period-doubling bifurcation, $\delta$ is the ratio of successive bifurcation intervals, and $\alpha$ is the scaling factor for the distance between closest approaches in phase space.
```

**B — what it claims:**
```
The total enthalpy change of a reaction is independent of the path taken — it depends only on the initial and final states. This is a direct consequence of energy conservation (TD2): enthalpy H is a state function. Hess's law allows calculation of reaction enthalpies from tabulated values without direct measurement.
```

**B — mathematical form:**
```
ΔH_total = Σ ΔH_steps  (path-independent)
```

## Pair 51

**A:** BIO21: Energy Cost of Sensing and Adaptation (Lan et al. 2012; Govern & ten Wolde 2014)

**B:** Boyle's Law

**A — what it claims:**
```
Adaptation. Lan, Sartori, Neumann, Sourjik & Tu (2012) analysed a stochastic model of the minimal negative-feedback network behind many sensory adaptation systems: adaptation is necessarily dissipative, and continuous energy consumption is needed to keep the adapted state. They derive an energy–speed–accuracy relation: the dissipation rate is proportional to the adaptation speed times the logarithm of the inverse adaptation error. In E. coli one fuel molecule (SAM, ~29 kT) is hydrolysed per methylation–demethylation cycle; for ~10⁴ receptors and a ~10 s adaptation time the cost is ~3 × 10⁴ kT/s (~10³ ATP/s), about 5–10% of the cost of driving one flagellar motor. As cells de-energise, adapta
```

**A — mathematical form:**
```
Energy–speed–accuracy (Lan et al. 2012, Eq. 7):  Ẇ ≈ (c₀ σ_a²) · ω_m · ln(ε₀ / ε)
  equivalently ε ≈ ε₀ exp(−α ΔW) below a critical ΔW_c (ΔW = dissipation per methylation time)
E. coli: ~3 × 10⁴ kT/s ≈ 10³ ATP/s for ~10⁴ receptors, adaptation time ~10 s
Sartori et al. 2014: cost ≥ new information written; E. coli ≈ 2× the minimum
Govern & ten Wolde 2014: beating the equilibrium receptor limit needs ≳ 1 kT per receptor
```

**B — what it claims:**
```
At constant temperature, the pressure of an ideal gas is inversely proportional to its volume: PV = const. Discovered empirically and now a special case of GL1 (ideal gas law).
```

**B — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

## Pair 52

**A:** Nyquist-Shannon Sampling Theorem

**B:** Henry's Law

**A — what it claims:**
```
A continuous-time signal with maximum frequency component B Hz can be exactly reconstructed from discrete samples taken at a rate f_s ≥ 2B samples per second — the Nyquist rate (Nyquist, 1928; Shannon, 1949). Sampling below 2B causes aliasing: high-frequency components fold back into the low-frequency range, irreversibly corrupting the signal. The theorem is the mathematical foundation of all digital signal processing, telecommunications, and audio/video digitisation.
```

**A — mathematical form:**
```
If x(t) is band-limited: X(f) = 0 for |f| > B
Then: x(t) = Σ_n x(nT) · sinc((t − nT)/T),  T = 1/(2B)

Nyquist rate: f_s = 2B  (minimum sampling rate for perfect reconstruction)
Aliasing: f_s < 2B → components above f_s/2 appear as spurious lower-frequency aliases
Bandwidth-limited channel: capacity C = B log₂(1 + SNR)  (Shannon-Hartley, using Nyquist)
```

**B — what it claims:**
```
The amount of gas dissolved in a liquid is proportional to the partial pressure of that gas above the liquid: C = k_H · P. Henry's law governs blood gas exchange in physiology, carbonation in beverages, and ocean CO₂ absorption. Breaks down at high concentrations — a saturation effect analogous to F4.
```

**B — mathematical form:**
```
C = k_H · P  (C = dissolved concentration, P = partial pressure)
```

## Pair 53

**A:** B5: Landauer's Principle

**B:** NE09: Thermodynamic Uncertainty Relation — Scope and Violations (Barato & Seifert 2015; Gingrich et al. 2016)

**A — what it claims:**
```
(none)
```

**A — mathematical form:**
```
$$E_{\min} = k_B T \ln 2$$

per bit erased. The entropy floor for irreversible computation is $\Delta S \geq k_B \ln 2$ per bit.
```

**B — what it claims:**
```
For any current J (steps of a motor, molecules produced) in a non-equilibrium steady state, the relative uncertainty times the total entropy produced is at least 2k_B: an uncertainty ε requires a cost of at least 2k_BT/ε², independent of how long the output takes to generate (Barato & Seifert 2015, who proved it near equilibrium and conjectured it in general). Gingrich, Horowitz, Perunov & England (2016) proved it for long times by a linear-response-like bound on the large-deviation function of currents in Markov jump processes; Horowitz & Gingrich (2017) proved the finite-time version. It is vacuous at equilibrium.

SCOPE (Horowitz & Gingrich 2020): continuous-time jump or diffusion process
```

**B — mathematical form:**
```
TUR:  [Var(J_τ) / ⟨J_τ⟩²] · Σ_τ ≥ 2 k_B      (Σ_τ = total entropy produced in time τ)
Cost form (Barato & Seifert 2015):  cost ≥ 2 k_BT / ε²,  ε = relative uncertainty of the output
Quality factor:  Q ≡ Σ · Var(J)/⟨J⟩² ≥ 2 k_B
Valid: continuous-time Markov jump / overdamped diffusion, NESS, time-independent time-symmetric driving
Violated: inertia (Pietzonka 2022), time-dependent driving, magnetic fields, quantum transport, discrete time
```

## Pair 54

**A:** Thermodynamic Geometry (Ruppeiner Metric)

**B:** Kullback-Leibler Divergence

**A — what it claims:**
```
Ruppeiner's thermodynamic geometry defines a Riemannian metric on thermodynamic state space as the negative Hessian of the entropy: g_ij = −∂²S/∂X^i ∂X^j, where the X^i are extensive variables (energy, volume, particle number) (Ruppeiner, Rev. Mod. Phys. 67, 605, 1995). The geodesic distance in this metric measures the thermodynamic distinguishability between states — how far apart two states are in terms of their fluctuation properties. The Ruppeiner metric IS the Fisher-Rao metric applied to the canonical Gibbs ensemble: thermodynamic geometry and information geometry are the same geometry. The curvature of the Ruppeiner metric has physical meaning: it diverges at phase transitions (where 
```

**A — mathematical form:**
```
Ruppeiner metric: g_ij^R = −∂²S/∂X^i ∂X^j
  (negative Hessian of entropy w.r.t. extensive variables)

Weinhold metric: g_ij^W = ∂²U/∂S^i ∂S^j
  (Hessian of internal energy w.r.t. entropy + extensive variables)

Relation: ds²_R = (1/T) ds²_W

Identity with Fisher-Rao:
  g_ij^R = g_ij^{FR}(Gibbs)  for the canonical ensemble
  p(x|θ) = (1/Z) exp(−βH(x))
  →  g_ij^{FR} = −∂²S/∂X^i ∂X^j = g_ij^R

Curvature: R → ∞ at phase transitions;
  R < 0 attractive, R > 0 repulsive, R = 0 ideal gas
```

**B — what it claims:**
```
The Kullback-Leibler divergence D_KL(P||Q) = Σ p_i log(p_i/q_i) measures the information lost when distribution Q is used to approximate distribution P (Kullback & Leibler, 1951). It is not a distance (it is asymmetric and does not satisfy the triangle inequality), but it is the fundamental measure of statistical distinguishability between probability distributions. KL divergence applies to classical probability distributions; its quantum generalisation — the quantum relative entropy S(ρ||σ) = Tr(ρ log ρ − ρ log σ) — extends this to density matrices and quantum states, preserving the non-negativity and monotonicity properties in the non-commutative setting. KL divergence connects information
```

**B — mathematical form:**
```
D_KL(P||Q) = Σ_i p_i log(p_i / q_i) = E_P[log(P/Q)]

Continuous: D_KL(p||q) = ∫ p(x) log[p(x)/q(x)] dx

Properties:
  D_KL(P||Q) ≥ 0  (Gibbs' inequality)
  D_KL(P||Q) = 0  iff P = Q
  D_KL(P||Q) ≠ D_KL(Q||P)  in general (asymmetric)

Hessian: ∂²D_KL(p_θ||p_{θ₀}) / ∂θ^i∂θ^j |_{θ=θ₀} = g_ij(θ₀)  (Fisher metric)
```

## Pair 55

**A:** Cell Theory

**B:** Hubble–Lemaître Law

**A — what it claims:**
```
All living organisms are composed of one or more cells. The cell is the fundamental unit of structure and function in all life. All cells arise from pre-existing cells (omnis cellula e cellula — Virchow, 1855). This unifies the discontinuous, discrete structure of life: biological organisation is quantised at the cell.
```

**A — mathematical form:**
```
Cell number N(t) = N₀ · 2^(t/T_d) under binary fission, where T_d = ln(2)/μ is the doubling time and μ is the specific growth rate.
```

**B — what it claims:**
```
The recession velocity of a distant galaxy is proportional to its distance from the observer (Lemaître, 1927; Hubble, 1929). The proportionality constant H₀ (Hubble constant, ~70 km/s/Mpc) is the present-day rate of cosmic expansion. The law follows directly from the FLRW metric of General Relativity applied to a homogeneous, isotropic expanding universe. It constitutes the primary observational evidence for the Big Bang and cosmic expansion. At cosmological distances, peculiar velocities and redshift corrections apply.
```

**B — mathematical form:**
```
v = H₀ · d          (Hubble–Lemaître Law)

H₀ ≈ 67–73 km/s/Mpc  (current observational range; 'Hubble tension')

General FLRW form:  H(t) = ȧ(t)/a(t)   (Hubble parameter at cosmic time t)
Scale factor:        d(t) = a(t) · d_comoving
Redshift:            1 + z = a(t₀)/a(t_emit)
```

## Pair 56

**A:** Boyle's Law

**B:** Gibbs–Helmholtz Equation

**A — what it claims:**
```
At constant temperature, the pressure of an ideal gas is inversely proportional to its volume: PV = const. Discovered empirically and now a special case of GL1 (ideal gas law).
```

**A — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

**B — what it claims:**
```
Relates the temperature dependence of Gibbs free energy to enthalpy: (∂(G/T)/∂T)_P = −H/T². Equivalently, ΔG = ΔH − TΔS sets the criterion for spontaneous processes (ΔG < 0). Free energy is the thermodynamic potential that determines chemical equilibrium and spontaneity at constant T and P.
```

**B — mathematical form:**
```
(∂(ΔG/T)/∂T)_P = −ΔH/T²  |  ΔG = ΔH − TΔS
```

## Pair 57

**A:** Periodic Law

**B:** Bragg's Law

**A — what it claims:**
```
The physical and chemical properties of the elements are periodic functions of their atomic number Z (Mendeleev, 1869; Moseley's X-ray law, 1913). Elements arranged in order of increasing Z show recurring patterns in valence electron configuration, electronegativity, atomic radius, and ionisation energy. The period length (2, 8, 18, 32) reflects shell-filling in three-dimensional quantum mechanics.
```

**A — mathematical form:**
```
Moseley's law: √f = a(Z − b)  (X-ray frequency f scales as square root of (Z − screening constant))
Ionisation energy trend: IE₁ ≈ Z²_eff · 13.6 eV / n²  (Bohr model approximation)
Atomic radius trend: r ≈ n² a₀ / Z_eff  (decreases across period, increases down group)
```

**B — what it claims:**
```
When X-rays, neutrons, or electrons scatter from parallel crystal planes separated by interplanar spacing d, constructive interference occurs only at discrete glancing angles θ satisfying the Bragg condition (W.L. Bragg & W.H. Bragg, 1913). The integer n is the diffraction order. The law is the basis of X-ray crystallography, enabling determination of atomic structure from diffraction patterns. The same condition governs neutron and electron diffraction via de Broglie wavelengths.
```

**B — mathematical form:**
```
nλ = 2d sinθ

n = integer order (1, 2, 3, ...)
λ = wavelength of radiation (X-ray: ~0.1 nm; neutron: ~0.1–1 nm)
d = interplanar spacing (Ångströms; Miller indices hkl)
θ = glancing angle from the crystal plane surface

For cubic crystals: d_hkl = a / √(h² + k² + l²)
Bragg peaks at: sinθ = nλ/2d
```

## Pair 58

**A:** Von Neumann Entropy

**B:** Heisenberg Uncertainty Principle

**A — what it claims:**
```
The von Neumann entropy S(ρ) = −Tr(ρ log ρ) is the quantum generalisation of Shannon entropy, measuring the information content — equivalently the degree of mixedness — of a quantum state described by a density matrix ρ (von Neumann, 1932). For a pure state, S = 0; for a maximally mixed state of dimension d, S = log d. Von Neumann entropy quantifies entanglement: the entropy of a subsystem's reduced density matrix equals the entanglement entropy between subsystem and environment. This makes it the bridge between quantum information theory and black hole thermodynamics: the Bekenstein-Hawking entropy S_BH = A/4l_P² of a black hole equals the von Neumann entropy of the reduced density matrix o
```

**A — mathematical form:**
```
S(ρ) = −Tr(ρ log ρ) = −Σ_i λ_i log λ_i

where {λ_i} are eigenvalues of the density matrix ρ

For a bipartite pure state |ψ⟩_AB:
  S(ρ_A) = S(ρ_B)  (Schmidt decomposition symmetry)

Subadditivity: S(ρ_AB) ≤ S(ρ_A) + S(ρ_B)
Strong subadditivity: S(ρ_ABC) + S(ρ_B) ≤ S(ρ_AB) + S(ρ_BC)  (Lieb-Ruskai, 1973)
```

**B — what it claims:**
```
Position and momentum cannot be simultaneously known to arbitrary precision: ΔxΔp ≥ ℏ/2. Similarly for energy-time: ΔEΔt ≥ ℏ/2. In the information-theoretic reading: the uncertainty principle is a constraint on how much information about position and momentum an observer can extract simultaneously — a dimensional constraint on measurement. The DS framework reads ℏ as encoding the projection grain from higher to lower D_eff: the minimum uncertainty is the irreducible loss from dimensional projection.
```

**B — mathematical form:**
```
ΔxΔp ≥ ℏ/2  |  ΔEΔt ≥ ℏ/2
```

## Pair 59

**A:** Wiedemann–Franz Law

**B:** Quantum Relative Entropy

**A — what it claims:**
```
In metals, the ratio of thermal conductivity κ to electrical conductivity σ is proportional to temperature T, with a nearly universal proportionality constant L called the Lorenz number (Wiedemann & Franz, 1853; Drude, 1900; Sommerfeld, 1927). This universality arises because both thermal and electrical transport in metals are dominated by the same charge carriers — conduction electrons — governed by Fermi-Dirac statistics. Significant deviations signal strongly correlated electron physics.
```

**A — mathematical form:**
```
κ / σ = L · T

Lorenz number (Sommerfeld):  L = π²kB² / 3e²  ≈  2.44 × 10⁻⁸  W·Ω·K⁻²

For comparison:
  Copper at 300 K:  κ ≈ 400 W/m·K,  σ ≈ 6×10⁷ Ω⁻¹m⁻¹  →  L ≈ 2.2×10⁻⁸ W·Ω·K⁻²
  Gold at 300 K:   L ≈ 2.3×10⁻⁸ W·Ω·K⁻²
```

**B — what it claims:**
```
Quantum relative entropy S(ρ||σ) = Tr(ρ log ρ − ρ log σ) is the quantum generalisation of Kullback-Leibler divergence, measuring the distinguishability between two quantum states ρ and σ (Umegaki, 1962). Like its classical counterpart, it is non-negative (Klein's inequality: S(ρ||σ) ≥ 0) and equals zero only when ρ = σ. It is monotonically non-increasing under completely positive trace-preserving maps — the quantum data processing inequality. This monotonicity is the deepest formulation of the second law of quantum thermodynamics: quantum operations can only destroy the distinguishability between states. The quantum Fisher information emerges as the Hessian of quantum relative entropy, linki
```

**B — mathematical form:**
```
S(ρ||σ) = Tr(ρ log ρ − ρ log σ)

Properties:
  S(ρ||σ) ≥ 0  (Klein's inequality)
  S(ρ||σ) = 0  iff ρ = σ
  S(Φ(ρ)||Φ(σ)) ≤ S(ρ||σ)  (monotonicity under CPTP maps)

Pinsker's inequality: ||ρ − σ||₁² ≤ 2 S(ρ||σ)

Quantum Fisher information: g_ij^Q = −∂²S(ρ_θ||ρ_{θ₀})/∂θ^i∂θ^j |_{θ=θ₀}
```

## Pair 60

**A:** CAP Theorem

**B:** Brewster's Angle

**A — what it claims:**
```
A distributed data store cannot simultaneously guarantee all three of: Consistency (every read returns the most recent write or an error), Availability (every request receives a non-error response), and Partition tolerance (the system continues operating despite network partitions that prevent communication between nodes). Any practical distributed system must choose two of the three (Brewer conjecture, 2000; proved Gilbert & Lynch, 2002). In the presence of partitions — which are unavoidable in real networks — a system must choose between consistency and availability.
```

**A — mathematical form:**
```
CAP: ¬(C ∧ A ∧ P)  — at most two of three simultaneously

With partitions (unavoidable in practice):
  CP systems: consistent + partition-tolerant (sacrifice availability: return errors during partitions)
  AP systems: available + partition-tolerant (sacrifice consistency: may return stale data)
  CA systems: only possible without network partitions (unrealistic for distributed systems)

Formal: in an asynchronous network, ∄ algorithm guaranteeing all three.
```

**B — what it claims:**
```
At Brewster's angle, reflected light is completely polarized with its electric field parallel to the surface. The condition is tan θ_B = n₂/n₁. At this angle, reflected and refracted rays are perpendicular. A geometric consequence of electromagnetic boundary conditions in D=3.
```

**B — mathematical form:**
```
tan θ_B = n₂/n₁
```

## Pair 61

**A:** Archimedes' Principle

**B:** Fisher-Rao Metric

**A — what it claims:**
```
A body immersed in a fluid experiences an upward buoyant force equal to the weight of the fluid it displaces. The principle follows from the pressure gradient in a gravitational field integrated over the body's volume. It is a consequence of the geometric relationship between volume displacement and pressure in D=3.
```

**A — mathematical form:**
```
F_buoy = ρ_fluid · g · V_displaced
```

**B — what it claims:**
```
The Fisher-Rao metric ds² = g_ij dθ^i dθ^j, where g_ij = E[∂_i log f · ∂_j log f], is the unique Riemannian metric on the space of probability distributions that is invariant under sufficient statistics (Chentsov's theorem, 1972). It endows the manifold of parametric probability distributions with a natural geometry where geodesic distance measures statistical distinguishability. This is the foundational object of information geometry (Amari, 1985). The Fisher-Rao metric on thermodynamic state space IS the Ruppeiner metric, connecting information geometry to thermodynamic geometry. The Fisher-Rao metric on quantum state space IS the Fubini-Study metric (for pure states) or the Bures metric (
```

**B — mathematical form:**
```
ds² = g_ij(θ) dθ^i dθ^j

where g_ij(θ) = E[∂_i log f(x;θ) · ∂_j log f(x;θ)] = ∫ (∂_i log f)(∂_j log f) f dx

Chentsov uniqueness: g_ij is the ONLY Riemannian metric invariant under
Markov morphisms (sufficient statistics)

Geodesic distance: d(p,q) = arccos(∫ √(p(x)q(x)) dx)  (for statistical manifolds)

Ruppeiner metric: ds² = −∂²S/∂X^i∂X^j dX^i dX^j  (Hessian of entropy)
```

## Pair 62

**A:** Charles's Law

**B:** Raoult's Law

**A — what it claims:**
```
At constant pressure, the volume of an ideal gas is proportional to its absolute temperature: V/T = const. A direct consequence of kinetic energy increasing with temperature.
```

**A — mathematical form:**
```
V₁/T₁ = V₂/T₂  (isobaric)
```

**B — what it claims:**
```
The vapor pressure of an ideal solution component is proportional to its mole fraction: P_A = x_A P°_A. Deviations from Raoult's law signal non-ideal behavior (intermolecular interactions). An additive mixing rule — the simplest thermodynamic model of solution behavior.
```

**B — mathematical form:**
```
P_A = x_A · P°_A  (x_A = mole fraction of A, P°_A = pure vapor pressure)
```

## Pair 63

**A:** BIO19: Thermodynamics of Biochemical Copying (Ouldridge, Govern & ten Wolde 2017)

**B:** NE09: Thermodynamic Uncertainty Relation — Scope and Violations (Barato & Seifert 2015; Gingrich et al. 2016)

**A — what it claims:**
```
Copying is logically reversible and has no minimum dissipation in principle (NE07). What copying does require is set by persistence. Ouldridge, Govern & ten Wolde (2017, PRX): a canonical biochemical readout network, like a measurement, generates correlations between readout and receptor; generating correlations that persist after the direct interaction ends requires free energy kT × I (I = mutual information, in nats), and if those correlations are not used to extract work but lost, that amount sets a lower bound on dissipation. For general input such networks cannot reach this bound even with arbitrarily slow reactions or weak driving; they face an accuracy–dissipation trade-off worse than
```

**A — mathematical form:**
```
Persistent correlation (PRX 2017):  free energy required ≥ kT · I(copy; source)
  dissipated only if the correlation is lost without use;  stored (recoverable in principle) otherwise
Readout networks (PRX 2017):  w_chem / n_copy ≥ kT · I   (efficiency η = kT·I / (w_chem/n_copy) ≤ 1)
Copying itself:  y := y + x  is logically reversible (NE07) — no floor in principle
```

**B — what it claims:**
```
For any current J (steps of a motor, molecules produced) in a non-equilibrium steady state, the relative uncertainty times the total entropy produced is at least 2k_B: an uncertainty ε requires a cost of at least 2k_BT/ε², independent of how long the output takes to generate (Barato & Seifert 2015, who proved it near equilibrium and conjectured it in general). Gingrich, Horowitz, Perunov & England (2016) proved it for long times by a linear-response-like bound on the large-deviation function of currents in Markov jump processes; Horowitz & Gingrich (2017) proved the finite-time version. It is vacuous at equilibrium.

SCOPE (Horowitz & Gingrich 2020): continuous-time jump or diffusion process
```

**B — mathematical form:**
```
TUR:  [Var(J_τ) / ⟨J_τ⟩²] · Σ_τ ≥ 2 k_B      (Σ_τ = total entropy produced in time τ)
Cost form (Barato & Seifert 2015):  cost ≥ 2 k_BT / ε²,  ε = relative uncertainty of the output
Quality factor:  Q ≡ Σ · Var(J)/⟨J⟩² ≥ 2 k_B
Valid: continuous-time Markov jump / overdamped diffusion, NESS, time-independent time-symmetric driving
Violated: inertia (Pietzonka 2022), time-dependent driving, magnetic fields, quantum transport, discrete time
```

## Pair 64

**A:** Conservation of Energy

**B:** Hess's Law

**A — what it claims:**
```
The total energy of an isolated system — summed across all forms (kinetic, potential, rest-mass, thermal, electromagnetic, etc.) — is constant in time. Energy can be transformed between forms but cannot be created or destroyed. By Noether's Theorem, this is the consequence of time-translation symmetry: physical laws that do not change with time imply energy conservation. The First Law of Thermodynamics (TD2) is the thermodynamic form; Einstein's E=mc² extends it to include rest-mass energy.
```

**A — mathematical form:**
```
E_total = KE + PE + E_internal + ... = const  (isolated system)

dE/dt = P_ext  (power from external sources)

Mechanics:     E = ½mv² + V(x)
Thermodynamics: ΔU = Q − W          (TD2)
Relativity:    E² = (pc)² + (mc²)²  (rest-mass included)
Quantum:       d⟨H⟩/dt = 0  when ∂H/∂t = 0
```

**B — what it claims:**
```
The total enthalpy change of a reaction is independent of the path taken — it depends only on the initial and final states. This is a direct consequence of energy conservation (TD2): enthalpy H is a state function. Hess's law allows calculation of reaction enthalpies from tabulated values without direct measurement.
```

**B — mathematical form:**
```
ΔH_total = Σ ΔH_steps  (path-independent)
```

## Pair 65

**A:** EWS2: Experimental Tests of Early-Warning Signals (Carpenter et al. 2011; Dai et al. 2012)

**B:** EWS4: False Alarms and Limits of Early-Warning Detection (Boettiger & Hastings 2012; Jäger & Füllsack 2019; Kéfi et al. 2013)

**A — what it claims:**
```
Two independent experiments observed the signals of critical slowing down (EWS1) before a transition that the experimenters induced.

Whole lake (Carpenter et al. 2011, *Science* 332:1079–1082). Top predators (largemouth bass) were added to a lake dominated by planktivorous fish over three summers (2008–2010); a nearby lake dominated by adult bass was left unmanipulated as a reference. In the abstract's words, warning signals were evident in the manipulated lake "more than a year before the food web transition was complete". The indicators were high variance and coefficient of variation, return rates near zero, lag-1 autocorrelations near one, high skewness, and a shift of spectral power to 
```

**A — mathematical form:**
```
No new mathematics. Both test the EWS1 predictions:
  as the control parameter approaches the threshold,  return rate → 0,  lag-1 autocorrelation → 1,
  variance ↑  (Carpenter et al. compare against a simultaneously monitored reference lake)

> **NOTE 2026-12-14 (`gsw-verification-pass-2026-12-14`).** Dai et al. measured autocorrelation time and return time *increasing* (and the coefficient of variation and SD rising). 'Return rate → 0, lag-1 AC → 1' is the theory's limit, not what the experiment reports. *The text above is unchanged.* (Report: `docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md`.)
```

**B — what it claims:**
```
A rising indicator is not evidence of an approaching tipping point unless its error rates are known.

Error rates (Boettiger & Hastings 2012, *J. R. Soc. Interface* 9:2527–2539). Proposed early-warning methods "hardly ever characterize their expected error rates" (abstract). They give a model-based (likelihood) approach that quantifies the trade-off between false alarms and missed warnings with receiver operating characteristic (ROC) curves. They find these error rates "can be quite severe for common indicators even under favourable assumptions", and that a model-based indicator can do better.

Selection bias (Boettiger & Hastings 2012, *Proc. R. Soc. B* 279:4734–4739, "the prosecutor's fall
```

**B — mathematical form:**
```
Detection as classification (Boettiger & Hastings 2012):
  for a decision threshold on an indicator statistic, false-positive rate vs true-positive rate → ROC curve
  error rates must be estimated against null (no-transition) simulations, not only on systems that tipped

Bayes form of the selection bias (Boettiger & Hastings 2012b):
  P(signal | no approach to a bifurcation) small does not imply P(no approach | signal) small
```

## Pair 66

**A:** Walther's Law of Facies

**B:** Maximum Entropy Principle

**A — what it claims:**
```
Sedimentary environments (facies) that are laterally adjacent in space will appear vertically adjacent in the stratigraphic record — if no major unconformity separates them. Lateral spatial gradients translate directly into vertical temporal sequences during transgression/regression.
```

**A — mathematical form:**
```
Lateral facies sequence ↔ vertical facies sequence  (under conformable deposition)
```

**B — what it claims:**
```
Among all probability distributions consistent with known constraints, the one with maximum Shannon entropy is the least-biased choice — it incorporates exactly the available information without assuming anything beyond it (Jaynes, 1957). This is the principle of maximum ignorance: MaxEnt selects the distribution that makes the fewest unjustified assumptions. Jaynes showed this is the unique rational inference procedure consistent with the available information.
```

**B — mathematical form:**
```
max H(p) = −Σ p_i log p_i
subject to: Σ p_i = 1  and  Σ p_i f_k(x_i) = ⟨f_k⟩  (constraint moments)

Solution (exponential family): p_i = exp(−Σ_k λ_k f_k(x_i)) / Z
where Z = Σ_i exp(−Σ_k λ_k f_k(x_i))  (partition function)

Examples:
  No constraints → uniform distribution
  Fixed mean → exponential distribution
  Fixed mean and variance → Gaussian distribution
```

## Pair 67

**A:** Halting Problem — Turing Undecidability

**B:** Propositional Logic (PL)

**A — what it claims:**
```
There is no algorithm that, given an arbitrary program P and input I, always correctly determines whether P halts (terminates) or runs forever (Turing, 1936). The halting problem is undecidable — it is not merely difficult but provably impossible. This is the first and most fundamental undecidability result, proved by diagonalisation: assume a halter H exists, build a program D that halts iff H says it doesn't, then ask H about D — contradiction.
```

**A — mathematical form:**
```
HALT = {⟨M, w⟩ : Turing machine M halts on input w}
Theorem: HALT is not Turing-decidable
Proof: Diagonalisation — assume decider H exists, construct D(x): run H(x,x); if H says 'halt', loop; if H says 'loop', halt. Then H(D,D) is contradictory.
HALT is Turing-recognisable (semi-decidable) but not co-recognisable.
```

**B — what it claims:**
```
Propositional logic is the truth-functional calculus over atomic propositions connected by the logical connectives ¬, ∧, ∨, →, ↔. It is the foundational fragment of formal logic: decidable, sound, and complete. Every formula has a determinate truth value under any valuation of its atomic components, and every tautology is provable. PL captures the Boolean structure of reasoning and serves as the base layer on which all richer logics are built.
```

**B — mathematical form:**
```
Syntax: atoms p, q, r ∈ Atoms; formulas built by ¬A, A∧B, A∨B, A→B, A↔B. Semantics: valuation v: Atoms→{T,F} extended to all formulas by truth tables. A formula A is a tautology iff v(A)=T for all v. Decidability: truth-table method runs in O(2ⁿ) for n atoms. Satisfiability is NP-complete (Cook-Levin).
```

## Pair 68

**A:** EWS4: False Alarms and Limits of Early-Warning Detection (Boettiger & Hastings 2012; Jäger & Füllsack 2019; Kéfi et al. 2013)

**B:** EWS7: Covariance-Eigenvalue and Dominant-Mode Early-Warning Indicators (Held & Kleinen 2004; Brock & Carpenter 2006; Chen et al. 2012, 2019)

**A — what it claims:**
```
A rising indicator is not evidence of an approaching tipping point unless its error rates are known.

Error rates (Boettiger & Hastings 2012, *J. R. Soc. Interface* 9:2527–2539). Proposed early-warning methods "hardly ever characterize their expected error rates" (abstract). They give a model-based (likelihood) approach that quantifies the trade-off between false alarms and missed warnings with receiver operating characteristic (ROC) curves. They find these error rates "can be quite severe for common indicators even under favourable assumptions", and that a model-based indicator can do better.

Selection bias (Boettiger & Hastings 2012, *Proc. R. Soc. B* 279:4734–4739, "the prosecutor's fall
```

**A — mathematical form:**
```
Detection as classification (Boettiger & Hastings 2012):
  for a decision threshold on an indicator statistic, false-positive rate vs true-positive rate → ROC curve
  error rates must be estimated against null (no-transition) simulations, not only on systems that tipped

Bayes form of the selection bias (Boettiger & Hastings 2012b):
  P(signal | no approach to a bifurcation) small does not imply P(no approach | signal) small
```

**B — what it claims:**
```
In many variables, critical slowing down concentrates fluctuations onto the one slow direction: the eigenvector of the Jacobian whose eigenvalue goes to zero. Several groups turned this into indicators.

Degenerate fingerprinting (Held & Kleinen 2004, *GRL* 31; abstract via an index only). Estimate the system's smallest decay rate and follow its trend, as the diagnostic most directly linked to distance from a bifurcation; demonstrated on the North Atlantic overturning circulation in the CLIMBER-2 model. Weinans et al. 2021 describe the method as the autocorrelation of the data projected on the first principal component.

Largest covariance eigenvalue (Brock & Carpenter 2006, *Ecol. Soc.* 11(
```

**B — mathematical form:**
```
Covariance eigenvalues σ₁ ≥ σ₂ ≥ … ≥ σ_N of the windowed multivariate series (Chen et al. 2019):
  indicator 1:  σ₁
  indicator 2:  σ₁ / √(σ₁² + … + σ_N²)
  near a codimension-one bifurcation the dominant Jacobian eigenvalue → 0 and σ₁ comes to dominate

Related concentration measures (for comparison, not from these papers):
  explained-variance share  Σ_{i≤k} σ_i / Σ_i σ_i   (the absorption ratio's form)
  participation ratio       PR = (Σ_i σ_i)² / Σ_i σ_i²   (PR → 1 as one mode dominates)

DNB conditions (Chen et al. 2012): within-group |PCC| ↑,  group-to-rest |PCC| ↓,  within-group SD ↑
```

## Pair 69

**A:** Gibbs–Helmholtz Equation

**B:** van der Waals Equation

**A — what it claims:**
```
Relates the temperature dependence of Gibbs free energy to enthalpy: (∂(G/T)/∂T)_P = −H/T². Equivalently, ΔG = ΔH − TΔS sets the criterion for spontaneous processes (ΔG < 0). Free energy is the thermodynamic potential that determines chemical equilibrium and spontaneity at constant T and P.
```

**A — mathematical form:**
```
(∂(ΔG/T)/∂T)_P = −ΔH/T²  |  ΔG = ΔH − TΔS
```

**B — what it claims:**
```
Real gases deviate from ideal behaviour because molecules have finite volume and exert attractive forces on each other. Van der Waals (1873) corrected the Ideal Gas Law by subtracting the excluded volume (b per mole) and adding a pressure correction for intermolecular attraction (a/V²). The equation predicts gas-liquid phase transitions and the critical point (Tc, Pc, Vc) — phenomena entirely absent from the Ideal Gas Law. At low density (a→0, b→0), it reduces exactly to PV=nRT.
```

**B — mathematical form:**
```
(P + n²a/V²)(V − nb) = nRT

Per-mole form:  (P + a/Vm²)(Vm − b) = RT

Critical point:  Tc = 8a/27Rb,   Pc = a/27b²,   Vc = 3nb
Reduced variables:  Pr = P/Pc,  Tr = T/Tc,  Vr = V/Vc
Law of Corresponding States:  (Pr + 3/Vr²)(3Vr − 1) = 8Tr
```

## Pair 70

**A:** Little's Law

**B:** Wilson's Renormalisation Group

**A — what it claims:**
```
In any stable system where items arrive and depart, the long-run average number of items L in the system equals the long-run average arrival rate λ times the long-run average time W each item spends in the system: L = λW (Little, 1961). This holds regardless of arrival distribution, service distribution, number of servers, queue discipline (FIFO, LIFO, random), or any other system detail — it is a universal flow conservation law.
```

**A — mathematical form:**
```
L = λ · W

where:
  L = average number of items in system (queue + service)
  λ = average arrival rate (items per unit time)
  W = average time in system (waiting + service)

Applied to queue only: L_q = λ · W_q
Applied to service only: L_s = λ · W_s
Stability condition: λ < μ  (arrival rate < service rate)
```

**B — what it claims:**
```
Wilson's renormalisation group (RG) provides a systematic framework for understanding how physical theories change as one varies the scale of observation — coarse-graining from microscopic to macroscopic descriptions (Wilson, Rev. Mod. Phys. 47, 773, 1975; Nobel Prize 1982). The key insight is that physics at different scales is described by different effective theories, connected by RG transformations that integrate out high-energy (short-distance) degrees of freedom. The RG flow is a trajectory in the space of all possible theories, and fixed points of this flow correspond to scale-invariant theories (conformal field theories at criticality). Wilson's RG explains universality: why systems 
```

**B — mathematical form:**
```
RG transformation: Z' = ∫ Dφ_> exp(-S[φ_<, φ_>])
  (integrate out modes φ_> above cutoff Λ/b)

Effective action: S_eff[φ_<; Λ/b] from S[φ; Λ]

Coupling flow: g_i(μ) = g_i(μ₀) + β_i(g) ln(μ/μ₀) + ...

Fixed points: β_i(g*) = 0  (scale-invariant theories)

Critical exponents: eigenvalues of ∂β_i/∂g_j at g*
```

## Pair 71

**A:** EWS2: Experimental Tests of Early-Warning Signals (Carpenter et al. 2011; Dai et al. 2012)

**B:** EWS7: Covariance-Eigenvalue and Dominant-Mode Early-Warning Indicators (Held & Kleinen 2004; Brock & Carpenter 2006; Chen et al. 2012, 2019)

**A — what it claims:**
```
Two independent experiments observed the signals of critical slowing down (EWS1) before a transition that the experimenters induced.

Whole lake (Carpenter et al. 2011, *Science* 332:1079–1082). Top predators (largemouth bass) were added to a lake dominated by planktivorous fish over three summers (2008–2010); a nearby lake dominated by adult bass was left unmanipulated as a reference. In the abstract's words, warning signals were evident in the manipulated lake "more than a year before the food web transition was complete". The indicators were high variance and coefficient of variation, return rates near zero, lag-1 autocorrelations near one, high skewness, and a shift of spectral power to 
```

**A — mathematical form:**
```
No new mathematics. Both test the EWS1 predictions:
  as the control parameter approaches the threshold,  return rate → 0,  lag-1 autocorrelation → 1,
  variance ↑  (Carpenter et al. compare against a simultaneously monitored reference lake)

> **NOTE 2026-12-14 (`gsw-verification-pass-2026-12-14`).** Dai et al. measured autocorrelation time and return time *increasing* (and the coefficient of variation and SD rising). 'Return rate → 0, lag-1 AC → 1' is the theory's limit, not what the experiment reports. *The text above is unchanged.* (Report: `docs/prior_art_reviews/WIKI_VERIFICATION_PASS_2026_12_14.md`.)
```

**B — what it claims:**
```
In many variables, critical slowing down concentrates fluctuations onto the one slow direction: the eigenvector of the Jacobian whose eigenvalue goes to zero. Several groups turned this into indicators.

Degenerate fingerprinting (Held & Kleinen 2004, *GRL* 31; abstract via an index only). Estimate the system's smallest decay rate and follow its trend, as the diagnostic most directly linked to distance from a bifurcation; demonstrated on the North Atlantic overturning circulation in the CLIMBER-2 model. Weinans et al. 2021 describe the method as the autocorrelation of the data projected on the first principal component.

Largest covariance eigenvalue (Brock & Carpenter 2006, *Ecol. Soc.* 11(
```

**B — mathematical form:**
```
Covariance eigenvalues σ₁ ≥ σ₂ ≥ … ≥ σ_N of the windowed multivariate series (Chen et al. 2019):
  indicator 1:  σ₁
  indicator 2:  σ₁ / √(σ₁² + … + σ_N²)
  near a codimension-one bifurcation the dominant Jacobian eigenvalue → 0 and σ₁ comes to dominate

Related concentration measures (for comparison, not from these papers):
  explained-variance share  Σ_{i≤k} σ_i / Σ_i σ_i   (the absorption ratio's form)
  participation ratio       PR = (Σ_i σ_i)² / Σ_i σ_i²   (PR → 1 as one mode dominates)

DNB conditions (Chen et al. 2012): within-group |PCC| ↑,  group-to-rest |PCC| ↓,  within-group SD ↑
```

## Pair 72

**A:** Kepler's Third Law — Orbital Period Scaling

**B:** Natural Deduction (Fitch System)

**A — what it claims:**
```
The square of a planet's orbital period is proportional to the cube of its semi-major axis: T² ∝ a³. The exponent 3/2 is a power law whose base comes directly from the r⁻² force law in D=3 space. It is structurally analogous to metabolic scaling (C1): both are power laws whose exponents encode the effective dimensionality of the underlying potential or network.
```

**A — mathematical form:**
```
T² = (4π²/G(m+M)) · a³
```

**B — what it claims:**
```
Natural deduction is a proof system where reasoning proceeds through structured step-by-step sequences, each justified by an inference rule, with vertical scope lines tracking active assumptions. The Fitch-style presentation uses indentation and horizontal bars to mark subproof boundaries. No axioms are required: every proof begins from assumptions that can be discharged. Each logical connective has introduction and elimination rules, making the system modular.
```

**B — mathematical form:**
```
A proof is a numbered sequence of lines. Each line contains: (i) a formula, (ii) a justification citing a rule name and line numbers, (iii) a scope depth determined by active indentation. Subproofs begin with an assumption line under a new scope bar. Core rules: ∧I, ∧E, ∨I, ∨E, →I (CP), →E (MP), ¬I (RAA), ¬E, ↔I, ↔E, Reit.
```

## Pair 73

**A:** Euler–Lagrange Equations

**B:** Birch's Law

**A — what it claims:**
```
The equations of motion derived from the action principle for a system with generalized coordinates q_i. They state: d/dt(∂L/∂q̇_i) = ∂L/∂q_i. Every classical field theory — mechanics, electrodynamics, general relativity — is summarized by specifying a Lagrangian and applying these equations.
```

**A — mathematical form:**
```
d/dt(∂L/∂q̇ᵢ) = ∂L/∂qᵢ  for each generalized coordinate qᵢ
```

**B — what it claims:**
```
Compressional seismic velocity in rocks is linearly related to mean atomic weight at constant density: V_P ≈ a + b·M̄. An empirical law that allows seismic measurements to constrain the chemical composition of the Earth's interior inaccessible to direct sampling.
```

**B — mathematical form:**
```
V_P = a + b·M̄  (a, b empirical constants; M̄ = mean atomic weight)
```

## Pair 74

**A:** Biot–Savart Law

**B:** Modus Ponens and Core Inference Rules

**A — what it claims:**
```
The magnetic field at a point due to a current element Idl is dB = (μ₀/4π) · I(dl × r̂)/r². It is the magnetostatic analog of Coulomb's law — the magnetic field produced by a steady current distribution. The cross-product structure is specific to D=3 geometry.
```

**A — mathematical form:**
```
dB = (μ₀/4π) · I(dl × r̂) / r²
```

**B — what it claims:**
```
Modus ponens is the fundamental inference rule: from A and A→B, derive B. It is the elimination rule for the conditional. Beyond modus ponens, the core rule set includes conjunction introduction/elimination, disjunction introduction/elimination, biconditional introduction/elimination, and reiteration. Each rule is locally truth-preserving: applying any rule to true premises always yields a true conclusion.
```

**B — mathematical form:**
```
→E (MP): A, A→B / B. ∧I: A, B / A∧B. ∧E: A∧B / A; A∧B / B. ∨I: A / A∨B. ∨E: A∨B, [A]⊢C, [B]⊢C / C. ↔I: [A]⊢B, [B]⊢A / A↔B. ↔E: A↔B, A / B. Reit: A / A (copies accessible formula into current scope).
```

## Pair 75

**A:** EWS3: Tipping-Point Types and Transitions Without Warning (Ashwin et al. 2012; Hastings & Wysham 2010; Ditlevsen & Johnsen 2010)

**B:** EWS4: False Alarms and Limits of Early-Warning Detection (Boettiger & Hastings 2012; Jäger & Füllsack 2019; Kéfi et al. 2013)

**A — what it claims:**
```
Not every abrupt transition is the slow approach to a bifurcation that critical slowing down (EWS1) assumes.

Ashwin, Wieczorek, Vitolo & Cox (2012, *Phil. Trans. R. Soc. A* 370:1166–1184) separate three mechanisms. B-tipping is associated with a bifurcation of the quasi-static system. N-tipping is induced by noise. R-tipping (rate-dependent) happens when a parameter changes fast enough that the system fails to track a moving attractor; it "need not be associated with either bifurcations or noise" (abstract). They show all three in a simple global energy-balance climate model.

Hastings & Wysham (2010, *Ecol. Lett.* 13:464–472; abstract only) argue that nonlinearity combined with environment
```

**A — mathematical form:**
```
Langevin picture used by Ditlevsen & Johnsen (author draft):
  ẋ = −∂ₓU_μ(x) + σ η,   test potential U_μ(x) = x⁴/4 − x²/2 − μx,  fold at μ₀ = −2√3/9
  B-tipping: μ(t) drifts to μ₀ — variance and autocorrelation rise before the jump
  N-tipping: μ fixed, a large fluctuation crosses the barrier — no rise

R-tipping (Ashwin et al. 2012, as stated in the abstract): a sufficiently rapid change of an input or parameter makes the system move away from a branch of attractors that, at each frozen parameter value, is still stable.
```

**B — what it claims:**
```
A rising indicator is not evidence of an approaching tipping point unless its error rates are known.

Error rates (Boettiger & Hastings 2012, *J. R. Soc. Interface* 9:2527–2539). Proposed early-warning methods "hardly ever characterize their expected error rates" (abstract). They give a model-based (likelihood) approach that quantifies the trade-off between false alarms and missed warnings with receiver operating characteristic (ROC) curves. They find these error rates "can be quite severe for common indicators even under favourable assumptions", and that a model-based indicator can do better.

Selection bias (Boettiger & Hastings 2012, *Proc. R. Soc. B* 279:4734–4739, "the prosecutor's fall
```

**B — mathematical form:**
```
Detection as classification (Boettiger & Hastings 2012):
  for a decision threshold on an indicator statistic, false-positive rate vs true-positive rate → ROC curve
  error rates must be estimated against null (no-transition) simulations, not only on systems that tipped

Bayes form of the selection bias (Boettiger & Hastings 2012b):
  P(signal | no approach to a bifurcation) small does not imply P(no approach | signal) small
```

## Pair 76

**A:** Michaelis–Menten Enzyme Kinetics

**B:** Kullback-Leibler Divergence

**A — what it claims:**
```
The rate of an enzyme-catalysed reaction increases hyperbolically with substrate concentration [S]. At low [S], rate is approximately linear (first-order); at high [S], rate saturates at Vmax (zero-order). The Michaelis constant Km is the substrate concentration at half-maximal rate and approximates the enzyme–substrate dissociation constant. This is the quantitative foundation of enzyme kinetics (Michaelis & Menten, 1913).
```

**A — mathematical form:**
```
v = (Vmax · [S]) / (Km + [S])
Vmax = kcat · [E]total
Km ≈ (k₋₁ + kcat) / k₁  (Briggs-Haldane)
```

**B — what it claims:**
```
The Kullback-Leibler divergence D_KL(P||Q) = Σ p_i log(p_i/q_i) measures the information lost when distribution Q is used to approximate distribution P (Kullback & Leibler, 1951). It is not a distance (it is asymmetric and does not satisfy the triangle inequality), but it is the fundamental measure of statistical distinguishability between probability distributions. KL divergence applies to classical probability distributions; its quantum generalisation — the quantum relative entropy S(ρ||σ) = Tr(ρ log ρ − ρ log σ) — extends this to density matrices and quantum states, preserving the non-negativity and monotonicity properties in the non-commutative setting. KL divergence connects information
```

**B — mathematical form:**
```
D_KL(P||Q) = Σ_i p_i log(p_i / q_i) = E_P[log(P/Q)]

Continuous: D_KL(p||q) = ∫ p(x) log[p(x)/q(x)] dx

Properties:
  D_KL(P||Q) ≥ 0  (Gibbs' inequality)
  D_KL(P||Q) = 0  iff P = Q
  D_KL(P||Q) ≠ D_KL(Q||P)  in general (asymmetric)

Hessian: ∂²D_KL(p_θ||p_{θ₀}) / ∂θ^i∂θ^j |_{θ=θ₀} = g_ij(θ₀)  (Fisher metric)
```

## Pair 77

**A:** BIO27: The Marginal Value Theorem — When to Stop Exploiting a Diminishing Resource (Charnov 1976)

**B:** Hammond–Leffler Postulate

**A — what it claims:**
```
Charnov's (1976) marginal value theorem says: 'The predator should leave the patch it is presently in when the marginal capture rate in the patch drops to the average capture rate for the habitat' (quoted via the Wikipedia article). Gains within a patch show diminishing returns, because the resource is depleted, and moving between patches costs time. The rate-maximising rule is to leave when the *instantaneous* gain rate falls to the best *long-run average* rate achievable, which includes travel. The comparison is with an opportunity cost (what else the time could earn), not with zero net gain.

Predictions:
- stay longer when patches are farther apart, or when the habitat as a whole is poor
```

**A — mathematical form:**
```
Patch gain function g(t), increasing and concave (diminishing returns); mean travel time τ between patches.
  long-run rate  R(t) = g(t) / (t + τ)
  optimal residence time t*:  g′(t*) = R* = g(t*) / (t* + τ)
Geometrically: t* is where the line from (−τ, 0) is tangent to g(t).
```

**B — what it claims:**
```
The transition state of a reaction resembles the species (reactant or product) that is closest to it in free energy. For exothermic reactions, the transition state is reactant-like; for endothermic, product-like. An empirical rule relating reaction mechanism to thermodynamics — the geometry of the energy landscape.
```

**B — mathematical form:**
```
δ‡ ≈ 0 for exothermic (early TS) | δ‡ ≈ 1 for endothermic (late TS)
```

## Pair 78

**A:** Lenz's Law

**B:** Mutual Information and Data Processing Inequality

**A — what it claims:**
```
The direction of an induced current is always such that it opposes the change causing it. This is a specific application of EM3 (Faraday's law) that encodes a stability constraint: electromagnetic systems resist change in their flux state. It is the electromagnetic analog of Le Chatelier's principle in chemistry.
```

**A — mathematical form:**
```
Induced EMF = −dΦ/dt  (sign = opposition)
```

**B — what it claims:**
```
Mutual information I(X;Y) measures the reduction in uncertainty about X given knowledge of Y (Shannon, 1948). The Data Processing Inequality (DPI) states: if X → Y → Z forms a Markov chain, then I(X;Z) ≤ I(X;Y). Processing data can never increase the information it contains about the source. This is the information-theoretic no-free-lunch theorem: you cannot extract more information about X from Z than was in Y about X. The DPI is also the information-theoretic foundation of the Zamolodchikov c-theorem in quantum field theory: renormalisation group coarse-graining — integrating out UV degrees of freedom at each RG step — is a Markov data-processing step. The c-function that counts effective 
```

**B — mathematical form:**
```
I(X;Y) = H(X) − H(X|Y) = H(Y) − H(Y|X) = H(X) + H(Y) − H(X,Y)
I(X;Y) = D_KL(P(X,Y) || P(X)P(Y)) ≥ 0
DPI: X → Y → Z ⟹ I(X;Z) ≤ I(X;Y) ≤ H(X)
Sufficiency: I(X;Z) = I(X;Y) iff Z is a sufficient statistic for X given Y
```

## Pair 79

**A:** Faraday's Laws of Electrolysis

**B:** Faraday's Law of Induction

**A — what it claims:**
```
(1) The mass of a substance deposited or dissolved at an electrode is directly proportional to the total electric charge passed. (2) For the same total charge, the masses of different substances deposited are proportional to their equivalent masses (molar mass M divided by valence z). These laws (Faraday, 1833–1834) established the quantised nature of charge and the relationship between electricity and chemistry before the electron was discovered.
```

**A — mathematical form:**
```
m = (Q · M) / (z · F)  where Q = ∫I dt, F = 96485 C/mol
First law: m ∝ Q  (at fixed M and z)
Second law: m₁/m₂ = (M₁/z₁) / (M₂/z₂)  (at fixed Q)
```

**B — what it claims:**
```
A changing magnetic field induces a curling electric field: ∇×E = −∂B/∂t. The induced EMF in a loop equals the negative rate of change of magnetic flux through the loop (Faraday's law of induction). Lenz's law (EM8) specifies that the induced current opposes the change — an electromagnetic Le Chatelier principle.
```

**B — mathematical form:**
```
∇×E = −∂B/∂t  |  EMF = −dΦ_B/dt
```

## Pair 80

**A:** Boyle's Law

**B:** Raoult's Law

**A — what it claims:**
```
At constant temperature, the pressure of an ideal gas is inversely proportional to its volume: PV = const. Discovered empirically and now a special case of GL1 (ideal gas law).
```

**A — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

**B — what it claims:**
```
The vapor pressure of an ideal solution component is proportional to its mole fraction: P_A = x_A P°_A. Deviations from Raoult's law signal non-ideal behavior (intermolecular interactions). An additive mixing rule — the simplest thermodynamic model of solution behavior.
```

**B — mathematical form:**
```
P_A = x_A · P°_A  (x_A = mole fraction of A, P°_A = pure vapor pressure)
```
