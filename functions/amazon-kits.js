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
  // proposed 6 Dec 2026, waiting for Thiago's OK: free shipping inside, cheaper per magnet than singles
  prices: { 3: 19.99, 7: 34.99, 10: 47.99, 20: 84.99 },
  approved: false,
  // the free-shipping template the owners create in Seller Central ("Kits"); until then the shop's only template
  shippingGroup: "legacy-template-id",
  perChart: 30,
  chartsVersion: 1,
};

const LISTINGS = () => require("./etsy-listings.json").listings.filter((l) => l.kind === "design");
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
      ...Object.fromEntries(chartImgs(l).map((u, i) => [`other_product_image_locator_${i + 1}`, [{ media_location: u, marketplace_id: MP() }]])),
    },
  };
}
function bodies(l) {
  return [{ sku: `kit-${l.id}`, parent: true, body: parentBody(l) }, ...KIT.sizes.map((n) => ({ sku: `kit-${l.id}-${n}`, n, body: childBody(l, n) }))];
}

/** Sends one collection's kits: preview (Amazon's check, nothing created) or, once approved, for real. */
async function send(id, { preview = true } = {}) {
  if (!preview && !KIT.approved) throw new Error("kits: prices not approved yet");
  const l = LISTINGS().find((x) => x.id === id);
  if (!l) throw new Error(`kits: unknown collection ${id}`);
  const st = await A().status();
  if (!st.connected) throw new Error("Amazon isn't connected yet.");
  const issues = new Map();
  for (const it of bodies(l)) {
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
  const row = { at: nowIso(), mode: preview ? "check" : "publish", issues: [...issues.values()].slice(0, 12) };
  await deps.db().collection("amazon").doc("kits").set({ [id]: row }, { merge: true });
  return { id, ...row };
}

module.exports = { send, _internal: { KIT, kitDesigns, hasLanguages, charts, bodies, kitTitle, parentTitle, bullets, description } };
