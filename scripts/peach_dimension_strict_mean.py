#!/usr/bin/env python3
"""DEVIATION CHECK (post-hoc, reported as such): DynGDim's compute_global_dimension uses
local_dimensions.mean(1), so 𝔇(τ) is undefined until EVERY source has a peaked node.
The pre-registered script used nanmean over sources. Recompute max_τ 𝔇 with the strict
DynGDim convention for every multi-source object (tori use one source: unaffected).
Writes data/reports/peach_dimension_2026_12/strict_mean.json"""
import importlib.util, json, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("pd", ROOT / "scripts/peach_dimension_2026_12_14.py")
pd = importlib.util.module_from_spec(s); s.loader.exec_module(pd)
T = pd.TAUS
def both(A, srcs):
    D, _ = pd.local_dims(A, srcs, T)
    loose = np.nanmean(D, 0); strict = D.mean(0)
    j = int(np.nanargmax(strict))
    return {"loose_max": float(np.nanmax(loose)), "strict_max": float(strict[j]), "strict_tau": float(T[j])}
out = {}
for d, (n, r) in pd.RGG_SPECS.items():
    for seed in pd.SEEDS:
        A = pd.dfig.periodic_rgg(n, d, r, seed)
        out[f"RGG{d} seed{seed}"] = both(A, pd.sample_sources(A.shape[0], pd.N_SOURCES, seed)); print(f"RGG{d} seed{seed}", out[f"RGG{d} seed{seed}"], flush=True)
A = pd.dfig.kagome(80); out["kagome"] = both(A, pd.sample_sources(A.shape[0], 10, 0)); print("kagome", out["kagome"], flush=True)
for lv in (5, 6, 7):
    A, _ = pd.dfig.to_csr(pd.dfig.gasket(lv)); out[f"gasket{lv}"] = both(A, pd.sample_sources(A.shape[0], 30, lv)); print(f"gasket{lv}", out[f"gasket{lv}"], flush=True)
(ROOT / "data/reports/peach_dimension_2026_12/strict_mean.json").write_text(json.dumps(out, indent=1))
