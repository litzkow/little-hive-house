"use strict";
/* The print sheets of the paper line (30 Dec 2026), US Letter, one PDF per kind of paper:
     bookmark  2 x 7 in, four a page, both sides: page 1 is the fronts, page 2 their backs (turned like a book page: his printer has no automatic 2-Sided)
     sticker   on sticker paper, in rows, the biggest first and the small ones in what is left: 12 of 2 x 2 in a page, 6 of
             3 x 3 in, 2 of 4 x 4 in (two side by side would leave no margin on Letter)
             The rectangles (3 x 2 in) go on these sheets too
     round     2.5 in circles already cut (1 Jan 2027): 9 a page, on Premium Label Supply's sheet (their template PLS448, 3 x 3)
     card      5 x 7 in folded, one a page (Landscape): cut 10 x 7, fold in the middle. Page 1 is the outside (back and front), page 2 the
             inside (white: a small drawing, a few words and room to write) (turned like the bookmarks)
   Every picture goes a little past the cut, so a small shift leaves no white line, and there is white paper between the
   pieces, so each straight cut is only one piece's. Same measures as tools/papel/folhas.py. */
const { siteUrl, nowIso, AppError } = require("./config");
const deps = require("./deps");

const IN = 72, DPI = 450, PER = 4, GAP = 0.3;
const LANGS = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"];
const KINDS = { bookmark: "bookmarks", sticker: "stickers", round: "round-stickers", card: "cards" };
const ROUND = { d: 2.5, x: 0.375, y: 1, px: 2.625, py: 3.25, cols: 3, per: 9 };   // PLS448, in inches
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
const kindOf = (type) => (type === "sticker-round" ? "round" : /^sticker-/.test(type) ? "sticker" : type);
const SIDES = { 2.5: [2.5, 2.5], 3.2: [3, 2] };   // the sizes that aren't a square's side (pricing.js STICKER_SIZE)
const inches = (size) => { const m = /([\d.]+)\s*×\s*([\d.]+)/.exec(String(size || "")); return m ? [Number(m[1]), Number(m[2])] : null; };

/** Pure: the pieces of one kind to print, one entry per copy: [{front, back?, w, h, title}]. */
function plan(order, kind = "bookmark") {
  const out = [];
  (order && Array.isArray(order.items) ? order.items : []).forEach((it) => {
    if (!it || it.kind !== "paper" || kindOf(it.type) !== kind && !(kind === "round" && Array.isArray(it.sizes) && it.sizes.includes(2.5))) return;
    const its = it._lang === undefined ? order.lang : it._lang, lang = LANGS.includes(its) ? `-${its}` : "";   // several orders together: each in its own language
    const [w, h] = kind === "bookmark" ? [2, 7] : kind === "round" ? [2.5, 2.5] : kind === "card" ? [5, 7] : inches(it.size) || [2, 2];
    const ids = it.custom ? [""] : it.set || [it.id];
    const one = ids.map((id, i) => {
      const z = Array.isArray(it.sizes) ? it.sizes[i] : 0;
      if (z && (kind === "round") !== (z === 2.5)) return null;   // a pack with both: the round ones have their own sheet
      const [pw, ph] = kind === "sticker" && z ? SIDES[z] || [z, z] : [w, h];
      const shop = OF_SHOP.exec(id), url = shop ? `assets/print/${shop[1]}.jpg` : `assets/print/_paper/${id}.jpg`;
      const p = { front: it.custom ? { path: it.file } : { url, ...(shop ? { or: `assets/art/${shop[1]}.webp` } : {}) }, w: pw, h: ph, title: it.words || it.title, ...(it._order ? { order: it._order } : {}) };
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
    }).filter(Boolean);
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
  } else if (kind === "round") {
    for (let s = 0; s < pieces.length; s += ROUND.per) out.push({ at: pieces.slice(s, s + ROUND.per).map((p, i) => ({ n: s + i, x: ROUND.x + (i % ROUND.cols) * ROUND.px, y: ROUND.y + Math.floor(i / ROUND.cols) * ROUND.py, w: ROUND.d, h: ROUND.d })) });
  } else {
    const left = pieces.map((p, n) => n).sort((a, b) => pieces[b].h - pieces[a].h || pieces[b].w - pieces[a].w || a - b), open = [], r2 = (v) => Math.round(v * 1000) / 1000;
    while (left.length) {   // a row as tall as the biggest one left; whatever fits beside it goes in, the biggest first
      const row = [], H = pieces[left[0]].h;
      let used = -GAP;
      for (let i = 0; i < left.length;) {
        const p = pieces[left[i]];
        if (used + GAP + p.w <= 7.7 + 1e-6) { used += GAP + p.w; row.push(left[i]); left.splice(i, 1); } else i++;
      }
      let pg = open.find((o) => o.tall + GAP + H <= 10.2 + 1e-6);
      if (!pg) { pg = { tall: -GAP, rows: [] }; open.push(pg); }
      pg.rows.push({ row, H, used, y: pg.tall + GAP });
      pg.tall += GAP + H;
    }
    for (const pg of open) {
      const at = [], h0 = pg.rows[0].H, even = pg.rows.every((r) => r.row.every((n) => pieces[n].h === h0 && pieces[n].w === pieces[r.row[0]].w));
      const rows = Math.floor((10.2 + GAP) / (h0 + GAP)), y0 = (11 - (even ? rows * h0 + (rows - 1) * GAP : pg.tall)) / 2;   // a last page with few of them keeps their usual place
      for (const r of pg.rows) {
        const w0 = pieces[r.row[0]].w, cols = Math.floor((7.7 + GAP) / (w0 + GAP));
        let x = (8.5 - (even ? cols * w0 + (cols - 1) * GAP : r.used)) / 2;
        for (const n of r.row) { at.push({ n, x: r2(x), y: r2(y0 + r.y), w: pieces[n].w, h: pieces[n].h }); x += pieces[n].w + GAP; }
      }
      out.push({ at });
    }
  }
  return out;
}

async function build(order, { kind = "bookmark", fetchImpl, readFile } = {}) {
  const pieces = plan(order, kind);
  if (pieces.some((p) => p.front && "path" in p.front && !p.front.path)) throw new AppError("failed-precondition", "There is a personalized piece to make first: open it in this order (“Make this piece”), then print.");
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
      } else if (kind === "round") {   // past the circle all around, up to half the space between two of them
        const b = 0.14, cx = s.x + s.w / 2, cy = s.y + s.h / 2, half = ROUND.px / 2;
        doc.save().rect((cx - half) * IN, (cy - ROUND.py / 2) * IN, 2 * half * IN, ROUND.py * IN).clip().circle(cx * IN, cy * IN, (s.w / 2 + b) * IN).clip();
        put(await picture(p.front, p.w, p.h, b), s.x - b, s.y - b, s.w + 2 * b, s.h + 2 * b);
        doc.restore();
      } else put(await picture(p.front, p.w, p.h, B), s.x - B, s.y - B, s.w + 2 * B, s.h + 2 * B);
    }
    if (pg.back) continue;
    // several orders on the same sheets: whose piece it is, small and outside the cut
    for (const s of pg.at) {
      const num = pieces[s.n].order;
      if (!num) continue;
      doc.font("Helvetica").fontSize(5).fillColor("#6a5845");
      if (kind === "bookmark") doc.text(num, (s.x + s.w + 0.42) * IN, (s.y + s.h / 2 - 0.03) * IN, { width: 0.6 * IN, lineBreak: false });
      else if (kind === "card") doc.fontSize(7).text(num, (s.x + 0.5) * IN, (s.y - 0.3) * IN, { width: 1.5 * IN, lineBreak: false });
      else doc.text(num, s.x * IN, (s.y + s.h + (kind === "round" ? 0.2 : 0.115)) * IN, { width: s.w * IN, align: "center", lineBreak: false });
    }
    doc.lineWidth(0.5).strokeColor("#777777");
    if (kind === "round") {   // no cut marks: the circles come cut. Only where to part the sheet to send a few, at its edges
      for (const c of [1, 2]) for (const [a, b] of [[0.35, 0.6], [10.4, 10.65]]) tick(ROUND.x + c * ROUND.px - (ROUND.px - ROUND.d) / 2, a, ROUND.x + c * ROUND.px - (ROUND.px - ROUND.d) / 2, b);
      for (const r of [1, 2]) for (const [a, b] of [[0.2, 0.34], [8.16, 8.3]]) { const y = ROUND.y + r * ROUND.py - (ROUND.py - ROUND.d) / 2; tick(a, y, b, y); }
      continue;
    }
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

/** Several orders' paper on the same sheets, one PDF per kind of paper (31 Dec 2026): [{kind, url, sheets, pieces, numbers}].
    A kind that can't be made (a personalized piece still to make) comes back with its reason and doesn't stop the others. */
async function forBatch(entries, dir, by) {
  const bucket = deps.bucket(), out = [];
  for (const kind of Object.keys(KINDS)) {
    const mine = entries.filter((e) => plan(e.order, kind).length);
    if (!mine.length) continue;
    const numbers = mine.map((e) => String(e.order.number || e.id));
    const all = { number: numbers.join("-"), items: mine.flatMap((e) => (e.order.items || []).map((it) => ({ ...it, _lang: e.order.lang || "", _order: mine.length > 1 ? String(e.order.number || e.id) : "" }))) };
    try {
      const r = await builder(all, { kind, readFile: async (p) => (await bucket.file(p).download())[0] });
      const path = `${dir}/${KINDS[kind]}.pdf`;
      await bucket.file(path).save(r.pdf, { contentType: "application/pdf", resumable: false, metadata: { cacheControl: "private, max-age=0", metadata: { by } } });
      out.push({ kind, sheets: r.sheets, pieces: r.pieces, numbers, url: (await require("./printsheet").downloadUrl(path, `LHH-print-together-${KINDS[kind]}.pdf`)).url });
    } catch (err) {
      console.error(`[papersheet] batch ${kind}`, err);
      out.push({ kind, numbers, url: null, error: err instanceof AppError ? err.message : "These sheets could not be made. Try again in a minute." });
    }
  }
  return out;
}

module.exports = { plan, pages, build, forOrder, forBatch, setBuilder, KINDS };
