"use strict";
/* What the ads robot is doing (Instagram/Facebook): the boosted posts and the candidates, with captions and numbers.
   Only the shop's own public posts, no customer data. Run by maint.yml (task ads-state). */
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house" });
(async () => {
  const st = (await db.collection("ads").doc("state").get()).data() || {};
  const cap = (s) => String(s || "").replace(/\s+/g, " ").slice(0, 110);
  console.log("== boosts");
  Object.values(st.boosts || {}).sort((a, b) => String(b.startedAt).localeCompare(String(a.startedAt))).forEach((b) =>
    console.log(`${b.id} | ${b.status}${b.why ? "/" + b.why : ""} | by ${b.by} | ${String(b.startedAt).slice(0, 10)} | $${b.spend} clicks ${b.clicks} carts ${b.carts || 0} sales $${b.revenue || 0} | ${b.type} | ${b.permalink} | ${cap(b.caption)}`));
  console.log("== posts (robot order)");
  (st.posts || []).forEach((p, i) => console.log(`${i + 1}. ${p.id} | ${p.type} | score ${Math.round(p.score)} views ${p.views || 0} | ${String(p.at).slice(0, 10)} | never ${!!(st.never || {})[p.id]} | ${p.permalink} | ${cap(p.caption)}`));
  console.log("== never", Object.keys(st.never || {}).join(","));
  const cfg = (await db.collection("ads").doc("config").get()).data() || {};
  console.log("== config", JSON.stringify({ auto: cfg.auto, monthCap: cfg.monthCap, rules: cfg.rules, meta: cfg.channels && cfg.channels.meta }));
  console.log("== eligible", (st.posts || []).map((p) => `${p.id}:${p.eligible === false ? "NO " + (p.why || "") : "ok"}`).join(" "));
  const logs = (await db.collection("adsLog").orderBy("at", "desc").limit(25).get()).docs.map((d) => d.data());
  console.log("== log"); logs.forEach((l) => console.log(`${String(l.at).slice(0, 16)} ${l.channel} ${l.kind}: ${String(l.pt || "").slice(0, 160)}`));
  console.log("== adset", st.adsetId, st.adsetStatus, st.adsetDaily, "nextReel", JSON.stringify(st.nextReel || null));
  // the month as the Ads screen sees it: channels, spend and sales per channel, Etsy advice, what's allowed today
  try {
    const { Storage } = require("@google-cloud/storage");
    const deps = require("../../functions/deps");
    deps.set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }), bucket: new Storage({ projectId: process.env.PROJECT || "little-hive-house" }).bucket(`${process.env.PROJECT || "little-hive-house"}.firebasestorage.app`) });
    const v = await require("../../functions/ads").adminAds({ action: "view" }, { uid: "chat", token: { admin: true, email: "chat" } });
    console.log("== channels", JSON.stringify(v.config.channels));
    console.log("== month", v.month, "cap", v.cap, "planned today", v.planned, "plannedLeft", v.plannedLeft, "allowed", v.allowed);
    console.log("== totals", JSON.stringify(v.totals));
    console.log("== etsy advice", JSON.stringify(v.etsy.advice));
    console.log("== last30", JSON.stringify(v.last30));
  } catch (e) { console.log("== view error", e.message); }
})().catch((e) => { console.error(e.message); process.exit(1); });
