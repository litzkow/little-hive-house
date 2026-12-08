"""The "how it works" picture of each kit size on Amazon (8 Dec 2026, Thiago: the main photo can't say how many, so a
second photo says it). One per size, the same for every collection: "Pick any 7 designs" and the three steps.
Writes assets/feed/amazon-kits/how-<n>.jpg (2000 x 2000, cream, the site's fonts and honey, like the charts).
No prices, shipping or promotions on it (Amazon forbids them in pictures).
Run: python3 tools/amazon_kit_how.py, then python3 tools/r2_push.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/feed/amazon-kits"
CREAM, INK, MUTED, HONEY, WHITE, LINE = (255, 246, 229), (43, 33, 24), (106, 88, 69), (242, 168, 29), (255, 255, 255), (232, 214, 179)
W = 2000
SIZES = [3, 7, 10, 20]


def font(name, size, weight=None):
    f = ImageFont.truetype(str(ROOT / "tools/fonts" / name), size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f


def centered(d, y, text, f, fill):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


def spaced(d, y, text, f, fill, gap):
    tw = sum(d.textlength(c, font=f) for c in text) + gap * (len(text) - 1)
    x = (W - tw) / 2
    for c in text:
        d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + gap


def how(n):
    im = Image.new("RGB", (W, W), CREAM)
    d = ImageDraw.Draw(im)
    spaced(d, 150, "PICK ANY", font("JosefinSans[wght].ttf", 84, 600), MUTED, 12)
    big = font("JosefinSans[wght].ttf", 230, 700)
    centered(d, 250, f"{n} designs", big, INK)
    d.rectangle([W / 2 - 60, 545, W / 2 + 60, 553], fill=HONEY)

    # n little magnets in rows, each with its number, like the chart photos
    cols = min(n, 10 if n > 10 else n)
    rows = -(-n // cols)
    cell = min(300 if n <= 3 else 190, int((W - 400 - 24 * (cols - 1)) / cols))
    gap = 24
    top = 640
    shadow = Image.new("RGBA", (cell + 40, cell + 40), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([20, 20, 20 + cell, 20 + cell], fill=(0, 0, 0, 55))
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    fnum = font("JosefinSans[wght].ttf", int(cell * 0.42), 700)
    sample = [1, 4, 4, 12, 7, 23, 2, 9, 15, 3, 18, 6, 11, 5, 27, 8, 14, 21, 10, 30]
    for i in range(n):
        r, k = divmod(i, cols)
        inrow = n - r * cols if r == rows - 1 else cols
        left = (W - (inrow * cell + (inrow - 1) * gap)) / 2
        x, y = int(left + k * (cell + gap)), int(top + r * (cell + gap + 10))
        im.paste(shadow, (x - 20 + 2, y - 20 + 5), shadow)
        d.rectangle([x, y, x + cell, y + cell], fill=WHITE, outline=LINE, width=3)
        d.text((x + cell / 2, y + cell / 2 + 2), str(sample[i]), font=fnum, fill=HONEY, anchor="mm")

    y = top + rows * (cell + gap + 10) + 110
    steps = [
        ("1", "Find the numbers of the designs you love", "in the next photos of this listing"),
        ("2", "Write them in the personalization box", "separated by commas, like 1, 4, 4, 12"),
        ("3", "Repeats are welcome", f"pick the same design twice or more, {n} magnets in all"),
    ]
    fh = font("Jost[wght].ttf", 64, 600)
    fs = font("Jost[wght].ttf", 48, 400)
    fn = font("JosefinSans[wght].ttf", 60, 700)
    x0 = 330
    for num, head, sub in steps:
        cx, cy, rad = x0, y + 40, 48
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=HONEY)
        d.text((cx, cy + 3), num, font=fn, fill=INK, anchor="mm")
        d.text((x0 + 90, y), head, font=fh, fill=INK)
        d.text((x0 + 90, y + 84), sub, font=fs, fill=MUTED)
        y += 230
    centered(d, W - 160, f"{n} handmade magnets  ·  2 x 2 inch squares", font("Jost[wght].ttf", 46, 500), MUTED)
    return im


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for n in SIZES:
        how(n).save(OUT / f"how-{n}.jpg", quality=86, optimize=True, progressive=True)
    print(f"{len(SIZES)} pictures in {OUT}")


if __name__ == "__main__":
    main()
