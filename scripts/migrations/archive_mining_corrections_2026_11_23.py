"""
Archive-mining corrections — 2026-11-23 (audit_ref gsw-archive-mining-2026-11-23). Mode A: corrections only,
no promotions, no label changes.

WHY
---
Mining the owner's Feb 2026 pre-wiki archive (docs/prior_art_reviews/ARCHIVE_MINING_FEB2026_2026_11_23.md §4)
exposed three errors that the archive passed into the wiki:
  1. F5 lists framework claims under "What's Established", including "Quantum yield of 2 (two protons per
     electron) cannot be explained classically". Per electron, cytochrome c oxidase takes up one chemical proton
     (to water) and pumps one more (Wikström 1977) — ordinary stoichiometry, not a quantum effect.
  2. G1 / T4: z = exp(∫ (1/D)(dD/dr) dr) − 1 integrates exactly to D_eff(r)/D_eff(0) − 1. Redshift depends only
     on the endpoints, so T4's along-the-path residual test does not follow from the formula; and a decreasing
     D_eff (G1's own claim) gives z < 0, a blueshift.
  3. M1 calls the binding dominance index D_i = λ_i / Σ λ_j a framework innovation. Shadow prices carry the units
     of their constraints, so the sum is not unit-invariant (the error West et al. 2003 caught in Darveau 2002,
     BIO13); made dimensionless (elasticities) it is the flux-control summation theorem (Kacser & Burns 1973).

WHAT THIS DOES
--------------
1. sections: dated CORRECTION banners appended after the wrong text, which stays unchanged above them.
2. conjectures: P1 claim gains a NOTE banner (label unchanged).
3. wiki_history.db external_anchors: one anchor added (Wikström 1977 on F5; Crossref-checked metadata).
4. wiki_history.db confidence_calibration: one append-only row for P1 (Speculative, unchanged) — the only
   corrected entity with calibration history (rule of 2026-10-18).

SAFETY
------
Dry run by default; --apply writes. A target already carrying this audit_ref is skipped (idempotent). Every
check string must be present exactly once in a pending target. Post-write read-back verifies each value.

Run:  python3 scripts/migrations/archive_mining_corrections_2026_11_23.py
      python3 scripts/migrations/archive_mining_corrections_2026_11_23.py --apply
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-archive-mining-2026-11-23"
D = "2026-11-23"
REPORT = "docs/prior_art_reviews/ARCHIVE_MINING_FEB2026_2026_11_23.md"


def banner(body, kind="CORRECTION", tail="The text above is unchanged."):
    return f"\n\n> **{kind} {D} (`{AUDIT_REF}`).** {body} *{tail}*"


ENDPOINT = ("The formula's integrand is d(ln D_eff)/dr, so the integral is exactly ln D_eff(r) − ln D_eff(0) and "
            "z(r) = D_eff(r)/D_eff(0) − 1. The predicted redshift depends only on D_eff at the source and at the "
            "observer, not on the structure the light crosses in between: any profile with the same endpoints gives the "
            "same z. A further problem is the sign: for D_eff decreasing along the path, which is what the claim "
            "describes, the formula gives z < 0, a blueshift.")

# (entry_id, section_name, [check strings], banner text)
SECTIONS = [
    ("F5", "What's Established",
     ["Quantum yield of 2 (two protons per electron) cannot be explained classically",
      "KIE ~7.7 in D₂O confirms proton tunneling",
      "dual-Arrhenius structure"],
     banner(
         "(1) 'Quantum yield of 2 … cannot be explained classically' is wrong. For each electron delivered to oxygen, "
         "cytochrome c oxidase takes up one 'chemical' proton, which ends up in water, and pumps one more across the "
         "membrane (Wikström 1977, Nature 266:271). Two protons per electron is ordinary stoichiometry, not a quantum "
         "effect. (2) A kinetic isotope effect of ~7.7 is consistent with proton tunnelling but does not by itself "
         "confirm it; read 'confirms' as 'is consistent with'. (3) The last two sentences are claims of the framework "
         "this entry came from (rate-dependent reperfusion as 'Type VI hysteresis'; a 'dual-Arrhenius' ROS corridor), "
         "not established results. Their literature has not yet been checked; they are candidates in the archive-"
         "mining report (" + REPORT + " §3, items 1–2). Turnover ~10³ s⁻¹ stands.")),
    ("G1", "Formula", ["\\exp\\left(\\int_0^r \\frac{1}{D_{\\text{eff}}(r')}"],
     banner(ENDPOINT)),
    ("G1", "What The Math Says",
     ["Where D_eff decreases (more structure, higher effective dimensionality locally)"],
     banner(ENDPOINT + " The parenthesis in this section is also self-contradictory (D_eff 'decreases' is glossed as "
            "'higher effective dimensionality'), and its last sentence, residuals correlating with foreground "
            "geometry, does not follow from the formula above.")),
    ("G1", "What Would Kill It",
     ["No correlation between redshift residuals and foreground large-scale structure geometry"],
     banner("The Gate G4 criterion tests something the formula does not predict: because z depends only on the "
            "endpoint values of D_eff, a correlation with intervening structure (or its absence) neither supports nor "
            "contradicts the law as written. Separately, a dissipative ('tired-light') redshift is constrained "
            "independently of this formula by supernova light-curve time dilation and the CMB blackbody spectrum.")),
    ("T4", "Formula", ["\\exp\\left(\\int \\frac{1}{D_{\\text{eff}}}"],
     banner(ENDPOINT + " So the protocol's premise — that the formula predicts residuals tracking intervening "
            "structure — does not hold for this formula. Any along-path test needs a path-dependent model, which the "
            "framework has not stated.")),
    ("T4", "What The Math Says",
     ["Lines of sight through high-structure regions (galaxy clusters, cosmic filaments) should show systematic residuals"],
     banner("This prediction does not follow from the stated formula, which depends only on the endpoints (see the "
            "Formula section). Note also that under standard cosmology the null is not 'no correlation': "
            "gravitational lensing by foreground structure and peculiar velocities produce structure-correlated "
            "supernova residuals, which any such test must model.")),
    ("M1", "How the Framework Uses It",
     ["the binding dominance index $D_i(D_{\\text{eff}}) = \\lambda_i / \\sum_{j \\in A} \\lambda_j$"],
     banner("As written, D_i is not well defined: each shadow price λ_i carries the units of its own constraint "
            "(objective units per unit of that constraint), so summing λ_j across different constraints, and the "
            "resulting shares, change with the choice of units. This is the error West et al. 2003 identified in "
            "Darveau et al. 2002's control-coefficient weights (BIO13). The unit-invariant version uses elasticities, "
            "λ_i·g_i/f*, and for flux control is the summation theorem of metabolic control analysis (Kacser & Burns "
            "1973; Heinrich & Rapoport 1974), where flux-control coefficients sum to 1 and control is usually shared "
            "among several steps.")),
    ("M1", "What's Extended",
     ["are framework innovations from DS 2.1"],
     banner("The normalised share of control across limiting factors is not new: it is the flux-control summation "
            "theorem of metabolic control analysis (Kacser & Burns 1973; Heinrich & Rapoport 1974), and its "
            "unit-invariant form needs elasticities (see How the Framework Uses It; BIO13). What remains framework-"
            "specific is parameterising the shares by D_eff, which inherits D_eff's open problems (P5–P7).")),
]

P1_BANNER = banner(
    "G1's stated redshift formula integrates to z = D_eff(r)/D_eff(0) − 1: it depends only on the endpoint values of "
    "D_eff, and a decreasing D_eff gives a blueshift. As written, the law therefore cannot produce the structure-"
    "dependent residuals that this conjecture's would_kill and Gate G4 (T4) rely on. The label is unchanged "
    "(Speculative); the conjecture needs a path-dependent formulation before any test is meaningful. Report: "
    + REPORT + " §4.", kind="NOTE", tail="The claim above is unchanged.")

ANCHORS = [
    ("F5", "doi", "10.1038/266271a0",
     "Wikström 1977 - Proton pump coupled to cytochrome c oxidase in mitochondria (Nature 266:271-273)",
     1, "canonical", "cites", None, "medium",
     "Crossref metadata checked 2026-11-23 (title, journal, volume, pages, year). Cited for the stoichiometry "
     "correction: per electron, one chemical proton taken up to water plus one pumped proton; full text not read. "
     "Added by " + AUDIT_REF + "."),
]

CALIBRATIONS = [
    ("P1", "conjecture", "Speculative", D, AUDIT_REF,
     "Speculative (unchanged) — the G1 formula is endpoint-only (z = D(r)/D(0) − 1) and gives a blueshift for "
     "decreasing D_eff; the structure-residual test does not follow [internal-inconsistency]",
     "Archive-mining pass. The integrand of G1's redshift law is d ln D_eff/dr, so the line-of-sight integral reduces "
     "to the endpoint ratio; along-path structure cannot affect z, contrary to T4 and Gate G4, and the sign is "
     "inverted for the claimed decreasing gradient. Found while mining the owner's Feb 2026 archive (DS 2.3 case study "
     "B uses the inverse ratio). Label unchanged: P1 was already Speculative with no independent support. Report: "
     + REPORT + " §4."),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    wc = sqlite3.connect(DS_WIKI_DB)
    hc = sqlite3.connect(WIKI_HISTORY_DB)

    plan = []
    for eid, name, checks, text in SECTIONS:
        rows = wc.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name=?", (eid, name)).fetchall()
        if len(rows) != 1:
            raise SystemExit(f"ABORT — {eid}/{name}: expected 1 section, found {len(rows)}")
        sid, content = rows[0]
        if AUDIT_REF in content:
            print(f"skip (applied)  {eid} / {name}")
            continue
        for c in checks:
            n = content.count(c)
            if n != 1:
                raise SystemExit(f"ABORT — {eid}/{name}: check string found {n}× : {c[:60]!r}")
        plan.append(("section", sid, content + text, f"{eid} / {name}"))
        print(f"pending         {eid} / {name}")

    (claim,) = wc.execute("SELECT claim FROM conjectures WHERE id='P1'").fetchone()
    if AUDIT_REF in claim:
        print("skip (applied)  P1 claim")
    else:
        if claim.count("Cosmological redshift is dimensional gradient attenuation") != 1:
            raise SystemExit("ABORT — P1 claim text not as expected")
        plan.append(("conjecture", "P1", claim + P1_BANNER, "P1 claim"))
        print("pending         P1 claim")

    anc = [a for a in ANCHORS if not hc.execute(
        "SELECT 1 FROM external_anchors WHERE entry_id=? AND source=? AND identifier=? AND relationship=?",
        (a[0], a[1], a[2], a[6])).fetchone()]
    cal = [c for c in CALIBRATIONS if not hc.execute(
        "SELECT 1 FROM confidence_calibration WHERE entity_id=? AND calibration_date=? AND audit_ref=?",
        (c[0], c[3], c[4])).fetchone()]
    print(f"pending         {len(anc)} anchor insert(s), {len(cal)} calibration row(s)")

    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply.")
        return

    with wc, hc:
        for kind, key, new, _ in plan:
            if kind == "section":
                wc.execute("UPDATE sections SET content=? WHERE id=?", (new, key))
            else:
                wc.execute("UPDATE conjectures SET claim=? WHERE id=?", (new, key))
        for (eid, src, ident, title, tier, stab, rel, role, conf, notes) in anc:
            hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                          source_stability_class, relationship, canonical_role, verified_date, verified_by_session,
                          confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                       (eid, src, ident, None, title, tier, stab, rel, role, D, AUDIT_REF, conf, notes))
        for c in cal:
            hc.execute("""INSERT INTO confidence_calibration (entity_id, entity_type, confidence, calibration_date,
                          audit_ref, short_status, rationale) VALUES (?,?,?,?,?,?,?)""", c)

    for kind, key, new, label in plan:
        q = ("SELECT content FROM sections WHERE id=?" if kind == "section"
             else "SELECT claim FROM conjectures WHERE id=?")
        assert wc.execute(q, (key,)).fetchone()[0] == new, f"read-back failed: {label}"
    for a in ANCHORS:
        assert hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND identifier=?", (a[0], a[2])).fetchone()
    for c in CALIBRATIONS:
        assert hc.execute("SELECT 1 FROM confidence_calibration WHERE entity_id=? AND audit_ref=?", (c[0], c[4])).fetchone()
    print(f"\nApplied: {len(plan)} text targets, {len(anc)} anchors, {len(cal)} calibration rows; read-back OK.")


if __name__ == "__main__":
    main()
