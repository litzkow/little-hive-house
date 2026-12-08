"""The numbered charts of each collection for the Amazon kits (6 Dec 2026): every design of the collection with its
number, 30 to a picture, so a buyer can write the numbers they want in the personalization box. Writes
assets/feed/amazon-kits/<collection>-<page>.jpg (2000 x 2000, cream, the site's fonts and honey). The order and the
numbers come from functions/amazon-kits.js (kitDesigns), the same the orders are read with.
Run: python3 tools/amazon_kit_charts.py [collection ...]"""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/feed/amazon-kits"
CREAM, INK, MUTED, HONEY, LINE = (255, 246, 229), (43, 33, 24), (106, 88, 69), (242, 168, 29), (232, 214, 179)
W, PER, COLS = 2000, 30, 6


def font(name, size, weight=None):
    f = ImageFont.truetype(str(ROOT / "tools/fonts" / name), size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f


def spaced(d, y, text, f, fill, gap):
    tw = sum(d.textlength(c, font=f) for c in text) + gap * (len(text) - 1)
    x = (W - tw) / 2
    for c in text:
        d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + gap


def data():
    js = ("const K=require('./amazon-kits')._internal;const ls=require('./etsy-listings.json').listings.filter(l=>l.kind==='design');"
          "console.log(JSON.stringify(ls.map(l=>({id:l.id,name:l.name,designs:K.kitDesigns(l.id),langs:K.hasLanguages(l.id)}))))")
    return json.loads(subprocess.check_output(["node", "-e", js], cwd=ROOT / "functions"))


def _trademarks():
    js = "console.log(require('./amazon-listings')._internal.TRADEMARKS.source)"
    return re.compile(subprocess.check_output(["node", "-e", js], cwd=ROOT / "functions").decode().strip(), re.I)


TRADEMARKS = _trademarks()
TITLES = {k: v.get("title", "") for k, v in json.loads((ROOT / "functions" / "catalog.json").read_text())["designs"].items()}


def chart(c, page, pages):
    im = Image.new("RGB", (W, W), CREAM)
    d = ImageDraw.Draw(im)
    spaced(d, 80, f"PICK YOUR SET", font("JosefinSans[wght].ttf", 92, 700), INK, 10)
    sub = c["name"] + (f"  ·  {page} of {pages}" if pages > 1 else "")
    f2 = font("Jost[wght].ttf", 54, 500)
    d.text(((W - d.textlength(sub, font=f2)) / 2, 200), sub, font=f2, fill=MUTED)
    d.rectangle([W / 2 - 50, 286, W / 2 + 50, 292], fill=HONEY)
    first = (page - 1) * PER
    slugs = c["designs"][first:first + PER]
    rows = 5
    top, gap, below = 340, 34, 150
    rowh = (W - top - below) // rows
    cell = min(rowh - 78, int((W - 240 - gap * (COLS - 1)) / COLS))
    gap = int((W - 240 - COLS * cell) / (COLS - 1)) if COLS > 1 else 0
    side = int((W - COLS * cell - gap * (COLS - 1)) / 2)
    shadow = Image.new("RGBA", (cell + 60, cell + 60), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([30, 30, 30 + cell, 30 + cell], fill=(0, 0, 0, 60))
    shadow = shadow.filter(ImageFilter.GaussianBlur(9))
    fnum = font("JosefinSans[wght].ttf", 44, 700)
    for i, slug in enumerate(slugs):
        r, k = divmod(i, COLS)
        x, y = side + k * (cell + gap), top + r * rowh
        art = ROOT / "assets/art" / f"{slug}.webp"
        # a design with a trademarked name is never shown on Amazon (8 Dec 2026): its place stays empty, the
        # others keep their numbers (functions/amazon-listings.js TRADEMARKS)
        if not art.exists() or TRADEMARKS.search(TITLES.get(slug, slug)):
            continue
        tile = Image.open(art).convert("RGB").resize((cell, cell), Image.LANCZOS)
        im.paste(shadow, (x - 30 + 2, y - 30 + 6), shadow)
        im.paste(tile, (x, y))
        n = str(first + i + 1)
        cx, cy, rad = x + cell / 2, y + cell + 40, 32
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=HONEY)
        d.text((cx, cy + 2), n, font=fnum, fill=INK, anchor="mm")
    note = "Write the numbers you want in the personalization box, like 1, 4, 4, 12"
    if c["langs"]:
        note2 = "Spanish or Portuguese? Add ES or PT after a number, like 3 ES"
    else:
        note2 = "Repeats are welcome"
    f3 = font("Jost[wght].ttf", 40, 400)
    y = top + rows * rowh + 10
    d.text(((W - d.textlength(note, font=f3)) / 2, y), note, font=f3, fill=INK)
    d.text(((W - d.textlength(note2, font=f3)) / 2, y + 56), note2, font=f3, fill=MUTED)
    return im


def main(only):
    OUT.mkdir(parents=True, exist_ok=True)
    n = 0
    for c in data():
        if only and c["id"] not in only:
            continue
        pages = -(-len(c["designs"]) // PER)
        for p in range(1, pages + 1):
            chart(c, p, pages).save(OUT / f"{c['id']}-{p}.jpg", quality=82, optimize=True, progressive=True)
            n += 1
    print(f"{n} charts")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
