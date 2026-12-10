"use strict";
/* Etsy: takes whole listings off sale (state "inactive"), without deleting them, or puts them back.
   VALUE "off:places,world" or "on:places". 9 Dec 2026: the older colored place magnets (functions/store-off.js).
   maint.yml task etsy-off. Prints no token. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=etsy-off::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const [mode, list] = String(process.env.VALUE || "").trim().split(":");
  if (!["off", "on"].includes(mode) || !list) throw new Error('VALUE "off:<ids>" ou "on:<ids>"');
  const E = require("../../functions/etsy")._internal;
  const db = require("../../functions/deps").db();
  const auth = await E.readAuth();
  const done = (await db.collection("etsy").doc("listings").get()).data() || {};
  for (const id of list.split(",").map((x) => x.trim()).filter(Boolean)) {
    const d = done[id];
    if (!d || !d.listingId) { say(`${id}: não está no Etsy`); continue; }
    try {
      const r = await E.call("PATCH", `/shops/${auth.shopId}/listings/${d.listingId}`, { form: { state: mode === "off" ? "inactive" : "active" } });
      await db.collection("etsy").doc("listings").set({ [id]: { ...d, state: r.state || (mode === "off" ? "inactive" : "active"), off: mode === "off", at: new Date().toISOString() } }, { merge: true });
      say(`${id}: ${r.state} (anúncio ${d.listingId})`);
    } catch (e) { say(`ERRO ${id}: ${e.message}`); }
  }
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
