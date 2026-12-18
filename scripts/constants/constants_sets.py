"""
Unit-free constants of nature, grouped into natural sets, with simple pattern checks (2026-12-18).
Values: CODATA 2022 (NIST pages), PDG 2024 summary tables and reviews, NuFIT 6.0 (arXiv:2410.05380, Table 1,
normal ordering with SK atmospheric data), UTfit 2022 (arXiv:2212.03894, lambda and A), Planck 2018 VI
(arXiv:1807.06209 abstract), neutron EDM (Abel et al. 2020, arXiv:2001.11966). Values marked DERIVED are computed
here from those; values marked APPROX use a standard conversion, stated in the note.
Writes data/reports/constants_2026_12/{constants.json, pattern_checks.json, constants_by_set.png}.
"""
import json
import math
from pathlib import Path

import numpy as np

OUT = Path("data/reports/constants_2026_12"); OUT.mkdir(parents=True, exist_ok=True)

# ---- inputs (verified this session) -------------------------------------------------------------------------
ALPHA = 1 / 137.035999177            # CODATA 2022
MP_ME = 1836.152673426                # CODATA 2022
M_PLANCK = 1.220890e19                # GeV, CODATA 2022
ME, MMU, MTAU = 0.51099895e-3, 105.6583755e-3, 1776.93e-3            # GeV, PDG 2024
MU, MD, MS = 2.16e-3, 4.70e-3, 93.5e-3                                # GeV, MS-bar at 2 GeV, PDG 2024
MC, MB, MT = 1.2730, 4.183, 172.57                                    # GeV (MS-bar m_c(m_c), m_b(m_b); top direct)
MW, MZ, MH = 80.3692, 91.1880, 125.20                                 # GeV, PDG 2024
ALPHA_S = 0.1180                      # alpha_s(MZ), PDG 2023 average
SIN2W = 0.23129                       # MS-bar at MZ, PDG 2024
GF = 1.1663788e-5                     # GeV^-2, PDG 2024
LAM_W, A_W = 0.22519, 0.828           # Wolfenstein, UTfit 2022
S12, S23, S13 = 0.308, 0.470, 0.02215 # NuFIT 6.0, NO with SK atm
DM21, DM31 = 7.49e-5, 2.513e-3        # eV^2, NuFIT 6.0, NO with SK atm
OB_H2, OC_H2, OM, H0, NS, NEFF = 0.0224, 0.120, 0.315, 67.4, 0.965, 2.99   # Planck 2018
DN_SIGMA = 1.1e-26                    # e cm, neutron EDM 1-sigma (0.0 +- 1.1 stat)

# ---- derived quantities -------------------------------------------------------------------------------------
V = (math.sqrt(2) * GF) ** -0.5      # Higgs vacuum value, GeV (~246.22)
MP = MP_ME * ME                       # proton mass, GeV
yuk = lambda m: math.sqrt(2) * m / V
HBAR_GEV_S = 6.582119569e-25          # exact by SI 2019 definitions (h, e exact)
H0_GEV = H0 * 1e3 / 3.0856775814913673e22 * HBAR_GEV_S
RHO_CRIT = 3 * H0_GEV**2 * M_PLANCK**2 / (8 * math.pi)
RHO_L = (1 - OM) * RHO_CRIT

C = []   # (set, name, value, kind, note)
def add(s, n, v, kind="measured", note=""):
    C.append({"set": s, "name": n, "value": v, "log10": math.log10(v), "kind": kind, "note": note})

S = "Force strengths"
add(S, "α (electromagnetism)", ALPHA)
add(S, "α_s at the Z mass (strong force)", ALPHA_S)
add(S, "sin²θ_W (weak mixing)", SIN2W)
add(S, "α_G = (m_p/m_Planck)² (gravity, for a proton)", (MP / M_PLANCK) ** 2, "derived")
S = "Matter masses, in units of the Higgs scale (Yukawa couplings)"
for n, m in (("electron", ME), ("muon", MMU), ("tau", MTAU), ("up", MU), ("down", MD), ("strange", MS),
             ("charm", MC), ("bottom", MB), ("top", MT)):
    add(S, f"y_{n}", yuk(m), "derived", "√2 m / v; quark masses scheme-dependent")
S = "Neutrinos (lower bounds; masses not yet measured)"
add(S, "m₂ ≥ √Δm²₂₁, in units of v", math.sqrt(DM21) * 1e-9 / V, "derived", "assumes lightest mass 0")
add(S, "m₃ ≥ √Δm²₃₁, in units of v", math.sqrt(DM31) * 1e-9 / V, "derived", "assumes lightest mass 0")
S = "Mixing angles (sines)"
add(S, "quark: sin θ₁₂ = λ (Cabibbo)", LAM_W)
add(S, "quark: sin θ₂₃ ≈ Aλ²", A_W * LAM_W**2, "derived")
add(S, "lepton: sin θ₁₂", math.sqrt(S12))
add(S, "lepton: sin θ₂₃", math.sqrt(S23))
add(S, "lepton: sin θ₁₃", math.sqrt(S13))
S = "Higgs and weak bosons"
add(S, "m_H / v", MH / V, "derived")
add(S, "Higgs self-coupling λ = m_H²/2v²", MH**2 / (2 * V**2), "derived", "tree level")
add(S, "m_W / m_Z", MW / MZ)
S = "Mass ratios and the gravity gap"
add(S, "m_e / m_p", 1 / MP_ME)
add(S, "m_p / m_Planck", MP / M_PLANCK, "derived")
add(S, "v / m_Planck (the hierarchy)", V / M_PLANCK, "derived")
S = "Unexplained near-zeros"
add(S, "strong-CP angle θ̄ (upper scale)", DN_SIGMA / 1e-16, "approx",
    "d_n ≈ 1e-16 θ̄ e·cm (order-of-magnitude conversion); value is the 1-σ scale, not a measurement")
add(S, "dark-energy density / m_Planck⁴", RHO_L / M_PLANCK**4, "derived", "Λ in Planck units")
S = "Cosmology"
add(S, "baryon-to-photon ratio η", 273.9e-10 * OB_H2, "approx", "η ≈ 273.9e-10 Ω_b h² (standard conversion)")
add(S, "dark matter / ordinary matter", OC_H2 / OB_H2, "derived")
add(S, "dark energy / matter today", (1 - OM) / OM, "derived", "changes with time")
add(S, "spectral tilt n_s", NS)

# ---- pattern checks ------------------------------------------------------------------------------------------
def koide(a, b, c):
    return (a + b + c) / (math.sqrt(a) + math.sqrt(b) + math.sqrt(c)) ** 2
k_lep = koide(ME, MMU, MTAU)
d = 1e-6
dk = (koide(ME, MMU, MTAU + 0.09e-3) - k_lep)        # tau mass 1-sigma
checks = {
    "koide_charged_leptons": {"Q": k_lep, "Q_minus_2/3": k_lep - 2 / 3, "sigma_from_tau_mass": abs(dk)},
    "koide_up_quarks": koide(MU, MC, MT), "koide_down_quarks": koide(MD, MS, MB),
    "generation_ratios": {f: [b / a, c / b] for f, (a, b, c) in
                          {"charged leptons": (ME, MMU, MTAU), "up quarks": (MU, MC, MT), "down quarks": (MD, MS, MB)}.items()},
    "gatto_sartori_tonin": {"sqrt(m_d/m_s)": math.sqrt(MD / MS), "lambda": LAM_W},
    "top_yukawa": yuk(MT), "v_GeV": V,
}
# Numerology null: how often do two unit-free numbers from the set have a log-ratio within 1% of a simple fraction
# p/q (|p|, q <= 4)?  Compare with sets of the same size drawn log-uniformly over the same range.
vals = np.array([c["log10"] for c in C])
fr = sorted({p / q for p in range(-4, 5) for q in range(1, 5) if p != 0})
def hits(lv):
    n = 0; tot = 0
    for i in range(len(lv)):
        for j in range(len(lv)):
            if i == j or abs(lv[j]) < 0.05: continue
            r = lv[i] / lv[j]; tot += 1
            n += any(abs(r - f) <= 0.01 * abs(f) for f in fr)
    return n / tot
rng = np.random.default_rng(20261218)
real = hits(vals)
null = [hits(rng.uniform(vals.min(), vals.max(), len(vals))) for _ in range(500)]
checks["numerology_null"] = {"rule": "pairs whose log10 ratio is within 1% of p/q, |p|,q<=4",
                             "real_fraction": real, "null_mean": float(np.mean(null)),
                             "null_95pct": [float(np.percentile(null, 2.5)), float(np.percentile(null, 97.5))],
                             "n_constants": len(vals)}
json.dump(C, open(OUT / "constants.json", "w"), indent=1, ensure_ascii=False)
json.dump(checks, open(OUT / "pattern_checks.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(checks, indent=1, ensure_ascii=False))
for c in C:
    print(f"{c['set'][:28]:28s} {c['name'][:48]:48s} {c['value']:.4g}  log10 {c['log10']:7.2f}  {c['kind']}")

# ---- chart: two panels of the same scale (full range, then a zoom on -15..+1) ------------------------------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
SHORT = {"α (electromagnetism)": "α", "α_s at the Z mass (strong force)": "α_s", "sin²θ_W (weak mixing)": "sin²θ_W",
         "α_G = (m_p/m_Planck)² (gravity, for a proton)": "gravity", "y_electron": "e", "y_muon": "μ", "y_tau": "τ",
         "y_up": "u", "y_down": "d", "y_strange": "s", "y_charm": "c", "y_bottom": "b", "y_top": "t",
         "m₂ ≥ √Δm²₂₁, in units of v": "ν₂", "m₃ ≥ √Δm²₃₁, in units of v": "ν₃",
         "quark: sin θ₁₂ = λ (Cabibbo)": "q12", "quark: sin θ₂₃ ≈ Aλ²": "q23", "lepton: sin θ₁₂": "ℓ12",
         "lepton: sin θ₂₃": "ℓ23", "lepton: sin θ₁₃": "ℓ13", "m_H / v": "m_H/v", "Higgs self-coupling λ = m_H²/2v²": "λ_H",
         "m_W / m_Z": "W/Z", "m_e / m_p": "e/p", "m_p / m_Planck": "p/Planck", "v / m_Planck (the hierarchy)": "v/Planck",
         "strong-CP angle θ̄ (upper scale)": "θ̄ (limit)", "dark-energy density / m_Planck⁴": "Λ",
         "baryon-to-photon ratio η": "η", "dark matter / ordinary matter": "DM/b", "dark energy / matter today": "DE/M",
         "spectral tilt n_s": "n_s"}
sets = list(dict.fromkeys(c["set"] for c in C))
INK, MUTED, DOT, GRID = "#1f2328", "#59636e", "#257de0", "#e6e8eb"
fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 7.6), dpi=160, sharey=True, gridspec_kw={"width_ratios": [1, 2.2]})
for ax, lo, hi, lab in ((a1, -126, 3, False), (a2, -14.5, 1.5, True)):
    ax.axvspan(-1, 1, color="#f2a600", alpha=0.10, zorder=1)
    for yi, s_ in enumerate(sets):
        pts = sorted([c for c in C if c["set"] == s_], key=lambda c: c["log10"])
        xs = [c["log10"] for c in pts]
        ax.hlines(yi, max(min(xs), lo), min(max(xs), hi), color=DOT, alpha=0.25, linewidth=2, zorder=2)
        vis = [c for c in pts if lo <= c["log10"] <= hi]
        ax.scatter([c["log10"] for c in vis], [yi] * len(vis), s=46, color=DOT, edgecolor="white", linewidth=2, zorder=3)
        if lab:
            for k, c in enumerate(vis):
                ax.annotate(SHORT.get(c["name"], c["name"]), (c["log10"], yi), xytext=(0, 9 if k % 2 == 0 else -15),
                            textcoords="offset points", ha="center", fontsize=8, color=MUTED)
            off = [c for c in pts if c["log10"] < lo]
            if off:
                ax.annotate("← " + ", ".join(SHORT.get(c["name"], c["name"]) for c in off), (lo, yi), xytext=(4, -15),
                            textcoords="offset points", fontsize=8, color=MUTED)
        elif s_ in ("Force strengths", "Unexplained near-zeros"):
            for c in pts:
                if c["log10"] < -30:
                    ax.annotate(SHORT[c["name"]], (c["log10"], yi), xytext=(0, 9), textcoords="offset points",
                                ha="center", fontsize=8, color=MUTED)
    ax.set_xlim(lo, hi); ax.grid(axis="x", color=GRID, linewidth=1); ax.set_axisbelow(True)
    for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(colors=MUTED, length=0)
a1.set_title("All of them (10⁻¹²³ to 10¹)", fontsize=10.5, color=INK, loc="left")
a2.set_title("Zoom: 10⁻¹⁴ to 10¹  (shaded band: 'natural' size, 0.1 to 10)", fontsize=10.5, color=INK, loc="left")
a1.set_yticks(range(len(sets))); a1.set_yticklabels(sets, fontsize=9.5, color=INK); a1.invert_yaxis()
fig.supxlabel("size of the number, as a power of ten (log₁₀)", fontsize=10, color=INK, y=0.045)
fig.suptitle("The unit-free constants of nature, grouped into natural sets", fontsize=13, color=INK, x=0.01, ha="left")
fig.text(0.01, 0.005, "Values: CODATA 2022, PDG 2024, NuFIT 6.0, UTfit 2022, Planck 2018. θ̄ is an upper-limit scale; "
         "neutrino points are lower bounds; quark masses depend on scheme.", fontsize=7.5, color=MUTED)
fig.tight_layout(rect=(0, 0.06, 1, 0.97))
fig.savefig(OUT / "constants_by_set.png")
print("chart written")
