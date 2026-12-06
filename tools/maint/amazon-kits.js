"use strict";
/* 6 Dec 2026: Amazon's check of the kit listings (VALIDATION_PREVIEW: nothing is created). VALUE = "check" (fall and
   places) or "check:<ids,…>". Publishing waits for the owners' OK of the prices (amazon-kits.js KIT.approved).
   Nothing about customers. maint.yml task amazon-kits. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon-kits::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const [mode, ids] = String(process.env.VALUE || "check").trim().split(":");
  if (mode !== "check") throw new Error("only check from here");
  const list = ids ? ids.split(",") : ["fall", "places"];
  for (const id of list) {
    const r = await require("../../functions/amazon-kits").send(id, { preview: true });
    say(`${id}: ${r.issues.length ? r.issues.map((x) => `${x.severity} ${x.count}× ${x.message}`).join(" | ") : "sem problemas"}`);
  }
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
