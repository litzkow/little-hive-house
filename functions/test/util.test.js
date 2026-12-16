/* Run: node --test test/ */
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const U = require("../util");

test("clientIp uses the trusted last hop, not a caller-set first hop", () => {
  // Google appends the real caller IP at the end; the earlier entries are attacker-controllable.
  assert.equal(U.clientIp({ headers: { "x-forwarded-for": "9.9.9.9, 203.0.113.5" } }), "203.0.113.5");
  assert.equal(U.clientIp({ headers: { "x-forwarded-for": "1.1.1.1, 2.2.2.2, 203.0.113.7" } }), "203.0.113.7");
  // a single value stays itself; no header falls back to req.ip; nothing at all is empty
  assert.equal(U.clientIp({ headers: { "x-forwarded-for": "203.0.113.9" } }), "203.0.113.9");
  assert.equal(U.clientIp({ headers: {}, ip: "203.0.113.4" }), "203.0.113.4");
  assert.equal(U.clientIp(null), "");
});

test("a header the caller stuffs can't change the rate-limit bucket", () => {
  const real = "198.51.100.20";
  const a = U.clientIp({ headers: { "x-forwarded-for": `spoof-a, ${real}` } });
  const b = U.clientIp({ headers: { "x-forwarded-for": `spoof-b-different, ${real}` } });
  assert.equal(a, b);          // same real caller -> same bucket, whatever they prepend
});
