#!/usr/bin/env python3
"""Generate the 4:3 visual-proof SVG infographic for Paper VI: Octonionic Reality."""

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
    t = THEMES["indigo"]
    c = EditorialCanvas(t, "Paper VI — Octonionic Reality: Time, Foundations & Qutrit Test")

    c.page_header(
        "OCTONIONIC REALITY  /  06  /  TIME, FOUNDATIONS & QUTRIT TEST",
        "Octonionic Reality: Time, Computability, and a Qutrit Test",
        "Why 3+1D evolution is unitary while 7D 𝕆 is atemporal, why hypercomputing fails, and a 64-setting protocol realizing Glennie's identity.",
    )

    # ═══════════════════════════════════════════════════════════════════════
    # LEFT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_L, y, COL_W, "Associative ℍ₀ time & the order-3 cliff", "theorem")
    y = c.prose(
        COL_L,
        y,
        "Binary cross-product rigidity restricts nontrivial vector cross products to `d` ∈ {3, 7}. "
        "Inside Im 𝕆, single-parameter evolution on an associative slice ℍ_{0} = span{1,`e`_{1},`e`_{2},`e`_{3}} "
        "yields Stone unitarity and constructive equivalence with reversible quantum circuits, "
        "whereas five obstructions (Euclidean `D`_{7}^{2} = −Δ_{7}`I`_{8}, commutant collapse "
        "End_{𝕆L}(𝕆) = ℝ`I`_{8}, no Lorentzian (1,7) mass or `J`) bar intrinsic 7D time flow, "
        "leaving an acyclic Event DAG. By Artin's theorem any two octonions associate—so qubit "
        "spaces (`J`_{2}(𝕆) ↪ Sym_{16}(ℝ)) and all five standard foundations tests (CHSH, Sorkin "
        "`I`_{3}, KCBS, Leggett–Garg, Gisin) are algebraically blind to linear `J`_{3}(𝕆)_{+} "
        "(mirrored classically by integrable 2-body Kepler `SO`(4) vs. 3-body chaos).",
        COL_W,
        para_gap=10.0,
    )

    # ── PLATE 01: Minimalist Fano Plane of Im O (thin Tufte line art) ─────
    # Canonical Fano triples: (1,2,3), (1,4,5), (2,4,6), (3,4,7), (1,7,6), (2,5,7), (3,6,5)
    py0 = y + 4
    fcx, fcy, R = COL_L + 168, py0 + 114, 88.0
    p4 = (fcx, fcy - R)                                     # top
    p1 = (fcx - R * math.sin(math.pi / 3), fcy + R * 0.5)   # bottom-left
    p2 = (fcx + R * math.sin(math.pi / 3), fcy + R * 0.5)   # bottom-right
    p3 = ((p1[0] + p2[0]) / 2.0, (p1[1] + p2[1]) / 2.0)     # bottom mid
    p5 = ((p1[0] + p4[0]) / 2.0, (p1[1] + p4[1]) / 2.0)     # left mid
    p6 = ((p2[0] + p4[0]) / 2.0, (p2[1] + p4[1]) / 2.0)     # right mid
    p7 = (fcx, fcy)                                          # center

    # Inscribed circle (3,6,5)
    c.add(f'<circle cx="{fcx:.1f}" cy="{fcy:.1f}" r="{R*0.5:.1f}" fill="none" stroke="{t.accent_mid}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    # Triangle sides (1,4,5), (2,4,6) and altitudes (3,4,7), (1,7,6), (2,5,7)
    for a, b, dash in [(p1, p4, False), (p2, p4, False), (p3, p4, True), (p1, p6, True), (p2, p5, True)]:
        da = ' stroke-dasharray="3,3"' if dash else ""
        c.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{t.accent_mid}" stroke-width="1.15"{da}/>')
    # Highlighted associative H0 base line (1,2,3)
    c.add(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{t.accent}" stroke-width="2.4"/>')

    # Crisp Tufte vertices (filled dark/accent dots + clean offset labels)
    vspecs = [
        (p1, "`e`_{1}", t.accent, -16, 15),
        (p2, "`e`_{2}", t.accent, 16, 15),
        (p3, "`e`_{3}", t.accent, 0, 20),
        (p4, "`e`_{4}", t.contrast, 0, -13),
        (p5, "`e`_{5}", t.contrast, -18, -3),
        (p6, "`e`_{6}", t.contrast, 18, -3),
        (p7, "`e`_{7}", t.ink, 14, -9),
    ]
    for (vx, vy), vlbl, vcol, dx, dy in vspecs:
        r_v = 5.2 if vcol != t.ink else 4.8
        c.add(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="{r_v}" fill="{vcol}" stroke="#FFFFFF" stroke-width="1.2"/>')
        if vcol == t.ink:
            c.add(f'<rect x="{vx+dx-11:.1f}" y="{vy+dy-11:.1f}" width="22" height="15" rx="3" fill="#FFFFFF" fill-opacity="0.90"/>')
        c.text(vx + dx, vy + dy, vlbl, size=12.4, color=vcol, weight=700, anchor="middle")

    # Right side of Plate 01: concise Order-2 vs Order-3 algebraic contrast
    tx = COL_L + 332
    tw = COL_W - 332
    c.text(tx, py0 + 26, "Order-2  (associative · blind)", size=13.2, color=t.accent, weight=700)
    c.prose(
        tx,
        py0 + 46,
        "Any pair lies in ℍ (`e`_{1},`e`_{2},`e`_{3} line); rank-1 Peirce renewal erases "
        "associators; CHSH, `I`_{3}, KCBS, LG, and Gisin all match standard ℂ-QM.",
        tw,
        size=12.6,
        lh=18.0,
        color=t.muted,
        para_gap=8.0,
    )
    c.text(tx, py0 + 114, "Order-3  (exceptional · testable)", size=13.2, color=t.contrast, weight=700)
    c.prose(
        tx,
        py0 + 134,
        "168/512 triples obey [`u`,`v`,`w`] ≠ 0 (crossing into `e`_{4}…`e`_{7}); qutrit `J`_{3}(𝕆)_{+} "
        "with coherent rank-2 Lüders filters unlocks Glennie `G`_{8} up to 4/27.",
        tw,
        size=12.6,
        lh=18.0,
        color=t.muted,
        para_gap=4.0,
    )

    y = c.plate_caption(
        COL_L,
        py0 + 198,
        COL_W,
        1,
        "Fano plane of Im 𝕆. The solid base line (`e`_{1}, `e`_{2}, `e`_{3}) spans associative "
        "3+1D time ℍ_{0}; transverse points `e`_{4}…`e`_{7} drive non-associative triple products.",
    )

    y = c.section_head(COL_L, y + 8, COL_W, "Planck portal, hypercomputing & eight exclusions", "conditional")
    y = c.prose(
        COL_L,
        y,
        "Reparameterizing ℏ = (`c`^{2}/`G`)`Φ`_{vac} ties Heisenberg uncertainty to one aperture "
        "scale. Born's rule and single-world Tsirelson `S`_{CHSH} ≤ 2√2 follow conditionally from "
        "an elliptic 7D Dirichlet action, preparation isotropy, and calibration laws D1–D4, while "
        "Haar-typical readouts generate non-computational Martin-Löf randomness.",
        COL_W,
        size=14.1,
        lh=20.6,
        para_gap=8.0,
    )
    y = c.prose(
        COL_L,
        y,
        "**Four-channel impossibility of 3+1D hypercomputing:** (1) Margolus–Levitin step caps "
        "bar Zeno supertasks; (2) unsteered Born randomness hits Sacks measure-0; (3) steered 7D "
        "oracle aiming hits Schwarzschild/cavity caps (≤ 1,611 bits per Hubble age; infinitely many "
        "blinded past any growing schedule `D`(`m`)); (4) Malament–Hogarth Cauchy horizons collapse "
        "under blueshift. Under five closure principles, eight rival frameworks (Copenhagen/QBism, "
        "MWI, Bohmian, Superdeterminism via Hall `D`_{TV} ≥ (|`S`|−2)/6, Retrocausality, GRW/CSL, "
        "local/ℝ/ℍ-QM, and nonlinear ℂ/PR/𝕊_{16}) are excluded.",
        COL_W,
        size=13.9,
        lh=20.3,
    )

    # ═══════════════════════════════════════════════════════════════════════
    # RIGHT COLUMN
    # ═══════════════════════════════════════════════════════════════════════
    y = BODY_TOP
    y = c.section_head(COL_R, y, COL_W, "Operational Glennie G_{8} single-qutrit witness", "exact")
    y = c.prose(
        COL_R,
        y,
        "Because Barnum–Graydon–Wilce rules out nonclassical tensor products for `J`_{3}(𝕆), an "
        "experimental discriminator must act on a single 3-level system coupled only to classical "
        "registers `J`_{3}(𝕆)^{⊕d}. Probing one qutrit with three non-commuting observables "
        "(`A`, `B`, `C`) via coherent rank-2 Lüders filters `U`_{I−Πk} realizes Glennie's degree-8 "
        "Jordan identity:",
        COL_W,
    )
    y = c.display_eq(
        COL_R,
        y - 6,
        COL_W,
        "`Q`_{GL}^{op}(`A`,`B`,`C`) = ⟨`C`, (`U`_{B}`U`_{A} − `U`_{A}`U`_{B}) `U`_{C}(`A` ∘ `B`)⟩",
        size=15.8,
        note="Identically 0 in every associative H_{n}(ℝ, ℂ, ℍ) of any dimension; reaches 4/27 ≈ 0.1481 in J_{3}(𝕆)_{+}.",
    )
    y = c.prose(
        COL_R,
        y + 2,
        "The triple-Vandermonde factorization `Q`_{GL}^{op} = Δ(`α`)Δ(`β`)Δ(`γ`) `I`_{frame} proves "
        "binary observables kill `G`_{8} identically; three-outcome observables and rank-2 filters "
        "are structurally necessary.",
        COL_W,
        size=14.1,
        lh=20.6,
        para_gap=8.0,
    )

    # ── PLATE 02: Minimalist Quantitative Glennie Signal Curve + QND Line ─
    gx0, gy0, gw, gh = COL_R + 68, y + 8, COL_W - 100, 192

    def px_ang(deg: float) -> float:
        return gx0 + ((deg + 90.0) / 180.0) * gw

    def py_sig(val: float) -> float:
        return gy0 + gh - ((val + 0.012) / (0.172 + 0.012)) * gh

    # Axes
    c.add(f'<line x1="{gx0}" y1="{gy0}" x2="{gx0}" y2="{gy0+gh}" stroke="{t.ink}" stroke-width="1.0"/>')
    c.add(f'<line x1="{gx0}" y1="{gy0+gh}" x2="{gx0+gw}" y2="{gy0+gh}" stroke="{t.ink}" stroke-width="1.0"/>')

    for v in (0.0, 0.05, 0.10, 0.15):
        yy = py_sig(v)
        c.add(f'<line x1="{gx0-5}" y1="{yy:.1f}" x2="{gx0}" y2="{yy:.1f}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.add(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="{t.rule}" stroke-width="0.6"/>')
        c.text(gx0 - 10, yy + 4, f"{v:.2f}", size=11.3, color=t.muted, anchor="end")

    for deg in (-90, -45, 0, 45, 90):
        xx = px_ang(deg)
        c.add(f'<line x1="{xx:.1f}" y1="{gy0+gh}" x2="{xx:.1f}" y2="{gy0+gh+5}" stroke="{t.ink}" stroke-width="0.9"/>')
        c.text(xx, gy0 + gh + 18, f"{deg}°", size=11.3, color=t.muted, anchor="middle")

    # Optimized global ceiling 4/27 = 0.14815
    y_max = py_sig(4.0 / 27.0)
    c.add(f'<line x1="{gx0}" y1="{y_max:.1f}" x2="{gx0+gw}" y2="{y_max:.1f}" stroke="{t.accent_mid}" stroke-width="1.2" stroke-dasharray="5,3"/>')
    c.text(gx0 + gw / 2.0, y_max - 6, "Optimized family maximum = 4/27 ≈ 0.1481", size=11.2, color=t.accent, italic=True, anchor="middle")

    # Associative null line y = 0
    y_zero = py_sig(0.0)
    c.add(f'<line x1="{gx0}" y1="{y_zero:.1f}" x2="{gx0+gw}" y2="{y_zero:.1f}" stroke="{t.contrast}" stroke-width="1.6" stroke-dasharray="6,4"/>')

    # Rational witness curve: (1408/15625) sin^2(phi)
    pts = [(px_ang(-90.0 + 180.0 * k / 120.0), py_sig((1408.0 / 15625.0) * (math.sin(math.radians(-90.0 + 180.0 * k / 120.0)) ** 2))) for k in range(121)]
    c.add(f'<path d="{c.polyline_path(pts)}" fill="none" stroke="{t.accent}" stroke-width="2.2"/>')

    # Mark associative origin cleanly
    c.add(f'<circle cx="{px_ang(0):.1f}" cy="{y_zero:.1f}" r="4.0" fill="{t.contrast}"/>')
    c.text(px_ang(0), y_zero - 36, "Every associative `H`_{n}(ℝ, ℂ, ℍ) ≡ 0", size=11.2, color=t.contrast, anchor="middle")
    c.add(f'<line x1="{px_ang(0):.1f}" y1="{y_zero-30:.1f}" x2="{px_ang(0):.1f}" y2="{y_zero-6:.1f}" stroke="{t.contrast}" stroke-width="1.0" marker-end="url(#arrContrast)"/>')
    c.text(px_ang(60), py_sig(0.106), "(1408/15625) sin^{2}φ_{⊥}", size=11.4, color=t.accent, anchor="middle")

    c.text(gx0 + gw / 2.0, gy0 + gh + 37, "Transverse mixing angle  φ_{⊥}  (ℤ_{2}-even under `τ̂` ∈ `F`_{4})", size=12.0, color=t.ink, anchor="middle")
    c.text(COL_R + 18, gy0 + gh / 2.0, "Witness  `Q`_{GL}^{op}", size=12.2, color=t.ink, anchor="middle", rotate=-90)

    # Compact minimalist 4-stage QND filter sequence right under x-axis
    sy = gy0 + gh + 56
    stages = ["Prep `ρ`_{±}", "Filter `L`_{A}, `U`_{C}", "`U`_{B}`U`_{A} − `U`_{A}`U`_{B}", "Read `C`"]
    widths = [118, 134, 166, 102]
    gap_s = 32
    tot_w = sum(widths) + gap_s * 3
    sx = COL_R + (COL_W - tot_w) / 2.0
    for idx, (stxt, sw_s) in enumerate(zip(stages, widths)):
        col_b = t.contrast if idx == 2 else t.accent
        c.add(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{sw_s}" height="24" fill="{t.tint if idx == 2 else "#FFFFFF"}" stroke="{col_b}" stroke-width="1.0"/>')
        c.text(sx + sw_s / 2.0, sy + 16, stxt, size=11.2, color=col_b, anchor="middle")
        if idx < 3:
            c.add(f'<line x1="{sx+sw_s+2:.1f}" y1="{sy+12:.1f}" x2="{sx+sw_s+gap_s-4:.1f}" y2="{sy+12:.1f}" stroke="{t.subtle}" stroke-width="1.1" marker-end="url(#arrMuted)"/>')
        sx += sw_s + gap_s

    y = c.plate_caption(
        COL_R,
        sy + 34,
        COL_W,
        2,
        "Predicted Glennie witness vs. transverse mixing φ_{⊥} and its 4-stage sequential QND "
        "protocol (`V`_{64}^{max} = 36,466/729). Ideal associative Lüders disturbance cancels to zero.",
    )

    y = c.section_head(COL_R, y + 8, COL_W, "ℤ_{2} decoupling, lab specs & falsifiers", "empirical")
    y = c.prose(
        COL_R,
        y,
        "A Lean-proved `F`_{4} involution `τ̂` (`τ`(`a`+`be`_{4}) = `a`−`be`_{4}) closes `H`_{3}(ℍ_{0}) "
        "identically, explaining why `Q`_{GL}^{op} ∝ sin^{2}φ_{⊥} is even and why Axioms O1–O4 "
        "alone impose no low-energy EM lower bound on φ_{⊥}.",
        COL_W,
        size=14.1,
        lh=20.4,
        para_gap=8.0,
    )

    y = c.summary_strip(
        COL_R,
        y,
        COL_W,
        ["64 QND settings", "2.7–10.1×10^{6} shots", "`γ` ≪ 10^{−2}", "4 null controls"],
        h=35.0,
        size=13.8,
    )

    y = c.prose(
        COL_R,
        y - 2,
        "**Falsifiers & open scope.** A control-passing nonzero `G`_{8} on 3-rail photonics, "
        "trapped ions, NV spin-1 triplets, or transmons refutes all associative ℝ/ℂ/ℍ quantum "
        "mechanics; a clean EM null sets sin φ_{⊥} ≤ 2.599√`U`_{α} (redirecting searches to "
        "3-generation flavor/color). Storz's 2^{20}-trial Bell data exclude in-plane `E`_{6(−26)} "
        "boosts for |λ| ≥ 0.00942; 3-outcome coarse-graining (5/16 vs. 1/2) tests D3. `Φ`_{vac}, "
        "isotropy/D1–D4, an external `τ̂`-odd coupling, and 3-body Liouville entropy remain open.",
        COL_W,
        size=13.6,
        lh=19.8,
    )

    c.page_footer(
        "Standard qubit tests cannot see exceptional J_{3}(𝕆)_{+}; only a single-qutrit degree-8 Glennie witness resolves associativity from non-associativity.",
        "Luke Hutchison  /  Paper VI: Octonionic Reality  /  github.com/lukehutch/gr-qc",
        "Full 103 pp. · Medium 18 pp. · PRL 4 pp.  |  688 Python checks · 751 Lean 4 proofs (0 sorry)",
        "6 / 6",
    )
    return c


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "octonionic_reality_infographic.svg"
    build().save(out)
    print(f"Wrote {out}")
