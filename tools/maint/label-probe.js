"use strict";
/* 9 Dec 2026: why one order's label cost what it did, without customer data: the order's channel, what the customer paid
   for shipping, the state and the first 3 ZIP digits, and the USPS prices at each weight band and size. VALUE = order number.
   maint.yml task label-probe. Buys nothing. */
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
require("../../functions/deps").set({ db });
const say = (s) => console.log(`::warning title=label-probe::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const num = String(process.env.VALUE || "").trim();
  let q = await db.collection("orders").where("number", "==", num).limit(1).get();
  if (q.empty && /\d/.test(num)) q = await db.collection("orders").where("number", "==", Number(num.replace(/\D/g, ""))).limit(1).get();
  if (q.empty) return say(`${num}: não achei`);
  const o = q.docs[0].data(), a = (o.shipping && o.shipping.address) || {};
  const L = require("../../functions/labels"), I = L._internal;
  say(`${num}: canal ${o.source || "site"} · ${L.countMagnets(o)} ímãs · frete pago pelo cliente $${(o.pricing && o.pricing.shipping) ?? "?"} · total $${(o.pricing && o.pricing.total) ?? "?"} · destino ${a.state || "?"} ${String(a.postal_code || a.zip || "").slice(0, 3)}xx`);
  const lab = o.fulfillment && o.fulfillment.label;
  if (lab) say(`etiqueta: $${lab.amount ?? lab.cost ?? "?"} · ${lab.oz || "?"} oz · ${lab.service || ""}`);
  const s = await I.settings(), from = I.fromAddress(s), to = I.toAddress(o);
  const key = (process.env.SHIPPO_API_KEY || "").trim();
  const quote = async (p) => {
    const r = await fetch("https://api.goshippo.com/shipments/", { method: "POST", headers: { Authorization: `ShippoToken ${key}`, "Content-Type": "application/json" },
      body: JSON.stringify({ address_from: from, address_to: to, parcels: [p], async: false }) });
    const j = await r.json();
    return (j.rates || []).filter((x) => /usps/i.test(x.provider)).map((x) => `${x.servicelevel && x.servicelevel.token} $${x.amount} (zona ${x.zone || "?"})`).join(" | ");
  };
  for (const oz of [4, 8, 12, 15.99]) say(`envelope 7x5x1, ${oz} oz: ${await quote(I.parcel(s, oz, "envelope"))}`);
  for (const [l, w, h] of [[7, 5, 0.5], [6, 4, 0.5]]) say(`${l}x${w}x${h}, 8 oz: ${await quote({ length: String(l), width: String(w), height: String(h), distance_unit: "in", weight: "8", mass_unit: "oz" })}`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
