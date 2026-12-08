"""Every design with words is drawn in the 10 site languages (Nov 2026). tools/designs/svg_i18n.py writes
designs/<col>/<slug>-<lang>.svg next to the English one; here those versions join their collection: listed right
after the English design, with `langs` (slug -> language), `alt` (slug -> the same design in every language) and a
title in that language, as the Faith collections already have. Designs with no words to translate (or none yet) have
no versions and are shown whatever the language."""
import importlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"]
NATIVE = {"en": "English", "pt": "Português", "es": "Español", "fr": "Français", "fil": "Tagalog", "vi": "Tiếng Việt",
          "zh": "中文", "ko": "한국어", "ru": "Русский", "ar": "العربية"}


import json as _json
import re as _re
# Dec 2026: the poster names in every language, with the right capitals (Nova York, not Nova york)
_PAINTED = _json.loads((ROOT / "tools" / "painted_titles.json").read_text())
_LOW = {"pt": {"de", "da", "do", "das", "dos", "e"}, "es": {"de", "del", "la", "los", "las", "y"},
        "fr": {"de", "du", "des", "la", "le", "les", "et"}, "fil": {"ng", "sa", "at", "de"}, "vi": {"de"}, "ru": {"де", "водопад", "горы", "побережье", "стена", "долина", "озеро"}}


def _caps(t, lang):
    """An all-capitals name written the way a name is written: every word capitalised but the little ones."""
    if lang in ("zh", "ko", "ar") or not all(c.isupper() for c in t if c.isalpha()):
        return t
    out = []
    for i, w in enumerate(t.split(" ")):
        parts = _re.split(r"([-'’])", w)
        ws = []
        for k, p in enumerate(parts):
            lo = p.lower()
            if p in ("-", "'", "’") or not p:
                ws.append(p)
            elif (i or k) and lo in _LOW.get(lang, ()):
                ws.append(lo)
            elif len(p) <= 3 and p.isupper() and p in ("DC", "USA", "NYC", "UK"):
                ws.append(p)
            else:
                ws.append(lo[:1].upper() + lo[1:])
        out.append("".join(ws))
    return " ".join(out)


def _table(col):
    # Watercolor Cities (Dec 2026) are the same cities as City Sketches: same words to translate
    col = {"watercolor-cities": "city-sketches"}.get(col, col)
    sys.path.insert(0, str(ROOT / "tools" / "designs"))
    try:
        return importlib.import_module(f"design_i18n.{col.replace('-', '_')}")
    except ModuleNotFoundError:
        return None


def _title(mod, slug, lang, english):
    import svg_i18n as S
    named = getattr(mod, "NAMES", None)
    if isinstance(named, dict) and isinstance(named.get(slug), dict) and named[slug].get(lang):   # written by hand: used as is
        return f"{named[slug][lang]} · {NATIVE[lang]}"
    lines = getattr(mod, "TITLE", {}).get(slug)
    if lines:
        T = S.table(mod.__name__.split(".")[-1].replace("_", "-"), slug)
        parts = [S.translate(T, l, lang) or l for l in lines]
        t = ("" if lang == "zh" else " ").join(p.strip() for p in parts).strip(" ,.:;，。、：“”«»\"")
        t = t[:1].upper() + t[1:] if lang not in ("zh", "ko", "ar") else t
        t = _caps(t, lang)
        return f"{t} · {NATIVE[lang]}"
    import svg_i18n as S
    T = S.table(mod.__name__.split(".")[-1].replace("_", "-"), slug)
    for cand in (english, english.removeprefix("The "), english.replace(" and ", " & ")):
        t = S.translate(T, cand, lang)
        if t:
            t = t.strip(" ,.:;，。、：“”«»\"")
            if lang not in ("zh", "ko", "ar"):
                t = _caps(t, lang)
                t = t[:1].upper() + t[1:]
            return f"{t} · {NATIVE[lang]}"
    lines = _big_lines(mod.__name__.split(".")[-1].replace("_", "-"), slug)
    parts = [S.translate(T, l, lang) for l in lines]
    if any(parts):
        parts = [l if p is None else p for l, p in zip(lines, parts)]
        t = ("" if lang == "zh" else " ").join(p.strip() for p in parts if p).strip(" ,.:;，。、：“”«»\"")
        if lang not in ("zh", "ko", "ar"):
            t = _caps(t, lang)
            t = t[:1].upper() + t[1:]
        return f"{t} · {NATIVE[lang]}"
    return f"{english} · {NATIVE[lang]}"


def _big_lines(col, slug):
    """The design's biggest lines, in order: the words a title would be made of when the table has no TITLE for it."""
    import html
    import svg_i18n as S
    try:
        svg = (ROOT / "designs" / col / f"{slug}.svg").read_text()
    except FileNotFoundError:
        return []
    out, cur, px, pf = [], "", None, None

    def add(t, f):
        t = t.strip()
        if len(t) > 1 and t not in [o[0] for o in out]:
            out.append((t, f))
    for m in S.TEXT_RE.finditer(svg):
        a = dict(S.ATTR_RE.findall(m.group(1)))
        t = html.unescape(m.group(2))
        try:
            f = float(a.get("font-size", "0"))
        except ValueError:
            f = 0
        if len(t) == 1 and "x" in a:
            if cur and px is not None and float(a["x"]) > px and f == pf:
                cur += t
            else:
                add(cur, pf or 0)
                cur = t
            px, pf = float(a["x"]), f
            continue
        add(cur, pf or 0)
        cur, px = "", None
        add(t, f)
    add(cur, pf or 0)
    if not out:
        return []
    top = max(f for _, f in out)
    return [t for t, f in out if f >= 0.6 * top][:3]


def apply(cols, archive):
    arch = {c["slug"]: c for c in archive}
    for c in cols:
        if c["slug"].startswith("faith-") or c.get("langs"):
            continue
        mod = _table(c["slug"])
        if mod is None:
            continue
        d = ROOT / "designs" / c["slug"]
        langs, alt = {}, {}

        def grow(lst):
            out = []
            for s in lst:
                out.append(s)
                # the painted designs (tools/painted.py) are pictures, not SVGs: their versions are only the WebP
                vs = [(l, f"{s}-{l}") for l in LANGS if (d / f"{s}-{l}.svg").exists()
                      or (ROOT / "assets" / "art" / c["slug"] / f"{s}-{l}.webp").exists()]
                if not vs:
                    continue
                group = {"en": s, **{l: v for l, v in vs}}
                langs[s] = "en"
                alt[s] = group
                eng = c["titles"].get(s) or s.replace("-", " ").title()
                for l, v in vs:
                    out.append(v)
                    langs[v], alt[v] = l, group
                    base = s[: -len("-poster")] if s.endswith("-poster") else s   # a new poster: the words of the old one
                    pt = _PAINTED.get(f"{c['slug']}/{base}", {}).get(l) if v.endswith(f"-poster-{l}") or c["slug"] == "watercolor-cities" or base.endswith("-painted") else None
                    t = f"{pt} · {NATIVE[l]}" if pt else _title(mod, base, l, eng.replace(" Classic", "").replace(" Retro", ""))
                    c["titles"][v] = t.replace(" · ", " Retro · ", 1) if eng.endswith(" Retro") else t
            return out
        order = grow(c["order"])
        more = grow(c.get("more", []))   # the designs behind "See more", in every language too
        if not langs:
            continue
        c["order"], c["langs"], c["alt"] = order, langs, alt
        if "more" in c:
            c["more"] = more
        a = arch.get(c["slug"])
        if a is not None:
            a["titles"].update({v: c["titles"][v] for v in langs if v in c["titles"]})
            a["order"] += [v for v in order + more if v not in a["order"]]
