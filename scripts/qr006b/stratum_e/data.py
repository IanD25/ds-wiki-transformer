"""Loader for stratum E: the three empirical records of Bury et al. 2021.

Forced (transition) segments are rebuilt from the raw files exactly as Bury's
compute_ews.py scripts select them. Null series come from Bury's own null
scripts, run unmodified by step0_fidelity.py, whose outputs are written to
external/derived/stratum_e/ (git-ignored; derived from CC BY-NC-SA material).

Each series is a dict: record, kind ('forced'|'null'), key, cluster, t (array),
x (array). `cluster` is the independent unit for the bootstrap: the anoxic
event ID (anoxia), the record (paleoclimate), the run (thermoacoustic forced)
or the fixed-voltage run (thermoacoustic nulls).
"""

import os

import numpy as np
import pandas as pd

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
EMP = os.path.join(REPO, "external", "bury2021", "test_empirical")
DERIVED = os.path.join(REPO, "external", "derived", "stratum_e")
PALEO_TSIDS = [1, 2, 3, 5, 6, 7, 8]   # Bury 2021 excludes N. African desertification (tsid 4)


def anoxia_forced():
    df = pd.read_csv(os.path.join(EMP, "anoxia", "data", "data_transitions.csv"))
    out = []
    for tsid in df["tsid"].unique():
        d = df[df["tsid"] == tsid]
        d = d[d["Age [ka BP]"] >= d["t_transition_start"].iloc[0]].copy()
        d["Age [ka BP]"] = -d["Age [ka BP]"]
        d = d[::-1]
        for var, col in (("Mo", "Mo [ppm]"), ("U", "U [ppm]")):
            out.append(dict(record="anoxia", kind="forced", key=f"{tsid}|{var}",
                            cluster=f"anoxia:{d['ID'].iloc[0]}",
                            t=d["Age [ka BP]"].values.astype(float), x=d[col].values.astype(float)))
    return out


def _paleo_interpolate(df):
    """Bury's paleoclimate/compute_ews.py interpolate(), reproduced."""
    df_prior = df[df["Age"] >= df["Transition"].iloc[0]].copy()
    t_inter = np.linspace(df_prior["Age"].iloc[0], df_prior["Age"].iloc[-1], len(df_prior))
    df_inter = pd.DataFrame({"Age": t_inter, "Inter": True})
    df2 = pd.concat([df_prior, df_inter]).set_index("Age")
    # pandas < 2 interpolated the numeric columns and left the object column ("Inter") as is;
    # pandas 3 raises instead, so interpolate the numeric columns explicitly (same result).
    num = ["Proxy", "Transition"]
    df2[num] = df2[num].interpolate(method="index")
    return df2[df2["Inter"] == True][["Proxy", "Transition"]].reset_index()  # noqa: E712


def paleo_forced():
    df = pd.read_csv(os.path.join(EMP, "paleoclimate", "data", "transition_data.csv"))
    out = []
    for tsid in PALEO_TSIDS:
        d = df[df["tsid"] == tsid]
        di = _paleo_interpolate(d[["Age", "Proxy", "Transition"]])
        out.append(dict(record="paleoclimate", kind="forced", key=str(tsid),
                        cluster=f"paleo:{d['Record'].iloc[0]}",
                        t=-di["Age"].values.astype(float), x=di["Proxy"].values.astype(float)))
    return out


def thermo_forced(classifier_length=1500):
    df = pd.read_csv(os.path.join(EMP, "thermoacoustic", "data", "processed_data", "df_transitions.csv"))
    out = []
    for tsid in df["tsid"].unique():
        d = df[df["tsid"] == tsid].reset_index(drop=True)
        tt = d["transition time (s)"].iloc[0]
        i = d[d["Time (s)"] <= tt].index[-1]
        p = d.iloc[i - classifier_length: i]
        out.append(dict(record="thermoacoustic", kind="forced", key=str(tsid),
                        cluster=f"thermo_run:{tsid}",
                        t=p["Time (s)"].values.astype(float), x=p["Pressure (kPa)"].values.astype(float)))
    return out


def nulls(record):
    """Null series from Bury's unmodified scripts (the `state` column of his df_ews_null)."""
    f = os.path.join(DERIVED, record, "data", "ews", "df_ews_null.csv")
    df = pd.read_csv(f)
    out = []
    if record == "anoxia":
        for (tsid, var), d in df.groupby(["tsid", "Variable label"], sort=True):
            out.append(dict(record=record, kind="null", key=f"{tsid}|{var}", cluster=None,
                            t=d["Age [ka BP]"].values.astype(float), x=d["state"].values.astype(float)))
    else:
        tcol = "Time" if "Time" in df.columns else "Time (s)"
        for (tsid, n), d in df.groupby(["tsid", "Null number"], sort=True):
            if record == "paleoclimate" and tsid not in PALEO_TSIDS:
                continue
            out.append(dict(record=record, kind="null", key=f"{tsid}|{n}", cluster=None,
                            t=d[tcol].values.astype(float), x=d["state"].values.astype(float)))
    return out


def load(record):
    forced = {"anoxia": anoxia_forced, "paleoclimate": paleo_forced, "thermoacoustic": thermo_forced}[record]()
    nl = nulls(record)
    if record == "anoxia":       # a null inherits its matched transition's event
        ev = {s["key"]: s["cluster"] for s in forced}
        for s in nl:
            s["cluster"] = ev[s["key"]]
    elif record == "paleoclimate":
        ev = {s["key"]: s["cluster"] for s in forced}
        for s in nl:
            s["cluster"] = ev[s["key"].split("|")[0]]
    else:                         # thermoacoustic nulls: two segments per fixed-voltage run
        for s in nl:
            s["cluster"] = "thermo_fixed:" + s["key"].split("|")[0]
    return forced, nl
