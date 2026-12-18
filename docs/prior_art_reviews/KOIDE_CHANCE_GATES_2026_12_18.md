# Is the Koide relation more than chance? — question gates (2026-12-18)

**Question (owner's pick, 2026-12-18, from the [constants primer](../primers/CONSTANTS_OF_NATURE_SETS_PRIMER_2026_12_18.md)):** the three charged-lepton masses satisfy Koide's relation, (m_e + m_μ + m_τ) / (√m_e + √m_μ + √m_τ)² = 2/3, to about two parts in a million. Is that more than a coincidence?

**Plain statement:** *is the near-exact 2/3 in the electron, muon and tau masses a clue to new physics, or the kind of match you would expect to find somewhere by chance?*

**Mode A.** Not logged as a QR. No wiki change.

**Reading depth:** abstracts of the arXiv papers below, plus the look-elsewhere and prior passages of Hübner 2026 (arXiv HTML). Two blog sources were read only as search summaries and are marked as such.

## The facts first (checked this session)

- **With PDG 2024 masses** (pole masses: e 0.51099895 MeV, μ 105.6583755 MeV, τ 1776.93 ± 0.09 MeV), Q = 0.6666645. That is 2.2 × 10⁻⁶ below 2/3, against an uncertainty of 5.1 × 10⁻⁶ from the τ mass alone. *Established* (as a numerical fact).
- **It fails for the quarks:** 0.85 for up-type, 0.73 for down-type. *Established.*

## Gate 1 — prior art

A 45-year literature exists. The closest items:

| Source | What it settles |
|---|---|
| Koide 1981–83; reviewed by Rivero & Gsponer 2005 (arXiv:hep-ph/0505220) and Koide 2018 (arXiv:1809.00425) | The relation, and its **prediction**. In 1981 it gave a τ mass of 1776.97 MeV, when the measured value was 1784.2 ± 3.2 MeV. Measurements in 1992 (ARGUS, BES, CLEO) moved to the predicted value. (Koide 2018; the 1992 attribution is from his 2018 conference slides, via a search summary.) |
| Foot 1994 (arXiv:hep-ph/9402242) | A geometric reading: 2/3 means the vector (√m_e, √m_μ, √m_τ) sits at exactly 45° to (1, 1, 1). |
| Xing & Zhang 2006 (*PLB* 635:107; arXiv:hep-ph/0602134) | **It holds for pole masses** to about 10⁻⁵, but **fails for running masses**, by about 0.2% at the Z mass. Quark and neutrino versions are far from 2/3. |
| Sumino 2008–09 (arXiv:0812.2090, 0903.3640); Koide 2018 | The pole/running puzzle made precise: the QED radiative correction should spoil the relation at about 10⁻³. Holding at 10⁻⁵ needs either a cancellation (Sumino's family gauge bosons) or luck. Koide 2018: "should be never satisfied with the observed charged lepton masses". |
| Hübner 2026 (arXiv:2605.09651, preprint) | **The chance question, addressed explicitly:** "any a priori probability estimate for the charged-lepton coincidence depends strongly on the assumed prior over positive mass tuples", so the author assigns **no** global significance. The only calibration is a look-elsewhere scan of 2- and 3-body extensions, read as "rank statistics within this chosen comparison class, not as prior probabilities". |
| Active model building, 2026 | Strumia (arXiv:2610.10696), Saad (arXiv:2610.28143), Rousselle (arXiv:2608.19277) and Kleppe (arXiv:2612.28491): mass-matrix textures or flavour symmetries that produce Q = 2/3. Rivero (*PLB* 877:140510, 2026) finds a down-quark rule of inverse Koide type. |
| Informal: John Baez's blog (2021) and a 2022–23 blog estimate (lightfluid.org) | *Search summaries only, not read.* Baez reports that most physicists think it is a coincidence while no one knows. The blog estimate puts odds of about 10⁵ : 1 against chance under a generous prior, and itself notes that 2/3 is a natural central value. |

**Gate 1 verdict: ADJACENT / open in the literature.** The relation, its prediction history and the pole/running puzzle are all known. The chance question has been raised and explicitly declined as prior-dependent. It has not been settled.

**In the owner's own archive:** the 2026-11-23 archive-mining report found two things in the March 2026 specs:
- **The Brannen form fits any three masses:** K = 1/3 + B²/6 identically, so 2/3 simply means B = √2, Foot's 45°.
- **A "Koide T2" prediction was forced flat:** running masses under QCD alone change all quark masses by the same factor, so K cannot move.

Those findings stand.

## Gate 2 — worth asking (in-house)

1. **Triviality.** Not trivial. Any three masses can be written in Koide's form (Brannen–Foot). The non-trivial fact is that one free number, the angle, comes out at 45° to about 10⁻⁵ for leptons and not for quarks.
2. **Absence.** Why is there no accepted probability? Because the question needs two choices nobody can justify uniquely:
   - a prior over possible mass spectra;
   - the set of "comparably simple" formulas one might have found.

   Change either and the answer moves by orders of magnitude. That is the reason Hübner declines, and why the blog estimate is labelled generous. The absence is principled, not an oversight.
3. **Obvious or erroneous?** Two facts that a chance calculation misses carry more weight than it would:
   - **(a) The prediction was out of sample.** The τ mass moved towards Koide's value after he published it. That counts as a test passed, not a fit.
   - **(b) The pole/running puzzle cuts the other way.** Standard-Model physics says the relation *should* be broken at about 10⁻³ for pole masses. So either there is a cancelling mechanism (new physics) or the match is a fluke at the 10⁻⁵ level.

   Neither is captured by asking "how often would random masses do this?"
4. **Expert view.** Mostly "coincidence", held loosely. Model builders (including Strumia, 2026) take it seriously enough to build textures around it. Experts do not dismiss the question; they treat it as unanswerable by statistics alone.
5. **Should it be asked in-house?** A home null test is easy to run, but it would only restate the prior we chose: the answer is in the assumptions. Hübner's rank-statistics scan is the careful version and already exists. What would actually decide the question is physics, not statistics:
   - a mechanism that predicts something else, such as Sumino's family gauge bosons;
   - a still more precise τ mass (Belle II, a future τ factory) testing whether the 2 × 10⁻⁶ offset is real.

## Verdict

**DROP in-house (`ill-posed`)** for "is it more than chance?" as a probability: it has no answer without a prior, and the literature declines it for that reason. **FOLD** for the rest: the relation, its prediction, the pole/running puzzle and the current models are known.

- **Watch item:** the next τ-mass measurement. At today's uncertainty (0.09 MeV), Q sits 0.4σ from 2/3. A τ mass shifted by about 0.2 MeV would break it at more than 2σ; a much more precise one confirming 1776.97 would sharpen the puzzle.
- **Optional curation (owner decision):** the wiki has no Koide entry. A reference entry could record the relation (*Established* as a numerical fact), its 1981 prediction, the pole/running puzzle (*Established*), and the explanation status (*Speculative*), with anchors to Koide 2018, Xing & Zhang 2006 and Sumino 2009. Not proposed as a conjecture.

## Labels

No labels changed. The numerical facts are *Established*; any claim that the relation reflects new physics is *Speculative*.
