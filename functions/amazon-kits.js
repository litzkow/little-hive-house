"use strict";
/* Kits on Amazon (6 Dec 2026, Thiago: "a pessoa pode escolher o ímã que ela quiser no kit", in the site's quantities,
   the price changing with the size). One family per collection: kit-<collection> (parent) and kit-<collection>-<n>
   for each size. The buyer picks the designs by their numbers on the collection's chart photos and writes them in the
   personalization box (Amazon Custom, set up once in Seller Central; Amazon has no API for it). The kits go on a
   shipping template of their own with free shipping, so the price carries the label.

   Nothing here goes on sale by itself: the prices wait for the owners' OK (KIT.approved) and the personalization box
   has to exist first, or a buyer couldn't say which designs. Until then only "check" (Amazon's validation, nothing
   created) runs. */

const { siteUrl, REGION, nowIso } = require("./config");
const deps = require("./deps");
const L = () => require("./amazon-listings")._internal;
const A = () => require("./amazon")._internal;

const KIT = {
  sizes: [3, 7, 10, 20],
  // approved by Thiago on 6 Dec 2026 ("Tudo ok, pode aprovar tudo"): free shipping inside, cheaper per magnet than singles
  prices: { 3: 19.99, 7: 34.99, 10: 47.99, 20: 84.99 },
  approved: true,
  // the free-shipping template the owners create in Seller Central ("Kits"); until then the shop's only template
  shippingGroup: "legacy-template-id",
  perChart: 30,
  chartsVersion: 4,   // 4: kits' main photo with bigger magnets and the "Pick any n designs" second photo (8 Dec 2026)
  // 3: photo packs' main photo without captions, wide margin (8 Dec 2026)
  // 2:   // 2: no trademarked designs in the photos (8 Dec 2026)
};

const LISTINGS = () => require("./etsy-listings.json").listings.filter((l) => l.kind === "design" && !require("./store-off").isOff(l));
const MP = () => A().US;
const lang = (value) => [{ value, language_tag: "en_US", marketplace_id: MP() }];
const val = (value) => [{ value, marketplace_id: MP() }];
const imageFn = () => `https://${REGION}-${process.env.GCLOUD_PROJECT || "little-hive-house"}.cloudfunctions.net/amazonImage`;

/** The designs a kit is picked from, in the order of the collection's numbers: the English one of each (Faith keeps
    ten languages per phrase; the buyer adds ES or PT after a number for the others). */
function kitDesigns(id) {
  const l = LISTINGS().find((x) => x.id === id);
  if (!l) return [];
  const w = l.variations[1];
  if (!w) return (l.designs || []).slice();
  const en = Math.max(0, w.options.findIndex((o) => /english/i.test(o)));
  return l.variations[0].options.map((_, i) => (l.designs || [])[i * w.options.length + en]).filter(Boolean);
}
/** Spanish and Portuguese can be asked for: the phrase collections and Faith. */
const hasLanguages = (id) => L().AMAZON.phraseCollections.includes(id) || /^faith-/.test(id);

const charts = (id) => Math.ceil(kitDesigns(id).length / KIT.perChart);
const chartUrl = (id, p) => `${siteUrl()}/assets/feed/amazon-kits/${id}-${p}.jpg?v=${KIT.chartsVersion}`;
// the second photo of each kit size: "Pick any n designs" and how to order (tools/amazon_kit_how.py), the same for all
const howUrl = (n) => `${siteUrl()}/assets/feed/amazon-kits/how-${n}.jpg?v=${KIT.chartsVersion}`;
const mainUrl = (id, n) => `${imageFn()}?kit=${encodeURIComponent(id)}&n=${n}&v=${KIT.chartsVersion}`;

const kitTitle = (l, n) => L().fit([`${l.name} Fridge Magnets, Pick Your Own Set of ${n}`, "2x2 Inch Square", "Handmade"]);
const parentTitle = (l) => L().fit([`${l.name} Fridge Magnets, Pick Your Own Set`, "2x2 Inch Square", "Handmade"]);

function bullets(l) {
  const out = [
    `Pick your own set: choose any designs from our ${l.name} collection, numbered in the photos, and write their numbers in the personalization box. Repeats are welcome.`,
    "Each magnet is a 2 x 2 inch square with square corners, a glossy wipe-clean front and a strong magnet back that holds notes and photos.",
    "Handmade to order by Little Hive House: designed by us, then printed, pressed and packed by hand in our small studio in the USA.",
    "A thoughtful little gift for housewarmings, teachers, hostesses, stocking stuffers and anyone who loves a cheerful fridge.",
  ];
  if (hasLanguages(l.id)) out.push("Phrases also in Spanish and Portuguese: write ES or PT after a number, like 4 ES or 12 PT.");
  else out.push(`Mix and match across the whole ${l.name} collection to make a fridge that feels like home.`);
  return out;
}
function description(l, n) {
  return [
    n ? `A set of ${n} handmade 2 x 2 inch fridge magnets that you choose from our ${l.name} collection.` : `Sets of handmade 2 x 2 inch fridge magnets that you choose from our ${l.name} collection.`,
    "How to order: look at the numbered designs in the photos, then write the numbers you want in the personalization box, separated by commas (for example 1, 4, 4, 12).",
    hasLanguages(l.id) ? "For a phrase in Spanish or Portuguese, add ES or PT after its number (for example 3 ES)." : "",
    L().description(l),
  ].filter(Boolean).join("\n\n").slice(0, 2000);
}

function common(l) {
  return {
    brand: lang("Little Hive House"),
    product_description: lang(description(l)),
    generic_keyword: lang(`${L().keywords(l)} set pack bundle`.slice(0, 249)),
    country_of_origin: val("US"),
    fabric_type: lang("Metal shell, glossy photo paper, clear protective cover, magnet back"),
    supplier_declared_dg_hz_regulation: val("not_applicable"),
    item_type_keyword: val("refrigerator-magnets"),
    handmade_classification: val("hand_designed"),
    supplier_declared_has_product_identifier_exemption: val(true),
    condition_type: val("new_new"),
    batteries_required: val(false),
    variation_theme: [{ name: "NUMBER_OF_ITEMS" }],
  };
}
const chartImgs = (l) => Array.from({ length: Math.min(6, charts(l.id)) }, (_, i) => chartUrl(l.id, i + 1));

function parentBody(l) {
  return {
    productType: L().AMAZON.productType, requirements: "LISTING",
    attributes: {
      ...common(l),
      item_name: lang(parentTitle(l)),
      bullet_point: bullets(l).map((value) => ({ value, language_tag: "en_US", marketplace_id: MP() })),
      parentage_level: val("parent"),
      child_parent_sku_relationship: [{ child_relationship_type: "variation", marketplace_id: MP() }],
      main_product_image_locator: [{ media_location: mainUrl(l.id, 7), marketplace_id: MP() }],
      ...Object.fromEntries(chartImgs(l).map((u, i) => [`other_product_image_locator_${i + 1}`, [{ media_location: u, marketplace_id: MP() }]])),
    },
  };
}
function childBody(l, n) {
  const p = KIT.prices[n];
  const oz = 2.5 + 0.45 * n;
  return {
    productType: L().AMAZON.productType, requirements: "LISTING",
    attributes: {
      ...common(l),
      item_name: lang(kitTitle(l, n)),
      product_description: lang(description(l, n)),
      bullet_point: bullets(l).map((value) => ({ value, language_tag: "en_US", marketplace_id: MP() })),
      parentage_level: val("child"),
      child_parent_sku_relationship: [{ child_relationship_type: "variation", parent_sku: `kit-${l.id}`, marketplace_id: MP() }],
      model_name: lang(`${l.name} set of ${n}`),
      model_number: val(`kit-${l.id}-${n}`),
      part_number: val(`kit-${l.id}-${n}`),
      manufacturer: lang("Little Hive House"),
      included_components: lang(`${n} magnets`),
      material: lang("Metal"),
      color: lang("Multicolor"),
      item_shape: lang("Square"),
      size: lang("2 x 2 Inch"),
      number_of_items: val(n),
      unit_count: [{ value: n, type: { value: "Count", language_tag: "en_US" }, marketplace_id: MP() }],
      item_package_dimensions: [{
        length: { value: 7, unit: "inches" }, width: { value: 5, unit: "inches" }, height: { value: n > 10 ? 2 : 1, unit: "inches" }, marketplace_id: MP(),
      }],
      item_package_weight: [{ value: Math.round(oz / 16 * 100) / 100, unit: "pounds", marketplace_id: MP() }],
      list_price: [{ currency: "USD", value: p, marketplace_id: MP() }],
      purchasable_offer: [{ currency: "USD", marketplace_id: MP(), our_price: [{ schedule: [{ value_with_tax: p }] }] }],
      fulfillment_availability: [{ fulfillment_channel_code: "DEFAULT", quantity: L().AMAZON.stock, lead_time_to_ship_max_days: 3 }],
      merchant_shipping_group: val(KIT.shippingGroup),
      main_product_image_locator: [{ media_location: mainUrl(l.id, n), marketplace_id: MP() }],
      ...Object.fromEntries([howUrl(n), ...chartImgs(l), L().chooseImg()].slice(0, 8).map((u, i) => [`other_product_image_locator_${i + 1}`, [{ media_location: u, marketplace_id: MP() }]])),
    },
  };
}
function bodies(l) {
  return [{ sku: `kit-${l.id}`, parent: true, body: parentBody(l) }, ...KIT.sizes.map((n) => ({ sku: `kit-${l.id}-${n}`, n, body: childBody(l, n) }))];
}

/* ---------------------------------------------------------------- photo, Personalize and business packs
   (6 Dec 2026, approved with the kits). One family per Etsy listing of those kinds: set-<listing> and
   set-<listing>-<n>. The buyer uploads the photos (photo packs) or writes the design number and the words, with a
   logo or photo when the design has one (Personalize, business), in Amazon Custom's boxes. A pack is one design
   repeated, as on Etsy. Free shipping inside the price, on the same template as the kits. */
const SETS = {
  photo: { sizes: [1, 4, 9, 16, 25], prices: { 1: 10.99, 4: 21.99, 9: 35.99, 16: 54.99, 25: 79.99 }, shown: 25 },
  personal: { sizes: [1, 2, 4, 10], prices: { 1: 12.99, 2: 17.99, 4: 27.99, 10: 52.99 }, shown: 10 },
  business: { sizes: [50, 100, 250], prices: { 50: 129.99, 100: 229.99, 250: 499.99 }, shown: 16 },
};
// the sample photos of each photo listing's main picture (tools/etsy_photos.py PHOTO_SETS, the fridge set)
// only samples with no caption or lettering: Amazon's main photo can't have text (8 Dec 2026)
const PHOTO_SAMPLES = {
  "photo-magnets": ["baby-1", "graduation-2", "wedding-2", "family-3", "pets-1"],
  "pet-photo-magnets": ["pets-1", "pets-3"],
  "family-photo-magnets": ["family-3", "baby-1", "graduation-2", "wedding-2"],
};
/** Share of each side to cut from a sample photo that has a mat around it (the site's showcase pictures). */
const PHOTO_CROP = { "family-3": 0.17, "wedding-2": 0.06 };
const ALL = () => require("./etsy-listings.json");
const familyOf = (l) => (!l ? null : l.kind === "photo" ? "photo" : l.kind === "custom" && /^p-/.test(l.id) ? "personal" : l.kind === "custom" && /^biz-/.test(l.id) ? "business" : null);
/* Personalize collections kept on the site but off Amazon (8 Dec 2026, Thiago: Sports fans "tira só da Amazon"):
   never sent again; the SKUs already there were set to 0 stock (maint amazon-kits "off:"), nothing deleted. */
const OFF_AMAZON = new Set(["p-sports"]);
const SETS_LISTINGS = () => ALL().listings.filter((l) => familyOf(l) && !OFF_AMAZON.has(l.id));
const setListing = (id) => SETS_LISTINGS().find((l) => l.id === id) || null;

/** For each magnet of the main picture, the site paths to try (amazon-image.js drawTiles), or null. */
function setTiles(id, n) {
  const l = setListing(id), f = familyOf(l);
  if (!f || !SETS[f].sizes.includes(n)) return null;
  const shown = Math.min(n, SETS[f].shown);
  if (f === "photo") {
    const pics = PHOTO_SAMPLES[l.id] || PHOTO_SAMPLES["photo-magnets"];
    // 8 Dec 2026 (Thiago): the photo alone to the edge, no frame; two samples have a cream mat, cut away here
    return Array.from({ length: shown }, (_, i) => Object.assign([`/assets/showcase/${pics[i % pics.length]}.webp`], { crop: PHOTO_CROP[pics[i % pics.length]] || 0 }));
  }
  const d = (l.designs || [])[0];
  return d ? Array.from({ length: shown }, () => [`/assets/occasions/${d}.webp`]) : null;
}

const SMALL = new Set(["and", "or", "of", "the", "a", "an", "with", "for", "to", "in", "on", "&"]);
const titleCase = (t) => String(t).split(" ").map((w, i) => (i && SMALL.has(w.toLowerCase()) ? w.toLowerCase() : w.charAt(0).toUpperCase() + w.slice(1))).join(" ");
const head = (l) => titleCase(String(l.title || l.name).split(", ")[0].replace(/\s*\b2x2\b\s*/i, " ").trim());
const sizeWord = (f, n) => (n === 1 ? "1 Magnet" : f === "business" ? `Pack of ${n}` : `Set of ${n}`);
const setTitle = (l, n) => L().fit([head(l), sizeWord(familyOf(l), n), "2x2 Inch Square", "Handmade"]);
const setParentTitle = (l) => L().fit([head(l), "2x2 Inch Square Fridge Magnet", "Handmade"]);

function setBullets(l) {
  const f = familyOf(l);
  const size = "Each magnet is a 2 x 2 inch square with square corners, a glossy wipe-clean front and a strong magnet back.";
  const hand = "Handmade to order by Little Hive House: printed, pressed and packed by hand in our small studio in the USA.";
  if (f === "photo") return [
    "Your own photos as glossy fridge magnets: upload one photo for each magnet in the personalization boxes. Repeat a favorite as often as you like.",
    "We crop every photo to a square by hand and keep faces and the best part in the frame. Add a short caption in the box if you want one.",
    size, hand,
    `A gift that gets used every day: ${String(l.name || "photo magnets").toLowerCase()} for grandparents, new parents, couples and friends.`,
  ];
  if (f === "personal") return [
    "Pick a design by its number in the photos and write it in the personalization box with your words: names, a date, a place or a little line.",
    "Designs with a photo: upload your photo in the box too. We set your words and photo in the design you chose.",
    "Every magnet in the set is the same design with your words. Want another design too? Add it as a separate order.",
    size, `${hand} A personal gift for ${String(l.name).toLowerCase()}.`,
  ];
  return [
    "Your business on your customers' fridge all year: pick a design by its number in the photos and write your business name, phone, website or offer in the personalization box.",
    "Upload your logo in the box (and a photo if the design has one). We set it in the design and check everything before printing.",
    `Coupons that bring customers back, your number in big letters, QR codes for your menu, reviews or booking, and elegant logo designs for ${String(l.name).toLowerCase()}.`,
    `Every magnet in the pack is the same design. ${size}`,
    hand,
  ];
}
function setDescription(l, n) {
  const f = familyOf(l);
  const how = f === "photo"
    ? "How to order: pick the set size, then upload your photos in the personalization boxes, one for each magnet. We crop each photo to a square by hand."
    : f === "personal"
      ? "How to order: look at the numbered designs in the photos, then write the design number and your words in the personalization box. Designs with a photo: upload it in the box."
      : "How to order: look at the numbered designs in the photos, write the design number and your business details in the personalization box, and upload your logo.";
  return [n ? `${n === 1 ? "One" : n} handmade 2 x 2 inch fridge magnet${n === 1 ? "" : "s"}, made for you by Little Hive House.` : "Handmade 2 x 2 inch fridge magnets, made for you by Little Hive House.",
    how, "We print every magnet to order on glossy photo paper, press it by hand onto a strong magnet and pack it with care."].join("\n\n").slice(0, 2000);
}
const setKeywords = (l) => {
  const out = [];
  for (const t of [...(l.tags || []), "2x2 magnet", "custom magnet", "handmade"]) {
    const w = String(t).toLowerCase().replace(/etsy/g, "").trim();
    if (w && !out.includes(w) && Buffer.byteLength([...out, w].join(" ")) <= 249) out.push(w);
  }
  return out.join(" ");
};
/** The Etsy photos that fit Amazon: no prices, shipping or promotions on them (Amazon forbids it). Photo listings:
    the two scenes, the frame styles and the real size (not the pack chart, which shows 50), then the owners' real photos;
    Personalize and business: everything but the last two (how it works with the prices, good to know). */
const AMAZON_SKIP_IMG = { "biz-pizza": [2], "biz-barber": [2] };
function setImages(l) {
  const v = Math.max(Number(ALL().imagesVersion || 1), Number(l.imagesVersion || 0));
  const n = Number(l.images) || 0;
  const idx = familyOf(l) === "photo" ? [1, 2, 3, 5, ...Array.from({ length: Math.max(0, n - 6) }, (_, i) => 7 + i)] : Array.from({ length: Math.max(0, n - 2) }, (_, i) => i + 1);
  // pictures Amazon refused (8 Dec 2026: "abusive word(s)" read in the first design chart of these two)
  const skip = AMAZON_SKIP_IMG[l.id] || [];
  return [...idx.filter((k) => !skip.includes(k)).slice(0, 7).map((k) => `${siteUrl()}/etsy/img/${l.id}/${k}.jpg?v=${v}`), L().chooseImg()];
}
/* the photo packs' own picture version (8 Dec 2026: black edge on each photo), so the kits' pictures stay as they are */
const PHOTO_SET_V = 3;   // 3: no frame, the photo to the edge (Thiago)
const setMain = (id, n) => `${imageFn()}?set=${encodeURIComponent(id)}&n=${n}&v=${KIT.chartsVersion}${familyOf(setListing(id)) === "photo" ? `p${PHOTO_SET_V}` : ""}`;

function setCommon(l) {
  return {
    brand: lang("Little Hive House"),
    generic_keyword: lang(setKeywords(l)),
    country_of_origin: val("US"),
    fabric_type: lang("Metal shell, glossy photo paper, clear protective cover, magnet back"),
    supplier_declared_dg_hz_regulation: val("not_applicable"),
    item_type_keyword: val("refrigerator-magnets"),
    handmade_classification: val("hand_designed"),
    supplier_declared_has_product_identifier_exemption: val(true),
    condition_type: val("new_new"),
    batteries_required: val(false),
    variation_theme: [{ name: "NUMBER_OF_ITEMS" }],
    bullet_point: setBullets(l).map((value) => ({ value, language_tag: "en_US", marketplace_id: MP() })),
    ...Object.fromEntries(setImages(l).map((u, i) => [`other_product_image_locator_${i + 1}`, [{ media_location: u, marketplace_id: MP() }]])),
  };
}
function setBodies(l) {
  const f = familyOf(l);
  const parent = { sku: `set-${l.id}`, parent: true, body: { productType: L().AMAZON.productType, requirements: "LISTING", attributes: {
    ...setCommon(l), item_name: lang(setParentTitle(l)), product_description: lang(setDescription(l)),
    parentage_level: val("parent"), child_parent_sku_relationship: [{ child_relationship_type: "variation", marketplace_id: MP() }],
    main_product_image_locator: [{ media_location: setMain(l.id, SETS[f].sizes[Math.min(1, SETS[f].sizes.length - 1)]), marketplace_id: MP() }],
  } } };
  const kids = SETS[f].sizes.map((n) => {
    const p = SETS[f].prices[n], oz = 2.5 + 0.45 * n;
    return { sku: `set-${l.id}-${n}`, n, body: { productType: L().AMAZON.productType, requirements: "LISTING", attributes: {
      ...setCommon(l), item_name: lang(setTitle(l, n)), product_description: lang(setDescription(l, n)),
      parentage_level: val("child"), child_parent_sku_relationship: [{ child_relationship_type: "variation", parent_sku: `set-${l.id}`, marketplace_id: MP() }],
      model_name: lang(`${head(l)} ${sizeWord(f, n).toLowerCase()}`.slice(0, 80)), model_number: val(`set-${l.id}-${n}`), part_number: val(`set-${l.id}-${n}`),
      manufacturer: lang("Little Hive House"), included_components: lang(`${n} magnet${n === 1 ? "" : "s"}`), material: lang("Metal"), color: lang("Multicolor"),
      item_shape: lang("Square"), size: lang("2 x 2 Inch"), number_of_items: val(n),
      unit_count: [{ value: n, type: { value: "Count", language_tag: "en_US" }, marketplace_id: MP() }],
      item_package_dimensions: [{ length: { value: n > 25 ? 10 : 7, unit: "inches" }, width: { value: n > 25 ? 8 : 5, unit: "inches" }, height: { value: n > 100 ? 4 : n > 10 ? 2 : 1, unit: "inches" }, marketplace_id: MP() }],
      item_package_weight: [{ value: Math.round(oz / 16 * 100) / 100, unit: "pounds", marketplace_id: MP() }],
      list_price: [{ currency: "USD", value: p, marketplace_id: MP() }],
      purchasable_offer: [{ currency: "USD", marketplace_id: MP(), our_price: [{ schedule: [{ value_with_tax: p }] }] }],
      fulfillment_availability: [{ fulfillment_channel_code: "DEFAULT", quantity: L().AMAZON.stock, lead_time_to_ship_max_days: f === "business" ? 5 : 3 }],
      merchant_shipping_group: val(KIT.shippingGroup),
      main_product_image_locator: [{ media_location: setMain(l.id, n), marketplace_id: MP() }],
    } } };
  });
  return [parent, ...kids];
}

/** The free-shipping template for kits and sets: the one the owners named "Kits" in Seller Central (8 Dec 2026), found
    by its name in the seller's own product type definition, so nobody copies an id; remembered in amazon/setup. */
let schemaFetch = (...a) => globalThis.fetch(...a);
async function kitShippingGroup() {
  if (KIT.shippingGroup !== "legacy-template-id") return KIT.shippingGroup;
  const ref = deps.db().collection("amazon").doc("setup");
  const snap = await ref.get();
  const have = snap.exists && snap.data() && snap.data().kitShippingGroup;
  if (have) return have;
  const st = await A().status();
  const d = await A().call("GET", `/definitions/2020-09-01/productTypes/${L().AMAZON.productType}`,
    { query: { marketplaceIds: MP(), sellerId: st.sellerId, requirements: "LISTING", locale: "en_US" } });
  const link = d && d.schema && d.schema.link && d.schema.link.resource;
  if (!link) return null;
  const schema = await (await schemaFetch(link)).json();
  const v = (((schema.properties || {}).merchant_shipping_group || {}).items || {}).properties;
  const field = v && v.value;
  const ids = (field && field.enum) || [], names = (field && field.enumNames) || [];
  const i = names.findIndex((n) => /^\s*kits?\s*$/i.test(String(n)));
  if (i < 0) return null;
  await ref.set({ kitShippingGroup: ids[i], kitShippingName: names[i], at: nowIso() }, { merge: true });
  return ids[i];
}

/** Sends one collection's kits: preview (Amazon's check, nothing created) or, once approved, for real. */
async function send(id, { preview = true, hidden = false } = {}) {
  if (!preview && !KIT.approved) throw new Error("kits: prices not approved yet");
  // the price carries the shipping: never on the shop's paid template
  if (!preview) {
    const g = await kitShippingGroup();
    if (!g) throw new Error("kits: create the free-shipping template named \"Kits\" in Seller Central first");
    KIT.shippingGroup = g;
  }
  const l = LISTINGS().find((x) => x.id === id) || setListing(id);
  if (!l) throw new Error(`kits: unknown collection or pack ${id}`);
  const st = await A().status();
  if (!st.connected) throw new Error("Amazon isn't connected yet.");
  const issues = new Map();
  for (const it of (familyOf(l) ? setBodies(l) : bodies(l))) {
    // hidden (8 Dec 2026): created with no stock, so nobody buys one before its Amazon Custom box exists in Seller Central
    const fa = it.body && it.body.attributes && it.body.attributes.fulfillment_availability;
    if (hidden && fa) it.body.attributes.fulfillment_availability = fa.map((x) => ({ ...x, quantity: 0 }));
    const r = await A().call("PUT", `/listings/2021-08-01/items/${encodeURIComponent(st.sellerId)}/${encodeURIComponent(it.sku)}`, {
      query: { marketplaceIds: MP(), includedData: "issues", ...(preview ? { mode: "VALIDATION_PREVIEW" } : {}) }, json: it.body,
    });
    for (const x of (r && r.issues) || []) {
      const k = `${x.severity}|${x.code}|${x.message}`;
      const g = issues.get(k) || { severity: x.severity, code: x.code, message: String(x.message || "").slice(0, 300), count: 0, example: it.sku };
      g.count++; issues.set(k, g);
    }
    await new Promise((res) => setTimeout(res, 220));
  }
  const row = { at: nowIso(), mode: preview ? "check" : hidden ? "publish-hidden" : "publish", issues: [...issues.values()].slice(0, 12) };
  await deps.db().collection("amazon").doc("kits").set({ [id]: row }, { merge: true });
  return { id, ...row };
}

module.exports = { kitShippingGroup, _setSchemaFetch: (fn) => { schemaFetch = fn || ((...a) => globalThis.fetch(...a)); }, send, _internal: { KIT, SETS, howUrl, kitDesigns, hasLanguages, charts, bodies, kitTitle, parentTitle, bullets, description,
  familyOf, setListing, SETS_LISTINGS, OFF_AMAZON, setTiles, setBodies, setTitle, setParentTitle, setImages, setKeywords } };
