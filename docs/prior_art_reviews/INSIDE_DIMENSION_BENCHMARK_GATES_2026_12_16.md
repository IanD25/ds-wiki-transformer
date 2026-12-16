# Inside-dimension estimators on hidden-geometry networks: gates (2026-12-16)

**Owner request:** "Inside-dimension test". The source is candidate #2 of the private scoping report *Open questions for home computation* (2026-12-16), card C of its emergent-geometry notes.

This is Mode A and read-only: nothing was written to the wiki databases and nothing was simulated. Sources were read at abstract level unless a row says otherwise.

## 1. The question, in plain words

Many real networks are modelled as nodes scattered on a hidden D-dimensional sphere, linked more often when close: the S^D / H^(D+1) "geometric soft configuration" model of Serrano, Boguñá and colleagues. If you stand inside such a network and measure its dimension, which estimators give back the planted D, and which give D + 1, infinity, or some other number? There are three kinds of estimator:
- a ruler: how fast the number of nodes within r steps grows;
- a walker: how fast a random walker's chance of being back home decays (spectral dimension, and Peach et al. 2022's diffusion dimension);
- local cycle counts.

Why it was raised: it is the network form of the owner's "dimension measured from inside" question (STAT7, NET1, Ax2), and a planted answer makes self-deception hard.

## 2. Gate 1: prior art

**Searches.** Ten web searches: three extended, the rest standard. Topics:
- spectral dimension and random walks on hyperbolic random graphs;
- benchmarks of network dimension estimators;
- Bianconi's network geometry with flavour;
- follow-ups to Almagro 2022;
- heat kernels and mixing on hyperbolic random graphs;
- the Laplacian RG on S¹-type networks;
- Peach 2022's limits;
- spectral dimension under exponential growth;
- long-range percolation (graph distance and heat kernel);
- scale-free percolation.

arXiv API abstracts were fetched for every row marked "abstract".

| Source | What it shows | Read |
|---|---|---|
| Almagro, Boguñá & Serrano 2022, *Nat. Commun.* 13, doi 10.1038/s41467-022-33685-z (arXiv:2110.14507) | Infers D without embedding, from the densities of chordless cycles, which depend on D in the S^D model. A K-NN classifier is trained on synthetic S^D surrogates with known D | abstract + search summary |
| Ferrà Marcús, Jankowski, Vila Miñana, Casacuberta & Serrano 2025 (arXiv:2509.08350; search results list *Nat. Commun.* 2026, s41467-026-72687-z) | Persistent homology of chordless cycles plus a neural net trained on about 792,000 synthetic S^D networks. Validated by confusion matrices against the true D | abstract; publication and training-set size from search summary only |
| Jankowski et al. 2023 (D-Mercator), *Nat. Commun.* 14, doi 10.1038/s41467-023-43337-5 (arXiv:2304.06580) | Embeds networks in H^(D+1) with a D-sphere similarity space; its D estimates agree with Almagro's | abstract |
| **Biskup 2004**, *Ann. Probab.* 32(4):2938 (arXiv:math/0304418) | Long-range percolation with link probability ∝ distance^(−s): for d < s < 2d, graph distance grows only as a power of log(distance) | abstract |
| **Crawford & Sly 2012** (arXiv:0907.2434) | Same model: for s in (d, min(d+2, 2d)), the walker's return probability decays as t^(−d/(s−d)) up to logs | abstract |
| **Can, Croydon & Kumagai 2022**, *EJP* 27, doi 10.1214/22-EJP783 (arXiv:2111.00718) | The spectral dimension for every s > d is 2d/(s−d) in the "stable" regime and d in the "Gaussian" regime, with a discontinuity at d = 1, s = 2 | abstract; regime values from search summary |
| Gracar, Grauer & Mörters 2021 (arXiv:2108.11252) | Spatial graphs with long edges *and* scale-free degrees: sharp criteria for "ultrasmall" distances, which depend on the degree exponent and on how fast link probability decays with distance | abstract |
| Heydenreich, Hulshof & Jorritsma 2017 (arXiv:1604.08180) | Scale-free percolation: graph distances; recurrence vs transience in d = 1, 2 | search summary |
| Kiwi et al. 2024, *Random Struct. Alg.*, doi 10.1002/rsa.21249 (arXiv:2207.06956) | Hyperbolic random graphs: cover and hitting times; the mixing time is known only up to polylog factors | search summary |
| Kondor, Mátray, Csabai & Vattay 2013, *Physica A* 392:4160 (arXiv:1308.6075) | A walker-based dimension for spatial networks. With link lengths P(r) ∝ 1/r, "previous dimension concepts are not applicable" | abstract |
| Peach, Arnaudon & Barahona 2022, *Nat. Commun.*, doi 10.1038/s41467-022-30705-w | Diffusion-based relative, local and global dimension. No statement found on heavy-tailed degrees | search summary (the owner's code exists) |

**The key step: the S^D model is a long-range percolation model.** In the S^D model, two nodes link with probability 1 / (1 + (distance / scale)^β), and β > D is needed for clustering. When every node has the same hidden degree, this probability falls off as distance^(−β) far out. That is the long-range percolation kernel with s = β.
- Plugging s = β into the theorems above gives the ruler's and the walker's answers in closed form (§3.1).
- I did not find this mapping stated in the literature, and it was not checked beyond the matching tail exponent. The theorems are for lattices with nearest-neighbour edges present; the S^D model uses Poisson points on a sphere. Supported, not Established.

**Verdict: ANSWERED for the main question, under other vocabulary.**
- Cycle estimators recovering the planted D on synthetic S^D graphs is done twice, by Almagro 2022 and Ferrà Marcús 2025, by the model's own authors.
- What the ruler and the walker see on the homogeneous-degree model follows from probability theorems from 2004–2022.
- Only one sub-case has no result I could find: the walker on graphs that also have heavy-tailed degrees. I found no spectral dimension for scale-free percolation, but that is a search gap, not proof of absence.

## 3. Gate 2: worth asking

### 3.1 Triviality: yes, for homogeneous degrees

Reading the theorems with s = β gives the following:

| Link fall-off β | Ruler (ball growth) | Walker (spectral dimension) |
|---|---|---|
| β > 2D and β > D + 2 | D | D |
| D + 2 < β < 2D (possible only for D ≥ 3) | infinite (distances grow like a power of log) | D |
| 2D < β < D + 2 (only D = 1, β in (2, 3)) | D | 2D/(β − D), between 1 and 2 |
| D < β < min(2D, D + 2) | infinite | 2D/(β − D), larger than D |

At β = 2D the ruler gives a value above D (Ding–Sly 2013; Bäumler 2022, from memory, not checked).

**In plain words:** the planted D comes back only when long links are rare enough. Otherwise the ruler sees infinitely many directions, and the walker sees more directions than were planted. The walker's number depends on how far its shortcuts reach, not only on how many directions the space has. This is a five-minute derivation from known theorems: `trivial-from-known-result`.

### 3.2 Absence: why has nobody published the benchmark?

For the cycle family, it has been published (Gate 1). For the ruler and the walker, the answer is the theorems: probabilists settled the infinite-graph behaviour, and network scientists use cycles because global estimators fail on small-world graphs. Kondor 2013 says outright that earlier dimension concepts do not apply when link lengths are heavy-tailed.

### 3.3 Obvious or erroneous

- **Obvious to probabilists:** yes, for homogeneous degrees.
- **Erroneous framing:** partly. The card treats "D, D + 1 or nonsense" as the possible outcomes. The theorems show the walker's answer is a third, well-defined number, 2D/(β − D), not nonsense. D + 1 (the hyperbolic dimension) does not appear in either estimator's answer.
- **The RGG d + 1:** this project would not explain the owner's d + 1. That came from the gap-position Fisher estimator (gated 2026-12-14 as `known-estimator-artefact`), not from diffusion.

### 3.4 The expert view

Network-geometry groups estimate D from local cycle statistics and embeddings. Probabilists treat the ruler and walker scaling of long-range models as solved, except for the scale-free and critical cases, which are active mathematical work (e.g. arXiv:2505.15037 on d = 1, s = 2, title only).

### 3.5 Should it be asked?

**Not as a home benchmark.** On graphs of at most 10⁵ nodes it would reproduce theorems, with finite-size crossovers that could be misread.

The heavy-tailed-degree residue (the walker's dimension on scale-free spatial graphs) may be open in the literature. But it is a question for mathematicians: finite simulations can suggest a number but cannot settle it, and distances there are ultrasmall, so the scaling windows would be very short.

## 4. Verdict

**FOLD** (`trivial-from-known-result`, `found-under-other-vocabulary`).

- **What it settles:** on a network with hidden geometry, an inside observer recovers the planted dimension only if long links are rare. A ruler needs β > 2D; a walker needs β > D + 2. Otherwise the ruler sees infinitely many directions, and the walker sees 2D/(β − D).
- **Labels:** Established for long-range percolation on lattices (Biskup 2004; Crawford & Sly 2012; Can, Croydon & Kumagai 2022). Supported for the S^D model (the mapping is mine; tail exponents only).
- **Residue:** the walker's dimension under heavy-tailed degrees (scale-free percolation). Open in the literature as far as these searches show, but **DROP in-house** (`undecidable-with-obtainable-data`). Kept as a watch item; not run.

**For the owner's question.** This is a clean, established instance of "dimension from inside depends on how you probe it". On the same network, a ruler and a walker can disagree, and each can disagree with the dimension the network was built from. It fits STAT7's primer as an example and would justify a dated note there (not written; owner's call).

**Process note.** The scoping report ranked this candidate #2 at abstract level. The prior-art gate removed it in about ten searches, as the report's "a partial answer probably exists" warning predicted. Other shortlist items carry the same risk.
