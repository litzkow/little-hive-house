"use strict";
/* 3 Dec 2026: the ads running now opened the home page. Each one whose post shows something with its own page (photo
   magnets, a collection, businesses...) gets a new ad that opens that page, and the old ad is paused. Same post, same
   place in the rotation (its start day stays). Run once by maint.yml (task ads-relink). */
const { Firestore } = require("@google-cloud/firestore");
const PROJECT = process.env.PROJECT || "little-hive-house";
const deps = require("../../functions/deps");
const db = new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true });
deps.set({ db });
const A = require("../../functions/ads");
const { graph, boost, pageFor } = A._internal;
(async () => {
  const meta = ((await db.collection("ads").doc("auth").get()).data() || {}).meta;
  const sref = db.collection("ads").doc("state");
  const state = (await sref.get()).data() || {};
  for (const b of Object.values(state.boosts || {})) {
    if (b.status !== "active" || !b.shared || b.landing) continue;
    const page = pageFor(b.caption);
    if (!page) { console.log(`${b.id}: stays on the home page (${String(b.caption).slice(0, 40)})`); continue; }
    const made = await boost(meta, state, { id: b.id, caption: b.caption }, state.adsetDaily || 1);
    await graph(meta, "POST", b.adId, { status: "PAUSED" });
    console.log(`${b.id}: new ad ${made.adId} opens ${page} (old ad ${b.adId} paused)`);
    Object.assign(b, { adId: made.adId, creativeId: made.creativeId, landing: page, oldAds: (b.oldAds || []).concat([b.adId]) });
  }
  await sref.set(state);
})().catch((e) => { console.error(e.message); process.exit(1); });
