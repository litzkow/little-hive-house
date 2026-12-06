"use strict";
/* Amazon orders (amazon-orders.js): a paid Amazon order becomes a Hive Admin order once, with the designs from the
   SKUs, no buyer name, email or street (the app reads no buyer data), Amazon's tax left out; pending and canceled
   orders wait; when Amazon says shipped, the order here turns shipped. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");

function setup(orders) {
  Object.assign(process.env, { ADMIN_EMAILS: "owner@lhh.com", SITE_URL: "https://littlehivehouse.com" });
  const db = new FakeDB();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  db.docs.set("amazon/auth", { refreshToken: "Atzr|x", clientId: "c", clientSecret: "s", access: "Atza|t", accessExpiresAt: 2e12, sellerId: "AOOYLNV4NSVZU" });
  db.docs.set("meta/counters", { orderNumber: 1041 });
  const calls = [];
  const M = require("../amazon");
  M._internal.setTransport(async (url) => {
    const u = new URL(String(url));
    calls.push({ p: u.pathname, q: Object.fromEntries(u.searchParams) });
    const ok = (payload) => ({ ok: true, status: 200, json: async () => ({ payload }) });
    if (u.pathname === "/orders/v0/orders") return ok({ Orders: orders() });
    if (/\/orderItems$/.test(u.pathname)) return ok({ OrderItems: ITEMS });
    return { ok: false, status: 404, json: async () => ({ errors: [{ message: "nope" }] }) };
  }, () => 1e12);
  return { db, calls };
}
const ITEMS = [
  { SellerSKU: "brasil-1", ASIN: "B01", OrderItemId: "i1", QuantityOrdered: 2, Title: "Saudade Classic Fridge Magnet", ItemPrice: { Amount: "11.98" }, ShippingPrice: { Amount: "3.99" }, PromotionDiscount: { Amount: "1.00" }, ItemTax: { Amount: "0.90" } },
  { SellerSKU: "brasil", ASIN: "B00", OrderItemId: "i2", QuantityOrdered: 1, Title: "Something odd", ItemPrice: { Amount: "5.99" } },
];
const ORDER = (status) => ({ AmazonOrderId: "113-1234567-1234567", OrderStatus: status, PurchaseDate: "2026-12-10T15:00:00Z", LatestShipDate: "2026-12-12T07:59:59Z",
  OrderTotal: { Amount: "21.86" }, IsPrime: false, ShippingAddress: { City: "Atlanta", StateOrRegion: "GA", PostalCode: "30301", CountryCode: "US" } });

test("a paid Amazon order comes in once, with its designs, no buyer data and no tax", async () => {
  let status = "Unshipped";
  const { db, calls } = setup(() => [ORDER(status), { ...ORDER("Pending"), AmazonOrderId: "p" }, { ...ORDER("Canceled"), AmazonOrderId: "c" }]);
  const r = await require("../amazon-orders").importOrders();
  assert.equal(r.added, 1);
  assert.equal(calls[0].q.MarketplaceIds, "ATVPDKIKX0DER");
  assert.match(calls[0].q.OrderStatuses, /Unshipped/);
  const o = db.get("orders/amazon-113-1234567-1234567");
  assert.equal(o.source, "amazon"); assert.equal(o.number, "LHH-1042"); assert.equal(o.status, "paid");
  assert.equal(o.email, ""); assert.equal(o.shipping.name, ""); assert.equal(o.shipping.address.line1, "");
  assert.equal(o.shipping.address.city, "Atlanta");
  assert.equal(o.items[0].kind, "design"); assert.equal(o.items[0].id, require("../etsy-listings.json").listings.find((l) => l.id === "brasil").designs[0]);
  assert.equal(o.items[0].qty, 2); assert.equal(o.items[0].unit, 5.99);
  assert.equal(o.items[1].kind, "custom");
  assert.equal(o.pricing.tax, 0);
  assert.equal(o.pricing.total, 20.96);   // 11.98 + 5.99 + 3.99 shipping − 1.00 promotion
  assert.equal(o.pricing.magnets, 3);
  assert.match(o.amazon.url, /sellercentral\.amazon\.com\/orders-v3\/order\/113-1234567-1234567/);
  assert.ok(o.adminNotes.some((n) => /Seller Central/.test(n.text)));
  // twice: nothing new; when Amazon says shipped, it turns shipped here
  const again = await require("../amazon-orders").importOrders();
  assert.equal(again.added, 0);
  status = "Shipped";
  const s = await require("../amazon-orders").importOrders();
  assert.equal(s.shipped, 1);
  const o2 = db.get("orders/amazon-113-1234567-1234567");
  assert.equal(o2.status, "shipped");
  assert.equal(o2.timeline.pop().status, "shipped");
});

test("not connected: nothing is asked", async () => {
  const { db, calls } = setup(() => []);
  db.docs.delete("amazon/auth");
  const r = await require("../amazon-orders").importOrders();
  assert.equal(r.connected, false);
  assert.equal(calls.length, 0);
});

test("itemFor: a Spanish or Portuguese phrase SKU is that language's design (6 Dec 2026)", () => {
  const { itemFor } = require("../amazon-orders");
  const fall = require("../etsy-listings.json").listings.find((l) => l.id === "fall");
  const es = itemFor({ SellerSKU: "fall-1-es", ASIN: "B1", OrderItemId: "x", QuantityOrdered: 1, ItemPrice: { Amount: "5.99" } });
  assert.equal(es.kind, "design");
  assert.equal(es.id, `${fall.designs[0]}-es`);
  const en = itemFor({ SellerSKU: "fall-1", ASIN: "B1", OrderItemId: "x", QuantityOrdered: 1, ItemPrice: { Amount: "5.99" } });
  assert.equal(en.id, fall.designs[0]);
  assert.equal(itemFor({ SellerSKU: "fall-1-xx", QuantityOrdered: 1, ItemPrice: { Amount: "5.99" } }).kind, "custom");
});
