"use strict";
/* Server prices must equal the cart drawer's totals() in assets/site.js, to the cent. */
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const P = require("../pricing");
const { allocate, computeTotals, rulesOf } = P;
/* the tests before the sale ones price at a fixed day outside any sale, so they never change with the calendar */
const priceCart = (cart, cat, now = Date.parse("2026-10-15T15:00:00Z")) => P.priceCart(cart, cat, now);
const catalog = require("../catalog.json");

const SITE_JS = path.join(__dirname, "..", "..", "assets", "site.js");

/** Pulls PRICE/BUNDLE/SHIPPING/VOLUME constants and totals() out of site.js and returns totals(cart). */
function loadSiteTotals() {
  const src = fs.readFileSync(SITE_JS, "utf8");
  const names = ["PRICE", "BUNDLE_N", "BUNDLE_PRICE", "SHIPPING", "FREE_SHIP_AT", "VOLUME", "PAPER", "LETTER", "SALE"];
  const decls = src.split("\n").filter((l) => /^\s*var\s/.test(l) && names.some((n) => new RegExp(`\\b${n}\\s*=`).test(l)));
  for (const n of names) assert.ok(decls.some((l) => new RegExp(`\\b${n}\\s*=`).test(l)), `site.js: constant ${n} not found`);
  const start = src.indexOf("function totals(");
  assert.ok(start >= 0, "site.js: function totals() not found");
  let depth = 0, end = -1;
  for (let i = src.indexOf("{", start); i < src.length; i++) {
    if (src[i] === "{") depth++;
    else if (src[i] === "}") { depth--; if (depth === 0) { end = i + 1; break; } }
  }
  const best = src.slice(src.indexOf("function bestOf("), src.indexOf("function totals("));
  const code = `${decls.join("\n")}\nvar cart = [];\n${best}\n${src.slice(start, end)}\nthis.run = function (c, now) { cart = c; return totals(now); };\nthis.SALE = SALE;`;
  const ctx = {};
  vm.runInNewContext(code, ctx);
  ctx.run.SALE = ctx.SALE;
  return ctx.run;
}

const designIds = Object.keys(catalog.designs);
const paperIds = Object.keys(catalog.paper.items).filter((k) => !/^sticker/.test(k));
/** A paper line as the site holds it (assets/paper.js). */
const paperLine = (id, qty) => { const it = P.paperItem(id, catalog); return { id, kind: "paper", type: it.type, price: it.price || catalog.paper.types[it.type].price, qty, ...(it.set ? { set: it.set.length } : {}) }; };
const packSizes = Object.keys(catalog.packs).map(Number);
const packageIds = Object.keys(catalog.packages).filter((id) => !catalog.packages[id].digital);   // the design file needs a design (own test)

function seeded(seed) {
  let s = seed >>> 0;
  return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
}

/** A random cart as the site holds it (site lines) and as checkout.js sends it (payload lines). */
function randomCart(rnd) {
  const site = [], payload = [];
  const n = 1 + Math.floor(rnd() * 7);
  const used = new Set();
  for (let i = 0; i < n; i++) {
    const r = rnd();
    const big = rnd() < 0.15;
    const qty = 1 + Math.floor(rnd() * (big ? 60 : 4));
    if (r < 0.6) {
      const id = designIds[Math.floor(rnd() * designIds.length)];
      if (used.has(id)) continue;
      used.add(id);
      site.push({ id, kind: "design", price: 5, qty });
      payload.push({ kind: "design", id, qty });
    } else if (r < 0.85) {
      const size = packSizes[Math.floor(rnd() * packSizes.length)];
      const q = 1 + Math.floor(rnd() * 3);
      site.push({ id: `custom-${i}`, kind: "custom", count: size, price: catalog.packs[size].price, qty: q });
      payload.push({ kind: "photos", packSize: size, qty: q, photos: [{ path: "", frame: "none", caption: "" }] });
    } else if (r < 0.95) {
      const id = paperIds[Math.floor(rnd() * paperIds.length)];
      if (used.has(id)) continue;
      used.add(id);
      site.push(paperLine(id, qty));
      payload.push({ kind: "paper", id, qty });
    } else {
      const id = packageIds[Math.floor(rnd() * packageIds.length)];
      const p = catalog.packages[id];
      const q = 1 + Math.floor(rnd() * 2);
      site.push({ id, kind: "package", count: p.size, price: p.price, qty: q });
      payload.push({ kind: "package", id, qty: q });
    }
  }
  return { site, payload };
}

const c = (x) => Math.round(x * 100);
const NO_SALE = Date.parse("2026-10-15T15:00:00Z"), WEEK = Date.parse("2026-11-24T15:00:00Z"), BF_DAY = Date.parse("2026-11-27T15:00:00Z"),
  LAST_MIN = Date.parse("2026-12-01T04:59:00Z"), AFTER = Date.parse("2026-12-01T05:00:00Z");

test("site.js totals() and pricing.js agree on 5000 random carts", () => {
  const siteTotals = loadSiteTotals();
  const rnd = seeded(20261010);
  let checked = 0, withVolume = 0, freeShip = 0, bundles = 0;
  for (let k = 0; k < 5000; k++) {
    const { site, payload } = randomCart(rnd);
    if (!site.length) continue;
    const a = siteTotals(site, NO_SALE);
    const b = priceCart(payload, catalog, NO_SALE);
    const t = b.totals;
    const ctx = JSON.stringify(site);
    assert.equal(t.sub, c(a.sub), `subtotal ${ctx}`);
    assert.equal(t.bundle, c(a.disc), `bundle ${ctx}`);
    assert.equal(t.pct, a.pct, `volume pct ${ctx}`);
    assert.equal(t.vol, c(a.vol), `volume discount ${ctx}`);
    assert.equal(t.goods, c(a.goods), `goods ${ctx}`);
    assert.equal(t.ship, c(a.ship), `shipping ${ctx}`);
    assert.equal(t.total, c(a.total), `total ${ctx}`);
    assert.equal(t.magnets, a.magnets, `magnets ${ctx}`);
    assert.equal(b.pricing.total, Math.round(a.total * 100) / 100);
    if (t.pct) withVolume++;
    if (!t.ship) freeShip++;
    if (t.bundle) bundles++;
    checked++;
  }
  assert.ok(checked > 4000 && withVolume > 300 && freeShip > 300 && bundles > 300, `coverage ${checked}/${withVolume}/${freeShip}/${bundles}`);
});

test("edge carts: thresholds for bundle, volume tiers and free shipping", () => {
  const siteTotals = loadSiteTotals();
  const cases = [];
  for (let d = 1; d <= 120; d++) cases.push([{ id: designIds[0], kind: "design", price: 5, qty: d }]);
  for (const s of packSizes) cases.push([{ kind: "custom", count: s, price: catalog.packs[s].price, qty: 1 }, { id: designIds[1], kind: "design", price: 5, qty: 2 }]);
  for (const id of packageIds) cases.push([{ id, kind: "package", count: catalog.packages[id].size, price: catalog.packages[id].price, qty: 1 }]);
  for (const site of cases) {
    const payload = site.map((l) => (l.kind === "design" ? { kind: "design", id: l.id, qty: l.qty }
      : l.kind === "package" ? { kind: "package", id: l.id, qty: l.qty }
        : { kind: "photos", packSize: l.count, qty: l.qty, photos: [{ frame: "none" }] }));
    const a = siteTotals(site, NO_SALE), t = priceCart(payload, catalog, NO_SALE).totals;
    assert.equal(t.total, c(a.total), JSON.stringify(site));
    assert.equal(t.ship, c(a.ship), JSON.stringify(site));
  }
});

test("client prices are ignored and bad lines are refused", () => {
  const ok = priceCart([{ kind: "design", id: designIds[0], qty: 1, price: 0.01 }], catalog);
  assert.equal(ok.pricing.subtotal, 5);
  const bad = [
    [], [{ kind: "design", id: "nope/nope", qty: 1 }], [{ kind: "design", id: designIds[0], qty: 0 }],
    [{ kind: "design", id: designIds[0], qty: 1.5 }], [{ kind: "design", id: designIds[0], qty: 9999 }],
    [{ kind: "photos", packSize: 7, photos: [{}] }], [{ kind: "photos", packSize: 4, photos: [] }],
    [{ kind: "photos", packSize: 4, photos: [{}, {}, {}, {}, {}] }], [{ kind: "photos", packSize: 4, photos: [{ frame: "made-up" }] }],
    [{ kind: "package", id: "weddings-7", qty: 1 }], [{ kind: "custom", title: "x", amount: 1 }], [{ kind: "other" }], "x",
  ];
  for (const cart of bad) assert.throws(() => priceCart(cart, catalog), (e) => e.code === "invalid-argument", JSON.stringify(cart));
});

test("captions are cut to each frame's limit; frames without captions drop them", () => {
  const capFrame = Object.entries(catalog.frames).find(([, f]) => f.captionMax > 0);
  const r = priceCart([{ kind: "photos", packSize: 4, photos: [
    { path: "uploads/u/p/1.jpg", frame: capFrame[0], caption: "x".repeat(100) },
    { path: "uploads/u/p/2.jpg", frame: "none", caption: "ignored" }] }], catalog);
  assert.equal(r.items[0].photos[0].caption.length, capFrame[1].captionMax);
  assert.equal(r.items[0].photos[1].caption, "");
});

test("duplicate design lines merge; magnets count designs + packs + packages", () => {
  const r = priceCart([{ kind: "design", id: designIds[0], qty: 2 }, { kind: "design", id: designIds[0], qty: 1 },
    { kind: "package", id: "teams-12", qty: 1 }], catalog);
  assert.equal(r.items.length, 2);
  assert.equal(r.items[0].qty, 3);
  assert.equal(r.totals.magnets, 15);
  assert.equal(r.totals.bundle, 300);
});

test("allocate() spreads discounts so Stripe lines add up to the goods total exactly", () => {
  const rnd = seeded(7);
  const rules = rulesOf(catalog);
  for (let k = 0; k < 3000; k++) {
    const { payload } = randomCart(rnd);
    if (!payload.length) continue;
    for (const now of [NO_SALE, WEEK, BF_DAY]) {
      const p = priceCart(payload, catalog, now);
      const shares = allocate(p.lines, p.totals);
      assert.equal(shares.reduce((a, s) => a + s.net, 0), p.totals.goods);
      shares.forEach((s, i) => assert.ok(s.net > 0 && s.net <= p.lines[i].unit * p.lines[i].qty));
      assert.deepEqual(computeTotals(p.lines, rules, now), p.totals);
    }
  }
});

test("catalog.json matches the prices printed on the built pages", () => {
  const root = path.join(__dirname, "..", "..");
  const photo = fs.readFileSync(path.join(root, "photo-magnets.html"), "utf8");
  const packs = [...photo.matchAll(/name="pack"[^>]*value="(\d+)" data-price="(\d+(?:\.\d+)?)"/g)];
  assert.ok(packs.length >= 5, "photo pack radios found");
  for (const [, n, p] of packs) {
    if (n === "1") { assert.equal(catalog.photoPricing.extra["0"], Number(p), "1 to 3 photos, each"); continue; }   // "1 to 3": per photo
    assert.equal(catalog.packs[n] && catalog.packs[n].price, Number(p), `photo pack ${n}`);
  }
  const rules = JSON.parse(photo.match(/data-pricing='([^']+)'/)[1].replace(/&#39;/g, "'"));   // the builder's own copy of the photo prices
  assert.deepEqual(rules.extra, catalog.photoPricing.extra);
  assert.equal(rules.max, catalog.photoPricing.max);
  assert.deepEqual(rules.packs, Object.values(catalog.packs).map((p) => [p.size, p.price]));
  // the packs are sold on big-orders.html, on the bulk pages (business, weddings, graduation, parties: the mailing service too) and on personalize.html
  const big = ["big-orders.html", "business.html", "weddings.html", "graduation.html", "parties.html", "personalize.html"].map((f) => fs.readFileSync(path.join(root, f), "utf8")).join("\n");
  const tiers = [...big.matchAll(/value="([a-z]+-\d+)" data-size="(\d+)" data-price="(\d+(?:\.\d+)?)"/g)];
  assert.deepEqual([...new Set(tiers.map((t) => t[1]))].sort(), Object.keys(catalog.packages).filter((id) => !catalog.packages[id].digital).sort(), "every package is on a page");
  // the design file: its price on the studio's button
  assert.ok(big.includes(`data-dz-digital data-price="${catalog.packages["digital-file"].price}"`), "design file price on the studio");
  for (const [, id, size, price] of tiers) {
    assert.ok(catalog.packages[id], `package ${id} in catalog.json`);
    assert.equal(catalog.packages[id].size, Number(size), id);
    assert.equal(catalog.packages[id].price, Number(price), id);
  }
  const shop = fs.readFileSync(path.join(root, "shop.html"), "utf8");
  const ids = [...shop.matchAll(/data-add="([^"]+)"/g)].map((m) => m[1]);
  assert.ok(ids.length > 100);
  for (const id of ids) assert.ok(catalog.designs[id], `design ${id} in catalog.json`);
});

/* Any number of photo magnets (15 Nov 2026): pack + extra photos at that pack's rate, never more than the next pack. */
test("photoPrice: pack + extras, capped at the next pack, $4 each under 4", () => {
  const want = { 1: 4, 3: 12, 4: 14, 5: 17, 8: 25, 9: 25, 10: 27.75, 12: 33.25, 15: 40, 16: 40, 18: 45, 20: 50, 24: 60, 25: 62, 30: 74.5, 47: 117, 50: 120, 51: 122.4, 100: 240 };
  for (const [n, p] of Object.entries(want)) assert.equal(P.photoPrice(Number(n), catalog), p, `${n} photos`);
  let last = 0;
  for (let n = 1; n <= 100; n++) { const p = P.photoPrice(n, catalog); assert.ok(p >= last, `price never goes down (${n})`); last = p; }
});

test("priceCart: any number of photos from 1 to 100, priced on the server", () => {
  const photos = (k) => Array.from({ length: k }, (_, i) => ({ path: `uploads/u/custom-1/${i + 1}.jpg`, frame: "none" }));
  const r = P.priceCart([{ kind: "photos", packSize: 18, qty: 1, photos: photos(18), price: 0.01 }], catalog);
  assert.equal(r.items[0].price, 45);
  assert.equal(r.items[0].title, "Custom photo magnets (18)");
  assert.equal(r.lines[0].count, 18);
  assert.equal(P.priceCart([{ kind: "photos", packSize: 16, qty: 1, photos: photos(10) }], catalog).items[0].price, 40, "a pack still repeats photos");
  assert.throws(() => P.priceCart([{ kind: "photos", packSize: 18, qty: 1, photos: photos(10) }], catalog), /any number from 1 to 100/, "18 magnets from 10 photos is not a thing");
  assert.throws(() => P.priceCart([{ kind: "photos", packSize: 101, qty: 1, photos: photos(101) }], catalog), /1 to 100/);
  assert.throws(() => P.priceCart([{ kind: "photos", packSize: 2.5, qty: 1, photos: photos(2) }], catalog), /1 to 100/);
});

test("bulk packs keep the price on the page (no volume discount on top); the mailing service counts no magnets", () => {
  const r = priceCart([{ kind: "package", id: "business-100", qty: 1, style: "pizza" }, { kind: "package", id: "mailing-100", qty: 1 }], catalog);
  assert.equal(r.pricing.subtotal, 400);
  assert.equal(r.pricing.volumeDiscount, 0);
  assert.equal(r.pricing.total, 400);
  assert.equal(r.pricing.magnets, 100);
  assert.equal(r.items[0].style, "pizza");
  assert.equal(r.items[1].addresses, 100);
  // designs next to a pack still get their volume discount (the pack's magnets count toward the tier)
  const d = Object.keys(catalog.designs)[0];
  const m = priceCart([{ kind: "package", id: "business-100", qty: 1 }, { kind: "design", id: d, qty: 1 }], catalog);
  assert.equal(m.pricing.volumePct, 25);
  assert.equal(m.pricing.volumeDiscount, 1.25);
  // a style that isn't a slug is dropped
  assert.equal(priceCart([{ kind: "package", id: "weddings-50", qty: 1, style: "<b>x</b>" }], catalog).items[0].style, undefined);
});

test("the QR magnet maker: the link, name and message go with the pack; a link that isn't a web address is refused", () => {
  const qr = { url: "https://g.page/r/abc/review", name: "Little Fern Café", top: "Loved your visit?", cta: "SCAN & TELL US", stars: true, pal: "navy" };
  const r = priceCart([{ kind: "package", id: "business-100", qty: 1, style: "qr", qr }], catalog);
  assert.deepEqual(r.items[0].qr, qr);
  assert.equal(r.items[0].style, "qr");
  assert.equal(r.pricing.total, 160);
  assert.equal(priceCart([{ kind: "package", id: "business-50", qty: 1, qr: { ...qr, pal: "<x>" } }], catalog).items[0].qr.pal, "fern");
  assert.throws(() => priceCart([{ kind: "package", id: "business-50", qty: 1, qr: { ...qr, url: "javascript:alert(1)" } }], catalog), /web address/);
});

test("the design studio: colors, changed words, drawing, QR link and uploaded files go with the pack; anything odd is dropped", () => {
  const design = { slug: "pizza-night", colors: { bg: "#b3261e", ink: "#FFFFFF", ac: "#FFD166" }, text: { name: "Luigi’s", phone: "(555) 123-4567", "<x>": "no" },
    icon: "pizza", url: "https://luigis.com/menu", logo: "uploads/AbC123xyz/d1abc/1.png", photo: "../../etc/passwd" };
  const r = priceCart([{ kind: "package", id: "business-100", qty: 1, style: "pizza-night", design }], catalog);
  assert.deepEqual(r.items[0].design, { slug: "pizza-night", colors: { bg: "#B3261E", ink: "#FFFFFF", ac: "#FFD166" }, text: { name: "Luigi’s", phone: "(555) 123-4567" },
    icon: "pizza", url: "https://luigis.com/menu", logo: "uploads/AbC123xyz/d1abc/1.png" });
  assert.equal(r.pricing.total, 160);
  const bad = priceCart([{ kind: "package", id: "business-50", qty: 1, design: { slug: "pizza-night", colors: { bg: "red", ink: "#000000", ac: "#000000" }, icon: "<svg>" } }], catalog);
  assert.equal(bad.items[0].design.colors, undefined);
  assert.equal(bad.items[0].design.icon, undefined);
  assert.throws(() => priceCart([{ kind: "package", id: "business-50", qty: 1, design: { slug: "<b>" } }], catalog), /design/);
  assert.throws(() => priceCart([{ kind: "package", id: "business-50", qty: 1, design: { slug: "x-y", url: "javascript:alert(1)" } }], catalog), /web address/);
});

test("a design file only: no magnet, no shipping, needs the design and its uploaded PNG; magnet packs may carry the file free", () => {
  const design = { slug: "pizza-night", text: {} };
  const file = "uploads/AbC123xyz/d1abc/3.png";
  const r = priceCart([{ kind: "package", id: "digital-file", qty: 1, style: "pizza-night", design, file }], catalog);
  assert.equal(r.items[0].digital, true);
  assert.equal(r.items[0].file, file);
  assert.equal(r.totals.ship, 0);
  assert.equal(r.pricing.total, 4.99);
  assert.equal(r.totals.magnets, 0);
  assert.throws(() => priceCart([{ kind: "package", id: "digital-file", qty: 1, design }], catalog), /didn't upload/);
  assert.throws(() => priceCart([{ kind: "package", id: "digital-file", qty: 1, file }], catalog), /Pick a design/);
  // with a magnet pack: the file rides along, and shipping is the pack's
  const both = priceCart([{ kind: "package", id: "business-50", qty: 1, design, file }, { kind: "package", id: "digital-file", qty: 1, design, file }], catalog);
  assert.equal(both.items[0].file, file);
  assert.equal(both.items[0].digital, undefined);
  // a file path that isn't an upload is dropped
  assert.equal(priceCart([{ kind: "package", id: "business-50", qty: 1, design, file: "../x.png" }], catalog).items[0].file, undefined);
});


/* ---------- the store-wide sale (tools/catalog.py SALE) ---------- */
test("site.js SALE is the same as catalog.json rules.sale", () => {
  const siteTotals = loadSiteTotals();
  assert.deepEqual(JSON.parse(JSON.stringify(siteTotals.SALE)), catalog.rules.sale);
});

test("site.js totals() and pricing.js agree during the sale and on the big day, to the cent", () => {
  const siteTotals = loadSiteTotals();
  const rnd = seeded(20261127);
  const seen = { pct: 0, free: 0, freeShipDay: 0 };
  for (const now of [WEEK, BF_DAY, LAST_MIN, AFTER]) {
    for (let k = 0; k < 2500; k++) {
      const { site, payload } = randomCart(rnd);
      if (!site.length) continue;
      const a = siteTotals(site, now), b = priceCart(payload, catalog, now), t = b.totals;
      const ctx = `${new Date(now).toISOString()} ${JSON.stringify(site)}`;
      assert.equal(t.promo || 0, c(a.promo), `sale discount ${ctx}`);
      assert.equal(t.goods, c(a.goods), `goods ${ctx}`);
      assert.equal(t.ship, c(a.ship), `shipping ${ctx}`);
      assert.equal(t.total, c(a.total), `total ${ctx}`);
      assert.equal(t.sale ? t.sale.kind : "", a.saleKind || (a.sale && a.sale.freeShipping && !a.promo ? "" : a.saleKind), `kind ${ctx}`);
      if (now === AFTER) assert.equal(t.sale, null, "no sale after Cyber Monday");
      if (t.sale && t.sale.kind === "pct") seen.pct++;
      if (t.sale && t.sale.kind === "free") seen.free++;
      if (now === BF_DAY && t.ship === 0) seen.freeShipDay++;
    }
  }
  assert.ok(seen.pct > 1000 && seen.free > 50 && seen.freeShipDay > 1500, JSON.stringify(seen));
});

test("sale: 20% off all week, 30% and free shipping on Black Friday, the better deal and never both", () => {
  const d = (qty) => [{ kind: "design", id: designIds[0], qty }];
  // 1 design in the week: $5 -> 20% off = $4, shipping $5.49
  let t = priceCart(d(1), catalog, WEEK).totals;
  assert.equal(t.promo, 100); assert.equal(t.goods, 400); assert.equal(t.ship, 549); assert.equal(t.sale.kind, "pct");
  // 4 designs: buy 3, get 1 free (3 for $12 = $12) beats 20% off $17 ($13.60)
  t = priceCart(d(4), catalog, WEEK).totals;
  assert.equal(t.sale.kind, "free"); assert.equal(t.sale.free, 1); assert.equal(t.goods, 1200); assert.equal(t.promo, 500);
  // 16 designs: buy 10, get 6 free
  t = priceCart(d(16), catalog, WEEK).totals;
  assert.equal(t.sale.kind, "free"); assert.equal(t.sale.free, 6);
  // Black Friday: 30% off and free shipping on a $5 order
  t = priceCart(d(1), catalog, BF_DAY).totals;
  assert.equal(t.promo, 150); assert.equal(t.goods, 350); assert.equal(t.ship, 0); assert.equal(t.sale.name, "Black Friday"); assert.equal(t.sale.pct, 30);
  // business packs get the % off too
  const biz = Object.keys(catalog.packages).find((id) => /^business-/.test(id));
  t = priceCart([{ kind: "package", id: biz, qty: 1 }], catalog, WEEK).totals;
  assert.equal(t.promo, Math.round(t.sub * 20 / 100)); assert.equal(t.sale.kind, "pct");
  // free shipping still goes by the order before the sale discount ($40 of designs -> $32 after 20%, ships free)
  t = priceCart([{ kind: "photos", packSize: 16, photos: [{ frame: "none" }] }], catalog, WEEK).totals;
  assert.equal(t.ship, 0);
  // nothing before or after
  assert.equal(priceCart(d(4), catalog, NO_SALE).totals.promo, 0);
  assert.equal(priceCart(d(4), catalog, AFTER).totals.sale, null);
});

test("buy N, get M free: the biggest deal first", () => {
  const { freeOf } = P;
  const tiers = catalog.rules.sale.free;
  assert.deepEqual([3, 4, 8, 9, 12, 13, 16, 25, 32].map((n) => freeOf(n, tiers)), [0, 1, 2, 3, 3, 4, 6, 9, 12]);
});

/* ---- the paper line (30 Dec 2026): bookmarks $4.50, 3 for $11, 6 for $20..., no ready-made sets, and pieces the customer made ---- */
test("paper: the site and the server have the same prices per type", () => {
  const src = fs.readFileSync(SITE_JS, "utf8"), P2 = JSON.parse(/var PAPER = (\{.*?\});/.exec(src)[1]);
  assert.deepEqual(P2, Object.fromEntries(Object.entries(catalog.paper.types).map(([k, t]) => [k, t.deals ? [t.price, t.deals] : [t.price]])));
});

test("paper: the steps mix designs, never mix with magnets, and always give the best price", () => {
  const siteTotals = loadSiteTotals(), one = "bookmark/one-more-chapter", two = "bookmark/bloom-pt", card = "card/cozy-cat";
  const total = (cart) => {
    const site = cart.map((l) => (l.kind === "paper" ? paperLine(l.id, l.qty) : { ...l, price: 5 }));
    const t = priceCart(cart, catalog).totals;
    assert.equal(t.total, c(siteTotals(site, NO_SALE).total), JSON.stringify(cart));
    return t.goods;
  };
  assert.equal(total([{ kind: "paper", id: one, qty: 1 }]), 450);
  assert.equal(total([{ kind: "paper", id: one, qty: 2 }, { kind: "paper", id: two, qty: 1 }]), 1100);
  assert.equal(total([{ kind: "paper", id: one, qty: 2 }, { kind: "design", id: designIds[0], qty: 1 }]), 1400);
  assert.equal(total([{ kind: "paper", id: one, qty: 7 }]), 2000 + 450);
  assert.equal(total([{ kind: "paper", id: one, qty: 9 }, { kind: "paper", id: card, qty: 6 }]), 3100 + 2400);
  assert.equal(total([{ kind: "paper", id: one, qty: 30 }]), 6600 + 2000);   // no big-order % on top
  for (let n = 1; n < 60; n++) assert.ok(total([{ kind: "paper", id: card, qty: n }]) <= total([{ kind: "paper", id: card, qty: n + 1 }]), String(n));
  const t = priceCart([{ kind: "paper", id: one, qty: 30 }, { kind: "design", id: designIds[0], qty: 3 }], catalog);
  assert.equal(t.totals.magnets, 3);
  assert.equal(allocate(t.lines, t.totals).reduce((a, x) => a + x.net, 0), t.totals.goods);
});

test("paper: a bookmark the customer made needs its file; unknown ones are refused", () => {
  const file = "uploads/abc123def/line-1/1.png";
  const r = priceCart([{ kind: "paper", id: "custom/bookmark", file, words: "Luna", qty: 2 }], catalog);
  assert.deepEqual([r.items[0].custom, r.items[0].file, r.items[0].words, r.items[0].unit], [true, file, "Luna", 4.5]);
  for (const l of [{ id: "custom/bookmark" }, { id: "custom/nope", file }, { id: "bookmark/nope" }, { id: "custom/bookmark", file: "prints/x/y.png" }]) {
    assert.throws(() => priceCart([{ kind: "paper", qty: 1, ...l }], catalog), (e) => e.code === "invalid-argument", JSON.stringify(l));
  }
});

test("stickers are sold in packs only: picked one by one, or the customer's own", () => {
  const one = "sticker/places/new-york-poster", file = "uploads/abc123/p1/1.png", six = Array(5).fill(one).concat("sticker/world/paris-poster-pt");
  const go = (l) => priceCart([{ kind: "paper", qty: 1, ...l }], catalog);
  const r = go({ id: "sticker-pack/6", set: six, qty: 2 });
  assert.deepEqual([r.totals.goods, r.items[0].set, r.items[0].title], [1800, six, "Your own pack, 6 stickers"]);
  assert.equal(go({ id: "sticker-pack/12", set: six.concat(six) }).totals.goods, 1500);
  assert.equal(go({ id: "sticker-pack/20", set: six.concat(six, six, six.slice(4)) }).totals.goods, 2000);
  const own = go({ id: "custom/sticker", file, count: 12 }), big = go({ id: "custom/sticker-big", file, count: 6 });
  assert.deepEqual([own.totals.goods, own.items[0].count, own.items[0].title, big.totals.goods], [1500, 12, "12 personalized stickers", 1350]);
  assert.equal(priceCart([{ kind: "paper", id: "sticker-pack/6", set: six, qty: 1 }, { kind: "paper", id: "sticker-pack/6", set: six.slice().reverse(), qty: 1 }], catalog).items.length, 2);
  for (const l of [{ id: one }, { id: one, qty: 12 }, { id: "sticker-pack/6", set: six.slice(1) }, { id: "sticker-pack/6" }, { id: "sticker-pack/3", set: six.slice(3) }, { id: "sticker-pack/6", set: six.slice(1).concat("bookmark/bloom") },
    { id: "sticker-pack/6", set: six.slice(1).concat("card/cozy-cat") }, { id: "custom/sticker", file }, { id: "custom/sticker", file, count: 5 }, { id: "custom/sticker", file, count: 24 }]) assert.throws(() => go(l), (e) => e.code === "invalid-argument", JSON.stringify(l));
});

test("a sticker pack mixes sizes: each one at its size's price for that many, and it prints at its size", () => {
  const one = "sticker/places/new-york-poster", go = (sizes, n = sizes.length) => priceCart([{ kind: "paper", id: `sticker-pack/${n}`, set: Array(n).fill(one), sizes, qty: 1 }], catalog);
  const r = go([2, 2, 3, 2, 3, 2]);
  assert.deepEqual([r.totals.goods, r.items[0].type, r.items[0].size, r.items[0].sizes], [1050, "sticker", "2 in (4) · 3 in (2)", [2, 2, 3, 2, 3, 2]]);
  for (const [s, k] of [[2, "sticker"], [3, "sticker-big"], [4, "sticker-xl"]]) for (const [n, p] of catalog.paper.types[k].packs) {
    const x = go(Array(n).fill(s));
    assert.deepEqual([x.totals.goods, x.items[0].type, x.items[0].size, x.items[0].sizes], [p * 100, k, `${s} × ${s} in`, undefined]);
  }
  for (const bad of [[2, 2, 2, 2, 2, 5], [2, 2, 2, 2, 2], ["x", 2, 2, 2, 2, 2], [], "222222"]) assert.throws(() => go(bad, 6));
  const S = require("../papersheet"), p = S.plan({ items: go([4, 2, 3, 2, 4, 3]).items }, "sticker"), pg = S.pages(p, "sticker");
  assert.deepEqual([p.map((x) => x.w), pg.length], [[4, 2, 3, 2, 4, 3], 2]);
});

test("letter mail: small orders of only cards, bookmarks or stickers ship for $1.50; anything else pays the package", () => {
  const siteTotals = loadSiteTotals(), of = (t) => paperIds.find((k) => catalog.paper.items[k].type === t && !catalog.paper.items[k].set);
  const card = of("card"), mark = of("bookmark"), st = Object.keys(catalog.paper.items).find((k) => catalog.paper.items[k].type === "sticker" && !catalog.paper.items[k].set);
  const pack = (n) => ({ kind: "paper", id: `sticker-pack/${n}`, set: Array(n).fill(st), qty: 1 });
  const L = (id, qty) => ({ kind: "paper", id, qty });
  const packLine = (n) => ({ id: `sticker-pack/${n}~a`, kind: "paper", type: "sticker", price: { 6: 9, 12: 15, 20: 20 }[n], qty: 1, set: n });
  const cases = [
    [[L(card, 1)], [paperLine(card, 1)], 150], [[L(card, 3)], [paperLine(card, 3)], 150], [[L(card, 4)], [paperLine(card, 4)], 549],
    [[L(mark, 6)], [paperLine(mark, 6)], 150], [[L(mark, 7)], [paperLine(mark, 7)], 549], [[pack(20)], [packLine(20)], 150],
    [[pack(12), L(card, 1)], [packLine(12), paperLine(card, 1)], 150], [[pack(20), L(card, 2)], [packLine(20), paperLine(card, 2)], 549],
    [[L(card, 1), { kind: "design", id: designIds[0], qty: 1 }], [paperLine(card, 1), { id: designIds[0], kind: "design", price: 5, qty: 1 }], 549],
  ];
  for (const [cart, site, ship] of cases) {
    const r = priceCart(cart, catalog, NO_SALE), a = siteTotals(site, NO_SALE);
    assert.equal(r.totals.ship, ship, JSON.stringify(cart).slice(0, 120));
    assert.equal(c(a.ship), ship);
    assert.equal(!!r.pricing.letter, ship === 150);
    assert.equal(!!a.letter, ship === 150);
  }
  assert.equal(priceCart([L(card, 1)], catalog, NO_SALE).pricing.total, 6.49);
  assert.equal(priceCart([L(card, 3)], catalog, NO_SALE).pricing.total, 13.5);
});

test("sticker shapes: round and rectangle cost like the 3 in square, and each art only comes in its own shapes", () => {
  const P = require("../pricing"), c = require("../catalog.json");
  let now = P.ROUND_FROM;
  const buy = (set, sizes) => P.priceCart([{ kind: "paper", id: `sticker-pack/${set.length}`, set, sizes, qty: 1 }], c, now).items[0];
  const six = (x) => Array(6).fill(x);
  assert.deepEqual([buy(six("sticker/round-peonies"), six(2.5))].map((i) => [i.type, i.unit, i.size]), [["sticker-round", 13.5, "2.5 in round"]]);
  assert.deepEqual([buy(six("sticker/wide-yosemite"), six(3.2))].map((i) => [i.type, i.unit, i.size]), [["sticker-wide", 13.5, "3 × 2 in"]]);
  assert.equal(buy(six("sticker/cute-cat-01"), six(2.5)).unit, 13.5);
  assert.equal(buy([...six("sticker/round-peonies"), ...six("sticker/wide-yosemite")], [...six(2.5), ...six(3.2)]).unit, 21);
  for (const [id, z] of [["sticker/round-peonies", 3], ["sticker/wide-yosemite", 2.5], ["sticker/places/new-york-poster", 2.5], ["sticker/cute-cat-01", 3.2], ["sticker/cute-cat-01", 5]]) assert.throws(() => buy(six(id), six(z)), /size of each sticker/);
  now = P.ROUND_FROM - 1;   // the day before: only the round ones wait
  for (const id of ["sticker/round-peonies", "sticker/cute-cat-01"]) assert.throws(() => buy(six(id), six(2.5)), /size of each sticker/);
  assert.equal(buy(six("sticker/wide-yosemite"), six(3.2)).unit, 13.5);
  assert.equal(new Date(P.ROUND_FROM).toISOString(), "2027-01-11T05:00:00.000Z");
  assert.ok(require("fs").readFileSync(require("path").join(__dirname, "../../assets/paper.js"), "utf8").includes(`ROUND_FROM = ${P.ROUND_FROM}`));
  assert.throws(() => P.priceCart([{ kind: "paper", id: "custom/sticker-round", count: 6, qty: 1, file: "uploads/a/b/1.png" }], c));
});
