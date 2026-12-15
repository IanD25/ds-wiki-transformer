# Measuring dimension from inside: the spreading (spectral) dimension. A primer (2026-12-14)

> **What this is.** A primer written for the owner, after he clarified that his D_eff intuition is "can you measure dimensionality from inside the system while you are subject to that system" (2026-12-14). It is a companion to the literature map [`prior_art_reviews/INSIDE_DIMENSION_MAP_2026_12_14.md`](../prior_art_reviews/INSIDE_DIMENSION_MAP_2026_12_14.md).
>
> It runs in small steps:
> - (a) three ways to measure dimension, which agree in ordinary space;
> - (b) the walker who measures from inside;
> - (c) how far the walker gets;
> - (d) the one formula that ties them together;
> - (e) the Sierpiński triangle, worked end to end;
> - (f) where dead ends and bottlenecks bite;
> - (g) "at a scale";
> - (h) what this does and does not say;
> - (i) exercises.
>
> **Confidence.** Everything in (a)–(g) is textbook (**Established**) unless marked. Numbers marked ✓ were computed in-house on 2026-12-14. Nothing here is new research.

---

## (a) Three ways to measure dimension

**In ordinary space, all three give the same answer.** That is why nobody normally has to choose between them.

1. **Room (outside view).** Stand somewhere and count how much is within reach. Double the reach and count again. The count goes up ×2 on a line, ×4 on a sheet, ×8 in a block. So "×2 to the power d" means dimension d. This is the **fractal or Hausdorff dimension, d_f**. Phase 1 and P6 were aiming at this.
2. **Walking (how hard it is to get anywhere).** Let a random walker loose and ask how long it takes to get twice as far. In ordinary space, twice as far takes 4 times as long, whatever the dimension. That ×4 = 2² defines the **walk dimension, d_w = 2**.
3. **Spreading (inside view).** Let the walker loose and track how its chance of being back at the start falls over time. That rate gives the **spectral dimension, d_s**. This is the one a walker can measure while subject to the system, with no map.

**Ordinary space: d_f = d_s = d, and d_w = 2.** Everything below is about what happens when they come apart.

---

## (b) The walker who measures from inside

A random walker takes one step at a time, in a random allowed direction. It has no map and no ruler. It can notice only one thing: "I'm back where I started."

**On a line (1D).** Toss a coin each step: left or right. The chance of being back at the start after 2n steps is exactly C(2n, n)/4ⁿ, which is close to 1/√(πn).

| steps (2n) | exact | 1/√(πn) |
|---|---|---|
| 10 | 0.2461 | 0.2523 |
| 100 | 0.0796 | 0.0798 |
| 1000 | 0.02523 | 0.02523 |

✓ (computed 2026-12-14)

The chance falls like time^(−1/2).

**The general rule.** In d dimensions the chance of being back falls like time^(−d/2). So **d = −2 × (the slope of log(chance of being back) against log(time))**. That is the definition of the spectral dimension (Burioni & Cassi 2005).

**Why this counts as "inside".** The walker never needs to know where anything is. It only counts its own returns. More room to wander means fewer returns, and the rate at which returns die off *is* the dimension.

**Pólya's theorem (1921), as a side note.** On a line or a sheet, the walker is certain to come back eventually. In 3D or higher it might never return. "Am I sure to come home?" already separates 1–2 dimensions from 3 and up.

---

## (c) How far the walker gets

**Ordinary space.** After t steps, a walker is typically about √t steps from the start. So 4× the time gives 2× the distance; that is d_w = 2.

**A space full of dead ends and narrow necks.** The walker wastes time in side branches and squeezes slowly through bottlenecks. Getting twice as far takes *more* than 4 times as long. So **d_w > 2 means the space slows things down.** The walk dimension measures exactly how much.

---

## (d) The one formula that ties them together

**spreading dimension = 2 × room dimension ÷ walk dimension**, that is **d_s = 2 d_f / d_w** (Alexander & Orbach 1982).

**Why, in three lines** (heuristic, but it is the standard argument):
1. After time t the walker has wandered to a distance R, with t ∝ R^(d_w), so R ∝ t^(1/d_w).
2. The region it has explored contains about R^(d_f) sites. That is room, again.
3. If it is spread roughly evenly over those sites, its chance of being back home is about 1 ÷ (number of sites) = R^(−d_f) = t^(−d_f/d_w). Matching this to t^(−d_s/2) gives d_s = 2 d_f / d_w.

**Check on ordinary space:** d_f = d and d_w = 2, so d_s = 2d/2 = d. ✓

**So the inside reading is the room reading, discounted by how much the space slows you down.** Where nothing slows you down, they agree. That is your "room" view and your "spreading" view in one line.

---

## (e) Worked example: the Sierpiński triangle

The triangle is built by repeatedly replacing a triangle with three half-size copies joined at their corners.

**Room.** Double the size and you have 3 copies, so d_f = log 3 / log 2 ≈ **1.585**.

**Walking.** How long does a walker take to get from one corner to either of the other two? Computed exactly for the triangle at each level of construction:

| level | sites | mean steps corner → corner |
|---|---|---|
| 1 | 6 | 5 |
| 2 | 15 | 25 |
| 3 | 42 | 125 |
| 4 | 123 | 625 |
| 5 | 366 | 3,125 |
| 6 | 1,095 | 15,625 |

✓ (2026-12-14)

**Each doubling of size makes the crossing exactly 5 times longer**, not 4. So d_w = log 5 / log 2 ≈ **2.32**. The triangle slows the walker down.

**Spreading.** d_s = 2 × 1.585 / 2.32 = 2 log 3 / log 5 ≈ **1.365**.

**And our own measurement agrees.** In the Peach test (2026-12-14), the diffusion measure read the triangle at **1.32, 1.34 and 1.35** as it grew (366, 1,095 and 3,282 sites): close to 1.365, and well below the room value of 1.585. (Descriptive only; see the test report §4.)

---

## (f) Where dead ends and bottlenecks bite

| Structure | Room d_f | Spreading d_s | Why they differ |
|---|---|---|---|
| Line, sheet, block, kagome lattice | 1, 2, 3, 2 | 1, 2, 3, 2 | Nothing slows the walker. (Kagome read like a square grid in the Peach test ✓.) |
| Sierpiński triangle | 1.585 | 1.365 | Narrow corner-joins are bottlenecks |
| Critical percolation cluster in 2D (a random tangle just at the point where it first spans) | 91/48 ≈ 1.90 | about 1.3 | Dead ends everywhere |
| A comb (a spine with long dead-end teeth) | 2 | 3/2 (from memory, as the standard comb result; not checked against the Burioni–Cassi review) | The walker gets lost in the teeth |

**Your cul-de-sac city:** same buildings, same area, so the same room. But more dead ends mean a lower spreading dimension. In your terms, the city *feels* lower-dimensional to anything that has to move through it.

---

## (g) "At a scale"

Your original phrase was "distinguishable directions **at a scale**". The spreading dimension is naturally scale-dependent, because **time sets the scale**: a short walk probes the neighbourhood, a long walk probes the whole structure.
- **Measured over a window of times, it can change with scale.** A road network may look 2D across a city and closer to 1D along a highway corridor.
- **Finite size shows up as a drift.** In the Peach test, small grids read below their true dimension and crept up as they grew (2D: 1.77 → 1.82 from 961 to 5,041 sites ✓).
- **Physicists use the same idea for spacetime.** In causal dynamical triangulations, a walker inside a model spacetime reads about 4 dimensions on long walks and about 2 on short ones (Ambjørn, Jurkiewicz & Loll 2005; in the wiki as BR05, which is **contested**).

---

## (h) What this does and does not say

**It says (Established):**
- Dimension can be measured from inside, by something subject to the system. That is what the spectral dimension is.
- Inside and outside readings agree when nothing slows movement, and differ by exactly the walk dimension when something does.

**It does not say:**
- **That Fisher information is the inside tool.** A single inside observer watching signals arrive can tell distance but not direction (Fisher rank 1 in ordinary space). On networks, a single vantage point sees some directions only exponentially faintly. The inside view gets dimension from a **rate**, not from a count of distinguishable directions. (See the map §1–§4.)
- **Anything about gravity.** The spacetime use in (g) shows the method travels; it is not evidence for the Fisher–gravity chain, which remains an analogy.
- **That anything here is new.** Your intuition now has its textbook home: Pólya 1921, Alexander & Orbach 1982, Burioni & Cassi 2005, Kondor et al. 2013 (a walker making only local observations), Peach et al. 2022.

---

## (i) Exercises, if you want to check your understanding

1. **A square grid:** d_f = 2 and d_w = 2. What is d_s? *(Answer: 2.)*
2. **A space where doubling the distance takes 9 times as long, and doubling the reach gives 4 times the room.**
   - d_w = log 9 / log 2 ≈ 3.17;
   - d_f = 2;
   - d_s = 2 × 2 / 3.17 ≈ **1.26**.
   - Room says "2D"; a walker inside says "about 1¼".
3. **In your own words:** why does a dead end lower the spreading dimension but not the room dimension? *(Hint: the room counts the dead end's sites; the walker pays the time to go in and come back out.)*
4. **For later, open:** which systems you care about (cells, cities, the BZ dish, markets) would you expect to have d_s noticeably below d_f, and why? That is a question to bring to the gates before treating any answer as a finding.
