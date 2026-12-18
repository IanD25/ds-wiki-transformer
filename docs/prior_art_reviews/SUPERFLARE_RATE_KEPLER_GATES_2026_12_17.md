# Do Sun-like stars really superflare about once a century, and does that apply to the Sun? Gates (2026-12-17)

**Mode A, gate pass.** Owner request: "Gate the Kepler/TESS light curves next", the last of five public-astronomy-data candidates offered on 2026-12-17. Not logged as a QR. No wiki entry discusses superflares or Miyake events (the wiki's "Kepler" matches are Kepler's laws).

## 1. The question, in plain words

When this candidate was pitched, no sharp question came with it. Following the lesson from today's earlier gates (start from a recent, high-profile claim on public data, not a remembered puzzle), the concrete question chosen is: **Vasilyev et al. (*Science* 386, 1301, 2024) found 2,889 superflares (above 10³⁴ erg) on 2,527 of 56,450 Sun-like Kepler stars, which works out to about one per star per century. The Sun's own record (spikes of carbon-14 and beryllium-10 in tree rings and ice, the "Miyake events") suggests about one extreme event per 1,500–2,000 years. Is the stellar rate right, and why is the Sun so much quieter?** The home-project version: re-run a superflare search on the public Kepler light curves, or test the sample's "Sun-likeness".

Arithmetic check: 56,450 stars × 4 years ≈ 226,000 star-years; 226,000 / 2,889 ≈ one superflare per 78 star-years, so "roughly once per century" follows directly from the counts. The gap to the Sun is a factor of roughly 15–25.

## 2. Gate 1: prior art

**The search** (2026-12-17): four web searches (three extended), arXiv abstract pages, two Crossref checks. All sources at abstract level.

| Source | What it shows |
|---|---|
| Vasilyev, Reinhold, Shapiro, Usoskin, Krivova, Maehara, Notsu, Brun, *Science* 386, 1301–1305 (2024), arXiv:2412.12265 (Crossref-checked) | The claim. A new detection pipeline that also uses stars **without** a measured rotation period, selected by Sun-like temperature and variability; the stellar frequency–energy distribution extends the Sun's flare distribution. Contamination checks (cosmic rays, asteroids, flaring neighbours) reported. |
| Herbst, Amazo-Gómez & Papaioannou, *A&A* 697 (2025), doi 10.1051/0004-6361/202452999 (Crossref-checked) | Re-examines what "Sun-like" means: of 48 Kepler solar-type stars with suitable light curves, 44 are spot-dominated, unlike today's faculae-dominated Sun; matching mass, radius and rotation too leaves **one** star of 265 directly comparable to the Sun (KIC 11599385), and its single flare falls in the energy range estimated for the AD 774/775 Miyake event. |
| Gonzalez, *MNRAS* 541, 3043–3072 (2025), doi 10.1093/mnras/staf1149, arXiv:2507.08911 (peer-reviewed; corrected 2026-12-17, first listed here as a preprint; Crossref-checked) | Reanalysis within a broader "is the Sun typical?" study: the rate among solar twins comes out near one per 30 years; with no superflares in the isotope record, the Sun's rate looks much lower than the Kepler stars'. |
| Vasilyev, Krivova & Usoskin, arXiv:2602.10243 (Feb 2026, review) | The original group's own summary: whether stellar superflares and the Sun's extreme particle events are physically related "remains an open question"; the link is probably not one-to-one, because energy splits differently between light, mass ejection and particles. |
| Notsu et al. 2019 (arXiv:1904.00142) | Earlier spectroscopic follow-up: many Kepler "slowly rotating" superflare stars were not; rates for 20–40-day rotators rest on small samples. This is the selection issue Vasilyev's no-period sample reopens. |
| TESS superflare surveys (arXiv:1912.11572; arXiv:2101.02901; authors not re-checked) and ApJ 2026 radio detections (doi 10.3847/1538-4357/ae4a22) | TESS rates broadly comparable to Kepler's; dominated by faster rotators. |
| Miyake-event record (summaries, not re-checked) | About five confirmed events and three candidates in the Holocene, roughly one per 1,500–2,000 years; the tree-ring record is not yet complete at annual resolution. |

## 3. Gate 2: worth asking

1. **Is the stellar rate open?** Not as a counting question: the rate follows from published counts, and reanalyses (Gonzalez 2025) give similar or higher numbers. A home re-run of the Kepler search would be a large pipeline (tens of thousands of stars, hundreds of gigabytes of light curves) to reproduce a careful expert result.
2. **Is "does it apply to the Sun?" open?** Yes, and actively worked by the original group and others. It turns on two things a home computer cannot supply: which stars are truly Sun-like (spectroscopy, magnetic regime; Herbst 2025 finds almost none), and whether superflares map onto the particle events recorded in tree rings (the authors' 2026 review says probably not one-to-one).
3. **A narrow residue.** The new ingredient in Vasilyev 2024 is including stars without a detected rotation period. Whether those stars are really slow, single, quiet rotators could be cross-checked against Gaia DR3 (binarity indicators, such as RUWE) and LAMOST chromospheric activity, if the star list is public. This needs its own prior-art check first (the paper's supplement may already do it) and the owner's approval for the download; not started.
4. **Value to the owner.** A good, current example of the "is the Sun typical?" question and of how a selection definition ("Sun-like") drives a headline number. It also connects to the flare gate: the stellar distribution is read as extending the solar power law, whose own shape is contested (`SOLAR_FLARE_POWER_LAW_GATES_2026_12_17.md`).
5. **Drift risk: medium.** "The Sun is overdue for a superflare" is the press reading; the papers say the Sun may simply be quieter than Kepler's "Sun-like" stars.

## 4. Verdict

**FOLD (`answered` for the stellar rate; `open-in-literature` for its bearing on the Sun) / DROP in-house** for a Kepler re-run. Optional narrow residue (Gaia/LAMOST cross-check of the no-period stars) logged, not started; it needs its own gate. Watch item: the Vasilyev group's follow-ups. (Gonzalez 2025 is already published in *MNRAS*; corrected 2026-12-17.)

**Labels.** Verdict Supported (abstract level). No wiki entries affected and no labels change.
