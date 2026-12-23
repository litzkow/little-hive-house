"""Draws a finished design in another language (Nov 2026: the whole site in the 10 site languages).

The design generators write English SVGs with <text> elements. localize() swaps the words of every <text> whose words are
in the collection's table (design_i18n/<collection>.py) for the translation, drawn as a <path> with textpath (HarfBuzz),
so Chinese, Korean, Arabic (right to left), Russian and Vietnamese come out right whatever the browser has installed.
The translation keeps the place and look of the English line: same spot, same anchor, same colour, the font of the
English (or the closest font that has the letters), and it is fitted to the room the English line had, so a longer
phrase gets a little smaller instead of running into the picture. Lines not in the table (names, numbers, words in the
design's own language, like "saudade" or "Sláinte") stay exactly as they are.

    python3 tools/designs/svg_i18n.py [collection ...]      writes designs/<col>/<slug>-<lang>.svg for every shown design
"""
import html
import importlib
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import textpath as TP  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
LANGS = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"]
CASELESS = {"zh", "ko", "ar"}

TEXT_RE = re.compile(r"<text\b([^>]*)>([^<]*)</text>")
ATTR_RE = re.compile(r'([a-zA-Z:-]+)="([^"]*)"')
KEEP = {"fill", "stroke", "stroke-width", "stroke-linejoin", "opacity", "transform", "mask", "paint-order", "clip-path",
        "stroke-dasharray", "fill-opacity", "stroke-opacity", "filter"}


def font_of(a):
    """(textpath font, weight) for the SVG font attributes."""
    fam = a.get("font-family", "").lower()
    for key, name, w in (("playfair", "playfair", 700), ("bebas", "bebas", None), ("anton", "anton", None), ("cinzel", "cinzel", 600),
                         ("dm serif", "dmserif", None), ("josefin", "josefin", 700), ("dm mono", "mono", None), ("jost", "jost", 500),
                         ("cormorant", "cormorant", None), ("caveat", "caveat", None), ("dancing", "dancing", None)):
        if key in fam:
            if a.get("font-weight", "").isdigit() and w:
                w = int(a["font-weight"])
            return name, w
    return "notoserif", None


def module(col):
    try:
        return importlib.import_module(f"design_i18n.{col.replace('-', '_')}")
    except ModuleNotFoundError:
        return None


def table(col, slug=None):
    """The collection's lines, with the lines of one design on top (a word can mean something else in another design:
    "merry" in "merry & bright" and in "merry Christmas")."""
    m = module(col)
    if m is None:
        return {}
    T = dict(m.T)
    if slug:
        T.update(getattr(m, "D", {}).get(slug, {}))
    return T


def norm(s):
    return " ".join(html.unescape(s).replace("’", "'").replace("‘", "'").split()).casefold()


def cased(orig, t, lang):
    if lang in CASELESS:
        return t
    letters = [c for c in orig if c.isalpha()]
    if letters and all(c.isupper() for c in letters):
        return t.upper()
    if letters and all(c.islower() for c in letters):
        return t[:1].lower() + t[1:] if not t[:2].isupper() else t
    return t


def translate(T, s, lang):
    e = T.get(norm(s))
    if e is not None and e.get(lang) == "":
        return ""
    if not e or lang not in e or e[lang] is None:
        return None
    return cased(html.unescape(s).strip(), e[lang], lang)


def _lines(svg):
    """For each line of words, which time it appears in the design (1, 2...): "HOME" at the top and at the bottom of
    "home sweet home" are HOME@1 and HOME@2. The shadow, edge and clip copies of one line sit within a fraction of the
    letter size, so they count as the same line."""
    seen = {}
    for m in TEXT_RE.finditer(svg):
        a = dict(ATTR_RE.findall(m.group(1)))
        if "y" not in a:
            continue
        k, y, sz = norm(m.group(2)), float(a["y"]), float(a.get("font-size", "20"))
        ys = seen.setdefault(k, [])
        if not any(abs(y - y0) < 0.2 * sz for y0 in ys):
            ys.append(y)
    return seen


def _runs(svg, T, lang, grow):
    """Words drawn one letter at a time (bouncy or curved lettering: "hello FALL", "pumpkin PATCH"): a run of one-letter
    <text>s in the same font and size, left to right. A run whose word is in the table becomes one line in that
    language, over the same width and baseline (the letters of the translation don't bounce)."""
    toks = [(m.start(), m.end(), dict(ATTR_RE.findall(m.group(1))), html.unescape(m.group(2))) for m in TEXT_RE.finditer(svg)]
    runs, cur = [], []
    for t in toks:
        a, ch = t[2], t[3]
        ok = len(ch) == 1 and "x" in a and "y" in a
        if ok and cur:
            p = cur[-1]
            same = (a.get("font-family") == p[2].get("font-family") and a.get("font-size") == p[2].get("font-size")
                    and float(a["x"]) > float(p[2]["x"]) and not svg[p[1]:t[0]].strip())
            if not same:
                runs.append(cur)
                cur = []
        if ok:
            cur.append(t)
        else:
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    out, last, n = [], 0, 0
    for r in runs:
        if len(r) < 2:
            continue
        word = "".join(t[3] for t in r)
        tr = translate(T, word, lang)
        if tr is None:
            continue
        a0 = r[0][2]
        font, w = font_of(a0)
        size = float(a0.get("font-size", "20"))
        x0 = float(a0["x"])
        x1 = float(r[-1][2]["x"]) + TP.measure(r[-1][3], font, size, 0, w)
        y = sum(float(t[2]["y"]) for t in r) / len(r)
        cx, w0 = (x0 + x1) / 2, x1 - x0
        room = max(w0, min(w0 * grow, 2 * min(cx, 600 - cx) - 56))
        fs = TP.fit(tr, font, size * (0.92 if TP.resolve(tr, font) == "arabic" else 1), room, 0, w) if tr else size
        keep = "".join(f' {k}="{v}"' for k, v in a0.items() if k in KEEP and k not in ("fill", "transform"))
        d = TP.path(tr, cx, y, font, fs, "__F__", "middle", 0, w, keep).replace(' fill="__F__"', f' fill="{a0["fill"]}"' if "fill" in a0 else "") if tr else ""
        out.append(svg[last:r[0][0]])
        out.append(d)
        last = r[-1][1]
        n += 1
    out.append(svg[last:])
    return "".join(out), n


TP_RE = re.compile(r"<text\b([^>]*)><textPath\b([^>]*)>([^<]*)</textPath></text>")


def _curve(d, n=600):
    """Points along an SVG path, by length: (cumulative lengths, points)."""
    from svgpathtools import parse_path
    P = parse_path(d)
    pts = [P.point(i / n) for i in range(n + 1)]
    acc = [0.0]
    for a, b in zip(pts, pts[1:]):
        acc.append(acc[-1] + abs(b - a))
    return acc, pts


def _at(acc, pts, s):
    import bisect
    s = max(0.0, min(acc[-1], s))
    i = max(1, min(len(acc) - 1, bisect.bisect_left(acc, s)))
    a, b = pts[i - 1], pts[i]
    seg = (acc[i] - acc[i - 1]) or 1e-9
    t = (s - acc[i - 1]) / seg
    p = a + (b - a) * t
    tan = (b - a) / (abs(b - a) or 1e-9)
    return p, tan


def _curved(svg, T, lang, grow):
    """Lines set along a curve (<textPath>: the ring of a plate, a ribbon): the translation is drawn flat and bent onto
    the same curve, so any script (Arabic joined, Chinese) follows it."""
    n = 0

    def sub(m):
        nonlocal n
        a = dict(ATTR_RE.findall(m.group(1)))
        b = dict(ATTR_RE.findall(m.group(2)))
        t = translate(T, m.group(3), lang)
        if t is None:
            return m.group(0)
        ref = (b.get("href") or b.get("xlink:href") or "").lstrip("#")
        pm = re.search(r'<path\b[^>]*\bid="' + re.escape(ref) + r'"[^>]*\bd="([^"]*)"', svg) or \
            re.search(r'<path\b[^>]*\bd="([^"]*)"[^>]*\bid="' + re.escape(ref) + r'"', svg)
        if not pm:
            return m.group(0)
        acc, pts = _curve(pm.group(1))
        L = acc[-1]
        font, w = font_of(a)
        size = float(a.get("font-size", "20"))
        ls = float(a.get("letter-spacing", "0") or 0)
        off = b.get("startOffset", "0")
        start = L * float(off[:-1]) / 100 if off.endswith("%") else float(off or 0)
        anchor = b.get("text-anchor") or a.get("text-anchor") or "start"
        src = html.unescape(m.group(3)).strip()
        w0 = TP.measure(src, font, size, ls, w)
        avail = L if anchor == "middle" else L - start
        r = TP.resolve(t, font)
        if r == "arabic":
            ls = 0
        fs = TP.fit(t, font, size * (0.92 if r == "arabic" else 1), max(w0, min(w0 * grow, avail * 0.96)), ls, w)
        tw = TP.measure(t, font, fs, ls, w)
        x0 = start - tw / 2 if anchor == "middle" else (start - tw if anchor == "end" else start)
        flat = TP.path(t, 0, 0, font, fs, "__F__", "start", ls, w, "")

        def warp(dm):
            # the pen writes absolute M L H V Q C Z; H and V become L so every point can be bent
            toks = re.findall(r"[MLHVQCZmlhvqcz]|-?\d*\.?\d+(?:e-?\d+)?", dm.group(1))
            out, cmd, cx, cy, i = [], "M", 0.0, 0.0, 0
            per = {"M": 2, "L": 2, "Q": 4, "C": 6, "H": 1, "V": 1, "Z": 0}

            def P(x, y):
                p, tan = _at(acc, pts, x0 + x)
                q = p + complex(-tan.imag, tan.real) * y
                return f"{q.real:.1f} {q.imag:.1f}"
            while i < len(toks):
                if toks[i].isalpha():
                    cmd = toks[i].upper()
                    i += 1
                    if cmd == "Z":
                        out.append("Z")
                        continue
                k = per[cmd]
                vals = [float(v) for v in toks[i:i + k]]
                i += k
                if cmd == "H":
                    cx = vals[0]
                    out.append("L " + P(cx, cy))
                elif cmd == "V":
                    cy = vals[0]
                    out.append("L " + P(cx, cy))
                else:
                    pairs = [(vals[j], vals[j + 1]) for j in range(0, k, 2)]
                    out.append(cmd + " " + " ".join(P(x, y) for x, y in pairs))
                    cx, cy = pairs[-1]
                    if cmd == "M":
                        cmd = "L"
            return 'd="' + " ".join(out) + '"'
        bent = re.sub(r'd="([^"]*)"', warp, flat)
        keep = "".join(f' {k}="{v}"' for k, v in a.items() if k in KEEP and k != "fill")
        n += 1
        return bent.replace(' fill="__F__"', (f' fill="{a["fill"]}"' if "fill" in a else "") + keep)

    return TP_RE.sub(sub, svg), n


def localize(svg, T, lang, grow=1.1):
    """The SVG with every known line in `lang`. Returns (svg, number of lines changed). A table key "line@2" is the
    second time that line appears in a design; a translation "" leaves the line out."""
    svg, n = _runs(svg, T, lang, grow)
    svg, n2 = _curved(svg, T, lang, grow)
    n += n2
    where = _lines(svg)
    rows = []   # every line's baseline and size: Arabic letters reach higher and lower than Latin ones
    for m in TEXT_RE.finditer(svg):
        a = dict(ATTR_RE.findall(m.group(1)))
        try:
            rows.append((float(a["y"]), float(a.get("font-size", "20")), float(a["x"])))
        except (KeyError, ValueError):
            pass

    def arabic_cap(x, y, size):
        """The most an Arabic line may grow without its letters touching the line above or below it."""
        gaps = [abs(y - y1) for y1, s1, x1 in rows if abs(y - y1) > 0.3 * max(size, s1) and abs(y - y1) < 2.5 * max(size, s1)]
        return min(gaps) * 0.72 if gaps else size

    def sub(m):
        nonlocal n
        a = dict(ATTR_RE.findall(m.group(1)))
        orig = m.group(2)
        if "x" not in a or "y" not in a:
            return m.group(0)
        k = norm(orig)
        ys = where.get(k, [])
        idx = next((i + 1 for i, y0 in enumerate(ys) if abs(float(a["y"]) - y0) < 0.2 * float(a.get("font-size", "20"))), 1)
        t = translate(T, f"{orig}@{idx}", lang) if f"{k}@{idx}" in T else translate(T, orig, lang)
        if t is None:
            return m.group(0)
        if t == "":
            n += 1
            return ""
        font, w = font_of(a)
        size = float(a.get("font-size", "20"))
        ls = float(a.get("letter-spacing", "0") or 0)
        x, y = float(a["x"]), float(a["y"])
        anchor = a.get("text-anchor", "start")
        src = html.unescape(orig).strip()
        w0 = TP.measure(src, font, size, ls, w)
        # the room the English line had, a little more if the canvas allows (never past the edges)
        if anchor == "middle":
            edge = 2 * min(x, 600 - x) - 56
        elif anchor == "end":
            edge = x - 28
        else:
            edge = 600 - x - 28
        room = max(w0, min(w0 * grow, edge))
        r = TP.resolve(t, font)
        if r in ("cjk", "arabic"):
            ls = 0 if r == "arabic" else ls
        fs = TP.fit(t, font, size * (0.92 if r == "arabic" else 1), room, ls, w)
        if r == "arabic":
            fs = min(fs, max(arabic_cap(x, y, size), size * 0.6))
        # a line that would become tiny is a sign the translation is too long: keep it as readable as the room allows,
        # but never past the safe margin (20 Dec 2026: Russian and Filipino lines ran off the magnet and the press cut them)
        if fs < size * 0.55:
            fs = TP.fit(t, font, size * 0.55, max(room, edge), ls, w)
            fs = min(fs, TP.fit(t, font, fs, max(edge, 40), ls, w))
        if "x" in a and anchor == "middle" and ls:
            x -= ls / 2   # SVG adds the spacing after the last letter too; textpath doesn't
        n += 1
        keep = "".join(f' {k}="{v}"' for k, v in a.items() if k in KEEP and k != "fill")
        d = TP.path(t, x, y, font, fs, "__F__", anchor, ls, w, keep)
        # no fill of its own: the line takes the colour of its group, as the <text> did
        return d.replace(' fill="__F__"', f' fill="{a["fill"]}"' if "fill" in a else "")

    out = TEXT_RE.sub(sub, svg)
    return out, n


def run(cols=None):
    sys.path.insert(0, str(ROOT / "tools"))
    import catalog as C
    for c in C.COLLECTIONS:
        if c["slug"].startswith("faith-") or (cols and c["slug"] not in cols):
            continue
        T = table(c["slug"])
        if module(c["slug"]) is None:
            continue
        allT = [T] + list(getattr(module(c["slug"]), "D", {}).values())
        cjk = "".join((e.get("zh") or "") + (e.get("ko") or "") for t in allT for e in t.values())
        if cjk:   # the Chinese and Korean letters come from font chunks: fetch any this table needs
            import subprocess
            subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("cjk_chunks.py")), cjk], check=True, capture_output=True)
            TP._cjk_fonts.cache_clear()
        made = 0
        for slug in [s for s in c["order"] + c.get("more", []) if not re.search(r"-(pt|es|fr|fil|vi|zh|ko|ru|ar)$", s)]:
            src = ROOT / "designs" / c["slug"] / f"{slug}.svg"
            if not src.exists():
                continue
            svg = src.read_text()
            Td = table(c["slug"], slug)
            if slug in getattr(module(c["slug"]), "SKIP", ()):   # its main words are drawn, not text: stays English
                Td = {}
            outs = {lang: localize(svg, Td, lang) for lang in LANGS}
            # a design is in every language or only in English: a visitor who picked a language must never lose a design
            # (a language whose words are the same, like "Chicago", gets a copy)
            anyn = any(n for _, n in outs.values())
            for lang, (out, n) in outs.items():
                dst = src.with_name(f"{slug}-{lang}.svg")
                if anyn:
                    if not dst.exists() or dst.read_text() != out:
                        dst.write_text(out)
                    made += 1
                elif dst.exists():
                    dst.unlink()
        print(c["slug"], made, "designs in other languages")


if __name__ == "__main__":
    run(sys.argv[1:] or None)
