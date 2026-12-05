"use strict";
/* Amazon labels from the Hive Admin (Dec 5 2026): the request has no buyer address, the right rate and PNG are picked,
   and the label pictures are forgotten after 30 days. */
const test = require("node:test");
const assert = require("node:assert/strict");
const L = require("../amazon-labels")._internal;

const order = { number: "LHH-1008", source: "amazon", amazon: { orderId: "113-3999986-9022616" },
  items: [{ kind: "design", title: "One Day at a Time", qty: 1, unit: 5.99, amazon: { itemId: "12345678901234", sku: "home-notes-16" } }] };
const from = { name: "Little Hive House", street1: "205 Horseshoe Dam Rd", street2: "Site 58", city: "Whitesburg", state: "GA", zip: "30185", phone: "6198134061", email: "support@littlehivehouse.com" };

test("the rates request names the Amazon order and its item, and never a buyer address", () => {
  const r = L.ratesRequest(order, from, { length: "7", width: "5", height: "1" }, 4);
  assert.equal(r.channelDetails.channelType, "AMAZON");
  assert.equal(r.channelDetails.amazonOrderDetails.orderId, "113-3999986-9022616");
  assert.equal(r.shipTo, undefined);
  assert.deepEqual(r.packages[0].weight, { value: 4, unit: "OUNCE" });
  assert.deepEqual(r.packages[0].dimensions, { length: 7, width: 5, height: 1, unit: "INCH" });
  assert.deepEqual(r.packages[0].items[0], { itemIdentifier: "12345678901234", quantity: 1, itemValue: { value: 5.99, unit: "USD" }, description: "One Day at a Time" });
  assert.equal(r.packages[0].insuredValue.value, 5.99);
  assert.equal(r.packages[0].packageClientReferenceId, "LHH-1008");
  assert.equal(r.shipFrom.addressLine1, "205 Horseshoe Dam Rd");
  assert.equal(r.shipFrom.postalCode, "30185");
  assert.throws(() => L.ratesRequest({ ...order, items: [{ kind: "design", qty: 1 }] }, from, { length: 7, width: 5, height: 1 }, 4), /no Amazon item ids/);
});

const spec = (format, w, l, dpis) => ({ format, size: { width: w, length: l, unit: "INCH" }, printOptions: [{ supportedDPIs: dpis, supportedPageLayouts: ["DEFAULT"], supportedFileJoiningOptions: [false], supportedDocumentDetails: [{ name: "LABEL", isMandatory: true }] }] });
const rate = (id, carrier, service, price, specs = [spec("PNG", 4, 6, [203, 300])], extra = {}) => ({ rateId: id, carrierName: carrier, carrierId: carrier.toUpperCase(), serviceName: service, serviceId: service, totalCharge: { value: price, unit: "USD" }, supportedDocumentSpecifications: specs, ...extra });

test("the rate: USPS Ground Advantage, the cheapest, with a 4x6 PNG; nothing that needs more inputs", () => {
  const rs = [rate("a", "USPS", "USPS Priority Mail", 9.1), rate("b", "USPS", "USPS Ground Advantage", 4.7), rate("c", "UPS", "UPS Ground", 3.9),
    rate("d", "USPS", "USPS Ground Advantage", 4.2, [spec("PDF", 4, 6, [300])]), rate("e", "USPS", "USPS Ground Advantage", 4.1, undefined, { requiresAdditionalInputs: true })];
  assert.equal(L.pickRate(rs).rateId, "b");
  assert.equal(L.pickRate([rate("c", "UPS", "UPS Ground", 3.9)]), null);
  assert.deepEqual(L.pngSpec(rs[1]), { format: "PNG", size: { width: 4, length: 6, unit: "INCH" }, dpi: 300, pageLayout: "DEFAULT", needFileJoining: false, requestedDocumentTypes: ["LABEL"] });
  assert.equal(L.pngSpec(rs[3]), null);
  assert.deepEqual(L.rateView(rs[1]), { rateId: "b", amount: 4.7, currency: "USD", service: "USPS USPS Ground Advantage", days: null });
});

test("labels bought more than 30 days ago are the ones to delete", () => {
  const now = Date.parse("2027-01-10T12:00:00Z");
  const o = (id, at, path = "labels/amazon-x.png") => ({ id, fulfillment: { label: { by: "amazon", path, at } } });
  const r = L.expired([o("old", "2026-12-05T12:00:00Z"), o("new", "2026-12-20T12:00:00Z"), o("gone", "2026-12-01T12:00:00Z", ""), { id: "site", fulfillment: { label: { url: "x", at: "2026-11-01T00:00:00Z" } } }], now);
  assert.deepEqual(r.map((x) => x.id), ["old"]);
});
