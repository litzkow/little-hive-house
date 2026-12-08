"use strict";
const { have } = require("./_have");
/* Amazon kits (amazon-kits.js, 6 Dec 2026): one family per collection, kit-<collection> and kit-<collection>-<n> for
   3, 7, 10 and 20 magnets; the designs picked by their numbers on the collection's charts (English one of each Faith
   phrase); nothing goes on sale before the owners approve the prices; the main photo is n magnets on white. */
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");

const LISTINGS = require("../etsy-listings.json").listings.filter((l) => l.kind === "design");
const byId = (id) => LISTINGS.find((l) => l.id === id);
const K = () => require("../amazon-kits")._internal;

test("kits: the designs in the collection's order; Faith keeps only the English one of each phrase", () => {
  const { kitDesigns } = K();
  assert.deepEqual(kitDesigns("fall"), byId("fall").designs);
  const f = byId("faith-christian");
  const d = kitDesigns("faith-christian");
  assert.equal(d.length, f.variations[0].options.length);
  assert.ok(d.every((s) => !/-(pt|es|fr|zh|ko|ru|vi|fil|ar)$/.test(s)), d.join(","));
  assert.deepEqual(kitDesigns("nope"), []);
});

test("kits: a family per collection, every title under 75 characters, the size in each child, a chart for every 30", () => {
  const { bodies, KIT, charts } = K();
  for (const l of LISTINGS) {
    const b = bodies(l);
    assert.deepEqual(b.map((x) => x.sku), [`kit-${l.id}`, ...KIT.sizes.map((n) => `kit-${l.id}-${n}`)]);
    for (const x of b) {
      const t = x.body.attributes.item_name[0].value;
      assert.ok(t.length <= 75 && /Pick Your Own Set/.test(t), t);
      assert.ok(!/free shipping/i.test(JSON.stringify(x.body)), "no shipping words on the page");
    }
    for (const x of b.slice(1)) {
      assert.equal(x.body.attributes.number_of_items[0].value, x.n);
      assert.equal(x.body.attributes.purchasable_offer[0].our_price[0].schedule[0].value_with_tax, KIT.prices[x.n]);
      assert.equal(x.body.attributes.child_parent_sku_relationship[0].parent_sku, `kit-${l.id}`);
      assert.match(x.body.attributes.main_product_image_locator[0].media_location, new RegExp(`kit=${l.id}&n=${x.n}`));
    }
    for (let p = 1; p <= charts(l.id); p++) assert.ok(have(path.join(__dirname, `../../assets/feed/amazon-kits/${l.id}-${p}.jpg`)), `${l.id}-${p}`);
  }
});

test("kits: cheaper per magnet as the set grows; nothing goes on sale before the prices are approved", async () => {
  const { KIT } = K();
  const each = KIT.sizes.map((n) => KIT.prices[n] / n);
  for (let i = 1; i < each.length; i++) assert.ok(each[i] < each[i - 1], JSON.stringify(each));
  if (!KIT.approved) await assert.rejects(() => require("../amazon-kits").send("fall", { preview: false }), /not approved/);
});

let hasSharp = true;
try { require.resolve("sharp"); } catch (e) { hasSharp = false; }
test("kit photo: odd sizes or names get nothing; n magnets on white", { skip: !hasSharp && "sharp isn't installed here" }, async () => {
  process.env.SITE_URL = "https://littlehivehouse.com";
  const sharp = require("sharp");
  const I = require("../amazon-image");
  const art = await sharp({ create: { width: 600, height: 600, channels: 3, background: "#1f6b3a" } }).webp().toBuffer();
  let asked = 0;
  I.setFetch(async (u) => { asked++; return u.includes("/assets/art/") ? art : null; });
  assert.equal(await I.drawKit("fall", 5), null);
  assert.equal(await I.drawKit("../x", 7), null);
  assert.equal(asked, 0);
  const buf = await I.drawKit("fall", 7);
  const meta = await sharp(buf).metadata();
  assert.equal(meta.width, 2000);
  const { data } = await sharp(buf).extract({ left: 0, top: 0, width: 10, height: 10 }).raw().toBuffer({ resolveWithObject: true });
  assert.ok(data.every((v) => v >= 250), "corner is white");
  const res = { s: 0, h: {}, status(n) { this.s = n; return this; }, set(k, v) { this.h[k] = v; }, send(b) { this.b = b; } };
  await I.handle({ method: "GET", query: { kit: "fall", n: "7" } }, res);
  assert.equal(res.s, 200);
});

test("packs: photo, Personalize and business families with the approved sizes and prices, titles under 75, no Etsy words", () => {
  const { SETS_LISTINGS, setBodies, familyOf, SETS, setImages } = K();
  const fams = { photo: 0, personal: 0, business: 0 };
  for (const l of SETS_LISTINGS()) {
    const f = familyOf(l);
    fams[f]++;
    const b = setBodies(l);
    assert.deepEqual(b.map((x) => x.sku), [`set-${l.id}`, ...SETS[f].sizes.map((n) => `set-${l.id}-${n}`)]);
    for (const x of b) {
      const a = x.body.attributes;
      assert.ok(a.item_name[0].value.length <= 75, a.item_name[0].value);
      const all = JSON.stringify(a).replace(/"media_location":"[^"]*"/g, "").toLowerCase();
      assert.ok(!/etsy|free shipping|free us shipping/.test(all), `${x.sku}: no Etsy or shipping words`);
      assert.ok(Buffer.byteLength(a.generic_keyword[0].value) <= 249);
    }
    for (const x of b.slice(1)) assert.equal(x.body.attributes.purchasable_offer[0].our_price[0].schedule[0].value_with_tax, SETS[f].prices[x.n]);
    const imgs = setImages(l);
    assert.ok(imgs.length >= 2 && imgs.length <= 8, `${l.id} ${imgs.length}`);
    // never the last two Etsy photos of a Personalize or business listing (prices and shipping on them)
    if (f !== "photo") assert.ok(!imgs.some((u) => new RegExp(`/${l.images - 1}\\.jpg|/${l.images}\\.jpg`).test(u)), l.id);
  }
  assert.deepEqual(Object.values(fams).map((n) => n > 0), [true, true, true]);
  // the Etsy photo files exist for every one used
  for (const l of SETS_LISTINGS()) for (const u of setImages(l)) {
    // the last one is the shop's "Choose your magnets" photo, the same on every listing (8 Dec 2026)
    if (/choose-your-magnets\.jpg/.test(u)) continue;
    const f = u.split("/etsy/img/")[1].split("?")[0];
    assert.ok(have(path.join(__dirname, "../../etsy/img", f)), f);
  }
});

test("packs: the main picture's tiles; nothing for sizes that aren't sold", () => {
  const { setTiles } = K();
  assert.equal(setTiles("photo-magnets", 4).length, 4);
  assert.equal(setTiles("photo-magnets", 25).length, 25);
  assert.equal(setTiles("biz-pizza", 250).length, 16);
  assert.equal(setTiles("p-family", 3), null);
  assert.equal(setTiles("fall", 3), null);
  for (const l of K().SETS_LISTINGS()) for (const t of setTiles(l.id, K().SETS[K().familyOf(l)].sizes[0])) {
    assert.ok(have(path.join(__dirname, "../..", t[0])), t[0]);
  }
});

test("every kit and pack ends with the \"Choose your magnets\" photo, never more than 8 other photos", () => {
  const { bodies, setBodies, SETS_LISTINGS } = K();
  const ls = require("../etsy-listings.json").listings;
  const check = (it) => {
    const others = Object.keys(it.body.attributes).filter((k) => /^other_product_image_locator_/.test(k)).sort((a, b) => Number(a.split("_").pop()) - Number(b.split("_").pop()));
    assert.ok(others.length >= 1 && others.length <= 8, `${it.sku} ${others.length}`);
    assert.match(it.body.attributes[others[others.length - 1]][0].media_location, /choose-your-magnets\.jpg/, it.sku);
  };
  for (const l of ls.filter((x) => x.kind === "design").slice(0, 5)) bodies(l).filter((x) => !x.parent).forEach(check);
  for (const l of SETS_LISTINGS()) setBodies(l).filter((x) => !x.parent).forEach(check);
});
