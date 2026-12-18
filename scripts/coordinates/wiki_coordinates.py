"""
Coordinates for the established wiki (2026-12-18). Rules: docs/experiments/WIKI_COORDINATES_PREREG_2026_12_18.md
(written before any map was computed). Read-only. numpy only.

Usage: python scripts/coordinates/wiki_coordinates.py [--with-embeddings]
"""
import argparse
import json
import math
import re
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

DS, HIST = Path("data/ds_wiki.db"), Path("data/wiki_history.db")
OUT = Path("data/reports/wiki_coordinates_2026_12"); OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261218

# ---- frozen feature rules (map 2a) -----------------------------------------------------------------------------
FEATURES = {
    "time_derivative": r"d\s*\w*\s*/\s*dt\b|∂\s*\w*\s*/\s*∂t|∂_t|\\partial_t|\\frac\{d[^}]*\}\{dt\}|\\frac\{\\partial[^}]*\}\{\\partial t\}|\\dot\{|[ẋẏṗṙṅ]",
    "laplacian": r"∇²|∇\^2|\\nabla\^\{?2|∂²|\\partial\^2|\\Delta\s*[a-zψφu]|d²\w*\s*/\s*dx²",
    "divergence_flux": r"∇\s*·|∇\s*\.|\\nabla\s*\\cdot|\bdiv\b|\bflux",
    "curl": r"∇\s*×|\\nabla\s*\\times|\bcurl\b",
    "loop_integral": r"∮|\\oint",
    "integral": r"∫|\\int",
    "sum": r"Σ|∑|\\sum",
    "exponential": r"\bexp\b|\\exp|e\^|e⁻|e\{",
    "logarithm": r"\blog|\bln\b|\\ln|\\log",
    "inverse_square": r"/\s*r²|/\s*r\^2|r\^\{-2\}|r⁻²|\\frac\{[^}]*\}\{[^}]*r\^2\}|/\s*d²|inverse.square",
    "fractional_or_symbolic_power": r"\^\s*\(?\s*-?\d+\s*/\s*\d+|\^\{-?\d+/\d+\}|\^\{?-?\d*\.\d+|\^\{\\frac|\^\s*\{?-?\\?(alpha|beta|gamma|delta|nu|eta|zeta|kappa|mu)\b|\^\s*-?[αβγδνηζκμ]|[⁰¹²³⁴⁵⁶⁷⁸⁹]ᐟ|M\^\{?-?\d/\d",
    "proportional": r"∝|\\propto|\bscales as\b|\bscales like\b",
    "inequality_bound": r"≤|≥|\\le\b|\\leq|\\ge\b|\\geq|<=|>=|\bbound\b|\bat least\b|\bat most\b",
    "extremum": r"\bmax\b|\bmin\b|\\max|\\min|argmax|argmin|\bδ\s*[SLF]\s*=\s*0|\\delta\s*[SLF]|stationar|extrem|minimi[sz]|maximi[sz]|optimal",
    "conservation": r"=\s*const|\bconserved\b|\bconservation\b|\binvariant\b|continuity",
    "threshold_critical": r"_c\b|_\{c\}|\bcritical\b|\bthreshold\b|bifurcat|\bonset\b",
    "oscillation_wave": r"\bsin\b|\bcos\b|\\sin|\\cos|ω|\\omega|oscillat|\bwave|frequency",
    "matrix_operator": r"eigen|\bmatrix|\bdet\b|\\det|\btr\s*\(|\\mathrm\{tr\}|\boperator|Ĥ|\\hat\{|\[\s*\\?\w+\s*,\s*\\?\w+\s*\]",
    "partition_function": r"\bZ\s*=|partition function",
    "stochastic_noise": r"\bnoise\b|ξ\(t\)|\\xi\(t\)|\brandom\b|langevin|\bdW\b|stochastic|fluctuat",
    "probability": r"\bP\(|\bp\(|probabilit|distribution|\\Pr|⟨|\\langle|expectation",
    "boltzmann": r"k_?B\s*T|\bkT\b|k_\{B\}\s*T|e\^\{?-\s*\\?beta|exp\(\s*-\s*\\?(beta|E)|boltzmann",
    "entropy": r"\bS\s*=|\bentropy\b|\bH\(\s*[XYP]|\bH\s*=\s*-",
    "rate_kinetics": r"\brate\b|k_\{?(on|off|cat)|\bkinetic|first.order|d\[\w+\]\s*/\s*dt",
}
RX = {k: re.compile(v, re.I if k not in ("partition_function", "entropy", "probability", "laplacian", "time_derivative", "inverse_square", "fractional_or_symbolic_power", "matrix_operator", "boltzmann") else 0)
      for k, v in FEATURES.items()}


def load():
    ds = sqlite3.connect(DS); hc = sqlite3.connect(HIST)
    internal = {r[0] for r in hc.execute("SELECT entry_id FROM internal_constructions")}
    ents = {r[0]: dict(id=r[0], title=r[1], domain=(r[2] or "").replace("·", ",").split(",")[0].strip())
            for r in ds.execute("SELECT id, title, domain FROM entries WHERE status='established'") if r[0] not in internal}
    text, arche = {}, {}
    for e, n, c in ds.execute("SELECT entry_id, section_name, content FROM sections"):
        if e in ents and n in ("Mathematical Form", "Formula"):
            text[e] = text.get(e, "") + "\n" + c
    for e, v in ds.execute("SELECT entry_id, property_value FROM entry_properties WHERE property_name='mathematical_archetype'"):
        if e in ents: arche[e] = v
    links = [(t, s, d) for t, s, d in ds.execute("SELECT link_type, source_id, target_id FROM links") if s in ents and d in ents and s != d]
    return ents, text, arche, links


def auc(pos, neg, rng, n_boot=2000):
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    def a(p, n):
        allv = np.concatenate([p, n]); ranks = allv.argsort().argsort().astype(float) + 1
        # average ranks for ties
        order = np.argsort(allv); sv = allv[order]; r = np.empty_like(ranks)
        i = 0
        while i < len(sv):
            j = i
            while j + 1 < len(sv) and sv[j + 1] == sv[i]: j += 1
            r[order[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
        return (r[:len(p)].sum() - len(p) * (len(p) + 1) / 2) / (len(p) * len(n))
    est = a(pos, neg)
    boots = [a(rng.choice(pos, len(pos)), rng.choice(neg, len(neg))) for _ in range(n_boot)]
    return est, float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--with-embeddings", action="store_true")
    ap.add_argument("--answer-key", help="final_codes.json from the analogy audit"); ap.add_argument("--codes", default="EQ,CON,PAR,BND")
    ap.add_argument("--tag", default=""); a = ap.parse_args()
    ents, text, arche, links = load()
    ids = sorted(ents); idx = {e: i for i, e in enumerate(ids)}; N = len(ids)
    print(f"population {N}; with form text {sum(e in text for e in ids)}; links {len(links)}")

    # map 1: diffusion map on links without 'analogous to' / 'disambiguates from'
    # ('loosely parallels' = the 51 links retyped from 'analogous to' on 2026-12-18; excluded so map 1 is unchanged)
    A = np.zeros((N, N))
    for t, s, d in links:
        if t not in ("analogous to", "loosely parallels", "disambiguates from"):
            A[idx[s], idx[d]] = A[idx[d], idx[s]] = 1
    comp = -np.ones(N, int); c = 0
    for i in range(N):
        if comp[i] >= 0: continue
        stack = [i]; comp[i] = c
        while stack:
            u = stack.pop()
            for v in np.nonzero(A[u])[0]:
                if comp[v] < 0: comp[v] = c; stack.append(v)
        c += 1
    big = np.bincount(comp).argmax(); L = np.nonzero(comp == big)[0]
    Ab = A[np.ix_(L, L)]; deg = Ab.sum(1)
    S = Ab / np.sqrt(np.outer(deg, deg))           # symmetric form; P = D^-1 A shares eigenvalues
    w, v = np.linalg.eigh(S); order = np.argsort(-w); w, v = w[order], v[:, order]
    psi = v / np.sqrt(deg)[:, None] * np.sqrt(deg.sum())  # right eigenvectors of P
    K = 20; coords1 = psi[:, 1:K + 1] * w[1:K + 1]   # t = 1
    D1 = np.full((N, N), np.inf)
    diff = coords1[:, None, :] - coords1[None, :, :]
    D1[np.ix_(L, L)] = np.sqrt((diff ** 2).sum(-1))
    # hop counts (BFS)
    hops = np.full((N, N), np.inf)
    for i in range(N):
        hops[i, i] = 0; frontier = [i]; d = 0
        while frontier:
            d += 1; nxt = []
            for u in frontier:
                for v2 in np.nonzero(A[u])[0]:
                    if hops[i, v2] == np.inf: hops[i, v2] = d; nxt.append(v2)
            frontier = nxt
    print(f"map 1: largest component {len(L)} of {N}; components {c}")

    # map 2a: features
    F = np.zeros((N, len(FEATURES)))
    for e in ids:
        t = text.get(e, "")
        for j, (k, rx) in enumerate(RX.items()):
            F[idx[e], j] = 1.0 if rx.search(t) else 0.0
    df = F.sum(0); idf = np.log(N / (1 + df)); Fw = F * idf
    nrm = np.linalg.norm(Fw, axis=1); nrm[nrm == 0] = 1
    S2 = (Fw / nrm[:, None]) @ (Fw / nrm[:, None]).T
    has_form = np.array([e in text and F[idx[e]].sum() > 0 for e in ids])
    print("feature prevalence:", {k: int(df[j]) for j, k in enumerate(FEATURES)})

    # map 2b: archetype equality
    S2b = np.array([[1.0 if arche.get(x) and arche.get(x) == arche.get(y) else 0.0 for y in ids] for x in ids])

    # map 3: embeddings (optional)
    S3 = None
    if a.with_embeddings:
        import chromadb
        col = chromadb.PersistentClient(path="data/chroma_db").list_collections()[0]
        col = chromadb.PersistentClient(path="data/chroma_db").get_collection(col if isinstance(col, str) else col.name)
        got = col.get(where={"section_name": "Mathematical Form"}, include=["embeddings", "metadatas"])
        E = np.zeros((N, len(got["embeddings"][0]))); have = np.zeros(N, bool)
        for emb, md in zip(got["embeddings"], got["metadatas"]):
            if md["entry_id"] in idx:
                E[idx[md["entry_id"]]] += np.asarray(emb); have[idx[md["entry_id"]]] = True
        En = E / np.maximum(np.linalg.norm(E, axis=1), 1e-12)[:, None]
        S3 = En @ En.T; S3[~have, :] = np.nan; S3[:, ~have] = np.nan
        print(f"map 3: embeddings for {have.sum()} entries")

    # held-out test
    # first test: every link typed "analogous to" when it ran; 51 of them are "loosely parallels" since 2026-12-18
    analog = {frozenset((s, d)) for t, s, d in links if t in ("analogous to", "loosely parallels")}
    if a.answer_key:
        keep = set(a.codes.split(","))
        analog = {frozenset((r["a"], r["b"])) for r in json.load(open(a.answer_key)) if r["code"] in keep}
        print(f"answer key: {a.answer_key} codes {sorted(keep)} -> {len(analog)} pairs")
    anylink = {frozenset((s, d)) for t, s, d in links}
    pairs = [(i, j) for i, j in combinations(range(N), 2) if has_form[i] and has_form[j]]
    is_pos = np.array([frozenset((ids[i], ids[j])) in analog for i, j in pairs])
    rng = np.random.default_rng(SEED)
    rows = {}
    def score(name, M):
        vals = np.array([M[i, j] for i, j in pairs])
        ok = ~np.isnan(vals)
        rows[name] = auc(vals[ok & is_pos], vals[ok & ~is_pos], rng)
    score("map2a_form_features", S2)
    score("map2b_archetype (circular)", S2b)
    finite = np.where(np.isinf(D1), np.nanmax(D1[np.isfinite(D1)]) * 2, D1)
    score("map1_diffusion (sim = -dist)", -finite)
    score("map1_hops (sim = -hops)", -np.where(np.isinf(hops), 99, hops))
    if S3 is not None: score("map3_embedding", S3)
    print(f"held-out test: {is_pos.sum()} positive pairs, {(~is_pos).sum()} negative pairs (both ends with form text)")
    for k, (e, lo, hi) in rows.items():
        print(f"  {k:32s} AUC {e:.3f}  [{lo:.3f}, {hi:.3f}]")
    passed = rows["map2a_form_features"][0] >= 0.70 and rows["map2a_form_features"][1] > 0.60
    print("map 2a pass rule:", "PASS" if passed else "FAIL")

    out = dict(population=N, n_pos=int(is_pos.sum()), n_neg=int((~is_pos).sum()), auc=rows, map2a_pass=bool(passed),
               features=list(FEATURES), feature_prevalence={k: int(df[j]) for j, k in enumerate(FEATURES)})
    cands = []
    if passed:
        s2v = np.array([S2[i, j] for i, j in pairs]); cut = np.quantile(s2v, 0.99)
        d1v = np.array([finite[i, j] for i, j in pairs]); dmed = np.median(d1v)
        for (i, j), s, dd in zip(pairs, s2v, d1v):
            x, y = ids[i], ids[j]
            if s >= cut and dd >= dmed and ents[x]["domain"] != ents[y]["domain"] and frozenset((x, y)) not in anylink:
                shared = [k for m, k in enumerate(FEATURES) if F[i, m] and F[j, m]]
                cands.append(dict(a=x, a_title=ents[x]["title"], a_domain=ents[x]["domain"], b=y, b_title=ents[y]["title"],
                                  b_domain=ents[y]["domain"], form_sim=round(float(s), 3), diffusion_dist=round(float(dd), 3),
                                  hops=None if np.isinf(hops[i, j]) else int(hops[i, j]),
                                  embed_sim=None if S3 is None or np.isnan(S3[i, j]) else round(float(S3[i, j]), 3),
                                  shared_features=shared))
        cands.sort(key=lambda r: -r["form_sim"])
        out["candidate_rule"] = dict(form_sim_cut=float(cut), diffusion_median=float(dmed))
        print(f"candidates: {len(cands)} (form-sim cut {cut:.3f})")
    out["candidates"] = cands
    json.dump(out, open(OUT / f"results{a.tag}.json", "w"), indent=1, ensure_ascii=False)
    np.save(OUT / "map1_diffusion_coords.npy", coords1); json.dump([ids[i] for i in L], open(OUT / "map1_ids.json", "w"))
    json.dump({e: [k for m, k in enumerate(FEATURES) if F[idx[e], m]] for e in ids}, open(OUT / "map2a_features.json", "w"), indent=0)


if __name__ == "__main__":
    main()
