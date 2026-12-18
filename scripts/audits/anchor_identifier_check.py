"""
Anchor identifier and retraction check (2026-12-18). Rules: docs/audits/ANCHOR_IDENTIFIER_CHECK_RULES_2026_12_18.md.

Fetches Crossref records for every DOI anchor and arXiv records for every arXiv anchor, applies the flag rules,
and writes data/reports/anchor_identifier_check_2026_12/{raw.json, flags.json}. Read-only on the databases.
Resumable: raw.json caches every fetched identifier.
"""
import json
import re
import sqlite3
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

HIST = Path("data/wiki_history.db")
OUT = Path("data/reports/anchor_identifier_check_2026_12"); OUT.mkdir(parents=True, exist_ok=True)
RAW = OUT / "raw.json"
UA = {"User-Agent": "ds-wiki-anchor-check/1.0"}
PAUSE = 0.4
STOP = {"with", "from", "that", "this", "their", "into", "theory", "part", "upon", "über", "about", "between"}


def get(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, b""
            time.sleep(3 * (k + 1))
        except Exception:
            time.sleep(3 * (k + 1))
    return None, b""


def crossref(doi):
    q = urllib.parse.quote(doi, safe="")
    st, body = get(f"https://api.crossref.org/works/{q}")
    rec = {"status": st}
    if st == 200:
        m = json.loads(body)["message"]
        dp = (m.get("issued") or {}).get("date-parts") or [[None]]
        rec.update(title=(m.get("title") or [""])[0], authors=[a.get("family", "") for a in m.get("author", [])[:4]],
                   year=dp[0][0], type=m.get("type"), container=(m.get("container-title") or [""])[0])
    time.sleep(PAUSE)
    st2, body2 = get(f"https://api.crossref.org/works?filter=updates:{q}&select=DOI,type,title,update-to&rows=20")
    ups = []
    if st2 == 200:
        for it in json.loads(body2)["message"]["items"]:
            for u in it.get("update-to", []):
                if u.get("DOI", "").lower() == doi.lower():
                    ups.append({"notice": it.get("DOI"), "type": u.get("type"), "label": u.get("label"),
                                "source": u.get("source"), "date": (u.get("updated") or {}).get("date-time")})
    rec["updates"] = ups; rec["updates_status"] = st2
    time.sleep(PAUSE)
    return rec


def arxiv(ids):
    out = {}
    for k in range(0, len(ids), 40):
        chunk = ids[k:k + 40]
        st, body = get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"id_list": ",".join(chunk), "max_results": len(chunk)}))
        ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
        if st == 200:
            for e in ET.fromstring(body).findall("a:entry", ns):
                aid = e.find("a:id", ns).text.split("/abs/")[-1]
                base = re.sub(r"v\d+$", "", aid)
                title = " ".join((e.find("a:title", ns).text or "").split())
                summ = " ".join((e.find("a:summary", ns).text or "").split())
                com = e.find("x:comment", ns)
                com = " ".join(com.text.split()) if com is not None and com.text else ""
                out[base] = {"status": 200, "title": title, "year": int(e.find("a:published", ns).text[:4]),
                             "authors": [a.find("a:name", ns).text.split()[-1] for a in e.findall("a:author", ns)[:4]],
                             "withdrawn": bool(re.search(r"withdraw", com + " " + summ[:300], re.I)), "comment": com[:200]}
        time.sleep(3)
    for i in ids:
        out.setdefault(re.sub(r"v\d+$", "", i), {"status": 404})
    return out


def words(s):
    return {w for w in re.findall(r"[a-zà-ÿ]{4,}", (s or "").lower()) if w not in STOP}


def flag(anchor_title, rec, resolver):
    if rec.get("status") != 200:
        return ["not_found"] if rec.get("status") == 404 else ["fetch_error"]
    fl = []
    rw = words(rec.get("title"))
    if rw and len(rw & words(anchor_title)) / len(rw) < 0.6:
        fl.append("title_mismatch")
    yrs = [int(y) for y in re.findall(r"\b(1[5-9]\d\d|20\d\d)\b", anchor_title or "")]
    if yrs and rec.get("year") and min(abs(y - rec["year"]) for y in yrs) > 2:
        fl.append("year_mismatch")
    for u in rec.get("updates", []):
        t = (u.get("type") or "").lower()
        if "retract" in t:
            fl.append("retracted")
        elif "concern" in t:
            fl.append("expression_of_concern")
        elif "withdraw" in t or "removal" in t:
            fl.append("withdrawn")
        elif t:
            fl.append("correction_noted")
    if rec.get("withdrawn"):
        fl.append("withdrawn")
    return sorted(set(fl)) or ["ok"]


def main():
    h = sqlite3.connect(HIST)
    rows = h.execute("SELECT id, entry_id, source, identifier, title FROM external_anchors "
                     "WHERE source IN ('doi','arxiv') ORDER BY id").fetchall()
    raw = json.load(open(RAW)) if RAW.exists() else {"doi": {}, "arxiv": {}}
    dois = sorted({r[3].strip() for r in rows if r[2] == "doi"})
    for n, d in enumerate(dois, 1):
        if d in raw["doi"] and raw["doi"][d].get("status") in (200, 404):
            continue
        raw["doi"][d] = crossref(d)
        if n % 25 == 0:
            json.dump(raw, open(RAW, "w"), indent=1, ensure_ascii=False); print(f"  {n}/{len(dois)} DOIs", flush=True)
    json.dump(raw, open(RAW, "w"), indent=1, ensure_ascii=False)
    aids = sorted({re.sub(r"^arxiv:", "", r[3].strip(), flags=re.I) for r in rows if r[2] == "arxiv"})
    missing = [a for a in aids if re.sub(r"v\d+$", "", a) not in raw["arxiv"]]
    if missing:
        raw["arxiv"].update(arxiv(missing))
        json.dump(raw, open(RAW, "w"), indent=1, ensure_ascii=False)
    flags = []
    for aid, eid, src, ident, title in rows:
        key = ident.strip() if src == "doi" else re.sub(r"v\d+$", "", re.sub(r"^arxiv:", "", ident.strip(), flags=re.I))
        rec = raw[src].get(key, {"status": None})
        flags.append({"anchor_id": aid, "entry_id": eid, "source": src, "identifier": ident, "anchor_title": title,
                      "resolved_title": rec.get("title"), "resolved_year": rec.get("year"),
                      "resolved_authors": rec.get("authors"), "updates": rec.get("updates", []),
                      "flags": flag(title, rec, src)})
    json.dump(flags, open(OUT / "flags.json", "w"), indent=1, ensure_ascii=False)
    c = Counter(f for r in flags for f in r["flags"])
    print("rows", len(flags), dict(c.most_common()))


if __name__ == "__main__":
    main()
