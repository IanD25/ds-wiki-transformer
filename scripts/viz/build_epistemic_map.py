"""
Build the epistemic map (docs/viz/epistemic_map.html) from the stale-support audit's graph export.

Run scripts/audits/stale_support_audit.py first. Hand-review verdicts come from
docs/audits/STALE_SUPPORT_AUDIT_2026_12_18.md (strong candidates, all read).
"""
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

SRC = Path("data/reports/stale_support_2026_12")
TEMPLATE = Path("scripts/viz/epistemic_map_template.html")
OUT = Path("docs/viz/epistemic_map.html"); OUT.parent.mkdir(parents=True, exist_ok=True)
AUDIT_DATE = "2026-12-18"
VERDICTS = {  # from the audit note's hand review of the 11 strong candidates
    **{("X0_FIM_Regimes", b): "stale" for b in ("P2", "P5", "P6", "P7", "P8", "P11", "P12")},
    ("P18", "P5"): "harmless", ("P19", "P5"): "harmless", ("P20", "P5"): "harmless", ("P17", "P5"): "harmless",
}

g = json.load(open(SRC / "graph.json")); c = json.load(open(SRC / "candidates.json"))
keep = ("id", "title", "kind", "group", "domain", "wiki_status", "anchors", "internal", "glossary", "weakened")
MACROS = {r"\\lambda": "λ", r"\\beta": "β", r"\\alpha": "α", r"\\Delta": "Δ", r"\\Omega": "Ω", r"\\hbar": "ħ",
          r"\\cdot": "·", r"\\propto": "∝", r"\\min": "min", r"\\max": "max", r"\\leq": "≤", r"\\geq": "≥",
          r"\\sim": "~", r"\\to": "→", r"\\infty": "∞", r"\\eta": "η", r"\\chi": "χ", r"\\rho": "ρ"}


def tidy(t):
    for k, v in MACROS.items():
        t = re.sub(k + r"(?![A-Za-z])", v, t)
    t = re.sub(r"\\(?:text|mathrm|mathcal|operatorname)\{([^}]*)\}", r"\1", t)
    t = re.sub(r"_\{([^}]*)\}", r"_\1", t)
    t = re.sub(r"\^\{([^}]*)\}", r"^\1", t)
    return t.replace("$", "").replace("\\", "")


nodes = []
for n in g["nodes"]:
    m = {k: n[k] for k in keep}
    m["title"] = tidy(m["title"])
    m["history"] = [dict(date=h["date"], label=h["label"], short=(h["short"] or "")[:160]) for h in n["history"]]
    m["banners"] = n["banners"]
    nodes.append(m)
review = []
for x in c["candidates"]:
    v = VERDICTS.get((x["dependent"], x["basis"]))
    if x["strength"] == "strong":
        if v is None:
            raise SystemExit(f"unreviewed strong candidate {x['dependent']} <- {x['basis']}")
        review.append(dict(dependent=x["dependent"], basis=x["basis"], event=x["basis_event"], date=x["basis_date"], verdict=v))
hist = defaultdict(list)
for eid, lab, d in sqlite3.connect("data/wiki_history.db").execute(
        "SELECT entity_id, confidence, calibration_date FROM confidence_calibration c WHERE entity_id IN "
        "(SELECT entity_id FROM claim_status_latest) ORDER BY calibration_date, id"):
    hist[eid].append(dict(date=d, label=lab))
data = dict(nodes=nodes, edges=g["edges"], support=g["support"], review=review, audit_date=AUDIT_DATE,
            claims=[dict(id=k, history=v) for k, v in hist.items()],
            audit=dict(n_support_edges=c["n_support_edges"], n_candidates=len(c["candidates"]),
                       n_strong=sum(x["strength"] == "strong" for x in c["candidates"])))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
OUT.write_text(TEMPLATE.read_text().replace("/*DATA*/", blob))
print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB): {len(nodes)} nodes, {len(review)} reviewed strong candidates, "
      f"{len(hist)} tracked claims")
