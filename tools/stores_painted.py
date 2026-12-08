"""Puts the painted designs (tools/painted.py) in the stores' listings: functions/etsy-listings.json, which Etsy, TikTok
Shop and Amazon all read (8 Dec 2026, owners).

- USA Places, World Places and Watercolor Cities painted get listings of their own, at the front of the shop (the
  owners: the new places are the shop's cover); the older Places and World listings stay as they are.
- The other painted designs go at the END of their collection's listing. A listing's designs never change order:
  option n is designs[n-1] for every order already sold (functions/etsy-orders.js, tiktok-orders.js, amazon-orders.js).
- The shop's order: the painted places first, then a balance of photo magnets, personalized and business magnets,
  then the collections as before.
Each listing it changes gets a newer photo version of its own ("imagesVersion"), so only those get new photos.
Then:  python3 tools/etsy_photos.py <ids>   and   BUMP=0 python3 tools/tiktok_photos.py <ids>   (BUMP=0 for Etsy too).
Running it again changes nothing."""
import copy
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import painted  # noqa: E402
from etsy_photos import option_name  # noqa: E402

P = ROOT / "functions" / "etsy-listings.json"
ETSY_MAX_OPTIONS = 70   # Etsy's limit for one variation


def body(base, lead):
    """The description of a sister listing: its own first paragraph, the rest as the older listing's."""
    rest = base["description"].split("\n\n", 1)[1]
    return f"{lead}\n\n{rest}"


NEW_LISTINGS = {
    "places-painted": ("places", "USA Places · Painted Posters",
        "Painted Travel Poster Magnets, USA City and National Park Fridge Magnet, Road Trip Souvenir, Travel Lover Gift, Handmade 2x2",
        "Our new hand-painted travel posters of the American places people love most: New York and the Statue of Liberty, "
        "San Francisco, Nashville, Yellowstone, the Grand Canyon, Miami Beach and many more, each with its name in big "
        "letters. A little souvenir of a trip, or of home.",
        ["travel magnet", "national park gift", "city magnet", "road trip gift", "travel poster", "usa souvenir",
         "painted magnet", "fridge magnets", "new york magnet", "state magnet", "housewarming gift", "travel lover gift",
         "vintage travel art"]),
    "world-painted": ("world", "World Places · Painted Posters",
        "Painted World Travel Poster Magnets, Paris Kyoto Santorini Fridge Magnet, Travel Souvenir, Wanderlust Gift, Handmade 2x2",
        "Our new hand-painted travel posters from around the world: Paris, Kyoto, Santorini, Venice, Rio, London and many "
        "more, each with its name in big letters. For the trips you took and the ones still on the list.",
        ["travel magnet", "paris magnet", "santorini gift", "world travel", "wanderlust gift", "travel poster",
         "painted magnet", "fridge magnets", "kyoto magnet", "venice magnet", "travel lover gift", "bucket list gift",
         "europe travel"]),
    "watercolor-cities": ("watercolor-cities", "Watercolor Cities",
        "Watercolor City Magnets, London Paris Kyoto Fridge Magnet, City Sketch Souvenir, Travel Lover Gift, Watercolor Art, Handmade 2x2",
        "Pen sketches washed in soft watercolor: the bridges, domes and old streets of the cities we love, on warm paper. "
        "London, Paris, Kyoto, Lisbon, Prague, New York and more.",
        ["watercolor magnet", "city magnet", "travel magnet", "london magnet", "paris magnet", "city sketch",
         "travel gift", "fridge magnets", "watercolor art", "souvenir magnet", "housewarming gift", "travel lover gift",
         "europe travel"]),
}
# the front of the shop: the painted places, with photo, personalized and business magnets in between
FRONT = ["places-painted", "photo-magnets", "world-painted", "p-family", "biz-general", "watercolor-cities", "p-photo"]


def main():
    data = json.loads(P.read_text())
    L = data["listings"]
    by = {l["id"]: l for l in L}
    v = int(data.get("imagesVersion", 1)) + 1
    changed = []
    for lid, (col, name, title, lead, tags) in NEW_LISTINGS.items():
        if lid in by:
            continue
        base = by["places"]
        l = copy.deepcopy(base)
        designs = [f"{col}/{s}" for _, s, _ in painted.NEW[col]]
        l.update(id=lid, name=name, title=title, tags=tags, description=body(base, lead), designs=designs,
                 alt=f"{name} fridge magnet by Little Hive House", section="Places")
        l["variations"] = [{"name": "Design", "options": [option_name(i + 1, t) for i, (_, _, t) in enumerate(painted.NEW[col])]}]
        assert len(tags) == 13 and all(len(t) <= 20 for t in tags) and len(title) <= 140, lid
        L.append(l)
        by[lid] = l
        changed.append(lid)
    for col in painted.MIXED:
        l = by.get(col)
        if not l or len(l["variations"]) > 1:
            continue
        have = set(l["designs"])
        add = [(f"{col}/{s}", t) for _, s, t in painted.NEW[col] if f"{col}/{s}" not in have]
        if not add:
            continue
        opts = l["variations"][0]["options"]
        for x, t in add:
            l["designs"].append(x)
            opts.append(option_name(len(l["designs"]), t))
        assert len(opts) == len(l["designs"]) <= ETSY_MAX_OPTIONS, (col, len(opts))
        changed.append(col)
    for lid in changed:
        by[lid]["imagesVersion"] = v
    front = [by[i] for i in FRONT if i in by]
    data["listings"] = front + [l for l in L if l["id"] not in FRONT]
    P.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(" ".join(changed))


if __name__ == "__main__":
    main()
