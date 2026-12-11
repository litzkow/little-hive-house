"use strict";
/* Para onde foi o dinheiro: o mesmo cálculo da tela Relatórios (admin/reports.js), aberto em partes, e cada pedido
   com o que sobrou dele. Só leitura, sem nome nem email de cliente. maint.yml task profit-probe. */
const { Firestore } = require("@google-cloud/firestore");
const R = require("../../admin/reports.js");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
const say = (s) => console.log(`::warning title=lucro::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
const $ = (v) => "$" + (Math.round(v * 100) / 100).toFixed(2);
(async () => {
  const st = (await db.collection("settings").doc("store").get()).data() || {};
  const s = R.settingsWithDefaults(st);
  const orders = [];
  (await db.collection("orders").get()).forEach((d) => orders.push(Object.assign({ id: d.id }, d.data())));
  const m = R.summarize(orders, s, { from: 0, to: Date.now() + 1 }, { months: 1200 });
  say(`total: vendas líquidas ${$(m.netSales)} (frete cobrado ${$(m.shippingCharged)}, descontos ${$(m.discounts)}, reembolsos ${$(m.refunds)}) · ` +
      `ímãs+embalagem ${$(m.productCosts)} · etiquetas ${$(m.labels)} · taxas Stripe/plataforma ${$(m.stripeFees + m.stripeTaxFees)} · ` +
      `fixos ${$(m.fixedCosts)} · anúncios ${$(m.adSpend)} · custos ${$(m.costs)} · lucro ${$(m.profit)} · pedidos ${m.orders} · ímãs ${m.magnets}`);
  const byMonth = {};
  Object.keys(s.adSpendByDay).forEach((k) => { byMonth[k.slice(0, 7)] = (byMonth[k.slice(0, 7)] || 0) + s.adSpendByDay[k]; });
  say(`anúncios por mês: ${Object.keys(byMonth).sort().map((k) => k + " " + $(byMonth[k])).join(" · ")}`);
  say(`config: ímã ${s.magnetUnitCost} · embalagem ${s.packagingCost} · etiqueta padrão ${s.defaultLabelCost} · fixos/mês ${s.monthlyFixedCosts} · investimento ${s.startupInvestment} + compras ${s.purchasesTotal}`);
  orders.filter(R.isSale).sort((a, b) => R.orderDate(a) - R.orderDate(b)).forEach((o) => {
    const p = R.pricing(o), mags = R.magnetsOf(o), fee = R.stripeFee(o, s), lab = R.labelCost(o, s);
    const goods = mags * s.magnetUnitCost + s.packagingCost, net = p.total - p.tax - R.refundedTotal(o);
    const kinds = (o.items || []).map((it) => it.kind + (it.packSize ? it.packSize : "") + "x" + (it.qty == null ? 1 : it.qty)).join("+");
    say(`${new Date(R.orderDate(o)).toISOString().slice(0, 10)} ${o.source || "site"} ${o.number || ""} · ${kinds} · ${mags} ímãs · pagou ${$(net)} ` +
        `(frete ${$(p.shipping)}, desc ${$(p.discounts)}) · ímãs+emb ${$(goods)} · etiqueta ${$(lab.amount)}${lab.estimated ? "*" : ""} · taxa ${$(fee.amount)}${fee.estimated ? "*" : ""} · sobra ${$(net - goods - lab.amount - fee.amount)}`);
  });
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
