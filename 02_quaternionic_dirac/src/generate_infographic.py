#!/usr/bin/env python3
"""Generate the 4:3 SVG infographic for Paper II: Quaternionic Dirac Equation."""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common" / "src"))

from infographic_kit import SVGCanvas, THEMES


def build() -> SVGCanvas:
    t = THEMES["cobalt"]
    c = SVGCanvas(t, "Paper II Infographic — Quaternionic Reformulation of the Dirac Equation")
    c.background()

    # ── ZONE 1: HEADER ──────────────────────────────────────────────────────
    c.header(
        "GR–QC SERIES · PAPER II OF VI",
        "Quaternionic Reformulation of the Dirac Equation",
        "One associative ℍ wave equation derives Paper I's 19 forces, proves exact O(ℏ^{2}) quantization, and explains why time needs ℍ",
        [
            ("1,682", "Python Checks"),
            ("44 + 145", "Lean 4 (+shared)"),
            ("0 sorry", "Std. Axioms"),
        ],
    )

    # ── ZONE 2: PUZZLE & BREAKTHROUGH ───────────────────────────────────────
    c.puzzle_and_breakthrough(
        "The Open Puzzle Textbooks Miss",
        "Paper I derived F = −ℏ∇ω|_{p} kinematically, but where does the exact positive-frequency operator ω̂ come from? Standard 4×4 complex Dirac theory relies on formal Foldy–Wouthuysen expansions that diverge in strong fields, obscures why spacetime rotations commute with internal gauge phases, and gives no algebraic reason why continuous time forbids octonions.",
        "Paper II Breakthrough · Exact Riccati-Decoupled Quaternionic Dirac",
        "ℏω̂ = V + mc^{2}α + (α/2m)π^{2} − (qℏ/2m)α σ·B + (ℏ/4m^{2}c^{2})σ·(E×π) + ⋯",
        "Non-perturbative Eriksen–Riccati fixed point (unbounded Lyapunov gap) yields a convergent 1/c^{2} catalog of all 19 forces",
        eq_size=16.6,
    )

    lw, rw = 758, 758
    rx = 34 + lw + 16

    # ── CARD 1 (Top-Left): Left Spacetime vs. Right Gauge Split in H ────────
    y1 = c.card(34, 280, lw, 346, "1. Associativity Splits Left Spacetime from Right Gauge Phases", badge="QUATERNIONIC ALGEBRA")
    c.add(f'<rect x="54" y="{y1+10}" width="218" height="148" rx="9" fill="{t.primary_soft}" stroke="{t.primary}" stroke-width="1.5"/>')
    c.text(163, y1 + 32, "LEFT ACTION  q · ψ", size=11.5, color=t.primary, weight=800, anchor="middle")
    c.text(163, y1 + 50, "Spacetime, Spin & Gravity", size=11.2, color=t.ink, weight=700, anchor="middle")
    c.bullets(
        66, y1 + 74,
        [
            "3D spatial rotations & spin σ_{k}",
            "Lapse α(x), spatial W(x), shift A_{g}",
            "Curved ADM triad e_{j}^{a}(x)",
        ],
        196, size=11.0, line_height=15.0, gap=5, bullet_color=t.primary,
    )

    c.add(f'<rect x="314" y="{y1+38}" width="194" height="92" rx="12" fill="{t.dark}" stroke="{t.primary_mid}" stroke-width="2"/>')
    c.text(411, y1 + 65, "QUATERNIONIC SPINOR", size=10.2, color="#93C5FD", weight=700, anchor="middle", letter_spacing=0.7)
    c.text(411, y1 + 93, "ψ ∈ ℍ ⊕ ℍ", size=21.0, color="#FFFFFF", family="serif", weight=700, anchor="middle")
    c.text(411, y1 + 116, "(q · ψ) · g = q · (ψ · g)", size=10.8, color="#CBD5E1", anchor="middle")

    c.add(f'<rect x="550" y="{y1+10}" width="224" height="148" rx="9" fill="{t.highlight_soft}" stroke="{t.highlight}" stroke-width="1.5"/>')
    c.text(662, y1 + 32, "RIGHT ACTION  ψ · g", size=11.5, color=t.highlight, weight=800, anchor="middle")
    c.text(662, y1 + 50, "Commuting Internal Gauges", size=11.2, color=t.ink, weight=700, anchor="middle")
    c.bullets(
        562, y1 + 74,
        [
            "Complex structure J = −R_{e3}",
            "Electromagnetism U(1)_{em} (A_{μ})",
            "Color SU(3)_{c} Wong force on ℍ^{3}",
        ],
        204, size=11.0, line_height=15.0, gap=5, bullet_color=t.highlight,
    )

    c.add(f'<line x1="272" y1="{y1+84}" x2="310" y2="{y1+84}" stroke="{t.primary}" stroke-width="2.2" marker-end="url(#arrowPrimary)"/>')
    c.add(f'<line x1="550" y1="{y1+84}" x2="512" y2="{y1+84}" stroke="{t.highlight}" stroke-width="2.2" marker-end="url(#arrowHighlight)"/>')

    c.add(f'<rect x="54" y="{y1+174}" width="720" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    c.bullets(
        68, y1 + 196,
        [
            "**4×4 curved operator table:** Multiplying the curved quaternionic Dirac operator D_{H} by its conjugate generates one exact second-order wave equation encoding all 19 non-nuclear forces (gravity, Rindler inertia, Thomas ½, Fokker–de Sitter γ_{PPN} + ½, Darwin, spin–orbit, Zeeman, and Wong color precession).",
            "**Unified unitary evolution:** Curved Dirac and optical-gravity Maxwell (single biquaternion wave equation) both generate strongly continuous unitary groups via Stone's theorem.",
        ],
        692, size=11.8, line_height=16.5, gap=6,
    )

    # ── CARD 2 (Top-Right): Quantitative Dirac-Landau Breakdown Plot ────────
    y2 = c.card(rx, 280, rw, 346, "2. Non-Perturbative Dirac–Landau Breakdown (Bismuth vs. Vacuum)", badge="QUANTITATIVE PLOT")
    gx0, gy0, gw, gh = rx + 66, y2 + 16, 404, 212
    c.add(f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1"/>')

    def mx(xval: float) -> float:
        return gx0 + (xval / 5.0) * gw

    def my(yval: float) -> float:
        return gy0 + gh - ((yval - 0.8) / (6.2 - 0.8)) * gh

    for yv in (1, 2, 3, 4, 5, 6):
        yy = my(yv)
        c.add(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>')
        c.text(gx0 - 8, yy + 4, str(yv), size=10.4, color=t.muted, anchor="end")
    for xv in (0, 1, 2, 3, 4, 5):
        xx = mx(xv)
        c.add(f'<line x1="{xx:.1f}" y1="{gy0}" x2="{xx:.1f}" y2="{gy0+gh}" stroke="#E2E8F0" stroke-width="0.9"/>')
        c.text(xx, gy0 + gh + 16, str(xv), size=10.4, color=t.muted, anchor="middle")

    x_crit = mx(1.0)
    c.add(f'<rect x="{x_crit:.1f}" y="{gy0}" width="{gx0+gw-x_crit:.1f}" height="{gh}" fill="{t.highlight}" opacity="0.07"/>')
    c.add(f'<line x1="{x_crit:.1f}" y1="{gy0}" x2="{x_crit:.1f}" y2="{gy0+gh}" stroke="{t.highlight}" stroke-width="1.6" stroke-dasharray="5,4"/>')
    c.text(x_crit + 6, gy0 + 18, "1/c^{2} expansion diverges (N|B| > B_{c})", size=10.3, color=t.highlight, weight=800)

    nr_pts = [(mx(x), my(1.0 + x)) for x in [i * 0.1 for i in range(51)]]
    c.add(f'<path d="{c.polyline_path(nr_pts)}" fill="none" stroke="{t.danger}" stroke-width="2.3" stroke-dasharray="7,4"/>')

    rel_pts = [(mx(x), my(math.sqrt(1.0 + 2.0 * x))) for x in [i * 0.05 for i in range(101)]]
    c.add(f'<path d="{c.polyline_path(rel_pts)}" fill="none" stroke="{t.primary}" stroke-width="3.2"/>')

    gx4 = mx(4.0)
    y_rel4, y_nr4 = my(3.0), my(5.0)
    c.add(f'<line x1="{gx4:.1f}" y1="{y_nr4+4:.1f}" x2="{gx4:.1f}" y2="{y_rel4-4:.1f}" stroke="{t.ink}" stroke-width="1.4" marker-start="url(#arrowMuted)" marker-end="url(#arrowMuted)"/>')
    c.text(gx4 - 7, (y_nr4 + y_rel4) / 2 + 4, "67% error", size=10.5, color=t.ink, weight=700, anchor="end")

    c.text(gx0 + gw / 2, gy0 + gh + 34, "Dimensionless Magnetic Load  N|B| / B_{c}", size=11.2, color=t.ink, weight=700, anchor="middle")
    c.text(rx + 24, gy0 + gh / 2, "Landau Energy  E_{N} / Δ", size=11.2, color=t.ink, weight=700, anchor="middle", rotate=-90)

    c.add(f'<rect x="{gx0+14}" y="{gy0+154}" width="246" height="46" rx="5" fill="#FFFFFF" fill-opacity="0.95" stroke="#CBD5E1" stroke-width="0.8"/>')
    c.add(f'<line x1="{gx0+24}" y1="{gy0+169}" x2="{gx0+48}" y2="{gy0+169}" stroke="{t.primary}" stroke-width="3"/>')
    c.text(gx0 + 54, gy0 + 173, "Exact Dirac: √(1 + 2N|B|/B_{c})", size=10.4, color=t.ink, weight=700)
    c.add(f'<line x1="{gx0+24}" y1="{gy0+187}" x2="{gx0+48}" y2="{gy0+187}" stroke="{t.danger}" stroke-width="2.2" stroke-dasharray="6,3"/>')
    c.text(gx0 + 54, gy0 + 191, "Naive p^{2}/2m: 1 + N|B|/B_{c}", size=10.4, color=t.muted)

    c.bullets(
        rx + 486, y2 + 18,
        [
            "**Tabletop test in Bismuth:** L-point electrons (m_{c} ≈ 0.01 m_{e}, half-gap Δ ≈ 7 meV) hit non-perturbative breakdown at **B_{c} = 0.302 T**!",
            "**QED vacuum contrast:** Free electrons require Schwinger-scale **B_{c} = 2.21 × 10^{9} T**—making Bismuth a 7-billion-fold tabletop analog.",
            "**Exact N = 0 mode:** The lowest Landau level stays exact across all field strengths while N ≥ 1 separates exact Dirac from naive p^{2}/(2m).",
        ],
        256, size=11.7, line_height=16.5, gap=8,
    )

    # ── CARD 3 (Bottom-Left): Hurwitz-Stone Uniqueness Ladder ───────────────
    y3 = c.card(34, 642, lw, 320, "3. Why Time Forces Quaternions Over Octonions (Hurwitz–Stone)", badge="ALGEBRAIC WALL")
    algs = [
        ("ℝ (dim 1)", ["Commutative", "Associative"], ["No spin or", "quantum phase"], "#F1F5F9", "#64748B", False),
        ("ℂ (dim 2)", ["Commutative", "Associative"], ["Phase, but no", "3D spin rotor"], t.secondary_soft, t.secondary, False),
        ("ℍ (dim 4)", ["Non-commutative", "ASSOCIATIVE"], ["3D spin + right J", "Stone U(t) = e^{−iHt}"], t.primary_soft, t.primary, True),
        ("𝕆 (dim 8)", ["NON-ASSOCIATIVE", "Alternative"], ["Commutant = ℝI_{8}", "NO Stone time flow"], t.danger_soft, t.danger, False),
    ]
    ax, aw = 54, 166
    for idx, (aname, aprop, aphys, afill, acol, star) in enumerate(algs):
        bx = ax + idx * (aw + 16) + (14 if idx == 3 else 0)
        sw = 2.4 if star else 1.2
        c.add(f'<rect x="{bx}" y="{y3+8}" width="{aw}" height="156" rx="8" fill="{afill}" stroke="{acol}" stroke-width="{sw}"/>')
        if star:
            c.add(f'<rect x="{bx+26}" y="{y3-2}" width="114" height="18" rx="9" fill="{t.primary}"/>')
            c.text(bx + 83, y3 + 10.5, "UNIQUE 3+1D TIME", size=9.5, color="#FFFFFF", weight=800, anchor="middle")
        c.text(bx + aw / 2, y3 + 38, aname, size=19.0, color=acol, family="serif", weight=700, anchor="middle")
        for li, ln in enumerate(aprop):
            c.text(bx + aw / 2, y3 + 64 + li * 16, ln, size=11.0, color=t.ink, weight=700, anchor="middle")
        c.add(f'<line x1="{bx+16}" y1="{y3+96}" x2="{bx+aw-16}" y2="{y3+96}" stroke="{acol}" stroke-opacity="0.35" stroke-width="1"/>')
        for li, ln in enumerate(aphys):
            c.text(bx + aw / 2, y3 + 118 + li * 17, ln, size=11.0, color=t.muted, anchor="middle")
        if idx < 2:
            c.add(f'<line x1="{bx+aw+2}" y1="{y3+86}" x2="{bx+aw+13}" y2="{y3+86}" stroke="{t.muted}" stroke-width="1.6" marker-end="url(#arrowMuted)"/>')
        if idx == 2:
            wx = bx + aw + 14
            c.add(f'<line x1="{wx}" y1="{y3+4}" x2="{wx}" y2="{y3+168}" stroke="{t.danger}" stroke-width="2.5" stroke-dasharray="5,3"/>')

    c.text_block(
        54, y3 + 190,
        "**Why this matters (bridge to Papers V & VI):** By Hurwitz's theorem, only ℝ, ℂ, ℍ, 𝕆 are normed division algebras. Proving that Stone's unitary time evolution requires associativity cleanly explains why **3+1D dynamics inhabits ℍ** while **atemporal 7D octonions (Im 𝕆)** organize internal particle symmetries and quantum measurement collapse.",
        720, size=12.0, line_height=17.2, color=t.ink,
    )

    # ── CARD 4 (Bottom-Right): Exact Riccati Gap & 4 Bohr-Sommerfeld Theorems
    y4 = c.card(rx, 642, rw, 320, "4. Exact Riccati Decoupling & Four O(ℏ^{2}) Quantization Theorems", badge="RIGOROUS ANALYSIS")
    sx, sy, sw_b, sh_b = rx + 20, y4 + 8, 240, 232
    c.add(f'<rect x="{sx}" y="{sy}" width="{sw_b}" height="{sh_b}" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    c.add(f'<rect x="{sx+18}" y="{sy+18}" width="204" height="54" rx="5" fill="{t.primary_soft}" stroke="{t.primary}" stroke-width="1.2"/>')
    c.text(sx + 120, sy + 40, "Particle Band (+mc^{2})", size=11.2, color=t.primary, weight=800, anchor="middle")
    c.text(sx + 120, sy + 58, "Exact positive-frequency ω̂", size=10.2, color=t.muted, anchor="middle")
    c.add(f'<line x1="{sx+120}" y1="{sy+78}" x2="{sx+120}" y2="{sy+154}" stroke="{t.highlight}" stroke-width="2" marker-start="url(#arrowHighlight)" marker-end="url(#arrowHighlight)"/>')
    c.add(f'<rect x="{sx+40}" y="{sy+98}" width="160" height="36" rx="6" fill="#FFFFFF" stroke="{t.highlight}" stroke-width="1"/>')
    c.text(sx + 120, sy + 114, "2mc^{2} Lyapunov Gap", size=10.8, color=t.highlight, weight=800, anchor="middle")
    c.text(sx + 120, sy + 128, "Unbounded P fixed point", size=9.8, color=t.muted, anchor="middle")
    c.add(f'<rect x="{sx+18}" y="{sy+160}" width="204" height="54" rx="5" fill="{t.danger_soft}" stroke="{t.danger}" stroke-width="1.2"/>')
    c.text(sx + 120, sy + 182, "Antiparticle Band (−mc^{2})", size=11.2, color=t.danger, weight=800, anchor="middle")
    c.text(sx + 120, sy + 200, "Zero cross-band mixing", size=10.2, color=t.muted, anchor="middle")

    c.bullets(
        rx + 278, y4 + 12,
        [
            "**Exact unbounded decoupling:** Proves existence & uniqueness of the Eriksen–Riccati fixed-point map even for unbounded momentum operators—eliminating formal-series gaps.",
            "**Four 1-to-1 O(ℏ^{2}) quantization theorems:** Machine-checked two-way Bohr–Sommerfeld transfer (with Olver's Airy matching passed explicitly as typed Lean hypotheses, zero hidden axioms).",
            "**Strained gapped graphene test:** Spatially varying Fermi velocity v_{F}(x) = c/W(x) creates a measurable O(ℏ) commutator shift |E_{root} − E_{full}| = ℏ|Θ_{W}|/(2T) + O(ℏ^{2}).",
            "**Precision matches:** Reproduces Gravity Probe B geodetic precession (6,601.8 vs. 6,606.1 mas/yr) and exact j-only hydrogen fine structure.",
        ],
        462, size=11.7, line_height=16.5, gap=7,
    )

    # ── ZONE 4: FALSIFIERS & OPEN BOUNDARIES ────────────────────────────────
    c.bottom_falsifiers(
        [
            (
                "Falsifier 1 · Tabletop Dirac",
                "Bismuth Landau Levels above 0.302 T",
                "Exact √(Δ^{2} + 2eℏv_{F}^{2}NB) scaling separates non-perturbative quaternionic Dirac from naive quadratic p^{2}/(2m) in accessible lab magnets.",
            ),
            (
                "Falsifier 2 · 2D Dirac Materials",
                "Strained Gapped-Graphene O(ℏ) Shift",
                "Predicts exact discrepancy |E_{root} − E_{full}| = ℏ|Θ_{W}|/(2T) on regular closed orbits when Fermi velocity v_{F}(x) varies spatially.",
            ),
            (
                "Falsifier 3 · Geodetic & Atomic",
                "GP-B Precession & j-Only Fine Structure",
                "Fokker–de Sitter factor (γ_{PPN} + ½) matches GP-B on both isotropic & Painlevé–Gullstrand slices, alongside exact electric-only Darwin Weyl symbol.",
            ),
        ],
        "External spacetime metric (α, W, A_{g}) and electromagnetic potentials are treated as prescribed backgrounds here (derived dynamically in Paper III); QCD confinement & weak V−A interactions lie outside static external-field reduction (treated in Paper V).",
    )

    c.footer(
        "Luke Hutchison · github.com/lukehutch/gr-qc/tree/main/02_quaternionic_dirac",
        "Editions: Full (94 pp.) · Medium (17 pp.) · PRL (4 pp.)  |  1,682 Python Checks · 189 Lean 4 Proofs (0 sorry)",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "sgm_wavefn_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
