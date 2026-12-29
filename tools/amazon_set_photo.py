"""A foto "Make it a set" (29 dez 2026): a segunda foto de cada anúncio de um ímã só na Amazon. Quase todo pedido era de um
ímã, e nada no anúncio dizia que existe o kit em que a pessoa escolhe os desenhos. Mostra 12 desenhos da coleção.
Sem preço, frete ou promoção (a Amazon proíbe nas fotos) e sem os desenhos com nome de marca registrada.
Precisa de assets/art (baixe do R2 com o workflow "R2: enviar imagens", mode=backup).
Rode: python3 tools/amazon_set_photo.py [coleção ...]  ->  assets/feed/amazon/set-<coleção>.jpg, depois python3 tools/r2_push.py"""
import sys
from PIL import Image, ImageDraw, ImageFilter
from amazon_kit_charts import ROOT, W, CREAM, INK, MUTED, HONEY, TRADEMARKS, TITLES, data, font, spaced

OUT = ROOT / "assets/feed/amazon"


def fitted(d, text, name, size, weight, width):
    while size > 30:
        f = font(name, size, weight)
        if d.textlength(text, font=f) <= width:
            return f
        size -= 2
    return f


def photo(c):
    im = Image.new("RGB", (W, W), CREAM)
    d = ImageDraw.Draw(im)
    spaced(d, 90, "MAKE IT A SET", font("JosefinSans[wght].ttf", 116, 700), INK, 12)
    name = c["name"].replace(" · ", " ")
    f = fitted(d, f"Pick your favorites from {name}", "Jost[wght].ttf", 62, 500, W - 240)
    d.text((W / 2, 262), f"Pick your favorites from {name}", font=f, fill=MUTED, anchor="mm")
    d.rectangle([W / 2 - 60, 322, W / 2 + 60, 330], fill=HONEY)
    arts = []
    for s in c["designs"]:
        a = ROOT / "assets/art" / f"{s}.webp"
        if a.exists() and not TRADEMARKS.search(TITLES.get(s, s)):
            arts.append(a)
    if len(arts) < 12:
        raise SystemExit(f"{c['id']}: só {len(arts)} artes")
    cols, cell, gap, top = 4, 400, 44, 385
    side = (W - cols * cell - (cols - 1) * gap) // 2
    sh = Image.new("RGBA", (cell + 80, cell + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([40, 40, 40 + cell, 40 + cell], fill=(43, 33, 24, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(12))
    for i, a in enumerate(arts[:12]):
        r, k = divmod(i, cols)
        x, y = side + k * (cell + gap), top + r * (cell + gap)
        im.paste(sh, (x - 40 + 3, y - 40 + 9), sh)
        im.paste(Image.open(a).convert("RGB").resize((cell, cell), Image.LANCZOS), (x, y))
    d.text((W / 2, 1772), "Sets of 3, 7, 10 or 20 magnets. You choose the designs.", font=font("Jost[wght].ttf", 60, 600), fill=INK, anchor="mm")
    t = f"Look for: Little Hive House {name} Pick Your Own Set"
    d.text((W / 2, 1862), t, font=fitted(d, t, "Jost[wght].ttf", 50, 400, W - 200), fill=MUTED, anchor="mm")
    return im


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only, n = set(sys.argv[1:]), 0
    on = {"places", "world"}   # fora de todas as lojas (store-off.js)
    for c in data():
        if (only and c["id"] not in only) or c["id"] in on:
            continue
        photo(c).save(OUT / f"set-{c['id']}.jpg", quality=86, optimize=True, progressive=True)
        n += 1
    print(n, "fotos")
