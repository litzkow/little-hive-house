"use strict";
/* Custos para planejar (só números da loja, nada de cliente): custo do ímã e da embalagem nas Configurações, os
   materiais e quanto cada um custa por unidade, e os ímãs de presente que já foram dados. maint.yml task costs-probe. */
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
const say = (s) => console.log(`::warning title=custos::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const st = (await db.collection("settings").doc("store").get()).data() || {};
  say(`config: ímã ${st.magnetUnitCost} · embalagem ${st.packagingCost} · etiqueta ${st.defaultLabelCost} · stripe ${st.stripePct}% + ${st.stripeFixed}`);
  const sup = (await db.collection("settings").doc("supplies").get()).data() || {};
  say(`materiais (config): ${JSON.stringify(sup).slice(0, 900)}`);
  const items = await db.collection("supplies").get().catch(() => null);
  if (items) items.forEach((d) => { const x = d.data(); say(`material ${d.id}: ${x.name || ""} · ${x.unitCost != null ? "$" + x.unitCost + "/un" : ""} · ${x.perMagnet != null ? x.perMagnet + "/ímã" : ""} · ${x.perOrder != null ? x.perOrder + "/pedido" : ""} · ${JSON.stringify(x).slice(0, 300)}`); });
  const orders = await db.collection("orders").where("status", "in", ["paid", "in_production", "shipped", "delivered"]).get();
  let n = 0, mags = 0, gifts = 0, totals = 0;
  orders.forEach((d) => { const o = d.data(); n++; totals += Number(o.pricing && o.pricing.total) || 0;
    mags += (o.items || []).reduce((t, it) => t + (it.kind === "design" ? Number(it.qty) || 1 : it.kind === "photos" ? (Number(it.packSize) || 0) * (Number(it.qty) || 1) : Number(it.magnets) || 0), 0);
    gifts += (Array.isArray(o.printExtras) ? o.printExtras : []).reduce((t, x) => t + (Number(x && x.qty) || 1), 0); });
  say(`pedidos pagos: ${n} · ímãs: ${mags} · média ${n ? (mags / n).toFixed(1) : 0} ímãs e $${n ? (totals / n).toFixed(2) : 0} por pedido · presentes registrados: ${gifts}`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
