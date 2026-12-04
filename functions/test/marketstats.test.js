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
