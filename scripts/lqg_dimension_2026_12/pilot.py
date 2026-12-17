"""Timing pilot (pre-registration §2.4): gamma in {0.1, 1.8} only.
Records per-phase timings and the exact-radius distribution r_c, to fix n_max and the
number of windows by the 72-hour rule. Not a test object; no d estimate is used."""
import json, time, os, resource
import numpy as np
import lqg_dim as q

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "data", "reports",
                   "lqg_dimension_2026_12")
os.makedirs(OUT, exist_ok=True)


def one(n, m, gamma, seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    t0 = time.time()
    mL, mR = q.cell_minima(n, m, q.rho_of(gamma), rng)
    t1 = time.time()
    indptr, idx, bm, _ = q.build_from_minima(mL, mR)
    t2 = time.time()
    dist = -np.ones(n, np.int64); queue = np.empty(n, np.int64)
    rcs = []; Vend = []
    for r0 in q.roots_for(n, 8):
        V, rc = q.ball_profile(indptr, idx, bm, r0, 1 << 20, dist, queue)
        rcs.append(int(rc)); Vend.append(int(V[-1]) if rc > 0 else 0)
    t3 = time.time()
    return dict(n=n, m=m, gamma=gamma, seed=seed, t_minima=t1 - t0, t_graph=t2 - t1,
                t_bfs=t3 - t2, r_c=rcs, ball_at_rc_minus_1=Vend,
                edges=int(len(idx) // 2), boundary_cells=int(bm.sum()))


if __name__ == "__main__":
    # warm up numba
    one(1 << 10, 4, 1.0, 0)
    plan = [(1 << 16, 32, g, 8) for g in (0.1, 1.8)] + \
           [(1 << 20, 32, g, 4) for g in (0.1, 1.8)] + \
           [(1 << 22, 32, g, 1) for g in (0.1, 1.8)] + \
           [(1 << 20, 128, 0.1, 1)]
    res = []
    for n, m, g, W in plan:
        for w in range(W):
            r = one(n, m, g, 1000 + w)
            res.append(r)
            print(f"n=2^{int(np.log2(n))} m={m} g={g} w={w}: minima {r['t_minima']:.1f}s "
                  f"graph {r['t_graph']:.1f}s bfs {r['t_bfs']:.1f}s  r_c={r['r_c']}", flush=True)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9
    json.dump(dict(results=res, peak_rss_gb=peak), open(os.path.join(OUT, "pilot.json"), "w"),
              indent=1)
    print("peak RSS GB", round(peak, 2))
