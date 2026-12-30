"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const S = require("../papersheet");
const order = { lang: "pt", items: [
  { kind: "design", id: "places/new-york", qty: 5 },
  { kind: "paper", type: "bookmark", id: "bookmark/breathe-pt", title: "Respire", qty: 2 },
  { kind: "paper", type: "bookmark", id: "bookmark-set/readers", set: ["bookmark/one-more-chapter", "bookmark/lost-in-a-book", "bookmark/stay-up-late"], qty: 1 },
  { kind: "paper", type: "bookmark", id: "custom/bookmark", custom: true, file: "uploads/abc123/l/1.png", words: "Luna", qty: 1 },
  { kind: "paper", type: "sticker", id: "sticker/places/new-york-poster", size: "2 × 2 in", qty: 13 },
  { kind: "paper", type: "sticker-big", id: "sticker-big/cat-1", size: "3 × 2 in", qty: 1 },
  { kind: "paper", type: "card", id: "card/holidays/happy-birthday-pt", size: "5 × 7 in", qty: 2 },
  { kind: "paper", type: "card", id: "card/roses", size: "5 × 7 in", qty: 1 },
] };

test("paper sheets: each kind apart, sets opened, one entry per copy, magnets left out", () => {
  const b = S.plan(order, "bookmark"), s = S.plan(order, "sticker"), c = S.plan(order, "card");
  assert.deepEqual([b.length, s.length, c.length], [6, 14, 3]);
  assert.equal(b[0].front.url, "assets/print/_paper/bookmark/breathe-pt.jpg");
  assert.equal(b[0].back.url, "assets/print/_paper/bookmark/breathe-pt_v.jpg");
  assert.deepEqual(b[5].front, { path: "uploads/abc123/l/1.png" });
  assert.deepEqual(s[0].front, { url: "assets/print/places/new-york-poster.jpg", or: "assets/art/places/new-york-poster.webp" });
  assert.equal(s[13].front.url, "assets/print/_paper/sticker-big/cat-1.jpg");
  assert.deepEqual([c[0].mat, c[2].mat], [true, undefined]);
  assert.deepEqual(["bookmark", "sticker", "card"].map((k) => S.pages(S.plan(order, k), k).length), [4, 3, 3]);
});

test("paper sheets: everything fits on the paper and a bookmark's back falls behind its front", () => {
  for (const k of ["bookmark", "sticker", "card"]) for (const p of S.pages(S.plan(order, k), k)) {
    const [W, H] = p.land ? [11, 8.5] : [8.5, 11];
    for (const s of p.at) {
      assert.ok(s.x >= 0.3 && s.y >= 0.3 && s.x + s.w <= W - 0.3 && s.y + s.h <= H - 0.3, JSON.stringify([k, s]));
      if (k === "bookmark") assert.equal(s.x * 2 + s.w, 8.5);
      for (const t of p.at) if (t.n !== s.n) assert.ok(t.x >= s.x + s.w + 0.29 || s.x >= t.x + t.w + 0.29 || t.y >= s.y + s.h + 0.29 || s.y >= t.y + t.h + 0.29);
    }
  }
});

test("cards: the line inside is on a second page, in the card's language, and sets bring theirs", () => {
  const P = require("../pricing"), c = require("../catalog.json");
  const { items } = P.priceCart([{ kind: "paper", id: "card/cozy-cat-pt", qty: 2 }, { kind: "paper", id: "card/faith-hindu/happy-diwali", qty: 1 }, { kind: "paper", id: "card-set/kind-fr", qty: 1 }, { kind: "paper", id: "sticker/faith-hindu/happy-diwali", qty: 3 }], c);
  const p = S.plan({ items }, "card");
  assert.equal(p.length, 8);
  assert.equal(p[0].inside.url, "assets/print/_paper/card-in/pet-pt.jpg");
  assert.equal(p[0].mat, undefined);
  assert.equal(p[2].inside.url, "assets/print/_paper/card-in/season.jpg");
  assert.ok(p.slice(3).every((x) => /card-in\/[a-z]+-fr\.jpg$/.test(x.inside.url)), JSON.stringify(p.slice(3)));
  const g = S.pages(p, "card");
  assert.equal(g.length, 16);
  assert.ok(g.every((x, i) => !!x.back === (i % 2 === 1)));
  assert.deepEqual(P.priceCart([{ kind: "paper", id: "sticker/faith-hindu/happy-diwali", qty: 3 }, { kind: "paper", id: "card/cozy-cat", qty: 5 }], c).pricing.total, 29 + 5.49);
  assert.throws(() => P.priceCart([{ kind: "paper", id: "card/places/new-york-poster", qty: 1 }], c));
  assert.throws(() => P.priceCart([{ kind: "paper", id: "sticker/bee-kind/bee-kind", qty: 1 }], c));
});
