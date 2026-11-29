"use strict";
/* Faith listings have two menus, "Phrase" and "Language" (Etsy takes at most 70 options in a listing; a faith has 150 to
   190 designs): the Etsy inventory, the TikTok SKUs and the orders all count the design the same way,
   n = (phrase - 1) * languages + language. */
const test = require("node:test");
const assert = require("node:assert/strict");

const L = () => require("../etsy-listings.json").listings;
const faith = () => L().find((x) => x.id === "faith-jewish");

test("the faith listings: two menus, 10 languages, the designs in menu order, within Etsy's limits", () => {
  const ids = L().filter((x) => x.section === "Faith").map((x) => x.id);
  assert.equal(ids.length, 10);
  for (const l of L().filter((x) => x.section === "Faith")) {
    const [p, g] = l.variations;
    assert.equal(p.name, "Phrase");
    assert.equal(g.name, "Language");
    assert.equal(g.options.length, 10);
    assert.equal(l.designs.length, p.options.length * g.options.length);
    assert.ok(p.options.length + g.options.length <= 70 && l.designs.length <= 400);
    assert.ok([...p.options, ...g.options].every((o) => o.length <= 20));
    assert.ok(l.images >= 5);
  }
});

test("Etsy inventory: one product per phrase and language, two properties, sku counted the same way", () => {
  const { inventory } = require("../etsy")._internal;
  const l = faith();
  const inv = inventory(l, 1);
  assert.equal(inv.products.length, l.designs.length);
  assert.deepEqual(inv.sku_on_property, [513, 514]);
  const p = inv.products[2 * 10 + 6];    // 3rd phrase, Chinese
  assert.equal(p.sku, "faith-jewish-27");
  assert.deepEqual(p.property_values.map((v) => v.values[0]), [l.variations[0].options[2], "Chinese"]);
  assert.equal(p.offerings[0].price, Number(l.price));
});

test("an Etsy order with a phrase and a language is the right design", () => {
  const { itemFor } = require("../etsy-orders");
  const l = faith();
  const it = itemFor({ listing_id: 1, quantity: 2, price: { amount: 575, divisor: 100 },
    variations: [{ formatted_name: "Phrase", formatted_value: l.variations[0].options[1] }, { formatted_name: "Language", formatted_value: "Korean" }] }, l);
  assert.equal(it.kind, "design");
  assert.equal(it.id, l.designs[1 * 10 + 7]);
  assert.match(it.id, /^faith-jewish\/shabbat-shalom-ko$/);
  assert.equal(it.qty, 2);
  const bad = itemFor({ listing_id: 1, quantity: 1, price: { amount: 575, divisor: 100 },
    variations: [{ formatted_name: "Phrase", formatted_value: l.variations[0].options[1] }, { formatted_name: "Language", formatted_value: "Klingon" }] }, l);
  assert.equal(bad.kind, "custom");
});

test("TikTok: one SKU per phrase and language, two attributes, the phrase's picture, seller_sku like Etsy", () => {
  const P = require("../tiktok-products")._internal;
  const l = faith();
  const pics = l.variations[0].options.map((_, i) => `p${i}`);
  const b = P.body(l, ["m1"], pics, "wh");
  assert.equal(b.skus.length, l.designs.length);
  const s = b.skus[2 * 10 + 6];
  assert.equal(s.seller_sku, "faith-jewish-27");
  assert.deepEqual(s.sales_attributes.map((a) => [a.name, a.value_name]), [["Phrase", l.variations[0].options[2]], ["Language", "Chinese"]]);
  assert.equal(s.sales_attributes[0].sku_img.uri, "p2");
  assert.equal(s.sales_attributes[1].sku_img, undefined);
});
