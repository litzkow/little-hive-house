"use strict";
/* The design collections on TikTok Shop, one product per collection, as close to the website as possible (owners,
   Nov 2026): the site's collections in the site's order (etsy-listings.json, kind "design", keeps that order and the
   designs' numbering), the site's look in the photos (tiktok/img/<collection>/<n>.jpg, square, made by
   tools/tiktok_photos.py: never the Etsy lifestyle scenes, which are Etsy-only), the collection's own text, and one SKU
   per design ("Design" sales attribute, the design's art as the SKU picture, seller_sku "<collection>-<n>", the same as
   Etsy's sku). Price: TIKTOK.price for one magnet, the site's price. Made to order, so stock is always 99.
   Category 854536 "Refrigerator Magnets" (TikTok's own recommendation for these, category version v2).
   tiktok/products remembers each collection's TikTok product id and SKU ids (orders use them). */

const { fail, siteUrl, nowIso } = require("./config");
const deps = require("./deps");
const T = () => require("./tiktok")._internal;

const TIKTOK = {
  price: 5,                   // one magnet: the same as the site (catalog.json designPrice)
  category: "854536",         // Home Supplies > Home Decor > Refrigerator Magnets
  stock: 99,
  // one magnet in its sleeve, in a kraft A7 envelope with the cards: what the label is bought for
  weight: { value: "0.15", unit: "POUND" },
  dims: { length: "7", width: "5", height: "1", unit: "INCH" },
};
// what is true of every magnet (attribute ids and value ids read from the category, Nov 2026)
const ATTRS = [
  ["100548", "1001505"],      // Shape: Square
  ["100917", "1004810"],      // Magnets: With magnets
  ["101652", "1000058"],      // Handmade: Yes
  ["101314", "1000923"],      // Finish type: Glossy
  ["100336", "1024340"],      // Region of origin: United states
  ["101346", "1021181"],      // Included components: Magnet
  ["100347", "1000256"],      // Quantity per pack: 1
  ["101619", "1000059"],      // Dangerous goods: No
  ["101610", "1000325"],      // Contains batteries or cells: None
  ["101400", "1000059"],      // CA prop 65 carcinogens: No
  ["101395", "1000059"],      // CA prop 65 repro. chems: No
];

const LISTINGS = () => require("./etsy-listings.json").listings.filter((l) => l.kind === "design");
const col = () => deps.db().collection("tiktok");

/** "01 January ·" -> "01 January"; TikTok's sales attribute values are short text. */
const optionName = (o) => String(o).replace(/\s*·\s*$/, "").replace(/\s+/g, " ").trim().slice(0, 50);

/** The Etsy description, for TikTok: no Etsy menu words, no shipping promise (TikTok shows its own), plain HTML. */
function description(l) {
  let t = String(l.description || "");
  t = t.replace(/Pick your design in the menu\./g, "Pick your design from the options.");
  t = t.replace(/ in the two menus\./g, " in the options.");
  t = t.replace(/\n*SHIPPING\n[^\n]*(\n|$)/, "\n");
  t = t.replace(/ships in 1 to 2 business days with USPS tracking/gi, "ships in 1 to 2 business days with tracking");
  t = t.replace(/Questions\? Send us a message\./, "Questions? Send us a message on TikTok.");
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  return t.split(/\n{2,}/).map((block) => {
    const lines = block.split("\n").map((x) => x.trim()).filter(Boolean);
    if (!lines.length) return "";
    if (/^[A-Z][A-Z ,&']+$/.test(lines[0]) && lines.length > 1) return `<p><strong>${esc(lines[0])}</strong></p>` + lines.slice(1).map((x) => `<p>${esc(x)}</p>`).join("");
    return lines.map((x) => `<p>${esc(x)}</p>`).join("");
  }).join("");
}

/* ---------- photos ---------- */
let fetchBytes = async (url) => {
  const res = await globalThis.fetch(url);
  if (!res.ok) fail("unavailable", `A photo didn't load (${url.replace(siteUrl(), "")}).`);
  return Buffer.from(await res.arrayBuffer());
};
let shape = async (buf, square) => {
  const sharp = require("sharp");
  if (!square) return sharp(buf).flatten({ background: "#ffffff" }).jpeg({ quality: 90 }).toBuffer();
  const S = 1600;
  const bg = await sharp(buf).resize(S, S, { fit: "cover" }).blur(40).modulate({ brightness: 0.92 }).toBuffer();
  const fg = await sharp(buf).resize(S, S, { fit: "inside" }).toBuffer();
  return sharp(bg).composite([{ input: fg, gravity: "center" }]).jpeg({ quality: 86 }).toBuffer();
};
/** Tests swap the photo download and the resizing. */
function setPhotoTools(fetchFn, shapeFn) { if (fetchFn) fetchBytes = fetchFn; if (shapeFn) shape = shapeFn; }

async function upload(buf, name, useCase) {
  for (let attempt = 1; ; attempt++) {
    const fd = new FormData();
    fd.append("data", new Blob([buf], { type: "image/jpeg" }), name);
    fd.append("use_case", useCase);
    try {
      const d = await T().call("POST", "/product/202309/images/upload", { form: fd, shop: false });
      if (!d.uri) fail("unavailable", "TikTok: the photo upload gave no picture id.");
      return d.uri;
    } catch (err) {
      if (attempt >= 3) throw err;
      await new Promise((r) => setTimeout(r, 1500 * attempt));
    }
  }
}

const PHOTOS = () => require("./tiktok-photos.json");
const photoCount = (l) => Math.min(9, Number(PHOTOS().photos[l.id]) || 0);
// the photo version: the whole shop's, or a newer one for one product (versions[<id>], 8 Dec 2026), so new photos of a
// few products don't send all of them again
const photoV = (l) => Math.max(Number(PHOTOS().imagesVersion) || 1, Number(((PHOTOS().versions || {})[l && l.id])) || 0);
const tiktokImg = (l, n) => `${siteUrl()}/tiktok/img/${l.id}/${n}.jpg?v=${photoV(l)}`;
/** The site's way of naming a collection's product ("USA Places Fridge Magnets, Handmade 2x2 in…"). */
const title = (l) => `${l.name} Fridge Magnets, Handmade 2x2 Inch Square Magnet Collection`.slice(0, 255);
const artImg = (slug) => `${siteUrl()}/assets/art/${slug}.webp`;

/* ---------- the product ---------- */
async function warehouseId() {
  const a = (await T().readAuth()) || {};
  if (a.warehouseId) return a.warehouseId;
  const list = (await T().call("GET", "/logistics/202309/warehouses")).warehouses || [];
  const w = list.find((x) => x.type === "SALES_WAREHOUSE" && x.is_default) || list.find((x) => x.type === "SALES_WAREHOUSE");
  if (!w) fail("failed-precondition", "TikTok Shop has no sales warehouse yet. Add the shop's address in Seller Center › Logistics.");
  await col().doc("auth").set({ warehouseId: w.id }, { merge: true });
  return w.id;
}

/** The SKUs: one per design ("Design"), or for two menus (Faith) one per phrase and language, seller_sku n counted the
    same way as Etsy's (phrase * languages + language + 1). img = which SKU picture goes with it (one per first-menu value). */
function skuRows(l) {
  const v = l.variations[0], w = l.variations[1];
  const gone = new Set(l.retired || []);   // designs taken off the store; the others keep their numbers
  if (!w) return v.options.map((o, i) => ({ n: i + 1, img: i, attrs: [{ name: "Design", value_name: optionName(o) }] })).filter((r) => !gone.has(r.n));
  const out = [];
  v.options.forEach((o, i) => w.options.forEach((lang, j) => out.push({ n: i * w.options.length + j + 1, img: i,
    attrs: [{ name: v.name, value_name: optionName(o) }, { name: w.name, value_name: optionName(lang) }] })));
  return out;
}

function body(l, mainUris, skuUris, wh, skuIds = {}) {
  return {
    title: title(l),
    description: description(l),
    category_id: TIKTOK.category,
    category_version: "v2",
    main_images: mainUris.map((uri) => ({ uri })),
    package_weight: TIKTOK.weight,
    package_dimensions: TIKTOK.dims,
    product_attributes: ATTRS.map(([id, value]) => ({ id, values: [{ id: value }] })),
    is_cod_allowed: false,
    skus: skuRows(l).map(({ n, attrs, img }) => ({
      ...(skuIds[`${l.id}-${n}`] ? { id: skuIds[`${l.id}-${n}`] } : {}),
      seller_sku: `${l.id}-${n}`.slice(0, 50),
      sales_attributes: attrs.map((a, k) => ({ ...a, ...(k === 0 && skuUris[img] ? { sku_img: { uri: skuUris[img] } } : {}) })),
      price: { amount: TIKTOK.price.toFixed(2), currency: "USD" },
      inventory: [{ warehouse_id: wh, quantity: TIKTOK.stock }],
    })),
  };
}

/** Puts one collection on TikTok (photos up, then the product), or brings a product already there up to date when its
    photos or texts changed (a new photo version). tiktok/products remembers it. */
async function publish(id, { draft = false, force = false } = {}) {
  const l = LISTINGS().find((x) => x.id === id);
  if (!l) fail("invalid-argument", "Unknown collection.");
  if (!photoCount(l)) fail("failed-precondition", `The TikTok photos of ${l.name} aren't made yet (tools/tiktok_photos.py).`);
  const done = ((await col().doc("products").get()).data() || {})[l.id];
  if (done && done.productId && !force && Number(done.photosV) >= photoV(l)) return { product: { id: l.id, ...done }, skipped: true };
  const wh = await warehouseId();
  const main = [];
  for (let n = 1; n <= photoCount(l); n++) main.push(await upload(await shape(await fetchBytes(tiktokImg(l, n)), false), `${l.id}-${n}.jpg`, "MAIN_IMAGE"));
  const skuUris = [];
  // one SKU picture per first-menu value (a design; for Faith, each phrase's first design, the English one)
  const w = l.variations[1] ? l.variations[1].options.length : 1;
  const pics = (l.designs || []).filter((_, k) => k % w === 0);
  for (const slug of pics) skuUris.push(await upload(await shape(await fetchBytes(artImg(slug)), false), `${slug.replace(/\//g, "-")}.jpg`, "ATTRIBUTE_IMAGE"));
  if (skuUris.length !== l.variations[0].options.length) skuUris.length = 0;   // all or none (TikTok's rule)
  const json = { ...body(l, main, skuUris, wh, (done && done.skus) || {}), ...(draft ? { save_mode: "AS_DRAFT" } : {}) };
  const d = done && done.productId
    ? await T().call("PUT", `/product/202309/products/${done.productId}`, { json })
    : await T().call("POST", "/product/202309/products", { json });
  const skus = { ...((done && done.skus) || {}) };
  (d.skus || []).forEach((s) => { if (s.seller_sku) skus[s.seller_sku] = String(s.id); });
  const row = { productId: String(d.product_id || (done && done.productId)), skus, state: draft ? "draft" : "pending", price: TIKTOK.price, photosV: photoV(l), at: nowIso(), error: "" };
  await col().doc("products").set({ [l.id]: row }, { merge: true });
  return { product: { id: l.id, ...row } };
}

/** TikTok reviews each new product: asks it where each one is now (PENDING, ACTIVATE, FAILED…). */
async function refresh({ onlyPending = false } = {}) {
  const a = await T().readAuth();
  if (!a || !a.shopCipher) return;
  const done = (await col().doc("products").get()).data() || {};
  for (const [id, row] of Object.entries(done)) {
    if (!row || !row.productId) continue;
    if (onlyPending && row.state !== "pending") continue;
    try {
      const p = await T().call("GET", `/product/202309/products/${row.productId}`);
      const st = String(p.status || "").toUpperCase();
      const state = st === "ACTIVATE" ? "active" : st === "PENDING" ? "pending" : st === "FAILED" ? "failed" : /DEACTIVATED/.test(st) ? "off" : st.toLowerCase() || row.state;
      const reason = ((p.audit_failed_reasons || [])[0] || {});
      await col().doc("products").set({ [id]: { ...row, state, error: state === "failed" ? String((reason.reasons || []).join("; ") || "TikTok didn't approve it.").slice(0, 300) : "", checkedAt: nowIso() } }, { merge: true });
    } catch (e) { /* the next check tries again */ }
  }
}

/** Takes collections off sale on TikTok (out of season) or puts them back; tiktok/products keeps "off" so nothing
    republishes them. on = false: off sale; true: back on sale (TikTok reviews it again). */
async function setOnSale(ids, on) {
  const done = (await col().doc("products").get()).data() || {};
  const rows = ids.map((id) => [id, done[id]]).filter(([, r]) => r && r.productId);
  if (!rows.length) return { changed: 0 };
  await T().call("POST", `/product/202309/products/${on ? "activate" : "deactivate"}`, { json: { product_ids: rows.map(([, r]) => r.productId) } });
  for (const [id, r] of rows) await col().doc("products").set({ [id]: { ...r, state: on ? "pending" : "off", off: !on, at: nowIso() } }, { merge: true });
  return { changed: rows.length };
}

async function status() {
  const done = (await col().doc("products").get()).data() || {};
  return LISTINGS().map((l) => ({ id: l.id, name: l.name, section: l.section, designs: (l.designs || []).length || l.variations[0].options.length, ...(done[l.id] || { state: "" }) }));
}

module.exports = { publish, refresh, status, setOnSale, setPhotoTools, _internal: { body, description, optionName, TIKTOK, ATTRS } };
