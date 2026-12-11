#!/usr/bin/env python3
"""Generate the 4:3 visual-proof SVG infographic for Paper V: Quaternionic-Octonionic Particle Theory."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common" / "src"))

from infographic_kit import (
    BODY_TOP,
    COL_L,
    COL_R,
    COL_W,
    EditorialCanvas,
    THEMES,
)


def build() -> EditorialCanvas:
    t = THEMES["bronze"]
    c = EditorialCanvas(t, "Paper V — Quaternionic–Octonionic Particle Theory")

    c.page_header(
        "PARTICLE THEORY  /  05  /  QUATERNIONIC–OCTONIONIC STRUCTURE",
        "Quaternionic–Octonionic Particle Theory",
        "Pairing ℍ spacetime spin with Cl(6) ⊂ 𝕆 internal algebra accounts for 17 Standard Model species, charge quantization, three generations, and QCD gravity.",
    )

    # ═══════════════════════════════════════════════════════════════════════
    # LEFT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_L, y, COL_W, "One 16-state Cl(6) generation & N_{g} = 3", "theorem")
    y = c.prose(
        COL_L,
        y,
        "Fixing one imaginary unit `e`_{7} ∈ Im 𝕆 gives Stab_{G2}(`e`_{7}) ≅ `SU`(3)_{c}, organizing "
        "quarks into color triplets and leptons into singlets across one 16-dimensional generation "
        "inside `Cl`(6). Including the 16th slot—a sterile Majorana neutrino `N`_{i} = `ν`_{R} with "
        "`Y`_{νR} = 0—together with `SU`(2)_{L}^{2}`U`(1)_{Y} anomaly cancellation (`A`_{22Y} = 0) "
        "enforces exact electric charge quantization (`Q`_{n} = −`Q`_{ν} = 0 and `Q`_{p} + `Q`_{e} = 0):",
        COL_W,
    )
    y = c.display_eq(
        COL_L,
        y - 4,
        COL_W,
        "ℍ (3+1D spin)  ⊗_{ℂ}  Cl(6) ⊂ 𝕆    +    `J`_{3}(𝕆)    ⇒    `N`_{g} = 3",
        size=16.6,
        note="H_{n}(𝕆) fails power-associativity for every n ≥ 4 (constructively proved in Lean 4), bracketing N_{g} = 3.",
    )

    # ── PLATE 01: Clean Scholarly 16-State Cl(6) Generation Grid ──────────
    gx, gy = COL_L, y + 6
    col_w = COL_W / 8.0
    row_h = 46.0
    left_row = [
        ("ν_{L}", "0"), ("e_{L}", "−1"),
        ("u_{L}^{r}", "+2/3"), ("u_{L}^{g}", "+2/3"), ("u_{L}^{b}", "+2/3"),
        ("d_{L}^{r}", "−1/3"), ("d_{L}^{g}", "−1/3"), ("d_{L}^{b}", "−1/3"),
    ]
    right_row = [
        ("N_{i} (ν_{R})", "0"), ("e_{R}", "−1"),
        ("u_{R}^{r}", "+2/3"), ("u_{R}^{g}", "+2/3"), ("u_{R}^{b}", "+2/3"),
        ("d_{R}^{r}", "−1/3"), ("d_{R}^{g}", "−1/3"), ("d_{R}^{b}", "−1/3"),
    ]
    c.rule(gx, gy, gx + COL_W, color=t.ink, width=1.1)
    for r_idx, row_cells in enumerate([left_row, right_row]):
        ry = gy + r_idx * row_h
        if r_idx == 1:
            c.rule(gx, ry, gx + COL_W, color=t.rule, width=0.8)
        for c_idx, (sym, qv) in enumerate(row_cells):
            bx = gx + c_idx * col_w
            is_nuR = (r_idx == 1 and c_idx == 0)
            is_lep = (c_idx < 2)
            if is_nuR:
                c.add(f'<rect x="{bx+1:.1f}" y="{ry+2:.1f}" width="{col_w-2:.1f}" height="{row_h-4:.1f}" fill="{t.tint}" stroke="{t.accent}" stroke-width="1.1"/>')
            col_sym = t.accent if is_nuR else (t.contrast if is_lep else t.ink)
            c.text(bx + col_w / 2.0, ry + 20, sym, size=12.6, color=col_sym, weight=700, anchor="middle")
            c.text(bx + col_w / 2.0, ry + 37, f"`Q` = {qv}", size=10.6, color=(t.accent if is_nuR else t.muted), anchor="middle")
        # Thin vertical separator between leptons (2) and quarks (6)
        c.add(f'<line x1="{gx + 2*col_w:.1f}" y1="{gy}" x2="{gx + 2*col_w:.1f}" y2="{gy + 2*row_h}" stroke="{t.rule}" stroke-width="0.9" stroke-dasharray="3,2"/>')
    c.rule(gx, gy + 2 * row_h, gx + COL_W, color=t.ink, width=1.1)

    y = c.plate_caption(
        COL_L,
        gy + 2 * row_h + 10,
        COL_W,
        1,
        "The 16 states of one `Cl`(6) generation (leptons left of dashed divider, color-triplet quarks right). "
        "The highlighted 16th slot `N`_{i} (`ν`_{R}) completes the algebra and fixes `Q`_{n} = 0.",
    )

    y = c.section_head(COL_L, y + 12, COL_W, "Three coupling slots & proved flavor walls", "exact")
    y = c.booktabs_table(
        COL_L,
        y - 4,
        COL_W,
        ["Slot", "Spin", "Algebraic action on `ψ` ∈ ℍ ⊕ ℍ"],
        [
            ["Class I · Gravity", "2", "Left-acting metric (`α`, `W`, `A`_{g}) → universal `M`_{g} = `M`_{i}"],
            ["Class II · Gauge", "1", "Right-acting `U`(1)_{em} × `SU`(2)_{L} × `SU`(3)_{c}; commutes with I"],
            ["Class III · Higgs", "0", "Chiral mass bridge `κ`(`x`) linking `φ`_{R} ↔ `φ`_{L} (`ρ`_{0} = 1; opt. axion)"],
        ],
        [0.24, 0.08, 0.68],
        row_h=24.5,
        font_size=12.2,
        accent_col=1,
    )
    y = c.prose(
        COL_L,
        y,
        "**Proved algebraic obstructions (zero numerology).** Lean-verified `F`_{4} degree-< 6 "
        "and 54D `U`(3)^{6} invariance theorems prove that static `J`_{3}(𝕆) geometry alone cannot "
        "fix individual Yukawa eigenvalues, Koide ratios, or CKM/PMNS angles—keeping flavor "
        "parameters as honest UV inputs. Dynamical `E`_{6(−26)} boosts trigger Gisin signaling "
        "(excluded by Storz Bell data) and Barnum–Graydon–Wilce bars multi-particle `J`_{3}(𝕆) "
        "tensor products, motivating Paper VI's single-qutrit test.",
        COL_W,
        size=14.3,
        lh=21.2,
    )

    # ═══════════════════════════════════════════════════════════════════════
    # RIGHT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_R, y, COL_W, "Proton mass & exact QCD equivalence", "theorem")
    y = c.prose(
        COL_R,
        y,
        "Lattice QCD (`μ` = 2 GeV, MS̄) shows that 91–99% of the proton's 938.27 MeV mass arises "
        "from non-perturbative quark kinetic energy, gluon fields, and the QCD trace anomaly rather "
        "than bare Higgs couplings. Coupling a confined hadron to Class I gravity yields:",
        COL_W,
    )
    y = c.display_eq(
        COL_R,
        y - 4,
        COL_W,
        "Δ`H`_{g} = (`Φ`_{g}/`c`^{2}) ∫⟨`p`|`T`^{00}|`p`⟩ `d`^{3}`x` + `γ`_{PPN}(`Φ`_{g}/`c`^{2})[∫⟨`p`|∑`T`^{ii}|`p`⟩ `d`^{3}`x` ≡ 0] = `m`_{p}`Φ`_{g}",
        size=14.1,
        note="Von Laue mechanical stability cancels the spatial stress integral identically, enforcing M_{g} = M_{i}.",
        pad_bottom=18.0,
    )

    # ── PLATE 02: Minimalist Proton Mass Decomposition Bar ────────────────
    bx0, by0, bw_tot, bh_bar = COL_R, y + 40, COL_W, 34.0
    segs = [
        (0.01, "1%", "Valence Higgs", "#94A3B8"),
        (0.08, "8%", "Condensate", "#5B84A6"),
        (0.32, "32%", "Quark kinetic", "#1D4F7A"),
        (0.36, "36%", "Gluon field", "#7A4B1A"),
        (0.23, "23%", "Trace anomaly", "#A63D24"),
    ]
    cur_x = bx0
    centers = []
    for frac, pct, lbl, col in segs:
        sw = frac * bw_tot
        c.add(f'<rect x="{cur_x:.1f}" y="{by0:.1f}" width="{max(sw, 5):.1f}" height="{bh_bar:.1f}" fill="{col}" stroke="#FFFFFF" stroke-width="1.2"/>')
        if frac >= 0.08:
            c.text(cur_x + sw / 2.0, by0 + 22, pct, size=12.0, color="#FFFFFF", weight=700, anchor="middle")
        centers.append((cur_x + sw / 2.0, pct, lbl, col, frac))
        cur_x += sw

    # Non-overlapping two-tier leader callouts above (ZERO crossings!)
    c0x = centers[0][0]
    c.add(f'<polyline points="{c0x:.1f},{by0} {c0x:.1f},{by0-28} {c0x+16:.1f},{by0-28}" fill="none" stroke="#64748B" stroke-width="0.9"/>')
    c.text(c0x + 20, by0 - 24, "1% bare Higgs", size=11.4, color=t.muted)

    c1x = centers[1][0]
    c.add(f'<polyline points="{c1x:.1f},{by0} {c1x:.1f},{by0-10} {c1x+18:.1f},{by0-10}" fill="none" stroke="#5B84A6" stroke-width="0.9"/>')
    c.text(c1x + 22, by0 - 6, "8% quark condensate", size=11.4, color="#5B84A6")

    c.text(bx0 + bw_tot, by0 - 10, "91–99% non-perturbative QCD energy", size=11.8, color=t.accent, italic=True, anchor="end")

    for cx_s, pct, lbl, col, frac in centers[2:]:
        c.text(cx_s, by0 + bh_bar + 19, f"{lbl} ({pct})", size=11.8, color=col, anchor="middle")

    y = c.plate_caption(
        COL_R,
        by0 + bh_bar + 32,
        COL_W,
        2,
        "Proton mass decomposition (`m`_{p}`c`^{2} = 938.27 MeV, `μ` = 2 GeV MS̄). Non-Abelian "
        "Riccati reduction also yields tree NRQCD (`g`_{c} = 2), hyperfine splittings "
        "(`J`/ψ − `η`_{c} = 112.8 MeV, Δ − `N` = 293.1 MeV), and Cornell tension `σ` ≈ 0.912 GeV/fm.",
    )

    y = c.section_head(COL_R, y + 12, COL_W, "Complete species census & falsifiers", "empirical")
    y = c.booktabs_table(
        COL_R,
        y - 4,
        COL_W,
        ["Class", "Count", "Species & quantitative predictions"],
        [
            ["Accounted (SM)", "17", "12 fermions, 4 gauge (`γ, g, W^{±}, Z^{0}`), 1 Higgs; `g`_{s} = 2, ^{1}H Darwin 21.863 GHz"],
            ["Required BSM", "3", "Sterile Majorana `N`_{1,2,3}: 0νββ IO 14.3–48.7 meV, `B`=(28/79)(`B`−`L`), keV DM"],
            ["Optional BSM", "+1", "Right-`e`_{3} PQ QCD axion `a`: `m`_{a}`f`_{a} ≈ (75.5 MeV)^{2}, 6 μeV–6 meV cold DM"],
            ["Excluded", "5", "4th chiral gen., 1PN particle gravitons (2.4×10^{−43}), `h`_{b}, 3D solitons, dyn. `E`_{6}"],
        ],
        [0.21, 0.09, 0.70],
        row_h=26.5,
        font_size=12.1,
        accent_col=1,
    )

    y = c.summary_strip(
        COL_R,
        y + 2,
        COL_W,
        ["17 SM accounted", "3 (+1) BSM predicted", "5 classes excluded", "`M`_{g} = `M`_{i}"],
        h=36.0,
        size=14.0,
    )

    y = c.prose(
        COL_R,
        y + 2,
        "**Falsifiers & open scope.** LEGEND-1000/nEXO (0νββ < 14 meV), a 4th chiral generation at "
        "FCC-hh, ADMX/MADMAX axion lines, SHiP/XRISM sterile-neutrino searches, and ^{229}Th "
        "(8.356 eV nuclear) vs. ^{87}Sr optical clocks at 10^{−19} test these predictions directly. "
        "Yukawa masses, CKM/PMNS angles, `f`_{a}, `SU`(2)_{L} selection inside the 24D `Cl`(6) "
        "commutant, and non-perturbative confinement remain open UV/QFT inputs.",
        COL_W,
        size=14.1,
        lh=20.8,
    )

    c.page_footer(
        "Quaternionic spacetime and octonionic internal algebra organize all 17 Standard Model species while strictly delineating what static algebra cannot fix.",
        "Luke Hutchison  /  Paper V: Quaternionic–Octonionic Particle Theory  /  github.com/lukehutch/gr-qc",
        "Full 93 pp. · Medium 18 pp. · PRL 4 pp.  |  611 Python checks · 604 Lean 4 proofs (0 sorry)",
        "5 / 6",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "particle_theory_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
