"use strict";
/* The shop's Amazon store (Little Hive House, Amazon Handmade, US only), run from the Hive Admin's Amazon page through
   the Selling Partner API (SP-API).
   The owners' own private app "Hive Admin" in the Solution Provider Portal (production, sellers; roles: Product
   Listing, Pricing, Inventory and Order Tracking, Selling Partner Insights; no buyer data). Its LWA client id, client
   secret and the refresh token from "Authorize app" are pasted once on the Amazon page and kept in amazon/auth, a
   collection the apps can't read (firestore.rules has no rule for it). Only these functions use them.
   Requests: host sellingpartnerapi-na.amazon.com, header x-amz-access-token (an LWA access token, 1 hour, refreshed
   by itself from the refresh token). */

const { fail, nowIso } = require("./config");
const deps = require("./deps");
const U = require("./util");

const API = "https://sellingpartnerapi-na.amazon.com";
const LWA = "https://api.amazon.com/auth/o2/token";
const US = "ATVPDKIKX0DER";                     // the amazon.com marketplace
const SELLER_ID_DEFAULT = "AOOYLNV4NSVZU";      // the shop's merchant token (Seller Central › Account info), not a secret

const col = () => deps.db().collection("amazon");
async function readDoc(id) { const s = await col().doc(id).get(); return s.exists ? s.data() : null; }

let fetcher = (...a) => globalThis.fetch(...a);
let clock = () => Date.now();
/** Tests swap the network and the clock. */
function setTransport(fn, now) { fetcher = fn || ((...a) => globalThis.fetch(...a)); clock = now || (() => Date.now()); }

function apiError(json, res) {
  const e = json && Array.isArray(json.errors) && json.errors[0];
  const msg = (e && (e.message || e.code)) || (json && (json.error_description || json.error)) || `Amazon answered ${res.status}`;
  return String(msg).slice(0, 300);
}

/* ---------- tokens ---------- */
async function lwa(auth) {
  const body = new URLSearchParams({ grant_type: "refresh_token", refresh_token: auth.refreshToken, client_id: auth.clientId, client_secret: auth.clientSecret });
  const res = await fetcher(LWA, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded", Accept: "application/json" }, body: body.toString() });
  let json = null;
  try { json = await res.json(); } catch (e) { json = null; }
  if (!res.ok || !json || !json.access_token) fail("failed-precondition", `Amazon: ${apiError(json, res)}`);
  return { access: json.access_token, accessExpiresAt: clock() + (Number(json.expires_in) || 3600) * 1000 };
}
async function accessToken() {
  const a = await readDoc("auth");
  if (!a || !a.refreshToken) fail("failed-precondition", "Amazon isn't connected yet. Paste the app's keys on the Amazon page first.");
  if (a.access && Number(a.accessExpiresAt) > clock() + 5 * 60000) return a.access;
  const t = await lwa(a);
  await col().doc("auth").set(t, { merge: true });
  return t.access;
}

/** One SP-API request. `query` is added to the path; `json` is sent as the body. */
async function call(method, path, { query, json, headers } = {}) {
  const token = await accessToken();
  const q = query ? `?${new URLSearchParams(Object.entries(query).filter(([, v]) => v !== undefined && v !== null).map(([k, v]) => [k, Array.isArray(v) ? v.join(",") : String(v)])).toString()}` : "";
  const res = await fetcher(`${API}${path}${q}`, {
    method, headers: { "x-amz-access-token": token, Accept: "application/json", ...(json ? { "Content-Type": "application/json" } : {}), ...(headers || {}) },
    body: json ? JSON.stringify(json) : undefined,
    // Amazon fetches the photos while it checks a listing: give it time, but never hang forever
    signal: AbortSignal.timeout(90000),
  });
  let out = null;
  try { out = await res.json(); } catch (e) { out = null; }
  if (!res.ok) {
    // 403 on a shipping call: the app doesn't have the "Direct to Consumer Shipping" role yet (Dec 2026)
    if (res.status === 403 && /^\/shipping\//.test(path)) fail("permission-denied", "AMAZON_NO_SHIPPING_ROLE");
    fail(res.status === 429 ? "resource-exhausted" : "failed-precondition", `Amazon: ${apiError(out, res)}`);
  }
  return out;
}

/* ---------- the page ---------- */
async function status() {
  const a = (await readDoc("auth")) || {};
  return {
    connected: !!a.refreshToken, sellerId: a.sellerId || SELLER_ID_DEFAULT, at: a.at || null,
    store: a.store || null, marketplaces: a.marketplaces || [],
  };
}

// copied on a phone, keys often come with spaces, line breaks or invisible characters: none belong in them
const clean = (s, max) => String(s || "").replace(/[\s\u200B-\u200D\uFEFF]/g, "").slice(0, max);

/** The keys pasted on the page: checked with Amazon (a token, then the shop's marketplaces) before they are kept. */
async function connect(data) {
  const auth = {
    clientId: clean(data.clientId, 200), clientSecret: clean(data.clientSecret, 400), refreshToken: clean(data.refreshToken, 1200),
    sellerId: clean(data.sellerId, 40) || SELLER_ID_DEFAULT,
  };
  if (!/^amzn1\.application-oa2-client\./.test(auth.clientId)) fail("invalid-argument", "That isn't the app's Client identifier (it starts with amzn1.application-oa2-client.).");
  if (auth.clientSecret.length < 20) fail("invalid-argument", "Paste the app's Client secret too.");
  if (auth.refreshToken.length < 20) fail("invalid-argument", "That isn't the refresh token from “Authorize app” (it starts with Atzr|).");
  // anything else is for Amazon to judge: its answer says what's wrong
  const t = await lwa(auth);
  await col().doc("auth").set({ ...auth, ...t, at: nowIso() });
  try {
    const mp = await call("GET", "/sellers/v1/marketplaceParticipations");
    const list = ((mp && mp.payload) || []).map((p) => ({ id: p.marketplace && p.marketplace.id, country: p.marketplace && p.marketplace.countryCode,
      store: p.storeName || "", active: !!(p.participation && p.participation.isParticipating) }));
    const us = list.find((m) => m.id === US) || {};
    await col().doc("auth").set({ marketplaces: list, store: us.store || "" }, { merge: true });
  } catch (e) {
    await col().doc("auth").delete();
    throw e;
  }
  return status();
}

async function adminAmazon(data, auth) {
  U.requireAdmin(auth);
  const action = String((data && data.action) || "status");
  if (action === "status") return status();
  if (action === "connect") return connect(data || {});
  if (action === "disconnect") { await col().doc("auth").delete(); return status(); }
  // the collections on Amazon (amazon-listings.js): see them, check one with Amazon (nothing created), send one for real
  if (action === "listings") {
    const L = require("./amazon-listings");
    if (data.refresh) await L.refresh();
    return L.status();
  }
  if (action === "queue") return require("./amazon-listings").enqueue(String(data.mode || ""), data.ids, U.who(auth));
  if (action === "cleanTrademarks") return require("./amazon-listings").cleanTrademarks();
  if (action === "check" || action === "publish") {
    const id = U.text(data.id, 80, { required: true, field: "the collection" });
    return require("./amazon-listings").send(id, { preview: action === "check" });
  }
  fail("invalid-argument", "Unknown action.");
}

module.exports = { adminAmazon, _internal: { call, accessToken, readDoc, setTransport, status, US, SELLER_ID_DEFAULT } };
