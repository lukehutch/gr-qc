#!/usr/bin/env python3
"""Generate the 4:3 SVG infographic for Paper I: Spectral Gradient Mechanics."""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common" / "src"))

from infographic_kit import SVGCanvas, THEMES


def build() -> SVGCanvas:
    t = THEMES["cobalt"]
    c = SVGCanvas(t, "Paper I Infographic — Spectral Gradient Mechanics")
    c.background()

    # ── ZONE 1: HEADER ──────────────────────────────────────────────────────
    c.header(
        "GR–QC SERIES · PAPER I OF VI",
        "Spectral Gradient Mechanics",
        "Every force is a gradient of quantum wave frequency—and gravitational time dilation generates both gravity and inertia",
        [
            ("1,026", "Python Checks"),
            ("13 + 63", "Lean 4 (+shared)"),
            ("0 sorry", "Std. Axioms"),
        ],
    )

    # ── ZONE 2: PUZZLE & BREAKTHROUGH ───────────────────────────────────────
    c.puzzle_and_breakthrough(
        "The Open Puzzle Textbooks Miss",
        "Textbook quantum mechanics discards a particle's rest-mass frequency ω_{0} = mc^{2}/ℏ as an unobservable constant, treating gravity, inertia, electromagnetism, and spin forces with separate Hamiltonians. Yet General Relativity makes local clock rates vary with position via α(x) = dτ/dt = √(−g_{00}), turning ω_{0}α(x) into a spatially varying wave frequency.",
        "Paper I Breakthrough · One Universal Force Law",
        "F = −ℏ ∇ω|_{p}   ⇒   F_{grav} = −mc^{2} ∇α(x)   (m_{g} ≡ m_{i})",
        "ℏ cancels identically on a prescribed metric—gravity and Rindler inertia are the exact same clock-rate gradient",
        eq_size=19.2,
    )

    lw, rw = 758, 758
    rx = 34 + lw + 16

    # ── CARD 1 (Top-Left): Wavefront Refraction Diagram ─────────────────────
    y1 = c.card(34, 280, lw, 346, "1. How Time Dilation Pulls Matter Downward", badge="CORE MECHANISM")
    fx, fy, fw, fh = 54, 336, 416, 268
    c.add_def(
        """
    <radialGradient id="massWell" cx="50%" cy="100%" r="85%">
      <stop offset="0%" stop-color="#1E3A8A" stop-opacity="0.30"/>
      <stop offset="48%" stop-color="#3B82F6" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#EFF6FF" stop-opacity="0.02"/>
    </radialGradient>
    <clipPath id="wellClip"><rect x="54" y="336" width="416" height="268" rx="8"/></clipPath>
"""
    )
    c.add(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="8" fill="url(#massWell)" stroke="#CBD5E1" stroke-width="1"/>')
    c.add('<g clip-path="url(#wellClip)">')
    # Gravitating body arc at bottom (wider radius so label fits cleanly inside)
    c.add('<circle cx="262" cy="686" r="134" fill="#0F1D36" stroke="#1D4ED8" stroke-width="2.5"/>')
    c.text(262, 580, "Gravitating Mass M", size=12.0, color="#FFFFFF", weight=800, anchor="middle")
    c.text(262, 595, "slower clocks (α < 1)", size=10.5, color="#93C5FD", weight=600, anchor="middle")
    # Clock-rate iso-contours
    for r in (176, 224, 274):
        c.add(f'<circle cx="262" cy="686" r="{r}" fill="none" stroke="#60A5FA" stroke-width="1" stroke-dasharray="5,4" opacity="0.72"/>')
    c.text(458, 357, "faster clocks (α → 1)", size=10.3, color="#1E40AF", weight=600, anchor="end")
    c.text(458, 536, "α(r) = √(1 − R_{s}/r)", size=10.5, color="#1E40AF", weight=700, anchor="end")

    # Curving matter-wave ray from (82, 386) bending downward to (408, 496)
    ray_pts = []
    for k in range(36):
        u = k / 35.0
        px = 82 + 324 * u
        py = 386 + 108 * (u ** 1.85)
        ray_pts.append((px, py))
    c.add(f'<path d="{c.polyline_path(ray_pts)}" fill="none" stroke="{t.highlight}" stroke-width="3" marker-end="url(#arrowHighlight)"/>')
    for idx in range(9):
        u = 0.06 + idx * 0.105
        px = 82 + 324 * u
        py = 386 + 108 * (u ** 1.85)
        dx = 324.0
        dy = 108.0 * 1.85 * (u ** 0.85)
        norm = math.hypot(dx, dy)
        nx, ny = -dy / norm, dx / norm
        half = 25.0
        c.add(
            f'<line x1="{px-nx*half:.1f}" y1="{py-ny*half:.1f}" x2="{px+nx*half:.1f}" y2="{py+ny*half:.1f}" '
            f'stroke="{t.primary}" stroke-width="2.4" stroke-linecap="round" opacity="0.88"/>'
        )
    # Clean non-overlapping annotations
    c.text(68, 357, "Higher crest: faster ω = ω_{0}α", size=11.0, color=t.primary, weight=700)
    c.text(68, 444, "Lower crest: slower clock", size=11.0, color="#1E3A8A", weight=700)
    c.text(68, 460, "Wavefronts tilt inward", size=10.5, color=t.muted)
    # Clean white callout pill in bottom-left open space above mass
    c.add('<rect x="66" y="482" width="176" height="44" rx="6" fill="#FFFFFF" fill-opacity="0.92" stroke="#D97706" stroke-width="1"/>')
    c.text(154, 499, "Packet accelerates down", size=10.8, color=t.highlight, weight=800, anchor="middle")
    c.text(154, 517, "F = −mc^{2} ∇α", size=12.0, color=t.dark, family="serif", weight=700, anchor="middle")
    c.add('</g>')

    # Right sub-area of Card 1
    c.bullets(
        486, y1 + 6,
        [
            "**Refraction, not magic:** Just as light bends toward slower glass, a matter wave bends toward slower proper time (smaller α).",
            "**Exact Schwarzschild match:** Substituting α(r) = √(1 − R_{s}/r) gives the exact relativistic radial acceleration a = GM/(r^{2}α).",
            "**Why m_{g} = m_{i}:** An accelerating Rindler frame has clock gradient α = 1 + ax/c^{2}, producing inertial force F = −mc^{2}∇α = −ma from the **same** law.",
            "**ℏ cancels out:** Rest frequency scales as 1/ℏ while momentum scales as ℏ, recovering classical free fall directly from quantum phase.",
        ],
        288, size=12.0, line_height=16.6, gap=7,
    )

    # ── CARD 2 (Top-Right): 4 Routes -> Master Law -> 19 Forces ─────────────
    y2 = c.card(rx, 280, rw, 346, "2. Four Independent Derivations → All 19 Non-Nuclear Forces", badge="UNIFICATION")
    routes = [
        ("Route I", "Wave-packet phase & dispersion"),
        ("Route II", "Ehrenfest commutator [Ĥ, p̂]"),
        ("Route III", "WKB / Hamilton–Jacobi phase"),
        ("Route IV", "Action / Legendre transform"),
    ]
    ry = y2 + 4
    hub_x, hub_y = rx + 266, y2 + 114
    for idx, (rtag, rdesc) in enumerate(routes):
        by = ry + idx * 56
        c.add(f'<rect x="{rx+18}" y="{by}" width="188" height="45" rx="7" fill="{t.primary_soft}" stroke="{t.primary_mid}" stroke-width="1.1"/>')
        c.text(rx + 28, by + 18, rtag, size=10.5, color=t.primary, weight=800)
        c.text(rx + 28, by + 35, rdesc, size=11.0, color=t.ink)
        c.add(f'<path d="M {rx+206} {by+22.5} C {rx+230} {by+22.5}, {rx+236} {hub_y}, {hub_x-4} {hub_y}" fill="none" stroke="{t.primary}" stroke-width="1.7" marker-end="url(#arrowPrimary)"/>')

    c.add(f'<rect x="{hub_x}" y="{hub_y-44}" width="166" height="88" rx="10" fill="{t.dark}" stroke="{t.primary}" stroke-width="2"/>')
    c.text(hub_x + 83, hub_y - 16, "UNIVERSAL LAW", size=10.2, color="#93C5FD", weight=700, anchor="middle", letter_spacing=0.6)
    c.text(hub_x + 83, hub_y + 12, "F = −ℏ ∇ω", size=19.5, color="#FFFFFF", family="serif", weight=700, anchor="middle")
    c.text(hub_x + 83, hub_y + 31, "at fixed canonical p", size=10.5, color="#CBD5E1", anchor="middle")

    fams = [
        ("Gravity & Inertia (6)", "Newton, Schwarzschild, Rindler, frame-dragging", t.primary),
        ("Electromagnetism (5)", "Lorentz force + 1-line biquaternion Maxwell", t.secondary),
        ("Spin & Relativistic (5)", "Stern–Gerlach, Thomas ½, Darwin, spin–orbit", t.highlight),
        ("Phase & Optical (3)", "Aharonov–Bohm, Sagnac, Fermat optics", t.ok),
    ]
    fx_box = rx + 476
    for idx, (ftitle, fdesc, fcol) in enumerate(fams):
        by = ry + idx * 56
        c.add(f'<path d="M {hub_x+166} {hub_y} C {hub_x+190} {hub_y}, {fx_box-26} {by+22.5}, {fx_box-4} {by+22.5}" fill="none" stroke="{fcol}" stroke-width="1.6" marker-end="url(#arrowMuted)"/>')
        c.add(f'<rect x="{fx_box}" y="{by}" width="264" height="45" rx="7" fill="#FFFFFF" stroke="{fcol}" stroke-width="1.2"/>')
        c.add(f'<rect x="{fx_box}" y="{by}" width="5" height="45" rx="2.5" fill="{fcol}"/>')
        c.text(fx_box + 14, by + 18, ftitle, size=11.2, color=fcol, weight=800)
        c.text(fx_box + 14, by + 35, fdesc, size=10.7, color=t.muted)

    c.add(f'<rect x="{rx+18}" y="564" width="{rw-36}" height="48" rx="7" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    c.text_block(
        rx + 30, 583,
        "**Also in Paper I:** All four Maxwell equations compress into one biquaternion wave law (∇ − (i/c)∂_{t})(E + icB) = ρ/ε_{0} − μ_{0}c J, and exact box-truncation trace distance d_{tr} = √P_{tail} bounds finite-support wave packets.",
        rw - 60, size=11.6, line_height=16.0, color=t.ink,
    )

    # ── CARD 3 (Bottom-Left): Quantitative BMV Purity Graph ─────────────────
    y3 = c.card(34, 642, lw, 320, "3. Quantum Gravity Without Virtual Gravitons: BMV vs. Mean-Field", badge="QUANTITATIVE PLOT")
    gx0, gy0, gw, gh = 96, 712, 366, 196
    c.add(f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1"/>')

    def map_x(phi: float) -> float:
        return gx0 + (phi / (2 * math.pi)) * gw

    def map_y(pur: float) -> float:
        return gy0 + gh - ((pur - 0.42) / (1.06 - 0.42)) * gh

    for pval in (0.5, 0.75, 1.0):
        yy = map_y(pval)
        c.add(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-width="1"/>')
        c.text(gx0 - 8, yy + 4, f"{pval:.2f}", size=10.5, color=t.muted, anchor="end")
    for ph, lbl in [(0.0, "0"), (math.pi / 2, "π/2"), (math.pi, "π"), (1.5 * math.pi, "3π/2"), (2 * math.pi, "2π")]:
        xx = map_x(ph)
        c.add(f'<line x1="{xx:.1f}" y1="{gy0}" x2="{xx:.1f}" y2="{gy0+gh}" stroke="#E2E8F0" stroke-width="0.9"/>')
        c.text(xx, gy0 + gh + 16, lbl, size=10.5, color=t.muted, anchor="middle")

    c.text(gx0 + gw / 2, gy0 + gh + 34, "Gravitational Phase Δθ_{grav} (rad)", size=11.2, color=t.ink, weight=700, anchor="middle")
    c.text(52, gy0 + gh / 2, "Reduced Purity  Tr(ρ_{1}^{2})", size=11.2, color=t.ink, weight=700, anchor="middle", rotate=-90)

    y_one = map_y(1.0)
    c.add(f'<line x1="{gx0}" y1="{y_one:.1f}" x2="{gx0+gw}" y2="{y_one:.1f}" stroke="{t.subtle}" stroke-width="2.2" stroke-dasharray="7,4"/>')

    pts = [(map_x(2 * math.pi * k / 120.0), map_y(1.0 - 0.5 * math.sin(math.pi * k / 120.0) ** 2)) for k in range(121)]
    fill_pts = [(gx0, y_one)] + pts + [(gx0 + gw, y_one)]
    c.add(f'<path d="{c.polyline_path(fill_pts)} Z" fill="{t.primary}" opacity="0.10"/>')
    c.add(f'<path d="{c.polyline_path(pts)}" fill="none" stroke="{t.primary}" stroke-width="3"/>')

    # Clean non-overlapping markers & callouts
    mx, my = map_x(math.pi), map_y(0.5)
    c.add(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="5" fill="{t.primary}" stroke="#FFFFFF" stroke-width="1.5"/>')
    c.add(f'<rect x="{mx-84:.1f}" y="{my-48:.1f}" width="168" height="22" rx="4" fill="#FFFFFF" fill-opacity="0.90" stroke="{t.primary_mid}" stroke-width="0.8"/>')
    c.text(mx, my - 33, "Max Bell entanglement (0.50)", size=10.2, color=t.primary, weight=800, anchor="middle")

    bx_p, by_p = map_x(0.314), map_y(1.0 - 0.5 * math.sin(0.157) ** 2)
    c.add(f'<circle cx="{bx_p:.1f}" cy="{by_p:.1f}" r="4.5" fill="{t.highlight}" stroke="#FFFFFF" stroke-width="1.5"/>')
    c.add(f'<line x1="{bx_p:.1f}" y1="{by_p+5:.1f}" x2="{bx_p-6:.1f}" y2="{by_p+58:.1f}" stroke="{t.highlight}" stroke-width="1.2"/>')
    c.add(f'<rect x="{gx0+6}" y="{by_p+58:.1f}" width="128" height="32" rx="4" fill="#FFFFFF" fill-opacity="0.92" stroke="{t.highlight}" stroke-width="0.9"/>')
    c.text(gx0 + 70, by_p + 72, "Bose et al. benchmark", size=9.6, color=t.highlight, weight=800, anchor="middle")
    c.text(gx0 + 70, by_p + 85, "0.314 rad · purity 0.988", size=9.4, color=t.muted, anchor="middle")

    # Legend inside plot top-right
    c.add(f'<rect x="{gx0+168}" y="{gy0+8}" width="190" height="44" rx="5" fill="#FFFFFF" fill-opacity="0.94" stroke="#CBD5E1" stroke-width="0.8"/>')
    c.add(f'<line x1="{gx0+178}" y1="{gy0+22}" x2="{gx0+200}" y2="{gy0+22}" stroke="{t.primary}" stroke-width="2.6"/>')
    c.text(gx0 + 206, gy0 + 26, "Unitary pair gravity (Paper I)", size=10.1, color=t.ink, weight=700)
    c.add(f'<line x1="{gx0+178}" y1="{gy0+39}" x2="{gx0+200}" y2="{gy0+39}" stroke="{t.subtle}" stroke-width="2" stroke-dasharray="5,3"/>')
    c.text(gx0 + 206, gy0 + 43, "Classical gravity (zero entang.)", size=10.1, color=t.muted)

    c.bullets(
        482, y3 + 6,
        [
            "**No virtual gravitons needed:** Static & 1PN pairwise gravity acts unitarily on configuration space (just like Coulomb V(r)), entangling two superposed masses cleanly.",
            "**Nonlinear mean-field ruled out:** Both static Schrödinger–Newton and radiative mean-field gravity h_{ij}^{TT}[⟨T_{μν}⟩] trigger finite-time orthogonalization & **superluminal Bell signaling**.",
        ],
        292, size=11.9, line_height=16.6, gap=7,
    )
    c.add(f'<rect x="482" y="878" width="292" height="66" rx="7" fill="{t.danger_soft}" stroke="{t.danger}" stroke-width="1.1"/>')
    c.text(494, 898, "✗ EXCLUDED: MEAN-FIELD GRAVITY", size=11.0, color=t.danger, weight=800)
    c.text_block(
        494, 914,
        "State-dependent G_{μν} = κ⟨T_{μν}⟩ breaks linearity and allows faster-than-light signaling.",
        268, size=11.0, line_height=14.8, color="#881337",
    )

    # ── CARD 4 (Bottom-Right): Precision Benchmark Table ────────────────────
    y4 = c.card(rx, 642, rw, 320, "4. Exact Match Across Precision Quantum & Relativistic Tests", badge="EMPIRICAL RECORD")
    rows = [
        ("COW Neutron Interferometry", "Δφ = −m^{2}gAλ/(2πℏ^{2})", "Exact match (phase from −mc^{2}∇α)", t.primary),
        ("Cs Fountain (Peters–Chung–Chu)", "δg/g = 3 × 10^{−9}", "Exact phase-gradient agreement", t.primary),
        ("^{87}Rb Cubic Phase (Dobkowski)", "Δφ ∝ T_{fall}^{3}", "Exact free-fall chirp derivation", t.secondary),
        ("1 mm Optical Clock (Bothwell)", "Δν/ν = gΔh/c^{2}", "Direct clock-rate gradient readout", t.secondary),
        ("MICROSCOPE WEP (2022)", "η = (−1.5 ± 2.7)×10^{−15}", "Exact m_{g} = m_{i} (ℏ cancels)", t.ok),
        ("Gravity Probe B & LAGEOS", "Ω_{LT} frame dragging", "Vector gravitomagnetic curl ∇×A_{g}", t.highlight),
    ]
    ty = y4 + 2
    for idx, (exp, pred, note, col) in enumerate(rows):
        bg = "#F8FAFC" if idx % 2 == 0 else "#FFFFFF"
        c.add(f'<rect x="{rx+18}" y="{ty}" width="{rw-36}" height="38" rx="5" fill="{bg}" stroke="#E2E8F0" stroke-width="0.8"/>')
        c.add(f'<circle cx="{rx+31}" cy="{ty+19}" r="4" fill="{col}"/>')
        c.text(rx + 43, ty + 23, exp, size=11.7, color=t.ink, weight=700)
        c.text(rx + 276, ty + 23, pred, size=12.1, color=col, family="serif", weight=700)
        c.text(rx + 468, ty + 23, note, size=11.2, color=t.muted)
        ty += 42

    # ── ZONE 4: FALSIFIERS & OPEN BOUNDARIES ────────────────────────────────
    c.bottom_falsifiers(
        [
            (
                "Falsifier 1 · Quantum Gravity",
                "BMV Superposition Interferometry",
                "A calibrated coherent null (Tr ρ_{1}^{2} ≡ 1) refutes unitary pair gravity H_{grav,pair}; positive entanglement rules out classical-quantum gravity.",
            ),
            (
                "Falsifier 2 · Equivalence Principle",
                "^{229m}Th Nuclear vs. ^{87}Sr Optical Clocks",
                "Predicts zero differential gravitational redshift down to 10^{−19}; any composition-dependent clock shift falsifies universal −mc^{2}∇α coupling.",
            ),
            (
                "Falsifier 3 · Nonlinear Collapse",
                "No Mean-Field / Self-Gravity Heating",
                "Excludes deterministic Schrödinger–Newton & radiative mean-field collapse via exact unitarity and Bell no-signaling (S_{CHSH} ≤ 2√2).",
            ),
        ],
        "Metric/field equations fixing (α, W, A_{g}), G, LPI, EM source laws, and dynamical gravitational radiation are taken as inputs here—and derived in Papers II–III.",
    )

    c.footer(
        "Luke Hutchison · github.com/lukehutch/gr-qc/tree/main/01_spectral_gradient_mechanics",
        "Editions: Full (84 pp.) · Medium (19 pp.) · PRL (4 pp.)  |  1,026 Python Checks · 76 Lean 4 Proofs (0 sorry)",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "sgm_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
