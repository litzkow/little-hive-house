"use strict";
/* 4 Dec 2026: where each collection is on Amazon (checked, sent, on sale) and the line, read only. Nothing about
   customers. maint.yml task amazon-status. */
const { Firestore } = require("@google-cloud/firestore");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
(async () => {
  const s = await require("../../functions/amazon-listings").status();
  say(`fila: ${s.queue ? `${s.queue.mode} ${s.queue.done}/${s.queue.total}` : "vazia"}`);
  const by = {};
  for (const c of s.collections) { const k = c.state || (c.checked ? `checked-${c.checked}` : "nada"); (by[k] = by[k] || []).push(c.id); }
  for (const [k, ids] of Object.entries(by)) say(`${k} (${ids.length}): ${ids.join(", ")}`);
  // quando cada coleção foi conferida (modo de teste) e quantos anúncios teriam erro (29 dez 2026)
  say(`conferidas: ${s.collections.filter((c) => c.checkedAt).map((c) => `${c.id} ${c.checkedAt.slice(5, 16)} ${c.bad || 0}`).join(" | ")}`);
  for (const c of s.collections) for (const x of c.issues || []) if (x.severity === "ERROR") say(`${c.id}: ${x.count}× ${x.message}`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
