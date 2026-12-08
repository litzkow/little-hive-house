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
  // 8 Dec 2026: this month's spend per channel, as the Ads page counts it (for the owners' total)
  const month = new Date().toISOString().slice(0, 7), daily = {};
  (await db.collection("adsDaily").get()).docs.forEach((d) => { if (d.id.slice(0, 7) === month) daily[d.id] = d.data(); });
  const manual = (await db.collection("adsManual").get()).docs.map((d) => ({ id: d.id, ...d.data() }));
  const t = require("../../functions/ads").monthTotals(daily, manual, month);
  console.log("== month", month, JSON.stringify(t.spend), "total", t.total, "manual", JSON.stringify(manual.filter((m) => String(m.day || m.at || m.id).slice(0, 7) === month)));
  console.log("== adset", st.adsetId, st.adsetStatus, st.adsetDaily, "nextReel", JSON.stringify(st.nextReel || null));
})().catch((e) => { console.error(e.message); process.exit(1); });
