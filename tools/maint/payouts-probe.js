"use strict";
/* 24 Dec 2026: o que cada loja já depositou e o que ainda segura (Etsy, Amazon, TikTok Shop) ao lado dos pedidos.
   Só leitura. O repositório é público: o resultado sai criptografado nos avisos com a chave pública dada em VALUE
   (PEM em base64) e nada de dinheiro ou de cliente vai para o registro. maint.yml task payouts-probe. */
const crypto = require("crypto");
process.env.SITE_URL = process.env.SITE_URL || "https://littlehivehouse.com";
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
require("../../functions/deps").set({ db });
const R = require("../../admin/reports.js");
const out = {};
const step = async (name, fn) => { try { out[name] = await fn(); console.log(`${name}: ok`); } catch (e) { out[name] = { error: String(e.message).slice(0, 400) }; console.log(`${name}: não deu`); } };
(async () => {
  const pub = crypto.createPublicKey(Buffer.from(process.env.VALUE || "", "base64").toString());
  const s = R.settingsWithDefaults((await db.collection("settings").doc("store").get()).data() || {});
  const orders = [];
  (await db.collection("orders").get()).forEach((d) => orders.push({ id: d.id, ...d.data() }));
  const sales = orders.filter(R.isSale);
  const { adSpendByDay, ...m } = { ...R.summarize(orders, s, { from: 0, to: Date.now() + 1 }, { months: 1200 }) };
  out.summary = m;
  out.orders = sales.map((o) => ({ id: o.id, number: o.number, source: o.source || "site", status: o.status, paidAt: o.paidAt, payment: o.payment, stripe: o.stripe && { fee: o.stripe.fee, pi: o.stripe.paymentIntentId },
    pricing: R.pricing(o), buyerPaid: o.pricing && o.pricing.buyerPaid, magnets: R.magnetsOf(o), fee: R.stripeFee(o, s), label: R.labelCost(o, s), refunded: R.refundedTotal(o),
    shippedAt: o.fulfillment && o.fulfillment.shippedAt, deliveredAt: o.fulfillment && o.fulfillment.deliveredAt, etsy: o.etsy && o.etsy.receiptId, tt: o.tiktok && o.tiktok.orderId, amz: o.amazon && o.amazon.orderId }));
  await step("quadro", () => require("../../functions/payouts").read());   // o que o quadro "Da venda até a sua conta" mostra
  out.flow = R.moneyFlow(orders, s, out.quadro);
  const E = require("../../functions/etsy")._internal, A = require("../../functions/amazon")._internal, T = require("../../functions/tiktok")._internal;
  const shop = ((await E.readAuth()) || {}).shopId;
  const now = Math.floor(Date.now() / 1000);
  await step("etsyLedger", async () => {
    const all = [];
    for (let k = 0; k < 3; k++) for (let off = 0; off < 1000; off += 100) {
      const j = await E.call("GET", `/shops/${shop}/payment-account/ledger-entries?min_created=${now - (k + 1) * 30 * 86400}&max_created=${now - k * 30 * 86400}&limit=100&offset=${off}`);
      all.push(...(j.results || [])); if ((j.results || []).length < 100) break;
    }
    return all.map((x) => ({ at: x.created_timestamp || x.create_date, amount: x.amount, balance: x.balance, d: x.description, type: x.reference_type, ref: x.reference_id }));
  });
  for (const o of sales.filter((x) => x.source === "etsy")) await step("etsyPay-" + o.number, async () => {
    const j = await E.call("GET", `/shops/${shop}/receipts/${o.etsy.receiptId}/payments`);
    return (j.results || []).map((p) => ({ gross: p.amount_gross, fees: p.amount_fees, net: p.amount_net, status: p.status, posted: p.posted_gross }));
  });
  const after = new Date(Date.now() - 60 * 864e5).toISOString();
  await step("amzGroups", async () => (await A.call("GET", "/finances/v0/financialEventGroups", { query: { FinancialEventGroupStartedAfter: after } })).payload);
  await step("amzTx", async () => ((await A.call("GET", "/finances/2024-06-19/transactions", { query: { postedAfter: after, marketplaceId: A.US } })).payload));
  await step("amzOrders", async () => ((((await A.call("GET", "/orders/v0/orders", { query: { MarketplaceIds: A.US, CreatedAfter: after } })) || {}).payload || {}).Orders || []).map((o) => ({ id: o.AmazonOrderId, st: o.OrderStatus, at: o.PurchaseDate, total: o.OrderTotal, ship: o.LatestShipDate, del: o.LatestDeliveryDate })));
  await step("ttStatements", () => T.call("GET", "/finance/202309/statements", { query: { sort_field: "statement_time", page_size: 50 } }));
  await step("ttPayments", () => T.call("GET", "/finance/202309/payments", { query: { sort_field: "create_time", page_size: 50 } }));
  await step("ttUnsettled", () => T.call("GET", "/finance/202507/orders/unsettled", { query: { sort_field: "order_create_time", page_size: 50 } }));
  await step("ttScopes", async () => ((await T.readAuth()) || {}).scopes);
  for (const o of sales.filter((x) => x.source === "tiktok")) {
    await step("ttOrder-" + o.number, async () => ((await T.call("GET", "/order/202309/orders", { query: { ids: o.tiktok.orderId } })).orders || []).map((t) => ({ st: t.status, pay: t.payment, delivered: t.delivery_time })));
    await step("ttTx-" + o.number, () => T.call("GET", `/finance/202501/orders/${o.tiktok.orderId}/statement_transactions`));
  }
  const key = crypto.randomBytes(32), iv = crypto.randomBytes(12), c = crypto.createCipheriv("aes-256-gcm", key, iv);
  const body = Buffer.concat([c.update(require("zlib").gzipSync(JSON.stringify(out))), c.final()]);
  const box = JSON.stringify({ k: crypto.publicEncrypt(pub, key).toString("base64"), iv: iv.toString("base64"), t: c.getAuthTag().toString("base64"), b: body.toString("base64") });
  const parts = box.match(/[^]{1,3800}/g);
  if (parts.length > 20) throw new Error(`resultado grande demais (${parts.length} partes)`);
  parts.forEach((x, n) => console.log(`::${n < 10 ? "warning" : "notice"} title=depositos::${String(n).padStart(2, "0")}|${x}`));
})().catch((e) => { console.log(`::error::${e.message}`); process.exit(1); });
