"""QR-006b stratum E, Steps 1-3 (pre-registration §11, deviation D4).

Run from scripts/:
    ../.venv-qr006b/bin/python -m qr006b.stratum_e.run_e ../data/reports/qr006b_stratum_e

Per-series Kendall taus (derived from CC BY-NC-SA data) are cached under
external/derived/stratum_e/ (git-ignored). Only the summary JSON goes to the
report directory.
"""

import json
import os
import pickle
import sys
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from .. import config as C
from .. import pipeline as P
from .. import score as S
from ..preprocess import gaussian_residuals, lowess_residuals
from . import data as D

RECORDS = ("anoxia", "paleoclimate", "thermoacoustic")
INFO = ["I1_mi", "I3_pe", "I4_sampen", "I5_fi", "I6_rpde"]
BASE = ["B1_ac1", "B2_rank_ac1", "B3_var", "B4_mad", "B5_skew", "B6_kurt", "B7_bc",
        "B8_crad", "B9_stable_gamma", "B10_restoring", "B11_diffusion", "B12_jump"]
# D4: learned directions from C0's calibration split (confirmatory results.json)
C0_LEARNED = {"I6_rpde": 1, "B5_skew": -1, "B6_kurt": 1, "B12_jump": -1, "x_rpde_m3": 1}
LEARNED = ("I6_rpde", "B5_skew", "B6_kurt", "B12_jump")
N_SURR = 10
IAAFT_MAX = 500
SEED_BOOT = 20261215
# Dakos 2008 Table S3 bandwidths (data points), as in Bury's paleoclimate/compute_ews.py
PALEO_BW = {"End of greenhouse Earth": 25, "End of Younger Dryas": 100, "End of glaciation I": 25,
            "Bolling-Allerod transition": 25, "End of glaciation II": 25,
            "End of glaciation III": 10, "End of glaciation IV": 50}
NAMES = P.indicator_names(False)


# D4 implementation note: the frozen Kramers-Moyal estimator needs >= nbins + 1
# points per window; below that B10-B12 are undefined (NaN -> ties, A20).
from ..indicators import baselines as _B  # noqa: E402

_km_frozen = _B.km_indicators


def _km_guarded(w, nbins, ncentral, dt):
    if w.shape[0] - 1 < nbins:
        return np.nan, np.nan, np.nan
    return _km_frozen(w, nbins, ncentral, dt)


_B.km_indicators = _km_guarded


def signs():
    return np.array([C0_LEARNED.get(n, P.DIRECTION.get(n, 0)) or 1 for n in NAMES], float)


# ------------------------------------------------------------------ IAAFT --
def iaaft(r, rng, max_iter=IAAFT_MAX):
    """Schreiber & Schmitz 1996: same amplitude spectrum and same values as r."""
    r = np.asarray(r, float)
    n = len(r)
    amp = np.abs(np.fft.rfft(r))
    vals = np.sort(r)
    s = rng.permutation(r)
    prev = None
    for _ in range(max_iter):
        ph = np.angle(np.fft.rfft(s))
        s = np.fft.irfft(amp * np.exp(1j * ph), n=n)
        rank = np.argsort(np.argsort(s))
        s = vals[rank]
        if prev is not None and np.array_equal(rank, prev):
            break
        prev = rank
    return s


def surrogates(series):
    out = []
    for s in series:
        x = s["x"]
        res = lowess_residuals(x)
        trend = x - res
        for k in range(N_SURR):
            rng = np.random.default_rng(zlib.crc32(f"{s['record']}|{s['key']}|surr{k}".encode()))
            out.append(dict(s, kind="iaaft", key=f"{s['key']}|s{k}", parent=s["key"],
                            x=trend + iaaft(res, rng)))
    return out


# ------------------------------------------------------------ indicators --
def _detrender(mode, bw_frac=None):
    if mode == "lowess":
        return lowess_residuals
    if mode == "gaussian":
        return lambda v: gaussian_residuals(v, bw=bw_frac)
    if mode == "none":
        return lambda v: v - v.mean()
    raise ValueError(mode)


def _task(args):
    x, variant, bw_points = args
    X = np.asarray(x, float)[:, None]
    L = len(x)
    if variant == "primary":
        detr = _detrender("lowess")
        tau = P._offline(X, L, C.WINDOW, detr, None, False, None)[0]
        Lc = int(C.CUT_PRIMARY * L)
        tau80 = P._offline(X, Lc, C.WINDOW, detr, None, False, None)[0]
        return {"full": tau, "cut80": tau80}
    if variant == "bury":
        detr = _detrender("lowess") if bw_points is None else _detrender("gaussian", bw_points / L)
        return {"full": P._offline(X, L, C.WINDOW_SENS, detr, None, False, None)[0]}
    if variant == "nodetrend":
        return {"full": P._offline(X, L, C.WINDOW, _detrender("none"), None, False, None)[0]}
    raise ValueError(variant)


def _bury_bw(rec, s, L):
    """Step 3a detrending, in data points (None = Lowess 0.2 for the tube)."""
    if rec == "anoxia":
        return 0.09 * L
    if rec == "paleoclimate":
        return PALEO_BW[s["cluster"].split(":", 1)[1]]
    return None


def compute_all(workers):
    jobs, meta = [], []
    for rec in RECORDS:
        forced, nulls = D.load(rec)
        surr = surrogates(forced)
        for s in forced + nulls + surr:
            jobs.append((s["x"], "primary", None))
            meta.append((rec, s["kind"], s["key"], s["cluster"], "primary"))
        for s in forced + nulls:
            for v in ("bury", "nodetrend"):
                jobs.append((s["x"], v, _bury_bw(rec, s, len(s["x"])) if v == "bury" else None))
                meta.append((rec, s["kind"], s["key"], s["cluster"], v))
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_task, jobs, chunksize=4))
    return [dict(record=m[0], kind=m[1], key=m[2], cluster=m[3], variant=m[4], tau=r)
            for m, r in zip(meta, res)]


# --------------------------------------------------------------- scoring --
def _sets(rows, rec, variant, null_kind, score):
    pos = [r for r in rows if r["record"] == rec and r["variant"] == variant and r["kind"] == "forced"]
    neg = [r for r in rows if r["record"] == rec and r["variant"] == variant and r["kind"] == null_kind]
    sg = signs()
    Pm = np.array([r["tau"][score] for r in pos]) * sg
    Nm = np.array([r["tau"][score] for r in neg]) * sg
    pc = np.array([r["cluster"] for r in pos])
    nc = np.array([r["cluster"] for r in neg])
    return Pm, Nm, pc, nc


def _boot(Pm, Nm, pc, nc, joint, n_boot, seed):
    rng = np.random.default_rng(seed)
    upc = np.unique(pc)
    unc = np.unique(nc)
    pidx = {c: np.flatnonzero(pc == c) for c in upc}
    nidx = {c: np.flatnonzero(nc == c) for c in unc}
    out = np.empty((n_boot, Pm.shape[1]))
    for b in range(n_boot):
        cp = rng.choice(upc, len(upc))
        cn = cp if joint else rng.choice(unc, len(unc))
        ip = np.concatenate([pidx[c] for c in cp])
        ineg = np.concatenate([nidx[c] for c in cn if c in nidx])
        out[b] = S._auc_matrix(Pm[ip], Nm[ineg])
    return out


def evaluate(rows, rec, variant, null_kind, score, n_boot):
    Pm, Nm, pc, nc = _sets(rows, rec, variant, null_kind, score)
    joint = not (rec == "thermoacoustic" and null_kind == "null")
    auc = S._auc_matrix(Pm, Nm)
    seed = zlib.crc32(f"{SEED_BOOT}|{rec}|{variant}|{null_kind}|{score}".encode())
    B = _boot(Pm, Nm, pc, nc, joint, n_boot, seed)
    j = {n: i for i, n in enumerate(NAMES)}
    best = max(BASE, key=lambda n: auc[j[n]])

    def ci(v):
        return [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))]

    rows_out = {}
    for n in NAMES:
        d = dict(auc=float(auc[j[n]]), ci=ci(B[:, j[n]]))
        if n in LEARNED:
            d["auc_other_direction"] = float(1 - auc[j[n]])
        if n in INFO:
            for tag, ref in (("B1_ac1", "B1_ac1"), ("B3_var", "B3_var"), ("best", best)):
                d["d_" + tag] = float(auc[j[n]] - auc[j[ref]])
                d["d_" + tag + "_ci"] = ci(B[:, j[n]] - B[:, j[ref]])
        rows_out[n] = d
    return dict(n_pos=int(len(Pm)), n_neg=int(len(Nm)), clusters_pos=int(len(np.unique(pc))),
                clusters_neg=int(len(np.unique(nc))), best_baseline=best, rows=rows_out)


def summarise(rows, n_boot):
    out = {"step1": {}, "step2": {}, "step3_bury": {}, "step3_nodetrend": {}}
    for rec in RECORDS:
        out["step1"][rec] = {sc: evaluate(rows, rec, "primary", "null", sc, n_boot) for sc in ("full", "cut80")}
        out["step2"][rec] = {sc: evaluate(rows, rec, "primary", "iaaft", sc, n_boot) for sc in ("full", "cut80")}
        out["step3_bury"][rec] = evaluate(rows, rec, "bury", "null", "full", n_boot)
        out["step3_nodetrend"][rec] = evaluate(rows, rec, "nodetrend", "null", "full", n_boot)

    def beats_both(res, n):
        r = res["rows"][n]
        return r["d_B1_ac1"] >= C.DELTA_AUC_MIN and r["d_B3_var"] >= C.DELTA_AUC_MIN

    flags = {}
    for n in INFO:
        bury = [rec for rec in RECORDS if beats_both(out["step1"][rec]["full"], n)]
        surr = [rec for rec in RECORDS if beats_both(out["step2"][rec]["full"], n)]
        both = [r for r in bury if r in surr]
        flags[n] = dict(records_bury_null=bury, records_iaaft_null=surr, records_both=both,
                        flagged=len(both) >= 2, bury_null_only_2of3=len(bury) >= 2)

    def margin(res):
        rr = res["rows"]
        return max(rr[n]["auc"] - max(rr["B1_ac1"]["auc"], rr["B3_var"]["auc"]) for n in INFO)

    least_bad = {k: {rec: margin(out[k][rec]["full"]) for rec in RECORDS} for k in ("step1", "step2")}
    out["flags"] = flags
    out["predictions"] = dict(
        no_info_flagged=not any(f["flagged"] for f in flags.values()),
        bury_null_win_2of3=any(f["bury_null_only_2of3"] for f in flags.values()),
        least_bad_margin=least_bad,
        thermo_least_bad_bury_null=max(least_bad["step1"], key=least_bad["step1"].get) == "thermoacoustic",
    )
    return out


def main(outdir, workers=8, n_boot=C.N_BOOT):
    os.makedirs(outdir, exist_ok=True)
    cache = os.path.join(D.DERIVED, "taus_stepE.pkl")
    if os.path.exists(cache):
        rows = pickle.load(open(cache, "rb"))
    else:
        rows = compute_all(workers)
        os.makedirs(D.DERIVED, exist_ok=True)
        pickle.dump(rows, open(cache, "wb"))
    nan_frac = {}
    for rec in RECORDS:
        T = np.array([r["tau"]["full"] for r in rows if r["record"] == rec and r["variant"] == "primary"])
        nan_frac[rec] = {n: float(np.isnan(T[:, i]).mean()) for i, n in enumerate(NAMES) if np.isnan(T[:, i]).any()}
    summ = summarise(rows, n_boot)
    summ["undefined_tau_fraction_primary"] = nan_frac
    summ["meta"] = dict(names=NAMES, c0_learned=C0_LEARNED, n_surrogates=N_SURR, n_boot=n_boot,
                        seed_boot=SEED_BOOT, delta_min=C.DELTA_AUC_MIN)
    with open(os.path.join(outdir, "stepE_results.json"), "w") as fh:
        json.dump(summ, fh, indent=1)
    print(json.dumps(dict(flags=summ["flags"], predictions=summ["predictions"]), indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
