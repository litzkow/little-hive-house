"use strict";
/* Visits in the other shops (4 Dec 2026, the owners: "the report for Etsy, TikTok Shop and Amazon too").
   Etsy only gives each listing's views and favorites since it was listed, so once a day the totals are kept
   (marketStats/{day}) and a period's views are the difference between its last day and the day before it began.
   TikTok Shop's numbers need the "shop analytics" permission on the app (not granted yet); Amazon has no listings yet.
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

/** Pure: a period's numbers from the kept days (sorted by day) and the orders of each shop. */
function shapeMarkets(snaps, orders, days, today = dayKey()) {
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
    tiktok: { orders: to.length, revenue: sum(to), needs: "analytics" },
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
  return shapeMarkets(snaps, orders, days);
}

module.exports = { etsySnapshot, markets, shapeMarkets, dayKey };
