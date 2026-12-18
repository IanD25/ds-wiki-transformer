"""
Stale-support audit (2026-12-18) and graph export for the epistemic-map visualization.

Rules are fixed in docs/audits/STALE_SUPPORT_AUDIT_2026_12_18.md (written before the first run). Read-only.
Outputs: data/reports/stale_support_2026_12/{candidates.json, graph.json}
"""
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

DS = Path("data/ds_wiki.db"); HIST = Path("data/wiki_history.db")
OUT = Path("data/reports/stale_support_2026_12"); OUT.mkdir(parents=True, exist_ok=True)
RANK = {"Established": 3, "Supported": 2, "Speculative": 1}
CORR_KINDS = ("CORRECTION", "CITATION CORRECTED", "RETIRED AS A QUANTITY", "SCOPE CAVEAT",
              "CONFLATION RECORDED", "REFRAMED", "CURRENT STATUS")
BANNER = re.compile(r'\*\*([A-Za-z][A-Za-z /\-—–]{2,40}?)[ ,:(—–-]*\(?(20\d\d-\d\d-\d\d)')
WEAK_WORDS = re.compile(r'falsif|retire|withdr|downgrad|fold|correct|supersed|parked|vacuous|restatement|banner', re.I)
ID_IN_TEXT = r'(?<![A-Za-z0-9_\-]){}(?![A-Za-z0-9_\-])'

ds = sqlite3.connect(DS); hc = sqlite3.connect(HIST)

# ---- nodes and text -------------------------------------------------------------------------------------------
entries = {r[0]: dict(id=r[0], title=r[1], kind=r[2] or "", domain=r[3] or "", status=r[4] or "", group=r[5] or "")
           for r in ds.execute("SELECT id, title, entry_type, domain, status, type_group FROM entries")}
conj = {r[0]: dict(id=r[0], title=r[1], kind="conjecture", domain="", status="conjectured", group="P",
                   depends_on=r[2] or "", text=" ".join(x or "" for x in r[3:]))
        for r in ds.execute("SELECT id, title, depends_on, claim, would_confirm, would_kill, critical_gaps, "
                            "phase1_results, three_state FROM conjectures")}
glossary = {k for k, v in entries.items() if v["kind"] in ("defined_term", "disambiguation_page") or v["status"] == "glossary"}
text = defaultdict(str)
for eid, content in ds.execute("SELECT entry_id, content FROM sections ORDER BY entry_id, section_order"):
    text[eid] += "\n\n" + content
for k, v in conj.items():
    text[k] += "\n\n" + v["text"]
nodes = {**entries, **{k: {kk: vv for kk, vv in v.items() if kk not in ("text",)} for k, v in conj.items()}}

# ---- statuses and history -------------------------------------------------------------------------------------
latest = {r[0]: dict(label=r[1], date=r[2], audit=r[3], short=r[4])
          for r in hc.execute("SELECT entity_id, confidence, calibration_date, audit_ref, short_status FROM claim_status_latest")}
history = defaultdict(list)
for r in hc.execute("SELECT entity_id, confidence, calibration_date, audit_ref, short_status FROM confidence_calibration "
                    "ORDER BY calibration_date, id"):
    history[r[0]].append(dict(label=r[1], date=r[2], audit=r[3], short=r[4]))
banners = defaultdict(list)
for eid, t in text.items():
    for m in BANNER.finditer(t):
        banners[eid].append(dict(kind=m.group(1).strip().upper(), date=m.group(2), pos=m.start()))

# ---- weakened bases -------------------------------------------------------------------------------------------
weak = {}
for eid in set(nodes) | set(latest):
    ev = []
    L = latest.get(eid)
    if L and L["label"] in ("Falsified", "Retired"):
        ev.append(("strong", L["date"], L["label"]))
    hist = history.get(eid, [])
    for i, h in enumerate(hist):
        prev = [RANK.get(x["label"], 0) for x in hist[:i]]
        if prev and RANK.get(h["label"], 0) and RANK[h["label"]] < max(prev):
            ev.append(("strong", h["date"], "Downgraded to " + h["label"]))
    for b in banners.get(eid, []):
        if b["kind"].startswith("DOWNGRADED"):
            ev.append(("strong", b["date"], "Downgraded (banner)"))
        elif b["kind"].startswith(CORR_KINDS):
            ev.append(("correction", b["date"], b["kind"].title()))
    if ev:
        top = "strong" if any(e[0] == "strong" for e in ev) else "correction"
        best = max((e for e in ev if e[0] == top), key=lambda e: e[1])
        weak[eid] = dict(strength=top, date=best[1], what=best[2], n_events=len(ev))

# ---- support edges --------------------------------------------------------------------------------------------
edges = []  # all links, for the graph
support = []  # (D, B, via)
for lt, s, t in ds.execute("SELECT link_type, source_id, target_id FROM links"):
    edges.append(dict(type=lt, source=s, target=t))
    if lt == "derives from": support.append((s, t, lt))
    elif lt in ("implements", "tests"): support.append((t, s, lt))
for k, v in conj.items():
    for bid in sorted(set(re.findall(r'\[([A-Za-z]+[0-9]*[a-z]?(?:-[0-9a-z]+)?)\]', v["depends_on"])) |
                      set(re.findall(r'(?:^|\. |\)\. )([A-Z][A-Za-z]*[0-9]+)\s\(', v["depends_on"]))):
        if bid in nodes and bid != k:
            support.append((k, bid, "depends_on"))
support = sorted(set((d, b, via) for d, b, via in support
                     if d in nodes and b in nodes and d not in glossary and b not in glossary and d != b))

# ---- acknowledgement check ------------------------------------------------------------------------------------
def acknowledged(d, b, wdate):
    t = text.get(d, "")
    for m in re.finditer(ID_IN_TEXT.format(re.escape(b)), t):
        if WEAK_WORDS.search(t[max(0, m.start() - 400): m.end() + 400]):
            return "(a) nearby weakening word"
    for bn in banners.get(d, []):
        if bn["date"] >= wdate:
            para = t[bn["pos"]: t.find("\n\n", bn["pos"]) if t.find("\n\n", bn["pos"]) > 0 else len(t)]
            if re.search(ID_IN_TEXT.format(re.escape(b)), para):
                return "(b) later banner mentions basis"
    return None

cands, acks = [], []
for d, b, via in support:
    if b not in weak:
        continue
    w = weak[b]
    a = acknowledged(d, b, w["date"])
    row = dict(dependent=d, dependent_title=nodes[d]["title"], basis=b, basis_title=nodes[b]["title"], via=via,
               strength=w["strength"], basis_event=w["what"], basis_date=w["date"],
               dependent_label=(latest.get(d) or {}).get("label") or nodes[d]["status"],
               mentions_basis_in_text=bool(re.search(ID_IN_TEXT.format(re.escape(b)), text.get(d, ""))))
    (acks if a else cands).append({**row, "ack": a})

cands.sort(key=lambda r: (r["strength"] != "strong", r["basis"], r["dependent"]))
json.dump(dict(rules="docs/audits/STALE_SUPPORT_AUDIT_2026_12_18.md", n_support_edges=len(support),
               n_weakened_bases=len(weak), n_weakened_strong=sum(w["strength"] == "strong" for w in weak.values()),
               candidates=cands, acknowledged=acks), open(OUT / "candidates.json", "w"), indent=1, ensure_ascii=False)

# ---- graph export for the visualization -------------------------------------------------------------------------
anchors = defaultdict(lambda: dict(n=0, high=0, contradicts=0, preprint=0))
for eid, conf, rel, stab in hc.execute("SELECT entry_id, confidence, relationship, source_stability_class FROM external_anchors"):
    a = anchors[eid]; a["n"] += 1; a["high"] += conf == "high"; a["contradicts"] += rel == "contradicts"
    a["preprint"] += stab == "preprint-evolving"
internal = {r[0]: r[1] for r in hc.execute("SELECT entry_id, scrutiny_level FROM internal_constructions")}
stale_by_d = defaultdict(list)
for c in cands:
    stale_by_d[c["dependent"]].append(c["basis"])
gnodes = []
for k, v in nodes.items():
    L = latest.get(k)
    gnodes.append(dict(id=k, title=v["title"], kind=v["kind"], group=v["group"], domain=v["domain"].split("·")[0].split(",")[0].strip(),
                       wiki_status=v["status"], label=L["label"] if L else None, label_date=L["date"] if L else None,
                       history=history.get(k, []), banners=[dict(kind=b["kind"], date=b["date"]) for b in banners.get(k, [])],
                       anchors=anchors[k] if k in anchors else dict(n=0, high=0, contradicts=0, preprint=0),
                       internal=internal.get(k), glossary=k in glossary, weakened=weak.get(k),
                       stale_on=sorted(set(stale_by_d.get(k, [])))))
json.dump(dict(nodes=gnodes, edges=[e for e in edges if e["source"] in nodes and e["target"] in nodes],
               support=[dict(dependent=d, basis=b, via=v) for d, b, v in support]),
          open(OUT / "graph.json", "w"), ensure_ascii=False)

strong = [c for c in cands if c["strength"] == "strong"]
print(f"support edges {len(support)} | weakened bases {len(weak)} ({sum(w['strength']=='strong' for w in weak.values())} strong)")
print(f"edges onto weakened bases: {len(cands)+len(acks)} | acknowledged {len(acks)} | candidates {len(cands)} "
      f"(strong {len(strong)}, correction {len(cands)-len(strong)})")
for c in strong:
    print(f"  STRONG  {c['dependent']:8s} <-{c['via']:12s}- {c['basis']:8s} [{c['basis_event']} {c['basis_date']}] "
          f"dep label={c['dependent_label']} mentions={c['mentions_basis_in_text']}")
