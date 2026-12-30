"use strict";
/* USPS labels through Shippo (labels.js): price, buy, and the order marked shipped like the manual form. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket, fakeNet } = require("./fakes");
const deps = require("../deps");

const ADMIN = { uid: "admin1", token: { admin: true, email: "owner@lhh.com" } };
const SHIP_FROM = { name: "Little Hive House", street1: "100 Main St", city: "Whitesburg", state: "GA", zip: "30185", phone: "(404) 555-0123" };

function setup({ key = "shippo_live_x", shipFrom = SHIP_FROM, rates } = {}) {
  Object.assign(process.env, { RESEND_API_KEY: "re_x", ADMIN_EMAILS: "owner@lhh.com", SITE_URL: "https://littlehivehouse.com",
    MAIL_FROM: "Little Hive House <hello@littlehivehouse.com>", MAIL_ADMIN: "support@littlehivehouse.com", SHIPPO_API_KEY: key });
  const db = new FakeDB(), net = fakeNet();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  const shippo = [];
  const base = net.fetch;
  globalThis.fetch = async (url, init = {}) => {
    const u = new URL(url);
    if (u.host !== "api.goshippo.com") return base(url, init);
    const body = init.body ? JSON.parse(init.body) : null;
    shippo.push({ path: u.pathname, body, auth: init.headers.Authorization });
    if (u.pathname === "/shipments/") {
      if (typeof rates === "function") return { ok: true, status: 200, json: async () => ({ object_id: `shp_${body.parcels[0].weight}`, rates: rates(body), messages: [] }) };
      // by default USPS prices by weight band: 4 oz 4.10, 8 oz 4.40, 12 oz 4.61, 15.99 oz 5.20
      const w = Number(body.parcels[0].weight), ga = w <= 4 ? "4.10" : w <= 8 ? "4.40" : w <= 12 ? "4.61" : "5.20";
      return { ok: true, status: 200, json: async () => ({ object_id: "shp_1", rates: rates || [
        { object_id: "rate_pri", provider: "USPS", amount: "9.85", servicelevel: { token: "usps_priority", name: "Priority Mail" }, estimated_days: 2 },
        { object_id: `rate_ga_${w}`, provider: "USPS", amount: ga, servicelevel: { token: "usps_ground_advantage", name: "Ground Advantage" }, estimated_days: 4 },
        { object_id: "rate_ups", provider: "UPS", amount: "3.10", servicelevel: { token: "ups_ground", name: "Ground" } },
      ], messages: [] }) };
    }
    if (u.pathname === "/transactions/") {
      return { ok: true, status: 200, json: async () => ({ object_id: "tx_1", status: "SUCCESS", tracking_number: "9400111899223344556677",
        label_url: "https://shippo-delivery.s3.amazonaws.com/label.pdf", rate: { amount: "4.61" } }) };
    }
    return { ok: false, status: 404, json: async () => ({ detail: "not found" }) };
  };
  if (shipFrom) db.docs.set("settings/store", { shipFrom });
  db.docs.set("orders/o1", { status: "in_production", email: "ana@example.com", number: 1001,
    items: [{ kind: "design", qty: 3 }, { kind: "photos", packSize: 9, qty: 1, price: 30 }],
    shipping: { name: "Ana Souza", address: { line1: "1 Palm Ave", city: "Orlando", state: "FL", postal_code: "32801", country: "US" } },
    pricing: { subtotal: 40, shipping: 0, total: 40 }, timeline: [] });
  return { db, net, shippo, labels: require("../labels") };
}

test("the price: USPS Ground Advantage for the suggested weight", async () => {
  const { shippo, labels } = setup();
  const q = await labels.adminLabelQuote({ orderId: "o1" }, ADMIN);
  // 12 magnets: 2.5 + 12 x 0.45 = 7.9 oz
  assert.equal(q.suggestedOz, 7.9);
  assert.equal(q.oz, 12);                            // 7.9 oz + room for the label passes 8 oz: the 12 oz band
  assert.equal(q.rate.rateId, "rate_ga_12");
  assert.equal(q.rate.amount, 4.61);                 // 15.99 oz costs more: it stays at 12
  assert.equal(q.test, false);
  const call = shippo[0];
  assert.equal(call.auth, "ShippoToken shippo_live_x");
  assert.equal(call.body.address_to.zip, "32801");
  assert.equal(call.body.address_from.street1, "100 Main St");
  assert.equal(call.body.address_from.phone, "4045550123");
  assert.equal(call.body.address_from.email, "support@littlehivehouse.com");
  assert.equal(call.body.parcels[0].weight, "12");
  shippo.length = 0;
  const q2 = await labels.adminLabelQuote({ orderId: "o1", oz: "2.9" }, ADMIN);
  assert.equal(q2.scaleOz, 2.9);
  assert.equal(q2.oz, 4);
  assert.deepEqual(shippo.map((c) => c.body.parcels[0].weight), ["4", "8", "12", "15.99"]);
});

test("when the heavier bands cost the same (priced by size), the label goes out at the heaviest", async () => {
  const cubic = (body) => [{ object_id: `rate_${body.parcels[0].weight}`, provider: "USPS", amount: "6.42", servicelevel: { token: "usps_ground_advantage", name: "Ground Advantage" } }];
  const { labels } = setup({ rates: cubic });
  const q = await labels.adminLabelQuote({ orderId: "o1", oz: "11.4" }, ADMIN);
  assert.equal(q.bandOz, 12);
  assert.equal(q.oz, 15.99);
  assert.equal(q.rate.rateId, "rate_15.99");
  assert.equal(q.rate.amount, 6.42);
  // one band costs more: stops at the heaviest that still costs the same, never a dearer one
  const mixed = (body) => [{ object_id: `rate_${body.parcels[0].weight}`, provider: "USPS", amount: Number(body.parcels[0].weight) > 8 ? "5.00" : "4.10",
    servicelevel: { token: "usps_ground_advantage", name: "Ground Advantage" } }];
  const s2 = setup({ rates: mixed });
  const q2 = await s2.labels.adminLabelQuote({ orderId: "o1", oz: "2" }, ADMIN);
  assert.equal(q2.oz, 8);
  assert.equal(q2.rate.amount, 4.1);
  // a heavier band that fails to quote is just skipped
  let n = 0;
  const flaky = (body) => (++n === 2 ? [] : cubic(body));
  const s3 = setup({ rates: flaky });
  const q3 = await s3.labels.adminLabelQuote({ orderId: "o1", oz: "2" }, ADMIN);
  assert.equal(q3.rate.amount, 6.42);
  assert.equal(q3.oz, 15.99);
  // past 15.99 oz (by the pound) there is nothing heavier to try
  const s4 = setup({ rates: cubic });
  const q4 = await s4.labels.adminLabelQuote({ orderId: "o1", oz: "20" }, ADMIN);
  assert.equal(q4.oz, 32);
  assert.equal(s4.shippo.length, 1);
});

test("the box in the bubble mailer: its size, its weight, and it is picked for big orders", async () => {
  const { shippo, labels, db } = setup();
  let q = await labels.adminLabelQuote({ orderId: "o1", pkg: "box" }, ADMIN);
  assert.equal(q.pkg, "box");
  assert.equal(q.suggestedOz, 11.4);                 // 7.9 + 3.5 for the box and the mailer
  const p = shippo[0].body.parcels[0];
  assert.deepEqual([p.length, p.width, p.height], ["14.5", "9.5", "2.5"]);
  shippo.length = 0;
  q = await labels.adminLabelQuote({ orderId: "o1" }, ADMIN);
  assert.equal(q.pkg, "envelope");
  assert.deepEqual([shippo[0].body.parcels[0].length, shippo[0].body.parcels[0].width], ["7", "5"]);
  db.docs.set("settings/supplies", { bigOrder: 10 });  // 12 magnets: a big order
  q = await labels.adminLabelQuote({ orderId: "o1" }, ADMIN);
  assert.equal(q.pkg, "box");
  q = await labels.adminLabelQuote({ orderId: "o1", pkg: "envelope" }, ADMIN);
  assert.equal(q.pkg, "envelope");
  q = await labels.adminLabelQuote({ orderId: "o1", pkg: "bogus" }, ADMIN);
  assert.equal(q.pkg, "box");
});

test("the scale weight goes out at the top of its USPS band, with room for the label and tape", () => {
  const { prudentOz } = require("../labels");
  assert.equal(prudentOz(2.9), 4);
  assert.equal(prudentOz(3.7), 4);
  assert.equal(prudentOz(3.8), 8);      // 3.8 + 0.3 would pass 4 oz
  assert.equal(prudentOz(7.5), 8);
  assert.equal(prudentOz(11), 12);
  assert.equal(prudentOz(15), 15.99);
  assert.equal(prudentOz(15.6), 15.99);
  assert.equal(prudentOz(15.8), 32);    // past 15.99 oz it is priced by the pound, rounded up
  assert.equal(prudentOz(20), 32);
});

test("buying marks the order shipped with the tracking, like the manual form", async () => {
  const { db, net, labels } = setup();
  const r = await labels.adminBuyLabel({ orderId: "o1", rateId: "rate_ga", oz: 7.9 }, ADMIN);
  assert.equal(r.shipped, true);
  const o = db.get("orders/o1");
  assert.equal(o.status, "shipped");
  assert.equal(o.fulfillment.carrier, "usps");
  assert.equal(o.fulfillment.tracking, "9400111899223344556677");
  assert.equal(o.fulfillment.labelCost, 4.61);
  assert.equal(o.fulfillment.label.url, "https://shippo-delivery.s3.amazonaws.com/label.pdf");
  assert.ok(net.emails.some((e) => e.to === "ana@example.com" || (Array.isArray(e.to) && e.to.includes("ana@example.com"))), "the shipped email went out");
  // a second label for the same order needs an explicit "again"
  await assert.rejects(labels.adminBuyLabel({ orderId: "o1", rateId: "rate_ga" }, ADMIN), (e) => e.code === "already-exists" || e.code === "failed-precondition");
});

test("after 30 labels in a month, the 7 cent Shippo fee goes into the label cost", async () => {
  const { db, labels } = setup();
  db.docs.set(`labelStats/${new Date().toISOString().slice(0, 7)}`, { count: 30 });
  await labels.adminBuyLabel({ orderId: "o1", rateId: "rate_ga" }, ADMIN);
  const o = db.get("orders/o1");
  assert.equal(o.fulfillment.labelCost, 4.68);
  assert.equal(o.fulfillment.label.fee, 0.07);
  assert.equal(db.get(`labelStats/${new Date().toISOString().slice(0, 7)}`).count, 31);
});

test("the label PDF for the top or bottom half of a label sheet", async () => {
  const { db, labels } = setup();
  await labels.adminBuyLabel({ orderId: "o1", rateId: "rate_ga" }, ADMIN);
  const made = [];
  labels.setHalfSheet(async (png, half) => { made.push([png.length, half]); return Buffer.from(`%PDF-1.4 ${half}`); });
  const base = globalThis.fetch;
  globalThis.fetch = async (url, init) => (/shippo-delivery/.test(url)
    ? { ok: true, status: 200, arrayBuffer: async () => new Uint8Array([0x89, 0x50, 0x4e, 0x47, 1, 2, 3]).buffer } : base(url, init));
  const top = await labels.adminLabelPdf({ orderId: "o1" }, ADMIN);
  const bottom = await labels.adminLabelPdf({ orderId: "o1", half: "bottom" }, ADMIN);
  assert.equal(top.half, "top");
  assert.equal(bottom.half, "bottom");
  assert.ok(top.url && bottom.url);
  await labels.adminLabelPdf({ orderId: "o1" }, ADMIN);   // made once, then reused
  assert.deepEqual(made.map((m) => m[1]), ["top", "bottom"]);
  assert.equal(labels.pngSize(Buffer.from("not a png")), null);
  labels.setHalfSheet(null);
  db.docs.set("orders/o2", { status: "paid" });
  await assert.rejects(labels.adminLabelPdf({ orderId: "o2" }, ADMIN), (e) => e.code === "not-found");
});

test("a test key makes a sample label and leaves the order alone", async () => {
  const { db, labels } = setup({ key: "shippo_test_x" });
  const r = await labels.adminBuyLabel({ orderId: "o1", rateId: "rate_ga" }, ADMIN);
  assert.equal(r.test, true);
  assert.equal(r.shipped, false);
  const o = db.get("orders/o1");
  assert.equal(o.status, "in_production");
  assert.equal(o.fulfillment.label.test, true);
});

test("clear messages when something is missing", async () => {
  let s = setup({ shipFrom: null });
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "o1" }, ADMIN), (e) => e.code === "failed-precondition" && /return address/.test(e.message));
  s = setup({ shipFrom: { ...SHIP_FROM, phone: "" } });
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "o1" }, ADMIN), (e) => e.code === "failed-precondition" && /phone/.test(e.message));
  s = setup({ key: "" });
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "o1" }, ADMIN), (e) => e.code === "failed-precondition" && /Shippo key/.test(e.message));
  s = setup({ rates: [] });
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "o1" }, ADMIN), (e) => e.code === "aborted" && /no price/.test(e.message));
  s = setup();
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "o1" }, { uid: "x", token: {} }));
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "o1", oz: "-2" }, ADMIN), (e) => e.code === "invalid-argument");
});

test("the settings keep a return address", async () => {
  const { db } = setup({ shipFrom: null });
  const admin = require("../admin");
  await assert.rejects(admin.adminSaveSettings({ settings: { shipFrom: { street1: "1 A St", city: "X", state: "Georgia", zip: "30185" } } }, ADMIN), (e) => e.code === "invalid-argument");
  await admin.adminSaveSettings({ settings: { shipFrom: { name: "Little Hive House", street1: " 1 A St ", city: "Whitesburg", state: "ga", zip: "30185" }, magnetOz: 0.5 } }, ADMIN);
  const s = db.get("settings/store");
  assert.equal(s.shipFrom.street1, "1 A St");
  assert.equal(s.shipFrom.state, "GA");
  assert.equal(s.magnetOz, 0.5);
});

test("top and bottom are swapped on the page, so the label lands on the sticker the owners picked", () => {
  const labels = require("../labels");
  assert.equal(labels.halfTop("bottom"), 54);          // the first half of the page = the bottom sticker as it comes out
  assert.equal(labels.halfTop("top"), 396 + 54);
});

/* letters: small paper orders, postage from EasyPost (30 Dec 2026) */
function setupLetter({ items, key = "EZAK_x", letter = true } = {}) {
  const s = setup(), calls = [], base = globalThis.fetch;
  process.env.EASYPOST_API_KEY = key;
  globalThis.fetch = async (url, init = {}) => {
    const u = new URL(url);
    if (u.host !== "api.easypost.com") return base(url, init);
    const body = JSON.parse(init.body); calls.push({ path: u.pathname, body, auth: init.headers.Authorization });
    if (/\/buy$/.test(u.pathname)) return { ok: true, status: 200, json: async () => ({ id: "shp_a1", tracking_code: "00310", selected_rate: { rate: "1.07" }, postage_label: { label_url: "https://easypost-files.s3.amazonaws.com/l.png" } }) };
    return { ok: true, status: 200, json: async () => ({ id: "shp_a1", rates: [{ id: "rate_ga", carrier: "USPS", service: "GroundAdvantage", rate: "5.10" }, { id: "rate_f", carrier: "USPS", service: "First", rate: "1.07", currency: "USD" }] }) };
  };
  s.db.docs.set("orders/p1", { status: "in_production", email: "ana@example.com", number: 1002, items: items || [{ kind: "paper", type: "card", id: "card/cozy-cat", title: "Cozy cat", qty: 1, unit: 4.99 }],
    shipping: { name: "Ana Souza", address: { line1: "1 Palm Ave", city: "Orlando", state: "FL", postal_code: "32801", country: "US" } },
    pricing: { subtotal: 4.99, shipping: letter ? 1.5 : 5.49, total: 6.49, ...(letter ? { letter: true } : {}) }, timeline: [] });
  return { ...s, calls };
}

test("a letter order: the postage is bought with no weighing, the order turns shipped without a tracking number", async () => {
  const { db, labels, calls, shippo } = setupLetter();
  const q = await labels.adminLabelQuote({ orderId: "p1" }, ADMIN);
  assert.deepEqual([q.pkg, q.letter, q.oz, q.suggestedOz, q.stiff, q.rate.amount], ["letter", true, 2, 1.4, false, 1.07]);
  assert.equal(calls[0].body.shipment.parcel.predefined_package, "Letter"); assert.equal(calls[0].body.shipment.to_address.zip, "32801");
  assert.equal(shippo.length, 0);
  const r = await labels.adminBuyLabel({ orderId: "p1", rateId: q.rate.rateId, oz: q.oz, amount: q.rate.amount }, ADMIN);
  assert.equal(r.shipped, true); assert.equal(r.letter, true);
  const o = db.docs.get("orders/p1");
  assert.deepEqual([o.status, o.fulfillment.tracking, o.fulfillment.labelCost, o.fulfillment.label.by], ["shipped", "", 1.07, "easypost"]);
  await assert.rejects(labels.adminBuyLabel({ orderId: "p1", rateId: q.rate.rateId }, ADMIN), (e) => ["already-exists", "failed-precondition"].includes(e.code));
});

test("letters: a stiff bookmark pays the surcharge, too heavy is refused, a package can still be picked, no key says so", async () => {
  let s = setupLetter({ items: [{ kind: "paper", type: "bookmark", id: "bookmark/bloom", title: "Bloom", qty: 2, unit: 4.99 }] });
  const q = await s.labels.adminLabelQuote({ orderId: "p1" }, ADMIN);
  assert.equal(q.stiff, true); assert.equal(q.oz, 1); assert.equal(s.calls[0].body.shipment.options.machinable, false);
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "p1", oz: 4 }, ADMIN), (e) => /too heavy/.test(e.message));
  assert.equal((await s.labels.adminLabelQuote({ orderId: "p1", pkg: "envelope" }, ADMIN)).pkg, "envelope");
  s = setupLetter({ key: "" });
  await assert.rejects(s.labels.adminLabelQuote({ orderId: "p1" }, ADMIN), (e) => /EasyPost key/.test(e.message));
  s = setupLetter({ letter: false });
  assert.equal((await s.labels.adminLabelQuote({ orderId: "p1", pkg: "letter" }, ADMIN)).pkg, "envelope");
});
