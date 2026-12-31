"use strict";
/* The paper listings on Etsy (etsy-paper.json) and their orders: every number is a real piece, every price is filled in. */
const test = require("node:test"), assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");
const E = require("../etsy")._internal, EO = require("../etsy-orders"), P = require("../pricing"), S = require("../papersheet");
const L = require("../etsy-paper.json").listings, get = (id) => L.find((l) => l.id === id);
const vars = (o) => Object.entries(o).map(([formatted_name, formatted_value]) => ({ formatted_name, formatted_value }));
const line = (o, price = 1000, quantity = 1) => ({ transaction_id: 1, listing_id: 5, title: "x", quantity, price: { amount: price, divisor: 100 }, variations: vars(o) });

test("every listing: Etsy's limits, a real piece behind each number, a price for each choice", () => {
  assert.equal(new Set(L.map((l) => l.id)).size, L.length);
  assert.equal(new Set(L.map((l) => l.title)).size, L.length);
  for (const l of L) {
    assert.ok(l.title.length <= 140 && l.tags.length === 13 && l.tags.every((t) => t.length <= 20), l.id);
    assert.ok(l.images >= 4 && l.images <= 10, l.id);
    const inv = E.inventory(l, 1), skus = inv.products.map((p) => p.sku);
    assert.ok(inv.products.length <= 400 && new Set(skus).size === skus.length, l.id);
    assert.ok(inv.products.every((p) => p.offerings[0].price >= 5), l.id);
    if (l.kind !== "paper-own") for (const d of l.designs) assert.ok(P.paperItem(d), d);
    if (l.kind === "paper") for (const d of l.designs) for (const k of l.langs) if (k !== "en") assert.ok(P.paperItem(`${d}-${k}`), `${d}-${k}`);
    for (const q of l.questions || []) assert.ok(q.question_text.length <= 45 && q.instructions.length <= 200, l.id);
  }
});
test("prices never below the site's", () => {
  const T = P.loadCatalog().paper.types;
  for (const l of L.filter((x) => x.grid)) l.grid.forEach((r, i) => r.forEach((p, j) => assert.ok(p >= T[P.STICKER_SIZE[l.sizes[j]]].packs[i][1], l.id)));
  for (const l of L.filter((x) => x.kind === "paper-pack" && !x.grid)) l.counts.forEach((n, i) => assert.ok(l.variations[0].prices[i] >= T[l.type].deals.find((d) => d[0] === n)[1], l.id));
});
test("the numbers the buyer writes", () => {
  assert.deepEqual(EO.readNumbers("1, 4 x2, 17 Spanish and 23").map((x) => x.n + (x.lang || "")), ["1", "4", "4", "17es", "23"]);
  assert.deepEqual(EO.readNumbers("#3 #5\n12").map((x) => x.n), [3, 5, 12]);
});
test("a card in Spanish, a sticker pack, a pack with a wrong number, a personalized card", () => {
  const c = get("card-mom"), a = EO.itemFor(line({ Design: c.variations[0].options[1], Language: "Spanish" }, 550), c);
  assert.equal(a.id, c.designs[1] + "-es"); assert.equal(a.kind, "paper"); assert.equal(a.unit, 5.5);
  const s = get("sticker-cute"), b = EO.itemFor(line({ Pack: "6 stickers", Size: "4 x 4 inches", "Design numbers": "1, 4 x2, 17, 23, 30" }), s);
  assert.equal(b.type, "sticker-xl"); assert.deepEqual(b.set, [1, 4, 4, 17, 23, 30].map((n) => s.designs[n - 1])); assert.ok(!/CHECK/.test(b.notes));
  assert.equal(S.plan({ items: [b] }, "sticker").length, 6);
  const bad = EO.itemFor(line({ Pack: "6 stickers", Size: "2 x 2 inches", "Design numbers": "1, 2, 900" }), s);
  assert.match(bad.notes, /CHECK THE NUMBERS: the pack has 6, and I read 2 \(1 not/);
  const m = get("bookmark-mix"), k = EO.itemFor(line({ "How many": "3 bookmarks", "Design numbers": "2, 15 Spanish, 41" }, 1299), m);
  assert.equal(k.set[1], m.designs[14] + (P.paperItem(m.designs[14] + "-es") ? "-es" : "")); assert.equal(S.plan({ items: [k] }, "bookmark").length, 3);
  const o = get("own-card"), p = EO.itemFor(line({ "How many": "5 cards", "Design number": "3", "Your words": "Happy birthday, Emma &#39;27", "Message inside": "Love, Dad" }, 2299), o);
  assert.equal(p.base, o.designs[2]); assert.equal(p.words, "Happy birthday, Emma '27"); assert.equal(p.insideWords, "Love, Dad"); assert.equal(p.qty, 5); assert.equal(p.toMake, true);
});
test("the sheet of a personalized piece waits until it is made", async () => {
  await assert.rejects(S.build({ items: [{ kind: "paper", type: "card", custom: true, qty: 1 }] }, { kind: "card" }), /personalized piece to make first/);
});
test("adminPaperMade: only the owner's own upload, only that piece", async () => {
  const db = new FakeDB(); deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  db.docs.set("orders/etsy-1", { source: "etsy", status: "paid", items: [{ kind: "paper", type: "card", custom: true, qty: 1, toMake: true }] });
  const A = require("../admin"), me = { uid: "admin1", token: { admin: true, email: "o@lhh.com" } };
  await assert.rejects(A.adminPaperMade({ orderId: "etsy-1", index: 0, file: "uploads/other/x1/1.png" }, me), /upload/);
  await assert.rejects(A.adminPaperMade({ orderId: "etsy-1", index: 0, file: "uploads/admin1/x1/1.png" }, { uid: "u", token: {} }));
  await A.adminPaperMade({ orderId: "etsy-1", index: 0, file: "uploads/admin1/x1/1.png", inside: "uploads/admin1/x1/2.png", base: "cozy-cat", words: "Emma" }, me);
  const it = db.get("orders/etsy-1").items[0];
  assert.equal(it.file, "uploads/admin1/x1/1.png"); assert.equal(it.toMake, false); assert.equal(S.plan({ items: [it] }, "card")[0].front.path, it.file);
});
test("Etsy's categories: the ready-made ones, not craft supplies", () => {
  const t = E.paperTaxonomy([{ id: 1, name: "Craft Supplies & Tools", children: [{ id: 2, name: "Stickers", children: [] }] }, { id: 3, name: "Paper & Party Supplies", children: [{ id: 4, name: "Paper", children: [{ id: 5, name: "Greeting Cards", children: [] }, { id: 6, name: "Stickers", children: [] }] }] }]);
  assert.equal(t.card.id, 5); assert.equal(t.sticker.id, 6); assert.equal(t.bookmark, null);
});
