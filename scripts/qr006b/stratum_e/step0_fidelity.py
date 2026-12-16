"""Stratum E, Step 0: fidelity check (plan §4, Step 0). Results stay closed until it passes.

A. Runs Bury et al. 2021's UNMODIFIED empirical scripts (compute_ews, null
   generation, compute_ktau) on a scratch copy of each record, then rebuilds
   his classical ROC (variance and lag-1 AC Kendall tau; 10 predictions per
   series in the late [0.8, 1] and early [0.6, 0.8] intervals) and compares
   the AUCs with the ROC tables shipped in his repository. Pass: |diff| <= 0.01.
B. Checks that our loader (data.py) rebuilds his forced segments exactly
   (his `state` column), max |diff| <= 1e-9.
C. Reports, without a pass rule, the largest difference between the regenerated
   Kendall-tau tables and the shipped ones (environment / library versions).

Plotting and ML modules imported but unused by these scripts are stubbed if
missing. Bury's scripts are not edited. Derived outputs go to
external/derived/stratum_e/ (git-ignored).

Usage (from scripts/): ../.venv-qr006b/bin/python -m qr006b.stratum_e.step0_fidelity OUTDIR
"""

import json
import os
import runpy
import shutil
import sys
import types

import numpy as np
import pandas as pd

from . import data as D

SCRIPTS = {"anoxia": ["compute_ews.py", "generate_nulls_ar1.py", "compute_ktau.py"],
           "paleoclimate": ["compute_ews.py", "generate_nulls_ar1.py", "compute_ktau.py"],
           "thermoacoustic": ["compute_ews.py", "compute_ktau.py"]}
ROC_FILE = {"anoxia": "df_roc_anoxia_{}.csv", "paleoclimate": "df_roc_dakos_{}.csv",
            "thermoacoustic": "df_roc_thermo_{}.csv"}
STUBS = ["seaborn", "sklearn", "sklearn.metrics", "plotly", "plotly.express", "plotly.subplots",
         "plotly.graph_objs", "plotly.graph_objects", "plotly.io"]


def _stub_all():
    for name in STUBS:
        if name in sys.modules:
            continue
        try:
            __import__(name)
        except ImportError:
            mod = types.ModuleType(name)
            sys.modules[name] = mod
            parent, _, child = name.rpartition(".")
            if parent and parent in sys.modules:
                setattr(sys.modules[parent], child, mod)


def _legacy_interpolate_shim():
    """Restore pandas < 2 DataFrame.interpolate behaviour for mixed dtypes: interpolate the
    numeric columns, leave object columns untouched. Bury's paleoclimate interpolate() relies on
    it; pandas 3 raises TypeError instead. His script itself is not edited."""
    orig = pd.DataFrame.interpolate

    def interp(self, *a, **k):
        obj = self.select_dtypes(include="object").columns
        if len(obj) == 0 or len(obj) == self.shape[1]:
            return orig(self, *a, **k)
        out = self.copy()
        num = [c for c in self.columns if c not in obj]
        out[num] = orig(self[num], *a, **k)
        return out
    pd.DataFrame.interpolate = interp
    return orig


def _run(script, workdir):
    old = os.getcwd()
    os.chdir(workdir)
    try:
        runpy.run_path(script, run_name="__main__")
    finally:
        os.chdir(old)


def auc(pos, neg):
    """Area under the ROC curve with ties counted half (equals sklearn roc_curve + auc)."""
    pos = np.asarray(pos, float); neg = np.asarray(neg, float)
    gt = (pos[:, None] > neg[None, :]).sum(); eq = (pos[:, None] == neg[None, :]).sum()
    return float((gt + 0.5 * eq) / (len(pos) * len(neg)))


def _pick(df_k, tcol, t0, t1, n=10):
    k = df_k[(df_k[tcol] >= t0) & (df_k[tcol] <= t1)]
    idx = np.round(np.linspace(0, len(k) - 1, n)).astype(int)
    return k.iloc[idx]


def bury_roc(record, work, which):
    """Rebuild Bury's ktau-based ROC selections from the regenerated tables."""
    rel = (0.8, 1.0) if which == "late" else (0.6, 0.8)
    e = os.path.join(work, "data", "ews")
    ef = pd.read_csv(os.path.join(e, "df_ews_forced.csv"))
    kf = pd.read_csv(os.path.join(e, "df_ktau_forced.csv"))
    kn = pd.read_csv(os.path.join(e, "df_ktau_null.csv"))
    preds_f, preds_n = [], []
    if record == "anoxia":
        t = "Age [ka BP]"
        for tsid in ef["tsid"].unique():
            for var in ["U", "Mo"]:
                d = ef[(ef["tsid"] == tsid) & (ef["Variable label"] == var)]
                t0, tt = d[t].iloc[0], d[t].iloc[-1]
                a, b = t0 + (tt - t0) * rel[0], t0 + (tt - t0) * rel[1]
                preds_f.append(_pick(kf[(kf["tsid"] == tsid) & (kf["Variable label"] == var)], t, a, b))
                preds_n.append(_pick(kn[(kn["tsid"] == tsid) & (kn["Variable label"] == var)], t, a, b))
    elif record == "paleoclimate":
        t = "Time"
        for tsid in D.PALEO_TSIDS:
            d = ef[ef["tsid"] == tsid]
            t0, tt = d[t].iloc[0], d[t].iloc[-1]
            a, b = t0 + (tt - t0) * rel[0], t0 + (tt - t0) * rel[1]
            preds_f.append(_pick(kf[kf["tsid"] == tsid], t, a, b))
            for nn in range(1, 11):
                preds_n.append(_pick(kn[(kn["tsid"] == tsid) & (kn["Null number"] == nn)], t, a, b))
    else:
        t = "Time"
        en = pd.read_csv(os.path.join(e, "df_ews_null.csv"))
        ef["Time"] = ef["Time (s)"]; en["Time"] = en["Time (s)"]
        for tsid in ef["tsid"].unique():
            d = ef[ef["tsid"] == tsid]
            t0, tt = d[t].iloc[0], d[t].iloc[-1]
            a, b = t0 + (tt - t0) * rel[0], t0 + (tt - t0) * rel[1]
            preds_f.append(_pick(kf[kf["tsid"] == tsid], t, a, b))
        for tsid in en["tsid"].unique():
            for nn in (1, 2):
                d = en[(en["tsid"] == tsid) & (en["Null number"] == nn)]
                t0, tt = d[t].iloc[0], d[t].iloc[-1]
                a, b = t0 + (tt - t0) * rel[0], t0 + (tt - t0) * rel[1]
                preds_n.append(_pick(kn[(kn["tsid"] == tsid) & (kn["Null number"] == nn)], t, a, b))
    pf = pd.concat(preds_f); pn = pd.concat(preds_n)
    pf["truth"] = 1; pn["truth"] = 0
    allp = pd.concat([pf, pn]).dropna(subset=["ktau_variance", "ktau_ac"])   # Bury: df_ktau_preds.dropna()
    out = {}
    for name, col in (("Variance", "ktau_variance"), ("Lag-1 AC", "ktau_ac")):
        out[name] = auc(allp.loc[allp["truth"] == 1, col], allp.loc[allp["truth"] == 0, col])
    return out


def published(record, which):
    df = pd.read_csv(os.path.join(D.EMP, record, "data", "roc", ROC_FILE[record].format(which)))
    return {k: float(df[df["ews"] == k]["auc"].iloc[0]) for k in ("Variance", "Lag-1 AC")}


def ktau_shipped_diff(record, work):
    out = {}
    for kind in ("forced", "null"):
        a = pd.read_csv(os.path.join(work, "data", "ews", f"df_ktau_{kind}.csv"))
        b = pd.read_csv(os.path.join(D.EMP, record, "data", "ews", f"df_ktau_{kind}.csv"))
        out[kind] = {}
        for col in ("ktau_variance", "ktau_ac"):
            if len(a) != len(b):
                out[kind][col] = f"row count {len(a)} vs {len(b)}"
                continue
            dif = np.abs(a[col].values - b[col].values)
            out[kind][col] = float(np.nanmax(dif)) if np.isfinite(dif).any() else 0.0
    return out


def loader_diff(record, work):
    ef = pd.read_csv(os.path.join(work, "data", "ews", "df_ews_forced.csv"))
    forced, _ = D.load(record)
    worst = 0.0
    for s in forced:
        if record == "anoxia":
            tsid, var = s["key"].split("|")
            d = ef[(ef["tsid"] == int(tsid)) & (ef["Variable label"] == var)]
        else:
            d = ef[ef["tsid"] == int(s["key"])]
        if len(d) != len(s["x"]):
            return f"length mismatch at {s['key']}: {len(d)} vs {len(s['x'])}"
        worst = max(worst, float(np.max(np.abs(d["state"].values - s["x"]))))
    return worst


def main(outdir):
    _stub_all()
    _legacy_interpolate_shim()
    import matplotlib
    matplotlib.use("Agg")
    report = {}
    for record, scripts in SCRIPTS.items():
        work = os.path.join(D.DERIVED, record)
        if os.path.exists(work):
            shutil.rmtree(work)
        shutil.copytree(os.path.join(D.EMP, record), work)
        for sub in ("ews", "resids", "nulls"):
            os.makedirs(os.path.join(work, "data", sub), exist_ok=True)
        for s in scripts:
            print(f"[{record}] running {s}", flush=True)
            _run(os.path.join(work, s), work)
        r = {"auc": {}, "loader_max_abs_diff": loader_diff(record, work),
             "ktau_regenerated_vs_shipped": ktau_shipped_diff(record, work)}
        for which in ("late", "early"):
            ours, pub = bury_roc(record, work, which), published(record, which)
            r["auc"][which] = {k: {"ours": ours[k], "published": pub[k], "diff": ours[k] - pub[k]} for k in ours}
        report[record] = r
        print(record, json.dumps(r, indent=1), flush=True)
    os.makedirs(outdir, exist_ok=True)
    worst_auc = max(abs(v["diff"]) for r in report.values() for w in r["auc"].values() for v in w.values())
    loader_ok = all(isinstance(r["loader_max_abs_diff"], float) and r["loader_max_abs_diff"] <= 1e-9 for r in report.values())
    report["_verdict"] = {"worst_auc_diff": worst_auc, "auc_pass": worst_auc <= 0.01, "loader_pass": loader_ok,
                          "PASS": bool(worst_auc <= 0.01 and loader_ok)}
    with open(os.path.join(outdir, "step0_fidelity.json"), "w") as fh:
        json.dump(report, fh, indent=2)
    print("VERDICT", report["_verdict"])


if __name__ == "__main__":
    main(sys.argv[1])
