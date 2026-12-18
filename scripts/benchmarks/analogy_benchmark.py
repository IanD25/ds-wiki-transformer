"""
Analogy benchmark v1 (2026-12-18). Pre-registration: docs/experiments/ANALOGY_BENCHMARK_PREREG_2026_12_18.md.

  python scripts/benchmarks/analogy_benchmark.py build   # writes data/benchmarks/analogy_benchmark_v1.json (never overwrites)
  python scripts/benchmarks/analogy_benchmark.py score   # scores M1-M5, writes data/reports/analogy_benchmark_2026_12/results.json

Read-only on both databases. numpy only.
"""
import hashlib
import json
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "coordinates"))
from wiki_coordinates import RX, FEATURES, auc, load as load_established  # noqa: E402

DS, HIST = Path("data/ds_wiki.db"), Path("data/wiki_history.db")
CODES = Path("data/reports/analogy_audit_2026_12/final_codes.json")
BENCH = Path("data/benchmarks/analogy_benchmark_v1.json")
OUT = Path("data/reports/analogy_benchmark_2026_12")
PREREG = Path("docs/experiments/ANALOGY_BENCHMARK_PREREG_2026_12_18.md")
SEED = 20261218
CLASS_OF = {"EQ": "SHARED", "CON": "SHARED", "PAR": "SHARED", "BND": "SHARED", "REL": "REL", "MET": "MET"}


def build():
    if BENCH.exists():
        raise SystemExit(f"{BENCH} exists; v1 is frozen. Make v2 instead.")
    ds = sqlite3.connect(DS)
    items = []
    for r in json.load(open(CODES)):
        items.append({"a": r["a"], "b": r["b"], "class": CLASS_OF[r["code"]], "code": r["code"],
                      "source": f"analogy audit pair {r['pair_no']}"})
    ff = set()
    for s, t in ds.execute("SELECT source_id, target_id FROM links WHERE link_type='disambiguates from'"):
        ff.add(tuple(sorted((s, t))))
    for a, b in sorted(ff):
        kind = "glossary" if a.startswith("gloss_") and b.startswith("gloss_") else "content"
        items.append({"a": a, "b": b, "class": "FALSE_FRIEND", "code": kind, "source": "disambiguates from link"})
    pool = sorted({x for it in items for x in (it["a"], it["b"])})
    linked = {frozenset((s, t)) for s, t in ds.execute("SELECT source_id, target_id FROM links")}
    used = {frozenset((it["a"], it["b"])) for it in items}
    rng = np.random.default_rng(SEED); unrel = set()
    while len(unrel) < 200:
        i, j = rng.choice(len(pool), 2, replace=False)
        p = frozenset((pool[i], pool[j]))
        if p not in linked and p not in used and p not in unrel:
            unrel.add(p)
    for p in sorted(tuple(sorted(p)) for p in unrel):
        items.append({"a": p[0], "b": p[1], "class": "UNRELATED", "code": "", "source": f"random, seed {SEED}"})
    BENCH.parent.mkdir(parents=True, exist_ok=True)
    meta = {"version": 1, "date": "2026-12-18", "prereg": str(PREREG),
            "prereg_sha256": hashlib.sha256(PREREG.read_bytes()).hexdigest(),
            "counts": dict(Counter(it["class"] for it in items))}
    json.dump({"meta": meta, "items": items}, open(BENCH, "w"), indent=1)
    print(meta)


def centroids_and_chunks():
    h = sqlite3.connect(HIST)
    snap = h.execute("SELECT snapshot_id FROM wiki_snapshots ORDER BY created_at DESC LIMIT 1").fetchone()[0]
    acc, form = defaultdict(list), {}
    for chunk, eid, blob in h.execute("SELECT chunk_id, entry_id, embedding FROM chunk_embedding_history WHERE snapshot_id=?", (snap,)):
        v = np.frombuffer(blob, dtype=np.float32).astype(float)
        acc[eid].append(v)
        if chunk == f"{eid}_Mathematical_Form":
            form[eid] = v / np.linalg.norm(v)
    cent = {e: (np.mean(vs, 0) / np.linalg.norm(np.mean(vs, 0))) for e, vs in acc.items()}
    return snap, cent, form


def score():
    bench = json.load(open(BENCH)); items = bench["items"]
    ds = sqlite3.connect(DS)
    snap, cent, form = centroids_and_chunks()
    etype = dict(ds.execute("SELECT id, entry_type FROM entries"))
    arche = dict(ds.execute("SELECT entry_id, property_value FROM entry_properties WHERE property_name='mathematical_archetype'"))

    # M2 baselines: mean cosine per entity-type pair over all embedded entries (as the generator does)
    ids = sorted(e for e in cent if e in etype); M = np.stack([cent[e] for e in ids]); S = M @ M.T
    tp = defaultdict(list)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            tp[tuple(sorted((etype[ids[i]], etype[ids[j]])))].append(S[i, j])
    gmean = float(np.mean([v for vs in tp.values() for v in vs]))
    base = {k: (float(np.mean(v)) if len(v) >= 5 else gmean) for k, v in tp.items()}

    # M4 features: IDF from the established population used in the coordinates test
    ents, text_est, _, _ = load_established()
    text = defaultdict(str)
    for e, n, c in ds.execute("SELECT entry_id, section_name, content FROM sections"):
        if n in ("Mathematical Form", "Formula"):
            text[e] += "\n" + c
    def feats(e):
        t = text.get(e, "")
        return np.array([1.0 if rx.search(t) else 0.0 for rx in RX.values()])
    Fpop = np.stack([feats(e) for e in sorted(ents)]); idf = np.log(len(ents) / (1 + Fpop.sum(0)))

    def m1(a, b): return float(cent[a] @ cent[b]) if a in cent and b in cent else None
    def m2(a, b):
        s = m1(a, b)
        if s is None or a not in etype or b not in etype: return None
        return s / base.get(tuple(sorted((etype[a], etype[b]))), gmean)
    def m3(a, b): return float(form[a] @ form[b]) if a in form and b in form else None
    def m4(a, b):
        fa, fb = feats(a) * idf, feats(b) * idf
        if fa.sum() == 0 or fb.sum() == 0: return None
        return float(fa @ fb / (np.linalg.norm(fa) * np.linalg.norm(fb)))
    def m5(a, b):
        if a not in arche or b not in arche: return None
        return 1.0 if arche[a] == arche[b] else 0.0
    methods = {"M1_entry_cosine": m1, "M2_surprise_factor": m2, "M3_form_chunk_cosine": m3,
               "M4_equation_features": m4, "M5_archetype_match (circular)": m5}

    tasks = {"T1 SHARED vs MET": ("SHARED", "MET", None), "T2 SHARED vs FALSE_FRIEND": ("SHARED", "FALSE_FRIEND", None),
             "T3 SHARED vs UNRELATED": ("SHARED", "UNRELATED", None), "MET vs UNRELATED": ("MET", "UNRELATED", None),
             "REL vs MET": ("REL", "MET", None),
             "T2a SHARED vs FALSE_FRIEND (content)": ("SHARED", "FALSE_FRIEND", "content"),
             "T2b SHARED vs FALSE_FRIEND (glossary)": ("SHARED", "FALSE_FRIEND", "glossary")}
    res = {"snapshot": snap, "benchmark": str(BENCH), "prereg_sha256": bench["meta"]["prereg_sha256"],
           "prereg_sha256_now": hashlib.sha256(PREREG.read_bytes()).hexdigest(), "methods": {}, "class_means": {}}
    per_pair = []
    for name, f in methods.items():
        vals = {}
        for it in items:
            v = f(it["a"], it["b"]); vals[(it["a"], it["b"], it["class"])] = v
        res["class_means"][name] = {c: (float(np.mean(x)) if x else None, len(x)) for c in
                                    ("SHARED", "REL", "MET", "FALSE_FRIEND", "UNRELATED")
                                    for x in [[v for (a, b, cl), v in vals.items() if cl == c and v is not None]]}
        out = {}
        for tname, (cp, cn, sub) in tasks.items():
            rng = np.random.default_rng(SEED)
            pos = [vals[(it["a"], it["b"], it["class"])] for it in items if it["class"] == cp]
            neg = [vals[(it["a"], it["b"], it["class"])] for it in items if it["class"] == cn and (sub is None or it["code"] == sub)]
            npos, nneg = len(pos), len(neg)
            pos = [v for v in pos if v is not None]; neg = [v for v in neg if v is not None]
            if len(pos) < 5 or len(neg) < 5:
                out[tname] = {"auc": None, "n_pos": len(pos), "n_neg": len(neg), "dropped": (npos - len(pos), nneg - len(neg))}
                continue
            e, lo, hi = auc(pos, neg, rng)
            out[tname] = {"auc": round(e, 3), "lo": round(lo, 3), "hi": round(hi, 3), "n_pos": len(pos), "n_neg": len(neg),
                          "dropped": (npos - len(pos), nneg - len(neg))}
        t1, t2 = out["T1 SHARED vs MET"], out["T2 SHARED vs FALSE_FRIEND"]
        out["discovery_rule"] = bool(t1["auc"] is not None and t2["auc"] is not None and t1["auc"] >= 0.70
                                     and t1["lo"] > 0.5 and t2["auc"] >= 0.70 and t2["lo"] > 0.5)
        res["methods"][name] = out
        for (a, b, cl), v in vals.items():
            per_pair.append({"method": name, "a": a, "b": b, "class": cl, "score": v})
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(res, open(OUT / "results.json", "w"), indent=1)
    json.dump(per_pair, open(OUT / "per_pair_scores.json", "w"))
    print("snapshot", snap, "| prereg unchanged:", res["prereg_sha256"] == res["prereg_sha256_now"])
    for name, out in res["methods"].items():
        print(f"\n{name}  discovery rule: {'PASS' if out['discovery_rule'] else 'fail'}")
        for t, r in out.items():
            if t == "discovery_rule": continue
            s = "n/a" if r["auc"] is None else f"{r['auc']:.3f} [{r['lo']:.3f}, {r['hi']:.3f}]"
            print(f"  {t:42s} {s:24s} n={r['n_pos']}/{r['n_neg']} dropped={r['dropped']}")


if __name__ == "__main__":
    {"build": build, "score": score}[sys.argv[1]]()
