#!/usr/bin/env python3
"""Generate the 4:3 visual-proof SVG infographic for Paper IV: Planck to Hubble."""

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
    c = EditorialCanvas(t, "Paper IV — Planck to Hubble: Horizons, Gauss's Law, and Cosmology")

    c.page_header(
        "HORIZONS & COSMOLOGY  /  04  /  PLANCK TO HUBBLE",
        "Planck to Hubble: Horizons, Gauss's Law, and Cosmology",
        "Seven parameter-free horizon laws span 61 decades, close Jacobson's shear-free gap, and separate unconditional theorems from conditional cosmology.",
    )

    # ═══════════════════════════════════════════════════════════════════════
    # LEFT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_L, y, COL_W, "Seven unconditional horizon laws", "exact")
    y = c.prose(
        COL_L,
        y,
        "Jacobson's 1995 horizon-thermodynamic derivation of Einstein's equations rested on an "
        "unproved shear-free null-congruence assumption, while Cohen–Kaplan–Nelson (CKN) cosmic "
        "holographic bounds appeared to conflict with 14 TeV collider physics. Connecting Paper III's "
        "minimal Planck cell (`R`_{s,min} = √2 ℓ_{P}, `S`_{min} = 2π`k`_{B}) to the cosmological "
        "horizon via Gauss's law and Komar flux yields seven exact parameter-free identities at "
        "strictly constant `G` (`Ġ` = 0):",
        COL_W,
    )
    y = c.display_eq(
        COL_L,
        y - 4,
        COL_W,
        "`T`_{GH} `S`_{min} = ℏ`H`,       `P`_{H} = `L`_{P}/2,       `χ`_{cosmo} = 3/4,       `β`_{PPN} = 1",
        size=16.5,
        note="Multiscale Hölder subadditivity resolves CKN–LHC: volume bounds cap uniform cosmic modes, not local colliders.",
    )

    # ── PLATE 01: Minimalist 61-Decade Logarithmic Axis ──────────────────
    py0 = y + 18
    lx0, lx1 = COL_L + 16, COL_L + COL_W - 16
    ly = py0 + 78

    # Crisp thin horizontal scale axis
    c.add(f'<line x1="{lx0}" y1="{ly}" x2="{lx1}" y2="{ly}" stroke="{t.ink}" stroke-width="1.4"/>')

    rungs = [
        (0.0, "Planck cell", "ℓ_{P} = 1.62×10^{−35} m", "`N`_{holo}^{0} · `S`_{min} = 2π`k`_{B}", t.ink),
        (1 / 3, "Electron / nuclear", "r̊_{e} = 3.28×10^{−15} m", "`N`_{holo}^{1/2} · λ̄_{C,e} = 386 fm", t.accent),
        (2 / 3, "Kepler rounding", "`R`_{K} = 664 km", "`N`_{holo}^{1} · asteroid sphere", t.accent),
        (1.0, "Hubble horizon", "`R`_{H}* = 1.35×10^{26} m", "`N`_{holo}^{3/2} · 10^{80} baryons", t.contrast),
    ]
    for idx, (frac, name, val, sub, col) in enumerate(rungs):
        px = lx0 + frac * (lx1 - lx0)
        c.add(f'<circle cx="{px:.1f}" cy="{ly}" r="5.2" fill="#FFFFFF" stroke="{col}" stroke-width="2.0"/>')
        c.add(f'<circle cx="{px:.1f}" cy="{ly}" r="2.2" fill="{col}"/>')
        anc = "start" if idx == 0 else ("end" if idx == 3 else "middle")
        tx = px - 2 if idx == 0 else (px + 2 if idx == 3 else px)
        c.text(tx, ly - 58, name, size=12.4, color=col, weight=700, anchor=anc)
        c.text(tx, ly - 40, val, size=11.6, color=t.ink, anchor=anc)
        c.text(tx, ly + 24, sub, size=11.4, color=t.muted, anchor=anc)
        if idx < 3:
            nx = lx0 + (frac + 1 / 3) * (lx1 - lx0)
            mid = (px + nx) / 2.0
            c.add(f'<path d="M {px+14:.1f} {ly-9} Q {mid:.1f} {ly-22} {nx-14:.1f} {ly-9}" fill="none" stroke="{t.accent_mid}" stroke-width="1.0" stroke-dasharray="3,2"/>')
            c.text(mid, ly - 23, "× 2.03×10^{20}", size=10.4, color=t.subtle, italic=True, anchor="middle")

    y = c.plate_caption(
        COL_L,
        ly + 42,
        COL_W,
        1,
        "Span of 60.92 orders of magnitude organized into three equal multiplicative steps of "
        "`N`_{holo}^{1/2} = 2.03 × 10^{20}, linking the 10^{40} force ratio, 10^{80} particle count, "
        "and 10^{122} horizon entropy.",
    )

    y = c.section_head(COL_L, y + 12, COL_W, "Discrete cell relay & shear-free closure", "theorem")
    y = c.booktabs_table(
        COL_L,
        y - 4,
        COL_W,
        ["Radial Planck area-relay profile", "`β`_{PPN}", "Cassini / LLR test"],
        [
            ["Profile 1 (`k` = 1 · Schwarzschild)", "1.000", "Uniquely selected (cell area 4ℓ_{P}^{2}, horizon 2ℓ_{P})"],
            ["Profile 2 (linear isotropic)", "0.500", "Excluded by > 3,000×"],
            ["Profile 3 (exponential PV)", "1.167", "Excluded by > 3,000×"],
            ["Profile 4 (uncontracted flat)", "0.000", "Excluded by > 3,000×"],
        ],
        [0.42, 0.13, 0.45],
        row_h=24.0,
        font_size=12.2,
        accent_col=1,
    )
    y = c.prose(
        COL_L,
        y - 2,
        "Exact quartic root enclosure (Lean 4 and 220-digit mpmath) fixes cell area 4ℓ_{P}^{2} "
        "and the stretched horizon at 2ℓ_{P}. Replacing null-ray congruences with fixed-volume "
        "causal-diamond equilibrium (MVEH) cancels `k`_{B}, ℏ, ℓ^{4}, and 4π/15 identically to "
        "recover `G`_{μν} + Λ`g`_{μν} = (8π`G`/`c`^{4})`T`_{μν} with **zero** shear-free "
        "assumption, while finite-patch Sachs–Fubini bounds keep the local remainder at "
        "`O`(λ_{0}^{4} `L`_{curv}^{−4} `A`_{P}).",
        COL_W,
        size=14.4,
        lh=21.2,
    )

    # ═══════════════════════════════════════════════════════════════════════
    # RIGHT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_R, y, COL_W, "Flat-space temporal acceleration & reversibility", "exact")
    y = c.prose(
        COL_R,
        y,
        "On spatially flat `k` = 0 backgrounds, a globally accelerating clock rate in static flat "
        "space (`I`_{T}) is Weyl-equivalent to spatial FLRW expansion (`I`_{S}), remapping the Big "
        "Bang to a regular clock-rate zero while preserving Etherington reciprocity "
        "`D`_{L} = (1+`z`)^{2}`D`_{A}, `Ξ`_{0} = 1, and isentropic CMB redshift (`Ṡ`_{γ} ≡ 0). "
        "Because homogeneous `I`_{T} enforces `Ω`_{k} ≡ 0, any confirmed spatial curvature "
        "`Ω`_{k} ≠ 0 asymmetrically falsifies homogeneous `I`_{T} while `I`_{S} survives (as does "
        "a UV drift in ℓ_{P,coord}/ℓ_{UV} ∝ 1 + `z`).",
        COL_W,
    )
    y = c.prose(
        COL_R,
        y,
        "Independently, irreversible bit erasure emits Landauer heat `k`_{B}`T` ln 2 bounded above "
        "by Stefan–Boltzmann surface radiation and gravitational back-pressure, forcing large "
        "high-rate physical computers to become asymptotically logically reversible—a thermodynamic "
        "input to Paper VI's arrow of time and hypercomputation bounds.",
        COL_W,
        para_gap=14.0,
    )

    y = c.section_head(COL_R, y + 4, COL_W, "Separate conditional hypothesis H1", "conditional")
    y = c.prose(
        COL_R,
        y,
        "Audited strictly apart from the unconditional theorems above, Hypothesis H1 posits the "
        "holographic volume bridge `r`_{e}^{3} = (2/π)ℓ_{P}^{2}`R`_{H}*, predicting a sharp "
        "Hubble constant **H_{0}* = 68.7505 ± 0.0015 km s^{−1} Mpc^{−1}** (alongside a geometric "
        "`α`_{fs} relation) situated between CMB-SPA and local distance-ladder measurements:",
        COL_W,
        para_gap=10.0,
    )

    # ── PLATE 02: Minimalist Hubble Constant Forest Plot ──────────────────
    fx0, fy0, fw_p, fh_p = COL_R + 190, y + 8, COL_W - 210, 144

    def hx(h0: float) -> float:
        return fx0 + ((h0 - 65.0) / (76.0 - 65.0)) * fw_p

    # Bottom axis + subtle vertical ticks
    c.add(f'<line x1="{fx0}" y1="{fy0+fh_p}" x2="{fx0+fw_p}" y2="{fy0+fh_p}" stroke="{t.ink}" stroke-width="1.0"/>')
    for hv in (66, 68, 70, 72, 74, 76):
        xx = hx(hv)
        c.add(f'<line x1="{xx:.1f}" y1="{fy0}" x2="{xx:.1f}" y2="{fy0+fh_p}" stroke="{t.rule}" stroke-width="0.65"/>')
        c.add(f'<line x1="{xx:.1f}" y1="{fy0+fh_p}" x2="{xx:.1f}" y2="{fy0+fh_p+5}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.text(xx, fy0 + fh_p + 19, str(hv), size=11.6, color=t.muted, anchor="middle")

    # Vertical H1 reference line
    xh1 = hx(68.7505)
    c.add(f'<line x1="{xh1:.1f}" y1="{fy0}" x2="{xh1:.1f}" y2="{fy0+fh_p}" stroke="{t.contrast}" stroke-width="1.3" stroke-dasharray="4,3"/>')

    entries = [
        ("CMB-SPA (2026)", 67.19, 0.38, t.accent, False),
        ("Conditional H1 bridge", 68.7505, 0.04, t.contrast, True),
        ("TRGB / TDCOSMO / Sirens", 69.8, 1.3, t.accent, False),
        ("Local H0DN / SH0ES", 73.04, 1.04, t.subtle, False),
    ]
    for idx, (elbl, val, err, ecol, is_h1) in enumerate(entries):
        ey = fy0 + 23 + idx * 32
        c.text(fx0 - 12, ey + 4, elbl, size=12.4, color=(t.contrast if is_h1 else t.ink), weight=(700 if is_h1 else 400), anchor="end")
        xl, xr, xm = hx(val - err), hx(val + err), hx(val)
        c.add(f'<line x1="{xl:.1f}" y1="{ey}" x2="{xr:.1f}" y2="{ey}" stroke="{ecol}" stroke-width="2.0"/>')
        c.add(f'<line x1="{xl:.1f}" y1="{ey-4.5}" x2="{xl:.1f}" y2="{ey+4.5}" stroke="{ecol}" stroke-width="1.3"/>')
        c.add(f'<line x1="{xr:.1f}" y1="{ey-4.5}" x2="{xr:.1f}" y2="{ey+4.5}" stroke="{ecol}" stroke-width="1.3"/>')
        c.add(f'<circle cx="{xm:.1f}" cy="{ey}" r="{4.8 if is_h1 else 4.0}" fill="{ecol}"/>')
        lbl_val = "68.7505 ± 0.0015" if is_h1 else f"{val:.2f} ± {err:.2f}"
        if idx == 0:
            c.add(f'<rect x="{xr+6:.1f}" y="{ey-9}" width="98" height="18" fill="#FFFFFF"/>')
        c.text(xr + 8, ey + 4, lbl_val, size=11.6, color=ecol, weight=(700 if is_h1 else 400))

    c.text(fx0 + fw_p / 2.0, fy0 + fh_p + 38, "Hubble constant  `H`_{0}  (km s^{−1} Mpc^{−1})", size=12.4, color=t.ink, anchor="middle")

    y = c.plate_caption(
        COL_R,
        fy0 + fh_p + 50,
        COL_W,
        2,
        "Comparison of conditional Hypothesis H1 against early-, intermediate-, and late-universe "
        "`H`_{0} benchmarks. Refuting H1 leaves all unconditional horizon theorems intact.",
    )

    y = c.summary_strip(
        COL_R,
        y + 4,
        COL_W,
        ["60.92 decades", "`β`_{PPN} = 1", "`Ġ` = 0", "`H`_{0}* = 68.75 (H1)"],
        h=36.0,
        size=14.0,
    )

    y = c.prose(
        COL_R,
        y + 2,
        "**Falsifiers & open scope.** Unconditional results exclude Dirac-scale |`Ġ`/`G`| ∼ `H`_{0}, "
        "predict ^{229m}Th/^{87}Sr clock stability < 10^{−19} yr^{−1}, and face PIXIE Compton-`y` "
        "(∼ 10^{−8}) and curvature `Ω`_{k} ≠ 0 tests. Conditional H1 faces pre-committed ≥ 5σ "
        "high-side (GW sirens/TDCOSMO/masers) or ≥ 3–5σ low-side refutation and DESI/Euclid "
        "`w`_{0}, `w`_{a} bounds. Microstate counting of exp(`A` / 4ℓ_{P}^{2}) and dark matter move to Paper V.",
        COL_W,
        size=14.0,
        lh=20.6,
    )

    c.page_footer(
        "Unconditional horizon balance bridges 61 orders of magnitude without shear-free assumptions, strictly separated from conditional H1.",
        "Luke Hutchison  /  Paper IV: Planck to Hubble  /  github.com/lukehutch/gr-qc",
        "Full 61 pp. · Medium 19 pp. · PRL 4 pp.  |  645 Python checks · 307 Lean 4 proofs (0 sorry)",
        "4 / 6",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "planck_to_hubble_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
