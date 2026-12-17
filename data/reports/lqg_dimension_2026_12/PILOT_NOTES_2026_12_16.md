# LQG dimension test: pilot notes (2026-12-16, before any freeze)

Pilot settings only: γ = 0.1 and 1.8, which are neither test nor calibration values. No test or calibration γ has been run.

1. **Correctness checks passed** (`test_lqg_dim.py`):
   - stack edges match a brute-force check (50 sequences);
   - cell-minimum law matches the reflection principle (m = 1, 8, 32);
   - in-window balls match a window twice the size, exactly, for r < r_c.
2. **Timing** (`pilot.py`, `pilot.json`). Graph build and BFS are cheap; time is dominated by the cell minima, at about 4.4 s per 2²⁰ cells with m = 32 (linear in n; m = 128 takes 23.8 s). Peak memory was 2.3 GB at 2²².
3. **Problem: the whole-plane exactness rule leaves almost no range.**
   - The exact radius r_c (distance from a root to the window's boundary cells) is small and widely spread: at n = 2²², r_c ranged 16–168 at γ = 0.1 and 2–45 at γ = 1.8.
   - Diagnostic (`pilot_boundary_diag.py`, n = 2¹⁸): the nearest boundary cell was 20 (γ = 0.1) and 5 (γ = 1.8) steps from the root, while the median distance to all cells was 247 and 194.
   - The window's region boundary passes close to typical points, so the protocol's "99% exact" r_max would be a few steps. Unusable as drafted.
4. **Prototype fix: a closed surface** (`pilot_closed_proto.py`). A correlated 2D Brownian bridge on a cycle of n cells, with cyclic visibility for L and R, has no boundary, so every ball is exact.
   - Cyclic visibility matches a brute-force check (40 cycles).
   - Timing at 2²⁰: 8–9 s for the minima (two passes), about 10 s for eight full BFS runs.
   - Single-window local slopes of ⟨ln V⟩ are noisy and drift strongly with r. Ball growth on a closed surface needs finite-size scaling, not a plateau fit.
   - On a closed surface, mean ball volume / n *is* the distance distribution, so the observable coincides with Budd–Castro's.
   - **Untested assumption:** that this bridge surface is in the LQG universality class. Its local structure is that of Brownian increments, but this is unproven (Speculative). The calibration gates C1–C3 exist to catch exactly this.


## Power check (2026-12-16): NO-GO

γ = 0.1 (practice value), sizes 2¹⁴–2²², planned window counts, m = 32, 8 workers; about 3.4 hours (log: `power_check_log.txt`; data: `power_check/`).

- d = 2.073 ± 0.062 (stat 0.026, syst 0.057); variants 2.00–2.11; local exponent over the top 4× 2.078; collapse 2.68 (unstable). DG at γ = 0.1: 2.046.
- σ_total 0.062 > 0.03: the pre-set rule says do not run the full test. Parked. See the pre-registration draft §5 item 5.
