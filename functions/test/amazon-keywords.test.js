"use strict";
/* Each Amazon design gets its own search terms (4 Dec 2026). */
const test = require("node:test");
const assert = require("node:assert/strict");
const A = require("../amazon-listings")._internal;
const L = require("../etsy-listings.json");
const all = Array.isArray(L) ? L : L.listings;

test("a design's search terms start with its name and where it is, fit Amazon's 249 bytes, never repeat a word", () => {
  const places = all.find((l) => l.id === "places");
  const gc = A.rows(places).find((r) => r.name === "Grand Canyon");
  const k = A.childKeywords(places, gc);
  assert.match(k, /^grand canyon arizona national park souvenir/);
  for (const l of all) for (const r of A.rows(l)) {
    const kw = A.childKeywords(l, r), words = kw.split(" ");
    assert.ok(Buffer.byteLength(kw) <= 249, `${l.id} ${r.name}`);
    assert.equal(new Set(words).size, words.length, `${l.id} ${r.name} repeats a word`);
    assert.ok(!/satnam/i.test(kw));
  }
});
