"""A foto "Choose your magnets" que vai no fim das fotos de todos os anúncios da Amazon (8 dez 2026): os 5 tipos de ímã
da loja, para o cliente achar os outros (sem Loja da marca, que exige Brand Registry). Também desenha o logo, o banner e os
blocos de uma futura Loja da marca. Visual do site; sem preços, frete ou endereços (regras da Amazon).
Precisa de assets/art/places e assets/occasions (baixe do R2 com o workflow "R2: enviar imagens", mode=backup).
Rode: python3 tools/amazon_choose.py  ->  assets/feed/amazon/choose-your-magnets.jpg, depois python3 tools/r2_push.py"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parent.parent
ART = REPO / "assets/art"
OUT = REPO / "assets/feed/amazon"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = REPO / "tools/fonts"
CREAM, CREAM2, BEIGE = (255, 246, 229), (255, 252, 244), (243, 231, 207)
INK, MUTED, HONEY, HONEY2, LINE, WHITE = (43, 33, 24), (106, 88, 69), (242, 168, 29), (249, 216, 138), (232, 214, 179), (255, 255, 255)


def font(name, size, weight=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f

JOS = lambda s, w=700: font("JosefinSans[wght].ttf", s, w)
JOST = lambda s, w=400: font("Jost[wght].ttf", s, w)
SERIF = lambda s: font("DMSerifDisplay-Regular.ttf", s)


def spaced(d, xy, text, f, fill, gap, anchor="l"):
    tw = sum(d.textlength(c, font=f) for c in text) + gap * (len(text) - 1)
    x, y = xy
    if anchor == "c": x -= tw / 2
    for c in text:
        d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + gap
    return tw


def hexagon(d, cx, cy, r, fill):
    import math
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    d.polygon(pts, fill=fill)


def honeycomb(d, cx, cy, s):
    """O logo do site (favicon.svg): 6 hexágonos, o de baixo no meio escuro com a porta."""
    w = s * 0.866 * 2 + s * 0.12
    pos = [(0, -2, HONEY), (-0.5, -1, HONEY), (0.5, -1, HONEY2), (-1, 0, HONEY), (0, 0, INK), (1, 0, HONEY)]
    for kx, ky, c in pos:
        hexagon(d, cx + kx * w, cy + ky * s * 1.62, s, c)
    d.rounded_rectangle([cx - s * 0.17, cy - s * 0.05, cx + s * 0.17, cy + s * 0.45], radius=s * 0.17, fill=WHITE)


def magnet(art, size, shadow=True):
    """O ímã: arte quadrada, cantos retos, sombra suave. Devolve RGBA com margem para a sombra."""
    m = int(size * 0.12)
    im = Image.new("RGBA", (size + 2 * m, size + 2 * m), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([m + size * 0.01, m + size * 0.04, m + size * 1.01, m + size * 1.04], fill=(43, 33, 24, 70))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(size * 0.035)))
    face = Image.open(art).convert("RGB").resize((size, size), Image.LANCZOS)
    im.paste(face, (m, m))
    return im


def paste_rot(canvas, tile, cx, cy, angle):
    t = tile.rotate(angle, resample=Image.BICUBIC, expand=True)
    canvas.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))


def places(n, seed=3):
    names = ["new-york", "statue-of-liberty", "san-francisco", "grand-canyon", "yellowstone", "chicago", "savannah",
             "honolulu", "nashville", "miami-beach", "seattle", "new-orleans", "zion", "key-west", "washington-dc", "boston"]
    return [ART / "places" / f"{x}-poster.webp" for x in names[:n]]


# ---------------------------------------------------------------- logo
def logo():
    W = 1000
    im = Image.new("RGB", (W, W), CREAM)
    d = ImageDraw.Draw(im)
    honeycomb(d, W / 2, 400, 78)
    f = SERIF(118)
    t = "Little Hive House"
    d.text(((W - d.textlength(t, font=f)) / 2, 640), t, font=f, fill=INK)
    spaced(d, (W / 2, 805), "HANDMADE FRIDGE MAGNETS", JOS(38, 600), MUTED, 9, "c")
    im.save(OUT / "logo.png")


# ---------------------------------------------------------------- store hero (3000 x 600)
def hero():
    W, H = 3000, 600
    im = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(im)
    # texto à esquerda
    spaced(d, (160, 150), "LITTLE HIVE HOUSE", JOS(46, 600), MUTED, 12)
    f = SERIF(112)
    d.text((152, 215), "Our designs or your photos,", font=f, fill=INK)
    d.text((152, 340), "made by hand.", font=SERIF(112), fill=HONEY)
    d.text((160, 486), "Real 2 x 2 inch fridge magnets with square corners", font=JOST(42, 400), fill=MUTED)
    # ímãs à direita, em leque
    arts = places(6)
    xs = [1700, 1930, 2160, 2390, 2620, 2850]
    ang = [6, -4, 3, -5, 4, -3]
    ys = [300, 285, 315, 290, 305, 295]
    for a, x, y, r in zip(arts, xs, ys, ang):
        paste_rot(im, magnet(a, 250), x, y, r)
    im.convert("RGB").save(OUT / "hero-3000x600.jpg", quality=90)
    # versão para celular (a Amazon recorta o meio): só os ímãs e o título curto
    m = Image.new("RGBA", (1242, 450), CREAM + (255,))
    md = ImageDraw.Draw(m)
    t = "Our designs or your photos,"
    md.text(((1242 - md.textlength(t, font=SERIF(64))) / 2, 40), t, font=SERIF(64), fill=INK)
    t = "made by hand."
    md.text(((1242 - md.textlength(t, font=SERIF(64))) / 2, 110), t, font=SERIF(64), fill=HONEY)
    for i, (a, r) in enumerate(zip(arts[:5], ang)):
        paste_rot(m, magnet(a, 190), 160 + i * 230, 320, r)
    m.convert("RGB").save(OUT / "hero-mobile-1242x450.jpg", quality=90)


# ---------------------------------------------------------------- category tiles (1500 x 1500)
def tile(name, title, sub, arts, layout="fan"):
    W = 1500
    im = Image.new("RGBA", (W, W), CREAM + (255,))
    d = ImageDraw.Draw(im)
    if layout == "fan":
        pos = [(470, 640, 7), (1030, 620, -6), (750, 560, 2)]
        for a, (x, y, r) in zip(arts, pos):
            paste_rot(im, magnet(a, 560), x, y, r)
    elif layout == "grid":
        n = len(arts); cols = 3; s = 330; g = 40
        rows = -(-n // cols)
        top = 600 - (rows * s + (rows - 1) * g) / 2
        for i, a in enumerate(arts):
            r, k = divmod(i, cols)
            x = W / 2 - (cols * s + (cols - 1) * g) / 2 + k * (s + g) + s / 2
            paste_rot(im, magnet(a, s), x, top + r * (s + g) + s / 2, random.Random(i).choice([-3, -2, 2, 3]))
    d.rectangle([0, 1130, W, W], fill=CREAM2)
    d.line([(0, 1130), (W, 1130)], fill=LINE, width=4)
    t = title
    f = SERIF(120)
    d.text(((W - d.textlength(t, font=f)) / 2, 1165), t, font=f, fill=INK)
    f2 = JOST(52, 400)
    d.rectangle([W / 2 - 60, 1338, W / 2 + 60, 1344], fill=HONEY)
    d.text(((W - d.textlength(sub, font=f2)) / 2, 1375), sub, font=f2, fill=MUTED)
    im.convert("RGB").save(OUT / f"tile-{name}.jpg", quality=90)


# ---------------------------------------------------------------- "choose your magnets" (2000 x 2000), for every listing
def choose(occ):
    W = 2000
    im = Image.new("RGBA", (W, W), CREAM + (255,))
    d = ImageDraw.Draw(im)
    spaced(d, (W / 2, 110), "LITTLE HIVE HOUSE", JOS(50, 600), MUTED, 14, "c")
    t = "Choose your magnets"
    d.text(((W - d.textlength(t, font=SERIF(140))) / 2, 175), t, font=SERIF(140), fill=INK)
    d.rectangle([W / 2 - 70, 370, W / 2 + 70, 378], fill=HONEY)
    rows = [
        ("One magnet", "Any of our designs, on its own", [places(1)[0]]),
        ("Pick your own set", "Choose 3, 7, 10 or 20 designs from a collection", places(5)[1:4]),
        ("Your photos", "Upload your photos and we make the magnets",
         [REPO / "assets/showcase" / f"{x}.webp" for x in ("family-3", "pets-1")]),
        ("Personalized", "Names, a date or a place on one of our designs", [occ / "p-family-1.webp", occ / "p-home-1.webp"]),
        ("For your business", "Your logo and details, in packs of 50 to 250", [occ / "pizza-badge.webp", occ / "taco-hours.webp"]),
    ]
    top, rh = 440, 285
    for i, (title, sub, arts) in enumerate(rows):
        y = top + i * rh
        d.rounded_rectangle([150, y, W - 150, y + rh - 35], radius=28, fill=CREAM2, outline=LINE, width=3)
        cy = y + (rh - 35) / 2
        s = 190
        for k, a in enumerate(arts[:3]):
            if not Path(a).exists():
                continue
            paste_rot(im, magnet(a, s), 330 + k * 120, cy, [-5, 4, -2][k])
        tx = 760
        d.text((tx, cy - 78), title, font=SERIF(84), fill=INK)
        d.text((tx, cy + 22), sub, font=JOST(48, 400), fill=MUTED)
    f = JOST(46, 500)
    t = "See them all: tap Little Hive House, our seller name, on this page"
    d.text(((W - d.textlength(t, font=f)) / 2, W - 150), t, font=f, fill=INK)
    im.convert("RGB").save(OUT / "choose-your-magnets.jpg", quality=88)


if __name__ == "__main__":
    choose(REPO / "assets/occasions")
    print(OUT / "choose-your-magnets.jpg")
