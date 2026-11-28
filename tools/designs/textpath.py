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
    "anton": "Anton-Regular.ttf",
    "mono": "DMMono-Medium.ttf",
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
    # fallbacks with Cyrillic and Vietnamese (Nov 2026, the site in 10 languages)
    "notoserif": "noto-serif-700-normal.ttf",
    "notoserif-it": "noto-serif-600-italic.ttf",
    "oswald": "oswald-600-normal.ttf",
    "marck": "marck-script-400.ttf",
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
    rank = lambda f: (0 if "-sc-" in f.name else 1 if "-tc-" in f.name else 2, f.name)   # simplified Chinese shapes first
    for f in sorted((FONTS / "cjk").glob("*.ttf"), key=rank):
        tt = TTFont(str(f))
        out.append((tt, tt.getBestCmap(), tt["head"].unitsPerEm))
    return out


def _cjk_find(ch):
    for tt, cm, upm in _cjk_fonts():
        if ord(ch) in cm:
            return tt, cm[ord(ch)], upm
    raise KeyError(f"no CJK glyph for {ch!r}; add its chunk to tools/fonts/cjk")


_plain_measure, _plain_path = measure, path


def _plain_covers(c):
    return ord(c) in TTFont(str(FONTS / FILES["notoserif"])).getBestCmap() if "notoserif" in FILES else False


def _cjk_adv(c, size):
    if c == " ":
        return size * 0.3
    if c == "\u3000":
        return size
    try:
        tt, g, upm = _cjk_find(c)
        return tt["hmtx"][g][0] * size / upm
    except KeyError:
        return _plain_measure(c, "notoserif", size * 0.9)


def measure(s, name, size, ls=0, wght=None):  # noqa: F811
    if name != "cjk":
        return _plain_measure(s, name, size, ls, wght)
    return sum(_cjk_adv(c, size) for c in s) + ls * max(0, len(s) - 1)


def path(s, x, y, name, size, fill, anchor="middle", ls=0, wght=None, extra=""):  # noqa: F811
    if name != "cjk":
        return _plain_path(s, x, y, name, size, fill, anchor, ls, wght, extra)
    width = measure(s, name, size, ls)
    cx = x - width / 2 if anchor == "middle" else (x - width if anchor == "end" else x)
    parts = []
    for c in s:
        if c in " \u3000":
            cx += _cjk_adv(c, size) + ls
            continue
        try:
            tt, g, upm = _cjk_find(c)
        except KeyError:
            if not _plain_covers(c):
                raise
            sub = _plain_path(c, cx, y, "notoserif", size * 0.9, fill, anchor="start")   # digits, colons and Latin letters in a CJK line
            parts.append(sub.split('d="', 1)[1].split('"', 1)[0])
            cx += _plain_measure(c, "notoserif", size * 0.9) + ls
            continue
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



# ---- every language (Nov 2026): a font that lacks a letter hands the line to a close font that has it ----
_core_measure, _core_path = measure, path
_cjk_measure, _cjk_path = None, None

FALLBACK = {
    "cinzel": ["notoserif"], "dmserif": ["notoserif"], "playfair": ["notoserif-it"], "cormorant": ["notoserif-it", "playfair"],
    "jost": ["josefin", "notoserif"], "josefin": ["jost", "notoserif"], "dancing": ["caveat", "marck", "notoserif-it"],
    "caveat": ["dancing", "notoserif-it"], "bebas": ["oswald"], "anton": ["oswald"], "mono": ["jost", "notoserif"],
}


@functools.lru_cache(None)
def _cmap(name):
    return TTFont(str(FONTS / FILES[name])).getBestCmap()


def _covers(name, s):
    cm = _cmap(name)
    return all(ord(c) in cm or c in " \u00a0\u200c\u200d" for c in s)


def script_font(s):
    """A font for a whole line in a script the Latin fonts don't have (None for Latin, Cyrillic, Vietnamese)."""
    for c in s:
        o = ord(c)
        if 0x3040 <= o <= 0x30FF or 0x3400 <= o <= 0x9FFF or 0xF900 <= o <= 0xFAFF or 0xAC00 <= o <= 0xD7AF or 0x1100 <= o <= 0x11FF or 0x3130 <= o <= 0x318F:
            return "cjk"
        if 0x0600 <= o <= 0x06FF or 0xFB50 <= o <= 0xFDFF or 0xFE70 <= o <= 0xFEFF:
            return "arabic"
        if 0x0590 <= o <= 0x05FF:
            return "hebrew"
        if 0x0900 <= o <= 0x097F:
            return "deva"
        if 0x0A00 <= o <= 0x0A7F:
            return "gurmukhi"
    return None


def resolve(s, name):
    """The font that will really draw `s` when `name` is asked for."""
    if name == "cjk":
        return name
    sf = script_font(s)
    if sf and sf != name:
        return sf
    if name not in FILES or _covers(name, s):
        return name
    for alt in FALLBACK.get(name, []) + ["notoserif"]:
        if _covers(alt, s):
            return alt
    return name


def measure(s, name, size, ls=0, wght=None):  # noqa: F811
    r = resolve(s, name)
    return _core_measure(s, r, size, ls, wght if r == name else (wght if r in ("cinzel", "playfair", "jost", "josefin") else None))


def path(s, x, y, name, size, fill, anchor="middle", ls=0, wght=None, extra=""):  # noqa: F811
    r = resolve(s, name)
    return _core_path(s, x, y, r, size, fill, anchor, ls, wght if r == name else (wght if r in ("cinzel", "playfair", "jost", "josefin") else None), extra)


def fit(s, name, size, max_w, ls=0, wght=None):  # noqa: F811
    w = measure(s, name, size, ls, wght)
    return size if w <= max_w else size * max_w / w


# ---- right-to-left lines (Arabic) that also hold numbers or Latin, like "المزامير 23:1": HarfBuzz shapes one direction
# per run and doesn't reorder, so each run is shaped on its own and the runs are laid out right to left. Arabic letters
# are joined, so letter spacing is dropped for them.
import re as _re

_LTR_RUN = _re.compile(r"[0-9A-Za-zÀ-ɏ][0-9A-Za-zÀ-ɏ:.,\-–/' ]*[0-9A-Za-zÀ-ɏ]|[0-9A-Za-zÀ-ɏ]")
_one_measure, _one_path = measure, path


def _bidi_runs(s):
    out, i = [], 0
    for m in _LTR_RUN.finditer(s):
        if m.start() > i:
            out.append(s[i:m.start()])
        out.append(m.group())
        i = m.end()
    if i < len(s):
        out.append(s[i:])
    res = []
    for r in out:   # spaces between runs stay between them once the runs are reversed
        m = _re.match(r"^(\s*)(.*?)(\s*)$", r, _re.S)
        res += [t for t in m.groups() if t]
    return res


_MIRROR = str.maketrans("()«»[]{}<>", ")(»«][}{><")


def _split_uncovered(runs, font):
    """Punctuation the Arabic font doesn't have («», –, …, ·, brackets) becomes its own run, drawn in a font that has it."""
    cm = _cmap(font)
    out = []
    for r in runs:
        if _LTR_RUN.fullmatch(r) or not r.strip():
            out.append(r)
            continue
        cur, bad = "", None
        for ch in r:
            b = ord(ch) not in cm and not ch.isspace()
            if cur and b != bad:
                out.append(cur)
                cur = ""
            cur += ch
            bad = b
        if cur:
            out.append(cur)
    return out


def _rtl(s, name):
    return resolve(s, name) in ("arabic", "hebrew")


def measure(s, name, size, ls=0, wght=None):  # noqa: F811
    if not _rtl(s, name):
        return _one_measure(s, name, size, ls, wght)
    r = resolve(s, name)
    return sum(_one_measure(_rtl_run(run, r), r, size, 0, None) for run in _split_uncovered(_bidi_runs(s), r))


def _rtl_run(run, font):
    """A run inside right-to-left text: brackets and quotes that aren't in the font are mirrored, as a browser would."""
    if _LTR_RUN.fullmatch(run) or all(ord(c) in _cmap(font) for c in run):
        return run
    return run.translate(_MIRROR)


def path(s, x, y, name, size, fill, anchor="middle", ls=0, wght=None, extra=""):  # noqa: F811
    if not _rtl(s, name):
        return _one_path(s, x, y, name, size, fill, anchor, ls, wght, extra)
    r = resolve(s, name)
    runs = [_rtl_run(x, r) for x in _split_uncovered(_bidi_runs(s), r)][::-1]   # visual order, left to right
    ws = [_one_measure(run, r, size, 0, None) for run in runs]
    total = sum(ws)
    cx = x - total / 2 if anchor == "middle" else (x - total if anchor == "end" else x)
    parts = []
    for run, w in zip(runs, ws):
        if run.strip():
            parts.append(_one_path(run, cx, y, r, size, fill, "start", 0, None, extra))
        cx += w
    return "".join(parts)


def fit(s, name, size, max_w, ls=0, wght=None):  # noqa: F811
    w = measure(s, name, size, ls, wght)
    return size if w <= max_w else size * max_w / w
