# Coordinates for the established wiki — pre-registration (2026-12-18)

**Mode A** (wiki diagnostics, with hypothesis generation). Read-only: no wiki writes. Written **before** any map was computed. Changes made after seeing results go under "Deviations" in the results note.

## Question

Can we give the wiki's established science explicit coordinates, so that "close together" has a defined meaning? And can those coordinates find pairs of ideas with the same mathematics that the wiki has never connected?

**Plain statement:** two laws from different fields that share an equation's form, but sit far apart in recorded science, are candidates for an unrecorded analogy. Most will be textbook. That is still useful, and it is the expected outcome.

## Population

- **Included:** entries with wiki status `established` that are not flagged as internal constructions. 239 entries on 2026-12-18.
- **Excluded:** conjectures (P-series), glossary entries, contested or conjectured entries, internal constructions.
- **Links:** only links where both ends are in the population: 531 links, including 117 `analogous to`.
- **Not used:** `dimensional_sensitivity`. It rests on the DS-internal posit, not on reference science (CLAUDE.md open item 11).

## Three maps

### Map 1 — recorded-science distance (graph geometry)

- **Graph:** undirected and unweighted. It uses every link type among the population **except** `analogous to` and `disambiguates from`, so that the test of map 1 does not use the answer.
- **Coordinates:** a diffusion map. Random-walk normalised transition matrix P = D⁻¹A on the largest connected component; first 20 non-trivial eigenvectors ψ_k, scaled by λ_k^t with t = 1.
- **Distance:** Euclidean distance in those coordinates. Pairs involving entries outside the largest component get distance = +∞ (treated as "far").
- **Also reported:** shortest-path hop count.

### Map 2a — mathematical form, deterministic rules

- **Text:** the entry's `Mathematical Form` section only, or `Formula` where that is all it has. This text holds equations, not cross-references, so it limits leakage from the wiki's own analogy judgments.
- **Features:** 24 binary features from fixed regular-expression rules (exact patterns in `scripts/coordinates/wiki_coordinates.py`, frozen with this note):
  - calculus: time derivative; second spatial derivative or Laplacian; divergence or flux; curl; closed-loop integral; integral; sum;
  - functions: exponential; logarithm; inverse-square; power law with a fractional or symbolic exponent; proportionality;
  - structure: inequality or bound; extremum or variational; conservation; threshold or critical point; oscillation or wave; matrix, operator or eigenvalue;
  - statistical: partition function; stochastic or noise term; probability or expectation; Boltzmann factor; entropy; rate or kinetics.
- **Similarity:** cosine between IDF-weighted feature vectors, so that a shared rare feature counts more than a shared common one.

### Map 2b — the wiki's `mathematical_archetype`, for comparison only

- **Similarity:** 1 if the two entries have the same archetype, else 0.
- **Caveat:** circular. Archetypes were assigned by the same sessions that wrote many `analogous to` links, so their score is an upper reference, not evidence.

### Map 3 — language (trap detector)

- **Embedding:** the stored BGE embedding of each entry's `Mathematical Form` chunk in `data/chroma_db`.
- **Similarity:** cosine.
- **Role:** not used to find candidates. It flags likely false friends: pairs close in wording but not in mathematical form.

## The held-out test (decides whether map 2a may be used)

- **Positives:** the unordered entry pairs joined by an `analogous to` link (both ends in the population, with mathematical-form text).
- **Negatives:** every other unordered pair in the population.
- **Score:** AUC of each map's similarity at ranking positives above negatives. For map 1, similarity = −distance. Each AUC gets a 95% bootstrap interval, 2,000 resamples of positives and negatives, seed 20261218.
- **Pass rule:** map 2a may be used to propose candidates only if its AUC ≥ 0.70 **and** its interval's lower bound > 0.60. If it fails, no candidates are produced from it. The result is reported as is, and an LLM-rubric version of map 2 is a possible next step, not something done silently.

## Candidates (only if map 2a passes)

A pair is a candidate if all of these hold:
- map 2a similarity is in the top 1% of all pairs;
- map 1 distance is in the top half (far apart in recorded science), or infinite;
- the entries' first-listed domains differ;
- no recorded link of any type joins them.

Candidates are ranked by map 2a similarity. Each also carries its map 3 similarity.

**Review:** the top 20 are read by hand and classified as:
- **textbook analogy** (known, just not linked);
- **trivially shared form** (for example, both merely power laws);
- **worth a prior-art check.**

Nothing in the last group is a finding until it passes Gate 1.

## Outputs

- `scripts/coordinates/wiki_coordinates.py`
- `data/reports/wiki_coordinates_2026_12/`: coordinates, AUC table, candidates
- `docs/experiments/WIKI_COORDINATES_RESULTS_2026_12_18.md`
