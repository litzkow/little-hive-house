"use strict";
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
    for (let p = 1; p <= charts(l.id); p++) assert.ok(fs.existsSync(path.join(__dirname, `../../assets/feed/amazon-kits/${l.id}-${p}.jpg`)), `${l.id}-${p}`);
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
