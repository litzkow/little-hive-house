"use strict";
/* The print sheets of the paper line (30 Dec 2026), US Letter, one PDF per kind of paper:
     bookmark  2 x 7 in, four a page, both sides: page 1 is the fronts, page 2 their backs (turned like a book page: his printer has no automatic 2-Sided)
     sticker   2 x 2 in, twelve a page on sticker paper; the rectangles (3 x 2 in) eight a page
     card      5 x 7 in folded, one a page (Landscape): cut 10 x 7, fold in the middle. Page 1 is the outside (back and front), page 2 the
             inside (white: a small drawing, a few words and room to write) (turned like the bookmarks)
   Every picture goes a little past the cut, so a small shift leaves no white line, and there is white paper between the
   pieces, so each straight cut is only one piece's. Same measures as tools/papel/folhas.py. */
const { siteUrl, nowIso, AppError } = require("./config");
const deps = require("./deps");

const IN = 72, DPI = 450, PER = 4, GAP = 0.3;
const LANGS = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"];
const KINDS = { bookmark: "bookmarks", sticker: "stickers", card: "cards" };
const OF_SHOP = /^(?:sticker|card)\/([a-z0-9-]+\/[a-z0-9-]+)$/;
const LANG = new RegExp(`-(${LANGS.join("|")})$`);
/* a bookmark the customer made (make.html): the back in the colors of its front */
const BACKS = { "leaf-birthday-night": "for-you-mom", "photo-birthday-night": "for-you-mom", "leaf-thank-you-sage": "grandma-garden", "photo-anniversary-gold": "grandma-garden", "leaf-wedding-eucalyptus": "grandma-garden",
  "leaf-love-burgundy": "grow-slowly", "leaf-dad-kraft": "wild-and-free", "photo-new-home-olive": "wild-and-free", "leaf-mom-coral": "bloom", "photo-birthday-blush": "bloom", "photo-baby-stars": "this-too-shall-pass" };
const backOf = (base) => {   // our own bookmarks bring their back; the photo and leaf ones, the back in their colors
  const b = String(base || "").replace(/^garden-/, "").replace(/^full-/, "photo-");
  return BACKS[b] || (isCard(`bookmark/${b}`) ? b : "page-by-page");
};
const isCard = (id) => Object.prototype.hasOwnProperty.call(require("./pricing").loadCatalog().paper.items || {}, id);
const kindOf = (type) => (type === "sticker-big" ? "sticker" : type);
const inches = (size) => { const m = /([\d.]+)\s*×\s*([\d.]+)/.exec(String(size || "")); return m ? [Number(m[1]), Number(m[2])] : null; };

/** Pure: the pieces of one kind to print, one entry per copy: [{front, back?, w, h, title}]. */
function plan(order, kind = "bookmark") {
  const out = [], lang = LANGS.includes(order && order.lang) ? `-${order.lang}` : "";
  (order && Array.isArray(order.items) ? order.items : []).forEach((it) => {
    if (!it || it.kind !== "paper" || kindOf(it.type) !== kind) return;
    const [w, h] = kind === "bookmark" ? [2, 7] : kind === "card" ? [5, 7] : inches(it.size) || [2, 2];
    const ids = it.custom ? [""] : it.set || [it.id];
    const one = ids.map((id, i) => {
      const shop = OF_SHOP.exec(id), url = shop ? `assets/print/${shop[1]}.jpg` : `assets/print/_paper/${id}.jpg`;
      const p = { front: it.custom ? { path: it.file } : { url, ...(shop ? { or: `assets/art/${shop[1]}.webp` } : {}) }, w, h, title: it.words || it.title };
      if (kind === "bookmark") p.back = { url: it.custom ? `assets/print/_paper/bookmark/${backOf(it.base)}${lang}_v.jpg` : `assets/print/_paper/${id}_v.jpg` };
      if (kind === "card" && it.custom) {   // made by the customer: our small drawing on the left, their message (or white) on the right
        const base = String(it.base || "").replace(/^(photo|full)-/, "");
        if (isCard(`card/${base}`)) p.left = { url: `assets/print/_paper/card-left/${base}.jpg` };
        if (it.inside) p.inside = { path: it.inside };
      } else if (kind === "card") {   // the two inside pages; the back is drawn here, white with the shop's name
        p.left = { url: `assets/print/_paper/${id.replace(/^card\//, "card-left/").replace(LANG, "")}.jpg` };
        p.inside = { url: `assets/print/_paper/${id.replace(/^card\//, "card-in/")}.jpg` };
      }
      return p;
    });
    for (let q = 0; q < Math.max(1, Number(it.qty) || 1) * (it.count || 1); q++) out.push(...one);
  });
  return out;
}

/** Pure: the pages of one kind: [{land, back, at: [{n, x, y, w, h}]}] in inches (n: which piece). */
function pages(pieces, kind) {
  const out = [];
  if (kind === "bookmark") {
    for (let s = 0; s < pieces.length; s += PER) {
      const at = pieces.slice(s, s + PER).map((p, i) => ({ n: s + i, x: 0.75, y: 0.75 + i * 2.5, w: 7, h: 2 }));
      out.push({ at }, { at, back: true });
    }
  } else if (kind === "card") {
    const any = pieces.some((p) => p.inside || p.left);   // then every card has its second page, so the two sides never get out of step
    pieces.forEach((p, n) => { const at = [{ n, x: 0.5, y: 0.75, w: 10, h: 7 }]; out.push({ land: true, at }); if (any) out.push({ land: true, at, back: true }); });
  } else {
    const by = {};
    pieces.forEach((p, n) => { (by[`${p.w}x${p.h}`] = by[`${p.w}x${p.h}`] || []).push(n); });
    Object.values(by).forEach((ns) => {
      const { w, h } = pieces[ns[0]], cols = Math.floor((7.7 + GAP) / (w + GAP)), rows = Math.floor((10.2 + GAP) / (h + GAP));
      const x0 = (8.5 - cols * w - (cols - 1) * GAP) / 2, y0 = (11 - rows * h - (rows - 1) * GAP) / 2;
      for (let s = 0; s < ns.length; s += cols * rows) {
        out.push({ at: ns.slice(s, s + cols * rows).map((n, i) => ({ n, x: x0 + (i % cols) * (w + GAP), y: y0 + Math.floor(i / cols) * (h + GAP), w, h })) });
      }
    });
  }
  return out;
}

async function build(order, { kind = "bookmark", fetchImpl, readFile } = {}) {
  const pieces = plan(order, kind);
  if (!pieces.length) throw new AppError("failed-precondition", `There are no ${KINDS[kind] || "paper pieces"} in this order.`);
  const sharp = require("sharp"), PDFDocument = require("pdfkit"), done = new Map();
  const get = async (url) => {
    const res = await (fetchImpl || fetch)(`${siteUrl()}/${url}`, { headers: { "User-Agent": "LittleHiveHouse-papersheet/1" } });
    if (!res.ok) throw new Error(`HTTP ${res.status} for ${url}`);
    return Buffer.from(await res.arrayBuffer());
  };
  const load = (src) => (src.path ? readFile(src.path) : get(src.url).catch((e) => { if (src.or) return get(src.or); throw e; }));
  // the picture at its size, mirrored a little past the cut, turned if needed; each different one is made once
  const picture = (src, w, h, bleed, turn = 0) => {
    const k = [src.path || src.url, w, h, bleed, turn].join("|"), b = Math.round(bleed * DPI);
    if (!done.has(k)) {
      done.set(k, (async () => {
        let buf = await sharp(await load(src)).flatten({ background: "#ffffff" }).resize(Math.round(w * DPI), Math.round(h * DPI), { fit: "cover", kernel: "lanczos3" }).toBuffer();
        if (b) buf = await sharp(buf).extend({ top: b, bottom: b, left: b, right: b, extendWith: "mirror" }).toBuffer();
        return sharp(buf).rotate(turn).jpeg({ quality: 92, chromaSubsampling: "4:4:4" }).toBuffer();
      })());
    }
    return done.get(k);
  };
  const doc = new PDFDocument({ size: "LETTER", margin: 0, autoFirstPage: false, info: { Title: `${KINDS[kind]} ${order.number || ""}`.trim() } });
  const chunks = [];
  doc.on("data", (c) => chunks.push(c));
  const end = new Promise((ok, no) => { doc.on("end", ok); doc.on("error", no); });
  const put = (buf, x, y, w, h) => doc.image(buf, x * IN, y * IN, { width: w * IN, height: h * IN });
  const tick = (x1, y1, x2, y2) => doc.moveTo(x1 * IN, y1 * IN).lineTo(x2 * IN, y2 * IN).stroke();
  const list = pages(pieces, kind);
  for (const pg of list) {
    doc.addPage({ size: "LETTER", margin: 0, layout: pg.land ? "landscape" : "portrait" });
    for (const s of pg.at) {
      const p = pieces[s.n], B = kind === "bookmark" ? 0.14 : 0.1;
      if (kind === "bookmark") put(await picture(pg.back ? p.back : p.front, 2, 7, B, pg.back ? 90 : 270), s.x - B, s.y - B, s.w + 2 * B, s.h + 2 * B);
      else if (kind === "card") {
        const x = s.x, y = s.y, half = async (src, left) => {   // one page of the card with its bleed; it stops at the fold
          const pic = await picture(src, 5, 7, B), x0 = left ? x : x + 5;
          doc.save().rect((left ? x - B : x + 5) * IN, (y - B) * IN, (5 + B) * IN, (7 + 2 * B) * IN).clip();
          put(pic, x0 - B, y - B, 5 + 2 * B, 7 + 2 * B);
          doc.restore();
        };
        if (pg.back) {
          doc.save().rotate(180, { origin: [5.5 * IN, 4.25 * IN] });   // upright once the sheet is turned on its long edge
          if (p.left) await half(p.left, true);
          if (p.inside) await half(p.inside, false);
          doc.restore();
        } else {
          await half(p.front, false);
          doc.font("Helvetica").fontSize(7).fillColor("#6a5845").text("LITTLE HIVE HOUSE", x * IN, (y + 6.28) * IN, { width: 5 * IN, align: "center", characterSpacing: 1.6, lineBreak: false });
          doc.fontSize(6.5).text("littlehivehouse.com", x * IN, (y + 6.45) * IN, { width: 5 * IN, align: "center", lineBreak: false });
        }
      } else put(await picture(p.front, p.w, p.h, B), s.x - B, s.y - B, s.w + 2 * B, s.h + 2 * B);
    }
    if (pg.back) continue;
    doc.lineWidth(0.5).strokeColor("#777777");
    for (const s of pg.at) {
      const [a, c] = kind === "bookmark" ? [0.19, 0.36] : kind === "card" ? [0.14, 0.32] : [0.11, 0.15], v = kind === "bookmark" ? [0.17, 0.24] : [a, c];
      for (const [x, sx] of [[s.x, -1], [s.x + s.w, 1]]) for (const [y, sy] of [[s.y, -1], [s.y + s.h, 1]]) {
        tick(x + sx * a, y, x + sx * c, y);
        tick(x, y + sy * v[0], x, y + sy * v[1]);
      }
      if (kind === "card") {   // where to fold
        doc.dash(2, { space: 2 });
        tick(s.x + 5, s.y - 0.36, s.x + 5, s.y - 0.14);
        tick(s.x + 5, s.y + 7.14, s.x + 5, s.y + 7.36);
        doc.undash();
      }
    }
  }
  doc.end();
  await end;
  return { pdf: Buffer.concat(chunks), sheets: list.filter((p) => !p.back).length, pieces: pieces.length };
}

let builder = build;
function setBuilder(fn) { builder = fn || build; }   // tests: no sharp there

/** Makes the order's sheets of one kind, keeps them next to the other PDFs and gives a link to open. */
async function forOrder(ref, id, order, by, kind = "bookmark") {
  if (!KINDS[kind]) throw new AppError("invalid-argument", "Unknown kind of paper.");
  const bucket = deps.bucket(), path = `orders/${id}/${KINDS[kind]}.pdf`;
  const out = await builder(order, { kind, readFile: async (p) => (await bucket.file(p).download())[0] });
  await bucket.file(path).save(out.pdf, { contentType: "application/pdf", resumable: false, metadata: { cacheControl: "private, max-age=0", metadata: { orderId: id, by } } });
  const meta = { path, sheets: out.sheets, pieces: out.pieces, at: nowIso(), by };
  if (ref) await ref.update({ [`paperSheet.${kind}`]: meta, updatedAt: nowIso() });
  return { meta, link: await require("./printsheet").downloadUrl(path, `${order.number || id}-${KINDS[kind]}.pdf`) };
}

module.exports = { plan, pages, build, forOrder, setBuilder, KINDS };
