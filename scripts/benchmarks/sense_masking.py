"""
Sense-masking test on analogy benchmark v1 (2026-12-18).
Pre-registration: docs/experiments/SENSE_MASKING_PREREG_2026_12_18.md (frozen before this ran).

For each benchmark pair, delete the listed ambiguous terms that occur in BOTH entries, re-embed the changed chunks
with the sync model, and recompute entry-centroid cosine (M1m) and Mathematical Form cosine (M3m).
Read-only on both databases. Writes data/reports/sense_masking_2026_12/.

  PYTHONPATH=src python scripts/benchmarks/sense_masking.py
"""
import hashlib
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "coordinates"))
from wiki_coordinates import auc  # noqa: E402
from extractor import extract_chunks  # noqa: E402
from config import EMBED_MODEL, DEVICE  # noqa: E402

BENCH = Path("data/benchmarks/analogy_benchmark_v1.json")
PREREG = Path("docs/experiments/SENSE_MASKING_PREREG_2026_12_18.md")
OUT = Path("data/reports/sense_masking_2026_12"); OUT.mkdir(parents=True, exist_ok=True)
HIST = Path("data/wiki_history.db"); SEED = 20261218

W = r"(?<![A-Za-z0-9_])"; E = r"(?![A-Za-z0-9_])"
TERMS = {  # frozen list: headwords of the 21 disambiguation pages (pre-registration)
    "anomalous dimension": rf"{W}anomalous dimensions?{E}",
    "eta": r"(?<![A-Za-z0-9_\\])η(?![A-Za-z0-9])|\\eta(?![A-Za-z])",
    "coarse-graining": rf"{W}coarse[- ]grain(?:ing|ed)?s?{E}",
    "connection": rf"{W}connections?{E}",
    "criticality": rf"{W}criticality{E}",
    "duality": rf"{W}dualit(?:y|ies){E}",
    "effective dimension": rf"{W}effective dimension(?:ality|alities|s)?{E}|{W}[dD]_\{{?(?:\\text\{{)?eff\}}?\}}?",
    "emergent spacetime": rf"{W}emergent space-?times?{E}",
    "relative entropy": rf"{W}relative entrop(?:y|ies){E}",
    "entropy": rf"{W}entrop(?:y|ies){E}",
    "fisher information": rf"{W}fisher information{E}",
    "fluctuation": rf"{W}fluctuations?{E}",
    "holography": rf"{W}holograph(?:y|ic|ically){E}",
    "information geometry": rf"{W}information[- ]geometr(?:y|ic|ical){E}",
    "lambda": r"(?<![A-Za-z0-9_\\])λ(?![A-Za-z0-9])|\\lambda(?![A-Za-z])|" + rf"{W}lambda{E}",
    "modular hamiltonian": rf"{W}modular hamiltonians?{E}",
    "monotonicity": rf"{W}monotonicity{E}",
    "observer": rf"{W}observers?{E}",
    "participation ratio": rf"{W}participation ratios?{E}",
    "phase transition": rf"{W}phase transitions?{E}",
    "quantum correction": rf"{W}quantum corrections?{E}",
    "symmetry": rf"{W}symmetr(?:y|ies){E}",
}
RX = {k: re.compile(v, re.I) for k, v in TERMS.items()}


def main():
    bench = json.load(open(BENCH)); items = bench["items"]
    ents = {x for it in items for x in (it["a"], it["b"])}
    chunks = defaultdict(list)  # entry -> [(chunk_id, section, text)]
    for c in extract_chunks():
        if c.entry_id in ents:
            chunks[c.entry_id].append((c.chunk_id, c.chunk_id[len(c.entry_id) + 1:], c.embed_text))
    h = sqlite3.connect(HIST)
    snap = h.execute("SELECT snapshot_id FROM wiki_snapshots ORDER BY created_at DESC LIMIT 1").fetchone()[0]
    stored = {cid: np.frombuffer(b, dtype=np.float32).astype(float) for cid, b in
              h.execute("SELECT chunk_id, embedding FROM chunk_embedding_history WHERE snapshot_id=?", (snap,))}
    present = {e: {k for k, rx in RX.items() if any(rx.search(t) for _, _, t in chunks[e])} for e in ents}

    # collect masked texts, dedupe, embed once
    def masked(text, terms):
        for k in terms:
            text = RX[k].sub("", text)
        return re.sub(r"[ \t]{2,}", " ", text)
    need = {}
    plan = []
    for it in items:
        shared = sorted(present[it["a"]] & present[it["b"]])
        plan.append(shared)
        if not shared:
            continue
        for e in (it["a"], it["b"]):
            for cid, sec, t in chunks[e]:
                mt = masked(t, shared)
                if mt != t:
                    need[mt] = None
    print(f"snapshot {snap}; {len(need)} distinct masked chunk texts to embed")
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(EMBED_MODEL)
    texts = list(need)
    if texts:
        V = model.encode(texts, batch_size=64, normalize_embeddings=True, device=DEVICE, show_progress_bar=False)
        for t, v in zip(texts, V):
            need[t] = np.asarray(v, float)

    def vecs(e, shared, drop_df=False):
        out = {}
        for cid, sec, t in chunks[e]:
            if drop_df and e.startswith("gloss_") and sec == "Distinguished_From":
                continue
            mt = masked(t, shared) if shared else t
            out[sec] = need[mt] if (shared and mt != t) else stored[cid]
        return out
    def cent(vs):
        m = np.mean(list(vs.values()), 0); return m / np.linalg.norm(m)
    def form(vs):
        v = vs.get("Mathematical_Form"); return None if v is None else v / np.linalg.norm(v)

    rows = []
    for it, shared in zip(items, plan):
        a, b = it["a"], it["b"]
        va0, vb0 = vecs(a, []), vecs(b, [])
        va, vb = vecs(a, shared), vecs(b, shared)
        vad, vbd = vecs(a, shared, True), vecs(b, shared, True)
        fa0, fb0, fa, fb = form(va0), form(vb0), form(va), form(vb)
        rows.append({**it, "shared_terms": shared,
                     "M1": float(cent(va0) @ cent(vb0)), "M1m": float(cent(va) @ cent(vb)),
                     "M1m_DF": float(cent(vad) @ cent(vbd)),
                     "M3": None if fa0 is None or fb0 is None else float(fa0 @ fb0),
                     "M3m": None if fa is None or fb is None else float(fa @ fb)})

    def A(score, cp, cn, sub=None, pos_first=True):
        pos = [r[score] for r in rows if r["class"] == cp and r[score] is not None]
        neg = [r[score] for r in rows if r["class"] == cn and (sub is None or r["code"] == sub) and r[score] is not None]
        e, lo, hi = auc(pos, neg, np.random.default_rng(SEED))
        return {"auc": round(e, 3), "lo": round(lo, 3), "hi": round(hi, 3), "n": [len(pos), len(neg)]}
    for r in rows:
        r["drop"] = r["M1"] - r["M1m"]
    res = {"snapshot": snap, "prereg_sha256": hashlib.sha256(PREREG.read_bytes()).hexdigest(),
           "share_with_any_term": {c: f"{sum(bool(r['shared_terms']) for r in rows if r['class'] == c)}/"
                                      f"{sum(r['class'] == c for r in rows)}"
                                   for c in ("SHARED", "REL", "MET", "FALSE_FRIEND", "UNRELATED")},
           "terms_by_class": {c: Counter(t for r in rows if r["class"] == c for t in r["shared_terms"]).most_common()
                              for c in ("SHARED", "FALSE_FRIEND")}}
    T = {}
    for s in ("M1", "M1m", "M1m_DF", "M3", "M3m"):
        T[s] = {"T1 SHARED vs MET": A(s, "SHARED", "MET"), "T2 SHARED vs FALSE_FRIEND": A(s, "SHARED", "FALSE_FRIEND"),
                "T2a content": A(s, "SHARED", "FALSE_FRIEND", "content"),
                "T2b glossary": A(s, "SHARED", "FALSE_FRIEND", "glossary"),
                "T3 SHARED vs UNRELATED": A(s, "SHARED", "UNRELATED")}
    T["P2 drop detector (FALSE_FRIEND vs SHARED)"] = A("drop", "FALSE_FRIEND", "SHARED")
    p1, t1, t3, p2 = T["M1m"]["T2 SHARED vs FALSE_FRIEND"], T["M1m"]["T1 SHARED vs MET"], T["M1m"]["T3 SHARED vs UNRELATED"], \
        T["P2 drop detector (FALSE_FRIEND vs SHARED)"]
    guard = bool(t1["auc"] >= 0.85 and t3["auc"] >= 0.90)
    res["tasks"] = T
    res["rules"] = {"guardrail": guard, "masking_fixes_trap": bool(p1["auc"] >= 0.70 and p1["lo"] > 0.5 and guard),
                    "drop_detector_works": bool(p2["auc"] >= 0.70 and p2["lo"] > 0.5)}
    res["mean_drop"] = {c: round(float(np.mean([r["drop"] for r in rows if r["class"] == c])), 4)
                        for c in ("SHARED", "REL", "MET", "FALSE_FRIEND", "UNRELATED")}
    json.dump(res, open(OUT / "results.json", "w"), indent=1, ensure_ascii=False)
    json.dump(rows, open(OUT / "per_pair.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: res[k] for k in ("share_with_any_term", "rules", "mean_drop")}, indent=1))
    for s, d in T.items():
        if "auc" in d:
            print(f"{s}: {d['auc']} [{d['lo']}, {d['hi']}] n={d['n']}"); continue
        print(s); [print(f"   {k:28s} {v['auc']} [{v['lo']}, {v['hi']}] n={v['n']}") for k, v in d.items()]


if __name__ == "__main__":
    main()
