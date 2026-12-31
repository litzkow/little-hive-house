"use strict";
/* "Email me this cart" in the site's cart (4 Dec 2026, from the visits research: most people who add to cart leave
   before checkout, and a cart they can open later on any device brings some back).
   saveCart keeps the cart's designs and big-order packs (savedCarts/{id}, 30 days) and emails the link, once per ask;
   photo magnets stay on the device they were made on (their photos only upload at checkout), so they aren't kept.
   loadCart gives the lines back for that link (assets/site.js puts them in the cart). The news checkbox subscribes
   like the footer form. Nothing here is marketing unless they tick it. */
const crypto = require("crypto");
const { fail, nowIso, siteUrl } = require("./config");
const deps = require("./deps");
const U = require("./util");
const P = require("./pricing");

const DAYS = 30;
const db = () => deps.db();

/** The lines worth keeping: designs and plain packs (not made in the studio or the QR maker), as the checkout reads them. */
function keepable(lines, catalog = P.loadCatalog()) {
  const out = [];
  let photos = 0;
  (Array.isArray(lines) ? lines : []).slice(0, P.MAX_LINES).forEach((l) => {
    if (!l || typeof l !== "object") return;
    const qty = Math.max(1, Math.min(100, Math.floor(Number(l.qty) || 1)));
    if (l.kind === "design" && catalog.designs[String(l.id)]) out.push({ kind: "design", id: String(l.id), qty });
    else if (l.kind === "paper" && /^sticker-pack\/(6|12|20)$/.test(String(l.id)) && Array.isArray(l.set) && l.set.length <= 20) {
      const line = { kind: "paper", id: String(l.id), qty, set: l.set.map((x) => String(x).slice(0, 120)), ...(Array.isArray(l.sizes) ? { sizes: l.sizes.slice(0, 20).map(Number) } : {}) };
      try { P.priceCart([line], catalog); out.push(line); } catch (e) { /* a sticker that left the shop */ }
    } else if (l.kind === "paper" && P.paperItem(String(l.id), catalog)) out.push({ kind: "paper", id: String(l.id), qty });
    else if (l.kind === "package" && catalog.packages[String(l.id)] && !l.design && !l.qr && !l.file) {
      const p = { kind: "package", id: String(l.id), qty };
      if (/^(sc:)?[a-z0-9-]{2,40}$/.test(String(l.style || ""))) p.style = String(l.style);
      out.push(p);
    } else if (l.kind === "custom" || l.kind === "photos" || l.kind === "package" || l.kind === "paper") photos += 1;
  });
  return { lines: out, photos };
}

const paperArt = (id) => { const m = /^(?:sticker|card)\/([a-z0-9-]+\/[a-z0-9-]+)$/.exec(id); return `assets/art/${m ? m[1] : `_paper/${id}`}.webp`; };

async function saveCart(data, auth, rawRequest) {
  const email = U.cleanEmail(data && data.email);
  await U.rateLimit("saveCart", U.clientIp(rawRequest) || email, 5, 3600);
  await U.rateLimit("saveCartTo", email, 3, 86400);
  const { lines, photos } = keepable(data && data.lines);
  if (!lines.length) fail("invalid-argument", "There's nothing in your cart we can save yet.");
  const priced = P.priceCart(lines);
  const id = crypto.randomBytes(12).toString("base64url");
  const lang = require("./emails/i18n").norm(data && data.lang);
  const now = Date.now();
  await db().collection("savedCarts").doc(id).set({ email, lines, photos, lang, createdAt: nowIso(), expiresAt: new Date(now + DAYS * 86400000).toISOString() });
  const order = { email, lang, status: "saved", items: priced.items, pricing: priced.pricing };
  await require("./mail").send({ to: email, kind: "saved_cart", data: { order, cartUrl: `${siteUrl()}/?cart=${id}`, photos, lang }, required: true });
  if (data && data.news === true) {
    try { await require("./public").subscribe({ email, source: "saved-cart", lang }, auth, rawRequest); } catch (e) { console.warn("[saveCart] subscribe", e.message); }
  }
  return { ok: true };
}

async function loadCart(data) {
  const id = String((data && data.id) || "");
  if (!/^[A-Za-z0-9_-]{12,32}$/.test(id)) fail("invalid-argument", "That cart link doesn't look right.");
  const s = await db().collection("savedCarts").doc(id).get();
  if (!s.exists || Date.parse(s.data().expiresAt) < Date.now()) fail("not-found", "This saved cart has expired. Your designs are still in the shop.");
  const catalog = P.loadCatalog();
  const lines = s.data().lines.map((l) => {
    if (l.kind === "design") { const d = catalog.designs[l.id]; return d ? { kind: "design", id: l.id, qty: l.qty, title: d.title, collection: d.collectionName || d.collection, price: d.price } : null; }
    if (l.kind === "paper" && l.set) {
      let it;
      try { it = P.priceCart([l], catalog).items[0]; } catch (e) { return null; }   // a sticker that left the shop
      return { kind: "paper", id: l.id, qty: l.qty, title: it.title, type: it.type, typeName: it.typeName, size: it.size, price: it.unit, art: paperArt(l.set[0]), set: l.set.length, ids: l.set, sizes: l.sizes || null };
    }
    if (l.kind === "paper") {
      const d = P.paperItem(l.id, catalog), t = d && catalog.paper.types[d.type];
      return d ? { kind: "paper", id: l.id, qty: l.qty, title: d.title, type: d.type, typeName: t.name, size: d.size || t.size, price: d.set ? d.price : t.price, art: paperArt(d.set ? d.set[0] : l.id), set: d.set ? d.set.length : 0 } : null;
    }
    const p = catalog.packages[l.id];
    return p ? { kind: "package", id: l.id, qty: l.qty, title: p.title, size: p.size, price: p.price, style: l.style || "" } : null;
  }).filter(Boolean);
  return { lines };
}

module.exports = { saveCart, loadCart, _internal: { keepable } };
