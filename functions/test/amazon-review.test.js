"use strict";
/* Amazon's "we are reviewing this listing" is a note, not a problem to fix (4 Dec 2026). */
const test = require("node:test");
const assert = require("node:assert/strict");
const { _internal: A } = require("../amazon-listings");

test("Amazon reviewing a listing doesn't make the collection need a fix", () => {
  const msg = "We are reviewing this listing to determine if any additional information is required. Please allow up to 48 hours for this process to complete.";
  assert.ok(A.isReview({ message: msg }));
  const row = { state: "issues", issues: [{ severity: "ERROR", message: msg, count: 1 }] };
  const out = A.fixReview(row);
  assert.equal(out.state, "sent");
  assert.equal(out.issues[0].severity, "INFO");
  const real = { state: "issues", issues: [{ severity: "ERROR", message: msg }, { severity: "ERROR", message: "The value 'x' is not valid" }] };
  assert.equal(A.fixReview(real).state, "issues", "a real problem still shows");
  assert.equal(A.fixReview({ state: "sent" }).state, "sent");
});
