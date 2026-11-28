"""Writes tools/faith_catalog.py (the Faith collections for catalog.py) from faith_set.py and faith_world.py.
Run from the repo root after changing the phrases:  python3 tools/designs/faith_catalog_build.py && python3 tools/build.py"""
import pathlib
import pprint
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import faith_set as FS  # noqa: E402
import faith_world as W  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "tools" / "faith_catalog.py"
LN = {"en": "", "pt": " · Português", "es": " · Español"}
SUF = {"en": "", "pt": "-pt", "es": "-es"}


def main():
    old = OUT.read_text()
    meta = {c["slug"]: (c["name"], c["tag"], c["blurb"]) for c in eval(old.split("FAITH_COLLECTIONS = ", 1)[1].split("\n\nFAITH_GROUP", 1)[0])}
    entries = {"christian": [(k, {L: (v[L][0] if isinstance(v[L][0], str) else " ".join(v[L][0])) + (" (Vintage)" if k.endswith("-vintage") else "") for L in SUF})
                             for k, (_, v) in FS.VERSES.items()]}
    for f, ps in W.P.items():
        entries[f] = [(p["key"], {L: " ".join(p[L][0]) for L in SUF}) for p in ps]
    cols = []
    for f, ent in entries.items():
        slug = "faith-" + f
        name, tag, blurb = meta[slug]
        titles, order, langs, alt = {}, [], {}, {}
        for key, per in ent:
            group = {L: key + SUF[L] for L in SUF}
            for L, s in group.items():
                titles[s], langs[s], alt[s] = per[L] + LN[L], L, group
                order.append(s)
        cols.append({"slug": slug, "name": name, "tag": tag, "blurb": blurb, "titles": titles, "order": order, "langs": langs, "alt": alt})
    head, tail = old.split("FAITH_COLLECTIONS = ", 1)
    tail = "\n\nFAITH_GROUP" + tail.split("\n\nFAITH_GROUP", 1)[1]
    OUT.write_text(head + "FAITH_COLLECTIONS = " + pprint.pformat(cols, width=150, sort_dicts=False) + tail)
    print("wrote", OUT, sum(len(c["order"]) for c in cols), "designs")


if __name__ == "__main__":
    main()
