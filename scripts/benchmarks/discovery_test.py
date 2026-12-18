"""
Discovery test of the hypothesis generator (2026-12-18).
Pre-registration: docs/experiments/DISCOVERY_TEST_PREREG_2026_12_18.md (frozen before this ran).

  PYTHONPATH=src python scripts/benchmarks/discovery_test.py build KEY_PATH
      writes the blinded pair file for raters to data/reports/discovery_test_2026_12/pairs_for_raters.md
      and the group key (TOP / CONTROL, scores) to KEY_PATH, kept away from raters until rating is done.
  PYTHONPATH=src python scripts/benchmarks/discovery_test.py score KEY_PATH
      scores settled codes (final_codes.json) against the key.
Read-only on both databases.
"""
import hashlib
import json
import math
import sqlite3
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "coordinates"))
from wiki_coordinates import load as load_established  # noqa: E402
import analysis.hypothesis_generator as hg  # noqa: E402

DS = Path("data/ds_wiki.db")
PREREG = Path("docs/experiments/DISCOVERY_TEST_PREREG_2026_12_18.md")
OUT = Path("data/reports/discovery_test_2026_12"); OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261218; N_TOP = N_CTRL = 40
SHARED = {"EQ", "CON", "PAR", "BND"}


def build(key_path):
    ents, _, _, _ = load_established()
    ids = sorted(e for e in ents if not e.startswith("gloss_"))
    cent = hg.HypothesisGenerator()._load_entry_centroids(set(ids))
    ids = [e for e in ids if e in cent]
    ds = sqlite3.connect(DS)
    linked = {frozenset((s, t)) for s, t in ds.execute("SELECT source_id, target_id FROM links")}
    M = np.stack([cent[e] for e in ids]); S = M @ M.T
    pool = []
    for i, j in combinations(range(len(ids)), 2):
        a, b = ids[i], ids[j]
        if frozenset((a, b)) in linked or ents[a]["domain"] == ents[b]["domain"]:
            continue
        pool.append((float(S[i, j]), a, b))
    pool.sort(key=lambda x: -x[0])
    top = pool[:N_TOP]
    rng = np.random.default_rng(SEED)
    rest = pool[N_TOP:]
    ctrl = [rest[k] for k in sorted(rng.choice(len(rest), N_CTRL, replace=False))]
    items = [{"group": "TOP", "rank": r + 1, "score": s, "a": a, "b": b} for r, (s, a, b) in enumerate(top)]
    items += [{"group": "CONTROL", "rank": None, "score": s, "a": a, "b": b} for s, a, b in ctrl]
    order = rng.permutation(len(items))
    for n, k in enumerate(order, 1):
        items[k]["pair_no"] = n
    items.sort(key=lambda x: x["pair_no"])

    sec = {}
    for e, name, c in ds.execute("SELECT entry_id, section_name, content FROM sections"):
        if name in ("What It Claims", "Mathematical Form", "Formula"):
            sec.setdefault(e, {})[name] = sec.get(e, {}).get(name, "") + c
    title = dict(ds.execute("SELECT id, title FROM entries"))

    def block(e):
        s = sec.get(e, {})
        claim = (s.get("What It Claims") or "(none)")[:700]
        form = (s.get("Mathematical Form") or s.get("Formula") or "(none)")[:900]
        return claim, form
    lines = [f"# Pairs to rate ({len(items)})\n",
             "Each pair: two entries, each entry's 'What It Claims' text and its mathematical form.\n"]
    for it in items:
        ca, fa = block(it["a"]); cb, fb = block(it["b"])
        lines += [f"## Pair {it['pair_no']}\n", f"**A:** {title[it['a']]}\n", f"**B:** {title[it['b']]}\n",
                  f"**A — what it claims:**\n```\n{ca}\n```\n", f"**A — mathematical form:**\n```\n{fa}\n```\n",
                  f"**B — what it claims:**\n```\n{cb}\n```\n", f"**B — mathematical form:**\n```\n{fb}\n```\n"]
    (OUT / "pairs_for_raters.md").write_text("\n".join(lines))
    json.dump([{"pair_no": it["pair_no"], "a": it["a"], "b": it["b"]} for it in items],
              open(OUT / "pairs_index.json", "w"), indent=1)
    meta = {"prereg_sha256": hashlib.sha256(PREREG.read_bytes()).hexdigest(), "population": len(ids),
            "pool_pairs": len(pool), "top_score_range": [top[-1][0], top[0][0]],
            "control_score_range": [min(c[0] for c in ctrl), max(c[0] for c in ctrl)]}
    json.dump({"meta": meta, "items": items}, open(key_path, "w"), indent=1)
    print(meta)


def fisher_one_sided(a, n1, c, n2):
    """P(X >= a) for X ~ hypergeometric: a successes of n1 in TOP, c of n2 in CONTROL."""
    k, n = a + c, n1 + n2
    tot = math.comb(n, k)
    return sum(math.comb(n1, x) * math.comb(n2, k - x) for x in range(a, min(n1, k) + 1)) / tot


def score(key_path):
    key = json.load(open(key_path)); items = {it["pair_no"]: it for it in key["items"]}
    codes = {r["pair_no"]: r for r in json.load(open(OUT / "final_codes.json"))}
    res = {"meta": key["meta"], "prereg_sha256_now": hashlib.sha256(PREREG.read_bytes()).hexdigest()}
    by = {g: [codes[n] for n, it in items.items() if it["group"] == g] for g in ("TOP", "CONTROL")}
    for g, rs in by.items():
        res[f"codes_{g}"] = dict(Counter(r["code"] for r in rs).most_common())
    sh = {g: sum(r["code"] in SHARED for r in rs) for g, rs in by.items()}
    ml = {g: sum(r["code"] in SHARED | {"REL"} for r in rs) for g, rs in by.items()}
    p1 = fisher_one_sided(sh["TOP"], N_TOP, sh["CONTROL"], N_CTRL)
    p2 = fisher_one_sided(ml["TOP"], N_TOP, ml["CONTROL"], N_CTRL)
    res["P1_shared_maths"] = {"TOP": sh["TOP"], "CONTROL": sh["CONTROL"], "p": p1,
                              "rule_pass": bool(sh["TOP"] >= 8 and p1 < 0.01)}
    res["P2_missing_links"] = {"TOP": ml["TOP"], "CONTROL": ml["CONTROL"], "p": p2,
                               "rule_pass": bool(ml["TOP"] >= 16 and p2 < 0.01)}
    res["P3_not_obvious_both"] = [n for n, r in codes.items() if items[n]["group"] == "TOP" and r["code"] in SHARED
                                  and r.get("r1_known") == "NOT_OBVIOUS" and r.get("r2_known") == "NOT_OBVIOUS"]
    res["pairs"] = [{**items[n], **{k: codes[n][k] for k in ("code", "reason")}} for n in sorted(items)]
    json.dump(res, open(OUT / "results.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in res.items() if k != "pairs"}, indent=1))


if __name__ == "__main__":
    {"build": build, "score": score}[sys.argv[1]](sys.argv[2])
