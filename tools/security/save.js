"use strict";
/* Puts the result of the scans in the Hive Admin (securityScans/{code|deps|site}, read by functions/security.js), and one
   line per run in securityScanLog (kept 400 days: the evidence). A problem keeps the day it was first seen.
   Usage: node tools/security/save.js result.json   (signed in to Google Cloud; needs @google-cloud/firestore) */
const DAY = 864e5;

/** Pure: today's document, with the first day of the problems that were already there. */
function merge(prev, cur, at) {
  const first = new Map(((prev && prev.findings) || []).map((f) => [f.id, f.firstSeen || prev.at]));
  return { at, counts: cur.counts, findings: cur.findings.map((f) => ({ ...f, firstSeen: first.get(f.id) || at })) };
}
async function save(db, result, at, run) {
  for (const [kind, cur] of Object.entries(result)) {
    const ref = db.collection("securityScans").doc(kind), snap = await ref.get();
    const prev = snap.exists ? snap.data() : null, doc = merge(prev, cur, at);
    const still = new Set(doc.findings.map((f) => f.id));
    await ref.set(doc);
    await db.collection("securityScanLog").add({ kind, at, run, counts: doc.counts, open: doc.findings.map((f) => f.id).slice(0, 200), fixed: ((prev && prev.findings) || []).map((f) => f.id).filter((x) => !still.has(x)), expireAt: new Date(Date.parse(at) + 400 * DAY) });
    console.log(`${kind}: saved, ${doc.findings.length} serious open`);
  }
}
if (require.main === module) {
  const { Firestore } = require("@google-cloud/firestore");
  const result = JSON.parse(require("fs").readFileSync(process.argv[2], "utf8"));
  save(new Firestore({ projectId: process.env.PROJECT }), result, new Date().toISOString(), process.env.GITHUB_RUN_ID || "").catch((e) => { console.error(e.message); process.exit(1); });
}
module.exports = { merge, save };
