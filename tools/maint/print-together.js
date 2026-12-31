"use strict";
/* Pedidos abertos numa folha só (31 dez 2026), pelo GitHub (tarefa print-together). VALUE vazio = só lista os pedidos a
   fazer (número, loja, dia, quantos ímãs; nunca nome nem endereço). VALUE = "LHH-1020,LHH-1021" = monta a folha junta,
   igual ao "Imprimir juntos" do Hive Admin, em /tmp/out.pdf; o workflow tranca o arquivo antes de guardar. */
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
  const nums = String(process.env.VALUE || "").split(",").map((s) => s.trim()).filter((s) => /^LHH-\d+$/.test(s));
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
    fs.writeFileSync("/tmp/out.pdf", (await f.download())[0]);
  };
  if (process.env.VALUE === "ultima") return latest();   // a folha que já foi feita, sem montar outra
  if (!nums.length) return;
  const ids = nums.map((n) => { const d = open.find((x) => x.data().number === n); if (!d) throw new Error(`${n} não está aberto`); return d.id; });
  const r = await require("../../functions/admin").adminPrintBatch({ orderIds: ids }, { uid: "github-maint", token: { admin: true, email: "maint@littlehivehouse.com" } });
  say(`pronto: ${r.sheets} folha(s), ${r.tiles} ímãs, ${r.spaces} espaços livres, avisos: ${(r.warnings || []).join("; ") || "nenhum"}`);
  await latest();
})().catch((e) => { console.log(`::error title=juntos::${e.message}`); process.exit(1); });
