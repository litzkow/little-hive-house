"use strict";
/* 5 Dec 2026: puxa agora os pedidos pagos da Amazon para o Hive Admin (o mesmo que a rotina de 15 em 15 minutos) e
   mostra o que a Amazon respondeu: quantos pedidos, o status de cada um e o que entrou. Nada de dados do comprador.
   maint.yml task amazon-orders-now. */
const { Firestore } = require("@google-cloud/firestore");
const PROJECT = process.env.PROJECT || "little-hive-house";
const db = new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true });
require("../../functions/deps").set({ db });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const A = require("../../functions/amazon")._internal;
  const st = await A.status();
  say(`conectado: ${!!st.connected}`);
  const after = new Date(Date.now() - 10 * 864e5).toISOString();
  const d = await A.call("GET", "/orders/v0/orders", { query: { MarketplaceIds: A.US, CreatedAfter: after } });
  for (const o of ((d && d.payload) || {}).Orders || []) say(`pedido ${o.AmazonOrderId} · ${o.OrderStatus} · ${o.PurchaseDate} · ${o.FulfillmentChannel} · ${o.NumberOfItemsUnshipped} sem envio`);
  const r = await require("../../functions/amazon-orders").importOrders();
  say(`importação: ${JSON.stringify(r)}`);
  const got = await db.collection("orders").where("source", "==", "amazon").limit(5).get().catch(() => null);
  if (got) got.forEach((x) => say(`no Hive Admin: ${x.id} · nº ${x.data().number} · ${x.data().status}`));
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
