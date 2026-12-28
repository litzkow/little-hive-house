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

test("tracking: a shipped Amazon order gets its USPS tracking from the packages, so Track opens USPS (6 Dec 2026)", async () => {
  const { db } = setup(() => [{ AmazonOrderId: "113-0000000-0000001", OrderStatus: "Shipped", PurchaseDate: "2026-12-05T20:15:00Z", OrderTotal: { Amount: "12.98" } }]);
  const M = require("../amazon");
  const asked = [];
  M._internal.setTransport(async (url) => {
    const u = new URL(String(url));
    asked.push(u.pathname + u.search);
    const ok = (body) => ({ ok: true, status: 200, json: async () => body });
    if (u.pathname === "/orders/v0/orders") return ok({ payload: { Orders: [{ AmazonOrderId: "113-0000000-0000001", OrderStatus: "Shipped", PurchaseDate: "2026-12-05T20:15:00Z", OrderTotal: { Amount: "12.98" } }] } });
    if (/\/orderItems$/.test(u.pathname)) return ok({ payload: { OrderItems: ITEMS } });
    if (u.pathname === "/orders/2026-01-01/orders/113-0000000-0000001") return ok({ order: { orderId: "113-0000000-0000001", packages: [{ carrier: "USPS", trackingNumber: "9300120787713706573736", shippingService: "USPS Ground Advantage" }] } });
    return { ok: false, status: 404, json: async () => ({ errors: [{ message: "nope" }] }) };
  }, () => 1e12);
  const { importOrders } = require("../amazon-orders");
  await importOrders();
  const o = db.docs.get("orders/amazon-113-0000000-0000001");
  assert.equal(o.status, "shipped");
  assert.equal(o.fulfillment.carrier, "usps");
  assert.equal(o.fulfillment.tracking, "9300120787713706573736");
  assert.equal(o.fulfillment.url, "");
  assert.ok(asked.some((p) => /includedData=PACKAGES$/.test(p)), "the packages are asked for");
  assert.ok(!asked.some((p) => /RECIPIENT|ADDRESS/.test(p)), "never the address");
  // an order shipped before the tracking existed gets it on a later run
  db.docs.set("orders/amazon-113-0000000-0000001", { ...o, fulfillment: { ...o.fulfillment, tracking: "", carrier: "other", url: "https://sellercentral.amazon.com/x" } });
  await importOrders();
  const o2 = db.docs.get("orders/amazon-113-0000000-0000001");
  assert.equal(o2.fulfillment.tracking, "9300120787713706573736");
  assert.equal(o2.fulfillment.url, "");
});

test("buyer name: kept when Amazon gives it (shipping role), else 'Amazon customer' and asked again a day later", async () => {
  const { db } = setup(() => []);
  const M = require("../amazon");
  let allowed = false;
  M._internal.setTransport(async (url) => {
    const u = new URL(String(url));
    const ok = (body) => ({ ok: true, status: 200, json: async () => body });
    if (u.pathname === "/orders/v0/orders") return ok({ payload: { Orders: [{ AmazonOrderId: "113-0000000-0000002", OrderStatus: "Unshipped", PurchaseDate: "2026-12-05T20:15:00Z", OrderTotal: { Amount: "5.99" } }] } });
    if (/\/orderItems$/.test(u.pathname)) return ok({ payload: { OrderItems: ITEMS } });
    if (/2026-01-01/.test(u.pathname) && u.searchParams.get("includedData") === "BUYER") return allowed ? ok({ order: { buyer: { buyerName: "Maria  Souza" } } }) : { ok: false, status: 403, json: async () => ({ errors: [{ message: "Access to requested resource is denied." }] }) };
    return { ok: false, status: 404, json: async () => ({ errors: [{ message: "nope" }] }) };
  }, () => 1e12);
  const { importOrders } = require("../amazon-orders");
  await importOrders();
  let o = db.docs.get("orders/amazon-113-0000000-0000002");
  assert.equal(o.name, "Amazon customer");
  allowed = true;
  await importOrders();                       // tried less than a day ago: not asked again yet
  assert.equal(db.docs.get("orders/amazon-113-0000000-0000002").name, "Amazon customer");
  db.docs.set("orders/amazon-113-0000000-0000002", { ...db.docs.get("orders/amazon-113-0000000-0000002"), nameTriedAt: "2026-12-01T00:00:00Z" });
  await importOrders();
  o = db.docs.get("orders/amazon-113-0000000-0000002");
  assert.equal(o.name, "Maria Souza");
  assert.equal(o.shipping.name, "Maria Souza");
});

test("canceled on Amazon: canceled here once, out of the sales and the materials; a shipped one is left alone (28 Dec 2026)", async () => {
  let status = "Unshipped";
  const { db, calls } = setup(() => [ORDER(status), { ...ORDER("Canceled"), AmazonOrderId: "never-here" }]);
  const { importOrders } = require("../amazon-orders");
  const R = require("../../admin/reports.js");
  const ID = "orders/amazon-113-1234567-1234567";
  await importOrders();
  assert.match(calls[0].q.OrderStatuses, /Canceled/);
  assert.equal(db.get("orders/amazon-never-here"), undefined);
  assert.equal(R.isSale(db.get(ID)), true);
  status = "Canceled";
  assert.equal((await importOrders()).canceled, 1);
  const o = db.get(ID);
  assert.equal(o.status, "canceled");
  assert.equal(o.amazon.status, "Canceled");
  assert.equal(o.amazon.orderId, "113-1234567-1234567");
  assert.equal(o.timeline[o.timeline.length - 1].status, "canceled");
  assert.equal(R.isSale(o), false);
  assert.equal(R.stage(o), "canceled");
  assert.equal(require("../supplies").usageList([o]).length, 0);
  assert.equal((await importOrders()).canceled, 0);
  assert.equal(db.get(ID).timeline.length, o.timeline.length);
  db.docs.set(ID, { ...o, status: "shipped" });
  assert.equal((await importOrders()).canceled, 0);
  assert.equal(db.get(ID).status, "shipped");
});
