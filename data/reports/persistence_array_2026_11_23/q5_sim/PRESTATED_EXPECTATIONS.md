# Q5 toy model: expectations stated before any run (2026-11-23)

Rule (owner, Jan 2026, "Irreversible Substrate" App. A.4 as summarised in the archive-mining note):
  w_orig(s) = (s+1)^gamma / (1 + alpha*max(0, s - k_max)),   s = shared neighbours of u, v.
Known defect: for gamma > 1, w_orig ~ s^(gamma-1)/alpha as s -> inf, so the repulsion does not cap s.
Corrected form tested: w_corr(s) = (s+1)^gamma * exp(-alpha*max(0, s - k_max)).

Growth protocol (my construction; the original text does not fully specify one):
  each step a node u is born, linked to an anchor a, then makes m extra links by the rule
  among nodes at distance 2 (friends of friends); plus r closure events among existing nodes.
  Anchor protocols: UA = uniformly random existing node; WL = end of a short random walk from
  the previous anchor (births stay local).

Expectations (pre-stated):
E1. UA: small world for every (gamma, alpha, k_max). Mean distance grows ~ log N, so a ball-growth
    "dimension" fitted at fixed r keeps rising with N: no settled finite d. Reason: the birth
    links form a random recursive tree (diameter ~ log N) and closure only adds edges, which can
    only shorten distances.
E2. WL: distances grow faster than log N (possibly a power of N), so finite apparent exponents may
    appear, but their values will track the parameters (walk length, m, gamma, k_max) and not
    converge on 3 or any other common value.
E3. Clustering and max shared-neighbour count track gamma and k_max. With w_orig and gamma > 1
    the k_max cap fails (max s grows with N); w_corr caps it near k_max.
E4. Spectral-dimension estimates (return probability) will be window-dependent and parameter-
    dependent; no common plateau.
E5 (reviewer's expectation, adopted): d tracks the parameters rather than settling near 3.
What would surprise me: a d estimate that converges with N to the same value (+-0.3) across
most of the grid, in either protocol.
