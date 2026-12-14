"""
Peach 2022 fold-in: relative, local and global dimension of networks. 2026-12-14
(audit_ref gsw-peach-fold-in-2026-12-14). Mode A. Owner-approved 2026-12-14 ("Yes, fold it in").

WHY
---
The RGG +1 gate (docs/prior_art_reviews/RGG_PLUS_ONE_GATES_2026_12_14.md §5) found that Peach, Arnaudon &
Barahona 2022 (Nat. Commun. 13:3088) is unanchored prior art for the wiki's D_eff concept (Ax2): a local,
scale-dependent dimension of network nodes, intrinsic to the graph. It was read in full on 2026-12-14
(docs/prior_art_reviews/PEACH_2022_READING_NOTE_2026_12_14.md).

No conjectures, no Q-entries, no promotions, no calibration rows.

WHAT THIS DOES
--------------
ds_wiki.db:
  - NET1 (reference_law), with the 7-section template, DS Facets and concept tags;
  - links: NET1 ~ Ax2 'analogous to'; 'disambiguates from' (both directions) with the spectral/network dimension
    sense and the gap-position matrix sense;
  - appended text (nothing removed): an Ax2 'Grounding and Risk' banner and a new sense line on the
    effective-dimension disambiguation page.
wiki_history.db:
  - external_anchors: NET1 canonical_authority (progenitor); Ax2 adjacent_concept;
  - entry_source_domains: NET1 → networks_systems.graph_theory (primary), networks_systems.complex_systems
    (secondary).

SAFETY
------
Dry run by default; --apply writes. Idempotent: existing rows and appended text are skipped. Check strings must
occur once. Writes are read back afterwards.
"""
import argparse
import sqlite3
from pathlib import Path

DS_WIKI_DB = Path("data/ds_wiki.db")
WIKI_HISTORY_DB = Path("data/wiki_history.db")
AUDIT_REF = "gsw-peach-fold-in-2026-12-14"
D = "2026-12-14"
NOTE = "docs/prior_art_reviews/PEACH_2022_READING_NOTE_2026_12_14.md"
DOI = "10.1038/s41467-022-30705-w"
CITE = ("Peach, Arnaudon & Barahona 2022 - Relative, local and global dimension in complex networks (Nat. Commun. "
        "13:3088; arXiv:2106.05368)")

TAGS_LIST = ["relative dimension", "local dimension", "global dimension", "network dimension", "graph diffusion",
             "heat kernel", "transient response", "scale-dependent dimension", "intrinsic dimension",
             "spectral dimension", "node centrality", "protein flexibility", "allostery", "epidemic spreading",
             "D_eff (concept)"]

SECTIONS = [
    ("What It Claims",
     "Peach, Arnaudon & Barahona (2022) give every pair of nodes in a network a **relative dimension**, measured "
     "from diffusion. Start a unit of 'dye' at node i and watch the response at node j. The time t̂_ij and height "
     "p̂_ij of its peak are fixed, in ordinary d-dimensional space, by the heat kernel: t̂ = ‖x‖²/(2dσ) and "
     "p̂ = (4eπσt̂)^(−d/2). Inverting that relation reads d off the two measured numbers. In ℝ^d the result is "
     "exactly d everywhere; on a graph it is an intrinsic, real-valued dimension that needs no embedding and no fit. "
     "Nodes whose response never peaks (because of boundaries) get no value.\n\n"
     "Averaging over the nodes reached before a time τ gives each node a **local dimension** D_i(τ), which is "
     "scale-dependent by construction. Averaging over nodes gives a **global dimension** 𝔇(τ), whose maximum over τ "
     "approximates the Euclidean dimension of grid-like graphs, while its large-τ value reflects boundaries and "
     "topology. The authors' stated advance over earlier node dimensions (local fractal and box-counting scaling, "
     "dimension from the decay rate of diffusion) is that a *relative* dimension needs no homogeneity assumption "
     "and no single chosen scale.\n\n"
     "**Validated against external quantities:**\n"
     "- In proteins, low relative dimension marks direct allosteric communication paths. Local dimension correlates "
     "with residue rigidity, log(1/RMSF) (mean Pearson ≈ 0.55 across 12 proteins); global dimension correlates with "
     "mean rigidity (r = 0.73; values 1.36–1.5).\n"
     "- On Watts–Strogatz graphs, local dimension predicts a node's infectiousness below criticality. The scale "
     "link fades as the graph becomes random.\n"
     "- It separates core, semi-peripheral and peripheral countries in a world trade network, and neuron classes in "
     "the *C. elegans* connectome (the AVA/AVB command neurons rank highest). In ocean-drifter networks and a "
     "collaboration network, node rank changes with scale.\n\n"
     "The authors compare the effect of added mass in a mesh to gravitational lensing purely as an intuition aid; "
     "it is not evidence of any physical link (see What The Math Says).\n\n"
     "Status: a published, open-access method with empirical validation in several domains (read in full "
     "2026-12-14; supplement not read)."),
    ("Mathematical Form",
     "Graph diffusion (random-walk-normalised Laplacian L = K⁻¹(K − A), K the degree matrix):\n"
     "  ∂_t p = −L p,   p_j(t | i) = m_i (e^{−tL})_ij\n\n"
     "Euclidean anchor (heat kernel in ℝ^d, source at 0):\n"
     "  t̂(x) = ‖x‖² / (2dσ),   p̂ = (4eπσ t̂)^(−d/2)\n\n"
     "Relative dimension (Eq. 6):\n"
     "  d_ij = −2 ln p̂_ij / ln(4eπσ t̂_ij)\n\n"
     "Local dimension at scale τ (Eq. 7):\n"
     "  D_i(τ) = Σ_{j≠i} d_ij · 1[t̂_ij < τ] / Σ_{j≠i} 1[t̂_ij < τ]\n\n"
     "Global dimension:\n"
     "  𝔇(τ) = (1/n) Σ_i D_i(τ)"),
    ("Constraint Category",
     "Geometric (Ge): a definition and measurement of the dimension of a discrete space (a graph) from the geometry "
     "of diffusion on it, applicable where ideal Euclidean dimension fails (boundaries, inhomogeneity, "
     "discreteness)."),
    ("DS Cross-References",
     "Ax2 (the wiki's D_eff axiom: a scale-dependent effective dimension). This entry is the closest published, "
     "validated realisation of the same intuition, by diffusion rather than by a Fisher rank; the owner's sorting of "
     "2026-12-14 gives the intuition as 'dimension = distinguishable directions at a given scale'. "
     "M6, T1, P5–P7 (the Fisher-rank realisation): their Phase 1 object is the gap-position matrix, which is not a "
     "Fisher matrix and has no external validation. Glossary: the spectral / network dimension sense (dimension from "
     "random-walk return probability), which this entry refines by working relative to a source. RGG gate report "
     "(the d + 1 of the gap-position matrix on random geometric graphs); reading note: " + NOTE + "."),
    ("Mathematical Archetype",
     "Mathematical archetype: diffusion-equation\n\n"
     "The dimension is read from the solution of the diffusion (heat) equation on the graph, by matching the "
     "transient response to the d-dimensional heat kernel.\n\n"
     "Dimensional sensitivity: D-sensitive. The measured quantity *is* a dimension: it returns d on ℝ^d and on "
     "grid-like graphs near the source. Nothing depends on the DS-internal Ω_D posit."),
    ("What The Math Says",
     "Drop a little dye at one point and watch it spread. In a flat sheet (2-D) it thins out at one rate; along a "
     "line (1-D), more slowly; in a block (3-D), faster. So when the dye arrives at another point, and how strong it "
     "is when it peaks, tells you how many directions it had to spread into on the way. Peach and colleagues turn "
     "that around and use it as a definition of dimension that works on any network: the 'dimension' between two "
     "nodes is whatever number makes the observed arrival time and peak height match the flat-space formula. Close "
     "to the source you see the local geometry; further out you start to feel edges and bottlenecks. That makes the "
     "dimension depend on scale, which is the point.\n\n"
     "What it does not say: that dense regions of a network behave like gravity. The authors use lensing as a "
     "picture. Treating the picture as a physical link would be the vocabulary-stacking error recorded for the "
     "wiki's Fisher–gravity chain."),
    ("Concept Tags", "\n".join(f"• {t}" for t in TAGS_LIST)),
]

ENTRY = dict(id="NET1",
             title="NET1: Relative, Local and Global Dimension of Networks from Diffusion (Peach, Arnaudon & Barahona 2022)",
             filename="NET1_relative_local_global_network_dimension.md", entry_type="reference_law",
             scale="cross-scale", domain="networks · mathematics · biology", status="established",
             confidence="Tier 2", type_group="RL", authoring_status=None, formality_tier=2)

PROPERTIES = [("DS Facets", "Constraint Category", "Ge", 0),
              ("entries", "concept_tags", ", ".join(TAGS_LIST), 0),
              ("DS Facets", "mathematical_archetype", "diffusion-equation", 1),
              ("DS Facets", "dimensional_sensitivity", "D-sensitive", 2)]

LINKS = [
    ("NET1", "Ax2", "analogous to", "2",
     "Same intuition (a local, scale-dependent dimension intrinsic to the system), different construction: NET1 "
     "uses diffusion's peak response and is validated against external quantities; Ax2 uses a Fisher rank, whose "
     "Phase 1 realisation (the gap-position matrix) is not a Fisher matrix and is unvalidated. Added by " + AUDIT_REF + "."),
    ("NET1", "gloss_effective_dimension_spectral_network", "disambiguates from", "1",
     "Spectral dimension uses the decay of the return probability at one node and assumes homogeneity; NET1's "
     "relative dimension uses the peak response between pairs of nodes. Different objects. Added by " + AUDIT_REF + "."),
    ("gloss_effective_dimension_spectral_network", "NET1", "disambiguates from", "1",
     "Glossary disambiguates_from link: same name, different mathematical object. Added by " + AUDIT_REF + "."),
    ("NET1", "gloss_fisher_information_gap_position", "disambiguates from", "1",
     "Both are offered as a 'dimension' of a graph neighbourhood; NET1 is a diffusion peak-response measure, the "
     "gap-position matrix is an uncentred finite-difference score matrix. Different objects. Added by " + AUDIT_REF + "."),
    ("gloss_fisher_information_gap_position", "NET1", "disambiguates from", "1",
     "Glossary disambiguates_from link: same name, different mathematical object. Added by " + AUDIT_REF + "."),
]

ANCHORS = [
    ("NET1", DOI, "canonical_authority", "progenitor", "high",
     "Full text read 2026-12-14 (Europe PMC, PMC9163155; main text and captions; supplement not read). Eqs. 2, 6, 7 "
     "and the global dimension define the measures; protein, epidemic, trade, connectome and ocean results checked "
     "in the text. Added by " + AUDIT_REF + "."),
    ("Ax2", DOI, "adjacent_concept", None, "high",
     "A published, validated realisation of Ax2's intuition (local, scale-dependent dimension on networks) by graph "
     "diffusion rather than a Fisher rank. Read in full 2026-12-14. See " + NOTE + ". Added by " + AUDIT_REF + "."),
]

DOMAIN_TAGS = [("NET1", 51, "primary", "node and graph dimension measures (graph theory)"),
               ("NET1", 50, "secondary", "applied to complex networks: proteins, trade, connectomes, ocean flows")]

APPENDS = [
    ("Ax2", "Grounding and Risk", "Re-examined 2026-10-19",
     "\n\n> **NOTE " + D + " (`" + AUDIT_REF + "`).** The concept this axiom states (a local, scale-dependent "
     "dimension intrinsic to the system) has a published, validated realisation on networks: **NET1** (Peach, "
     "Arnaudon & Barahona 2022, Nat. Commun. 13:3088). It reads dimension from the peak of diffusion between pairs of "
     "nodes and is checked against protein rigidity, allostery and epidemic spreading. The Fisher-rank realisation "
     "has no such validation, and its Phase 1 object is not a Fisher matrix ([[g:fisher_information_gap_position]]). "
     "So the novelty of Ax2 lies only in the choice of a Fisher rank, which is the part that has not held up. "
     "*The text above is unchanged; label unchanged.* (Note: `" + NOTE + "`.)"),
    ("gloss_effective_dimension", "Senses", "effective_dimension_spectral_network",
     "\n\n> **Sense added " + D + " (`" + AUDIT_REF + "`).**\n"
     "- **Relative / local / global dimension (Peach, Arnaudon & Barahona 2022)**: dimension read from the peak "
     "time and height of diffusion between pairs of nodes, matched to the d-dimensional heat kernel; real-valued and "
     "scale-dependent.  *(used in: NET1; the closest published form of Ax2's intuition)*"),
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
            if e != "NET1" and not wc.execute("SELECT 1 FROM entries WHERE id=?", (e,)).fetchone():
                raise SystemExit(f"ABORT — link endpoint {e} missing")
    for tid in {t[1] for t in DOMAIN_TAGS}:
        if not hc.execute("SELECT 1 FROM source_domain_taxonomy WHERE id=?", (tid,)).fetchone():
            raise SystemExit(f"ABORT — taxonomy id {tid} missing")

    new_entry = wc.execute("SELECT 1 FROM entries WHERE id='NET1'").fetchone() is None
    print("pending         NET1 entry" if new_entry else "skip (exists)   NET1 entry")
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
                           ("NET1", name, i, content))
            for (tname, pname, val, order) in PROPERTIES:
                wc.execute("INSERT INTO entry_properties (entry_id, table_name, property_name, property_value, "
                           "prop_order) VALUES (?,?,?,?,?)", ("NET1", tname, pname, val, order))
        for sid, new, _ in appends:
            wc.execute("UPDATE sections SET content=? WHERE id=?", (new, sid))
        for i, (s, t, lt, tier, desc) in enumerate(LINKS):
            if not wc.execute("SELECT 1 FROM links WHERE source_id=? AND target_id=? AND link_type=?",
                              (s, t, lt)).fetchone():
                label = lambda x: ("[NET1](entries/" + ENTRY["filename"] + ")" if x == "NET1"
                                   else f"[{x}](entries/{wc.execute('SELECT filename FROM entries WHERE id=?', (x,)).fetchone()[0]})")
                wc.execute("""INSERT INTO links (link_type, source_id, source_label, target_id, target_label,
                              description, link_order, confidence_tier) VALUES (?,?,?,?,?,?,?,?)""",
                           (lt, s, label(s), t, label(t), desc, i, tier))
        for (eid, ident, rel, role, conf, notes) in ANCHORS:
            if not hc.execute("SELECT 1 FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                              (eid, ident, rel)).fetchone():
                hc.execute("""INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier,
                              source_stability_class, relationship, canonical_role, verified_date,
                              verified_by_session, confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                           (eid, "doi", ident, None, CITE, 1, "active-literature", rel, role, D, AUDIT_REF, conf, notes))
        for (eid, tid, primacy, why) in DOMAIN_TAGS:
            if not hc.execute("SELECT 1 FROM entry_source_domains WHERE entry_id=? AND tag_id=? AND "
                              "review_status='current'", (eid, tid)).fetchone():
                hc.execute("""INSERT INTO entry_source_domains (entry_id, tag_id, primacy, assigned_date,
                              assigned_by_session, last_reviewed_date, last_reviewed_by_session, confidence,
                              review_status, rationale) VALUES (?,?,?,?,?,?,?,?,?,?)""",
                           (eid, tid, primacy, D, AUDIT_REF, D, AUDIT_REF, "high", "current",
                            f"Peach fold-in ({AUDIT_REF}): {why}"))

    assert wc.execute("SELECT COUNT(*) FROM sections WHERE entry_id='NET1'").fetchone()[0] == 7
    assert wc.execute("SELECT COUNT(*) FROM entry_properties WHERE entry_id='NET1'").fetchone()[0] == 4
    for sid, new, label in appends:
        assert wc.execute("SELECT content FROM sections WHERE id=?", (sid,)).fetchone()[0] == new, label
    n_l = wc.execute("SELECT COUNT(*) FROM links WHERE source_id='NET1' OR target_id='NET1'").fetchone()[0]
    n_a = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE verified_by_session=?", (AUDIT_REF,)).fetchone()[0]
    print(f"\nApplied: NET1 present (7 sections, 4 properties), {len(appends)} appends, {n_l} NET1 links, "
          f"{n_a} anchors. Read-back OK.")


if __name__ == "__main__":
    main()
