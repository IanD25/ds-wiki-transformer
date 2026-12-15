"""
Spectral dimension fold-in, 2026-12-15 (audit_ref gsw-spectral-dimension-2026-12-15). Mode A. Owner-approved
2026-12-15 ("add the spectral dimension entry to the wiki").

WHY
---
The inside-dimension map (docs/prior_art_reviews/INSIDE_DIMENSION_MAP_2026_12_14.md) found that the owner's
intuition, "measure dimensionality from inside the system while you are subject to that system", is the spectral
dimension: Established. It also found that the wiki has no reference entry for it, although nine entries mention
it (BR05, Q2, NET1, X4, X6, C2, H5, P11, URB1) and a glossary sense defines it. This adds that entry.
Primer: docs/primers/SPECTRAL_DIMENSION_PRIMER_2026_12_14.md.

No conjectures, no Q-entries, no promotions, no calibration rows.

WHAT THIS DOES
--------------
ds_wiki.db:
  - STAT7 (reference_law), with the 7-section template, DS Facets and concept tags;
  - links: STAT7 implements BR05; STAT7 <-> NET1 'disambiguates from' (both directions); STAT7 -> Ax2
    'disambiguates from';
  - appended text (nothing removed): an Ax2 'Grounding and Risk' note, and a pointer on the effective-dimension
    disambiguation page.
wiki_history.db:
  - external_anchors: STAT7 <- Alexander & Orbach 1982 and Rammal & Toulouse 1983 (progenitors), Burioni & Cassi
    2005 (survey), Cassi 1992 (cites). All citations Crossref-checked 2026-12-15; none read in full (medium);
  - entry_source_domains: STAT7 -> physics.modern.statistical_mechanics (primary), networks_systems.graph_theory
    (secondary).

SAFETY
------
Dry run by default; --apply writes. Idempotent: existing rows and appended text are skipped. Check strings must
occur. Writes are read back afterwards.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-spectral-dimension-2026-12-15"
D = "2026-12-15"
EID = "STAT7"
MAP = "docs/prior_art_reviews/INSIDE_DIMENSION_MAP_2026_12_14.md"
PRIMER = "docs/primers/SPECTRAL_DIMENSION_PRIMER_2026_12_14.md"
PEACH_TEST = "docs/experiments/PEACH_DIMENSION_TEST_2026_12_14.md"

TAGS_LIST = ["spectral dimension", "fracton dimension", "random walk", "return probability", "heat kernel",
             "walk dimension", "fractal dimension", "Alexander-Orbach relation", "anomalous diffusion",
             "recurrence", "Mermin-Wagner theorem", "fractons", "vibrational density of states",
             "percolation", "Sierpinski gasket", "dimension measured from inside", "scale-dependent dimension",
             "dimensional flow", "D_eff (concept)"]

SECTIONS = [
    ("What It Claims",
     "The **spectral dimension** d_s is the dimension of a structure as measured from inside it, by something "
     "that spreads through it. Start a random walker at one site and record the probability P(0, t) that it is "
     "back at the start after t steps. At long times this falls as t^(−d_s/2). No map, coordinates or outside "
     "view are needed: the walker only notices how often it comes home.\n\n"
     "On a regular lattice ℤ^d, d_s = d, so in ordinary space it agrees with every other notion of dimension. On "
     "fractals and disordered structures it differs from both the fractal (Hausdorff) dimension d_f, which measures "
     "how much room there is, and the dimension of the space the structure sits in. Dead ends and bottlenecks slow "
     "a walker down, so d_s is usually below d_f.\n\n"
     "**History.** Alexander & Orbach (1982) introduced it as the 'fracton' dimension that sets the density of "
     "vibrational states on a fractal. Rammal & Toulouse (1983) gave the random-walk formulation. Burioni & Cassi "
     "(2005) review the field for graphs.\n\n"
     "**The relation between the three dimensions** (Alexander–Orbach): d_s = 2 d_f / d_w, where the walk "
     "dimension d_w sets how far a walker gets, ⟨r²⟩ ~ t^(2/d_w). In ordinary space d_w = 2 and d_s = d_f; any "
     "slowing (d_w > 2) pushes d_s below d_f.\n\n"
     "**Worked values.**\n"
     "- Sierpiński gasket (2D): d_f = ln 3/ln 2 ≈ 1.585, d_w = ln 5/ln 2 ≈ 2.32, d_s = 2 ln 3/ln 5 ≈ 1.365 (exact). "
     "Checked in-house: mean corner-to-corner crossing times grow exactly ×5 per level (primer §e).\n"
     "- Critical percolation clusters: d_s ≈ 4/3 (the Alexander–Orbach conjecture). It is proved in high dimensions "
     "(Kozma & Nachmias 2009, Invent. Math. 178:635) and thought to fail slightly in 2D and 3D, where d_f = 91/48 "
     "in 2D.\n\n"
     "**What it controls (Established).**\n"
     "- **Recurrence.** A walker is certain to return when Σ_t P(0, t) diverges: roughly d_s ≤ 2.\n"
     "- **Order.** On recurrent graphs a continuous symmetry cannot break spontaneously (Cassi 1992, a "
     "generalisation of the Mermin–Wagner theorem). Whether such order can exist is set by d_s, not by the room "
     "dimension.\n"
     "- **Vibrations and heat.** The vibrational density of states goes as ω^(d_s − 1), so the low-temperature heat "
     "capacity from vibrations goes as T^(d_s) rather than Debye's T^d.\n\n"
     "**Limits.**\n"
     "- d_s is defined by a scaling law, so it exists only in the window between the structure's grain and its "
     "total size. In small systems it is fuzzy and biased.\n"
     "- It is a property of the structure's spectrum (the Laplacian), so quantum systems feel it too. A coherent "
     "quantum walker reads the same spectrum differently from a classical one.\n"
     "- In quantum gravity d_s is the standard probe of spacetime at small scales (BR05). That use is contested; "
     "this entry covers the established statistical-physics concept only.\n\n"
     "Status: Established, textbook statistical physics. Citations Crossref-checked 2026-12-15; the originals were "
     "not read in full."),
    ("Mathematical Form",
     "Return probability and spectral dimension:\n"
     "  P(0, t) ~ t^(−d_s/2),   d_s = −2 lim_{t→∞} d ln P(0, t) / d ln t\n\n"
     "Equivalent spectral form (density of Laplacian or vibrational modes at low frequency):\n"
     "  ρ(ω) ~ ω^(d_s − 1)\n\n"
     "Walk dimension:\n"
     "  ⟨r²(t)⟩ ~ t^(2/d_w)\n\n"
     "Alexander–Orbach relation (scaling argument; holds for a broad class of fractals):\n"
     "  d_s = 2 d_f / d_w\n\n"
     "Recurrence:\n"
     "  Σ_t P(0, t) = ∞  ⇔  recurrent   (d_s < 2 recurrent; d_s > 2 transient; d_s = 2 marginal, e.g. ℤ²)\n\n"
     "Sierpiński gasket (2D): d_f = ln 3/ln 2,  d_w = ln 5/ln 2,  d_s = 2 ln 3/ln 5"),
    ("Constraint Category",
     "Geometric (Ge): a definition and measurement of the dimension of a space from diffusion within it. It applies "
     "where Euclidean dimension fails: fractals, disordered media, graphs."),
    ("DS Cross-References",
     "- **Ax2** (the wiki's D_eff axiom). On 2026-12-15 the owner restated the intuition behind it as dimension "
     "measured from inside, by something subject to the system. That intuition is this entry. Ax2's construction, "
     "a Fisher rank, is a different object: a single observer's Fisher rank for locating a source in isotropic "
     "space is 1, whatever the dimension (" + MAP + ").\n"
     "- **NET1** (Peach, Arnaudon & Barahona 2022) refines the diffusion idea, reading dimension from the peak "
     "response between pairs of nodes rather than from return probability. It is a different object.\n"
     "- **BR05** (dimensional flow in quantum gravity) uses this concept for spacetime. That use is contested.\n"
     "- **P6** (Falsified): a diffusion-dimension test read the kagome lattice like a square grid, so P6's 1.61 was "
     "an artefact of the old construction (" + PEACH_TEST + ").\n"
     "- **STAT4** (Gefen, Mandelbrot & Aharony 1980): critical behaviour on fractals is not fixed by fractal "
     "dimension alone.\n"
     "- Glossary sense [[g:effective_dimension_spectral_network]]. Owner primer: " + PRIMER + "."),
    ("Mathematical Archetype",
     "Mathematical archetype: diffusion-equation\n\n"
     "The dimension is read from the long-time decay of the heat kernel's diagonal (the return probability), or "
     "equivalently from the low-frequency density of Laplacian eigenvalues.\n\n"
     "Dimensional sensitivity: D-sensitive. The measured quantity *is* a dimension: it returns d on ℤ^d. Nothing "
     "depends on the DS-internal Ω_D posit."),
    ("What The Math Says",
     "Imagine you are a wanderer inside a structure, with no map and no way of seeing it from outside. You take "
     "random steps and simply notice how often you end up back where you started.\n\n"
     "On a line there are only two ways to go, so you come back often. On a flat sheet there are more ways to "
     "wander off, so you return less often. In a solid block, less often still. The rate at which homecomings "
     "become rare *is* the dimension.\n\n"
     "Now put the wanderer in a maze full of dead ends: a sponge, a tangled polymer, a fractal. It keeps getting "
     "trapped and turned back, so it returns more often than the amount of room would suggest. That structure has "
     "a lower dimension *for anything moving through it* than its size implies. A city of cul-de-sacs and a grid "
     "city can cover the same area, yet the cul-de-sac city is lower-dimensional to the traffic.\n\n"
     "This matters physically: whether a magnet can hold its direction, how a material stores heat, how fast "
     "something spreads. What it does not say is that information or spectra are more fundamental than space. It "
     "is a way of measuring a structure, not a claim about what the structure is made of."),
    ("Concept Tags", "\n".join(f"• {t}" for t in TAGS_LIST)),
]

ENTRY = dict(id=EID,
             title="STAT7: Spectral Dimension, Dimension Measured from Inside by Diffusion (Alexander & Orbach 1982; Rammal & Toulouse 1983)",
             filename="STAT7_spectral_dimension.md", entry_type="reference_law",
             scale="cross-scale", domain="physics · mathematics · networks", status="established",
             confidence="Tier 1", type_group="RL", authoring_status=None, formality_tier=2)

PROPERTIES = [("DS Facets", "Constraint Category", "Ge", 0),
              ("entries", "concept_tags", ", ".join(TAGS_LIST), 0),
              ("DS Facets", "mathematical_archetype", "diffusion-equation", 1),
              ("DS Facets", "dimensional_sensitivity", "D-sensitive", 2)]

LINKS = [
    (EID, "BR05", "implements", "1",
     "BR05's dimensional flow is measured with the spectral dimension: the return probability of a diffusion on "
     "(Euclideanised) spacetime. STAT7 states the established concept; BR05's application is contested. Added by "
     + AUDIT_REF + "."),
    (EID, "NET1", "disambiguates from", "1",
     "Both read a dimension from diffusion on a graph. STAT7 uses the long-time decay of the return probability at "
     "one site; NET1 uses the peak time and height of the response between pairs of nodes. Different objects. "
     "Added by " + AUDIT_REF + "."),
    ("NET1", EID, "disambiguates from", "1",
     "Reverse of the STAT7 -> NET1 disambiguation: same vocabulary, different mathematical object. Added by "
     + AUDIT_REF + "."),
    (EID, "Ax2", "disambiguates from", "1",
     "Both are offered as a scale-dependent 'effective dimension'. Ax2 is defined as a Fisher rank; STAT7 is a "
     "diffusion exponent. Different objects. The owner's 2026-12-15 statement of the intuition behind Ax2 (dimension "
     "measured from inside, by something subject to the system) matches STAT7, not the Fisher rank. Added by "
     + AUDIT_REF + "."),
]

# (entry, doi, relationship, canonical_role, confidence, citation, notes)
CHECK = "Citation Crossref-checked 2026-12-15; not read in full."
ANCHORS = [
    (EID, "10.1051/jphyslet:019820043017062500", "canonical_authority", "progenitor", "medium",
     "Alexander & Orbach 1982 - Density of states on fractals: « fractons » (J. Physique Lett. 43:L625-L631)",
     "Introduces the fracton (spectral) dimension and the relation d_s = 2 d_f / d_w. " + CHECK + " Added by " + AUDIT_REF + "."),
    (EID, "10.1051/jphyslet:0198300440101300", "canonical_authority", "progenitor", "medium",
     "Rammal & Toulouse 1983 - Random walks on fractal structures and percolation clusters (J. Physique Lett. 44:L13-L22)",
     "Random-walk formulation: return probability ~ t^(-d_s/2). " + CHECK + " Added by " + AUDIT_REF + "."),
    (EID, "10.1088/0305-4470/38/8/R01", "canonical_authority", "comprehensive_survey", "medium",
     "Burioni & Cassi 2005 - Random walks on graphs: ideas, techniques and results (J. Phys. A 38:R45-R78; arXiv:cond-mat/0507142)",
     "Review of random walks and spectral dimension on graphs. Citation Crossref-checked 2026-12-15; abstract read, "
     "full text not read. Added by " + AUDIT_REF + "."),
    (EID, "10.1103/PhysRevLett.68.3631", "cites", None, "medium",
     "Cassi 1992 - Phase transitions and random walks on graphs: a generalization of the Mermin-Wagner theorem to disordered lattices, fractals, and other discrete structures (PRL 68:3631-3634)",
     "No spontaneous breaking of a continuous symmetry on recurrent graphs. " + CHECK + " Added by " + AUDIT_REF + "."),
]

DOMAIN_TAGS = [(EID, 56, "primary", "spectral dimension: random walks and vibrations on fractals (statistical mechanics)"),
               (EID, 51, "secondary", "defined for graphs via the return probability of a random walk")]

APPENDS = [
    ("Ax2", "Grounding and Risk", "gsw-peach-fold-in-2026-12-14",
     "\n\n> **NOTE " + D + " (`" + AUDIT_REF + "`).** On 2026-12-15 the owner restated the intuition behind this "
     "axiom as dimension measured *from inside* the system, by something subject to it (how many independent ways "
     "something inside can actually travel). That is the spectral dimension, **STAT7**: Established, textbook "
     "statistical physics, measured from random-walk return probability. A single observer's Fisher rank does not "
     "measure it: for locating a source in isotropic space it is 1, whatever the dimension (`" + MAP + "`). "
     "*The text above is unchanged; label unchanged.*"),
    ("gloss_effective_dimension", "Senses", "effective_dimension_spectral_network",
     "\n\n> **Reference entry added " + D + " (`" + AUDIT_REF + "`).** The spectral / network dimension sense now has "
     "a reference entry: **STAT7** (Alexander & Orbach 1982; Rammal & Toulouse 1983)."),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    wc = sqlite3.connect(DS_WIKI_DB)
    hc = sqlite3.connect(WIKI_HISTORY_DB)

    allowed = {r[0] for r in wc.execute("SELECT link_type FROM link_type_definitions")}
    for (s, t, lt, _, _) in LINKS:
        if lt not in allowed:
            raise SystemExit(f"ABORT — link type {lt} not allowed")
        for e in (s, t):
            if e != EID and not wc.execute("SELECT 1 FROM entries WHERE id=?", (e,)).fetchone():
                raise SystemExit(f"ABORT — link endpoint {e} missing")
    for tid in {t[1] for t in DOMAIN_TAGS}:
        if not hc.execute("SELECT 1 FROM source_domain_taxonomy WHERE id=?", (tid,)).fetchone():
            raise SystemExit(f"ABORT — taxonomy id {tid} missing")

    new_entry = wc.execute("SELECT 1 FROM entries WHERE id=?", (EID,)).fetchone() is None
    print(f"pending         {EID} entry" if new_entry else f"skip (exists)   {EID} entry")
    appends = []
    for eid, sec, check, text in APPENDS:
        sid, content = wc.execute("SELECT id, content FROM sections WHERE entry_id=? AND section_name=?",
                                  (eid, sec)).fetchone()
        if AUDIT_REF in content:
            print(f"skip (applied)  {eid} / {sec}")
            continue
        if content.count(check) < 1:
            raise SystemExit(f"ABORT — {eid}/{sec}: check string missing")
        appends.append((sid, content + text, f"{eid} / {sec}"))
        print(f"pending         append {eid} / {sec}")

    if not args.apply:
        print(f"pending         {len(LINKS)} links, {len(ANCHORS)} anchors, {len(DOMAIN_TAGS)} domain tags "
              "(inserted if absent)\n\nDry run — nothing written. Re-run with --apply.")
        return

    with wc, hc:
        if new_entry:
            e = ENTRY
            wc.execute("""INSERT INTO entries (id, title, filename, entry_type, scale, domain, status, confidence,
                          type_group, authoring_status, formality_tier) VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                       (e["id"], e["title"], e["filename"], e["entry_type"], e["scale"], e["domain"], e["status"],
                        e["confidence"], e["type_group"], e["authoring_status"], e["formality_tier"]))
            for i, (name, content) in enumerate(SECTIONS):
                wc.execute("INSERT INTO sections (entry_id, section_name, section_order, content) VALUES (?,?,?,?)",
                           (EID, name, i, content))
            for (tname, pname, val, order) in PROPERTIES:
                wc.execute("INSERT INTO entry_properties (entry_id, table_name, property_name, property_value, "
                           "prop_order) VALUES (?,?,?,?,?)", (EID, tname, pname, val, order))
        for sid, new, _ in appends:
            wc.execute("UPDATE sections SET content=? WHERE id=?", (new, sid))

        def label(x):
            fn = wc.execute("SELECT filename FROM entries WHERE id=?", (x,)).fetchone()[0]
            return f"[{x}](entries/{fn})"
        for i, (s, t, lt, tier, desc) in enumerate(LINKS):
            if not wc.execute("SELECT 1 FROM links WHERE source_id=? AND target_id=? AND link_type=?",
                              (s, t, lt)).fetchone():
                wc.execute("""INSERT INTO links (link_type, source_id, source_label, target_id, target_label,
                              description, link_order, confidence_tier) VALUES (?,?,?,?,?,?,?,?)""",
                           (lt, s, label(s), t, label(t), desc, i, tier))
        for (eid, ident, rel, role, conf, cite, notes) in ANCHORS:
            if not hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                              (eid, ident, rel)).fetchone():
                hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                              source_stability_class, relationship, canonical_role, verified_date,
                              verified_by_session, confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                           (eid, "doi", ident, None, cite, 1, "canonical", rel, role, D, AUDIT_REF, conf, notes))
        for (eid, tid, primacy, why) in DOMAIN_TAGS:
            if not hc.execute("SELECT 1 FROM entry_source_domains WHERE entry_id=? AND tag_id=? AND "
                              "review_status='current'", (eid, tid)).fetchone():
                hc.execute("""INSERT INTO entry_source_domains (entry_id, tag_id, primacy, assigned_date,
                              assigned_by_session, last_reviewed_date, last_reviewed_by_session, confidence,
                              review_status, rationale) VALUES (?,?,?,?,?,?,?,?,?,?)""",
                           (eid, tid, primacy, D, AUDIT_REF, D, AUDIT_REF, "high", "current",
                            f"Spectral dimension fold-in ({AUDIT_REF}): {why}"))

    assert wc.execute("SELECT COUNT(*) FROM sections WHERE entry_id=?", (EID,)).fetchone()[0] == 7
    assert wc.execute("SELECT COUNT(*) FROM entry_properties WHERE entry_id=?", (EID,)).fetchone()[0] == 4
    for sid, new, lab in appends:
        assert wc.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0] == new, lab
    n_l = wc.execute("SELECT COUNT(*) FROM links WHERE source_id=? OR target_id=?", (EID, EID)).fetchone()[0]
    n_a = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE verified_by_session=?", (AUDIT_REF,)).fetchone()[0]
    print(f"\nApplied: {EID} present (7 sections, 4 properties), {len(appends)} appends, {n_l} {EID} links, "
          f"{n_a} anchors. Read-back OK.")


if __name__ == "__main__":
    main()
