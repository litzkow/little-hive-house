"""What comes next on the calendar comes first (Thiago, 30 Dec 2026): places, then the collections in season, then the
timeless ones, then the far seasons, the nearest first. Written at build time; assets/site.js redoes it with the visitor's
date, so it stays right between builds (same rules in both places)."""
import datetime, re

# start of the design's name -> its date (MMDD); easter moves every year
DATES = [("happy-new-year", 101), ("new-year", 101), ("cheers", 101), ("be-my-valentine", 214), ("be-mine", 214), ("xoxo", 214),
         ("sweet-on-you", 214), ("happy-galentines", 213), ("valentine", 214), ("lucky", 317), ("pot-of-gold", 317), ("st-patrick", 317),
         ("happy-easter", "easter"), ("hoppy-easter", "easter"), ("easter", "easter"), ("earth-day", 422), ("best-mom-ever", 510), ("mom-you", 510),
         ("congrats-grad", 525), ("the-tassel", 525), ("reel-cool-dad", 620), ("best-dad-ever", 620), ("happy-fourth", 704), ("happy-4th", 704),
         ("red-white", 704), ("fourth-of-july", 704), ("july4", 704), ("back-to-school", 815), ("so-long-summer", 901), ("give-thanks", 1126),
         ("thankful", 1126), ("grateful", 1126), ("thanksgiving", 1126), ("halloween", 1031), ("happy-hanukkah", 1210), ("happy-holidays", 1225), ("christmas", 1225)]
WHOLE = {"summer": 701, "fall": 1010, "halloween": 1031, "christmas": 1225}   # every design of these collections


def date_of(slug, col=None):
    col, slug = (slug.split("/", 1) if "/" in slug else (col, slug))
    if col in WHOLE:
        return WHOLE[col]
    return next((d for s, d in DATES if slug.startswith(s)), None)


def easter(y):
    a, b, c = y % 19, y // 100, y % 100
    h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    k = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    m = (a + 11 * h + 22 * k) // 451
    n = h + k - 7 * m + 114
    return datetime.date(y, n // 31, n % 31 + 1)


def rank(d, today):
    """Coming in the next 75 days, by date; then the ones with no date; then the rest, by date."""
    if d is None:
        return 100
    at = lambda y: easter(y) if d == "easter" else datetime.date(y, d // 100, d % 100)
    n = (at(today.year) - today).days
    if n < 0:
        n = (at(today.year + 1) - today).days
    return n if n <= 75 else 200 + n


def attr(d):
    return f' data-when="{d}"' if d else ""


def col_order(cols, seasonal, anchor, today):
    """In season right after the places, far seasons at the end, the next one first."""
    md = today.month * 100 + today.day
    on = lambda c: seasonal[c][0] <= md <= seasonal[c][1]
    wait = lambda c: (seasonal[c][0] - md) % 1300
    now = [c for c in cols if c in seasonal and on(c)]
    late = sorted((c for c in cols if c in seasonal and not on(c)), key=wait)
    rest = [c for c in cols if c not in seasonal]
    i = rest.index(anchor) + 1
    return rest[:i] + now + rest[i:] + late
