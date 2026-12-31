"use strict";
/* The paper line on Amazon (31 Dec 2026): cards, bookmarks and stickers, only in packs, and the buyer picks every piece
   (Thiago). One family per theme: paper-<theme> (parent) and paper-<theme>-<n>, or paper-<theme>-<n>-<inches> for the
   stickers' three sizes. The families, prices (the site's + 20%, like the magnets) and photos come from
   functions/amazon-paper.json (tools/amazon_paper.py). Shipping: the shop's own template ($6.99 an order).

   Like the magnet kits (amazon-kits.js), the numbers and words go in Amazon Custom's boxes, set up in Seller Central, so
   everything is created with no stock first ("hidden") and gets its stock only once the boxes exist. The app can't read
   those boxes (buyer data), so the order says what the pack is and the owners type the numbers in Hive Admin. */

const { siteUrl, nowIso } = require("./config");
const deps = require("./deps");
const DATA = () => require("./amazon-paper.json");
const L = () => require("./amazon-listings")._internal;
const A = () => require("./amazon")._internal;
const MP = () => A().US;
const lang = (value) => [{ value, language_tag: "en_US", marketplace_id: MP() }];
const val = (value) => [{ value, marketplace_id: MP() }];

const get = (id) => DATA().families.find((f) => f.id === id) || null;
const isOwn = (f) => f.kind === "paper-own";
const TYPES = {
  card: { product: "GREETING_CARD", keyword: "greeting-cards", size: "5 x 7 Inch", dim: "5x7 with Envelopes", material: "Paper", oz: 0.95, w: 5, l: 7, theme: "NUMBER_OF_ITEMS" },
  bookmark: { product: "BOOKMARK", keyword: "bookmarks", size: "2 x 7 Inch", dim: "2x7 Inch", material: "Paper", oz: 0.2, w: 2, l: 7, theme: "NUMBER_OF_ITEMS" },
  sticker: { product: "STICKER_DECAL", keyword: "decorative-stickers", dim: "", material: "Vinyl", oz: 0.08, theme: "SIZE/NUMBER_OF_ITEMS" },
};
const THEME = { "cards-birthday": "Floral", "cards-kids-birthday": "Animal", "cards-thank-you": "Floral", "cards-funny": "Funny", "cards-love": "Love", "cards-wedding": "Floral", "cards-baby": "Animal", "cards-sympathy": "Floral", "cards-get-well": "Floral",
  "cards-congrats": "Inspirational", "cards-saints": "Religious", "cards-holy-days": "Holiday", "cards-all": "Floral", "stickers-cute": "Animal", "stickers-travel": "City", "stickers-kitchen": "Food", "stickers-zodiac": "Zodiac", "stickers-art": "Aesthetic", "stickers-pets": "Motivational", own: "Floral" };
const many = (f, n) => `${n} ${f.type}s`;

/** Every size of a family: {n, inches, price, sku}. */
function kids(f) {
  return Object.entries(f.prices).map(([k, price]) => { const [n, inches] = k.split("-").map(Number); return { n, inches: inches || 0, price, sku: `paper-${f.id}-${k}` }; });
}
/** "paper-cards-birthday-10", "paper-stickers-cute-12-3" -> {family, n, inches} or null. */
function fromSku(sku) {
  const s = String(sku || "");
  for (const f of DATA().families) { const k = kids(f).find((x) => x.sku === s); if (k) return { family: f, ...k }; }
  return null;
}

const title = (f, k) => {
  const pick = isOwn(f) ? "" : "Pick Your Own Designs";
  if (!k) return L().fit([f.subject, pick || "Handmade", TYPES[f.type].dim].filter(Boolean));
  return L().fit([f.subject, `${f.type === "sticker" ? "Pack" : "Set"} of ${k.n}`, k.inches ? `${k.inches}x${k.inches} Inch` : "", pick, TYPES[f.type].dim, "Handmade"].filter(Boolean));
};
function bullets(f) {
  const t = f.type, own = isOwn(f), out = [];
  if (own) out.push(`Made for you: find a design by its number in the photos and write that number and your words in the personalization box${f.photo ? ", then add your photo" : ""}. Every piece in the pack is the same design.`);
  else out.push(`Pick your own: choose any of the ${f.designs.length} designs, numbered in the photos, and write their numbers in the personalization box. Repeats are welcome.`);
  if (t === "card") out.push("Real folded cards, 5 x 7 inches, each with its own white envelope. Printed on the front and inside.", own ? "Your message can go inside too, or leave the inside empty and write it by hand." : "Inside there is a small picture, a short phrase and plenty of room for your own words.");
  if (t === "bookmark") out.push("2 x 7 inch bookmarks, printed on both sides and laminated: stiff, smooth and made to last.", "Straight edges, cut by hand, with a back made to match the front.");
  if (t === "sticker") out.push("Square vinyl stickers with straight edges and a clear protective film, in three sizes: 2 x 2, 3 x 3 and 4 x 4 inches.", "For a laptop, a notebook, a jar, a water bottle or a gift. Every sticker in the pack is the size you pick.");
  if (!own && t !== "sticker") out.push(`Any language you need: the ${t}s come in English. Write Spanish, Portuguese, French, Tagalog, Vietnamese, Chinese, Korean, Russian or Arabic after a number, like 4 Spanish.`);
  out.push("Handmade to order by Little Hive House: our own ideas, made into art with the help of AI tools, then printed, cut and packed by hand in our small studio in the USA.");
  if (out.length < 5) out.push({ card: "A thoughtful card for the people you love, made just for them.", bookmark: "A small gift readers really use: for a teacher, a book club, a friend or yourself.", sticker: "A small gift that fits in any envelope: for birthdays, classrooms, party favors and care packages." }[t]);
  return out.slice(0, 5);
}
function description(f, k) {
  const ex = isOwn(f) ? `How to order: find a design by its number in the photos, then write the number and your words in the personalization box${f.photo ? " and add your photo" : ""}.`
    : "How to order: look at the numbered designs in the photos, then write the numbers you want in the personalization box, separated by commas (for example 1, 4, 4, 12).";
  return [f.lead, k ? `${f.type === "sticker" ? "A pack" : "A set"} of ${many(f, k.n)}${k.inches ? `, ${k.inches} x ${k.inches} inches each` : ""}${f.type === "card" ? ", with white envelopes" : ""}.` : "", ex,
    "We print every piece to order, cut it by hand and pack it flat and protected."].filter(Boolean).join("\n\n");
}
function keywords(f) {
  const used = new Set(), out = [];
  for (const w of `${f.keywords} ${f.type === "sticker" ? "sticker pack" : f.type === "card" ? "note card set envelopes" : "bookmark set"}`.toLowerCase().split(/\s+/)) {
    if (used.has(w) || Buffer.byteLength([...out, w].join(" ")) > 249) continue;
    used.add(w); out.push(w);
  }
  return out.join(" ");
}
const photo = (f, name) => `${siteUrl()}/assets/feed/amazon-paper/${f.id}/${name}.jpg?v=${DATA().imagesVersion}`;
const others = (f) => Object.fromEntries(Array.from({ length: Math.min(8, f.photos) }, (_, i) => [`other_product_image_locator_${i + 1}`, [{ media_location: photo(f, i + 1), marketplace_id: MP() }]]));

function common(f) {
  const t = TYPES[f.type];
  return {
    brand: lang("Little Hive House"),
    bullet_point: bullets(f).map((value) => ({ value, language_tag: "en_US", marketplace_id: MP() })),
    generic_keyword: lang(keywords(f)),
    country_of_origin: val("US"),
    supplier_declared_dg_hz_regulation: val("not_applicable"),
    item_type_keyword: val(f.id === "cards-thank-you" ? "thank-you-greeting-cards" : t.keyword),
    handmade_classification: val("hand_designed"),
    supplier_declared_has_product_identifier_exemption: val(true),
    condition_type: val("new_new"),
    batteries_required: val(false),
    variation_theme: [{ name: t.theme }],
    ...others(f),
  };
}
function parentBody(f) {
  const all = kids(f), show = all[Math.min(1, all.length - 1)];
  return { productType: TYPES[f.type].product, requirements: "LISTING", attributes: {
    ...common(f), item_name: lang(title(f)), product_description: lang(description(f)), parentage_level: val("parent"),
    child_parent_sku_relationship: [{ child_relationship_type: "variation", marketplace_id: MP() }],
    main_product_image_locator: [{ media_location: photo(f, `main-${show.n}`), marketplace_id: MP() }],
  } };
}
function childBody(f, k, stock) {
  const t = TYPES[f.type], area = k.inches ? (k.inches * k.inches) / 4 : 1, oz = 1 + t.oz * k.n * area, len = f.type === "sticker" ? Math.max(6, k.inches + 2) : 9;
  const LW = (l, w) => [{ length: { value: l, unit: "inches" }, width: { value: w, unit: "inches" }, marketplace_id: MP() }], th = THEME[f.id.replace(/^own-.*/, "own")] || "Aesthetic";
  const facts = {
    card: { paper_finish: val("matte"), paper_size: lang("5 x 7 Inch"), orientation: lang("Portrait"), item_length_width: LW(7, 5), theme: lang(th), is_assortment: val(!isOwn(f)), ...(f.occasion ? { occasion: lang(f.occasion), occasion_type: lang(f.occasion) } : {}) },
    bookmark: { item_length_width: LW(7, 2), orientation: lang("Portrait"), set_name: lang(f.name) },
    sticker: { finish_type: lang("Matte"), adhesive_type: lang("Self-Adhesive"), item_length_width: LW(k.inches, k.inches), theme: lang(th), special_feature: lang("Peel and Stick"), surface_recommendation: lang("Plastic"),
      subject_character: lang("Original Art"), required_product_compliance_certificate: val("Not Applicable"), model_name: lang(f.name) },
  }[f.type];
  return { productType: t.product, requirements: "LISTING", attributes: {
    ...common(f), ...facts, item_name: lang(title(f, k)), product_description: lang(description(f, k)), parentage_level: val("child"),
    child_parent_sku_relationship: [{ child_relationship_type: "variation", parent_sku: `paper-${f.id}`, marketplace_id: MP() }],
    model_number: val(k.sku), part_number: val(k.sku), manufacturer: lang("Little Hive House"),
    material: lang(t.material), color: lang("Multicolor"), item_shape: lang(f.type === "sticker" ? "Square" : "Rectangular"),
    size: lang(k.inches ? `${k.inches} x ${k.inches} Inch` : t.size), number_of_items: val(k.n),
    unit_count: [{ value: k.n, type: { value: "Count", language_tag: "en_US" }, marketplace_id: MP() }],
    item_package_dimensions: [{ length: { value: len, unit: "inches" }, width: { value: f.type === "bookmark" ? 4 : 6, unit: "inches" }, height: { value: k.n >= 10 && f.type === "card" ? 1 : 0.5, unit: "inches" }, marketplace_id: MP() }],
    item_package_weight: [{ value: Math.round(oz / 16 * 100) / 100, unit: "pounds", marketplace_id: MP() }],
    list_price: [{ currency: "USD", value: k.price, marketplace_id: MP() }],
    purchasable_offer: [{ currency: "USD", marketplace_id: MP(), our_price: [{ schedule: [{ value_with_tax: k.price }] }] }],
    fulfillment_availability: [{ fulfillment_channel_code: "DEFAULT", quantity: stock, lead_time_to_ship_max_days: 3 }],
    merchant_shipping_group: val("legacy-template-id"),
    main_product_image_locator: [{ media_location: photo(f, `main-${k.n}`), marketplace_id: MP() }],
  } };
}
const bodies = (f, stock = 0) => [{ sku: `paper-${f.id}`, parent: true, body: parentBody(f) }, ...kids(f).map((k) => ({ sku: k.sku, body: childBody(f, k, stock) }))];

let pause = (ms) => new Promise((r) => setTimeout(r, ms));
/** One family to Amazon. mode: "check" (Amazon's validation, nothing created), "hidden" (created, no stock) or "open". */
async function send(id, mode = "check") {
  if (!["check", "hidden", "open"].includes(mode)) throw new Error("paper: check, hidden or open");
  const f = get(id);
  if (!f) throw new Error(`paper: unknown family ${id}`);
  const st = await A().status();
  if (!st.connected) throw new Error("Amazon isn't connected yet.");
  const issues = new Map();
  for (const it of bodies(f, mode === "open" ? L().AMAZON.stock : 0)) {
    const r = await A().call("PUT", `/listings/2021-08-01/items/${encodeURIComponent(st.sellerId)}/${encodeURIComponent(it.sku)}`, {
      query: { marketplaceIds: MP(), includedData: "issues", ...(mode === "check" ? { mode: "VALIDATION_PREVIEW" } : {}) }, json: it.body });
    for (const x of (r && r.issues) || []) {
      const k = `${x.severity}|${x.code}|${x.message}`, g = issues.get(k) || { severity: x.severity, code: x.code, message: String(x.message || "").slice(0, 300), fields: (x.attributeNames || []).join(","), count: 0, example: it.sku };
      g.count++; issues.set(k, g);
    }
    await pause(220);
  }
  const row = { at: nowIso(), mode, issues: [...issues.values()].slice(0, 12) };
  await deps.db().collection("amazon").doc("paper").set({ [id]: row }, { merge: true });
  return { id, ...row };
}

/** An Amazon order line of the paper line -> the order item: the pack, waiting for the buyer's numbers (or words). */
function itemFor(sku, qty, line, amazon) {
  const k = fromSku(sku);
  if (!k) return null;
  const P = require("./pricing"), f = k.family, type = f.type === "sticker" ? P.STICKER_SIZE[k.inches] : f.type, one = P.loadCatalog().paper.types[type];
  const unit = Math.round((line / qty) * 100) / 100, base = { kind: "paper", type, typeName: one.name, size: one.size, amazon: { ...amazon, family: f.id, count: k.n } };
  if (!isOwn(f)) return { ...base, id: `${f.type}-pack/${k.n}`, set: [], toPick: true, qty, unit, title: `Pick your own, ${k.n} ${f.type}s (${f.name})`, notes: "" };
  const packs = f.type === "sticker";
  return { ...base, id: `custom/${type}`, custom: true, toMake: true, base: "", words: "", insideWords: "", ...(packs ? { count: k.n, qty, unit } : { qty: k.n * qty, unit: Math.round((unit / k.n) * 100) / 100 }),
    title: packs ? `${k.n} stickers with your words` : `${one.name} with your words`, notes: `The design number and the words${f.photo ? ", and the photo," : ""} are in the Amazon order.` };
}
/** The numbers the owners read in the Amazon order -> the pieces, or a clear message. */
function pick(item, text) {
  const f = get(item.amazon && item.amazon.family), P = require("./pricing"), n = Number(item.amazon && item.amazon.count);
  if (!f || !n) return { error: "This pack isn't one to fill in here." };
  const wrote = require("./etsy-orders").readNumbers(text), bad = wrote.filter((x) => !f.designs[x.n - 1]).map((x) => x.n);
  if (bad.length) return { error: `There is no design ${bad.join(", ")} (they go from 1 to ${f.designs.length}).` };
  if (wrote.length !== n) return { error: `This pack has ${n}, and I read ${wrote.length} number${wrote.length === 1 ? "" : "s"}.` };
  return { set: wrote.map((x) => { const d = f.designs[x.n - 1]; return x.lang && P.paperItem(`${d}-${x.lang}`) ? `${d}-${x.lang}` : d; }) };
}

module.exports = { send, itemFor, pick, fromSku, _internal: { get, kids, title, bullets, description, keywords, bodies, setPause: (fn) => { pause = fn; } } };
