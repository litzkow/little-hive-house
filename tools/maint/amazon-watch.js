"use strict";
/* 8 Dec 2026: what the Amazon watch saw (amazon/watch): each listing Amazon blocked or removed and Amazon's words.
   Read only. maint.yml task amazon-watch. */
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
const say = (s) => console.log(String(s).replace(/\n/g, " ").slice(0, 2000));
(async () => {
  if (process.env.VALUE === "scan") {      // a check right now (the same as the one every 3 hours)
    require("../../functions/deps").set({ db });
    console.log(JSON.stringify(await require("../../functions/amazon-watch").scan()));
  }
  const d = (await db.collection("amazon").doc("watch").get()).data() || {};
  say(`checkedAt ${d.checkedAt} items ${d.items} problems ${Object.keys(d.problems || {}).length}`);
  for (const [sku, p] of Object.entries(d.problems || {})) for (const x of p.problems) say(`${sku} | ${x.code} | ${x.text}`);
})().catch((e) => { console.log(`ERRO ${e.message}`); process.exit(1); });
