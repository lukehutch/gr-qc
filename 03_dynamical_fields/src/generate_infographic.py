#!/usr/bin/env python3
"""Generate the 4:3 SVG infographic for Paper III: Dynamical Field Equations."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common" / "src"))

from infographic_kit import SVGCanvas, THEMES


def build() -> SVGCanvas:
    t = THEMES["teal"]
    c = SVGCanvas(t, "Paper III Infographic — Dynamical Field Equations from Vacuum Bandwidth")
    c.background()

    # ── ZONE 1: HEADER ──────────────────────────────────────────────────────
    c.header(
        "GR–QC SERIES · PAPER III OF VI",
        "Dynamical Field Equations from Vacuum Bandwidth",
        "Deriving nonlinear Einstein gravity & coupled Maxwell electrodynamics from a Planck-scale vacuum information capacity limit",
        [
            ("751", "Python Checks"),
            ("89 + 156", "Lean 4 (+shared)"),
            ("0 sorry", "Std. Axioms"),
        ],
    )

    # ── ZONE 2: PUZZLE & BREAKTHROUGH ───────────────────────────────────────
    c.puzzle_and_breakthrough(
        "The Open Puzzle Textbooks Miss",
        "Papers I–II took curved spacetime and EM fields as prescribed backgrounds. Trying to make gravity from a pure scalar clock rate α(x) fails fivefold across relativistic tests (light bending, shadows, GWs), while saying 'time dilation causes gravity' sounds circular unless micro- and macro-scales separate cleanly.",
        "Paper III Breakthrough · Three Bandwidth Axioms → Einstein's Equations",
        "η = 1/(4ℓ_{P}^{2})  +  Null Horizon Balance  +  ∇^{μ}T_{μν} = 0   ⇒   G_{μν} + Λg_{μν} = (8πG/c^{4})T_{μν}",
        "Resolves 'time dilation causes gravity' into an acyclic two-scale hierarchy (ℓ_{P} ≪ λ̄_{C}) with zero scalar-lapse failure",
        eq_size=15.8,
    )

    lw, rw = 758, 758
    rx = 34 + lw + 16

    # ── CARD 1 (Top-Left): Acyclic Two-Scale Hierarchy & Ruler Contraction ──
    y1 = c.card(34, 280, lw, 346, "1. Acyclic Two-Scale Hierarchy & Einstein's 1911→1915 Factor of Two", badge="NON-CIRCULAR BRIDGE")

    # Left-to-right 3-stage acyclic diagram (y = y1+6 .. y1+152)
    b1x, b2x, b3x = 54, 294, 548
    by = y1 + 10
    bh = 136
    # Box 1: UV Planck Bandwidth
    c.add(f'<rect x="{b1x}" y="{by}" width="206" height="{bh}" rx="9" fill="{t.primary_soft}" stroke="{t.primary}" stroke-width="1.5"/>')
    c.text(b1x + 103, by + 22, "UV · PLANCK SCALE (ℓ_{P})", size=10.3, color=t.primary, weight=800, anchor="middle")
    c.text(b1x + 103, by + 40, "Vacuum Bandwidth Axioms", size=11.5, color=t.ink, weight=800, anchor="middle")
    c.bullets(
        b1x + 12, by + 62,
        [
            "Capacity η = 1/(4ℓ_{P}^{2})",
            "Lossless null-horizon flux",
            "Local ∇^{μ}T_{μν} = 0",
        ],
        186, size=10.8, line_height=15.0, gap=4, bullet_color=t.primary,
    )
    # Arrow 1 -> 2
    c.add(f'<line x1="{b1x+206}" y1="{by+68}" x2="{b2x-4}" y2="{by+68}" stroke="{t.primary}" stroke-width="2.2" marker-end="url(#arrowPrimary)"/>')
    c.text(b1x + 223, by + 58, "fixes", size=9.8, color=t.primary, weight=700, anchor="middle")

    # Box 2: Metric Geometry
    c.add(f'<rect x="{b2x}" y="{by}" width="218" height="{bh}" rx="9" fill="{t.dark}" stroke="{t.primary_mid}" stroke-width="1.8"/>')
    c.text(b2x + 109, by + 24, "NONLINEAR METRIC g_{μν}", size=10.3, color="#5EEAD4", weight=800, anchor="middle")
    c.text(b2x + 109, by + 56, "G_{μν} + Λg_{μν} = κT_{μν}", size=15.5, color="#FFFFFF", family="serif", weight=700, anchor="middle")
    c.text(b2x + 109, by + 84, "Lovelock 4D unique tensor", size=10.8, color="#CBD5E1", anchor="middle")
    c.text(b2x + 109, by + 103, "Sets α(x), W(x), A_{g}(x)", size=10.8, color="#CBD5E1", anchor="middle")
    c.text(b2x + 109, by + 122, "Pure +/× spin-2 TT waves", size=10.5, color="#5EEAD4", weight=700, anchor="middle")
    # Arrow 2 -> 3
    c.add(f'<line x1="{b2x+218}" y1="{by+68}" x2="{b3x-4}" y2="{by+68}" stroke="{t.secondary}" stroke-width="2.2" marker-end="url(#arrowSecondary)"/>')
    c.text(b2x + 235, by + 58, "steers", size=9.8, color=t.secondary, weight=700, anchor="middle")

    # Box 3: IR Matter Scale
    c.add(f'<rect x="{b3x}" y="{by}" width="224" height="{bh}" rx="9" fill="{t.secondary_soft}" stroke="{t.secondary}" stroke-width="1.5"/>')
    c.text(b3x + 112, by + 22, "IR · COMPTON SCALE (λ̄_{C})", size=10.3, color=t.secondary, weight=800, anchor="middle")
    c.text(b3x + 112, by + 40, "Matter Waves & Clocks", size=11.5, color=t.ink, weight=800, anchor="middle")
    c.bullets(
        b3x + 12, by + 62,
        [
            "Refraction F = −mc^{2}∇α",
            "Bohr rulers contract ∝ 1/W",
            "Local light speed v_{loc} ≡ c",
        ],
        204, size=10.8, line_height=15.0, gap=4, bullet_color=t.secondary,
    )

    # Bottom explanation box: Einstein 1911 vs 1915 factor of 2 + Plebanski optics
    c.add(f'<rect x="54" y="{y1+164}" width="720" height="110" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    c.bullets(
        68, y1 + 186,
        [
            "**Why Einstein 1911 got half (0.875″) & GR 1915 doubled it (1.75″):** Solving curved Schrödinger/Gauss atoms proves Bohr radii shrink as a_{B,coord} = a_{B}/W. Setting W = 1 (1911) already gives Z = Z_{0} and 0.875″; GR's exact ruler contraction **W_{Schw} = 4/(1+α)^{2}** doubles deflection to 1.75″ via optical index n = W/α.",
            "**Exact zero classical birefringence:** Plebański's constitutive map obeys ε^{ij}/ε_{0} ≡ μ^{ij}/μ_{0} identically—ruling out O(λ^{0}) gravitational polarization splitting while preserving post-eikonal spin-Hall & QED effects.",
        ],
        692, size=11.6, line_height=16.2, gap=6,
    )

    # ── CARD 2 (Top-Right): Quantitative Black-Hole Shadow & Double-Counting Chart
    y2 = c.card(rx, 280, rw, 346, "2. Strong-Field Shadows & Excluding Scalar / Double-Counting Rivals", badge="QUANTITATIVE CHART")

    # Horizontal bar chart of critical impact parameter b_crit / r_g (scale 4.5 to 6.5 -> cleanly highlight differences!)
    cx0, cy0, cw, ch = rx + 216, y2 + 12, 488, 148
    c.add(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1"/>')

    def bar_x(val: float) -> float:
        return cx0 + ((val - 4.4) / (6.4 - 4.4)) * cw

    for tick in (4.5, 5.0, 5.5, 6.0):
        xx = bar_x(tick)
        c.add(f'<line x1="{xx:.1f}" y1="{cy0}" x2="{xx:.1f}" y2="{cy0+ch}" stroke="#E2E8F0" stroke-width="1"/>')
        c.text(xx, cy0 + ch + 14, f"{tick:.1f} r_{{g}}", size=10.0, color=t.muted, anchor="middle")
    x_gr = bar_x(5.196)
    c.add(f'<line x1="{x_gr:.1f}" y1="{cy0}" x2="{x_gr:.1f}" y2="{cy0+ch}" stroke="{t.primary}" stroke-width="1.6" stroke-dasharray="5,3"/>')

    bars = [
        ("Vacuum Bandwidth / GR", 5.196, "3√3 = 5.196 r_{g}  (ISCO 6.0 r_{g})", t.primary),
        ("Puthoff PV (exponential)", 5.437, "2e = 5.437 r_{g}  (+4.6%, wormhole)", t.highlight),
        ("Scalar K = α^{−2} model", 5.545, "5.545 r_{g}  (+6.7%, fails 2PN)", "#D97706"),
        ("Double-counted metric", 6.20, "+50–72% deflection, 4× GW power ✗", t.danger),
    ]
    for idx, (lbl, val, note, col) in enumerate(bars):
        by_r = cy0 + 10 + idx * 34
        c.text(cx0 - 10, by_r + 16, lbl, size=10.8, color=t.ink, weight=700, anchor="end")
        bw_val = bar_x(val) - cx0
        c.add(f'<rect x="{cx0}" y="{by_r+2}" width="{bw_val:.1f}" height="20" rx="4" fill="{col}" opacity="0.88"/>')
        if val < 5.7:
            c.text(cx0 + bw_val + 8, by_r + 16, note, size=10.3, color=col, weight=700)
        else:
            c.text(cx0 + 10, by_r + 16, note, size=10.3, color="#FFFFFF", weight=800)

    c.text(cx0 + cw / 2, cy0 + ch + 29, "Black-Hole Shadow Critical Impact Parameter  b_{crit} / r_{g}", size=10.8, color=t.ink, weight=700, anchor="middle")

    # Bottom bullets inside Card 2
    c.bullets(
        rx + 20, y2 + 206,
        [
            "**Fivefold scalar-lapse failure:** Pure α(x) gravity without spatial metric W(x) & spin-2 TT modes fails light bending, Shapiro delay, Mercury perihelion, black-hole shadows, and gravitational waves.",
            "**Spatial-curvature double-counting excluded:** Treating curved metric & refractive index simultaneously overshoots deflections by +50–72% and GW quadrupole power by 4×—exact flat-coordinate duality holds **instead of** summing both.",
        ],
        720, size=11.7, line_height=16.3, gap=6,
    )

    # ── CARD 3 (Bottom-Left): Vacuum Energy Decoupling vs Casimir + Kugelblitz
    y3 = c.card(34, 642, lw, 320, "3. Vacuum Energy Decoupling, Casimir Weight & Kugelblitz Floor", badge="COSMOLOGICAL CONSTANT")

    # Left box: Bulk Vacuum vs Casimir
    c.add(f'<rect x="54" y="{y3+8}" width="352" height="238" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    # Top half: Uniform Vacuum
    c.add(f'<rect x="66" y="{y3+16}" width="328" height="106" rx="7" fill="{t.primary_soft}" stroke="{t.primary}" stroke-width="1.2"/>')
    c.text(78, y3 + 35, "UNIFORM QUANTUM VACUUM  (T^{vac}_{μν} = −ρ_{vac} g_{μν})", size=10.2, color=t.primary, weight=800)
    c.text(78, y3 + 55, "Null-horizon flux:  T^{vac}_{μν} k^{μ} k^{ν} ≡ 0   (k^{2} = 0)", size=11.2, color=t.dark, family="serif", weight=700)
    c.text_block(
        78, y3 + 73,
        "Decouples identically from local horizons & TT GWs (T^{vac}_{μν}h^{μν,TT} ≡ 0), removing the naive 10^{122} ΔΛ shift; Λ enters only as an integration constant.",
        304, size=10.4, line_height=14.0, color=t.muted,
    )
    # Bottom half: Confined Casimir Cavity
    c.add(f'<rect x="66" y="{y3+130}" width="328" height="106" rx="7" fill="{t.highlight_soft}" stroke="{t.highlight}" stroke-width="1.2"/>')
    c.text(78, y3 + 149, "CONFINED CASIMIR CAVITY  (ANISOTROPIC STRESS)", size=10.2, color=t.highlight, weight=800)
    c.text(78, y3 + 169, "Null flux: 4ρ_{Cas}cos^{2}θ ≠ 0  ·  Weight = E_{Cas}/c^{2}", size=11.0, color=t.dark, family="serif", weight=700)
    c.text_block(
        78, y3 + 187,
        "Boundary plates break Lorentz invariance, restoring exact 1× isotropic WEP weight & +2ρ_{Cas}h_{+} GW coupling (testable in Archimedes cavity balances).",
        304, size=10.4, line_height=14.0, color=t.muted,
    )

    # Right box: Minimal Kugelblitz Floor & Unwarped Proper Planck Cell
    kx, ky, kw, kh = 420, y3 + 8, 354, 238
    c.add(f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="8" fill="#FFFFFF" stroke="{t.secondary}" stroke-width="1.3"/>')
    c.text(kx + 16, ky + 24, "MINIMAL PLANCK KUGELBLITZ FLOOR", size=11.0, color=t.secondary, weight=800)
    # Crisp minimal black-hole circle visual
    c.add(f'<circle cx="{kx+84}" cy="{ky+102}" r="46" fill="{t.dark}" stroke="{t.primary_mid}" stroke-width="2.5"/>')
    c.add(f'<circle cx="{kx+84}" cy="{ky+102}" r="58" fill="none" stroke="{t.secondary}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    c.text(kx + 84, ky + 98, "R_{s,min} = √2 ℓ_{P}", size=10.8, color="#FFFFFF", weight=800, anchor="middle")
    c.text(kx + 84, ky + 115, "S_{min} = 2π k_{B}", size=10.2, color="#5EEAD4", weight=700, anchor="middle")
    # Specs next to circle
    c.bullets(
        kx + 154, ky + 56,
        [
            "**Mass floor:** m_{min} = m_{P}/√2 (Compton meets horizon).",
            "**Proper LPI:** W_{Planck,prop} ≡ 1 keeps local Planck cells invariant outside horizons.",
            "**Self-dual spin tower:** Unifies spin-½, 1, 2 via biquaternionic gravity.",
        ],
        190, size=11.0, line_height=15.4, gap=7, bullet_color=t.secondary,
    )
    c.add(f'<rect x="{kx+14}" y="{ky+188}" width="{kw-28}" height="38" rx="5" fill="{t.secondary_soft}"/>')
    c.text(kx + kw / 2, ky + 211, "Seeds Paper IV's 7 Planck-to-Hubble laws & Paper VI's portal", size=10.8, color=t.secondary, weight=700, anchor="middle")

    # ── CARD 4 (Bottom-Right): Exhaustive Radiative Graviton Trichotomy ─────
    y4 = c.card(rx, 642, rw, 320, "4. Exhaustive Radiative Graviton Trichotomy (Propagating GWs)", badge="QUANTUM GRAVITY MAP")

    branches = [
        (
            "BRANCH 0 · MEAN-FIELD CLASSICAL",
            "h_{ij}^{TT}[⟨T_{μν}⟩]  (deterministic)",
            "✗ EXCLUDED",
            t.danger, t.danger_soft,
            "Breaks quantum linearity; allows superluminal Bell signaling & finite-time collapse.",
        ),
        (
            "BRANCH I · UNITARY QUANTUM TT EFT",
            "Linearized spin-2 +/× gravitons",
            "✓ VIABLE (BMV > 0)",
            t.primary, t.primary_soft,
            "Produces coherent BMV entanglement (Tr ρ_{1}^{2} < 1) with near-zero spontaneous diffusion D_{diff} ≈ 0.",
        ),
        (
            "BRANCH II · STOCHASTIC CQ GRAVITY",
            "Classical metric + mandatory noise",
            "SQUEEZED 15–25 DECADES",
            t.highlight, t.highlight_soft,
            "Zero BMV entanglement; exact causality forces 4 D_{diff} D_{dec} ≥ ℏ^{2}—already tightly boxed in by lab noise bounds.",
        ),
    ]
    by_t = y4 + 8
    for btitle, bsub, bstat, bcol, bsft, bdesc in branches:
        c.add(f'<rect x="{rx+18}" y="{by_t}" width="{rw-36}" height="73" rx="8" fill="{bsft}" stroke="{bcol}" stroke-width="1.3"/>')
        c.add(f'<rect x="{rx+18}" y="{by_t}" width="6" height="73" rx="3" fill="{bcol}"/>')
        c.text(rx + 34, by_t + 20, btitle, size=11.0, color=bcol, weight=800)
        c.text(rx + 298, by_t + 20, bsub, size=11.2, color=t.ink, family="serif", weight=700)
        # Status pill on right
        c.add(f'<rect x="{rx+rw-198}" y="{by_t+8}" width="172" height="20" rx="10" fill="#FFFFFF" stroke="{bcol}" stroke-width="0.9"/>')
        c.text(rx + rw - 112, by_t + 21.5, bstat, size=9.6, color=bcol, weight=800, anchor="middle")
        c.text_block(rx + 34, by_t + 40, bdesc, rw - 72, size=11.4, line_height=15.4, color=t.ink)
        by_t += 82

    # ── ZONE 4: FALSIFIERS & OPEN BOUNDARIES ────────────────────────────────
    c.bottom_falsifiers(
        [
            (
                "Falsifier 1 · Optics & Shadows",
                "Zero Birefringence & 5.196 r_{g} Shadow",
                "Any classical O(λ^{0}) gravitational polarization splitting (Δc_{pol}/c ≠ 0) or ngEHT/BHEX shadow excess ≳ 4.6% refutes vacuum-bandwidth optics.",
            ),
            (
                "Falsifier 2 · Vacuum & Polarizations",
                "Casimir Weight & Zero Breathing GWs",
                "Predicts 1× E_{Cas}/c^{2} isotropic weight in Archimedes balances & strictly zero scalar breathing GW polarizations (h_{b} = 0) in LVK / ET / PTAs.",
            ),
            (
                "Falsifier 3 · Quantum Gravity",
                "BMV vs. Stochastic Noise Floor",
                "Separates Branch I (coherent BMV entanglement) from Branch II (4 D_{diff} D_{dec} ≥ ℏ^{2}) while deductively excluding Branch 0 mean-field gravity.",
            ),
        ],
        "Microscopic UV counting of e^{A/(4ℓ_P²)} microstates (Axiom B1), the numerical value of Λ, and non-perturbative UV graviton loops remain open UV inputs.",
    )

    c.footer(
        "Luke Hutchison · github.com/lukehutch/gr-qc/tree/main/03_dynamical_fields",
        "Editions: Full (73 pp.) · Medium (18 pp.) · PRL (4 pp.)  |  751 Python Checks · 245 Lean 4 Proofs (0 sorry)",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "dynamical_fields_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
