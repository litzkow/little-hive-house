"""The pictures of the home page's fridge (assets/hero): the kitchen scenes made with ChatGPT (16 Dec 2026) and a small
400 px copy of every magnet on the door, so the first screen stays light on phones.
  python3 tools/home_hero.py scenes cozinha-deitada.png cozinha-em-pe.png
  python3 tools/home_hero.py magnets        (needs the art in assets/: the owner's list is HERO_MAGNETS below)"""
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "hero"

# eleven magnets, big and with room around them: designs and customers' photos, in rows of three from the top of the door
# (phones show the first eight). The handle sits at the left of row three, so that row has two. Three places (SEASON) change
# with the time of the year, by the visitor's date, like the garland and the "In season now" band (Thiago, 16 Dec 2026).
# (image, page, name, price, nudge x, nudge y, tilt)
_A, _S = "assets/art/", "assets/showcase/"
SEASON = None
HERO_MAGNETS = [
    (_A + "places/new-york-poster", "m/places/new-york-poster.html", "New York", "$5", 0, 1, -1.6),
    (_S + "family-1", "photo-magnets.html", "Photo magnets", "$4", 1, -2, 1.8),
    (SEASON, 0, "", "$5", 0, 1, -1.3),
    (SEASON, 1, "", "$5", 1, 0, 1.4),
    (_S + "pets-1", "photo-magnets.html", "Photo magnets", "$4", -1, 1, -1.5),
    (_A + "great-masters/the-great-wave-painted", "m/great-masters/the-great-wave-painted.html", "The Great Wave", "$5", 0, -1, 1.6),
    (_A + "world/santorini-poster", "m/world/santorini-poster.html", "Santorini", "$5", 0, -1, 1.5),
    (_S + "wedding-1", "photo-magnets.html", "Photo magnets", "$4", -1, 1, -1.7),
    (_A + "night-sky/to-the-moon-and-back", "m/night-sky/to-the-moon-and-back.html", "Love You to the Moon and Back", "$5", 1, 1, -1.2),
    (SEASON, 2, "", "$5", -1, -1, 1.6),
    (_A + "brasil/cafune-painted", "m/brasil/cafune-painted.html", "Cafuné", "$5", 0, 1, -1.4),
]
# (first day, last day, id, the three magnets). Every day of the year is in exactly one of them.
HERO_SEASONS = [
    ("12-26", "01-03", "newyear", ["holidays/happy-new-year-painted", "holidays/cheers", "holidays/happy-new-year"]),
    ("01-04", "02-14", "valentine", ["holidays/be-mine-painted", "holidays/be-my-valentine", "holidays/xoxo"]),
    ("02-15", "02-29", "warm", ["places/honolulu-poster", "world/bora-bora-poster", "places/miami-beach-poster"]),
    ("03-01", "03-17", "stpatricks", ["ireland/st-patricks-day-painted", "ireland/shamrock-painted", "ireland/the-claddagh-painted"]),
    ("03-18", "04-20", "easter", ["holidays/happy-easter-painted", "wise-words/bloom-where-you-are-painted", "great-masters/almond-blossom-painted"]),
    ("04-21", "05-11", "mothers", ["holidays/best-mom-ever", "home-notes/home-sweet-home-painted", "great-masters/water-lilies-painted"]),
    ("05-12", "05-31", "bigdays", ["holidays/congrats-grad", "holidays/just-married", "holidays/thank-you-teacher"]),
    ("06-01", "06-21", "fathers", ["holidays/reel-cool-dad", "americana/low-and-slow-painted", "bumper-stickers/running-on-coffee-painted"]),
    ("06-22", "07-04", "july4", ["holidays/happy-fourth-painted", "americana/land-of-the-free-painted", "americana/fourth-of-july-painted"]),
    ("07-05", "08-31", "summer", ["summer/pool-day-painted", "summer/endless-summer-painted", "summer/slice-of-summer-painted"]),
    ("09-01", "10-14", "fall", ["fall/hello-fall-painted", "fall/pumpkin-season-painted", "fall/sweater-weather-painted"]),
    ("10-15", "10-31", "halloween", ["halloween/trick-or-treat-painted", "halloween/happy-halloween-painted", "halloween/boo-crew-painted"]),
    ("11-01", "11-27", "thanksgiving", ["holidays/give-thanks-painted", "fall/thankful-painted", "fall/pie-season-painted"]),
    ("11-28", "12-25", "christmas", ["christmas/santas-workshop-painted", "christmas/merry-christmas-painted", "christmas/let-it-snow-painted"]),
]


def small(img):
    """assets/art/places/new-york-poster -> assets/hero/m-places-new-york-poster.webp"""
    return "assets/hero/m-" + "-".join(pathlib.PurePosixPath(img).parts[-2:]) + ".webp"


def magnets():
    OUT.mkdir(exist_ok=True)
    for img in [m[0] for m in HERO_MAGNETS if m[0]] + [_A + d for se in HERO_SEASONS for d in se[3]]:
        with Image.open(ROOT / (img + ".webp")) as im:
            im.convert("RGB").resize((400, 400), Image.LANCZOS).save(ROOT / small(img), quality=80, method=6)


# the photos of "Your photos, on the fridge": (photo, rows of background added on top, the square that becomes the magnet:
# left, top, side, in pixels of the finished picture). The square always keeps every head whole, with air above it.
STORY_PHOTOS = {
    "pets": ("dog-2", 0, 285, 92, 505),
    "family": ("grandparents-1", 140, 215, 120, 560),
    "wedding": ("wedding-1", 130, 318, 116, 562),
    "baby": ("family-3", 0, 248, 80, 505),
    "graduation": ("grad-1", 0, 372, 88, 490),
    "travel": ("beach-3", 0, 240, 88, 515),
}


def story():
    from PIL import ImageFilter
    for occ, (photo, add, *_box) in STORY_PHOTOS.items():
        im = Image.open(ROOT / "assets" / "stock" / f"{photo}.webp").convert("RGB")
        if add:   # two photos were cropped tight above the heads: their blurred background grows a little
            keep = 26
            band = im.crop((0, 0, im.width, keep)).resize((im.width, add + keep), Image.BICUBIC).filter(ImageFilter.GaussianBlur(9))
            new = Image.new("RGB", (im.width, im.height + add))
            new.paste(im, (0, add))
            mask = Image.new("L", (im.width, add + keep), 255)
            for y in range(keep):
                mask.paste(round(255 * (1 - (y + 1) / keep)), (0, add + y, im.width, add + y + 1))
            new.paste(band, (0, 0), mask)
            im = new
        im.save(OUT / f"story-{occ}.webp", quality=82, method=6)


def scenes(wide, tall):
    OUT.mkdir(exist_ok=True)
    w = Image.open(wide).convert("RGB")
    w.resize((2048, round(w.height * 2048 / w.width)), Image.LANCZOS).save(OUT / "kitchen-wide.webp", quality=80, method=6)
    # phones need more wall above the fridge for the words: the top of the wall (plain, with soft leaf shadows) grows taller
    t = Image.open(tall).convert("RGB")
    top, grown = 560, 860
    new = Image.new("RGB", (t.width, t.height + grown - top))
    new.paste(t.crop((0, 0, t.width, top)).resize((t.width, grown), Image.LANCZOS), (0, 0))
    new.paste(t.crop((0, top, t.width, t.height)), (0, grown))
    new.save(OUT / "kitchen-tall.webp", quality=80, method=6)
    # the plain door, for the photo-to-magnet line
    w.crop((860, 130, 1330, 570)).resize((1200, 1123), Image.LANCZOS).save(OUT / "door.webp", quality=80, method=6)


if __name__ == "__main__":
    if sys.argv[1:2] == ["scenes"]:
        scenes(*sys.argv[2:4])
    else:
        magnets()
        story()
