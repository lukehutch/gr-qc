#!/usr/bin/env python3
"""Generate the 4:3 visual-proof SVG infographic for Paper II: Quaternionic Dirac Equation."""

from __future__ import annotations

import math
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
    t = THEMES["slate"]
    c = EditorialCanvas(t, "Paper II — Quaternionic Reformulation of the Dirac Equation")

    c.page_header(
        "QUATERNIONIC DIRAC THEORY  /  02  /  SPINOR DYNAMICS & TIME",
        "Quaternionic Reformulation of the Dirac Equation",
        "One associative ℍ wave equation derives Paper I's positive-frequency operator non-perturbatively and ties continuous time to associativity.",
    )

    # ═══════════════════════════════════════════════════════════════════════
    # LEFT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_L, y, COL_W, "Left spacetime action and right gauges", "exact")
    y = c.prose(
        COL_L,
        y,
        "Standard 4×4 complex Dirac theory relies on formal Foldy–Wouthuysen expansions that "
        "diverge in strong fields, obscures why spacetime rotations commute with internal gauge "
        "phases, and gives no algebraic reason why continuous time excludes the octonions. "
        "Writing the curved bispinor on ℍ ⊕ ℍ exploits quaternionic associativity, "
        "(`q`·ψ)·`g` = `q`·(ψ·`g`), to separate left spacetime actions (spin `σ`_{k}, lapse `α`, "
        "spatial `W`, shift `A`_{g}, ADM triad `e`_{j}^{a}) from right commuting gauge actions "
        "(complex unit `J` = −`R`_{e3}, `U`(1)_{em}, and `SU`(3)_{c} Wong color precession).",
        COL_W,
        para_gap=12.0,
    )

    # ── PLATE 01: Minimalist Bimodule Action + Hurwitz-Stone Cut ──────────
    px0, py0, pw = COL_L, y + 2, COL_W
    # Top sub-diagram: Left q·psi -> psi in H+H <- psi·g Right
    cy_b = py0 + 44
    # Left label group
    c.text(px0 + 96, cy_b - 18, "Left action  `q` · ψ", size=13.5, color=t.accent, weight=700, anchor="middle")
    c.text(px0 + 96, cy_b + 2, "3D spin, lapse `α`, `W`, `A`_{g}", size=12.0, color=t.muted, anchor="middle")
    c.text(px0 + 96, cy_b + 19, "curved triad `e`_{j}^{a}(`x`)", size=12.0, color=t.muted, anchor="middle")

    # Center spinor ellipse/frame (minimal clean stroke)
    cx_m = px0 + pw / 2.0
    c.add(f'<rect x="{cx_m-96:.1f}" y="{cy_b-30:.1f}" width="192" height="60" fill="{t.tint}" stroke="{t.accent}" stroke-width="1.2"/>')
    c.text(cx_m, cy_b - 3, "ψ ∈ ℍ ⊕ ℍ", size=18.0, color=t.ink, weight=700, anchor="middle")
    c.text(cx_m, cy_b + 19, "(`q` · ψ) · `g` = `q` · (ψ · `g`)", size=11.6, color=t.muted, italic=True, anchor="middle")

    # Right label group
    c.text(px0 + pw - 96, cy_b - 18, "Right action  ψ · `g`", size=13.5, color=t.contrast, weight=700, anchor="middle")
    c.text(px0 + pw - 96, cy_b + 2, "complex unit `J` = −`R`_{e3}", size=12.0, color=t.muted, anchor="middle")
    c.text(px0 + pw - 96, cy_b + 19, "`U`(1)_{em} & `SU`(3)_{c} Wong", size=12.0, color=t.muted, anchor="middle")

    # Connecting arrows
    c.add(f'<line x1="{px0+196}" y1="{cy_b}" x2="{cx_m-102:.1f}" y2="{cy_b}" stroke="{t.accent}" stroke-width="1.5" marker-end="url(#arrAccent)"/>')
    c.add(f'<line x1="{px0+pw-196}" y1="{cy_b}" x2="{cx_m+102:.1f}" y2="{cy_b}" stroke="{t.contrast}" stroke-width="1.5" marker-end="url(#arrContrast)"/>')

    # Thin divider between top bimodule and bottom Hurwitz-Stone ladder
    y_lad = py0 + 114
    c.rule(px0 + 40, y_lad - 18, px0 + pw - 40, color=t.rule, width=0.8, dashed=True)
    c.text(px0 + pw / 2.0, y_lad + 4, "Hurwitz normed division algebras and Stone's theorem  `U`(`t`) = `e`^{−iHt}", size=12.6, color=t.subtle, italic=True, anchor="middle")

    algs = [
        ("ℝ", "dim 1", "commutative", "no phase / spin", t.muted, False),
        ("ℂ", "dim 2", "commutative", "phase, no 3D spin", t.muted, False),
        ("ℍ", "dim 4", "associative", "3D spin + right `J`", t.accent, True),
        ("𝕆", "dim 8", "non-associative", "End_{𝕆L}(𝕆) = ℝ`I`_{8}", t.contrast, False),
    ]
    step_x = pw / 4.0
    y_circ = y_lad + 64
    for idx, (sym, dim, prop, note, col, hl) in enumerate(algs):
        ax = px0 + step_x * (idx + 0.5)
        r_c = 23 if hl else 19
        fill_c = t.tint if hl else "#FFFFFF"
        sw = 2.0 if hl else 1.2
        c.add(f'<circle cx="{ax:.1f}" cy="{y_circ:.1f}" r="{r_c}" fill="{fill_c}" stroke="{col}" stroke-width="{sw}"/>')
        c.text(ax, y_circ + 6.5, sym, size=(20.5 if hl else 18.0), color=col, weight=700, anchor="middle")
        c.text(ax, y_circ + 41, f"{dim} · {prop}", size=11.8, color=t.ink, weight=(700 if hl else 400), anchor="middle")
        c.text(ax, y_circ + 58, note, size=11.4, color=col, anchor="middle")
        if idx < 2:
            nx = px0 + step_x * (idx + 1.5)
            c.add(f'<line x1="{ax+25:.1f}" y1="{y_circ:.1f}" x2="{nx-29:.1f}" y2="{y_circ:.1f}" stroke="{t.subtle}" stroke-width="1.2" marker-end="url(#arrMuted)"/>')
        if idx == 2:
            wx = px0 + step_x * 3.0
            c.add(f'<line x1="{wx:.1f}" y1="{y_circ-28:.1f}" x2="{wx:.1f}" y2="{y_circ+62:.1f}" stroke="{t.contrast}" stroke-width="1.6" stroke-dasharray="4,3"/>')
            c.text(wx, y_circ - 35, "associativity cut", size=11.0, color=t.contrast, italic=True, anchor="middle")

    y = c.plate_caption(
        COL_L,
        y_circ + 78,
        COL_W,
        1,
        "Left–right bimodule split on ℍ ⊕ ℍ and the Hurwitz–Stone boundary. Only ℍ combines 3D spin "
        "rotations with a commuting right complex unit supporting strongly continuous unitary time flow; "
        "non-associative 𝕆 moves to internal symmetry and measurement in Papers V–VI.",
    )

    y = c.section_head(COL_L, y + 12, COL_W, "Non-perturbative Eriksen–Riccati decoupling", "theorem")
    y = c.prose(
        COL_L,
        y,
        "Multiplying the curved quaternionic Dirac operator `D`_{ℍ} by its conjugate generates one "
        "exact second-order operator table. Rather than expanding formally in 1/`c`^{2}, Paper II "
        "proves existence and uniqueness of the unbounded Eriksen–Riccati fixed point across the "
        "2`mc`^{2} Lyapunov spectral gap, decoupling particle and antiparticle bands exactly:",
        COL_W,
    )
    y = c.display_eq(
        COL_L,
        y - 2,
        COL_W,
        "ℏω̂ = `V` + `mc`^{2}`α` + (`α`/2`m`)`π`^{2} − (`q`ℏ/2`m`)`α` `σ`·`B` + (ℏ/4`m`^{2}`c`^{2})`σ`·(`E`×`π`) + ⋯",
        size=15.6,
        note="Convergent positive-frequency generator reproducing all 19 forces and curved Maxwell unitarity.",
        pad_bottom=18.0,
    )
    y = c.prose(
        COL_L,
        y + 6,
        "From this single operator follow the Gravity Probe B geodetic factor (`γ`_{PPN} + ½), "
        "yielding 6,601.8 vs. 6,606.1 mas/yr across both isotropic and Painlevé–Gullstrand slices, "
        "exact `j`-only hydrogen fine structure, and the electric-only Darwin Weyl symbol.",
        COL_W,
    )

    # ═══════════════════════════════════════════════════════════════════════
    # RIGHT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_R, y, COL_W, "Dirac–Landau breakdown in Bismuth", "empirical")
    y = c.prose(
        COL_R,
        y,
        "Standard 1/`c`^{2} expansions diverge once the magnetic level index exceeds `N`|`B`| = `B`_{c}. "
        "For free electrons in QED vacuum this threshold lies at the Schwinger scale "
        "`B`_{c} = 2.21 × 10^{9} T. At the L-point of crystalline Bismuth (`m`_{c} ≈ 0.01 `m`_{e}, "
        "half-gap Δ ≈ 7 meV), the identical relativistic Dirac spectrum reaches breakdown at "
        "**B_{c} = 0.302 T**—a seven-billion-fold laboratory analog where `N` = 0 remains exact "
        "while `N` ≥ 1 cleanly separates exact Dirac from quadratic `p`^{2}/(2`m`).",
        COL_W,
        para_gap=12.0,
    )

    # ── PLATE 02: Minimalist Quantitative Dirac-Landau Curve ──────────────
    gx0, gy0, gw, gh = COL_R + 68, y + 10, COL_W - 96, 240

    def mx(xv: float) -> float:
        return gx0 + (xv / 5.0) * gw

    def my(yv: float) -> float:
        return gy0 + gh - ((yv - 0.8) / (6.2 - 0.8)) * gh

    # Subtle shaded region x > 1 (non-perturbative domain)
    xc = mx(1.0)
    c.add(f'<rect x="{xc:.1f}" y="{gy0}" width="{gx0+gw-xc:.1f}" height="{gh}" fill="{t.tint}" opacity="0.58"/>')

    # Axes
    c.add(f'<line x1="{gx0}" y1="{gy0}" x2="{gx0}" y2="{gy0+gh}" stroke="{t.ink}" stroke-width="1.0"/>')
    c.add(f'<line x1="{gx0}" y1="{gy0+gh}" x2="{gx0+gw}" y2="{gy0+gh}" stroke="{t.ink}" stroke-width="1.0"/>')

    for yv in (1, 2, 3, 4, 5, 6):
        yy = my(yv)
        c.add(f'<line x1="{gx0-5}" y1="{yy:.1f}" x2="{gx0}" y2="{yy:.1f}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.add(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="{t.rule}" stroke-width="0.6"/>')
        c.text(gx0 - 10, yy + 4, str(yv), size=11.5, color=t.muted, anchor="end")

    for xv in (0, 1, 2, 3, 4, 5):
        xx = mx(xv)
        c.add(f'<line x1="{xx:.1f}" y1="{gy0+gh}" x2="{xx:.1f}" y2="{gy0+gh+5}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.text(xx, gy0 + gh + 19, str(xv), size=11.5, color=t.muted, anchor="middle")

    # Vertical breakdown line at N|B|/B_c = 1
    c.add(f'<line x1="{xc:.1f}" y1="{gy0}" x2="{xc:.1f}" y2="{gy0+gh}" stroke="{t.contrast}" stroke-width="1.3" stroke-dasharray="4,4"/>')
    c.text(xc + 8, gy0 + 18, "1/`c`^{2} series diverges (`N`|`B`| > `B`_{c})", size=11.5, color=t.contrast, italic=True)

    # Naive quadratic curve
    nr_pts = [(mx(x), my(1.0 + x)) for x in [i * 0.1 for i in range(51)]]
    c.add(f'<path d="{c.polyline_path(nr_pts)}" fill="none" stroke="{t.contrast}" stroke-width="1.8" stroke-dasharray="6,4"/>')
    c.text(mx(3.05), my(4.45), "Quadratic:  1 + `N`|`B`|/`B`_{c}", size=11.8, color=t.contrast, anchor="end")

    # Exact relativistic Dirac curve
    rel_pts = [(mx(x), my(math.sqrt(1.0 + 2.0 * x))) for x in [i * 0.05 for i in range(101)]]
    c.add(f'<path d="{c.polyline_path(rel_pts)}" fill="none" stroke="{t.accent}" stroke-width="2.3"/>')
    c.text(mx(3.55), my(2.05), "Exact Dirac:  √(1 + 2`N`|`B`|/`B`_{c})", size=12.2, color=t.accent, anchor="middle")

    # Clean discrepancy bracket at x = 4
    gx4 = mx(4.0)
    y_rel4, y_nr4 = my(3.0), my(5.0)
    c.add(
        f'<line x1="{gx4:.1f}" y1="{y_nr4+5:.1f}" x2="{gx4:.1f}" y2="{y_rel4-5:.1f}" '
        f'stroke="{t.ink}" stroke-width="1.1" marker-start="url(#arrInk)" marker-end="url(#arrInk)"/>'
    )
    c.text(gx4 + 8, (y_nr4 + y_rel4) / 2.0 + 4, "67% discrepancy", size=11.4, color=t.ink, italic=True)

    c.text(gx0 + gw / 2.0, gy0 + gh + 39, "Dimensionless magnetic load  `N`|`B`| / `B`_{c}", size=12.4, color=t.ink, anchor="middle")
    c.text(COL_R + 18, gy0 + gh / 2.0, "Landau energy  `E`_{N} / Δ", size=12.4, color=t.ink, anchor="middle", rotate=-90)

    y = c.plate_caption(
        COL_R,
        gy0 + gh + 52,
        COL_W,
        2,
        "Exact non-perturbative Landau dispersion vs. nonrelativistic quadratic scaling. In Bismuth "
        "(`B`_{c} = 0.302 T), the shaded strong-field regime is accessible with ordinary laboratory magnets.",
    )

    y = c.section_head(COL_R, y + 12, COL_W, "O(ℏ²) quantization & laboratory tests", "theorem")
    y = c.prose(
        COL_R,
        y,
        "Four machine-checked two-way `O`(ℏ^{2}) Bohr–Sommerfeld transfer theorems connect "
        "semiclassical quantization directly to exact operator spectra, with Olver's Airy "
        "turning-point matching passed explicitly as typed Lean hypotheses (zero hidden axioms). "
        "When the Fermi velocity `v`_{F}(`x`) = `c`/`W`(`x`) varies spatially in strained gapped "
        "graphene, operator ordering produces an observable `O`(ℏ) shift on regular closed orbits:",
        COL_W,
    )
    y = c.display_eq(
        COL_R,
        y - 4,
        COL_W,
        "|`E`_{root} − `E`_{full}| = ℏ|Θ_{W}| / (2`T`) + `O`(ℏ^{2})",
        size=17.4,
        pad_bottom=16.0,
    )

    y = c.summary_strip(
        COL_R,
        y + 4,
        COL_W,
        ["`B`_{c}(Bi) = 0.302 T", "4 `O`(ℏ^{2}) theorems", "2`mc`^{2} exact gap", "19 forces"],
        h=36.0,
        size=14.2,
    )

    y = c.prose(
        COL_R,
        y + 2,
        "**Falsifiers & open scope.** High-resolution Landau spectroscopy in Bismuth above 0.302 T, "
        "the strained gapped-graphene commutator shift, and GP-B geodetic precession directly test "
        "the decoupled operator. Background fields (`α`, `W`, `A`_{g}, `A`_{μ}) are prescribed "
        "here and derived dynamically in Paper III; weak `V` − `A` interactions and QCD confinement "
        "are treated in Paper V.",
        COL_W,
        size=14.4,
        lh=21.2,
    )

    c.page_footer(
        "Quaternionic associativity simultaneously decouples spacetime spin from internal gauge phase and enables Stone unitary time evolution.",
        "Luke Hutchison  /  Paper II: Quaternionic Reformulation of the Dirac Equation  /  github.com/lukehutch/gr-qc",
        "Full 94 pp. · Medium 17 pp. · PRL 4 pp.  |  1,682 Python checks · 189 Lean 4 proofs (0 sorry)",
        "2 / 6",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "sgm_wavefn_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
