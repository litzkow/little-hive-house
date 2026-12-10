"use strict";
const { have } = require("./_have");
/* TikTok Shop products (tiktok-products.js): the product body (site price, one SKU per design in the site's order,
   the category's fixed attributes, square site-look photos), the description without Etsy words, and publishing:
   photos uploaded, product made once, then updated in place (same SKU ids) when the photo version changes. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");

const ADMIN = { uid: "a", token: { admin: true, email: "owner@lhh.com" } };

test("body: site price, numbered designs, all SKUs from the listing, attributes, package", () => {
  const P = require("../tiktok-products")._internal;
  const l = require("../etsy-listings.json").listings.find((x) => x.id === "places");
  const b = P.body(l, ["m1", "m2"], l.designs.map((_, i) => `s${i}`), "wh");
  assert.equal(b.category_id, "854536");
  assert.equal(b.skus.length, l.variations[0].options.length);
  assert.equal(b.skus[0].price.amount, "5.00");
  assert.equal(b.skus[0].seller_sku, "places-1");
  assert.match(b.skus[0].sales_attributes[0].value_name, /^01 /);
  assert.equal(b.skus[3].sales_attributes[0].sku_img.uri, "s3");
  assert.equal(b.main_images.length, 2);
  assert.ok(b.product_attributes.some((a) => a.id === "100548" && a.values[0].id === "1001505"));   // square
  assert.match(b.title, /^USA Places Fridge Magnets/);
  assert.ok(b.package_weight && b.package_dimensions);
});

test("description: no Etsy menu or USPS promise, HTML paragraphs", () => {
  const P = require("../tiktok-products")._internal;
  const l = require("../etsy-listings.json").listings.find((x) => x.id === "fall");
  const d = P.description(l);
  assert.doesNotMatch(d, /in the menu|USPS|SHIPPING/);
  assert.match(d, /<p><strong>WHAT YOU GET<\/strong><\/p>/);
  assert.equal(P.optionName("01 January ·"), "01 January");
});

test("publish: uploads the photos, makes the product once, updates it in place on a new photo version", async () => {
  Object.assign(process.env, { ADMIN_EMAILS: "owner@lhh.com", SITE_URL: "https://littlehivehouse.com" });
  const db = new FakeDB();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  db.docs.set("tiktok/auth", { appSecret: "x".repeat(40), access: "TTP_a", refresh: "TTP_r", accessExpiresAt: Date.now() + 7 * 864e5, shopCipher: "GCP_c" });
  const T = require("../tiktok");
  const P = require("../tiktok-products");
  const calls = [];
  let n = 0;
  T.setTransport(async (url, opts = {}) => {
    const u = new URL(String(url));
    calls.push({ m: opts.method, p: u.pathname, body: opts.body });
    const ok = (data) => ({ ok: true, status: 200, json: async () => ({ code: 0, data }) });
    if (u.pathname.endsWith("/warehouses")) return ok({ warehouses: [{ id: "W1", type: "SALES_WAREHOUSE", is_default: true }] });
    if (u.pathname.endsWith("/images/upload")) return ok({ uri: `img${++n}` });
    if (u.pathname === "/product/202309/products" && opts.method === "POST") {
      const b = JSON.parse(opts.body);
      return ok({ product_id: "P1", skus: b.skus.map((s, i) => ({ id: `K${i + 1}`, seller_sku: s.seller_sku })) });
    }
    if (u.pathname === "/product/202309/products/P1" && opts.method === "PUT") return ok({ product_id: "P1", skus: [] });
    return { ok: false, status: 404, json: async () => ({ code: 1, message: "nope" }) };
  });
  P.setPhotoTools(async () => Buffer.from("jpg"), async (b) => b);
  const l = require("../etsy-listings.json").listings.find((x) => x.id === "birth-flowers");
  const r = await T.adminTikTok({ action: "publish", id: "birth-flowers" }, ADMIN);
  assert.equal(r.product.productId, "P1");
  const photos = require("../tiktok-photos.json").photos["birth-flowers"];
  assert.equal(calls.filter((c) => c.p.endsWith("/images/upload")).length, photos + l.designs.length);
  assert.equal(Object.keys(r.product.skus).length, l.designs.length);
  // again: nothing to do
  const again = await T.adminTikTok({ action: "publish", id: "birth-flowers" }, ADMIN);
  assert.equal(again.skipped, true);
  // forced update keeps the SKU ids
  calls.length = 0;
  await P.publish("birth-flowers", { force: true });
  const put = calls.find((c) => c.m === "PUT");
  assert.ok(put);
  const sent = JSON.parse(put.body);
  assert.equal(sent.skus[0].id, "K1");
  assert.equal(db.docs.get("tiktok/products")["birth-flowers"].skus["birth-flowers-1"], "K1");
});

test("photo, Personalize and business products: one SKU per pack at the site's price, no per-design SKUs", () => {
  const P = require("../tiktok-products")._internal;
  const L = require("../etsy-listings.json").listings;
  const C = require("../catalog.json");
  const photo = P.body(L.find((x) => x.id === "photo-magnets"), ["m1"], [], "wh");
  assert.deepEqual(photo.skus.map((s) => s.seller_sku), ["photo-magnets-pack4", "photo-magnets-pack9", "photo-magnets-pack16", "photo-magnets-pack25", "photo-magnets-pack50"]);
  assert.deepEqual(photo.skus.map((s) => s.price.amount), [4, 9, 16, 25, 50].map((n) => Number(C.packs[n].price).toFixed(2)));
  assert.equal(photo.skus[3].price.amount, "62.00");                       // the site's 25-pack, not Etsy's $70
  assert.deepEqual(photo.skus[1].sales_attributes, [{ name: "Pack size", value_name: "9 magnets" }]);   // no SKU picture
  assert.ok(!photo.product_attributes.some((a) => a.id === "100347"));      // not "1 per pack"
  assert.match(photo.description, /littlehivehouse\.com\/tiktok/);
  assert.match(photo.description, /send your photos/i);
  assert.match(photo.title, /^Custom Photo Magnets from Your Photos/);
  const pz = P.body(L.find((x) => x.id === "p-family"), ["m1"], [], "wh", { "p-family-pack4": "K4" });
  assert.deepEqual(pz.skus.map((s) => [s.seller_sku, s.price.amount]), [["p-family-pack1", "6.00"], ["p-family-pack2", "10.00"], ["p-family-pack4", "18.00"], ["p-family-pack10", "39.00"]]);
  assert.equal(pz.skus[2].id, "K4");                                        // an update keeps TikTok's SKU ids
  assert.match(pz.description, /littlehivehouse\.com\/tiktok/);
  assert.match(pz.description, /type your words/);
  assert.doesNotMatch(pz.description, /Etsy|proof/i);
  const biz = P.body(L.find((x) => x.id === "biz-pizza"), ["m1"], [], "wh");
  assert.deepEqual(biz.skus.map((s) => [s.seller_sku, s.price.amount]), [["biz-pizza-pack50", "90.00"], ["biz-pizza-pack100", "160.00"], ["biz-pizza-pack250", "350.00"], ["biz-pizza-pack500", "650.00"]]);
  assert.match(biz.title, /^Custom Pizzeria Business Magnets/);
  assert.ok(Number(biz.package_weight.value) > Number(pz.package_weight.value));
  // every pack SKU reads back as its listing and size (tiktok-orders.js)
  const O = require("../tiktok-orders");
  for (const s of [...photo.skus, ...pz.skus, ...biz.skus]) {
    const got = O.packOf(s.seller_sku);
    assert.ok(got, s.seller_sku);
    assert.equal(`${got.l.id}-pack${got.n}`, s.seller_sku);
  }
});

test("the design products stay exactly as they were (live SKUs)", () => {
  const P = require("../tiktok-products")._internal;
  const l = require("../etsy-listings.json").listings.find((x) => x.id === "faith-christian");
  const b = P.body(l, ["m"], [], "wh");
  assert.equal(b.skus.length, l.variations[0].options.length * l.variations[1].options.length);
  assert.equal(b.skus[11].seller_sku, "faith-christian-12");
  assert.equal(b.skus[11].price.amount, "5.00");
  assert.ok(b.product_attributes.some((a) => a.id === "100347"));
  assert.equal(b.package_weight.value, "0.15");
});

test("the order on TikTok: the painted Places in front, then designs, photo, personalized and business taking turns", () => {
  const P = require("../tiktok-products")._internal;
  const ids = P.LISTINGS().map((l) => l.id);
  assert.deepEqual(ids.slice(0, P.FRONT.length), P.FRONT);
  assert.equal(ids[0], "places-painted");
  const all = require("../etsy-listings.json").listings.filter((l) => ["design", "photo", "custom"].includes(l.kind) && !require("../store-off").isOff(l));
  assert.equal(ids.length, all.length);
  assert.ok(!ids.includes("places") && !ids.includes("world"), "the old places are off every store (9 Dec 2026)");
  assert.equal(new Set(ids).size, ids.length);
  // no long run of one kind: within any 6 products after the front there is a design and a business one
  const kind = (id) => { const l = all.find((x) => x.id === id); return l.kind === "design" ? "d" : l.kind === "photo" ? "p" : /^biz-/.test(id) ? "b" : "z"; };
  const rest = ids.slice(P.FRONT.length).map(kind).join("");
  for (let i = 0; i + 6 <= rest.length; i++) assert.ok(/d/.test(rest.slice(i, i + 6)) && /b/.test(rest.slice(i, i + 6)), rest);
  // each group keeps its own order
  const designs = ids.filter((id) => kind(id) === "d" && !P.FRONT.includes(id));
  assert.deepEqual(designs, all.filter((l) => l.kind === "design" && !P.FRONT.includes(l.id)).map((l) => l.id));
});

test("publish a Personalize product: the listed site-look photos, pack SKUs, no SKU pictures", async () => {
  Object.assign(process.env, { ADMIN_EMAILS: "owner@lhh.com", SITE_URL: "https://littlehivehouse.com" });
  const db = new FakeDB();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  db.docs.set("tiktok/auth", { appSecret: "x".repeat(40), access: "TTP_a", refresh: "TTP_r", accessExpiresAt: Date.now() + 7 * 864e5, shopCipher: "GCP_c", warehouseId: "W1" });
  const T = require("../tiktok");
  const P = require("../tiktok-products");
  const calls = [], fetched = [];
  let n = 0;
  T.setTransport(async (url, opts = {}) => {
    const u = new URL(String(url));
    calls.push({ m: opts.method, p: u.pathname, body: opts.body });
    const ok = (data) => ({ ok: true, status: 200, json: async () => ({ code: 0, data }) });
    if (u.pathname.endsWith("/images/upload")) return ok({ uri: `img${++n}` });
    if (u.pathname === "/product/202309/products" && opts.method === "POST") {
      const b = JSON.parse(opts.body);
      return ok({ product_id: "P9", skus: b.skus.map((s, i) => ({ id: `Z${i + 1}`, seller_sku: s.seller_sku })) });
    }
    return { ok: false, status: 404, json: async () => ({ code: 1, message: "nope" }) };
  });
  P.setPhotoTools(async (url) => { fetched.push(url); return Buffer.from("jpg"); }, async (b) => b);
  const list = require("../tiktok-photos.json").lists["p-family"];
  const r = await P.publish("p-family");
  assert.equal(fetched.length, list.length);
  assert.match(fetched[0], /^https:\/\/littlehivehouse\.com\/assets\/feed\/custom\/pz-family\.jpg\?v=\d+$/);
  assert.ok(fetched.every((u) => !/etsy\//.test(u)));                        // never Etsy's pictures
  const sent = JSON.parse(calls.find((c) => c.p === "/product/202309/products").body);
  assert.equal(sent.main_images.length, list.length);
  assert.ok(sent.skus.every((s) => !s.sales_attributes[0].sku_img));
  assert.equal(r.product.skus["p-family-pack10"], "Z4");
  assert.equal(r.product.price, 6);
  // every pack product has its photos listed, and every listed file is in the repo
  const fs = require("fs"), path = require("path");
  const L = require("../etsy-listings.json").listings.filter((l) => l.kind === "photo" || l.kind === "custom");
  const lists = require("../tiktok-photos.json").lists;
  for (const l of L) {
    assert.ok(lists[l.id] && lists[l.id].length >= 5 && lists[l.id].length <= 9, l.id);
    for (const f of lists[l.id]) assert.ok(have(path.join(__dirname, "..", "..", f)), f);
  }
});
