"use strict";
/* 6 Dec 2026: the ASIN of every design magnet on Amazon (the children, not the collection parents), printed in the
   log as plain lines so they can be pasted into Amazon Ads ("Inserir lista"). Read only, nothing about customers.
   maint.yml task amazon-asins; VALUE "kits" for the kits and packs. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
const A = require("../../functions/amazon")._internal;
(async () => {
  const { sellerId, connected } = await A.status();
  if (!connected) throw new Error("Amazon não está conectada");
  // the plain search stops at 1,000 results, so ask by SKU, 20 at a time (the same SKUs the listings were sent with)
  const L = require("../../functions/amazon-listings")._internal;
  const skus = [];
  const all = require("../../functions/etsy-listings.json").listings;
  if (String(process.env.VALUE || "").trim() === "kits") {
    // 8 Dec 2026: the kits, photo, Personalize and business packs instead, for their own ad group in Amazon Ads
    const K = require("../../functions/amazon-kits")._internal;
    for (const l of all) {
      if (l.kind === "design") for (const b of K.bodies(l)) if (!b.parent) skus.push(b.sku);
      if (K.familyOf(l) && !K.OFF_AMAZON.has(l.id)) for (const b of K.setBodies(l)) if (!b.parent) skus.push(b.sku);
    }
  } else for (const l of all.filter((x) => x.kind === "design")) for (const r of L.rows(l)) skus.push(`${l.id}-${r.n}`);
  const out = new Map();
  let pages = 0;
  for (let i = 0; i < skus.length; i += 20) {
    const r = await A.call("GET", `/listings/2021-08-01/items/${encodeURIComponent(sellerId)}`, {
      query: { marketplaceIds: A.US, includedData: "summaries", identifiersType: "SKU", identifiers: skus.slice(i, i + 20), pageSize: 20 },
    });
    for (const it of r.items || []) { const s = (it.summaries || [])[0] || {}; if (s.asin) out.set(it.sku, s.asin); }
    pages++;
    await new Promise((res) => setTimeout(res, 250));
  }
  const missing = skus.filter((k) => !out.has(k));
  if (missing.length) say(`sem ASIN (${missing.length}): ${missing.slice(0, 60).join(", ")}`);
  const asins = [...out.values()];
  say(`${asins.length} ímãs com ASIN (${pages} páginas)`);
  console.log("ASINS-BEGIN");
  for (const a of asins) console.log(`ASIN ${a}`);
  console.log("ASINS-END");
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
