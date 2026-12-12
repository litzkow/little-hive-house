// The painted designs (Dec 2026): the letters the customer picks travel with the order; anything odd is dropped.
const test = require("node:test");
const assert = require("node:assert");
const { cleanDesign } = require("../pricing");

test("the letters picked in the studio are kept", () => {
  const d = cleanDesign({ slug: "trainer-art-2", text: { name: "Fit with Karina", line: "(407) 555-0142" }, font: "script" });
  assert.strictEqual(d.font, "script");
  assert.deepStrictEqual(d.text, { name: "Fit with Karina", line: "(407) 555-0142" });
});

test("a strange font name is dropped, never trusted", () => {
  assert.strictEqual(cleanDesign({ slug: "trainer-art-2", text: {}, font: "<script>" }).font, undefined);
  assert.strictEqual(cleanDesign({ slug: "trainer-art-2", text: {}, font: "a".repeat(20) }).font, undefined);
});
