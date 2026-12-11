"use strict";
/* Muda a etiqueta padrão (settings/store defaultLabelCost): o valor que já vem preenchido ao enviar um pedido e que os
   relatórios e a Projeção usam quando um pedido não tem o custo da etiqueta. VALUE=6.20. DRY_RUN=1 só mostra. maint.yml task set-label-cost. */
const { Firestore } = require("@google-cloud/firestore");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house" });
const dry = process.env.DRY_RUN === "1";
const value = Number(process.env.VALUE);
(async () => {
  if (!Number.isFinite(value) || value < 3 || value > 15) throw new Error(`VALUE ${process.env.VALUE} fora de 3 a 15`);
  const ref = db.collection("settings").doc("store");
  const snap = await ref.get();
  const before = snap.exists ? snap.data().defaultLabelCost : undefined;
  if (!dry) await ref.set({ defaultLabelCost: Math.round(value * 100) / 100, updatedAt: new Date().toISOString() }, { merge: true });
  const after = dry ? before : (await ref.get()).data().defaultLabelCost;
  console.log(`::warning title=etiqueta padrão::${before === undefined ? "(não salvo)" : before} -> ${value}${dry ? " (dry run)" : ""} · salvo agora: ${after}`);
})().catch((e) => { console.log(`::error title=set-label-cost::${e.message}`); process.exit(1); });
