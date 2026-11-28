"""Copies into tools/fonts/cjk/ the pieces of Noto Serif SC / TC / KR that hold the characters the designs use
(the fonts come split by unicode range; only the needed pieces are kept, about 100 KB each).
Dev tool: needs `npm i @fontsource/noto-serif-sc @fontsource/noto-serif-tc @fontsource/noto-serif-kr` in FONTSRC.
Run:  python3 tools/designs/cjk_chunks.py "<every CJK/Hangul text the designs use>" """
import os
import pathlib
import sys

from fontTools.ttLib import TTFont

FONTSRC = pathlib.Path(os.environ.get("FONTSRC", "/home/claude/fontdl/node_modules/@fontsource"))
OUT = pathlib.Path(__file__).resolve().parents[1] / "fonts" / "cjk"


def main(text):
    need = {c for c in text if ord(c) > 0x2E80}
    have = set()
    for f in OUT.glob("*.ttf"):
        have |= {chr(k) for k in TTFont(str(f)).getBestCmap()}
    need -= have
    for fam in ("noto-serif-sc", "noto-serif-tc", "noto-serif-kr"):
        if not need:
            break
        for f in sorted((FONTSRC / fam / "files").glob(f"{fam}-*-700-normal.woff2")):
            t = TTFont(str(f))
            got = {c for c in need if ord(c) in t.getBestCmap()}
            if got:
                t.flavor = None
                t.save(str(OUT / f.name.replace(".woff2", ".ttf")))
                need -= got
    print("missing:", "".join(sorted(need)) or "none")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read())
