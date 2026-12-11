#!/usr/bin/env python3
"""Generate the 4:3 visual-proof SVG infographic for Paper III: Dynamical Field Equations."""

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
    t = THEMES["teal"]
    c = EditorialCanvas(t, "Paper III — Dynamical Field Equations from Vacuum Bandwidth")

    c.page_header(
        "DYNAMICAL FIELD EQUATIONS  /  03  /  VACUUM BANDWIDTH & GRAVITY",
        "Dynamical Field Equations from Vacuum Bandwidth",
        "Three Planck-scale horizon-capacity axioms imply nonlinear Einstein gravity, Plebański optical duality, and a sharp radiative graviton trichotomy.",
    )

    # ═══════════════════════════════════════════════════════════════════════
    # LEFT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_L, y, COL_W, "Acyclic two-scale hierarchy", "theorem")
    y = c.prose(
        COL_L,
        y,
        "Papers I–II treated curved spacetime as an external input. Attempting to build gravity "
        "solely from a scalar clock rate `α`(`x`) fails fivefold (light deflection, Shapiro delay, "
        "Mercury perihelion, black-hole shadows, and gravitational waves), while asserting that "
        "time dilation causes gravity appears circular unless scales separate cleanly. Three UV "
        "axioms—area capacity `η` = 1/(4ℓ_{P}^{2}), lossless null-horizon balance, and local "
        "∇^{μ}`T`_{μν} = 0—uniquely fix Lovelock's 4D nonlinear metric `g`_{μν}, which then "
        "steers IR Compton-scale matter (ℓ_{P} ≪ λ̄_{C}):",
        COL_W,
    )
    y = c.display_eq(
        COL_L,
        y - 4,
        COL_W,
        "`G`_{μν} + Λ`g`_{μν} = (8π`G`/`c`^{4}) `T`_{μν},        `W`_{Schw} = 4 / (1 + `α`)^{2}",
        size=16.8,
        note="Solving curved atoms proves Bohr rulers contract as a_{B,coord} = a_{B}/W, doubling Einstein's 1911 0.875″ deflection to 1.75″.",
    )

    # ── PLATE 01: Acyclic 3-Stage Hierarchy Schematic ─────────────────────
    py0 = y + 12
    bw, bh = 196, 118
    gap = (COL_W - 3 * bw) / 2.0
    xs = [COL_L + i * (bw + gap) for i in range(3)]

    stages = [
        ("UV · Planck scale (ℓ_{P})", "Bandwidth axioms", ["`η` = 1/(4ℓ_{P}^{2})", "Null-horizon balance", "∇^{μ}`T`_{μν} = 0"], t.accent, "#FFFFFF"),
        ("Metric geometry (`g`_{μν})", "Nonlinear Einstein GR", ["Lovelock unique 4D", "Sets `α`(`x`), `W`(`x`), `A`_{g}", "Pure +/× spin-2 TT"], t.accent, t.tint),
        ("IR · Compton scale (λ̄_{C})", "Matter & optics", ["`F` = −`mc`^{2}∇`α`", "Rulers ∝ 1/`W`, `n` = `W`/`α`", "Local light speed ≡ `c`"], t.contrast, "#FFFFFF"),
    ]
    for idx, (top_l, mid_l, lines, col, fill_c) in enumerate(stages):
        bx = xs[idx]
        c.add(f'<rect x="{bx:.1f}" y="{py0:.1f}" width="{bw}" height="{bh}" fill="{fill_c}" stroke="{col}" stroke-width="1.2"/>')
        c.text(bx + bw / 2.0, py0 + 21, top_l, size=11.6, color=col, family="serif", italic=True, anchor="middle")
        c.text(bx + bw / 2.0, py0 + 41, mid_l, size=13.6, color=t.ink, weight=700, anchor="middle")
        c.rule(bx + 14, py0 + 50, bx + bw - 14, color=t.rule, width=0.8)
        for li, ln in enumerate(lines):
            c.text(bx + bw / 2.0, py0 + 70 + li * 18.5, ln, size=12.4, color=t.muted, anchor="middle")
        if idx < 2:
            x1 = bx + bw + 3
            x2 = xs[idx + 1] - 6
            my_a = py0 + bh / 2.0
            arr = "arrAccent" if idx == 0 else "arrContrast"
            c.add(f'<line x1="{x1:.1f}" y1="{my_a:.1f}" x2="{x2:.1f}" y2="{my_a:.1f}" stroke="{col}" stroke-width="1.5" marker-end="url(#{arr})"/>')
            c.text((x1 + x2) / 2.0, my_a - 9, "fixes" if idx == 0 else "steers", size=11.6, color=col, italic=True, anchor="middle")

    y = c.plate_caption(
        COL_L,
        py0 + bh + 12,
        COL_W,
        1,
        "Acyclic separation of scales removes circularity between time dilation and curvature. "
        "Plebański's constitutive map obeys ε^{ij}/ε_{0} ≡ μ^{ij}/μ_{0} identically, enforcing exact "
        "zero classical O(λ^{0}) gravitational birefringence.",
    )

    y = c.section_head(COL_L, y + 12, COL_W, "Vacuum decoupling, Casimir weight & Planck floor", "exact")
    y = c.prose(
        COL_L,
        y,
        "A uniform Lorentz-invariant vacuum (`T`^{vac}_{μν} = −`ρ`_{vac}`g`_{μν}) satisfies "
        "`T`^{vac}_{μν}`k`^{μ}`k`^{ν} ≡ 0 on every null horizon and `T`^{vac}_{μν}`h`^{μν,TT} ≡ 0 "
        "for transverse-traceless gravitational waves. Zero-point energy therefore decouples from "
        "local horizon dynamics, eliminating the naive 10^{122} shift while leaving Λ as an "
        "integration constant. Conversely, confining plates in a Casimir cavity break Lorentz "
        "invariance (4`ρ`_{Cas} cos^{2}θ ≠ 0), restoring exact 1× isotropic weight `E`_{Cas}/`c`^{2} "
        "and +2`ρ`_{Cas}`h`_{+} gravitational-wave coupling.",
        COL_W,
    )
    y = c.prose(
        COL_L,
        y,
        "Equating the reduced Compton wavelength to the Schwarzschild radius establishes the "
        "minimal Planck kugelblitz cell (`R`_{s,min} = √2 ℓ_{P}, `m`_{min} = `m`_{P}/√2, "
        "`S`_{min} = 2π`k`_{B}) with unwarped proper cell invariance `W`_{Planck,prop} ≡ 1—unifying "
        "spins ½, 1, and 2 in biquaternionic form and seeding Paper IV.",
        COL_W,
    )

    # ═══════════════════════════════════════════════════════════════════════
    # RIGHT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_R, y, COL_W, "Strong-field shadows & double-counting", "empirical")
    y = c.prose(
        COL_R,
        y,
        "Treating curved metric geometry and optical refraction simultaneously double-counts "
        "spatial curvature, overshooting light deflection by +50–72% and quadrupole gravitational-"
        "wave power by 4×; exact flat-coordinate duality replaces summing both. In strong fields, "
        "the black-hole shadow critical impact parameter `b`_{crit}/`r`_{g} cleanly separates "
        "vacuum-bandwidth GR from exponential and scalar optical models:",
        COL_W,
        para_gap=10.0,
    )

    # ── PLATE 02: Minimalist Dot-Interval Shadow Comparison ───────────────
    cx0, cy0, cw, ch = COL_R + 206, y + 10, COL_W - 220, 162

    def sx(val: float) -> float:
        return cx0 + ((val - 4.8) / (6.4 - 4.8)) * cw

    # Axes (bottom axis + vertical GR reference at 3 sqrt(3) = 5.196)
    c.add(f'<line x1="{cx0}" y1="{cy0+ch}" x2="{cx0+cw}" y2="{cy0+ch}" stroke="{t.ink}" stroke-width="1.0"/>')
    for tick in (5.0, 5.5, 6.0):
        xx = sx(tick)
        c.add(f'<line x1="{xx:.1f}" y1="{cy0}" x2="{xx:.1f}" y2="{cy0+ch}" stroke="{t.rule}" stroke-width="0.65"/>')
        c.add(f'<line x1="{xx:.1f}" y1="{cy0+ch}" x2="{xx:.1f}" y2="{cy0+ch+5}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.text(xx, cy0 + ch + 19, f"{tick:.1f} `r`_{{g}}", size=11.6, color=t.muted, anchor="middle")

    x_gr = sx(5.19615)
    c.add(f'<line x1="{x_gr:.1f}" y1="{cy0}" x2="{x_gr:.1f}" y2="{cy0+ch}" stroke="{t.accent}" stroke-width="1.3" stroke-dasharray="4,3"/>')

    models = [
        ("Vacuum Bandwidth / GR", 5.196, "3√3 = 5.196 `r`_{g}  (ISCO 6.0 `r`_{g})", t.accent, False),
        ("Puthoff PV (exponential)", 5.437, "2`e` = 5.437 `r`_{g}  (+4.6%, wormhole)", t.contrast, False),
        ("Scalar `K` = `α`^{−2} model", 5.545, "5.545 `r`_{g}  (+6.7%, fails 2PN)", t.contrast, False),
        ("Double-counted metric", 6.20, "> 6.2 `r`_{g}  (+50–72% defl., 4× GW)", t.subtle, True),
    ]
    for idx, (mlbl, val, note, col, is_open) in enumerate(models):
        ry = cy0 + 22 + idx * 36
        c.text(cx0 - 12, ry + 4, mlbl, size=12.6, color=(t.accent if idx == 0 else t.ink), weight=(700 if idx == 0 else 400), anchor="end")
        xx = sx(val)
        c.add(f'<line x1="{cx0}" y1="{ry}" x2="{xx:.1f}" y2="{ry}" stroke="{col}" stroke-width="1.5" opacity="0.55"/>')
        if is_open:
            c.add(f'<line x1="{xx-18:.1f}" y1="{ry}" x2="{xx+10:.1f}" y2="{ry}" stroke="{col}" stroke-width="1.6" marker-end="url(#arrMuted)"/>')
            c.text(xx - 24, ry - 9, note, size=11.4, color=col, anchor="end")
        else:
            c.add(f'<circle cx="{xx:.1f}" cy="{ry}" r="4.6" fill="{col}"/>')
            c.text(xx + 10, ry + 4, note, size=11.6, color=col)

    c.text(cx0 + cw / 2.0, cy0 + ch + 39, "Black-hole shadow critical impact parameter  `b`_{crit} / `r`_{g}", size=12.4, color=t.ink, anchor="middle")

    y = c.plate_caption(
        COL_R,
        cy0 + ch + 52,
        COL_W,
        2,
        "Comparison of critical shadow radii. Vacuum-bandwidth duality reproduces exact Schwarzschild "
        "strong-field observables (`b`_{crit} = 3√3 `r`_{g}) while rejecting exponential, scalar, and double-counted models.",
    )

    y = c.section_head(COL_R, y + 12, COL_W, "Exhaustive radiative graviton trichotomy", "theorem")
    y = c.booktabs_table(
        COL_R,
        y - 4,
        COL_W,
        ["Radiative branch", "Status", "Physical & observational signature"],
        [
            ["0 · Mean-field `h`_{ij}^{TT}[⟨`T`_{μν}⟩]", "Excluded", "Violates linearity; permits superluminal Bell signaling"],
            ["I · Unitary spin-2 TT EFT", "Viable", "Coherent BMV entanglement (Tr `ρ`_{1}^{2} < 1); `D`_{diff} ≈ 0"],
            ["II · Stochastic CQ gravity", "Squeezed", "Zero BMV; causality forces 4`D`_{diff}`D`_{dec} ≥ ℏ^{2} (15–25 dec.)"],
        ],
        [0.34, 0.14, 0.52],
        row_h=28.0,
        font_size=12.4,
        accent_col=1,
    )

    y = c.summary_strip(
        COL_R,
        y + 4,
        COL_W,
        ["`b`_{crit} = 3√3 `r`_{g}", "Δ`c`_{pol}/`c` = 0", "`h`_{b} = 0", "`S`_{min} = 2π`k`_{B}"],
        h=36.0,
        size=14.2,
    )

    y = c.prose(
        COL_R,
        y + 2,
        "**Falsifiers & open scope.** Any classical `O`(λ^{0}) gravitational polarization splitting, "
        "a ngEHT/BHEX shadow excess ≳ 4.6%, a scalar gravitational-wave breathing mode (`h`_{b} ≠ 0) "
        "in LVK/ET/PTAs, or non-unit Casimir weight in Archimedes balances refutes this construction. "
        "Microscopic UV counting of exp(`A` / 4ℓ_{P}^{2}) microstates (Axiom B1), the numerical "
        "value of Λ, and non-perturbative UV graviton loops remain declared open UV inputs.",
        COL_W,
        size=14.3,
        lh=21.2,
    )

    c.page_footer(
        "Three Planck-scale information-capacity axioms yield nonlinear general relativity without double-counting geometry or requiring scalar gravity.",
        "Luke Hutchison  /  Paper III: Dynamical Field Equations from Vacuum Bandwidth  /  github.com/lukehutch/gr-qc",
        "Full 73 pp. · Medium 18 pp. · PRL 4 pp.  |  751 Python checks · 245 Lean 4 proofs (0 sorry)",
        "3 / 6",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "dynamical_fields_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
