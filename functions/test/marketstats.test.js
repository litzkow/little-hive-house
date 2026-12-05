"use strict";
const test = require("node:test");
const assert = require("node:assert");
const M = require("../marketstats");

const snap = (day, total, views, favorites = 1) => ({ day, etsy: { total, favorites, listings: 2, views, titles: { a: "Filipino Fridge Magnets", b: "Irish Fridge Magnets" } } });

test("Etsy views in a period: the last day kept minus the day before it began; top listings by views in it", () => {
  const snaps = [snap("2026-11-27", 100, { a: 60, b: 40 }), snap("2026-12-03", 130, { a: 80, b: 50 }), snap("2026-12-10", 160, { a: 95, b: 65 })];
  const r = M.shapeMarkets(snaps, [], 7, "2026-12-10");
  assert.equal(r.from, "2026-12-04");
  assert.equal(r.etsy.views, 30);
  assert.equal(r.etsy.partial, false);
  assert.deepEqual(r.etsy.top.map((t) => [t.title, t.views]), [["Filipino Fridge Magnets", 15], ["Irish Fridge Magnets", 15]]);
});

test("Etsy with only part of the period kept counts from the first day (partial), and with one day says nothing yet", () => {
  const r = M.shapeMarkets([snap("2026-12-05", 265, { a: 200, b: 65 }), snap("2026-12-10", 300, { a: 220, b: 80 })], [], 28, "2026-12-10");
  assert.equal(r.etsy.views, 35); assert.equal(r.etsy.partial, true); assert.equal(r.etsy.since, "2026-12-05");
  const one = M.shapeMarkets([snap("2026-12-10", 265, { a: 200, b: 65 })], [], 28, "2026-12-10");
  assert.equal(one.etsy.views, null); assert.equal(one.etsy.totalViews, 265); assert.deepEqual(one.etsy.top, []);
});

test("orders of each shop in the period, without cancelled ones", () => {
  const orders = [{ source: "etsy", createdAt: "2026-12-05T10:00:00Z", status: "shipped", total: 20 },
    { source: "etsy", createdAt: "2026-11-01T10:00:00Z", status: "shipped", total: 9 },
    { source: "tiktok", createdAt: "2026-12-06T10:00:00Z", status: "cancelled", total: 9 },
    { source: "tiktok", createdAt: "2026-12-07T10:00:00Z", status: "paid", total: 12.5 }];
  const r = M.shapeMarkets([], orders, 7, "2026-12-10");
  assert.equal(r.etsy, null);
  assert.deepEqual([r.tiktok.orders, r.tiktok.revenue, r.amazon.orders], [1, 12.5, 0]);
  const e = M.shapeMarkets([snap("2026-12-01", 1, { a: 1 })], orders, 7, "2026-12-10");
  assert.deepEqual([e.etsy.orders, e.etsy.revenue], [1, 20]);
});

/* TikTok Shop (5 Dec 2026): the day intervals TikTok sends, and a period's numbers from the kept days */
const iv = (start, imp, pv, extra = {}) => ({ start_date: start, end_date: start, product_impressions: imp, product_page_views: pv,
  avg_product_page_visitors: 1, buyers: 0, orders: 0, units_sold: 0, gmv: { amount: "0.00", currency: "USD" },
  product_page_view_breakdowns: [{ amount: 0, type: "LIVE" }, { amount: 1, type: "VIDEO" }, { amount: pv - 1, type: "PRODUCT_CARD" }],
  product_impression_breakdowns: [{ amount: 2, type: "LIVE" }, { amount: 0, type: "VIDEO" }, { amount: imp - 2, type: "PRODUCT_CARD" }], ...extra });

test("TikTok: each day's interval becomes the day's numbers, with page views by where they came from", () => {
  const d = M.shopDays([iv("2026-12-01", 71, 3), iv("2026-12-02", 47, 2, { orders: 1, buyers: 1, gmv: { amount: "12.50" } })]);
  assert.deepEqual(Object.keys(d), ["2026-12-01", "2026-12-02"]);
  assert.deepEqual([d["2026-12-01"].impressions, d["2026-12-01"].pageViews, d["2026-12-01"].video, d["2026-12-01"].card, d["2026-12-01"].liveImp], [71, 3, 1, 2, 2]);
  assert.deepEqual([d["2026-12-02"].orders, d["2026-12-02"].gmv], [1, 12.5]);
});

test("TikTok: the period adds up the kept days from its start, and the collections most opened come first", () => {
  const doc = { at: "2026-12-05T14:00:00Z", latest: "2026-12-03", days: {
    "2026-11-20": { impressions: 500, pageViews: 9, p: { places: [400, 9, 0] } },
    "2026-12-01": { impressions: 71, pageViews: 3, visitors: 1, video: 1, card: 2, p: { places: [20, 1, 0], irish: [30, 2, 0] } },
    "2026-12-02": { impressions: 47, pageViews: 2, visitors: 1, orders: 1, gmv: 12.5, p: { irish: [10, 1, 1], faith: [5, 0, 0] } },
  } };
  const r = M.shapeTikTok(doc, "2026-11-28", { irish: "Irish", places: "USA Places" });
  assert.deepEqual([r.impressions, r.pageViews, r.visitors, r.orders, r.gmv, r.days, r.from, r.latest], [118, 5, 2, 1, 12.5, 2, "2026-12-01", "2026-12-03"]);
  assert.deepEqual(r.top.map((t) => [t.name, t.pageViews, t.impressions]), [["Irish", 3, 40], ["USA Places", 1, 20], ["faith", 0, 5]]);
  assert.equal(M.shapeTikTok(null, "2026-11-28"), null);
});

test("TikTok in the other shops: its numbers when they are kept, otherwise it still says it needs the permission", () => {
  const doc = { days: { "2026-12-08": { impressions: 10, pageViews: 1 } } };
  const r = M.shapeMarkets([], [], 7, "2026-12-10", doc, {});
  assert.equal(r.tiktok.stats.impressions, 10);
  assert.equal(r.tiktok.needs, undefined);
  assert.equal(M.shapeMarkets([], [], 7, "2026-12-10").tiktok.needs, "analytics");
});
