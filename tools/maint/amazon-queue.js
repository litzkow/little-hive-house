"use strict";
/* 4 Dec 2026: puts every collection in the Amazon line (amazon/queue), like the Amazon page's buttons; the
   amazonQueue job (every 10 minutes) works through it. VALUE = check (default) or "check:<ids,…>". Nothing about
   customers. maint.yml task amazon-queue. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const [mode, ids] = String(process.env.VALUE || "check").trim().split(":");
  if (mode !== "check") throw new Error("only check from here: publishing is the owners' tap on the Amazon page");
  const q = await require("../../functions/amazon-listings").enqueue("check", ids ? ids.split(",") : null, "maint");
  say(`na fila: ${q && q.total} coleções para conferir`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
