"use strict";
/* Amazon orders in Hive Admin (every 15 minutes, with the Etsy and TikTok ones): each Amazon order that is paid
   (Unshipped, PartiallyShipped or Shipped; never Pending, when Amazon hasn't charged yet, nor Canceled) becomes an
   order here, with its own LHH number and the designs it asks for: SellerSKU "<collection>-<n>" is design n of that
   collection (amazon-listings.js, the same SKUs as Etsy and TikTok).
   The buyer is Amazon's customer: no email from us, and no name or address here (the app reads no buyer data; Amazon
   talks to the buyer). The label is bought in Seller Central (Buy Shipping), so Amazon gets the tracking by itself;
   when Amazon says the order shipped, it is marked shipped here, and when it was canceled there before shipping, it is
   canceled here too (28 Dec 2026): out of the work list, the sales and the materials.
   Order docs: orders/amazon-<Amazon order id>. */

const { nowIso } = require("./config");
const deps = require("./deps");
const O = require("./orders");
const A = () => require("./amazon")._internal;

const READY = new Set(["Unshipped", "PartiallyShipped", "Shipped"]);
const r2 = (n) => Math.round(Number(n || 0) * 100) / 100;
const amt = (m) => r2(m && m.Amount);
const LISTINGS = () => require("./etsy-listings.json").listings;
const sellerCentral = (id) => `https://sellercentral.amazon.com/orders-v3/order/${encodeURIComponent(id)}`;

/** SellerSKU "brasil-12" (or "fall-1-es") -> the design item (or a custom item when it can't tell). */
function itemFor(li) {
  const sku = String(li.SellerSKU || "");
  const qty = Math.max(1, Number(li.QuantityOrdered) || 1);
  const line = amt(li.ItemPrice);                 // Amazon's ItemPrice is for the whole line (price x quantity)
  const unit = r2(line / qty);
  // "fall-1-es": the Spanish version of fall's first design (6 Dec 2026)
  const m = /^(.+)-(\d{1,3})(?:-(es|pt))?$/.exec(sku);
  const l = m && LISTINGS().find((x) => x.id === m[1]);
  const base = l && (l.designs || [])[Number(m[2]) - 1];
  const id = base && (m[3] ? `${base}-${m[3]}` : base);
  const amazon = { asin: String(li.ASIN || ""), sku, itemId: String(li.OrderItemId || "") };
  if (id) {
    const c = require("./catalog.json").designs[id] || {};
    return { kind: "design", id, title: c.title || String(li.Title || "").slice(0, 120), collection: c.collection || l.id, qty, unit, amazon };
  }
  return { kind: "custom", title: String(li.Title || "Amazon item").slice(0, 120), magnets: qty, price: line, qty: 1,
    notes: `Couldn't tell which design from Amazon (${sku || "no SKU"}).`, amazon };
}

/** The tracking of a shipped Amazon order (6 Dec 2026), from the new Orders API's packages (no buyer data asked):
    {carrier, tracking} or null when Amazon has none yet. The labels bought in Seller Central or the Amazon app show
    up here too, so "Track" opens USPS instead of Seller Central. */
const CARRIER = { usps: "usps", ups: "ups", fedex: "fedex", dhl: "dhl" };
async function trackingOf(orderId) {
  try {
    const r = await A().call("GET", `/orders/2026-01-01/orders/${encodeURIComponent(orderId)}`, { query: { includedData: "PACKAGES" } });
    const p = (((r && r.order) || {}).packages || []).find((x) => x && x.trackingNumber);
    if (!p) return null;
    const c = String(p.carrier || "").toLowerCase().replace(/[^a-z]/g, "");
    return { carrier: CARRIER[c] || "other", tracking: String(p.trackingNumber).slice(0, 60), service: String(p.shippingService || "").slice(0, 80) };
  } catch (e) {
    console.warn("[amazonOrders] tracking", orderId, e.message);
    return null;
  }
}
/** The buyer's name (6 Dec 2026, Thiago: the orders say "Amazon customer"). Amazon gives it only to apps with the
    Direct-to-Consumer Shipping role (asked for, under review): until then the call is refused and the order keeps
    "Amazon customer". Only the name is kept, nothing else about the buyer. */
async function buyerNameOf(orderId) {
  try {
    const r = await A().call("GET", `/orders/2026-01-01/orders/${encodeURIComponent(orderId)}`, { query: { includedData: "BUYER" } });
    const n = String((((r && r.order) || {}).buyer || {}).buyerName || "").replace(/\s+/g, " ").trim();
    return n ? n.slice(0, 80) : null;
  } catch (e) {
    return null;
  }
}
const shippedBy = (o, t, orderId, at) => ({ ...(o.fulfillment || {}), carrier: t ? t.carrier : "other", tracking: t ? t.tracking : "",
  url: t ? "" : sellerCentral(orderId), shippedAt: (o.fulfillment && o.fulfillment.shippedAt) || at, label: (o.fulfillment && o.fulfillment.label) || { by: "amazon", at } });

/** Builds the Hive Admin order from an Amazon order and its items (pure; the number is given). */
function toOrder(a, lines, number, at = nowIso()) {
  const items = lines.map(itemFor);
  const subtotal = r2(lines.reduce((s, li) => s + amt(li.ItemPrice), 0));
  const shipFee = r2(lines.reduce((s, li) => s + amt(li.ShippingPrice), 0));
  const off = r2(lines.reduce((s, li) => s + amt(li.PromotionDiscount) + amt(li.ShippingDiscount), 0));
  const magnets = items.reduce((n, it) => n + (it.kind === "design" ? it.qty : Number(it.magnets) || 0), 0);
  const paid = a.PurchaseDate || at;
  const shipped = a.OrderStatus === "Shipped";
  const ship = a.ShippingAddress || {};
  const notes = items.filter((it) => it.notes).map((it) => ({ at, by: "amazon", text: it.notes }));
  notes.push({ at, by: "amazon", text: `Ship by ${String(a.LatestShipDate || "").slice(0, 10) || "the date in Seller Central"}. Buy the label in Seller Central (Buy Shipping): Amazon gets the tracking by itself.` });
  return {
    number: O.formatOrderNumber(number), source: "amazon", email: "", name: "Amazon customer", status: shipped ? "shipped" : "paid",
    items,
    // no name or street: the app doesn't read buyers' data. City and state, when Amazon gives them, help to plan.
    shipping: { name: "", address: { line1: "", line2: "", city: ship.City || "", state: ship.StateOrRegion || "", postal_code: ship.PostalCode || "", country: ship.CountryCode || "US" } },
    giftMessage: "", notes: "", lang: "en",
    // what Amazon credits: the items and the shipping the buyer paid, less the shop's promotions. Sales tax: Amazon
    // collects and pays it (marketplace facilitator), so it never counts as owed by the shop here.
    pricing: { subtotal, shipping: shipFee, tax: 0, discount: off, sale: off ? { name: "Amazon promotion", amount: off } : null,
      total: r2(subtotal - off + shipFee), buyerPaid: amt(a.OrderTotal), currency: "usd", magnets, bundleDiscount: 0, volumeDiscount: 0, volumePct: 0, promo: null },
    payment: { state: "captured", capturedAt: paid, by: "amazon" }, stripe: null,
    amazon: { orderId: String(a.AmazonOrderId), status: String(a.OrderStatus || ""), shipBy: a.LatestShipDate || "", deliverBy: a.LatestDeliveryDate || "",
      prime: !!a.IsPrime, url: sellerCentral(a.AmazonOrderId) },
    fulfillment: shipped ? { carrier: "other", tracking: "", url: sellerCentral(a.AmazonOrderId), shippedAt: at, label: { by: "amazon", at } } : null,
    refunds: [], refundedTotal: 0, adminNotes: notes,
    timeline: [{ at: paid, status: "paid", text: "Paid on Amazon." }].concat(shipped ? [{ at, status: "shipped", text: O.TIMELINE_TEXT.shipped }] : []),
    emails: { confirmation: null, shipped: null, delivered: null, refund: [] },
    createdAt: paid, paidAt: paid, updatedAt: at,
  };
}

/** Canceled on Amazon before it shipped: canceled here too, once. Amazon only charges the buyer when the order ships, so
    the payment is "released" (never charged): that keeps it out of the sales, the profit and the materials used.
    An order that never came in here, or already shipped, is left alone. */
async function cancelHere(ref) {
  return deps.db().runTransaction(async (tx) => {
    const snap = await tx.get(ref);
    const o = snap.exists ? snap.data() : null;
    if (!o || (o.status !== "paid" && o.status !== "in_production")) return false;
    const at = nowIso();
    tx.update(ref, { status: "canceled", "amazon.status": "Canceled", updatedAt: at,
      payment: { ...(o.payment || {}), state: "released", capturedAt: null, releasedAt: at },
      timeline: (o.timeline || []).concat([{ at, status: "canceled", text: O.TIMELINE_TEXT.canceled }]) });
    return true;
  });
}

/** The paid Amazon orders of the last `days` days into Hive Admin (each once), and the ones already here marked
    shipped when Amazon says so. Amazon allows about one order list a minute: one page per run is plenty. */
async function importOrders({ days = 30 } = {}) {
  const st = await A().status();
  if (!st.connected) return { connected: false };
  const db = deps.db();
  const sum = { checked: 0, added: 0, shipped: 0, canceled: 0 };
  const after = new Date(Date.now() - days * 864e5).toISOString();
  let next = "";
  for (let page = 0; page < 3; page++) {
    const d = await A().call("GET", "/orders/v0/orders", { query: next ? { MarketplaceIds: A().US, NextToken: next }
      : { MarketplaceIds: A().US, CreatedAfter: after, OrderStatuses: "Unshipped,PartiallyShipped,Shipped,Canceled" } });
    const p = (d && d.payload) || {};
    for (const a of p.Orders || []) {
      sum.checked++;
      const ref = db.collection("orders").doc(`amazon-${a.AmazonOrderId}`);
      if (a.OrderStatus === "Canceled") { if (await cancelHere(ref)) sum.canceled++; continue; }
      if (!READY.has(String(a.OrderStatus))) continue;
      const have = await ref.get();
      if (have.exists) {
        const o = have.data();
        if (o.name === "Amazon customer" && !(Date.parse(o.nameTriedAt || "") > Date.now() - 864e5)) {
          // once a day while it's missing: the name, when Amazon gives it (after the shipping role is approved)
          const who = await buyerNameOf(a.AmazonOrderId);
          await ref.update(who ? { name: who, "shipping.name": who, nameTriedAt: nowIso() } : { nameTriedAt: nowIso() });
          if (who) { o.name = who; sum.named = (sum.named || 0) + 1; }
        }
        if (a.OrderStatus === "Shipped" && (o.status === "paid" || o.status === "in_production")) {
          const at = nowIso();
          const t = await trackingOf(a.AmazonOrderId);
          await ref.update({ status: "shipped", "amazon.status": "Shipped", updatedAt: at,
            fulfillment: shippedBy(o, t, a.AmazonOrderId, at),
            timeline: (o.timeline || []).concat([{ at, status: "shipped", text: O.TIMELINE_TEXT.shipped }]) });
          sum.shipped++;
        } else if (a.OrderStatus === "Shipped" && o.status === "shipped" && !(o.fulfillment && o.fulfillment.tracking)) {
          // shipped before the tracking could be read (or Amazon hadn't it yet): fill it in once it's there
          const t = await trackingOf(a.AmazonOrderId);
          if (t) { await ref.update({ fulfillment: shippedBy(o, t, a.AmazonOrderId, nowIso()), updatedAt: nowIso() }); sum.tracked = (sum.tracked || 0) + 1; }
        }
        continue;
      }
      const items = await A().call("GET", `/orders/v0/orders/${encodeURIComponent(a.AmazonOrderId)}/orderItems`);
      const t0 = a.OrderStatus === "Shipped" ? await trackingOf(a.AmazonOrderId) : null;
      const who = await buyerNameOf(a.AmazonOrderId);
      const lines = ((items && items.payload) || {}).OrderItems || [];
      if (!lines.length) continue;
      const order = await db.runTransaction(async (tx) => {
        const cRef = db.collection("meta").doc("counters");
        const c = await tx.get(cRef);
        if ((await tx.get(ref)).exists) return null;
        const n = O.nextOrderNumber(c.exists ? c.data().orderNumber : undefined);
        const o = toOrder(a, lines, n);
        if (o.fulfillment && t0) o.fulfillment = shippedBy(o, t0, a.AmazonOrderId, o.fulfillment.shippedAt);
        if (who) { o.name = who; o.shipping.name = who; }
        o.nameTriedAt = nowIso();
        tx.set(cRef, { orderNumber: n }, { merge: true });
        tx.set(ref, o);
        return o;
      });
      if (!order) continue;
      sum.added++;
      await require("./order-alert").newOrderAlert(ref.id, order, "amazon");
    }
    next = p.NextToken || "";
    if (!next) break;
  }
  console.log("[amazonOrders]", JSON.stringify(sum));
  return sum;
}

module.exports = { importOrders, toOrder, itemFor, trackingOf, buyerNameOf };
