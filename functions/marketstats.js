"use strict";
/* Visits in the other shops (4 Dec 2026, the owners: "the report for Etsy, TikTok Shop and Amazon too").
   Etsy only gives each listing's views and favorites since it was listed, so once a day the totals are kept
   (marketStats/{day}) and a period's views are the difference between its last day and the day before it began.
   TikTok Shop (5 Dec 2026, the app got the "TikTok Shop Analytics" permission): once a day the last 30 days are read
   day by day, for the shop and for each collection, and kept in marketStats/tiktok-days (TikTok closes a day about
   two days later and may still adjust it, so the 30 days are read again each time). Amazon has no listings yet.
   Orders from each shop come from our own orders collection. */
const deps = require("./deps");

const db = () => deps.db();
const dayKey = (t = Date.now()) => new Date(t - 5 * 3600 * 1000).toISOString().slice(0, 10);   // a day in Georgia (EST)

/** Today's Etsy totals: views and favorites of the active listings, and each listing's views. */
async function etsySnapshot() {
  const E = require("./etsy")._internal;
  const a = await E.readAuth();
  if (!a || !a.shopId) return null;
  const views = {}, titles = {};
  let total = 0, favorites = 0, listings = 0;
  for (let off = 0; off < 2000; off += 100) {
    const j = await E.call("GET", `/shops/${a.shopId}/listings/active?limit=100&offset=${off}`);
    const r = (j && j.results) || [];
    r.forEach((l) => {
      const id = String(l.listing_id), v = Number(l.views) || 0;
      views[id] = v; titles[id] = String(l.title || "").split(/[,|]/)[0].slice(0, 60);
      total += v; favorites += Number(l.num_favorers) || 0; listings += 1;
    });
    if (r.length < 100) break;
  }
  const snap = { day: dayKey(), at: new Date().toISOString(), etsy: { total, favorites, listings, views, titles } };
  await db().collection("marketStats").doc(snap.day).set(snap);
  return snap;
}

/* ---------- TikTok Shop ---------- */
const TT_DAYS = 30, TT_KEEP = 120;
const num = (x) => Number(x) || 0;
const money = (m) => Math.round(num(m && m.amount) * 100) / 100;
const part = (list, type) => num(((list || []).find((b) => b.type === type) || {}).amount);

/** Pure: TikTok's day intervals (shop) -> { day: {...} }. */
function shopDays(intervals) {
  const out = {};
  for (const iv of intervals || []) {
    const day = String(iv.start_date || "").slice(0, 10);
    if (!day) continue;
    out[day] = {
      impressions: num(iv.product_impressions), pageViews: num(iv.product_page_views), visitors: num(iv.avg_product_page_visitors),
      buyers: num(iv.buyers), orders: num(iv.orders), units: num(iv.units_sold), gmv: money(iv.gmv),
      video: part(iv.product_page_view_breakdowns, "VIDEO"), live: part(iv.product_page_view_breakdowns, "LIVE"),
      card: part(iv.product_page_view_breakdowns, "PRODUCT_CARD"),
      videoImp: part(iv.product_impression_breakdowns, "VIDEO"), liveImp: part(iv.product_impression_breakdowns, "LIVE"),
      cardImp: part(iv.product_impression_breakdowns, "PRODUCT_CARD"),
    };
  }
  return out;
}

/** Reads the last 30 days from TikTok and keeps them (with up to TT_KEEP days in all). */
async function tiktokSnapshot() {
  const T = require("./tiktok")._internal;
  const a = (await T.readAuth()) || {};
  if (!a.refresh || !a.shopCipher) return null;
  if (!(a.scopes || []).some((x) => /analytics/i.test(String(x)))) return null;
  const today = dayKey();
  const query = { start_date_ge: dayKey(Date.now() - TT_DAYS * 86400000), end_date_lt: today, granularity: "1D", currency: "USD" };
  const shop = await T.call("GET", "/analytics/202405/shop/performance", { query });
  const days = shopDays(shop && shop.performance && shop.performance.intervals);
  // each collection's views (its product id as kept when it was published; the analytics list rounds big ids)
  const products = ((await db().collection("tiktok").doc("products").get()).data()) || {};
  for (const [colId, row] of Object.entries(products)) {
    if (!row || !row.productId) continue;
    try {
      const d = await T.call("GET", `/analytics/202405/shop_products/${row.productId}/performance`, { query });
      for (const iv of (d && d.performance && d.performance.intervals) || []) {
        const day = String(iv.start_date || "").slice(0, 10), imp = num(iv.impressions), pv = num(iv.page_views), o = num(iv.orders);
        if (!days[day] || (!imp && !pv && !o)) continue;
        (days[day].p = days[day].p || {})[colId] = [imp, pv, o];
      }
    } catch (e) { console.warn("[tiktokSnapshot]", colId, e.message); }
  }
  const ref = db().collection("marketStats").doc("tiktok-days");
  const old = ((await ref.get()).data() || {}).days || {};
  const all = { ...old, ...days };
  const keep = Object.keys(all).sort().slice(-TT_KEEP);
  const doc = { at: new Date().toISOString(), latest: String((shop && shop.latest_available_date) || ""), days: Object.fromEntries(keep.map((k) => [k, all[k]])) };
  await ref.set(doc);
  return doc;
}

/** Pure: TikTok numbers for the days from `start` on. */
function shapeTikTok(doc, start, names = {}) {
  if (!doc || !doc.days) return null;
  const ks = Object.keys(doc.days).filter((d) => d >= start).sort();
  const z = { impressions: 0, pageViews: 0, visitors: 0, buyers: 0, orders: 0, units: 0, gmv: 0, video: 0, live: 0, card: 0 };
  const per = {};
  for (const k of ks) {
    const d = doc.days[k];
    for (const f of Object.keys(z)) z[f] += num(d[f]);
    for (const [id, v] of Object.entries(d.p || {})) {
      const t = per[id] || (per[id] = { id, name: names[id] || id, impressions: 0, pageViews: 0, orders: 0 });
      t.impressions += num(v[0]); t.pageViews += num(v[1]); t.orders += num(v[2]);
    }
  }
  z.gmv = Math.round(z.gmv * 100) / 100;
  const top = Object.values(per).sort((x, y) => y.pageViews - x.pageViews || y.impressions - x.impressions).slice(0, 5);
  return { ...z, days: ks.length, from: ks[0] || "", latest: doc.latest || (ks[ks.length - 1] || ""), at: doc.at || "", top };
}

/** Pure: a period's numbers from the kept days (sorted by day) and the orders of each shop. */
function shapeMarkets(snaps, orders, days, today = dayKey(), tt = null, names = {}) {
  const start = dayKey(Date.parse(`${today}T12:00:00Z`) - (days - 1) * 86400000);
  const last = snaps[snaps.length - 1] || null;
  // the day before the period began, or else the first day we have inside it (then the count is partial)
  const before = snaps.filter((s) => s.day < start).pop() || null;
  const base = before || snaps.find((s) => s.day >= start) || null;
  const count = (src) => orders.filter((o) => o.source === src && String(o.createdAt || "").slice(0, 10) >= start && !/cancel/.test(o.status || ""));
  const sum = (list) => Math.round(list.reduce((t, o) => t + (Number(o.total) || 0), 0) * 100) / 100;
  let etsy = null;
  if (last && last.etsy) {
    const e = last.etsy, b = base && base.etsy;
    const top = Object.keys(e.views || {}).map((id) => ({ id, title: (e.titles || {})[id] || "", views: (e.views[id] || 0) - (b && b !== e ? (b.views || {})[id] || 0 : 0) }))
      .filter((x) => x.views > 0).sort((x, y) => y.views - x.views).slice(0, 5);
    etsy = {
      views: b && base !== last ? Math.max(0, e.total - b.total) : null,   // null: only one day kept so far
      favorites: e.favorites, totalViews: e.total, listings: e.listings,
      since: base ? base.day : last.day, partial: !before, top: b && base !== last ? top : [],
    };
  }
  const eo = count("etsy"), to = count("tiktok"), ao = count("amazon");
  return {
    from: start,
    etsy: etsy && { ...etsy, orders: eo.length, revenue: sum(eo) },
    tiktok: { orders: to.length, revenue: sum(to), ...(tt ? { stats: shapeTikTok(tt, start, names) } : { needs: "analytics" }) },
    amazon: { orders: ao.length, revenue: sum(ao), needs: "listings" },
  };
}

/** The other shops for a period of `days`, for the Visits page. */
async function markets(days) {
  const since = dayKey(Date.now() - (days + 2) * 86400000);
  const q = await db().collection("marketStats").where("day", ">=", since).get();
  const snaps = q.docs.map((d) => d.data()).sort((x, y) => String(x.day).localeCompare(String(y.day)));
  const orders = [];
  for (const src of ["etsy", "tiktok", "amazon"]) {
    const r = await db().collection("orders").where("source", "==", src).get();
    r.docs.forEach((d) => { const o = d.data(); orders.push({ source: src, createdAt: o.createdAt, status: o.status, total: o.pricing ? o.pricing.total : o.total }); });
  }
  const tt = (await db().collection("marketStats").doc("tiktok-days").get()).data() || null;
  let names = {};
  try { names = Object.fromEntries(require("./etsy-listings.json").listings.concat(require("./etsy-solo.json").listings).map((l) => [l.id, l.name])); } catch (e) { names = {}; }
  return shapeMarkets(snaps, orders, days, dayKey(), tt, names);
}

module.exports = { etsySnapshot, tiktokSnapshot, markets, shapeMarkets, shapeTikTok, shopDays, dayKey };
