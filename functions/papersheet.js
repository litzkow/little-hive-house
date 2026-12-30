"use strict";
/* The print sheets of the paper line (30 Dec 2026): bookmarks, 2 x 7 in, four on a US Letter page, printed on both sides.
   Page 1 is the front of the first four, page 2 their backs, and so on: print with 2-Sided on and Long Edge binding.
   Front and back sit in the same place, both with the picture going past the cut, so a small shift of the paper leaves
   no white line. The cut marks are only on the front. Same measures as tools/papel/folhas.py. */
const { siteUrl, nowIso, AppError } = require("./config");
const deps = require("./deps");

const IN = 72, DPI = 450, W = 2, H = 7, LEFT = 0.75, TOP = 0.75, STEP = 2.5, PER = 4, BLEED = 0.14;
const LANGS = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"];
const ID = /^bookmark\/[a-z0-9-]{2,80}$/;

/** Pure: the pieces to print, one entry per bookmark: [{front, back, title}] (addresses on the site or a Storage path). */
function plan(order) {
  const out = [], skipped = [];
  const lang = LANGS.includes(order && order.lang) ? `-${order.lang}` : "";
  (order && Array.isArray(order.items) ? order.items : []).forEach((it) => {
    if (!it || it.kind !== "paper") return;
    if (it.type !== "bookmark") { skipped.push(it.title || it.id); return; }
    const one = it.custom
      ? [{ front: { path: it.file }, back: { url: `assets/print/_paper/bookmark/page-by-page${lang}_v.jpg` }, title: it.words || it.title }]
      : (it.set || [it.id]).filter((id) => ID.test(String(id))).map((id) => ({ front: { url: `assets/print/_paper/${id}.jpg` }, back: { url: `assets/print/_paper/${id}_v.jpg` }, title: it.title }));
    for (let q = 0; q < Math.max(1, Number(it.qty) || 1); q++) out.push(...one);
  });
  return { pieces: out, sheets: Math.ceil(out.length / PER), skipped };
}

/** Pure: where the piece in place n of a page goes, in points (the same for front and back). */
const spot = (n) => ({ x: LEFT * IN, y: (TOP + n * STEP) * IN, w: H * IN, h: W * IN });

async function build(order, { fetchImpl, readFile } = {}) {
  const { pieces, sheets, skipped } = plan(order);
  if (!pieces.length) throw new AppError("failed-precondition", skipped.length ? "Only bookmarks have a print sheet for now." : "There are no bookmarks in this order.");
  const sharp = require("sharp"), PDFDocument = require("pdfkit");
  const b = Math.round(BLEED * DPI), done = new Map();
  const load = async (src) => {
    if (src.path) return readFile(src.path);
    const res = await (fetchImpl || fetch)(`${siteUrl()}/${src.url}`, { headers: { "User-Agent": "LittleHiveHouse-papersheet/1" } });
    if (!res.ok) throw new Error(`HTTP ${res.status} for ${src.url}`);
    return Buffer.from(await res.arrayBuffer());
  };
  // turned on its side, with the picture mirrored a little past the cut; each different picture is made once
  const picture = (src, back) => {
    const k = `${src.path || src.url}|${back}`;
    if (!done.has(k)) {
      done.set(k, load(src).then((buf) => sharp(buf).flatten({ background: "#ffffff" }).resize(W * DPI, H * DPI, { fit: "cover" }).toBuffer())
        .then((buf) => sharp(buf).extend({ top: b, bottom: b, left: b, right: b, extendWith: "mirror" }).toBuffer())
        .then((buf) => sharp(buf).rotate(back ? 90 : 270).jpeg({ quality: 92, chromaSubsampling: "4:4:4" }).toBuffer()));
    }
    return done.get(k);
  };
  const doc = new PDFDocument({ size: "LETTER", margin: 0, autoFirstPage: false, info: { Title: `Bookmarks ${order.number || ""}`.trim() } });
  const chunks = [];
  doc.on("data", (c) => chunks.push(c));
  const end = new Promise((ok, no) => { doc.on("end", ok); doc.on("error", no); });
  const bl = BLEED * IN;
  for (let s = 0; s < sheets; s++) {
    const group = pieces.slice(s * PER, s * PER + PER);
    for (const back of [false, true]) {
      doc.addPage();
      for (let n = 0; n < group.length; n++) {
        const p = spot(n);
        doc.image(await picture(back ? group[n].back : group[n].front, back), p.x - bl, p.y - bl, { width: p.w + 2 * bl, height: p.h + 2 * bl });
      }
      if (!back) {
        doc.lineWidth(0.5).strokeColor("#777777");
        for (let n = 0; n < group.length; n++) {
          const p = spot(n);
          for (const [x, sx] of [[p.x, -1], [p.x + p.w, 1]]) for (const [y, sy] of [[p.y, -1], [p.y + p.h, 1]]) {
            doc.moveTo(x + sx * 0.19 * IN, y).lineTo(x + sx * 0.36 * IN, y).stroke();
            doc.moveTo(x, y + sy * 0.17 * IN).lineTo(x, y + sy * 0.24 * IN).stroke();
          }
        }
      }
    }
  }
  doc.end();
  await end;
  return { pdf: Buffer.concat(chunks), sheets, pieces: pieces.length, skipped };
}

let builder = build;
function setBuilder(fn) { builder = fn || build; }   // tests: no sharp there

/** Makes the order's bookmark sheets, keeps them next to the other PDFs and gives a link to open. */
async function forOrder(ref, id, order, by) {
  const bucket = deps.bucket(), path = `orders/${id}/paper-sheet.pdf`;
  const out = await builder(order, { readFile: async (p) => (await bucket.file(p).download())[0] });
  await bucket.file(path).save(out.pdf, { contentType: "application/pdf", resumable: false, metadata: { cacheControl: "private, max-age=0", metadata: { orderId: id, by } } });
  const meta = { path, sheets: out.sheets, pieces: out.pieces, at: nowIso(), by };
  if (ref) await ref.update({ paperSheet: meta, updatedAt: nowIso() });
  return { meta, link: await require("./printsheet").downloadUrl(path, `${order.number || id}-bookmarks.pdf`) };
}

module.exports = { plan, spot, build, forOrder, setBuilder, PER };
