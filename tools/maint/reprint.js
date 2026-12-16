"use strict";
/* Print photos again, from GitHub (task reprint). VALUE = "LHH-1006" -> the order's current magnets PDF and which tile
   is which photo ("item:photo"); VALUE = "LHH-1006|0:2,1:3|#000000" -> a new PDF with only those photos, once each, with
   that border (the same as Hive Admin's "Print photos again"). The PDF is written to /tmp/out.pdf, then the workflow
   encrypts it for the person who asked (tools/maint/handoff.pub.pem), so no customer photo is ever public. */
const fs = require("fs");
const { Firestore } = require("@google-cloud/firestore");
const { Storage } = require("@google-cloud/storage");
const PROJECT = process.env.PROJECT || "little-hive-house";
const deps = require("../../functions/deps");
// the Google libraries directly (firebase-admin can't read GitHub's sign-in file); the batch link is not needed here
deps.set({ db: new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true }), bucket: new Storage({ projectId: PROJECT }).bucket(`${PROJECT}.firebasestorage.app`), getDownloadURL: async () => "" });
const P = require("../../functions/printsheet");
(async () => {
  const [num, keys, border] = String(process.env.VALUE || "").split("|");
  const db = deps.db(), bucket = deps.bucket();
  if (num.trim() === "latest") {
    // only the newest paid order: its magnets sheet, as Hive Admin's own button makes it. Log: number, age, magnets.
    const d = (await db.collection("orders").orderBy("createdAt", "desc").limit(10).get()).docs.find((x) => !["pending", "cancelled", "canceled", "refunded"].includes(x.data().status));
    if (!d) throw new Error("no orders");
    const o = d.data();
    const A = require("../../functions/admin");
    const res = await A.adminPrintSheet({ orderId: d.id }, { uid: "github-maint", token: { admin: true, email: "maint@littlehivehouse.com" } });
    console.log(`sheet: ${o.number}, ${o.status}, ${((Date.now() - Date.parse(o.createdAt)) / 36e5).toFixed(1)} h old, ${res.printSheet.tiles} magnets, rebuilt ${res.rebuilt}`);
    fs.writeFileSync("/tmp/out.pdf", (await bucket.file(res.printSheet.path).download())[0]);
    return;
  }
  const snap = await db.collection("orders").where("number", "==", num.trim()).limit(1).get();
  if (snap.empty) throw new Error(`${num} not found`);
  const doc = snap.docs[0], order = doc.data();
  if (!keys) {
    const tiles = P.planTiles(order).tiles;
    tiles.forEach((t, i) => console.log(`tile ${i + 1} (sheet ${Math.floor(i / 9) + 1}): ${t.kind === "photo" ? `${t.item}:${(order.items[t.item].photos || []).findIndex((p) => p && p.path === t.path)}` : t.id || t.kind}`));
    const [buf] = await bucket.file(`orders/${doc.id}/print-sheet.pdf`).download();
    fs.writeFileSync("/tmp/out.pdf", buf);
    return;
  }
  const A = require("../../functions/admin");
  const res = await A.adminPrintBatch({ orderIds: [doc.id], reprint: { photos: keys.split(",").map((s) => s.trim()), border: border || "#000000" } },
    { uid: "github-maint", token: { admin: true, email: "maint@littlehivehouse.com" } });
  console.log(`made: ${res.sheets} sheet(s), ${res.tiles} magnets`);
  const [files] = await bucket.getFiles({ prefix: "orders/_batches/" });
  const f = files.filter((x) => x.name.endsWith("/print-sheet.pdf")).sort((a, b) => b.name.localeCompare(a.name))[0];
  fs.writeFileSync("/tmp/out.pdf", (await f.download())[0]);
})().catch((e) => { console.error(e.message); process.exit(1); });
