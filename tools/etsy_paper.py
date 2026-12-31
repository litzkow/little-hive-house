"""Anúncios de papel no Etsy (31 dez 2026): cartões, marca-páginas, adesivos e os personalizados.
Escreve functions/etsy-paper.json (textos, preços, menus e qual desenho é cada número) e etsy/img/<id>/<n>.jpg.
- Um desenho por vez (kind "paper"): menu Design × Language, como a Faith dos ímãs; o cliente escolhe cada um.
- Pacotes (kind "paper-pack"): o cliente escreve os números dos desenhos; nunca conjunto pronto (Thiago, 30 dez 2026).
- Personalizados (kind "paper-own"): número da arte + as palavras (+ foto); a peça é feita no make.html pelo Hive Admin.
O Etsy pede rastreio nos pedidos de $10 ou mais: uma peça vai por carta (1.50 cada), os pacotes vão com rastreio (4.49).
Cada anúncio tem o seu cenário (tools/etsy_scenes), nunca repetido entre os de papel.
Rode: python3 tools/etsy_paper.py [--textos] [id ...], depois python3 tools/r2_push.py."""
import html as H
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
ART, OUT = ROOT / "assets/art", ROOT / "etsy/img"
CAT = json.loads((ROOT / "functions/catalog.json").read_text())
ITEMS, DESIGNS = CAT["paper"]["items"], CAT["designs"]
LANGS = [("en", "English"), ("pt", "Portuguese"), ("es", "Spanish"), ("fr", "French"), ("fil", "Tagalog"), ("vi", "Vietnamese"), ("zh", "Chinese"), ("ko", "Korean"), ("ru", "Russian"), ("ar", "Arabic")]
NO = re.compile(r"endless-summer|happy-camper|good-vibes|taco-tuesday|kraken|winnie|cinderella|snow-white|sleeping-beauty|little-mermaid|rapunzel|peter-pan|alice|wonderland|looking-glass|sherlock|wizard-of-oz|dracula|frankenstein|gatsby|xoxo|cthulhu|jersey-devil")   # nomes que também são marcas


def page(kind):
    """[(tema, base, nome)] na ordem da página do site."""
    h = (ROOT / {"card": "cards.html", "bookmark": "bookmarks.html", "sticker": "stickers.html"}[kind]).read_text()
    out = []
    for th, base, rest in re.findall(r'<li class="product paper[^"]*" data-theme="([^"]+)" data-base="([^"]+)"(.*?)</li>', h, re.S):
        out.append((th, base, H.unescape(re.sub("<[^>]+>", "", re.search(r"<h3[^>]*>(.*?)</h3>", rest, re.S).group(1)))))
    return out


P = {k: page(k) for k in ("card", "bookmark", "sticker")}
NAME = {b: n for k in P for _, b, n in P[k]}
pick = lambda kind, themes: [b for t in themes.split() for th, b, _ in P[kind] if th == t]
slug = lambda b: b.split("/", 1)[1]


def like(kind, words, no=""):
    """Os que começam por uma destas palavras, na ordem delas."""
    out = []
    for w in words.split():
        for _, b, _ in P[kind]:
            s = slug(b)
            if (s == w or s.startswith(w + "-")) and b not in out and s not in no.split():
                out.append(b)
    return out


FAMILY = "birthday-grandma birthday-grandpa birthday-daughter birthday-son birthday-sibling birthday-mom birthday-dad birthday-train birthday-fox birthday-kitten"
F_BDAY = "small-slice shocked-hen rex-candle old-avocado proud-llama fancy-cheese fire-candle turtle-rush late-sloth late-moon not-me-dog cake-crash secret-potion donut frog-bike avocado sleepy-dino cat-box hug-everything long-dog serious-pug excited-bulldog"
f_bday = [f"card/funny-{x}" for x in F_BDAY.split()]
SAINTS = [b for b in pick("card", "faith") if slug(b).startswith("saint-")] + ["card/communion-chalice", "card/communion-lilies", "card/confirmation-dove", "card/baptism-shell", "card/baptism-lilies", "card/risen-lilies", "card/feast-candle", "card/prayer-dove"]
WEST = "san-francisco yellowstone las-vegas grand-canyon seattle yosemite napa-valley rocky-mountains big-sur santa-fe sedona arches monument-valley lake-tahoe glacier-national-park grand-teton denali los-angeles san-diego portland badlands crater-lake el-paso tucson denver aspen salt-lake-city bryce-canyon mount-rushmore honolulu monterey malibu austin san-antonio houston great-smoky-mountains blue-ridge-parkway acadia everglades".split()
places = pick("bookmark", "places")
west = [b for b in places if slug(b) in WEST]

# id: (nome, seção, cenário, desenhos, título, para quem é, etiquetas próprias, os que vão na 1ª foto)
CARD_TAGS = ["greeting card", "handmade card", "blank inside card", "card with envelope", "5x7 card", "folded card"]
C = {
 "card-birthday": ("Birthday cards", "gift", like("card", "birthday wish friend", FAMILY),
   "Birthday Card, Floral Happy Birthday Card, 5x7 Folded with Envelope, Card for Her, Card for Friend, English Spanish Portuguese",
   "Cakes, tulips, balloons and quiet starry skies: birthday cards for the people you would call at midnight.",
   ["birthday card", "happy birthday card", "floral birthday card", "card for her", "card for friend", "spanish birthday", "birthday gift"], "birthday-tulips birthday-blush birthday-chocolate-cake"),
 "card-birthday-kids": ("Kids birthday cards", "americana", like("card", "kid birthday-fox birthday-kitten birthday-train birthday-son son birthday-daughter daughter grandchild"),
   "Kids Birthday Card, Birthday Card for Son, Daughter, Grandson, Granddaughter, Cute Animals Watercolor, 5x7 with Envelope",
   "A fox with balloons, a wooden train, a bunny with a bouquet. Birthday cards for sons, daughters, grandchildren and every kid at the party.",
   ["kids birthday card", "son birthday card", "daughter birthday", "grandson birthday", "granddaughter card", "cute birthday card", "animal birthday"], "kid-fox-gift daughter-bunny-bouquet son-wooden-plane"),
 "card-birthday-family": ("Birthday cards for family", "puerto-rico", like("card", "birthday-mom mom-birthday birthday-dad dad-birthday birthday-grandma grandma birthday-grandpa grandpa birthday-sibling sibling"),
   "Birthday Card for Mom, Dad, Grandma, Grandpa, Brother or Sister, Family Birthday Card, 5x7 Folded with Envelope",
   "One for each of them: Mom, Dad, Grandma, Grandpa, and the brother or sister who was your first best friend.",
   ["mom birthday card", "dad birthday card", "grandma birthday", "grandpa birthday", "sister birthday card", "brother birthday", "family birthday card"], "grandma-reading-cake birthday-mom grandpa-fishing"),
 "card-birthday-funny": ("Funny birthday cards", "retro", f_bday,
   "Funny Birthday Card, Cute Animal Humor Card, Old Avocado, T-Rex, Sloth, Llama, Getting Older Card, 5x7 with Envelope",
   "A T-Rex who cannot reach the candle, a sloth who came as fast as he could, an avocado who is not getting old. For people who laugh at the cake.",
   ["funny birthday card", "humor birthday card", "getting older card", "animal birthday", "belated birthday", "cute birthday card", "card for friend"], "funny-rex-candle funny-late-sloth funny-old-avocado"),
 "card-funny": ("Funny cards", "sketch", [b for b in pick("card", "funny") if b not in f_bday],
   "Funny Greeting Card, Cute Animal Humor, Just Because Card, Friendship Card, Free Hugs Cactus, Goose, Capybara, 5x7 with Envelope",
   "An angry goose who is not mad, a cactus asking for a hug, a capybara doing nothing today. Send one for no reason at all.",
   ["funny card", "funny greeting card", "just because card", "friendship card", "capybara card", "cute animal card", "humor card"], "funny-cactus-hug funny-angry-goose funny-spa-capybara"),
 "card-thank-you": ("Thank you cards", "greece", pick("card", "thanks"),
   "Thank You Card, Botanical Watercolor Thank You Card, Teacher Appreciation Card, 5x7 Folded with Envelope, 10 Languages",
   "Sage leaves, wildflowers, a letter on the table. For the neighbor, the host, the nurse and the teacher who helped you bloom.",
   ["thank you card", "teacher card", "teacher appreciation", "botanical card", "appreciation card", "wildflower card", "gratitude card"], "thank-you-sage thank-you-wildflowers teacher-pear"),
 "card-love": ("Love and Valentine cards", "faith-bahai", pick("card", "love"),
   "Valentines Day Card, Anniversary Card, I Love You Card for Husband, Wife, Boyfriend, Girlfriend, 5x7 with Envelope",
   "Roses, two mugs, two hedgehogs, two swallows coming home. For Valentine's Day, an anniversary or an ordinary Tuesday.",
   ["valentines day card", "anniversary card", "love card", "card for husband", "card for wife", "i love you card", "romantic card"], "love-hedgehogs valentine-roses love-climbing-roses"),
 "card-wedding": ("Wedding and engagement cards", "holidays", pick("card", "wedding"),
   "Wedding Card, Engagement Card, Congratulations to the Couple, Eucalyptus Wreath, Happily Ever After, 5x7 Folded with Envelope",
   "Eucalyptus, swans, rings and a toast. For the wedding, the engagement party and the two people in the middle of it.",
   ["wedding card", "engagement card", "congratulations card", "wedding wishes card", "newlywed card", "eucalyptus card", "church wedding"], "wedding-rose-wreath wedding-eucalyptus wedding-swans"),
 "card-baby": ("New baby cards", "linen", pick("card", "baby"),
   "New Baby Card, Baby Shower Card, Welcome Little One, Watercolor Bunny and Stars, Gender Neutral, 5x7 Folded with Envelope",
   "Tiny socks, a bunny, a moon with balloons. Soft colors that suit any baby, for the shower or the first visit.",
   ["new baby card", "baby shower card", "welcome baby card", "gender neutral baby", "baby congratulations", "new parents card", "bunny baby card"], "baby-bunny baby-moon-balloons baby-booties"),
 "card-mom": ("Cards for Mom", "flowers", pick("card", "mom"),
   "Mothers Day Card, I Love You Mom Card, Peonies and Camellias, Card for Mom, 5x7 Folded with Envelope, 10 Languages",
   "Peonies, camellias, a rose tea and a little nest. For Mother's Day, or for the day you just want to say it.",
   ["mothers day card", "card for mom", "i love you mom", "mom card", "floral mom card", "feliz dia mama", "best mom card"], "mom-peonies mom-coral mom-little-nest"),
 "card-dad": ("Cards for Dad", "family", pick("card", "dad"),
   "Fathers Day Card, Thank You Dad Card, Best Dad in the World, Card for Dad, 5x7 Folded with Envelope, 10 Languages",
   "Morning coffee, a quiet night sky, a warm landscape. For Father's Day and for the dad who says he does not need a card.",
   ["fathers day card", "card for dad", "thank you dad", "best dad card", "dad card", "feliz dia papa", "dad appreciation"], "dad-morning-coffee dad-kraft dad-midnight"),
 "card-graduation": ("Graduation cards", "library", pick("card", "graduation"),
   "Graduation Card, Congratulations Graduate, So Proud of You, College or High School Grad Card, 5x7 Folded with Envelope",
   "Books, open skies and the words they will remember: so proud of you, and the world is waiting.",
   ["graduation card", "congrats grad card", "college graduation", "high school grad", "proud of you card", "class of 2027", "graduate card"], "graduation-books graduation-meadow graduation-midnight"),
 "card-new-home": ("New home cards", "kitchen", pick("card", "home"),
   "New Home Card, Housewarming Card, Home Sweet New Home, Realtor Closing Card, 5x7 Folded with Envelope, 10 Languages",
   "Keys on a table, an olive branch, a warm window. For housewarmings, new neighbors and closing day.",
   ["new home card", "housewarming card", "realtor card", "closing gift card", "home sweet home", "new neighbor card", "first home card"], "new-home-keys new-home-olive new-home-meadow"),
 "card-congrats": ("Retirement, new job and farewell cards", "brasil", pick("card", "congrats"),
   "Retirement Card, New Job Card, Farewell Card, Good Luck Card, Congratulations You Did It, 5x7 Folded with Envelope",
   "A hammock for the retiree, a suitcase for the one who is leaving, a clover for luck. For every goodbye and every new start.",
   ["retirement card", "new job card", "farewell card", "good luck card", "congratulations card", "goodbye card", "you did it card"], "retirement-hammock farewell-suitcase good-luck-clover"),
 "card-thinking": ("Thinking of you cards", "fairy", pick("card", "thinking"),
   "Thinking of You Card, Just Because Card, Sorry Card, Cat on the Porch, Violets and Irises, 5x7 Folded with Envelope",
   "A cat asleep on the porch, violets, irises and a few kind words. For when someone crosses your mind.",
   ["thinking of you card", "just because card", "sorry card", "apology card", "friendship card", "cat card", "sending a hug"], "cozy-cat thinking-of-you just-because-irises"),
 "card-get-well": ("Get well cards", "ireland", pick("card", "getwell"),
   "Get Well Soon Card, Feel Better Card, Tea and Flowers Card, Recovery Card for Friend, 5x7 Folded with Envelope",
   "A cup of tea and good company on paper. For the flu, the surgery and the long week.",
   ["get well card", "get well soon card", "feel better card", "recovery card", "surgery card", "tea card", "care package card"], "get-well-tea get-well-meadow get-well-lilac"),
 "card-sympathy": ("Sympathy cards", "faith-taoist", pick("card", "sympathy"),
   "Sympathy Card, Condolence Card, With Love and Sympathy, White Lilies, Loss of Loved One, 5x7 Folded with Envelope",
   "White lilies, soft colors and few words, for a friend who is grieving. There is room inside for yours.",
   ["sympathy card", "condolence card", "bereavement card", "loss of loved one", "lilies card", "grief card", "here for you card"], "sympathy-lilies sympathy-lilac sympathy-meadow"),
 "card-easter": ("Easter cards", "garden", like("card", "easter risen"),
   "Easter Card, Happy Easter Card, Hello Spring Card, He Is Risen Christian Easter Card, 5x7 Folded with Envelope, 10 Languages",
   "A nest, spring colors and white lilies. Choose Happy Easter, Hello Spring or He Is Risen.",
   ["easter card", "happy easter card", "spring card", "he is risen card", "christian easter", "religious easter", "easter greeting"], "easter-nest risen-lilies easter-meadow"),
 "card-saints": ("Catholic saints and sacrament cards", "faith-spiritist", [b for b in SAINTS if b != "card/risen-lilies"],
   "Catholic Card, Saint Card, First Communion Card, Baptism Card, Confirmation Card, Our Lady of Guadalupe, 5x7 with Envelope",
   "Saints, and cards for a baptism, a First Communion and a confirmation. For feast days, for prayer and for the family Bible.",
   ["first communion card", "baptism card", "confirmation card", "catholic card", "patron saint card", "guadalupe card", "religious card"], "saint-guadalupe communion-chalice saint-michael"),
 "card-holy-days": ("Holiday cards of many faiths", "wise", like("card", "ramadan eid hanukkah rosh bar bat diwali holi vaisakhi vesak naw iemanja"),
   "Eid Card, Ramadan Kareem Card, Hanukkah Card, Diwali Card, Bar Mitzvah Card, Vaisakhi, Religious Holiday Card, 5x7 with Envelope",
   "Ramadan and Eid, Hanukkah and Rosh Hashanah, a bar or bat mitzvah, Diwali and Holi, Vaisakhi, Vesak and Naw-Ruz: holy days, each in its own colors.",
   ["eid card", "ramadan card", "hanukkah card", "diwali card", "bar mitzvah card", "bat mitzvah card", "vaisakhi card"], "eid-crescent hanukkah-menorah diwali-diyas"),
}
BOOK_TAGS = ["laminated bookmark", "book lover gift", "reader gift", "double sided", "bookworm gift", "book club gift"]
B = {
 "bookmark-readers": ("Bookmarks for readers", "night", pick("bookmark", "reading nature gifts"),
   "Laminated Bookmark for Book Lovers, Just One More Chapter, Cat Bookmark, Floral Bookmark, Double Sided 2x7, Reader Gift",
   "Just one more chapter, stay up late, bloom at your own pace. For the friend who always has a book in the bag.",
   ["one more chapter", "cat bookmark", "floral bookmark", "cute bookmark", "teacher gift", "bookmark for women", "bookish gift"], "one-more-chapter bloom breathe good-night-stories"),
 "bookmark-parks": ("National parks and the West", "places", west[:40],
   "National Park Bookmark, Yellowstone, Yosemite, Grand Canyon, Travel Poster Style, Laminated Double Sided 2x7, Hiker Gift",
   "Yellowstone, Yosemite, the Grand Canyon and the cities of the West, in the style of old travel posters.",
   ["national park gift", "yellowstone gift", "yosemite gift", "grand canyon gift", "travel bookmark", "hiker gift", "california bookmark"], "yellowstone yosemite grand-canyon san-francisco"),
 "bookmark-cities": ("Cities and coasts", "europe", [b for b in places if b not in west[:40]][:40],
   "City Bookmark, New York, Chicago, Boston, Savannah, New Orleans, Florida Keys, Travel Poster Style, Laminated 2x7, Traveler Gift",
   "New York, Chicago, Savannah, New Orleans, the Florida Keys and more, in the style of old travel posters. Pick home, or the trip you still talk about.",
   ["new york bookmark", "chicago gift", "boston gift", "savannah gift", "new orleans gift", "travel bookmark", "city souvenir"], "new-york chicago savannah new-orleans"),
 "bookmark-faith": ("Saints and Bible verses", "faith-christian", [b for b in pick("bookmark", "faith") if b != "bookmark/waheguru"],
   "Catholic Saint Bookmark, Bible Verse Bookmark, Saint Michael, Our Lady of Guadalupe, Be Still, Laminated 2x7, Bible Marker",
   "Eighteen saints and the verses people go back to: be still, faith hope and love, the Lord is my shepherd.",
   ["saint bookmark", "bible bookmark", "bible verse gift", "catholic gift", "confirmation gift", "first communion gift", "prayer bookmark"], "saint-guadalupe saint-michael be-still saint-francis"),
 "bookmark-words": ("Words of the world", "latin", pick("bookmark", "words"),
   "Bookmark with a Foreign Word, Saudade, Wanderlust, Amore, Gracias, Slainte, Laminated Double Sided 2x7, Language Lover Gift",
   "Saudade, cafuné, dolce vita, mahal kita. Words that do not quite fit in English, on a bookmark that looks like an old airmail letter.",
   ["saudade", "wanderlust gift", "language lover gift", "brazilian gift", "italian gift", "filipino gift", "irish gift"], "saudade amore wanderlust mahal-kita"),
}
STICK_TAGS = ["vinyl sticker", "sticker pack", "laptop sticker", "pick your stickers", "custom sticker pack", "square sticker"]
ok = lambda L: [b for b in L if not NO.search(b)]
S = {
 "sticker-cute": ("Cute stickers", "summer", pick("sticker", "cute"),
   "Cute Sticker Pack, Pick Your Own Vinyl Stickers, Cat, Dog, Dino, Frog, Space, Coffee, Kawaii Laptop Stickers, 6, 12 or 20",
   "A cat in a box, a T-Rex with coffee, a happy octopus and more than a hundred others.",
   ["cute stickers", "kawaii stickers", "cat stickers", "dinosaur stickers", "frog stickers", "kids stickers", "journal stickers"], "cute-cat-01 cute-dino-01 cute-frog-01 cute-sea-01 cute-cafe-01 cute-forest-01"),
 "sticker-places": ("Places stickers", "world", ok(pick("sticker", "places")),
   "Travel Sticker Pack, Pick Your Own City Stickers, New York, Paris, London, Santorini, Vinyl Suitcase and Laptop Stickers",
   "New York, Paris, London, Santorini and dozens more, in poster, ink and watercolor styles.",
   ["travel stickers", "city stickers", "suitcase stickers", "new york sticker", "paris sticker", "luggage stickers", "travel journal"], "places/new-york-poster world/paris-poster world/santorini-poster watercolor-cities/london places/grand-canyon-poster world/japan-poster"),
 "sticker-kitchen": ("Food and home stickers", "italia", ok(pick("sticker", "home")),
   "Food Sticker Pack, Pick Your Own Kitchen Stickers, Apple Pie, Lobster Roll, Coffee, Retro Diner Food Vinyl Stickers",
   "Apple pie, mac and cheese, lobster rolls and the little signs of a happy kitchen.",
   ["food stickers", "kitchen stickers", "apple pie sticker", "coffee stickers", "foodie gift", "recipe book sticker", "retro food"], "american-flavors/apple-pie-painted american-flavors/lobster-roll-painted kitchen-words/just-a-pinch-painted american-flavors/fried-chicken-painted home-notes/home-sweet-home-painted american-flavors/mac-and-cheese-painted"),
 "sticker-sky": ("Zodiac and birth flower stickers", "horror", ok(pick("sticker", "sky")),
   "Zodiac Sticker, Birth Flower Sticker Pack, Pick Your Own Vinyl Stickers, Star Sign, Birth Month Flower, Astrology Gift",
   "The twelve star signs in gold and starlight, and the flowers of the first months of the year.",
   ["zodiac stickers", "birth flower sticker", "astrology gift", "star sign sticker", "celestial stickers", "flower stickers", "birthday gift"], "night-sky/taurus birth-flowers/june-rose-painted night-sky/to-the-moon-and-back birth-flowers/january-carnation-painted night-sky/leo birth-flowers/march-daffodil-painted"),
 "sticker-art": ("Art, myth and story stickers", "myth", ok(pick("sticker", "art")),
   "Art Sticker Pack, Pick Your Own Vinyl Stickers, Great Wave, Starry Night, Water Lilies, Greek Mythology, Book Stickers",
   "The Great Wave, Water Lilies, Medusa, the Phoenix and old stories from the shelf.",
   ["art stickers", "great wave sticker", "van gogh sticker", "mythology stickers", "book stickers", "literary gift", "museum gift"], "great-masters/the-great-wave-painted great-masters/water-lilies-painted mythology/the-phoenix-painted great-masters/sunflowers-painted mythology/pegasus-painted storybook-classics/the-secret-garden-painted"),
 "sticker-words": ("Pets and kind words stickers", "bee", ok(pick("sticker", "pets words")),
   "Dog Mom Sticker, Cat Mom Sticker Pack, Pick Your Own Vinyl Stickers, Funny Bumper Sayings, Positive Quotes for Laptop",
   "Dog moms, cat moms, bad drivers and good advice. Choose joy, keep it weird, take the scenic route.",
   ["dog mom sticker", "cat mom sticker", "funny stickers", "positive stickers", "motivational sticker", "quote stickers", "pet stickers"], "furry-friends/walk-time-painted wise-words/choose-joy-painted furry-friends/personal-space-painted bumper-stickers/keep-it-weird-painted wise-words/grow-at-your-own-pace-painted furry-friends/purr-more-painted"),
}
LETTER, PACK = 1.5, 4.49
MADE = """MADE BY HAND, TO ORDER
We print, cut, fold and pack every piece ourselves, in our small studio in the USA. {ship}

{more}

GOOD TO KNOW
The art was created with the help of AI tools, from our own ideas. We then print, cut and pack every piece by hand. Some of the listing photos are digital mockups of the real product.
Colors can look slightly different on paper than on your screen.

Questions? Send us a message. A real person reads every one and replies within one business day."""
ONE = "Your order ships in 1 to 2 business days. Orders under $10 go by USPS letter mail, without tracking; bigger ones go with tracking. US orders of $35 or more ship free."
BIG = "Your pack ships in 1 to 2 business days by USPS, with tracking. US orders of $35 or more ship free."
WHAT = {
 "card": "WHAT YOU GET\nOne 5 x 7 inch folded card, exactly the design you pick, with a white envelope. Inside there is a small picture, a short phrase and plenty of room for your own words.\n\nHOW TO ORDER\nPick the design number (they match the photos) and the language. Want several? Add each one to your cart.",
 "bookmark": "WHAT YOU GET\nOne 2 x 7 inch bookmark, printed on both sides, laminated and cut by hand. The back has room to note the books you loved.\n\nHOW TO ORDER\nPick the design number (they match the photos){lang}. Want several? Add each one to your cart.",
 "sticker": "WHAT YOU GET\nA pack of 6, 12 or 20 square vinyl stickers with straight edges and a clear protective film, printed and cut by hand. All the stickers in a pack are the same size: 2 x 2, 3 x 3 or 4 x 4 inches.\n\nHOW TO ORDER\n1. Pick how many and the size.\n2. In the box, write the numbers of the designs you want (they match the photos). You can repeat a number.\nExample for a pack of 6: 1, 4, 4, 17, 23, 30",
}
NUMS = lambda one: [{"question_text": "Design numbers", "instructions": f"Write the number of each {one} you want, like 1, 4, 4, 17. You can repeat. One number for each {one} in your pack.", "question_type": "text_input", "required": True, "max_allowed_characters": 300}]


def opt(i, name):
    """'07 Happy Birthday', até 20 letras, cortado numa palavra."""
    s = f"{i:02d} {name.replace('’', chr(39))}"
    if len(s) <= 20:
        return s
    cut = s[:21].rsplit(" ", 1)[0].rstrip(" ,.!?-:;")
    small = {"the", "a", "of", "and", "to", "for", "in", "is", "my", "on", "at", "it's", "you're", "with", "your", "i", "just", "that's", "like", "was"}
    while " " in cut[3:] and cut.rsplit(" ", 1)[1].lower() in small:
        cut = cut.rsplit(" ", 1)[0]
    return cut


def tags(own, base):
    t = list(dict.fromkeys(own + base))[:13]
    bad = [x for x in t if len(x) > 20]
    assert len(t) == 13 and not bad, (bad, len(t))
    return t


def langs_of(ids):
    return [(k, n) for k, n in LANGS if all((i if k == "en" else f"{i}-{k}") in ITEMS for i in ids)]


own = json.loads(re.search(r'id="mk-data"[^>]*>(.*?)</script>', (ROOT / "make.html").read_text(), re.S).group(1))


def bases(kind, n, photo=False, groups=None):
    """n artes para personalizar: um pouco de cada grupo, na ordem do site."""
    by = {}
    for b in own[kind]:
        if bool(b.get("f")) == photo:
            by.setdefault(b["g"], []).append(b["s"])
    out, rows = [], list(by.values())
    while len(out) < n and any(rows):
        for r in rows:
            if r and len(out) < n:
                out.append(r.pop(0))
    return out


def build():
    L = []
    for kind, sec, group, base, price in (("card", "Greeting Cards", C, CARD_TAGS, 5.5), ("bookmark", "Bookmarks", B, BOOK_TAGS, 5)):
        for lid, (name, scene, ids, title, lead, tg, hero) in group.items():
            ids = [b for b in ids if b in NAME]
            ln = langs_of(ids)
            assert 1 <= len(ids) <= 40 and len(set(ids)) == len(ids) and (len(ln) == 10 or lid == "bookmark-words"), (lid, len(ids), len(ln))
            v = [{"name": "Design", "options": [opt(i, NAME[b]) for i, b in enumerate(ids, 1)]}]
            if len(ln) > 1:
                v.append({"name": "Language", "options": [n for _, n in ln]})
            langs = "\n\n10 LANGUAGES\nEvery design comes in English, Portuguese, Spanish, French, Tagalog, Vietnamese, Chinese, Korean, Russian and Arabic, written the way people really say it." if len(ln) > 1 else ""
            more = "MORE IN OUR SHOP\n" + ("We have cards for every occasion, and you can have one made with your own words or photo." if kind == "card" else "Pick any 3, 6, 12 or 24 for a better price in our mix and match bookmark listing.")
            L.append({"id": lid, "kind": "paper", "type": kind, "name": name, "section": sec, "title": title, "tags": tags(tg, base), "price": price, "ship": "letter", "variations": v, "designs": ids,
                      "langs": [k for k, _ in ln], "scene": scene, "hero": hero.split(), "alt": f"{name} by Little Hive House",
                      "description": lead + "\n\n" + WHAT[kind].replace("{lang}", " and the language" if len(ln) > 1 else "") + langs + "\n\n" + MADE.format(ship=ONE, more=more)})
    for lid, (name, scene, ids, title, lead, tg, hero) in S.items():
        L.append({"id": lid, "kind": "paper-pack", "type": "sticker", "name": name, "section": "Stickers", "title": title, "tags": tags(tg, STICK_TAGS), "ship": "pack",
                  "variations": [{"name": "Pack", "options": ["6 stickers", "12 stickers", "20 stickers"]}, {"name": "Size", "options": ["2 x 2 inches", "3 x 3 inches", "4 x 4 inches"]}],
                  "grid": [[9.99, 14.99, 22.99], [16.49, 22.99, 39.99], [21.99, 32.99, 54.99]], "counts": [6, 12, 20], "sizes": [2, 3, 4], "questions": NUMS("sticker"),
                  "designs": ids, "scene": scene, "hero": hero.split(), "alt": f"{name} by Little Hive House",
                  "description": lead + f" {len(ids)} designs, and you choose every one in your pack.\n\n" + WHAT["sticker"] + "\n\n" + MADE.format(ship=BIG, more="MORE IN OUR SHOP\nWe have other sticker themes, and stickers with your own name or photo.")})
    # escolha o seu pacote: cartões e marca-páginas de todos os assuntos
    mix = lambda groups, n, each: [x for x in dict.fromkeys(b for i in range(each) for g in groups.values() for b in list(dict.fromkeys([y for h in g[6].split() for y in g[2] if slug(y) == h] + [y for y in g[2] if y in NAME]))[i:i + 1])][:n]
    for lid, kind, sec, g, n, each, counts, prices, scene, title, tg, base, hero in (
        ("card-mix", "card", "Greeting Cards", C, 80, 6, [3, 5, 10, 20], [13.99, 21.99, 39.99, 69.99], "ink", "Greeting Card Set, Pick Your Own Assorted Cards, Birthday, Thank You, Love, All Occasion Card Pack with Envelopes, 5x7",
         ["card set", "assorted card set", "all occasion cards", "greeting card pack", "birthday card set", "thank you card set", "stationery gift"], CARD_TAGS, "birthday-tulips thank-you-sage love-hedgehogs cozy-cat baby-bunny"),
        ("bookmark-mix", "bookmark", "Bookmarks", B, 96, 26, [3, 6, 12, 24], [12.99, 22.99, 39.99, 71.99], "artist", "Bookmark Set, Pick Your Own 3, 6, 12 or 24 Laminated Bookmarks, Book Club Favors, Classroom Gift, Party Favors, 2x7",
         ["bookmark set", "bulk bookmarks", "book club favors", "classroom gifts", "student gifts", "party favors", "bookmark pack"], BOOK_TAGS, "one-more-chapter yellowstone bloom saint-francis new-york")):
        ids = mix(g, n, each)
        one = kind
        d = (f"Your own set, {ids and len(ids)} designs to choose from and a better price for each {one}.\n\nWHAT YOU GET\n" + ("5 x 7 inch folded cards, each with its white envelope. Inside there is a small picture, a short phrase and room for your own words." if kind == "card" else
             "2 x 7 inch bookmarks, printed on both sides, laminated and cut by hand.") + f"\n\nHOW TO ORDER\n1. Pick how many.\n2. In the box, write the numbers of the {one}s you want (they match the photos). You can repeat a number.\nExample for 3: 2, 15, 41\nThe {one}s come in English. Need another language? Write it next to the number, like \"15 Spanish\".")
        L.append({"id": lid, "kind": "paper-pack", "type": kind, "name": f"Pick your own {one} set", "section": sec, "title": title, "tags": tags(tg, base), "ship": "pack",
                  "variations": [{"name": "How many", "options": [f"{c} {one}s" for c in counts], "prices": prices}], "counts": counts, "questions": NUMS(one), "designs": ids, "scene": scene, "hero": hero.split(),
                  "alt": f"Pick your own {one} set by Little Hive House", "description": d + "\n\n" + MADE.format(ship=BIG, more=f"MORE IN OUR SHOP\nNeed only one {one}? We sell them one by one too.")})
    # personalizados
    Q = lambda what, photo, inside: [{"question_text": "Design number", "instructions": "The number of the design in the photos.", "question_type": "text_input", "required": True, "max_allowed_characters": 20},
        {"question_text": "Your words", "instructions": f"The name or phrase for the {what}, exactly as you want it.", "question_type": "text_input", "required": not photo, "max_allowed_characters": 120}] + (
        [{"question_text": "Message inside", "instructions": "Optional. Leave it empty to write it by hand.", "question_type": "text_input", "required": False, "max_allowed_characters": 400}] if inside else []) + (
        [{"question_text": "Your photo", "instructions": "The original photo from your phone is best.", "question_type": "unlabeled_upload", "required": True, "max_allowed_files": 1}] if photo else [])
    how = "HOW IT WORKS\n1. Pick how many. They are all the same design.\n2. Write the design number (they match the photos) and your words{photo}.\n3. We send you a picture of it within one business day. Want a change? Just tell us.\n4. We print and cut it by hand, and it ships 1 to 2 business days after you say yes."
    for lid, kind, sec, name, n, photo, counts, prices, scene, title, lead, what, tg, base in (
        ("own-card", "card", "Greeting Cards", "Card with your words", 42, False, [1, 5, 10, 20, 50], [6.5, 22.99, 41.99, 73.99, 159.99], "korea", "Personalized Card, Custom Name Card with Your Words, Birthday, Wedding, Baby, Thank You Card, 5x7 Folded with Envelope",
         "Their name on the front, your words inside. Art for birthdays, weddings, babies, thank-yous and more.", "5 x 7 inch folded cards with a white envelope for each one.", ["personalized card", "custom card", "name birthday card", "custom wedding card", "custom thank you", "custom baby card", "your words card"], CARD_TAGS),
        ("own-photo-card", "card", "Greeting Cards", "Card with your photo", 20, True, [1, 5, 10, 20, 50], [6.5, 22.99, 41.99, 73.99, 159.99], "france", "Custom Photo Card, Personalized Greeting Card with Your Picture, Birthday, Anniversary, Pet, Baby, 5x7 Folded with Envelope",
         "Your photo on the front of a real folded card, with a frame of flowers, stars or gold, and your words under it.", "5 x 7 inch folded cards with a white envelope for each one.", ["photo card", "custom photo card", "picture card", "pet photo card", "anniversary photo", "personalized card", "family photo card"], CARD_TAGS),
        ("own-bookmark", "bookmark", "Bookmarks", "Bookmark with your name", 40, False, [1, 3, 6, 12, 24], [5.99, 12.99, 22.99, 39.99, 71.99], "japan", "Personalized Bookmark with Name, Custom Laminated Bookmark, Cat and Books, Floral, Double Sided 2x7, Teacher or Reader Gift",
         "A name, a date or the line they always quote, on art made for people who read.", "2 x 7 inch bookmarks, printed on both sides, laminated and cut by hand.", ["custom name bookmark", "name bookmark", "custom bookmark", "teacher gift", "wedding favor", "cat bookmark", "memorial bookmark"], BOOK_TAGS),
        ("own-sticker", "sticker", "Stickers", "Stickers with your name", 60, False, [6, 12, 20], None, "philippines", "Personalized Name Stickers, Custom Label Stickers for Jars, School, Gifts, Small Business, Floral Square Vinyl Labels",
         "Made by Sofia. From the kitchen of the Garcias. This book belongs to Emma. Labels with your words, for jars, gifts, school things and little shops.", "Square vinyl stickers with straight edges and a clear protective film, all the same design, printed and cut by hand.", ["name stickers", "custom stickers", "custom labels", "jar labels", "school labels", "small business label", "gift labels"], STICK_TAGS)):
        ids = bases(kind, n, photo)
        L.append({"id": lid, "kind": "paper-own", "type": kind, "name": name, "section": sec, "title": title, "tags": tags(tg, base), "ship": "pack" if kind == "sticker" else "letter", "photo": photo,
                  "variations": [{"name": "How many", "options": [f"{c} {kind}{'' if c == 1 else 's'}" for c in counts], **({"prices": prices} if prices else {})}] + ([{"name": "Size", "options": ["2 x 2 inches", "3 x 3 inches", "4 x 4 inches"]}] if kind == "sticker" else []),
                  **({"grid": [[9.99, 14.99, 22.99], [16.49, 22.99, 39.99], [21.99, 32.99, 54.99]], "sizes": [2, 3, 4]} if kind == "sticker" else {}), "counts": counts, "questions": Q(kind, photo, kind == "card"), "designs": ids, "scene": scene, "hero": [],
                  "alt": f"{name} by Little Hive House", "description": lead + "\n\n" + how.replace("{photo}", ", and add your photo" if photo else "") + "\n\nWHAT YOU GET\n" + what + "\n\n" + MADE.format(ship="US orders of $35 or more ship free.", more="ANY LANGUAGE\nWrite your words in any language, we print them exactly as you send them.")})
    for l in L:
        assert len(l["title"]) <= 140, (l["id"], len(l["title"]))
        assert all(len(o) <= 20 for v in l["variations"] for o in v["options"]), l["id"]
        assert not re.search("—", l["title"] + l["description"])
        for h in l["hero"]:
            assert f"{l['type']}/{h}" in l["designs"], (l["id"], h)
    sc = [l["scene"] for l in L]
    assert len(set(sc)) == len(sc), sorted(x for x in sc if sc.count(x) > 1)
    return L


# ---------- as fotos ----------
def art(i, k="en"):
    m = re.match(r"(?:sticker|card)/([a-z0-9-]+/[a-z0-9-]+)$", i)
    p = ART / (m.group(1) if m else "_paper/" + i + ("" if k == "en" else "-" + k))
    p = p.with_name(p.name + ".webp")
    assert p.exists(), p
    return p.as_uri()


CSS = """*{box-sizing:border-box;margin:0}@font-face{font-family:J;src:url(%s);font-weight:100 700}@font-face{font-family:T;src:url(%s);font-weight:100 900}@font-face{font-family:PF;src:url(%s)}
body{width:3000px;height:2250px;background:#FFF6E5;color:#2B2118;font-family:T;position:relative;overflow:hidden}
body.s{width:2560px;height:1920px}
h1{font:600 104px J;text-align:center;letter-spacing:.01em}h1+p{font:400 54px T;color:#6A5845;text-align:center;margin-top:14px}
.top{padding:74px 60px 0}.g{position:absolute;left:60px;right:60px;bottom:60px;top:300px;display:grid;place-items:center}
.g figure{position:relative}.g img{display:block;box-shadow:0 6px 18px rgba(60,40,20,.24)}.g b{display:block;text-align:center;font:600 44px T;line-height:1;margin-top:14px}
.pc{position:absolute;box-shadow:0 3px 5px rgba(30,18,6,.28),0 26px 46px rgba(30,18,6,.34)}.pc img{display:block;width:100%%;height:100%%}
.env{position:absolute;background:#fdfbf6;box-shadow:0 3px 5px rgba(30,18,6,.22),0 26px 46px rgba(30,18,6,.28)}
.col{position:absolute;font:400 58px/1.42 T}.col h2{font:600 72px J;margin-bottom:22px}.col li{margin:0 0 18px 46px}
.dim{position:absolute;font:600 58px T;color:#6A5845;text-align:center}.dim i{position:absolute;background:#B9975B}""" % tuple((ROOT / "assets/fonts" / f).as_uri() for f in ("JosefinSans.ttf", "Jost.ttf", "PlayfairItalic.ttf"))
R = {"card": 7 / 5, "bookmark": 7 / 2, "sticker": 1}


def word_box(kind, s, words, n=0):
    """a arte sem palavras, com um exemplo escrito onde o make.html escreve."""
    b = next(x for x in own[kind] if x["s"] == s)
    W, HH = {"card": (1000, 1400), "bookmark": (600, 2100), "sticker": (1000, 1000)}[kind]
    x, y, w, h = b["t"]
    f = b.get("f")
    out = f'<svg viewBox="0 0 {W} {HH}" style="position:absolute;inset:0;width:100%;height:100%">'
    if f:
        out += f'<clipPath id="c{s}"><rect x="{f[0]}" y="{f[1]}" width="{f[2]}" height="{f[3]}" rx="{f[4] if len(f) > 4 and f[4] else 0}"/></clipPath><image clip-path="url(#c{s})" href="{(ROOT / "assets/stock" / (PHOTO[n % len(PHOTO)][0] + ".webp")).as_uri()}" x="{f[0]}" y="{f[1]}" width="{f[2]}" height="{f[3]}" preserveAspectRatio="xMidYMin slice"/>'
    lines = words.split("|")
    size = min(h / (len(lines) * 1.15), w / max(len(t) * .47 for t in lines), {"card": 140, "bookmark": 104, "sticker": 170}[kind])
    y0 = y - len(lines) * size * 1.12 / 2 + size * .84
    for i, t in enumerate(lines):
        out += f'<text x="{x}" y="{y0 + i * size * 1.12}" text-anchor="middle" font-family="PF" font-size="{size}" fill="{b["c"]}">{H.escape(t)}</text>'
    return out + "</svg>"


PHOTO = [("dog-1", "Best dog,|Max"), ("couple-1", "Ana &|Lucas"), ("baby-4", "Hello,|Olivia"), ("grandparents-1", "Grandma &|Grandpa"), ("cat-1", "Luna"), ("birthday-1", "Happy|birthday!"), ("bride-1", "Forever"), ("dog-2", "Miss you,|Bella"), ("beach-1", "Our trip"), ("baby-1", "Baby Noah")]
SAMPLE = {"card": ["Emma", "Ana &|Lucas", "For Sofia", "Happy birthday,|Noah", "Olivia"], "bookmark": ["Emma’s|book", "Sofia", "Read on,|Noah", "Olivia"], "sticker": ["Made by|Sofia", "Emma", "The|Garcias", "Noah’s|book"]}


def piece(l, i, k="en", n=0):
    if l["kind"] == "paper-own":
        t = SAMPLE[l["type"]][n % len(SAMPLE[l["type"]])]
        if l.get("photo"):
            t = PHOTO[n % len(PHOTO)][1]
        return f'<img src="{(ART / "_paper/base" / (l["type"] + "-" + i + ".webp")).as_uri()}">' + word_box(l["type"], i, t, n)
    return f'<img src="{art(i, k)}">'


# Fundo da primeira foto (Thiago, 31/dez/2026): nem cheio de coisa, nem vazio. Uma mesa de verdade e calma, e UM canto com
# um ou dois objetos, um pouco desfocados, para o olho ir no produto. "cenário canto" (te/td em cima, be/bd embaixo).
FUNDO = {k: v.split() for k, v in {
    "card-birthday": "gift td", "card-birthday-kids": "korea td", "card-birthday-family": "europe td", "card-birthday-funny": "sketch td", "card-funny": "kitchen td",
    "card-thank-you": "linen te", "card-love": "faith-bahai te", "card-wedding": "holidays te", "card-baby": "holidays td", "card-mom": "flowers td", "card-dad": "wise te",
    "card-graduation": "ink bd", "card-new-home": "kitchen te", "card-congrats": "gift te", "card-thinking": "linen td", "card-get-well": "greece te", "card-sympathy": "faith-spiritist te",
    "card-easter": "europe te", "card-saints": "faith-christian te", "card-holy-days": "ink te", "bookmark-readers": "france bd", "bookmark-parks": "world td", "bookmark-cities": "places td",
    "bookmark-faith": "faith-christian td", "bookmark-words": "greece bd", "sticker-cute": "sketch te", "sticker-places": "world te", "sticker-kitchen": "france te", "sticker-sky": "night td",
    "sticker-art": "faith-spiritist td", "sticker-words": "linen bd", "card-mix": "france td", "bookmark-mix": "europe bd", "own-card": "gift bd", "own-photo-card": "holidays bd",
    "own-bookmark": "faith-spiritist bd", "own-sticker": "korea te"}.items()}


def fundo(l):
    from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
    cen, c = FUNDO[l["id"]]
    im = Image.open(ROOT / f"tools/etsy_scenes/bg-{cen}.jpg").convert("RGB")
    k = im.width / 1280
    w, h = int(860 * k), int(645 * k)
    x, y = (0 if c[1] == "e" else im.width - w), (0 if c[0] == "t" else im.height - h)
    im = im.crop((x, y, x + w, y + h)).resize((2560, 1920), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(.86)
    px, py = (0 if c[1] == "e" else 2560), (0 if c[0] == "t" else 1920)   # o canto dos objetos
    m = Image.new("L", (256, 192), 0); d = ImageDraw.Draw(m); d.ellipse((px / 10 - 125, py / 10 - 110, px / 10 + 125, py / 10 + 110), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14)).resize(im.size)
    im = Image.composite(im.filter(ImageFilter.GaussianBlur(11)), im.filter(ImageFilter.GaussianBlur(2)), m)
    # os outros cantos: o que sobrar de objeto lá some na própria mesa
    grao = Image.effect_noise(im.size, 9).convert("L")
    im = Image.blend(im, Image.merge("RGB", [grao] * 3), .03)
    out = pathlib.Path(tempfile.gettempdir()) / f"fundo-{l['id']}.jpg"
    im.save(out, quality=92)
    return out.as_uri()


def scene(l):
    kind = l["type"]
    hero = [f"{kind}/{h}" for h in l["hero"]] or l["designs"][:{"card": 3, "bookmark": 4, "sticker": 6}[kind]]
    n = len(hero)
    env = ""
    if kind == "card":
        w, step = (690, 750) if n <= 3 else (600, 440)
        spots = [(1280 + (i - (n - 1) / 2) * step, 960 + (26 if i % 2 == 0 else -26), [-3, 0, 3][i] if n <= 3 else [-4, 2, -1, 3, 4][i], w) for i in range(n)]
    elif kind == "bookmark":
        w, step = (415, 505) if n <= 4 else (380, 450)
        spots = [(1280 + (i - (n - 1) / 2) * step, 960 + (24 if i % 2 else -24), [-2, 1, -1, 2, 1][i], w) for i in range(n)]
    else:
        w = 640
        spots = [(1280 + (i % 3 - 1) * 725, 960 + (i // 3 - .5) * 725, [-2, 1, -1, 2, -1, 2][i], w) for i in range(6)]
    out = env
    for k, (i, (x, y, a, w)) in enumerate(zip(hero, spots)):
        h = w * R[kind]
        out += f'<div class="pc" style="width:{w}px;height:{h}px;left:{x - w / 2}px;top:{y - h / 2}px;transform:rotate({a}deg)">{piece(l, i, n=k)}</div>'
    return f'<body class="s" style="background:url({fundo(l)}) center/cover">{out}'


def guides(l):
    kind, ids = l["type"], l["designs"]
    cap = {"card": [(4, 2), (5, 2), (6, 2), (7, 3), (8, 3)], "bookmark": [(8, 1), (10, 2), (12, 2), (13, 2)], "sticker": [(7, 4), (8, 5), (9, 6), (10, 6)]}[kind]
    big = cap[-1][0] * cap[-1][1]
    pages = -(-len(ids) // big)
    per = -(-len(ids) // pages)
    cols, rows = next(c for c in cap if c[0] * c[1] >= per)
    cw, ch = (2880 - 30 * (cols - 1)) / cols, (1890 - 34 * (rows - 1)) / rows
    w = min(cw, (ch - 62) / R[kind])
    out = []
    for p in range(pages):
        part = ids[p * per:(p + 1) * per]
        t = "Find your number" if l["kind"] != "paper" else l["name"]
        sub = "Your words go where the sample is." if l["kind"] == "paper-own" else "Write the numbers you want in the box." if l["kind"] == "paper-pack" else "Pick the number in the menu."
        sub += f" Page {p + 1} of {pages}" if pages > 1 else ""
        g = "".join(f'<figure><div style="position:relative;width:{w:.0f}px;height:{w * R[kind]:.0f}px">{piece(l, i, n=p * per + n)}</div><b>{p * per + n + 1}</b></figure>' for n, i in enumerate(part))
        out.append(f'<style>.g img{{width:{w:.0f}px;height:{w * R[kind]:.0f}px}}</style><body><div class="top"><h1>{H.escape(t)}</h1><p>{sub}</p></div><div class="g" style="grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr)">{g}</div>')
    return out


def box(x, y, w, h, inner, a=0):
    return f'<div class="pc" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({a}deg)">{inner}</div>'


def head(t, s):
    return f'<body><div class="top"><h1>{t}</h1><p>{s}</p></div>'


def dims(x, y, w, h, a, b):
    return (f'<div class="dim" style="left:{x}px;top:{y + h + 34}px;width:{w}px"><i style="left:0;right:0;top:0;height:5px"></i><span style="display:block;padding-top:18px">{a}</span></div>'
            f'<div class="dim" style="left:{x - 190}px;top:{y}px;height:{h}px;width:150px;display:grid;place-items:center"><i style="right:-6px;top:0;bottom:0;width:5px"></i><span>{b}</span></div>')


def rest(l):
    kind, own_ = l["type"], l["kind"] == "paper-own"
    i = (f"{kind}/{l['hero'][0]}" if l["hero"] else l["designs"][0])
    out, col = [], lambda x, y, w, t: f'<div class="col" style="left:{x}px;top:{y}px;width:{w}px">{t}</div>'
    if kind == "card":
        b = i if not own_ else "card/birthday-daisies"
        inn = "Your message goes here, or leave it empty and write it by hand." if own_ else ""
        left = (ART / "_paper" / (b.replace("card/", "card-left/") + ".webp")).as_uri()
        right = f'<div style="width:100%;height:100%;background:#fff;display:grid;place-items:center;padding:110px;text-align:center;font:62px/1.35 PF;color:#3d3128">{inn}</div>' if own_ else f'<img src="{(ART / "_paper" / (b.replace("card/", "card-in/") + ".webp")).as_uri()}">'
        out.append(head("Open it up", "A small drawing, a few words and room for yours") + box(110, 560, 760, 1064, piece(l, i), -2) + box(1130, 480, 860, 1204, f'<img src="{left}">') + box(1990, 480, 860, 1204, right)
                   + '<div style="position:absolute;left:1960px;top:480px;width:60px;height:1204px;background:linear-gradient(90deg,transparent,rgba(60,40,20,.16),transparent)"></div>'
                   + '<div class="dim" style="left:110px;width:760px;top:1760px">Front</div><div class="dim" style="left:1130px;width:1720px;top:1760px">Inside</div>')
        out.append(head("5 x 7 inches, folded", "With a white envelope") + '<div class="env" style="left:1230px;top:680px;width:1305px;height:945px;background:#fff"><svg viewBox="0 0 1500 1080" preserveAspectRatio="none" style="width:100%;height:100%"><path d="M0 0L750 620L1500 0" fill="none" stroke="#e4dccb" stroke-width="5"/></svg></div>' + box(430, 520, 900, 1260, piece(l, i)) + dims(430, 520, 900, 1260, "5 in", "7 in"))
    elif kind == "bookmark":
        back = "bookmark/page-by-page" if own_ else i
        out.append(head("Printed on both sides", "The back has room for the books you loved") + box(760, 360, 480, 1680, piece(l, i), -3) + box(1700, 360, 480, 1680, f'<img src="{(ART / "_paper" / (back + "_v.webp")).as_uri()}">', 3))
        out.append(head("2 x 7 inches, laminated", "Stiff, smooth and cut by hand") + box(620, 380, 460, 1610, piece(l, i)) + dims(620, 380, 460, 1610, "2 in", "7 in")
                   + col(1430, 620, 1380, "<h2>What you get</h2><ul><li>Printed on both sides</li><li>Laminated, so it lasts</li><li>Straight edges, cut by hand</li><li>A back made to match the front</li></ul>"))
    else:
        three = "".join(box(x, 1500 - w, w, w, piece(l, i)) + f'<div class="dim" style="left:{x}px;width:{w}px;top:1550px">{t}<br>{u}</div>' for x, w, t, u in ((330, 480, "2 x 2 in", "Small"), (980, 720, "3 x 3 in", "Large"), (1870, 960, "4 x 4 in", "Extra large")))
        out.append(head("Three sizes", "Every sticker in a pack is the size you pick") + three)
        ex = l["designs"][:6]
        if not own_:
            out.append(head("Pick your own pack", "6, 12 or 20 stickers, and you choose each one") + "".join(box(190 + n * 445, 480 + (n % 2) * 40, 390, 390, piece(l, d), [-3, 2, -2, 3, -2, 2][n]) for n, d in enumerate(ex))
                       + col(420, 1130, 2160, "<h2>How to order</h2><ol><li>Pick 6, 12 or 20, and the size.</li><li>Find the designs you love in the next photos.</li><li>Write their numbers in the box. You can repeat.</li></ol><p style='margin-top:44px;background:#fff;border:4px solid #E8D6B3;border-radius:20px;padding:30px 44px;display:inline-block'>For a pack of 6: <b>1, 2, 3, 4, 5, 6</b> gives you the ones above.</p>"))
    if l["kind"] == "paper" and len(l["langs"]) > 1:
        w = {"card": 500, "bookmark": 236}[kind]
        gap = (2880 - 5 * w) / 6 if kind == "card" else (2880 - 10 * w) / 11
        h = w * R[kind]
        pos = [(60 + gap + n % 5 * (w + gap), 340 + n // 5 * (h + 130)) for n in range(10)] if kind == "card" else [(60 + gap + n * (w + gap), 700) for n in range(10)]
        out.append(head("10 languages", "Every design, written the way people really say it") + "".join(box(x, y, w, h, f'<img src="{art(i, k)}">') + f'<div class="dim" style="left:{x - 20}px;width:{w + 40}px;top:{y + h + 22}px;font-size:{52 if kind == "card" else 42}px">{n}</div>' for (x, y), (k, n) in zip(pos, LANGS)))
    ship = ("Ships in 1 to 2 business days.", "Under $10 it goes by letter mail, without tracking. Bigger orders have tracking.") if l["ship"] == "letter" and not own_ else ("You see it before we print.", "We send a picture within one business day. It ships 1 to 2 business days after you say yes.") if own_ else ("Ships in 1 to 2 business days.", "By USPS, with tracking.")
    rows = [("Made by hand.", "We print, cut and pack every piece in our small studio in the USA."), ship, ("Free US shipping", "on orders of $35 or more."), ("Our ideas,", "made into art with the help of AI. Some photos are digital mockups."), ("Questions?", "Send us a message. A real person answers.")]
    out.append(head("Good to know", "Little Hive House") + '<div style="position:absolute;left:330px;right:330px;top:430px">' + "".join(f'<div style="padding:46px 0;border-top:4px solid #E8D6B3;font:400 62px/1.35 T"><b style="font:600 74px J;display:block;margin-bottom:8px">{a}</b>{b}</div>' for a, b in rows) + "</div>")
    return out


def photos(l):
    g, r = guides(l), rest(l)
    how = [x for x in r if "How to order" in x]
    r = [x for x in r if x not in how]
    return [scene(l)] + how + g + r


def main(argv):
    L = build()
    only = {a for a in argv if not a.startswith("--")}
    jobs, tmp = [], pathlib.Path(tempfile.mkdtemp())
    for l in L:
        ph = photos(l)
        l["images"] = len(ph)
        assert len(ph) <= 10, (l["id"], len(ph))
        if "--textos" in argv or (only and l["id"] not in only):
            continue
        (OUT / l["id"]).mkdir(parents=True, exist_ok=True)
        for n, b in enumerate(ph, 1):
            f = tmp / f"{l['id']}-{n}.html"
            f.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{b}')
            jobs.append([f.as_uri(), str(OUT / l["id"] / f"{n}.jpg"), *((2560, 1920) if n == 1 else (3000, 2250))])
    (ROOT / "functions/etsy-paper.json").write_text(json.dumps({"listings": [{k: v for k, v in l.items() if k not in ("scene", "hero")} for l in L]}, ensure_ascii=False, indent=1) + "\n")
    if jobs:
        (tmp / "jobs.json").write_text(json.dumps(jobs))
        (tmp / "r.js").write_text("""const {chromium}=require('/opt/npm-tools/node_modules/playwright'),J=require('./jobs.json');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--allow-file-access-from-files']});
await Promise.all([0,1,2,3].map(async()=>{const g=await b.newPage();for(let j;j=J.shift();){await g.setViewportSize({width:j[2],height:j[3]});await g.goto(j[0]);await g.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});await g.screenshot({path:j[1],type:'jpeg',quality:88})}}));await b.close()})().catch(e=>{console.error(e);process.exit(1)})""")
        subprocess.run(["node", str(tmp / "r.js")], check=True)
    print(len(L), "anúncios,", len(jobs), "fotos")


if __name__ == "__main__":
    main(sys.argv[1:])
