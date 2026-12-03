"use strict";
/* Opens "add more magnets" on one waiting order (functions/addon.js), at the prices of when it was placed.
   WHO = the order number (LHH-1023) or a piece of the customer's first name or email (only orders still "Order
   received" with the card held are looked at). Prints order numbers only, never customer data (the logs are public).
   DAYS = how long the offer stays open (default 7). Run by .github/workflows/maint.yml (task addon-allow). */
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house" });
(async () => {
  // WHO may end in "|days" (LHH-1023|30): how long it stays open
  const [whoRaw, daysRaw] = String(process.env.WHO || "").split("|");
  const who = whoRaw.trim();
  const days = Math.min(30, Math.max(1, Number(daysRaw) || Number(process.env.DAYS) || 7));
  if (!who) throw new Error("WHO is empty");
  let docs = [];
  if (/^LHH-?\d+$/i.test(who)) {
    const n = "LHH-" + who.replace(/\D/g, "");
    docs = (await db.collection("orders").where("number", "==", n).limit(1).get()).docs;
  } else {
    const q = await db.collection("orders").where("status", "==", "paid").get();
    const k = who.toLowerCase();
    docs = q.docs.filter((d) => { const o = d.data(); return `${o.name || ""} ${o.email || ""}`.toLowerCase().includes(k); });
  }
  docs = docs.filter((d) => { const o = d.data(); return o.status === "paid" && o.payment && ["authorized", "captured"].includes(o.payment.state) && o.stripe && o.stripe.paymentIntent; });
  if (docs.length !== 1) {
    console.log(`Found ${docs.length} waiting orders: ${docs.map((d) => d.data().number).join(", ") || "none"}. Use the order number.`);
    process.exit(1);
  }
  const d = docs[0], o = d.data();
  const at = new Date().toISOString();
  const priceAt = (o.addOn && o.addOn.priceAt) || o.paidAt || o.createdAt;
  console.log(`${o.number}: payment ${o.payment.state}${o.payment.captureBefore ? `, card hold ends ${o.payment.captureBefore}` : ""}; was open until ${(o.addOn && o.addOn.until) || "-"}`);
  const addOn = { ...(o.addOn || {}), allowed: true, priceAt, until: new Date(Date.now() + days * 86400000).toISOString(), by: "maint", at };
  await d.ref.update({ addOn, updatedAt: at, adminNotes: (o.adminNotes || []).concat([{ at, by: "maint", text: `The customer can add magnets to this order until ${addOn.until.slice(0, 10)}, at the prices of ${String(priceAt).slice(0, 10)}.` }]) });
  console.log(`${o.number}: adding magnets is open until ${addOn.until.slice(0, 10)}, prices of ${String(priceAt).slice(0, 10)}.`);
})().catch((e) => { console.error(e.message); process.exit(1); });
