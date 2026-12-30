"use strict";
/* 29 dez 2026: a Amazon já liberou a permissão das etiquetas? Pede só o PREÇO de uma etiqueta para o último pedido da
   Amazon. Não compra nada e não mostra nada do cliente. Só neste ramo. */
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
require("../../functions/deps").set({ db });
const say = (s) => console.log(`::warning title=permissao::${String(s).replace(/\n/g, " ").slice(0, 500)}`);
(async () => {
  const q = await db.collection("orders").where("source", "==", "amazon").get();
  const all = q.docs.map((d) => d.data()).filter((o) => (o.items || []).some((i) => i.amazon && i.amazon.itemId)).sort((a, b) => String(b.createdAt).localeCompare(String(a.createdAt)));
  say(`pedidos da Amazon: ${all.length}; último ${all[0] && all[0].number}`);
  const L = require("../../functions/labels")._internal, Z = require("../../functions/amazon-labels")._internal;
  const from = L.fromAddress(await L.settings());
  try {
    const A = require("../../functions/amazon")._internal;
    const r = await A.call("POST", "/shipping/v2/shipments/rates", { json: Z.ratesRequest(all[0], from, { length: 7, width: 5, height: 1 }, 4), headers: { "x-amzn-shipping-business-id": "AmazonShipping_US" } });
    const p = (r && r.payload) || {};
    say(`LIBERADA: ${(p.rates || []).length} preços, ${(p.ineligibleRates || []).length} indisponíveis`);
  } catch (e) { say(`${e.message === "AMAZON_NO_SHIPPING_ROLE" ? "AINDA SEM PERMISSÃO (403)" : `respondeu outra coisa: ${e.message}`}`); }
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
