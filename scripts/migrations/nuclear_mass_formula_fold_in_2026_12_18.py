"""
Nuclear mass formula fold-in, 2026-12-18 (audit_ref gsw-nuclear-mass-formula-2026-12-18). Mode A. Owner-approved
2026-12-18 ("Add the entry").

WHY
---
Asked whether surface-to-volume constraints act on particle masses, the answer was: not on the leptons (point
particles, masses from Higgs couplings), but yes on atomic nuclei, where the binding energy has a volume term ∝ A
and a surface term ∝ A^(2/3) for the same geometric reason as biology's surface law. The wiki had no nuclear-physics
entry at all. This adds the textbook reference entry. No conjectures, no promotions, no calibration rows.

WHAT THIS DOES
--------------
ds_wiki.db:  NUC1 (reference_law), 7-section template, DS Facets and concept tags; links NUC1 -analogous to-> BIO26
             (stated mapping) and NUC1 -constrains-> B1.
wiki_history.db: 4 DOI anchors (Crossref-checked 2026-12-18, not read) with anchor_read_depth rows ('metadata');
             entry_source_domains: physics.modern (primary).

SAFETY
------
Dry run by default; --apply writes. Idempotent (existing rows skipped). Writes are read back afterwards.
"""
import argparse
import sqlite3
from pathlib import Path

DS = Path("data/ds_wiki.db"); HIST = Path("data/wiki_history.db")
AUDIT_REF = "gsw-nuclear-mass-formula-2026-12-18"; D = "2026-12-18"; EID = "NUC1"

TAGS = ["semi-empirical mass formula", "liquid-drop model", "nuclear binding energy", "volume term", "surface term",
        "surface tension", "Coulomb energy", "symmetry energy", "pairing", "binding energy per nucleon",
        "iron peak", "fission", "fusion", "valley of stability", "surface-to-volume", "A^(2/3)", "magic numbers"]

SECTIONS = [
    ("What It Claims",
     "The mass of an atomic nucleus is less than the sum of its protons' and neutrons' masses; the difference is the "
     "**binding energy** B. The semi-empirical (Bethe–Weizsäcker) mass formula writes B for a nucleus of A nucleons, "
     "Z of them protons, as a sum of five terms, each from a simple physical picture: the nucleus as a drop of an "
     "incompressible nuclear liquid, of radius R ≈ r₀ A^(1/3) with r₀ ≈ 1.2 fm.\n\n"
     "1. **Volume (∝ A).** The nuclear force is short-ranged and saturates: each nucleon binds only to its near "
     "neighbours, so binding grows with the number of nucleons, like the cohesive energy of a liquid.\n"
     "2. **Surface (∝ A^(2/3)).** Nucleons at the surface have fewer neighbours, so they are less bound. The surface "
     "area grows as R² ∝ A^(2/3): the same surface-to-volume geometry as biology's surface law (BIO26). This term is "
     "the nucleus's surface tension.\n"
     "3. **Coulomb (∝ Z(Z − 1)/A^(1/3)).** The protons repel each other; the energy of a charged sphere falls with "
     "its radius.\n"
     "4. **Asymmetry (∝ (A − 2Z)²/A).** The Pauli principle makes unequal numbers of protons and neutrons cost "
     "energy.\n"
     "5. **Pairing (±δ).** Even–even nuclei are slightly more bound, odd–odd slightly less.\n\n"
     "**What it explains (Established).**\n"
     "- **The binding curve.** Surface cost dominates for light nuclei and Coulomb cost for heavy ones, so binding "
     "per nucleon peaks in between, near iron and nickel, at about 8.8 MeV. That is why fusion releases energy below "
     "the peak and fission above it.\n"
     "- **The valley of stability:** the Z that maximises B for each A, which drifts from Z ≈ A/2 towards "
     "neutron-rich nuclei as the Coulomb term grows.\n"
     "- **The liquid-drop picture of fission:** a deformed drop gains Coulomb energy but pays surface energy; heavy "
     "nuclei become unstable when the ratio of the two crosses a threshold (Bohr & Wheeler 1939).\n\n"
     "**Limits.** It is a fit: the five coefficients are adjusted to measured masses, and published fits differ by a "
     "few per cent. Typical values are about 15.5–15.8 MeV (volume), 16.8–18.3 MeV (surface), 0.69–0.72 MeV "
     "(Coulomb) and about 23 MeV (asymmetry) (quoted from memory as typical textbook fits, not checked this session). "
     "It reproduces most masses to within a few MeV but misses shell effects: nuclei with 'magic' numbers of protons "
     "or neutrons (2, 8, 20, 28, 50, 82, 126) are more bound than it predicts. Modern mass models add shell and "
     "deformation corrections (Myers & Swiatecki 1966) and are compared with the Atomic Mass Evaluation (AME2020).\n\n"
     "**In-house check (2026-12-18, typical coefficients):** binding per nucleon peaks at A ≈ 57–61 at 8.8 MeV, "
     "gives 8.81–8.82 MeV for ⁵⁶Fe and 7.5–7.6 MeV for ²³⁸U, and the surface term costs about 30% of the volume "
     "binding at A = 56.\n\n"
     "Status: Established, textbook nuclear physics. Citations Crossref-checked 2026-12-18; the originals were not "
     "read."),
    ("Mathematical Form",
     "B(A, Z) = a_V·A − a_S·A^(2/3) − a_C·Z(Z − 1)/A^(1/3) − a_A·(A − 2Z)²/A + δ(A, Z)\n\n"
     "Nuclear mass:  M(A, Z) = Z·m_p + (A − Z)·m_n − B(A, Z)/c²\n"
     "Radius:        R ≈ r₀·A^(1/3),  r₀ ≈ 1.2 fm   ⇒   surface ∝ R² ∝ A^(2/3),  volume ∝ R³ ∝ A\n\n"
     "Pairing:  δ = +a_P/A^(1/2) (even–even), 0 (odd A), −a_P/A^(1/2) (odd–odd)   [one common form]\n\n"
     "Valley of stability (∂B/∂Z = 0, Coulomb Z(Z−1) ≈ Z²):\n"
     "  Z_stable ≈ A / (2 + (a_C/2a_A)·A^(2/3))\n\n"
     "Liquid-drop fission parameter (Bohr & Wheeler 1939):  x = E_Coulomb / (2·E_surface) ∝ Z²/A"),
    ("Constraint Category",
     "Geometric (Ge): binding set by the volume and surface of a compact three-dimensional drop, with electrostatic "
     "and quantum-statistical corrections."),
    ("DS Cross-References",
     "- **BIO26** (von Bertalanffy growth balance): the same two-term form, a volume term against a surface term "
     "∝ size^(2/3), both from the geometry of a compact 3D body. In biology the surface term is the *gain* "
     "(uptake) and the volume term the *cost* (upkeep); in nuclei the volume term is the gain (binding) and the "
     "surface term the cost. The shared exponent 2/3 = (d − 1)/d comes from d = 3.\n"
     "- **B1** (radioactive decay by tunnelling): the mass formula sets the energy release Q of alpha decay, which "
     "is positive only for heavy nuclei and enters the Gamow tunnelling exponent.\n"
     "- **Not** related to the Koide relation's 2/3 for the charged-lepton masses: leptons are point particles and "
     "their 2/3 comes from three generations, not three dimensions (`docs/prior_art_reviews/KOIDE_CHANCE_GATES_2026_12_18.md`)."),
    ("Mathematical Archetype",
     "Mathematical archetype: dimensional-scaling\n\n"
     "Binding is a sum of terms scaling as A, A^(2/3) and A^(−1/3)·Z², fixed by how volume, surface and charge "
     "energy scale with the radius R ∝ A^(1/3).\n\n"
     "Dimensional sensitivity: D-sensitive. The surface exponent is (d − 1)/d = 2/3 because space has three "
     "dimensions. Nothing depends on the DS-internal Ω_D posit."),
    ("What The Math Says",
     "Think of a nucleus as a drop of water. Every molecule inside a drop is pulled on from all sides by its "
     "neighbours, and that is what holds the drop together. The molecules at the surface have neighbours on one side "
     "only, so they are less tightly held. That is surface tension.\n\n"
     "Protons and neutrons behave the same way. The more of them, the more binding, but the ones at the surface "
     "contribute less. A small drop has a lot of surface for its size, so small nuclei are loosely bound. As the drop "
     "grows, the surface matters less, and binding per particle improves.\n\n"
     "But protons all carry positive charge and push each other apart, and that push grows faster than the binding. "
     "So the best size is in the middle: iron and nickel. Make lighter nuclei bigger (fusion, as in the Sun) and you "
     "release energy. Split very heavy ones (fission, as in a reactor) and you release energy too.\n\n"
     "The surface-versus-volume part is the same geometry that makes a mouse lose heat faster than an elephant."),
    ("Concept Tags", "\n".join(f"• {t}" for t in TAGS)),
]

ENTRY = dict(id=EID, title="NUC1: Semi-Empirical Nuclear Mass Formula — Volume and Surface Binding (Weizsäcker 1935; Bethe & Bacher 1936)",
             filename="NUC1_semi_empirical_mass_formula.md", entry_type="reference_law", scale="nuclear",
             domain="physics", status="established", confidence="Tier 1", type_group="RL",
             authoring_status=None, formality_tier=2)
PROPERTIES = [("DS Facets", "Constraint Category", "Ge", 0), ("entries", "concept_tags", ", ".join(TAGS), 0),
              ("DS Facets", "mathematical_archetype", "dimensional-scaling", 1),
              ("DS Facets", "dimensional_sensitivity", "D-sensitive", 2)]
LINKS = [
    (EID, "BIO26", "analogous to",
     "Same two-term form with the surface term ∝ size^(2/3): B = a_V·A − a_S·A^(2/3) (nuclei) and dM/dt = η·M^(2/3) − "
     "κ·M (growth). Mapping: A ↔ M; a_S·A^(2/3) ↔ η·M^(2/3) (surface); a_V·A ↔ κ·M (volume). The roles are swapped: "
     "in nuclei the volume term binds and the surface term costs; in growth the surface term gains and the volume "
     "term costs. Both exponents come from a compact body in 3D. Added by " + AUDIT_REF + "."),
    (EID, "B1", "constrains",
     "The mass formula sets the alpha-decay energy Q_α = B(⁴He) + B(A − 4, Z − 2) − B(A, Z), which is positive only "
     "for heavy nuclei; Q_α enters the Gamow tunnelling exponent that sets the decay rate. Added by " + AUDIT_REF + "."),
]
CHECK = "Citation Crossref-checked 2026-12-18; not read. Added by " + AUDIT_REF + "."
ANCHORS = [
    ("10.1007/BF01337700", "canonical_authority", "progenitor",
     "Weizsäcker 1935 - Zur Theorie der Kernmassen (Z. Phys. 96:431-458)",
     "Original semi-empirical mass formula (liquid-drop terms). " + CHECK),
    ("10.1103/RevModPhys.8.82", "canonical_authority", "progenitor",
     "Bethe & Bacher 1936 - Nuclear Physics A. Stationary States of Nuclei (Rev. Mod. Phys. 8:82-229)",
     "The 'Bethe bible': the mass formula in the form later taught. " + CHECK),
    ("10.1016/0029-5582(66)90639-0", "cites", None,
     "Myers & Swiatecki 1966 - Nuclear masses and deformations (Nucl. Phys. 81:1-60)",
     "Liquid-drop model with shell and deformation corrections. " + CHECK),
    ("10.1088/1674-1137/abddaf", "cites", None,
     "Wang, Huang, Kondev, Audi et al. 2021 - The AME 2020 atomic mass evaluation (II). Tables, graphs and references (Chin. Phys. C 45:030003)",
     "The current evaluated nuclear-mass data the formula is fitted to. " + CHECK),
]
DOMAIN_TAGS = [(12, "primary", "nuclear binding energy and masses (modern physics)")]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    wc, hc = sqlite3.connect(DS), sqlite3.connect(HIST)
    allowed = {r[0] for r in wc.execute("SELECT link_type FROM link_type_definitions")}
    for s, t, lt, _ in LINKS:
        assert lt in allowed, lt
        assert t == EID or wc.execute("SELECT 1 FROM entries WHERE id=?", (t,)).fetchone(), t
    assert hc.execute("SELECT 1 FROM source_domain_taxonomy WHERE id=12").fetchone()
    new = wc.execute("SELECT 1 FROM entries WHERE id=?", (EID,)).fetchone() is None
    print(("pending " if new else "skip (exists) ") + EID)
    if not a.apply:
        print(f"pending {len(LINKS)} links, {len(ANCHORS)} anchors (+ read-depth rows), 1 domain tag.\nDry run only."); return
    with wc, hc:
        if new:
            e = ENTRY
            wc.execute("INSERT INTO entries (id, title, filename, entry_type, scale, domain, status, confidence, type_group, "
                       "authoring_status, formality_tier) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                       (e["id"], e["title"], e["filename"], e["entry_type"], e["scale"], e["domain"], e["status"],
                        e["confidence"], e["type_group"], e["authoring_status"], e["formality_tier"]))
            for i, (n, c) in enumerate(SECTIONS):
                wc.execute("INSERT INTO sections (entry_id, section_name, section_order, content) VALUES (?,?,?,?)", (EID, n, i, c))
            for t, p, v, o in PROPERTIES:
                wc.execute("INSERT INTO entry_properties (entry_id, table_name, property_name, property_value, prop_order) "
                           "VALUES (?,?,?,?,?)", (EID, t, p, v, o))
        fn = dict(wc.execute("SELECT id, filename FROM entries"))
        for i, (s, t, lt, desc) in enumerate(LINKS):
            if not wc.execute("SELECT 1 FROM links WHERE source_id=? AND target_id=? AND link_type=?", (s, t, lt)).fetchone():
                wc.execute("INSERT INTO links (link_type, source_id, source_label, target_id, target_label, description, "
                           "link_order, confidence_tier) VALUES (?,?,?,?,?,?,?,NULL)",
                           (lt, s, f"[{s}](entries/{fn[s]})", t, f"[{t}](entries/{fn[t]})", desc, i))
        for ident, rel, role, cite, notes in ANCHORS:
            row = hc.execute("SELECT id FROM external_anchors WHERE entry_id=? AND identifier=? AND relationship=?",
                             (EID, ident, rel)).fetchone()
            if not row:
                cur = hc.execute("INSERT INTO external_anchors (entry_id, source, identifier, revision_id, title, tier, "
                                 "source_stability_class, relationship, canonical_role, verified_date, verified_by_session, "
                                 "confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                                 (EID, "doi", ident, None, cite, 1, "canonical", rel, role, D, AUDIT_REF, "medium", notes))
                aid = cur.lastrowid
            else:
                aid = row[0]
            hc.execute("INSERT OR IGNORE INTO anchor_read_depth (anchor_id, read_depth, reader, method, assessed_date, "
                       "audit_ref, evidence) VALUES (?,?,?,?,?,?,?)",
                       (aid, "metadata", "session", "manual", D, AUDIT_REF, "Crossref record checked; text not read."))
        for tid, primacy, why in DOMAIN_TAGS:
            if not hc.execute("SELECT 1 FROM entry_source_domains WHERE entry_id=? AND tag_id=? AND review_status='current'",
                              (EID, tid)).fetchone():
                hc.execute("INSERT INTO entry_source_domains (entry_id, tag_id, primacy, assigned_date, assigned_by_session, "
                           "last_reviewed_date, last_reviewed_by_session, confidence, review_status, rationale) "
                           "VALUES (?,?,?,?,?,?,?,?,?,?)",
                           (EID, tid, primacy, D, AUDIT_REF, D, AUDIT_REF, "high", "current", f"Nuclear mass formula fold-in ({AUDIT_REF}): {why}"))
    assert wc.execute("SELECT COUNT(*) FROM sections WHERE entry_id=?", (EID,)).fetchone()[0] == 7
    assert wc.execute("SELECT COUNT(*) FROM entry_properties WHERE entry_id=?", (EID,)).fetchone()[0] == 4
    assert wc.execute("SELECT COUNT(*) FROM links WHERE source_id=?", (EID,)).fetchone()[0] == len(LINKS)
    n_a = hc.execute("SELECT COUNT(*) FROM external_anchors WHERE entry_id=?", (EID,)).fetchone()[0]
    n_r = hc.execute("SELECT COUNT(*) FROM anchor_read_depth r JOIN external_anchors e ON e.id=r.anchor_id WHERE e.entry_id=?", (EID,)).fetchone()[0]
    assert n_a == len(ANCHORS) and n_r == len(ANCHORS)
    print(f"Applied: {EID} (7 sections, 4 properties), {len(LINKS)} links, {n_a} anchors with read-depth rows. Read-back OK.")


if __name__ == "__main__":
    main()
