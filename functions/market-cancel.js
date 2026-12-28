"use strict";
/* An order canceled on a sales channel (Amazon, Etsy, TikTok Shop) before it shipped is canceled in Hive Admin too, once
   (28 Dec 2026). The shop never keeps that money (Amazon only charges when it ships; Etsy and TikTok give it back), so the
   payment becomes "released": that keeps the order out of the sales, the profit and the materials used.
   An order that never came in here, or already shipped, is left alone. */
const { nowIso } = require("./config");
const deps = require("./deps");
const O = require("./orders");

/** ref = the order's doc; source = "amazon" | "etsy" | "tiktok"; status = what the channel calls it. true when it was canceled now. */
async function cancelHere(ref, source, status) {
  return deps.db().runTransaction(async (tx) => {
    const snap = await tx.get(ref);
    const o = snap.exists ? snap.data() : null;
    if (!o || (o.status !== "paid" && o.status !== "in_production")) return false;
    const at = nowIso();
    tx.update(ref, { status: "canceled", [`${source}.status`]: status, updatedAt: at,
      payment: { ...(o.payment || {}), state: "released", capturedAt: null, releasedAt: at },
      timeline: (o.timeline || []).concat([{ at, status: "canceled", text: O.TIMELINE_TEXT.canceled }]) });
    return true;
  });
}

module.exports = { cancelHere };
