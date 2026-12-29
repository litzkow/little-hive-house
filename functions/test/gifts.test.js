"use strict";
const { have } = require("./_have");
/* The gift magnets (5 Dec 2026): how many each order gets, which ones (new ones for a customer who comes back), saved
   once on the order, and printed at the end of its sheet only. */
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const { FakeDB } = require("./fakes");
const deps = require("../deps");
const G = require("../gifts");
const P = require("../printsheet");

const design = (n) => ({ kind: "design", id: "fall/x", collection: "fall", title: "X", qty: n, unit: 5 });

test("there are 100 gift designs, each with its print and admin pictures", () => {
  assert.equal(G.DESIGNS.length, 100);
  assert.equal(new Set(G.DESIGNS.map((d) => d.slug)).size, 100);
  const root = path.join(__dirname, "..", "..");
  for (const d of G.DESIGNS) {
    assert.match(d.slug, /^[a-z0-9-]+$/);
    assert.match(d.bg, /^#[0-9A-F]{6}$/i);
    assert.ok(have(path.join(root, "assets", "print", "_gift", `${d.slug}.jpg`)), d.slug);
    assert.ok(have(path.join(root, "assets", "art", "_gift", `${d.slug}.webp`)), d.slug);
  }
});

test("giftCount: 1 to 9 magnets -> 1, 10 to 19 -> 2, 20 or more -> 3 (never more), nothing to print -> 0", () => {
  const r = G.ruleOf({});
  assert.deepEqual(r, { base: 1, every: 10, max: 3 });
  assert.deepEqual([0, 1, 9, 10, 19, 20, 29, 40, 200].map((m) => G.giftCount(m, r)), [0, 1, 1, 2, 2, 3, 3, 3, 3]);
  // the owners' own numbers (Settings › Supplies)
  assert.equal(G.giftCount(50, G.ruleOf({ giftMagnets: 2, giftEvery: 0, giftMax: 5 })), 2);
  assert.equal(G.giftCount(50, G.ruleOf({ giftMax: 0 })), 0);
  assert.equal(G.giftCount(50, G.ruleOf({ giftMax: 99 })), 6, "the cap itself is capped at 10; 1 + 5 here");
});

test("customerKey: email first, else name + ZIP; Amazon orders (no buyer data) have none", () => {
  assert.equal(G.customerKey({ email: " Ana@Mail.com " }), "e:ana@mail.com");
  assert.equal(G.customerKey({ shipping: { name: "Ana  Silva", address: { postal_code: "30301-1234" } } }), "n:ana silva|30301");
  assert.equal(G.customerKey({ name: "Amazon customer", shipping: { name: "", address: { postal_code: "30301" } } }), null);
});

test("pick: different designs, new ones first for a customer who comes back, the same picks for the same order", () => {
  const a = G.pick(3, [], "order-1");
  assert.equal(new Set(a.map((g) => g.id)).size, 3);
  assert.deepEqual(G.pick(3, [], "order-1"), a, "steady");
  const had = G.DESIGNS.slice(0, 99).map((d) => `_gift/${d.slug}`);
  const b = G.pick(2, had, "order-2");
  assert.equal(b[0].id, `_gift/${G.DESIGNS[99].slug}`, "the one they never had comes first");
  assert.ok(had.includes(b[1].id), "then one they had, when every design was given already");
  assert.equal(a[0].border, G.DESIGNS.find((d) => `_gift/${d.slug}` === a[0].id).bg);
});

test("pick: nothing repeats in the shop until all 100 went out; the least used come next; the background changes", () => {
  let used = [];
  for (let i = 0; i < 100; i++) {
    const [g] = G.pick(1, [], `amazon-${i}`, G.DESIGNS, used);
    assert.ok(!used.includes(g.id), `order ${i} repeats ${g.id}`);
    if (i < 40) assert.ok(!used.slice(0, 4).some((id) => G.DESIGNS.find((d) => `_gift/${d.slug}` === id).bg === g.border), `order ${i}: same background as a recent one`);
    used = [g.id].concat(used);
  }
  const [again] = G.pick(1, [], "101", G.DESIGNS, used.concat(used.slice(1)));
  assert.equal(again.id, used[0], "the one that went out only once");
});

test("ensure: Amazon orders (no customer data) never get a design another order had; look shows them before printing", async () => {
  const A = require("../admin");
  const db = new FakeDB();
  deps.set({ db });
  try {
    const seen = new Set();
    for (let i = 0; i < 60; i++) {
      db.docs.set(`orders/a${i}`, { number: `LHH-${i}`, status: "paid", source: "amazon", createdAt: `2026-12-29T10:${String(i).padStart(2, "0")}:00Z`, items: [design(1)] });
      const r = await A.adminGiftSwap({ orderId: `a${i}`, look: true }, { uid: "admin1", token: { admin: true, email: "o@lhh.com" } });
      assert.equal(r.printGifts.length, 1);
      assert.deepEqual(db.docs.get(`orders/a${i}`).printGifts, r.printGifts, "saved");
      assert.ok(!seen.has(r.printGifts[0].id), "never repeated");
      assert.equal(Object.keys(r.used).length, seen.size);
      seen.add(r.printGifts[0].id);
    }
  } finally {
    deps.reset();
  }
});

test("planTiles: the saved gifts go at the end of the sheet, not on the slip; in Print together they carry the order number", () => {
  const order = { number: "LHH-1001", items: [design(4)], printGifts: G.pick(1, [], "x") };
  const p = P.planTiles(order);
  assert.equal(p.tiles.length, 5);
  const t = p.tiles[4];
  assert.deepEqual([t.collection, t.label, t.border], ["_gift", "Gift", order.printGifts[0].border]);
  assert.equal(P.slipRows(order).length, 1, "the slip lists only what was bought");
  const b = P.planBatch([{ id: "a", order }]);
  assert.equal(b.tiles[4].label, "LHH-1001");
  assert.equal(P.planTiles({ items: [design(1)], printGifts: [{ id: "../etc/passwd" }] }).tiles.length, 1, "odd ids are dropped");
});

test("ensure: chooses once and saves; a returning customer gets other designs; shipped orders and saved choices stay as they are", async () => {
  const db = new FakeDB();
  deps.set({ db });
  try {
    db.docs.set("orders/o1", { number: "LHH-1001", status: "paid", email: "ana@mail.com", items: [design(12)] });
    const ref = db.collection("orders").doc("o1");
    const o1 = await G.ensure(ref, "o1", (await ref.get()).data());
    assert.equal(o1.printGifts.length, 2, "12 magnets -> 2 gifts");
    assert.equal(db.docs.get("orders/o1").giftKey, "e:ana@mail.com");
    assert.deepEqual(db.docs.get("orders/o1").printGifts, o1.printGifts);
    const again = await G.ensure(ref, "o1", (await ref.get()).data());
    assert.deepEqual(again.printGifts, o1.printGifts, "chosen once");

    db.docs.set("orders/o2", { number: "LHH-1002", status: "paid", email: "ANA@mail.com", items: [design(25)] });
    const ref2 = db.collection("orders").doc("o2");
    const o2 = await G.ensure(ref2, "o2", (await ref2.get()).data());
    assert.equal(o2.printGifts.length, 3);
    for (const g of o2.printGifts) assert.ok(!o1.printGifts.some((x) => x.id === g.id), "nothing she already got");

    db.docs.set("orders/o3", { number: "LHH-1003", status: "shipped", email: "b@mail.com", items: [design(3)] });
    const ref3 = db.collection("orders").doc("o3");
    const o3 = await G.ensure(ref3, "o3", (await ref3.get()).data());
    assert.equal(o3.printGifts, undefined, "already shipped: nothing added");

    db.docs.set("settings/supplies", { giftMax: 0 });
    db.docs.set("orders/o4", { number: "LHH-1004", status: "paid", email: "c@mail.com", items: [design(3)] });
    const ref4 = db.collection("orders").doc("o4");
    assert.deepEqual((await G.ensure(ref4, "o4", (await ref4.get()).data())).printGifts, [], "gifts turned off");
  } finally {
    deps.reset();
  }
});

test("adminGiftSwap: the owner swaps one gift for another design; the sheet is made again; repeats and odd input are refused", async () => {
  const A = require("../admin");
  const ADMIN = { uid: "admin1", token: { admin: true, email: "owner@lhh.com" } };
  const db = new FakeDB();
  deps.set({ db });
  try {
    const gifts = G.pick(2, [], "s");
    db.docs.set("orders/s", { number: "LHH-1009", status: "paid", items: [design(12)], printGifts: gifts, printSheet: { v: 12, path: "x" } });
    const other = G.DESIGNS.find((d) => !gifts.some((g) => g.id === `_gift/${d.slug}`));
    const r = await A.adminGiftSwap({ orderId: "s", index: 1, slug: other.slug }, ADMIN);
    assert.deepEqual(r.printGifts[1], { id: `_gift/${other.slug}`, title: other.title, border: other.bg });
    assert.deepEqual(r.printGifts[0], gifts[0], "the other one stays");
    const saved = db.docs.get("orders/s");
    assert.equal(saved.printSheet.v, 0, "the sheet is made again on the next download");
    await assert.rejects(A.adminGiftSwap({ orderId: "s", index: 0, slug: other.slug }, ADMIN), /already has/);
    await assert.rejects(A.adminGiftSwap({ orderId: "s", index: 5, slug: other.slug }, ADMIN), /isn't on this order/);
    await assert.rejects(A.adminGiftSwap({ orderId: "s", index: 0, slug: "nope" }, ADMIN), /doesn't exist/);
    await assert.rejects(A.adminGiftSwap({ orderId: "s", index: 0, slug: other.slug }, { uid: "x", token: {} }));
  } finally {
    deps.reset();
  }
});

test("Hive Admin's copy of the gift list is the same as the server's", () => {
  const root = path.join(__dirname, "..", "..");
  assert.equal(fs.readFileSync(path.join(root, "admin", "gift-designs.json"), "utf8"), fs.readFileSync(path.join(root, "functions", "gift-designs.json"), "utf8"));
});
