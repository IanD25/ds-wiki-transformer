"""
Fold-in: von Bertalanffy growth balance (BIO26) and Charnov's marginal value theorem (BIO27). 2026-12-14
(audit_ref gsw-growth-balance-mvt-2026-12-14). Mode A. Owner-approved 2026-12-14 ("Yes, fold them in").

WHY
---
The owner's "oyster index" ("gain vs cost being the mechanism that governs surface to volume ratio",
2026-12-14) has two established homes that the wiki lacked:
  - von Bertalanffy's anabolism–catabolism growth balance (body design);
  - Charnov's marginal value theorem (the behavioural stop/leave decision).
The metabolic-scaling cluster (C1, H5, BIO14) leans on the same surface and volume terms without naming the
balance. G3 report: docs/prior_art_reviews/G3_METABOLIC_CURVATURE_MAP_AND_GATES_2026_12_14.md.

Reading record (each statement is limited to what was read):
  - Karkach 2006 (Demographic Research 15:347, open access): full text of §3.3.1 read 2026-12-14. Gives
    dM/dt = ηM^m − κM^n, Pütter's balance, the n = 1 solution, and Bertalanffy's 1951 metabolic-type table.
  - von Bertalanffy 1957 (Q. Rev. Biol. 32:217) and Charnov 1976 (Theor. Pop. Biol. 9:129): NOT read in full
    (paywalled); bibliographic records Crossref-checked; content via Karkach 2006 and the MVT literature.
  - Nonacs 2001 (Behav. Ecol. 12:71): NOT read; Crossref-checked; cited only for the reported mixed
    quantitative support.
  - Wikipedia 'Marginal value theorem' (raw text read 2026-12-14): living reference, quoting Charnov's rule.

No conjectures, no Q-entries, no promotions, no calibration rows.

Dry run by default; --apply writes. Idempotent. Writes are read back afterwards.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-growth-balance-mvt-2026-12-14"
D = "2026-12-14"
G3 = "docs/prior_art_reviews/G3_METABOLIC_CURVATURE_MAP_AND_GATES_2026_12_14.md"


def tags_block(tags):
    return "\n".join(f"• {t}" for t in tags)


T26 = ["von Bertalanffy growth", "Pütter balance", "anabolism and catabolism", "surface law", "square-cube law",
       "asymptotic size", "determinate growth", "Brody–Bertalanffy curve", "gain versus upkeep",
       "surface-to-volume ratio", "Dynamic Energy Budget", "oyster index (owner's term)"]
T27 = ["marginal value theorem", "optimal foraging", "patch leaving", "diminishing returns", "opportunity cost",
       "average rate of gain", "giving-up rule", "optimal stopping", "Charnov 1976"]

ENTRIES = [
    dict(id="BIO26",
         title="BIO26: Growth as a Surface-Gain / Volume-Upkeep Balance (Pütter 1920; von Bertalanffy 1941, 1957)",
         filename="BIO26_von_bertalanffy_growth_balance.md", scale="organismal", domain="biology",
         status="established", confidence="Tier 1", type_group="RL",
         sections=[
             ("What It Claims",
              "An organism grows as long as building up outpaces breaking down, and stops when the two are equal "
              "(Pütter 1920, via Karkach 2006). Von Bertalanffy (1941, 1957) wrote this as a balance between "
              "anabolism, which scales with an absorbing *surface*, and catabolism, the upkeep of the whole *volume* "
              "of tissue. Because volume grows faster than surface (the square-cube law), upkeep eventually catches "
              "up with intake and growth stops at an asymptotic size. At that size the surface-to-volume ratio is set "
              "by the ratio of upkeep to gain.\n\n"
              "The resulting growth curve, the 'von Bertalanffy' or 'Brody–Bertalanffy' curve, is the first model "
              "built specifically for individual growth. It is widely used for animals (it is the standard growth "
              "curve in fisheries) and humans (Karkach 2006). Von Bertalanffy (1951) linked growth types to "
              "metabolic types. Where respiration is surface-proportional (bivalves such as mussels, fish, mammals), "
              "growth reaches a steady state. Where it is weight-proportional (insect larvae, land snails, "
              "earthworms), growth is exponential until metamorphosis or a seasonal cycle intervenes.\n\n"
              "Status: the balance and its curve are textbook (Established). The specific exponents are contested. "
              "m = 2/3 is the surface-law choice, and WBE-type models use 3/4. Dynamic Energy Budget theory "
              "(Kooijman) builds a fuller version on the same idea."),
             ("Mathematical Form",
              "General balance (Karkach 2006, Eq. 19):\n"
              "  dM/dt = η·M^m − κ·M^n      (η: anabolism constant; κ: catabolism constant)\n\n"
              "Surface-law case, n = 1, m = 2/3:\n"
              "  dM/dt = η·M^(2/3) − κ·M\n"
              "  asymptotic size  M_max = (η/κ)^(1/(1−m)) = (η/κ)³\n"
              "  at M_max:  surface/volume ∝ M_max^(−1/3) = κ/η   (upkeep ÷ gain)\n\n"
              "Solution for n = 1 (Karkach 2006, Eq. 20):\n"
              "  M(t) = { η/κ − [η/κ − M₀^(1−m)] · e^(−(1−m)κt) }^(1/(1−m))"),
             ("Constraint Category",
              "Geometric–thermodynamic (Ge): size is set where intake through a boundary that scales as M^(2/3) "
              "matches upkeep of a volume that scales as M¹. It is a balance of two geometric scalings, not a "
              "minimum or bottleneck."),
             ("DS Cross-References",
              "C1 (metabolic scaling) and BIO14 (metabolic-level boundaries) use the same two ingredients, a surface "
              "term ∝ M^(2/3) and a volume term ∝ M. **Three ways to combine them answer three different questions** "
              "(G3 report):\n"
              "- the *difference* (gain − upkeep) gives growth and adult size (this entry);\n"
              "- the *sum* of two costs gives a metabolic curve that bends upward (convex), as observed in pooled "
              "mammal BMR (Ballesteros et al. 2018, anchored on H5);\n"
              "- the *smaller of the two* (a bottleneck) gives a curve that bends downward (concave), which the "
              "mammal data do not show.\n\n"
              "H5's earlier puzzle came from treating constraints as a minimum. BIO27 (the marginal value theorem) "
              "applies the same gain-versus-cost balance to a decision (when to stop) rather than to body size. The "
              "owner's 'oyster index' (2026-12-14) is this balance."),
             ("Mathematical Archetype",
              "Mathematical archetype: equilibrium-condition\n\n"
              "Growth stops at the fixed point where a surface-scaled gain equals a volume-scaled loss.\n\n"
              "Dimensional sensitivity: D-sensitive. The exponent 2/3 is (d−1)/d for d = 3, the surface-to-volume "
              "scaling of a three-dimensional body; in d dimensions M_max = (η/κ)^d. This is ordinary geometry and "
              "does not rely on the DS-internal Ω_D posit."),
             ("What The Math Says",
              "An animal takes in energy through its surfaces (gut lining, gills, a filter) and pays to keep all of "
              "its tissue alive. Small, it has lots of surface for its bulk, so intake beats upkeep and it grows. As "
              "it grows, bulk outruns surface, and upkeep catches up. Growth stops where the two balance, and that "
              "balance point fixes both the adult size and how much surface it has per unit of bulk. Double the "
              "efficiency of intake and the final mass goes up eightfold, because of the cube."),
             ("Concept Tags", tags_block(T26)),
         ],
         properties=[("DS Facets", "Constraint Category", "Ge", 0), ("entries", "concept_tags", ", ".join(T26), 0),
                     ("DS Facets", "mathematical_archetype", "equilibrium-condition", 1),
                     ("DS Facets", "dimensional_sensitivity", "D-sensitive", 2)],
         tags=[(40, "primary", "growth physiology: anabolism–catabolism balance"),
               (39, "secondary", "individual growth curves used in population ecology and fisheries")]),
    dict(id="BIO27",
         title="BIO27: The Marginal Value Theorem — When to Stop Exploiting a Diminishing Resource (Charnov 1976)",
         filename="BIO27_marginal_value_theorem.md", scale="organismal", domain="biology",
         status="established", confidence="Tier 1", type_group="RL",
         sections=[
             ("What It Claims",
              "Charnov's (1976) marginal value theorem says: 'The predator should leave the patch it is presently in "
              "when the marginal capture rate in the patch drops to the average capture rate for the habitat' "
              "(quoted via the Wikipedia article). Gains within a patch show diminishing returns, because the "
              "resource is depleted, and moving between patches costs time. The rate-maximising rule is to leave when "
              "the *instantaneous* gain rate falls to the best *long-run average* rate achievable, which includes "
              "travel. The comparison is with an opportunity cost (what else the time could earn), not with zero "
              "net gain.\n\n"
              "Predictions:\n"
              "- stay longer when patches are farther apart, or when the habitat as a whole is poorer;\n"
              "- leave every patch type at the same marginal rate.\n\n"
              "Applied to foraging birds and mammals, plant root placement and mating duration (dung flies).\n\n"
              "Status: the theorem is a standard optimality model (Established as a model). Empirical support is "
              "qualitatively good but quantitatively mixed: a review of quantitative tests (Nonacs 2001) is "
              "reported to find most deviating from the exact predictions, often explained by state dependence such "
              "as hunger or risk. (Nonacs was not read here.)"),
             ("Mathematical Form",
              "Patch gain function g(t), increasing and concave (diminishing returns); mean travel time τ between "
              "patches.\n"
              "  long-run rate  R(t) = g(t) / (t + τ)\n"
              "  optimal residence time t*:  g′(t*) = R* = g(t*) / (t* + τ)\n"
              "Geometrically: t* is where the line from (−τ, 0) is tangent to g(t)."),
             ("Constraint Category",
              "Informatic–economic (In): an optimality condition on time allocation under diminishing returns, "
              "where the marginal gain equals the opportunity cost."),
             ("DS Cross-References",
              "BIO26 (the growth balance): the same 'stop where gain meets cost' logic, applied to body size rather "
              "than to a decision. The difference is that BIO26 compares gain with upkeep, a literal cost, while "
              "the MVT compares marginal gain with the average achievable rate, an opportunity cost. F4 (saturation "
              "dynamics): the MVT needs a saturating gain curve. The owner's 'oyster index' (2026-12-14): a bivalve "
              "closing its valves when sorting silt costs more than the food is worth is a gain-versus-cost stop "
              "rule. Strictly, the MVT form compares the marginal gain with the best alternative rate, so 'stop when "
              "net gain reaches zero' is a special case."),
             ("Mathematical Archetype",
              "Mathematical archetype: optimization-principle\n\n"
              "A tangency (first-order) condition that maximises a long-run rate.\n\n"
              "Dimensional sensitivity: D-invariant. Nothing depends on spatial dimension or on the DS-internal Ω_D "
              "posit."),
             ("What The Math Says",
              "Picking apples: the first minute at a tree is rich, the tenth minute is slow because the easy fruit "
              "is gone. Walking to the next tree costs time. The best moment to move on is when what you are picking "
              "right now has dropped to the average rate you could get overall, walking included. If trees are far "
              "apart, you stay longer at each; if the orchard is poor everywhere, you also stay longer, because "
              "moving buys you less."),
             ("Concept Tags", tags_block(T27)),
         ],
         properties=[("DS Facets", "Constraint Category", "In", 0), ("entries", "concept_tags", ", ".join(T27), 0),
                     ("DS Facets", "mathematical_archetype", "optimization-principle", 1),
                     ("DS Facets", "dimensional_sensitivity", "D-invariant", 2)],
         tags=[(39, "primary", "optimal foraging theory (behavioural ecology)"),
               (38, "secondary", "optimality models under natural selection")]),
]

LINKS = [
    ("BIO26", "C1", "couples to", "1",
     "The same surface (M^(2/3)) and volume (M) terms: their difference sets growth and adult size (BIO26); their "
     "sum gives a convex metabolic curve (C1); a minimum would give a concave one. Added by " + AUDIT_REF + "."),
    ("BIO26", "BIO14", "couples to", "2",
     "Glazier's metabolic-level boundaries use the same surface- and volume-related processes, qualitatively. Added "
     "by " + AUDIT_REF + "."),
    ("BIO27", "BIO26", "analogous to", "2",
     "Both stop where gain meets cost: BIO26 for body size (gain vs upkeep), BIO27 for a decision (marginal gain vs "
     "opportunity cost). Added by " + AUDIT_REF + "."),
    ("BIO27", "F4", "couples to", "2",
     "The MVT requires a saturating (diminishing-return) gain curve. Added by " + AUDIT_REF + "."),
]

ANCHORS = [
    ("BIO26", "doi", "10.1086/401873",
     "von Bertalanffy 1957 - Quantitative laws in metabolism and growth (Q. Rev. Biol. 32:217-231)",
     "canonical_authority", "progenitor", "medium",
     "Not read in full (paywalled). Crossref-checked 2026-12-14. Content taken via Karkach 2006 §3.3.1. Added by "
     + AUDIT_REF + "."),
    ("BIO26", "doi", "10.4054/DemRes.2006.15.12",
     "Karkach 2006 - Trajectories and models of individual growth (Demographic Research 15:347-400)",
     "canonical_authority", "comprehensive_survey", "high",
     "Open access; §3.3.1 read in full 2026-12-14: Pütter's balance, Eq. 19 (dM/dt = ηM^m − κM^n), Eq. 20 (the "
     "n = 1 solution), and Bertalanffy's 1951 metabolic-type table. Crossref-checked. Added by " + AUDIT_REF + "."),
    ("BIO27", "doi", "10.1016/0040-5809(76)90040-x",
     "Charnov 1976 - Optimal foraging, the marginal value theorem (Theor. Pop. Biol. 9:129-136)",
     "canonical_authority", "progenitor", "medium",
     "Not read in full (paywalled). Crossref-checked 2026-12-14. The rule is quoted via the Wikipedia article. Added "
     "by " + AUDIT_REF + "."),
    ("BIO27", "wikipedia", "https://en.wikipedia.org/wiki/Marginal_value_theorem",
     "Wikipedia - Marginal value theorem", "canonical_authority", "living_reference", "medium",
     "Raw article text read 2026-12-14: definition, Charnov's quoted rule, assumptions, examples. Added by "
     + AUDIT_REF + "."),
    ("BIO27", "doi", "10.1093/oxfordjournals.beheco.a000381",
     "Nonacs 2001 - State dependent behavior and the Marginal Value Theorem (Behav. Ecol. 12:71-83)",
     "cites", None, "low",
     "Not read. Crossref-checked 2026-12-14. Cited only for the secondhand report that quantitative tests often "
     "deviate from MVT predictions. Added by " + AUDIT_REF + "."),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    wc = sqlite3.connect(DS_WIKI_DB)
    hc = sqlite3.connect(WIKI_HISTORY_DB)
    allowed = {r[0] for r in wc.execute("SELECT link_type FROM link_type_definitions")}
    new_ids = {e["id"] for e in ENTRIES}
    for (s, t, lt, _, _) in LINKS:
        assert lt in allowed, lt
        for x in (s, t):
            if x not in new_ids and not wc.execute("SELECT 1 FROM entries WHERE id=?", (x,)).fetchone():
                raise SystemExit(f"ABORT — endpoint {x} missing")
    pending = [e for e in ENTRIES if not wc.execute("SELECT 1 FROM entries WHERE id=?", (e["id"],)).fetchone()]
    print(f"pending         {len(pending)} new entries: {[e['id'] for e in pending]}; links, anchors and tags "
          "if absent")
    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply.")
        return
    fn = {e["id"]: e["filename"] for e in ENTRIES}
    label = lambda x: (f"[{x}](entries/{fn[x]})" if x in fn else
                       f"[{x}](entries/{wc.execute('SELECT filename FROM entries WHERE id=?', (x,)).fetchone()[0]})")
    with wc, hc:
        for e in pending:
            wc.execute("""INSERT INTO entries (id, title, filename, entry_type, scale, domain, status, confidence,
                          type_group, authoring_status, formality_tier) VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                       (e["id"], e["title"], e["filename"], "reference_law", e["scale"], e["domain"], e["status"],
                        e["confidence"], e["type_group"], None, 2))
            for i, (name, content) in enumerate(e["sections"]):
                wc.execute("INSERT INTO sections (entry_id, section_name, section_order, content) VALUES (?,?,?,?)",
                           (e["id"], name, i, content))
            for (tn, pn, v, o) in e["properties"]:
                wc.execute("INSERT INTO entry_properties (entry_id, table_name, property_name, property_value, "
                           "prop_order) VALUES (?,?,?,?,?)", (e["id"], tn, pn, v, o))
        for i, (s, t, lt, tier, desc) in enumerate(LINKS):
            if not wc.execute("SELECT 1 FROM links WHERE source_id=? AND target_id=? AND link_type=?",
                              (s, t, lt)).fetchone():
                wc.execute("""INSERT INTO links (link_type, source_id, source_label, target_id, target_label,
                              description, link_order, confidence_tier) VALUES (?,?,?,?,?,?,?,?)""",
                           (lt, s, label(s), t, label(t), desc, i, tier))
        for (eid, src, ident, title, rel, role, conf, notes) in ANCHORS:
            if not hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                              (eid, ident, rel)).fetchone():
                stab = "canonical" if role == "progenitor" else "active-literature"
                hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                              source_stability_class, relationship, canonical_role, verified_date,
                              verified_by_session, confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                           (eid, src, ident, None, title, 1, stab, rel, role, D, AUDIT_REF, conf, notes))
        for e in ENTRIES:
            for (tid, prim, why) in e["tags"]:
                if not hc.execute("SELECT 1 FROM entry_source_domains WHERE entry_id=? AND tag_id=? AND "
                                  "review_status='current'", (e["id"], tid)).fetchone():
                    hc.execute("""INSERT INTO entry_source_domains (entry_id, tag_id, primacy, assigned_date,
                                  assigned_by_session, last_reviewed_date, last_reviewed_by_session, confidence,
                                  review_status, rationale) VALUES (?,?,?,?,?,?,?,?,?,?)""",
                               (e["id"], tid, prim, D, AUDIT_REF, D, AUDIT_REF, "high", "current",
                                f"Growth/MVT fold-in ({AUDIT_REF}): {why}"))
    for e in ENTRIES:
        assert wc.execute("SELECT COUNT(*) FROM sections WHERE entry_id=?", (e["id"],)).fetchone()[0] == 7
        assert wc.execute("SELECT COUNT(*) FROM entry_properties WHERE entry_id=?", (e["id"],)).fetchone()[0] == 4
    n_a = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE verified_by_session=?", (AUDIT_REF,)).fetchone()[0]
    n_l = wc.execute("SELECT COUNT(*) FROM links WHERE description LIKE ?", (f"%{AUDIT_REF}%",)).fetchone()[0]
    print(f"\nApplied: BIO26, BIO27 present (7 sections, 4 properties each); {n_l} links; {n_a} anchors. Read-back OK.")


if __name__ == "__main__":
    main()
