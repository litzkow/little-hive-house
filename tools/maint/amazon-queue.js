"use strict";
/* 4 Dec 2026: puts every collection in the Amazon line (amazon/queue), like the Amazon page's buttons; the
   amazonQueue job (every 10 minutes) works through it. VALUE = check (default) or "check:<ids,…>". Nothing about
   customers. maint.yml task amazon-queue. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const [mode, ids] = String(process.env.VALUE || "check").trim().split(":");
  /* "update" (4 Dec 2026): sends again only collections already on sale, so a change to the listings (like each
     design's own search terms) reaches Amazon. Nothing new goes on sale: that stays the owners' tap. Collections with
     Amazon's review note are left alone, so the review isn't started again. */
  if (mode === "update") {
    const s = await require("../../functions/amazon-listings").status();
    const live = s.collections.filter((c) => ["live", "sent", "update"].includes(c.state) && !(c.issues || []).some((x) => /reviewing this listing/i.test(x.message || "")))
      .map((c) => c.id).filter((id) => !ids || ids.split(",").includes(id));
    const q = await require("../../functions/amazon-listings").enqueue("publish", live, "maint-update");
    say(`na fila para atualizar: ${q && q.total} coleções (${live.join(", ")})`);
    return;
  }
  /* "langs" (6 Dec 2026): sends the phrase collections again so their Spanish and Portuguese designs go on sale, which
     Thiago asked for ("só as coleções de frases"). Only those collections. */
  if (mode === "langs") {
    const ok = require("../../functions/amazon-listings")._internal.AMAZON.phraseCollections;
    const list = ids ? ids.split(",").filter((id) => ok.includes(id)) : ok;
    const q = await require("../../functions/amazon-listings").enqueue("publish", list, "maint-langs");
    say(`na fila para publicar as línguas: ${q && q.total} coleções (${list.join(", ")})`);
    return;
  }
  if (mode !== "check") throw new Error("only check or update from here: publishing is the owners' tap on the Amazon page");
  const q = await require("../../functions/amazon-listings").enqueue("check", ids ? ids.split(",") : null, "maint");
  say(`na fila: ${q && q.total} coleções para conferir`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
