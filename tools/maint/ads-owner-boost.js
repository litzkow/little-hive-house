"use strict";
/* Anúncios: impulsiona UM post escolhido pelos donos no chat (VALUE = id do post do Instagram), do mesmo jeito que o
   botão "Impulsionar" do Hive Admin, e mostra o que ficou no ar. Run by maint.yml (task ads-owner-boost). */
const { Firestore } = require("@google-cloud/firestore");
const { Storage } = require("@google-cloud/storage");
const PROJECT = process.env.PROJECT || "little-hive-house";
const deps = require("../../functions/deps");
const db = new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true });
deps.set({ db, bucket: new Storage({ projectId: PROJECT }).bucket(`${PROJECT}.firebasestorage.app`) });
const say = (s) => console.log(`::warning title=anuncios::${String(s).replace(/\n/g, " ").slice(0, 900)}`);
(async () => {
  const id = String(process.env.VALUE || "").replace(/\D/g, "");
  if (!id) throw new Error("VALUE = o id do post");
  const auth = { uid: "chat", token: { admin: true, email: "Thiago (pedido no chat)" } };
  const v = await require("../../functions/ads").adminAds({ action: "post", id, what: "boost" }, auth);
  const st = (await db.collection("ads").doc("state").get()).data() || {};
  Object.values(st.boosts || {}).filter((b) => b.status === "active").forEach((b) => say(`no ar: ${b.id} por ${b.by} · ${String(b.caption || "").slice(0, 80)}`));
  say(`orçamento por dia: ${st.adsetDaily} · ${st.adsetStatus} · teto ${v.cap} · gasto ${v.totals && v.totals.total}`);
})().catch((e) => { say(`erro: ${e.message}`); process.exit(1); });
