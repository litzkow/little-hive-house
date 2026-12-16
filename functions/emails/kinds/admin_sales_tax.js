// Sent to MAIL_ADMIN on the 12th of each month by salestax.js: last month's Georgia Sales & Use Tax return.
// Written in Portuguese on purpose: it is a how-to for the owners, not a customer email.
"use strict";
const F = require("../format");
const Lay = require("../layout");

module.exports = function adminSalesTax(data, { L }) {
  const p = data.period || {};
  const s = data.summary || {};
  const label = F.line(p.label, 40) || "o mês passado";
  const due = F.line(p.dueLabel, 40) || "dia 20";
  const zero = !(Number(s.gaSales) > 0) && !(Number(s.gaTax) > 0);
  const money = (n) => F.money(n, "usd");

  const places = Array.isArray(s.places) ? s.places : [];
  const many = places.length > 1;
  const marketOrders = Number(s.marketOrders) || 0;
  const place = (c) => [F.line(c.city, 60), "GA", F.line(c.zip, 10)].filter(Boolean).join(" ");
  const countyOf = (c) => F.line(c.county, 40);
  const open = [
    { title: "Entre no Georgia Tax Center", body: "gtc.dor.ga.gov, login litzkow. O site manda um código por SMS." },
    { title: "Abra a declaração", body: `Na caixa Sales & Use Tax, toque em View Returns e depois em File Return, na linha do período de ${label}.` },
  ];
  const useTax = "Em Use Tax, responda No (só é Yes se compraram equipamento ou material de uso próprio sem imposto no recibo).";

  const steps = zero ? open.concat([
    { title: "Declare zero", body: `Em Sales Tax activity, responda No. ${useTax} Envie. Não há nada a pagar.` },
    { title: "Pronto", body: "Guarde o número de confirmação que aparece no final." },
  ]) : open.concat([
    { title: "Responda às perguntas", body: `Em Sales Tax activity, responda Yes. ${useTax} Em importar arquivo (XML or Excel), No. ${many ? "Marque também a caixa “sales/use for multiple jurisdictions”, se forem condados diferentes." : "Deixe as outras caixas sem marcar."} Toque em Next.` },
    ...places.map((c) => ({ title: countyOf(c) ? `Condado ${countyOf(c)}` : `Cliente de ${place(c)}`,
      body: `County Code: ${countyOf(c) || "o condado desse endereço (o link está no fim do e-mail)"}. Total Sales: ${money(c.sales)}. Exempt Sales: 0. Total Tax Collected: ${money(c.tax)}. O Total Tax Due que o site calcula deve dar perto de ${money(c.tax)}; se der bem diferente, o condado pode estar errado.` })),
    { title: "Envie", body: `Só entram as vendas para a Georgia: ${money(s.gaSales)}. As vendas para outros estados ficam de fora.${Number(s.gaRefundedTax) > 0 ? ` Atenção: houve reembolso no mês, com ${money(s.gaRefundedTax)} de imposto devolvido.` : ""} Confira, toque em Submit e depois em OK, e guarde o número de confirmação.` },
    { title: "Pague com a conta do banco", body: "Toque em Make a Payment e preencha o Routing Number e o Account Number. Não use Pay by Credit Card: o cartão cobra uma taxa de pelo menos $1." },
  ]);
  const lookups = zero ? [] : places.filter((c) => !countyOf(c));

  return {
    subject: zero ? `Sales tax de ${label}: declarar zerado até ${due}` : `Sales tax de ${label}: declarar ${money(s.gaTax)} até ${due}`,
    preheader: zero ? "Sem vendas na Georgia no mês: é só enviar a declaração com zero." : `${s.gaOrders || 0} pedido(s) na Georgia, ${money(s.gaTax)} de imposto cobrado dos clientes.`,
    audience: "admin",
    blocks: [
      Lay.hero({ eyebrow: "Sales & Use Tax · Georgia", title: `Declaração de ${label}`, lead: [`Prazo: ${due}. ${zero ? "Não houve vendas na Georgia, então a declaração vai zerada, mas precisa ser enviada para não ter multa." : "O imposto já foi pago pelos clientes do site no checkout: é só repassar."}`] }),
      Lay.facts([
        ["Vendas na Georgia (declarar)", money(s.gaSales)],
        ["Imposto da Georgia cobrado", money(s.gaTax)],
        ["Vendas para outros estados (não declarar)", money(s.otherSales)],
        ["Pedidos do site no mês", String(s.orders || 0)],
        ["Reembolsos no mês", money(s.refunds)],
        ...(marketOrders ? [["Etsy, Amazon e TikTok (não declarar)", `${marketOrders} ${marketOrders === 1 ? "pedido" : "pedidos"}`]] : []),
      ]),
      Lay.h2("Como declarar"),
      Lay.steps(steps),
      Lay.buttons([
        { href: "https://gtc.dor.ga.gov/", label: "Abrir o Georgia Tax Center", variant: "ink" },
        ...lookups.map((c) => ({ href: `https://www.google.com/search?q=${encodeURIComponent(`what county is ${place(c)}`)}`, label: `Ver o condado de ${place(c)}`, variant: "ghost" })),
        { href: `${L.adminHome}#reports`, label: "Reports no Hive Admin", variant: "ghost" },
      ]),
      Lay.p(["Uma venda conta no mês em que o cartão foi cobrado (em geral, quando o pedido foi enviado). Etsy, Amazon e TikTok cobram e pagam sozinhos o imposto das vendas delas, por isso esses pedidos não entram aqui."], { small: true, muted: true }),
    ],
  };
};
