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
