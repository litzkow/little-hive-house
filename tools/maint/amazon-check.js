"use strict";
/* 4 Dec 2026: sends one collection's Amazon listings in VALIDATION_PREVIEW (Amazon checks them, nothing is created)
   and prints what Amazon would refuse, grouped. VALUE = the collection id (default: brasil). Nothing about customers.
   maint.yml task amazon-check. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const id = (process.env.VALUE || "brasil").trim();
  const r = await require("../../functions/amazon-listings").send(id, { preview: true });
  say(`${r.name}: ${r.sent} anúncios conferidos, ${r.bad} com erro · preço ${r.price}`);
  for (const x of r.issues) say(`${x.severity} ${x.count}× [${x.code}] ${x.message} (${x.attrs.join(", ")}) ex.: ${x.example}`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
