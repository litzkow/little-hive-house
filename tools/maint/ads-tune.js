"use strict";
/* 3 Dec 2026, the owners' ads strategy: up to 3 posts at a time, in turns (rotateDays), never all on one post; the
   packing Reel out (it doesn't show the magnets). Then one robot run, so it changes now and not only tomorrow morning. */
const { Firestore } = require("@google-cloud/firestore");
const { Storage } = require("@google-cloud/storage");
const PROJECT = process.env.PROJECT || "little-hive-house";
const deps = require("../../functions/deps");
const db = new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true });
deps.set({ db, bucket: new Storage({ projectId: PROJECT }).bucket(`${PROJECT}.firebasestorage.app`) });
const NEVER = (process.env.NEVER || "").split(",").map((s) => s.trim()).filter(Boolean);
(async () => {
  const cref = db.collection("ads").doc("config");
  const cfg = (await cref.get()).data() || {};
  await cref.set({ rules: { ...(cfg.rules || {}), maxPosts: 3, rotateDays: 4 } }, { merge: true });
  const sref = db.collection("ads").doc("state");
  const st = (await sref.get()).data() || {};
  st.never = st.never || {};
  NEVER.forEach((id) => { st.never[id] = true; });
  await sref.set({ never: st.never }, { merge: true });
  await db.collection("adsLog").add({ at: new Date().toISOString(), channel: "meta", kind: "rules",
    pt: "Nova estratégia: até 3 posts ao mesmo tempo, em rodízio de 4 dias, alternando os assuntos; posts de datas que passaram e o Reel da embalagem ficam fora.",
    en: "New strategy: up to 3 posts at a time, rotating every 4 days across subjects; past-date posts and the packing Reel stay out." });
  const r = await require("../../functions/ads").run({ by: "robot" });
  console.log("did:", JSON.stringify(r.did || r, null, 1).slice(0, 2000));
  const after = (await sref.get()).data() || {};
  Object.values(after.boosts || {}).filter((b) => b.status === "active").forEach((b) => console.log(`ACTIVE ${b.id} ${String(b.caption || "").slice(0, 80)}`));
})().catch((e) => { console.error(e.message); process.exit(1); });
