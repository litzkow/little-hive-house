"use strict";
/* From the sale to the bank (24 Dec 2026, the owner: "my report says $282 but only $131 came in, why?").
   adminPayouts({refresh}): what each shop has already deposited and what it still holds, since the shop opened.
   - Site: Stripe's payouts and balance.
   - Etsy: the payment account ledger (sales come in; fees, ads and listings go out; deposits to the bank go out).
   - TikTok Shop: its finance payments and the orders it hasn't settled yet.
   - Amazon: the app has no finance permission, so the page shows an estimate from the orders (admin/reports.js).
   Each shop is read on its own: one that fails says so and never hides the others. Kept 30 minutes. */
const deps = require("./deps");
const U = require("./util");

const CACHE_MS = 30 * 60 * 1000;
const DAY = 86400;
const ETSY_FROM = Date.UTC(2026, 10, 1) / 1000;   // the Etsy shop opened on 6 Nov 2026
const r2 = (v) => Math.round((Number(v) || 0) * 100) / 100;
const usd = (list) => (list || []).filter((x) => x.currency === "usd").reduce((t, x) => t + (Number(x.amount) || 0), 0);

/** Pure: Stripe's payouts and balance -> what is in the bank, on the way, and still in Stripe. */
function shapeStripe(payouts, balance) {
  const paid = payouts.filter((p) => p.status === "paid" && p.currency === "usd");
  const way = payouts.filter((p) => (p.status === "in_transit" || p.status === "pending") && p.currency === "usd");
  const last = paid.reduce((a, p) => Math.max(a, Number(p.arrival_date) || 0), 0);
  return {
    deposited: r2(paid.reduce((t, p) => t + p.amount, 0) / 100), count: paid.length,
    last: last ? new Date(last * 1000).toISOString().slice(0, 10) : "",
    waiting: r2((way.reduce((t, p) => t + p.amount, 0) + usd(balance && balance.available) + usd(balance && balance.pending)) / 100),
  };
}

/** Pure: Etsy's ledger entries (amounts in cents) -> the same, with what Etsy took out on the way. */
function shapeEtsy(entries) {
  const seen = new Set(), list = [];
  for (const e of entries) {
    const k = String(e.entry_id || `${e.sequence_number}|${e.created_timestamp || e.create_date}|${e.description}|${e.amount}|${e.balance}`);
    if (!seen.has(k)) { seen.add(k); list.push(e); }
  }
  const when = (e) => Number(e.created_timestamp || e.create_date) || 0;
  const sum = (re) => list.filter((e) => re.test(String(e.description || ""))).reduce((t, e) => t + (Number(e.amount) || 0), 0);
  const out = list.filter((e) => /disburs|deposit/i.test(String(e.description || "")));
  const last = out.filter((e) => Number(e.amount) < 0).reduce((a, e) => Math.max(a, when(e)), 0);
  return {
    // a deposit the bank sent back comes in as a positive entry
    deposited: r2(-out.reduce((t, e) => t + (Number(e.amount) || 0), 0) / 100), count: out.filter((e) => Number(e.amount) < 0).length,
    last: last ? new Date(last * 1000).toISOString().slice(0, 10) : "",
    waiting: r2(list.reduce((t, e) => t + (Number(e.amount) || 0), 0) / 100),
    ads: r2(-sum(/^(prolist|offsite)/i) / 100), listings: r2(-sum(/^listing/i) / 100),
  };
}

/** Pure: TikTok Shop's payments and the orders waiting to be settled. */
function shapeTikTok(payments, unsettled) {
  const val = (x) => Number(x && typeof x === "object" ? x.value : x) || 0;
  const paid = payments.filter((p) => String(p.status).toUpperCase() === "PAID");
  const way = payments.filter((p) => String(p.status).toUpperCase() === "PROCESSING");
  const last = paid.reduce((a, p) => Math.max(a, Number(p.paid_time) || 0), 0);
  return {
    deposited: r2(paid.reduce((t, p) => t + val(p.amount), 0)), count: paid.length,
    last: last ? new Date(last * 1000).toISOString().slice(0, 10) : "",
    waiting: r2(way.reduce((t, p) => t + val(p.amount), 0) + val(unsettled && unsettled.sum_est_settlement_amount)),
  };
}

async function readStripe() {
  const { request } = require("./stripe");
  const payouts = [];
  for (let page = 0, after; page < 20; page++) {
    const d = await request("GET", "/payouts", { limit: 100, starting_after: after });
    payouts.push(...(d.data || []));
    if (!d.has_more || !d.data.length) break;
    after = d.data[d.data.length - 1].id;
  }
  return shapeStripe(payouts, await request("GET", "/balance"));
}

async function readEtsy(now = Math.floor(Date.now() / 1000)) {
  const E = require("./etsy")._internal;
  const a = await E.readAuth();
  if (!a || !a.shopId) return null;
  const all = [];
  for (let from = ETSY_FROM; from <= now; from += 30 * DAY) {   // Etsy answers at most 31 days at a time
    const to = Math.min(from + 30 * DAY - 1, now);
    for (let off = 0; off < 5000; off += 100) {
      const j = await E.call("GET", `/shops/${a.shopId}/payment-account/ledger-entries?min_created=${from}&max_created=${to}&limit=100&offset=${off}`);
      const r = (j && j.results) || [];
      all.push(...r);
      if (r.length < 100) break;
    }
  }
  return shapeEtsy(all);
}

async function readTikTok() {
  const T = require("./tiktok")._internal;
  const a = await T.readAuth();
  if (!a || !a.shopCipher) return null;
  const payments = [];
  for (let page = 0, token = ""; page < 20; page++) {
    const d = await T.call("GET", "/finance/202309/payments", { query: { sort_field: "create_time", page_size: "100", ...(token ? { page_token: token } : {}) } });
    payments.push(...(d.payments || []));
    token = d.next_page_token || "";
    if (!token) break;
  }
  const un = await T.call("GET", "/finance/202507/orders/unsettled", { query: { sort_field: "order_create_time", page_size: "50" } });
  return shapeTikTok(payments, un);
}

/** Every shop, each on its own. */
async function read(readers = { site: readStripe, etsy: readEtsy, tiktok: readTikTok }) {
  const out = {};
  await Promise.all(Object.keys(readers).map(async (k) => {
    try { out[k] = await readers[k](); } catch (e) { console.warn("[payouts]", k, e.message); out[k] = { error: true }; }
  }));
  return out;
}

async function adminPayouts(data, auth) {
  U.requireAdmin(auth);
  const ref = deps.db().collection("analyticsCache").doc("payouts");
  if (!(data && data.refresh)) {
    const s = await ref.get();
    const c = s.exists ? s.data() : null;
    if (c && c.shops && Date.now() - Date.parse(c.at) < CACHE_MS) return c;
  }
  const doc = { at: new Date().toISOString(), shops: await read() };
  // a shop that didn't answer is tried again the next time the page opens
  if (!Object.values(doc.shops).some((x) => x && x.error)) await ref.set(doc).catch((e) => console.warn("[payouts] cache", e.message));
  return doc;
}

module.exports = { adminPayouts, read, shapeStripe, shapeEtsy, shapeTikTok };
