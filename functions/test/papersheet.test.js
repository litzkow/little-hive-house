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
  { kind: "paper", type: "card", id: "card/birthday-night-pt", size: "5 × 7 in", qty: 2 },
  { kind: "paper", type: "card", id: "card/cozy-cat", size: "5 × 7 in", qty: 1 },
] };

test("paper sheets: each kind apart, sets opened, one entry per copy, magnets left out", () => {
  const b = S.plan(order, "bookmark"), s = S.plan(order, "sticker"), c = S.plan(order, "card");
  assert.deepEqual([b.length, s.length, c.length], [6, 14, 3]);
  assert.equal(b[0].front.url, "assets/print/_paper/bookmark/breathe-pt.jpg");
  assert.equal(b[0].back.url, "assets/print/_paper/bookmark/breathe-pt_v.jpg");
  assert.deepEqual(b[5].front, { path: "uploads/abc123/l/1.png" });
  assert.deepEqual(s[0].front, { url: "assets/print/places/new-york-poster.jpg", or: "assets/art/places/new-york-poster.webp" });
  assert.equal(s[13].front.url, "assets/print/_paper/sticker-big/cat-1.jpg");
  assert.deepEqual(["bookmark", "sticker", "card"].map((k) => S.pages(S.plan(order, k), k).length), [4, 2, 6]);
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

test("stickers: every mix of sizes fits with its margins, each one once, and the plain packs take 12, 6 and 2 a page", () => {
  const all = (z) => S.pages(z.map((w) => ({ w, h: w })), "sticker");
  for (const [w, n, pages] of [[2, 20, 2], [3, 20, 4], [4, 20, 10], [2, 12, 1], [3, 6, 1], [4, 6, 3]]) assert.equal(all(Array(n).fill(w)).length, pages);
  for (let t = 0; t < 300; t++) {
    const z = Array.from({ length: [6, 12, 20][t % 3] }, (_, i) => 2 + ((t * 7 + i * i * 3 + i * t) % 3)), pg = all(z);
    assert.deepEqual(pg.flatMap((p) => p.at.map((s) => s.n)).sort((a, b) => a - b), z.map((_, i) => i));
    for (const p of pg) for (const s of p.at) {
      assert.equal(s.w, z[s.n]);
      assert.ok(s.x >= 0.39 && s.y >= 0.39 && s.x + s.w <= 8.11 && s.y + s.h <= 10.61, JSON.stringify([z, s]));
      for (const o of p.at) if (o.n !== s.n) assert.ok(o.x >= s.x + s.w + 0.29 || s.x >= o.x + o.w + 0.29 || o.y >= s.y + s.h + 0.29 || s.y >= o.y + o.h + 0.29);
    }
  }
});

test("round stickers: on their own pre-cut sheet of nine, where the circles are; the rest of the pack on the other one", () => {
  const order = { items: [
    { kind: "paper", type: "sticker", id: "sticker-pack/6", qty: 2, set: ["sticker/round-peonies", "sticker/cute-cat-01", "sticker/wide-yosemite", "sticker/cute-dog-01", "sticker/round-lemons", "sticker/cute-love-01"], sizes: [2.5, 2.5, 3.2, 3, 2.5, 4] },
    { kind: "paper", type: "sticker-round", id: "sticker-pack/6", qty: 1, set: Array(6).fill("sticker/round-peonies"), size: "2.5 in round" },
    { kind: "paper", type: "sticker-wide", id: "sticker-pack/6", qty: 1, set: Array(6).fill("sticker/wide-yosemite"), size: "3 × 2 in" },
  ] };
  const r = S.plan(order, "round"), s = S.plan(order, "sticker");
  assert.equal(r.length, 12); assert.ok(r.every((p) => p.w === 2.5 && p.h === 2.5));
  assert.equal(s.length, 12); assert.equal(s.filter((p) => p.w === 3 && p.h === 2).length, 8);
  const pg = S.pages(r, "round");
  assert.deepEqual(pg.map((p) => p.at.length), [9, 3]);
  assert.deepEqual([pg[0].at[0], pg[0].at[8]].map((a) => [a.x, a.y]), [[0.375, 1], [5.625, 7.5]]);   // the maker's template, PLS448
  const all = S.pages(s, "sticker").flatMap((p) => p.at.map((a) => a.n)).sort((a, b) => a - b);
  assert.deepEqual(all, s.map((_, i) => i));
});

test("cards: outside and inside on two pages, in the card's language", () => {
  const P = require("../pricing"), c = require("../catalog.json");
  const { items } = P.priceCart([{ kind: "paper", id: "card/cozy-cat-pt", qty: 2 }, { kind: "paper", id: "card/love-burgundy-fr", qty: 5 }, { kind: "paper", id: "sticker-pack/6", set: ["sticker/cute-love-06", "sticker/cute-dino-01", "sticker/places/new-york-poster", "sticker/furry-friends/walk-time-painted", "sticker/night-sky/to-the-moon-and-back", "sticker/cute-love-06"], qty: 1 }], c);
  assert.equal(S.plan({ items }, "sticker")[0].front.url, "assets/print/_paper/sticker/cute-love-06.jpg");
  const p = S.plan({ items }, "card");
  assert.equal(p.length, 7);
  assert.deepEqual([p[0].front.url, p[0].left.url, p[0].inside.url], ["card/cozy-cat-pt", "card-left/cozy-cat", "card-in/cozy-cat-pt"].map((x) => `assets/print/_paper/${x}.jpg`));
  assert.ok(p.slice(2).every((x) => /card-in\/[a-z-]+-fr\.jpg$/.test(x.inside.url) && !/-fr/.test(x.left.url)), JSON.stringify(p.slice(2)));
  const g = S.pages(p, "card");
  assert.equal(g.length, 14);
  assert.ok(g.every((x, i) => !!x.back === (i % 2 === 1)));
  assert.equal(P.priceCart([{ kind: "paper", id: "sticker-pack/6", set: ["sticker/cute-love-06", "sticker/cute-dino-01", "sticker/places/new-york-poster", "sticker/furry-friends/walk-time-painted", "sticker/night-sky/to-the-moon-and-back", "sticker/cute-love-06"], qty: 1 }, { kind: "paper", id: "card/cozy-cat", qty: 5 }], c).pricing.total, 34.49);
  for (const id of ["card/places/new-york-poster", "card/holidays/happy-birthday", "sticker/bee-kind/bee-kind"]) assert.throws(() => P.priceCart([{ kind: "paper", id, qty: 1 }], c));
});

test("made by the customer: the back matches the front, and a card keeps its message and our drawing", () => {
  const P = require("../pricing"), c = require("../catalog.json"), f = (n) => `uploads/abc123/p1/${n}.png`;
  const { items } = P.priceCart([{ kind: "paper", id: "custom/bookmark", file: f(1), base: "leaf-dad-kraft", qty: 1 }, { kind: "paper", id: "custom/card", file: f(1), inside: f(2), base: "photo-birthday-blush", words: "Ana", qty: 1 },
    { kind: "paper", id: "custom/card", file: f(1), base: "../x", qty: 1 }, { kind: "paper", id: "custom/sticker-big", file: f(1), inside: f(2), base: "wreath-birthday-night", count: 6, qty: 2 }], c);
  assert.equal(S.plan({ lang: "pt", items }, "bookmark")[0].back.url, "assets/print/_paper/bookmark/wild-and-free-pt_v.jpg");
  const [a, b] = S.plan({ items }, "card");
  assert.deepEqual([a.left.url, a.inside.path, b.left, b.inside], ["assets/print/_paper/card-left/birthday-blush.jpg", f(2), undefined, undefined]);
  assert.deepEqual([items[2].base, items[3].inside, S.plan({ items }, "sticker").length, S.plan({ items }, "sticker")[0].w], [undefined, undefined, 12, 3]);
  assert.throws(() => P.priceCart([{ kind: "paper", id: "custom/card", file: f(1), inside: "prints/x/y.png", qty: 1 }], c));
  const used = Object.values(require("../../tools/papel/bases.json").bookmark).map((x) => x.s);
  assert.ok(new Set(used).size === used.length && used.length > 160);
  for (const b of used) { const o = S.plan({ items: P.priceCart([{ kind: "paper", id: "custom/bookmark", file: f(1), base: b, qty: 1 }], c).items }, "bookmark"); assert.ok(c.paper.items[o[0].back.url.slice(20, -6)], o[0].back.url); }
});
