"use strict";
/* 6 Dec 2026: what the new Orders API (v2026-01-01) says about one order's packages: carrier, tracking number,
   service, status. VALUE = the Amazon order id. Only PACKAGES is asked for: nothing about the buyer. maint.yml task
   amazon-packages. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const id = String(process.env.VALUE || "").trim();
  if (!/^\d{3}-\d{7}-\d{7}$/.test(id)) throw new Error("order id like 113-1234567-1234567");
  const M = require("../../functions/amazon")._internal;
  const r = await M.call("GET", `/orders/2026-01-01/orders/${id}`, { query: { includedData: "PACKAGES" } });
  say(`chaves: ${Object.keys(r || {}).join(", ")}`);
  const o = (r && (r.order || r.payload || r)) || {};
  say(`chaves do pedido: ${Object.keys(o).join(", ")}`);
  for (const p of o.packages || []) say(`pacote: ${JSON.stringify({ carrier: p.carrier, trackingNumber: p.trackingNumber, shippingService: p.shippingService, status: p.packageStatus, shipTime: p.shipTime })}`);
  if (!(o.packages || []).length) say("sem pacotes na resposta");
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
