"use strict";
/* The second "your cart is still saved" email (scheduled.js secondReminders) and the checkout's recovery settings. */
const test = require("node:test");
const assert = require("node:assert");
const S = require("../scheduled");

test("second reminder: 22 h to 4 days after the first, still pending, with a live link, once", () => {
  const now = Date.parse("2026-12-05T12:00:00Z"), h = (n) => new Date(now - n * 3600000).toISOString();
  const base = { status: "pending", email: "a@b.co", marketing: true, recovery: { url: "https://buy.stripe.com/r/x", expiresAt: "2027-01-01T00:00:00Z" } };
  const pick = (data) => S.secondReminders([{ id: "o", data }], now).length;
  assert.equal(pick({ ...base, emails: { abandoned: h(23) } }), 1);
  assert.equal(pick({ ...base, emails: { abandoned: h(10) } }), 0, "too soon");
  assert.equal(pick({ ...base, emails: { abandoned: h(120) } }), 0, "too late");
  assert.equal(pick({ ...base, emails: { abandoned: h(23), abandoned2: h(1) } }), 0, "only once");
  assert.equal(pick({ ...base, status: "paid", emails: { abandoned: h(23) } }), 0);
  assert.equal(pick({ ...base, marketing: false, emails: { abandoned: h(23) } }), 0, "only with the customer's yes");
  assert.equal(pick({ ...base, recovery: {}, emails: { abandoned: h(23) } }), 0, "no link, no email");
});
