#!/usr/bin/env python3
"""Peach, Arnaudon & Barahona 2022 (Nat. Commun. 13:3088) relative / local / global
dimension, re-implemented in numpy from the paper (Eqs. 4-7, Methods) and the
authors' DynGDim code (read, not run: github.com/barahona-research-group/DynGDim,
dyngdim/dyngdim.py).

Conventions copied from DynGDim:
  L = K^-1 (K - A) (random-walk normalised Laplacian), time rescaled by the
  spectral gap λ2 (τ = λ2 t);  p(τ) = exp(-τ L/λ2) m  (consensus dynamics,
  column vector);  m = δ_i · k̄ / k_i  (stationary state uniform, 1/N);
  diffusion coefficient σ = 0.5/λ2 in τ units;
  d_ij = -2 ln p̂_ij / (1 + ln τ̂_ij + ln(4πσ));
  a node is unreachable if p̂ < 1/N + 1e-8;  negative d → NaN;
  D_i(τ) = mean of d_ij over j with τ̂_ij < τ;  𝔇(τ) = mean of D_i(τ) over sources.
Difference from DynGDim: exact spectral evaluation (dense eigh of the symmetric
normalised Laplacian) instead of expm_multiply; sources may be a sample.

Usage:  python3 scripts/peach_dimension_2026_12_14.py pilot
"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/reports/peach_dimension_2026_12"

# Graph builders are imported unchanged from the DFIG reduction test, so the
# graphs are constructed exactly as in that test.
_spec = importlib.util.spec_from_file_location("dfig", ROOT / "scripts/dfig_reduction_2026_10_19.py")
dfig = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dfig)

PRECISION = 1e-8


def torus(d: int, L: int) -> csr_matrix:
    A, _ = dfig.to_csr(dfig.torus_graph(d, L))
    return A


def spectrum(A: csr_matrix):
    k = np.asarray(A.sum(axis=1)).ravel()
    s = 1.0 / np.sqrt(k)
    Ad = A.toarray()
    Lsym = np.eye(len(k)) - (s[:, None] * Ad * s[None, :])
    lam, U = np.linalg.eigh(Lsym)
    lam[0] = 0.0
    return k, lam, U


def relative_dims(k, lam, U, src: int, taus: np.ndarray):
    """d_ij, τ̂_ij for one source i over all j (NaN where undefined)."""
    n = len(k)
    lam2 = lam[1]
    t = taus / lam2                                   # original time
    m = k.mean() / k[src]
    b = U[src, :] * np.sqrt(k[src]) * m               # U^T K^{1/2} m
    E = np.exp(-np.outer(t, lam)) * b                 # n_t × N
    P = (E @ U.T) / np.sqrt(k)[None, :]               # p_j(t) = K^{-1/2} U e^{-tΛ} b
    pk = P.max(axis=0)
    pos = P.argmax(axis=0)
    that = taus[pos].astype(float)
    bad = (pk < 1.0 / n + PRECISION) | (pos == 0) | (pos == len(taus) - 1)
    bad[src] = True
    sigma = 0.5 / lam2
    with np.errstate(divide="ignore", invalid="ignore"):
        d = -2.0 * np.log(pk) / (1.0 + np.log(that) + np.log(4.0 * np.pi * sigma))
    d[bad] = np.nan
    that[bad] = np.nan
    d[d < 0] = np.nan
    early = (pos == 0) & (pk >= 1.0 / n + PRECISION)
    early[src] = False
    return d, that, int(early.sum())


def local_dims(A: csr_matrix, sources, taus: np.ndarray):
    """Rows: sources; columns: τ. Also returns total missed-early peaks."""
    k, lam, U = spectrum(A)
    D = np.full((len(sources), len(taus)), np.nan)
    missed = 0
    for a, i in enumerate(sources):
        d, th, ms = relative_dims(k, lam, U, i, taus)
        missed += ms
        for b, tau in enumerate(taus):
            sel = th < tau
            if sel.any():
                D[a, b] = np.nanmean(d[sel])
    return D, missed


def summary(D: np.ndarray, taus: np.ndarray) -> dict:
    G = np.nanmean(D, axis=0)
    j = int(np.nanargmax(G))
    node_max = np.nanmax(D, axis=1)
    return {"global_max": float(G[j]), "tau_at_max": float(taus[j]),
            "node_max_mean": float(np.mean(node_max)), "node_max_sd": float(np.std(node_max)),
            "global_curve": [None if np.isnan(x) else round(float(x), 4) for x in G]}


TAUS = np.logspace(-6, 1, 701)   # 100 points per decade, τ in units of 1/λ2


def pilot() -> None:
    """Calibration on tori only (known answer d). No test objects are touched."""
    rows = []
    for d, L in [(1, 500), (2, 31), (2, 51), (2, 71), (3, 11), (3, 17), (4, 6), (4, 8)]:
        t0 = time.time()
        A = torus(d, L)
        D, missed = local_dims(A, [0], TAUS)          # vertex-transitive: one source
        s = summary(D, TAUS)
        rows.append({"d": d, "L": L, "N": A.shape[0], "global_max": round(s["global_max"], 4),
                     "tau_at_max": s["tau_at_max"], "missed_early": missed,
                     "secs": round(time.time() - t0, 1)})
        print(rows[-1], flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "pilot_tori.json").write_text(json.dumps(rows, indent=1))


# ── Pre-registered test (docs/experiments/PEACH_DIMENSION_TEST_2026_12_14.md §2) ──

RGG_SPECS = {2: (5000, 0.03), 3: (5000, 0.09)}     # as in the DFIG reduction test R.1
SEEDS = (0, 1, 2)
N_SOURCES = 50
MAX_TORUS_N = 10_000                                # dense eigh limit


def hop_diameter(A: csr_matrix) -> int:
    return int(dfig.shortest_path(A, unweighted=True).max())


def torus_value(d: int, L: int, cache: dict) -> float:
    if (d, L) not in cache:
        D, _ = local_dims(torus(d, L), [0], TAUS)
        cache[(d, L)] = summary(D, TAUS)["global_max"]
    return cache[(d, L)]


def L_matched_n(d: int, n: int) -> int:
    return int(round(n ** (1.0 / d)))


def L_matched_diam(d: int, diam: int) -> int:
    best = None
    for L in range(3, 400):
        if L ** d > MAX_TORUS_N:
            break
        gap = abs(d * (L // 2) - diam)
        if best is None or gap < best[0]:
            best = (gap, L)
    return best[1]


def sample_sources(n: int, k: int, seed: int) -> list[int]:
    rng = np.random.default_rng(10_000 + seed)
    return sorted(rng.choice(n, size=min(k, n), replace=False).tolist())


def verdict(R: float, Td: float, Td1: float) -> str:
    if Td1 - Td < 0.15:
        return "UNCALIBRATED"
    return "d" if R < (Td + Td1) / 2 else "d+1"


def test() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    cache: dict = {}
    res: dict = {"rgg": {}, "kagome": {}, "gasket": []}
    # 1. Random geometric graphs (decisive)
    for d, (n, r) in RGG_SPECS.items():
        per_seed = []
        for seed in SEEDS:
            t0 = time.time()
            A = dfig.periodic_rgg(n, d, r, seed)
            N = A.shape[0]
            D, missed = local_dims(A, sample_sources(N, N_SOURCES, seed), TAUS)
            s = summary(D, TAUS)
            per_seed.append({"seed": seed, "N": N, "diam": hop_diameter(A),
                             "global_max": s["global_max"], "tau_at_max": s["tau_at_max"],
                             "node_max_mean": s["node_max_mean"], "node_max_sd": s["node_max_sd"],
                             "missed_early": missed, "secs": round(time.time() - t0, 1)})
            print("RGG", d, per_seed[-1], flush=True)
        R = float(np.mean([p["global_max"] for p in per_seed]))
        N = int(round(np.mean([p["N"] for p in per_seed])))
        diam = int(round(np.mean([p["diam"] for p in per_seed])))
        cal = {}
        for match, Lf in (("N", lambda dd: L_matched_n(dd, N)), ("diam", lambda dd: L_matched_diam(dd, diam))):
            Ld, Ld1 = Lf(d), Lf(d + 1)
            Td, Td1 = torus_value(d, Ld, cache), torus_value(d + 1, Ld1, cache)
            cal[match] = {"L_d": Ld, "L_d1": Ld1, "T_d": Td, "T_d1": Td1,
                          "midpoint": (Td + Td1) / 2, "verdict": verdict(R, Td, Td1)}
        vs = {c["verdict"] for c in cal.values()}
        final = "UNCALIBRATED" if "UNCALIBRATED" in vs else (vs.pop() if len(vs) == 1 else "INCONCLUSIVE")
        res["rgg"][d] = {"per_seed": per_seed, "R": R, "N_mean": N, "diam_mean": diam,
                         "calibration": cal, "verdict": final}
        print("RGG verdict", d, final, cal, flush=True)
    # 2. Kagome vs square and triangular tori at matched N (decisive)
    Ak = dfig.kagome(80)
    Nk = Ak.shape[0]
    Dk, _ = local_dims(Ak, sample_sources(Nk, 10, 0), TAUS)
    K = summary(Dk, TAUS)["global_max"]
    Ls = L_matched_n(2, Nk)
    S = torus_value(2, Ls, cache)
    Dt, _ = local_dims(dfig.triangular(Ls), [0], TAUS)
    T = summary(Dt, TAUS)["global_max"]
    res["kagome"] = {"N": Nk, "K": K, "square_L": Ls, "S": S, "triangular_M": Ls, "T": T,
                     "abs_K_minus_S": abs(K - S),
                     "verdict": "PASS (no 60-degree artefact)" if abs(K - S) <= 0.10 else "FAIL"}
    print("KAGOME", res["kagome"], flush=True)
    # 3. Sierpinski gasket (descriptive only)
    for level in (5, 6, 7):
        A, _ = dfig.to_csr(dfig.gasket(level))
        N = A.shape[0]
        Dg, _ = local_dims(A, sample_sources(N, 30, level), TAUS)
        G = summary(Dg, TAUS)["global_max"]
        T2 = torus_value(2, L_matched_n(2, N), cache)
        res["gasket"].append({"level": level, "N": N, "G": G, "T2_matched_N": T2,
                              "G_scaled_by_2_over_T2": G * 2.0 / T2})
        print("GASKET", res["gasket"][-1], flush=True)
    res["torus_cache"] = {f"{d}D L={L}": v for (d, L), v in cache.items()}
    (OUT / "test_results.json").write_text(json.dumps(res, indent=1, default=float))


def smoke() -> None:
    """Code-path check on tiny graphs with seeds NOT used in the test; prints no dimension values."""
    A = dfig.periodic_rgg(400, 2, 0.12, seed=99)
    D, missed = local_dims(A, sample_sources(A.shape[0], 3, 99), TAUS)
    print("smoke RGG ok:", D.shape, "finite fraction", round(float(np.isfinite(D).mean()), 2), "missed", missed)
    A, _ = dfig.to_csr(dfig.gasket(3))
    D, missed = local_dims(A, [0, 1], TAUS)
    print("smoke gasket ok:", D.shape, "missed", missed)
    print("L_matched_diam(3, 30) =", L_matched_diam(3, 30), "; L_matched_n(4, 4990) =", L_matched_n(4, 4990))


if __name__ == "__main__":
    {"pilot": pilot, "test": test, "smoke": smoke}[sys.argv[1]]()
