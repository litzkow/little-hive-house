"use strict";
/* Does what "Comprei" does in Hive Admin › Materiais for one or more purchases: adds what was bought to the material,
   logs the purchase (the money put into the shop) and keeps the link to buy it again.
   VALUE = JSON list [{"id":"mailers-4","qty":100,"cost":47.98,"store":"Amazon","date":"2026-11-16","item":"...","link":"https://..."}]
   The same date + store + item is never logged twice. Run by .github/workflows/maint.yml (task supply-bought). */
const { Firestore } = require("@google-cloud/firestore");
const deps = require("../../functions/deps");
const S = require("../../functions/supplies");

const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
deps.set({ db });
const DRY = process.env.DRY_RUN === "1";
const ADMIN = { uid: "claude", token: { admin: true, email: "claude" } };

(async () => {
  let list = JSON.parse(process.env.VALUE || "[]");
  if (!Array.isArray(list)) list = [list];
  const v0 = await S.adminSupplies({ action: "list" }, ADMIN);
  for (const p of list) {
    if (p.undo) {   // a purchase that was cancelled: {"undo":true,"id","date","store","item"} takes the material and the purchase out
      const q = await db.collection("purchases").where("date", "==", p.date).get();
      const rows = q.docs.filter((d) => d.data().store === p.store && d.data().item === p.item && d.data().by === "claude");
      console.log(`${DRY ? "would take out" : "took out"} ${rows.length} purchase(s): ${p.item}`);
      if (DRY) continue;
      for (const d of rows) await S.adminSupplies({ action: "removePurchase", id: d.id }, ADMIN);
      if (p.id) await S.adminSupplies({ action: "remove", id: p.id }, ADMIN);
      continue;
    }
    let s = v0.supplies.find((x) => x.id === p.id);
    if (p.use) {   // how it's used from now on: {"id":"vinyl-stickers","use":{"per":"sticker_sheet","rate":1}}
      if (!s) throw new Error(`no material "${p.id}"`);
      console.log(`${DRY ? "would set" : "set"} "${s.name}": ${p.use.rate} per ${p.use.per} (was ${s.rate} per ${s.per})`);
      if (!DRY) await db.collection("supplies").doc(p.id).update({ per: p.use.per, rate: p.use.rate, since: new Date().toISOString(), qty: s.left, usedExtra: 0 });
      continue;
    }
    if (!s && p.new) {   // a material the shop didn't have: {"new":{"name","unit","per","rate","low","group"}}
      if (DRY) { console.log(`would create "${p.new.name}" with ${p.qty} ${p.new.unit} and log $${p.cost}`); continue; }
      await S.adminSupplies({ action: "list" }, ADMIN);
      await db.collection("supplies").doc(p.id).set({ after: "", note: "", link: p.link || "", rate: 1, low: 0, group: "Papelaria", ...p.new, id: p.id, qty: 0, since: new Date().toISOString(), usedExtra: 0, active: true, createdAt: new Date().toISOString() });
      s = p.new;
    }
    if (!s) throw new Error(`no material "${p.id}"`);
    const done = await db.collection("purchases").where("date", "==", p.date).get();
    if (done.docs.some((d) => d.data().store === p.store && d.data().item === p.item)) { console.log(`already logged: ${p.item}`); continue; }
    if (DRY) { console.log(`would add ${p.qty} ${s.unit} to "${s.name}" (now ≈${s.left}) and log $${p.cost}`); continue; }
    const v = await S.adminSupplies({ action: "bought", ...p }, ADMIN);
    const after = v.supplies.find((x) => x.id === p.id);
    console.log(`"${after.name}": ≈${after.left} ${after.unit}, link ${after.link ? "saved" : "none"}; logged $${p.cost}; total put in $${v.invested.total}`);
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
