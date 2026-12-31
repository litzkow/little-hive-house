"use strict";
/* 6 Dec 2026: Amazon's check of the kit listings (VALIDATION_PREVIEW: nothing is created). VALUE = "check" (fall and
   places), "check:<ids,…>", "publish-hidden:<ids|all>" or "open:<ids|all>" (8 Dec 2026).
   Nothing about customers. maint.yml task amazon-kits. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon-kits::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  // 8 Dec 2026: "publish-hidden" creates them for real with no stock (the Amazon Custom boxes are set up next in
  // Seller Central), "open" sends them again with stock. ids "all" = every kit and every photo/Personalize/business set.
  // 31 Dec 2026, the paper line (amazon-paper.js): "paper-check|paper-hidden|paper-open:<families|all>"
  const pm = /^paper-(check|hidden|open):?(.*)$/.exec(String(process.env.VALUE || "").trim());
  if (pm) {
    const M = require("../../functions/amazon-paper"), all = require("../../functions/amazon-paper.json").families.map((f) => f.id);
    let bad = 0;
    for (const id of !pm[2] || pm[2] === "all" ? all : pm[2].split(",")) {
      const r = await M.send(id, pm[1]);
      if (r.issues.some((x) => x.severity === "ERROR")) bad++;
      say(`${id}: ${r.issues.length ? r.issues.map((x) => `${x.severity} ${x.count}× [${x.fields}] ${x.message}`).join(" | ") : "sem problemas"}`);
    }
    say(`${pm[0]}: ${bad} com erro`);
    return;
  }
  const [mode, ids] = String(process.env.VALUE || "check").trim().split(":");
  if (!["check", "publish-hidden", "open", "stock", "off"].includes(mode)) throw new Error("check, publish-hidden, open, stock or off");
  const K = require("../../functions/amazon-kits");
  // "stock:<sku,…>" (8 Dec 2026): stock for single SKUs only, the ones Amazon Custom's models are made on (Amazon won't
  // add a personalization box to an offer that can't be bought)
  // "off:<sku,…>" (8 Dec 2026): stock 0, so the offer stops selling; the listing itself stays (nothing deleted)
  if (mode === "stock" || mode === "off") {
    const A = require("../../functions/amazon")._internal, L = require("../../functions/amazon-listings")._internal;
    const st = await A.status();
    for (const sku of String(ids || "").split(",").map((x) => x.trim()).filter(Boolean)) {
      const r = await A.call("PATCH", `/listings/2021-08-01/items/${encodeURIComponent(st.sellerId)}/${encodeURIComponent(sku)}`, {
        query: { marketplaceIds: A.US, includedData: "issues" },
        json: { productType: L.AMAZON.productType, patches: [{ op: "replace", path: "/attributes/fulfillment_availability",
          value: [{ fulfillment_channel_code: "DEFAULT", quantity: mode === "off" ? 0 : L.AMAZON.stock, lead_time_to_ship_max_days: /^set-biz-/.test(sku) ? 5 : 3 }] }] },
      });
      const errs = ((r && r.issues) || []).filter((x) => x.severity === "ERROR");
      say(`${sku}: ${r && r.status} ${errs.length ? errs.map((x) => x.message).join(" | ") : mode === "off" ? "estoque zerado" : "estoque liberado"}`);
      await new Promise((res) => setTimeout(res, 300));
    }
    return;
  }
  const all = () => [...require("../../functions/etsy-listings.json").listings.filter((l) => l.kind === "design").map((l) => l.id),
    ...K._internal.SETS_LISTINGS().map((l) => l.id)];
  const list = ids === "all" ? all() : ids ? ids.split(",") : ["fall", "places"];
  let bad = 0;
  // every main picture drawn and kept first: drawn on Amazon's request it took too long (8 Dec 2026)
  const warm = async (id) => {
    const l = require("../../functions/etsy-listings.json").listings.find((x) => x.id === id);
    const bodies = K._internal.familyOf(l) ? K._internal.setBodies(l) : K._internal.bodies(l);
    for (const it of bodies) {
      const imgs = JSON.stringify(it.body).match(/https:[^"]*amazonImage\?[^"]*/g) || [];
      for (const u of new Set(imgs)) {
        for (let t = 0; t < 3; t++) {
          const r = await fetch(u.replace(/\\u0026/g, "&"), { signal: AbortSignal.timeout(90000) }).catch((e) => ({ ok: false, status: e.message }));
          if (r.ok) break;
          if (t === 2) say(`${id}: foto não ficou pronta (${r.status}) ${u}`);
        }
      }
    }
  };
  for (const id of list) {
    if (mode !== "check") await warm(id);
    const r = await K.send(id, { preview: mode === "check", hidden: mode === "publish-hidden" });
    if (r.issues.some((x) => x.severity === "ERROR")) bad++;
    say(`${id}: ${r.issues.length ? r.issues.map((x) => `${x.severity} ${x.count}× ${x.message}`).join(" | ") : "sem problemas"}`);
  }
  say(`${mode}: ${list.length} famílias, ${bad} com erro`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
