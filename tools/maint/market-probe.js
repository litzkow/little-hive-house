"use strict";
/* 4 Dec 2026: what Etsy and TikTok Shop let us read about visits (read-only, no customer data): Etsy listing views and
   favorites; TikTok Shop's permissions and its analytics endpoints. Run by maint.yml (task market-probe). */
process.env.SITE_URL = process.env.SITE_URL || "https://littlehivehouse.com";
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=market::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  try { const s = await require("../../functions/marketstats").etsySnapshot(); say(`etsy: totais de hoje guardados (${s && s.day}): ${s && s.etsy.total} visualizações`); }
  catch (e) { say(`etsy snapshot: ERRO ${e.message}`); }
  try {
    const E = require("../../functions/etsy")._internal;
    const a = await E.readAuth();
    let views = 0, favs = 0, n = 0; const top = [];
    for (let off = 0; off < 1000; off += 100) {
      const j = await E.call("GET", `/shops/${a.shopId}/listings/active?limit=100&offset=${off}`);
      const r = (j && j.results) || [];
      r.forEach((l) => { n++; views += Number(l.views) || 0; favs += Number(l.num_favorers) || 0; top.push([Number(l.views) || 0, String(l.title).slice(0, 50)]); });
      if (r.length < 100) break;
    }
    top.sort((x, y) => y[0] - x[0]);
    say(`etsy: ${n} anúncios ativos · ${views} visualizações no total · ${favs} favoritos · mais vistos: ${top.slice(0, 5).map((t) => `${t[0]} ${t[1]}`).join(" | ")}`);
  } catch (e) { say(`etsy: ERRO ${e.message}`); }
  try {
    const M = require("../../functions/marketstats");
    const doc = await M.tiktokSnapshot();
    if (!doc) say("tiktok snapshot: nada (sem conexão ou sem permissão)");
    else {
      const r = M.shapeTikTok(doc, M.dayKey(Date.now() - 27 * 86400000), Object.fromEntries(require("../../functions/etsy-listings.json").listings.map((l) => [l.id, l.name])));
      say(`tiktok snapshot guardado: ${Object.keys(doc.days).length} dias até ${doc.latest} · 28 dias: ${r.impressions} vistos, ${r.pageViews} abertos, ${r.orders} pedidos · mais abertos: ${r.top.map((t) => `${t.name} ${t.pageViews}/${t.impressions}`).join(" | ")}`);
    }
  } catch (e) { say(`tiktok snapshot: ERRO ${e.message}`); }
  if (process.env.VALUE !== "dump") return;
  try {
    const T = require("../../functions/tiktok")._internal;
    const a = (await T.readAuth()) || {};
    say(`tiktok permissões: ${(a.scopes || []).join(", ")}`);
    const end = new Date().toISOString().slice(0, 10), start = new Date(Date.now() - 27 * 86400000).toISOString().slice(0, 10);
    for (const [label, path, query] of [
      ["shop", "/analytics/202405/shop/performance", { start_date_ge: start, end_date_lt: end, granularity: "ALL", currency: "USD" }],
      ["products", "/analytics/202405/shop_products/performance", { start_date_ge: start, end_date_lt: end, page_size: 3, currency: "USD" }],
      // ["daily", "/analytics/202405/shop/performance", { start_date_ge: new Date(Date.now() - 4 * 86400000).toISOString().slice(0, 10), end_date_lt: end, granularity: "1D", currency: "USD" }],
    ]) {
      try {
        const d = await T.call("GET", path, { query });
        const j = JSON.stringify(d);
        for (let i = 0; i < Math.min(j.length, 9000); i += 900) say(`tiktok ${label} [${i / 900}]: ${j.slice(i, i + 900)}`);
      }
      catch (e) { say(`tiktok ${label}: ERRO ${e.message.slice(0, 300)}`); }
    }
    // one product in detail (its id as TikTok gave it when we published it: the analytics list rounds big ids)
    const pr = ((await require("../../functions/deps").db().collection("tiktok").doc("products").get()).data()) || {};
    const ids = Object.values(pr).map((r) => r && r.productId).filter(Boolean);
    say(`tiktok produtos guardados: ${ids.length} · ex.: ${ids.slice(0, 2).join(", ")}`);
    if (ids[0]) {
      try {
        const d = await T.call("GET", `/analytics/202405/shop_products/${ids[0]}/performance`, { query: { start_date_ge: start, end_date_lt: end, granularity: "ALL", currency: "USD" } });
        const j = JSON.stringify(d);
        for (let i = 0; i < Math.min(j.length, 4500); i += 900) say(`tiktok detail [${i / 900}]: ${j.slice(i, i + 900)}`);
      } catch (e) { say(`tiktok detail: ERRO ${e.message.slice(0, 300)}`); }
    }
  } catch (e) { say(`tiktok: ERRO ${e.message}`); }
})();
