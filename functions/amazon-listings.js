"use strict";
/* The design collections on Amazon (Little Hive House, Amazon Handmade, amazon.com), as close to the website as
   possible (owners, Dec 2026). One parent listing per collection and one child per design ("Style"), like the site's
   collections and TikTok's products. The SKUs are the same as Etsy's and TikTok's: "<collection>-<n>" for a design
   (n counted the same way: for Faith, phrase * languages + language + 1), "<collection>" for the parent, so an order
   finds its design anywhere.
   - Price: the site's price plus about 20% (Amazon keeps 15% of every sale), ending in .99: $5 -> $5.99.
   - Titles: 75 characters at most (Amazon Handmade's limit).
   - Photos: the main one is the design's own art on white (amazonImage in index.js draws it from the 1200 px print
     file: Amazon wants the product alone on pure white); then the collection's square photos made for TikTok
     (tiktok/img/<collection>/<n>.jpg: the site's look, the actual size, good to know). Never the photos of the
     owners making magnets: those were only for the brand approval.
   - No barcode: the brand's GTIN exemption (asked on 4 Dec 2026, case 24061590541).
   - Faith: on Amazon in English, Spanish and Portuguese only (the US store's buyers), not all ten languages.
   Before anything goes on sale, "check" sends every listing to Amazon in VALIDATION_PREVIEW mode: Amazon says what
   it would refuse, nothing is created. amazon/listings remembers each collection: state, issues, ASINs. */

const { fail, siteUrl, nowIso, REGION } = require("./config");
const deps = require("./deps");
const A = () => require("./amazon")._internal;

const AMAZON = {
  markup: 1.2,                // the site's price + ~20%: Amazon's 15% referral fee
  stock: 99,                  // made to order
  leadDays: 2,                // ships in 1 to 2 business days, like the site
  productType: "DECORATIVE_MAGNET",
  faithLanguages: ["English", "Spanish", "Portuguese"],
  // 6 Dec 2026: the phrase collections also in Spanish and Portuguese (Thiago: "só as coleções de frases"). The English
  // listing keeps its SKU (fall-1); the others are fall-1-es and fall-1-pt, beside it in the same family.
  phraseCollections: ["fall", "halloween", "christmas", "holidays", "summer", "bee-kind", "furry-friends", "kitchen-words", "bumper-stickers", "home-notes"],
  phraseLanguages: [["es", "Spanish", "Español"], ["pt", "Portuguese", "Português"]],
  titleMax: 75,
  // one magnet in its sleeve, in a kraft A7 envelope with the cards
  weightLb: 0.15,
  pkg: { length: 7, width: 5, height: 1 },
};

const LISTINGS = () => require("./etsy-listings.json").listings.filter((l) => l.kind === "design" && !require("./store-off").isOff(l));
const CATALOG = () => require("./catalog.json");
const col = () => deps.db().collection("amazon");

/** $5 -> 5.99: the site's price plus ~20%, up to the next dollar, minus a cent. */
function price(site) {
  const up = Math.round(Number(site) * AMAZON.markup * 100) / 100;
  return Math.max(0.99, Math.ceil(up) - 0.01);
}
const sitePrice = () => Number(CATALOG().designPrice) || 5;

/** "01 Grand Canyon" -> "Grand Canyon". */
const plain = (o) => String(o).replace(/\s*·\s*$/, "").replace(/\s*·\s*/g, " ").replace(/^\s*\d+\s+/, "").replace(/\s+/g, " ").trim();
const optionLabel = (o) => String(o).replace(/\s*·\s*$/, "").replace(/\s+/g, " ").trim();
/* Words Amazon turns down (4 Dec 2026): "Moby-Dick" as a Style ("'dick' is not a valid value"), and "Satnam" in the
   search terms (a trademark there). The Style gets a name Amazon accepts; the tag is left out of the search terms. */
const styleSafe = (s) => String(s).replace(/moby[\s-]*dick/gi, "Moby, the White Whale");
/* 8 Dec 2026: Amazon took down the Winnie-the-Pooh magnet ("trademarked term in the item name") and the account's health
   fell to 194 of 1000 (it must stay at 200 or more). The old stories are free to tell, but these names are also
   companies' trademarks (Disney's films, the Conan Doyle estate, Warner's Oz...) and Amazon matches them in the text.
   Designs with one of them are never sent to Amazon (they stay on the site, Etsy and TikTok) and the words leave the
   texts and search terms. */
const TRADEMARKS = /endless summer|happy camper|good vibes|wicked good|taco tuesday|contigo|kraken|winnie|\bpooh\b|tigger|cinderella|snow white|sleeping beauty|little mermaid|beauty and the beast|rapunzel|aladdin|peter pan|tinker ?bell|pinocchio|jungle book|\balice\b|wonderland|puss in boots|sherlock|wizard of oz|\boz\b|anne of green gables|dracula|frankenstein|gatsby|disney|\bxoxo\b/i;
// 29 Dec 2026: Amazon refused "XOXO" and "Próxima" in the search terms too
const BLOCKED_TAGS = new RegExp(`\\bsatnam\\b|xoxo|pr[oó]xima|${TRADEMARKS.source}`, "i");
/** The text without its sentences that name a trademark. */
function untrademarked(text, fallback) {
  const paras = String(text || "").split(/\n{2,}/).map((p) => p.split(/(?<=[.!?])\s+/).filter((x) => !TRADEMARKS.test(x)).join(" ").trim());
  const out = paras.filter(Boolean).join("\n\n");
  return paras[0] ? out : `${fallback}${out ? `\n\n${out}` : ""}`;
}
const FALLBACK_LEAD = "Little painted scenes from the old stories we love, for book lovers and dreamers.";

/** "Calabaza y canela & TODO LO BUENO · Español" -> "Calabaza y canela & Todo Lo Bueno": a translated design's name
    from the catalog, without the language and without words in capitals (Amazon titles refuse them). */
function translatedName(title, langWord) {
  return String(title || "").replace(new RegExp(`\\s*·\\s*${langWord}\\s*$`), "").replace(/\s+Classic$/i, "")
    .replace(/\p{Lu}{2,}/gu, (w) => w[0] + w.slice(1).toLocaleLowerCase()).replace(/\s+/g, " ").trim();
}

/* The design's whole name, from the catalog (29 Dec 2026). The menus (Etsy's 20 characters) cut the names ("Little Red
   Riding", "The Wonderful"), and on Amazon the cut name was the title: nobody could find it, and a trademark could hide
   in the part that was cut ("The Wonderful" Wizard of Oz). */
function fullName(slug, langName) {
  const t = String((CATALOG().designs[slug] || {}).title || "");
  if (!t) return "";
  return translatedName(t.replace(/\s*·\s*[^·]+$/, (m) => (langName && langName !== "English" ? "" : m)), "").replace(/\s*\(Vintage\)$/i, "").trim();
}
/** A trademark in the cut name or in the whole one ("contigo" is a plain Spanish and Portuguese word: only its own
    title goes without it). */
const named = (name, slug) => TRADEMARKS.test(name) || TRADEMARKS.test(fullName(slug).replace(/contigo/gi, ""));

/** The designs of a collection that go on Amazon, with their SKU number (the same as Etsy's and TikTok's). */
function rows(l) {
  const v = l.variations[0], w = l.variations[1];
  const designs = l.designs || [];
  if (!w) {
    // never on Amazon: a name that is also a trademark (TRADEMARKS) or a design taken off the shop ("retired");
    // every other design, and each of its translations, keeps its own number (r.n), whatever is left out before it
    const base = v.options.map((o, i) => ({ n: i + 1, slug: designs[i], name: plain(o), style: styleSafe(optionLabel(o)) }))
      .filter((r) => !named(r.name, r.slug) && !(l.retired || []).includes(r.n));
    if (!AMAZON.phraseCollections.includes(l.id)) return base;
    const cat = CATALOG().designs;
    const out = [];
    base.forEach((r) => {
      out.push(r);
      for (const [code, langName, word] of AMAZON.phraseLanguages) {
        const slug = r.slug && `${r.slug}-${code}`;
        if (!slug || !cat[slug]) continue;
        const name = translatedName(cat[slug].title, word) || r.name;
        if (TRADEMARKS.test(name)) continue;   // a translation can hit a brand too ("Contigo me derrito", 8 Dec 2026)
        out.push({ n: `${r.n}-${code}`, slug, name, en: r.name, lang: langName,
          style: styleSafe(`${optionLabel(v.options[r.n - 1])}, ${langName}`) });
      }
    });
    return out;
  }
  const out = [];
  v.options.forEach((o, i) => w.options.forEach((lang, j) => {
    if (!AMAZON.faithLanguages.includes(optionLabel(lang))) return;
    const n = i * w.options.length + j + 1;
    out.push({ n, slug: designs[n - 1], name: plain(o), lang: optionLabel(lang), style: styleSafe(`${optionLabel(o)}, ${optionLabel(lang)}`) });
  }));
  return out;
}

/** Fits a title in 75 characters: drops the least important parts first, then cuts at a word. */
function fit(parts) {
  for (let k = parts.length; k >= 1; k--) {
    const t = parts.slice(0, k).join(", ");
    if (t.length <= AMAZON.titleMax) return t;
  }
  return parts[0].slice(0, AMAZON.titleMax).replace(/\s+\S*$/, "");
}
/* Titles (29 Dec 2026): what buyers type, not the same "2x2 Inch Square, Handmade" on every one (the size and the
   handmade part are in the bullets, the facts and Amazon's own Handmade badge). Amazon's rules: 75 characters, none of
   ! $ ? _ { } ^ ¬ ¦, and no word more than twice. The words are in amazon-titles.json. */
const TITLES = () => require("./amazon-titles.json");
const cleanName = (s) => String(s).replace(/(\p{L})¢/gu, "$1c").replace(/’/g, "'").replace(/[!?¡¿"$_{}^¬¦()]/g, "").replace(/\s*:\s*/g, " ").replace(/\.{2,}/g, "").replace(/\s+/g, " ").replace(/^[\s,]+|[\s,]+$/g, "").trim();
/** The name as the title shows it: whole, clean, with the place a buyer would type. */
function titleName(l, r) {
  const f = fullName(r.slug, r.lang);
  const n = cleanName(f && !TRADEMARKS.test(f) ? f : r.name);
  // English names in title case (the Faith verses come in sentence case); no word three times ("Ho Ho Ho": Amazon's rule)
  const seen = {};
  const u = n.split(" ").filter((w) => { const k = w.toLowerCase().replace(/[^\p{L}\p{N}]/gu, ""); seen[k] = (seen[k] || 0) + 1; return !k || seen[k] <= 2; })
    .map((w, i) => (!i || (!(r.lang && r.lang !== "English") && !/^(a|an|and|the|of|for|in|on|to|by|at|but|as|with|or|de|del|do|da|dos|di|du|la|le|el|y|e|ka|ke|po|na|que|no|nicht)$/.test(w)) ? w.charAt(0).toLocaleUpperCase() + w.slice(1) : w))
    .join(" ").replace(/[\s,]+$/, "");
  return TRAVEL.has(l.id) || /places|cities|travel/i.test(l.section || "") ? TITLES().place[u] || u : u;
}
const wordsOf = (t) => t.toLowerCase().split(/[^\p{L}\p{N}'-]+/u).filter((w) => w && !/^(and|the|of|for|in|a|to|de|da|do|e|la|le|el|y|o|os|as|um|uma)$/.test(w));
const addsUp = (t) => { const n = {}; return wordsOf(t).every((w) => (n[w] = (n[w] || 0) + 1) <= 2); };
function childTitle(l, r) {
  const T = TITLES(), name = titleName(l, r);
  const other = r.lang && r.lang !== "English";
  const first = T.first[l.id] || "Kitchen Decor", more = T.more[l.id] || ["Small Gift"];
  const i = (Number(String(r.n).split("-")[0]) || 0) % more.length;
  const gloss = !other && (T.gloss[l.id] || {})[name];
  const parts = [gloss, other ? `${r.lang} ${first}` : first, ...more.slice(i), ...more.slice(0, i), "2x2 Inch"].filter(Boolean);
  const kind = /\bfridge$/i.test(name) ? "Magnet" : "Fridge Magnet";
  let t = `${name} ${kind}`;
  if (t.length > AMAZON.titleMax) t = `${name.slice(0, AMAZON.titleMax - 14).replace(/\s+\S*$/, "").replace(/[\s,]+$/, "")} Fridge Magnet`;
  // at most three after the name, each only if it fits whole
  let k = 0;
  for (const p of parts) {
    const next = `${t}, ${p}`;
    if (k >= 3 || next.length > AMAZON.titleMax || !addsUp(next)) continue;
    t = next; k++;
  }
  // a long verse in another language: at least say the language and that it's a gift
  if (other && !t.includes(r.lang)) for (const p of [`${r.lang} Gift`, r.lang]) {
    const next = `${name} ${kind}, ${p}`;
    if (next.length <= AMAZON.titleMax) return next;
  }
  return t;
}
const parentTitle = (l) => fit([`${l.name} Fridge Magnets`, "2x2 Inch Square", "Handmade"]);

/** The Etsy text, for Amazon: no Etsy menus or messages, no shipping promise (Amazon shows its own and refuses
    them, code 99300), nothing Amazon could take for a claim. */
function description(l) {
  let t = untrademarked(l.description, FALLBACK_LEAD);
  t = t.replace(/ Pick your design in the menu\.[^\n]*/g, "");
  t = t.replace(/ Pick (a|your) phrase[^\n]*/g, "");
  t = t.replace(/ in the two menus\./g, ".");
  t = t.replace(/\n*SHIPPING\n[^\n]*(\n|$)/, "\n");
  // Amazon refuses shipping promises and claims it can't check in a description ("false/promotional claims")
  t = t.replace(/ Your order ships in 1 to 2 business days with USPS tracking\./g, "");
  t = t.replace(/\bhand-painted\b/gi, "painted");
  t = t.replace(/\n*Questions\? Send us a message\.[^\n]*/g, "");
  t = t.replace(/,? and some listing photos are digital mockups of the real magnet/, "");
  t = t.replace(/ Some listing photos are digital mockups of the real magnet\./, "");
  return t.replace(/\n{3,}/g, "\n\n").trim().slice(0, 2000);
}
const firstPara = (l) => untrademarked(l.description, FALLBACK_LEAD).split(/\n{2,}/)[0].replace(/\s+/g, " ").trim();
function bullets(l) {
  return [
    firstPara(l),
    "2 x 2 inch square magnet with square corners, a glossy wipe-clean front and a strong magnet back that holds notes and photos.",
    "Handmade to order by Little Hive House: our own ideas made into art with the help of AI tools, then printed, pressed and packed by hand in our small studio in the USA.",
    "Arrives in a protective sleeve, ready to give: a little gift for a birthday, a housewarming, a teacher or a friend.",
    // 29 Dec 2026: most orders were one magnet and nobody saw the kits (no prices or shipping here: Amazon refuses them)
    `Want more than one? This collection also comes as a set of 3, 7, 10 or 20 magnets, and you choose the designs. Look for "Little Hive House ${l.name.replace(/\s*·\s*/g, " ")} Pick Your Own Set".`,
  ].map((s) => s.slice(0, 700));
}
/** Search words: the Etsy tags, under Amazon's 250 bytes. */
/** One design's own search terms (4 Dec 2026): its name, where it is (amazon-keywords.json), the language for Faith,
    "souvenir" for places, then the collection's tags, each word once, inside Amazon's 249 bytes. */
const KW = () => require("./amazon-keywords.json");
const TRAVEL = new Set(["places", "world", "ink-cities", "city-sketches"]);
function childKeywords(l, r) {
  const seen = new Set(), out = [];
  const add = (text) => {
    for (const w of String(text || "").toLowerCase().replace(/[,.;:!?¡¿&"()]/g, " ").split(/\s+/)) {
      if (!w || seen.has(w) || BLOCKED_TAGS.test(w)) continue;
      if (Buffer.byteLength([...out, w].join(" ")) > 249) return false;
      seen.add(w); out.push(w);
    }
    return true;
  };
  add(cleanName(fullName(r.slug, r.lang) || r.name));
  add(r.name);
  if (r.en) add(r.en);
  add(((TITLES().gloss[l.id] || {})[titleName(l, r)]) || "");
  add((KW().where || {})[r.en || r.name]);
  if (r.lang) add(r.lang);
  if (TRAVEL.has(l.id) || /places|cities|travel/i.test(l.section || "")) add("souvenir travel gift");
  // the collection's tags, minus the ones about another design (a Grand Canyon magnet isn't "new york magnet") or
  // another language (a Portuguese verse isn't "spanish")
  const mine = (r.en || r.name).toLowerCase();
  const others = [...new Set(rows(l).map((x) => (x.en || x.name).toLowerCase()).filter((n) => n.length > 3 && !mine.includes(n) && !n.includes(mine)))];
  const langs = ["english", "spanish", "portuguese"].filter((x) => !r.lang || x !== r.lang.toLowerCase());
  const fits = (t) => {
    const tt = t.toLowerCase();
    if (BLOCKED_TAGS.test(tt)) return false;
    if (others.some((n) => tt.includes(n))) return false;
    if (r.lang && langs.some((x) => tt.includes(x))) return false;
    return true;
  };
  for (const t of (l.tags || []).filter(fits)) if (!add(t)) break;
  return out.join(" ");
}
function keywords(l) {
  let out = "";
  for (const t of (l.tags || []).filter((x) => !BLOCKED_TAGS.test(x))) { const next = out ? `${out} ${t}` : t; if (Buffer.byteLength(next) > 249) break; out = next; }
  return out;
}

/* ---------- photos ---------- */
const imageFn = () => `https://${REGION}-${process.env.GCLOUD_PROJECT || "little-hive-house"}.cloudfunctions.net/amazonImage`;
const PHOTOS = () => require("./tiktok-photos.json");
const photoV = (l) => Math.max(Number(PHOTOS().imagesVersion) || 1, Number(((PHOTOS().versions || {})[l && l.id])) || 0);   // per product too (tiktok-products.js)
/** The design alone on white (amazonImage draws it). */
/* Designs whose main photo Amazon refused as "text, logo or graphic" (8 Dec 2026): shown as a magnet on a table
   instead (amazon-image.js drawProduct). Add a design here when Amazon refuses another one. */
const PRODUCT_LOOK = new Set(["india/masala-dabba"]);
const designImg = (slug) => `${imageFn()}?d=${encodeURIComponent(slug)}&v=${photoV()}${PRODUCT_LOOK.has(slug) ? "&look=product" : ""}`;   // the design's own art: one version for all
/** The collection's square photos: 2 = the collection, then the last two (actual size, good to know). */
/* 8 Dec 2026 (Thiago: "fácil de entender, das pessoas acharem as coisas"): one last photo on every listing, kits and
   packs too, showing the shop's five kinds of magnets (tools/amazon_choose.py; no Brand Store without Brand Registry) */
const CHOOSE_V = 2;   // 2: says to tap the seller name; the brand name opens a search with other shops' things (29 Dec 2026)
const chooseImg = () => `${siteUrl()}/assets/feed/amazon/choose-your-magnets.jpg?v=${CHOOSE_V}`;
/** The collection's designs together, "also as a set" (29 Dec 2026, tools/amazon_set_photo.py): right after the main photo. */
const SET_V = 1;
const setImg = (id) => `${siteUrl()}/assets/feed/amazon/set-${id}.jpg?v=${SET_V}`;
function collectionImgs(l) {
  const n = Math.min(9, Number(PHOTOS().photos[l.id]) || 0);
  if (!n) return [setImg(l.id), chooseImg()];
  const pick = [...new Set([2, n - 1, n].filter((k) => k >= 1 && k <= n))];
  return [setImg(l.id), ...pick.map((k) => `${siteUrl()}/tiktok/img/${l.id}/${k}.jpg?v=${photoV(l)}`), chooseImg()];
}

/* ---------- the listing ---------- */
const MP = () => A().US;
const lang = (value) => [{ value, language_tag: "en_US", marketplace_id: MP() }];
const val = (value) => [{ value, marketplace_id: MP() }];

function common(l) {
  return {
    item_name: null,   // set by each
    brand: lang("Little Hive House"),
    bullet_point: bullets(l).map((value) => ({ value, language_tag: "en_US", marketplace_id: MP() })),
    product_description: lang(description(l)),
    generic_keyword: lang(keywords(l)),
    country_of_origin: val("US"),
    fabric_type: lang("Metal shell, glossy photo paper, clear protective cover, magnet back"),
    supplier_declared_dg_hz_regulation: val("not_applicable"),
    item_type_keyword: val("refrigerator-magnets"),
    handmade_classification: val("hand_designed"),
    supplier_declared_has_product_identifier_exemption: val(true),
    condition_type: val("new_new"),
    batteries_required: val(false),
    variation_theme: [{ name: "STYLE_NAME" }],
  };
}

function parentBody(l) {
  const imgs = collectionImgs(l);
  const hero = rows(l)[0];
  return {
    productType: AMAZON.productType, requirements: "LISTING",
    attributes: {
      ...common(l),
      item_name: lang(parentTitle(l)),
      parentage_level: val("parent"),
      child_parent_sku_relationship: [{ child_relationship_type: "variation", marketplace_id: MP() }],
      ...(hero && hero.slug ? { main_product_image_locator: [{ media_location: designImg(hero.slug), marketplace_id: MP() }] } : {}),
      ...Object.fromEntries(imgs.map((u, i) => [`other_product_image_locator_${i + 1}`, [{ media_location: u, marketplace_id: MP() }]])),
    },
  };
}

function childBody(l, r) {
  const p = price(sitePrice());
  const imgs = collectionImgs(l);
  return {
    productType: AMAZON.productType, requirements: "LISTING",
    attributes: {
      ...common(l),
      item_name: lang(childTitle(l, r)),
      parentage_level: val("child"),
      child_parent_sku_relationship: [{ child_relationship_type: "variation", parent_sku: l.id, marketplace_id: MP() }],
      style: lang(r.style),
      generic_keyword: lang(childKeywords(l, r)),
      model_name: lang(titleName(l, r).slice(0, 160)),
      model_number: val(`${l.id}-${r.n}`),
      part_number: val(`${l.id}-${r.n}`),
      manufacturer: lang("Little Hive House"),
      included_components: lang("1 magnet"),
      material: lang("Metal"),
      color: lang("Multicolor"),
      item_shape: lang("Square"),
      size: lang("2 x 2 Inch"),
      number_of_items: val(1),
      unit_count: [{ value: 1, type: { value: "Count", language_tag: "en_US" }, marketplace_id: MP() }],
      item_package_dimensions: [{
        length: { value: AMAZON.pkg.length, unit: "inches" }, width: { value: AMAZON.pkg.width, unit: "inches" },
        height: { value: AMAZON.pkg.height, unit: "inches" }, marketplace_id: MP(),
      }],
      item_package_weight: [{ value: AMAZON.weightLb, unit: "pounds", marketplace_id: MP() }],
      list_price: [{ currency: "USD", value: p, marketplace_id: MP() }],
      purchasable_offer: [{ currency: "USD", marketplace_id: MP(), our_price: [{ schedule: [{ value_with_tax: p }] }] }],
      fulfillment_availability: [{ fulfillment_channel_code: "DEFAULT", quantity: AMAZON.stock, lead_time_to_ship_max_days: AMAZON.leadDays }],
      merchant_shipping_group: val("legacy-template-id"),
      ...(r.slug ? { main_product_image_locator: [{ media_location: designImg(r.slug), marketplace_id: MP() }] } : {}),
      ...Object.fromEntries(imgs.map((u, i) => [`other_product_image_locator_${i + 1}`, [{ media_location: u, marketplace_id: MP() }]])),
    },
  };
}

/** Every listing of a collection, parent first (Amazon needs the parent before its children). */
function bodies(l) {
  return [{ sku: l.id, parent: true, body: parentBody(l) }, ...rows(l).map((r) => ({ sku: `${l.id}-${r.n}`, n: r.n, body: childBody(l, r) }))];
}

/* ---------- Amazon ---------- */
let pause = (ms) => new Promise((r) => setTimeout(r, ms));
/** Tests skip the waits. */
function setPause(fn) { pause = fn || ((ms) => new Promise((r) => setTimeout(r, ms))); }

/** One listing to Amazon (putListingsItem). preview = VALIDATION_PREVIEW: checked, nothing created. Retries when
    Amazon says to slow down (5 a second). */
async function put(sellerId, sku, body, preview) {
  for (let attempt = 1; ; attempt++) {
    try {
      return await A().call("PUT", `/listings/2021-08-01/items/${encodeURIComponent(sellerId)}/${encodeURIComponent(sku)}`, {
        query: { marketplaceIds: MP(), includedData: "issues", ...(preview ? { mode: "VALIDATION_PREVIEW" } : {}) }, json: body,
      });
    } catch (e) {
      // too fast for Amazon, or the request took too long: try again a little later
      if (attempt >= 4 || !/resource-exhausted|429|throttl|QuotaExceeded|TimeoutError|aborted/i.test(`${e.code} ${e.name} ${e.message}`)) throw e;
      await pause(1500 * attempt);
    }
  }
}

/** Amazon's issues, short and the same each time (the page shows them; errors stop the sale, warnings don't). */
const shortIssues = (list) => (list || []).map((i) => ({
  severity: String(i.severity || "").toUpperCase(), code: String(i.code || ""),
  message: String(i.message || "").replace(/https?:\/\/\S+/g, "(link)").replace(/\s+/g, " ").slice(0, 240), attrs: (i.attributeNames || []).slice(0, 4),
}));

/* "We are reviewing this listing… up to 48 hours" comes as an ERROR but asks nothing: Amazon publishes it after its own
   review (4 Dec 2026: Fall, Christmas and Holidays showed "Needs a fix" for it). It counts as a note, not a problem. */
const isReview = (x) => /reviewing this listing|allow up to 48 hours/i.test(String(x && x.message));
const asNote = (x) => (isReview(x) ? { ...x, severity: "INFO" } : x);
/** Sends a collection's listings to Amazon: preview (check) or for real (publish). The issues are grouped: the same
    problem on 56 designs is shown once, with how many. */
/** The SKUs of a collection's designs that name a trademark (with their Spanish and Portuguese ones). */
function trademarkSkus(l) {
  const v = l.variations[0];
  if (l.variations[1]) return [];
  const cat = CATALOG().designs;
  const out = [];
  v.options.forEach((o, i) => {
    const n = i + 1, slug = (l.designs || [])[i];
    const gone = named(plain(o), slug) || (l.retired || []).includes(n);
    if (gone) out.push(`${l.id}-${n}`);
    if (!AMAZON.phraseCollections.includes(l.id)) return;
    for (const [code, , word] of AMAZON.phraseLanguages) {
      const c = slug && cat[`${slug}-${code}`];
      if (!c) continue;
      if (gone || TRADEMARKS.test(translatedName(c.title, word) || "")) out.push(`${l.id}-${n}-${code}`);
    }
  });
  return out;
}
async function removeTrademarked(sellerId, l) {
  let gone = 0;
  for (const sku of trademarkSkus(l)) {
    try {
      await A().call("DELETE", `/listings/2021-08-01/items/${encodeURIComponent(sellerId)}/${encodeURIComponent(sku)}`, { query: { marketplaceIds: MP() } });
      gone++;
    } catch (e) {
      if (/connected|resource-exhausted/i.test(`${e.code} ${e.message}`)) throw e;   // a SKU that was never there: nothing to do
    }
    await pause(220);
  }
  return gone;
}
/** Deletes from Amazon every listing with a trademarked name, in all collections, and nothing else (8 Dec 2026: the
    owners' "tirar o mais rápido possível" button). */
async function cleanTrademarks() {
  const st = await A().status();
  if (!st.connected) fail("failed-precondition", "Amazon isn't connected yet.");
  const done = (await col().doc("listings").get()).data() || {};
  let removed = 0, skus = 0;
  for (const l of LISTINGS()) {
    const list = trademarkSkus(l);
    if (!list.length) continue;
    skus += list.length;
    removed += await removeTrademarked(st.sellerId, l);
    if (done[l.id]) await col().doc("listings").set({ [l.id]: { ...done[l.id], trademarksRemoved: list.length } }, { merge: true });
  }
  return { skus, removed, at: nowIso() };
}
/** The same cleanup by itself (amazonWatch, every 3 hours), only when the list of trademarked SKUs changed since the last
    time (8 Dec 2026, Thiago: "tira da Amazon os preventivos"). */
async function cleanTrademarksIfNew() {
  const all = LISTINGS().flatMap((l) => trademarkSkus(l)).sort().join(",");
  const ref = col().doc("setup");
  const snap = await ref.get();
  if (snap.exists && snap.data() && snap.data().trademarksCleaned === all) return { skipped: true };
  const r = await cleanTrademarks();
  await ref.set({ trademarksCleaned: all, trademarksCleanedAt: nowIso() }, { merge: true });
  return r;
}
/* 8 Dec 2026: a big collection (Christmas with Spanish and Portuguese: ~190 listings) can take longer than one run of
   the server (9 minutes): it was cut in the middle and started over every time. Now send() can stop at a deadline and
   say where it stopped ({ partial, next, carry }); the queue keeps that and the next run goes on from there. */
async function send(id, { preview, from = 0, deadline = Infinity, carry = null, now = () => Date.now() }) {
  const l = LISTINGS().find((x) => x.id === id);
  if (!l) fail("invalid-argument", "Unknown collection.");
  const st = await A().status();
  if (!st.connected) fail("failed-precondition", "Amazon isn't connected yet.");
  const all = bodies(l);
  const issues = new Map(((carry && carry.issues) || []).map((x) => [`${x.severity}|${x.code}|${x.message}`, { ...x }]));
  let bad = (carry && carry.bad) || 0, sent = (carry && carry.sent) || 0;
  for (let k = from; k < all.length; k++) {
    if (now() >= deadline) return { partial: true, id: l.id, next: k, carry: { issues: [...issues.values()], bad, sent } };
    const it = all[k];
    let r, list;
    try {
      r = await put(st.sellerId, it.sku, it.body, preview);
      list = shortIssues(r && r.issues).map(asNote);
    } catch (e) {
      if (/connected|resource-exhausted/i.test(`${e.code} ${e.message}`)) throw e;
      r = { status: "INVALID" };
      list = shortIssues([{ severity: "ERROR", code: "REQUEST", message: String(e.message || e).replace(/^Amazon: /, "") }]);
    }
    sent++;
    if (String((r && r.status) || "").toUpperCase() === "INVALID" || list.some((x) => x.severity === "ERROR")) bad++;
    for (const x of list) {
      const key = `${x.severity}|${x.code}|${x.message}`;
      const g = issues.get(key) || { ...x, count: 0, example: it.sku };
      g.count++; issues.set(key, g);
    }
    await pause(220);   // under Amazon's 5 a second
  }
  const removed = preview ? 0 : await removeTrademarked(st.sellerId, l);
  const errors = [...issues.values()].filter((x) => x.severity === "ERROR");
  const row = {
    name: l.name, listings: all.length, price: price(sitePrice()), at: nowIso(),
    issues: [...issues.values()].sort((a, b) => (a.severity === "ERROR" ? 0 : 1) - (b.severity === "ERROR" ? 0 : 1) || b.count - a.count).slice(0, 12),
    ...(preview ? { checked: errors.length ? "issues" : "ok", checkedAt: nowIso(), bad }
      : { state: errors.length ? "issues" : "sent", sentAt: nowIso(), bad, trademarksRemoved: trademarkSkus(l).length, removed }),
  };
  await col().doc("listings").set({ [l.id]: row }, { merge: true });
  return { id: l.id, sent, ...row };
}

/** Where each collection is on Amazon: asks for the parent and the first design (ASIN, on sale or not). */
async function refresh(ids) {
  const st = await A().status();
  if (!st.connected) return;
  const done = (await col().doc("listings").get()).data() || {};
  for (const id of ids || Object.keys(done)) {
    const row = done[id];
    if (!row || !row.sentAt) continue;
    try {
      const r = await A().call("GET", `/listings/2021-08-01/items/${encodeURIComponent(st.sellerId)}/${encodeURIComponent(`${id}-1`)}`, { query: { marketplaceIds: MP(), includedData: "summaries,issues" } });
      const s = ((r && r.summaries) || [])[0] || {};
      const live = (s.status || []).map((x) => String(x).toUpperCase());
      const errs = shortIssues(r && r.issues).filter((x) => x.severity === "ERROR");
      const state = live.includes("BUYABLE") ? "live" : errs.length ? "issues" : "sent";
      await col().doc("listings").set({ [id]: { ...row, state, asin: s.asin || row.asin || "", ...(errs.length ? { issues: errs.slice(0, 6).map((x) => ({ ...x, count: 1, example: `${id}-1` })) } : {}), checkedLiveAt: nowIso() } }, { merge: true });
    } catch (e) { /* not there yet: the next check tries again */ }
    await pause(600);
  }
}

/** The 15-minute job: collections sent but not on sale yet, at most a few each time. */
async function refreshPending() {
  const done = (await col().doc("listings").get()).data() || {};
  const ids = Object.entries(done).filter(([, r]) => r && r.sentAt && r.state !== "live").map(([id]) => id).slice(0, 8);
  if (ids.length) await refresh(ids);
}

/* ---------- the queue: one tap checks or publishes every collection, in the background ---------- */
/** Puts collections in line (amazon/queue). check: all of them; publish: those not sent yet (or with issues). */
async function enqueue(mode, ids, by) {
  if (mode !== "check" && mode !== "publish") fail("invalid-argument", "Unknown mode.");
  const st = await A().status();
  if (!st.connected) fail("failed-precondition", "Amazon isn't connected yet.");
  const done = (await col().doc("listings").get()).data() || {};
  const all = LISTINGS().map((l) => l.id);
  let list = Array.isArray(ids) && ids.length ? all.filter((id) => ids.includes(id)) : all;
  if (mode === "publish" && !(Array.isArray(ids) && ids.length)) list = list.filter((id) => !done[id] || !["sent", "live"].includes(done[id].state) || grown(id, done[id]));
  await col().doc("queue").set({ mode, ids: list, total: list.length, done: 0, bad: 0, startedAt: nowIso(), by: by || "" });
  return queueStatus();
}
async function queueStatus() {
  const q = (await col().doc("queue").get()).data();
  return q && (q.ids || []).length ? { mode: q.mode, left: q.ids.length, total: q.total, done: q.done, startedAt: q.startedAt } : null;
}
/** The scheduled job (index.js, every 10 minutes): works through the line for up to `budgetMs`, then stops; the next
    run goes on. When the line is empty, a notification says how it went. */
async function work({ budgetMs = 7 * 60000, now = () => Date.now() } = {}) {
  const t0 = now();
  let q = (await col().doc("queue").get()).data();
  if (!q || !(q.ids || []).length) return { idle: true };
  while ((q.ids || []).length && now() - t0 < budgetMs) {
    const id = q.ids[0];
    let r = null;
    try {
      // stop a little before the server's 9 minutes; the rest of this collection goes on in the next run
      r = await send(id, { preview: q.mode === "check", from: q.pos || 0, carry: q.carry || null, deadline: t0 + budgetMs, now });
      if (r && r.partial) {
        q = { ...q, pos: r.next, carry: r.carry };
        await col().doc("queue").set(q);
        break;
      }
    } catch (e) {
      if (/connected|resource-exhausted/i.test(`${e.code} ${e.message}`)) { console.warn("[amazonQueue] stopped", e.message); break; }
      await col().doc("listings").set({ [id]: { error: String(e.message || e).slice(0, 300), at: nowIso() } }, { merge: true });
    }
    delete q.pos; delete q.carry;
    q = { ...q, ids: q.ids.slice(1), done: (q.done || 0) + 1, bad: (q.bad || 0) + (r && r.issues.some((x) => x.severity === "ERROR") ? 1 : r ? 0 : 1) };
    await col().doc("queue").set(q);
  }
  if (!(q.ids || []).length) {
    await col().doc("queue").delete();
    const what = q.mode === "check" ? "conferidas" : "enviadas";
    const text = q.bad
      ? `${q.done} coleções ${what}; ${q.bad} com problema apontado pela Amazon. Veja na página Amazon.`
      : q.mode === "check" ? `As ${q.done} coleções passaram na conferência da Amazon. Prontas para publicar.` : `As ${q.done} coleções foram enviadas. A Amazon leva algumas horas para pôr à venda.`;
    await require("./push").notifyAdmins("admin_amazon", { text, tag: `amazon-${q.mode}` }).catch(() => {});
  }
  return { left: (q.ids || []).length };
}

/** A row saved before isReview existed: when Amazon's only "error" was its review, it was sent fine. */
function fixReview(row) {
  if (!row || row.state !== "issues" || !(row.issues || []).length) return row;
  const issues = row.issues.map(asNote);
  return issues.some((x) => x.severity === "ERROR") ? row : { ...row, issues, state: "sent" };
}
/** A collection already on Amazon whose listing got new designs since (8 Dec 2026: the painted ones go at the end of
   the collections): it has to be sent again; the designs already there keep their SKUs. */
function grown(id, row) {
  const l = LISTINGS().find((x) => x.id === id);
  if (!l || !row || !["sent", "live"].includes(row.state)) return false;
  // trademarked designs still on Amazon from before 8 Dec 2026: sending again deletes them
  if (trademarkSkus(l).length && Number(row.trademarksRemoved || 0) !== trademarkSkus(l).length) return true;
  return Number(row.listings) > 0 && Number(row.listings) < bodies(l).length;
}
async function status() {
  const done = (await col().doc("listings").get()).data() || {};
  const p = price(sitePrice());
  return {
    price: p, sitePrice: sitePrice(), queue: await queueStatus(),
    collections: LISTINGS().map((l) => ({ id: l.id, name: l.name, section: l.section, designs: rows(l).length, ...fixReview(done[l.id] || { state: "" }),
      ...(grown(l.id, done[l.id]) ? { state: "update" } : {}) })),
  };
}

module.exports = { cleanTrademarks, cleanTrademarksIfNew, send, refresh, refreshPending, status, enqueue, work, setPause, _internal: { fullName, titleName, addsUp, setImg, PRODUCT_LOOK, chooseImg, TRADEMARKS, trademarkSkus, untrademarked, fit, translatedName, childKeywords, isReview, fixReview, price, rows, childTitle, parentTitle, description, bullets, keywords, bodies, childBody, parentBody, collectionImgs, AMAZON } };
