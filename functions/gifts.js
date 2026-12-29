"use strict";
/* The gift magnets (5 Dec 2026): designs made only to give away (tools/gift_magnets.py -> assets/print/_gift,
   functions/gift-designs.json), never sold. Each paid order gets some on its print sheet, by the owners' rule in
   Settings › Supplies (settings/supplies: giftMagnets per order, plus one more every giftEvery magnets, at most
   giftMax): by default 1 to 9 magnets -> 1, 10 to 19 -> 2, 20 or more -> 3. They replace the old logo magnet.
   A customer who orders again gets designs they haven't had yet (same email, else same name and ZIP code).
   No design repeats, whoever the customer is, until all of them went out (29 Dec 2026: "Thanks a bunch" came out twice in
   three orders, because each order was drawn on its own), and the background differs from the last few.
   The choice is saved on the order (printGifts) the first time its sheet is made, so it never changes after that;
   they appear only on the print sheet, never on the packing slip or anywhere the customer sees. */
const deps = require("./deps");
const DESIGNS = require("./gift-designs.json");

const RULE = { base: 1, every: 10, max: 3 };
const RECENT = 4;   // the last gifts whose background colour a new one avoids
const OPEN = new Set(["paid", "in_production"]);

const num = (v, d) => (Number.isFinite(Number(v)) && v !== null && v !== "" ? Number(v) : d);

/** Pure: the rule from settings/supplies. */
function ruleOf(cfg) {
  cfg = cfg || {};
  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, Math.round(v)));
  return {
    base: clamp(num(cfg.giftMagnets, RULE.base), 0, 5),
    every: clamp(num(cfg.giftEvery, RULE.every), 0, 1000),
    max: clamp(num(cfg.giftMax, RULE.max), 0, 10),
  };
}

/** Pure: how many gift magnets an order of `magnets` magnets gets. */
function giftCount(magnets, rule = RULE) {
  const m = Math.max(0, Math.floor(num(magnets, 0)));
  if (!m) return 0;
  const n = rule.base + (rule.every > 0 ? Math.floor(m / rule.every) : 0);
  return Math.max(0, Math.min(rule.max, n));
}

/** Pure: who the customer is, to remember what they already got: "e:<email>", else "n:<name>|<zip>", else null. */
function customerKey(order) {
  order = order || {};
  const email = String(order.email || "").trim().toLowerCase();
  if (/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return `e:${email}`;
  const sh = order.shipping || {};
  const name = String(sh.name || order.name || "").trim().toLowerCase().replace(/\s+/g, " ");
  const zip = String((sh.address && sh.address.postal_code) || "").trim().slice(0, 5);
  if (name && zip && !/customer$/.test(name)) return `n:${name}|${zip}`;
  return null;
}

/* a small seeded shuffle, so the same order always gets the same picks (and tests are steady) */
function hash(s) {
  let h = 2166136261;
  for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); }
  return h >>> 0;
}
function shuffled(list, seed) {
  const a = list.slice();
  let x = hash(seed) || 1;
  for (let i = a.length - 1; i > 0; i--) {
    x ^= x << 13; x >>>= 0; x ^= x >>> 17; x ^= x << 5; x >>>= 0;
    const j = x % (i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/**
 * Pure: n different designs: ones this customer hasn't had first, then the ones that went out the fewest times in the
 * shop (`used`: ids of every gift given, newest first), then a background unlike the last few. [{id, title, border}]
 */
function pick(n, had = [], seed = "", designs = DESIGNS, used = []) {
  const seen = new Set(had);
  const times = usedCount(used);
  const bgOf = new Map(designs.map((d) => [`_gift/${d.slug}`, d.bg]));
  const recent = used.slice(0, RECENT).map((id) => bgOf.get(id));
  let left = shuffled(designs, seed);
  const out = [];
  while (out.length < n && left.length) {
    const score = (d) => {
      const id = `_gift/${d.slug}`;
      return (seen.has(id) ? 1e6 : 0) + (times[id] || 0) * 10 + (recent.includes(d.bg) ? 1 : 0);
    };
    const best = left.reduce((a, d) => (score(d) < score(a) ? d : a));
    out.push(best);
    recent.unshift(best.bg);
    left = left.filter((d) => d !== best);
  }
  return out.map((d) => ({ id: `_gift/${d.slug}`, title: d.title, border: d.bg }));
}

/** Pure: {id: times} from a list of gift ids. */
function usedCount(ids) {
  const c = {};
  for (const id of ids) c[id] = (c[id] || 0) + 1;
  return c;
}

/** Every gift id on the shop's other orders, newest first (the last 500 orders; canceled ones never went out). */
async function usedGifts(db, exceptId) {
  const q = await db.collection("orders").orderBy("createdAt", "desc").limit(500).get();
  return q.docs.filter((d) => d.id !== exceptId).map((d) => d.data())
    .filter((o) => Array.isArray(o.printGifts) && o.status !== "canceled")
    .sort((a, b) => String(b.createdAt || "").localeCompare(String(a.createdAt || "")))
    .flatMap((o) => o.printGifts.filter((g) => g && g.id).map((g) => g.id));
}

/** Pure: the tiles the print sheet adds for an order's saved gifts. */
function tilesOf(order) {
  return (Array.isArray(order && order.printGifts) ? order.printGifts : [])
    .filter((g) => g && /^_gift\/[a-z0-9-]+$/.test(String(g.id || "")))
    .map((g) => {
      const slug = String(g.id).split("/")[1];
      return { kind: "design", id: g.id, collection: "_gift", slug, title: String(g.title || slug), key: `design:${g.id}`, label: "Gift", ...(g.border ? { border: g.border } : {}) };
    });
}

/**
 * Chooses the order's gifts once (paid orders not shipped yet) and saves them; returns the order with printGifts.
 * Orders that already have printGifts, or are past printing, come back as they are. Never throws.
 */
async function ensure(ref, orderId, order) {
  if (!order || Array.isArray(order.printGifts) || !OPEN.has(order.status) || !ref) return order;
  try {
    const db = deps.db();
    const cfgSnap = await db.collection("settings").doc("supplies").get();
    const rule = ruleOf(cfgSnap.exists ? cfgSnap.data() : {});
    const P = require("./printsheet");
    // nothing of the order prints (custom orders, packages made by hand): no sheet just for the gifts
    const prints = P.planTiles({ ...order, printGifts: [] }).tiles.length > 0;
    const n = prints ? giftCount(P.magnetCount(order), rule) : 0;
    const key = customerKey(order);
    const had = [];
    if (key && n) {
      const q = await db.collection("orders").where("giftKey", "==", key).limit(40).get();
      q.docs.forEach((d) => { if (d.id !== orderId) (d.data().printGifts || []).forEach((g) => g && g.id && had.push(g.id)); });
    }
    const used = n ? await usedGifts(db, orderId) : [];
    const gifts = pick(n, had, orderId || order.number || "", DESIGNS, used);
    const saved = await db.runTransaction(async (tx) => {
      const snap = await tx.get(ref);
      const cur = snap.exists ? snap.data() : {};
      if (Array.isArray(cur.printGifts)) return cur.printGifts;   // someone else chose a moment ago: keep theirs
      tx.update(ref, { printGifts: gifts, giftKey: key, updatedAt: new Date().toISOString() });
      return gifts;
    });
    return { ...order, printGifts: saved, giftKey: key };
  } catch (err) {
    console.warn("[gifts] could not choose the gift magnets for", order.number || orderId, err && err.message);
    return order;
  }
}

module.exports = { DESIGNS, RULE, ruleOf, giftCount, customerKey, pick, usedCount, usedGifts, tilesOf, ensure };
