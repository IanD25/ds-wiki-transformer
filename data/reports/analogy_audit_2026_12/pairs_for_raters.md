# Pairs to rate (115)

Each pair: two entries, the wiki's link description, and each entry's Mathematical Form text.

## Pair 1

**A:** B1: Radioactive Decay (Gamow Tunneling)

**B:** B2: Arrhenius Equation

**Link description:** Thermal barrier crossing (Arrhenius) vs quantum barrier penetration (Gamow)

**A — mathematical form:**
```
$$\lambda = f \cdot \exp\left(-\frac{2}{\hbar}\int_{r_1}^{r_2}\sqrt{2m(V(r)-E)}\,dr\right)$$

The decay constant $\lambda$ is the product of an attempt frequency $f$ (the rate the particle hits the barrier) and the WKB tunneling probability through the Coulomb barrier from $r_1$ to $r_2$.
```

**B — mathematical form:**
```
$$k = A \cdot \exp\left(-\frac{E_a}{k_B T}\right)$$

where $k$ is the reaction rate constant, $A$ is the pre-exponential (attempt frequency), $E_a$ is the activation energy, $k_B$ is Boltzmann's constant, and $T$ is absolute temperature.
```

## Pair 2

**A:** F1: Ashby's Law of Requisite Variety

**B:** F2: Liebig's Law of the Minimum

**Link description:** Ashby limits by information; Liebig limits by resource

**A — mathematical form:**
```
$$V_{\text{controller}} \geq V_{\text{system}} - V_{\text{channel}}$$

where $V$ denotes variety (the logarithm of the number of distinguishable states), measured in bits. The controller must match or exceed the system's variety, minus whatever the communication channel can absorb.

> **CORRECTION 2026-10-18 (`gsw-qr004-corrections-2026-10-18`).** Ashby's own form (An Introduction to Cybernetics, 1956, S.11/8): with varieties measured logarithmically, V_outcomes ≥ V_disturbances − V_regulator, or H(E) ≥ H(D) − H(R). The formula above is this rearranged, with the outcome variety mislabelled 'channel'. *The text above is unchanged.*
```

**B — mathematical form:**
```
$$Y = \min\left(\frac{R_1}{k_1},\; \frac{R_2}{k_2},\; \ldots,\; \frac{R_n}{k_n}\right)$$

where $Y$ is system output, $R_i$ is the available quantity of resource $i$, and $k_i$ is the requirement per unit output. The minimum operator selects the most limiting resource.
```

## Pair 3

**A:** F2: Liebig's Law of the Minimum

**B:** Fundamental Thermodynamic Relation

**Link description:** Liebig's Law of the Minimum is structurally analogous to the Fundamental Thermodynamic Relation's binding term: the minimum operator selects the binding chemical potential (scarcest resource), just as μ_i dN_i selects the binding component in multi-component thermodynamics.

**A — mathematical form:**
```
$$Y = \min\left(\frac{R_1}{k_1},\; \frac{R_2}{k_2},\; \ldots,\; \frac{R_n}{k_n}\right)$$

where $Y$ is system output, $R_i$ is the available quantity of resource $i$, and $k_i$ is the requirement per unit output. The minimum operator selects the most limiting resource.
```

**B — mathematical form:**
```
dU = TdS − PdV + Σ μᵢ dNᵢ
```

## Pair 4

**A:** A2: Richardson Effect (Fractal Measurement)

**B:** Walther's Law of Facies

**Link description:** Richardson's fractal coastline effect is analogous to Walther's Law in geology: both reveal how apparent structure depends on the scale of observation — the 'length' of a coastline and the 'facies' seen in a stratigraphic section both depend on measurement resolution.

**A — mathematical form:**
```
$$L(\varepsilon) = C \cdot \varepsilon^{1-D_f}$$

where $L(\varepsilon)$ is the measured length at ruler size $\varepsilon$, $C$ is a constant, and $D_f$ is the fractal (Hausdorff) dimension. Equivalently: $D_f = 1 - d(\log L)/d(\log \varepsilon)$.
```

**B — mathematical form:**
```
Lateral facies sequence ↔ vertical facies sequence  (under conformable deposition)
```

## Pair 5

**A:** Lotka–Volterra Predator–Prey Equations

**B:** D2: Feigenbaum Universality

**Link description:** Both describe the onset of complex oscillatory and chaotic dynamics from simple deterministic rules; Lotka-Volterra with logistic prey can exhibit period-doubling cascades.

**A — mathematical form:**
```
dx/dt = αx − βxy  (prey: α = growth rate, β = predation rate)
dy/dt = δxy − γy  (predator: δ = conversion efficiency, γ = death rate)
Equilibrium: x* = γ/δ, y* = α/β
Conserved quantity: V = δx − γ ln x + βy − α ln y = constant
```

**B — mathematical form:**
```
$$\frac{a_n - a_{n-1}}{a_{n+1} - a_n} \to \delta \approx 4.669201...$$

$$\frac{d_n}{d_{n+1}} \to \alpha \approx 2.502907...$$

where $a_n$ is the parameter value at the $n$-th period-doubling bifurcation, $\delta$ is the ratio of successive bifurcation intervals, and $\alpha$ is the scaling factor for the distance between closest approaches in phase space.
```

## Pair 6

**A:** Homeostasis Principle

**B:** Le Chatelier's Principle

**Link description:** Le Chatelier describes equilibrium systems opposing perturbations; homeostasis is the non-equilibrium biological analog: active negative feedback rather than passive equilibrium restoration.

**A — mathematical form:**
```
Generic feedback controller: dX/dt = −k(X − X_set) + d(t)
Steady state: X_ss = X_set + d/k  (error proportional to disturbance d and inversely to gain k)
Energy cost of homeostasis ∝ k · σ²(d)  (maintaining tighter control of larger disturbances costs more)
```

**B — mathematical form:**
```
dG = 0 at equilibrium; perturbation → sign(dG) < 0 restoring shift
ΔG = ΔG° + RT ln Q  (Q = reaction quotient; K = equilibrium constant)
At equilibrium (ΔG = 0):  ΔG° = −RT ln K
Direction of shift: Q < K ⇒ reaction proceeds forward; Q > K ⇒ reaction proceeds in reverse
van 't Hoff equation:  d(ln K)/dT = ΔH° / RT²
  (endothermic reaction, ΔH° > 0: K increases with T, equilibrium shifts toward products)
  (exothermic reaction,  ΔH° < 0: K decreases with T, equilibrium shifts toward reactants)
```

## Pair 7

**A:** Molecular Clock Hypothesis

**B:** B1: Radioactive Decay (Gamow Tunneling)

**Link description:** Both describe time-dependent accumulation processes at constant rates used for dating: molecular clocks date evolutionary divergence, radiometric clocks date geological events.

**A — mathematical form:**
```
d = 2k · t  (d = sequence divergence, k = substitution rate per site per year, t = divergence time)
k ≈ μ_n  (neutral mutation rate, from Neutral Theory)
Rate variation: σ²(k) / k² ≈ 1/(2N_e · μ_n)  (overdispersion relative to strict Poisson clock)
```

**B — mathematical form:**
```
$$\lambda = f \cdot \exp\left(-\frac{2}{\hbar}\int_{r_1}^{r_2}\sqrt{2m(V(r)-E)}\,dr\right)$$

The decay constant $\lambda$ is the product of an attempt frequency $f$ (the rate the particle hits the barrier) and the WKB tunneling probability through the Coulomb barrier from $r_1$ to $r_2$.
```

## Pair 8

**A:** Nernst Equation

**B:** B5: Landauer's Principle

**Link description:** Both describe the thermodynamic cost of information operations in electrochemical systems: the Nernst equation governs biological membrane potentials that encode and transmit electrochemical signals.

**A — mathematical form:**
```
E = E° − (RT/nF) ln Q
At equilibrium: E = 0, Q = K → ΔG° = −RT ln K = −nFE°
At 298 K: E = E° − (0.0592/n) log₁₀ Q  (in volts)
```

**B — mathematical form:**
```
$$E_{\min} = k_B T \ln 2$$

per bit erased. The entropy floor for irreversible computation is $\Delta S \geq k_B \ln 2$ per bit.
```

## Pair 9

**A:** Faraday's Laws of Electrolysis

**B:** Central Dogma of Molecular Biology

**Link description:** Both are discrete-unit transfer laws: Faraday's laws count electrons; the Central Dogma counts codons. Both reveal that nature operates in quantised packets.

**A — mathematical form:**
```
m = (Q · M) / (z · F)  where Q = ∫I dt, F = 96485 C/mol
First law: m ∝ Q  (at fixed M and z)
Second law: m₁/m₂ = (M₁/z₁) / (M₂/z₂)  (at fixed Q)
```

**B — mathematical form:**
```
Information flow: DNA →[transcription]→ mRNA →[translation]→ Protein
Codon table: 4³ = 64 codons → 20 amino acids + 3 stop codons (degenerate code)
Replication fidelity: error rate ~10⁻⁹ per base per replication (with proofreading)

> **CORRECTION 2026-10-18 (`gsw-qr004-corrections-2026-10-18`).** ~10⁻⁹ hides three stages: base selection by the polymerase (~10⁻⁴–10⁻⁵ per base), exonuclease proofreading (~10⁻² of those errors survive) and mismatch repair. The measured whole-genome rate for E. coli is 2.2 × 10⁻¹⁰ mutations per nucleotide per generation in wild type, and ~3.3 × 10⁻⁸ without mismatch repair (mutL deletion) (Lee, Popodi, Tang & Foster 2012, PNAS 109:E2774, Table 1). That is a rate per generation after all repair, not the polymerase's own error rate. Stage figures: Bębenek & Ziuzia-Graczyk 2018, Curr. Genet. 64:985. *The text above is unchanged.*
```

## Pair 10

**A:** Henderson–Hasselbalch Equation

**B:** Nernst Equation

**Link description:** Both equations describe thermodynamic equilibria as logarithms of concentration ratios: Nernst for electrochemical cells, Henderson-Hasselbalch for acid-base equilibria.

**A — mathematical form:**
```
pH = pKa + log([A⁻]/[HA])
Derivation: Ka = [H⁺][A⁻]/[HA] → pH = pKa + log([A⁻]/[HA])
Buffer capacity: β = 2.303 · C · Ka[H⁺] / (Ka + [H⁺])²  (maximum at pH = pKa)
```

**B — mathematical form:**
```
E = E° − (RT/nF) ln Q
At equilibrium: E = 0, Q = K → ΔG° = −RT ln K = −nFE°
At 298 K: E = E° − (0.0592/n) log₁₀ Q  (in volts)
```

## Pair 11

**A:** Gödel's Incompleteness Theorems

**B:** Kolmogorov Complexity

**Link description:** Chaitin's incompleteness — no system of complexity K can prove K(x) > K — is the algorithmic information reformulation of Gödel, connecting incompleteness directly to information content.

**A — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

**B — mathematical form:**
```
K(x) = min{|p| : U(p) = x}  (shortest program p on universal TM U outputting x)
Incompressibility: P(K(x) ≥ n − c) ≥ 1 − 2^{-c}  (most strings are incompressible)
Kolmogorov–Chaitin: ∀c, {x : K(x) < |x| − c} is a small set
Relation to Shannon: E[K(X)] ≈ H(X)  for typical ensembles (up to O(log n))
Uncomputable: K is not a total computable function
```

## Pair 12

**A:** Gödel's Incompleteness Theorems

**B:** Heisenberg Uncertainty Principle

**Link description:** Both are irreducible limits arising from self-referential structure: Heisenberg's uncertainty arises from the measurement disturbing the system; Gödel's undecidability arises from the system encoding statements about itself.

**A — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

**B — mathematical form:**
```
ΔxΔp ≥ ℏ/2  |  ΔEΔt ≥ ℏ/2
```

## Pair 13

**A:** Shannon Entropy

**B:** Second Law of Thermodynamics

**Link description:** Boltzmann's thermodynamic entropy S = k·ln W is the special case of Shannon entropy for uniform distributions; Shannon generalised thermodynamic entropy to arbitrary probability distributions.

**A — mathematical form:**
```
H(X) = −Σ_i p_i log₂ p_i  (bits; nats if natural log)
Maximum: H = log₂ n  for uniform distribution (n outcomes)
Joint entropy: H(X,Y) = H(X) + H(Y|X) = H(Y) + H(X|Y)
KL divergence: D_KL(P||Q) = Σ p_i log(p_i/q_i) ≥ 0  (relative entropy, not symmetric)
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 14

**A:** Shannon Source Coding Theorem

**B:** Second Law of Thermodynamics

**Link description:** Both are one-way bounds: the second law says entropy cannot decrease spontaneously; the source coding theorem says compressed message length cannot fall below entropy. Both are irreversibility limits.

**A — mathematical form:**
```
For i.i.d. source with entropy H(X):
  Lossless compression rate R ≥ H(X)  (bits per symbol)
  Achievable: ∃ code with average length L → H(X)  (Huffman code achieves H ≤ L < H+1)
  Typical set: P(|−(1/n)log p(x^n) − H| < ε) → 1  (asymptotic equipartition property)
  Kolmogorov: K(x^n) ≈ n·H(X)  for typical sequences
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 15

**A:** Shannon Noisy-Channel Coding Theorem

**B:** Heisenberg Uncertainty Principle

**Link description:** Both are fundamental bounds on information extraction: Heisenberg limits simultaneous knowledge of conjugate observables; Shannon limits reliable information transmission over noisy channels.

**A — mathematical form:**
```
C = max_{p(x)} I(X;Y)  bits per channel use
Gaussian channel: C = (1/2) log₂(1 + SNR)  (Shannon-Hartley theorem, SNR = signal-to-noise ratio)
Binary symmetric channel: C = 1 − H_b(p)  (H_b = binary entropy, p = crossover probability)
Capacity-cost: R < C ⟺ reliable communication possible
```

**B — mathematical form:**
```
ΔxΔp ≥ ℏ/2  |  ΔEΔt ≥ ℏ/2
```

## Pair 16

**A:** Mutual Information and Data Processing Inequality

**B:** Second Law of Thermodynamics

**Link description:** Both are irreversibility laws: the Second Law says thermodynamic entropy never decreases; the DPI says mutual information with the source never increases through Markov processing — they are the thermodynamic and informational faces of irreversibility.

**A — mathematical form:**
```
I(X;Y) = H(X) − H(X|Y) = H(Y) − H(Y|X) = H(X) + H(Y) − H(X,Y)
I(X;Y) = D_KL(P(X,Y) || P(X)P(Y)) ≥ 0
DPI: X → Y → Z ⟹ I(X;Z) ≤ I(X;Y) ≤ H(X)
Sufficiency: I(X;Z) = I(X;Y) iff Z is a sufficient statistic for X given Y
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 17

**A:** Kolmogorov Complexity

**B:** Shannon Entropy

**Link description:** K(x) is the individual-sequence analog of Shannon entropy: E[K(X)] ≈ H(X) for typical ensembles; K measures irreducible information for a single string, H for a whole distribution.

**A — mathematical form:**
```
K(x) = min{|p| : U(p) = x}  (shortest program p on universal TM U outputting x)
Incompressibility: P(K(x) ≥ n − c) ≥ 1 − 2^{-c}  (most strings are incompressible)
Kolmogorov–Chaitin: ∀c, {x : K(x) < |x| − c} is a small set
Relation to Shannon: E[K(X)] ≈ H(X)  for typical ensembles (up to O(log n))
Uncomputable: K is not a total computable function
```

**B — mathematical form:**
```
H(X) = −Σ_i p_i log₂ p_i  (bits; nats if natural log)
Maximum: H = log₂ n  for uniform distribution (n outcomes)
Joint entropy: H(X,Y) = H(X) + H(Y|X) = H(Y) + H(X|Y)
KL divergence: D_KL(P||Q) = Σ p_i log(p_i/q_i) ≥ 0  (relative entropy, not symmetric)
```

## Pair 18

**A:** Maximum Entropy Principle

**B:** Principle of Least Action

**Link description:** Both are variational extremal principles: least action selects the extremal path in configuration space; MaxEnt selects the extremal distribution in probability space. Both produce exponential-form solutions via Lagrange multipliers.

**A — mathematical form:**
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

**B — mathematical form:**
```
δS = δ∫L dt = 0  ⟹  Euler–Lagrange equations
```

## Pair 19

**A:** Church-Turing Thesis

**B:** Gödel's Incompleteness Theorems

**Link description:** Both use diagonalisation to establish absolute limits: Gödel limits what formal systems can prove; Church-Turing limits what algorithms can compute. The halting problem proof is structurally identical to Gödel's construction.

**A — mathematical form:**
```
f is effectively computable ⟺ f is Turing-computable

Equivalent models: λ-calculus, μ-recursive functions, RAM model, Post correspondence, cellular automata
All define the same class: the partial recursive functions
Physical Church-Turing thesis: any physical process can be simulated by a Turing machine (contested by quantum computing advocates)
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 20

**A:** Halting Problem — Turing Undecidability

**B:** Gödel's Incompleteness Theorems

**Link description:** The halting problem proof uses the same diagonalisation construction as Gödel's incompleteness: both create a self-referential statement that leads to contradiction, establishing an absolute logical/computational limit.

**A — mathematical form:**
```
HALT = {⟨M, w⟩ : Turing machine M halts on input w}
Theorem: HALT is not Turing-decidable
Proof: Diagonalisation — assume decider H exists, construct D(x): run H(x,x); if H says 'halt', loop; if H says 'loop', halt. Then H(D,D) is contradictory.
HALT is Turing-recognisable (semi-decidable) but not co-recognisable.
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 21

**A:** Rice's Theorem

**B:** Gödel's Incompleteness Theorems

**Link description:** Both establish that no formal system (Rice: no algorithm; Gödel: no axiomatic system) can decide all instances of a non-trivial class of truths — program behaviour for Rice, mathematical truth for Gödel.

**A — mathematical form:**
```
Let P be a non-empty proper subset of computable functions.
Then {M : φ_M ∈ P} is undecidable.

Examples of undecidable properties:
  Does M ever output 0?
  Does M halt on all inputs?
  Does M compute the constant-zero function?
  Does M halt in ≤ n steps for some n?
  Is M equivalent to program M'?
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 22

**A:** Cook-Levin Theorem — NP-Completeness

**B:** D2: Feigenbaum Universality

**Link description:** Feigenbaum universality identifies a universal constant across all period-doubling systems; NP-completeness identifies SAT as the universal hard problem — both are universality results where diverse instances reduce to a single canonical form.

**A — mathematical form:**
```
SAT = {φ : φ is a satisfiable Boolean formula}
SAT ∈ NP: ∃ poly-time verifier V(φ, assignment)
∀L ∈ NP: L ≤_p SAT  (polynomial-time many-one reduction)

Consequence: P ≠ NP ⟺ SAT ∉ P
NP-complete class: NPC = {L : L ∈ NP ∧ SAT ≤_p L}
```

**B — mathematical form:**
```
$$\frac{a_n - a_{n-1}}{a_{n+1} - a_n} \to \delta \approx 4.669201...$$

$$\frac{d_n}{d_{n+1}} \to \alpha \approx 2.502907...$$

where $a_n$ is the parameter value at the $n$-th period-doubling bifurcation, $\delta$ is the ratio of successive bifurcation intervals, and $\alpha$ is the scaling factor for the distance between closest approaches in phase space.
```

## Pair 23

**A:** Cook-Levin Theorem — NP-Completeness

**B:** Gödel's Incompleteness Theorems

**Link description:** If P ≠ NP, NP-completeness gives a polynomial-time analog of Gödel incompleteness: hard NP instances are problems whose solutions exist but cannot be found in polynomial time — 'true but efficiently unprovable'.

**A — mathematical form:**
```
SAT = {φ : φ is a satisfiable Boolean formula}
SAT ∈ NP: ∃ poly-time verifier V(φ, assignment)
∀L ∈ NP: L ≤_p SAT  (polynomial-time many-one reduction)

Consequence: P ≠ NP ⟺ SAT ∉ P
NP-complete class: NPC = {L : L ∈ NP ∧ SAT ≤_p L}
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 24

**A:** Nyquist-Shannon Sampling Theorem

**B:** Heisenberg Uncertainty Principle

**Link description:** Both express time-frequency duality as a hard bound: Nyquist requires Δt ≤ 1/(2B) for bandwidth B; Heisenberg requires Δt·Δν ≥ 1/2. They are the classical and quantum versions of the same Fourier uncertainty principle.

**A — mathematical form:**
```
If x(t) is band-limited: X(f) = 0 for |f| > B
Then: x(t) = Σ_n x(nT) · sinc((t − nT)/T),  T = 1/(2B)

Nyquist rate: f_s = 2B  (minimum sampling rate for perfect reconstruction)
Aliasing: f_s < 2B → components above f_s/2 appear as spurious lower-frequency aliases
Bandwidth-limited channel: capacity C = B log₂(1 + SNR)  (Shannon-Hartley, using Nyquist)
```

**B — mathematical form:**
```
ΔxΔp ≥ ℏ/2  |  ΔEΔt ≥ ℏ/2
```

## Pair 25

**A:** CAP Theorem

**B:** Heisenberg Uncertainty Principle

**Link description:** Both are irreducible trade-off constraints: Heisenberg between position and momentum; CAP between consistency and availability. Neither can be resolved by better engineering — they are structural impossibilities.

**A — mathematical form:**
```
CAP: ¬(C ∧ A ∧ P)  — at most two of three simultaneously

With partitions (unavoidable in practice):
  CP systems: consistent + partition-tolerant (sacrifice availability: return errors during partitions)
  AP systems: available + partition-tolerant (sacrifice consistency: may return stale data)
  CA systems: only possible without network partitions (unrealistic for distributed systems)

Formal: in an asynchronous network, ∄ algorithm guaranteeing all three.
```

**B — mathematical form:**
```
ΔxΔp ≥ ℏ/2  |  ΔEΔt ≥ ℏ/2
```

## Pair 26

**A:** Amdahl's Law

**B:** Carnot's Theorem

**Link description:** Both define hard efficiency ceilings: Carnot efficiency 1 − T_c/T_h bounds heat engine efficiency; Amdahl's ceiling 1/(1−f) bounds parallel speedup. Both cannot be exceeded regardless of engineering improvements.

**A — mathematical form:**
```
S(p) = 1 / ((1 − f) + f/p)

Asymptotic limit: S_max = 1 / (1 − f)  as p → ∞
Latency: T(p) = T_serial · ((1 − f) + f/p)

Gustafson's Law (weak scaling): S(p) = p − f(p − 1)  (larger problem for larger p)
Efficiency: E(p) = S(p)/p → 0 as p → ∞  (efficiency always drops with scale)
```

**B — mathematical form:**
```
η_max = 1 − T_cold / T_hot  (Carnot efficiency)
```

## Pair 27

**A:** Little's Law

**B:** Bernoulli's Principle

**Link description:** Both are flow conservation laws: Bernoulli relates pressure, velocity, and height for fluid flow; Little's Law relates average count, arrival rate, and sojourn time for item flow — both express conservation along flow lines.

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

**B — mathematical form:**
```
P + ½ρv² + ρgh = const  (along streamline)
```

## Pair 28

**A:** Little's Law

**B:** Fick's Laws of Diffusion

**Link description:** Fick's law J = −D∇c relates flux to concentration; Little's L = λW relates population to flow rate — both are continuity equations expressing conservation of transported quantities.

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

**B — mathematical form:**
```
J = −D∇c  (Fick's 1st)  |  ∂c/∂t = D∇²c  (Fick's 2nd / diffusion equation)
```

## Pair 29

**A:** No Free Lunch Theorem

**B:** Second Law of Thermodynamics

**Link description:** Both are no-free-something conservation laws: the Second Law forbids perpetual free energy extraction; the NFL theorem forbids perpetual free performance extraction — any gain in one domain requires an equal loss elsewhere.

**A — mathematical form:**
```
NFL: Σ_f P(d^m_y | f, m, a₁) = Σ_f P(d^m_y | f, m, a₂)  for all a₁, a₂

where d^m_y is the sequence of objective values encountered in m steps,
f is the objective function, a is the algorithm.

Implication: E_f[performance(a₁)] = E_f[performance(a₂)]
for any two algorithms a₁, a₂ when averaged over all f uniformly.

Machine learning version: no classifier is universally best across all data-generating distributions.
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 30

**A:** No Free Lunch Theorem

**B:** Principle of Least Action

**Link description:** Both are optimisation principles bounded by phase space: least action finds the optimal path given dynamics; NFL shows that without knowledge of the dynamics (function distribution), no strategy is optimal — the action can only be minimised relative to a known Lagrangian.

**A — mathematical form:**
```
NFL: Σ_f P(d^m_y | f, m, a₁) = Σ_f P(d^m_y | f, m, a₂)  for all a₁, a₂

where d^m_y is the sequence of objective values encountered in m steps,
f is the objective function, a is the algorithm.

Implication: E_f[performance(a₁)] = E_f[performance(a₂)]
for any two algorithms a₁, a₂ when averaged over all f uniformly.

Machine learning version: no classifier is universally best across all data-generating distributions.
```

**B — mathematical form:**
```
δS = δ∫L dt = 0  ⟹  Euler–Lagrange equations
```

## Pair 31

**A:** Comparison Sort Lower Bound — Ω(n log n)

**B:** B5: Landauer's Principle

**Link description:** [Corrected 2026-10-18, gsw-qr004-corrections-2026-10-18] Comparisons can be done reversibly, so they carry no Landauer cost one by one; the unavoidable cost is discarding the input order, kT ln(n!) ≈ kT n ln n, and zero if the permutation is kept. Previously: "Each comparison is an irreversible binary decision extracting 1 bit of information; Landauer's principle assigns minimum energy kT ln 2 to each irreversible bit operation — the Ω(n log n) bound gives the minimum thermodynamic cost of sorting."

**A — mathematical form:**
```
Decision tree model: any comparison sort corresponds to a binary decision tree
Tree height ≥ log₂(n!)  (must have ≥ n! leaves to distinguish all orderings)
Stirling: log₂(n!) = n log₂ n − n log₂ e + O(log n)
Therefore: any comparison sort is Ω(n log n)

Achieved by: Merge sort, Heap sort — both Θ(n log n) in worst/average case
Non-comparison sorts: Radix, Counting, Bucket — can beat Ω(n log n) using key structure
```

**B — mathematical form:**
```
$$E_{\min} = k_B T \ln 2$$

per bit erased. The entropy floor for irreversible computation is $\Delta S \geq k_B \ln 2$ per bit.
```

## Pair 32

**A:** FLP Impossibility Theorem

**B:** Gödel's Incompleteness Theorems

**Link description:** Both are proved by maintaining an 'undecidable state' — Gödel's Gödel sentence remains neither provable nor disprovable; FLP's bivalent configuration remains neither 0-valent nor 1-valent. Both show that completeness (decidability/termination) is incompatible with consistency (soundness/agreement).

**A — mathematical form:**
```
Model: asynchronous system, processes communicate by message passing,
at most f = 1 process may crash-fail.

Consensus requirements:
  Agreement: all non-faulty processes decide the same value
  Validity: if all processes propose v, then v is decided
  Termination: every non-faulty process eventually decides

FLP theorem: ∄ deterministic algorithm satisfying all three in this model.

Proof strategy: show any algorithm has a bivalent initial configuration
that can be extended to remain bivalent arbitrarily long.
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 33

**A:** Byzantine Fault Tolerance

**B:** Homeostasis Principle

**Link description:** Both maintain system integrity despite faulty components: homeostasis maintains physiological set-points despite cellular failures; Byzantine FT maintains consensus despite malicious node failures. Both require minimum redundancy (3f+1 nodes / N-fold homeostatic control) to sustain function.

**A — mathematical form:**
```
Byzantine consensus possible iff: n ≥ 3f + 1

Required: f < n/3  (fewer than one-third Byzantine nodes)
Communication rounds: ≥ f + 1
Message complexity: O(n²) per round (every node broadcasts to all)

Synchronous model (oral messages): n ≥ 3f + 1
Authenticated messages (signed): n ≥ 2f + 1  (digital signatures break symmetry)
Single-bit consensus: achievable with n = 3f + 1 in O(f) rounds
```

**B — mathematical form:**
```
Generic feedback controller: dX/dt = −k(X − X_set) + d(t)
Steady state: X_ss = X_set + d/k  (error proportional to disturbance d and inversely to gain k)
Energy cost of homeostasis ∝ k · σ²(d)  (maintaining tighter control of larger disturbances costs more)
```

## Pair 34

**A:** Time Hierarchy Theorem

**B:** Gödel's Incompleteness Theorems

**Link description:** Both use diagonalisation to prove strict limits: Gödel builds a statement unprovable in F; the Time Hierarchy builds a language not computable in f(n) time. Both establish infinite non-collapsing hierarchies: Gödel's axiom hierarchy, Hartmanis-Stearns's time hierarchy.

**A — mathematical form:**
```
If f(n) log f(n) = o(g(n)):
  DTIME(f(n)) ⊊ DTIME(g(n))  (strict containment)

Consequences:
  TIME(n) ⊊ TIME(n²) ⊊ TIME(n³) ⊊ ... (strict polynomial hierarchy)
  P = ∪_k TIME(n^k)  ⊊  EXP = ∪_k TIME(2^{n^k})  (P ≠ EXP, the only known separation)
  
Space analogue (Savitch/Space Hierarchy): DSPACE(f) ⊊ DSPACE(g) if f = o(g) and f(n) ≥ log n
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 35

**A:** Time Hierarchy Theorem

**B:** Second Law of Thermodynamics

**Link description:** Both express the irreversibility of resource expenditure: the Second Law forbids undoing thermodynamic entropy at zero cost; the time hierarchy forbids solving higher-time problems in less time — computational time, like thermodynamic entropy, accumulates strictly and cannot be fully recovered.

**A — mathematical form:**
```
If f(n) log f(n) = o(g(n)):
  DTIME(f(n)) ⊊ DTIME(g(n))  (strict containment)

Consequences:
  TIME(n) ⊊ TIME(n²) ⊊ TIME(n³) ⊊ ... (strict polynomial hierarchy)
  P = ∪_k TIME(n^k)  ⊊  EXP = ∪_k TIME(2^{n^k})  (P ≠ EXP, the only known separation)
  
Space analogue (Savitch/Space Hierarchy): DSPACE(f) ⊊ DSPACE(g) if f = o(g) and f(n) ≥ log n
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 36

**A:** Fermat's Principle of Least Time

**B:** Principle of Least Action

**Link description:** Both are variational extremal principles: Fermat extremizes ∫n ds, Least Action extremizes ∫L dt.

**A — mathematical form:**
```
δ ∫ n(r) ds = 0  (n = refractive index, s = path length)
```

**B — mathematical form:**
```
δS = δ∫L dt = 0  ⟹  Euler–Lagrange equations
```

## Pair 37

**A:** Principle of Lateral Continuity

**B:** Walther's Law of Facies

**Link description:** Lateral Continuity links spatial extension to layer identity; Walther's Law links lateral facies order to vertical succession.

**A — mathematical form:**
```
Spatial extent of layer at deposition: connected across basin boundary conditions
```

**B — mathematical form:**
```
Lateral facies sequence ↔ vertical facies sequence  (under conformable deposition)
```

## Pair 38

**A:** Principle of Cross-Cutting Relationships

**B:** Principle of Inclusions and Components

**Link description:** Both derive relative age from geometric relationships: cutting features and inclusions are younger than the host.

**A — mathematical form:**
```
If feature A intersects/cuts feature B: Age(A) < Age(B)
```

**B — mathematical form:**
```
If fragment B ⊂ rock A: Age(B) > Age(A)
```

## Pair 39

**A:** Gauss's Law for Magnetism

**B:** Gauss's Law for Electricity

**Link description:** ∇·B=0 (EM2) is the magnetic analog of ∇·E=ρ/ε₀ (EM1); both are divergence equations of Maxwell.

**A — mathematical form:**
```
∇·B = 0
```

**B — mathematical form:**
```
∇·E = ρ/ε₀  (differential)  |  ∮E·dA = Q_enc/ε₀  (integral)
```

## Pair 40

**A:** Hamilton–Jacobi Equation

**B:** Schrödinger Equation

**Link description:** WKB connection: ψ=e^{iS/ℏ} converts Schrödinger to H-J in the classical limit ℏ→0; H-J is the classical skeleton of QM.

**A — mathematical form:**
```
H(q, ∂S/∂q, t) = −∂S/∂t
```

**B — mathematical form:**
```
iℏ ∂ψ/∂t = Ĥψ  (time-dependent)  |  Ĥψ = Eψ  (time-independent)
```

## Pair 41

**A:** Hamilton's Equations

**B:** Schrödinger Equation

**Link description:** Canonical commutators [q,p]=iℏ reduce to Poisson brackets {q,p}=1 as ℏ→0; Schrödinger → Hamilton's equations classically.

**A — mathematical form:**
```
∂p/∂t = −∂H/∂q  |  ∂q/∂t = ∂H/∂p
```

**B — mathematical form:**
```
iℏ ∂ψ/∂t = Ĥψ  (time-dependent)  |  Ĥψ = Eψ  (time-independent)
```

## Pair 42

**A:** Newton's Law of Cooling

**B:** Fourier's Law of Heat Conduction

**Link description:** Both are linear heat transfer laws: Fourier gives the microscopic conductive flux q=-k∇T; Newton's Cooling is the macroscopic integrated form dT/dt=-h(T-T_env), with h proportional to k for a slab.

**A — mathematical form:**
```
dT/dt = −k(T − T_env)  ⟹  T(t) = T_env + (T₀ − T_env)e^(−kt)
```

**B — mathematical form:**
```
q = −k∇T  |  Heat equation: ∂T/∂t = α∇²T  (α = thermal diffusivity)
```

## Pair 43

**A:** Coulomb's Law

**B:** Gauss's Law for Gravity

**Link description:** Both are 1/r² laws expressed via Gauss's theorem: ∮E·dA=Q/ε₀ and ∮g·dA=-4πGM; mathematical structure identical with 1/ε₀ ↔ 4πG, Q ↔ M, sign reflecting both-sign vs attraction-only.

**A — mathematical form:**
```
F = k q₁q₂/r²  |  k = 1/(4πε₀) ≈ 8.99×10⁹ N·m²·C⁻²
```

**B — mathematical form:**
```
∇·g = −4πGρ  (Newtonian form)  |  ∮g·dA = −4πGM_enc
```

## Pair 44

**A:** Newton's Law of Universal Gravitation

**B:** Coulomb's Law

**Link description:** Both are inverse-square-law forces: F=Gm₁m₂/r² and F=kq₁q₂/r²; same mathematical structure with G↔k, mass↔charge. Gravity is always attractive; electrostatic force can repel.

**A — mathematical form:**
```
F = G m₁m₂ / r²  |  G ≈ 6.674×10⁻¹¹ N·m²·kg⁻²
```

**B — mathematical form:**
```
F = k q₁q₂/r²  |  k = 1/(4πε₀) ≈ 8.99×10⁹ N·m²·C⁻²
```

## Pair 45

**A:** Poiseuille's Law

**B:** Stokes' Law

**Link description:** Both are exact solutions to the Stokes (zero-inertia) limit of Navier–Stokes: Poiseuille gives flow rate Q=πr⁴ΔP/8ηL through a cylinder; Stokes gives drag F=6πηrv on a sphere.

**A — mathematical form:**
```
Q = πr⁴ΔP / (8ηL)  (η = dynamic viscosity, L = pipe length)
```

**B — mathematical form:**
```
F_drag = 6πηrv  (Stokes drag, low Reynolds number)
```

## Pair 46

**A:** Fick's Laws of Diffusion

**B:** Fourier's Law of Heat Conduction

**Link description:** Fick's First Law J=-D∇c and Fourier's Law q=-k∇T are mathematically identical: both are linear transport laws (flux ∝ gradient). D↔k, concentration c↔temperature T.

**A — mathematical form:**
```
J = −D∇c  (Fick's 1st)  |  ∂c/∂t = D∇²c  (Fick's 2nd / diffusion equation)
```

**B — mathematical form:**
```
q = −k∇T  |  Heat equation: ∂T/∂t = α∇²T  (α = thermal diffusivity)
```

## Pair 47

**A:** Hooke's Law

**B:** Fick's Laws of Diffusion

**Link description:** Both are linear response laws: Fick's J=−D∇c and Hooke's F=−kx both express flux (or force) proportional to a gradient (or displacement) — the same mathematical structure underlying all Fickian/Hookean transport.

**A — mathematical form:**
```
F = −kx

For materials (uniaxial stress):
  σ = E ε   (Young's modulus form)
  where σ = F/A (stress, Pa), ε = ΔL/L (dimensionless strain), E = Young's modulus (Pa)

Elastic potential energy: U = ½kx²
```

**B — mathematical form:**
```
J = −D∇c  (Fick's 1st)  |  ∂c/∂t = D∇²c  (Fick's 2nd / diffusion equation)
```

## Pair 48

**A:** Hooke's Law

**B:** Fourier's Law of Heat Conduction

**Link description:** Fourier's q=−k∇T and Hooke's F=−kx are both linear constitutive relations mapping a gradient to a flux or force; all three (Hooke, Fick, Fourier) are members of the linear-response family.

**A — mathematical form:**
```
F = −kx

For materials (uniaxial stress):
  σ = E ε   (Young's modulus form)
  where σ = F/A (stress, Pa), ε = ΔL/L (dimensionless strain), E = Young's modulus (Pa)

Elastic potential energy: U = ½kx²
```

**B — mathematical form:**
```
q = −k∇T  |  Heat equation: ∂T/∂t = α∇²T  (α = thermal diffusivity)
```

## Pair 49

**A:** Ampère's Circuital Law

**B:** Biot–Savart Law

**Link description:** Ampère's Circuital Law (integral over a closed loop) and Biot–Savart Law (integration over current elements) are equivalent descriptions of magnetostatic fields; Ampère's law is preferred for symmetric geometries.

**A — mathematical form:**
```
∮ B · dl = μ₀ I_enc          (magnetostatic form)

Differential form: ∇ × B = μ₀ J   (static)

For an infinite straight wire: B = μ₀I / 2πr
For a solenoid (n turns/length): B = μ₀nI (inside)
For a toroid: B = μ₀NI / 2πr
```

**B — mathematical form:**
```
dB = (μ₀/4π) · I(dl × r̂) / r²
```

## Pair 50

**A:** Darcy's Law

**B:** Fick's Laws of Diffusion

**Link description:** Darcy's v=−(k/μ)∇P and Fick's J=−D∇c are the same linear transport law — flux proportional to driving gradient — in different physical settings: porous-media pressure vs. concentration diffusion.

**A — mathematical form:**
```
Q = −(k A / μ) · (ΔP / L)    (1D form)

Vector form:  v = −(k/μ) · ∇P    (Darcy velocity / flux)

With gravity:  v = −(k/μ) · (∇P − ρg)   (hydrogeology form)

k = permeability (m², Darcy: 1 D ≈ 10⁻¹² m²)
μ = dynamic viscosity (Pa·s)
Q = volumetric flux (m³/s)
Re_Darcy < 1  for validity
```

**B — mathematical form:**
```
J = −D∇c  (Fick's 1st)  |  ∂c/∂t = D∇²c  (Fick's 2nd / diffusion equation)
```

## Pair 51

**A:** Darcy's Law

**B:** Ohm's Law

**Link description:** Darcy's Law (v=−(k/μ)∇P), Ohm's Law (J=σE), Fourier's Law, and Fick's Law are all members of the Fickian linear-response family: all map a potential gradient to a flux with a medium-specific conductivity coefficient.

**A — mathematical form:**
```
Q = −(k A / μ) · (ΔP / L)    (1D form)

Vector form:  v = −(k/μ) · ∇P    (Darcy velocity / flux)

With gravity:  v = −(k/μ) · (∇P − ρg)   (hydrogeology form)

k = permeability (m², Darcy: 1 D ≈ 10⁻¹² m²)
μ = dynamic viscosity (Pa·s)
Q = volumetric flux (m³/s)
Re_Darcy < 1  for validity
```

**B — mathematical form:**
```
V = IR  |  J = σE  (σ = conductivity, microscopic form)
```

## Pair 52

**A:** Young's Modulus

**B:** Ohm's Law

**Link description:** Young's Modulus (σ=Eε: stress∝strain) and Ohm's Law (J=σE: current density∝field) are both linear constitutive relations that map a driving quantity to a material response; E and σ are the material-specific proportionality constants.

**A — mathematical form:**
```
σ = E ε       (uniaxial stress-strain)

σ = F / A      (stress, Pa)
ε = ΔL / L₀   (engineering strain, dimensionless)

Representative values:
  Diamond:     E ≈ 1,000 GPa
  Steel:       E ≈ 200 GPa
  Bone:        E ≈ 20 GPa
  Rubber:      E ≈ 0.01 GPa

Poisson's ratio: ν = −ε_transverse / ε_axial  (lateral contraction)
Shear modulus:   G = E / 2(1+ν)
Bulk modulus:    K = E / 3(1−2ν)
```

**B — mathematical form:**
```
V = IR  |  J = σE  (σ = conductivity, microscopic form)
```

## Pair 53

**A:** Young's Modulus

**B:** Fick's Laws of Diffusion

**Link description:** Young's Modulus (σ=Eε), Ohm's Law, Fick's Law (J=−D∇c), and Darcy's Law (v=−(k/μ)∇P) are all Fickian linear-response laws: response ∝ driving gradient, with a material-specific coefficient (E, σ, D, k/μ).

**A — mathematical form:**
```
σ = E ε       (uniaxial stress-strain)

σ = F / A      (stress, Pa)
ε = ΔL / L₀   (engineering strain, dimensionless)

Representative values:
  Diamond:     E ≈ 1,000 GPa
  Steel:       E ≈ 200 GPa
  Bone:        E ≈ 20 GPa
  Rubber:      E ≈ 0.01 GPa

Poisson's ratio: ν = −ε_transverse / ε_axial  (lateral contraction)
Shear modulus:   G = E / 2(1+ν)
Bulk modulus:    K = E / 3(1−2ν)
```

**B — mathematical form:**
```
J = −D∇c  (Fick's 1st)  |  ∂c/∂t = D∇²c  (Fick's 2nd / diffusion equation)
```

## Pair 54

**A:** Gauss's Law for Electricity

**B:** Gauss's Law for Gravity

**Link description:** Both laws share identical mathematical form (∇·F = ρ/ε₀ vs ∇·g = −4πGρ) and express the same topological fact — inverse-square flux — for electricity and gravity respectively. A textbook structural analog.

**A — mathematical form:**
```
∇·E = ρ/ε₀  (differential)  |  ∮E·dA = Q_enc/ε₀  (integral)
```

**B — mathematical form:**
```
∇·g = −4πGρ  (Newtonian form)  |  ∮g·dA = −4πGM_enc
```

## Pair 55

**A:** Ampère's Circuital Law

**B:** Faraday's Law of Induction

**Link description:** Ampère's Circuital Law and Faraday's Law are structurally dual Maxwell equations: Faraday links curl E to −∂B/∂t while Ampère links curl B to J + ∂E/∂t. They are the magnetic/electric mirrors of the same induction principle.

**A — mathematical form:**
```
∮ B · dl = μ₀ I_enc          (magnetostatic form)

Differential form: ∇ × B = μ₀ J   (static)

For an infinite straight wire: B = μ₀I / 2πr
For a solenoid (n turns/length): B = μ₀nI (inside)
For a toroid: B = μ₀NI / 2πr
```

**B — mathematical form:**
```
∇×E = −∂B/∂t  |  EMF = −dΦ_B/dt
```

## Pair 56

**A:** Boyle's Law

**B:** Charles's Law

**Link description:** Boyle's Law (PV = const at fixed T) and Charles's Law (V/T = const at fixed P) are two complementary limiting cases of the ideal gas law, each isolating one pair of state variables.

**A — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

**B — mathematical form:**
```
V₁/T₁ = V₂/T₂  (isobaric)
```

## Pair 57

**A:** Boyle's Law

**B:** Gay-Lussac's Law

**Link description:** Boyle's Law (PV = const at fixed T) and Gay-Lussac's Law (P/T = const at fixed V) are complementary limiting cases of the ideal gas law.

**A — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

**B — mathematical form:**
```
P₁/T₁ = P₂/T₂  (isochoric)
```

## Pair 58

**A:** Boyle's Law

**B:** Avogadro's Law

**Link description:** Boyle's Law and Avogadro's Law are both special cases of the ideal gas law; Avogadro fixes P and T and varies n, while Boyle fixes T and n and varies P.

**A — mathematical form:**
```
P₁V₁ = P₂V₂  (isothermal)
```

**B — mathematical form:**
```
V/n = RT/P = const  (at fixed T, P)
```

## Pair 59

**A:** Charles's Law

**B:** Gay-Lussac's Law

**Link description:** Charles's Law (V/T = const at fixed P) and Gay-Lussac's Law (P/T = const at fixed V) share the same T-proportionality structure and are related by the combined gas law.

**A — mathematical form:**
```
V₁/T₁ = V₂/T₂  (isobaric)
```

**B — mathematical form:**
```
P₁/T₁ = P₂/T₂  (isochoric)
```

## Pair 60

**A:** Charles's Law

**B:** Avogadro's Law

**Link description:** Charles's Law and Avogadro's Law are both volume-proportionality laws (V∝T and V∝n) derived from the ideal gas equation under different fixed-variable assumptions.

**A — mathematical form:**
```
V₁/T₁ = V₂/T₂  (isobaric)
```

**B — mathematical form:**
```
V/n = RT/P = const  (at fixed T, P)
```

## Pair 61

**A:** Gay-Lussac's Law

**B:** Avogadro's Law

**Link description:** Gay-Lussac's Law and Avogadro's Law are both limiting cases of the ideal gas law, completing the full set of pairwise relationships among P, V, T, n.

**A — mathematical form:**
```
P₁/T₁ = P₂/T₂  (isochoric)
```

**B — mathematical form:**
```
V/n = RT/P = const  (at fixed T, P)
```

## Pair 62

**A:** Hammond–Leffler Postulate

**B:** Le Chatelier's Principle

**Link description:** Both principles predict thermodynamic response direction without solving the full dynamics: Le Chatelier predicts which way equilibrium shifts; Hammond-Leffler predicts how the transition state geometry shifts for exo- vs. endothermic reactions. Structurally parallel heuristics.

**A — mathematical form:**
```
δ‡ ≈ 0 for exothermic (early TS) | δ‡ ≈ 1 for endothermic (late TS)
```

**B — mathematical form:**
```
dG = 0 at equilibrium; perturbation → sign(dG) < 0 restoring shift
ΔG = ΔG° + RT ln Q  (Q = reaction quotient; K = equilibrium constant)
At equilibrium (ΔG = 0):  ΔG° = −RT ln K
Direction of shift: Q < K ⇒ reaction proceeds forward; Q > K ⇒ reaction proceeds in reverse
van 't Hoff equation:  d(ln K)/dT = ΔH° / RT²
  (endothermic reaction, ΔH° > 0: K increases with T, equilibrium shifts toward products)
  (exothermic reaction,  ΔH° < 0: K decreases with T, equilibrium shifts toward reactants)
```

## Pair 63

**A:** Raoult's Law

**B:** Henry's Law

**Link description:** Raoult's Law and Henry's Law are the two complementary limits of solution thermodynamics: Raoult applies to the solvent (high mole fraction, P_A = x_A P°_A) and Henry applies to the dilute solute (low mole fraction, C = k_H·P). Together they partition the composition space of an ideal dilute solution.

**A — mathematical form:**
```
P_A = x_A · P°_A  (x_A = mole fraction of A, P°_A = pure vapor pressure)
```

**B — mathematical form:**
```
C = k_H · P  (C = dissolved concentration, P = partial pressure)
```

## Pair 64

**A:** Malus's Law

**B:** Snell's Law of Refraction

**Link description:** Both Malus's Law and Snell's Law describe angle-dependent transformations of optical amplitude at an interface: Snell governs direction (n₁sinθ₁ = n₂sinθ₂) and Malus governs transmitted intensity (I = I₀cos²θ). Both are consequences of the wave boundary conditions of electromagnetism.

**A — mathematical form:**
```
I = I₀ cos²θ
```

**B — mathematical form:**
```
n₁ sin θ₁ = n₂ sin θ₂
```

## Pair 65

**A:** Malus's Law

**B:** Beer–Lambert Law

**Link description:** Malus's Law (I = I₀cos²θ) and Beer-Lambert (I = I₀e^−αℓ) are complementary optical intensity reduction laws: Malus reduces intensity through geometric polarization projection; Beer-Lambert reduces it through absorptive attenuation. Both are used together in quantitative spectropolarimetry.

**A — mathematical form:**
```
I = I₀ cos²θ
```

**B — mathematical form:**
```
I = I₀ e^(−αℓ)  |  α = absorption coefficient × concentration (Beer's law)
```

## Pair 66

**A:** Beer–Lambert Law

**B:** B1: Radioactive Decay (Gamow Tunneling)

**Link description:** Beer-Lambert (dI/dx = −αI) and Radioactive Decay (dN/dt = −λN) share identical mathematical structure: both are memoryless exponential processes where the rate of depletion is proportional to the current quantity. Beer-Lambert is the spatial analog of radioactive decay's temporal version.

**A — mathematical form:**
```
I = I₀ e^(−αℓ)  |  α = absorption coefficient × concentration (Beer's law)
```

**B — mathematical form:**
```
$$\lambda = f \cdot \exp\left(-\frac{2}{\hbar}\int_{r_1}^{r_2}\sqrt{2m(V(r)-E)}\,dr\right)$$

The decay constant $\lambda$ is the product of an attempt frequency $f$ (the rate the particle hits the barrier) and the WKB tunneling probability through the Coulomb barrier from $r_1$ to $r_2$.
```

## Pair 67

**A:** Soundness of Arguments

**B:** PL Metatheory (Soundness and Completeness)

**Link description:** Both uses of 'soundness' express a conservation principle: argument soundness says no valid argument from true premises reaches a false conclusion; metatheoretic soundness says no proof system derives a false formula. The structural parallel is exact — truth enters the system and the system guarantees not to corrupt it — but the domains differ.

**A — mathematical form:**
```
Sound(arg) iff Valid(arg) ∧ True(P₁) ∧ True(P₂) ∧ ... ∧ True(Pₙ). Since Valid(arg) means P₁,...,Pₙ ⊨ C, and all Pᵢ are true, it follows that True(C). Soundness is a conjunction: formal structure plus material content. Neither condition alone suffices.
```

**B — mathematical form:**
```
Soundness: if Γ ⊢ B then Γ ⊨ B. Completeness (Kalmár 1935): if Γ ⊨ B then Γ ⊢ B. Combined: Γ ⊢ B iff Γ ⊨ B. Decidability: TAUT is co-NP-complete (2^n rows). Compactness: Γ ⊨ B iff some finite Γ₀ ⊆ Γ has Γ₀ ⊨ B. Finite model property: if satisfiable, satisfiable in a finite model.
```

## Pair 68

**A:** Logical Form and Topic Neutrality

**B:** Church-Turing Thesis

**Link description:** Both assert domain-independence: logical validity holds across all interpretations of non-logical vocabulary, while computability holds across all physically realizable computational models. In both cases, a formal notion is shown to be substrate-independent, yielding a universal characterization.

**A — mathematical form:**
```
Schematize an argument by replacing each non-logical term with a variable of appropriate type (propositional, individual, predicate). A form Φ is logically valid iff every uniform substitution instance is valid — iff every interpretation of the variables satisfying the premises satisfies the conclusion. Invalid forms admit at least one substitution instance with true premises and false conclusion.
```

**B — mathematical form:**
```
f is effectively computable ⟺ f is Turing-computable

Equivalent models: λ-calculus, μ-recursive functions, RAM model, Post correspondence, cellular automata
All define the same class: the partial recursive functions
Physical Church-Turing thesis: any physical process can be simulated by a Turing machine (contested by quantum computing advocates)
```

## Pair 69

**A:** Propositional Logic (PL)

**B:** Cook-Levin Theorem — NP-Completeness

**Link description:** Propositional satisfiability (SAT) is the canonical NP-complete problem (Cook 1971). The complexity of PL reasoning — polynomial to verify, exponential to decide in the worst case — is the foundational result linking propositional logic to computational complexity theory.

**A — mathematical form:**
```
Syntax: atoms p, q, r ∈ Atoms; formulas built by ¬A, A∧B, A∨B, A→B, A↔B. Semantics: valuation v: Atoms→{T,F} extended to all formulas by truth tables. A formula A is a tautology iff v(A)=T for all v. Decidability: truth-table method runs in O(2ⁿ) for n atoms. Satisfiability is NP-complete (Cook-Levin).
```

**B — mathematical form:**
```
SAT = {φ : φ is a satisfiable Boolean formula}
SAT ∈ NP: ∃ poly-time verifier V(φ, assignment)
∀L ∈ NP: L ≤_p SAT  (polynomial-time many-one reduction)

Consequence: P ≠ NP ⟺ SAT ∉ P
NP-complete class: NPC = {L : L ∈ NP ∧ SAT ≤_p L}
```

## Pair 70

**A:** Truth-Functionality and Valuations

**B:** Shannon Entropy

**Link description:** Valuations and Shannon entropy inhabit the same Boolean state space. A valuation over n atoms picks out one of 2ⁿ Boolean states; Shannon entropy measures uncertainty over the same state space. The formal connection runs through Boolean algebras and discrete information theory.

**A — mathematical form:**
```
v: Atoms→{T,F} extended compositionally: v(¬A)=T iff v(A)=F. v(A∧B)=T iff v(A)=T and v(B)=T. v(A∨B)=T iff v(A)=T or v(B)=T. v(A→B)=F iff v(A)=T and v(B)=F. v(A↔B)=T iff v(A)=v(B). Each binary connective defines a function {T,F}²→{T,F}; there are exactly 2⁴=16 such functions.
```

**B — mathematical form:**
```
H(X) = −Σ_i p_i log₂ p_i  (bits; nats if natural log)
Maximum: H = log₂ n  for uniform distribution (n outcomes)
Joint entropy: H(X,Y) = H(X) + H(Y|X) = H(Y) + H(X|Y)
KL divergence: D_KL(P||Q) = Σ p_i log(p_i/q_i) ≥ 0  (relative entropy, not symmetric)
```

## Pair 71

**A:** Expressive Adequacy

**B:** Church-Turing Thesis

**Link description:** Functional completeness of a Boolean connective set parallels computational completeness: a minimal set of operations suffices to simulate all operations in the class. NAND's individual adequacy is the Boolean analog of the universality of the universal Turing machine.

**A — mathematical form:**
```
There are 2^(2^n) distinct n-ary truth functions. A set S of connectives is adequate iff every n-ary truth function is representable as a composition of connectives from S. Post's completeness theorem (1941): S is adequate iff S is not contained in any of the five maximal clones (T₀, T₁, S, M, D — preserving false, preserving true, self-dual, monotone, affine respectively).
```

**B — mathematical form:**
```
f is effectively computable ⟺ f is Turing-computable

Equivalent models: λ-calculus, μ-recursive functions, RAM model, Post correspondence, cellular automata
All define the same class: the partial recursive functions
Physical Church-Turing thesis: any physical process can be simulated by a Turing machine (contested by quantum computing advocates)
```

## Pair 72

**A:** Tautology and Contradiction

**B:** Gödel's Incompleteness Theorems

**Link description:** In PL, every tautology is provable and vice versa — truth and proof coincide. Gödel shows this fails in systems encoding arithmetic: there exist true unprovable sentences. PL's tautology decidability is an instructive contrast for understanding incompleteness.

**A — mathematical form:**
```
⊨ A means: for every valuation v, v(A) = T. A is a contradiction iff ⊨ ¬A. A is a contingency iff neither ⊨ A nor ⊨ ¬A. Classical examples: ⊨ (A ∨ ¬A) (excluded middle), ⊨ (A → A). Contradictions: A ∧ ¬A. Decision: O(2^n) truth-table rows for n atoms.
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 73

**A:** Tautological Entailment

**B:** PL Metatheory (Soundness and Completeness)

**Link description:** Soundness and completeness assert that ⊨ and ⊢ coincide in PL. FL15 validates proof systems as reliable instruments for computing the entailment relation defined in FL9.

**A — mathematical form:**
```
A1, …, An ⊨ B iff for every valuation v: if v(A1)=T and … and v(An)=T, then v(B)=T. Equivalently: ⊨ (A1 ∧ … ∧ An) → B. Special case: ∅ ⊨ B iff ⊨ B (B is a tautology). Decision: 2^k rows where k is the number of distinct atoms. Monotonicity: if Γ ⊨ B then Γ∪Δ ⊨ B.
```

**B — mathematical form:**
```
Soundness: if Γ ⊢ B then Γ ⊨ B. Completeness (Kalmár 1935): if Γ ⊨ B then Γ ⊢ B. Combined: Γ ⊢ B iff Γ ⊨ B. Decidability: TAUT is co-NP-complete (2^n rows). Compactness: Γ ⊨ B iff some finite Γ₀ ⊆ Γ has Γ₀ ⊨ B. Finite model property: if satisfiable, satisfiable in a finite model.
```

## Pair 74

**A:** The Material Conditional

**B:** Intuitionistic and Non-Classical Logics

**Link description:** Intuitionistic logic replaces the classical conditional with a constructive one: A→B holds only if there is a method transforming any proof of A into a proof of B. This rejects A→B ≡ ¬A ∨ B.

**A — mathematical form:**
```
v(A→B) = F iff v(A)=T and v(B)=F; T otherwise. Equivalently: A→B ≡ ¬A ∨ B. Contrapositive: A→B ≡ ¬B→¬A. Truth table: TT→T, TF→F, FT→T, FF→T. Exportation: (A ∧ B)→C ≡ A→(B→C).
```

**B — mathematical form:**
```
Classical: v(A) ∈ {T,F} (bivalence); ⊨ A ∨ ¬A (LEM). Intuitionistic (BHK interpretation): a proof of A∨B is a proof of A or a proof of B; ¬¬A → A fails. Kripke semantics: formulas evaluated at worlds in a partial order; A holds at w iff A holds at all accessible worlds. Many-valued: truth values in [0,1] or {T,F,I}. Paraconsistent: A, ¬A ⊭ B.
```

## Pair 75

**A:** Explosion and Absurdity (Ex Falso Quodlibet)

**B:** Gödel's Incompleteness Theorems

**Link description:** Gödel's second theorem shows a consistent system cannot prove its own consistency. The reason consistency matters is explosion: inconsistency trivially proves every formula. MATH4 and FL11 define the stakes — Gödel shows we cannot fully secure consistency from within; FL11 shows what happens if it fails.

**A — mathematical form:**
```
A, ¬A ⊨ B for any formula B. Proof: (1) from A, derive A∨B by ∨-introduction; (2) from ¬A and A∨B, derive B by disjunctive syllogism. Also: ⊥ → B is a theorem for any B, where ⊥ denotes the canonical contradiction.
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 76

**A:** PL Metatheory (Soundness and Completeness)

**B:** Gödel's Incompleteness Theorems

**Link description:** PL completeness (⊢ iff ⊨) is exactly what Gödel shows fails for arithmetic: there exist true arithmetical sentences with no proof. PL is the instructive limit case where syntax and semantics fully coincide.

**A — mathematical form:**
```
Soundness: if Γ ⊢ B then Γ ⊨ B. Completeness (Kalmár 1935): if Γ ⊨ B then Γ ⊢ B. Combined: Γ ⊢ B iff Γ ⊨ B. Decidability: TAUT is co-NP-complete (2^n rows). Compactness: Γ ⊨ B iff some finite Γ₀ ⊆ Γ has Γ₀ ⊨ B. Finite model property: if satisfiable, satisfiable in a finite model.
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 77

**A:** The Empty Domain Problem

**B:** The Material Conditional

**Link description:** Both involve vacuous truth: the material conditional is vacuously true when the antecedent is false; universal quantification is vacuously true when the domain is empty. The structural parallel illuminates how logical systems handle trivial satisfaction.

**A — mathematical form:**
```
Standard QL: |D| ≥ 1 (non-empty domain assumption). If D = ∅: ∀x A(x) is vacuously true for any A; ∃x A(x) is false for any A. Paradox: ∀x Fx, by ∀E: Fa, by ∃I: ∃x Fx — but ∃x Fx is false when D = ∅. Free logic: drops |D| ≥ 1, restricts ∃I to require independent existence proof.
```

**B — mathematical form:**
```
v(A→B) = F iff v(A)=T and v(B)=F; T otherwise. Equivalently: A→B ≡ ¬A ∨ B. Contrapositive: A→B ≡ ¬B→¬A. Truth table: TT→T, TF→F, FT→T, FF→T. Exportation: (A ∧ B)→C ≡ A→(B→C).
```

## Pair 78

**A:** QL Semantics and Validity

**B:** PL Metatheory (Soundness and Completeness)

**Link description:** PL completeness (Kalmár) and QL completeness (Gödel 1930) are structurally parallel results — both establish ⊢ iff ⊨ — but QL completeness is harder and does not carry decidability with it.

**A — mathematical form:**
```
Model M = (D, I) where D is non-empty domain, I maps constants to elements of D, predicates to relations over D. M ⊨ ∀x A(x) iff for every d∈D, M[x↦d] ⊨ A(x). Q-valid: for all M, M ⊨ A. Gödel completeness (1930): ⊨ A iff ⊢ A. Church undecidability (1936): {A : ⊨ A} is not decidable. Compactness: if every finite subset of Γ has a model, Γ has a model.
```

**B — mathematical form:**
```
Soundness: if Γ ⊢ B then Γ ⊨ B. Completeness (Kalmár 1935): if Γ ⊨ B then Γ ⊢ B. Combined: Γ ⊢ B iff Γ ⊨ B. Decidability: TAUT is co-NP-complete (2^n rows). Compactness: Γ ⊨ B iff some finite Γ₀ ⊆ Γ has Γ₀ ⊨ B. Finite model property: if satisfiable, satisfiable in a finite model.
```

## Pair 79

**A:** Intuitionistic and Non-Classical Logics

**B:** Gödel's Incompleteness Theorems

**Link description:** Gödel's double-negation translation shows classical and intuitionistic arithmetic are equiconsistent: one is consistent iff the other is. This deep connection means incompleteness constrains both systems equally, despite their different proof-theoretic properties.

**A — mathematical form:**
```
Classical: v(A) ∈ {T,F} (bivalence); ⊨ A ∨ ¬A (LEM). Intuitionistic (BHK interpretation): a proof of A∨B is a proof of A or a proof of B; ¬¬A → A fails. Kripke semantics: formulas evaluated at worlds in a partial order; A holds at w iff A holds at all accessible worlds. Many-valued: truth values in [0,1] or {T,F,I}. Paraconsistent: A, ¬A ⊭ B.
```

**B — mathematical form:**
```
Gödel sentence G_F: 'This statement is not provable in F'
If F is consistent: F ⊬ G_F  and  F ⊬ ¬G_F  (G_F is undecidable in F)
If F is ω-consistent: F ⊬ ¬G_F  (the negation is also unprovable)
Second theorem: Con(F) ⊬_F Con(F)  (F cannot prove its own consistency)
```

## Pair 80

**A:** The Counterexample Method

**B:** Cook-Levin Theorem — NP-Completeness

**Link description:** Counterexample search is SAT satisfiability; SAT is the canonical NP-complete problem

**A — mathematical form:**
```
To show P₁,...,Pₙ ⊭ C: exhibit a valuation v (for PL) or a model M (for QL) such that v(Pᵢ)=T for all i and v(C)=F. For propositional logic: find a truth-table row with all premises true and conclusion false. For predicate logic: specify a domain D with interpretations of predicates and constants such that all Pᵢ evaluate to true and C to false.
```

**B — mathematical form:**
```
SAT = {φ : φ is a satisfiable Boolean formula}
SAT ∈ NP: ∃ poly-time verifier V(φ, assignment)
∀L ∈ NP: L ≤_p SAT  (polynomial-time many-one reduction)

Consequence: P ≠ NP ⟺ SAT ∉ P
NP-complete class: NPC = {L : L ∈ NP ∧ SAT ≤_p L}
```

## Pair 81

**A:** Tautological Entailment

**B:** Shannon Entropy

**Link description:** Truth conservation under all valuations parallels lossless information channel capacity

**A — mathematical form:**
```
A1, …, An ⊨ B iff for every valuation v: if v(A1)=T and … and v(An)=T, then v(B)=T. Equivalently: ⊨ (A1 ∧ … ∧ An) → B. Special case: ∅ ⊨ B iff ⊨ B (B is a tautology). Decision: 2^k rows where k is the number of distinct atoms. Monotonicity: if Γ ⊨ B then Γ∪Δ ⊨ B.
```

**B — mathematical form:**
```
H(X) = −Σ_i p_i log₂ p_i  (bits; nats if natural log)
Maximum: H = log₂ n  for uniform distribution (n outcomes)
Joint entropy: H(X,Y) = H(X) + H(Y|X) = H(Y) + H(X|Y)
KL divergence: D_KL(P||Q) = Σ p_i log(p_i/q_i) ≥ 0  (relative entropy, not symmetric)
```

## Pair 82

**A:** The Material Conditional

**B:** Maximum Entropy Principle

**Link description:** Material conditional is the weakest (maximum entropy) conditional — commits to minimum constraint

**A — mathematical form:**
```
v(A→B) = F iff v(A)=T and v(B)=F; T otherwise. Equivalently: A→B ≡ ¬A ∨ B. Contrapositive: A→B ≡ ¬B→¬A. Truth table: TT→T, TF→F, FT→T, FF→T. Exportation: (A ∧ B)→C ≡ A→(B→C).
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

## Pair 83

**A:** Natural Deduction (Fitch System)

**B:** Church-Turing Thesis

**Link description:** Curry-Howard correspondence: proofs are programs, Natural Deduction maps to typed lambda calculus

**A — mathematical form:**
```
A proof is a numbered sequence of lines. Each line contains: (i) a formula, (ii) a justification citing a rule name and line numbers, (iii) a scope depth determined by active indentation. Subproofs begin with an assumption line under a new scope bar. Core rules: ∧I, ∧E, ∨I, ∨E, →I (CP), →E (MP), ¬I (RAA), ¬E, ↔I, ↔E, Reit.
```

**B — mathematical form:**
```
f is effectively computable ⟺ f is Turing-computable

Equivalent models: λ-calculus, μ-recursive functions, RAM model, Post correspondence, cellular automata
All define the same class: the partial recursive functions
Physical Church-Turing thesis: any physical process can be simulated by a Turing machine (contested by quantum computing advocates)
```

## Pair 84

**A:** Modus Ponens and Core Inference Rules

**B:** Shannon Entropy

**Link description:** Each inference rule is a local truth-conservation law paralleling a lossless information channel

**A — mathematical form:**
```
→E (MP): A, A→B / B. ∧I: A, B / A∧B. ∧E: A∧B / A; A∧B / B. ∨I: A / A∨B. ∨E: A∨B, [A]⊢C, [B]⊢C / C. ↔I: [A]⊢B, [B]⊢A / A↔B. ↔E: A↔B, A / B. Reit: A / A (copies accessible formula into current scope).
```

**B — mathematical form:**
```
H(X) = −Σ_i p_i log₂ p_i  (bits; nats if natural log)
Maximum: H = log₂ n  for uniform distribution (n outcomes)
Joint entropy: H(X,Y) = H(X) + H(Y|X) = H(Y) + H(X|Y)
KL divergence: D_KL(P||Q) = Σ p_i log(p_i/q_i) ≥ 0  (relative entropy, not symmetric)
```

## Pair 85

**A:** Reductio ad Absurdum and Conditional Proof

**B:** Natural Selection — Fisher's Fundamental Theorem

**Link description:** Indirect proof: assume opposite, derive contradiction — analogous to selection eliminating unfit variants

**A — mathematical form:**
```
RAA: open subproof assuming ¬A; derive ⊥ (or any B ∧ ¬B); close subproof; conclude A. CP: open subproof assuming A; derive B; close subproof; conclude A→B. In Fitch notation, the subproof is indented under a scope bar. Discharge means the assumption no longer appears in the undischarged assumption set of the enclosing context.
```

**B — mathematical form:**
```
dW̄/dt = Var_A(w)  (Fisher's fundamental theorem, W̄ = mean fitness)
```

## Pair 86

**A:** QL Translation and Scope

**B:** Kolmogorov Complexity

**Link description:** Translation strips natural language ambiguity to minimal logical form — compression to essential structure

**A — mathematical form:**
```
'Every F is G': ∀x(Fx→Gx). 'Some F is G': ∃x(Fx∧Gx). 'No F is G': ¬∃x(Fx∧Gx) ≡ ∀x(Fx→¬Gx). Scope: ∀x∃y Lxy (each x has its own y) vs ∃y∀x Lxy (one y for all x). Scope ambiguity arises when natural language leaves quantifier order unspecified.
```

**B — mathematical form:**
```
K(x) = min{|p| : U(p) = x}  (shortest program p on universal TM U outputting x)
Incompressibility: P(K(x) ≥ n − c) ≥ 1 − 2^{-c}  (most strings are incompressible)
Kolmogorov–Chaitin: ∀c, {x : K(x) < |x| − c} is a small set
Relation to Shannon: E[K(X)] ≈ H(X)  for typical ensembles (up to O(log n))
Uncomputable: K is not a total computable function
```

## Pair 87

**A:** Quantifier Inference Rules

**B:** Law of Large Numbers

**Link description:** Universal introduction freshness constraint parallels LLN independence requirement — cannot generalize from correlated samples

**A — mathematical form:**
```
∀E: ∀x A(x) / A(t) for any term t. ∀I: A(a) / ∀x A(x), where a is not in any undischarged assumption or the conclusion. ∃I: A(t) / ∃x A(x). ∃E: ∃x A(x), [A(a)]⊢C / C, where a is fresh (new to the proof) and does not appear in C or any undischarged assumption outside the subproof.
```

**B — mathematical form:**
```
Weak LLN:  X̄_n →^P μ  (for any ε > 0: P(|X̄_n − μ| > ε) → 0 as n → ∞)
Strong LLN: X̄_n →^{a.s.} μ  (P(lim_{n→∞} X̄_n = μ) = 1)
Condition: E[|X|] < ∞  (Kolmogorov's condition for strong LLN)
```

## Pair 88

**A:** The Empty Domain Problem

**B:** Bayes' Theorem

**Link description:** Empty domain = zero prior; Bayesian reasoning breaks down without a base population

**A — mathematical form:**
```
Standard QL: |D| ≥ 1 (non-empty domain assumption). If D = ∅: ∀x A(x) is vacuously true for any A; ∃x A(x) is false for any A. Paradox: ∀x Fx, by ∀E: Fa, by ∃I: ∃x Fx — but ∃x Fx is false when D = ∅. Free logic: drops |D| ≥ 1, restricts ∃I to require independent existence proof.
```

**B — mathematical form:**
```
P(H|E) = P(E|H) · P(H) / P(E)

where P(E) = Σ_i P(E|H_i) · P(H_i)  (law of total probability)

Log-odds form: log[P(H|E)/P(¬H|E)] = log[P(E|H)/P(E|¬H)] + log[P(H)/P(¬H)]
```

## Pair 89

**A:** Identity, Descriptions, and Functions

**B:** Kolmogorov Complexity

**Link description:** Russell definite descriptions compress the unique F into a quantified identity statement — minimal description

**A — mathematical form:**
```
Identity: a = b. Leibniz's Law: a = b, A(a) / A(b). Russell: 'The F is G' = ∃x(Fx ∧ ∀y(Fy→y=x) ∧ Gx). 'Exactly one F': ∃x(Fx ∧ ∀y(Fy→y=x)). 'At most one F': ∀x∀y((Fx∧Fy)→x=y). Functions: f(a) = b, total and single-valued. Function terms compose: f(g(a)).
```

**B — mathematical form:**
```
K(x) = min{|p| : U(p) = x}  (shortest program p on universal TM U outputting x)
Incompressibility: P(K(x) ≥ n − c) ≥ 1 − 2^{-c}  (most strings are incompressible)
Kolmogorov–Chaitin: ∀c, {x : K(x) < |x| − c} is a small set
Relation to Shannon: E[K(X)] ≈ H(X)  for typical ensembles (up to O(log n))
Uncomputable: K is not a total computable function
```

## Pair 90

**A:** Fine Structure Constant (α)

**B:** Heisenberg Uncertainty Principle

**Link description:** Both α and the Heisenberg bound ΔxΔp ≥ ℏ/2 are controlled by ℏ. If ℏ runs with D_eff, both the electromagnetic coupling strength (α) and the quantum uncertainty floor (ΔxΔp) vary together — suggesting a unified dimensional origin for the quantum scale and the coupling scale.

**A — mathematical form:**
```
α = e²/(4πε₀ℏc) ≈ 1/137.035999084(21)

Equivalent forms:
  α = e²/(2ε₀hc)  [SI, using h = 2πℏ]
  α = e²/(ℏc)      [Gaussian CGS]
  α = k_e·e²/(ℏc)  [Coulomb constant form]

Running (QED): α(q²) = α/(1 − (α/3π)ln(q²/m_e²c²) + ...)
  α(q=0) ≈ 1/137.036  (Thomson limit)
  α(q=m_Z) ≈ 1/128.9  (Z boson scale, ~91 GeV)

Components: e (elementary charge), ε₀ (vacuum permittivity), ℏ (reduced Planck constant), c (speed of light).
```

**B — mathematical form:**
```
ΔxΔp ≥ ℏ/2  |  ΔEΔt ≥ ℏ/2
```

## Pair 91

**A:** Von Neumann Entropy

**B:** Second Law of Thermodynamics

**Link description:** Strong subadditivity of von Neumann entropy is the quantum version of the second law — entropy cannot decrease under quantum channels, just as thermodynamic entropy cannot decrease in isolated systems.

**A — mathematical form:**
```
S(ρ) = −Tr(ρ log ρ) = −Σ_i λ_i log λ_i

where {λ_i} are eigenvalues of the density matrix ρ

For a bipartite pure state |ψ⟩_AB:
  S(ρ_A) = S(ρ_B)  (Schmidt decomposition symmetry)

Subadditivity: S(ρ_AB) ≤ S(ρ_A) + S(ρ_B)
Strong subadditivity: S(ρ_ABC) + S(ρ_B) ≤ S(ρ_AB) + S(ρ_BC)  (Lieb-Ruskai, 1973)
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 92

**A:** Fisher-Rao Metric

**B:** General Relativity — Einstein Field Equations

**Link description:** Both are unique Riemannian metrics: Fisher-Rao is the unique metric on probability space (Chentsov); the Einstein metric is the unique dynamics on spacetime (Lovelock). The structural parallel deepens in Bianconi's framework where gravity emerges from Fisher-Rao geometry.

**A — mathematical form:**
```
ds² = g_ij(θ) dθ^i dθ^j

where g_ij(θ) = E[∂_i log f(x;θ) · ∂_j log f(x;θ)] = ∫ (∂_i log f)(∂_j log f) f dx

Chentsov uniqueness: g_ij is the ONLY Riemannian metric invariant under
Markov morphisms (sufficient statistics)

Geodesic distance: d(p,q) = arccos(∫ √(p(x)q(x)) dx)  (for statistical manifolds)

Ruppeiner metric: ds² = −∂²S/∂X^i∂X^j dX^i dX^j  (Hessian of entropy)
```

**B — mathematical form:**
```
R_μν − (R/2)g_μν + Λg_μν = (8πG/c⁴)T_μν
```

## Pair 93

**A:** Bekenstein-Hawking Entropy

**B:** Von Neumann Entropy

**Link description:** [Corrected 2026-10-19, gsw-qr005-corrections-2026-10-19] Horizon entanglement entropy is cutoff- and species-dependent; it matches A/4G only after renormalising G (Susskind & Uglum 1994), fully only if gravity is wholly induced (Speculative), and needs a contact term for spin 1 (Kabat 1995). Previously: "BH entropy equals the entanglement entropy (von Neumann entropy of the reduced state) of quantum fields across the event horizon — the gravitational and quantum information descriptions are identical."

**A — mathematical form:**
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

**B — mathematical form:**
```
S(ρ) = −Tr(ρ log ρ) = −Σ_i λ_i log λ_i

where {λ_i} are eigenvalues of the density matrix ρ

For a bipartite pure state |ψ⟩_AB:
  S(ρ_A) = S(ρ_B)  (Schmidt decomposition symmetry)

Subadditivity: S(ρ_AB) ≤ S(ρ_A) + S(ρ_B)
Strong subadditivity: S(ρ_ABC) + S(ρ_B) ≤ S(ρ_AB) + S(ρ_BC)  (Lieb-Ruskai, 1973)
```

## Pair 94

**A:** Hawking Radiation

**B:** Unruh Effect

**Link description:** The Unruh effect is the flat-spacetime analog: an accelerating observer sees thermal radiation at T = ℏa/2πck_B, structurally identical to Hawking radiation via the equivalence principle. / Hawking radiation and the Unruh effect are the curved and flat spacetime instances of the same phenomenon: horizons radiate thermally. Related by the equivalence principle.

**A — mathematical form:**
```
T_H = ℏc³ / 8πGMk_B

Luminosity: L = ℏc⁶ / (15360π G²M²)

Evaporation time: t_evap = 5120πG²M³ / ℏc⁴

Entropy: S = A/4l_P² = 4πGM²k_B/ℏc

Spectrum: thermal (Planckian) at temperature T_H
```

**B — mathematical form:**
```
T_U = ℏa / 2πck_B

where:
  a = proper acceleration (m/s²)
  T_U = Unruh temperature (K)

For a = 1 m/s²: T_U ≈ 4 × 10⁻²¹ K (experimentally inaccessible)
For a = g ≈ 10 m/s²: T_U ≈ 4 × 10⁻²⁰ K

The Minkowski vacuum |0⟩_M expressed in Rindler modes:
  |0⟩_M = Π_k (1/cosh r_k) Σ_n (tanh r_k)^n |n⟩_L ⊗ |n⟩_R  (thermofield double)
```

## Pair 95

**A:** Hawking Radiation

**B:** Planck's Law of Black-Body Radiation

**Link description:** Hawking radiation has a perfect Planckian spectrum — the black hole is an ideal blackbody, connecting gravitational quantum effects to the foundational law of quantum statistical mechanics.

**A — mathematical form:**
```
T_H = ℏc³ / 8πGMk_B

Luminosity: L = ℏc⁶ / (15360π G²M²)

Evaporation time: t_evap = 5120πG²M³ / ℏc⁴

Entropy: S = A/4l_P² = 4πGM²k_B/ℏc

Spectrum: thermal (Planckian) at temperature T_H
```

**B — mathematical form:**
```
u(ν,T) = (8πhν³/c³) · 1/(e^(hν/k_BT) − 1)
```

## Pair 96

**A:** Black Hole Area Theorem

**B:** Second Law of Thermodynamics

**Link description:** The area theorem is the gravitational second law: horizon area plays the role of entropy, surface gravity plays the role of temperature. The formal analogy is exact.

**A — mathematical form:**
```
dA/dt ≥ 0  (classical, assuming null energy condition)

Merger bound: A_final ≥ A_1 + A_2

Generalised second law: d(A/4l_P² + S_outside)/dt ≥ 0
  (Bekenstein, 1972 — holds even with quantum effects)

Four laws of black hole mechanics:
  0th: surface gravity κ is constant (↔ zeroth law, T constant)
  1st: dM = (κ/8πG)dA + ΩdJ + ΦdQ  (↔ dE = TdS + work)
  2nd: dA ≥ 0  (↔ dS ≥ 0)
  3rd: κ → 0 unattainable  (↔ T → 0 unattainable)
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 97

**A:** Black Hole Area Theorem

**B:** Mutual Information and Data Processing Inequality

**Link description:** Both are monotonicity/irreversibility statements: the DPI says information processing only destroys information; the area theorem says gravitational processes only increase entropy.

**A — mathematical form:**
```
dA/dt ≥ 0  (classical, assuming null energy condition)

Merger bound: A_final ≥ A_1 + A_2

Generalised second law: d(A/4l_P² + S_outside)/dt ≥ 0
  (Bekenstein, 1972 — holds even with quantum effects)

Four laws of black hole mechanics:
  0th: surface gravity κ is constant (↔ zeroth law, T constant)
  1st: dM = (κ/8πG)dA + ΩdJ + ΦdQ  (↔ dE = TdS + work)
  2nd: dA ≥ 0  (↔ dS ≥ 0)
  3rd: κ → 0 unattainable  (↔ T → 0 unattainable)
```

**B — mathematical form:**
```
I(X;Y) = H(X) − H(X|Y) = H(Y) − H(Y|X) = H(X) + H(Y) − H(X,Y)
I(X;Y) = D_KL(P(X,Y) || P(X)P(Y)) ≥ 0
DPI: X → Y → Z ⟹ I(X;Z) ≤ I(X;Y) ≤ H(X)
Sufficiency: I(X;Z) = I(X;Y) iff Z is a sufficient statistic for X given Y
```

## Pair 98

**A:** Sakharov Induced Gravity

**B:** Jacobson's Thermodynamic Derivation of Einstein Equations

**Link description:** Both derive gravity from underlying microscopic physics: Sakharov from quantum vacuum fluctuations, Jacobson from horizon thermodynamics. The modern connection is through entanglement entropy.

**A — mathematical form:**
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

**B — mathematical form:**
```
Clausius relation: δQ = T dS

Inputs:
  T = ℏa/2πck_B  (Unruh temperature)
  dS = η dA = (1/4l_P²) dA  (entropy-area proportionality)
  δQ = T_ab k^a dΣ^b  (heat flux through horizon, via Raychaudhuri)

Output:
  R_ab − ½g_ab R + Λg_ab = (8πG/c⁴) T_ab  (Einstein field equations)

The cosmological constant Λ appears as an integration constant.
```

## Pair 99

**A:** Equivalence Principle

**B:** Newton's Laws of Motion

**Link description:** The equivalence principle extends Newton's F = ma by identifying inertial and gravitational mass, generalising flat-space dynamics to curved spacetime.

**A — mathematical form:**
```
Weak: m_inertial = m_gravitational
  F = m_i a = m_g g  →  a = g  (universality of free fall)

Strong: In a sufficiently small region, the effects of gravity
  are indistinguishable from uniform acceleration:
  g_μν → η_μν + O(x²)  (locally flat coordinates exist)

Einstein: g_μν at any point can be transformed to η_μν;
  local physics is special-relativistic

Experimental: |m_i − m_g|/m < 10⁻¹⁵  (Eötvös-type experiments)
```

**B — mathematical form:**
```
F = 0 ⟹ v = const (1st) | F = ma (2nd) | F₁₂ = −F₂₁ (3rd). In the Lagrangian formulation these derive from the Euler–Lagrange equations applied to the kinetic Lagrangian L = T − V.
```

## Pair 100

**A:** Wilson's Renormalisation Group

**B:** Mutual Information and Data Processing Inequality

**Link description:** RG coarse-graining is information-processing: integrating out degrees of freedom is data processing that can only lose information (DPI). The RG flow IS a data-processing flow.

**A — mathematical form:**
```
RG transformation: Z' = ∫ Dφ_> exp(-S[φ_<, φ_>])
  (integrate out modes φ_> above cutoff Λ/b)

Effective action: S_eff[φ_<; Λ/b] from S[φ; Λ]

Coupling flow: g_i(μ) = g_i(μ₀) + β_i(g) ln(μ/μ₀) + ...

Fixed points: β_i(g*) = 0  (scale-invariant theories)

Critical exponents: eigenvalues of ∂β_i/∂g_j at g*
```

**B — mathematical form:**
```
I(X;Y) = H(X) − H(X|Y) = H(Y) − H(Y|X) = H(X) + H(Y) − H(X,Y)
I(X;Y) = D_KL(P(X,Y) || P(X)P(Y)) ≥ 0
DPI: X → Y → Z ⟹ I(X;Z) ≤ I(X;Y) ≤ H(X)
Sufficiency: I(X;Z) = I(X;Y) iff Z is a sufficient statistic for X given Y
```

## Pair 101

**A:** Kadanoff Block Spin Transformation

**B:** Mutual Information and Data Processing Inequality

**Link description:** Block-spin coarse-graining is a data-processing channel: each step is information-lossy, bounded by the DPI. The RG flow IS data processing on the spin configuration.

**A — mathematical form:**
```
Block spin: s'_I = sign(Σ_{i∈block I} s_i)  (majority rule)

RG map: K' = R(K)  where K = {coupling constants}

Fixed point: K* = R(K*)  (critical point)

Correlation length: ξ → ξ/b after block-spin with scale factor b
  At criticality: ξ = ∞  →  ξ/b = ∞  (self-similar)

Critical exponents from linearisation:
  R(K* + δK) ≈ K* + L·δK
  Eigenvalues of L determine critical exponents
```

**B — mathematical form:**
```
I(X;Y) = H(X) − H(X|Y) = H(Y) − H(Y|X) = H(X) + H(Y) − H(X,Y)
I(X;Y) = D_KL(P(X,Y) || P(X)P(Y)) ≥ 0
DPI: X → Y → Z ⟹ I(X;Z) ≤ I(X;Y) ≤ H(X)
Sufficiency: I(X;Z) = I(X;Y) iff Z is a sufficient statistic for X given Y
```

## Pair 102

**A:** Zamolodchikov c-Theorem

**B:** Mutual Information and Data Processing Inequality

**Link description:** Both are irreversibility/monotonicity theorems: the DPI says data processing cannot increase mutual information; the c-theorem says RG coarse-graining cannot increase degrees of freedom.

**A — mathematical form:**
```
c-function: c(g) is a function of couplings that satisfies:
  1. dc/dt ≤ 0  along RG flow (t: UV → IR)
  2. c(g*) = central charge at fixed points g*
  3. c is stationary at fixed points: ∂c/∂g_i|_{g*} = 0

For 2D CFT: c = central charge of Virasoro algebra

Monotonicity: c_UV ≥ c_IR  (strict inequality for non-trivial flow)

Strong version: c(g) = C₂(r) + 2r·C₁(r) − ¼r²·C₀(r)
  where C_n are 2-point function components at scale r
```

**B — mathematical form:**
```
I(X;Y) = H(X) − H(X|Y) = H(Y) − H(Y|X) = H(X) + H(Y) − H(X,Y)
I(X;Y) = D_KL(P(X,Y) || P(X)P(Y)) ≥ 0
DPI: X → Y → Z ⟹ I(X;Z) ≤ I(X;Y) ≤ H(X)
Sufficiency: I(X;Z) = I(X;Y) iff Z is a sufficient statistic for X given Y
```

## Pair 103

**A:** Zamolodchikov c-Theorem

**B:** Black Hole Area Theorem

**Link description:** Both are monotonicity theorems: black hole area can only increase, central charge can only decrease. Both express irreversibility — of gravitational processes and of scale coarse-graining respectively.

**A — mathematical form:**
```
c-function: c(g) is a function of couplings that satisfies:
  1. dc/dt ≤ 0  along RG flow (t: UV → IR)
  2. c(g*) = central charge at fixed points g*
  3. c is stationary at fixed points: ∂c/∂g_i|_{g*} = 0

For 2D CFT: c = central charge of Virasoro algebra

Monotonicity: c_UV ≥ c_IR  (strict inequality for non-trivial flow)

Strong version: c(g) = C₂(r) + 2r·C₁(r) − ¼r²·C₀(r)
  where C_n are 2-point function components at scale r
```

**B — mathematical form:**
```
dA/dt ≥ 0  (classical, assuming null energy condition)

Merger bound: A_final ≥ A_1 + A_2

Generalised second law: d(A/4l_P² + S_outside)/dt ≥ 0
  (Bekenstein, 1972 — holds even with quantum effects)

Four laws of black hole mechanics:
  0th: surface gravity κ is constant (↔ zeroth law, T constant)
  1st: dM = (κ/8πG)dA + ΩdJ + ΦdQ  (↔ dE = TdS + work)
  2nd: dA ≥ 0  (↔ dS ≥ 0)
  3rd: κ → 0 unattainable  (↔ T → 0 unattainable)
```

## Pair 104

**A:** a-Theorem (4D)

**B:** Second Law of Thermodynamics

**Link description:** Both are irreversibility statements: the second law says entropy increases in thermodynamic processes; the a-theorem says the a-function decreases (degrees of freedom are lost) in RG flow.

**A — mathematical form:**
```
a-anomaly coefficient: appears in the trace anomaly
  ⟨T^μ_μ⟩ = a E₄ − c W²_{μνρσ} + ...

where:
  E₄ = Euler density in 4D
  W_{μνρσ} = Weyl tensor

Monotonicity: a_UV ≥ a_IR  (strict for non-trivial flow)

Free field values:
  Real scalar: a = 1/360  (per field)
  Weyl fermion: a = 11/720  (per field)
  Vector: a = 31/180  (per field)
```

**B — mathematical form:**
```
ΔS ≥ 0  (isolated system)  |  S = k_B ln Ω  (Boltzmann form)  |  dS = δQ_rev / T
```

## Pair 105

**A:** HB09: Generalised Second Law

**B:** Jarzynski Equality

**Link description:** GSL irreversibility (dS_total ≥ 0) is the gravitational analog of the Jarzynski dissipation bound (⟨W_diss⟩ ≥ 0); both trace to KL divergence non-negativity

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

## Pair 106

**A:** HB09: Generalised Second Law

**B:** Kullback-Leibler Divergence

**Link description:** [Corrected 2026-10-19, gsw-qr005-corrections-2026-10-19] Analogy only: the GSL proofs use monotonicity of quantum relative entropy on the horizon (Wall 2012), not a classical forward/reverse KL divergence. Previously: "KL divergence non-negativity D_KL ≥ 0 is the shared information-theoretic root of both the GSL and the Jarzynski/Crooks fluctuation theorem inequalities"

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

## Pair 107

**A:** GT07: Non-Equilibrium Spacetime Thermodynamics

**B:** Jarzynski Equality

**Link description:** Gravitational entropy production σ ≥ 0 is the spacetime analog of Jarzynski dissipated work W_diss ≥ 0; both reduce to equilibrium identity at σ = W_diss = 0

**A — mathematical form:**
```
Non-equilibrium spacetime thermodynamics:
  δQ = T(dS − σ)

where:
  δQ = heat flux through the local Rindler horizon
  T  = Unruh temperature = ℏa/2πck_B
  dS = horizon entropy change
  σ  ≥ 0  = internal entropy production rate (from horizon shear)

Raychaudhuri equation (governs σ):
  dθ/dλ = −(1/2)θ² − σ_μν σ^μν + ω_μν ω^μν − R_μν k^μ k^ν
  (shear tensor σ_μν terms are entropy-producing)

Equilibrium limit (σ = 0) → Jacobson 1995:
  δQ = TdS → G_μν + Λg_μν = 8πG T_μν  (Einstein equations)

Non-equilibrium analog structure:
  σ ≥ 0  ↔  W_diss = ⟨W⟩ − ΔF ≥ 0  (Jarzynski)
  σ ≥ 0  ↔  s_tot = log[P_F/P_R] ≥ 0 on average (Seifert)
  σ = 0  ↔  reversible quasi-static process (Clausius)

> **CORRECTION 2026-10-19 (`gsw-qr005-corrections-2026-10-19`).** σ ≥ 0 (entropy production) and σ_μν (shear) are different quantities; EGJ write entropy production as d_iS. In f(R) it comes from the expans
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

## Pair 108

**A:** GT07: Non-Equilibrium Spacetime Thermodynamics

**B:** Crooks Fluctuation Theorem

**Link description:** A quantum gravitational Crooks-type fluctuation theorem for σ would be the gravitational counterpart of Crooks' P_F/P_R = e^{β(W-ΔF)}

**A — mathematical form:**
```
Non-equilibrium spacetime thermodynamics:
  δQ = T(dS − σ)

where:
  δQ = heat flux through the local Rindler horizon
  T  = Unruh temperature = ℏa/2πck_B
  dS = horizon entropy change
  σ  ≥ 0  = internal entropy production rate (from horizon shear)

Raychaudhuri equation (governs σ):
  dθ/dλ = −(1/2)θ² − σ_μν σ^μν + ω_μν ω^μν − R_μν k^μ k^ν
  (shear tensor σ_μν terms are entropy-producing)

Equilibrium limit (σ = 0) → Jacobson 1995:
  δQ = TdS → G_μν + Λg_μν = 8πG T_μν  (Einstein equations)

Non-equilibrium analog structure:
  σ ≥ 0  ↔  W_diss = ⟨W⟩ − ΔF ≥ 0  (Jarzynski)
  σ ≥ 0  ↔  s_tot = log[P_F/P_R] ≥ 0 on average (Seifert)
  σ = 0  ↔  reversible quasi-static process (Clausius)

> **CORRECTION 2026-10-19 (`gsw-qr005-corrections-2026-10-19`).** σ ≥ 0 (entropy production) and σ_μν (shear) are different quantities; EGJ write entropy production as d_iS. In f(R) it comes from the expans
```

**B — mathematical form:**
```
P_F(W) / P_R(−W) = e^{(W − ΔF)/k_BT}

where:
  P_F(W) = probability of work W in forward process
  P_R(−W) = probability of work −W in reverse process
  ΔF = free energy difference

Crossing point: P_F(W*) = P_R(−W*)  when W* = ΔF
  (the crossing point of forward and reverse work distributions
   directly gives the free energy difference)

Second law from Crooks:
  ∫ P_F(W) e^{−W/kT} dW = e^{−ΔF/kT}  (Jarzynski equality)
```

## Pair 109

**A:** GT07: Non-Equilibrium Spacetime Thermodynamics

**B:** IT06: Seifert Stochastic Thermodynamics

**Link description:** Gravitational entropy production σ is the spacetime analog of Seifert's trajectory entropy production s_tot = log[P_F/P_R] / Seifert's s_tot = log[P_F/P_R] is the stochastic analog of Chirco's gravitational entropy production σ; both are non-equilibrium corrections to equilibrium identities

**A — mathematical form:**
```
Non-equilibrium spacetime thermodynamics:
  δQ = T(dS − σ)

where:
  δQ = heat flux through the local Rindler horizon
  T  = Unruh temperature = ℏa/2πck_B
  dS = horizon entropy change
  σ  ≥ 0  = internal entropy production rate (from horizon shear)

Raychaudhuri equation (governs σ):
  dθ/dλ = −(1/2)θ² − σ_μν σ^μν + ω_μν ω^μν − R_μν k^μ k^ν
  (shear tensor σ_μν terms are entropy-producing)

Equilibrium limit (σ = 0) → Jacobson 1995:
  δQ = TdS → G_μν + Λg_μν = 8πG T_μν  (Einstein equations)

Non-equilibrium analog structure:
  σ ≥ 0  ↔  W_diss = ⟨W⟩ − ΔF ≥ 0  (Jarzynski)
  σ ≥ 0  ↔  s_tot = log[P_F/P_R] ≥ 0 on average (Seifert)
  σ = 0  ↔  reversible quasi-static process (Clausius)

> **CORRECTION 2026-10-19 (`gsw-qr005-corrections-2026-10-19`).** σ ≥ 0 (entropy production) and σ_μν (shear) are different quantities; EGJ write entropy production as d_iS. In f(R) it comes from the expans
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

## Pair 110

**A:** GT09: Choptuik Critical Collapse

**B:** D2: Feigenbaum Universality

**Link description:** Both exhibit universal scaling exponents at critical thresholds; Choptuik gamma is the gravitational analog of Feigenbaum delta

**A — mathematical form:**
```
Type II critical collapse (massless scalar field):
  M ~ |p - p*|^gamma
  gamma = 0.374 +/- 0.001 (massless scalar)
  gamma = 0.356 +/- 0.001 (radiation fluid)
  gamma = 0.119 +/- 0.001 (axion/massive scalar)

Discrete self-similarity:
  Z(r, t) = Z(e^Delta r, e^Delta t)
  Delta = 3.44 (massless scalar)

Critical solution structure:
  One unstable mode (Lyapunov exponent lambda_1 > 0)
  All other modes stable (lambda_i < 0 for i > 1)
  gamma = 1/lambda_1 (universal exponent = inverse of unstable eigenvalue)

Type I critical collapse:
  M jumps from 0 to M_min > 0 at p = p*
  Critical solution is a static or oscillating star (not self-similar)
  Scaling: lifetime ~ -gamma * ln|p - p*|
```

**B — mathematical form:**
```
$$\frac{a_n - a_{n-1}}{a_{n+1} - a_n} \to \delta \approx 4.669201...$$

$$\frac{d_n}{d_{n+1}} \to \alpha \approx 2.502907...$$

where $a_n$ is the parameter value at the $n$-th period-doubling bifurcation, $\delta$ is the ratio of successive bifurcation intervals, and $\alpha$ is the scaling factor for the distance between closest approaches in phase space.
```

## Pair 111

**A:** GT10: Jacobson Entanglement Equilibrium

**B:** GT07: Non-Equilibrium Spacetime Thermodynamics

**Link description:** Both upgrade Jacobson 1995 (GT01) in different directions: GT07 extends to non-equilibrium (entropy production sigma >= 0), GT10 extends to quantum entanglement (delta_S_EE|_V = 0). Non-equilibrium spacetime thermodynamics can be recast as departure from entanglement equilibrium

**A — mathematical form:**
```
Entanglement entropy decomposition in geodesic ball B:
  S_EE(B) = S_area + S_bulk
  S_area = (A/4G)(1 + delta_A/A)
  S_bulk = <K>  (expectation of modular Hamiltonian)

Stationarity condition (maximal entanglement at fixed volume):
  delta_S_EE|_V = 0  for all geodesic balls B

Expanded:
  delta<T_ab> k^a k^b = (1/8*pi*G) G_ab k^a k^b
  for all null vectors k^a

This IS the Einstein equation:
  G_ab + Lambda*g_ab = 8*pi*G * T_ab

Relationship to GT01 (Jacobson 1995):
  GT01: delta_Q = T*dS on Rindler horizons => Einstein equation
  GT10: delta_S_EE|_V = 0 in geodesic balls => Einstein equation
  GT10 is the quantum-informatic generalization of GT01

> **CORRECTION 2026-10-19 (`gsw-qr005-corrections-2026-10-19`).** (1) 'This IS the Einstein equation' needs its scope. Jacobson's result (his Eq. 26) is G_ab + Λg_ab = (2π/ħη)δ⟨T_ab⟩: the semiclassical equation, sourced by the expectation va
```

**B — mathematical form:**
```
Non-equilibrium spacetime thermodynamics:
  δQ = T(dS − σ)

where:
  δQ = heat flux through the local Rindler horizon
  T  = Unruh temperature = ℏa/2πck_B
  dS = horizon entropy change
  σ  ≥ 0  = internal entropy production rate (from horizon shear)

Raychaudhuri equation (governs σ):
  dθ/dλ = −(1/2)θ² − σ_μν σ^μν + ω_μν ω^μν − R_μν k^μ k^ν
  (shear tensor σ_μν terms are entropy-producing)

Equilibrium limit (σ = 0) → Jacobson 1995:
  δQ = TdS → G_μν + Λg_μν = 8πG T_μν  (Einstein equations)

Non-equilibrium analog structure:
  σ ≥ 0  ↔  W_diss = ⟨W⟩ − ΔF ≥ 0  (Jarzynski)
  σ ≥ 0  ↔  s_tot = log[P_F/P_R] ≥ 0 on average (Seifert)
  σ = 0  ↔  reversible quasi-static process (Clausius)

> **CORRECTION 2026-10-19 (`gsw-qr005-corrections-2026-10-19`).** σ ≥ 0 (entropy production) and σ_μν (shear) are different quantities; EGJ write entropy production as d_iS. In f(R) it comes from the expans
```

## Pair 112

**A:** EWS7: Covariance-Eigenvalue and Dominant-Mode Early-Warning Indicators (Held & Kleinen 2004; Brock & Carpenter 2006; Chen et al. 2012, 2019)

**B:** STAT5: Correlation-Matrix Spectra at Criticality (Vinayak et al. 2014; Borgs–Chayes 1996)

**Link description:** Both read the eigenvalues of a correlation/covariance matrix near a transition: STAT5 at an equilibrium critical point (rank law), EWS7 in a time series approaching a bifurcation (dominant-mode growth).

**A — mathematical form:**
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

**B — mathematical form:**
```
Vinayak et al. 2014:
  C_{n,m} ≈ c / |n − m|^θ,   1 ≪ |n − m| ≪ L          (Eq. 1; 2D Ising at T_c: θ = 1/4)
  λ^{(k)} ≈ c′_d / |k|^{d−θ}                           (Eq. 4)
  λ_j ≈ c_d / j^ζ,   ζ = (d − θ)/d,   1 ≪ j ≪ N = L^d    (Eq. 5; 2D Ising: ζ = 7/8; measured 0.8504 at L = 192)

Borgs & Chayes 1996:
  G^{mn}(x − y) = ⟨qδ(σ_x, m) qδ(σ_y, n)⟩ − ⟨qδ(σ_x, m)⟩⟨qδ(σ_y, n)⟩
  disordered: G^{mn}_free = (qδ(m,n) − 1) τ_free(x − y)     (τ_free = FK connectivity)
  ordered eigenvalues: G^{(1)}_wir = qτ^fin_wir + q(q−1)C_wir;  G^{(2)}_wir = qτ^fin_wir  ((q−2)-fold)
  d = 2:  ξ^{(2)}_wir(β) = ½ ξ_free(β*)  for β ≥ β_o
```

## Pair 113

**A:** NE09: Thermodynamic Uncertainty Relation — Scope and Violations (Barato & Seifert 2015; Gingrich et al. 2016)

**B:** Fluctuation-Dissipation Theorem

**Link description:** Near equilibrium, current fluctuations are Gaussian with variance set by dissipation; the TUR extends a linear-response-like bound far from equilibrium.

**A — mathematical form:**
```
TUR:  [Var(J_τ) / ⟨J_τ⟩²] · Σ_τ ≥ 2 k_B      (Σ_τ = total entropy produced in time τ)
Cost form (Barato & Seifert 2015):  cost ≥ 2 k_BT / ε²,  ε = relative uncertainty of the output
Quality factor:  Q ≡ Σ · Var(J)/⟨J⟩² ≥ 2 k_B
Valid: continuous-time Markov jump / overdamped diffusion, NESS, time-independent time-symmetric driving
Violated: inertia (Pietzonka 2022), time-dependent driving, magnetic fields, quantum transport, discrete time
```

**B — mathematical form:**
```
Classical FDT (Kubo):
  χ''(ω) = (ω/2k_BT) S(ω)

where:
  χ''(ω) = dissipative (imaginary) part of the response function
  S(ω) = spectral density of equilibrium fluctuations

Einstein relation: D = k_BT / γ  (diffusion = thermal energy / drag)

Nyquist formula: ⟨V²⟩ = 4k_BT R Δf  (voltage noise from resistance)

Quantum FDT:
  χ''(ω) = (1/2ℏ) tanh(ℏω/2k_BT) S(ω)
```

## Pair 114

**A:** BIO21: Energy Cost of Sensing and Adaptation (Lan et al. 2012; Govern & ten Wolde 2014)

**B:** NE09: Thermodynamic Uncertainty Relation — Scope and Violations (Barato & Seifert 2015; Gingrich et al. 2016)

**Link description:** Both are precision-dissipation trade-offs; the ESA relation is model-specific, not a theorem like the TUR.

**A — mathematical form:**
```
Energy–speed–accuracy (Lan et al. 2012, Eq. 7):  Ẇ ≈ (c₀ σ_a²) · ω_m · ln(ε₀ / ε)
  equivalently ε ≈ ε₀ exp(−α ΔW) below a critical ΔW_c (ΔW = dissipation per methylation time)
E. coli: ~3 × 10⁴ kT/s ≈ 10³ ATP/s for ~10⁴ receptors, adaptation time ~10 s
Sartori et al. 2014: cost ≥ new information written; E. coli ≈ 2× the minimum
Govern & ten Wolde 2014: beating the equilibrium receptor limit needs ≳ 1 kT per receptor
```

**B — mathematical form:**
```
TUR:  [Var(J_τ) / ⟨J_τ⟩²] · Σ_τ ≥ 2 k_B      (Σ_τ = total entropy produced in time τ)
Cost form (Barato & Seifert 2015):  cost ≥ 2 k_BT / ε²,  ε = relative uncertainty of the output
Quality factor:  Q ≡ Σ · Var(J)/⟨J⟩² ≥ 2 k_B
Valid: continuous-time Markov jump / overdamped diffusion, NESS, time-independent time-symmetric driving
Violated: inertia (Pietzonka 2022), time-dependent driving, magnetic fields, quantum transport, discrete time
```

## Pair 115

**A:** BIO27: The Marginal Value Theorem — When to Stop Exploiting a Diminishing Resource (Charnov 1976)

**B:** BIO26: Growth as a Surface-Gain / Volume-Upkeep Balance (Pütter 1920; von Bertalanffy 1941, 1957)

**Link description:** Both stop where gain meets cost: BIO26 for body size (gain vs upkeep), BIO27 for a decision (marginal gain vs opportunity cost). Added by gsw-growth-balance-mvt-2026-12-14.

**A — mathematical form:**
```
Patch gain function g(t), increasing and concave (diminishing returns); mean travel time τ between patches.
  long-run rate  R(t) = g(t) / (t + τ)
  optimal residence time t*:  g′(t*) = R* = g(t*) / (t* + τ)
Geometrically: t* is where the line from (−τ, 0) is tangent to g(t).
```

**B — mathematical form:**
```
General balance (Karkach 2006, Eq. 19):
  dM/dt = η·M^m − κ·M^n      (η: anabolism constant; κ: catabolism constant)

Surface-law case, n = 1, m = 2/3:
  dM/dt = η·M^(2/3) − κ·M
  asymptotic size  M_max = (η/κ)^(1/(1−m)) = (η/κ)³
  at M_max:  surface/volume ∝ M_max^(−1/3) = κ/η   (upkeep ÷ gain)

Solution for n = 1 (Karkach 2006, Eq. 20):
  M(t) = { η/κ − [η/κ − M₀^(1−m)] · e^(−(1−m)κt) }^(1/(1−m))
```

