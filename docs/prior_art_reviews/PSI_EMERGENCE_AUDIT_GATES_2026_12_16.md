# Auditing the Rosas–Mediano emergence criterion Ψ: gates (2026-12-16)

**Owner request:** "Gate emergence audit". The source is candidate #1 of the private scoping report *Open questions for home computation* (2026-12-16).

This is Mode A and read-only: nothing was written to the wiki databases. One in-house closed-form check with a simulation cross-check was run in the console; no script was saved and nothing was pre-registered (§3.1).

## 1. The question, in plain words

When the Rosas–Mediano criterion Ψ labels a flock or a brain signal "emergent", is it detecting anything beyond "the group's average predicts its own future better than any single part does"?

For a chosen whole-system feature V (say, the flock's average heading):
- Ψ = (how well V now predicts V next) − (the sum over parts of how well each part now predicts V next).
- The original paper says Ψ > 0 is enough to call V causally emergent (Rosas et al. 2020, Proposition 1).

The scoping report predicted in advance that Ψ would turn out to be "mostly relabelled autocorrelation plus a size penalty" (Speculative).

## 2. Gate 1: prior art

**Searches.** Five web searches, four of them extended:
- critiques and false positives of Ψ;
- Ψ on independent autoregressive parts;
- Barnett and Seth's dynamical independence vs Ψ;
- whole-minus-sum measures on independent noise and surrogate tests;
- synergy for a sum of independent Gaussian sources (Barrett 2015).

Full texts were downloaded from arXiv and read at the passages cited.

| Source | What it shows | Read |
|---|---|---|
| Rosas, Mediano, Jensen, Seth, Barrett, Carhart-Harris & Bor 2020, *PLoS Comput. Biol.* 16:e1008289 (arXiv:2004.08220) | Ψ > 0 is a *sufficient* criterion. The practical criteria are "vulnerable to misdetections (i.e. false negatives)" because redundancy is double-counted. A negative Ψ is "inconclusive". No false-positive case is discussed | full text, relevant sections |
| Mediano, Rosas, Luppi, Jensen, Seth, Barrett, Carhart-Harris & Bor 2022, *Phil. Trans. R. Soc. A* (arXiv:2111.06518) | Review. Limitations discussed: Granger vs interventionist readings, and lack of invariance under coordinate changes. No null-model discussion found | full text, keyword search |
| **Liardi, Sas, Blackburne, Knottenbelt, Mediano & Jensen 2025** (arXiv:2504.10372) | **Direct prior art.** Analytic treatment of coupled random walkers with Gaussian noise. The centre of mass of **non-interacting** walkers has Ψ > 0 and Γ = 0, which passes the criterion for "causal decoupling". Ψ **falls** as coupling is switched on. In the authors' words, the centre of mass "is not emergent in any sense that involves higher-order interactions, as there are none"; Ψ reflects "statistical autonomy"; its magnitude "is not by itself indicative of the 'amount' of emergence". A measure sensitive only to higher-order mechanisms is left as "a nuanced open problem" | full text, §IV and §V C |
| Sas, Rosas, Rajpal, Bor, Jensen & Mediano 2025 (arXiv:2601.00013) | Improved estimators correct the double-counted redundancy and so raise Ψ. They are applied to boids and fish schools, with no null model, surrogate or independent-parts control | full text, keyword search |
| Riedl & Rosas 2026, NeurIPS (arXiv:2610.28479) | Argues for information decomposition as the criterion for emergence claims in AI. Search summary: "a positive Ψ with a vanishing sum term reflects the macro, not synergy" | abstract + search summary |
| Faes et al. 2025 (arXiv:2502.00945); Franzone et al. 2026 (arXiv:2612.08329) | VAR-based synergy/redundancy emergence measures for physiological networks, tested with surrogates | abstracts |
| Barrett 2015, *PRE* 91:052802 (arXiv:1411.2832) | For Gaussian systems, many decompositions reduce to the minimum-mutual-information form. Synergy then arises when independent sources jointly predict a target | search summary |

**Verdict: ANSWERED by the method's own group.** The audit's core hypothesis has been published, with no interactions in the system, by Liardi et al. 2025, whose co-authors include Mediano and Jensen. The hypothesis is that Ψ comes out positive and reflects persistence ("autonomy") rather than interaction. Their result is even stronger than the scoping prediction: interactions *lower* Ψ in their model.

## 3. Gate 2: worth asking

### 3.1 Triviality: yes (in-house closed form, consistent with Liardi 2025)

Take n completely independent noisy parts, each with lag-1 autocorrelation a (stationary AR(1)), and let V be their average. For Gaussian variables:
- I(V_t; V_{t+1}) = −½ ln(1 − a²);
- each I(X_t^j; V_{t+1}) = −½ ln(1 − a²/n).

So Ψ = −½ ln(1 − a²) + (n/2) ln(1 − a²/n). This is positive for every n ≥ 2, because −ln(1 − x) is convex, so n copies of its value at x/n add up to less than its value at x. As n grows, Ψ tends to −½ ln(1 − a²) − a²/2, **a function of the autocorrelation alone**.

| a | n = 2 | n = 10 | n = 1000 |
|---|---|---|---|
| 0.3 | 0.0011 | 0.0020 | 0.0022 |
| 0.6 | 0.0247 | 0.0398 | 0.0431 |
| 0.9 | 0.3112 | 0.4080 | 0.4252 |

Values are in nats. A simulation at n = 10, a = 0.6 (200,000 steps) gave 0.0402, against 0.0398 analytically.

This is the stationary version of Liardi's random-walk result: Ψ > 0 for averages of unrelated noise, with a size set by persistence. Tags: `trivial-from-known-result`, `answer-forced-by-definition`. The latter is the "definition-contains-baseline" pattern the scoping notes proposed: the first term of Ψ *is* the macro's autocorrelation information.

### 3.2 Absence: why has nobody published an audit of the applications?

Within the framework, positive Ψ from autonomy is not a false positive. "Causal decoupling" is meant to include "a life of its own" (Rosas 2020, §II C; Liardi 2025, §V C). So the authors frame the issue as one of interpretation (do not read Ψ's size as an amount, or as mechanism), not as an error. The dispute is partly definitional: whether a persistent average of unrelated noise *should* count as emergent.

### 3.3 Obvious or erroneous

- **Obvious:** once the Gaussian formula is written down, yes. A five-minute derivation.
- **Erroneous in use:** applications that read a positive or larger Ψ as evidence of higher-order interaction risk exactly the error Liardi warns about. Sas 2025 and the boids, fish and brain applications report Ψ without an independent-parts or surrogate baseline (search-level finding).

### 3.4 The expert view

The method's authors already state the limitation. They call a mechanism-sensitive measure an open problem.

### 3.5 Should it be asked?

- **The audit as framed:** no. It is answered.
- **A narrow residue:** in the published applications (Reynolds boids; Sas 2025's fish schools), how much of Ψ survives subtracting its value on surrogates? The surrogates would be independent parts with each part's own autocorrelation kept and cross-links destroyed.
  - This is cheap (a weekend), falsifiable, and matches QR-006b's method.
  - Liardi's model suggests the excess may be *negative* for genuinely interacting systems, which would be a striking plain-language result.
  - Two limits: it would only quantify the autonomy share the authors already acknowledge, and what counts as "emergence" stays a definitional choice. An extension of Liardi 2025; their group may already be doing it.

## 4. Verdict

**FOLD** (`trivial-from-known-result`, `answer-forced-by-definition`), anchored on Liardi et al. 2025.

- **What it settles:** a positive Ψ can come entirely from persistence. The average of unrelated noisy parts scores Ψ > 0, by an amount fixed by its autocorrelation, and coupling the parts can *lower* Ψ.
- **Labels:** Established for linear Gaussian systems (closed form here; random walkers in Liardi 2025). How much of Ψ in published real-system applications is persistence: not tested; Speculative.
- **Residue:** the surrogate-subtracted Ψ for boids and fish schools (§3.5). RE-SCOPE-able as a small optional project; not started; owner's call.
- **Proposed pattern tag** `definition-contains-baseline`: recorded as a proposal only, not added to the catalog.

**For the owner's record.** This is the fourth time an information measure has reduced to a simpler statistic: the Fisher index to variance, lagged MI to autocorrelation, LZ to rank autocorrelation, and now Ψ to autocorrelation plus a size term. This time the method's own authors had already said so.
