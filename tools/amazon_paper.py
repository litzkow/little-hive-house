"""Papelaria na Amazon (31/dez/2026): só pacotes, e o cliente escolhe cada peça pelo número (Thiago). Escreve
functions/amazon-paper.json e as fotos em assets/feed/amazon-paper/<família>/ (moram no R2):
  main-<n>.jpg   a principal de cada tamanho: fundo branco puro, só o produto, sem palavras em volta (regra da Amazon)
  <k>.jpg        as outras: como pedir, os quadros numerados, por dentro, tamanho e a mesa (tools/etsy_paper.py)
Preço: o do site + 20%, como os ímãs (functions/amazon-listings.js price); o frete é o da loja ($6.99 por pedido).
Rode:  python3 tools/amazon_paper.py [--textos] [família ...]   e depois python3 tools/r2_push.py"""
import html as H
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import etsy_paper as P  # noqa: E402

OUT = ROOT / "assets/feed/amazon-paper"
CAT = json.loads((ROOT / "functions/catalog.json").read_text())["paper"]["types"]
E = {l["id"]: l for l in P.build()}
TM = re.compile(re.search(r"const TRADEMARKS = /(.+)/i;", (ROOT / "functions/amazon-listings.js").read_text()).group(1), re.I)
up = lambda x: max(.99, math.ceil(round(x * 1.2, 2)) - .01)
deals = lambda t, ns: {n: round(up(next(p for c, p in CAT[t].get("deals", CAT[t].get("packs")) if c == n)), 2) for n in ns}

# família: (tipo, nome, de quais produtos do Etsy, assunto do título, primeira frase, palavras de busca, ocasião, herois, fundo)
F = {
 "cards-birthday": ("card", "Birthday cards", "card-birthday card-birthday-family card-birthday-funny", "Birthday Cards", "Tulips, cakes, starry skies, a sloth who came as fast as he could: birthday cards for everyone on your list.",
   "assorted birthday cards box happy bday card for women men mom dad friend coworkers office bulk funny floral", "Birthday", "birthday-tulips funny-sloth-balloon birthday-blush birthday-chocolate-cake mom-birthday-rose", "01"),
 "cards-kids-birthday": ("card", "Kids birthday cards", "card-birthday-kids", "Kids Birthday Cards", "Foxes, bunnies, trains and balloons: birthday cards for the kids in your life, and for every party invitation on the fridge.",
   "childrens birthday card boys girls son daughter grandson granddaughter nephew niece classroom teacher bulk assorted animals", "Birthday", "", "05"),
 "cards-thank-you": ("card", "Thank you cards", "card-thank-you", "Thank You Cards", "Sage leaves, wildflowers, a letter on the table: thank you cards for the host, the nurse, the neighbor and the teacher.",
   "thank you notes assorted floral botanical teacher appreciation wedding baby shower business bulk gratitude stationery", "Thank You", "thank-you-sage teacher-pear", "07"),
 "cards-funny": ("card", "Funny cards", "card-funny", "Funny Greeting Cards", "An angry goose who is not mad, a cactus asking for a hug, a capybara doing nothing today. For no reason at all.",
   "cute animal humor blank note card friendship just because encouragement coworker friend goose capybara cat dog assorted", "Friendship Day", "", "12"),
 "cards-love": ("card", "Love and anniversary cards", "card-love", "Love and Anniversary Cards", "Roses, two mugs, two hedgehogs: love cards for Valentine's Day, an anniversary or an ordinary Tuesday.",
   "valentines day card husband wife boyfriend girlfriend romantic i love you couple him her assorted", "Anniversary", "love-hedgehogs love-burgundy", "03"),
 "cards-wedding": ("card", "Wedding cards", "card-wedding", "Wedding Cards", "Eucalyptus, gold rings and swans: wedding, engagement and bridal shower cards.",
   "congratulations bride groom engagement bridal shower newlywed floral eucalyptus happily ever after assorted", "Wedding", "wedding-eucalyptus wedding-rings", "04"),
 "cards-baby": ("card", "New baby cards", "card-baby", "New Baby Cards", "Tiny booties, a bunny and a sky full of stars: cards for the baby shower and for the day they arrive.",
   "baby shower congratulations newborn welcome little one boy girl new parents gender neutral assorted", "Baby Shower", "baby-bunny baby-booties", "05h"),
 "cards-sympathy": ("card", "Sympathy cards", "card-sympathy", "Sympathy Cards", "White lilies, soft colors and few words, for a friend who is grieving. There is room inside for yours.",
   "condolence bereavement loss of loved one with deepest sympathy grief funeral lilies box assorted", "Sympathy", "sympathy-lilies", "04h"),
 "cards-get-well": ("card", "Get well and thinking of you cards", "card-get-well card-thinking", "Get Well and Thinking of You Cards", "A cup of tea, a cat asleep on the porch, a few kind words: for the flu, the long week and the friend on your mind.",
   "get well soon feel better recovery surgery encouragement just because sorry friendship care package assorted", "Get Well", "get-well-tea cozy-cat", "02h"),
 "cards-congrats": ("card", "Congratulations cards", "card-graduation card-congrats card-new-home", "Congratulations Cards", "For the graduate, the new home, the new job and the one who finally retires: cards for every new start.",
   "graduation class of 2027 retirement new job new home housewarming farewell good luck promotion realtor assorted", "Congratulations", "graduation-books new-home-keys retirement-hammock", "06"),
 "cards-saints": ("card", "Catholic saint cards", "card-saints", "Catholic Cards", "Saints, and cards for a baptism, a First Communion and a confirmation. For feast days and for the family Bible.",
   "saint religious first holy communion confirmation baptism christening our lady guadalupe michael francis christian prayer", "Religious", "saint-guadalupe", "10"),
 "cards-holy-days": ("card", "Eid, Hanukkah and Diwali cards", "card-holy-days", "Eid, Hanukkah and Diwali Cards", "Ramadan and Eid, Hanukkah and Rosh Hashanah, a bar or bat mitzvah, Diwali and Holi: holy days, each in its own colors.",
   "eid mubarak ramadan kareem rosh hashanah bar mitzvah bat holi vaisakhi vesak naw-ruz islamic jewish hindu holiday", "Eid", "", "06r"),
 "cards-all": ("card", "Greeting cards for every occasion", "card-mix", "Greeting Cards Assortment", "One set, every occasion: birthday, thank you, love, new baby, get well and more. You choose each card.",
   "assorted all occasion card box birthday thank you sympathy get well wedding baby variety pack stationery gift", "", "birthday-tulips thank-you-sage love-hedgehogs cozy-cat baby-bunny", "01h"),
 "bookmarks-readers": ("bookmark", "Bookmarks for book lovers", "bookmark-readers", "Laminated Bookmarks for Book Lovers", "Just one more chapter, breathe and read, good night stories: bookmarks for people who always have a book going.",
   "reading gift reader book club favors teacher student cat floral moon cute aesthetic women kids bulk", "", "one-more-chapter bloom", "08"),
 "bookmarks-parks": ("bookmark", "National park bookmarks", "bookmark-parks", "National Park Bookmarks, Laminated", "Yellowstone, Yosemite, the Grand Canyon and the cities of the West, in the style of old travel posters.",
   "yellowstone yosemite grand canyon zion travel poster souvenir road trip hiker camper gift reader adventure west", "", "yellowstone yosemite grand-canyon", "09"),
 "bookmarks-cities": ("bookmark", "City bookmarks", "bookmark-cities", "USA City Bookmarks, Laminated", "New York, Chicago, Savannah, New Orleans and more. Pick home, or the trip you still talk about.",
   "new york chicago boston savannah nashville new orleans miami travel poster souvenir gift reader", "", "new-york chicago savannah", "09h"),
 "bookmarks-faith": ("bookmark", "Saint and Bible verse bookmarks", "bookmark-faith", "Catholic Bookmarks, Saints and Bible Verses", "Saints and the verses people go back to: be still, faith hope and love, the Lord is my shepherd.",
   "christian religious scripture prayer saint michael francis guadalupe confirmation first communion favors church bulk laminated", "", "saint-guadalupe saint-michael be-still saint-francis", "10h"),
 "bookmarks-all": ("bookmark", "Bookmarks, every theme", "bookmark-mix", "Laminated Bookmarks Assortment", "Books, parks, cities, saints and little words from far away: one set, and you choose each bookmark.",
   "bulk book club favors classroom students party favors teacher gift library assorted variety pack reading", "", "one-more-chapter yellowstone bloom saint-francis new-york", "08r"),
 "stickers-cute": ("sticker", "Cute animal and food stickers", "sticker-cute", "Cute Vinyl Stickers", "A cat in a box, a dinosaur with a cookie, a smiling cup of cocoa: little stickers that make kids (and grown-ups) smile.",
   "kawaii cat dinosaur frog fox axolotl laptop water bottle notebook kids teens journal decal", "", "", "05r"),
 "stickers-travel": ("sticker", "Travel stickers", "sticker-places", "Travel Stickers, Cities and National Parks", "New York, Paris, London, Santorini and dozens more, in poster, ink and watercolor styles.",
   "suitcase luggage laptop water bottle vinyl decal new york paris london japan souvenir travel journal", "", "", "09r"),
 "stickers-kitchen": ("sticker", "Kitchen and food stickers", "sticker-kitchen", "Kitchen and Food Stickers", "Apple pie, lobster roll, just a pinch: stickers for recipe books, jars and the lid of the good cookie tin.",
   "foodie recipe book baking coffee vinyl decal retro diner cook jar laptop home sweet home", "", "", "11r"),
 "stickers-zodiac": ("sticker", "Zodiac and birth flower stickers", "sticker-sky", "Zodiac and Birth Flower Stickers", "The twelve star signs in gold and starlight, and the flowers of the birth months.",
   "astrology star sign constellation celestial moon floral birthday gift laptop water bottle vinyl decal", "", "", "04r"),
 "stickers-art": ("sticker", "Art and mythology stickers", "sticker-art", "Art and Mythology Vinyl Stickers", "The Great Wave, water lilies, the Phoenix and Pegasus: small art for a laptop or a sketchbook.",
   "great wave van gogh sunflowers monet greek myth phoenix pegasus museum aesthetic laptop water bottle decal", "", "", "08h"),
 "stickers-pets": ("sticker", "Pet and kind words stickers", "sticker-words", "Dog, Cat and Positive Quote Stickers", "Walk time, purr more, choose joy, grow at your own pace: for pet people and for hard Mondays.",
   "dog mom cat mom motivational inspirational funny vinyl laptop water bottle decal mental health", "", "", "07r"),
 "own-cards": ("card", "Cards with your words", "own-card", "Personalized Greeting Cards, Custom Name", "Their name on the front, your words inside: birthdays, weddings, babies, thank-yous and more.",
   "custom text name card personalised birthday wedding thank you baby announcement stationery your message", "", "", "07hr"),
 "own-photo-cards": ("card", "Cards with your photo", "own-photo-card", "Custom Photo Cards, Personalized", "Your photo on the front of a real folded card, with a frame of flowers, stars or gold and your words under it.",
   "picture card personalised family pet baby announcement save the date thank you anniversary birthday", "", "", "01r"),
 "own-bookmarks": ("bookmark", "Bookmarks with your name", "own-bookmark", "Personalized Bookmarks, Custom Name", "A name, a date or the line they always quote, on a bookmark made for them.",
   "personalised laminated name bookmark teacher gift book club wedding favors baby shower memorial graduation reader", "", "", "08hr"),
 "own-stickers": ("sticker", "Stickers with your words", "own-sticker", "Personalized Name Stickers, Custom Labels", "Made by Sofia. This book belongs to Emma. Labels with your words, for jars, gifts and school things.",
   "custom text vinyl label personalised jar school supplies homemade gift tags small business logo", "", "", "12hr"),
}
SIZES = {"card": [3, 5, 10, 20], "bookmark": [3, 6, 12, 24], "sticker": [6, 12, 20]}
STICK = {2: "sticker", 3: "sticker-big", 4: "sticker-xl"}


def build():
    L = []
    for fid, (kind, name, src, subj, lead, words, occ, hero, bg) in F.items():
        own = fid.startswith("own-")
        ids = list(dict.fromkeys(i for s in src.split() for i in E[s]["designs"]))
        ids = [i for i in ids if not TM.search(i.replace("-", " ") + " " + str(P.NAME.get(i, "")))]
        h = [f"{kind}/{x}" for x in hero.split() if f"{kind}/{x}" in ids]
        l = {"id": fid, "kind": "paper-own" if own else "paper-pack", "type": kind, "name": name, "subject": subj, "lead": lead, "keywords": words, "occasion": occ,
             "designs": ids, "hero": [x.split("/", 1)[1] for x in h], "photo": fid == "own-photo-cards", "bg": bg, "sizes": SIZES[kind]}
        if own and kind != "sticker":
            l["sizes"] = l["sizes"]
        if kind == "sticker":
            l["inches"] = [2, 3, 4]
            l["prices"] = {f"{n}-{s}": v for s in (2, 3, 4) for n, v in deals(STICK[s], SIZES[kind]).items()}
        else:
            l["prices"] = {str(n): v for n, v in deals(kind, SIZES[kind]).items()}
        for w in words.split():
            assert not TM.search(w), (fid, w)
        L.append(l)
    return L


GRID = {("card", 3): [3], ("card", 5): [3, 2], ("card", 10): [4, 3, 3], ("card", 20): [5, 5, 5, 5], ("bookmark", 3): [3], ("bookmark", 6): [6], ("bookmark", 12): [6, 6], ("bookmark", 24): [8, 8, 8],
        ("sticker", 6): [3, 3], ("sticker", 12): [4, 4, 4], ("sticker", 20): [5, 5, 5, 5]}


def main_photo(l, n):
    """n peças, contadas de verdade, num branco puro de 2000 x 2000; nada de texto fora das peças."""
    kind = l["type"]
    order = [f"{kind}/{h}" for h in l["hero"]] if l["hero"] else []
    order = list(dict.fromkeys(order + l["designs"]))
    rows = GRID[kind, n]
    r = P.R[kind]
    gx, gy = .06, .07 / r * 1.4                                   # vãos, em larguras da peça
    if (kind, n) == ("card", 10) or (kind, n) == ("card", 20) or (kind, n) == ("bookmark", 12) or (kind, n) == ("bookmark", 24):
        gx = .05
    w = min(1880 / (max(rows) * (1 + gx) - gx), 1880 / (len(rows) * (r + .08) - .08))
    h = w * r
    tot = len(rows) * h + (len(rows) - 1) * w * .08
    out, k = "", 0
    for a, c in enumerate(rows):
        y = (2000 - tot) / 2 + a * (h + w * .08)
        x0 = (2000 - (c * w + (c - 1) * w * gx)) / 2
        for b in range(c):
            i = order[0] if l["kind"] == "paper-own" else order[k % len(order)]
            out += f'<div class="m" style="left:{x0 + b * w * (1 + gx):.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px">{P.piece(l, i, n=0 if l["kind"] == "paper-own" else k)}</div>'
            k += 1
    return ('<style>body{width:2000px;height:2000px;background:#fff}.m{position:absolute;box-shadow:0 2px 7px rgba(0,0,0,.3)}.m img{display:block;width:100%;height:100%}</style><body>' + out)


def how(l):
    kind, own = l["type"], l["kind"] == "paper-own"
    word = {"card": "card", "bookmark": "bookmark", "sticker": "sticker"}[kind]
    ex = l["designs"][:3]
    w = {"card": 560, "bookmark": 300, "sticker": 560}[kind]
    pics = "".join(P.box(1500 - (3 * w + 2 * 90) / 2 + n * (w + 90), 390, w, w * P.R[kind], P.piece(l, d, n=n), [-2, 1, 2][n])
                   + f'<div class="dim" style="left:{1500 - (3 * w + 180) / 2 + n * (w + 90)}px;width:{w}px;top:{390 + w * P.R[kind] + 30}px">{n + 1}</div>' for n, d in enumerate(ex))
    st = ([f"Find the design you love in the next photos.", "Write its number and your words in the personalization box." + (" Add your photo too." if l["photo"] else ""), f"We print, cut and pack your {word}s by hand."] if own else
          [f"Pick how many {word}s you want.", "Find the designs you love in the next photos.", "Write their numbers in the personalization box. You can repeat a number."])
    y = 390 + w * P.R[kind] + 150
    return P.head("Pick your own" if not own else "Make it yours", "Every design has a number") + pics + f'<div class="col" style="left:420px;top:{y}px;width:2300px;font-size:84px"><ol>' + "".join(f"<li>{s}</li>" for s in st) + "</ol></div>"


def others(l):
    e = dict(l, langs=["en"], ship="pack")
    g = [x.replace("Find your number", l["name"]).replace("in the box", "in the personalization box") for x in P.guides(e)]
    r = [x for x in P.rest(e) if not re.search(r"shipping|\$|How to order|Pick your own pack|ships in", x)]
    P.FUNDO[l["id"]] = l["bg"]
    sc = P.scene(e)
    n = 8 - 1 - len(g) - 1
    return [how(l)] + g + r[:max(0, n)] + [sc]


def main(argv):
    L, only = build(), {a for a in argv if not a.startswith("--")}
    import subprocess
    import tempfile
    jobs, tmp = [], pathlib.Path(tempfile.mkdtemp())
    for l in L:
        ph = others(l)
        assert len(ph) <= 8, (l["id"], len(ph))
        l["photos"] = len(ph)
        if "--textos" in argv or (only and l["id"] not in only):
            continue
        (OUT / l["id"]).mkdir(parents=True, exist_ok=True)
        pages = [(f"main-{n}", main_photo(l, n), (2000, 2000)) for n in l["sizes"]] + [(str(k), b, (2560, 1920) if k == len(ph) else (3000, 2250)) for k, b in enumerate(ph, 1)]
        for nm, b, (w, h) in pages:
            f = tmp / f"{l['id']}-{nm}.html"
            f.write_text(f'<!doctype html><meta charset="utf-8"><style>{P.CSS}</style>{b}')
            jobs.append([f.as_uri(), str(OUT / l["id"] / f"{nm}.jpg"), w, h])
    (ROOT / "functions/amazon-paper.json").write_text(json.dumps({"imagesVersion": 1, "families": [{k: v for k, v in l.items() if k not in ("bg", "hero")} for l in L]}, ensure_ascii=False, indent=1) + "\n")
    if jobs:
        P.shoot(jobs, tmp)
    print(len(L), "famílias,", sum(len(l["prices"]) for l in L), "tamanhos,", len(jobs), "fotos")


if __name__ == "__main__":
    main(sys.argv[1:])
