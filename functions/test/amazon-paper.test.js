"use strict";
/* The paper packs on Amazon (amazon-paper.json) and their orders: real pieces, Amazon's limits, nothing sold before the boxes exist. */
const test = require("node:test"), assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");
const M = require("../amazon-paper"), I = M._internal, P = require("../pricing"), S = require("../papersheet"), AO = require("../amazon-orders");
const D = require("../amazon-paper.json").families, TM = require("../amazon-listings")._internal;
const flat = (b) => JSON.stringify(b);

test("every family: titles, texts and search words inside Amazon's rules, a real piece behind each number", () => {
  assert.equal(new Set(D.map((f) => f.id)).size, D.length);
  const skus = D.flatMap((f) => I.kids(f).map((k) => k.sku));
  assert.equal(new Set(skus).size, skus.length); assert.ok(skus.every((s) => s.length <= 40));
  for (const f of D) {
    for (const t of [I.title(f), ...I.kids(f).map((k) => I.title(f, k))]) {
      assert.ok(t.length <= 75 && !/[!$?_{}^¬¦]/.test(t), t);
      const n = {}; for (const w of t.toLowerCase().split(/[^a-z0-9]+/).filter((x) => x && !/^(and|of|the)$/.test(x))) assert.ok((n[w] = (n[w] || 0) + 1) <= 2, t);
    }
    assert.equal(I.bullets(f).length, 5); assert.ok(I.bullets(f).some((b) => /AI tools/.test(b)), f.id);
    assert.ok(Buffer.byteLength(I.keywords(f)) <= 249);
    assert.doesNotMatch(I.bullets(f).join(" ") + I.description(f), /hand-?painted|we draw|drawn|free|shipping|etsy|waterproof/i, f.id);
    if (f.kind === "paper-pack") for (const d of f.designs) assert.ok(P.paperItem(d), d);
    assert.ok(f.photos >= 4 && f.photos <= 8);
  }
});
test("prices: the site's plus a fifth, never less", () => {
  const T = P.loadCatalog().paper.types;
  for (const f of D) for (const k of I.kids(f)) {
    const t = T[k.inches ? P.STICKER_SIZE[k.inches] : f.type], site = (t.packs || t.deals).find((x) => x[0] === k.n)[1];
    assert.ok(k.price >= site * 1.2 - 0.02 && k.price < site * 1.2 + 1, `${k.sku} ${k.price} ${site}`);
  }
});
test("no stock until it is opened", () => {
  const stock = (b) => b.filter((x) => !x.parent).map((x) => x.body.attributes.fulfillment_availability[0].quantity);
  assert.ok(stock(I.bodies(D[0])).every((q) => q === 0)); assert.ok(stock(I.bodies(D[0], 99)).every((q) => q === 99));
  assert.ok(!/undefined|NaN/.test(flat(D.map((f) => I.bodies(f)))));
});
test("an order: the pack waits for the numbers, then prints exactly those", async () => {
  const it = AO.itemFor({ SellerSKU: "paper-stickers-cute-6-3", QuantityOrdered: 1, ItemPrice: { Amount: "16.99" }, ASIN: "B0", OrderItemId: "1" });
  assert.equal(it.type, "sticker-big"); assert.equal(it.toPick, true); assert.equal(it.unit, 16.99);
  await assert.rejects(S.build({ items: [it] }, { kind: "sticker" }), /design numbers/);
  const f = I.get("stickers-cute");
  assert.match(M.pick(it, "1, 2, 3").error, /has 6, and I read 3/); assert.match(M.pick(it, "1,2,3,4,5,999").error, /no design 999/);
  assert.deepEqual(M.pick(it, "1, 4 x2, 17, 23, 30").set, [1, 4, 4, 17, 23, 30].map((n) => f.designs[n - 1]));
  const db = new FakeDB(); deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  db.docs.set("orders/amazon-1", { source: "amazon", status: "paid", items: [it] });
  const A = require("../admin"), me = { uid: "admin1", token: { admin: true, email: "o@lhh.com" } };
  await assert.rejects(A.adminPaperMade({ orderId: "amazon-1", index: 0, numbers: "1" }, me), /I read 1 number/);
  await assert.rejects(A.adminPaperMade({ orderId: "amazon-1", index: 0, numbers: "1,2,3,4,5,6" }, { uid: "u", token: {} }));
  await A.adminPaperMade({ orderId: "amazon-1", index: 0, numbers: "1,2,3,4,5,6" }, me);
  const got = db.get("orders/amazon-1").items[0];
  assert.equal(got.toPick, false); assert.equal(S.plan({ items: [got] }, "sticker").length, 6);
});
test("personalized cards: made in Hive Admin, like Etsy's", () => {
  const it = AO.itemFor({ SellerSKU: "paper-own-cards-5", QuantityOrdered: 2, ItemPrice: { Amount: "47.98" } });
  assert.equal(it.custom, true); assert.equal(it.toMake, true); assert.equal(it.qty, 10); assert.equal(it.unit, 4.8);
  assert.equal(M.fromSku("paper-nope-3"), null);
});
