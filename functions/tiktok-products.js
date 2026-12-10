"use strict";
/* The design collections on TikTok Shop, one product per collection, as close to the website as possible (owners,
   Nov 2026): the site's collections in the site's order (etsy-listings.json, kind "design", keeps that order and the
   designs' numbering), the site's look in the photos (tiktok/img/<collection>/<n>.jpg, square, made by
   tools/tiktok_photos.py: never the Etsy lifestyle scenes, which are Etsy-only), the collection's own text, and one SKU
   per design ("Design" sales attribute, the design's art as the SKU picture, seller_sku "<collection>-<n>", the same as
   Etsy's sku). Price: TIKTOK.price for one magnet, the site's price. Made to order, so stock is always 99.
   Category 854536 "Refrigerator Magnets" (TikTok's own recommendation for these, category version v2).
   tiktok/products remembers each collection's TikTok product id and SKU ids (orders use them).

   The custom products too (8 Dec 2026, owners): the photo magnets (listings kind "photo") and the Personalize and
   business magnets (kind "custom": p-* and biz-*). TikTok can't take a photo or words with an order, so these sell
   by pack size only (one "Pack size" sales attribute, seller_sku "<listing>-pack<n>", e.g. "p-family-pack4", which
   tiktok-orders.js reads) at the SITE's price for that pack (catalog.json packs / packages, not Etsy's); after buying,
   the customer sends the photos or picks the design and writes the words on littlehivehouse.com/tiktok
   (tiktok-custom.js), and the description says so plainly. Their photos are listed in tiktok-photos.json "lists"
   (the site's own pictures of the product plus pictures in the site's look, tools/tiktok_photos.py). */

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

const KINDS = new Set(["design", "photo", "custom"]);
const ALL = () => require("./etsy-listings.json").listings.filter((l) => KINDS.has(l.kind));
const isPack = (l) => !!l && (l.kind === "photo" || l.kind === "custom");
const isBiz = (l) => /^biz-/.test(l.id);

/* The order on TikTok (owners, 8 Dec 2026): the new painted Places at the very front, with photo, personalized and
   business magnets between them (tools/stores_painted.py FRONT, the same front as the other stores), then everything
   else spread evenly, so designs, photo magnets, personalized and business magnets take turns all the way down (each
   group keeps its own order). This is the order of the Hive Admin list and of "Publish the ones missing". */
const FRONT = ["places-painted", "photo-magnets", "world-painted", "p-family", "biz-general", "watercolor-cities", "p-photo"];
const GROUP = (l) => (l.kind === "design" ? 0 : l.kind === "photo" ? 1 : isBiz(l) ? 3 : 2);
function shopOrder(list) {
  const front = FRONT.map((id) => list.find((l) => l.id === id)).filter(Boolean);
  const rest = list.filter((l) => !front.includes(l));
  const keyed = [];
  [0, 1, 2, 3].forEach((g) => {
    const mine = rest.filter((l) => GROUP(l) === g);
    mine.forEach((l, i) => keyed.push({ l, k: (i + 0.5) / mine.length, g }));
  });
  keyed.sort((a, b) => a.k - b.k || a.g - b.g);
  return front.concat(keyed.map((x) => x.l));
}
const LISTINGS = () => shopOrder(ALL()).filter((l) => !require("./store-off").isOff(l));   // 9 Dec 2026: store-off.js

/** The packs of a photo / Personalize / business listing (its "Pack size" options) at the site's price for each:
    [{n, price}] (a size the site doesn't sell is left out). */
function packs(l) {
  const c = require("./catalog.json");
  return l.variations[0].options.map((o) => Number((/(\d+)/.exec(o) || [])[1])).filter(Boolean).map((n) => {
    const p = l.kind === "photo" ? (c.packs || {})[String(n)] : (c.packages || {})[`${isBiz(l) ? "business" : "personal"}-${n}`];
    return p && Number(p.price) > 0 ? { n, price: Number(p.price) } : null;
  }).filter(Boolean);
}
const packSku = (l, n) => `${l.id}-pack${n}`.slice(0, 50);
const magnets = (n) => `${n} ${n === 1 ? "magnet" : "magnets"}`;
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
  return html(t);
}

/** Plain text in blocks -> TikTok's HTML: a block whose first line is in capitals gets it as a bold heading. */
function html(t) {
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  return t.split(/\n{2,}/).map((block) => {
    const lines = block.split("\n").map((x) => x.trim()).filter(Boolean);
    if (!lines.length) return "";
    if (/^[A-Z][A-Z ,&']+$/.test(lines[0]) && lines.length > 1) return `<p><strong>${esc(lines[0])}</strong></p>` + lines.slice(1).map((x) => `<p>${esc(x)}</p>`).join("");
    return lines.map((x) => `<p>${esc(x)}</p>`).join("");
  }).join("");
}

/** A photo, Personalize or business product's text: the listing's own opening (no Etsy words in it), then plainly
    how it works on TikTok: order here, then send the photos / words on littlehivehouse.com/tiktok, then we make it. */
function packDescription(l) {
  const blocks = String(l.description || "").split(/\n{2,}/);
  const photo = l.kind === "photo", biz = isBiz(l);
  const n = (l.designs || []).length;
  // "Your any business on…" (the Etsy text of the listings for any kind of business) -> "Your business on…"
  const out = [biz && /business/i.test(l.name) ? blocks[0].replace(new RegExp(`^Your ${l.name.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`), "Your business") : blocks[0]];
  if (biz && n) out.push(`${n} ready-made designs to choose from: coupons that bring customers back, your number in big letters, QR codes for your menu, reviews or booking, photo designs, useful checklists and elegant logo designs. You pick yours after you order.`);
  else if (!photo && n) out.push(`${n} designs to choose from. You pick yours after you order.`);
  out.push(["HOW IT WORKS", photo ? "1. Pick your pack size and place your order here on TikTok." : "1. Pick how many magnets and place your order here on TikTok.",
    "2. After you order, go to littlehivehouse.com/tiktok and type your TikTok order number and your ZIP code.",
    photo ? "3. Send your photos there. Move and zoom each one, and pick a frame and a caption if you like. You see every magnet before you send it."
      : biz ? "3. Pick your design there and type your business name, phone, website and offer. Add your logo or pick one of our drawings. You see your magnet change as you type."
        : "3. Pick your design there and type your words: names, a date, a place. Change the colors or add your photo if you like. You see your magnet change as you type.",
    photo ? "4. We print, press and pack your magnets by hand and ship them in 1 to 2 business days after we get your photos."
      : "4. We check your design, then print, press and pack your magnets by hand and ship them in 3 to 5 business days."].join("\n"));
  out.push(["IMPORTANT", photo ? "We can only make your magnets after you send your photos at littlehivehouse.com/tiktok, with your TikTok order number."
    : "We can only make your magnets after you send your design and words at littlehivehouse.com/tiktok, with your TikTok order number."].join("\n"));
  out.push(["WHAT YOU GET", photo
    ? "2 x 2 inch square magnets with square corners, a glossy front and a strong magnet back. One photo per magnet. Fewer photos than the pack? We repeat your favorites to fill it."
    : "2 x 2 inch square magnets with square corners, a glossy wipe-clean front and a strong magnet back. All the magnets in a pack are the same design."].join("\n"));
  if (photo) out.push("BEST PHOTOS\nUse the original photo from your camera roll. Screenshots and photos saved from chat apps are often too small and print blurry.");
  if (biz) out.push("GOOD TO KNOW\nQR codes are tested before printing. Need a design you don't see? Send us a message on TikTok.");
  out.push("MADE BY HAND, TO ORDER\nWe print, press and pack every magnet ourselves, in our small studio. Questions? Send us a message on TikTok.");
  return html(out.join("\n\n"));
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
// a product's photos: tiktok/img/<id>/<n>.jpg, or, for the custom products, the pictures listed for it ("lists": the
// site's own picture of the product, its own cover, and pictures shared by all of that kind, stored once)
const listed = (l) => ((PHOTOS().lists || {})[l.id]) || null;
const photoCount = (l) => Math.min(9, listed(l) ? listed(l).length : Number(PHOTOS().photos[l.id]) || 0);
// the photo version: the whole shop's, or a newer one for one product (versions[<id>], 8 Dec 2026), so new photos of a
// few products don't send all of them again
const photoV = (l) => Math.max(Number(PHOTOS().imagesVersion) || 1, Number(((PHOTOS().versions || {})[l && l.id])) || 0);
const tiktokImg = (l, n) => (listed(l) ? `${siteUrl()}/${listed(l)[n - 1]}?v=${photoV(l)}` : `${siteUrl()}/tiktok/img/${l.id}/${n}.jpg?v=${photoV(l)}`);
const words = (s) => String(s).replace(/\b([a-z])/g, (m) => m.toUpperCase());
/** The site's way of naming a collection's product ("USA Places Fridge Magnets, Handmade 2x2 in…"); the custom ones
    say what they are made from (photos, your words, your business). */
function title(l) {
  if (l.kind === "photo") return `${words(l.name)} from Your Photos, Handmade 2x2 Inch Square Fridge Magnets`.slice(0, 255);
  if (isBiz(l)) return (/business/i.test(l.name) ? `Custom Business Magnets for ${words(l.name)}` : `Custom ${words(l.name)} Business Magnets`)
    .concat(" with Your Name and Phone, Handmade 2x2 Inch Square").slice(0, 255);
  if (l.kind === "custom") return `Personalized ${/photo/i.test(l.name) ? "Photo" : words(l.name)} Fridge Magnet with Your Words, Handmade 2x2 Inch Square`.slice(0, 255);
  return `${l.name} Fridge Magnets, Handmade 2x2 Inch Square Magnet Collection`.slice(0, 255);
}

/* One weight and size per product (TikTok's rule; TikTok adds them up per order for its label): a design is one
   magnet; a pack, the pack most people buy, counted like the Hive Admin's labels (labels.js: 2.5 oz of package plus
   0.45 oz a magnet). Business packs ship in the kraft box. */
const ozToLb = (oz) => (Math.ceil((oz / 16) * 100) / 100).toFixed(2);
const PACK_SHIP = {
  photo: { weight: { value: ozToLb(2.5 + 25 * 0.45), unit: "POUND" }, dims: TIKTOK.dims },
  personal: { weight: { value: ozToLb(2.5 + 10 * 0.45), unit: "POUND" }, dims: TIKTOK.dims },
  business: { weight: { value: ozToLb(2.5 + 100 * 0.45), unit: "POUND" }, dims: { length: "15", width: "10", height: "3", unit: "INCH" } },
};
const shipOf = (l) => (!isPack(l) ? { weight: TIKTOK.weight, dims: TIKTOK.dims } : PACK_SHIP[l.kind === "photo" ? "photo" : isBiz(l) ? "business" : "personal"]);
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
    same way as Etsy's (phrase * languages + language + 1). img = which SKU picture goes with it (one per first-menu value).
    A photo / Personalize / business product: one per pack size ("Pack size"), seller_sku "<id>-pack<n>", no picture. */
function skuRows(l) {
  if (isPack(l)) return packs(l).map((p) => ({ sku: packSku(l, p.n), price: p.price, img: -1, attrs: [{ name: "Pack size", value_name: magnets(p.n) }] }));
  const v = l.variations[0], w = l.variations[1];
  const gone = new Set(l.retired || []);   // designs taken off the store; the others keep their numbers
  const row = (n, img, attrs) => ({ n, sku: `${l.id}-${n}`.slice(0, 50), price: TIKTOK.price, img, attrs });
  if (!w) return v.options.map((o, i) => row(i + 1, i, [{ name: "Design", value_name: optionName(o) }])).filter((r) => !gone.has(r.n));
  const out = [];
  v.options.forEach((o, i) => w.options.forEach((lang, j) => out.push(row(i * w.options.length + j + 1, i,
    [{ name: v.name, value_name: optionName(o) }, { name: w.name, value_name: optionName(lang) }]))));
  return out;
}

function body(l, mainUris, skuUris, wh, skuIds = {}) {
  const ship = shipOf(l);
  return {
    title: title(l),
    description: isPack(l) ? packDescription(l) : description(l),
    category_id: TIKTOK.category,
    category_version: "v2",
    main_images: mainUris.map((uri) => ({ uri })),
    package_weight: ship.weight,
    package_dimensions: ship.dims,
    // a pack holds several magnets: "Quantity per pack: 1" would be wrong there, so it is left out
    product_attributes: ATTRS.filter(([id]) => !(isPack(l) && id === "100347")).map(([id, value]) => ({ id, values: [{ id: value }] })),
    is_cod_allowed: false,
    skus: skuRows(l).map(({ sku, price, attrs, img }) => ({
      ...(skuIds[sku] ? { id: skuIds[sku] } : {}),
      seller_sku: sku,
      sales_attributes: attrs.map((a, k) => ({ ...a, ...(k === 0 && skuUris[img] ? { sku_img: { uri: skuUris[img] } } : {}) })),
      price: { amount: price.toFixed(2), currency: "USD" },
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
  // one SKU picture per first-menu value (a design; for Faith, each phrase's first design, the English one); packs: none
  const w = l.variations[1] ? l.variations[1].options.length : 1;
  const pics = isPack(l) ? [] : (l.designs || []).filter((_, k) => k % w === 0);
  for (const slug of pics) skuUris.push(await upload(await shape(await fetchBytes(artImg(slug)), false), `${slug.replace(/\//g, "-")}.jpg`, "ATTRIBUTE_IMAGE"));
  if (skuUris.length !== l.variations[0].options.length) skuUris.length = 0;   // all or none (TikTok's rule)
  const json = { ...body(l, main, skuUris, wh, (done && done.skus) || {}), ...(draft ? { save_mode: "AS_DRAFT" } : {}) };
  const d = done && done.productId
    ? await T().call("PUT", `/product/202309/products/${done.productId}`, { json })
    : await T().call("POST", "/product/202309/products", { json });
  const skus = { ...((done && done.skus) || {}) };
  (d.skus || []).forEach((s) => { if (s.seller_sku) skus[s.seller_sku] = String(s.id); });
  const row = { productId: String(d.product_id || (done && done.productId)), skus, state: draft ? "draft" : "pending", price: isPack(l) ? packs(l)[0].price : TIKTOK.price, photosV: photoV(l), at: nowIso(), error: "" };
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
  return LISTINGS().map((l) => ({ id: l.id, name: l.name, section: l.section, kind: l.kind, designs: (l.designs || []).length || l.variations[0].options.length,
    ...(isPack(l) ? { packs: packs(l).length } : {}), ...(done[l.id] || { state: "" }) }));
}

module.exports = { publish, refresh, status, setOnSale, setPhotoTools,
  _internal: { body, description, packDescription, optionName, title, packs, packSku, shopOrder, skuRows, TIKTOK, ATTRS, FRONT, LISTINGS } };
