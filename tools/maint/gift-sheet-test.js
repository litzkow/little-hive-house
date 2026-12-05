"use strict";
/* Folha de teste dos ímãs de presente (sem cliente nenhum): um pedido de mentira com 2 designs da loja e os presentes
   que um pedido de 25 ímãs ganharia, desenhada como a folha de verdade, em /tmp/gift-test.pdf (maint.yml guarda 1 dia).
   Também conta os pedidos abertos que vão ganhar presentes quando a folha deles for feita. maint.yml task gift-sheet-test. */
const fs = require("fs");
const say = (s) => console.log(`::warning title=presentes::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const G = require("../../functions/gifts");
  const P = require("../../functions/printsheet");
  const gifts = G.pick(G.giftCount(25, G.RULE), [], `teste-${Date.now()}`);
  const order = { number: "TESTE-PRESENTES", status: "paid", paidAt: new Date().toISOString(),
    items: [{ kind: "design", id: "places/new-york", collection: "places", title: "New York", qty: 2 }], printGifts: gifts };
  const out = await P.buildPrintSheetDetailed("teste", order, { cut: 2.45, image: 2.02, visible: 1.9, enhance: false });
  fs.writeFileSync("/tmp/gift-test.pdf", out.pdf);
  say(`folha de teste: ${out.tiles} peças em ${out.pages} folha(s) · presentes: ${gifts.map((g) => g.title).join(" | ")} · avisos: ${(out.warnings || []).join(" / ").slice(0, 400) || "nenhum"}`);
  const { Firestore } = require("@google-cloud/firestore");
  const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
  const q = await db.collection("orders").where("status", "in", ["paid", "in_production"]).get();
  const list = q.docs.map((d) => { const o = d.data(); return `${o.number || d.id} (${o.source || "site"}, ${P.magnetCount(o)} ímãs, presentes ${Array.isArray(o.printGifts) ? o.printGifts.length : "ainda não escolhidos"})`; });
  say(`pedidos abertos: ${list.length} · ${list.join(" · ").slice(0, 900)}`);
})().catch((e) => { say(`ERRO ${e.stack || e.message}`); process.exit(1); });
