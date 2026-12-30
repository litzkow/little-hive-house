"use strict";
/* createCheckout, orderBySession, trackOrder and completeCheckout (shared with the webhook). */

const { fail, need, env, siteUrl, mailAdmin, nowIso, AppError } = require("./config");
const deps = require("./deps");
const stripe = require("./stripe");
const mail = require("./mail");
const { priceCart, allocate, dollars, cents } = require("./pricing");
const Delivery = require("./delivery");
const O = require("./orders");
const U = require("./util");
let printsheetMod = null;
const printsheet = () => (printsheetMod = printsheetMod || require("./printsheet"));   // lazy: only paid orders need it

/* Sales tax: Stripe Tax computes it from the shipping address and adds it on top of our prices.
   STRIPE_TAX=off turns it off; otherwise we ask for it and fall back to no tax if Stripe Tax isn't set up yet. */
const TAX_GOODS = "txcd_99999999";      // General - Tangible Goods
const TAX_SHIPPING = "txcd_92010001";   // Shipping
function taxWanted() { return String(env("STRIPE_TAX") || "").toLowerCase() !== "off"; }

/* Charge on ship (the owners' choice, Oct 2026): checkout only authorizes the card ("capture_method: manual"); the money
   is captured when the order is marked shipped or with "Charge now" (payments.js). CAPTURE=now switches back to
   charging at checkout. Card holds last about 7 days; payments.checkHolds() warns the owners before they end. */
function chargeOnShip() { return String(env("CAPTURE") || "").toLowerCase() !== "now"; }
const HOLD_TEXT = "Your card is authorized now and charged only when your order ships.";
const HOLD_TEXT_PT = "O seu cartão é autorizado agora e só é cobrado quando o pedido for enviado.";
function isTaxSetupError(err) {
  if (!err || !(err.status >= 400 && err.status < 500)) return false;
  return /tax/i.test(`${err.message || ""} ${err.code || ""} ${err.param || ""}`);
}

const PHOTO_PATH = /^uploads\/([^/]+)\/([A-Za-z0-9_-]{1,64})\/(\d{1,3})\.(jpe?g|png|heic|heif|webp)$/i;

/* paper pieces: "Só mais um capítulo · Marca-página"; the title is what is printed on it */
function paperName(l, lang) {
  const I = require("./emails/i18n");
  I.set(lang);
  try { return l.custom ? I.tx(l.name) : l.set ? I.tx(l.name) : `${l.name.slice(0, l.name.length - l.typeName.length).trim()} · ${I.tx(l.typeName)}`; } finally { I.set("en"); }
}
/** A cart line's name on Stripe's page in Portuguese (design names stay as printed on the magnet). */
function ptName(l) {
  const n = String(l.name || "");
  if (l.kind === "design") return `Ímã ${n.replace(/ magnet$/, "")}`;
  if (l.kind === "paper") return paperName(l, "pt");
  if (l.kind === "photos") return `Ímãs com foto (${l.count})`;
  const I = require("./emails/i18n");
  I.set("pt");
  try { return I.tx(n); } finally { I.set("en"); }
}
/* Stripe's page in the other languages (not English or Portuguese): the English text through the email dictionary
   of that language (functions/emails/lang/<code>.js), the line names too; design names stay as printed. */
const STRIPE_LOCALE = { pt: "pt-BR", es: "es-419", zh: "zh", fil: "fil", vi: "vi", fr: "fr", ko: "ko", ru: "ru" };
function inLang(lang, en) {
  if (lang === "en" || lang === "pt") return en;
  const I = require("./emails/i18n");
  I.set(lang);
  try { return I.tx(en); } finally { I.set("en"); }
}
function otherName(l, lang) {
  if (l.kind === "design") return inLang(lang, `${String(l.name || "").replace(/ magnet$/, "")} magnet`);
  if (l.kind === "paper") return paperName(l, lang);
  if (l.kind === "photos") return inLang(lang, `${l.count} photo magnets`);
  return inLang(lang, String(l.name || ""));
}
/** Stripe line items whose amounts add up to the discounted goods total. */
function stripeLineItems(priced, base = siteUrl(), tax = false, lang = "en") {
  const pt = lang === "pt", other = lang !== "en" && !pt;
  const T = (en) => inLang(lang, en);
  const shares = allocate(priced.lines, priced.totals);
  return priced.lines.map((l, i) => {
    const { net, discount } = shares[i];
    const product = { name: (pt ? ptName(l) : other ? otherName(l, lang) : l.name).slice(0, 240) };
    if (l.kind === "design") {
      const slug = String(l.id).split("/").pop();
      product.images = [`${base}/assets/email/thumbs/${l.collection}/${slug}.jpg`];
      product.description = pt ? "Ímã de 2 × 2 pol. (5 cm)" : T("2 × 2 in magnet");
    } else if (l.kind === "photos") {
      product.description = pt ? `${l.count} ímãs com foto personalizados, 2 × 2 pol. (5 cm)` : T(`${l.count} custom photo magnets, 2 × 2 in`);
    } else if (l.kind === "paper") {
      if (!l.custom && !l.set) product.images = [`${base}/${require("./orders").paperMail(l)}`];
      const what = `${l.typeName}, ${l.size}`;
      if (pt) { const I = require("./emails/i18n"); I.set("pt"); try { product.description = I.tx(what); } finally { I.set("en"); } } else product.description = T(what);
    } else if (l.kind === "package" && l.digital) {
      product.description = pt ? "Arquivo digital do seu design, em alta resolução, enviado por e-mail. Não vem ímã." : T("Your design as a high-resolution digital file, sent by email. No magnet.");
    } else if (l.kind === "package") {
      product.description = pt ? `${l.count} ímãs personalizados. Depois do pagamento, mandamos um e-mail sobre o seu modelo.` : T(`${l.count} custom magnets. We email you about your design after checkout.`);
    }
    if (tax) product.tax_code = TAX_GOODS;
    if (discount > 0) {
      const sale = priced.totals && priced.totals.sale && priced.totals.promo > 0 ? priced.totals.sale.name : "";
      const what = sale ? (pt ? `desconto de ${sale} incluído` : T(`${sale} discount included`)) : pt ? "descontos do combo e de quantidade incluídos" : T("bundle and big-order savings included");
      product.description = `${product.description ? product.description + " · " : ""}${what}`;
    }
    if (net % l.qty === 0) {
      return { price_data: { currency: "usd", unit_amount: net / l.qty, product_data: product, ...(tax ? { tax_behavior: "exclusive" } : {}) }, quantity: l.qty };
    }
    product.name = `${pt ? ptName(l) : other ? otherName(l, lang) : l.name} × ${l.qty}`.slice(0, 240);
    return { price_data: { currency: "usd", unit_amount: net, product_data: product, ...(tax ? { tax_behavior: "exclusive" } : {}) }, quantity: 1 };
  });
}

/** How long a checkout stays open before it counts as left (3 Dec 2026): an hour, so the "your cart is waiting" email
   goes out while the customer still remembers (Stripe's minimum is 30 minutes, its default 24 hours). */
const CHECKOUT_OPEN_MIN = 60;
function sessionParams({ orderId, priced, email, tax = false, lang = "en", marketing = false, now = Date.now(), recovery = true, customer = null }) {
  const pt = lang === "pt";
  const base = siteUrl();
  const ship = priced.totals.ship;
  // design files only: nothing to ship (no address, no shipping line) and nothing to wait for (charged now)
  const digital = (priced.items || []).length > 0 && priced.items.every((it) => it.digital);
  const hold = chargeOnShip() && !digital;
  let xmas = false;
  try { const c = Delivery.christmas && Delivery.christmas(); xmas = !!(c && c.inTime); } catch (e) { xmas = false; }
  const p = {
    mode: "payment",
    line_items: stripeLineItems(priced, base, tax, lang),
    shipping_address_collection: { allowed_countries: ["US", "CA"] },
    shipping_options: [{
      shipping_rate_data: {
        type: "fixed_amount", fixed_amount: { amount: ship, currency: "usd" },
        // in Christmas season, while an order still makes it by Dec 24 (assets/delivery.js), the line says so (3 Dec 2026)
        display_name: priced.totals.letter ? (pt ? "Correio comum (carta), sem rastreio" : inLang(lang, "Letter mail, no tracking")) : xmas ? (pt ? (ship ? "Frete padrão · chega antes do Natal" : "Frete grátis · chega antes do Natal") : inLang(lang, ship ? "Standard shipping · arrives before Christmas" : "Free shipping · arrives before Christmas"))
          : pt ? (ship ? "Frete padrão" : "Frete grátis") : inLang(lang, ship ? "Standard shipping" : "Free shipping"),
        delivery_estimate: { minimum: { unit: "business_day", value: Delivery.MAKE[0] + Delivery.SHIP[0] }, maximum: { unit: "business_day", value: Delivery.MAKE[1] + 1 + Delivery.SHIP[1] + (priced.totals.letter ? 2 : 0) } },
        ...(tax ? { tax_behavior: "exclusive", tax_code: TAX_SHIPPING } : {}),
      },
    }],
    allow_promotion_codes: !(priced.totals && priced.totals.promo > 0),   // codes never add up with the store-wide sale
    client_reference_id: orderId,
    metadata: { orderId },
    payment_intent_data: { metadata: { orderId }, description: "Little Hive House order", ...(hold ? { capture_method: "manual" } : {}) },
    ...(hold ? { custom_text: { submit: { message: pt ? HOLD_TEXT_PT : inLang(lang, HOLD_TEXT) } } } : {}),
    ...(STRIPE_LOCALE[lang] ? { locale: STRIPE_LOCALE[lang] } : {}),
    success_url: `${base}/thank-you.html?order=${orderId}&session={CHECKOUT_SESSION_ID}`,
    cancel_url: `${base}/shop.html?checkout=canceled`,
    // a checkout left open: after an hour Stripe closes it and gives a link that opens the same cart again on any phone
    // or computer (30 days), for the reminder email. The email needs the customer's yes: asked on our cart (marketing)
    // or, if not, by Stripe on its page.
    ...(recovery ? {
      expires_at: Math.floor(now / 1000) + CHECKOUT_OPEN_MIN * 60,
      after_expiration: { recovery: { enabled: true, allow_promotion_codes: false } },
      ...(marketing ? {} : { consent_collection: { promotions: "auto" } }),
    } : {}),
  };
  if (tax) p.automatic_tax = { enabled: true };
  if (customer) {
    // a signed-in customer (8 Dec 2026, Thiago: "it has to stay saved, she just signs in and pays"): their own Stripe
    // customer, so Stripe fills in the name and address they used last time, saves what they type now and offers to
    // keep the card. Guests stay as they were: an address is never filled in from a typed email.
    p.customer = customer;
    p.customer_update = { name: "auto", address: "auto", ...(digital ? {} : { shipping: "auto" }) };
    p.saved_payment_method_options = { payment_method_save: "enabled" };
  } else if (email) p.customer_email = email;
  if (digital) { delete p.shipping_address_collection; delete p.shipping_options; }
  return p;
}

/** The signed-in customer's Stripe customer (users/{uid}.stripeCustomer), made the first time; null for guests. */
async function stripeCustomer(auth, email) {
  if (!auth || !auth.uid || U.isAnonymous(auth)) return null;
  const ref = deps.db().collection("users").doc(auth.uid);
  const snap = await ref.get();
  const have = snap.exists && snap.data() && snap.data().stripeCustomer;
  if (have) return have;
  const c = await stripe.request("POST", "/customers", { ...(email ? { email } : {}), metadata: { uid: auth.uid } },
    { idempotencyKey: `customer-${auth.uid}` });
  if (!c || !c.id) return null;
  await ref.set({ stripeCustomer: c.id }, { merge: true });
  return c.id;
}

async function checkPhotos(items, auth) {
  // a design file is the customer's own upload too (studio.js): theirs, or it is dropped (a digital-only one can't be)
  for (const it of items) {
    if (!it.file) continue;
    const m = PHOTO_PATH.exec(it.file);
    if (!m || !auth || m[1] !== auth.uid) {
      if (it.digital) fail("invalid-argument", "Your design file didn't upload correctly. Please make it again.");
      delete it.file;
    }
  }
  const photos = [];
  items.filter((it) => it.kind === "photos").forEach((it) => it.photos.forEach((ph, n) => photos.push({ ph, n })));
  if (!photos.length) return;
  if (!auth || !auth.uid) fail("unauthenticated", "Please wait for your photos to upload, then try again.");
  for (const { ph, n } of photos) {
    const m = PHOTO_PATH.exec(ph.path || "");
    if (!m || m[1] !== auth.uid) fail("invalid-argument", `Photo ${n + 1} didn't upload correctly. Please remove it and add it again.`);
  }
  let bucket;
  try { bucket = deps.bucket(); } catch (err) { console.warn("[checkout] storage unavailable, skipping photo check", err.message); return; }
  const checks = await Promise.all(photos.map(({ ph }) => bucket.file(ph.path).exists().then((r) => r[0]).catch(() => true)));
  const missing = checks.map((ok, i) => (ok ? 0 : i + 1)).filter(Boolean);
  if (missing.length) fail("failed-precondition", `Photo ${missing.join(", ")} didn't finish uploading. Please try again.`);
}

/** createCheckout({cart, email?, giftMessage?, notes?, marketing?}) -> {url, orderId} */
/** Where the customer came from (assets/store.js referral): only short marketing tags, for Hive Admin › Ads. */
function cleanRef(r) {
  if (!r || typeof r !== "object") return null;
  const out = {};
  ["source", "medium", "campaign", "content", "landing"].forEach((k) => { const v = U.text(typeof r[k] === "string" ? r[k] : "", 80).replace(/[<>]/g, ""); if (v) out[k] = v; });
  const at = Number(r.at);
  if (Number.isFinite(at) && at > 0) out.at = new Date(Math.min(at, Date.now())).toISOString();
  return out.source || out.medium ? out : null;
}

/** What the Meta Conversions API needs to match the sale to the ad (metaevents.js): the browser's IP and user agent and
   Meta's own cookies. With Global Privacy Control on, only that choice is kept. */
function client(fb, rawRequest) {
  fb = fb && typeof fb === "object" ? fb : {};
  if (fb.gpc === true) return { gpc: true };
  const ok = (v) => (/^fb\.\d\.\d+\.[\w.-]{1,200}$/.test(String(v || "")) ? String(v) : "");
  const ua = rawRequest && rawRequest.headers ? String(rawRequest.headers["user-agent"] || "").slice(0, 400) : "";
  const c = { ip: U.clientIp(rawRequest).slice(0, 64), ua, fbp: ok(fb.fbp), fbc: ok(fb.fbc) };
  Object.keys(c).forEach((k) => { if (!c[k]) delete c[k]; });
  return c;
}
async function createCheckout(data, auth, rawRequest) {
  data = data || {};
  need("STRIPE_SECRET_KEY");
  const priced = priceCart(data.cart);
  // each call makes a pending order and a Stripe session: a person tries a few times at most; a script gets stopped
  await U.rateLimit("checkout", U.clientIp(rawRequest) || (auth && auth.uid) || "", 30, 3600);
  const tokenEmail = auth && !U.isAnonymous(auth) && auth.token && auth.token.email ? auth.token.email : "";
  const email = U.cleanEmail(data.email || tokenEmail, { required: false });
  await checkPhotos(priced.items, auth);

  const db = deps.db();
  const ref = db.collection("orders").doc();
  const at = nowIso();
  const anon = U.isAnonymous(auth);
  const order = {
    number: null, uid: auth && auth.uid && !anon ? auth.uid : null, guestUid: auth && anon ? auth.uid : null,
    email, name: "", status: "pending", items: priced.items, pricing: priced.pricing, shipping: null,
    giftMessage: U.text(data.giftMessage, 300), notes: U.text(data.notes, 1000), marketing: data.marketing === true,
    lang: require("./emails/i18n").norm(data.lang),   // the site's EN/PT choice: Stripe's page and every email of this order follow it
    stripe: { sessionId: null, paymentIntent: null, customer: null, fee: null },
    fulfillment: null, refunds: [], refundedTotal: 0, adminNotes: [],
    timeline: [{ at, status: "pending", text: O.TIMELINE_TEXT.pending }],
    emails: { confirmation: null, shipped: null, delivered: null, refund: [] },
    source: "site", ref: cleanRef(data.ref), createdAt: at, paidAt: null, updatedAt: at,
    client: client(data.fb, rawRequest),
  };
  await ref.set(order);
  let session;
  let taxOn = taxWanted();
  // the customer's saved details never stop a sale: without them the checkout opens as for a guest
  let customer = null;
  try { customer = await stripeCustomer(auth, email); } catch (err) { console.warn("[checkout] no Stripe customer:", err.message); }
  // the cart-recovery settings never stop a sale: if Stripe ever refuses them, the checkout opens without them
  const open = async (tax) => {
    const base = { orderId: ref.id, priced, email, tax, lang: order.lang, marketing: order.marketing === true, customer };
    try {
      return await stripe.request("POST", "/checkout/sessions", sessionParams(base), { idempotencyKey: `checkout-${ref.id}${tax ? "" : "-notax"}${customer ? "-c" : ""}` });
    } catch (err) {
      if (customer && /customer|saved_payment|payment_method_save/i.test(String(err && err.message))) {
        console.warn("[checkout] saved details refused, opening as a guest:", err.message);
        customer = null;
        return open(tax);
      }
      if (!/consent_collection|after_expiration|expires_at|recovery|promotions/i.test(String(err && err.message))) throw err;
      console.warn("[checkout] cart recovery refused, opening without it:", err.message);
      return stripe.request("POST", "/checkout/sessions", sessionParams({ ...base, recovery: false }), { idempotencyKey: `checkout-${ref.id}${tax ? "" : "-notax"}-plain` });
    }
  };
  try {
    try {
      session = await open(taxOn);
    } catch (err) {
      if (!taxOn || !isTaxSetupError(err)) throw err;
      // Stripe Tax isn't switched on in the Stripe dashboard yet: take the order anyway, without tax, and tell the owners.
      console.warn("[checkout] Stripe Tax unavailable, continuing without tax:", err.message);
      taxOn = false;
      session = await open(false);
    }
  } catch (err) {
    await ref.delete().catch(() => {});
    throw stripe.friendly(err, "opening checkout");
  }
  const upd = { "stripe.sessionId": session.id, "pricing.taxCalculated": taxOn, updatedAt: nowIso() };
  if (!taxOn && taxWanted()) upd.adminNotes = [{ at: nowIso(), by: "system", text: "Sales tax was not charged: Stripe Tax is not set up in the Stripe dashboard yet." }];
  await ref.update(upd);
  return { url: session.url, orderId: ref.id };
}

/* ---------- payment confirmed ---------- */
/** When the card hold ends (ISO), from the expanded PaymentIntent's charge, or null. */
function captureBefore(pi) {
  const ch = pi && typeof pi.latest_charge === "object" ? pi.latest_charge : null;
  const t = ch && ch.payment_method_details && ch.payment_method_details.card && ch.payment_method_details.card.capture_before;
  return Number.isFinite(t) ? new Date(t * 1000).toISOString() : null;
}
async function retrieveSession(id) {
  return stripe.request("GET", `/checkout/sessions/${encodeURIComponent(id)}`,
    { expand: ["total_details.breakdown", "payment_intent.latest_charge.balance_transaction"] });
}

async function promoFromSession(session) {
  const td = session.total_details || {};
  const amount = td.amount_discount || 0;
  if (!amount) return null;
  let code = "";
  const ds = (td.breakdown && td.breakdown.discounts) || [];
  for (const d of ds) {
    const disc = d.discount || {};
    const pc = disc.promotion_code;
    if (pc && typeof pc === "object" && pc.code) { code = pc.code; break; }
    if (typeof pc === "string") {
      try { code = (await stripe.request("GET", `/promotion_codes/${encodeURIComponent(pc)}`)).code || ""; } catch (e) { /* keep going */ }
      if (code) break;
    }
    if (disc.coupon && disc.coupon.name) code = code || disc.coupon.name;
  }
  return { code, amount: dollars(amount) };
}

function feeFromSession(session) {
  const pi = session.payment_intent;
  const ch = pi && typeof pi === "object" ? pi.latest_charge : null;
  const bt = ch && typeof ch === "object" ? ch.balance_transaction : null;
  return bt && typeof bt === "object" && Number.isFinite(bt.fee) ? dollars(bt.fee) : null;
}

function addressFromSession(session) {
  const sd = session.shipping_details || (session.collected_information && session.collected_information.shipping_details) || null;
  const cd = session.customer_details || {};
  const a = (sd && sd.address) || cd.address || {};
  return {
    name: (sd && sd.name) || cd.name || "",
    phone: cd.phone || "",
    address: {
      line1: a.line1 || "", line2: a.line2 || "", city: a.city || "", state: a.state || "",
      postal_code: a.postal_code || "", country: a.country || "",
    },
  };
}

async function findOrderIdForSession(session) {
  const id = session.client_reference_id || (session.metadata && session.metadata.orderId);
  if (id) return id;
  const db = deps.db();
  const q = session.payment_link
    ? await db.collection("orders").where("stripe.paymentLink", "==", session.payment_link).limit(1).get()
    : await db.collection("orders").where("stripe.sessionId", "==", session.id).limit(1).get();
  if (!q.empty) return q.docs[0].id;
  // a checkout reopened from the "your cart is waiting" email (Stripe recovery): the order of the session it copies
  if (session.recovered_from) {
    const r = await db.collection("orders").where("stripe.sessionId", "==", session.recovered_from).limit(1).get();
    if (!r.empty) return r.docs[0].id;
  }
  return null;
}

/**
 * Marks an order paid from a (retrieved, expanded) Checkout Session. Safe to call many times:
 * only the first call assigns the order number and sends emails. Returns {orderId, status, newlyPaid}.
 */
async function completeCheckout(session) {
  // magnets added to an order that was already placed (addon.js): merged into that order, not a new one
  if (session && session.metadata && session.metadata.addOn === "1") return require("./addon").completeAddOn(session);
  const orderId = await findOrderIdForSession(session);
  if (!orderId) { console.warn("[checkout] no order for session", session.id); return { orderId: null, newlyPaid: false }; }
  const piObj = session.payment_intent && typeof session.payment_intent === "object" ? session.payment_intent : null;
  // charge on ship: Checkout says "unpaid" but the card is authorized (the PaymentIntent waits for capture)
  const authorized = session.payment_status === "unpaid" && !!piObj && piObj.status === "requires_capture";
  const paid = authorized || session.payment_status === "paid" || session.payment_status === "no_payment_required";
  const db = deps.db();
  const ref = db.collection("orders").doc(orderId);
  if (!paid) {
    await ref.update({ "stripe.sessionId": session.id, updatedAt: nowIso() }).catch(() => {});
    return { orderId, status: "pending", newlyPaid: false };
  }
  const promo = await promoFromSession(session);
  const digitalOnly = (o0) => Array.isArray(o0.items) && o0.items.length > 0 && o0.items.every((it) => it && it.digital);
  const fee = authorized ? null : feeFromSession(session);
  const ship = addressFromSession(session);
  const holdUntil = authorized ? captureBefore(piObj) : null;
  const pi = session.payment_intent;
  const piId = pi && typeof pi === "object" ? pi.id : pi || null;
  const email = ((session.customer_details && session.customer_details.email) || session.customer_email || "").toLowerCase();
  const amountTotal = Number.isFinite(session.amount_total) ? session.amount_total : null;
  const taxCents = Number.isFinite(session.total_details && session.total_details.amount_tax) ? session.total_details.amount_tax : 0;

  let result = { orderId, status: null, newlyPaid: false };
  let after = null;
  await db.runTransaction(async (tx) => {
    const snap = await tx.get(ref);
    if (!snap.exists) { result.status = null; return; }
    const o = snap.data();
    if (o.status !== "pending") { result.status = o.status; return; }
    const cRef = db.collection("meta").doc("counters");
    const cSnap = await tx.get(cRef);
    const n = O.nextOrderNumber(cSnap.exists ? cSnap.data().orderNumber : undefined);
    const at = nowIso();
    const pricing = { ...(o.pricing || {}) };
    if (promo) pricing.promo = promo;
    pricing.tax = dollars(taxCents);          // sales tax the customer paid: belongs to the state, not to the shop
    pricing.taxState = taxCents > 0 ? (ship.address.state || "") : "";
    pricing.taxCountry = taxCents > 0 ? (ship.address.country || "") : "";
    const notes = Array.isArray(o.adminNotes) ? o.adminNotes.slice() : [];
    if (amountTotal !== null) {
      const expected = cents(pricing.total || 0) - (promo ? cents(promo.amount) : 0) + taxCents;
      if (Math.abs(expected - amountTotal) > 0) {
        notes.push({ at, by: "system", text: `Check: we expected $${(expected / 100).toFixed(2)} but Stripe charged $${(amountTotal / 100).toFixed(2)}.` });
      }
      pricing.total = dollars(amountTotal);
    }
    const update = {
      status: "paid", number: O.formatOrderNumber(n), paidAt: at, updatedAt: at,
      payment: authorized ? { state: "authorized", authorizedAt: at, captureBefore: holdUntil || new Date(Date.parse(at) + 7 * 86400000).toISOString() }
        : { state: "captured", capturedAt: at },
      email: o.email || email, name: ship.name || o.name || "",
      shipping: ship, pricing, adminNotes: notes,
      stripe: { ...(o.stripe || {}), sessionId: session.id, paymentIntent: piId, customer: session.customer || null, fee },
      timeline: (o.timeline || []).concat([{ at, status: "paid", text: authorized ? O.TIMELINE_TEXT.authorized : O.TIMELINE_TEXT.paid }]),
    };
    if (digitalOnly(o)) {
      // design files only: they go out by email right now, so the order is done (nothing to make or ship)
      update.status = "delivered";
      update.fulfillment = { ...(o.fulfillment || {}), digital: true, deliveredAt: at };
      update.timeline = update.timeline.concat([{ at, status: "delivered", text: "Design file sent by email." }]);
    }
    tx.set(cRef, { orderNumber: n }, { merge: true });
    tx.update(ref, update);
    after = { ...o, ...update };
    result = { orderId, status: "paid", newlyPaid: true };
  });

  if (result.newlyPaid && after) {
    // photos the customer didn't place themselves: slid so no face is cut (autocrop.js), before the print sheet is made
    if ((after.items || []).some((it) => it.kind === "photos")) after = await require("./autocrop").tryOrder(ref, after);
    const data = { order: O.emailOrder(orderId, after) };
    // the design files (studio): a download link for each, in the confirmation email
    const designFiles = [];
    for (const it of after.items || []) {
      if (!it || !it.file) continue;
      try {
        const bucket = deps.bucket();
        designFiles.push({ title: (it.design && it.design.slug ? it.title : "") || "Your design", url: await printsheet().tokenUrl(bucket, bucket.file(it.file), it.file), digital: !!it.digital });
      } catch (err) { console.warn("[checkout] design file link", orderId, err && err.message); }
    }
    if (designFiles.length) data.order.files = designFiles;
    data.order.digitalOnly = digitalOnly(after);
    const sent = await mail.send({ to: after.email, kind: "order_confirmation", data });
    if (!sent.skipped) await ref.update({ "emails.confirmation": nowIso() }).catch(() => {});
    // the print-ready PDF for the owners: saved on the order and attached to the new-order alert (never blocks the order)
    // two PDFs: the magnets (glossy paper) and the packing slip (plain paper)
    const ps = await printsheet().tryGenerate(ref, orderId, after);
    const files = ps ? [ps.pdf && { filename: printsheet().fileName(after, "sheet"), content: ps.pdf, contentType: "application/pdf" },
      ps.slip && { filename: printsheet().fileName(after, "slip"), content: ps.slip, contentType: "application/pdf" }].filter(Boolean) : [];
    const attach = files.length > 0 && files.reduce((n, f) => n + f.content.length, 0) <= mail.MAX_ATTACHMENT_BYTES;
    const adminData = { ...data, printSheet: ps ? { ...ps.meta, attached: attach } : null };
    await mail.send({ to: mailAdmin(), kind: "admin_new_order", data: adminData, replyTo: after.email || undefined,
      attachments: attach ? files : undefined });
    await require("./metaevents").purchase(after, orderId);   // the sale to Meta too (never blocks the order)
    if (after.marketing && after.email) {
      await db.collection("subscribers").doc(U.emailKey(after.email))
        .set({ email: after.email, at: nowIso(), source: "checkout", unsubscribed: false }, { merge: true }).catch(() => {});
    }
  }
  return result;
}

/** orderBySession({orderId, sessionId}) -> public view, for thank-you.html. */
async function orderBySession(data, auth, rawRequest) {
  const orderId = U.text(data && data.orderId, 64, { required: true, field: "the order" });
  const sessionId = U.text(data && data.sessionId, 255, { required: true, field: "the session" });
  if (!/^[A-Za-z0-9]+$/.test(orderId) || !/^cs_[A-Za-z0-9_]+$/.test(sessionId)) fail("not-found", "We couldn't find that order.");
  await U.rateLimit("orderBySession", U.clientIp(rawRequest) || orderId, 60, 600);
  const ref = deps.db().collection("orders").doc(orderId);
  let snap = await ref.get();
  if (!snap.exists) fail("not-found", "We couldn't find that order.");
  let o = snap.data();
  const known = o.stripe && o.stripe.sessionId === sessionId;
  if (!known || o.status === "pending") {
    let session = null;
    try { session = await retrieveSession(sessionId); } catch (err) {
      if (!known) throw err instanceof AppError ? err : new AppError("not-found", "We couldn't find that order.");
    }
    if (session) {
      if ((session.client_reference_id || (session.metadata && session.metadata.orderId)) !== orderId) fail("not-found", "We couldn't find that order.");
      if (o.status === "pending") {          // the webhook may still be on its way: confirm right now
        await completeCheckout(session);
        snap = await ref.get(); o = snap.data();
      }
    }
  }
  const view = O.publicOrderView(orderId, o);
  // Google Customer Reviews (the thank-you page): only the buyer who just paid (they hold the Stripe session) gets
  // their own email back, so Google can send the "how was it?" survey after the latest expected delivery day.
  if (o.status !== "pending" && o.email) {
    try {
      const D = require("./delivery");
      const country = String((o.shipping && o.shipping.address && o.shipping.address.country) || "US").toUpperCase();
      const e = D.estimateAt(new Date(), { country });
      view.reviewOptin = { email: o.email, country, estimatedDelivery: e[1].toISOString().slice(0, 10) };
    } catch (err) { /* no survey for this one */ }
  }
  return view;
}

/** trackOrder({number, email}) -> public view (guest tracking). */
async function trackOrder(data, auth, rawRequest) {
  const number = O.normalizeOrderNumber(data && data.number);
  const email = U.cleanEmail(data && data.email);
  if (!number) fail("invalid-argument", "Order numbers look like LHH-1001.");
  await U.rateLimit("trackOrder", U.clientIp(rawRequest) || email, 30, 900);
  const q = await deps.db().collection("orders").where("number", "==", number).limit(1).get();
  const doc = q.empty ? null : q.docs[0];
  if (!doc || String(doc.data().email || "").toLowerCase() !== email) {
    fail("not-found", "We couldn't find an order with that number and email. Please check both and try again.");
  }
  return O.publicOrderView(doc.id, doc.data());
}

module.exports = { _checkPhotos: checkPhotos, _internal: { findOrderIdForSession }, chargeOnShip, HOLD_TEXT, captureBefore, TAX_GOODS, TAX_SHIPPING, taxWanted, isTaxSetupError, createCheckout, completeCheckout, orderBySession, trackOrder, retrieveSession, sessionParams, stripeLineItems, PHOTO_PATH, addressFromSession, feeFromSession };
