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
        out[key] = dict(zip(LANGS, r[1:]))
    return out
