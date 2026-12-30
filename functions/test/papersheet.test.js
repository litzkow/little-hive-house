"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const S = require("../papersheet");

test("bookmark sheets: one piece per copy, sets opened, 4 on a page, magnets left out", () => {
  const p = S.plan({ lang: "pt", items: [
    { kind: "design", id: "places/new-york", qty: 5 },
    { kind: "paper", type: "bookmark", id: "bookmark/bloom-pt", title: "Floresça", qty: 2 },
    { kind: "paper", type: "bookmark", id: "bookmark-set/readers", set: ["bookmark/one-more-chapter", "bookmark/lost-in-a-book", "bookmark/stay-up-late"], qty: 1 },
    { kind: "paper", type: "bookmark", id: "custom/bookmark", custom: true, file: "uploads/abc123/l/1.png", words: "Luna", qty: 1 },
    { kind: "paper", type: "card", id: "custom/card", title: "Card", qty: 1 },
  ] });
  assert.equal(p.pieces.length, 6);
  assert.equal(p.sheets, 2);
  assert.deepEqual(p.skipped, ["Card"]);
  assert.deepEqual(p.pieces[0], { front: { url: "assets/print/_paper/bookmark/bloom-pt.jpg" }, back: { url: "assets/print/_paper/bookmark/bloom-pt_v.jpg" }, title: "Floresça" });
  assert.deepEqual(p.pieces[5].front, { path: "uploads/abc123/l/1.png" });
  assert.equal(p.pieces[5].back.url, "assets/print/_paper/bookmark/page-by-page-pt_v.jpg");
});

test("bookmark sheets: every piece is centred across the page, so the back falls behind its front", () => {
  for (let n = 0; n < S.PER; n++) {
    const s = S.spot(n);
    assert.equal(s.x * 2 + s.w, 612);          // same margin left and right: turning the page over keeps the place
    assert.ok(s.y > 36 && s.y + s.h < 792 - 36);
  }
  assert.equal(S.spot(0).y, 792 - (S.spot(3).y + S.spot(3).h));
});
