"""The paper line on the site (30 Dec 2026): bookmarks.html, stickers.html, cards.html, and the mixed parts of the home page.
What is sold: tools/papel/catalogo.json (tools/papel/catalogo.py). The pages are written in English; assets/paper.js puts
the pieces in the language the visitor picks, from assets/paper-<type>.json."""
import json
import datetime
import pathlib
import re

import when

ROOT = pathlib.Path(__file__).resolve().parents[1]
CAT = json.loads((ROOT / "tools" / "papel" / "catalogo.json").read_text(encoding="utf-8"))
BASES = json.loads((ROOT / "tools" / "papel" / "bases.json").read_text(encoding="utf-8"))
LANGS = ("pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar")
B = None   # tools/build.py

THEMES = {
    "bookmark": [("reading", "For readers"), ("nature", "Nature and calm"), ("gifts", "Gifts"), ("faith", "Faith"), ("words", "Words of the world"), ("places", "Places")],
    "sticker": [("cute", "Cute and fun"), ("places", "Places"), ("home", "Food and home"), ("pets", "Pets"), ("words", "Kind words"), ("season", "Seasons"), ("art", "Art and stories"), ("sky", "Stars and flowers"), ("world", "Around the world"), ("faith", "Faith")],
    "card": [("birthday", "Birthday"), ("thanks", "Thank you"), ("love", "Love"), ("family", "Family and big days"), ("kind", "Kind words"), ("season", "Holidays"), ("funny", "Funny"), ("faith", "Faith")],
}
# the cards by occasion (Thiago, 30 Dec 2026): each one has its own row on cards.html and its own button there and on make.html
CARD_CATS = [
    ("birthday", "Birthday", "birthday kid son daughter sibling grandma grandpa grandchild friend mom-birthday dad-birthday wish"),
    ("thanks", "Thank you", "thank teacher"),
    ("love", "Love and anniversaries", "love valentine miss anniversary"),
    ("wedding", "Weddings and engagements", "wedding engagement church-wedding"),
    ("baby", "New baby", "baby"),
    ("mom", "For Mom", "mom"),
    ("dad", "For Dad", "dad"),
    ("graduation", "Graduation", "graduation"),
    ("home", "New home", "new-home"),
    ("congrats", "Congratulations and farewells", "you-did-it new-job retirement good-luck farewell"),
    ("thinking", "Thinking of you", "thinking just-because cozy sorry"),
    ("getwell", "Get well soon", "get-well"),
    ("sympathy", "Sympathy", "sympathy"),
    ("pets", "Pet lovers", "pets"),
    ("christmas", "Christmas and New Year", "christmas new-year"),
    ("season", "Other holidays", "easter st-patrick july4 fourth thanksgiving halloween"),
    ("funny", "Funny", "funny"),
    ("faith", "Faith", ""),
]
THEMES["card"] = [(k, n) for k, n, _ in CARD_CATS]


def card_cat(slug, theme):
    """The occasion of a card, by the start of its name (the longest one wins)."""
    slug = re.sub(r"^(photo|full)-", "", slug)
    if theme == "faith" and slug != "church-wedding":
        return "faith"
    hit = [(len(w), k) for k, _, ws in CARD_CATS for w in ws.split() if slug == w or slug.startswith(w + "-")]
    if not hit:
        raise SystemExit(f"card without an occasion: {slug} ({theme}). Add it to CARD_CATS")
    return max(hit)[1]


STICKER_COLS = {"places": "places world watercolor-cities ink-cities city-sketches", "home": "kitchen-words home-notes american-flavors", "pets": "furry-friends",
                "words": "wise-words bumper-stickers", "season": "christmas halloween fall summer holidays", "art": "great-masters mythology storybook-classics fairy-tales horror americana",
                "sky": "night-sky birth-flowers"}
PER_COLLECTION = 14
PAGES = {
    "bookmark": dict(file="bookmarks.html", key="bookmark", h1="Bookmarks", all="All bookmarks", what="bookmark", own="Make your own bookmark",
                     lede="For the page you’ll come back to. Printed on both sides, laminated and cut by hand, with room on the back for the books you loved.",
                     facts=("2 × 7 inches", "Laminated", "Printed on both sides"), hero=("one-more-chapter", "bloom", "new-york", "page-by-page"),
                     title="Bookmarks, laminated and printed on both sides",
                     desc="Laminated 2 x 7 inch bookmarks for readers: flowers, places, faith and kind words, in 10 languages. $4.50 each, 3 for $11, 6 for $20."),
    "sticker": dict(file="stickers.html", key="sticker", h1="Stickers", all="Pick your own pack", what="sticker", sets="Sticker packs", own="Make your own sticker",
                    lede="Our designs, ready to stick on a laptop, a notebook or a water bottle. Printed on vinyl, square, round or rectangular.",
                    lede0="Our designs, ready to stick on a laptop, a notebook or a water bottle. Printed on vinyl, square or rectangular.",   # until the round ones are on sale
                    facts=("2 to 4 inches", "Vinyl", "Square, round or rectangle"), hero=("cute-love-06", "furry-friends/walk-time-painted", "great-masters/the-great-wave-painted", "night-sky/to-the-moon-and-back"),
                    title="Vinyl stickers in our own designs",
                    desc="Vinyl stickers in several shapes, from 2 to 4 inches: places, pets, food, seasons, great paintings and kind words, in 10 languages. Pick each one: packs of 6, 12 or 20, from $9."),
    "card": dict(file="cards.html", key="card", h1="Cards", all="All cards", what="card", own="Make your own card",
                 lede="For birthdays, thank-yous and just because. A few words inside, room for yours, and a white envelope.",
                 facts=("5 × 7 inches folded", "Room to write inside", "White envelope included"), hero=("cozy-cat", "birthday-night", "communion-chalice"),
                 title="Greeting cards with room for your words",
                 desc="5 x 7 inch greeting cards for birthdays, thank-yous, love and holidays, with a few words and room to write inside, and a white envelope. $4.99 each, 3 for $12, 10 for $36."),
}


def art(pid):
    t, _, rest = pid.partition("/")
    return f"assets/art/{rest}.webp" if t in ("sticker", "card") and "/" in rest else f"assets/art/_paper/{pid}.webp"


def pic(pg, pid):
    full = pid.startswith("card/") and pid.count("/") == 1   # painted on the whole front, no white mat
    size = 'width="600" height="400"' if pid.startswith("sticker/wide-") else 'width="400" height="1400"' if pid.startswith("bookmark") else 'width="600" height="840" class="full"' if full else 'width="600" height="600"'
    return f'<img src="{pg.p}{art(pid)}" {size} alt="" loading="lazy" decoding="async">'


def mixed(groups):
    """One of each theme in turn, so the page opens with a little of everything."""
    out, groups = [], [list(g) for g in groups if g]
    # the longer lists give more pieces per turn, so no theme is left alone at the end
    turn = max(1, min(len(g) for g in groups)) if groups else 1
    step = [max(1, round(len(g) / max(turn, 6))) for g in groups]
    while any(groups):
        for g, n in zip(groups, step):
            out += [g.pop(0) for _ in range(min(n, len(g)))]
    return out


def design_title(designs, d):
    return designs[d]["title"].split(" · ")[0]


def pieces(kind, designs, printable):
    """[(id without language, theme, title, {lang: title})] in the order of the page."""
    by = {}
    if kind == "bookmark":
        langs = {}
        for v in CAT["items"].values():
            if v["type"] == kind and not v.get("set"):
                langs.setdefault(v["base"], {"theme": v["theme"]})[v["lang"]] = v["title"]
        for b, v in langs.items():
            th = v.pop("theme")
            by.setdefault(th, []).append((b, th, v.get("en") or v.get("*"), {k: t for k, t in v.items() if k in LANGS}))
    elif kind == "card":
        langs = {}
        for v in CAT["items"].values():   # a painting on the whole front goes first
            if v["type"] == kind and not v.get("set"):
                langs.setdefault(v["base"], {"theme": v["theme"]})[v["lang"]] = v["title"]
        for b, v in langs.items():
            th = card_cat(b, v["theme"])
            by.setdefault(th, []).append((b, th, v["en"], {k: t for k, t in v.items() if k in LANGS}))
        for th in ("funny", "faith"):   # the newest first
            by[th] = by.get(th, [])[::-1]
        return [x for th, _ in THEMES[kind] for x in by.get(th, [])]   # occasion by occasion
    else:
        own = [v for v in CAT["items"].values() if v["type"] == kind and not v.get("set")]
        by["cute"] = [(v["base"], "cute", v["title"], {}) for v in own if v["lang"] == "*" and not v.get("shape")]   # little drawings, no words: the same in every language
        saints = {}
        for v in own:
            if v["theme"] == "faith" and v["lang"] != "*":
                saints.setdefault(v["base"], {})[v["lang"]] = v["title"]
        holy = [(b, "faith", v["en"], {k: t for k, t in v.items() if k in LANGS}) for b, v in saints.items()]
        col_theme = {c: th for th, cs in STICKER_COLS.items() for c in cs.split()}
        cols = {}
        for d in designs:
            col = d.split("/")[0]
            if col in CAT["off"] or d.endswith(tuple("-" + k for k in LANGS)) or d not in printable or len(cols.get(col, ())) >= PER_COLLECTION:
                continue
            if col in ("places", "world") and not d.endswith("-poster"):
                continue
            th = col_theme.get(col) or ("faith" if col.startswith("faith-") else "world")
            cols.setdefault(col, []).append((d, th, design_title(designs, d), {k: design_title(designs, f"{d}-{k}") for k in LANGS if f"{d}-{k}" in designs}))
        for th, _ in THEMES[kind][1:]:
            by[th] = mixed([v for v in cols.values() if v[0][1] == th] + ([holy] if th == "faith" else []))
    return mixed([by.get(th, []) for th, _ in THEMES[kind]])


def money(p):
    return f"${p:g}" if p == int(p) else f"${p:.2f}"


def deals(t):
    """Every step: "3 for $11", "6 for $20"... or the sizes of a sticker pack (Thiago, 30 Dec 2026: all the prices in sight)."""
    return " ".join(f'<b class="deal">{n} for {money(p)}</b>' for n, p in t.get("packs") or t["deals"])


def steps_block(t):
    """Under the prices: they pick any pieces they love; the price drops by itself (no ready-made sets)."""
    return "" if t.get("packs") else '\n      <p class="paper-steps">Pick the ones you love, all different or all the same. The price drops by itself in your cart.</p>'


def two(tag, text, before, attrs=""):
    """A text that changes by itself the day the round stickers go on sale (assets/paper.js ROUND_FROM)."""
    return f"<{tag}{attrs} data-round hidden>{text}</{tag}><{tag}{attrs} data-no-round>{before}</{tag}>" if before else f"<{tag}{attrs}>{text}</{tag}>"


def strip(kind, t):
    """At the bottom of the bookmarks and the cards, once one is in the cart: how many they have and the next price (assets/paper.js)."""
    return f'''
<div class="tray steps-bar" data-strip="{kind}" data-steps="{B.E(json.dumps(t["deals"]))}" hidden><div class="wrap"><p role="status"><span data-strip-n></span> <strong data-strip-next></strong></p><button type="button" class="btn btn-honey" data-open-cart>See cart</button></div></div>'''


SIZES = [(2, "sticker", "Small"), (3, "sticker-big", "Large"), (4, "sticker-xl", "Extra large")]   # a sticker's side in inches (31 Dec 2026); 3 in is the one that comes picked
SHAPED = [("round", 2.5, "sticker-round", "Round"), ("wide", 3.2, "sticker-wide", "Rectangle")]   # one size each (1 Jan 2027); the numbers are functions/pricing.js STICKER_SIZE


def shapes_of(base):
    """How a sticker can be cut, by its id: same rule as functions/pricing.js sizesFor() and assets/paper.js."""
    return "round" if base.startswith("round-") else "wide" if base.startswith("wide-") else "square round" if base.startswith("cute-") else "square"


def pack_size(t):
    big = CAT["types"]["sticker-big"]
    b = "".join(f'<button type="button" class="mk-b" data-pack-size="{n}" aria-pressed="{str(n == 6).lower()}"><span>{n} stickers</span> <b data-pack-price="{n}">{money(p)}</b></button>' for n, p in big["packs"])
    z = "".join(f'<button type="button" class="mk-b size-b" data-size="{i}" aria-pressed="{str(i == 3).lower()}"><i class="sq sq{i}" aria-hidden="true"></i><b>{n}</b> <span>{CAT["types"][k]["size"]}</span> <small><span data-size-each="{i}">{money(CAT["types"][k]["packs"][0][1] / 6)}</span> <span>each</span></small></button>' for i, k, n in SIZES)
    s = "".join(f'<button type="button" class="mk-b size-b" data-shape-b="{k}"{" data-round hidden" if k == "round" else ""} aria-pressed="{str(k == "square").lower()}"><i class="sq {c}" aria-hidden="true"></i><b>{n}</b> <span>{x}</span></button>' for k, c, n, x in [("square", "sq3", "Square", "2 to 4 in")] + [(k, "sq-" + k, n, CAT["types"][t2]["size"].replace(" round", "")) for k, _, t2, n in SHAPED])
    return f'''      <div class="pack-size"><p>Choose how many and the shape, then tap the ones you love. You can repeat, and mix shapes and sizes in the same pack.</p>
        <div class="mk-row" role="group" aria-label="Size of the pack">{b}</div>
        <div class="mk-row shapes" role="group" aria-label="Shape of the stickers">{s}</div>
        <div class="mk-row" role="group" aria-label="Size of the stickers" data-sizes>{z}</div>
        <p class="pack-tip">Want to change one? Tap it in your pack.</p></div>'''


def tray(t):
    """The pack they are filling, at the bottom of the screen (assets/paper.js)."""
    rates = {i: dict(CAT["types"][k]["packs"]) for i, k, _ in SIZES} | {i: dict(CAT["types"][k]["packs"]) for _, i, k, _ in SHAPED}
    z = "".join(f'<button type="button" class="mk-b" data-slot-size="{i}" aria-pressed="false">{i} in</button>' for i, _, _ in SIZES) + '<button type="button" class="mk-b" data-slot-size="2.5" data-round hidden aria-pressed="false">Round</button>'
    return f'''
<div class="tray" data-tray="{B.E(json.dumps(rates))}" hidden><div class="wrap"><div class="tray-row"></div><div class="tray-buy"><p role="status"><strong data-tray-price></strong> <span data-tray-left></span></p><button type="button" class="btn btn-honey" data-tray-go disabled>Add to cart</button></div>
  <div class="tray-edit" hidden><div class="tray-sizes" role="group" aria-label="Size of this sticker">{z}</div><button type="button" class="mk-b" data-unpick>Take it out</button><button type="button" class="mk-b tray-ok" data-slot-ok>OK</button></div></div></div>'''


def button(pid, kind, title, price, n=0, label="Add to cart"):
    t = CAT["types"][kind]
    return (f'<button type="button" class="btn btn-small" data-paper-add="{pid}" data-type="{kind}" data-price="{price}" data-size="{t["size"]}" data-kind="{t["name"]}"'
            f'{f" data-set={chr(34)}{n}{chr(34)}" if n else ""} data-name="{B.E(title)}">{label}</button>')


def paper_date(kind, base, theme):
    """The date of a seasonal piece: only in the seasonal groups (a birthday card for mom has none)."""
    return when.date_of(base) if theme in ("season", "christmas") else None


def in_time(kind, rows):
    """The seasonal pieces, in the places they have, with the next date first (site.js does the same)."""
    rows = list(rows)
    today = datetime.date.today()
    for th in {r[1] for r in rows}:
        at = [i for i, r in enumerate(rows) if r[1] == th and paper_date(kind, r[0], th)]
        for i, r in zip(at, sorted((rows[i] for i in at), key=lambda r: when.rank(paper_date(kind, r[0], r[1]), today))):
            rows[i] = r
    return rows


# groups of cards that come up to the front in their season (site.js: right after Birthday); Christmas sits last out of it
CAT_SEASON = {"love": "0104-0214", "mom": "0415-0512", "graduation": "0501-0615", "dad": "0520-0621", "christmas": "1101-1225"}


def cat_attr(kind, k):
    if kind != "card":
        return ""
    if k == "birthday":
        return " data-cat-anchor"
    return f' data-cat-season="{CAT_SEASON[k]}"{" data-cat-last" if k == "christmas" else ""}' if k in CAT_SEASON else ""


def card(pg, kind, base, theme, title, langs, hide=False):
    pid = f"{kind}/{base}"
    price = CAT["types"][kind]["price"]
    search = " ".join([title, *langs.values(), base.replace("-", " ").replace("/", " ")]).lower()
    return f"""<li class="product paper paper-{kind}" data-theme="{theme}" data-base="{pid}"{f' data-shapes="{shapes_of(base)}"' if kind == "sticker" else ""} data-search="{B.E(search)}"{when.attr(paper_date(kind, base, theme))}{" hidden" if hide else ""}>
  <button type="button" class="paper-art" data-paper-view="{pid}" aria-label="{"See both sides" if kind == "bookmark" else "See the inside" if kind == "card" else "See it larger"}">{pic(pg, pid)}</button>
  <div class="product-info"><h3{"" if theme == "cute" else ' translate="no"'}>{B.E(title)}</h3>{"" if kind == "sticker" else f'<p class="price">{money(price)}</p>'}</div>
  {f'<button type="button" class="btn btn-small" data-pick="{pid}">Add to pack</button>' if kind == "sticker" else button(pid, kind, title, price)}{f'''
  <a class="mk-link" href="{pg.p}make.html?type={kind}&amp;design={base}">Put your words on it</a>''' if any(x["s"] == base for x in BASES[kind]) else ""}
</li>"""


def set_card(pg, kind, sid, it):
    return f"""<li class="product paper paper-set paper-{kind} n{len(it["set"])}" data-set-base="{sid}">
  <button type="button" class="paper-art" data-paper-view="{" ".join(it["set"])}" aria-label="See it larger">{"".join(pic(pg, p) for p in it["set"])}</button>
  <div class="product-info"><h3>{B.E(it["title"])}</h3><p class="price">{money(it["price"])}</p></div>
  {button(sid, kind, it["title"], it["price"], len(it["set"]))}
</li>"""


FIRST = 36


def sets_block(pg, kind, P, sets):
    return f"""  <section class="tight">
    <div class="wrap">
      <div class="section-head"><h2>{P.get("sets", "Ready-made sets")}</h2></div>
      <ul class="products paper-sets sets-{kind}">
{chr(10).join(set_card(pg, kind, k, v) for k, v in sets.items() if v["lang"] == "en")}
      </ul>
    </div>
  </section>
"""


ROW = 8   # how many of each occasion show before "See all"


def cat_row(pg, kind, k, name, rows):
    lis = "\n".join(card(pg, kind, *r, hide=i >= ROW) for i, r in enumerate(rows))
    return f"""      <section class="cat-row" data-cat="{k}"{cat_attr(kind, k)}><div class="cat-head"><h3>{B.E(name)} <small>{len(rows)}</small></h3><button type="button" class="cat-all" data-paper-theme="{k}" data-to="all">See all</button></div>
      <ul class="products paper-grid grid-{kind} side">
{lis}
      </ul></section>"""


def page(kind, designs, printable):
    P, t, pg = PAGES[kind], CAT["types"][kind], B.Page("")
    rows = in_time(kind, pieces(kind, designs, printable))
    sets = {k: v for k, v in CAT["items"].items() if v["type"] == kind and v.get("set")}
    data = {"t": {b: ls for b, _, _, ls in rows if ls}, "s": {k: v["set"] for k, v in sets.items() if v["lang"] != "en"}}
    B.write(f"assets/paper-{kind}.json", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    chips = "".join(f'<button type="button" class="chip"{cat_attr(kind, k)} data-paper-theme="{k}" aria-pressed="false">{B.E(n)}</button>' for k, n in THEMES[kind])
    hero = "".join(f'<span class="ph-{kind}">{pic(pg, f"{kind}/{h}").replace(chr(32) + "loading=" + chr(34) + "lazy" + chr(34), "")}</span>' for h in P["hero"])
    if kind == "card":
        grid = "\n".join(cat_row(pg, kind, k, n, [r for r in rows if r[1] == k]) for k, n in THEMES[kind])
    else:
        grid = f'      <ul class="products paper-grid grid-{kind}">\n' + "\n".join(card(pg, kind, *r, hide=i >= FIRST) for i, r in enumerate(rows)) + "".join("\n" + card(pg, kind, v["base"], "cute", v["title"], {}, hide=True) for v in (CAT["items"].values() if kind == "sticker" else ()) if v.get("shape")) + "\n      </ul>"
    body = f"""{B.header(pg, kind)}
<main id="main" data-paper="{kind}">
  <div class="wrap page-head paper-hero">
    <div class="paper-hero-txt">
      <ol class="crumbs"><li><a href="index.html">Home</a></li><li aria-current="page">{P["h1"]}</li></ol>
      <h1>{P["h1"]}</h1>
      {two("p", P["lede"], P.get("lede0"), " class=" + chr(34) + "lede" + chr(34))}
      <p class="paper-price">{"<span>Packs:</span>" if t.get("packs") else f'<strong>{money(t["price"])}</strong> <span>each</span>'} {deals(t) if kind != "sticker" else "".join(f'<b class="deal"{" data-round hidden" if t2["size"].endswith("round") else ""}><span>{t2["size"]}</span> · <span>6 for {money(t2["packs"][0][1])}</span></b> ' for t2 in (CAT["types"][k] for k in [k for _, k, _ in SIZES] + [k for _, _, k, _ in SHAPED]))}</p>{steps_block(t)}
      <p class="paper-facts">{"".join(two("span", x, "Square or rectangle" if x == "Square, round or rectangle" else None) for x in (*P["facts"], "Small orders ship for $1.50"))}</p>
      <p class="paper-own"><a class="btn btn-ghost" href="make.html?type={kind}">{P["own"]}</a></p>
      {B.mlang_picker(P["what"]).replace('<option value="all">All</option>', "")}
    </div>
    <div class="paper-hero-art" aria-hidden="true">{hero}</div>
  </div>
{sets_block(pg, kind, P, sets) if sets else ""}  <section class="tight">
    <div class="wrap">
      <div class="section-head" id="all"><h2>{P["all"]}</h2>
        <label class="search"><span class="visually-hidden">Search</span><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6"/><path d="M13 13l5 5"/></svg><input type="search" id="paper-q" placeholder="Search" autocomplete="off"></label></div>
{pack_size(t) if kind == "sticker" else ""}
      <div class="chips paper-chips{" chips-all" if kind == "card" else ""}" role="group" aria-label="Themes"><button type="button" class="chip" data-paper-theme="" aria-pressed="true">All</button>{chips}</div>
{grid}
      <p class="paper-none" id="paper-none" hidden>Nothing with that name yet.</p>
      <div class="see-all"><button type="button" class="btn btn-ghost" id="paper-more">Show more</button></div>
    </div>
  </section>
</main>{tray(t) if kind == "sticker" else strip(kind, t)}
<dialog class="paper-dlg" id="paper-dlg" aria-label="See it larger"><button type="button" class="paper-x" data-paper-close aria-label="Close">×</button><div class="paper-sides" id="paper-sides"></div></dialog>
{B.footer(pg)}"""
    B.write(P["file"], B.head(pg, P["title"], P["desc"], P["file"]) + body + B.chrome_end(pg, ("paper.js",)))
    print(f"{P['file']}: {len(rows)} pieces, {sum(1 for v in sets.values() if v['lang'] == 'en')} sets")


OWN = {"bookmark": "Personalized bookmark", "sticker": "personalized stickers", "sticker-big": "personalized large stickers", "sticker-xl": "personalized extra large stickers", "card": "Personalized card"}
MAKE_TABS = [("bookmark", "Bookmarks"), ("sticker", "Stickers"), ("card", "Cards")]


OWN_PICKS = {   # personalize.html: examples already with a name, a phrase or a photo (assets/occasions/paper-own-<kind>-<design>.webp); a tap opens that art in make.html
    "bookmark": ["mpl-sleepy-cats", "photo-birthday-blush", "mpl-peonies", "one-more-chapter", "mpl-dino-reader", "mpl-lavender", "mpl-sunset-sail", "mpl-teacup"],
    "sticker": ["adl-honeybees", "photo-mom-coral", "adl-school", "adl-wedding", "adl-dinos", "adl-spices", "adl-baby", "adl-bookplate"],
    "card": ["birthday-daisies", "photo-wedding-eucalyptus", "cozy-cat", "birthday-fox", "thank-you-sage", "photo-baby-stars", "love-burgundy", "new-home-olive"]}
OWN_ROWS = [("bookmark", "Bookmarks with your words", "A name, a phrase or a photo, laminated and printed on both sides."),
            ("sticker", "Stickers with your name", "In three sizes, for jars, laptops, school things and packages."),
            ("card", "Cards with your words or your photo", "You write the front, and the inside too if you like. White envelope included.")]


def own_pic(pg, k, d):
    return f'<img src="{pg.p}assets/occasions/paper-own-{k}-{d}.webp" alt="" width="{DIM[k][0]}" height="{DIM[k][1]}" loading="lazy" decoding="async">'


HUB_SIZE = {"magnet": "2 × 2 in", "bookmark": "2 × 7 in", "sticker": "2, 3 or 4 in", "card": "5 × 7 in"}
DIM = {"bookmark": (300, 1050), "sticker": (420, 420), "card": (460, 644)}


def own_hub(b, pg, magnet_price):
    """personalize.html opens with the four things they can make theirs (Thiago, 31 Dec 2026), then a row of examples of each."""
    global B
    B = b
    each = lambda p: f'<b class="deal"><span>{money(p)}</span> <span>each</span></b>'
    pack = CAT["types"]["sticker"]["packs"][0]
    top = [("magnet", "#designs", f'<img src="{pg.p}assets/occasions/p-family-2.webp" alt="" width="360" height="360" decoding="async"><img src="{pg.p}assets/occasions/p-pets-1.webp" alt="" width="360" height="360" decoding="async">', "Magnets", each(magnet_price))]
    for k, name in MAKE_TABS:
        top.append((k, f"make.html?type={k}", "".join(own_pic(pg, k, d).replace(' loading="lazy"', "") for d in OWN_PICKS[k][:2]), name,
                    f'<b class="deal">{pack[0]} for {money(pack[1])}</b>' if k == "sticker" else each(CAT["types"][k]["price"])))
    lis = "\n".join(f'      <li><a class="own own-{k}" href="{h}"><span class="own-art" aria-hidden="true">{art}</span><strong>{n}</strong><span class="own-size">{HUB_SIZE[k]}</span>{pr}</a></li>' for k, h, art, n, pr in top)
    rows = "\n".join(f"""      <section class="own-row" id="own-{k}"><div class="cat-head"><div><h2>{h}</h2><p>{line}</p></div><a class="cat-all" href="make.html?type={k}">See all</a></div>
      <ul class="own-strip strip-{k}">{"".join(f'<li><a href="make.html?type={k}&amp;design={d}"><span class="own-piece">{own_pic(pg, k, d)}</span><span class="own-go">Make it yours →</span></a></li>' for d in OWN_PICKS[k])}</ul></section>""" for k, h, line in OWN_ROWS)
    return (f"""    <ul class="own-grid" aria-label="What to personalize">
{lis}
    </ul>""", f"""  <section class="tight" id="own">
    <div class="wrap">
{rows}
    </div>
  </section>""")


def make_tabs(kind=None):
    """Which product to make yours: links on personalize.html (the magnets), buttons on make.html."""
    if kind is None:
        return '<nav class="mk-tabs" aria-label="What to personalize"><a href="personalize.html" aria-current="page">Magnets</a>' + "".join(f'<a href="make.html?type={k}">{n}</a>' for k, n in MAKE_TABS) + "</nav>"
    return ('<div class="mk-tabs" role="group" aria-label="What to personalize"><a href="personalize.html">Magnets</a>'
            + "".join(f'<button type="button" data-kind-tab="{k}" aria-pressed="{str(k == kind).lower()}">{n}</button>' for k, n in MAKE_TABS) + "</div>")


def bases_mixed():
    """The blanks of each product, one of each theme in turn, so the first screen shows a little of everything."""
    out = {}
    for k, ls in BASES.items():
        g = {}
        for b in ls:
            if k == "card" and b["g"] != "Your photo":
                b = {**b, "g": dict(THEMES["card"])[card_cat(b["s"], "faith" if b["g"] == "Faith" else "")]}
            g.setdefault(b["g"], []).append(b)
        first = {"bookmark": "one-more-chapter", "card": "birthday-daisies"}.get(k)
        for v in g.values():   # the paintings made for this first
            v.sort(key=lambda b: not b["s"].startswith(("mpl-", "adl-")))
        out[k] = sorted(mixed(list(g.values())), key=lambda b: b["s"] != first)
    return out


MAKE_V = "84"   # make.js and make.css change on their own: the other pages stay as they are


def make():
    """make.html: the customer's own bookmark, sticker or card, on our art (assets/make.js, tools/papel/bases.py)."""
    pg, T = B.Page(""), CAT["types"]
    price = {k: {"name": T[k]["name"], "own": o, "size": T[k]["size"], "price": T[k]["price"], **({"packs": T[k]["packs"]} if T[k].get("packs") else {"deals": T[k]["deals"]})} for k, o in OWN.items()}
    fonts = "".join(f'<button type="button" class="mk-b" data-font="{k}" aria-pressed="false" style="font-family:mk-{k if k != "play" else "play"},serif{";font-style:italic" if k == "play" else ""}" translate="no">{n}</button>' for k, n in (("play", "Abc"), ("cav", "Abc"), ("dm", "Abc"), ("jos", "Abc")))
    dots = "".join(f'<button type="button" class="mk-b mk-dot" data-color="{c}" aria-pressed="false" aria-label="{n}" style="background:{c}"></button>' for c, n in (("#ffffff", "White"), ("#2b2118", "Dark brown"), ("#c98a1b", "Gold"), ("#1f3a5f", "Navy"), ("#7a1f2b", "Burgundy"), ("#2f5d43", "Green")))
    msgs = "".join(f'<span data-msg="{k}">{t}</span>' for k, t in (("words", "Write a name or a phrase first."), ("photo", "Add your photo first."), ("wait", "Saving your design…"), ("failed", "It didn’t go through. Check your connection and try again."),
        ("yours", "Your photo here"), ("here", "Your words here"), ("small", "This photo is small and may print a little soft."), ("unreadable", "We couldn’t open this photo. Try a JPG or PNG.")))
    arrows = "".join(f'<button type="button" class="mk-b" data-move="{m}" aria-label="{n}">{a}</button>' for m, n, a in (("-1,0", "Move left", "←"), ("0,-1", "Move up", "↑"), ("0,1", "Move down", "↓"), ("1,0", "Move right", "→")))
    body = f"""{B.header(pg, "personalize")}
<main id="main">
  <div class="wrap page-head">
    <ol class="crumbs"><li><a href="index.html">Home</a></li><li><a href="personalize.html">Personalize</a></li><li aria-current="page">Make it yours</li></ol>
    <h1>Make it yours</h1>
    <p class="lede">Pick the art, write your words or add a photo, and see it right away. Same price as the ready-made ones.</p>
  </div>
  <div class="wrap" data-make data-price="{B.E(json.dumps(price, ensure_ascii=False))}">
    {make_tabs("bookmark")}
    <div class="mk">
      <div class="mk-view"><canvas width="10" height="10" role="img" aria-label="Your design"></canvas>
        <div class="mk-side" hidden><button type="button" class="mk-b" data-side="front" aria-pressed="true">Front</button><button type="button" class="mk-b" data-side="inside" aria-pressed="false">Inside</button></div>
        <span class="mk-size"></span></div>
      <div class="mk-form">
        <fieldset><legend>1. What goes on it</legend>
          <div class="mk-mode" role="group" aria-label="What goes on it"><button type="button" class="mk-b" data-mode="art" aria-pressed="true"><b>Our art</b><small>plus your words</small></button><button type="button" class="mk-b" data-mode="photo" aria-pressed="false"><b>Your photo</b><small>plus your words</small></button></div>
          <div data-for="photo" hidden>
            <label class="mk-file btn btn-honey"><span data-file-label>Choose your photo</span><input type="file" name="photo" accept="image/*"></label>
            <div class="mk-tools" data-for="tools" hidden><label>Zoom<input type="range" name="zoom" min="1" max="3" step="0.02" value="1"></label><div class="mk-row">{arrows}</div><small>You can also drag the photo with your finger.</small></div>
          </div></fieldset>
        <fieldset><legend data-art-legend>2. Pick the art</legend>
          <div class="mk-chips" role="group" aria-label="Themes"></div>
          <div class="mk-art" role="group" aria-label="Pick the art"></div>
          <button type="button" class="btn btn-ghost" data-mk-more hidden>Show more</button></fieldset>
        <fieldset><legend>3. Your words</legend>
          <label>Name or phrase<textarea name="words" rows="2" maxlength="90" dir="auto"></textarea></label>
          <label>Small line, if you want one<input type="text" name="line" maxlength="50" dir="auto" autocomplete="off"></label>
          <div class="mk-row" role="group" aria-label="Lettering">{fonts}</div>
          <div class="mk-row" role="group" aria-label="Color of the words"><button type="button" class="mk-b" data-color="" aria-pressed="true">Matching color</button>{dots}</div>
        </fieldset>
        <fieldset data-for="inside" hidden><legend>4. Inside the card</legend>
          <label>Your message<textarea name="inside" rows="4" maxlength="300" dir="auto"></textarea></label><small>Leave it empty to write it by hand.</small></fieldset>
        <fieldset data-for="size" hidden><legend>4. Size</legend><div class="mk-row mk-sizes">{"".join(f'<button type="button" class="mk-b size-b" data-sz="{k}" aria-pressed="{str(i == 3).lower()}"><i class="sq sq{i}" aria-hidden="true"></i><b>{n}</b> <span>{T[k]["size"]}</span></button>' for i, k, n in SIZES)}</div></fieldset>
        <fieldset><legend>How many</legend><div class="mk-many" role="group" aria-label="How many"></div><small>All the same: party favors, weddings, gifts for the whole class, your little business.</small></fieldset>
        <div class="mk-buy">
          <p class="mk-price"><strong data-mk-price></strong> <span class="mk-each" data-mk-each></span></p>
          <button type="button" class="btn btn-honey" data-mk-buy>Add to cart</button>
          <p class="mk-msg" role="status" aria-live="polite"></p>
          <p class="mk-note" style="margin:0">It prints just like the picture you see here, so check the spelling.</p>
        </div>
      </div>
    </div>
    <div hidden>{msgs}</div>
  </div>
</main>
<script type="application/json" id="mk-data">{json.dumps(bases_mixed(), separators=(",", ":"))}</script>
{B.footer(pg)}"""
    head = B.head(pg, "Personalized bookmarks, stickers and cards", "Put a name, a phrase or your photo on a bookmark, a sticker or a folded card. Pick the art, see it right away. Same price as the ready-made ones.", "make.html")
    B.write("make.html", head.replace("</head>", f'<link rel="stylesheet" href="assets/make.css?v={MAKE_V}">\n</head>', 1) + body + B.chrome_end(pg, ("make.js",)).replace(f"make.js?v={B.VERSION}", f"make.js?v={MAKE_V}"))


def build(b):
    global B
    B = b
    make()
    import gzip
    designs = json.loads((ROOT / "functions" / "catalog.json").read_text(encoding="utf-8"))["designs"]
    printable = {k[len("assets/print/"):-4] for k in json.load(gzip.open(ROOT / "tools" / "r2" / "manifest.json.gz")) if k.startswith("assets/print/")}
    for kind in PAGES:
        page(kind, designs, printable)
    faith(designs)


# ---------------------------------------------------------------- faith.html
FAITHS = [("christian", "Christian"), ("jewish", "Jewish"), ("islamic", "Islamic"), ("hindu", "Hindu"), ("buddhist", "Buddhist"), ("sikh", "Sikh"),
          ("umbanda-candomble", "Umbanda and Candomblé"), ("bahai", "Bahá’í"), ("taoist", "Taoist"), ("spiritist", "Spiritist")]
# The holy days: "MM-DD" comes back every year; a full date is a moving one. Moving dates are written year by year (2027 checked on
# 30 Dec 2026 with the Hebrew, Umm al-Qura and Chinese calendars and university interfaith calendars): add 2028 before the end of 2027.
DAYS = [("01-15", "Guru Gobind Singh’s birthday", "sikh", "khalsa-fateh"), ("01-20", "Oxóssi’s day", "umbanda-candomble", "oke-aro-oxossi"),
        ("02-02", "Iemanjá’s day", "umbanda-candomble", "odoya-iemanja"), ("2027-02-06", "Lunar New Year", "taoist", "blessings"),
        ("2027-02-08", "Ramadan begins", "islamic", "ramadan-kareem"), ("2027-03-06", "Maha Shivaratri", "hindu", "om"),
        ("2027-03-09", "Eid al-Fitr", "islamic", "eid-mubarak"), ("03-21", "Naw-Rúz", "bahai", "happy-naw-ruz"), ("2027-03-22", "Holi", "hindu", "happy-holi"),
        ("2027-03-23", "Purim", "jewish", "lchaim"), ("2027-03-28", "Easter", "christian", "the-joy-of-the-lord"), ("04-14", "Vaisakhi", "sikh", "happy-vaisakhi"),
        ("04-18", "The Spirits’ Book day", "spiritist", "unshakable-faith"), ("04-21", "Ridván begins", "bahai", "happy-ridvan"), ("2027-04-22", "Passover", "jewish", "shalom"),
        ("04-23", "Ogum’s day", "umbanda-candomble", "ogunhe-ogum"), ("2027-05-16", "Eid al-Adha", "islamic", "eid-mubarak"), ("2027-05-20", "Vesak", "buddhist", "happy-vesak"),
        ("07-26", "Nanã’s day", "umbanda-candomble", "saluba-nana"), ("08-16", "Obaluaê’s day", "umbanda-candomble", "atoto-obaluae"),
        ("2027-08-25", "Krishna Janmashtami", "hindu", "jai-shri-krishna"), ("2027-09-04", "Ganesh Chaturthi", "hindu", "shubh-labh"), ("2027-09-15", "Mid-Autumn Festival", "taoist", "harmony"),
        ("09-27", "Ibeji’s day", "umbanda-candomble", "ibeji"), ("09-30", "Xangô’s day", "umbanda-candomble", "kao-kabecile-xango"), ("2027-10-02", "Rosh Hashanah", "jewish", "shanah-tovah"),
        ("10-03", "Allan Kardec’s birthday", "spiritist", "without-charity"), ("2027-10-29", "Diwali", "hindu", "happy-diwali"), ("2027-11-14", "Guru Nanak’s birthday", "sikh", "happy-gurpurab"),
        ("12-04", "Iansã’s day", "umbanda-candomble", "eparrei-iansa"), ("12-08", "Bodhi Day", "buddhist", "awaken"), ("12-08", "Oxum’s day", "umbanda-candomble", "ora-ye-ye-o-oxum"),
        ("12-25", "Christmas", "christian", "god-is-love"), ("2027-12-25", "Hanukkah", "jewish", "happy-hanukkah")]


CARD_FAITH = {"hanukkah": "jewish", "rosh": "jewish", "bar": "jewish", "eid": "islamic", "ramadan": "islamic", "bat": "jewish", "diwali": "hindu", "holi": "hindu", "vaisakhi": "sikh", "vesak": "buddhist", "iemanja": "umbanda-candomble", "naw": "bahai"}   # the other cards of this theme are Christian


def faith(designs):
    """Every Faith painting once: pick a tradition, as a magnet (the stickers come in packs). The cards and the bookmarks have their own art."""
    pg, t = B.Page(""), CAT["types"]
    title = lambda d: design_title(designs, d)
    groups, names = [], dict(FAITHS)
    for f, _ in FAITHS:
        groups.append([(f"faith-{f}/{s}", f) for s in B.BY_SLUG[f"faith-{f}"]["order"] if not s.endswith(tuple("-" + k for k in LANGS))])
    rows, data, lis = mixed(groups), {}, []
    kinds = [("magnet", "Magnet", "2 × 2 in", B.PRICE, B.BUNDLE)] + [(k, t[k]["name"], t[k]["size"], t[k]["price"], (t[k]["bundle"]["size"], t[k]["bundle"]["price"])) for k in ("card", "bookmark")]
    for i, (d, f) in enumerate(rows):
        data[d] = {k: title(f"{d}-{k}") for k in LANGS if f"{d}-{k}" in designs}
        search = " ".join([title(d), *data[d].values(), names[f], d.replace("-", " ").replace("/", " ")]).lower()
        lis.append(f"""<li class="product paper faith-one" id="{d.split("/")[1] if f == "christian" else f + "-" + d.split("/")[1]}" data-of="art" data-theme="{f}" data-base="{d}" data-search="{B.E(search)}"{" hidden" if i >= FIRST else ""}>
  <button type="button" class="paper-art" data-faith-view aria-label="See it larger"><img src="{pg.p}assets/art/{d}.webp" width="600" height="600" alt="" loading="lazy" decoding="async"></button>
  <div class="product-info"><h3 translate="no">{B.E(title(d))}</h3><p class="col">{B.E(names[f])}</p><p class="price">{money(B.PRICE)}</p></div>
  <button type="button" class="btn btn-small" data-add="{d}" data-name="{B.E(title(d))}" data-collection="{B.E(B.BY_SLUG[f"faith-{f}"]["name"])}" data-href="faith.html">Add to cart</button>
</li>""")
    for b, th, ti, ls in [r for r in pieces("bookmark", designs, ()) if r[1] == "faith"]:
        f = "sikh" if b == "waheguru" else "christian"
        data[f"bookmark/{b}"] = ls
        lis.append(card(pg, "bookmark", b, f, ti, ls, hide=True).replace('data-theme="', 'data-of="bookmark" data-theme="', 1).replace(f'data-paper-view="bookmark/{b}"', "data-faith-view"))
    for b, th, ti, ls in [r for r in pieces("card", designs, ()) if r[1] == "faith"]:
        data[f"card/{b}"] = ls
        lis.append(card(pg, "card", b, CARD_FAITH.get(b.split("-")[0], "christian"), ti, ls, hide=True).replace('data-theme="', 'data-of="card" data-theme="', 1).replace(f'data-paper-view="card/{b}"', "data-faith-view"))
    B.write("assets/paper-faith.json", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    take = "".join(f'<button type="button" class="take" data-take="{k}" data-kind="{n}" data-size="{sz}" data-price="{p}" aria-pressed="{"true" if k == "magnet" else "false"}"><b>{n}</b><small>{money(p)} · <span>{b[0]} for ${b[1]}</span></small></button>' for k, n, sz, p, b in kinds) + '<a class="take" href="stickers.html"><b>Sticker packs</b><small>from $12</small></a>'
    chips = "".join(f'<button type="button" class="chip" data-faith="{f}" aria-pressed="false">{B.E(n)}</button>' for f, n in FAITHS)
    days = "\n".join(f"""        <li data-day="{d}" hidden><a href="#{s if f == "christian" else f + "-" + s}" data-goto="faith-{f}/{s}" data-f="{f}"><img src="{pg.p}assets/art/faith-{f}/{s}.webp" width="600" height="600" alt="" loading="lazy" decoding="async">
          <span><time></time><b>{B.E(n)}</b><small>{B.E(names[f])}</small></span></a></li>""" for d, n, f, s in DAYS)
    for _, _, f, s in DAYS:
        assert f"faith-{f}/{s}" in designs, (f, s)
    row = "\n".join(piece(pg, k, x, designs) for k, x in SAINTS)
    body = f"""{B.header(pg, "faith")}
<main id="main" class="faith-page">
  <div class="wrap page-head">
    <ol class="crumbs"><li><a href="index.html">Home</a></li><li aria-current="page">Faith</li></ol>
    <h1>Faith</h1>
    <p class="lede">Blessings, sacred words and holy days from ten traditions, as magnets, bookmarks, cards and stickers.</p>
    {B.mlang_picker("piece").replace('<option value="all">All</option>', "")}
  </div>
  <section class="tight" id="gifts">
    <div class="wrap">
      <div class="section-head"><h2>Little gifts of faith</h2><p>Bookmarks, cards and stickers, with the words in your language.</p></div>
      <ul class="products lit saints-row">
{row}
      </ul>
    </div>
  </section>
  <section class="tight faith-days" id="days" hidden>
    <div class="wrap">
      <div class="section-head"><h2>Holy days coming up</h2></div>
      <ul class="day-row">
{days}
      </ul>
      <p class="day-note">Some days begin the evening before, and some change with the moon or the community.</p>
    </div>
  </section>
  <section class="tight">
    <div class="wrap">
      <div class="takes" role="group" aria-label="Take it as">{take}</div>
      <div class="chips paper-chips" role="group" aria-label="Traditions"><button type="button" class="chip" data-faith="" aria-pressed="true">All</button>{chips}</div>
      <label class="search faith-q"><span class="visually-hidden">Search</span><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6"/><path d="M13 13l5 5"/></svg><input type="search" id="faith-q" placeholder="Search" autocomplete="off"></label>
      <ul class="products paper-grid grid-sticker" id="faith-grid">
{chr(10).join(lis)}
      </ul>
      <p class="paper-none" id="faith-none" hidden>Nothing with that name yet.</p>
      <div class="see-all"><button type="button" class="btn btn-ghost" id="faith-more">Show more</button></div>
    </div>
  </section>
</main>
<dialog class="paper-dlg" id="paper-dlg" aria-label="See it larger"><button type="button" class="paper-x" data-paper-close aria-label="Close">×</button><div class="paper-sides" id="paper-sides"></div></dialog>
{B.footer(pg)}"""
    B.write("faith.html", B.head(pg, "Faith gifts: magnets, stickers, cards and bookmarks", "Blessings, sacred words and holy days from ten traditions, in 10 languages. Magnets, stickers, cards and bookmarks.", "faith.html") + body + B.chrome_end(pg, ("paper.js", "faith.js")))
    print(f"faith.html: {len(rows)} paintings, {len(DAYS)} holy days")


# ---------------------------------------------------------------- the home page
def doors(b, pg):
    """The eight ways into the shop: four products, faith, the funny cards, and the two ways to make one yours."""
    global B
    B = b
    fan = lambda ps: "".join(f'<span class="m">{pic(pg, p)}</span>' for p in ps)
    mags = "".join(f'<span class="m">{pg.svg(c, s, cls="fan-svg")}</span>' for c, s in b.FEATURED[:3])
    photos = "".join(f'<span class="m">{b.showcase_img(pg, o, n, lazy=False)}</span>' for o, n in (("pets", 3), ("wedding", 1), ("baby", 1)))
    own = "".join(f'<span class="m"><img src="{pg.p}assets/occasions/{sl}.webp" alt="" width="360" height="360" loading="lazy" decoding="async"></span>' for sl in ("p-family-2", "p-pets-1", "p-baby-2"))
    ds = [("designs", "shop.html", mags, "Magnets", "Places, seasons, pets, great paintings and kind words. $5 each, 3 for $12.", "Shop magnets"),
          ("bookmarks", "bookmarks.html", fan(["bookmark/one-more-chapter", "bookmark/bloom", "bookmark/new-york", "bookmark/this-too-shall-pass"]), "Bookmarks", "Laminated, printed on both sides, with room for the books you loved. $4.50 each, 3 for $11.", "Shop bookmarks"),
          ("stickers", "stickers.html", fan(["sticker/furry-friends/walk-time-painted", "sticker/world/santorini-poster", "sticker/night-sky/to-the-moon-and-back"]), "Stickers", "Pick each one from all our designs: packs of 6, 12 or 20, from $9.", "Shop stickers"),
          ("cards", "cards.html", fan(["card/cozy-cat", "card/birthday-marigold"]), "Cards", "5 × 7 in, a few words and room to write inside, white envelope included. $4.99 each, 3 for $12.", "Shop cards"),
          ("faith", "faith.html", fan(["bookmark/saint-francis", "card/hanukkah-menorah", "bookmark/faith-hope-love"]), "Faith", "Blessings, sacred words and holy days from ten traditions: magnets, bookmarks, cards and stickers.", "Shop faith"),
          ("funny", "cards.html?theme=funny", fan(["card/funny-cake-crash", "card/funny-proud-llama"]), "Funny cards", "For the friend who laughs at everything. $4.99 each, 3 for $12.", "Shop funny cards"),
          ("photos", "photo-magnets.html", photos, "Your photos", "Magnets from your pictures: upload, move and zoom each photo. Any number from 1 to 100, from $4.", "Make photo magnets"),
          ("personalize", "personalize.html", own, "Personalize", "Magnets, bookmarks, stickers and cards with your name, your words or your photo.", "Make yours")]
    lis = "\n".join(f"""        <li><a class="col-card door door-{k}" href="{pg.p}{href}">
          <div class="fan" aria-hidden="true">{f}</div>
          <div class="col-body"><h2>{h}</h2><p>{p}</p><span class="btn">{btn}</span></div>
        </a></li>""" for k, href, f, h, p, btn in ds)
    return f"""  <section class="tight doors" id="everything" aria-label="Everything in the shop">
    <div class="wrap">
      <ul class="door-grid door-six door-eight">
{lis}
      </ul>
{b.biz_row(pg)}
    </div>
  </section>"""


WAYS = {   # cards, bookmarks and stickers on the pages for businesses, weddings, parties and graduations: (title, line, what make.html opens with)
    "business": [("card", "Thank-you cards", "A thank-you inside every order, with your logo on the front.", "start=photo"), ("bookmark", "Bookmarks with your logo", "For bookshops, cafés, studios and book clubs.", "start=photo"),
                 ("sticker", "Stickers for your packages", "To close bags and boxes with your name on them.", "start=photo")],
    "weddings": [("card", "Thank-you cards", "With your names or your photo, and room to write a few words.", "design=wedding-eucalyptus"), ("bookmark", "Bookmark favors", "Your names and the date, one for every guest.", "design=leaf-wedding-eucalyptus"),
                 ("sticker", "Favor stickers", "For jars, boxes and envelopes.", "design=adl-wedding")],
    "parties": [("card", "Thank-you cards", "For everyone who came, with a photo from the day.", "start=photo"), ("bookmark", "Bookmark favors", "A name on each one: kids take it home and keep it.", "design=mpl-dino-reader"),
                ("sticker", "Stickers for the party", "For bags, bottles and boxes.", "design=adl-balloons")],
    "graduation": [("card", "Graduation cards", "Announce it or say thank you, with the graduate’s photo.", "start=photo"), ("bookmark", "Class bookmarks", "The class and the year, for classmates and teachers.", "design=leaf-birthday-night"),
                   ("sticker", "Stickers for the party", "For bags, bottles and boxes.", "design=wreath-birthday-night")],
}


def ways(b, pg, page):
    """'Also as cards, bookmarks and stickers', right after the magnet designs."""
    global B
    B = b
    if page not in WAYS:
        return ""
    lis = "\n".join(f"""        <li class="way" id="way-{k}"><a class="way-art way-{k}" href="make.html?type={k}&amp;{q}" tabindex="-1" aria-hidden="true"><img src="{pg.p}assets/occasions/paper-{page}-{k}.webp" alt="" loading="lazy" decoding="async"></a>
          <div class="way-txt"><h3>{h}</h3><p>{line}</p><p class="way-deals">{"" if CAT["types"][k].get("packs") else f'<b class="deal"><span>{money(CAT["types"][k]["price"])}</span> <span>each</span></b> '}{deals(CAT["types"][k])}</p>
          <a class="btn btn-small" href="make.html?type={k}&amp;{q}">Make {PAGES[k]["key"]}s</a></div></li>""" for k, h, line, q in WAYS[page])
    return f"""

  <section class="tight" id="paper">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">New on paper</p><h2>Also as cards, bookmarks and stickers</h2></div><p>Your logo, your names or your photo. Make it in a minute and see it before you buy.</p></div>
      <ul class="ways">
{lis}
      </ul>
      <p class="ways-more"><strong>Need more than that?</strong> <a href="#request">Tell us how many and we send you a price.</a></p>
    </div>
  </section>"""


MIX = [("magnet", "places/san-francisco-poster"), ("bookmark", "wild-and-free"), ("sticker-pack", ["furry-friends/walk-time-painted", "places/new-york-poster", "_paper/sticker/cute-love-06", "wise-words/choose-joy-painted"]), ("card", "funny-not-me-dog"),
       ("bookmark", "savannah"), ("magnet", "kitchen-words/but-first-coffee-classic"), ("card", "love-burgundy")]


SAINTS = [("bookmark", "saint-francis"), ("card", "hanukkah-menorah"), ("bookmark", "faith-hope-love"), ("card", "eid-crescent"), ("bookmark", "saint-therese"), ("card", "diwali-diyas"),
          ("bookmark", "the-lord-is-my-shepherd"), ("sticker-pack", ["_paper/sticker/saint-joseph", "_paper/sticker/cute-faith-03", "_paper/sticker/saint-aparecida", "_paper/sticker/cute-faith-06"]), ("bookmark", "saint-aparecida"), ("card", "saint-joseph")]   # the first row of faith.html



def piece(pg, kind, x, designs):
    """One product of any kind, always saying what it is: magnet, bookmark, card or stickers (home page, seasons, saints)."""
    b = B
    if kind == "magnet":
        c, s = x.split("/")
        return b.lit(b.product(pg, b.BY_SLUG[c], s), c).replace('<p class="col">', '<p class="col"><span>Magnet</span> · ', 1)
    if kind == "sticker-pack":
        th = "?theme=faith" if "saint" in x[0] else ""
        return f"""<li class="product mix mix-pack">
  <a class="product-art" href="{pg.p}stickers.html{th}" aria-label="Pick your own pack"><span class="pack-art">{"".join(f'<img src="{pg.p}assets/art/{q}.webp" width="600" height="600" alt="" loading="lazy" decoding="async">' for q in x)}</span></a>
  <div class="product-info"><h3>Pick your own pack</h3><p class="col"><a href="{pg.p}stickers.html{th}">Stickers</a></p><p class="price">{CAT["types"]["sticker"]["packs"][0][0]} for {money(CAT["types"]["sticker"]["price"])}</p></div>
  <a class="btn btn-small" href="{pg.p}stickers.html{th}">Shop stickers</a>
</li>"""
    pid, t = f"{kind}/{x}", CAT["types"][kind]
    ours = pid in CAT["items"]   # drawn for the paper line, not one of the magnets
    title = CAT["items"][pid]["title"] if ours else design_title(designs, x)
    langs = {v["lang"]: v["title"] for v in CAT["items"].values() if v["type"] == kind and v.get("base") == x and v["lang"] in LANGS} if ours else {k: design_title(designs, f"{x}-{k}") for k in LANGS if f"{x}-{k}" in designs}
    return f"""<li class="product mix mix-{kind}" data-base="{pid}" data-langs="{b.E(json.dumps(langs, ensure_ascii=False, separators=(",", ":")))}" style="--tint:{b.tint(x.split("/")[0])}">
  <a class="product-art" href="{pg.p}{PAGES[kind]["file"]}" aria-label="{b.E(title)}">{pic(pg, pid)}</a>
  <div class="product-info"><h3 translate="no">{b.E(title)}</h3><p class="col"><a href="{pg.p}{PAGES[kind]["file"]}">{t["name"]}</a></p><p class="price">{money(t["price"])}</p></div>
  {button(pid, kind, title, t["price"])}
</li>"""


def pieces_row(b, pg, items):
    global B
    B = b
    designs = json.loads((ROOT / "functions" / "catalog.json").read_text(encoding="utf-8"))["designs"]
    return "\n".join(piece(pg, k, x, designs) for k, x in items)


def mix(b, pg):
    """'A little of everything': favorites of every kind, one next to the other, each with its Add to cart."""
    return pieces_row(b, pg, MIX)
