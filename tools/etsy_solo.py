"""Anúncios do Etsy de um desenho só (29 dez 2026). Cada coleção é um anúncio com um menu, e quem procura "waheguru magnet"
não via aquele ímã na foto. Estes 20, dos nichos que já venderam ou são mais vistos (Sikh, Filipinas, Brasil, Japão,
Irlanda), têm o desenho sozinho na foto e no título. Entram no ar na data "from" (functions/etsy.js publishDue).
Escreve functions/etsy-solo.json e etsy/img/solo-<desenho>/<n>.jpg.
Rode: NODE_PATH=<pasta do playwright> CHROME=/usr/bin/google-chrome python3 tools/etsy_solo.py [desenho ...], depois mande as fotos ao R2."""
import json, sys
from PIL import Image
import etsy_photos as P

FROM = "2027-01-08"   # era 1/jan: segurado até o Thiago decidir sobre a foto real (regra do Etsy de out/2026)
PRICE = 5.75      # o mesmo dos ímãs das coleções
COL = {
 "faith-sikh": ("Sikh", "Faith", ["sikh gift", "sikh magnet", "punjabi gift", "sikh home decor", "gurmukhi", "gurpurab gift", "vaisakhi gift"]),
 "philippines": ("Philippines", None, ["filipino gift", "pinoy gift", "filipino magnet", "philippines gift", "filipino decor", "tagalog", "pinay gift"]),
 "brasil": ("Brasil", None, ["brazilian gift", "brazil magnet", "brazil gift", "portuguese gift", "brazilian decor", "brasil", "brazil souvenir"]),
 "japan": ("Japan", None, ["japanese gift", "japan magnet", "japan gift", "japanese decor", "japan souvenir", "japan lover gift", "asian kitchen"]),
 "ireland": ("Ireland", None, ["irish gift", "irish magnet", "ireland gift", "irish decor", "irish kitchen", "st patricks day", "celtic gift"]),
}
# desenho: (nome, título, o que é e para quem, etiquetas próprias)
S = {
 "faith-sikh/ik-onkar": ("Ik Onkar", "Ik Onkar Magnet, Sikh Fridge Magnet, Gold Ek Onkar on Navy Blue, Punjabi Kitchen Decor, Gurpurab Gift, 2x2 Inch",
  "Ik Onkar in gold on deep navy blue, with the words \"there is one Creator\" below. A quiet reminder of oneness for the kitchen, a desk or a locker.",
  ["ik onkar", "ek onkar", "ik onkar magnet", "khanda gift", "sikh kitchen", "navy and gold"]),
 "faith-sikh/waheguru": ("Waheguru", "Waheguru Magnet, Sikh Fridge Magnet, Gurmukhi and English, Punjabi Home Decor, Vaisakhi Gift, 2x2 Inch",
  "Waheguru, the Wondrous Lord, in Gurmukhi and in English, in navy blue on warm parchment with a fine gold border.",
  ["waheguru", "waheguru magnet", "gurbani", "gurmukhi magnet", "sikh kitchen", "simran"]),
 "faith-sikh/chardi-kala": ("Chardi Kala", "Chardi Kala Magnet, Sikh Fridge Magnet, Always in High Spirits, Gurmukhi Sunrise, Punjabi Gift, 2x2 Inch",
  "Chardi Kala, always in high spirits, in Gurmukhi and English over a rising saffron sun. For hard mornings and good ones.",
  ["chardi kala", "chardikala", "high spirits", "sunrise magnet", "sikh quote", "encouragement gift"]),
 "faith-sikh/sat-sri-akal": ("Sat Sri Akal", "Sat Sri Akal Magnet, Sikh Greeting Fridge Magnet, Stained Glass Style Ik Onkar, Punjabi Gift, 2x2 Inch",
  "The Sikh greeting Sat Sri Akal, God is the eternal truth, under an Ik Onkar in the style of a stained-glass window in blue and gold.",
  ["sat sri akal", "ik onkar", "sikh greeting", "stained glass look", "punjabi decor", "sikh welcome"]),
 "faith-sikh/sarbat-da-bhala": ("Sarbat da Bhala", "Sarbat da Bhala Magnet, Wellbeing for All, Sikh Fridge Magnet, Gurmukhi Heart, Ardas, Punjabi Gift, 2x2 Inch",
  "Sarbat da Bhala, wellbeing for all, the closing words of the Ardas, written in Gurmukhi and English on a soft saffron heart.",
  ["sarbat da bhala", "wellbeing for all", "ardas", "gurmukhi heart", "sikh prayer", "kindness magnet"]),
 "faith-sikh/three-pillars": ("Three Pillars", "Three Pillars of Sikhi Magnet, Naam Japna Kirat Karni Vand Chakna, Sikh Fridge Magnet, Punjabi Gift, 2x2 Inch",
  "The three pillars taught by Guru Nanak in plain words: remember God, work honestly, share with all. Easy for children to read every day.",
  ["three pillars", "naam japna", "kirat karni", "vand chakna", "guru nanak", "sikh kids"]),
 "philippines/kain-na": ("Kain Na!", "Kain Na Magnet, Filipino Fridge Magnet, Boodle Fight Kamayan Feast, Pinoy Kitchen Decor, Tagalog Gift, 2x2 Inch",
  "Kain na! Let's eat! A kamayan feast on banana leaves: grilled fish, garlic rice, salted egg and mango, the way the family calls everyone to the table.",
  ["kain na", "boodle fight", "kamayan", "filipino food", "pinoy kitchen", "lets eat"]),
 "philippines/lola": ("Lola", "Lola Magnet, Filipino Grandma Gift, Tumba-Tumba Rocking Chair, Pinoy Fridge Magnet, Gift for Lola, 2x2 Inch",
  "For the most loved Lola: her tumba-tumba by the capiz window, a fan, a cup of something warm. \"Ang pinakamamahal namin\", the one we love most.",
  ["lola gift", "gift for lola", "filipino grandma", "lola magnet", "pinoy kitchen", "grandma magnet"]),
 "philippines/halo-halo": ("Halo-Halo", "Halo Halo Magnet, Filipino Dessert Fridge Magnet, Ube Ice Cream, Pinoy Food Gift, Kitchen Decor, 2x2 Inch",
  "A tall glass of halo-halo with ube ice cream, leche flan and everything good at the bottom. \"Haluin bago kainin\": mix before eating.",
  ["halo halo", "ube", "filipino food", "filipino dessert", "food magnet", "pinoy kitchen"]),
 "philippines/balikbayan-box": ("Balikbayan Box", "Balikbayan Box Magnet, Filipino Fridge Magnet, OFW Family Gift, Pinoy Pasalubong, Tagalog Decor, 2x2 Inch",
  "The balikbayan box, \"puno ng pagmamahal\", full of love: chocolates, a teddy bear and a letter, on its way home to the family.",
  ["balikbayan box", "ofw gift", "pasalubong", "filipino family", "pinoy kitchen", "homesick gift"]),
 "brasil/saudade": ("Saudade", "Saudade Magnet, Brazilian Fridge Magnet, Portuguese Word Gift, Airmail Letter, Missing You, Brazil Decor, 2x2 Inch",
  "Saudade, the Portuguese word for missing someone with love, on an airmail letter in the colors of Brazil. \"A falta que você me faz.\"",
  ["saudade", "saudade magnet", "missing you gift", "portuguese word", "long distance gift", "homesick gift"]),
 "brasil/cafune": ("Cafuné", "Cafune Magnet, Brazilian Fridge Magnet, Untranslatable Portuguese Word, Gift for Her, Brazil Decor, 2x2 Inch",
  "Cafuné: running your fingers through the hair of someone you love. The dictionary page of the sweetest word in Brazilian Portuguese.",
  ["cafune", "cafune magnet", "portuguese word", "word lover gift", "love word", "couple gift"]),
 "brasil/pao-de-queijo": ("Pão de Queijo", "Pao de Queijo Magnet, Brazilian Cheese Bread Fridge Magnet, Brazil Food Gift, Kitchen Decor, 2x2 Inch",
  "A basket of warm pão de queijo and a small coffee: the Brazilian breakfast that everyone misses.",
  ["pao de queijo", "cheese bread", "brazilian food", "food magnet", "mineiro", "brazil kitchen"]),
 "brasil/coxinha": ("Coxinha", "Coxinha Magnet, Brazilian Food Fridge Magnet, Funny Brazil Gift, Snack Lover, Kitchen Decor, 2x2 Inch",
  "Coxinha, \"paixão nacional\": three golden ones on a plate, one already bitten. For the friend who always orders one more.",
  ["coxinha", "coxinha magnet", "brazilian food", "food magnet", "brazil kitchen", "foodie gift"]),
 "japan/matcha": ("Matcha", "Matcha Magnet, Japanese Tea Fridge Magnet, Matcha Lover Gift, Tea Ceremony Kitchen Decor, 2x2 Inch",
  "A bowl of matcha, its bamboo whisk and a small pink sweet. \"One cup, one moment.\"",
  ["matcha", "matcha gift", "matcha lover", "tea lover gift", "tea ceremony", "green tea"]),
 "japan/ramen": ("Ramen", "Ramen Magnet, Japanese Food Fridge Magnet, Ramen Lover Gift, Noodle Bowl Kitchen Decor, 2x2 Inch",
  "A steaming bowl of ramen with egg, chashu, nori and narutomaki. \"Slurping is polite here.\"",
  ["ramen", "ramen gift", "ramen lover", "ramen magnet", "noodle bowl", "foodie gift"]),
 "japan/maneki-neko": ("Maneki-neko", "Maneki Neko Magnet, Lucky Cat Fridge Magnet, Japanese Good Luck Gift, New Home Gift, Cat Lover, 2x2 Inch",
  "The beckoning cat, maneki-neko, on a purple cushion with its gold coin, against a red wave pattern. \"Beckoning good luck.\"",
  ["maneki neko", "lucky cat", "lucky cat magnet", "good luck gift", "cat lover gift", "new home gift"]),
 "ireland/cead-mile-failte": ("Céad Míle Fáilte", "Cead Mile Failte Magnet, Irish Welcome Fridge Magnet, Thatched Cottage, Irish Housewarming Gift, 2x2 Inch",
  "Céad míle fáilte, a hundred thousand welcomes, over a whitewashed cottage with a thatched roof and a red half door.",
  ["cead mile failte", "irish welcome", "irish cottage", "irish housewarming", "gaelic", "irish blessing"]),
 "ireland/slainte": ("Sláinte", "Slainte Magnet, Irish Pub Fridge Magnet, Irish Toast, Irish Bar Decor, Gift for Dad, 2x2 Inch",
  "Sláinte, to your health! A turf fire, two dark pints and an old pub sign, for the fridge that keeps the beer.",
  ["slainte", "slainte magnet", "irish pub", "irish bar decor", "irish toast", "gift for dad"]),
 "ireland/may-the-road-rise": ("May the Road Rise to Meet You", "May the Road Rise to Meet You Magnet, Irish Blessing Fridge Magnet, Farewell Gift, Travel Gift, 2x2 Inch",
  "The old Irish blessing, may the road rise to meet you, with a country road running down to the sea. For someone starting something new.",
  ["irish blessing", "may the road rise", "farewell gift", "irish prayer", "going away gift", "graduation gift"]),
}
END = """WHAT YOU GET
One 2 x 2 inch square magnet with square corners, a glossy wipe-clean front and a strong magnet back, exactly the design in the first photo.

WANT MORE FROM {name}?
This design is part of our {name} collection. Find the rest in our shop, in the {section} section, and mix your favorites. US orders of $35 or more ship free.

MADE BY HAND, TO ORDER
We print, press and pack every magnet ourselves, in our small studio in the USA. Your order ships in 1 to 2 business days with USPS tracking.

GOOD TO KNOW
The art on this magnet was created with the help of AI tools, from our own ideas. We then print, press and pack each magnet by hand. The listing photos are digital mockups of the real magnet.
Colors can look slightly different on paper than on your screen.
Each magnet arrives in a protective sleeve, ready to give as a gift.

Questions? Send us a message. A real person reads every one and replies within one business day."""


def photos(d, siblings):
    col, slug = d.split("/")
    arts = P.render_art(col, [slug] + siblings)
    im = Image.open(arts[slug])
    sc = P.COLLECTION_SCENE[col]
    # 1: o ímã grande e reto, para se ler na busca; 2: no cenário da coleção; 3: na geladeira com outros; 4: tamanho; 5: bom saber
    face = P.drop_tile(P.cream_bg(), im, P.W / 2, P.H / 2, 1780, 0, shadow=0.26)
    spots, k = P.free_layout(sc, 1, 7)
    x, y, a = spots[0]
    scene = P.lifestyle(sc, [(im, x, y, a)], seed=3, scale=k)
    five = [im] + [Image.open(arts[s]) for s in siblings[:4]]
    fs, fk = P.free_layout("fridge", 5, 5)
    fridge = P.lifestyle("fridge", [(i, fx, fy, fa) for i, (fx, fy, fa) in zip(five, fs)], seed=4, shadow=0.3, scale=fk)
    last = Image.open(P.ROOT / "tools/etsy_shop/good-to-know.jpg").convert("RGB")
    return [face, scene, fridge, P.size_photo(im), last]


def main(only):
    base = {l["id"]: l for l in json.loads(P.LISTINGS.read_text())["listings"]}
    out = []
    for d, (name, title, lead, tags) in S.items():
        col, slug = d.split("/")
        cname, section, common = COL[col]
        section = section or base[col]["section"]
        t = []
        for x in tags + common:
            if x not in t and len(t) < 13:
                t.append(x)
        assert len(title) <= 140 and all(len(x) <= 20 for x in t) and len(t) == 13, (d, len(title), [x for x in t if len(x) > 20])
        lid = f"solo-{slug}"
        assert len(lid) <= 30, lid
        same = [x.split("/")[1] for x in S if x.startswith(col + "/") and x != d]
        if len(same) < 4:   # os irmãos da foto da geladeira: os primeiros da coleção
            for x in base[col]["designs"]:
                s = x.split("/")[1]
                if s not in same and s != slug and (P.ROOT / "designs" / col / f"{s}.svg").exists():
                    same.append(s)
                if len(same) >= 4:
                    break
        if not only or d in only:
            dst = P.OUT / lid; dst.mkdir(parents=True, exist_ok=True)
            for i, im in enumerate(photos(d, same[:4]), 1):
                im.convert("RGB").save(dst / f"{i}.jpg", quality=88, optimize=True, progressive=True)
            print(lid, flush=True)
        out.append({"id": lid, "kind": "solo", "from": FROM, "design": d, "name": name, "section": section, "title": title, "tags": t, "price": PRICE,
                    "images": 5, "alt": f"{name} fridge magnet by Little Hive House", "description": lead + "\n\n" + END.format(name=cname, section=section)})
    (P.ROOT / "functions/etsy-solo.json").write_text(json.dumps({"listings": out}, ensure_ascii=False, indent=1) + "\n")
    print(len(out), "anúncios")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
