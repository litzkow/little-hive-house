"""Builds the TikTok Shop product photos (tiktok/img/<collection>/<n>.jpg), square, in the website's look.

Owners (Nov 2026): the TikTok shop as close as possible to the real site. So no Etsy lifestyle scenes here (those are
Etsy-only): the site's cream paper, its fonts and colors, the real designs in the site's order, numbered like the
"Design" options of the TikTok product.
  1      one magnet, big and clear on the cream paper (TikTok wants a single product, not a collage, as the main photo)
  2      the collection: its name, how many designs, nine designs as magnets
  2..    "Pick your design": every design, numbered, 16 per photo
  then   actual size (2 x 2 in) and "Good to know" with the shop's seal
TikTok takes 9 photos at most: a collection with more than 80 designs would lose its last guides (none has, Nov 2026).

The photo, Personalize and business products (8 Dec 2026): sold by pack size, the photos / design and words sent after
the purchase on littlehivehouse.com/tiktok. Their pictures, listed in tiktok-photos.json "lists" (functions/tiktok-products.js):
  the site's own picture of the product (assets/feed/...: the photo pack, or four of the kind's designs), its own cover
  (tiktok/img/<id>/1.jpg: nine designs or photo magnets), then pictures shared by every product of that kind, stored
  once in tiktok/img/_packs/: how it works on TikTok, the packs at the site's prices, the frames (photos), the actual
  size and "Good to know". Nothing here needs the long build.

Usage:  python3 tools/tiktok_photos.py [collection ...]      (then raise "imagesVersion" in functions/tiktok-photos.json)
        BUMP=0 python3 tools/tiktok_photos.py photo-magnets p-family biz-pizza …   (only those get a newer version)
"""
import json
import os
import pathlib
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import etsy_photos as E  # noqa: E402  (fonts, colors, the magnet tiles, the cream paper)

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "tiktok" / "img"
S = 1600
PER = 16


def art(slug):
    return Image.open(ROOT / "assets" / "art" / f"{slug}.webp").convert("RGB")


def head(d, kicker, title, y=150, size=92):
    E.text_center(d, (S / 2, y), kicker.upper(), E.font("josefin", 34, 600), E.BROWN_SOFT, spacing=7)
    E.text_center(d, (S / 2, y + size + 10), title, E.font("josefin", size, 700), E.BROWN)


def hero(slug):
    im = E.cream_bg(S, S)
    big = ROOT / "assets" / "print" / f"{slug}.jpg"          # the 1200 px print file when there is one: sharper
    return E.drop_tile(im, Image.open(big).convert("RGB") if big.exists() else art(slug), S / 2, S / 2 - 20, 980, 0, shadow=0.26)


def cover(name, slugs, n, sub=None):
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    head(d, "Little Hive House", name, y=150, size=104 if len(name) <= 18 else 84)
    E.text_center(d, (S / 2, 345), sub or f"{n} designs  ·  2 x 2 in square fridge magnets", E.font("jost", 40, 420), E.BROWN_SOFT)
    show = slugs[:9]
    cols = 3 if len(show) >= 5 else len(show)
    rows = (len(show) + cols - 1) // cols
    size, gap = 285, 50
    top = 450 + (3 - rows) * (size + gap) / 2
    for i, slug in enumerate(show):
        r, c = divmod(i, cols)
        in_row = min(cols, len(show) - r * cols)
        x = S / 2 + (c - (in_row - 1) / 2) * (size + gap)
        y = top + r * (size + gap) + size / 2
        im = E.drop_tile(im, art(slug), x, y, size, 0, shadow=0.2)
    d = ImageDraw.Draw(im)
    E.text_center(d, (S / 2, S - 70), "Made by hand, to order", E.font("caveat", 56), "#C57A0A")
    return im


SKIP = set()


def guides(name, designs, title="Pick your design"):
    pages = [designs[i:i + PER] for i in range(0, len(designs), PER)]
    out = []
    for p, page in enumerate(pages):
        im = E.cream_bg(S, S)
        d = ImageDraw.Draw(im)
        kick = f"{name}" + (f"  ({p + 1} of {len(pages)})" if len(pages) > 1 else "")
        head(d, kick, title, y=130, size=80)
        cols, size, gx, gy = 4, 240, 345, 322
        rows = (len(page) + cols - 1) // cols
        top = 290 + (4 - rows) * gy / 2
        for i, (slug, dname) in enumerate(page):
            n = p * PER + i + 1
            if slug in SKIP:   # taken off the store: its place stays empty, the others keep their numbers
                continue
            r, c = divmod(i, cols)
            in_row = min(cols, len(page) - r * cols)
            x = S / 2 + (c - (in_row - 1) / 2) * gx
            y = top + r * gy + size / 2
            im = E.drop_tile(im, art(slug), x, y, size, 0, shadow=0.18)
            d = ImageDraw.Draw(im)
            num, f1, f2 = f"{n:02d}", E.font("jost", 27, 700), E.font("jost", 27, 450)
            label = dname if len(dname) <= 20 else dname[:19].rstrip() + "…"
            wn, wl = d.textlength(num + "  ", font=f1), d.textlength(label, font=f2)
            sx = x - (wn + wl) / 2
            d.text((sx, y + size / 2 + 42), num, font=f1, fill=E.HONEY, anchor="ls")
            d.text((sx + wn, y + size / 2 + 42), label, font=f2, fill=E.BROWN, anchor="ls")
        out.append(im)
    return out


def actual_size(slug):
    """slug: a design's, or the picture itself (a photo magnet, a studio design)."""
    im = E.cream_bg(S, S)
    size, cx, cy = 640, 640, 900
    im = E.drop_tile(im, slug if isinstance(slug, Image.Image) else art(slug), cx, cy, size, 0, shadow=0.24)
    d = ImageDraw.Draw(im)
    head(d, "Actual size", "2 x 2 inches (5 x 5 cm)", y=150, size=80)
    x0, x1, y0, y1 = cx - size / 2, cx + size / 2, cy - size / 2, cy + size / 2
    col, lab = E.BROWN, E.font("jost", 40, 600)
    d.line([(x0, y0 - 70), (x1, y0 - 70)], fill=col, width=4)
    d.line([(x0, y0 - 90), (x0, y0 - 50)], fill=col, width=4)
    d.line([(x1, y0 - 90), (x1, y0 - 50)], fill=col, width=4)
    tw = d.textlength("2 in", font=lab)
    d.rectangle([cx - tw / 2 - 18, y0 - 100, cx + tw / 2 + 18, y0 - 40], fill=im.getpixel((int(cx), int(y0 - 120))))
    d.text((cx, y0 - 56), "2 in", font=lab, fill=col, anchor="ms")
    d.line([(x1 + 70, y0), (x1 + 70, y1)], fill=col, width=4)
    d.line([(x1 + 50, y0), (x1 + 90, y0)], fill=col, width=4)
    d.line([(x1 + 50, y1), (x1 + 90, y1)], fill=col, width=4)
    d.rectangle([x1 + 40, cy - 50, x1 + 100, cy + 50], fill=im.getpixel((int(x1 + 120), int(cy))))
    d.text((x1 + 70, cy - 6), "2", font=lab, fill=col, anchor="ms")
    d.text((x1 + 70, cy + 38), "in", font=lab, fill=col, anchor="ms")
    dx, dy = x1 + 170, cy - 170
    d.text((dx, dy), "THE DETAILS", font=E.font("josefin", 30, 600), fill=E.BROWN_SOFT, anchor="ls")
    for i, line in enumerate(["2 x 2 inch square", "Square corners", "Glossy, wipe-clean", "Strong magnet back", "Pressed by hand"]):
        d.text((dx, dy + 66 + i * 56), line, font=E.font("jost", 36, 420), fill=E.BROWN, anchor="ls")
    E.text_center(d, (S / 2, S - 150), "Just right for a busy fridge", E.font("caveat", 64), "#C57A0A")
    return im


def good_to_know():
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    head(d, "Little Hive House", "Good to know", y=150, size=80)
    seal = Image.open(ROOT / "tools" / "etsy_shop" / "shop-icon.png").convert("RGB").resize((520, 520), Image.LANCZOS)
    m = Image.new("L", seal.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, seal.width - 1, seal.height - 1], fill=255)
    im.paste(seal, (int(S / 2 - 260), 330), m)
    d = ImageDraw.Draw(im)
    points = [("Made by hand, to order", "Printed, pressed and packed by us"),
              ("Ships in 1 to 2 business days", "With tracking"),
              ("Mix any designs", "Pick as many as you like, from any collection"),
              ("Ready to gift", "Each magnet in a protective sleeve")]
    y = 960
    for i, (t, sub) in enumerate(points):
        cx = 420
        d.ellipse([cx - 30, y - 42, cx + 30, y + 18], fill=E.HONEY)
        d.text((cx, y - 4), str(i + 1), font=E.font("josefin", 34, 700), fill="#FFFFFF", anchor="ms")
        d.text((cx + 60, y - 6), t, font=E.font("jost", 44, 600), fill=E.BROWN, anchor="ls")
        d.text((cx + 60, y + 44), sub, font=E.font("jost", 32, 400), fill=E.BROWN_SOFT, anchor="ls")
        y += 140
    return im


def languages(name, slugs, langs):
    """Faith: the first phrase in the 10 languages, each with its language (the second menu)."""
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    head(d, name, "Every phrase in 10 languages", y=130, size=70)
    cols, size, gx, gy, top = 4, 260, 350, 360, 300
    rows = [slugs[0:4], slugs[4:8], slugs[8:10]]
    k = 0
    for r, row in enumerate(rows):
        for c, slug in enumerate(row):
            x = S / 2 + (c - (len(row) - 1) / 2) * gx
            y = top + r * gy + size / 2
            im = E.drop_tile(im, art(slug), x, y, size, 0, shadow=0.18)
            d = ImageDraw.Draw(im)
            d.text((x, y + size / 2 + 44), langs[k], font=E.font("jost", 32, 500), fill=E.BROWN, anchor="ms")
            k += 1
    E.text_center(d, (S / 2, S - 90), "Pick the phrase, then the language", E.font("caveat", 60), "#C57A0A")
    return im


def build_two(l):
    """Faith (two menus: Phrase and Language): the English design of each phrase, numbered like the Phrase menu."""
    L = len(l["variations"][1]["options"])
    english = l["designs"][::L]
    designs = [(slug, o.split(" ", 1)[1]) for slug, o in zip(english, l["variations"][0]["options"])]
    photos = [hero(english[0]), cover(l["name"], english, len(english), f"{len(english)} phrases  ·  10 languages  ·  2 x 2 in magnets")] + guides(l["name"], designs, "Pick your phrase")
    photos += [languages(l["name"], l["designs"][:L], l["variations"][1]["options"]), actual_size(english[0]), good_to_know()]
    return photos[:9]


def build(l):
    if len(l["variations"]) > 1:
        photos = build_two(l)
        out = OUT / l["id"]
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("*.jpg"):
            old.unlink()
        for i, im in enumerate(photos):
            im.convert("RGB").save(out / f"{i + 1}.jpg", quality=84, optimize=True, progressive=True)
        return len(photos)
    names = [o for o in l["variations"][0]["options"]]
    designs = []
    for i, slug in enumerate(l["designs"]):
        label = names[i].split(" ", 1)[1] if " " in names[i] else names[i]
        designs.append((slug, label.replace(" ·", "").strip(" ·")))
    # the main photo and the cover lead with the new painted designs, mixed with the older ones (owners, 8 Dec 2026);
    # the numbered guides keep the menu's order (option n = designs[n-1] for every order already sold)
    import painted as _painted
    SKIP.clear()
    SKIP.update(l["designs"][n - 1] for n in l.get("retired", []))
    live = [x for x in l["designs"] if x not in SKIP]
    new = [x for x in live if x.endswith(("-painted", "-poster")) or x.startswith("watercolor-cities/")]
    shown = [new[0]] + _painted.mix(new[1:], [x for x in live if x not in new]) if new else live
    photos = [hero(shown[0]), cover(l["name"], shown, len(live))] + guides(l["name"], designs)
    photos += [actual_size(shown[0]), good_to_know()]
    photos = photos[:9]
    out = OUT / l["id"]
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.jpg"):
        old.unlink()
    for i, im in enumerate(photos):
        im.convert("RGB").save(out / f"{i + 1}.jpg", quality=84, optimize=True, progressive=True)
    return len(photos)


# ---------------------------------------------------------------- photo, Personalize and business packs
SHARED = OUT / "_packs"
CATALOG = ROOT / "functions" / "catalog.json"
SITE_URL = "littlehivehouse.com/tiktok"
# the photo magnets shown for each photo product (assets/showcase), the theme first
SHOW = {"photo-magnets": ["family-1", "pets-2", "wedding-1", "travel-1", "baby-1", "graduation-1", "family-2", "pets-1", "wedding-2"],
        "pet-photo-magnets": ["pets-1", "pets-2", "pets-3"],   # every pet we have, bigger
        "family-photo-magnets": ["family-1", "family-2", "family-3", "baby-1", "baby-2", "graduation-2", "wedding-1", "baby-3", "travel-1"]}


def kind_of(l):
    return "photo" if l["kind"] == "photo" else "business" if l["id"].startswith("biz-") else "personal"


def occ(slug):
    return Image.open(ROOT / "assets" / "occasions" / f"{slug}.webp").convert("RGB")


def show(name):
    return Image.open(ROOT / "assets" / "showcase" / f"{name}.webp").convert("RGB")


def save(im, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(path, quality=82, optimize=True, progressive=True)
    return str(path.relative_to(ROOT))


def tiles(im, pics, gap=50):
    """Up to nine magnets, three by three (three or fewer: one row, bigger), in the middle under the title."""
    show_ = pics[:9]
    size = 285 if len(show_) > 3 else 420
    cols = 3 if len(show_) >= 5 else len(show_)
    rows = (len(show_) + cols - 1) // cols
    top = (420 + S - 130) / 2 - (rows * size + (rows - 1) * gap) / 2
    for i, pic in enumerate(show_):
        r, c = divmod(i, cols)
        in_row = min(cols, len(show_) - r * cols)
        im = E.drop_tile(im, pic, S / 2 + (c - (in_row - 1) / 2) * (size + gap), top + r * (size + gap) + size / 2, size, 0, shadow=0.2)
    return im


def pack_designs(l, n=9):
    """Nine of the listing's designs, one of each kind first (coupon, number, QR, photo…), the way the site's rows go."""
    rows = json.loads((ROOT / "assets" / "designs" / f"{l['id'].replace('biz-', '', 1)}.json").read_text())
    row = {d["slug"]: d.get("row", "") for d in rows}
    seen, pick = set(), []
    for slug in l["designs"]:
        if row.get(slug, "") not in seen:
            seen.add(row.get(slug, ""))
            pick.append(slug)
    return (pick + [x for x in l["designs"] if x not in pick])[:n]


def pack_cover(l):
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    k = kind_of(l)
    name = {"photo": l["name"].capitalize(), "business": f"For your {l['name'].lower()}" if "business" not in l["name"].lower() else "For your business",
            "personal": l["name"]}[k]
    head(d, "Little Hive House", name, y=150, size=104 if len(name) <= 18 else 84 if len(name) <= 26 else 66)
    sub = {"photo": "Your photos  ·  2 x 2 in square fridge magnets",
           "business": f"{len(l.get('designs', []))} designs  ·  your name, phone and logo",
           "personal": f"{len(l.get('designs', []))} designs  ·  made with your words"}[k]
    E.text_center(d, (S / 2, 345), sub, E.font("jost", 40, 420), E.BROWN_SOFT)
    im = tiles(im, [show(x) for x in SHOW[l["id"]]] if k == "photo" else [occ(x) for x in pack_designs(l)])
    d = ImageDraw.Draw(im)
    E.text_center(d, (S / 2, S - 70), "You choose after you order: " + SITE_URL, E.font("caveat", 56), "#C57A0A")
    return im


def steps_image(k):
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    head(d, "Ordering on TikTok", "How it works", y=150, size=92)
    third = {"photo": ("Send your photos", "Move and zoom each one, pick a frame and a caption"),
             "personal": ("Pick your design, type your words", "Names, a date, a place. You see it as you type"),
             "business": ("Pick your design, add your details", "Name, phone, website, your logo. You see it as you type")}[k]
    points = [("Pick your pack here", "And place your order on TikTok"),
              ("Go to " + SITE_URL, "Type your TikTok order number and ZIP code"),
              third,
              ("We make it by hand and ship it", "Printed, pressed and packed by us, with tracking")]
    y = 470
    for i, (t, sub) in enumerate(points):
        cx = 250
        d.ellipse([cx - 52, y - 70, cx + 52, y + 34], fill=E.HONEY)
        d.text((cx, y - 4), str(i + 1), font=E.font("josefin", 60, 700), fill="#FFFFFF", anchor="ms")
        d.text((cx + 100, y - 14), t, font=E.font("jost", 56, 600), fill=E.BROWN, anchor="ls")
        d.text((cx + 100, y + 50), sub, font=E.font("jost", 40, 400), fill=E.BROWN_SOFT, anchor="ls")
        y += 250
    E.text_center(d, (S / 2, S - 90), "We make your magnets once we have your " + ("photos" if k == "photo" else "words"), E.font("caveat", 58), "#C57A0A")
    return im


def prices_image(k):
    c = json.loads(CATALOG.read_text())
    if k == "photo":
        rows = [(p["size"], p["price"]) for p in sorted(c["packs"].values(), key=lambda p: p["size"])]
    else:
        g = "business" if k == "business" else "personal"
        rows = sorted((p["size"], p["price"]) for p in c["packages"].values() if p.get("group") == g)
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    head(d, "Little Hive House", "Pick your pack", y=150, size=92)
    E.text_center(d, (S / 2, 345), {"photo": "One photo per magnet, repeat any you like", "personal": "All the magnets in a pack are your design",
                                    "business": "All the magnets in a pack are your design"}[k], E.font("jost", 40, 420), E.BROWN_SOFT)
    y = 520
    gap = min(200, int(1000 / max(1, len(rows))))
    for n, price in rows:
        d.rounded_rectangle([300, y - 80, S - 300, y + 60], radius=26, fill="#FFFCF4", outline="#E8D6B3", width=3)
        d.text((360, y + 12), f"{n} {'magnet' if n == 1 else 'magnets'}", font=E.font("jost", 54, 600), fill=E.BROWN, anchor="ls")
        each = f"${price / n:.2f} each" if n > 1 else ""
        d.text((S - 360, y + 12), f"${price:g}", font=E.font("josefin", 60, 700), fill="#C57A0A", anchor="rs")
        if each:
            d.text((S / 2 + 140, y + 12), each, font=E.font("jost", 36, 400), fill=E.BROWN_SOFT, anchor="ms")
        y += gap
    E.text_center(d, (S / 2, S - 90), "Square, 2 x 2 in, with square corners", E.font("caveat", 60), "#C57A0A")
    return im


def frames_image():
    h = (ROOT / "photo-magnets.html").read_text()
    import re
    frames = json.loads(re.search(r"window.LHH_FRAMES=(\{.*?\});window", h, re.S).group(1))
    vis = [(f["id"], f["name"]) for f in frames["list"] if not f.get("hidden")][:20]
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    head(d, "Frames and captions, if you like", "Pick a frame for each photo", y=150, size=76)
    cols, size, gx, gy, top = 5, 215, 270, 285, 300
    for i, (fid, fname) in enumerate(vis):
        r, c = divmod(i, cols)
        x = S / 2 + (c - (cols - 1) / 2) * gx
        y = top + r * gy + size / 2
        im = E.drop_tile(im, Image.open(ROOT / "assets" / "email" / "thumbs" / "frames" / f"{fid}.jpg").convert("RGB"), x, y, size, 0, shadow=0.16)
        d = ImageDraw.Draw(im)
        label = fname if len(fname) <= 16 else fname[:15].rstrip() + "…"
        d.text((x, y + size / 2 + 40), label, font=E.font("jost", 28, 500), fill=E.BROWN, anchor="ms")
    E.text_center(d, (S / 2, S - 70), "Or no frame at all: the whole photo, edge to edge", E.font("caveat", 56), "#C57A0A")
    return im


def size_image(k):
    return actual_size(show("family-1") if k == "photo" else occ("pizza-night" if k == "business" else "p-family-1"))


def good_custom():
    im = E.cream_bg(S, S)
    d = ImageDraw.Draw(im)
    head(d, "Little Hive House", "Good to know", y=150, size=80)
    seal = Image.open(ROOT / "tools" / "etsy_shop" / "shop-icon.png").convert("RGB").resize((520, 520), Image.LANCZOS)
    m = Image.new("L", seal.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, seal.width - 1, seal.height - 1], fill=255)
    im.paste(seal, (int(S / 2 - 260), 330), m)
    d = ImageDraw.Draw(im)
    points = [("Made by hand, just for you", "Printed, pressed and packed by us"),
              ("You see it before you send it", "Every magnet, live, as you make it"),
              ("Send it on " + SITE_URL, "With your TikTok order number"),
              ("Questions? Message us on TikTok", "A real person reads every message")]
    y = 960
    for i, (t, sub) in enumerate(points):
        cx = 380
        d.ellipse([cx - 30, y - 42, cx + 30, y + 18], fill=E.HONEY)
        d.text((cx, y - 4), str(i + 1), font=E.font("josefin", 34, 700), fill="#FFFFFF", anchor="ms")
        d.text((cx + 60, y - 6), t, font=E.font("jost", 44, 600), fill=E.BROWN, anchor="ls")
        d.text((cx + 60, y + 44), sub, font=E.font("jost", 32, 400), fill=E.BROWN_SOFT, anchor="ls")
        y += 140
    return im


def build_shared():
    out = {}
    for k in ("photo", "personal", "business"):
        out[f"how-{k}"] = save(steps_image(k), SHARED / f"how-{k}.jpg")
        out[f"prices-{k}"] = save(prices_image(k), SHARED / f"prices-{k}.jpg")
        out[f"size-{k}"] = save(size_image(k), SHARED / f"size-{k}.jpg")
    out["frames"] = save(frames_image(), SHARED / "frames.jpg")
    out["good"] = save(good_custom(), SHARED / "good.jpg")
    return out


def build_pack(l, shared):
    """The pictures of a photo / Personalize / business product, in TikTok's order (the first is the main one)."""
    k = kind_of(l)
    for old in (OUT / l["id"]).glob("*.jpg"):
        old.unlink()
    cover = save(pack_cover(l), OUT / l["id"] / "1.jpg")
    if k == "photo":
        return [cover, "assets/feed/photo-pack-9.jpg", shared["how-photo"], shared["prices-photo"], shared["frames"], shared["size-photo"], shared["good"]]
    feed = f"assets/feed/custom/{'biz-' + l['id'][4:] if k == 'business' else 'pz-' + l['id'][2:]}.jpg"
    return [feed, cover, shared[f"how-{k}"], shared[f"prices-{k}"], shared[f"size-{k}"], shared["good"]]


def main(only):
    data = json.loads((ROOT / "functions" / "etsy-listings.json").read_text())
    counts, lists, shared = {}, {}, None
    for l in data["listings"]:
        if l["kind"] not in ("design", "photo", "custom") or (only and l["id"] not in only):
            continue
        if l["kind"] == "design":
            counts[l["id"]] = build(l)
        else:
            shared = shared or build_shared()
            lists[l["id"]] = build_pack(l, shared)
            counts[l["id"]] = len(lists[l["id"]])
        print(l["id"], counts[l["id"]], flush=True)
    meta = ROOT / "functions" / "tiktok-photos.json"
    m = json.loads(meta.read_text()) if meta.exists() else {"imagesVersion": 0, "photos": {}}
    m["photos"].update(counts)
    if lists:
        m.setdefault("lists", {}).update(lists)
    if os.environ.get("BUMP", "1") == "1":   # BUMP=0: only these products get a newer photo version (the others stay)
        m["imagesVersion"] = int(m.get("imagesVersion", 0)) + 1
    else:
        v = m.setdefault("versions", {})
        for k in counts:
            v[k] = max(int(m.get("imagesVersion", 0)), int(v.get(k, 0))) + 1
    meta.write_text(json.dumps(m, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
