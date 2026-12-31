"use strict";
/* "Print together" (Hive Admin, Orders): several orders share the magnet sheets, each piece labelled with its order;
   logo magnets only when the owner asks for them; one PDF with every packing slip. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");
const P = require("../printsheet");

const ADMIN = { uid: "admin1", token: { admin: true, email: "owner@lhh.com" } };
const design = (n) => ({ kind: "design", id: "fall/x", collection: "fall", title: "X", qty: n, unit: 5 });

test("planBatch: 4 + 5 magnets fit on one sheet; 4 + 6 take two and leave 8 empty spaces; no logo magnets unless asked", () => {
  const a = { id: "a", order: { number: "LHH-1001", items: [design(4)] } };
  const b = { id: "b", order: { number: "LHH-1002", items: [design(5)] } };
  const c = { id: "c", order: { number: "LHH-1003", items: [design(6)] } };
  let p = P.planBatch([a, b]);
  assert.equal(p.sheets, 1);
  assert.equal(p.spaces, 0);
  assert.equal(p.logos, 0);
  assert.deepEqual(p.tiles.map((t) => t.label), [...Array(4).fill("LHH-1001"), ...Array(5).fill("LHH-1002")]);
  p = P.planBatch([a, c]);
  assert.equal(p.sheets, 2);
  assert.equal(p.spaces, 8);
  assert.ok(!p.tiles.some((t) => t.label === "Logo"), "the empty spaces stay empty");
  p = P.planBatch([a, c], { logos: 1, logoStyle: "honey" });
  assert.equal(p.logos, 1);
  assert.equal(p.spaces, 7);
  const logo = p.tiles[p.tiles.length - 1];
  assert.equal(logo.collection, "_shop");
  assert.equal(logo.slug, "logo-honey");
  assert.equal(logo.border, "#F2A81D");
  assert.equal(P.planBatch([], { logos: 9 }).sheets, 1, "a sheet of logo magnets only");
  assert.equal(P.planBatch([], { logos: 999 }).logos, P.MAX_LOGOS);
  const x = P.planBatch([a], { extras: [{ id: "places/new-york-poster", qty: 2, title: "New York" }], logos: 1 });
  assert.equal(x.tiles.length, 7, "4 + 2 extras + 1 logo");
  assert.deepEqual(x.tiles.slice(4, 6).map((t) => [t.collection, t.slug, t.label]), [["places", "new-york-poster", "Extra"], ["places", "new-york-poster", "Extra"]]);
  assert.equal(x.tiles[6].label, "Logo");
  assert.equal(P.planBatch([], { extras: [{ id: "places/new-york-poster", qty: 500 }] }).extras, P.MAX_EXTRAS);
});

test("adminPrintBatch saves both PDFs and returns links; paid orders only; admins only", async () => {
  process.env.ADMIN_EMAILS = "owner@lhh.com";
  const db = new FakeDB(), bucket = new FakeBucket();
  db.docs.set("settings/supplies", { giftMax: 0 });   // gift magnets off here (gifts.test.js)
  deps.set({ db, auth: new FakeAuth(), bucket, getDownloadURL: async (f) => `https://dl.example/${f.name}` });
  db.docs.set("orders/a", { number: "LHH-1001", status: "paid", paidAt: "2026-11-05T10:00:00Z", items: [design(4)] });
  db.docs.set("orders/b", { number: "LHH-1002", status: "in_production", paidAt: "2026-11-04T10:00:00Z", items: [design(5)] });
  db.docs.set("orders/p", { number: "LHH-1003", status: "pending", items: [design(2)] });
  let seen = null;
  P.setBatchBuilder(async (entries, opts) => {
    seen = { numbers: entries.map((e) => e.order.number), opts };
    const plan = P.planBatch(entries, opts);
    return { pdf: Buffer.from("%PDF fake"), slip: Buffer.from("%PDF slips"), pages: plan.sheets, sheets: plan.sheets, perPage: 9, tiles: plan.tiles.length, spaces: plan.spaces, logos: plan.logos, numbers: plan.numbers, warnings: [] };
  });
  const A = require("../admin");
  const r = await A.adminPrintBatch({ orderIds: ["a", "b"], logos: 2 }, ADMIN);
  assert.deepEqual(seen.numbers, ["LHH-1002", "LHH-1001"], "oldest first");
  assert.equal(seen.opts.logos, 2);
  assert.equal(seen.opts.logoStyle, "cream");
  assert.equal(r.sheets, 2);
  assert.equal(r.tiles, 11);
  assert.ok(r.url && r.slipUrl);
  const saved = [...bucket.files.keys()].filter((k) => k.startsWith("orders/_batches/"));
  assert.equal(saved.length, 2);
  await assert.rejects(A.adminPrintBatch({ orderIds: ["a", "p"] }, ADMIN), /hasn't been paid/);
  await assert.rejects(A.adminPrintBatch({ orderIds: [] }, ADMIN), /at least one order/);
  // extra shop designs: only real catalog ids, the title from the catalog, works without orders
  const e = await A.adminPrintBatch({ orderIds: [], extras: [{ id: "places/new-york-poster", qty: 3, title: "x" }, { id: "nope/nothing", qty: 2 }, { id: "../etc", qty: 1 }] }, ADMIN);
  assert.deepEqual(seen.opts.extras, [{ id: "places/new-york-poster", qty: 3, title: "New York", coll: "USA Places" }]);
  assert.equal(e.tiles, 3);
  assert.equal(e.sheets, 1);
  await assert.rejects(A.adminPrintBatch({ orderIds: ["a"] }, { uid: "x", token: {} }));
  P.setBatchBuilder(null);
});

test("one order: the extras are kept on the order for printing only, in its own sheet and in later batches (2 Dec 2026)", async () => {
  process.env.ADMIN_EMAILS = "owner@lhh.com";
  const db = new FakeDB(), bucket = new FakeBucket();
  db.docs.set("settings/supplies", { giftMax: 0 });   // gift magnets off here (gifts.test.js)
  deps.set({ db, auth: new FakeAuth(), bucket, getDownloadURL: async (f) => `https://dl.example/${f.name}` });
  const photos = { kind: "photos", packSize: 4, qty: 1, photos: [1, 2, 3, 4].map((n) => ({ path: `uploads/u/${n}.jpg` })) };
  db.docs.set("orders/g", { number: "LHH-1006", status: "paid", paidAt: "2026-12-01T10:00:00Z", items: [photos, design(9)], printSheet: { v: P.SHEET_V, path: "orders/g/print-sheet.pdf" } });
  db.docs.set("orders/h", { number: "LHH-1007", status: "paid", paidAt: "2026-12-02T10:00:00Z", items: [design(1)] });
  let seen = null;
  P.setBatchBuilder(async (entries, opts) => {
    seen = { entries, opts };
    const plan = P.planBatch(entries, opts);
    return { pdf: Buffer.from("%PDF fake"), slip: Buffer.from("%PDF slips"), pages: plan.sheets, sheets: plan.sheets, perPage: 9, tiles: plan.tiles.length, spaces: plan.spaces, logos: plan.logos, extras: plan.extras, extraSheets: plan.extraSheets, numbers: plan.numbers, warnings: [] };
  });
  const A = require("../admin");
  const r = await A.adminPrintBatch({ orderIds: ["g"], extras: [{ id: "places/new-york-poster", qty: 2 }] }, ADMIN);
  assert.equal(r.tiles, 15, "13 of the order + 2 extras");
  assert.equal(r.extras, 2);
  assert.deepEqual(r.extraSheets, [2]);
  const o = db.docs.get("orders/g");
  assert.deepEqual(o.printExtras.map((x) => [x.id, x.qty, x.title]), [["places/new-york-poster", 2, "New York"]]);
  assert.equal(o.printSheet.v, 0, "the order's own PDF is made again with them");
  assert.equal(o.items.length, 2, "nothing added to the order's items (not on the slip, the weight or the totals)");
  // the order's own Magnets PDF has them after its magnets
  const own = P.planTiles(o);
  assert.equal(own.tiles.length, 15);
  assert.deepEqual(own.tiles.slice(13).map((t) => [t.collection, t.slug, t.label]), [["places", "new-york-poster", "Extra"], ["places", "new-york-poster", "Extra"]]);
  // printed with another order: they go after this order's magnets, labelled Extra
  await A.adminPrintBatch({ orderIds: ["g", "h"] }, ADMIN);
  const b = P.planBatch(seen.entries, seen.opts);
  assert.equal(b.tiles.length, 16);
  assert.equal(b.extras, 2);
  assert.deepEqual(b.tiles.slice(13, 15).map((t) => [t.label, t.order]), [["Extra", "LHH-1006"], ["Extra", "LHH-1006"]]);
  assert.equal(b.tiles[15].label, "LHH-1007");
  // removed in the dialog: gone from the order too
  await A.adminPrintBatch({ orderIds: ["g"], extras: [] }, ADMIN);
  assert.deepEqual(db.docs.get("orders/g").printExtras, []);
  assert.equal(P.planTiles(db.docs.get("orders/g")).tiles.length, 13);
  P.setBatchBuilder(null);
});

test("extras: each one can have its own border colour; without one they follow the order's colour for all", async () => {
  process.env.ADMIN_EMAILS = "owner@lhh.com";
  const db = new FakeDB(), bucket = new FakeBucket();
  db.docs.set("settings/supplies", { giftMax: 0 });   // gift magnets off here (gifts.test.js)
  deps.set({ db, auth: new FakeAuth(), bucket, getDownloadURL: async (f) => `https://dl.example/${f.name}` });
  db.docs.set("orders/k", { number: "LHH-1008", status: "paid", items: [design(1)], printBorders: { all: "#F7F0E3" } });
  P.setBatchBuilder(async (entries, opts) => {
    const plan = P.planBatch(entries, opts);
    return { pdf: Buffer.from("%PDF"), slip: Buffer.from("%PDF"), sheets: plan.sheets, perPage: 9, tiles: plan.tiles.length, extras: plan.extras, extraSheets: plan.extraSheets, numbers: plan.numbers, warnings: [] };
  });
  const A = require("../admin");
  await A.adminPrintBatch({ orderIds: ["k"], extras: [{ id: "places/new-york-poster", qty: 1, border: "#b3261e" }, { id: "places/statue-of-liberty", qty: 1 }, { id: "places/new-york-poster", qty: 1, border: "nonsense" }] }, ADMIN);
  const o = db.docs.get("orders/k");
  assert.equal(o.printExtras[0].border, "#B3261E");
  assert.equal(o.printExtras[1].border, undefined);
  const t = P.planTiles(o).tiles;
  assert.deepEqual(t.slice(1).map((x) => x.border), ["#B3261E", "#F7F0E3", "#F7F0E3"], "own colour, else the order's");
  // only the colour changed: saved again and the order's PDF made again
  await A.adminPrintBatch({ orderIds: ["k"], extras: [{ id: "places/new-york-poster", qty: 1, border: "auto" }, { id: "places/statue-of-liberty", qty: 1 }, { id: "places/new-york-poster", qty: 1 }] }, ADMIN);
  assert.equal(db.docs.get("orders/k").printExtras[0].border, "auto");
  P.setBatchBuilder(null);
});

test("adminPrintExtras: the order page changes the extras straight away (fewer, removed, border), admins only", async () => {
  process.env.ADMIN_EMAILS = "owner@lhh.com";
  const db = new FakeDB();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  db.docs.set("orders/m", { number: "LHH-1009", status: "paid", items: [design(1)], printSheet: { v: P.SHEET_V, path: "x.pdf" },
    printExtras: [{ id: "places/new-york-poster", qty: 2, title: "New York" }, { id: "places/statue-of-liberty", qty: 1, title: "Statue of Liberty" }] });
  const A = require("../admin");
  const r = await A.adminPrintExtras({ orderId: "m", extras: [{ id: "places/new-york-poster", qty: 1, border: "#000000" }] }, ADMIN);
  assert.deepEqual(r.printExtras.map((x) => [x.id, x.qty, x.border]), [["places/new-york-poster", 1, "#000000"]]);
  const o = db.docs.get("orders/m");
  assert.equal(o.printExtras.length, 1);
  assert.equal(o.printSheet.stale, "extras");
  await A.adminPrintExtras({ orderId: "m", extras: [] }, ADMIN);
  assert.deepEqual(db.docs.get("orders/m").printExtras, []);
  assert.equal(P.planTiles(db.docs.get("orders/m")).tiles.length, 1);
  await assert.rejects(A.adminPrintExtras({ orderId: "m", extras: [] }, { uid: "x", token: {} }));
  // two quick changes arriving out of order: the newer one stays
  await A.adminPrintExtras({ orderId: "m", seq: 200, extras: [{ id: "places/new-york-poster", qty: 1, border: "auto" }, { id: "places/statue-of-liberty", qty: 1, border: "auto" }] }, ADMIN);
  const late = await A.adminPrintExtras({ orderId: "m", seq: 100, extras: [{ id: "places/new-york-poster", qty: 1, border: "auto" }, { id: "places/statue-of-liberty", qty: 1 }] }, ADMIN);
  assert.equal(late.ignored, true);
  assert.deepEqual(db.docs.get("orders/m").printExtras.map((x) => x.border), ["auto", "auto"]);
});

test("reprint: only the picked photos, once each, with the border asked for; the order's sheets and extras stay", async () => {
  process.env.ADMIN_EMAILS = "owner@lhh.com";
  const db = new FakeDB();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket(), getDownloadURL: async (f) => `https://dl.example/${f.name}` });
  const ph = (k, n) => Array.from({ length: n }, (_, i) => ({ path: `uploads/u/${k}-${i}.jpg` }));
  const extras = [{ id: "places/new-york-poster", qty: 1, title: "New York" }];
  db.docs.set("orders/r", { number: "LHH-1010", status: "paid", items: [{ kind: "photos", packSize: 9, qty: 1, photos: ph("a", 9), border: "#FFFFFF" }, { kind: "photos", packSize: 4, qty: 1, photos: ph("b", 4) }],
    printSheet: { v: P.SHEET_V, path: "x.pdf" }, printExtras: extras });
  let seen = null;
  P.setBatchBuilder(async (entries, opts) => {
    seen = P.planBatch(entries, opts);
    return { pdf: Buffer.from("%PDF"), slip: Buffer.from("%PDF"), sheets: seen.sheets, perPage: 9, tiles: seen.tiles.length, extras: seen.extras, extraSheets: seen.extraSheets, numbers: seen.numbers, warnings: [] };
  });
  const A = require("../admin");
  const r = await A.adminPrintBatch({ orderIds: ["r"], reprint: { photos: ["0:2", "0:8", "1:0", "1:3", "1:1", "9:9", "x"], border: "#000000" } }, ADMIN);
  assert.equal(r.tiles, 5);
  assert.deepEqual(seen.tiles.map((t) => t.path), ["uploads/u/a-2.jpg", "uploads/u/a-8.jpg", "uploads/u/b-0.jpg", "uploads/u/b-1.jpg", "uploads/u/b-3.jpg"]);
  assert.ok(seen.tiles.every((t) => t.border === "#000000"), "black, even over the item's own white");
  const o = db.docs.get("orders/r");
  assert.deepEqual(o.printExtras, extras);
  assert.equal(o.printSheet.v, P.SHEET_V);
  await assert.rejects(A.adminPrintBatch({ orderIds: ["r"], reprint: { photos: [] } }, ADMIN), /Pick at least one photo/);
  P.setBatchBuilder(null);
});

test("everything waiting: paper of several orders shares the sheets too, and the orders are remembered as printed (31 Dec 2026)", async () => {
  process.env.ADMIN_EMAILS = "owner@lhh.com";
  const db = new FakeDB(), bucket = new FakeBucket();
  db.docs.set("settings/supplies", { giftMax: 0 });
  deps.set({ db, auth: new FakeAuth(), bucket, getDownloadURL: async (f) => `https://dl.example/${f.name}` });
  const sticker = (n, more) => ({ kind: "paper", type: "sticker", id: "sticker/faith-sikh/chardi-kala", size: "2 × 2 in", qty: n, title: "Chardi Kala", ...more });
  db.docs.set("orders/a", { number: "LHH-1016", status: "paid", paidAt: "2026-12-30T10:00:00Z", items: [design(5), sticker(5)] });
  db.docs.set("orders/b", { number: "LHH-1017", status: "paid", paidAt: "2026-12-31T10:00:00Z", lang: "pt", items: [design(1), sticker(6)] });
  P.setBatchBuilder(async (entries, opts) => {
    const plan = P.planBatch(entries, opts);
    return { pdf: Buffer.from("%PDF fake"), slip: null, sheets: plan.sheets, perPage: 9, tiles: plan.tiles.length, spaces: plan.spaces, logos: 0, numbers: plan.numbers, warnings: [] };
  });
  const S = require("../papersheet");
  let fails = false;
  S.setBuilder(async (order, { kind }) => {
    if (fails) throw new Error("no");
    const pieces = S.plan(order, kind);
    return { pdf: Buffer.from("%PDF paper"), sheets: S.pages(pieces, kind).length, pieces: pieces.length, seen: pieces };
  });
  const A = require("../admin");
  const r = await A.adminPrintBatch({ orderIds: ["a", "b"] }, ADMIN);
  assert.equal(r.sheets, 1, "6 magnets on one sheet");
  assert.deepEqual(r.paper.map((p) => [p.kind, p.pieces, p.sheets, p.numbers]), [["sticker", 11, 1, ["LHH-1016", "LHH-1017"]]], "11 stickers on one sheet, not two");
  assert.ok(r.paper[0].url);
  assert.ok(db.docs.get("orders/a").printedAt && db.docs.get("orders/b").printedAt);
  // a kind that fails doesn't stop the magnets, and the orders keep waiting
  db.docs.set("orders/c", { number: "LHH-1018", status: "paid", items: [design(1), sticker(1)] });
  fails = true;
  const f = await A.adminPrintBatch({ orderIds: ["c"] }, ADMIN);
  assert.ok(f.url && f.paper[0].error && !f.paper[0].url);
  assert.equal(db.docs.get("orders/c").printedAt, undefined);
  // each piece knows its order and speaks its order's language
  const pieces = S.plan({ items: [{ ...sticker(1), _lang: "pt", _order: "LHH-1017" }] }, "sticker");
  assert.equal(pieces[0].order, "LHH-1017");
  S.setBuilder(null); P.setBatchBuilder(null);
});
