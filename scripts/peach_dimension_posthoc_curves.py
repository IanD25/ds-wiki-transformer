#!/usr/bin/env python3
"""POST-HOC (not pre-registered; no verdict rests on it): global dimension curves 𝔇(τ)
for one RGG seed per d against the calibration tori, to see where max_τ 𝔇 is attained.
Writes data/reports/peach_dimension_2026_12/posthoc_curves.json"""
import importlib.util, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("pd", ROOT / "scripts/peach_dimension_2026_12_14.py")
pd = importlib.util.module_from_spec(s); s.loader.exec_module(pd)
T = pd.TAUS
objs = {"RGG2 seed0": (pd.dfig.periodic_rgg(5000, 2, 0.03, 0), 50),
        "torus2 L71": (pd.torus(2, 71), 1), "torus3 L17": (pd.torus(3, 17), 1),
        "RGG3 seed0": (pd.dfig.periodic_rgg(5000, 3, 0.09, 0), 50),
        "torus3 L8": (pd.torus(3, 8), 1), "torus4 L8": (pd.torus(4, 8), 1), "torus4 L6": (pd.torus(4, 6), 1)}
out = {}
grid = [1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1.0, 3.0]
for name, (A, ns) in objs.items():
    D, _ = pd.local_dims(A, pd.sample_sources(A.shape[0], ns, 0), T)
    G = np.nanmean(D, axis=0)
    out[name] = {f"{g:g}": (None if np.isnan(G[np.argmin(abs(T - g))]) else round(float(G[np.argmin(abs(T - g))]), 3)) for g in grid}
    print(name, out[name], flush=True)
(ROOT / "data/reports/peach_dimension_2026_12/posthoc_curves.json").write_text(json.dumps(out, indent=1))
