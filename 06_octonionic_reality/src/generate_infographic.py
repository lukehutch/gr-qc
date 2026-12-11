#!/usr/bin/env python3
"""Generate the 4:3 SVG infographic for Paper VI: Octonionic Reality."""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common" / "src"))

from infographic_kit import SVGCanvas, THEMES


def build() -> SVGCanvas:
    t = THEMES["violet"]
    c = SVGCanvas(t, "Paper VI Infographic — Octonionic Reality")
    c.background()

    # ── ZONE 1: HEADER ──────────────────────────────────────────────────────
    c.header(
        "GR–QC SERIES · PAPER VI OF VI",
        "Octonionic Reality: Time, Foundations & an Operational Qutrit Test",
        "Why 3+1D time is unitary while 7D 𝕆 is atemporal, why hypercomputing fails, and a 64-setting qutrit test of J_{3}(𝕆)_{+}",
        [
            ("688", "Python Checks"),
            ("147 + 604", "Lean 4 (+shared)"),
            ("0 sorry", "Std. Axioms"),
        ],
    )

    # ── ZONE 2: PUZZLE & BREAKTHROUGH ───────────────────────────────────────
    c.puzzle_and_breakthrough(
        "The Open Puzzle Textbooks Miss",
        "Isolated 3+1D quantum systems evolve reversibly and computably, yet measurements yield irreversible single outcomes, Bell violations up to 2√2, and algorithmically incompressible bits. Worse, every standard foundations test (Bell–CHSH, Sorkin I_{3}, KCBS, Leggett–Garg, Gisin) is algebraically blind to linear exceptional Jordan theory J_{3}(𝕆)_{+}!",
        "Paper VI Breakthrough · Operational Glennie G_{8} Single-Qutrit Witness",
        "Q_{GL}^{op}(A,B,C) = ⟨C, (U_{B}U_{A} − U_{A}U_{B}) U_{C}(A ∘ B)⟩  ≡  0  (ℝ,ℂ,ℍ)   vs.   ≤ 4/27  (J_{3}(𝕆)_{+})",
        "Dimension-independent associative null across every H_{n}(ℝ/ℂ/ℍ) vs. exact 4/27 signal using 64 single-system QND qutrit settings",
        eq_size=15.6,
    )

    lw, rw = 758, 758
    rx = 34 + lw + 16

    # ── CARD 1 (Top-Left): Vector Fano Plane & 3D vs 7D Split ───────────────
    y1 = c.card(34, 280, lw, 346, "1. Embedding ℍ_{0} ⊂ 𝕆: Fano Plane, Cross-Product Rigidity & Atemporal 7D", badge="ALGEBRA & TIME")

    # Custom precision Fano plane diagram on left (cx=184, cy=488, R=102)
    fcx, fcy, R = 186, 488, 98
    c.add(f'<rect x="52" y="{y1+6}" width="268" height="272" rx="8" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1"/>')
    c.text(186, y1 + 25, "Fano Plane of Im 𝕆  (e_{1} … e_{7})", size=11.0, color=t.dark, weight=800, anchor="middle")
    # Equilateral triangle vertices:
    # Top = e4, Bottom-left = e1, Bottom-right = e2
    # Midpoints: bottom (e1,e2) = e3 [associative H0 line!], left (e1,e4) = e5, right (e2,e4) = e6, center = e7
    # Verify canonical Fano triples: (1,2,3), (1,4,5), (2,4,6), (3,4,7), (1,7,6), (2,5,7), (3,6,5)!
    # ALL 7 EXACT CANONICAL TRIPLES MATCH THIS EXACT GEOMETRY!!
    # Check: bottom=(1,2,3), left=(1,4,5), right=(2,4,6), vertical altitude=(3,4,7),
    #        altitude from 1=(1,7,6), altitude from 2=(2,5,7), inscribed circle=(3,5,6)=(3,6,5)!
    p4 = (fcx, fcy - R)  # top
    p1 = (fcx - R * math.sin(math.pi / 3), fcy + R * 0.5)  # bottom-left
    p2 = (fcx + R * math.sin(math.pi / 3), fcy + R * 0.5)  # bottom-right
    p3 = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)        # bottom mid
    p5 = ((p1[0] + p4[0]) / 2, (p1[1] + p4[1]) / 2)        # left mid
    p6 = ((p2[0] + p4[0]) / 2, (p2[1] + p4[1]) / 2)        # right mid
    p7 = (fcx, fcy)                                         # center
    r_in = R * 0.5

    # Inscribed circle (3,6,5)
    c.add(f'<circle cx="{fcx}" cy="{fcy}" r="{r_in:.1f}" fill="none" stroke="{t.primary_mid}" stroke-width="2"/>')
    # Triangle sides: left (1,4,5), right (2,4,6), and highlighted associative bottom (1,2,3)!
    c.add(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p4[0]:.1f}" y2="{p4[1]:.1f}" stroke="#94A3B8" stroke-width="1.8"/>')
    c.add(f'<line x1="{p2[0]:.1f}" y1="{p2[1]:.1f}" x2="{p4[0]:.1f}" y2="{p4[1]:.1f}" stroke="#94A3B8" stroke-width="1.8"/>')
    # Altitudes: (3,4,7), (1,7,6), (2,5,7)
    c.add(f'<line x1="{p3[0]:.1f}" y1="{p3[1]:.1f}" x2="{p4[0]:.1f}" y2="{p4[1]:.1f}" stroke="#CBD5E1" stroke-width="1.5"/>')
    c.add(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p6[0]:.1f}" y2="{p6[1]:.1f}" stroke="#CBD5E1" stroke-width="1.5"/>')
    c.add(f'<line x1="{p2[0]:.1f}" y1="{p2[1]:.1f}" x2="{p5[0]:.1f}" y2="{p5[1]:.1f}" stroke="#CBD5E1" stroke-width="1.5"/>')
    # Highlighted associative H0 base line (1,2,3)
    c.add(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#1D4ED8" stroke-width="4.2"/>')

    # Draw nodes
    nodes = [
        (p1, "e_{1}", "#1D4ED8"),
        (p2, "e_{2}", "#1D4ED8"),
        (p3, "e_{3}", "#1D4ED8"),
        (p4, "e_{4}", t.primary),
        (p5, "e_{5}", t.primary),
        (p6, "e_{6}", t.primary),
        (p7, "e_{7}", t.highlight),
    ]
    for (nx, ny), nlbl, ncol in nodes:
        c.add(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="14" fill="{ncol}" stroke="#FFFFFF" stroke-width="2"/>')
        c.text(nx, ny + 4.2, nlbl, size=11.0, color="#FFFFFF", family="serif", weight=700, anchor="middle")

    # Legend under Fano plane
    c.add('<circle cx="72" cy="576" r="5" fill="#1D4ED8"/>')
    c.text(82, 580, "Associative ℍ_{0} (3+1D time)", size=10.2, color="#1D4ED8", weight=700)
    c.add(f'<circle cx="72" cy="596" r="5" fill="{t.primary}"/>')
    c.text(82, 600, "Transverse ℍ_{0}^{⊥} (atemporal 7D)", size=10.2, color=t.primary, weight=700)

    # Right text panel of Card 1
    c.bullets(
        334, y1 + 10,
        [
            "**Binary cross-product rigidity (d ∈ {3, 7} only):** A nontrivial bilinear cross product self-generates metric & orientation, locks all d axes from log_{2}(d+1) generators (480× 7D collapse) while preserving isotropy, and splits lossless 3D rotations & Maxwell from 7D elliptic G_{2} geometry.",
            "**Associative ℍ_{0} time & CTD equivalence:** Single real time on ℍ_{0} yields Stone unitary evolution & constructive bidirectional equivalence with reversible quantum circuits.",
            "**Five obstructions to intrinsic 7D time flow:** Beyond Euclidean signature (D_{7}^{2} = −Δ_{7}I_{8}), non-associativity collapses End_{𝕆L}(𝕆) = ℝI_{8} and bars Lorentzian (1,7) mass/J—leaving an acyclic **Event DAG** and zero intrinsic 7D thermal baths.",
        ],
        440, size=11.5, line_height=16.0, gap=7,
    )

    # ── CARD 2 (Top-Right): Order-2 Blindness vs Order-3 Cliff Table ────────
    y2 = c.card(rx, 280, rw, 346, "2. The Order-2 → Order-3 Cliff: Why Five Standard Tests Are Blind", badge="KEY DISCOVERY")

    # Clean visual comparison table (5 rows)
    c.add(f'<rect x="{rx+18}" y="{y2+4}" width="118" height="26" rx="4" fill="#E2E8F0"/>')
    c.add(f'<rect x="{rx+140}" y="{y2+4}" width="286" height="26" rx="4" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="0.9"/>')
    c.add(f'<rect x="{rx+432}" y="{y2+4}" width="308" height="26" rx="4" fill="{t.primary}" />')
    c.text(rx + 77, y2 + 21, "AXIS", size=10.2, color=t.dark, weight=800, anchor="middle")
    c.text(rx + 283, y2 + 21, "ORDER-2 (ASSOCIATIVE · BLIND)", size=10.2, color=t.muted, weight=800, anchor="middle")
    c.text(rx + 586, y2 + 21, "ORDER-3 (EXCEPTIONAL / CHAOTIC)", size=10.2, color="#FFFFFF", weight=800, anchor="middle")

    cliff_rows = [
        ("Algebra", "Any 2 elements lie in ℍ (Artin)", "168/512 triples obey [u,v,w] ≠ 0"),
        ("State Space", "Qubit J_{2}(𝕆) ↪ Sym_{16}(ℝ) via Cl(9,0)", "Qutrit J_{3}(𝕆) (H_{n≥4} fails Jordan law)"),
        ("Witnesses", "All 5 blind: CHSH, I_{3}=0, KCBS, LG, Gisin", "Glennie G_{8}: up to 4/27 (pol. −704/15625)"),
        ("Sharp Filters", "Rank-1 Peirce renewal erases associators", "Coherent rank-2 Lüders U_{I−Πk} preserves it"),
        ("Gravity Mirror", "2-body Kepler SO(4): integrable, 0 capture", "3-body chaos, continuum capture c, t_{Ehr}"),
    ]
    ry = y2 + 36
    for idx, (ax_l, o2, o3) in enumerate(cliff_rows):
        bg = "#FAFBFD" if idx % 2 == 0 else "#FFFFFF"
        c.add(f'<rect x="{rx+18}" y="{ry}" width="{rw-36}" height="38" rx="5" fill="{bg}" stroke="#E2E8F0" stroke-width="0.9"/>')
        c.text(rx + 28, ry + 23, ax_l, size=11.0, color=t.dark, weight=800)
        c.text(rx + 146, ry + 23, o2, size=11.0, color=t.muted)
        c.add(f'<rect x="{rx+432}" y="{ry+4}" width="302" height="30" rx="4" fill="{t.primary_soft}"/>')
        c.text(rx + 442, ry + 23, o3, size=11.0, color=t.primary, weight=700)
        ry += 42

    c.text_block(
        rx + 20, y2 + 258,
        "**Triple-Vandermonde necessity:** Q_{GL}^{op} = Δ(α)Δ(β)Δ(γ) I_{frame} proves binary A or B kills G_{8} identically; only 3-outcome observables & rank-2 filters (or 3-point unsharp interpolation) unlock exceptional holonomy.",
        720, size=11.4, line_height=15.6, color=t.ink,
    )

    # ── CARD 3 (Bottom-Left): Quantitative Glennie Signal Curve & Circuit ───
    y3 = c.card(34, 642, lw, 320, "3. Calibrated 64-Setting Qutrit Signal & ℤ_{2} Parity Selection Rule", badge="QUANTITATIVE PLOT")

    # Plot: Q_GL^op vs phi_perp in [-90, +90] deg (x=96..464, y=706..856)
    gx0, gy0, gw, gh = 96, 706, 368, 150
    c.add(f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1"/>')

    def px_ang(deg: float) -> float:
        return gx0 + ((deg + 90.0) / 180.0) * gw

    def py_sig(val: float) -> float:
        return gy0 + gh - ((val + 0.015) / (0.175 + 0.015)) * gh

    for v in (0.0, 0.05, 0.10, 0.15):
        yy = py_sig(v)
        c.add(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>')
        c.text(gx0 - 7, yy + 3.5, f"{v:.2f}", size=9.8, color=t.muted, anchor="end")
    for deg in (-90, -45, 0, 45, 90):
        xx = px_ang(deg)
        c.add(f'<line x1="{xx:.1f}" y1="{gy0}" x2="{xx:.1f}" y2="{gy0+gh}" stroke="#E2E8F0" stroke-width="0.9"/>')
        c.text(xx, gy0 + gh + 14, f"{deg}°", size=9.8, color=t.muted, anchor="middle")

    # Global max 4/27 = 0.14815 dashed teal line
    y_max = py_sig(4.0 / 27.0)
    c.add(f'<line x1="{gx0}" y1="{y_max:.1f}" x2="{gx0+gw}" y2="{y_max:.1f}" stroke="{t.secondary}" stroke-width="1.6" stroke-dasharray="5,3"/>')
    c.text(gx0 + gw / 2, y_max - 5, "Optimized Family Max = 4/27 ≈ 0.1481", size=9.6, color=t.secondary, weight=800, anchor="middle")

    # Associative null line at y = 0
    y_zero = py_sig(0.0)
    c.add(f'<line x1="{gx0}" y1="{y_zero:.1f}" x2="{gx0+gw}" y2="{y_zero:.1f}" stroke="{t.danger}" stroke-width="2.2" stroke-dasharray="6,3"/>')

    # Rational witness sin^2(phi) curve: (1408/15625) sin^2(phi)
    pts = []
    for k in range(121):
        deg = -90.0 + 180.0 * k / 120.0
        val = (1408.0 / 15625.0) * (math.sin(math.radians(deg)) ** 2)
        pts.append((px_ang(deg), py_sig(val)))
    fill_p = [(gx0, y_zero)] + pts + [(gx0 + gw, y_zero)]
    c.add(f'<path d="{c.polyline_path(fill_p)} Z" fill="{t.primary}" opacity="0.11"/>')
    c.add(f'<path d="{c.polyline_path(pts)}" fill="none" stroke="{t.primary}" stroke-width="2.8"/>')

    # Mark symmetric even peaks & zero at phi=0 cleanly with zero curve overlap
    c.add(f'<circle cx="{px_ang(0):.1f}" cy="{y_zero:.1f}" r="4.5" fill="{t.danger}" stroke="#FFFFFF" stroke-width="1.2"/>')
    c.add(f'<rect x="{px_ang(0)-76:.1f}" y="{y_zero-58:.1f}" width="152" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.92" stroke="{t.danger}" stroke-opacity="0.45" stroke-width="0.9"/>')
    c.text(px_ang(0), y_zero - 45, "Associative H_{n}(ℝ/ℂ/ℍ) ≡ 0", size=9.5, color=t.danger, weight=800, anchor="middle")
    c.add(f'<line x1="{px_ang(0):.1f}" y1="{y_zero-39:.1f}" x2="{px_ang(0):.1f}" y2="{y_zero-6:.1f}" stroke="{t.danger}" stroke-width="1.2" marker-end="url(#arrowDanger)"/>')
    c.text(px_ang(54), py_sig(0.114), "1408/15625 · sin^{2}φ_{⊥}", size=9.6, color=t.primary, weight=800, anchor="middle")

    c.text(gx0 + gw / 2, gy0 + gh + 28, "Transverse Mixing Angle  φ_{⊥}  (ℤ_{2}-even under τ̂ ∈ F_{4})", size=10.2, color=t.ink, weight=700, anchor="middle")
    c.text(50, gy0 + gh / 2, "Witness  Q_{GL}^{op}", size=10.5, color=t.ink, weight=700, anchor="middle", rotate=-90)

    # Mini 4-stage QND circuit diagram under plot (y = 896..944)
    c.add(f'<rect x="54" y="896" width="414" height="50" rx="7" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    stages = [
        ("Prep ρ_{±}", "#1D4ED8"),
        ("Filter L_{A}, U_{C}", t.primary),
        ("U_{B}U_{A} − U_{A}U_{B}", t.highlight),
        ("Read C", t.secondary),
    ]
    sx = 64
    for idx, (stxt, scol) in enumerate(stages):
        sw_s = 84 if idx != 2 else 104
        c.add(f'<rect x="{sx}" y="908" width="{sw_s}" height="26" rx="5" fill="#FFFFFF" stroke="{scol}" stroke-width="1.3"/>')
        c.text(sx + sw_s / 2, 925, stxt, size=9.6, color=scol, weight=800, anchor="middle")
        if idx < 3:
            c.add(f'<line x1="{sx+sw_s}" y1="921" x2="{sx+sw_s+11}" y2="921" stroke="{t.muted}" stroke-width="1.4" marker-end="url(#arrowMuted)"/>')
        sx += sw_s + 14

    # Right column of Card 3
    c.bullets(
        482, y3 + 6,
        [
            "**BGW-compatible readout:** Uses only single-system filters & classical registers J_{3}(𝕆)^{⊕d} (no forbidden nonclassical tensoring).",
            "**Lab specs:** 2.69–10.1×10^{6} grouped 5σ shots (V_{64}^{max} = 36466/729), rank-2 dephasing γ ≪ 10^{−2}, 4 internal null controls (ideal associative Lüders disturbance = 0!).",
            "**Exact ℤ_{2} decoupling theorem (Lean 4):** τ̂ ∈ F_{4} (τ(a+be_{4}) = a−be_{4}) closes H_{3}(ℍ_{0}) identically—explaining sin^{2}φ_{⊥} evenness & why O1–O4 alone cannot force an EM lower bound.",
        ],
        292, size=11.4, line_height=15.8, gap=6,
    )

    # ── CARD 4 (Bottom-Right): Portal, No Hypercomputing & 8 Rivals Excluded
    y4 = c.card(rx, 642, rw, 320, "4. Planck Portal, No 3+1D Hypercomputing & Eight Rivals Excluded", badge="FOUNDATIONS & LOGIC")

    pillars = [
        (
            "PLANCK APERTURE, BORN & MARTIN-LÖF RANDOMNESS",
            t.primary, t.primary_soft,
            "Reparameterizes ℏ = (c^{2}/G)Φ_{vac} (one scale) setting Heisenberg uncertainty; conditionally derives Born's rule (elliptic 7D Dirichlet action + isotropy + D1–D4) & single-world Tsirelson 2√2 without signaling or foliation; Haar-typical 7D readouts generate non-computational Martin-Löf randomness.",
        ),
        (
            "FOUR-CHANNEL IMPOSSIBILITY OF 3+1D HYPERCOMPUTATION",
            t.secondary, t.secondary_soft,
            "(1) Closed CTD dynamics + Margolus–Levitin step caps bar Zeno supertasks; (2) unsteered Born randomness hits Sacks measure-0; (3) steered 7D oracle aiming hits Schwarzschild/cavity caps (≤1,611 bits/Hubble age; infinitely many blinded past any growing schedule D(m)); (4) Malament–Hogarth horizons collapse via blueshift.",
        ),
        (
            "EIGHT RIVAL QUANTUM FRAMEWORKS FORMALLY EXCLUDED",
            t.highlight, t.highlight_soft,
            "Under 5 closure principles, excludes Copenhagen/QBism, Many-Worlds (3-body associator + BGW), Bohmian pilot waves, Superdeterminism (Hall floor D_{TV} ≥ (|S|−2)/6), Retrocausality, GRW/CSL collapse, local/ℝ/ℍ-QM, and nonlinear ℂ-QM/PR/𝕊_{16}—preserving Einstein realism with disjoint PBR fibers.",
        ),
    ]
    py4 = y4 + 4
    for ptitle, pcol, psft, pdesc in pillars:
        c.add(f'<rect x="{rx+18}" y="{py4}" width="{rw-36}" height="77" rx="7" fill="{psft}" stroke="{pcol}" stroke-width="1.1"/>')
        c.add(f'<rect x="{rx+18}" y="{py4}" width="5" height="77" rx="2.5" fill="{pcol}"/>')
        c.text(rx + 32, py4 + 17, ptitle, size=10.2, color=pcol, weight=800)
        c.text_block(rx + 32, py4 + 33, pdesc, rw - 62, size=10.6, line_height=14.1, color=t.ink)
        py4 += 83

    # ── ZONE 4: FALSIFIERS & OPEN BOUNDARIES ────────────────────────────────
    c.bottom_falsifiers(
        [
            (
                "Falsifier 1 · Single-Qutrit Lab Test",
                "64-Setting Glennie G_{8} Protocol",
                "Testable on 3-rail photonics, trapped ions, NV spin-1 triplets, or transmons: a control-passing nonzero signal falsifies ALL associative ℝ/ℂ/ℍ QM simultaneously.",
            ),
            (
                "Falsifier 2 · Null Bound & Calibration",
                "Mixing Cap & 3-Outcome D3 Test",
                "Clean EM null bounds accessible mixing sin φ_{⊥} ≤ 2.599√U_{α} (redirecting searches to 3-gen flavor/color); coarse-graining (5/16 vs. 1/2) independently tests D3.",
            ),
            (
                "Falsifier 3 · Nonlinear E_{6} Boosts",
                "Storz Bell Data & Internal Controls",
                "2^{20}-trial Storz Bell counts exclude ideal in-plane E_{6(-26)} boosts for |λ| ≥ 0.00942; 4 internal controls & Δt → 0 separate genuine G_{8} from dephasing.",
            ),
        ],
        "Deriving the numerical value of Φ_{vac}, microscopic preparation isotropy & detector calibration (D1–D4), an external τ̂-odd EM coupling for sin φ_{⊥}, and positive Liouville entropy for 3-body gravity remain explicitly open.",
    )

    c.footer(
        "Luke Hutchison · github.com/lukehutch/gr-qc/tree/main/06_octonionic_reality",
        "Editions: Full (103 pp.) · Medium (18 pp.) · PRL (4 pp.)  |  688 Python Checks · 751 Lean 4 Proofs (0 sorry)",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "octonionic_reality_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
