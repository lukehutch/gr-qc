#!/usr/bin/env python3
"""Shared 4:3 editorial SVG design kit for the six-paper gr-qc infographic series.

Design goals:
- Strictly 4:3 aspect ratio (viewBox 0 0 1600 1200), pure SVG 1.1.
- Zero <foreignObject>, zero <script>, zero SVG-2-only filters so GitHub's
  strict SVG <img> CSP and Inkscape render identically.
- Exact FreeType/Pillow text-width measurement on local Noto Sans / CMU Serif
  fonts with cross-platform safety buffer so text never clips or overlaps.
- Automatic XML well-formedness check inside SVGCanvas.save().
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Sequence
import xml.etree.ElementTree as ET

try:
    from PIL import ImageFont
except ImportError:  # pragma: no cover
    ImageFont = None


W = 1600
H = 1200

SANS_STACK = "'Noto Sans', 'Liberation Sans', 'Helvetica Neue', Arial, sans-serif"
SERIF_STACK = "'CMU Serif', 'STIX Two Text', 'Noto Sans Math', 'DejaVu Serif', Georgia, serif"
MONO_STACK = "'DejaVu Sans Mono', 'Liberation Mono', monospace"

_FONT_PATHS = {
    ("sans", False): "/usr/share/fonts/google-noto/NotoSans-Regular.ttf",
    ("sans", True): "/usr/share/fonts/google-noto/NotoSans-Bold.ttf",
    ("serif", False): "/home/luke/.local/share/fonts/cmunrm.otf",
    ("serif", True): "/home/luke/.local/share/fonts/cmunbx.otf",
    ("mono", False): "/usr/share/fonts/dejavu-sans-mono-fonts/DejaVuSansMono.ttf",
    ("mono", True): "/usr/share/fonts/dejavu-sans-mono-fonts/DejaVuSansMono-Bold.ttf",
}
_FONT_CACHE: dict[tuple[str, bool, int], object] = {}


def _get_font(family: str, bold: bool, size: float):
    if ImageFont is None:
        return None
    key = (family, bold, max(6, int(round(size))))
    if key not in _FONT_CACHE:
        p = _FONT_PATHS.get((family, bold))
        if p and Path(p).exists():
            _FONT_CACHE[key] = ImageFont.truetype(p, key[2])
        else:
            _FONT_CACHE[key] = None
    return _FONT_CACHE[key]


def measure_text(text: str, size: float, *, family: str = "sans", bold: bool = False) -> float:
    """Measure pixel width of plain text with a 6% cross-platform safety buffer."""
    fnt = _get_font(family, bold, size)
    if fnt is not None:
        return float(fnt.getlength(text)) * 1.06
    factor = 0.56 if family == "sans" else (0.52 if family == "serif" else 0.61)
    if bold:
        factor *= 1.07
    return len(text) * size * factor


def strip_markup(text: str) -> str:
    """Strip inline **bold**, _{sub}, ^{sup} markup for width estimation."""
    s = text.replace("**", "")
    out: list[str] = []
    i = 0
    while i < len(s):
        if s[i : i + 2] in ("_{", "^{"):
            j = s.find("}", i + 2)
            if j != -1:
                out.append(s[i + 2 : j])
                i = j + 1
                continue
        out.append(s[i])
        i += 1
    return "".join(out)


def _render_sub_sup(segment: str, base_size: float, *, bold: bool = False) -> str:
    """Render _{sub} and ^{sup} runs inside a plain or bold segment."""
    out: list[str] = []
    i = 0
    n = len(segment)
    sub_sz = f"{base_size * 0.72:.1f}"
    fw_attr = ' font-weight="700"' if bold else ""
    while i < n:
        if segment[i : i + 2] == "_{":
            j = segment.find("}", i + 2)
            if j != -1:
                content = escape(segment[i + 2 : j])
                out.append(
                    f'<tspan{fw_attr} dy="{base_size*0.24:.1f}" font-size="{sub_sz}">{content}</tspan>'
                    f'<tspan{fw_attr} dy="{-base_size*0.24:.1f}" font-size="{base_size:.1f}">&#8203;</tspan>'
                )
                i = j + 1
                continue
        if segment[i : i + 2] == "^{":
            j = segment.find("}", i + 2)
            if j != -1:
                content = escape(segment[i + 2 : j])
                out.append(
                    f'<tspan{fw_attr} dy="{-base_size*0.32:.1f}" font-size="{sub_sz}">{content}</tspan>'
                    f'<tspan{fw_attr} dy="{base_size*0.32:.1f}" font-size="{base_size:.1f}">&#8203;</tspan>'
                )
                i = j + 1
                continue
        next_pos = n
        for tok in ("_{", "^{"):
            p = segment.find(tok, i)
            if p != -1 and p < next_pos:
                next_pos = p
        if next_pos == i:
            chunk = escape(segment[i])
            i += 1
        else:
            chunk = escape(segment[i:next_pos])
            i = next_pos
        if bold:
            out.append(f'<tspan font-weight="700">{chunk}</tspan>')
        else:
            out.append(chunk)
    return "".join(out)


def rich_tspans(text: str, base_size: float) -> str:
    """Convert **bold**, _{sub}, ^{sup} (including sub/sup inside bold!) into SVG tspans."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        p = text.find("**", i)
        if p == -1:
            out.append(_render_sub_sup(text[i:], base_size, bold=False))
            break
        if p > i:
            out.append(_render_sub_sup(text[i:p], base_size, bold=False))
        q = text.find("**", p + 2)
        if q == -1:
            out.append(_render_sub_sup(text[p + 2 :], base_size, bold=True))
            break
        out.append(_render_sub_sup(text[p + 2 : q], base_size, bold=True))
        i = q + 2
    return "".join(out)


def _tokenize_bold_words(text: str) -> list[tuple[str, bool]]:
    """Split text into (word, is_bold) pairs cleanly even when ** spans multiple words."""
    # Parse into alternating plain/bold chunks first
    chunks: list[tuple[str, bool]] = []
    i = 0
    n = len(text)
    while i < n:
        p = text.find("**", i)
        if p == -1:
            chunks.append((text[i:], False))
            break
        if p > i:
            chunks.append((text[i:p], False))
        q = text.find("**", p + 2)
        if q == -1:
            chunks.append((text[p + 2 :], True))
            break
        chunks.append((text[p + 2 : q], True))
        i = q + 2

    # Split chunks on whitespace while gluing punctuation attached across a bold boundary
    # e.g., "**bold**:" stays one atomic word!
    words: list[tuple[str, bool]] = []
    # Build raw pieces separated by spaces
    cur_pieces: list[tuple[str, bool]] = []

    def flush():
        if not cur_pieces:
            return
        # Re-encode as inline rich string for this single whitespace-free token
        parts = []
        for seg, is_b in cur_pieces:
            if not seg:
                continue
            parts.append(f"**{seg}**" if is_b else seg)
        if parts:
            words.append(("".join(parts), any(b for _, b in cur_pieces)))
        cur_pieces.clear()

    for seg, is_b in chunks:
        if not seg:
            continue
        sub = seg.split(" ")
        for idx, piece in enumerate(sub):
            if idx > 0:
                flush()
            if piece:
                cur_pieces.append((piece, is_b))
    flush()
    return words


def _merge_adjacent_bold(line_tokens: list[str]) -> str:
    """Join tokens with single spaces and coalesce adjacent **a** **b** into **a b**
    so Inkscape/Pango never collapses inter-tspan spaces."""
    joined = " ".join(line_tokens)
    while "** **" in joined:
        joined = joined.replace("** **", " ")
    return joined


def wrap_rich(
    text: str,
    max_width: float,
    size: float,
    *,
    family: str = "sans",
    bold: bool = False,
) -> list[str]:
    """Word-wrap text containing **bold** / _{sub} / ^{sup} strictly inside max_width."""
    tok_pairs = _tokenize_bold_words(text)
    if not tok_pairs:
        return []
    lines: list[str] = []
    cur: list[str] = [tok_pairs[0][0]]
    cur_has_bold = tok_pairs[0][1]
    for tok, is_b in tok_pairs[1:]:
        cand_list = cur + [tok]
        cand_str = _merge_adjacent_bold(cand_list)
        w = measure_text(
            strip_markup(cand_str),
            size,
            family=family,
            bold=(bold or cur_has_bold or is_b),
        )
        if w <= max_width:
            cur.append(tok)
            cur_has_bold = cur_has_bold or is_b
        else:
            lines.append(_merge_adjacent_bold(cur))
            cur = [tok]
            cur_has_bold = is_b
    lines.append(_merge_adjacent_bold(cur))
    return lines


@dataclass(frozen=True)
class Theme:
    name: str
    primary: str
    primary_soft: str
    primary_mid: str
    secondary: str
    secondary_soft: str
    highlight: str
    highlight_soft: str
    dark: str = "#0F1D36"
    dark_mid: str = "#1B3156"
    ink: str = "#111827"
    muted: str = "#475569"
    subtle: str = "#64748B"
    bg: str = "#F7F9FC"
    card: str = "#FFFFFF"
    border: str = "#D6DFEA"
    danger: str = "#BE123C"
    danger_soft: str = "#FFF1F2"
    ok: str = "#047857"
    ok_soft: str = "#ECFDF5"


THEMES = {
    "cobalt": Theme(
        name="cobalt",
        primary="#1D4ED8",
        primary_soft="#EFF6FF",
        primary_mid="#93C5FD",
        secondary="#0284C7",
        secondary_soft="#E0F2FE",
        highlight="#B45309",
        highlight_soft="#FFFBEB",
    ),
    "teal": Theme(
        name="teal",
        primary="#0F766E",
        primary_soft="#F0FDFA",
        primary_mid="#5EEAD4",
        secondary="#0369A1",
        secondary_soft="#E0F2FE",
        highlight="#C2410C",
        highlight_soft="#FFF7ED",
    ),
    "amber": Theme(
        name="amber",
        primary="#B45309",
        primary_soft="#FFFBEB",
        primary_mid="#FCD34D",
        secondary="#1D4ED8",
        secondary_soft="#EFF6FF",
        highlight="#BE123C",
        highlight_soft="#FFF1F2",
    ),
    "violet": Theme(
        name="violet",
        primary="#5B21B6",
        primary_soft="#F5F3FF",
        primary_mid="#C4B5FD",
        secondary="#0F766E",
        secondary_soft="#F0FDFA",
        highlight="#BE185D",
        highlight_soft="#FDF2F8",
    ),
}


class SVGCanvas:
    """High-precision SVG 1.1 builder for 1600x1200 scientific infographics."""

    def __init__(self, theme: Theme, title: str):
        self.theme = theme
        self.title = title
        self.defs: list[str] = []
        self.elems: list[str] = []
        self._init_defs()

    def _init_defs(self) -> None:
        t = self.theme
        self.defs.append(
            f"""
    <linearGradient id="hdrGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.dark}"/>
      <stop offset="65%" stop-color="{t.dark_mid}"/>
      <stop offset="100%" stop-color="{t.primary}"/>
    </linearGradient>
    <linearGradient id="eqGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t.primary_soft}"/>
      <stop offset="100%" stop-color="#FFFFFF"/>
    </linearGradient>
    <filter id="cardShadow" x="-3%" y="-3%" width="106%" height="108%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="2.5" result="blur"/>
      <feOffset in="blur" dx="0" dy="2" result="offsetBlur"/>
      <feComponentTransfer in="offsetBlur" result="softShadow">
        <feFuncA type="linear" slope="0.08"/>
      </feComponentTransfer>
      <feMerge>
        <feMergeNode in="softShadow"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <marker id="arrowPrimary" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{t.primary}"/>
    </marker>
    <marker id="arrowSecondary" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{t.secondary}"/>
    </marker>
    <marker id="arrowHighlight" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{t.highlight}"/>
    </marker>
    <marker id="arrowMuted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{t.muted}"/>
    </marker>
    <marker id="arrowDanger" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{t.danger}"/>
    </marker>
    <marker id="arrowOk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{t.ok}"/>
    </marker>
    <pattern id="subtleGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#E8EEF6" stroke-width="0.7"/>
    </pattern>
"""
        )

    def add_def(self, raw_svg: str) -> None:
        self.defs.append(raw_svg)

    def add(self, raw_svg: str) -> None:
        self.elems.append(raw_svg)

    def text(
        self,
        x: float,
        y: float,
        content: str,
        *,
        size: float = 12.0,
        color: str | None = None,
        family: str = "sans",
        weight: str | int = "400",
        anchor: str = "start",
        letter_spacing: float = 0.0,
        rotate: float = 0.0,
    ) -> None:
        """Render a single rich SVG <text> element with safe XML escaping & sub/sup."""
        col = color or self.theme.ink
        ff = SANS_STACK if family == "sans" else (SERIF_STACK if family == "serif" else MONO_STACK)
        ls = f' letter-spacing="{letter_spacing}"' if letter_spacing else ""
        tr = f' transform="rotate({rotate:.1f} {x:.1f} {y:.1f})"' if rotate else ""
        self.add(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" xml:space="preserve" font-family="{ff}" '
            f'font-size="{size:.1f}" font-weight="{weight}" fill="{col}"{ls}{tr}>'
            f'{rich_tspans(content, size)}</text>'
        )

    def background(self) -> None:
        t = self.theme
        self.add(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{t.bg}"/>')
        self.add(f'<rect x="0" y="136" width="{W}" height="{H-136}" fill="url(#subtleGrid)" opacity="0.45"/>')
        self.add(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="{t.border}" stroke-width="1"/>')

    def header(
        self,
        paper_badge: str,
        title: str,
        subtitle: str,
        stats: Sequence[tuple[str, str]],
    ) -> None:
        """Draw unified top header band (y = 0..136)."""
        t = self.theme
        self.add(f'<rect x="0" y="0" width="{W}" height="136" fill="url(#hdrGrad)"/>')
        self.add(f'<rect x="0" y="132" width="{W}" height="4" fill="{t.primary_mid}"/>')

        self.add(
            '<g opacity="0.09" fill="none" stroke="#FFFFFF" stroke-width="1.5">'
            '<circle cx="1540" cy="68" r="92"/>'
            '<circle cx="1540" cy="68" r="140"/>'
            '<circle cx="1540" cy="68" r="188"/>'
            '</g>'
        )

        bw = max(180.0, measure_text(paper_badge, 12.0, bold=True) + 32)
        self.add(f'<rect x="34" y="18" width="{bw:.1f}" height="24" rx="12" fill="rgba(255,255,255,0.16)" stroke="rgba(255,255,255,0.34)" stroke-width="1"/>')
        self.add(f'<circle cx="48" cy="30" r="4.2" fill="{t.primary_mid}"/>')
        self.text(60, 34.5, paper_badge, size=12, color="#FFFFFF", weight=700, letter_spacing=0.8)

        self.text(34, 80, title, size=31, color="#FFFFFF", weight=800)
        self.text(34, 110, subtitle, size=15.3, color="#DCE7F7", weight=400)

        rx = W - 34
        for val, lbl in reversed(stats):
            tw = max(measure_text(val, 16, bold=True), measure_text(lbl, 10.5)) + 26
            tw = max(tw, 108.0)
            rx -= tw
            self.add(
                f'<rect x="{rx:.1f}" y="22" width="{tw:.1f}" height="52" rx="8" '
                f'fill="rgba(15,29,54,0.52)" stroke="rgba(255,255,255,0.22)" stroke-width="1"/>'
            )
            cx = rx + tw / 2
            self.text(cx, 45, val, size=16, color="#FFFFFF", weight=800, anchor="middle")
            self.text(cx, 63, lbl, size=10.5, color="#CBD5E1", weight=600, anchor="middle")
            rx -= 10

    def card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        *,
        accent: str | None = None,
        fill: str | None = None,
        badge: str = "",
        title_size: float = 15.0,
    ) -> float:
        t = self.theme
        acc = accent or t.primary
        bg = fill or t.card
        self.add(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" '
            f'fill="{bg}" stroke="{t.border}" stroke-width="1.2" filter="url(#cardShadow)"/>'
        )
        self.add(
            f'<path d="M {x+10:.1f} {y:.1f} H {x+w-10:.1f} Q {x+w:.1f} {y:.1f} {x+w:.1f} {y+5:.1f} '
            f'H {x:.1f} Q {x:.1f} {y:.1f} {x+10:.1f} {y:.1f} Z" fill="{acc}"/>'
        )
        if not title:
            return y + 14
        self.text(x + 18, y + 29, title, size=title_size, color=t.ink, weight=800)
        if badge:
            bw = measure_text(badge, 10.2, bold=True) + 20
            bx = x + w - 16 - bw
            self.add(
                f'<rect x="{bx:.1f}" y="{y+13:.1f}" width="{bw:.1f}" height="20" rx="10" '
                f'fill="{t.primary_soft}" stroke="{acc}" stroke-width="0.9"/>'
            )
            self.text(bx + bw / 2, y + 26.8, badge, size=10.2, color=acc, weight=700, anchor="middle")
        self.add(
            f'<line x1="{x+16:.1f}" y1="{y+39:.1f}" x2="{x+w-16:.1f}" y2="{y+39:.1f}" '
            f'stroke="#E8EEF6" stroke-width="1"/>'
        )
        return y + 54

    def text_block(
        self,
        x: float,
        y: float,
        text: str,
        max_width: float,
        *,
        size: float = 13.0,
        line_height: float | None = None,
        color: str | None = None,
        family: str = "sans",
        bold: bool = False,
        anchor: str = "start",
    ) -> float:
        lh = line_height or (size * 1.38)
        col = color or self.theme.muted
        lines = wrap_rich(text, max_width, size, family=family, bold=bold)
        cy = y
        for ln in lines:
            self.text(
                x,
                cy,
                ln,
                size=size,
                color=col,
                family=family,
                weight=("700" if bold else "400"),
                anchor=anchor,
            )
            cy += lh
        return cy

    def bullets(
        self,
        x: float,
        y: float,
        items: Sequence[str],
        max_width: float,
        *,
        size: float = 12.6,
        line_height: float = 17.5,
        gap: float = 6.0,
        bullet_color: str | None = None,
        text_color: str | None = None,
    ) -> float:
        bcol = bullet_color or self.theme.primary
        tcol = text_color or self.theme.ink
        cy = y
        for item in items:
            self.add(f'<circle cx="{x+4:.1f}" cy="{cy-4.2:.1f}" r="3.1" fill="{bcol}"/>')
            cy = self.text_block(
                x + 15,
                cy,
                item,
                max_width - 15,
                size=size,
                line_height=line_height,
                color=tcol,
            )
            cy += gap
        return cy

    def equation_box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        eq_text: str,
        *,
        label: str = "",
        eq_size: float = 20.0,
        accent: str | None = None,
        subtext: str = "",
    ) -> None:
        t = self.theme
        acc = accent or t.primary
        self.add(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" '
            f'fill="url(#eqGrad)" stroke="{acc}" stroke-width="1.4"/>'
        )
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="5" height="{h:.1f}" rx="2.5" fill="{acc}"/>')
        if label:
            self.text(x + 15, y + 18, label, size=10.2, color=acc, weight=800, letter_spacing=0.6)
        eq_y = y + (h * 0.57 if not subtext else h * 0.50) + (4 if label else 2)
        self.text(x + w / 2 + 2, eq_y, eq_text, size=eq_size, color=t.dark, family="serif", weight=700, anchor="middle")
        if subtext:
            self.text(x + w / 2 + 2, y + h - 11, subtext, size=11.2, color=t.muted, weight=500, anchor="middle")

    def puzzle_and_breakthrough(
        self,
        puzzle_title: str,
        puzzle_text: str,
        breakthrough_title: str,
        master_eq: str,
        eq_subtext: str,
        *,
        eq_size: float = 20.5,
        y: float = 150.0,
        h: float = 114.0,
    ) -> None:
        t = self.theme
        gap = 18
        lw = 740
        rw = W - 68 - gap - lw

        self.add(
            f'<rect x="34" y="{y:.1f}" width="{lw}" height="{h:.1f}" rx="10" '
            f'fill="#FFFFFF" stroke="{t.border}" stroke-width="1.2" filter="url(#cardShadow)"/>'
        )
        self.add(f'<rect x="34" y="{y:.1f}" width="6" height="{h:.1f}" rx="3" fill="{t.highlight}"/>')
        self.text(54, y + 23, puzzle_title.upper(), size=11.5, color=t.highlight, weight=800, letter_spacing=0.7)
        self.text_block(54, y + 43, puzzle_text, lw - 34, size=12.8, line_height=17.8, color=t.ink)

        rx = 34 + lw + gap
        self.equation_box(
            rx,
            y,
            rw,
            h,
            master_eq,
            label=breakthrough_title.upper(),
            eq_size=eq_size,
            accent=t.primary,
            subtext=eq_subtext,
        )

    def bottom_falsifiers(
        self,
        tests: Sequence[tuple[str, str, str]],
        open_boundary: str,
        *,
        y: float = 978.0,
        h: float = 176.0,
    ) -> None:
        t = self.theme
        self.add(
            f'<rect x="34" y="{y:.1f}" width="{W-68}" height="{h:.1f}" rx="10" '
            f'fill="#FFFFFF" stroke="{t.border}" stroke-width="1.2" filter="url(#cardShadow)"/>'
        )
        self.add(
            f'<path d="M 44 {y:.1f} H {W-44} Q {W-34} {y:.1f} {W-34} {y+5:.1f} '
            f'H 34 Q 34 {y:.1f} 44 {y:.1f} Z" fill="{t.dark}"/>'
        )
        self.text(
            52,
            y + 27,
            "WHY IT MATTERS: CONCRETE EXPERIMENTAL & OBSERVATIONAL FALSIFIERS",
            size=13.5,
            color=t.dark,
            weight=800,
            letter_spacing=0.6,
        )
        btxt = "DIRECTLY TESTABLE · TRANSPARENT SCOPE"
        bw = measure_text(btxt, 10.0, bold=True) + 22
        bx = W - 50 - bw
        self.add(
            f'<rect x="{bx:.1f}" y="{y+11:.1f}" width="{bw:.1f}" height="21" rx="10.5" '
            f'fill="{t.ok_soft}" stroke="{t.ok}" stroke-width="0.9"/>'
        )
        self.text(bx + bw / 2, y + 25, btxt, size=10.0, color=t.ok, weight=700, anchor="middle")

        n = len(tests)
        gap = 14
        inner_w = (W - 68) - 32
        cw = (inner_w - gap * (n - 1)) / n
        cy = y + 40
        ch = 92
        colors = [t.primary, t.secondary, t.highlight]
        softs = [t.primary_soft, t.secondary_soft, t.highlight_soft]
        for idx, (tag, headline, detail) in enumerate(tests):
            cx = 50 + idx * (cw + gap)
            col = colors[idx % len(colors)]
            sft = softs[idx % len(softs)]
            self.add(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="7" '
                f'fill="{sft}" stroke="{col}" stroke-opacity="0.35" stroke-width="1"/>'
            )
            self.text(cx + 12, cy + 19, tag.upper(), size=10.2, color=col, weight=800, letter_spacing=0.5)
            self.text(cx + 12, cy + 37, headline, size=12.8, color=t.ink, weight=800)
            self.text_block(cx + 12, cy + 55, detail, cw - 24, size=11.4, line_height=15.5, color=t.muted)

        oy = y + 141
        self.add(
            f'<rect x="50" y="{oy:.1f}" width="{inner_w:.1f}" height="25" rx="5" '
            f'fill="#F1F5F9" stroke="#CBD5E1" stroke-width="0.8"/>'
        )
        self.text(62, oy + 16.5, "**Declared Open Boundaries:** " + open_boundary, size=11.0, color=t.muted)

    def footer(self, left_text: str, right_text: str) -> None:
        t = self.theme
        self.text(36, 1181, left_text, size=11.2, color=t.subtle, weight=600)
        self.text(W - 36, 1181, right_text, size=11.2, color=t.subtle, weight=600, anchor="end")

    def polyline_path(self, pts: Sequence[tuple[float, float]]) -> str:
        return " ".join(f"{'M' if i == 0 else 'L'} {x:.2f} {y:.2f}" for i, (x, y) in enumerate(pts))

    def render(self) -> str:
        defs_str = "\n".join(self.defs)
        body_str = "\n  ".join(self.elems)
        svg = (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="{escape(self.title)}">\n'
            f'  <title>{escape(self.title)}</title>\n'
            f'  <defs>{defs_str}\n  </defs>\n'
            f'  {body_str}\n'
            f'</svg>\n'
        )
        # Strict XML well-formedness check before writing!
        ET.fromstring(svg)
        return svg

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.render(), encoding="utf-8")
