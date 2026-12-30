"use strict";
/* Adding magnets to an order that is still waiting (Nov 2026). First for a church friend (Camila) who wanted to add
   Faith magnets to her Black Friday order at Friday's prices: the owners allow it one order at a time.

   - The owners allow it on an order (adminAllowAddOn, or the maint task "addon-allow"):
       order.addOn = { allowed: true, priceAt: ISO (the moment whose prices apply, normally when the order was placed),
                       until: ISO (the offer ends), by, at }
   - Only while the order is "Order received" (paid, card only held, nothing made yet). Etsy/TikTok orders can't.
   - Ready-made designs and photo packs are priced as the shop priced them at priceAt (same sale, same % off).
     Shipping is not charged again (the order already has its shipping).
   - Paying: one new Stripe Checkout for the WHOLE new total (the order as it was, as one line, plus the new magnets).
     When it's authorized, the old card hold is released and the order points at the new payment, so the card is held
     for one amount and shipping still charges it once (payments.js captureOrder is unchanged). If the customer leaves
     the Checkout, nothing changes.

   addOnMine() -> {order: {id, number, until, sale} | null}   the signed-in customer's open order (the cart offers it)
   addOnStatus({number, email} | {id}) -> {allowed, reason, number, until, sale}
   addOnQuote({...order, cart}) -> {pricing: {goods, sale}, lines}
   addOnCheckout({...order, cart, lang}) -> {url}
   completeAddOn(session)   from checkout.completeCheckout when session.metadata.addOn = "1"
   adminAllowAddOn({id | number, allowed, priceAt?, days?}) */

const { fail, nowIso, mailAdmin, siteUrl, need } = require("./config");
const { cents, dollars, priceCart, loadCatalog } = require("./pricing");
const deps = require("./deps");
const stripe = require("./stripe");
const mail = require("./mail");
const O = require("./orders");
const U = require("./util");

const NOT_FOUND = "We couldn't find an order with that number and email. Please check both and try again.";
const DAY = 86400000;

async function findOrder(data, auth) {
  const db = deps.db();
  if (data && data.id) {
    U.requireAccount(auth);
    const id = U.text(data.id, 64);
    if (!/^[A-Za-z0-9_-]+$/.test(id)) fail("not-found", NOT_FOUND);
    const snap = await db.collection("orders").doc(id).get();
    const o = snap.exists ? snap.data() : null;
    if (!o || !require("./customer").ownsOrder(o, auth)) fail("not-found", NOT_FOUND);
    return { ref: db.collection("orders").doc(id), id, order: o };
  }
  const number = O.normalizeOrderNumber(data && data.number);
  const email = U.cleanEmail(data && data.email);
  if (!number) fail("invalid-argument", "Order numbers look like LHH-1001.");
  const q = await db.collection("orders").where("number", "==", number).limit(1).get();
  const doc = q.empty ? null : q.docs[0];
  if (!doc || String(doc.data().email || "").toLowerCase() !== email) fail("not-found", NOT_FOUND);
  return { ref: doc.ref, id: doc.id, order: doc.data() };
}

/** null when the customer may add to this order now, otherwise why not (shown to them). */
function blockReason(o, now = Date.now()) {
  const a = o && o.addOn;
  if (!a || !a.allowed) return "Adding to an order isn't open for this order. Please contact us and we'll help.";
  if (a.until && Date.parse(a.until) < now) return "The time to add to this order has ended. Please contact us and we'll help.";
  if (o.pricing && o.pricing.letter) return "This order goes by letter mail, so nothing can be added to it. Please place a new order.";
  if (o.status !== "paid") return "We've already started making this order, so nothing can be added anymore. Please contact us and we'll help.";
  // card held (pays the whole new total, the hold moves) or already charged ("Charge now" before a hold ends: pays
  // only the added magnets, charged right away) (3 Dec 2026)
  if (!o.payment || !["authorized", "captured"].includes(o.payment.state) || !(o.stripe && o.stripe.paymentIntent)) {
    return "This order's payment can't be changed online. Please contact us and we'll help.";
  }
  return null;
}

function priceAtOf(o) {
  const t = Date.parse((o.addOn && o.addOn.priceAt) || o.paidAt || o.createdAt || "");
  return Number.isFinite(t) ? t : Date.now();
}

/** The new magnets, priced as of the order's price moment, without shipping. */
function quote(o, cart) {
  if (!Array.isArray(cart) || !cart.length) fail("invalid-argument", "Add at least one magnet first.");
  if (cart.some((l) => l && l.kind === "package")) fail("invalid-argument", "Business and party packs can't be added to an order. Please order them on their own.");
  const priced = priceCart(cart, loadCatalog(), priceAtOf(o));
  const goods = priced.totals.goods;   // after bundle, volume and sale; shipping left out
  return { priced, goods };
}

async function addOnStatus(data, auth) {
  const { order } = await findOrder(data, auth);
  const reason = blockReason(order);
  const priced = reason ? null : priceCart([{ kind: "design", id: "places/new-york", qty: 1 }], loadCatalog(), priceAtOf(order));
  const sale = priced && priced.totals.sale ? { name: priced.totals.sale.name, pct: priced.totals.sale.pct || 0 } : null;
  return { allowed: !reason, reason, number: order.number, until: (order.addOn && order.addOn.until) || null, sale };
}

/** Signed-in customer: their order that is open for adding right now, if any (the cart offers it by itself). */
async function addOnMine(data, auth) {
  U.requireAccount(auth);
  const mine = await require("./customer").findMine(auth);
  for (const { id, data: o } of mine) {
    if (blockReason(o)) continue;
    const priced = priceCart([{ kind: "design", id: "places/new-york", qty: 1 }], loadCatalog(), priceAtOf(o));
    const sale = priced.totals.sale ? { name: priced.totals.sale.name, pct: priced.totals.sale.pct || 0 } : null;
    return { order: { id, number: o.number, until: (o.addOn && o.addOn.until) || null, sale } };
  }
  return { order: null };
}

async function addOnQuote(data, auth) {
  const { order } = await findOrder(data, auth);
  const reason = blockReason(order);
  if (reason) fail("failed-precondition", reason);
  const { priced, goods } = quote(order, data && data.cart);
  const t = priced.totals;
  return { goods: dollars(goods), before: dollars(t.sub), saved: dollars(t.sub - goods), sale: t.sale ? { name: t.sale.name, pct: t.sale.pct || 0, kind: t.sale.kind } : null,
    magnets: t.magnets, paid: order.payment.state === "captured" };   // paid: the order is already charged, only these now
}

async function addOnCheckout(data, auth, rawRequest) {
  need("STRIPE_SECRET_KEY");
  await U.rateLimit("addon", U.clientIp(rawRequest) || (auth && auth.uid) || "", 20, 3600);
  const { ref, id, order } = await findOrder(data, auth);
  const reason = blockReason(order);
  if (reason) fail("failed-precondition", reason);
  const { priced, goods } = quote(order, data && data.cart);
  if (priced.items.some((it) => it.kind === "photos")) await require("./checkout")._checkPhotos(priced.items, auth);
  const C = require("./checkout");
  const lang = require("./emails/i18n").norm(data && data.lang) || order.lang || "en";
  const pt = lang === "pt";
  const taxOn = C.taxWanted();
  const p = order.pricing || {};
  const before = cents(Number(p.total || 0) - Number(p.tax || 0));   // the order as it was, before tax (goods + shipping)
  const addPriced = { ...priced, totals: { ...priced.totals, ship: 0, total: goods } };
  const difference = order.payment.state === "captured";   // the order is already paid: only the new magnets now
  const lines = (difference ? [] : [{
    price_data: { currency: "usd", unit_amount: before,
      product_data: { name: (pt ? `Seu pedido ${order.number} (já feito)` : `Your order ${order.number} (already placed)`).slice(0, 240),
        description: pt ? "Os ímãs que você já pediu, pelo mesmo preço" : "The magnets you already ordered, at the same price",
        ...(taxOn ? { tax_code: C.TAX_GOODS } : {}) },
      ...(taxOn ? { tax_behavior: "exclusive" } : {}) },
    quantity: 1,
  }]).concat(C.stripeLineItems(addPriced, siteUrl(), taxOn, lang));
  const sessionId = `${id}-${Date.now().toString(36)}`;
  const params = {
    mode: "payment", line_items: lines, client_reference_id: id,
    metadata: { orderId: id, addOn: "1" },
    payment_intent_data: difference
      ? { metadata: { orderId: id, addOn: "1", difference: "1" }, description: `Little Hive House order ${order.number} (added magnets)` }
      : { metadata: { orderId: id, addOn: "1" }, description: `Little Hive House order ${order.number} (with added magnets)`, capture_method: "manual" },
    shipping_address_collection: { allowed_countries: ["US", "CA"] },
    shipping_options: [{ shipping_rate_data: { type: "fixed_amount", fixed_amount: { amount: 0, currency: "usd" },
      display_name: pt ? "Frete já incluído no seu pedido" : "Shipping already in your order", ...(taxOn ? { tax_behavior: "exclusive", tax_code: C.TAX_SHIPPING } : {}) } }],
    custom_text: { submit: { message: difference
      ? (pt ? "Você paga agora só os ímãs que adicionou. O resto do seu pedido já está pago." : "You only pay for the magnets you added now. The rest of your order is already paid.")
      : (pt ? "Seu cartão só é cobrado quando o pedido for enviado. A reserva anterior do seu pedido é cancelada." :
        "Your card is only charged when your order ships. The earlier hold for your order is released.") } },
    customer_email: order.email || undefined,
    success_url: `${siteUrl()}/thank-you.html?order=${id}&session={CHECKOUT_SESSION_ID}&added=1`,
    cancel_url: `${siteUrl()}/shop.html?checkout=canceled`,
    ...(taxOn ? { automatic_tax: { enabled: true } } : {}),
  };
  let session;
  try {
    session = await stripe.request("POST", "/checkout/sessions", params, { idempotencyKey: `addon-${sessionId}` });
  } catch (err) {
    if (taxOn && C.isTaxSetupError(err)) {
      delete params.automatic_tax;
      for (const l of params.line_items) { delete l.price_data.tax_behavior; delete l.price_data.product_data.tax_code; }
      delete params.shipping_options[0].shipping_rate_data.tax_behavior; delete params.shipping_options[0].shipping_rate_data.tax_code;
      session = await stripe.request("POST", "/checkout/sessions", params, { idempotencyKey: `addon-${sessionId}-notax` });
    } else {
      throw stripe.friendly(err, "opening checkout");
    }
  }
  await ref.update({
    "addOn.pending": { sessionId: session.id, items: priced.items, goods: dollars(goods), at: nowIso(), mode: difference ? "difference" : "replace",
      sale: priced.totals.sale ? { name: priced.totals.sale.name, pct: priced.totals.sale.pct || 0 } : null },
    updatedAt: nowIso(),
  });
  return { url: session.url, orderId: id };
}

/** checkout.session.completed for an add-on: merge the new magnets in, move the order to the new card hold. */
async function completeAddOn(session) {
  const id = session.client_reference_id || (session.metadata && session.metadata.orderId);
  if (!id) return { orderId: null, newlyPaid: false };
  const piObj = session.payment_intent && typeof session.payment_intent === "object" ? session.payment_intent : null;
  const authorized = !!piObj && piObj.status === "requires_capture";
  const paid = authorized || session.payment_status === "paid";
  if (!paid) return { orderId: id, status: "pending", newlyPaid: false };
  const db = deps.db();
  const ref = db.collection("orders").doc(id);
  const C = require("./checkout");
  const newPi = piObj ? piObj.id : session.payment_intent;
  let oldPi = null, after = null, added = null;
  await db.runTransaction(async (tx) => {
    const snap = await tx.get(ref);
    if (!snap.exists) return;
    const o = snap.data();
    const pend = o.addOn && o.addOn.pending;
    const done = (o.addOn && o.addOn.done) || [];
    if (done.some((d) => d.sessionId === session.id)) return;   // already merged (webhook and thank-you page both call this)
    if (!pend || pend.sessionId !== session.id) return;
    const at = nowIso();
    const diff = pend.mode === "difference";   // the order was already charged: this payment is only the added magnets
    oldPi = diff ? null : o.stripe && o.stripe.paymentIntent;
    const taxCents = Number.isFinite(session.total_details && session.total_details.amount_tax) ? session.total_details.amount_tax : 0;
    const paidNow = Number.isFinite(session.amount_total) ? dollars(session.amount_total) : pend.goods;
    const total = diff ? dollars(cents((o.pricing && o.pricing.total) || 0) + cents(paidNow))
      : Number.isFinite(session.amount_total) ? dollars(session.amount_total) : Number(o.pricing.total || 0) + pend.goods;
    const ship = C.addressFromSession(session);
    const tax = diff ? dollars(cents((o.pricing && o.pricing.tax) || 0) + taxCents) : dollars(taxCents);
    const pricing = { ...(o.pricing || {}), total, tax, added: dollars(cents((o.pricing && o.pricing.added) || 0) + cents(pend.goods)) };
    added = { sessionId: session.id, at, items: pend.items, goods: pend.goods, sale: pend.sale || null, paymentIntent: newPi, replaced: oldPi,
      ...(diff ? { mode: "difference", paid: paidNow } : {}) };
    const upd = {
      items: (o.items || []).concat(pend.items), pricing,
      payment: diff ? o.payment
        : authorized ? { state: "authorized", authorizedAt: at, captureBefore: C.captureBefore(piObj) || new Date(Date.parse(at) + 7 * DAY).toISOString() }
        : { state: "captured", capturedAt: at },
      // the difference is a payment of its own; the order's main payment stays the first one
      stripe: diff ? { ...(o.stripe || {}), extraPayments: ((o.stripe && o.stripe.extraPayments) || []).concat([{ paymentIntent: newPi, sessionId: session.id, amount: paidNow, at }]) }
        : { ...(o.stripe || {}), paymentIntent: newPi, sessionId: session.id },
      shipping: ship && ship.address && ship.address.line1 ? ship : o.shipping,
      "addOn": { ...o.addOn, pending: null, done: done.concat([added]) },
      timeline: (o.timeline || []).concat([{ at, status: "paid", text: `Magnets added to your order: ${pend.items.reduce((n, it) => n + (Number(it.qty) || 1) * (Number(it.count) || 1), 0)} more.` }]),
      adminNotes: (o.adminNotes || []).concat([{ at, by: "system", text: `The customer added magnets for $${Number(pend.goods).toFixed(2)}${pend.sale ? ` (${pend.sale.name} prices kept)` : ""}. New total $${total.toFixed(2)}; ${diff ? `$${paidNow.toFixed(2)} charged now as a separate payment (${newPi}); a refund of the added magnets is made in Stripe on that payment.` : "the card hold moved to the new payment."}` }]),
      updatedAt: at,
    };
    tx.update(ref, upd);
    after = { ...o, ...upd };
  });
  if (!after) return { orderId: id, status: "paid", newlyPaid: false };
  // the earlier hold isn't needed anymore: release it so the customer only sees one pending amount
  if (oldPi && oldPi !== newPi) {
    try {
      await stripe.request("POST", `/payment_intents/${encodeURIComponent(oldPi)}/cancel`, { cancellation_reason: "requested_by_customer" }, { idempotencyKey: `addon-release-${oldPi}` });
    } catch (err) {
      console.warn("[addon] releasing the old hold", id, err && err.message);
      await ref.update({ adminNotes: (after.adminNotes || []).concat([{ at: nowIso(), by: "system", text: `Couldn't release the earlier card hold (${oldPi}) automatically. Cancel it in Stripe so the customer isn't held twice.` }]) }).catch(() => {});
    }
  }
  const data = { order: O.emailOrder(id, after) };
  await mail.send({ to: after.email, kind: "order_confirmation", data });
  try {
    const ps = await require("./printsheet").tryGenerate(ref, id, after);
    void ps;
  } catch (err) { console.warn("[addon] print sheet", id, err && err.message); }
  await mail.send({ to: mailAdmin(), kind: "admin_new_order", data: { ...data, printSheet: null }, replyTo: after.email || undefined });
  return { orderId: id, status: "paid", newlyPaid: false, added: true };
}

/** Owners: open (or close) adding to one order. priceAt defaults to when the order was paid; the offer lasts `days`. */
async function adminAllowAddOn(data, auth) {
  U.requireAdmin(auth);
  const db = deps.db();
  let ref, o;
  if (data && data.id) {
    ref = db.collection("orders").doc(U.text(data.id, 64));
    const s = await ref.get();
    o = s.exists ? s.data() : null;
  } else {
    const number = O.normalizeOrderNumber(data && data.number);
    const q = number ? await db.collection("orders").where("number", "==", number).limit(1).get() : { empty: true };
    if (!q.empty) { ref = q.docs[0].ref; o = q.docs[0].data(); }
  }
  if (!o) fail("not-found", "Order not found.");
  const at = nowIso();
  const allowed = data.allowed !== false;
  const days = Math.min(30, Math.max(1, Number(data.days) || 7));
  const priceAt = data.priceAt && Number.isFinite(Date.parse(data.priceAt)) ? new Date(Date.parse(data.priceAt)).toISOString() : (o.paidAt || o.createdAt);
  const addOn = { ...(o.addOn || {}), allowed, priceAt, until: new Date(Date.now() + days * DAY).toISOString(), by: U.who(auth), at };
  await ref.update({ addOn, updatedAt: at,
    adminNotes: (o.adminNotes || []).concat([{ at, by: U.who(auth), text: allowed ? `The customer can add magnets to this order until ${addOn.until.slice(0, 10)}, at the prices of ${priceAt.slice(0, 10)}.` : "Adding magnets to this order is closed." }]) });
  return { ok: true, number: o.number, addOn };
}

module.exports = { addOnMine, addOnStatus, addOnQuote, addOnCheckout, completeAddOn, adminAllowAddOn, _internal: { blockReason, quote, priceAtOf } };
