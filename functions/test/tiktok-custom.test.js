"use strict";
/* The TikTok buyer's page (tiktok-custom.js): a TikTok order with a photo pack and a Personalize pack comes in waiting;
   the customer finds it with the TikTok number and the ZIP (or the key of the owners' link), never a stranger; sends
   the photos (their own uploads, up to the pack) and the design (one of that kind), each once; the items end up like a
   site order's, the owners get a notification, and with nothing left the print sheet is made. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");

const BUYER = { uid: "guestTT", token: { firebase: { sign_in_provider: "anonymous" } } };
const L = () => require("../etsy-listings.json").listings;

const ORDER = (more = {}) => ({
  id: "5779990001", status: "AWAITING_SHIPMENT", create_time: 1795300000, paid_time: 1795300100,
  recipient_address: { name: "Ruth Gomes", address_line1: "9 Oak Rd", postal_code: "30184-1234", region_code: "US",
    district_info: [{ address_level_name: "State", address_name: "Georgia" }, { address_level_name: "City", address_name: "White" }] },
  payment: { original_total_product_price: "48.00", sub_total: "48.00", shipping_fee: "0", total_amount: "48.00", seller_discount: "0" },
  line_items: [
    { id: "a", sku_id: "K9", product_id: "P7", seller_sku: "photo-magnets-pack9", sale_price: "25.00", product_name: "Custom Photo Magnets", sku_name: "9 magnets" },
    { id: "b", sku_id: "K4", product_id: "P8", seller_sku: "p-family-pack4", sale_price: "18.00", product_name: "Family Name", sku_name: "4 magnets" },
    { id: "c", sku_id: "K1", product_id: "P1", seller_sku: "places-1", sale_price: "5.00", product_name: "USA Places", sku_name: "01" },
  ],
  packages: [{ id: "PK1" }], ...more,
});

async function setup(order = ORDER()) {
  Object.assign(process.env, { ADMIN_EMAILS: "owner@lhh.com", SITE_URL: "https://littlehivehouse.com" });
  const db = new FakeDB(), bucket = new FakeBucket();
  deps.set({ db, auth: new FakeAuth(), bucket });
  db.docs.set("tiktok/auth", { appSecret: "x".repeat(40), access: "TTP_a", refresh: "TTP_r", accessExpiresAt: Date.now() + 7 * 864e5, shopCipher: "GCP_c", shopId: "S1" });
  db.docs.set("meta/counters", { orderNumber: 1100 });
  db.docs.set("meta/vapid", { publicKey: "pub", privateKey: "priv" });
  db.docs.set("adminPush/phone1", { endpoint: "https://web.push.apple.com/x", keys: { p256dh: "p".repeat(60), auth: "a".repeat(20) }, uid: "admin1", prefs: {} });
  const pushes = [], builds = [];
  require("../push").setSender(async (sub, payload) => { pushes.push(JSON.parse(payload)); });
  require("../printsheet").setBuilder(async (id, o) => { builds.push(o); return { pdf: Buffer.from("%PDF"), slip: Buffer.from("%PDF"), pages: 1, sheets: 1, tiles: 9 }; });
  require("../autocrop")._set({ token: async () => { throw Object.assign(new Error("no vision in tests"), { status: 403 }); } });
  require("../tiktok").setTransport(async (url) => {
    const u = new URL(String(url));
    const ok = (data) => ({ ok: true, status: 200, json: async () => ({ code: 0, data }) });
    if (u.pathname === "/order/202309/orders/search") return ok({ orders: [order], next_page_token: "" });
    return { ok: false, status: 404, json: async () => ({ code: 1, message: "nope" }) };
  });
  await require("../tiktok-orders").importOrders();
  pushes.length = 0;   // the new-order alert
  const C = require("../tiktok-custom");
  return { db, bucket, pushes, builds, C, doc: () => db.docs.get("orders/tiktok-5779990001") };
}
const upload = (bucket, n, uid = BUYER.uid) => { const p = `uploads/${uid}/tt-5779990001-0/${n}.jpg`; bucket.files.set(p, { data: Buffer.from("jpg") }); return p; };
const photo = (path, more = {}) => ({ path, frame: "none", caption: "", crop: { x: 0.5, y: 0.5, z: 1 }, w: 3000, h: 4000, ...more });

test("a TikTok pack comes in waiting, with the key for the customer's link", async () => {
  const { doc } = await setup();
  const o = doc();
  assert.equal(o.items.length, 3);
  const [ph, pz, ds] = o.items;
  assert.deepEqual([ph.kind, ph.packSize, ph.price, ph.waiting, ph.photos.length, ph.tiktok.listing], ["photos", 9, 25, "photos", 0, "photo-magnets"]);
  assert.deepEqual([pz.kind, pz.id, pz.size, pz.price, pz.waiting, pz.tiktok.listing], ["package", "personal-4", 4, 18, "design", "p-family"]);
  assert.equal(ds.kind, "design");
  assert.equal(o.pricing.magnets, 9 + 4 + 1);
  assert.equal(o.tiktokCustom.waiting, 2);
  assert.match(o.tiktokCustom.key, /^[A-Za-z0-9_-]{16}$/);
  assert.match(o.adminNotes.map((n) => n.text).join(" "), /Waiting for the customer to send their photos and their design and words/);
  // nothing of the waiting packs is printed
  const plan = require("../printsheet").planTiles(o);
  assert.equal(plan.tiles.filter((t) => t.kind === "photo").length, 0);
  assert.equal(plan.skipped.length, 2);
});

test("find: the TikTok number with the ZIP or the link's key, never a guess", async () => {
  const { C, doc } = await setup();
  await assert.rejects(C.tiktokOrderFind({ order: "5779990001", zip: "30185" }, null, null), (e) => e.code === "not-found");
  await assert.rejects(C.tiktokOrderFind({ order: "5779990001" }, null, null), (e) => e.code === "not-found");
  await assert.rejects(C.tiktokOrderFind({ order: "5779990001", key: "x".repeat(16) }, null, null), (e) => e.code === "not-found");
  await assert.rejects(C.tiktokOrderFind({ order: "5779990002", zip: "30184" }, null, null), (e) => e.code === "not-found");
  await assert.rejects(C.tiktokOrderFind({ order: "LHH-1101", zip: "30184" }, null, null), (e) => e.code === "invalid-argument");
  const v = await C.tiktokOrderFind({ order: " 577 999 0001 ", zip: "30184" }, null, null);
  assert.equal(v.key, doc().tiktokCustom.key);
  assert.equal(v.name, "Ruth");
  assert.equal(v.open, true);
  assert.deepEqual(v.items.map((x) => [x.index, x.kind, x.done, x.magnets, x.max, x.set]), [[0, "photos", false, 9, 9, ""], [1, "design", false, 4, 0, "p-family"]]);
  const k = await C.tiktokOrderFind({ order: "5779990001", key: v.key }, null, null);
  assert.equal(k.items.length, 2);
});

test("send photos: the customer's own uploads, up to the pack, kept like a site order's", async () => {
  const { C, bucket, doc, pushes, builds } = await setup();
  const key = doc().tiktokCustom.key;
  const mine = [1, 2, 3].map((n) => upload(bucket, n));
  const theirs = upload(bucket, 1, "someoneElse");
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 0, photos: [photo(theirs)] }, BUYER, null), (e) => e.code === "invalid-argument");
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 0, photos: [photo(mine[0])] }, null, null), (e) => e.code === "unauthenticated");
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 0, photos: Array.from({ length: 10 }, () => photo(mine[0])) }, BUYER, null), (e) => /holds 9/.test(e.message));
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 0, photos: [photo("uploads/guestTT/tt/9.jpg")] }, BUYER, null), (e) => e.code === "failed-precondition");
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 0, photos: [photo(mine[0], { frame: "nope" })] }, BUYER, null), (e) => /unknown frame/.test(e.message));
  const frame = Object.entries(require("../catalog.json").frames).find(([, f]) => f.captionMax > 0)[0];
  const r = await C.tiktokOrderSend({ order: "5779990001", zip: "30184", index: 0, notes: "Mom in the middle",
    photos: [photo(mine[0], { frame, caption: "Grandma" }), photo(mine[1]), photo(mine[2])] }, BUYER, null);
  assert.deepEqual(r, { ok: true, left: 1, order: "5779990001" });
  const it = doc().items[0];
  assert.equal(it.waiting, undefined);
  assert.equal(it.photos.length, 3);
  assert.deepEqual([it.photos[0].frame, it.photos[0].caption, it.photos[0].w], [frame, "Grandma", 3000]);
  assert.equal(it.notes, "Mom in the middle");
  assert.ok(it.tiktok.sentAt);
  assert.equal(doc().tiktokCustom.waiting, 1);
  assert.equal(builds.length, 0);                 // still waiting for the design: no print sheet yet
  assert.equal(pushes.length, 1);
  assert.match(pushes[0].title, /TikTok: chegaram as fotos LHH-/);
  assert.match(pushes[0].body, /falta mais 1 item/);
  // once only
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 0, photos: [photo(mine[0])] }, BUYER, null), (e) => /already have/.test(e.message));
  // the print sheet now has the 9 magnets (3 photos repeated to fill the pack)
  assert.equal(require("../printsheet").planTiles(doc()).tiles.filter((t) => t.kind === "photo").length, 9);
});

test("send the design: one of that kind, their own logo only, then the order is ready and the sheet is made", async () => {
  const { C, bucket, doc, pushes, builds } = await setup();
  const key = doc().tiktokCustom.key;
  const fam = L().find((l) => l.id === "p-family").designs[2];
  const biz = L().find((l) => l.id === "biz-pizza").designs[0];
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 1, design: { slug: biz, text: {} } }, BUYER, null), (e) => /isn't one of this product's/.test(e.message));
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 1 }, BUYER, null), (e) => /pick a design/i.test(e.message));
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key, index: 2, design: { slug: fam, text: {} } }, BUYER, null), (e) => e.code === "invalid-argument");
  const logo = `uploads/${BUYER.uid}/d123/1.png`;
  bucket.files.set(logo, { data: Buffer.from("png") });
  // another of the Personalize themes is fine too (same price, same kind)
  const other = L().find((l) => l.id === "p-pets").designs[0];
  await C.tiktokOrderSend({ order: "5779990001", key, index: 0, photos: [photo(upload(bucket, 1))] }, BUYER, null);
  const r = await C.tiktokOrderSend({ order: "5779990001", key, index: 1,
    design: { slug: other, text: { name: "The Gomes", junk: { a: 1 } }, colors: { bg: "#ffffff", ink: "#000000", ac: "#f2a81d" }, logo, photo: "uploads/someoneElse/d1/2.jpg" } }, BUYER, null);
  assert.equal(r.left, 0);
  const it = doc().items[1];
  assert.equal(it.waiting, undefined);
  assert.equal(it.style, other);
  assert.deepEqual(it.design.text.name, "The Gomes");
  assert.equal(it.design.colors.ac, "#F2A81D");
  assert.equal(it.design.logo, logo);
  assert.equal(it.design.photo, undefined);
  assert.equal(doc().tiktokCustom.waiting, 0);
  assert.equal(builds.length, 1);                 // nothing left to wait for: the print sheet is made
  assert.match(pushes.at(-1).title, /TikTok: chegou o design/);
  assert.match(pushes.at(-1).body, /pronto para fazer/);
  // a Personalize design of its own listing works the same (checked above against a business one)
  assert.ok(L().find((l) => l.id === "p-family").designs.includes(fam));
});

test("a shipped order can't be changed on the page", async () => {
  const { C, db, bucket, doc } = await setup();
  const o = doc();
  db.docs.set("orders/tiktok-5779990001", { ...o, status: "shipped" });
  const v = await C.tiktokOrderFind({ order: "5779990001", key: o.tiktokCustom.key }, null, null);
  assert.equal(v.open, false);
  assert.match(v.reason, /on its way/);
  await assert.rejects(C.tiktokOrderSend({ order: "5779990001", key: o.tiktokCustom.key, index: 0, photos: [photo(upload(bucket, 1))] }, BUYER, null), (e) => e.code === "failed-precondition");
});

test("order numbers and ZIP codes are read the way people type them", () => {
  const I = require("../tiktok-custom")._internal;
  assert.equal(I.cleanOrderId("#576 461-413 038 785 752"), "576461413038785752");
  assert.equal(I.cleanOrderId("LHH-1042"), "");
  assert.equal(I.zip5("30184-1234"), "30184");
  assert.equal(I.zip5("3018"), "");
  assert.equal(I.setOf("biz-pizza"), "pizza");
  assert.equal(I.setOf("p-family"), "p-family");
});
