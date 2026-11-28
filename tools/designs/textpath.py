"""Text as SVG paths (no font needed to show or print the design), shaped with HarfBuzz so Hebrew, Arabic and
Devanagari join and order correctly. Used by the Faith designs (Nov 2026)."""
import functools
import pathlib

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = pathlib.Path(__file__).resolve().parents[1] / "fonts"
FILES = {
    "cinzel": "Cinzel[wght].ttf",
    "playfair": "PlayfairDisplay-Italic[wght].ttf",
    "cormorant": "CormorantGaramond-SemiBoldItalic.ttf",
    "jost": "Jost[wght].ttf",
    "josefin": "JosefinSans[wght].ttf",
    "dmserif": "DMSerifDisplay-Regular.ttf",
    "caveat": "Caveat-SemiBold.ttf",
    "dancing": "DancingScript-SemiBold.ttf",
    "bebas": "BebasNeue-Regular.ttf",
    "gurmukhi": "noto-serif-gurmukhi-700.ttf",
    "hebrew": "frank-ruhl-libre-hebrew-700-normal.ttf",
    "arabic": "amiri-arabic-700-normal.ttf",
    "deva": "noto-serif-devanagari-devanagari-600-normal.ttf",
}


@functools.lru_cache(None)
def _font(name, wght):
    path = FONTS / FILES[name]
    data = path.read_bytes()
    face = hb.Face(data)
    font = hb.Font(face)
    tt = TTFont(str(path))
    if "fvar" in tt and wght:
        font.set_variations({"wght": wght})
        from fontTools.varLib.instancer import instantiateVariableFont
        tt = instantiateVariableFont(tt, {"wght": wght})
    return font, tt, tt["head"].unitsPerEm


def measure(s, name, size, ls=0, wght=None):
    font, tt, upm = _font(name, wght)
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    k = size / upm
    return sum(p.x_advance for p in buf.glyph_positions) * k + ls * max(0, len(buf.glyph_infos) - 1)


def path(s, x, y, name, size, fill, anchor="middle", ls=0, wght=None, extra=""):
    """One line of text as a <path>, baseline at y. anchor: start | middle | end."""
    font, tt, upm = _font(name, wght)
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    k = size / upm
    width = sum(p.x_advance for p in buf.glyph_positions) * k + ls * max(0, len(buf.glyph_infos) - 1)
    x0 = x - width / 2 if anchor == "middle" else (x - width if anchor == "end" else x)
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    cx = x0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        g = order[info.codepoint]
        tp = TransformPen(pen, (k, 0, 0, -k, cx + pos.x_offset * k, y - pos.y_offset * k))
        gs[g].draw(tp)
        cx += pos.x_advance * k + ls
    d = pen.getCommands()
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def fit(s, name, size, max_w, ls=0, wght=None):
    """The biggest size up to `size` that keeps the line within max_w."""
    w = measure(s, name, size, ls, wght)
    return size if w <= max_w else size * max_w / w


# ---- CJK (Tao Te Ching, Zen): the font comes in unicode-range chunks; each character is drawn from the chunk that has it.
@functools.lru_cache(None)
def _cjk_fonts():
    out = []
    for f in sorted((FONTS / "cjk").glob("*.ttf")):
        tt = TTFont(str(f))
        out.append((tt, tt.getBestCmap(), tt["head"].unitsPerEm))
    return out


def _cjk_find(ch):
    for tt, cm, upm in _cjk_fonts():
        if ord(ch) in cm:
            return tt, cm[ord(ch)], upm
    raise KeyError(f"no CJK glyph for {ch!r}; add its chunk to tools/fonts/cjk")


_plain_measure, _plain_path = measure, path


def measure(s, name, size, ls=0, wght=None):  # noqa: F811
    if name != "cjk":
        return _plain_measure(s, name, size, ls, wght)
    return sum(_cjk_find(c)[0]["hmtx"][_cjk_find(c)[1]][0] * size / _cjk_find(c)[2] for c in s) + ls * max(0, len(s) - 1)


def path(s, x, y, name, size, fill, anchor="middle", ls=0, wght=None, extra=""):  # noqa: F811
    if name != "cjk":
        return _plain_path(s, x, y, name, size, fill, anchor, ls, wght, extra)
    width = measure(s, name, size, ls)
    cx = x - width / 2 if anchor == "middle" else (x - width if anchor == "end" else x)
    parts = []
    for c in s:
        tt, g, upm = _cjk_find(c)
        k = size / upm
        gs = tt.getGlyphSet()
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        parts.append(pen.getCommands())
        cx += tt["hmtx"][g][0] * k + ls
    return f'<path d="{" ".join(parts)}" fill="{fill}"{extra}/>'


def fit(s, name, size, max_w, ls=0, wght=None):  # noqa: F811
    w = measure(s, name, size, ls, wght)
    return size if w <= max_w else size * max_w / w
