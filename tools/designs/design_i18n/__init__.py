"""One table per collection: T = {"english line, lowercased": {"pt": ..., "es": ..., ...}} (see svg_i18n.py)."""

LANGS = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"]


def make(rows):
    """rows: (english, pt, es, fr, fil, vi, zh, ko, ru, ar) -> the lookup table (keys as svg_i18n.norm makes them)."""
    import html
    out = {}
    for r in rows:
        assert len(r) == 10, r[0]
        key = " ".join(html.unescape(r[0]).replace("’", "'").split()).casefold()
        # "BEACH" and "beach" are the same key: if two designs need different words, one goes in D (by design)
        assert key not in out, f"twice in the table: {r[0]!r}"
        e = dict(zip(LANGS, r[1:]))
        if e.get("ar"):   # quotes, brackets and ellipses don't sit right in a right-to-left line drawn as paths: plain text reads best
            e["ar"] = " ".join(e["ar"].translate(str.maketrans("", "", "«»()…“”")).split())
        out[key] = e
    return out


def rows(text):
    """Rows written one per line: english | pt | es | fr | fil | vi | zh | ko | ru | ar  (blank lines and # comments skipped)."""
    out = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        assert len(parts) == 10, line
        out.append(tuple(parts))
    return out


def more(T, text):
    """Adds the lines of the designs behind "See more" to a collection's table."""
    new = make(rows(text))
    dup = set(new) & set(T)
    assert not dup, f"already in the table: {sorted(dup)}"
    T.update(new)


def names(text):
    """A design's name in each language, written by hand: slug | pt | es | fr | fil | vi | zh | ko | ru | ar per line.
    Used as is for the language pages' titles (design_langs._title), instead of putting the name together from the
    drawn lines, which came out word for word for some ("Mom, You're the Best" -> "Mãe")."""
    out = {}
    for line in text.strip().splitlines():
        p = [x.strip() for x in line.split("|")]
        assert len(p) == 10, p[0]
        out[p[0]] = dict(zip(LANGS, p[1:]))
    return out
