"""The pictures of the home page's fridge (assets/hero): the kitchen scenes made with ChatGPT (16 Dec 2026) and a small
400 px copy of every magnet on the door, so the first screen stays light on phones.
  python3 tools/home_hero.py scenes cozinha-perto-deitada.png cozinha-perto-em-pe.png tamanho-real.png
  python3 tools/home_hero.py magnets        (needs the art in assets/: the owner's list is HERO_MAGNETS below)"""
import pathlib
import sys

from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "hero"

# ten magnets on the door, at their real size next to the handle and the daisies (2 in = 11% of the wide picture, 18% of the
# tall one), designs and customers' photos. Phones show the first nine, three by three. One place (SEASON) changes with the
# time of the year, by the visitor's date, like the garland and the "In season now" band; the others stay varied, never two
# of the same season (Thiago, 16 Dec 2026).
# (image, page, name, price, place on the wide picture in px of 1536 x 1024, tilt). The top row only shows on tall windows.
_A, _S = "assets/art/", "assets/showcase/"
SEASON = None
HERO_MAGNETS = [
    (_A + "places/new-york-poster", "m/places/new-york-poster.html", "New York", "$5", (800, 328), -1.6),
    (_S + "family-1", "photo-magnets.html", "Photo magnets", "$4", (1026, 320), 1.8),
    (SEASON, 0, "", "$5", (1250, 327), -1.3),
    (_A + "kitchen-words/just-a-pinch-painted", "m/kitchen-words/just-a-pinch-painted.html", "Just a Pinch", "$5", (804, 538), 1.4),
    (_S + "pets-1", "photo-magnets.html", "Photo magnets", "$4", (1022, 542), -1.5),
    (_A + "great-masters/the-great-wave-painted", "m/great-masters/the-great-wave-painted.html", "The Great Wave", "$5", (1252, 536), 1.6),
    (_A + "world/santorini-poster", "m/world/santorini-poster.html", "Santorini", "$5", (1254, 752), -1.4),
    (_S + "wedding-1", "photo-magnets.html", "Photo magnets", "$4", (798, 116), 1.5),
    (_A + "home-notes/welcome-home-painted", "m/home-notes/welcome-home-painted.html", "Welcome Home", "$5", (1024, 112), -1.6),
    (_A + "brasil/cafune-painted", "m/brasil/cafune-painted.html", "Cafuné", "$5", (1251, 117), 1.3),
]
# 30 Dec 2026: the shop is a little paper shop now, so the first picture is a table with a bit of everything (the scenes:
# ChatGPT, table-wide.webp 2100 x 1024 and table-tall.webp 1024 x 1836). Kinds: card 5 x 7, bm 2 x 7, sq 2 x 2, all to the
# same scale. (kind, picture, page, name, price, place in % of the wide picture, place in % of the tall one, tilt)
_B = "assets/art/_paper/bookmark/"
HERO_TABLE = [
    ("card", "assets/art/_paper/card/birthday-blush", "cards.html", "Card", "$4.99", (59, 25), (5, 57.2), -2.2),
    ("bm", _B + "one-more-chapter", "bookmarks.html", "Bookmark", "$4.99", (76.6, 24.5), (46.5, 57.2), 1.6),
    ("bm", _B + "bloom", "bookmarks.html", "Bookmark", "$4.99", (84, 26), (63.5, 57.8), -1.4),
    ("sq", _A + "places/new-york-poster", "shop.html", "Magnet", "$5", (91.8, 25), (81, 57.2), 2),
    ("sq", _S + "family-1", "photo-magnets.html", "Your photos", "$4", (91.6, 41.5), (80.6, 67.8), -2),
    ("sq", _A + "great-masters/the-great-wave-painted", "stickers.html", "Sticker packs", "$12", (92, 58), (81.2, 78.4), 1.4),
    ("sq", None, "", "", "$5", (59.4, 77.5), (5, 89.4), 1.8),
    ("sq", _A + "world/santorini-poster", "stickers.html", "Sticker packs", "$12", (67.4, 78.3), (24, 90), -1.6),
    ("sq", _S + "pets-1", "photo-magnets.html", "Your photos", "$4", (75.4, 77.6), (43, 89.3), 2.2),
    ("sq", _A + "kitchen-words/just-a-pinch-painted", "shop.html", "Magnet", "$5", (83.4, 78.4), (62, 90), -1.8),
]
# (first day, last day, id, the magnet). Every day of the year is in exactly one of them.
HERO_SEASONS = [
    ("12-26", "01-03", "newyear", ["holidays/happy-new-year-painted"]),
    ("01-04", "02-14", "valentine", ["holidays/be-mine-painted"]),
    ("02-15", "02-29", "warm", ["places/honolulu-poster"]),
    ("03-01", "03-17", "stpatricks", ["ireland/st-patricks-day-painted"]),
    ("03-18", "04-20", "easter", ["holidays/happy-easter-painted"]),
    ("04-21", "05-11", "mothers", ["holidays/best-mom-ever"]),
    ("05-12", "05-31", "bigdays", ["holidays/congrats-grad"]),
    ("06-01", "06-21", "fathers", ["holidays/reel-cool-dad"]),
    ("06-22", "07-04", "july4", ["holidays/happy-fourth-painted"]),
    ("07-05", "08-31", "summer", ["summer/pool-day-painted"]),
    ("09-01", "10-14", "fall", ["fall/hello-fall-painted"]),
    ("10-15", "10-31", "halloween", ["halloween/trick-or-treat-painted"]),
    ("11-01", "11-27", "thanksgiving", ["holidays/give-thanks-painted"]),
    ("11-28", "12-25", "christmas", ["christmas/santas-workshop-painted"]),
]


def small(img):
    """assets/art/places/new-york-poster -> assets/hero/m-places-new-york-poster.webp"""
    return "assets/hero/m-" + "-".join(pathlib.PurePosixPath(img).parts[-2:]) + ".webp"


def magnets():
    OUT.mkdir(exist_ok=True)
    for img in [m[0] for m in HERO_MAGNETS if m[0]] + [m[1] for m in HERO_TABLE if m[0] == 'sq' and m[1]] + [_A + d for se in HERO_SEASONS for d in se[3]]:
        with Image.open(ROOT / (img + ".webp")) as im:
            im.convert("RGB").resize((400, 400), Image.LANCZOS).save(ROOT / small(img), quality=80, method=6)


# the photos of "Your photos, on the fridge": (photo, the square that becomes the magnet: left, top, side, in pixels).
# Only photos with real room above the heads, never a background made up around them (Thiago, 16 Dec 2026); the square
# always keeps every head whole, with air above it.
STORY_PHOTOS = {
    "pets": ("dog-2", 285, 92, 505),
    "family": ("family-5", 212, 95, 640),
    "wedding": ("bride-3", 232, 70, 530),
    "baby": ("family-3", 248, 80, 505),
    "graduation": ("grad-1", 372, 88, 490),
    "travel": ("beach-3", 240, 88, 515),
}


def chips():
    """The little picture on each occasion's button: the same magnet, small."""
    for occ, (photo, x, y, side) in STORY_PHOTOS.items():
        with Image.open(ROOT / "assets" / "stock" / f"{photo}.webp") as im:
            im.convert("RGB").crop((x, y, x + side, y + side)).resize((144, 144), Image.LANCZOS).save(OUT / f"chip-{occ}.webp", quality=82, method=6)


def scenes(wide, tall, hand):
    OUT.mkdir(exist_ok=True)
    w = Image.open(wide).convert("RGB")
    # very wide windows need more wall on the left: the plain wall with its leaf shadow carries on, mirrored (1536 -> 2100 px)
    more = Image.new("RGB", (2100, w.height))
    more.paste(w, (564, 0))
    more.paste(ImageOps.mirror(w.crop((0, 0, 564, w.height))), (0, 0))
    more.save(OUT / "kitchen-wide.webp", quality=82, method=6)
    # phones need more wall above the fridge for the words: the top of the wall (plain, with soft leaf shadows) grows taller
    t = Image.open(tall).convert("RGB")
    top, grown = 560, 860
    new = Image.new("RGB", (t.width, t.height + grown - top))
    new.paste(t.crop((0, 0, t.width, top)).resize((t.width, grown), Image.LANCZOS), (0, 0))
    new.paste(t.crop((0, top, t.width, t.height)), (0, grown))
    new.save(OUT / "kitchen-tall.webp", quality=80, method=6)
    # the plain door, for the photo-to-magnet line, and the same door with a hand, for the real size
    w.crop((800, 60, 1500, 740)).resize((1200, 1166), Image.LANCZOS).save(OUT / "door.webp", quality=80, method=6)
    Image.open(hand).convert("RGB").save(OUT / "real-size.webp", quality=82, method=6)


if __name__ == "__main__":
    if sys.argv[1:2] == ["scenes"]:
        scenes(*sys.argv[2:5])
    else:
        magnets()
        chips()
