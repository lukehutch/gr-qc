#!/usr/bin/env python3
"""Generate the 4:3 SVG infographic for Paper IV: Planck to Hubble."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common" / "src"))

from infographic_kit import SVGCanvas, THEMES


def build() -> SVGCanvas:
    t = THEMES["teal"]
    c = SVGCanvas(t, "Paper IV Infographic — Planck to Hubble")
    c.background()

    # ── ZONE 1: HEADER ──────────────────────────────────────────────────────
    c.header(
        "GR–QC SERIES · PAPER IV OF VI",
        "Planck to Hubble: Horizons, Gauss's Law, and Cosmology",
        "Bridging 61 orders of magnitude unconditionally—from the 2ℓ_{P} stretched horizon to flat-space temporal-acceleration cosmology",
        [
            ("645", "Python Checks"),
            ("62 + 245", "Lean 4 (+shared)"),
            ("0 sorry", "Std. Axioms"),
        ],
    )

    # ── ZONE 2: PUZZLE & BREAKTHROUGH ───────────────────────────────────────
    c.puzzle_and_breakthrough(
        "The Open Puzzle Textbooks Miss",
        "Jacobson's 1995 horizon-thermodynamic Einstein derivation relied on an unproved shear-free null-congruence assumption; cosmic holographic cutoffs (CKN) appeared to conflict with 14 TeV LHC collisions; and precision cosmology faces an unresolved Hubble tension requiring strict separation between unconditional theorems and conditional hypotheses.",
        "Paper IV Breakthrough · Seven Parameter-Free Horizon Laws",
        "T_{GH} S_{min} = ℏH   ·   P_{H} = L_{P}/2   ·   χ_{cosmo} = 3/4   ·   β_{PPN} = 1",
        "Unifies Gauss's law, Komar flux, and Bekenstein saturation across 61 decades—closing Einstein's equations without shear-free assumptions",
        eq_size=17.6,
    )

    lw, rw = 758, 758
    rx = 34 + lw + 16

    # ── CARD 1 (Top-Left): 61-Decade Log Scale Ladder ───────────────────────
    y1 = c.card(34, 280, lw, 346, "1. The 61-Decade Holographic Ladder & CKN–LHC Reconciliation", badge="LOGARITHMIC SCALE")

    # Draw horizontal logarithmic ruler from 10^-35 m to 10^+26 m (61 decades!)
    lx0, lx1, ly = 72, 744, y1 + 106
    c.add(f'<rect x="54" y="{y1+8}" width="720" height="178" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    # Main gradient axis bar
    c.add_def(
        """
    <linearGradient id="scaleBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0F1D36"/>
      <stop offset="33%" stop-color="#0F766E"/>
      <stop offset="66%" stop-color="#0369A1"/>
      <stop offset="100%" stop-color="#C2410C"/>
    </linearGradient>
"""
    )
    c.add(f'<rect x="{lx0}" y="{ly-5}" width="{lx1-lx0}" height="10" rx="5" fill="url(#scaleBar)"/>')

    # Equal 20.31-decade step arcs (N_holo^{1/2} = 2.027e20)
    rungs = [
        (0.0, "ℓ_{P} = 1.62×10^{−35} m", "Planck Cell", "N_{holo}^{0} · S_{min} = 2πk_{B}", "#0F1D36"),
        (1 / 3, "r̊_{e} = 3.28×10^{−15} m", "Electron / Nuclear", "N_{holo}^{1/2} · λ̄_{C,e} = 386 fm", t.primary),
        (2 / 3, "R_{K} = 664 km", "Kepler Rounding", "N_{holo}^{1} · asteroid sphere", t.secondary),
        (1.0, "R_{H}* = 1.35×10^{26} m", "Hubble Horizon", "N_{holo}^{3/2} · 10^{80} particles", t.highlight),
    ]
    for idx, (frac, val, name, sub, col) in enumerate(rungs):
        px = lx0 + frac * (lx1 - lx0)
        c.add(f'<circle cx="{px:.1f}" cy="{ly}" r="8" fill="#FFFFFF" stroke="{col}" stroke-width="3"/>')
        c.add(f'<circle cx="{px:.1f}" cy="{ly}" r="3.5" fill="{col}"/>')
        anchor = "start" if idx == 0 else ("end" if idx == 3 else "middle")
        tx = px - 4 if idx == 0 else (px + 4 if idx == 3 else px)
        c.text(tx, ly - 56, name, size=11.4, color=col, weight=800, anchor=anchor)
        c.text(tx, ly - 39, val, size=10.6, color=t.ink, weight=700, anchor=anchor)
        c.text(tx, ly + 28, sub, size=10.2, color=t.muted, weight=600, anchor=anchor)
        # Draw step bracket arrows between consecutive rungs
        if idx < 3:
            nx = lx0 + (frac + 1 / 3) * (lx1 - lx0)
            mid = (px + nx) / 2
            c.add(f'<path d="M {px+14:.1f} {ly-15} Q {mid:.1f} {ly-32} {nx-14:.1f} {ly-15}" fill="none" stroke="{t.subtle}" stroke-width="1.2" stroke-dasharray="3,2"/>')
            c.text(mid, ly - 24, "× 2.03×10^{20}", size=9.4, color=t.subtle, weight=700, anchor="middle")

    c.text(414, ly + 56, "Total Span: 60.92 Decades  =  3 Equal Steps of N_{holo}^{1/2}  (10^{40} force ratio · 10^{80} baryons · 10^{122} horizon entropy)", size=10.8, color=t.dark, weight=700, anchor="middle")

    # Bottom explanation inside Card 1
    c.bullets(
        56, y1 + 204,
        [
            "**Unconditional 7 horizon laws:** Directly link the minimal Planck cell (R_{s,min} = √2 ℓ_{P}) to the Hubble horizon via T_{GH}S_{min} = ℏH, Planck power P_{H} = L_{P}/2, and potential census χ_{cosmo} = 3/4 at constant G (Ġ = 0).",
            "**CKN–LHC paradox resolved:** Proving multiscale Hölder subadditivity shows cosmic holographic bounds never block local 14 TeV collider physics—only uniform cosmic-volume excitations are capped.",
        ],
        716, size=11.8, line_height=16.5, gap=6,
    )

    # ── CARD 2 (Top-Right): Discrete Cell Relay & MVEH Closure ──────────────
    y2 = c.card(rx, 280, rw, 346, "2. Discrete Cell Relay (β_{PPN} = 1) & Shear-Free Closure (MVEH)", badge="EXACT UNIQUENESS")

    # Left sub-panel: 4 relay profiles comparison
    c.add(f'<rect x="{rx+18}" y="{y2+8}" width="352" height="270" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    c.text(rx + 32, y2 + 29, "DISCRETE PLANCK CELL-RELAY SELECTION", size=10.8, color=t.primary, weight=800)
    c.text(rx + 32, y2 + 46, "Testing 4 radial area-relay profiles against Cassini/LLR:", size=10.8, color=t.muted)
    profs = [
        ("Profile 1 (k=1 · Schwarzschild)", "β_{PPN} = 1.000", "✓ SELECTED", t.ok, t.ok_soft),
        ("Profile 2 (linear isotropic)", "β_{PPN} = 0.500", "✗ >3,000× out", t.danger, t.danger_soft),
        ("Profile 3 (exponential PV)", "β_{PPN} = 1.167", "✗ >3,000× out", t.danger, t.danger_soft),
        ("Profile 4 (uncontracted flat)", "β_{PPN} = 0.000", "✗ >3,000× out", t.danger, t.danger_soft),
    ]
    py = y2 + 58
    for pname, pval, pstat, pcol, psft in profs:
        c.add(f'<rect x="{rx+30}" y="{py}" width="328" height="36" rx="6" fill="{psft}" stroke="{pcol}" stroke-opacity="0.45" stroke-width="1"/>')
        c.text(rx + 38, py + 22, pname, size=10.0, color=t.ink, weight=700)
        c.text(rx + 196, py + 22, pval, size=10.2, color=pcol, family="serif", weight=700)
        c.text(rx + 350, py + 22, pstat, size=9.6, color=pcol, weight=800, anchor="end")
        py += 43
    c.text_block(
        rx + 32, y2 + 240,
        "**Stretched horizon:** Exact quartic root enclosure (Lean 4 + 220-digit mpmath) fixes cell area 4ℓ_{P}^{2} & stretched horizon at 2ℓ_{P}.",
        326, size=10.8, line_height=14.8, color=t.ink,
    )

    # Right sub-panel: Closing Jacobson's Shear-Free Loophole (MVEH)
    mx0 = rx + 386
    c.add(f'<rect x="{mx0}" y="{y2+8}" width="354" height="270" rx="8" fill="#FFFFFF" stroke="{t.secondary}" stroke-width="1.3"/>')
    c.text(mx0 + 16, y2 + 29, "CLOSING JACOBSON'S SHEAR-FREE LOOPHOLE", size=10.8, color=t.secondary, weight=800)
    # Causal diamond schematic
    dx_c, dy_c = mx0 + 177, y2 + 106
    c.add(f'<polygon points="{dx_c},{dy_c-54} {dx_c+82},{dy_c} {dx_c},{dy_c+54} {dx_c-82},{dy_c}" fill="{t.secondary_soft}" stroke="{t.secondary}" stroke-width="1.8"/>')
    c.add(f'<ellipse cx="{dx_c}" cy="{dy_c}" rx="82" ry="17" fill="{t.primary}" fill-opacity="0.16" stroke="{t.primary}" stroke-width="1.4"/>')
    c.text(dx_c, dy_c + 4, "Fixed-V 3-ball B_{ℓ}", size=10.2, color=t.dark, weight=800, anchor="middle")
    c.text(dx_c, dy_c - 61, "Causal diamond equilibrium (MVEH)", size=10.2, color=t.secondary, weight=700, anchor="middle")
    c.bullets(
        mx0 + 14, y2 + 184,
        [
            "**Quadruple cancellation:** k_{B}, ℏ, ℓ^{4}, and 4π/15 cancel identically to yield G_{μν} + Λg_{μν} = (8πG/c^{4})T_{μν} with **zero** shear-free null assumption.",
            "**Finite-patch Sachs–Fubini:** Bounds null-patch remainder cleanly at O(λ_{0}^{4} L_{curv}^{−4} A_{P}).",
        ],
        326, size=11.0, line_height=15.0, gap=6, bullet_color=t.secondary,
    )

    # ── CARD 3 (Bottom-Left): I_T vs I_S Cosmology & Logical Reversibility ──
    y3 = c.card(34, 642, lw, 320, "3. Flat-Space Cosmology (I_{T} vs. I_{S}) & Radiative Reversibility", badge="COSMOLOGY & THERMO")

    # Side-by-side I_T vs I_S boxes
    c.add(f'<rect x="54" y="{y3+8}" width="350" height="150" rx="8" fill="{t.primary_soft}" stroke="{t.primary}" stroke-width="1.3"/>')
    c.text(68, y3 + 29, "TEMPORAL ACCELERATION (I_{T})", size=11.0, color=t.primary, weight=800)
    c.bullets(
        68, y3 + 50,
        [
            "Flat static space + accelerating global clock rate (Weyl-equivalent to flat FLRW on k = 0).",
            "Remaps the Big Bang to a regular **clock-rate zero** while preserving Etherington D_{L} = (1+z)^{2}D_{A} & Ξ_{0} = 1.",
            "Strictly isentropic CMB redshift (Ṡ_{γ} ≡ 0).",
        ],
        324, size=11.2, line_height=15.4, gap=5, bullet_color=t.primary,
    )

    c.add(f'<rect x="422" y="{y3+8}" width="352" height="150" rx="8" fill="{t.secondary_soft}" stroke="{t.secondary}" stroke-width="1.3"/>')
    c.text(436, y3 + 29, "EXACT OBSERVATIONAL BOUNDARY (I_{T} vs. I_{S})", size=11.0, color=t.secondary, weight=800)
    c.bullets(
        436, y3 + 50,
        [
            "**Asymmetric curvature test:** Homogeneous I_{T} forces **Ω_{k} ≡ 0**; any confirmed spatial curvature Ω_{k} ≠ 0 falsifies homogeneous I_{T} while spatial expansion I_{S} survives.",
            "**UV cutoff test:** Beyond-GR drift in ℓ_{P,coord}/ℓ_{UV} ∝ (1+z) or minimum clock rate τ′_{min} > 0 also separates I_{T} from I_{S}.",
        ],
        326, size=11.2, line_height=15.4, gap=6, bullet_color=t.secondary,
    )

    # Bottom panel in Card 3: Stefan-Boltzmann Radiative Landauer Ceiling
    c.add(f'<rect x="54" y="{y3+170}" width="720" height="76" rx="8" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.2"/>')
    c.text(68, y3 + 190, "ASYMPTOTIC LOGICAL REVERSIBILITY FROM STEFAN–BOLTZMANN EXPORT CEILINGS", size=10.8, color="#B45309", weight=800)
    c.text_block(
        68, y3 + 209,
        "Irreversible bit erasure emits Landauer heat k_{B}T ln 2, bounded above by Stefan–Boltzmann surface radiation and gravitational back-pressure—forcing sufficiently large, fast physical computers to become **asymptotically logically reversible** (directly feeding Paper VI's thermodynamic arrow & hypercomputation limits).",
        692, size=11.4, line_height=15.8, color=t.ink,
    )

    # ── CARD 4 (Bottom-Right): Conditional Hypothesis H1 Forest Plot ────────
    y4 = c.card(rx, 642, rw, 320, "4. Separate Conditional Hypothesis H1: Hubble Tension Forest Plot", accent=t.highlight, badge="CONDITIONAL · FENCED")

    # Dashed warning fence banner inside Card 4
    c.add(f'<rect x="{rx+18}" y="{y4+2}" width="{rw-36}" height="24" rx="5" fill="{t.highlight_soft}" stroke="{t.highlight}" stroke-width="1" stroke-dasharray="4,3"/>')
    c.text(rx + rw / 2, y4 + 18, "STRICT WALL: Hypothesis H1 (r_{e}^{3} = (2/π)ℓ_{P}^{2}R_{H}*) is audited separately from unconditional theorems above", size=10.4, color=t.highlight, weight=800, anchor="middle")

    # Forest plot axes: H0 from 65 to 76 km/s/Mpc (x = rx+186 .. rx+716, y = y4+36 .. y4+174)
    fx0, fy0, fw_p, fh_p = rx + 190, y4 + 36, 526, 134
    c.add(f'<rect x="{fx0}" y="{fy0}" width="{fw_p}" height="{fh_p}" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1"/>')

    def hx(h0: float) -> float:
        return fx0 + ((h0 - 65.0) / (76.0 - 65.0)) * fw_p

    for hv in (66, 68, 70, 72, 74, 76):
        xx = hx(hv)
        c.add(f'<line x1="{xx:.1f}" y1="{fy0}" x2="{xx:.1f}" y2="{fy0+fh_p}" stroke="#E2E8F0" stroke-width="0.9"/>')
        c.text(xx, fy0 + fh_p + 14, str(hv), size=10.2, color=t.muted, anchor="middle")
    c.text(fx0 + fw_p / 2, fy0 + fh_p + 30, "Hubble Constant  H_{0}  (km s^{−1} Mpc^{−1})", size=10.8, color=t.ink, weight=700, anchor="middle")

    # Vertical H1 reference line at 68.7505
    xh1 = hx(68.7505)
    c.add(f'<line x1="{xh1:.1f}" y1="{fy0}" x2="{xh1:.1f}" y2="{fy0+fh_p}" stroke="{t.highlight}" stroke-width="2" stroke-dasharray="4,3"/>')

    entries = [
        ("CMB-SPA (2026)", 67.19, 0.38, t.secondary),
        ("Conditional H1 Bridge", 68.7505, 0.05, t.highlight),
        ("TRGB / TDCOSMO / Sirens", 69.8, 1.3, t.primary),
        ("Local H0DN / SH0ES", 73.04, 1.04, t.subtle),
    ]
    for idx, (elbl, val, err, ecol) in enumerate(entries):
        ey = fy0 + 22 + idx * 30
        c.text(fx0 - 10, ey + 4, elbl, size=10.8, color=(t.highlight if idx == 1 else t.ink), weight=700, anchor="end")
        xl, xr, xm = hx(val - err), hx(val + err), hx(val)
        c.add(f'<line x1="{xl:.1f}" y1="{ey}" x2="{xr:.1f}" y2="{ey}" stroke="{ecol}" stroke-width="2.6"/>')
        c.add(f'<line x1="{xl:.1f}" y1="{ey-5}" x2="{xl:.1f}" y2="{ey+5}" stroke="{ecol}" stroke-width="1.8"/>')
        c.add(f'<line x1="{xr:.1f}" y1="{ey-5}" x2="{xr:.1f}" y2="{ey+5}" stroke="{ecol}" stroke-width="1.8"/>')
        r_dot = 5.5 if idx == 1 else 4.5
        c.add(f'<circle cx="{xm:.1f}" cy="{ey}" r="{r_dot}" fill="{ecol}" stroke="#FFFFFF" stroke-width="1.2"/>')
        lbl_val = "68.7505 ± 0.0015" if idx == 1 else f"{val:.2f} ± {err:.2f}"
        if idx == 0:
            c.add(f'<rect x="{xr+4:.1f}" y="{ey-7}" width="72" height="15" rx="3" fill="#FAFBFD"/>')
        c.text(xr + 8, ey + 4, lbl_val, size=10.2, color=ecol, weight=700)

    c.text_block(
        rx + 20, y4 + 219,
        "**Pre-committed asymmetric falsifier:** H1 predicts H_{0}* = 68.7505 ± 0.0015 (plus a geometric α_{fs} bridge). Priority 1 falsifies H1 at ≥5σ high-side (ladder-free GW sirens/TDCOSMO/masers) or ≥3–5σ low-side convergence to CMB-SPA; Priority 2 tests z > 0 saturation via DESI/Euclid w_{0}, w_{a}.",
        720, size=11.3, line_height=15.6, color=t.ink,
    )

    # ── ZONE 4: FALSIFIERS & OPEN BOUNDARIES ────────────────────────────────
    c.bottom_falsifiers(
        [
            (
                "Falsifier 1 · Unconditional GR",
                "β_{PPN} = 1, Ġ = 0 & Secular Clocks",
                "Excludes Dirac-scale |Ġ/G| ∼ H_{0} and predicts secular clock-ratio stability (^{229m}Th/^{87}Sr) < 10^{−19} yr^{−1} with exact Etherington & Ξ_{0} = 1.",
            ),
            (
                "Falsifier 2 · Cosmology & CMB",
                "Ω_{k} ≠ 0 (I_{T} vs. I_{S}) & PIXIE y",
                "Confirmed Ω_{k} ≠ 0 asymmetrically falsifies homogeneous I_{T}; post-recombination bulk-erasure Compton-y > 1.5×10^{−5} (PIXIE ∼ 10^{−8}) refutes isentropy.",
            ),
            (
                "Falsifier 3 · Conditional H1 Only",
                "Ladder-Free H_{0}* & DESI w_{0}, w_{a}",
                "Pre-committed high-side (≥5σ) or low-side (≥3–5σ) convergence away from 68.75 km s^{−1} Mpc^{−1}, or DESI ruling out a future saturation floor, refutes H1.",
            ),
        ],
        "Hypothesis H1's holographic bridge is explicitly conditional (not derived from B1–B3); microscopic UV counting of e^{A/(4ℓ_P²)} microstates & dark-matter species are deferred to Paper V.",
    )

    c.footer(
        "Luke Hutchison · github.com/lukehutch/gr-qc/tree/main/04_planck_to_hubble",
        "Editions: Full (61 pp.) · Medium (19 pp.) · PRL (4 pp.)  |  645 Python Checks · 307 Lean 4 Proofs (0 sorry)",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "planck_to_hubble_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
