#!/usr/bin/env python3
"""Generate the 4:3 visual-proof SVG infographic for Paper I: Spectral Gradient Mechanics."""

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
    c = EditorialCanvas(t, "Paper I — Spectral Gradient Mechanics")

    c.page_header(
        "SPECTRAL GRADIENT MECHANICS  /  01  /  KINEMATICS & QUANTUM PHASE",
        "Spectral Gradient Mechanics",
        "Spatially varying matter-wave frequency unifies gravity, inertia, and all nineteen non-nuclear forces on a prescribed metric.",
    )

    # ═══════════════════════════════════════════════════════════════════════
    # LEFT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_L, y, COL_W, "Phase-gradient dynamics", "exact")
    y = c.prose(
        COL_L,
        y,
        "Nonrelativistic quantum mechanics discards a particle's rest-mass frequency "
        "ω_{0} = `mc`^{2}/ℏ as an unobservable constant. In curved spacetime, however, the local "
        "proper-time rate `α`(`x`) = `dτ`/`dt` = √(−`g`_{00}) varies with position, promoting "
        "ω_{0}`α`(`x`) into a spatial dispersion field ω(`x`, `p`). Four independent derivations—"
        "wave-packet group velocity, the Ehrenfest commutator [`Ĥ`, `p̂`], WKB / Hamilton–Jacobi "
        "phase, and Legendre action variation—converge on one law:",
        COL_W,
    )
    y = c.display_eq(
        COL_L,
        y - 4,
        COL_W,
        "`F` = −ℏ ∇ω|_{p}       ⇒       `F`_{grav} = −`mc`^{2} ∇`α`(`x`)     (`m`_{g} ≡ `m`_{i})",
        size=17.8,
        note="Planck's constant cancels identically between ω_{0} = mc²/ℏ and p = ℏk.",
    )
    y = c.prose(
        COL_L,
        y + 4,
        "For the Schwarzschild lapse `α`(`r`) = √(1 − `R`_{s}/`r`), this yields the exact "
        "relativistic radial acceleration `a` = `GM`/(`r`^{2}`α`). In a uniformly accelerated "
        "Rindler frame, `α`(`x`) = 1 + `ax`/`c`^{2} gives the inertial force `F` = −`ma` from "
        "the same clock-rate gradient, making weak equivalence (`m`_{g} = `m`_{i}) an identity "
        "on any metric background.",
        COL_W,
        para_gap=14.0,
    )

    # ── PLATE 01: Minimalist Wavefront Refraction in Schwarzschild Gradient ─
    px0, py0, pw, ph = COL_L + 16, y + 4, COL_W - 32, 232
    y_bot = py0 + ph

    # Exact bounded arcs strictly inside [px0, px0+pw] x [py0, y_bot] (no off-canvas circles!)
    mcx, mcy = px0 + pw * 0.50, y_bot + 174.0

    def bounded_arc_path(r: float, closed_bottom: bool = False) -> str:
        dy = mcy - y_bot
        dx = math.sqrt(max(0.0, r * r - dy * dy))
        # Clamp horizontal span inside plate margins
        dx_max = min(dx, pw * 0.48)
        x_l, x_r = mcx - dx_max, mcx + dx_max
        y_end = mcy - math.sqrt(max(0.0, r * r - dx_max * dx_max))
        d = f"M {x_l:.2f} {y_end:.2f} A {r:.2f} {r:.2f} 0 0 1 {x_r:.2f} {y_end:.2f}"
        if closed_bottom:
            d += f" L {x_r:.2f} {y_bot:.2f} L {x_l:.2f} {y_bot:.2f} Z"
        return d

    # Iso-alpha contours (thin dashed arcs strictly inside plate)
    for r_arc in (248.0, 294.0, 344.0):
        c.add(
            f'<path d="{bounded_arc_path(r_arc)}" fill="none" '
            f'stroke="{t.accent_mid}" stroke-width="0.95" stroke-dasharray="4,4" opacity="0.72"/>'
        )
    # Gravitating body surface arc (chord at y_bot-12 is ~236px wide)
    c.add(f'<path d="{bounded_arc_path(212.0, closed_bottom=True)}" fill="{t.tint}" stroke="none"/>')
    c.add(f'<path d="{bounded_arc_path(212.0)}" fill="none" stroke="{t.accent}" stroke-width="1.5"/>')
    c.text(mcx, y_bot - 12, "Gravitating mass `M`  (smaller `α`)", size=12.2, color=t.accent, anchor="middle")

    # Curved matter-wave ray with perpendicular wavefront segments
    ray_pts = []
    for k in range(41):
        u = k / 40.0
        rx_p = px0 + 48 + 380 * u
        ry_p = py0 + 54 + 98 * (u ** 1.9)
        ray_pts.append((rx_p, ry_p))
    c.add(
        f'<path d="{c.polyline_path(ray_pts)}" fill="none" stroke="{t.contrast}" '
        f'stroke-width="2.1" marker-end="url(#arrContrast)"/>'
    )
    for idx in range(9):
        u = 0.06 + idx * 0.105
        rx_p = px0 + 48 + 380 * u
        ry_p = py0 + 54 + 98 * (u ** 1.9)
        dx = 380.0
        dy = 98.0 * 1.9 * (u ** 0.9)
        norm = math.hypot(dx, dy)
        nx, ny = -dy / norm, dx / norm
        half = 23.0
        c.add(
            f'<line x1="{rx_p - nx*half:.1f}" y1="{ry_p - ny*half:.1f}" '
            f'x2="{rx_p + nx*half:.1f}" y2="{ry_p + ny*half:.1f}" '
            f'stroke="{t.accent}" stroke-width="1.55" stroke-linecap="round"/>'
        )

    # Sparse crisp non-overlapping annotations
    c.text(px0 + 42, py0 + 18, "Higher crest: larger ω = ω_{0}`α`", size=12.4, color=t.accent, italic=True)
    c.text(px0 + 16, py0 + 114, "Lower crest:", size=12.2, color=t.muted, italic=True)
    c.text(px0 + 16, py0 + 131, "slower phase advance", size=12.2, color=t.muted, italic=True)
    c.text(px0 + pw - 10, py0 + 20, "`α` → 1  (faster clocks)", size=12.0, color=t.subtle, italic=True, anchor="end")
    c.text(px0 + pw - 10, py0 + 132, "`α`(`r`) = √(1 − `R`_{s}/`r`)", size=12.2, color=t.accent, anchor="end")
    c.text(px0 + 444, py0 + 166, "`F` = −`mc`^{2} ∇`α`", size=13.2, color=t.contrast, anchor="start")

    y = c.plate_caption(
        COL_L,
        py0 + ph + 8,
        COL_W,
        1,
        "Matter-wave refraction in a clock-rate gradient. Because phase advances faster at larger `r`, "
        "surfaces of constant phase tilt inward toward slower proper time, curving the wave packet downward.",
    )

    y = c.section_head(COL_L, y + 10, COL_W, "Unified catalog of nineteen forces", "exact")
    y = c.booktabs_table(
        COL_L,
        y - 4,
        COL_W,
        ["Sector", "Count", "Representative laws from `F` = −ℏ ∇ω|_{p}"],
        [
            ["Gravity & inertia", "6", "Newton, Schwarzschild, Rindler, gravitomagnetic curl ∇×`A`_{g}"],
            ["Electromagnetism", "5", "Lorentz force; 1-line biquaternion Maxwell wave equation"],
            ["Spin & relativistic", "5", "Stern–Gerlach, Thomas ½, spin–orbit, Darwin term"],
            ["Phase & optical", "3", "Aharonov–Bohm, Sagnac rotation, Fermat optics"],
        ],
        [0.26, 0.11, 0.63],
        row_h=26.0,
        font_size=12.8,
        accent_col=1,
    )
    y = c.prose(
        COL_L,
        y - 2,
        "In the same biquaternionic formalism, all four Maxwell equations compress to "
        "(∇ − (`i`/`c`)∂_{t})(`E` + `icB`) = `ρ`/ε_{0} − `μ`_{0}`cJ`, and finite-support "
        "box-truncated wave packets obey the exact trace-distance bound `d`_{tr} = √`P`_{tail}.",
        COL_W,
        size=14.4,
        lh=21.2,
    )

    # ═══════════════════════════════════════════════════════════════════════
    # RIGHT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_R, y, COL_W, "Pairwise quantum gravity vs. mean-field", "theorem")
    y = c.prose(
        COL_R,
        y,
        "Standard discussions often oppose classical mean-field gravity (`G`_{μν} = `κ`⟨`T`_{μν}⟩) "
        "against perturbative graviton exchange. Paper I establishes that static and 1PN pairwise "
        "potentials act unitarily on multi-particle configuration space without virtual gravitons, "
        "entangling two spatially superposed masses through their relative gravitational phase "
        "Δθ_{grav}. By contrast, both static Schrödinger–Newton and radiative mean-field gravity "
        "`h`_{ij}^{TT}[⟨`T`_{μν}⟩] violate linearity, inducing finite-time state orthogonalization "
        "and superluminal Bell signaling (`S`_{CHSH} > 2√2).",
        COL_W,
        para_gap=10.0,
    )

    # ── PLATE 02: Minimalist Quantitative BMV Purity Plot ──────────────────
    gx0, gy0, gw, gh = COL_R + 68, y + 8, COL_W - 96, 214

    def map_x(phi: float) -> float:
        return gx0 + (phi / (2.0 * math.pi)) * gw

    def map_y(pur: float) -> float:
        return gy0 + gh - ((pur - 0.44) / (1.06 - 0.44)) * gh

    # Minimal axes (left & bottom only, crisp Tufte style)
    c.add(f'<line x1="{gx0}" y1="{gy0}" x2="{gx0}" y2="{gy0+gh}" stroke="{t.ink}" stroke-width="1.0"/>')
    c.add(f'<line x1="{gx0}" y1="{gy0+gh}" x2="{gx0+gw}" y2="{gy0+gh}" stroke="{t.ink}" stroke-width="1.0"/>')

    for pval in (0.50, 0.75, 1.00):
        yy = map_y(pval)
        c.add(f'<line x1="{gx0-5}" y1="{yy:.1f}" x2="{gx0}" y2="{yy:.1f}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.add(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="{t.rule}" stroke-width="0.65"/>')
        c.text(gx0 - 10, yy + 4, f"{pval:.2f}", size=11.6, color=t.muted, anchor="end")

    for ph, lbl in [(0.0, "0"), (math.pi / 2, "π/2"), (math.pi, "π"), (1.5 * math.pi, "3π/2"), (2 * math.pi, "2π")]:
        xx = map_x(ph)
        c.add(f'<line x1="{xx:.1f}" y1="{gy0+gh}" x2="{xx:.1f}" y2="{gy0+gh+5}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.text(xx, gy0 + gh + 19, lbl, size=11.8, color=t.muted, anchor="middle")

    # Classical flat line at purity = 1.0
    y_one = map_y(1.0)
    c.add(f'<line x1="{gx0}" y1="{y_one:.1f}" x2="{gx0+gw}" y2="{y_one:.1f}" stroke="{t.subtle}" stroke-width="1.5" stroke-dasharray="6,4"/>')
    c.text(gx0 + gw - 4, y_one - 8, "Classical / LOCC gravity  (purity ≡ 1)", size=11.6, color=t.subtle, italic=True, anchor="end")

    # Unitary pairwise purity curve: 1 - 0.5 sin^2(phi/2)
    pts = [(map_x(2 * math.pi * k / 140.0), map_y(1.0 - 0.5 * math.sin(math.pi * k / 140.0) ** 2)) for k in range(141)]
    c.add(f'<path d="{c.polyline_path(pts)}" fill="none" stroke="{t.accent}" stroke-width="2.2"/>')

    # Marked points placed in 100% clean white space (zero curve overlap!)
    mx_b, my_b = map_x(math.pi), map_y(0.5)
    c.add(f'<circle cx="{mx_b:.1f}" cy="{my_b:.1f}" r="4.2" fill="{t.accent}"/>')
    c.add(f'<line x1="{mx_b:.1f}" y1="{my_b-7:.1f}" x2="{mx_b:.1f}" y2="{my_b-38:.1f}" stroke="{t.accent}" stroke-width="0.9"/>')
    c.text(mx_b, my_b - 44, "Maximal Bell entanglement (0.50)", size=11.6, color=t.accent, anchor="middle")

    bx_p, by_p = map_x(0.314), map_y(1.0 - 0.5 * math.sin(0.157) ** 2)
    c.add(f'<circle cx="{bx_p:.1f}" cy="{by_p:.1f}" r="4.2" fill="{t.contrast}"/>')
    c.add(f'<line x1="{bx_p:.1f}" y1="{by_p+6:.1f}" x2="{bx_p-2:.1f}" y2="{map_y(0.66):.1f}" stroke="{t.contrast}" stroke-width="1.0"/>')
    c.text(gx0 + 10, map_y(0.61), "Bose et al. benchmark", size=11.4, color=t.contrast)
    c.text(gx0 + 10, map_y(0.54), "Δθ_{grav} = 0.314 rad, purity 0.988", size=10.8, color=t.muted)

    c.text(gx0 + gw - 8, map_y(0.62), "Tr(`ρ`_{1}^{2}) = 1 − ½ sin^{2}(Δθ_{grav}/2)", size=11.8, color=t.accent, anchor="end")
    c.text(gx0 + gw / 2.0, gy0 + gh + 39, "Relative gravitational phase  Δθ_{grav}  (rad)", size=12.4, color=t.ink, anchor="middle")
    c.text(COL_R + 18, gy0 + gh / 2.0, "Reduced purity  Tr(`ρ`_{1}^{2})", size=12.4, color=t.ink, anchor="middle", rotate=-90)

    y = c.plate_caption(
        COL_R,
        gy0 + gh + 52,
        COL_W,
        2,
        "Predicted single-mass purity under unitary pairwise gravity `H`_{grav,pair} versus classical "
        "non-entangling gravity. Mean-field couplings are excluded independently by linearity and Bell no-signaling.",
    )

    y = c.section_head(COL_R, y + 10, COL_W, "Empirical benchmarks & falsifiers", "empirical")
    y = c.booktabs_table(
        COL_R,
        y - 4,
        COL_W,
        ["Experiment", "Observable", "Result from `F` = −`mc`^{2}∇`α`"],
        [
            ["COW neutron interferometry", "Δφ = −`m`^{2}`gAλ`/(2πℏ^{2})", "Exact phase-gradient match"],
            ["Cs fountain (Peters–Chung–Chu)", "δ`g`/`g` = 3 × 10^{−9}", "Exact gravitational chirp"],
            ["^{87}Rb free fall (Dobkowski)", "Δφ ∝ `T`_{fall}^{3}", "Exact cubic phase scaling"],
            ["1 mm optical clock (Bothwell)", "Δν/ν = `g`Δ`h`/`c`^{2}", "Direct lapse-gradient readout"],
            ["MICROSCOPE WEP (2022)", "η = (−1.5 ± 2.7)×10^{−15}", "Exact `m`_{g} = `m`_{i} (ℏ cancels)"],
            ["Gravity Probe B & LAGEOS", "Ω_{LT} frame dragging", "Vector curl ∇×`A`_{g}"],
        ],
        [0.37, 0.31, 0.32],
        row_h=25.0,
        font_size=12.4,
        accent_col=1,
    )

    y = c.summary_strip(
        COL_R,
        y + 2,
        COL_W,
        ["19 non-nuclear forces", "4 independent routes", "`m`_{g} ≡ `m`_{i}", "`S`_{CHSH} ≤ 2√2"],
        h=36.0,
        size=14.2,
    )

    y = c.prose(
        COL_R,
        y + 2,
        "**Falsifiers & open scope.** A calibrated coherent BMV null (Tr `ρ`_{1}^{2} ≡ 1) would "
        "refute unitary pairwise gravity; any differential redshift between ^{229m}Th nuclear "
        "and ^{87}Sr optical clocks down to 10^{−19} would refute universal −`mc`^{2}∇`α` coupling. "
        "The field equations determining (`α`, `W`, `A`_{g}), Newton's `G`, local position "
        "invariance, and radiative gravity are inputs here and derived in Papers II–III.",
        COL_W,
        size=14.2,
        lh=21.0,
    )

    c.page_footer(
        "On any prescribed metric, gravity and inertia arise as the exact same refraction of quantum phase along gradients of proper time.",
        "Luke Hutchison  /  Paper I: Spectral Gradient Mechanics  /  github.com/lukehutch/gr-qc",
        "Full 84 pp. · Medium 19 pp. · PRL 4 pp.  |  1,026 Python checks · 76 Lean 4 proofs (0 sorry)",
        "1 / 6",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "sgm_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
