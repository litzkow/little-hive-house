"use strict";
const test = require("node:test");
const assert = require("node:assert");
const { problemsOf, reasonPt } = require("../amazon-watch")._internal;

test("watch: removals and blocks count, Amazon's 48-hour review doesn't (8 Dec 2026)", () => {
  const item = { issues: [
    { code: "4000003", severity: "ERROR", message: "We are reviewing this listing to determine if any additional information is required. Please allow up to 48 hours." },
    { code: "18741", severity: "ERROR", message: "Trademark misuse (Contigo): the product detail page was removed." },
    { code: "90220", severity: "WARNING", message: "A suggested value is missing." },
  ] };
  const p = problemsOf(item);
  assert.equal(p.length, 1);
  assert.equal(reasonPt(p[0]), "marca registrada (Contigo)");
  assert.equal(problemsOf({ issues: [{ severity: "WARNING", message: "x", enforcements: { actions: [{ action: "SEARCH_SUPPRESSED" }] } }] }).length, 1);
  assert.equal(problemsOf({}).length, 0);
  assert.equal(reasonPt({ text: "The 'brand' value is required." }), "falta ou está errada uma informação");
});
