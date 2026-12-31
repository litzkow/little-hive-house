"use strict";
/* Pedidos abertos numa folha só (31 dez 2026), pelo GitHub (tarefa print-together). VALUE vazio = só lista os pedidos a
   fazer (número, loja, dia, quantos ímãs; nunca nome nem endereço). VALUE = "LHH-1020,LHH-1021" = monta a folha junta,
   igual ao "Imprimir juntos" do Hive Admin, em OUT (uma pasta só da tarefa); o workflow tranca o arquivo antes de guardar. */
const fs = require("fs");
const { Firestore } = require("@google-cloud/firestore");
const { Storage } = require("@google-cloud/storage");
const PROJECT = process.env.PROJECT || "little-hive-house";
const deps = require("../../functions/deps");
deps.set({ db: new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true }), bucket: new Storage({ projectId: PROJECT }).bucket(`${PROJECT}.firebasestorage.app`), getDownloadURL: async () => "" });
const P = require("../../functions/printsheet");
const say = (s) => console.log(`::notice title=juntos::${s}`);
(async () => {
  const db = deps.db(), bucket = deps.bucket();
  // "LHH-1,LHH-2|auto|LHH-1:0:thank-you-serif": a cor da borda de todos (auto = a cor do ímã), trocas de
  // brinde e, no fim, a cor da borda de um item só ("LHH-1:3:#14204a")
  const [who, border, swaps, own] = String(process.env.VALUE || "").split("|");
  const nums = who.split(",").map((s) => s.trim()).filter((s) => /^LHH-\d+$/.test(s));
  const open = [];
  for (const st of ["paid", "in_production", "partially_refunded"]) (await db.collection("orders").where("status", "==", st).get()).docs.forEach((d) => open.push(d));
  open.sort((a, b) => String(a.data().paidAt || a.data().createdAt).localeCompare(String(b.data().paidAt || b.data().createdAt)));
  for (const d of open) {
    const o = d.data(), f = o.fulfillment || {};
    if (f.shippedAt || f.tracking) continue;
    const plan = P.planTiles(o);
    say(`${o.number} · ${o.source || "site"} · ${o.status} · ${String(o.paidAt || o.createdAt).slice(0, 16)} · ${plan.tiles.length} na folha · ${(o.items || []).map((it) => `${it.kind}${it.type ? ` ${it.type}` : ""} ${it.id || ""} x${it.qty || 1}`).join("; ")} · brindes ${JSON.stringify((o.printGifts || []).map((g) => g.id))} · folha própria ${o.printSheet && o.printSheet.at ? o.printSheet.at.slice(0, 16) : "não"}`);
  }
  const latest = async () => {
    const [files] = await bucket.getFiles({ prefix: "orders/_batches/" });
    const f = files.filter((x) => x.name.endsWith("/print-sheet.pdf")).sort((a, b) => b.name.localeCompare(a.name))[0];
    fs.writeFileSync(process.env.OUT, (await f.download())[0], { mode: 0o600, flag: "wx" });
  };
  if (process.env.VALUE === "ultima") return latest();   // a folha que já foi feita, sem montar outra
  if (!nums.length) return;
  const ids = nums.map((n) => { const d = open.find((x) => x.data().number === n); if (!d) throw new Error(`${n} não está aberto`); return d.id; });
  const auth = { uid: "github-maint", token: { admin: true, email: "maint@littlehivehouse.com" } }, A = require("../../functions/admin");
  for (const x of String(swaps || "").split(",").filter(Boolean)) {
    const [n, i, some] = x.split(":");   // vários brindes separados por "/": vai o primeiro que ainda não saiu
    const look = await A.adminGiftSwap({ orderId: ids[nums.indexOf(n)], look: true }, auth);
    const times = (g) => { const u = look.used || {}; return Number(u instanceof Map ? u.get(`_gift/${g}`) : u[`_gift/${g}`]) || 0; };
    const slug = some.split("/").find((g) => !times(g)) || some.split("/")[0];
    say(`brinde: ${some.split("/").map((g) => `${g} já saiu ${times(g)}`).join(", ")} -> ${slug}`);
    await A.adminGiftSwap({ orderId: ids[nums.indexOf(n)], index: Number(i), slug }, auth);
  }
  if (P.borderColour(border, null)) for (const id of ids) {
    const d = await db.collection("orders").doc(id).get(), o = d.data();
    await d.ref.update({ printBorders: { all: P.borderColour(border, null), items: Object.fromEntries(String(own || "").split(",").map((x) => x.split(":")).filter((x) => x[0] === o.number && P.borderColour(x[2], null)).map((x) => [Number(x[1]), P.borderColour(x[2], null)])), photos: {} }, ...(o.printSheet ? { printSheet: { ...o.printSheet, v: 0, stale: "framing" } } : {}) });
  }
  const r = await A.adminPrintBatch({ orderIds: ids }, { uid: "github-maint", token: { admin: true, email: "maint@littlehivehouse.com" } });
  say(`pronto: ${r.sheets} folha(s), ${r.tiles} ímãs, ${r.spaces} espaços livres, avisos: ${(r.warnings || []).join("; ") || "nenhum"}`);
  await latest();
})().catch((e) => { console.log(`::error title=juntos::${e.message}`); process.exit(1); });
