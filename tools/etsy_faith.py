"""The Faith collections on Etsy (Nov 2026): one listing per faith, after the Heritage listings, as on the site.

Each faith has 15 to 19 phrases, every one in the site's 10 languages (150 to 190 designs), and Etsy takes at most 70
options in a listing. So these listings have two menus, "Phrase" and "Language": option (phrase p, language j) is the
design designs[(p - 1) * 10 + j] (functions/etsy.js inventory, functions/etsy-orders.js, functions/tiktok-products.js).
The photos are made by tools/etsy_photos.py (a scene of its own for each faith, the phrase guide and the language guide).
Usage:  python3 tools/etsy_faith.py      (texts and menus; then BUMP=0 python3 tools/etsy_photos.py faith-...)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import etsy_photos as EP   # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
P = ROOT / "functions" / "etsy-listings.json"

# the site's order of the languages in each phrase's group of 10 (designs/<faith>/<phrase>[-<lang>].svg)
LANGS = [("", "English"), ("pt", "Portuguese"), ("es", "Spanish"), ("fr", "French"), ("fil", "Tagalog"), ("vi", "Vietnamese"),
         ("zh", "Chinese"), ("ko", "Korean"), ("ru", "Russian"), ("ar", "Arabic")]

FAITH = {
    "faith-christian": ("Christian", "Bible Verse Magnet, Christian Fridge Magnet, Scripture Gift, Psalm 23, Faith Gift, Church Gift, 10 Languages, 2x2",
        "Beloved Bible verses, hand-painted as little magnets: stained glass, watercolor wreaths, gold on deep green and sweet, simple lettering. Every verse comes in 10 languages, a lovely gift for church friends, Sunday school teachers and family far from home.",
        ["bible verse magnet", "christian gift", "scripture gift", "faith magnet", "psalm 23", "church gift", "sunday school gift",
         "fridge magnets", "pastor gift", "baptism gift", "spanish bible verse", "christian decor", "prayer magnet"]),
    "faith-jewish": ("Jewish", "Shalom Magnet, Jewish Fridge Magnet, Shabbat Shalom, Hanukkah Gift, Hebrew Blessing, Judaica Gift, 10 Languages, 2x2",
        "Shalom, Shabbat, Hanukkah and the Psalms, with the Hebrew alongside, painted in blues and gold. Every design comes in 10 languages: a small piece of Judaica for the kitchen, a Hanukkah gift or a hostess gift for Shabbat dinner.",
        ["shalom magnet", "jewish gift", "judaica gift", "shabbat shalom", "hanukkah gift", "hebrew blessing", "jewish kitchen",
         "fridge magnets", "passover gift", "rosh hashanah", "hostess gift", "mazel tov", "chanukah gift"]),
    "faith-islamic": ("Muslim", "Bismillah Magnet, Islamic Fridge Magnet, Ramadan Gift, Eid Gift, Arabic Calligraphy Style, Muslim Gift, 10 Languages, 2x2",
        "Bismillah, Alhamdulillah, Ramadan and lines from the Qur'an, with the Arabic alongside. No figures: only lettering, lanterns, arches and stars. Every design comes in 10 languages, a sweet Eid or Ramadan gift.",
        ["bismillah magnet", "islamic gift", "muslim gift", "ramadan gift", "eid gift", "eid mubarak", "alhamdulillah",
         "fridge magnets", "ramadan decor", "islamic decor", "arabic gift", "muslim kitchen", "hajj gift"]),
    "faith-hindu": ("Hindu", "Om Magnet, Hindu Fridge Magnet, Diwali Gift, Namaste, Bhagavad Gita Quote, Sanskrit Blessing, 10 Languages, 2x2",
        "Om, Namaste, Diwali, Holi and words from the Gita and the Upanishads, with the Sanskrit alongside, in marigold and lotus colors. Every design comes in 10 languages, a little Diwali gift that fits in a card.",
        ["om magnet", "hindu gift", "diwali gift", "namaste magnet", "bhagavad gita", "sanskrit gift", "holi gift",
         "fridge magnets", "puja gift", "indian gift", "yoga gift", "lotus magnet", "hindu decor"]),
    "faith-buddhist": ("Buddhist", "Buddhist Magnet, Lotus Fridge Magnet, Metta Loving Kindness, Dhammapada Quote, Zen Gift, Meditation Gift, 10 Languages, 2x2",
        "Loving-kindness, the lotus and lines from the Dhammapada, in quiet ink-wash, lotus ponds and soft color. Every design comes in 10 languages, a calm little gift for the meditation corner or the kitchen.",
        ["buddhist gift", "lotus magnet", "loving kindness", "metta", "dhammapada", "zen gift", "meditation gift",
         "fridge magnets", "mindfulness gift", "yoga gift", "buddha quote", "peace magnet", "calm gift"]),
    "faith-spiritist": ("Spiritist", "Spiritist Magnet, Allan Kardec Quote, Peace and Light Fridge Magnet, Charity Quote, Spiritism Gift, 10 Languages, 2x2",
        "Peace and light, charity and the words of Allan Kardec, in soft blues and gold. Every design comes in 10 languages, a gentle gift for friends from the spiritist center.",
        ["spiritist gift", "allan kardec", "spiritism", "peace and light", "charity quote", "kardec quote", "spiritual gift",
         "fridge magnets", "espirita", "brazilian gift", "faith magnet", "encouragement", "spiritual decor"]),
    "faith-sikh": ("Sikh", "Ik Onkar Magnet, Sikh Fridge Magnet, Waheguru, Chardi Kala, Gurmukhi Blessing, Vaisakhi Gift, 10 Languages, 2x2",
        "Ik Onkar, Waheguru, Chardi Kala and the words of the Gurus, with the Gurmukhi alongside, in saffron and deep blue. Every design comes in 10 languages, a small gift for Vaisakhi or Gurpurab.",
        ["ik onkar", "sikh gift", "waheguru", "chardi kala", "gurmukhi", "vaisakhi gift", "punjabi gift",
         "fridge magnets", "gurpurab gift", "sikh decor", "khanda", "satnam", "sikh kitchen"]),
    "faith-umbanda-candomble": ("Umbanda & Candomblé", "Axe Magnet, Umbanda Candomble Fridge Magnet, Orixa Greeting, Iemanja Oxum Ogum, Afro Brazilian Gift, 10 Languages, 2x2",
        "Axé and Saravá, and the greeting of each orixá with its own colors and symbol: the waves of Iemanjá, the mirror of Oxum, the sword of Ogum, the lightning of Iansã. Every design comes in 10 languages, a respectful little gift for the terreiro family.",
        ["axe magnet", "umbanda", "candomble", "orixa", "iemanja", "oxum", "ogum",
         "fridge magnets", "afro brazilian", "brazilian gift", "iansa", "yoruba gift", "spiritual gift"]),
    "faith-bahai": ("Bahá'í", "Bahai Magnet, The Earth Is But One Country, Unity Quote Fridge Magnet, Bahaullah Quote, Naw Ruz Gift, 10 Languages, 2x2",
        "The unity of humankind in the words of Bahá'u'lláh: one country, one family, the fruits of one tree. Every design comes in 10 languages, a gift for Naw-Rúz, Ridván or a devotional gathering.",
        ["bahai gift", "bahaullah quote", "unity quote", "one country", "naw ruz gift", "ridvan", "bahai faith",
         "fridge magnets", "oneness", "world peace", "unity gift", "spiritual gift", "peace magnet"]),
    "faith-taoist": ("Taoist", "Tao Te Ching Magnet, Taoist Fridge Magnet, Lao Tzu Quote, Yin Yang, Way of Water, Zen Wisdom Gift, 10 Languages, 2x2",
        "The Tao, water, stillness and simple wisdom from the Tao Te Ching, with the Chinese alongside, in ink and red seals. Every design comes in 10 languages, a quiet gift for a thoughtful friend.",
        ["tao te ching", "taoist gift", "lao tzu quote", "yin yang", "way of water", "zen wisdom", "chinese gift",
         "fridge magnets", "philosophy gift", "wisdom quote", "calm gift", "meditation gift", "ink art"]),
}

# phrase names for the menu (Etsy: 20 characters with the number), where the site's name doesn't fit
SHORT = {
    "faith-christian": {1: "Lord my shepherd", 2: "Lamp unto my feet", 4: "God so loved", 5: "Rejoice always",
                        6: "Philippians 4:13", 8: "Me and my house", 11: "Faith hope love", 13: "In the beginning",
                        14: "Joy of the Lord", 16: "Trust in the Lord", 17: "Shepherd vintage", 18: "Be still vintage",
                        19: "Lord bless thee"},
    "faith-jewish": {10: "Good and pleasant", 11: "Love thy neighbor", 12: "Lord bless you", 14: "Light (Genesis)"},
    "faith-islamic": {9: "Hardship and ease", 10: "He is with you", 11: "With the patient", 12: "Remember Me",
                      13: "God is the Light", 15: "Mercy for all"},
    "faith-hindu": {3: "Darkness to light", 6: "World one family", 8: "Soul never born", 9: "Truth triumphs",
                    13: "May all be happy", 14: "Lift yourself up", 15: "Jai Shri Krishna"},
    "faith-buddhist": {1: "May all be happy", 2: "Hatred ceases", 4: "Anger with love", 5: "Om Mani Padme Hum",
                       6: "Be a lamp", 7: "Avoid evil", 11: "Word of peace", 12: "This moment"},
    "faith-spiritist": {2: "Be born, reborn", 4: "Unshakable faith", 5: "A true spiritist", 6: "Supreme intellect",
                        7: "Work, solidarity", 10: "Cause and effect", 13: "May this home", 15: "God, our Father"},
    "faith-sikh": {5: "Sarbat da Bhala", 6: "Three pillars", 7: "Waheguru Ji Fateh", 8: "All humanity one",
                   14: "Fear no one", 15: "In God's name"},
    "faith-bahai": {1: "One country", 2: "Light of unity", 3: "Fruits one tree", 4: "World-embracing", 5: "Be generous",
                    8: "Consort with all", 9: "Mine rich in gems", 10: "Unity, diversity", 14: "Blessed house",
                    15: "Radiant heart"},
    "faith-taoist": {2: "Thousand miles", 3: "Softer than water", 4: "Knowing yourself", 5: "Good like water",
                     7: "Knows enough", 9: "Stillness", 10: "Know when to stop", 11: "Three treasures", 12: "Harmony",
                     13: "Great things", 14: "Tao that is told"},
}

WHAT = ("WHAT YOU GET\nOne 2 x 2 inch square magnet with square corners, a glossy front and a strong magnet back. "
        "Pick your phrase and its language in the two menus. The phrase numbers match the phrase guide in the photos, "
        "and every phrase comes in all 10 languages: English, Portuguese, Spanish, French, Tagalog, Vietnamese, Chinese, "
        "Korean, Russian and Arabic.")


def menus(lid):
    """(phrase options, language options, designs in menu order) from the site's collection page."""
    designs = EP.site_designs(lid)
    assert len(designs) % len(LANGS) == 0, (lid, len(designs))
    phrases, order = [], []
    for p in range(len(designs) // len(LANGS)):
        group = designs[p * len(LANGS):(p + 1) * len(LANGS)]
        base = group[0][0]
        for j, (code, _) in enumerate(LANGS):     # the group is one phrase in the site's 10 languages, English first
            assert group[j][0] == (base if not code else f"{base}-{code}"), (lid, group[j][0], base, code)
        short = SHORT.get(lid, {}).get(p + 1)
        name = f"{p + 1:02d} {short}" if short else EP.option_name(p + 1, group[0][1])
        assert len(name) <= 20, (lid, name)
        phrases.append(name)
        order += [f"{lid}/{s}" for s, _ in group]
    assert len(set(phrases)) == len(phrases), (lid, phrases)
    return phrases, [n for _, n in LANGS], order


def main():
    data = json.loads(P.read_text())
    tmpl = next(l for l in data["listings"] if l["id"] == "india")
    rest = tmpl["description"][tmpl["description"].index("\n\nMADE BY HAND"):]
    L = [l for l in data["listings"] if l["id"] not in FAITH]
    new = []
    for lid, (name, title, intro, tags) in FAITH.items():
        assert len(title) <= 140, (lid, len(title))
        assert len(tags) == 13 and all(len(t) <= 20 for t in tags) and len(set(tags)) == 13, lid
        phrases, langs, order = menus(lid)
        old = next((l for l in data["listings"] if l["id"] == lid), {})
        new.append({
            "id": lid, "kind": "design", "name": name, "section": "Faith", "title": title, "tags": tags, "price": tmpl["price"],
            "variations": [{"name": "Phrase", "options": phrases}, {"name": "Language", "options": langs}],
            "images": old.get("images", 0), "description": intro + "\n\n" + WHAT + rest,
            "alt": f"{name} faith fridge magnet by Little Hive House", "designs": order,
            **({"imagesVersion": old["imagesVersion"]} if old.get("imagesVersion") else {}),
        })
        print(lid, len(phrases), "phrases", len(order), "designs")
    at = next(i for i, l in enumerate(L) if l["id"] == "france") + 1   # after Heritage, as on the site
    data["listings"] = L[:at] + new + L[at:]
    P.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
