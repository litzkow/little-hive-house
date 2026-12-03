"use strict";
/* "Imprimir juntos" check: for the latest batches in orders/_batches/, shows the head line of each sheet
   ("Order LHH-1002 + 3 extra magnets") and, for each order in it, how many magnets it has and of which kind.
   No customer data. Run by .github/workflows/maint.yml (task batch-check, value = how many batches). */
const { Storage } = require("@google-cloud/storage");
const { Firestore } = require("@google-cloud/firestore");
const { execFileSync } = require("child_process");
const fs = require("fs");
const PROJECT = process.env.PROJECT || "little-hive-house";
const bucket = new Storage({ projectId: PROJECT }).bucket(`${PROJECT}.firebasestorage.app`);
const db = new Firestore({ projectId: PROJECT });
(async () => {
  const n = Math.max(1, Math.min(10, Number(process.env.N) || 3));
  const [files] = await bucket.getFiles({ prefix: "orders/_batches/" });
  const sheets = files.filter((f) => f.name.endsWith("/print-sheet.pdf")).sort((a, b) => b.name.localeCompare(a.name)).slice(0, n);
  for (const f of sheets) {
    console.log(`\n=== ${f.name}`);
    const tmp = "/tmp/b.pdf";
    fs.writeFileSync(tmp, (await f.download())[0]);
    let text = "";
    try { text = execFileSync("pdftotext", ["-layout", tmp, "-"]).toString(); } catch (e) { text = ""; }
    const heads = text.split("\n").map((s) => s.trim()).filter((s) => /^(Orders? |\d+ extra|\d+ logo)/.test(s) || /extra magnet|logo magnet/.test(s));
    try {
      console.log(execFileSync("pdfimages", ["-list", tmp]).toString().split("\n").slice(0, 40).join("\n"));
      fs.rmSync("/tmp/im", { recursive: true, force: true }); fs.mkdirSync("/tmp/im");
      execFileSync("pdfimages", ["-png", "-p", tmp, "/tmp/im/i"]);
      console.log(execFileSync("python3", ["-c", "import glob,PIL.Image as I,PIL.ImageStat as S\nfor f in sorted(glob.glob('/tmp/im/*.png')):\n im=I.open(f).convert('L'); st=S.Stat(im); print(f.split('/')[-1], im.size, 'mean %.0f sd %.0f' % (st.mean[0], st.stddev[0]))"]).toString());
    } catch (e) { console.log("images: " + e.message); }
    heads.slice(0, 12).forEach((h) => console.log("  sheet: " + h.replace(/\s{2,}/g, " | ").slice(0, 160)));
    const nums = [...new Set((text.match(/LHH-\d+/g) || []))];
    for (const num of nums.slice(0, 5)) {
      const snap = await db.collection("orders").where("number", "==", num).limit(1).get();
      if (snap.empty) { console.log(`  ${num}: not found`); continue; }
      const o = snap.docs[0].data();
      const kinds = (o.items || []).map((it) => `${it.kind}${it.kind === "photos" ? `(${it.packSize || (it.photos || []).length})` : ""}x${it.qty || 1}${it.kind === "package" ? ` size ${it.size}` : ""}`);
      console.log(`  ${num}: status ${o.status}, channel ${o.channel || o.source || "site"}, items ${kinds.join(", ")}, printExtras ${JSON.stringify((o.printExtras || []).map((x) => [x.id, x.qty, x.border || ""]))}, printSheet ${o.printSheet ? `v${o.printSheet.v} ${o.printSheet.stale || ""} tiles ${o.printSheet.tiles}` : "-"}`);
    }
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
