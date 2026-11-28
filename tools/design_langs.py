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


def _table(col):
    sys.path.insert(0, str(ROOT / "tools" / "designs"))
    try:
        return importlib.import_module(f"design_i18n.{col.replace('-', '_')}")
    except ModuleNotFoundError:
        return None


def _title(mod, slug, lang, english):
    import svg_i18n as S
    lines = getattr(mod, "TITLE", {}).get(slug)
    if lines:
        T = S.table(mod.__name__.split(".")[-1].replace("_", "-"), slug)
        parts = [S.translate(T, l, lang) or l for l in lines]
        t = ("" if lang == "zh" else " ").join(p.strip() for p in parts).strip(" ,.:;，。、：“”«»\"")
        t = t[:1].upper() + t[1:] if lang not in ("zh", "ko", "ar") else t
        letters = [c for c in t if c.isalpha()]
        if letters and all(c.isupper() for c in letters) and lang not in ("zh", "ko", "ar"):
            t = t.lower()
            t = t[:1].upper() + t[1:]
        return f"{t} · {NATIVE[lang]}"
    return f"{english} · {NATIVE[lang]}"


def apply(cols, archive):
    arch = {c["slug"]: c for c in archive}
    for c in cols:
        if c["slug"].startswith("faith-") or c.get("langs"):
            continue
        mod = _table(c["slug"])
        if mod is None:
            continue
        d = ROOT / "designs" / c["slug"]
        order, langs, alt = [], {}, {}
        for s in c["order"]:
            order.append(s)
            vs = [(l, f"{s}-{l}") for l in LANGS if (d / f"{s}-{l}.svg").exists()]
            if not vs:
                continue
            group = {"en": s, **{l: v for l, v in vs}}
            langs[s] = "en"
            alt[s] = group
            eng = c["titles"].get(s) or s.replace("-", " ").title()
            for l, v in vs:
                order.append(v)
                langs[v], alt[v] = l, group
                c["titles"][v] = _title(mod, s, l, eng.replace(" Classic", ""))
        if not langs:
            continue
        c["order"], c["langs"], c["alt"] = order, langs, alt
        a = arch.get(c["slug"])
        if a is not None:
            a["titles"].update({v: c["titles"][v] for v in langs if v in c["titles"]})
            a["order"] += [v for v in order if v not in a["order"]]
