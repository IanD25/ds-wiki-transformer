"""Parallel runner for the closed bridge-cycle mated-CRT map (pre-registration v2).

Each task = one window (gamma, n, m, window index) -> per-root distance histograms.
Seeds are a fixed function of (gamma label, log2 n, m, window index).
Usage:
  python runner.py pilot2            # timing on gamma 0.1 and 1.8 only
  python runner.py run <plan.json>   # frozen run (after the freeze only)
"""
import json, math, os, sys, time
import numpy as np
from multiprocessing import get_context

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "data", "reports", "lqg_dimension_2026_12")

GAMMA_LABELS = {"0.1": 0.1, "1.8": 1.8,                       # pilot only
                "1/4": 0.25, "3/8": 0.375, "1/2": 0.5, "5/8": 0.625, "3/4": 0.75,
                "1": 1.0, "sqrt2": math.sqrt(2), "sqrt8/3": math.sqrt(8 / 3)}
LABEL_ID = {k: i for i, k in enumerate(GAMMA_LABELS)}


def seed_for(label, n, m, w):
    return (LABEL_ID[label] * 10**9 + int(round(math.log2(n))) * 10**7
            + (0 if m == 32 else 5 * 10**6) + w)


def run_window(task):
    import lqg_dim as q
    label, n, m, w = task
    t0 = time.time()
    mL, mR = q.cell_minima_bridge(n, m, q.rho_of(GAMMA_LABELS[label]), seed_for(label, n, m, w))
    indptr, idx = q.build_closed(mL, mR)
    del mL, mR
    dist = -np.ones(n, np.int64); queue = np.empty(n, np.int64)
    hists = []
    for r0 in q.roots_for(n, 8):
        V = q.full_ball_profile(indptr, idx, r0, dist, queue)   # cumulative counts
        hists.append(V.astype(np.int64))
    return dict(label=label, n=n, m=m, w=w, V=hists, secs=time.time() - t0)


def pool(workers):
    sys.path.insert(0, HERE)
    return get_context("spawn").Pool(workers, initializer=sys.path.insert, initargs=(0, HERE))


def pilot2():
    os.makedirs(OUT, exist_ok=True)
    res = {}
    for n, workers, W in ((1 << 20, 8, 16), (1 << 22, 8, 8), (1 << 24, 5, 5)):
        for label in ("0.1", "1.8"):
            tasks = [(label, n, 32, w) for w in range(W)]
            t0 = time.time()
            with pool(workers) as p:
                out = p.map(run_window, tasks)
            wall = time.time() - t0
            per = [o["secs"] for o in out]
            ecc = [len(v) for o in out for v in o["V"]]
            res[f"{label}_2^{int(math.log2(n))}"] = dict(
                workers=workers, windows=W, wall_s=wall, windows_per_hour=W / wall * 3600,
                mean_window_s=float(np.mean(per)), ecc_median=int(np.median(ecc)))
            print(label, f"n=2^{int(math.log2(n))}", res[f"{label}_2^{int(math.log2(n))}"], flush=True)
    json.dump(res, open(os.path.join(OUT, "pilot2_timing.json"), "w"), indent=1)


def _accumulate(results, W, n):
    """Per batch b = w % 8: sum over roots of V(r)/n and of ln(V(r)/n), padded with
    V = n beyond each root's eccentricity. Also the same sums over windows w < W/4
    (the C4 comparison subset)."""
    R = max(len(v) for o in results for v in o["V"])
    F = np.zeros((8, R)); T = np.zeros((8, R)); cnt = np.zeros(8, np.int64)
    Fq = np.zeros((8, R)); Tq = np.zeros((8, R)); cntq = np.zeros(8, np.int64)
    q4 = max(1, W // 4)
    for o in results:
        b = o["w"] % 8
        for v in o["V"]:
            full = np.full(R, n, dtype=np.float64); full[:len(v)] = v
            f = full / n; t = np.log(f)
            F[b] += f; T[b] += t; cnt[b] += 1
            if o["w"] < q4:
                Fq[b] += f; Tq[b] += t; cntq[b] += 1
    return dict(F=F, T=T, cnt=cnt, Fq=Fq, Tq=Tq, cntq=cntq, n=n, W=W,
                secs=np.array([o["secs"] for o in results]))


def run(plan_path):
    plan = json.load(open(plan_path))
    out_dir = os.path.join(HERE, "..", "..", plan["out"])
    os.makedirs(out_dir, exist_ok=True)
    jobs = []
    for label in plan["gammas"]:
        for k in plan["sizes_log2"]:
            W = min(4096, plan["W_max"] * 2 ** (plan["n_max_log2"] - k))
            jobs.append((label, k, plan["m"], W))
    c4 = plan.get("c4")
    if c4:
        for label in c4["gammas"]:
            for k in c4["sizes_log2"]:
                W = min(4096, plan["W_max"] * 2 ** (plan["n_max_log2"] - k))
                jobs.append((label, k, c4["m"], max(8, int(W * c4["fraction"]))))
    for label, k, m, W in jobs:
        fn = os.path.join(out_dir, f"run_{label.replace('/', 'o')}_2^{k}_m{m}.npz")
        if os.path.exists(fn):
            print("skip (done)", fn, flush=True); continue
        n = 1 << k
        workers = plan["workers"].get(str(k), plan["workers"]["default"])
        t0 = time.time()
        with pool(workers) as p:
            res = p.map(run_window, [(label, n, m, w) for w in range(W)],
                        chunksize=max(1, W // (workers * 8)))
        acc = _accumulate(res, W, n)
        np.savez_compressed(fn, label=label, **acc)
        print(f"{label} n=2^{k} m={m} W={W}: {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "pilot2":
        pilot2()
    elif sys.argv[1] == "run":
        run(sys.argv[2])
