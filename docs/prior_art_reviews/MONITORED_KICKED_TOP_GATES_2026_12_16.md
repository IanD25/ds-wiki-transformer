# How much continuous measurement makes a quantum kicked top classically chaotic: gates (2026-12-16)

**Mode A, gate pass.** Candidate #6 of the owner's private scoping report "Open questions for home computation" (2026-12-16). Owner request: "Gate the next one". Not logged as a QR.

## 1. The question, in plain words

A large quantum spin, kicked periodically, should behave like a classical chaotic top only if it is also being watched (continuously measured). How much watching does that take, at what spin size, and is the chaos you then see real or only measurement noise?

**The proposed home project:** simulate the continuously measured kicked top (stochastic Schrödinger equation) for spin j = 10–2,000 at varying measurement strength and efficiency; map the plane of size against measurement strength by where the trajectory Lyapunov exponent reaches the classical value; add a noise-only control in a classically regular regime.

The scoping report itself flagged this as the candidate with the **highest risk that the core result already exists** (2000–2018, the Habib, Jacobs, Pattanayak and Deutsch groups).

## 2. Gate 1: prior art

**The search** (2026-12-16): four web searches (two extended) and two arXiv API queries. All sources read at abstract level; the Pokharel and kicked-rotor citations checked on Crossref.

**Answered.** The framework, the boundary, the noise question and the efficiency question have all been done, on the kicked rotor, the Duffing oscillator, a driven double well and coupled spin–motion systems; and the kicked top itself has been studied under measurement and feedback in 2026.

| Source | What it shows |
|---|---|
| Bhattacharya, Habib & Jacobs, *PRL* 85, 4852 (2000), quant-ph/9906092 | States the conditions under which a continuously measured system becomes indistinguishable from the classical one. Even in a chaotic system the conditioned state stays localised and follows a trajectory with the **classical Lyapunov exponent**. |
| Bhattacharya, Habib & Jacobs, *PRA* 67, 042103 (2003), quant-ph/0211036 | The quantum-to-classical transition worked through in detail: classical motion emerges once the measurement is strong enough to localise the state and weak enough that back-action noise is negligible. That window, which opens as the action grows relative to ħ, **is the boundary the home project would map.** |
| Bhattacharya, Habib, Jacobs & Shizume, *PRA* 65, 032115 (2002), quant-ph/0105086 | The same transition in the kicked rotor: fix the measurement disturbance, make the system more macroscopic, and watch it move from quantum to classical, with distinctive behaviour in between. |
| Ghose, Alsing, Deutsch, Bhattacharya, Habib & Jacobs, *PRA* 67, 052102 (2003) and *PRA* 69, 052116 (2004) | Spin coupled to motion: classical dynamics emerges only when **both** actions are large compared with ħ (no mixed quantum–classical regime for spin ½). In the large-spin limit the Lyapunov exponent computed from measured quantum trajectories **agrees with the classical value**. |
| Habib, Jacobs & Shizume, *PRL* 96, 010403 (2006), quant-ph/0412159 | Continuously observed systems far from any classical limit can still have a positive Lyapunov exponent: chaos appears as measurement strength increases. |
| Finn, Jacobs & Sundaram, *PRL* 102, 119401 (2009), arXiv:0903.3417 | A comment showing that one claimed case of "chaos induced by quantum effects" lacked a Lyapunov calculation; computing it threw "considerable doubt" on the claim. This is the fitting-window trap the scoping report cites. |
| Pokharel et al., *Sci. Rep.* 8, 2108 (2018), arXiv:1604.02743 | **A map** of chaos (Lyapunov exponent) and "dynamical complexity" against effective ħ and environment coupling Γ, for a driven double well, using stochastic Schrödinger equations, semiclassics and the classical limit. Finds regimes where the quantum system is chaotic but the classical limit is not. |
| Eastman, Hope & Carvalho, *Sci. Rep.* 7, 44684 (2017), arXiv:1604.03494 | In the region between deep-quantum and classical, the **monitoring scheme** controls whether chaos emerges or is suppressed. |
| Ralph, Jacobs & Everitt, *PRA* 95, 012135 (2017), arXiv:1609.07338 | Duffing oscillator: the positive Lyapunov exponent is resolvable from observed trajectories at **efficiency as low as 20%**, robust to highly mixed states. Notes it has never been observed directly in an experiment. |
| Prasad, Chakraborty, Iadecola, Kulkarni, Pixley & Ganeshan, arXiv:2604.19874 (Apr 2026, preprint) | **The kicked top itself**, spin S = 16 to 4,096, under measurement and stochastic feedback, comparing full quantum, truncated-Wigner semiclassics and classical dynamics. Low moments are semiclassical; higher moments differ, most at the control transition. Feedback control rather than an efficiency sweep. |
| Liu, Zheng & García-García, arXiv:2602.02750 (Feb 2026, preprint) | Many-body (SYK) case: monitoring can induce or enhance chaos, with re-entrant Lyapunov behaviour. |

## 3. Gate 2: worth asking

1. **Is the remaining gap real?** Only as "the same map for one more model". The kicked top is a standard model, but the physics of the boundary (the localisation–back-action window, set by action relative to ħ and by measurement strength) is general and was worked out analytically in 2000–2003. A kicked-top map would most likely reproduce what those inequalities predict. That is a re-application, not a new question.
2. **Is the noise-control question open?** No. Comparing measured quantum trajectories with the same classical system driven by the same noise is the standard check in this literature (it is how the 2000 paper's exponents were matched), and Ralph et al. settle the efficiency question.
3. **What is genuinely open?** Seeing a positive Lyapunov exponent in an experiment on measured trajectories (Ralph et al. 2017). That needs a laboratory, not a laptop.
4. **Value to the owner.** The literature already answers his intuitive question well, and in plain terms: a quantum system behaves like a classical chaotic one when it is (a) big compared with ħ and (b) continuously coupled to something that records it, strongly enough to keep it localised but gently enough not to shake it. Far from the classical limit, measurement can even create chaos the classical system lacks. That is worth reading, not re-computing.
5. **Drift risk: medium-high.** "Watching makes the world classical" invites observer or consciousness readings. Here "measurement" is any physical coupling that leaves a record (an environment counts), and the classical limit needs both large action and that coupling. Decoherence is not collapse.

## 4. Verdict

**FOLD (`answered`).** The boundary the project would map is the localisation–back-action window derived by Bhattacharya, Habib & Jacobs (2000, 2003); the Lyapunov exponent's convergence to the classical value at large spin is shown (Ghose et al. 2004); chaos far from the classical limit (Habib et al. 2006), a full map against ħ and environment coupling (Pokharel et al. 2018), the monitoring-scheme dependence (Eastman et al. 2017) and the low-efficiency case (Ralph et al. 2017) are all published; and the kicked top itself has a 2026 monitored-dynamics study across S = 16–4,096. No in-house residue; the open part is experimental.

**Labels:** all sources at abstract level; the verdict is Supported. No wiki entries are affected and no labels change. The owner may want a plain-language reading note on this cluster, since it is the literature's answer to "how one definite world emerges" in its operational form.
