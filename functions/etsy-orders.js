"use strict";
/* Etsy orders in Hive Admin (etsyOrders, every 15 minutes): each paid Etsy receipt becomes an order here, with its own
   LHH number, the buyer's address, and items the Hive Admin knows how to make:
   - a design from a collection listing ("07 Ho Ho Ho!" in the Design menu) -> the same design item as a site order;
   - a business or Personalize listing (tools/etsy_custom.py): the pack and the design number the buyer wrote in the
     personalization box -> a package with the design already filled in (name, phone, website), so the print file is
     made like for a site order; the owners fix the words in the design editor if the buyer wrote something else;
   - a photo-magnet listing -> a custom item (the photos come in Etsy; the owners download them there).
   The buyer is Etsy's customer: no email from us (Etsy talks to them). When the owners ship, the tracking number goes to
   Etsy (functions/admin.js adminShip -> shipToEtsy), which tells the buyer. Order docs: orders/etsy-<receipt id>. */

const { nowIso } = require("./config");
const deps = require("./deps");
const O = require("./orders");
const { cancelHere } = require("./market-cancel");
const E = () => require("./etsy")._internal;

const DAY = 86400000;
const money = (m) => (m && m.divisor ? Math.round((Number(m.amount) / Number(m.divisor)) * 100) / 100 : 0);

/** The listing in functions/etsy-listings.json for an Etsy listing id (etsy/listings remembers which is which). */
async function listingMap() {
  const done = ((await deps.db().collection("etsy").doc("listings").get()).data()) || {};
  const byEtsy = {};
  for (const [id, row] of Object.entries(done)) if (row && row.listingId) byEtsy[String(row.listingId)] = id;
  const L = E().LISTINGS.listings.concat(E().SOLO, E().PAPER);
  return (etsyId) => L.find((l) => l.id === byEtsy[String(etsyId)]) || null;
}

const vari = (t, re) => ((t.variations || []).find((v) => re.test(String(v.formatted_name || ""))) || {}).formatted_value || "";

/** What the buyer wrote: "Design 12, Tony's Pizza, (555) 123-4567, tonyspizza.com" -> {n, words, rest}. */
function readPersonalization(text) {
  const raw = String(text || "").replace(/&quot;/g, "\"").replace(/&#39;/g, "'").replace(/&amp;/g, "&").trim();
  let n = null, s = raw;
  const m = /(?:design|#|n[ºo°]\.?|number)\s*#?\s*(\d{1,3})\b/i.exec(s) || /^\s*(\d{1,3})\b[\s.,:)\-–]*/.exec(s);
  if (m) { n = Number(m[1]); s = (s.slice(0, m.index) + " " + s.slice(m.index + m[0].length)).trim(); }
  const parts = s.split(/\s*(?:\n|;|,(?!\d{3})|\s[-–|]\s)\s*/).map((x) => x.trim()).filter(Boolean);
  const words = {}, rest = [];
  for (const p of parts) {
    const ph = /(\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}/.exec(p);
    if (ph && !words.phone) { words.phone = ph[0].trim(); const left = p.replace(ph[0], "").replace(/^(phone|tel|cell)\s*:?\s*/i, "").trim(); if (left) rest.push(left); continue; }
    if (!words.web && /(https?:\/\/|www\.|\.[a-z]{2,}(\/|$)|^@\w)/i.test(p)) { words.web = p.replace(/^https?:\/\//i, "").replace(/^(website|site|web)\s*:?\s*/i, ""); continue; }
    rest.push(p.replace(/^(name|business|business name)\s*:?\s*/i, ""));
  }
  if (rest.length) words.name = rest.shift();
  return { n, words, rest, raw };
}

/* ---------- the paper line (etsy-paper.json, 31 Dec 2026) ---------- */
const LANG_OF = { portuguese: "pt", spanish: "es", french: "fr", tagalog: "fil", vietnamese: "vi", chinese: "zh", korean: "ko", russian: "ru", arabic: "ar" };
const plainText = (t) => String(t || "").replace(/&quot;/g, "\"").replace(/&#39;/g, "'").replace(/&amp;/g, "&").trim();
/** What the buyer wrote in each question; Etsy gives each one as a variation named after the question. */
function answers(t) {
  const out = { numbers: "", words: "", inside: "", all: [] };
  for (const v of t.variations || []) {
    const name = String(v.formatted_name || ""), text = plainText(v.formatted_value);
    if (!text || /^(design|language|pack|size|how many)$/i.test(name.trim())) continue;
    out.all.push(`${name}: ${text}`);
    if (/number|personali/i.test(name)) out.numbers = out.numbers || text;
    else if (/inside/i.test(name)) out.inside = text;
    else if (/words/i.test(name)) out.words = text;
  }
  return out;
}
/** "1, 4 x2, 17 Spanish and 23" -> [{n: 1}, {n: 4}, {n: 4}, {n: 17, lang: "es"}, {n: 23}] */
function readNumbers(text) {
  const out = [];
  const re = /(\d{1,3})(?:\s*(?:x|×|\*)\s*(\d{1,2})\b)?(?:\s*(?:in\s+)?\(?\s*(portuguese|spanish|french|tagalog|vietnamese|chinese|korean|russian|arabic)\b)?/gi;
  for (const m of String(text || "").matchAll(re)) for (let i = 0; i < Math.min(24, Number(m[2]) || 1); i++) out.push({ n: Number(m[1]), ...(m[3] ? { lang: LANG_OF[m[3].toLowerCase()] } : {}) });
  return out;
}
function paperFor(t, l, qty, unit) {
  const P = require("./pricing"), types = P.loadCatalog().paper.types, a = answers(t), etsy = { listingId: t.listing_id };
  const inLang = (id, lang) => (lang && lang !== "en" && P.paperItem(`${id}-${lang}`) ? `${id}-${lang}` : id);
  const said = a.all.join(" · "), menu = l.variations.map((v) => vari(t, new RegExp(`^\\s*${v.name}\\s*$`, "i")));
  const lost = (why) => ({ kind: "custom", title: `${l.name}: ${menu.filter(Boolean).join(" · ") || t.title}`.slice(0, 120), magnets: 0, price: unit, qty, notes: `${why} ${said}`.trim(), etsy });
  if (l.kind === "paper") {
    const n = Number((/^(\d{1,3})/.exec(menu[0]) || [])[1]), lang = LANG_OF[String(menu[1] || "").toLowerCase()] || "", base = l.designs[n - 1], id = base && inLang(base, lang), it = id && P.paperItem(id);
    if (!it) return lost("Couldn't tell which design from the Etsy menu.");
    return { kind: "paper", id, type: it.type, typeName: types[it.type].name, size: types[it.type].size, title: it.title, ...(lang ? { lang } : {}), qty, unit, etsy: { ...etsy, option: menu.filter(Boolean).join(" · ") } };
  }
  const count = l.counts[l.variations[0].options.indexOf(menu[0])], size = l.sizes ? l.sizes[l.variations[1].options.indexOf(menu[1])] : 0;
  const type = l.type === "sticker" ? P.STICKER_SIZE[size] : l.type;
  if (!count || !type) return lost("Couldn't read the pack from the Etsy menu.");
  const one = types[type], base = { kind: "paper", type, typeName: one.name, size: one.size, qty, unit };
  if (l.kind === "paper-pack") {
    const wrote = readNumbers(a.numbers), good = wrote.filter((x) => l.designs[x.n - 1]), set = good.map((x) => inLang(l.designs[x.n - 1], x.lang)).slice(0, count);
    const off = set.length !== count || good.length !== wrote.length || wrote.length !== count;
    if (!set.length) return lost("No design numbers I could read. Ask the buyer.");
    return { ...base, id: `${l.type}-pack/${count}`, set, title: `Pick your own, ${count} ${l.type}s`, etsy: { ...etsy, option: menu.filter(Boolean).join(" · ") },
      notes: off ? `CHECK THE NUMBERS: the pack has ${count}, and I read ${set.length}${wrote.length > good.length ? ` (${wrote.length - good.length} not in the photos)` : ""}. ${said}` : said };
  }
  const p = readNumbers(a.numbers)[0], art = p && l.designs[p.n - 1];   // personalized: made by the owners on make.html (Hive Admin opens it)
  const packs = l.type === "sticker";
  return { ...base, ...(packs ? { count, qty } : { qty: count * qty, unit: Math.round((unit / count) * 100) / 100 }), id: `custom/${type}`, custom: true, title: packs ? `${count} stickers with your words` : `${one.name} with your words`,
    base: art || "", words: a.words.slice(0, 400), insideWords: a.inside.slice(0, 600), toMake: true, etsy: { ...etsy, option: menu.filter(Boolean).join(" · "), designNumber: p ? p.n : null },
    notes: `${art ? "" : "No design number I could read. "}${said}${l.photo ? " · Photo: in the Etsy order." : ""}` };
}

/** One Etsy line -> an order item. */
function itemFor(t, l) {
  const qty = Math.max(1, Number(t.quantity) || 1);
  const unit = money(t.price);
  const perso = vari(t, /personali/i);
  const note = perso ? `Etsy personalization: ${perso}` : "";
  if (!l) return { kind: "custom", title: String(t.title || "Etsy item").slice(0, 120), magnets: qty, price: unit, qty: 1, notes: note, etsy: { listingId: t.listing_id, transactionId: t.transaction_id } };
  if (/^paper/.test(l.kind)) return paperFor(t, l, qty, unit);
  if (l.kind === "solo") {   // one design per listing (etsy-solo.json)
    const c = require("./catalog.json").designs[l.design] || {};
    return { kind: "design", id: l.design, title: c.title || l.name, collection: c.collection || l.design.split("/")[0], qty, unit, etsy: { listingId: t.listing_id, option: "" } };
  }
  if (l.kind === "design") {
    const two = l.variations && l.variations[1];
    const opt = two ? `${vari(t, /phrase/i)} · ${vari(t, /language/i)}` : vari(t, /design/i);
    let n = Number((/^(\d{1,3})/.exec(opt) || [])[1]);
    if (two) {   // "03 Be still" + "Korean" -> the 3rd phrase in the 8th language
      const j = two.options.indexOf(vari(t, /language/i));
      n = n && j >= 0 ? (n - 1) * two.options.length + j + 1 : NaN;
    }
    const id = (l.designs || [])[n - 1];
    if (id) {
      const c = require("./catalog.json").designs[id] || {};
      return { kind: "design", id, title: c.title || opt.replace(/^\d+\s*/, ""), collection: c.collection || l.id, qty, unit, etsy: { listingId: t.listing_id, option: opt } };
    }
    return { kind: "custom", title: `${l.name}: ${opt || t.title}`.slice(0, 120), magnets: qty, price: unit, qty: 1, notes: "Couldn't tell which design from the Etsy menu. " + note };
  }
  if (l.kind === "custom") {
    const pack = vari(t, /pack|size|quantity/i);
    const size = Number((/(\d+)/.exec(pack) || [])[1]) || 1;
    const biz = l.id.startsWith("biz-");
    const p = readPersonalization(perso);
    const slug = p.n && (l.designs || [])[p.n - 1];
    const item = { kind: "package", id: `${biz ? "business" : "personal"}-${size}`, title: `${biz ? "Business" : "Personalized"} magnets, ${l.name}`, size, price: unit, qty,
      notes: note, etsy: { listingId: t.listing_id, designNumber: p.n || null } };
    if (slug) { item.style = slug; item.design = { slug, text: {}, fromEtsy: p.words }; }
    return item;
  }
  // photo magnets: the photos are in Etsy's personalization (download them there)
  const pack = vari(t, /pack|size/i);
  const size = Number((/(\d+)/.exec(pack) || [])[1]) || 1;
  return { kind: "custom", title: `Photo magnets from Etsy (${pack || size})`, magnets: size * qty, price: unit * qty, qty: 1, notes: (note || "") + " Photos: in the Etsy order." };
}

/** The design's own words with what the buyer wrote put in (only the fields the design has). */
function fillWords(design, words) {
  const k = (require("./design-keys.json")[design.slug] || "").split(",");
  if (!k[0]) return {};
  const out = {};
  if (words.name) { const f = ["name", "head", "a", "line"].find((x) => k.includes(x)); if (f) out[f] = words.name; }
  if (words.phone && k.includes("phone")) out.phone = words.phone;
  if (words.web && k.includes("web")) out.web = words.web;
  return out;
}

async function importOrders({ days = 30 } = {}) {
  const a = await E().readAuth();
  if (!a || !a.shopId) return { connected: false };
  const find = await listingMap();
  const db = deps.db();
  const since = Math.floor((Date.now() - days * DAY) / 1000);
  const sum = { checked: 0, added: 0, canceled: 0 };
  let offset = 0;
  for (let page = 0; page < 5; page++) {
    const j = await E().call("GET", `/shops/${a.shopId}/receipts?was_paid=true&min_created=${since}&limit=50&offset=${offset}`);
    const list = j.results || [];
    for (const r of list) {
      sum.checked++;
      const ref = db.collection("orders").doc(`etsy-${r.receipt_id}`);
      if ((await ref.get()).exists) continue;
      const items = (r.transactions || []).map((t) => itemFor(t, find(t.listing_id)));
      for (const it of items) if (it.design) {
        try { it.design.text = fillWords(it.design, it.design.fromEtsy || {}); } catch (e) { it.design.text = {}; }
      }
      const at = nowIso();
      const created = r.create_timestamp ? new Date(Number(r.create_timestamp) * 1000).toISOString() : at;
      const magnets = items.reduce((n, it) => n + (it.kind === "design" ? it.qty : it.kind === "package" ? it.size * it.qty : Number(it.magnets) || 0), 0);
      // a small paper order goes as a letter (pricing.js), but Etsy wants tracking from $10 on
      const P = require("./pricing");
      const letter = money(r.grandtotal) < 10 && P.letterFits(items.map((it) => ({ ...it, pieces: Array.isArray(it.set) ? it.set.length : it.count || 1 })), P.rulesOf(P.loadCatalog()).letter);
      const pricing = { ...(letter ? { letter: true } : {}), subtotal: money(r.subtotal), shipping: money(r.total_shipping_cost), tax: money(r.total_tax_cost), discount: money(r.discount_amt),
        total: money(r.grandtotal), currency: "usd", magnets, bundleDiscount: 0, volumeDiscount: 0, volumePct: 0, promo: null };
      const shipping = { name: r.name || "", address: { line1: r.first_line || "", line2: r.second_line || "", city: r.city || "", state: r.state || "",
        postal_code: r.zip || "", country: r.country_iso || "US" } };
      const notes = [];
      items.forEach((it) => { if (it.notes) notes.push({ at, by: "etsy", text: it.notes.trim() }); });
      if (r.message_from_buyer) notes.push({ at, by: "etsy", text: `Message from the buyer: ${r.message_from_buyer}` });
      const order = await db.runTransaction(async (tx) => {
        const cRef = db.collection("meta").doc("counters");
        const c = await tx.get(cRef);
        const again = await tx.get(ref);
        if (again.exists) return null;
        const n = O.nextOrderNumber(c.exists ? c.data().orderNumber : undefined);
        const o = {
          number: O.formatOrderNumber(n), source: "etsy", email: "", name: r.name || "", status: r.is_shipped ? "shipped" : "paid",
          items, pricing, shipping, giftMessage: r.gift_message || "", notes: r.message_from_buyer || "", lang: "en",
          payment: { state: "captured", capturedAt: created, by: "etsy" }, stripe: null,
          etsy: { receiptId: String(r.receipt_id), shopId: String(a.shopId), url: `https://www.etsy.com/your/orders/sold?order_id=${r.receipt_id}`, isGift: !!r.is_gift },
          fulfillment: null, refunds: [], refundedTotal: 0, adminNotes: notes,
          timeline: [{ at: created, status: "paid", text: "Paid on Etsy." }],
          emails: { confirmation: null, shipped: null, delivered: null, refund: [] },
          createdAt: created, paidAt: created, updatedAt: at,
        };
        tx.set(cRef, { orderNumber: n }, { merge: true });
        tx.set(ref, o);
        return o;
      });
      if (!order) continue;
      sum.added++;
      // the owners hear about it like a site order (email + phone); the buyer gets nothing from us
      await require("./order-alert").newOrderAlert(ref.id, order, "etsy");
    }
    if (list.length < 50) break;
    offset += 50;
  }
  // Etsy leaves the canceled ones out of the list above unless they are asked for. A failure here never stops the import.
  try {
    for (let page = 0; page < 5; page++) {
      const j = await E().call("GET", `/shops/${a.shopId}/receipts?was_canceled=true&min_created=${since}&limit=50&offset=${page * 50}`);
      const list = (j.results || []).filter((r) => /^cancell?ed$/i.test(String(r.status || "")));
      for (const r of list) if (await cancelHere(db.collection("orders").doc(`etsy-${r.receipt_id}`), "etsy", "canceled")) sum.canceled++;
      if ((j.results || []).length < 50) break;
    }
  } catch (e) { console.warn("[etsyOrders] canceled", e.message); }
  console.log("[etsyOrders]", JSON.stringify(sum));
  return sum;
}

/** The tracking number to Etsy, which marks the order shipped and emails the buyer. */
async function shipToEtsy(order, carrier, tracking) {
  const e = order.etsy || {};
  if (!e.receiptId) return { sent: false };
  const names = { usps: "usps", ups: "ups", fedex: "fedex", dhl: "dhl" };
  await E().call("POST", `/shops/${e.shopId}/receipts/${e.receiptId}/tracking`, { form: tracking ? { tracking_code: tracking, carrier_name: names[carrier] || "other", send_bcc: "false" } : { send_bcc: "false" } });
  return { sent: true };
}

module.exports = { importOrders, shipToEtsy, readPersonalization, readNumbers, itemFor };
