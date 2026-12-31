"use strict";
/* Etsy: which permissions the connection has, and the orders brought in now (functions/etsy-orders.js). */
process.env.SITE_URL = process.env.SITE_URL || "https://littlehivehouse.com";
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=etsy::${String(s).replace(/\n/g, " ").slice(0, 900)}`);
(async () => {
  const db = require("../../functions/deps").db();
  const a = (await db.collection("etsy").doc("auth").get()).data() || {};
  say(`conectado: ${!!a.refresh} · loja ${a.shopId || "?"} · permissões: ${a.scope || "?"}`);
  say(`rastreio para o Etsy: ${/transactions_w/.test(a.scope || "") ? "SIM" : "NÃO"}`);
  // 31 dez 2026: as categorias da papelaria (só leitura)
  const E = require("../../functions/etsy")._internal;
  const t = E.paperTaxonomy((await E.call("GET", "/seller-taxonomy/nodes")).results);
  say(`categorias de papel: ${Object.entries(t).map(([k, n]) => `${k} = ${n ? `${n.id} ${n.path}` : "NÃO ACHEI"}`).join(" | ")}`);
  const sp = (await E.call("GET", `/shops/${a.shopId}/shipping-profiles`)).results || [];
  say(`fretes: ${sp.map((p) => `${p.title}: ${(p.shipping_profile_destinations || []).map((d) => `${d.primary_cost.amount / d.primary_cost.divisor}+${d.secondary_cost.amount / d.secondary_cost.divisor}`).join("/")}`).join(" | ")}`);
  const r = await require("../../functions/etsy-orders").importOrders({ days: 30 });
  say(`pedidos: ${JSON.stringify(r)}`);
  // the last Etsy orders, without the buyer's data: number, status and what to make (the repo's logs are public)
  const last = await db.collection("orders").where("source", "==", "etsy").get();
  last.docs.map((d) => d.data()).sort((x, y) => String(y.createdAt).localeCompare(String(x.createdAt))).slice(0, 5).forEach((o) => {
    const its = (o.items || []).map((it) => `${it.kind}:${it.id || "-"}:"${String(it.title || "").slice(0, 60)}"×${it.qty || it.magnets || 1}${it.etsy && it.etsy.option ? ` [${it.etsy.option}]` : ""}`).join(" + ");
    say(`${o.number} · ${o.status} · ${String(o.createdAt).slice(0, 16)} · ${its}`);
  });
})().catch((e) => { say(`erro: ${e.message}`); process.exit(1); });
