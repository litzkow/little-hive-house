"use strict";
/* Adding magnets to an order that's already placed (addon.js): only when the owners allow it, only while "Order
   received", at the prices of the moment the order was placed, one new card hold for the whole new total and the
   old hold released. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket, fakeNet } = require("./fakes");
const deps = require("../deps");

const ADMIN = { uid: "admin1", token: { email: "litzkowthiago@gmail.com", admin: true, email_verified: true, firebase: { sign_in_provider: "password" } } };
// Black Friday day (27 Nov 2026, 30% off and free shipping in catalog.json) vs. the next day (20% off)
const FRIDAY = "2026-11-27T19:00:00.000Z";

function setup({ status = "paid", addOn = true, until = "2099-01-01T00:00:00.000Z", payment = { state: "authorized" } } = {}) {
  Object.assign(process.env, { STRIPE_SECRET_KEY: "sk_test_x", RESEND_API_KEY: "re_x", SITE_URL: "https://littlehivehouse.com",
    MAIL_FROM: "Little Hive House <hello@littlehivehouse.com>", MAIL_ADMIN: "support@littlehivehouse.com", ADMIN_EMAILS: "litzkowthiago@gmail.com" });
  const db = new FakeDB(), net = fakeNet();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  globalThis.fetch = net.fetch;
  db.docs.set("orders/o1", {
    number: "LHH-1023", email: "camila@example.com", name: "Camila", status, createdAt: FRIDAY, paidAt: FRIDAY,
    items: [{ kind: "design", id: "fall/pumpkin-patch", title: "Pumpkin Patch", collection: "fall", qty: 2, unit: 5 }],
    pricing: { subtotal: 10, shipping: 0, tax: 0.42, total: 7.42, currency: "usd" },
    payment, stripe: { paymentIntent: "pi_old" },
    ...(addOn ? { addOn: { allowed: true, priceAt: FRIDAY, until } } : {}),
    timeline: [], adminNotes: [], emails: {},
  });
  require("../printsheet").setBuilder(async () => ({ pdf: Buffer.from("%PDF"), slip: Buffer.from("%PDF"), pages: 1, sheets: 1, tiles: 4 }));
  return { db, net, A: require("../addon") };
}
const who = { number: "lhh-1023", email: "Camila@Example.com" };
const cart = [{ kind: "design", id: "faith-christian/rejoice-in-the-lord-pt", qty: 1 }, { kind: "design", id: "faith-jewish/shalom", qty: 1 }];

test("closed unless the owners opened it, the order is still waiting and the card only held", async () => {
  const { A } = setup({ addOn: false });
  assert.equal((await A.addOnStatus(who, null)).allowed, false);
  const s2 = setup({ status: "in_production" });
  assert.match((await s2.A.addOnStatus(who, null)).reason, /started making/);
  const s3 = setup({ until: "2020-01-01T00:00:00.000Z" });
  assert.match((await s3.A.addOnStatus(who, null)).reason, /ended/);
  const s4 = setup();
  const r = await s4.A.addOnStatus(who, null);
  assert.equal(r.allowed, true);
  assert.equal(r.sale.name, "Black Friday");
  assert.equal(r.sale.pct, 30);
  await assert.rejects(s4.A.addOnStatus({ number: "LHH-1023", email: "someone@else.com" }, null), /couldn't find/);
});

test("the new magnets get the prices of the moment the order was placed, without shipping", async () => {
  const { A } = setup();
  const q = await A.addOnQuote({ ...who, cart }, null);
  // 2 designs at $5 = $10, Friday's 30% off -> $7.00 (the next day it would be 20% -> $8.00)
  assert.equal(q.goods, 7);
  assert.equal(q.saved, 3);
  assert.equal(q.sale.pct, 30);
});

test("checkout: one session for the whole new total, held; completing it merges, moves the hold and releases the old one", async () => {
  const { A, db, net } = setup();
  let sessionParams = null;
  net.handlers["POST /v1/checkout/sessions"] = (p) => { sessionParams = p; return { id: "cs_add", url: "https://checkout.stripe.com/c/cs_add" }; };
  const r = await A.addOnCheckout({ ...who, cart, lang: "pt" }, null, null);
  assert.equal(r.url, "https://checkout.stripe.com/c/cs_add");
  assert.equal(sessionParams["payment_intent_data[capture_method]"], "manual");
  assert.equal(sessionParams["metadata[addOn]"], "1");
  assert.equal(sessionParams["line_items[0][price_data][unit_amount]"], "700");   // the order as it was, before tax ($7.42 - $0.42)
  assert.match(sessionParams["line_items[0][price_data][product_data][name]"], /LHH-1023/);
  assert.equal(sessionParams["shipping_options[0][shipping_rate_data][fixed_amount][amount]"], "0");
  const pend = db.get("orders/o1").addOn.pending;
  assert.equal(pend.sessionId, "cs_add");
  assert.equal(pend.goods, 7);

  net.handlers["POST /v1/payment_intents/pi_old/cancel"] = () => ({ id: "pi_old", status: "canceled" });
  const session = {
    id: "cs_add", client_reference_id: "o1", metadata: { orderId: "o1", addOn: "1" }, payment_status: "unpaid", amount_total: 1484,
    total_details: { amount_tax: 84 }, customer_details: { email: "camila@example.com", name: "Camila", address: { line1: "1 Main St", city: "Atlanta", state: "GA", postal_code: "30301", country: "US" } },
    shipping_details: { name: "Camila", address: { line1: "1 Main St", city: "Atlanta", state: "GA", postal_code: "30301", country: "US" } },
    payment_intent: { id: "pi_new", status: "requires_capture", latest_charge: { payment_method_details: { card: { capture_before: 1900000000 } } } },
  };
  const done = await require("../checkout").completeCheckout(session);
  assert.equal(done.added, true);
  const o = db.get("orders/o1");
  assert.equal(o.items.length, 3);
  assert.equal(o.stripe.paymentIntent, "pi_new");
  assert.equal(o.payment.state, "authorized");
  assert.equal(o.pricing.total, 14.84);
  assert.equal(o.pricing.added, 7);
  assert.equal(o.addOn.pending, null);
  assert.equal(o.addOn.done.length, 1);
  assert.ok(net.calls.some((c) => c.path === "/v1/payment_intents/pi_old/cancel"));
  // the customer gets the updated confirmation, the owners the alert
  assert.ok(net.emails.some((e) => e.to.includes("camila@example.com")));
  // the webhook and the thank-you page both finish the same session: merged once
  await require("../checkout").completeCheckout(session);
  assert.equal(db.get("orders/o1").items.length, 3);
});

test("the owners open it on one order, by number", async () => {
  const { A, db } = setup({ addOn: false });
  await assert.rejects(A.adminAllowAddOn({ number: "LHH-1023" }, null));
  const r = await A.adminAllowAddOn({ number: "LHH-1023", days: 5 }, ADMIN);
  assert.equal(r.addOn.allowed, true);
  assert.equal(r.addOn.priceAt, FRIDAY);
  assert.equal(db.get("orders/o1").addOn.allowed, true);
});

test("a signed-in customer's open order is found by itself (the cart offers adding to it)", async () => {
  const { A, db } = setup();
  db.docs.set("orders/o1", { ...db.get("orders/o1"), uid: "u1" });
  const me = { uid: "u1", token: { email: "camila@example.com", email_verified: true, firebase: { sign_in_provider: "password" } } };
  const r = await A.addOnMine({}, me);
  assert.equal(r.order.number, "LHH-1023");
  assert.equal(r.order.sale.pct, 30);
  const other = { uid: "u2", token: { email: "x@example.com", email_verified: true, firebase: { sign_in_provider: "password" } } };
  assert.equal((await A.addOnMine({}, other)).order, null);
});

test("already charged (\"Charge now\" before the hold ended): she pays only the added magnets, charged at once; the first payment stays", async () => {
  const { A, db, net } = setup({ payment: { state: "captured", capturedAt: "2026-12-03T05:00:00.000Z" } });
  assert.equal((await A.addOnStatus(who, null)).allowed, true);
  let p = null;
  net.handlers["POST /v1/checkout/sessions"] = (x) => { p = x; return { id: "cs_diff", url: "https://checkout.stripe.com/c/cs_diff" }; };
  await A.addOnCheckout({ ...who, cart, lang: "en" }, null, null);
  assert.equal(p["payment_intent_data[capture_method]"], undefined, "charged right away, no hold");
  assert.equal(p["payment_intent_data[metadata][difference]"], "1");
  assert.ok(!Object.keys(p).some((k) => /line_items\[\d+\]\[price_data\]\[product_data\]\[name\]/.test(k) && /already placed/.test(p[k])), "no line for the order already paid");
  assert.match(p["custom_text[submit][message]"], /only pay for the magnets you added/);
  assert.equal(db.get("orders/o1").addOn.pending.mode, "difference");
  const session = {
    id: "cs_diff", client_reference_id: "o1", metadata: { orderId: "o1", addOn: "1" }, payment_status: "paid", amount_total: 742,
    total_details: { amount_tax: 42 }, customer_details: { email: "camila@example.com", name: "Camila", address: { line1: "1 Main St", city: "Atlanta", state: "GA", postal_code: "30301", country: "US" } },
    payment_intent: { id: "pi_diff", status: "succeeded" },
  };
  await require("../checkout").completeCheckout(session);
  const o = db.get("orders/o1");
  assert.equal(o.items.length, 3);
  assert.equal(o.stripe.paymentIntent, "pi_old", "the main payment stays the first one");
  assert.deepEqual(o.stripe.extraPayments.map((x) => [x.paymentIntent, x.amount]), [["pi_diff", 7.42]]);
  assert.equal(o.payment.state, "captured");
  assert.equal(o.pricing.total, 14.84);
  assert.equal(o.pricing.tax, 0.84);
  assert.ok(!net.calls.some((c) => /cancel/.test(c.path)), "nothing canceled");
});
