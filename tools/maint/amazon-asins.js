"use strict";
/* 6 Dec 2026: the ASIN of every design magnet on Amazon (the children, not the collection parents), printed in the
   log as plain lines so they can be pasted into Amazon Ads ("Inserir lista"). Read only, nothing about customers.
   maint.yml task amazon-asins. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
const A = require("../../functions/amazon")._internal;
(async () => {
  const { sellerId, connected } = await A.status();
  if (!connected) throw new Error("Amazon não está conectada");
  const parents = new Set(require("../../functions/etsy-listings.json").listings.filter((l) => l.kind === "design").map((l) => l.id));
  const out = new Map();
  let token, pages = 0;
  do {
    const r = await A.call("GET", `/listings/2021-08-01/items/${encodeURIComponent(sellerId)}`, {
      query: { marketplaceIds: A.US, includedData: "summaries", pageSize: 20, pageToken: token },
    });
    for (const it of r.items || []) {
      const s = (it.summaries || [])[0] || {};
      if (!parents.has(it.sku) && s.asin) out.set(it.sku, s.asin);
    }
    token = r.pagination && r.pagination.nextToken;
    pages++;
    await new Promise((res) => setTimeout(res, 250));
  } while (token && pages < 400);
  const asins = [...out.values()];
  say(`${asins.length} ímãs com ASIN (${pages} páginas)`);
  console.log("ASINS-BEGIN");
  for (const a of asins) console.log(`ASIN ${a}`);
  console.log("ASINS-END");
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
