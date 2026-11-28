"""Faith in every language of the site (Nov 2026): the same phrases as faith_set.py / faith_world.py (English,
Portuguese, Spanish there) in French, Tagalog, Vietnamese, Chinese, Korean, Russian and Arabic. One module per language,
T = {"<faith>/<key>": (rows, small line or None, reference or None)}; the illuminated Christian page keeps its own shape
(full text, rows after the first letter, reference). Bible text follows the classic public-domain Bibles of each
language: Louis Segond 1910, Ang Biblia 1905, Kinh Thánh 1926, Chinese Union Version 1919, Korean Revised (short
lines), Russian Synodal (its own Psalm numbers), Arabic Van Dyck."""
import importlib

LANGS = ["fr", "fil", "vi", "zh", "ko", "ru", "ar"]


def table(lang):
    return importlib.import_module(f"faith_i18n.{lang}").T

import pathlib

_HERE = pathlib.Path(__file__).resolve().parent
ALL = ["en", "pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"]
NATIVE = {"en": "English", "pt": "Português", "es": "Español", "fr": "Français", "fil": "Tagalog", "vi": "Tiếng Việt",
          "zh": "中文", "ko": "한국어", "ru": "Русский", "ar": "العربية"}
# the languages a design is drawn in: English, Portuguese, Spanish (in the phrase files) + every translation written so far
ACTIVE = ["en", "pt", "es"] + [l for l in LANGS if (_HERE / f"{l}.py").exists()]
SUFFIX = {l: ("" if l == "en" else "-" + l) for l in ALL}


def parse(slug, known):
    """('key', 'lang') for a design slug; `known` says whether a key exists."""
    for l in sorted(ACTIVE, key=lambda x: -len(SUFFIX[x])):
        s = SUFFIX[l]
        if s and slug.endswith(s) and known(slug[: -len(s)]):
            return slug[: -len(s)], l
    return slug, "en"


def text(faith, key, L, own):
    """The phrase in language L: (value, overrides). `own` holds en/pt/es; the rest comes from the translation tables.
    A table entry may carry a 4th item, a dict of design overrides (e.g. {"script": None} when the line itself is
    already in that script)."""
    if L in own:
        return own[L], {}
    v = table(L)[f"{faith}/{key}"]
    return (v[:3], v[3]) if len(v) > 3 else (v, {})
