"""The pictures of the home page's fridge (assets/hero): the kitchen scenes made with ChatGPT (16 Dec 2026) and a small
400 px copy of every magnet on the door, so the first screen stays light on phones.
  python3 tools/home_hero.py scenes cozinha-deitada.png cozinha-em-pe.png
  python3 tools/home_hero.py magnets        (needs the art in assets/: the owner's list is HERO_MAGNETS below)"""
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "hero"

# eleven best sellers-to-be, big and with room around them: designs and customers' photos, in rows of three from the top of
# the door (phones show the first eight). The handle sits at the left of row three, so that row has two.
# (image, page, name, price, nudge x, nudge y, tilt)
_A, _S = "assets/art/", "assets/showcase/"
HERO_MAGNETS = [
    (_A + "places/new-york-poster", "m/places/new-york-poster.html", "New York", "$5", 0, 3, -1.6),
    (_S + "family-1", "photo-magnets.html", "Photo magnets", "$4", 2, -4, 1.8),
    (_A + "birth-flowers/january-carnation-painted", "m/birth-flowers/january-carnation-painted.html", "January · Carnation", "$5", -1, 4, -1.2),
    (_A + "great-masters/the-great-wave-painted", "m/great-masters/the-great-wave-painted.html", "The Great Wave", "$5", 3, 0, 1.3),
    (_S + "pets-1", "photo-magnets.html", "Photo magnets", "$4", -2, 2, -1.5),
    (_A + "bee-kind/queen-bee-classic", "m/bee-kind/queen-bee-classic.html", "Queen Bee Classic", "$5", 1, -3, 2),
    (_A + "world/santorini-poster", "m/world/santorini-poster.html", "Santorini", "$5", 1, -2, 1.5),
    (_S + "wedding-1", "photo-magnets.html", "Photo magnets", "$4", -2, 3, -1.7),
    (_A + "night-sky/to-the-moon-and-back", "m/night-sky/to-the-moon-and-back.html", "Love You to the Moon and Back", "$5", 2, 2, -1.2),
    (_A + "home-notes/welcome-home-painted", "m/home-notes/welcome-home-painted.html", "Welcome Home", "$5", -2, -2, 1.6),
    (_A + "brasil/cafune-painted", "m/brasil/cafune-painted.html", "Cafuné", "$5", 1, 2, -1.4),
]


def small(img):
    """assets/art/places/new-york-poster -> assets/hero/m-places-new-york-poster.webp"""
    return "assets/hero/m-" + "-".join(pathlib.PurePosixPath(img).parts[-2:]) + ".webp"


def magnets():
    OUT.mkdir(exist_ok=True)
    for img, *_ in HERO_MAGNETS:
        with Image.open(ROOT / (img + ".webp")) as im:
            im.convert("RGB").resize((400, 400), Image.LANCZOS).save(ROOT / small(img), quality=80, method=6)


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
