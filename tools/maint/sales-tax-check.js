"use strict";
/* Sales tax da Geórgia: o que o lembrete do dia 12 vai dizer, sem mandar e-mail nem notificação. Só leitura.
   VALUE = AAAA-MM (o mês da declaração; vazio = o mês passado). Não mostra nome, e-mail, endereço nem o número do pedido.
   maint.yml task sales-tax-check. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const st = require("../../functions/salestax");
const say = (s) => console.log(`::warning title=sales tax::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const v = /^(\d{4})-(\d{2})$/.exec((process.env.VALUE || "").trim());
  const now = v ? Date.UTC(+v[1], +v[2], 12, 14) : Date.now();   // the 12th of the month after it
  const { period, summary: s } = await st.monthSummary(now);
  say(`${period.label}, prazo ${period.dueLabel}: ${s.orders} pedido(s) do site, Georgia ${s.gaOrders} · vendas ${s.gaSales} · imposto ${s.gaTax} · outros estados ${s.otherSales}`);
  say(`condados: ${s.counties.map((c) => `${c.code || "?"} ${c.name || "não achado"} vendas ${c.sales} imposto ${c.tax}`).join(" · ") || "nenhum"}`);
  say(`lojas que pagam o próprio imposto: ${s.marketOrders} pedido(s), ${s.marketSales}`);
  if (process.env.SHAPE) for (const x of await st.taxShapes(now)) say(`formato: ${x}`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
