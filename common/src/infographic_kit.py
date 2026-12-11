#!/usr/bin/env python3
"""Shared 4:3 Tufte / visual-proof SVG design kit for the six-paper gr-qc series.

Design principles:
- Pure white monograph page (1600 x 1200, exact 4:3), generous margins, two-column
  layout, zero PowerPoint chrome (no dark banners, drop shadows, pill badges, or
  boxed cards around paragraphs).
- Scholarly CMU Serif typography paired with spaced DejaVu Sans Mono kickers and
  PLATE captions, hairline rules, and restrained two-ink scientific palettes.
- Pure SVG 1.1 (zero <foreignObject>, zero <script>) for identical rendering in
  GitHub's strict SVG <img> sandbox and Inkscape.
- Exact FreeType/Pillow text measurement on local CMU Serif (regular/bold/italic)
  and DejaVu Sans Mono fonts, plus automatic XML well-formedness verification.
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

# Two-column book-spread geometry
M_X = 72.0
CONTENT_W = W - 2 * M_X  # 1456.0
GUTTER = 64.0
COL_W = (CONTENT_W - GUTTER) / 2.0  # 696.0
COL_L = M_X  # 72.0
COL_R = M_X + COL_W + GUTTER  # 832.0
BODY_TOP = 198.0
FOOTER_RULE_Y = 1096.0

SERIF_STACK = "'CMU Serif', 'STIX Two Text', 'Noto Sans Math', 'DejaVu Serif', Georgia, serif"
MONO_STACK = "'DejaVu Sans Mono', 'Liberation Mono', monospace"
SANS_STACK = "'Noto Sans', 'Liberation Sans', Arial, sans-serif"

_FONT_PATHS = {
    ("serif", False, False): "/home/luke/.local/share/fonts/cmunrm.otf",
    ("serif", True, False): "/home/luke/.local/share/fonts/cmunbx.otf",
    ("serif", False, True): "/home/luke/.local/share/fonts/cmunti.otf",
    ("serif", True, True): "/home/luke/.local/share/fonts/cmunbi.otf",
    ("mono", False, False): "/usr/share/fonts/dejavu-sans-mono-fonts/DejaVuSansMono.ttf",
    ("mono", True, False): "/usr/share/fonts/dejavu-sans-mono-fonts/DejaVuSansMono-Bold.ttf",
    ("mono", False, True): "/usr/share/fonts/dejavu-sans-mono-fonts/DejaVuSansMono.ttf",
    ("mono", True, True): "/usr/share/fonts/dejavu-sans-mono-fonts/DejaVuSansMono-Bold.ttf",
    ("sans", False, False): "/usr/share/fonts/google-noto/NotoSans-Regular.ttf",
    ("sans", True, False): "/usr/share/fonts/google-noto/NotoSans-Bold.ttf",
    ("sans", False, True): "/usr/share/fonts/google-noto/NotoSans-Regular.ttf",
    ("sans", True, True): "/usr/share/fonts/google-noto/NotoSans-Bold.ttf",
}
_FONT_CACHE: dict[tuple[str, bool, bool, int], object] = {}


def _get_font(family: str, bold: bool, italic: bool, size: float):
    if ImageFont is None:
        return None
    key = (family, bold, italic, max(6, int(round(size))))
    if key not in _FONT_CACHE:
        p = _FONT_PATHS.get((family, bold, italic))
        if p and Path(p).exists():
            _FONT_CACHE[key] = ImageFont.truetype(p, key[3])
        else:
            _FONT_CACHE[key] = None
    return _FONT_CACHE[key]


def measure_text(
    text: str,
    size: float,
    *,
    family: str = "serif",
    bold: bool = False,
    italic: bool = False,
    letter_spacing: float = 0.0,
) -> float:
    """Measure pixel width of plain text with a small cross-platform safety margin."""
    fnt = _get_font(family, bold, italic, size)
    extra = max(0, len(text) - 1) * letter_spacing
    if fnt is not None:
        return float(fnt.getlength(text)) * 1.045 + extra
    factor = 0.49 if family == "serif" else (0.60 if family == "mono" else 0.54)
    if bold:
        factor *= 1.06
    return len(text) * size * factor + extra


def strip_markup(text: str) -> str:
    """Strip inline **bold**, `italic`, _{sub}, ^{sup} markup for width estimation."""
    s = text.replace("**", "").replace("`", "")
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


def _render_sub_sup(
    segment: str,
    base_size: float,
    *,
    bold: bool = False,
    italic: bool = False,
) -> str:
    """Render _{sub} and ^{sup} inside a plain, bold, or italic segment."""
    out: list[str] = []
    i = 0
    n = len(segment)
    sub_sz = f"{base_size * 0.72:.1f}"
    attrs = ""
    if bold:
        attrs += ' font-weight="700"'
    if italic:
        attrs += ' font-style="italic"'
    while i < n:
        if segment[i : i + 2] == "_{":
            j = segment.find("}", i + 2)
            if j != -1:
                content = escape(segment[i + 2 : j])
                out.append(
                    f'<tspan{attrs} dy="{base_size*0.24:.1f}" font-size="{sub_sz}">{content}</tspan>'
                    f'<tspan{attrs} dy="{-base_size*0.24:.1f}" font-size="{base_size:.1f}">&#8203;</tspan>'
                )
                i = j + 1
                continue
        if segment[i : i + 2] == "^{":
            j = segment.find("}", i + 2)
            if j != -1:
                content = escape(segment[i + 2 : j])
                out.append(
                    f'<tspan{attrs} dy="{-base_size*0.32:.1f}" font-size="{sub_sz}">{content}</tspan>'
                    f'<tspan{attrs} dy="{base_size*0.32:.1f}" font-size="{base_size:.1f}">&#8203;</tspan>'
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
        if attrs:
            out.append(f"<tspan{attrs}>{chunk}</tspan>")
        else:
            out.append(chunk)
    return "".join(out)


def _parse_style_runs(text: str) -> list[tuple[str, bool, bool]]:
    """Split text into (segment, is_bold, is_italic) runs for **bold** and `italic`."""
    runs: list[tuple[str, bool, bool]] = []
    i = 0
    n = len(text)
    while i < n:
        p_b = text.find("**", i)
        p_i = text.find("`", i)
        candidates = [(p, "b") for p in (p_b,) if p != -1] + [(p, "i") for p in (p_i,) if p != -1]
        if not candidates:
            runs.append((text[i:], False, False))
            break
        p, kind = min(candidates, key=lambda x: x[0])
        if p > i:
            runs.append((text[i:p], False, False))
        if kind == "b":
            q = text.find("**", p + 2)
            if q == -1:
                runs.append((text[p + 2 :], True, False))
                break
            runs.append((text[p + 2 : q], True, False))
            i = q + 2
        else:
            q = text.find("`", p + 1)
            if q == -1:
                runs.append((text[p + 1 :], False, True))
                break
            runs.append((text[p + 1 : q], False, True))
            i = q + 1
    return runs


def rich_tspans(text: str, base_size: float) -> str:
    """Convert **bold**, `italic`, _{sub}, ^{sup} into safe SVG <tspan> markup."""
    out: list[str] = []
    for seg, is_b, is_i in _parse_style_runs(text):
        if seg:
            out.append(_render_sub_sup(seg, base_size, bold=is_b, italic=is_i))
    return "".join(out)


def _tokenize_rich_words(text: str) -> list[tuple[str, bool, bool]]:
    """Split rich text into whitespace-separated tokens while keeping glued punctuation intact."""
    runs = _parse_style_runs(text)
    words: list[tuple[str, bool, bool]] = []
    cur_pieces: list[tuple[str, bool, bool]] = []

    def flush():
        if not cur_pieces:
            return
        parts: list[str] = []
        any_b = False
        any_i = False
        for seg, is_b, is_i in cur_pieces:
            if not seg:
                continue
            any_b = any_b or is_b
            any_i = any_i or is_i
            if is_b:
                parts.append(f"**{seg}**")
            elif is_i:
                parts.append(f"`{seg}`")
            else:
                parts.append(seg)
        if parts:
            words.append(("".join(parts), any_b, any_i))
        cur_pieces.clear()

    for seg, is_b, is_i in runs:
        if not seg:
            continue
        sub = seg.split(" ")
        for idx, piece in enumerate(sub):
            if idx > 0:
                flush()
            if piece:
                cur_pieces.append((piece, is_b, is_i))
    flush()
    return words


def _merge_adjacent_runs(line_tokens: list[str]) -> str:
    """Coalesce adjacent **a** **b** or `a` `b` runs so Pango/Inkscape never drops spaces."""
    joined = " ".join(line_tokens)
    while "** **" in joined:
        joined = joined.replace("** **", " ")
    while "` `" in joined:
        joined = joined.replace("` `", " ")
    return joined


def wrap_rich(
    text: str,
    max_width: float,
    size: float,
    *,
    family: str = "serif",
    bold: bool = False,
    italic: bool = False,
) -> list[str]:
    """Word-wrap rich text strictly inside max_width."""
    toks = _tokenize_rich_words(text)
    if not toks:
        return []
    lines: list[str] = []
    cur: list[str] = [toks[0][0]]
    cur_b = toks[0][1]
    cur_i = toks[0][2]
    for tok, is_b, is_i in toks[1:]:
        cand = _merge_adjacent_runs(cur + [tok])
        w = measure_text(
            strip_markup(cand),
            size,
            family=family,
            bold=(bold or cur_b or is_b),
            italic=(italic or cur_i or is_i),
        )
        if w <= max_width:
            cur.append(tok)
            cur_b = cur_b or is_b
            cur_i = cur_i or is_i
        else:
            lines.append(_merge_adjacent_runs(cur))
            cur = [tok]
            cur_b = is_b
            cur_i = is_i
    lines.append(_merge_adjacent_runs(cur))
    return lines


@dataclass(frozen=True)
class EditorialTheme:
    name: str
    accent: str        # Primary scholarly ink (headings, rules, primary curves)
    contrast: str      # Secondary contrast ink (marked vertices, falsifiers, reference curves)
    tint: str          # Quiet borderless strip / soft plot highlight fill
    accent_mid: str    # Lighter structural strokes (dashed iso-lines, thin edges)
    ink: str = "#1A2028"
    muted: str = "#475569"
    subtle: str = "#6B7685"
    rule: str = "#D7DFE8"
    bg: str = "#FFFFFF"


THEMES = {
    "slate": EditorialTheme(
        name="slate",
        accent="#1B4D6B",
        contrast="#A63D24",
        tint="#EDF3F8",
        accent_mid="#6B93AD",
    ),
    "teal": EditorialTheme(
        name="teal",
        accent="#13645D",
        contrast="#A64B23",
        tint="#EAF4F2",
        accent_mid="#67A49E",
    ),
    "bronze": EditorialTheme(
        name="bronze",
        accent="#7A4B1A",
        contrast="#1D4F7A",
        tint="#F6F1EA",
        accent_mid="#B58E63",
    ),
    "indigo": EditorialTheme(
        name="indigo",
        accent="#363078",
        contrast="#A63D24",
        tint="#F0EFF8",
        accent_mid="#7F7BB3",
    ),
}


class EditorialCanvas:
    """Tufte / LaTeX visual-proof SVG 1.1 builder (1600 x 1200, 4:3)."""

    def __init__(self, theme: EditorialTheme, title: str):
        self.theme = theme
        self.title = title
        self.defs: list[str] = []
        self.elems: list[str] = []
        self._init_defs()

    def _init_defs(self) -> None:
        t = self.theme
        self.defs.append(
            f"""
    <marker id="arrAccent" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{t.accent}"/>
    </marker>
    <marker id="arrContrast" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{t.contrast}"/>
    </marker>
    <marker id="arrInk" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{t.ink}"/>
    </marker>
    <marker id="arrMuted" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{t.subtle}"/>
    </marker>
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
        size: float = 14.5,
        color: str | None = None,
        family: str = "serif",
        weight: str | int = "400",
        italic: bool = False,
        anchor: str = "start",
        letter_spacing: float = 0.0,
        rotate: float = 0.0,
    ) -> None:
        col = color or self.theme.ink
        ff = SERIF_STACK if family == "serif" else (MONO_STACK if family == "mono" else SANS_STACK)
        ls = f' letter-spacing="{letter_spacing}"' if letter_spacing else ""
        fs = ' font-style="italic"' if italic else ""
        tr = f' transform="rotate({rotate:.1f} {x:.1f} {y:.1f})"' if rotate else ""
        self.add(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" xml:space="preserve" '
            f'font-family="{ff}" font-size="{size:.1f}" font-weight="{weight}"{fs} fill="{col}"{ls}{tr}>'
            f'{rich_tspans(content, size)}</text>'
        )

    def rule(
        self,
        x1: float,
        y: float,
        x2: float,
        *,
        color: str | None = None,
        width: float = 1.0,
        dashed: bool = False,
    ) -> None:
        col = color or self.theme.rule
        da = ' stroke-dasharray="4,3"' if dashed else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="{width}"{da}/>')

    def page_header(self, kicker: str, title: str, subtitle: str) -> None:
        """Pure white monograph header with mono kicker, serif title, subtitle, and thin rule."""
        t = self.theme
        self.add(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{t.bg}"/>')
        self.text(M_X, 66, kicker, size=12.5, color=t.accent, family="mono", weight=400, letter_spacing=1.3)
        self.text(M_X, 114, title, size=34.5, color=t.ink, family="serif", weight=700)
        self.text(M_X, 147, subtitle, size=15.8, color=t.muted, family="serif", weight=400)
        self.rule(M_X, 168, W - M_X, color=t.accent, width=1.2)

    def section_head(self, x: float, y: float, w: float, title: str, tag: str = "") -> float:
        """Clean editorial section heading with optional right-aligned italic status tag."""
        t = self.theme
        self.text(x, y, title, size=19.2, color=t.accent, family="serif", weight=700)
        if tag:
            self.text(x + w, y, tag, size=13.4, color=t.subtle, family="serif", italic=True, anchor="end")
        return y + 27.0

    def prose(
        self,
        x: float,
        y: float,
        text: str,
        w: float,
        *,
        size: float = 15.1,
        lh: float = 22.6,
        color: str | None = None,
        bold: bool = False,
        italic: bool = False,
        para_gap: float = 11.0,
    ) -> float:
        """Render clean wrapped CMU Serif prose paragraph and return next baseline y."""
        col = color or self.theme.ink
        lines = wrap_rich(text, w, size, family="serif", bold=bold, italic=italic)
        cy = y
        for ln in lines:
            self.text(
                x,
                cy,
                ln,
                size=size,
                color=col,
                family="serif",
                weight=("700" if bold else "400"),
                italic=italic,
            )
            cy += lh
        return cy + para_gap

    def display_eq(
        self,
        x: float,
        y: float,
        w: float,
        eq: str,
        *,
        size: float = 17.5,
        note: str = "",
        pad_top: float = 6.0,
        pad_bottom: float = 16.0,
    ) -> float:
        """Centered displayed equation on open white space (no border box)."""
        t = self.theme
        ey = y + pad_top + size * 0.45
        self.text(x + w / 2.0, ey, eq, size=size, color=t.ink, family="serif", weight=400, anchor="middle")
        ny = ey + pad_bottom
        if note:
            self.text(x + w / 2.0, ey + 19.5, note, size=12.4, color=t.subtle, family="serif", italic=True, anchor="middle")
            ny = ey + 36.0
        return ny

    def plate_caption(self, x: float, y: float, w: float, num: int, caption: str) -> float:
        """Hairline rule + mono PLATE NN + concise serif caption (directly echoing ref1)."""
        t = self.theme
        self.rule(x, y, x + w, color=t.rule, width=0.85)
        tag = f"PLATE {num:02d}"
        cy = y + 19.0
        tag_w = measure_text(tag, 11.2, family="mono", letter_spacing=0.7) + 10.0
        self.text(x, cy, tag, size=11.2, color=t.subtle, family="mono", letter_spacing=0.7)

        # Wrap first line in remaining width, subsequent lines across full w
        first_w = w - tag_w
        toks = _tokenize_rich_words(caption)
        if not toks:
            return cy + 16.0

        # Build first line
        line1: list[str] = []
        b1 = i1 = False
        idx = 0
        while idx < len(toks):
            tok, tb, ti = toks[idx]
            cand = _merge_adjacent_runs(line1 + [tok])
            mw = measure_text(strip_markup(cand), 12.8, family="serif", bold=(b1 or tb), italic=(i1 or ti))
            if mw <= first_w or not line1:
                line1.append(tok)
                b1 = b1 or tb
                i1 = i1 or ti
                idx += 1
            else:
                break
        self.text(x + tag_w, cy, _merge_adjacent_runs(line1), size=12.8, color=t.muted, family="serif")
        cy += 18.0

        if idx < len(toks):
            rest_toks = toks[idx:]
            cur = [rest_toks[0][0]]
            cb, ci = rest_toks[0][1], rest_toks[0][2]
            for tok, tb, ti in rest_toks[1:]:
                cand = _merge_adjacent_runs(cur + [tok])
                mw = measure_text(strip_markup(cand), 12.8, family="serif", bold=(cb or tb), italic=(ci or ti))
                if mw <= w:
                    cur.append(tok)
                    cb = cb or tb
                    ci = ci or ti
                else:
                    self.text(x, cy, _merge_adjacent_runs(cur), size=12.8, color=t.muted, family="serif")
                    cy += 18.0
                    cur = [tok]
                    cb, ci = tb, ti
            self.text(x, cy, _merge_adjacent_runs(cur), size=12.8, color=t.muted, family="serif")
            cy += 18.0
        return cy + 10.0

    def summary_strip(
        self,
        x: float,
        y: float,
        w: float,
        items: Sequence[str],
        *,
        h: float = 36.0,
        size: float = 14.5,
    ) -> float:
        """Single quiet borderless pale-tint invariant strip (mirroring ref3)."""
        t = self.theme
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{t.tint}"/>')
        n = len(items)
        if n > 0:
            step = w / n
            for idx, it in enumerate(items):
                cx = x + step * (idx + 0.5)
                self.text(cx, y + h * 0.64, it, size=size, color=t.ink, family="serif", weight=700, anchor="middle")
        return y + h + 16.0

    def booktabs_table(
        self,
        x: float,
        y: float,
        w: float,
        headers: Sequence[str],
        rows: Sequence[Sequence[str]],
        col_fracs: Sequence[float],
        *,
        row_h: float = 24.5,
        font_size: float = 12.6,
        accent_col: int | None = None,
    ) -> float:
        """Minimalist LaTeX booktabs table (top, mid, bottom rules; zero vertical lines)."""
        t = self.theme
        xs = [x]
        for f in col_fracs[:-1]:
            xs.append(xs[-1] + f * w)

        self.rule(x, y, x + w, color=t.ink, width=1.1)
        hy = y + 17.5
        for cx, htxt in zip(xs, headers):
            self.text(cx + 2, hy, htxt, size=font_size - 0.3, color=t.accent, family="serif", weight=700)
        self.rule(x, y + 24.0, x + w, color=t.rule, width=0.9)

        ry = y + 41.5
        for r_idx, row in enumerate(rows):
            for c_idx, (cx, cell) in enumerate(zip(xs, row)):
                col = t.accent if (accent_col is not None and c_idx == accent_col) else (t.ink if c_idx == 0 else t.muted)
                wt = 700 if c_idx == 0 else 400
                self.text(cx + 2, ry, cell, size=font_size, color=col, family="serif", weight=wt)
            ry += row_h

        bot_y = ry - row_h + 8.5
        self.rule(x, bot_y, x + w, color=t.ink, width=1.1)
        return bot_y + 18.0

    def page_footer(self, thesis: str, left_colophon: str, right_meta: str, page_str: str) -> None:
        """Thin hairline, centered italic thesis sentence, and quiet colophon line."""
        t = self.theme
        self.rule(M_X, FOOTER_RULE_Y, W - M_X, color=t.rule, width=0.9)
        self.text(W / 2.0, FOOTER_RULE_Y + 30.0, thesis, size=14.6, color=t.ink, family="serif", italic=True, anchor="middle")
        self.text(M_X, 1166.0, left_colophon, size=12.4, color=t.subtle, family="serif")
        self.text(W - M_X - 58.0, 1166.0, right_meta, size=12.2, color=t.subtle, family="serif", anchor="end")
        self.text(W - M_X, 1166.0, page_str, size=12.6, color=t.subtle, family="serif", anchor="end")

    def polyline_path(self, pts: Sequence[tuple[float, float]]) -> str:
        return " ".join(f"{'M' if i == 0 else 'L'} {x:.2f} {y:.2f}" for i, (x, y) in enumerate(pts))

    def render(self) -> str:
        defs_str = "\n".join(self.defs)
        body_str = "\n  ".join(self.elems)
        svg = (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'preserveAspectRatio="xMidYMid meet" style="background-color:{self.theme.bg}" '
            f'role="img" aria-label="{escape(self.title)}">\n'
            f'  <title>{escape(self.title)}</title>\n'
            f'  <defs>{defs_str}\n  </defs>\n'
            f'  {body_str}\n'
            f'</svg>\n'
        )
        root = ET.fromstring(svg)
        # Strict automated audit: ensure zero unparsed inline markup tokens leak into rendered text!
        for el in root.iter():
            for txt in (el.text, el.tail):
                if not txt:
                    continue
                for bad in ("_{", "^{", "**", "`"):
                    if bad in txt:
                        raise ValueError(f"Unparsed inline markup token {bad!r} leaked into SVG text: {txt!r}")
        return svg

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.render(), encoding="utf-8")
