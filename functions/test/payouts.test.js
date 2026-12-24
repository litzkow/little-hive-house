"use strict";
const test = require("node:test"), assert = require("node:assert/strict");
const P = require("../payouts");

test("Stripe: only paid payouts are in the bank; the balance and payouts on the way are still to come", () => {
  const r = P.shapeStripe([{ status: "paid", currency: "usd", amount: 7449, arrival_date: 1796601600 }, { status: "paid", currency: "usd", amount: 4105, arrival_date: 1795046400 },
    { status: "in_transit", currency: "usd", amount: 500, arrival_date: 1796700000 }, { status: "failed", currency: "usd", amount: 999 }],
  { available: [{ amount: 100, currency: "usd" }], pending: [{ amount: 250, currency: "usd" }] });
  assert.deepEqual(r, { deposited: 115.54, count: 2, last: "2026-12-07", waiting: 8.5 });
});
test("Etsy: the balance, what it took in ads and listings, and deposits when there are some; no entry counts twice", () => {
  const e = [{ entry_id: 1, amount: 4337, description: "PAYMENT_GROSS", created_timestamp: 1796800000 }, { entry_id: 2, amount: -100, description: "prolist", created_timestamp: 1796800001 },
    { entry_id: 3, amount: -20, description: "listing", created_timestamp: 1796800002 }, { entry_id: 4, amount: 20, description: "listing_refund", created_timestamp: 1796800003 }];
  assert.deepEqual(P.shapeEtsy([...e, e[0]]), { deposited: 0, count: 0, last: "", waiting: 42.37, ads: 1, listings: 0 });
  const r = P.shapeEtsy([...e, { entry_id: 5, amount: -4000, description: "DISBURSE2", created_timestamp: 1796860800 }]);
  assert.equal(r.deposited, 40); assert.equal(r.count, 1); assert.equal(r.waiting, 2.37); assert.equal(r.last, "2026-12-10");
});
test("TikTok: paid is in the bank, processing and unsettled are still to come", () => {
  const r = P.shapeTikTok([{ status: "PAID", amount: { value: "10.50" }, paid_time: 1796601600 }, { status: "PROCESSING", amount: { value: "3" } }, { status: "FAILED", amount: { value: "9" } }], { sum_est_settlement_amount: "4.25" });
  assert.deepEqual(r, { deposited: 10.5, count: 1, last: "2026-12-07", waiting: 7.25 });
});
test("one store that doesn't answer never hides the others", async () => {
  const r = await P.read({ site: async () => ({ deposited: 1 }), etsy: async () => { throw new Error("x"); } });
  assert.deepEqual(r, { site: { deposited: 1 }, etsy: { error: true } });
});
test("only the owners", async () => { await assert.rejects(P.adminPayouts({}, null)); });
