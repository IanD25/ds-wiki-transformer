# AI-produced proofs, 2026: status check and fold-in proposal (2026-11-23)

**Mode A** (curation). **Nothing has been written to the wiki yet.** This report is the proposal; every change in §5 waits for owner approval.
**Proposed audit_ref:** `gsw-ai-proofs-2026-11-23`.
**Conflict of interest:** this pass was run by Claude, the model credited in the headline claim. For that reason the confidence calls below rest on checks run by people outside Anthropic (§1.3), not on Anthropic's statements. One of those checks (Sutherland) was itself run with Claude Code.

---

## 0. Bottom line

- **"The Riemann Hypothesis was proven" goes slightly further than the evidence.** On 20 Nov 2026 Levent Alpöge (Anthropic) *claimed* a proof, found with Claude, of RH and of GRH for Dirichlet L-functions. The claim comes as a ~17-million-line Lean formalisation with no human-readable proof.
  - The formal check is unusually strong. Several independent kernels accept it, and the formal statement is Mathlib's own `RiemannHypothesis`.
  - No human yet understands the argument; Alpöge says so himself. It has not been peer-reviewed, and Clay has not ruled.
  - **Proposed label: Supported**, with explicit triggers for promotion (§1.5).
- **Three other 2026 AI results touch the wiki:**
  - the ⅔-simple-zeros theorem (August), which bears on MATH6;
  - OpenAI's forced Navier–Stokes blow-up claim (September), which makes FM1's "unsolved as of 2024" out of date;
  - the 3-D Jacobian-conjecture counterexample (July), which I checked in-house.
- **The Erdős-problem wave** (dozens of AI solutions, December 2025 to June 2026) is outside the wiki's scope problem by problem. It is relevant as *evidence about how machine proofs should be weighed*, which suits one method entry (§5d).

## 1. Riemann Hypothesis (Alpöge, with Claude, 20 Nov 2026)

### 1.1 What was released (primary: `alpo.ge/remark.pdf`, read in full via pdftotext)
- A four-page informal note, plus Lean source in 14 parts (`alpo.ge/lean.tar.gz.part01…14`). No arXiv posting, no paper.
- The note claims RH and, "the method easily extends", GRH. It expects the *Extended* RH (Dedekind zeta functions) "with more time", so that is **not** claimed as done.
- **Method, as the note sketches it:** a descendant of Stepanov's method for RH over function fields. Stepanov's method needs "multiplicity", which is hard to get over the integers. Here it is supplied by chained theta lifts between unitary groups, with chain length ~√X for a von Mangoldt sum of length X. Other named inputs: GGP / Bessel periods (Rallis seesaw), a relative trace formula, Iwasawa towers, the Bost slope inequality, and a weakened Vandiver conjecture.
  - The note itself says it is compressed and partly paraphrases a Claude summary, which "might make zero sense".
- **Roles:** Alpöge set the direction and the toy-model analogy. In his words, Claude then "far outpaced" him. He presents the argument "before having mastered" its mathematics. An AI-drafted prose version ran to 250,000+ pages and was not posted.
- **Timeline** (from the note): work started 6 Oct 2026; GRH was reached 16 Nov 2026.

### 1.2 What the formal statement is (Sutherland and Rubinstein pages, both quoted)
- `theorem riemannHypothesis : RiemannHypothesis`, using **Mathlib's existing definition**: every zero of `riemannZeta` that is not a trivial zero (−2(n+1)) and is not s = 1 has real part ½.
  - The s ≠ 1 clause exists because Mathlib gives ζ a conventional value at its pole.
- Four more theorems cover the **Dirichlet L-function** case: non-vanishing to the right of ½, and zeros in the strip lying on the line, including the primitive-character form.
- **Scope note:** in the news, "GRH" here means Dirichlet L-functions only. Dedekind, Hecke and automorphic L-functions are **not** among the checked statements.

### 1.3 Who checked what
| Check | Sutherland (MIT, updated 23 Nov) | Rubinstein (Waterloo, done 21 Nov) | Lean FRO + Mathlib Initiative (21 Nov) |
|---|---|---|---|
| Full compile, 175,187 modules | ✔ (plus an independent sandboxed `lake build`, byte-identical export) | ✔ | "dozens" reproduced it |
| Axioms | only propext, Classical.choice, Quot.sound | same; static scan found no `sorry`/`axiom`/`native_decide`/`extern`/`unsafe` | — |
| Independent kernels | nanoda ✔, lean4lean ✔, con-leche ✔, con-ron ✔, default kernel on full export ✔ (48 h) | nanoda ✔ (1.48 M declarations), kernel replay of every module ✔ | "several independent checkers… in different programming languages" |
| Statement = Mathlib's RH | Comparator ✔ (one stage stubbed) | statements read by hand | comparator + con-leche `--compare` ✔ |
| **Pending** | `lake comparator` v4.36; paranoid kernel on full export (both running since 20 Nov) | — | — |
| Problems found | none mathematical; one non-deterministic `.olean` (38 bytes, a bound-variable name) | none mathematical; operational only (OOM reruns) | — |

- The FRO statement says: "We have full confidence that Alpöge's proof… is correct", and it "certifies" statement and proof. It gives no repository URL or individual signatories. That is a formal-verification verdict, not a mathematical review.
- Sutherland also chained the result with an existing Robin-inequality formalisation, giving `robin_inequality` and `lagarias_inequality` with no hypotheses. This is a consistency check on consequences, not a numerical one.

### 1.4 What is not established
1. **Understanding.** No human-readable proof exists. Buzzard (via Al Jazeera): "we don't even know why the theorem is true."
2. **Peer review / Clay.** The Clay rules need publication in a qualifying outlet and two years of scrutiny. Wikipedia lists RH as "active; solution claimed".
3. **Residual formal risk.** Two checks are still pending, and kernel soundness is assumed. Agreement across independent kernels written in different languages makes a shared soundness bug very unlikely. The definition risk is that Mathlib's ζ is mis-defined; that definition is long established and heavily used, so the risk is low but not zero.
4. **The side claims in the note** (for example, a weakened Vandiver conjecture, "vanishing of a number of K-groups of Z") are informal asides with no formal statement checked. Do not enter them.
5. **Cosmetic:** the GRH scope is Dirichlet only, not the generalisation that headlines imply.

### 1.5 Proposed calibration: **Supported**
- **Why not Speculative:** it is not our claim, and the evidence is far beyond a conjecture. A kernel-checked proof of a vetted formal statement, re-checked independently, is stronger evidence of *truth* than most refereed papers.
- **Why not Established:** the charter reserves Established for "standard textbook result, properly cited to primary literature". This is three days old, unreviewed, with checks still running.
- **Promotion triggers (either one):**
  - (a) the pending Sutherland checks finish clean, **and** a human-readable proof is posted that at least one independent number theorist publicly endorses;
  - (b) journal publication.
- **Re-check date:** 2027-01-15, or sooner on news.

### 1.6 The other proof announced the same day (Masullo)
Ravi Vakil posted a "hurried announcement" (20 Nov) of a human-written GRH manuscript by Alessandro Maria Masullo. Vakil states "It is all human, with no AI." Brian Conrad had been reviewing it for months. Vakil's 22 Nov update: several people reported problems, "identified with the assistance of different AI models". **Status: unresolved; do not enter.**

### 1.7 What it does and doesn't change for physics-adjacent entries (framing check)
- **MATH6 (Prime Number Theorem)** now states RH's consequence as conditional ("if true"). If accepted, |π(x) − Li(x)| = O(√x log x) holds unconditionally, as do every result proved "assuming RH", such as Montgomery's pair-correlation results in their stated range.
- **Hilbert–Pólya / random-matrix links** are **not** affected as far as the note shows. The method is automorphic and arithmetic (theta lifts, Stepanov-type), not spectral. Nothing in the note supplies a self-adjoint operator whose eigenvalues are the zeros.
  - The physics reading of RH stays where it was: a heuristic analogy (Montgomery–Odlyzko GUE statistics, Berry–Keating) and an open question.
  - **Drift guard:** "RH is proven, so the quantum-chaos picture is vindicated" would be `restatement-in-new-vocabulary` in reverse. The proof does not go through that picture.
  - Caveat: this rests on my reading of a compressed four-page sketch.

## 2. Other 2026 AI results that touch the wiki

| Result | Date | Primary source | Verification | Wiki touch | Proposed action |
|---|---|---|---|---|---|
| ≥ ⅔ of ζ zeros simple and on the critical line (prior record 5/12); ≥ ⅚ distinct | 13 Aug 2026 (v2 19 Aug) | arXiv:2608.13637, Alpöge & Furman; comments: "Proof discovered autonomously by Claude (Anthropic)" | Lean (per abstract); **independent human re-proof**: Lamzouri, arXiv:2609.02882 (2 Sep), >67.25% and ≥83.62%, plus two new bounds | MATH6 | Anchor on MATH6 (`cites`, active-literature, high) |
| Forced 3-D Navier–Stokes finite-time blow-up (claims Clay statements C and D) | 8 Sep 2026 | OpenAI write-up, PDF and Lean repository (**repo not read this pass**) | Lean-checked by OpenAI (Gamburd essay: 616,000 lines, "read in full… by no human being" as of 1 Oct); Wikipedia: "awaits scientific validation"; OpenAI: "We do not intend to claim the Millennium Prize" | **FM1 says "unsolved as of 2024"**: out of date | Banner on FM1: "solution claimed Sept 2026 (forced case), not independently validated" — **after** the OpenAI primary source and Clay's decay conditions for statement C are read |
| Explicit counterexample to the Jacobian conjecture in dimension 3 | 19 Jul 2026 | Alpöge, crediting a Claude model; map quoted on Wikipedia; follow-ups Gallagher (20 Jul), Speyer (23 Jul), Gao arXiv:2608.00222 (all n > 2) | **Checked in-house (sympy, this pass):** det J = −2 exactly; F⁻¹(−¼, 0, 0) = {(0, 0, −¼), (1, −3/2, 13/2), (−1, 3/2, 13/2)}, so F is not injective. The n = 2 case remains open | none (no entry) | Optional. Cite it in the method entry as the cleanest case: an explicit object anyone can check |
| Erdős problems: dozens of full or partial AI solutions | Dec 2025 to Jun 2026 | Tao's `erdosproblems` wiki (frozen 30 Jun 2026); DeepMind AlphaProof Nexus, arXiv:2605.22763 (9 of 353 problems; 44 of 492 OEIS conjectures) | Many in Lean. Tao's disclaimers: "not a benchmark"; "open" is provisional; obscurity ≠ difficulty; strong reporting bias. Several "solutions" were later found in the literature | none | Method entry only (§5d) |

**Seen but not verified this pass (do not enter):** OpenAI "quasi-Riemann" manuscripts (bounds 7/8 and 11/12; Sept–Oct 2026); an OpenAI Yang–Mills claim dated 26 Oct 2026 (**seen only in a model summary of Wikipedia; another Millennium problem, and the most physics-relevant item; verify first**); AxiomProver results; First Proof; LLM-classified items in arXiv:2608.24961 Table 3 (for example, cycle double cover). That paper's own caveat: its labels "do not constitute independent mathematical verification".

## 3. Prior-art and framing notes (charter rules 1–3)
- The RH claim is not ours and makes no novelty claim for the wiki, so the gates are not triggered. The calibration question is purely **"how verified is it?"**
- **Pattern worth a drift tag:** treating *kernel-checked* as *understood*, or *Lean-certified* as *peer-reviewed*. Buzzard's four questions (Xena, 12 Nov 2026) are the right checklist: Does the formal statement match the informal one? Does it compile? Does it prove *that* statement (comparator)? Does it exploit a kernel bug? For RH all four are answered yes or clean. "Why is it true?" is a fifth question that Lean does not answer.
- **Proposed tag** `verified-not-understood`, for use on entries whose truth rests on a machine check with no human-readable proof. It is not a defect label, and it is distinct from `restatement-in-new-vocabulary`.

## 4. What I could not read
- Nature (Castelvecchi, 20 Nov): behind a login.
- The Lean repository itself: I relied on Sutherland's and Rubinstein's audits and did not inspect it.
- The OpenAI Navier–Stokes paper and repository; Clay's statement-C decay conditions.
- Tao's wiki: only the first ~48% verbatim. Wikipedia pages: partly via model summaries, flagged above.

## 5. Proposed changes (awaiting owner approval)

a. **New entry `MATH9` — Riemann Hypothesis (and GRH for Dirichlet L-functions)**, type `theorem`.
   - Sections: the statement; plain-language meaning (primes are as evenly spread as possible); proof status as of 2026-11-23 (§1.2–1.4 condensed); what it does not settle (Hilbert–Pólya, Extended RH, the Clay decision).
   - Links: MATH6 (`derives` / `sharpens`), MATH7.
   - Anchors:
     - Riemann 1859 (progenitor);
     - Bombieri's Clay problem statement (standard reference);
     - `alpo.ge/remark.pdf` (preprint-evolving);
     - the Lean FRO statement;
     - the Sutherland and Rubinstein audit pages (data-ref-periodic);
     - arXiv:2608.13637 and arXiv:2609.02882.
   - **Calibration row: Supported**, `gsw-ai-proofs-2026-11-23`, with the triggers in §1.5. Glossary markup and embeddings via `src.sync`.
b. **MATH6 banner + edits.** Replace the two "if true / would sharpen" sentences with: "RH: proof claimed Nov 2026 and formally verified, not yet peer-reviewed (see MATH9)". Add the ⅔-zeros anchor. This is a banner only, with no calibration row, because MATH6 has no calibration history (the 2026-10-18 rule).
c. **FM1 banner**, after one more primary-source read (OpenAI paper and repository; Clay statement C). Replace "unsolved as of 2024" with the dated claim status. No label change.
d. **New method entry `ML6` — Machine-generated proofs: what a formal check establishes and what it doesn't.**
   - Covers Buzzard's four questions, Tao's disclaimers, the AlphaProof Nexus misformalisation finding (#125, #741 corrected), and verified-not-understood.
   - Worked cases: Jacobian n = 3 (checkable by anyone), ⅔ zeros (human re-proof followed), RH (kernel-certified, not understood).
   - Links: FL15 (soundness/completeness), MATH4 (Gödel), ML5 (benchmark contamination ↔ "open" being provisional).
   - Supported, as a description of practice.
e. **Not proposed:** individual Erdős-problem entries, a Jacobian-conjecture entry, Masullo, or the unverified OpenAI items.
f. **Totals if a–d are applied:** +2 entries, ~+6 links, ~+12 anchors, +1 calibration row (MATH9; ML6 too if wanted). Run `python3 -m src.sync` and the test suite, then commit. CLAUDE.md status updated.

## Sources
- Alpöge, *remark* (20 Nov 2026): https://alpo.ge/remark.pdf
- Lean FRO / Mathlib Initiative statement (21 Nov 2026): https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Sutherland audit: https://math.mit.edu/~drew/grh/ · Rubinstein audit: https://mrubinst.github.io/grh-lean-verification/
- Buzzard, "And the proof is checked in Lean" (12 Nov 2026): https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/
- Vakil on Masullo (20/22 Nov 2026): https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/
- Alpöge & Furman, arXiv:2608.13637 · Lamzouri, arXiv:2609.02882 · Gao, arXiv:2608.00222
- Tsoukalas et al. (Google DeepMind), arXiv:2605.22763 · Jin, Ke & Sui, arXiv:2608.24961 · Gamburd, arXiv:2609.28591
- Tao, Erdős-problems AI-contributions wiki and disclaimers: https://github.com/teorth/erdosproblems/wiki
- News (secondary): phys.org/AFP and The Conversation (20 and 23 Nov); Al Jazeera (21 Nov); IBM Think (updated 23 Nov); Quanta (8 Sep); TNW (9 Sep); Wikipedia "Riemann hypothesis", "Millennium Prize Problems", "Jacobian conjecture" (read 23 Nov 2026)
