"use strict";
/* One run of the ads robot now (instead of waiting for the morning), then what is on the air and for whom.
   Only the shop's own posts. Run by maint.yml (task ads-run). */
const { Firestore } = require("@google-cloud/firestore");
const { Storage } = require("@google-cloud/storage");
const PROJECT = process.env.PROJECT || "little-hive-house";
const deps = require("../../functions/deps");
const db = new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true });
deps.set({ db, bucket: new Storage({ projectId: PROJECT }).bucket(`${PROJECT}.firebasestorage.app`) });
(async () => {
  const r = await require("../../functions/ads").run({ by: "robot" });
  console.log("did:", JSON.stringify(r.did || r, null, 1).slice(0, 2000));
  const after = (await db.collection("ads").doc("state").get()).data() || {};
  Object.values(after.boosts || {}).filter((b) => b.status === "active").forEach((b) => console.log(`ACTIVE ${b.id} ${b.landing || ""} ${String(b.caption || "").slice(0, 70)}`));
  console.log("AUDIENCE", (after.audience || []).join(","), "| budget/day", after.adsetDaily, after.adsetStatus);
})().catch((e) => { console.error(e.message); process.exit(1); });
