#!/usr/bin/env python3
"""Generate the 4:3 SVG infographic for Paper V: Quaternionic-Octonionic Particle Theory."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common" / "src"))

from infographic_kit import SVGCanvas, THEMES


def build() -> SVGCanvas:
    t = THEMES["amber"]
    c = SVGCanvas(t, "Paper V Infographic — Quaternionic–Octonionic Particle Theory")
    c.background()

    # ── ZONE 1: HEADER ──────────────────────────────────────────────────────
    c.header(
        "GR–QC SERIES · PAPER V OF VI",
        "Quaternionic–Octonionic Particle Theory",
        "Accounting for all 17 Standard Model species, charge quantization, 3 generations, QCD gravitational mass, and 3 (+1) BSM particles",
        [
            ("611", "Python Checks"),
            ("359 + 245", "Lean 4 (+shared)"),
            ("0 sorry", "Std. Axioms"),
        ],
    )

    # ── ZONE 2: PUZZLE & BREAKTHROUGH ───────────────────────────────────────
    c.puzzle_and_breakthrough(
        "The Open Puzzle Textbooks Miss",
        "Why does nature contain 17 Standard Model species with exact charge quantization (Q_{p} + Q_{e} = 0), a chiral Higgs boson, and exactly 3 fermion generations? Why does a proton—whose mass is 91–99% non-perturbative QCD energy, not Higgs mass—fall identically to an electron? And which minimal new particles complete the algebra?",
        "Paper V Breakthrough · ℍ Spacetime × Atemporal 𝕆 Internal Structure",
        "ℍ (3+1D spin/time)  ⊗_{ℂ}  Cl(6) ⊂ 𝕆 (SU(3)_{c}×EW)   +   J_{3}(𝕆)  ⇒  N_{g} = 3",
        "Unifies all 17 SM species into 3 coupling slots & a 4-spin tower, requiring 3 sterile Majorana neutrinos N_{1,2,3} (+ optional axion a)",
        eq_size=16.8,
    )

    lw, rw = 758, 758
    rx = 34 + lw + 16

    # ── CARD 1 (Top-Left): 16-State Cl(6) Generation Grid & N_g = 3 Bracket ─
    y1 = c.card(34, 280, lw, 346, "1. One 16-State Cl(6) Generation, Charge Quantization & N_{g} = 3", badge="ALGEBRAIC SM")

    # 2x8 Fermion table grid (x=54..774, y=y1+8..y1+144)
    gx, gy = 54, y1 + 8
    col_w = 88.5
    row_h = 54
    left_row = [
        ("ν_{L}", "0", t.secondary_soft, t.secondary),
        ("e_{L}", "−1", t.secondary_soft, t.secondary),
        ("u_{L}^{r}", "+2/3", t.primary_soft, t.primary),
        ("u_{L}^{g}", "+2/3", t.primary_soft, t.primary),
        ("u_{L}^{b}", "+2/3", t.primary_soft, t.primary),
        ("d_{L}^{r}", "−1/3", t.primary_soft, t.primary),
        ("d_{L}^{g}", "−1/3", t.primary_soft, t.primary),
        ("d_{L}^{b}", "−1/3", t.primary_soft, t.primary),
    ]
    right_row = [
        ("N_{i} (ν_{R})", "0 ★", t.highlight_soft, t.highlight),
        ("e_{R}", "−1", t.secondary_soft, t.secondary),
        ("u_{R}^{r}", "+2/3", t.primary_soft, t.primary),
        ("u_{R}^{g}", "+2/3", t.primary_soft, t.primary),
        ("u_{R}^{b}", "+2/3", t.primary_soft, t.primary),
        ("d_{R}^{r}", "−1/3", t.primary_soft, t.primary),
        ("d_{R}^{g}", "−1/3", t.primary_soft, t.primary),
        ("d_{R}^{b}", "−1/3", t.primary_soft, t.primary),
    ]
    for r_idx, (rlabel, cells) in enumerate([("LH", left_row), ("RH", right_row)]):
        ry = gy + r_idx * (row_h + 8)
        for c_idx, (sym, qval, fill, col) in enumerate(cells):
            bx = gx + c_idx * (col_w + 1.5)
            sw = 2.0 if (r_idx == 1 and c_idx == 0) else 1.0
            c.add(f'<rect x="{bx:.1f}" y="{ry}" width="{col_w-2:.1f}" height="{row_h}" rx="6" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>')
            c.text(bx + (col_w - 2) / 2, ry + 23, sym, size=12.2, color=t.ink, family="serif", weight=700, anchor="middle")
            c.text(bx + (col_w - 2) / 2, ry + 42, f"Q = {qval}", size=9.8, color=col, weight=800, anchor="middle")

    c.text(54, y1 + 136, "★ 16th Cl(6) slot: sterile Majorana neutrino N_{i} — Y_{νR} = 0 + anomaly cancellation A_{22Y} = 0 lock Q_{n} = −Q_{ν} = 0 & Q_{p} + Q_{e} = 0!", size=10.8, color=t.highlight, weight=700)

    # Bottom explanation bullets inside Card 1
    c.bullets(
        54, y1 + 162,
        [
            "**SU(3)_{c} from octonions:** Fixing one imaginary direction e_{7} ∈ Im 𝕆 gives Stab_{G2}(e_{7}) ≅ SU(3)_{c}, organizing quarks into 3 colors & leptons into color singlets inside 16D Cl(6).",
            "**Why exactly 3 generations (N_{g} = 3):** The exceptional Jordan algebra J_{3}(𝕆) accommodates 3 generations (diagonal slots), whereas **H_{n}(𝕆) fails power-associativity for every n ≥ 4** (proved constructively in Lean 4), bracketing N_{g} = 3 cleanly.",
            "**Higgs necessity:** Chiral SU(2)_{L} forbids bare fermion mass and uniquely selects a spin-0 Higgs doublet among minimal renormalizable weakly coupled extensions.",
        ],
        718, size=11.6, line_height=16.0, gap=6,
    )

    # ── CARD 2 (Top-Right): Proton Mass Stacked Bar & von Laue M_g = M_i ────
    y2 = c.card(rx, 280, rw, 346, "2. Proton Mass Decomposition & Exact QCD Gravity (M_{g} = M_{i})", badge="QUANTITATIVE CHART")

    c.text(rx + 20, y2 + 12, "Lattice QCD Breakdown of Proton Mass  m_{p}c^{2} = 938.27 MeV  (μ = 2 GeV, MS̄):", size=11.4, color=t.ink, weight=700)

    # Stacked horizontal bar chart (width = 718px, x = rx+20..rx+738, y = y2+26..y2+76)
    bx0, by0, bw_tot, bh_bar = rx + 20, y2 + 26, 718, 48
    segs = [
        (0.01, "1%", "Valence Higgs", "#64748B"),
        (0.08, "8%", "Quark Condensate", "#0284C7"),
        (0.32, "32%", "Quark Kinetic", "#1D4ED8"),
        (0.36, "36%", "Gluon Field Energy", "#B45309"),
        (0.23, "23%", "QCD Trace Anomaly", "#BE123C"),
    ]
    cur_x = bx0
    for frac, pct, lbl, col in segs:
        sw = frac * bw_tot
        c.add(f'<rect x="{cur_x:.1f}" y="{by0}" width="{max(sw, 6):.1f}" height="{bh_bar}" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>')
        if frac >= 0.08:
            c.text(cur_x + sw / 2, by0 + 30, pct, size=12.5, color="#FFFFFF", weight=800, anchor="middle")
        cur_x += sw

    # Crisp evenly spaced legend row right under stacked bar
    lx = rx + 20
    ly_leg = y2 + 95
    leg_xs = [rx + 20, rx + 148, rx + 302, rx + 438, rx + 586]
    for (frac, pct, lbl, col), lxx in zip(segs, leg_xs):
        c.add(f'<rect x="{lxx:.1f}" y="{ly_leg-9.5}" width="10.5" height="10.5" rx="2.5" fill="{col}"/>')
        c.text(lxx + 14, ly_leg, f"{lbl} ({pct})", size=9.8, color=t.ink, weight=700)

    # Highlight box: 91-99% QCD mass + von Laue cancellation
    c.add(f'<rect x="{rx+20}" y="{y2+114}" width="718" height="62" rx="8" fill="{t.primary_soft}" stroke="{t.primary}" stroke-width="1.3"/>')
    c.text(rx + 379, y2 + 137, "ΔH_{g} = (Φ_{g}/c^{2}) ∫⟨p|T^{00}|p⟩ d^{3}x  +  γ_{PPN}(Φ_{g}/c^{2}) · [ ∫⟨p|Σ T^{ii}|p⟩ d^{3}x ≡ 0 ]  =  m_{p} Φ_{g}", size=12.5, color=t.dark, family="serif", weight=700, anchor="middle")
    c.text(rx + 379, y2 + 161, "Von Laue stability cancels the spatial γ_{PPN} stress term identically → exact M_{g} = M_{i} for 91–99% non-perturbative QCD mass!", size=11.0, color=t.primary, weight=700, anchor="middle")

    c.bullets(
        rx + 20, y2 + 198,
        [
            "**Quaternionic QCD & Cornell confinement:** Non-Abelian Riccati reduction yields tree NRQCD (g_{c} = 2), Wong color precession, hyperfine splittings (J/ψ−η_{c} = 112.8 MeV, Δ−N = 293.1 MeV), and Cornell tension (σ ≈ 0.912 GeV/fm).",
            "**Direct 10^{−19} clock test:** Matches MICROSCOPE (10^{−15}) and predicts zero differential redshift between ^{229}Th (8.356 eV nuclear isomer, QCD-dominated) and ^{87}Sr optical clocks.",
        ],
        718, size=11.7, line_height=16.2, gap=6,
    )

    # ── CARD 3 (Bottom-Left): Complete Species Census (17 + 3+1 vs 5 Excluded)
    y3 = c.card(34, 642, lw, 320, "3. Complete Particle Census: 17 Accounted · 3 (+1) New · 5 Excluded", badge="SPECIES SCORECARD")

    cols = [
        (
            "ACCOUNTED: 17 SM SPECIES",
            t.secondary, t.secondary_soft,
            [
                "**12 spin-½ fermions:** 6 quarks & 6 leptons across 3 generations.",
                "**4 spin-1 gauge species:** γ (2 pol.), 8 gluons, W^{±}, Z^{0}.",
                "**1 spin-0 Higgs H:** forced by chiral SU(2)_{L} (ρ_{0} = 1).",
                "**Exact benchmarks:** g_{s} = 2, ^{1}H 2S_{1/2} Darwin 21.863 GHz.",
            ],
        ),
        (
            "PREDICTED: 3 (+1) BSM",
            t.primary, t.primary_soft,
            [
                "**3 Sterile Majorana N_{1,2,3} (required):** locks Q_{n} = 0; Type-I seesaw 0νββ IO band 14.3–48.7 meV; leptogenesis B = (28/79)(B−L); keV warm DM.",
                "**1 QCD Axion a (optional):** right-e_{3} PQ phase; m_{a}f_{a} ≈ (75.5 MeV)^{2}; 6 μeV–6 meV cold DM.",
            ],
        ),
        (
            "EXCLUDED: 5 CLASSES ✗",
            t.danger, t.danger_soft,
            [
                "**4th chiral generation** (H_{n≥4}(𝕆) fails Jordan law).",
                "**Particle-scale 1PN gravitons** (F_{g}/F_{e} = 2.4×10^{−43}).",
                "**Scalar GW breathing bosons** (h_{b} = 0).",
                "**3D nonlinear solitons** & **dynamical E_{6} collapse**.",
            ],
        ),
    ]
    cw_c = 230
    for idx, (ctitle, ccol, csft, citems) in enumerate(cols):
        cx = 52 + idx * (cw_c + 16)
        c.add(f'<rect x="{cx}" y="{y3+6}" width="{cw_c}" height="242" rx="8" fill="{csft}" stroke="{ccol}" stroke-width="1.2"/>')
        c.text(cx + 12, y3 + 26, ctitle, size=10.3, color=ccol, weight=800)
        c.add(f'<line x1="{cx+10}" y1="{y3+34}" x2="{cx+cw_c-10}" y2="{y3+34}" stroke="{ccol}" stroke-opacity="0.3" stroke-width="1"/>')
        c.bullets(cx + 10, y3 + 52, citems, cw_c - 20, size=10.8, line_height=14.8, gap=6, bullet_color=ccol)

    # ── CARD 4 (Bottom-Right): 3 Coupling Slots, 4-Spin Tower & Open Flavor ─
    y4 = c.card(rx, 642, rw, 320, "4. Three Coupling Slots, Four-Spin Tower & Proved Flavor Walls", badge="UNIFICATION & LIMITS")

    # 3 horizontal slot bars
    slots = [
        ("CLASS I · GRAVITY (LEFT)", "Spin 2 metric (α, W, A_{g}) multiplies spinor from left → universal M_{g} = M_{i}", t.secondary),
        ("CLASS II · GAUGE (RIGHT)", "Spin 1 biquaternions U(1)_{em}, SU(2)_{L}, SU(3)_{c} commute identically with Class I", t.primary),
        ("CLASS III · HIGGS (BRIDGE)", "Spin 0 chiral mass bridge κ(x) = m(x)c/ℏ links φ_{R} ↔ φ_{L} (optional PQ axion)", t.highlight),
    ]
    sy = y4 + 6
    for stitle, sdesc, scol in slots:
        c.add(f'<rect x="{rx+18}" y="{sy}" width="{rw-36}" height="40" rx="6" fill="#F8FAFC" stroke="{scol}" stroke-width="1.1"/>')
        c.add(f'<rect x="{rx+18}" y="{sy}" width="5" height="40" rx="2.5" fill="{scol}"/>')
        c.text(rx + 32, sy + 17, stitle, size=10.3, color=scol, weight=800)
        c.text(rx + 32, sy + 33, sdesc, size=10.9, color=t.ink)
        sy += 46

    # Honest Proved Flavor Obstructions box (showing zero numerology!)
    c.add(f'<rect x="{rx+18}" y="{y4+150}" width="{rw-36}" height="98" rx="8" fill="#FFFFFF" stroke="#64748B" stroke-width="1.2" stroke-dasharray="4,3"/>')
    c.text(rx + 32, y4 + 171, "PROVED ALGEBRAIC WALLS (WHY YUKAWA MASSES ARE NOT BLUFFED)", size=10.6, color=t.dark, weight=800)
    c.bullets(
        rx + 32, y4 + 191,
        [
            "**F_{4} degree-<6 & 54D U(3)^{6} obstructions (Lean 4 proved):** Exact invariance proves static J_{3}(𝕆) geometry alone cannot fix individual fermion Yukawa masses, Koide ratios, or CKM/PMNS angles—keeping them honest open UV inputs.",
            "**Bridge to Paper VI:** Proves dynamical E_{6(-26)} boosts trigger Gisin signaling (ruled out by Storz Bell data) & BGW no-tensoring bars multi-particle J_{3}(𝕆)—motivating Paper VI's single-qutrit Glennie test.",
        ],
        rw - 64, size=10.9, line_height=14.8, gap=5, bullet_color=t.subtle,
    )

    # ── ZONE 4: FALSIFIERS & OPEN BOUNDARIES ────────────────────────────────
    c.bottom_falsifiers(
        [
            (
                "Falsifier 1 · Neutrinos & Generations",
                "LEGEND-1000 / nEXO & FCC-hh",
                "0νββ inverted-ordering floor (< 14 meV) excludes light Majorana exchange dominance; any 4th sequential chiral generation at FCC-hh refutes Axiom P1.",
            ),
            (
                "Falsifier 2 · Dark Matter & BSM",
                "ADMX / MADMAX Axion & SHiP / XRISM N_{i}",
                "Tests the optional KSVZ/DFSZ axion mass-coupling line (6 μeV–6 meV) and low-scale sterile Majorana neutrinos via displaced vertices & 1–25 keV X-ray lines.",
            ),
            (
                "Falsifier 3 · QCD Gravity & Foundations",
                "^{229}Th/^{87}Sr Clocks (10^{−19}) & Bell/Sorkin",
                "Any differential redshift between QCD-dominated nuclear clocks & EM optical clocks refutes Class I WEP; Storz Bell & NV Sorkin bound E_{6}/higher-order collapse.",
            ),
        ],
        "Yukawa eigenvalues, CKM/PMNS angles & phases, axion decay constant f_{a}, chiral SU(2)_{L} subgroup selection inside 24D Cl(6) commutant, and non-perturbative QFT loops/confinement remain explicit open UV/QFT inputs.",
    )

    c.footer(
        "Luke Hutchison · github.com/lukehutch/gr-qc/tree/main/05_particle_theory",
        "Editions: Full (93 pp.) · Medium (18 pp.) · PRL (4 pp.)  |  611 Python Checks · 604 Lean 4 Proofs (0 sorry)",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "particle_theory_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
