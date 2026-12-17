"""Analysis for the LQG dimension test (pre-registration v2, §2.3 and §3).

Finite-size collapse of the cumulative distance distribution F_n(r) (Budd & Castro
2022, eqs. 44-45, applied to the CDF), fit k_n = (n/n0)^(-1/d) (a + b (n/n0)^(-delta)),
variants for the systematic error, 8 batches for the statistical error.

Usage: python analysis.py <run_dir> [label ...]
"""
import glob, json, math, os, sys
import numpy as np
from scipy.optimize import minimize, minimize_scalar, least_squares

REF = {"1": (2.9074, 0.0009), "sqrt2": (3.5791, 0.0033), "sqrt8/3": (4.0, 0.0)}
GAMMA = {"0.1": 0.1, "1.8": 1.8, "1/4": 0.25, "3/8": 0.375, "1/2": 0.5, "5/8": 0.625,
         "3/4": 0.75, "1": 1.0, "sqrt2": math.sqrt(2), "sqrt8/3": math.sqrt(8 / 3)}
TEST = ["1/4", "3/8", "1/2", "5/8", "3/4"]


def d_dg(g):
    return 2 + g * g / 2 + g / math.sqrt(6)


def load(run_dir, label, m=32, key="F", subset=False):
    """Return {log2 n: (total curve, [8 batch curves])} for one gamma label."""
    out = {}
    tag = label.replace("/", "o")
    for fn in glob.glob(os.path.join(run_dir, f"run_{tag}_2^*_m{m}.npz")):
        z = np.load(fn)
        k = int(round(math.log2(int(z["n"]))))
        S = z[key + ("q" if subset else "")]; c = z["cnt" + ("q" if subset else "")]
        tot = S.sum(0) / c.sum()
        batches = [S[b] / c[b] for b in range(8)]
        out[k] = (tot, batches)
    return out


def interp_curve(curve, r, fill_hi):
    """Curve values at real r >= 0 (linear); 0 or the curve start below 0, fill_hi beyond."""
    R = len(curve)
    r = np.asarray(r, float)
    lo = np.clip(r, 0, R - 1)
    v = np.interp(lo, np.arange(R), curve)
    v = np.where(r < 0, curve[0], v)
    return np.where(r > R - 1, fill_hi, v)


def collapse_pair(Fn, F0, xgrid, fill_hi, k0, s_fixed=None):
    def J(params):
        k = math.exp(params[0]); s = params[1] if s_fixed is None else s_fixed
        y = interp_curve(Fn, (xgrid + s) / k - s, fill_hi)
        return float(np.mean((y - F0x) ** 2))
    F0x = interp_curve(F0, xgrid, fill_hi)
    if s_fixed is None:
        best = None
        for s0 in (0.0, 1.0, 2.0):
            r = minimize(J, [math.log(k0), s0], method="Nelder-Mead",
                         options=dict(xatol=1e-6, fatol=1e-12, maxiter=4000))
            if best is None or r.fun < best.fun:
                best = r
        return math.exp(best.x[0]), best.x[1]
    r = minimize_scalar(lambda lk: J([lk]), bracket=(math.log(k0) - 0.3, math.log(k0) + 0.3))
    return math.exp(r.x), s_fixed


def estimate(curves, key="F", n_min=14, delta=None, s_per_size=False):
    """curves: {log2 n: curve}. Returns d (and fit details)."""
    ks = sorted(k for k in curves if k >= n_min)
    k0 = ks[-1]; F0 = curves[k0]
    fill_hi = 1.0 if key == "F" else 0.0
    # x range: up to the 99th percentile of the distance at n0 (F) / where T reaches -0.01
    target = 0.99 if key == "F" else math.log(0.99)
    X = float(np.searchsorted(F0, target))
    xgrid = np.linspace(0, X, 400)
    med = lambda c: float(np.searchsorted(c, 0.5 if key == "F" else math.log(0.5)))
    res = {}
    for k in ks[:-1]:
        kinit = med(F0) / max(med(curves[k]), 1.0)
        res[k] = collapse_pair(curves[k], F0, xgrid, fill_hi, kinit)
    if not s_per_size:
        sbar = float(np.mean([v[1] for v in res.values()]))
        for k in ks[:-1]:
            res[k] = collapse_pair(curves[k], F0, xgrid, fill_hi, res[k][0], s_fixed=sbar)
    x = np.array([2.0 ** (k - k0) for k in ks[:-1]])
    y = np.array([res[k][0] for k in ks[:-1]])

    def model(p, x):
        d, a, b = p[:3]; dl = p[3] if delta is None else delta
        return x ** (-1.0 / d) * (a + b * x ** (-dl))
    p0 = [3.0, 1.0, 0.0] + ([0.5] if delta is None else [])
    lb = [1.5, 0.5, -1.0] + ([0.05] if delta is None else [])
    ub = [6.0, 1.5, 1.0] + ([1.5] if delta is None else [])
    fit = least_squares(lambda p: (model(p, x) - y) / y, p0, bounds=(lb, ub))
    return float(fit.x[0]), dict(k=y.tolist(), params=fit.x.tolist())


# --- Primary estimator (draft v2.1): finite-size scaling of the distance scale -------
# For each size n, the mean (or median) distance from a typical root to a uniform cell,
# m(n) = sum_r (1 - F_n(r)). Fit ln m(n) = c + ln(n)/d + ln(1 + B n^(-delta)).

def dist_scale(F, stat="mean"):
    if stat == "mean":
        return float(np.sum(1.0 - F))
    return float(np.interp(0.5, F, np.arange(len(F))))


def estimate_scale(curves, delta=0.5, n_min=14, stat="mean"):
    ks = sorted(k for k in curves if k >= n_min)
    x = np.array(ks, float); N = 2.0 ** x
    y = np.log([dist_scale(curves[k], stat) for k in ks])
    if delta is None:
        r = least_squares(lambda p: p[0] + np.log(N) / p[1] - y, [0.0, 3.0],
                          bounds=([-50, 1.2], [50, 8]))
    else:
        r = least_squares(lambda p: p[0] + np.log(N) / p[1] + np.log1p(p[2] * N ** (-delta)) - y,
                          [0.0, 3.0, 0.0], bounds=([-50, 1.2, -0.99], [50, 8, 50]))
    return float(r.x[1])


SCALE_VARIANTS = [dict(delta=0.25), dict(delta=1.0), dict(delta=None),
                  dict(n_min=16), dict(n_min=18), dict(stat="median")]


def analyse(run_dir, label, key="F", m=32, subset=False, n_max_log2=None):
    data = load(run_dir, label, m, "F", subset)
    if n_max_log2 is not None:
        data = {k: v for k, v in data.items() if k <= n_max_log2}
    if len(data) < 4:
        return None
    tot = {k: v[0] for k, v in data.items()}
    d_primary = estimate_scale(tot)
    vals = [d_primary] + [estimate_scale(tot, **{**dict(delta=0.5), **v}) for v in SCALE_VARIANTS
                          if v.get("n_min", 14) <= max(tot) - 3]
    syst = (max(vals) - min(vals)) / 2
    db = [estimate_scale({k: v[1][b] for k, v in data.items()}) for b in range(8)]
    stat = float(np.std(db, ddof=1) / math.sqrt(8))
    # secondary, descriptive: Budd-Castro-style collapse of the full curve
    try:
        collapse_d = estimate(tot, "F")[0]
    except Exception:
        collapse_d = None
    return dict(label=label, gamma=GAMMA[label], d=d_primary, stat=stat, syst=syst,
                total=math.hypot(stat, syst), variants=vals, batches=db,
                sizes=sorted(tot), collapse_d=collapse_d,
                local_d_top=float(math.log(4) / math.log(dist_scale(tot[max(tot)]) /
                                                         dist_scale(tot[max(tot) - 2]))))


def verdict(results):
    """§3.1-3.2 decision rules from per-gamma results (primary curve, m = 32)."""
    out = {}
    for lab, (ref, tol) in (("1", (2.9074, 0.015)), ("sqrt2", (3.5791, 0.03)), ("sqrt8/3", (4.0, 0.10))):
        r = results.get(lab)
        out["C" + {"1": "1", "sqrt2": "2", "sqrt8/3": "3"}[lab]] = (
            None if r is None else abs(r["d"] - ref) <= max(2 * r["total"], tol))
    calibrated = all(out.get(c) for c in ("C1", "C2", "C3"))
    z = {}
    for lab in TEST:
        r = results.get(lab)
        if r:
            z[lab] = (r["d"] - d_dg(r["gamma"])) / r["total"]
    out["z"] = z
    if not calibrated:
        out["verdict"] = "NOT CALIBRATED (or calibration incomplete)"
    elif len(z) < len(TEST):
        out["verdict"] = "INCOMPLETE"
    else:
        pos = sum(v >= 3 for v in z.values()); neg = sum(v <= -3 for v in z.values())
        small_err = all(results[l]["total"] <= 0.012 for l in ("1/4", "3/8", "1/2", "5/8"))
        if pos >= 2 or neg >= 2:
            out["verdict"] = "DEVIATES"
        elif all(abs(v) < 2 for v in z.values()) and small_err:
            out["verdict"] = "CONSISTENT"
        else:
            out["verdict"] = "INCONCLUSIVE"
    return out


if __name__ == "__main__":
    run_dir = sys.argv[1]
    labels = sys.argv[2:] or list(GAMMA)
    results = {}
    for lab in labels:
        r = analyse(run_dir, lab)
        if r:
            results[lab] = r
            print(f"{lab:8s} d = {r['d']:.4f} ± {r['total']:.4f} (stat {r['stat']:.4f}, syst {r['syst']:.4f})"
                  f"  DG {d_dg(r['gamma']):.4f}  collapse {r['collapse_d']}  local(top 4x) {r['local_d_top']:.3f}"
                  f"  variants {[round(v, 3) for v in r['variants']]}")
    c4 = {}
    for lab in ("1/4", "1"):
        a = analyse(run_dir, lab, m=32, subset=True, n_max_log2=20)
        b = analyse(run_dir, lab, m=128, n_max_log2=20)
        if a and b:
            tol = 1.5 * math.hypot(a["total"], b["total"])
            c4[lab] = dict(d32=a["d"], d128=b["d"], tol=tol, ok=abs(a["d"] - b["d"]) <= tol)
            print(f"C4 {lab}: m=32 {a['d']:.4f}  m=128 {b['d']:.4f}  |diff| {abs(a['d']-b['d']):.4f}  tol {tol:.4f}")
    out = dict(results=results, decision=verdict(results), C4=c4)
    json.dump(out, open(os.path.join(run_dir, "analysis.json"), "w"), indent=1, default=float)
    print(json.dumps(out["decision"], indent=1, default=float))
