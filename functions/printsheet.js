"use strict";
/* Print-ready PDFs for a paid order, made on the server so the owners never have to run anything on a computer.
   Two files, so only the magnets go on the glossy paper:
     magnets      US Letter at 600 dpi, 9 pieces per page (3 x 3), each the size of the square punch (Settings ›
                  Printing, 2.4 in by default) with white space between them and a thin grey guide line
     packing slip plain paper: the "Before you print" notes (when there are any) and the packing slip
   `sharp` rasterises (photos, the frame SVGs through librsvg, WebP designs) and `pdfkit` assembles the PDFs. Both are
   required lazily, so this module loads and its layout math is unit-tested without node_modules.

   Tile sources (each fills the 2 in face, 600 px, then its edges are stretched out to the cut line + bleed)
     design  -> ${SITE_URL}/assets/art/<collection>/<slug>.webp (600 px)
     photo   -> the customer's file in the Storage bucket (uploads/<uid>/<packId>/<n>.<ext>), EXIF-rotated,
                centre-cropped into the frame's window, touched up for paper (enhancePhoto), the frame SVG
                (${SITE_URL}/assets/frames/<id>.svg) on top, then the caption drawn like tools/frames.py caption_svg
     package / custom -> no artwork: listed on the packing slip only
   A pack with fewer photos than magnets repeats them in order (as promised on the site); qty multiplies everything.

   Saved at orders/<orderId>/print-sheet.pdf and packing-slip.pdf (private: admins get a short-lived URL from
   adminPrintSheet); the order gets printSheet: {path, slipPath, pages, sheets, tiles, cut, ...}. */

const fs = require("fs");
const os = require("os");
const path = require("path");
const crypto = require("crypto");
const { siteUrl, nowIso, AppError } = require("./config");
const deps = require("./deps");
const FM = require("./fontmetrics");
const Crop = require("./crop");

/* ---------- geometry ----------
   Each magnet is a piece of paper cut with the punch (the cut size, about 2.45 in for a 2 x 2 in magnet: the face
   plus the paper that wraps around the edge). The artwork / photo is printed a hair bigger than the 2 in face
   (IMAGE_IN, so the rounded edge of the face is covered too), centred in its piece, and the rest of the piece is
   plain white paper that wraps around the sides, like the punch makers' own samples. 9 pieces per page (3 x 3),
   with white space between them. */
const DPI = 600;                                     // sharp text and lines; the photo printer prints far finer than this
const COLS = 3, ROWS = 3, PER_PAGE = COLS * ROWS;
const FACE_IN = 2;                                   // the visible magnet face
const FACE_PX = FACE_IN * DPI;                       // 1200
const CUT_IN = 2.45;                                 // default paper size of the octagonal punch (Settings › Printing): their 2 x 2 in punch
                                                     // (9 per sheet); the coloured border reaches past it to the gap between pieces
const CUT_MIN = 2.1, CUT_MAX = 2.95;
const MIN_GAP_IN = 0.12;                             // white between two pieces, at least
const USE_W_IN = 8.5 - 2 * 0.3, USE_H_IN = 11 - 2 * 0.45;   // the part of the page the pieces go on (header and footer outside)
const IMAGE_IN = 2.02;                               // default printed size of each photo / design (Settings › Printing)
const IMAGE_MIN = 1.9, IMAGE_MAX = 2.3;
/* The flat front of a finished magnet that people actually see (Settings › Printing): the press rolls the outer part of
   the printed picture over the rounded edge, so a little less than the 2 in face shows. Customer photos are printed so
   that exactly what the photo builder and the order page show (the frame's 600-unit face) lands on this visible front;
   the photo carries on past it, onto the edge (15 Nov 2026: heads with headroom on screen came out touching the edge). */
const VISIBLE_IN = 1.9;
/* printSheet.v: sheets made with an older layout are made again when downloaded (4: photos fitted to the visible front). */
const SHEET_V = 14;   // 14: wider white line between the columns (20 Dec 2026); 13: the punch's cut guides (18 Dec 2026); 12: the gift magnets on the sheet (5 Dec 2026); 11: photos on the edge slide in instead of a mirrored strip
const VISIBLE_MIN = 1.7, VISIBLE_MAX = 2.02;
const SIDE_IN = 0.3;                                 // page margin left/right the rows' spacing is worked out with (unchanged)
/* 20 Dec 2026, Thiago: the white line between two columns was too thin (about 1 mm) to cut along precisely. The columns
   now sit a little further apart (page margin 0.25 in instead of 0.3 in, still inside the Canon's printable area) and
   the colour around each piece stops 0.05 in before the middle of that gap, so a white line of 0.1 in (2.5 mm) stays
   between two columns. The rows stay as they were. */
const COL_SIDE_IN = 0.25;
const COL_WHITE_IN = 0.1;
const PAGE_PT = { w: 8.5 * 72, h: 11 * 72 };         // 612 x 792
const SVG_UNITS = 600;                               // the frames' coordinate system = the 2 in face
const SCALE = FACE_PX / SVG_UNITS;                   // 2 px per unit
const MAX_TILES = 450;                               // 50 sheets: more than any pack x qty the shop sells
const JPEG = { quality: 93, chromaSubsampling: "4:4:4" };
const URL_TTL_MS = 60 * 60 * 1000;
const CONCURRENCY = 4;

const r6 = (v) => Math.round(v * 1e6) / 1e6;
/** A valid cut size in inches (falls back to the default). */
function cutSize(v) {
  const n = Number(v);
  return Number.isFinite(n) && n >= CUT_MIN && n <= CUT_MAX ? n : CUT_IN;
}
/** A valid visible front size in inches (falls back to the default). */
function visibleSize(v) {
  const n = Number(v);
  return Number.isFinite(n) && n >= VISIBLE_MIN && n <= VISIBLE_MAX ? n : VISIBLE_IN;
}
/** A valid printed image size in inches (falls back to the default). */
function imageSize(v) {
  const n = Number(v);
  return Number.isFinite(n) && n >= IMAGE_MIN && n <= IMAGE_MAX ? n : IMAGE_IN;
}
/**
 * Everything about the sheet for a cut size and image size: points for the PDF, pixels for the artwork.
 * {cut, image, face, gap, cutPt, artPt, artPx, gapPt, left, top}
 */
function geometry(cutIn, imageIn, visibleIn) {
  const cut = cutSize(cutIn);
  const image = Math.min(imageSize(imageIn), cut);
  const artPx = Math.round(image * DPI);
  const visPx = Math.min(artPx, Math.round(visibleSize(visibleIn) * DPI));   // customer photos: what the preview shows
  // as many pieces as fit (3 x 3 for a piece up to 2.55 in, 2 x 3 for a bigger one like their 2.8 in punch)
  const cols = Math.max(1, Math.min(COLS, Math.floor((USE_W_IN + MIN_GAP_IN) / (cut + MIN_GAP_IN))));
  const rows = Math.max(1, Math.min(ROWS, Math.floor((USE_H_IN + MIN_GAP_IN) / (cut + MIN_GAP_IN))));
  const gx = cols > 1 ? (8.5 - 2 * SIDE_IN - cols * cut) / (cols - 1) : 0.5, gy = rows > 1 ? (USE_H_IN - rows * cut) / (rows - 1) : 0.5;
  const gap = Math.min(0.5, gx, gy);                 // between two rows (and the columns' smallest)
  // between two columns: as wide as the narrower side margins allow, never less than between two rows
  const gxCol = cols > 1 ? (8.5 - 2 * COL_SIDE_IN - cols * cut) / (cols - 1) : 0.5;
  const gapX = Math.max(gap, Math.min(0.5, gxCol));
  const cutPt = cut * 72, gapPt = gap * 72, gapXPt = gapX * 72, artPt = artPx / DPI * 72;
  const gridW = cols * cutPt + (cols - 1) * gapXPt, gridH = rows * cutPt + (rows - 1) * gapPt;
  return { cut, image: r6(artPx / DPI), face: FACE_IN, visible: r6(visPx / DPI), visPx, gap: r6(gap), gapX: r6(gapX), cutPt: r6(cutPt), artPt: r6(artPt), artPx, gapPt: r6(gapPt), gapXPt: r6(gapXPt),
    cols, rows, perPage: cols * rows, left: r6((PAGE_PT.w - gridW) / 2), top: r6((PAGE_PT.h - gridH) / 2 + 6) };
}

const ALIASES = { classic: "white", polaroid: "instant", honey: "honeycomb", scallop: "lace", autumn: "fall", starry: "baby" };
const NONE_FRAME = { id: "none", name: "No border", window: [0, 0, 600, 600], shape: "rect", caption: null };

const toInt = (v, d = 0) => (Number.isFinite(Number(v)) ? Math.max(0, Math.floor(Number(v))) : d);
const frameId = (id) => { const k = String(id || "none").trim(); return ALIASES[k] || k || "none"; };

/** Number of sheet pages for n tiles. */
function pageCount(n, perPage = PER_PAGE) { return n > 0 ? Math.ceil(n / perPage) : 0; }

/**
 * The 9 pieces of a sheet, in points: {i, col, row, x, y, size} is the piece the punch cuts, art {x, y, size} the
 * printed image centred in it (white paper around), face {x, y, size} the 2 in magnet face.
 */
function tilePositions(cutIn, imageIn) {
  const g = geometry(cutIn, imageIn);
  const b = (g.artPt - g.cutPt) / 2, f = (g.cutPt - FACE_IN * 72) / 2;
  const out = [];
  for (let i = 0; i < g.perPage; i++) {
    const col = i % g.cols, row = Math.floor(i / g.cols);
    const x = g.left + col * (g.cutPt + g.gapXPt), y = g.top + row * (g.cutPt + g.gapPt);
    out.push({ i, col, row, x: r6(x), y: r6(y), size: g.cutPt,
      art: { x: r6(x - b), y: r6(y - b), size: g.artPt }, face: { x: r6(x + f), y: r6(y + f), size: FACE_IN * 72 } });
  }
  return out;
}

/** Which photo (0-based) goes on each of `count` magnets when the pack has `available` photos: they repeat in order. */
function fillIndexes(count, available) {
  if (!available || count <= 0) return [];
  const out = [];
  for (let i = 0; i < count; i++) out.push(i % available);
  return out;
}

/** The photo's window inside the 600 px face, in whole pixels: {x, y, w, h}. */
function windowPx(frame) {
  const [x, y, w, h] = (frame && frame.window) || NONE_FRAME.window;
  const x0 = Math.round(x * SCALE), y0 = Math.round(y * SCALE);
  return { x: x0, y: y0, w: Math.max(1, Math.round((x + w) * SCALE) - x0), h: Math.max(1, Math.round((y + h) * SCALE) - y0) };
}

/**
 * Pure: what to print for an order. {tiles:[{kind:"design", id, collection, slug, title, key} |
 * {kind:"photo", pack, item, n, path, frame, caption, key}], sheets, skipped:[{kind, title, qty, size}], truncated}.
 * `key` is the same for identical tiles, so each unique artwork is rendered and embedded once.
 */
function planTiles(order, photoBorder = null) {
  const tiles = [], skipped = [];
  let pack = 0;
  (order && Array.isArray(order.items) ? order.items : []).forEach((it, index) => {
    if (!it) return;
    const qty = Math.max(1, toInt(it.qty, 1) || 1);
    if (it.kind === "design" && it.id) {
      const id = String(it.id);
      const slug = id.split("/").pop();
      const collection = String(it.collection || id.split("/")[0] || "");
      const border = itemBorder(order, it, index);
      for (let q = 0; q < qty; q++) tiles.push({ kind: "design", id, collection, slug, title: it.title || id, key: `design:${id}`, ...(border ? { border } : {}) });
    } else if (it.kind === "photos") {
      pack += 1;
      const photos = (Array.isArray(it.photos) ? it.photos : []).filter((p) => p && typeof p.path === "string" && p.path);
      const size = (toInt(it.packSize) * qty) || photos.length;
      if (!photos.length) { skipped.push({ kind: "photos", title: it.title || `Photo magnets (${it.packSize || "?"})`, qty, size, reason: "no photos" }); return; }
      const perPhoto = (order.printBorders && order.printBorders.photos) || {};
      fillIndexes(size, photos.length).forEach((j) => {
        const p = photos[j];
        // one colour for this magnet only (the order page's "Border colours"), else the item's, else the photo default
        const own = borderColour(perPhoto[`${index}:${it.photos.indexOf(p)}`], null);
        const border = own || itemBorder(order, it, index) || borderColour(photoBorder, null);
        const frame = frameId(p.frame), caption = String(p.caption || "").trim();
        const crop = Crop.clean(p.crop);
        const capStyle = typeof p.capStyle === "string" && p.capStyle ? p.capStyle : null;
        tiles.push({ kind: "photo", pack, item: index, n: j + 1, path: p.path, frame, caption, crop, capStyle, ...(border ? { border } : {}),
          key: `photo:${p.path}|${frame}|${caption}${capStyle ? `|${capStyle}` : ""}${crop ? `|${crop.x},${crop.y},${crop.z}` : ""}${border ? `|${border}` : ""}` });
      });
    } else if (it.kind === "package" && it.digital) {
      // a design file only: nothing to print
    } else if (it.kind === "package" && typeof it.printFace === "string" && /^prints\//.test(it.printFace)) {
      // a design made in the studio: Hive Admin drew it into a 1200 px picture (assets/designer.js toPng)
      const border = itemBorder(order, it, index);
      const n = toInt(it.size) * qty;
      const key = `face:${it.printFace}${border ? `|${border}` : ""}`;
      for (let q = 0; q < n; q++) tiles.push({ kind: "face", item: index, path: it.printFace, title: it.title || it.id || "Design", key, ...(border ? { border } : {}) });
    } else if (it.kind === "package") {
      skipped.push({ kind: "package", title: it.title || it.id || "Package", qty, size: toInt(it.size) * qty });
    } else if (it.kind === "paper") {
      // bookmarks, stickers and cards have their own sheets (papersheet.js)
    } else if (it.kind === "custom") {
      skipped.push({ kind: "custom", title: it.title || "Custom order", qty: 1, size: toInt(it.magnets) });
    }
  });
  // extra shop designs the owners saved on this order for printing only (2 Dec 2026: gifts; nowhere else, not on the slip)
  extraTiles(order && order.printExtras, borderColour(order && order.printBorders && order.printBorders.all, null)).forEach((t) => tiles.push(t));
  // the gift magnets chosen for this order (gifts.js, 5 Dec 2026), last: print sheet only, never the slip
  require("./gifts").tilesOf(order).forEach((t) => tiles.push(t));
  const truncated = tiles.length > MAX_TILES;
  const list = truncated ? tiles.slice(0, MAX_TILES) : tiles;
  return { tiles: list, sheets: pageCount(list.length), skipped, truncated, total: tiles.length };
}

/* ---------- "Print together" (Hive Admin, Orders: several orders on shared sheets) ---------- */
const LOGO_STYLES = { cream: "#FFF6E5", honey: "#F2A81D" };
const MAX_BATCH_ORDERS = 30, MAX_LOGOS = 45, MAX_EXTRAS = 90;
/** The shop's logo magnet (assets/print/_shop/logo-<style>.jpg, tools/logo_faces.py), its own colour all round. */
function logoTile(style) {
  const s = LOGO_STYLES[style] ? style : "cream";
  return { kind: "design", id: `_shop/logo-${s}`, collection: "_shop", slug: `logo-${s}`, title: "Logo magnet", key: `design:_shop/logo-${s}`, border: LOGO_STYLES[s], label: "Logo" };
}
/** Pure: [{id: "collection/slug", qty, title?}] -> the extra shop designs the owner put on the sheets (29 Nov 2026), at most
 * MAX_EXTRAS pieces; ids not shaped like a design are dropped. */
function cleanExtras(list) {
  const out = [];
  let left = MAX_EXTRAS;
  for (const x of Array.isArray(list) ? list : []) {
    const id = String((x && x.id) || "");
    if (!/^[a-z0-9_-]+\/[a-z0-9_-]+$/i.test(id)) continue;
    const qty = Math.min(left, Math.max(0, toInt(x.qty, 1)));
    if (!qty) continue;
    const border = borderColour(x && x.border, null);   // its own border colour, else the order's / the sheet's
    out.push({ id, qty, title: String((x && x.title) || id).slice(0, 80), ...(border ? { border } : {}) });
    left -= qty;
    if (!left) break;
  }
  return out;
}
function extraTiles(extras, fallbackBorder = null) {
  const tiles = [];
  for (const x of cleanExtras(extras)) {
    const [collection, slug] = x.id.split("/");
    const border = x.border || fallbackBorder;
    for (let i = 0; i < x.qty; i++) tiles.push({ kind: "design", id: x.id, collection, slug, title: x.title, key: `design:${x.id}`, label: "Extra", ...(border ? { border } : {}) });
  }
  return tiles;
}
/**
 * Pure: the magnets of several orders, one after the other on shared sheets (each piece labelled with its order
 * number), then any extra designs the owner added, then exactly `logos` logo magnets (none unless asked).
 * {tiles, sheets, skipped, truncated, total, numbers, logos, extras, spaces}.
 */
function planBatch(entries, { logos = 0, logoStyle = "cream", extras = [], perPage = PER_PAGE, photoBorder = null } = {}) {
  const tiles = [], skipped = [], numbers = [];
  for (const e of entries || []) {
    const order = (e && e.order) || {};
    const num = String(order.number || e.id || "");
    numbers.push(num);
    const p = planTiles(order, photoBorder);
    p.tiles.forEach((t) => tiles.push({ ...t, label: t.label === "Extra" ? "Extra" : num, order: num }));
    p.skipped.forEach((x) => skipped.push({ ...x, order: num }));
  }
  const more = extraTiles(extras);
  more.forEach((t) => tiles.push(t));
  const n = Math.min(MAX_LOGOS, toInt(logos));
  for (let i = 0; i < n; i++) tiles.push(logoTile(logoStyle));
  const truncated = tiles.length > MAX_TILES;
  const list = truncated ? tiles.slice(0, MAX_TILES) : tiles;
  const sheets = pageCount(list.length, perPage);
  const extraSheets = [...new Set(list.map((t, i) => (t.label === "Extra" ? Math.floor(i / perPage) + 1 : 0)).filter(Boolean))];
  return { tiles: list, sheets, skipped, truncated, total: tiles.length, numbers, logos: n, extras: list.filter((t) => t.label === "Extra").length, extraSheets, spaces: sheets * perPage - list.length };
}

/** Which sheet and slot each tile lands on: [{page, slot, ...tile}]. */
function placeTiles(tiles, perPage = PER_PAGE) {
  return tiles.map((t, i) => ({ ...t, page: Math.floor(i / perPage), slot: i % perPage }));
}

/** Two files: the magnets (glossy photo paper) and the packing slip (plain paper). */
function fileName(order, which) {
  return `${String((order && order.number) || "order").replace(/[^\w-]+/g, "-")}-${which === "slip" ? "packing-slip" : "magnets"}.pdf`;
}
function storagePath(orderId, which) { return `orders/${orderId}/${which === "slip" ? "packing-slip" : "print-sheet"}.pdf`; }

/* ---------- packing slip text (pure) ---------- */
function addressLines(sh) {
  sh = sh || {};
  const a = sh.address || {};
  const cityLine = [a.city, [a.state, a.postal_code].filter(Boolean).join(" ")].filter(Boolean).join(", ");
  return [sh.name, a.line1, a.line2, cityLine, a.country && a.country !== "US" ? a.country : ""].map((s) => String(s || "").trim()).filter(Boolean);
}

function magnetCount(order) {
  return (order.items || []).reduce((n, it) => {
    if (!it) return n;
    const qty = Math.max(1, toInt(it.qty, 1) || 1);
    if (it.kind === "design") return n + qty;
    if (it.kind === "photos") return n + (toInt(it.packSize) * qty || (it.photos || []).length);
    if (it.kind === "package") return n + toInt(it.size) * qty;
    if (it.kind === "custom") return n + toInt(it.magnets);
    return n;
  }, 0);
}

/** Rows for the slip: [{qty, title, sub, lines:[...]}], with a frames map {id -> frame} for the names. */
function slipRows(order, frames = {}) {
  const frameOf = (id) => frames[frameId(id)] || (frameId(id) === "none" ? NONE_FRAME : null);
  return (order.items || []).filter(Boolean).map((it) => {
    const qty = Math.max(1, toInt(it.qty, 1) || 1);
    if (it.kind === "design") return { qty, title: it.title || it.id || "Design", sub: `${titleCase(it.collection || String(it.id || "").split("/")[0])} · 2 × 2 in magnet`, lines: [] };
    if (it.kind === "photos") {
      const photos = (it.photos || []).filter(Boolean);
      const size = toInt(it.packSize) * qty || photos.length;
      const lines = photos.map((p, j) => {
        const f = frameOf(p.frame);
        const cap = FM.captionText(f || NONE_FRAME, p.caption, p.capStyle);
        const rep = photos.length && size > photos.length ? Math.floor(size / photos.length) + (j < size % photos.length ? 1 : 0) : 1;
        return `${j + 1}. ${f ? f.name : frameId(p.frame)}${cap ? ` · “${cap}”` : ""}${rep > 1 ? ` ×${rep}` : ""}`;
      });
      return { qty, title: `Photo magnets, ${toInt(it.packSize) || photos.length}-pack`, sub: `${size} magnets${photos.length && size > photos.length ? ` from ${photos.length} photos (they repeat in order)` : ""}`, lines };
    }
    if (it.kind === "paper") return { qty, title: it.title || it.id, sub: `${it.typeName} · ${it.size}${it.set ? ` · set of ${it.set.length}` : ""}`, lines: it.custom && it.words ? [`“${it.words}”`] : [] };
    if (it.kind === "package") return { qty, title: it.title || it.id || "Package", sub: it.addresses ? `mail to ${toInt(it.addresses)} addresses from the customer's list` : `${toInt(it.size)} custom magnets · artwork by email${it.style ? ` · style ${String(it.style).replace(/^sc:/, "")}` : ""}`, lines: [] };
    return { qty: 1, title: it.title || "Custom order", sub: "Made to order", lines: [] };
  });
}
function titleCase(s) { return String(s || "").split(/[-_\s]+/).filter(Boolean).map((w) => w[0].toUpperCase() + w.slice(1)).join(" "); }

function fmtDate(iso) {
  const t = Date.parse(iso || "");
  const d = Number.isFinite(t) ? new Date(t) : new Date();
  try { return d.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric", timeZone: "America/New_York" }); } catch (e) { return d.toISOString().slice(0, 10); }
}

/* ---------- fonts for librsvg (sharp) ---------- */
let fontconfigReady = false;
/** Points fontconfig at ./fonts (a filled-in copy of fonts/fonts.conf in /tmp). Must run before sharp is loaded. */
function ensureFontconfig() {
  if (fontconfigReady) return;
  fontconfigReady = true;
  try {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), "lhh-fontconfig-"));   // its own folder, nobody can prepare it before
    fs.mkdirSync(path.join(dir, "cache"), { recursive: true });
    const tpl = fs.readFileSync(path.join(FM.FONTS_DIR, "fonts.conf"), "utf8");
    const conf = tpl.replace("@FONTS_DIR@", FM.FONTS_DIR).replace("@CACHE_DIR@", path.join(dir, "cache"));
    fs.writeFileSync(path.join(dir, "fonts.conf"), conf);
    process.env.FONTCONFIG_FILE = path.join(dir, "fonts.conf");
    process.env.FONTCONFIG_PATH = dir;
  } catch (err) {
    console.warn("[printsheet] fontconfig setup failed; captions may use a fallback font", err && err.message);
  }
}

let sharpMod = null, pdfkitMod = null;
function loadSharp() {
  if (!sharpMod) { ensureFontconfig(); sharpMod = require("sharp"); sharpMod.cache(false); sharpMod.concurrency(2); }
  return sharpMod;
}
function loadPdfkit() { return pdfkitMod || (pdfkitMod = require("pdfkit")); }

/* ---------- fetching ---------- */
const frameCache = new Map();   // url -> Promise<Buffer|string>
async function fetchBuffer(url, fetchImpl) {
  const res = await (fetchImpl || fetch)(url, { headers: { "User-Agent": "LittleHiveHouse-printsheet/1" } });
  if (!res.ok) throw new Error(`HTTP ${res.status} for ${url}`);
  return Buffer.from(await res.arrayBuffer());
}
function cached(url, fetchImpl) {
  if (!frameCache.has(url)) {
    const p = fetchBuffer(url, fetchImpl).catch((err) => { frameCache.delete(url); throw err; });
    frameCache.set(url, p);
  }
  return frameCache.get(url);
}

async function loadFrames(ctx) {
  try {
    const buf = await cached(`${ctx.site}/assets/frames/frames.json`, ctx.fetchImpl);
    const list = JSON.parse(buf.toString("utf8"));
    const map = {};
    (Array.isArray(list) ? list : []).forEach((f) => { if (f && f.id) map[f.id] = f; });
    if (!map.none) map.none = NONE_FRAME;
    return map;
  } catch (err) {
    ctx.warn(`The frame list could not be loaded (${err.message}); photos are printed without their frames.`);
    return { none: NONE_FRAME };
  }
}

/** The inside of a frame SVG (everything between the root tags), or "" for none. */
async function frameInner(id, ctx) {
  if (!id || id === "none") return "";
  const svg = (await cached(`${ctx.site}/assets/frames/${encodeURIComponent(id)}.svg`, ctx.fetchImpl)).toString("utf8");
  return svg.replace(/^[\s\S]*?<svg[^>]*>/, "").replace(/<\/svg>\s*$/, "");
}

/** The overlay drawn over the photo: frame + fitted caption, on the 600 px face with the frames' 600-unit viewBox. */
function overlaySvg(inner, captionMarkup) {
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${FACE_PX}" height="${FACE_PX}" viewBox="0 0 ${SVG_UNITS} ${SVG_UNITS}">${inner}${captionMarkup}</svg>`;
}

/** A readable stand-in tile when the artwork can't be made, so the sheet still prints and the owner sees why. */
function placeholderSvg(lines) {
  const text = lines.slice(0, 4).map((s, i) => `<text x="300" y="${270 + i * 40}" text-anchor="middle" ${FM.FONTS.jost.attrs} font-size="${i ? 22 : 28}" fill="${i ? "#6B5A48" : "#2B2118"}">${FM.esc(s)}</text>`).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${FACE_PX}" height="${FACE_PX}" viewBox="0 0 600 600"><rect width="600" height="600" fill="#FFF6E5"/>` +
    `<rect x="60" y="60" width="480" height="480" fill="none" stroke="#E2B252" stroke-width="3" stroke-dasharray="10 8"/>${text}</svg>`;
}

/* ---------- photo touch-up (pure numbers, then sharp) ----------
   Phone photos look bright on a screen and come out lighter or flatter on paper. Every customer photo gets a gentle,
   automatic touch-up before it is printed (Settings › Printing can turn it off):
     levels    the darkest and brightest 0.5% become black and white (removes haze, fixes washed-out photos)
     exposure  pulled towards a mid brightness: an overexposed photo is darkened a little, a dark one lifted a little
     colour    +10% saturation and +6% contrast, because ink on paper is less vivid than a screen
     detail    a light sharpen for the small 2 in size */
const ENHANCE = { target: 118, minBrightness: 0.84, maxBrightness: 1.12, saturation: 1.1, contrast: 1.06, sharpen: 1.0 };
/** Pure: the touch-up for a photo whose average brightness (0-255, after levels) is `mean`. */
function enhanceParams(mean) {
  const n = Number(mean), m = Math.max(1, Number.isFinite(n) ? n : ENHANCE.target);
  const brightness = Math.min(ENHANCE.maxBrightness, Math.max(ENHANCE.minBrightness, Math.sqrt(ENHANCE.target / m)));
  return { brightness: Math.round(brightness * 1000) / 1000, saturation: ENHANCE.saturation, contrast: ENHANCE.contrast,
    offset: Math.round(-128 * (ENHANCE.contrast - 1) * 100) / 100, sharpen: ENHANCE.sharpen };
}
const luma = (st) => 0.2126 * st.channels[0].mean + 0.7152 * st.channels[1].mean + 0.0722 * st.channels[2].mean;

/** raw RGB {data, info} -> touched-up raw RGB {data, info}. */
async function enhancePhoto(sharp, img) {
  const raw = { raw: { width: img.info.width, height: img.info.height, channels: 3 } };
  const lev = await sharp(img.data, raw).normalise({ lower: 0.5, upper: 99.5 }).raw().toBuffer({ resolveWithObject: true });
  const p = enhanceParams(luma(await sharp(lev.data, raw).stats()));
  return sharp(lev.data, raw).modulate({ brightness: p.brightness, saturation: p.saturation })
    .linear(p.contrast, p.offset).sharpen({ sigma: p.sharpen }).raw().toBuffer({ resolveWithObject: true });
}

/** The 600 px face -> the printed image (IMAGE_IN, a hair bigger than the face so its rounded edge is covered). */
async function toPrint(sharp, faceJpeg, px) {
  return px === FACE_PX ? faceJpeg : sharp(faceJpeg).resize(px, px, { fit: "fill", kernel: "lanczos3" }).jpeg(JPEG).toBuffer();
}
/** How to fill printed picture where the photo itself has run out: the border colour, or the picture mirrored when the
 *  border follows the picture ("auto"). Never the edge pixels repeated: that made stripes (16 Nov 2026). */
function fillFor(border) {
  const c = borderColour(border, null);
  if (!c || c === AUTO) return { extendWith: "mirror" };
  const n = parseInt(c.slice(1), 16);
  return { extendWith: "background", background: { r: (n >> 16) & 255, g: (n >> 8) & 255, b: n & 255 } };
}
/** A customer photo's face (frame and caption included) -> the printed image: the whole face on the visible front
 *  (geo.visPx), its edge colours carried on out to the printed size (geo.artPx) for the part that rolls over the edge. */
async function toPrintVisible(sharp, faceJpeg, geo) {
  if (!geo.visPx || geo.visPx >= geo.artPx) return toPrint(sharp, faceJpeg, geo.artPx);
  const a = Math.floor((geo.artPx - geo.visPx) / 2), b = geo.artPx - geo.visPx - a;
  const small = await sharp(faceJpeg).resize(geo.visPx, geo.visPx, { fit: "fill", kernel: "lanczos3" }).toBuffer();
  return sharp(small).extend({ top: a, left: a, bottom: b, right: b, extendWith: "mirror" }).jpeg(JPEG).toBuffer();
}
/** A full-bleed customer photo (no frame) -> the printed image: the chosen part (crop) exactly on the visible front, and
 *  the real photo around it on the part that rolls over the edge (edge pixels repeated only where the photo ends). */
async function fullPhotoPrint(sharp, buf, opts, W, H, crop, geo, enhance, warn, border) {
  const reg = Crop.regionPx(W, H, FACE_PX, FACE_PX, crop);
  const vis = geo.visPx && geo.visPx < geo.artPx ? geo.visPx : geo.artPx, art = geo.artPx;
  let s = vis / reg.width;                                    // printed px per photo px
  /* The part that rolls over the edge needs real photo around the chosen square. When the square sits right on the
     photo's edge (the sky at the very top) there is none, and mirroring it showed a doubled sky on the edge of the
     front (5 Dec 2026). So the picture slides inward by that thin ring, or, when the photo is too small for it, zooms
     in just enough: at most a few percent, and never a copied strip. */
  if (art / s > Math.min(W, H)) s = art / Math.min(W, H);
  const half = art / (2 * s);
  const cx = Math.min(W - half, Math.max(half, reg.left + reg.width / 2)), cy = Math.min(H - half, Math.max(half, reg.top + reg.height / 2));
  const L = Math.max(0, Math.floor(cx - half)), T = Math.max(0, Math.floor(cy - half));
  const R = Math.min(W, Math.ceil(cx + half)), B = Math.min(H, Math.ceil(cy + half));
  const outW = Math.max(1, Math.min(art, Math.round((R - L) * s))), outH = Math.max(1, Math.min(art, Math.round((B - T) * s)));
  let img = await sharp(buf, opts).rotate().extract({ left: L, top: T, width: R - L, height: B - T })
    .resize(outW, outH, { fit: "fill", kernel: "lanczos3" })
    .flatten({ background: "#FFFFFF" }).toColourspace("srgb").removeAlpha().raw().toBuffer({ resolveWithObject: true });
  if (enhance) { try { img = await enhancePhoto(sharp, img); } catch (err) { warn(err); } }
  const padL = Math.max(0, Math.min(art - outW, Math.round((L - (cx - half)) * s))), padT = Math.max(0, Math.min(art - outH, Math.round((T - (cy - half)) * s)));
  return sharp(img.data, { raw: { width: img.info.width, height: img.info.height, channels: img.info.channels } })
    // rounding only (a pixel at most): mirrored, so the picture stays a full square of photo
    .extend({ left: padL, top: padT, right: art - outW - padL, bottom: art - outH - padT, extendWith: "mirror" }).jpeg(JPEG).toBuffer();
}

/* ---------- rendering tiles (sharp) ---------- */
async function renderDesign(tile, ctx) {
  const sharp = loadSharp();
  // the 1200 px print render (tools/print_art.py) when there is one, else the 600 px website picture
  const base = `${ctx.site}/assets/%s/${encodeURIComponent(tile.collection)}/${encodeURIComponent(tile.slug)}`;
  let face;
  try {
    const buf = await fetchBuffer(base.replace("%s", "print") + ".jpg", ctx.fetchImpl)
      .catch(() => fetchBuffer(base.replace("%s", "art") + ".webp", ctx.fetchImpl));
    face = await sharp(buf, { failOn: "none" }).resize(FACE_PX, FACE_PX, { fit: "fill", kernel: "lanczos3" })
      .flatten({ background: "#FFFFFF" }).jpeg(JPEG).toBuffer();
  } catch (err) {
    ctx.warn(`Design "${tile.title}" (${tile.id}) could not be fetched from the site: ${err.message}. Its tile is a placeholder.`);
    face = await sharp(Buffer.from(placeholderSvg(["Missing artwork", tile.title, tile.id]))).jpeg(JPEG).toBuffer();
  }
  return toPrint(sharp, face, ctx.geo.artPx);
}

/** A studio design's print picture (orders' printFace, made in Hive Admin): stretched to the face like a shop design. */
async function renderFace(tile, ctx) {
  const sharp = loadSharp();
  let face;
  try {
    const buf = await ctx.readPhoto(tile.path);
    face = await sharp(buf, { failOn: "none" }).resize(FACE_PX, FACE_PX, { fit: "cover", kernel: "lanczos3" }).flatten({ background: "#FFFFFF" }).jpeg(JPEG).toBuffer();
  } catch (err) {
    ctx.warn(`The design picture of "${tile.title}" could not be read (${err.message}). Open the order and tap “Make the print file” again.`);
    face = await sharp(Buffer.from(placeholderSvg(["Missing design", tile.title]))).jpeg(JPEG).toBuffer();
  }
  return toPrint(sharp, face, ctx.geo.artPx);
}
const renderTile = (t, ctx) => (t.kind === "design" ? renderDesign(t, ctx) : t.kind === "face" ? renderFace(t, ctx) : renderPhoto(t, ctx));

async function renderPhoto(tile, ctx) {
  const sharp = loadSharp();
  const frame = ctx.frames[tile.frame] || null;
  if (!frame) ctx.warn(`Photo ${tile.n} (pack ${tile.pack}): unknown frame "${tile.frame}", printed without a frame.`);
  const f = frame || ctx.frames.none || NONE_FRAME;
  const win = windowPx(f);
  const label = `Photo ${tile.n}${tile.pack > 1 || ctx.packs > 1 ? ` (pack ${tile.pack})` : ""}`;
  let photoLayer = null;
  try {
    const buf = await ctx.readPhoto(tile.path);
    // the part the customer chose (crop.js), in the photo's upright pixels; no crop = centred, just covering the window
    const opts = { failOn: "none", limitInputPixels: 120e6, animated: false };
    const meta = await sharp(buf, opts).metadata();
    const turned = (meta.orientation || 1) >= 5;
    const W = turned ? meta.height : meta.width, H = turned ? meta.width : meta.height;
    if (f.id === "none") {
      const g = ctx.geo;
      const art = await fullPhotoPrint(sharp, buf, opts, W, H, tile.crop, g, ctx.enhance,
        (err) => ctx.warn(`${label}: the automatic touch-up failed (${err.message}); printed as uploaded.`), tile.border || ctx.border);
      const cap = FM.captionSvg(f, tile.caption, tile.capStyle);
      if (!cap) return art;
      // the caption sits where the preview shows it: on the visible front
      const vis = Math.min(g.visPx || g.artPx, g.artPx), off = Math.floor((g.artPx - vis) / 2);
      const layer = await sharp(Buffer.from(overlaySvg("", cap))).resize(vis, vis, { fit: "fill" }).png().toBuffer();
      return sharp(art).composite([{ input: layer, left: off, top: off }]).jpeg(JPEG).toBuffer();
    }
    const reg = Crop.regionPx(W, H, win.w, win.h, tile.crop);
    let img = await sharp(buf, opts).rotate().extract(reg)
      .resize(win.w, win.h, { fit: "fill", kernel: "lanczos3" })
      .flatten({ background: "#FFFFFF" }).toColourspace("srgb").removeAlpha().raw().toBuffer({ resolveWithObject: true });
    if (ctx.enhance) {
      try { img = await enhancePhoto(sharp, img); } catch (err) { ctx.warn(`${label}: the automatic touch-up failed (${err.message}); printed as uploaded.`); }
    }
    photoLayer = { input: img.data, raw: { width: img.info.width, height: img.info.height, channels: img.info.channels }, left: win.x, top: win.y };
  } catch (err) {
    ctx.warn(/\.hei[cf]$/i.test(tile.path)
      ? `${label} is an iPhone HEIC file, which the print server can't open. Its tile is a placeholder: open “Original photo” on the order page, save it as a JPG and print it by hand.`
      : `${label} could not be read (${err.message}). Its tile is a placeholder: download the photo from the admin and print it by hand.`);
    const ph = await sharp(Buffer.from(placeholderSvg([`${label} could not be read`, "Download it from the admin", "and print it by hand", path.basename(tile.path)]))).jpeg(JPEG).toBuffer();
    return toPrint(sharp, ph, ctx.geo.artPx);
  }
  const layers = [photoLayer];
  const captionMarkup = FM.captionSvg(f, tile.caption, tile.capStyle);
  let inner = "";
  if (f.id !== "none") {
    try { inner = await frameInner(f.id, ctx); } catch (err) { ctx.warn(`${label}: the "${f.name || f.id}" frame could not be loaded (${err.message}); printed without it.`); }
  }
  if (inner || captionMarkup) layers.push({ input: Buffer.from(overlaySvg(inner, captionMarkup)), left: 0, top: 0 });
  const face = await sharp({ create: { width: FACE_PX, height: FACE_PX, channels: 3, background: "#FFFFFF" } }).composite(layers).jpeg(JPEG).toBuffer();
  return toPrintVisible(sharp, face, ctx.geo);
}

async function pool(items, n, fn) {
  let i = 0;
  const workers = Array.from({ length: Math.min(n, items.length) }, async () => {
    while (i < items.length) { const k = i++; await fn(items[k], k); }
  });
  await Promise.all(workers);
}

/* ---------- the PDF (pdfkit) ---------- */
function registerFonts(doc) {
  const fonts = {};
  const tryFont = (name, key) => { try { fs.accessSync(FM.fontFile(key)); doc.registerFont(name, FM.fontFile(key)); fonts[name] = name; } catch (e) { fonts[name] = null; } };
  tryFont("Body", "jost");
  tryFont("Head", "dms");
  tryFont("Caps", "jos");
  return { body: fonts.Body || "Helvetica", head: fonts.Head || "Helvetica-Bold", caps: fonts.Caps || "Helvetica-Bold" };
}

/** Pure: the coloured square drawn behind a picture (any border but white): the piece the punch cuts plus a little extra
 * all round, so a punch a little off centre still cuts that colour, while some white stays between two pieces. Points. */
function borderRect(slot, geo, labels = false) {
  // as far into the white between two pieces as it goes (a thin line stays), so a punch well off centre still cuts colour
  const extra = Math.max(0, Math.min(0.2 * 72, geo.gapPt / 2 - 0.02 * 72));
  // sideways it stops earlier, so a wider white line stays between two columns to cut along (20 Dec 2026)
  const gapX = geo.gapXPt || geo.gapPt;
  const ex = Math.max(0, Math.min(0.2 * 72, gapX / 2 - COL_WHITE_IN * 72 / 2));
  // sheets with order numbers under the pieces ("Print together"): the colour stops at the cut above and below, so the
  // white between two rows stays free for the number (29 Nov 2026: it was printing on top of the colour)
  const ey = labels ? Math.max(0, Math.min(extra, geo.gapPt / 2 - LABEL_ROOM_PT / 2)) : extra;
  const w = r6(slot.size + 2 * ex), h = r6(slot.size + 2 * ey);
  return { x: r6(slot.x - ex), y: r6(slot.y - ey), size: w, w, h };
}
/* Where the front of the magnet starts (5 Dec 2026, Thiago): a tiny corner mark on each corner of the 2 in face, the
   line between what goes on the front and the paper that rolls over the edge to the back. Each mark is an "L" whose
   point is the face's corner and whose two arms lie right on the face's edges, on the fold itself (5 Dec 2026: arms
   running outward would end up on the back of the magnet).
   Only where it's needed: when the border and the picture's edge look alike (a cream verse on cream paper); where they
   differ (a photo in a black border) the edge already shows and the marks stay off. */
const MARK_ARM = 0.05 * 72;                          // each arm, about 1.3 mm
const MARK_W = 0.35;                                 // line width, pt
const MARK_ALIKE = 60;                               // RGB distance under which border and picture edge look the same
/** Pure: the short lines of the 4 corner marks of a piece's face, [x1, y1, x2, y2] in points. */
function cornerMarks(slot) {
  const f = slot.face || slot, a = MARK_ARM, out = [];
  for (const [x, sx] of [[f.x, -1], [f.x + f.size, 1]]) for (const [y, sy] of [[f.y, -1], [f.y + f.size, 1]]) {
    out.push([r6(x), r6(y), r6(x - sx * a), r6(y)], [r6(x), r6(y), r6(x), r6(y - sy * a)]);
  }
  return out;
}
const rgbOf = (c) => { const m = /^#([0-9a-f]{6})$/i.exec(c || ""); if (!m) return null; const n = parseInt(m[1], 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; };
/** Pure: whether a piece needs the marks: its border and its picture's edge look alike (or the edge isn't known). */
function needsMarks(border, edge) {
  const a = rgbOf(border), b = rgbOf(edge);
  if (!a || !b) return true;
  return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) < MARK_ALIKE;
}
/** Pure: a colour for the marks that shows on `bg` (white on dark colours, dark grey on light ones). */
function markColour(bg) {
  const c = rgbOf(bg);
  if (!c) return "#7A7A7A";
  return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2] < 110 ? "#FFFFFF" : "#555555";
}
/* Cut guides (18 Dec 2026, Thiago): the punch cuts an octagon 2.84 in from flat side to flat side (his test sheet, letter
   D), whose 4 diagonal sides pass right through the corners of the 2 in face. Each piece gets those 4 diagonals as a thin
   grey line: laid on the punch window's diagonals, the cut comes out centred, and then the cut paper's corners sit in
   the press mould's corners. The punch is wider than the space between two pieces, so each piece's lines stop halfway
   to its neighbour (the diagonals of two pieces meet there, like a lattice) and the straight sides aren't drawn. */
const PUNCH_IN = 2.84;
const GUIDE_W = 0.4, GUIDE_COLOUR = "#9A9A9A";
/** Pure: a piece's cut guide in points: {poly: the punch's 8 corners, clip: {x, y, w, h} the piece's half of the gaps}. */
function cutGuide(slot, geo, punchIn = PUNCH_IN) {
  const f = slot.face || slot, cx = f.x + f.size / 2, cy = f.y + f.size / 2;
  const h = punchIn * 72 / 2, k = (punchIn - FACE_IN) * 72;            // diagonals through the face's corners
  const poly = [[-h + k, -h], [h - k, -h], [h, -h + k], [h, h - k], [h - k, h], [-h + k, h], [-h, h - k], [-h, -h + k]]
    .map(([x, y]) => [r6(cx + x), r6(cy + y)]);
  const hx = (slot.size + (geo.gapXPt || geo.gapPt)) / 2, hy = (slot.size + geo.gapPt) / 2;
  return { poly, clip: { x: r6(cx - hx), y: r6(cy - hy), w: r6(2 * hx), h: r6(2 * hy) } };
}
const LABEL_ROOM_PT = 8;   /* the white band kept for an order number (5.5 pt type plus a little air) */
/* Border = the paper around each picture, which wraps over the edge of the magnet. Any colour: Settings › Printing has the
   default, an order (printBorders {all, items: {<item index>: colour}}) or a test sheet can change it per item. */
const WHITE = "#FFFFFF";
const NAMED = { white: "#FFFFFF", black: "#000000" };
const AUTO = "auto";                                 // the colour of each picture's own edge (edgeColour)
const PHOTO_BORDER = "#000000";                      // customer photos: black around them by default (Settings › Printing)
/** Pure: "#RRGGBB" for a colour ("#abc", "#aabbcc", "white", "black"), "auto", else `fallback` (white unless given). */
function borderColour(v, fallback = WHITE) {
  if (v === 1 || v === "1") return "#000000";
  if (typeof v !== "string") return fallback;
  const k = v.trim().toLowerCase();
  if (k === AUTO) return AUTO;
  if (NAMED[k]) return NAMED[k];
  let m = /^#?([0-9a-f]{6})$/.exec(k);
  if (m) return `#${m[1].toUpperCase()}`;
  m = /^#?([0-9a-f])([0-9a-f])([0-9a-f])$/.exec(k);
  if (m) return `#${m[1]}${m[1]}${m[2]}${m[2]}${m[3]}${m[3]}`.toUpperCase();
  return fallback;
}
/** Pure: the border an order sets for one of its items (index in order.items), or null for the sheet's default. */
function itemBorder(order, it, index) {
  const pb = order && order.printBorders;
  const per = pb && pb.items && (pb.items[index] !== undefined ? pb.items[index] : pb.items[String(index)]);
  return borderColour(per, null) || borderColour(it && it.border, null) || borderColour(pb && pb.all, null);
}
/** Pure: "#RRGGBB" from the mean of a ring of pixels (raw RGB, n x n): the outermost `ring` pixels on every side. */
function ringMean(data, n, ch, ring) {
  let r = 0, g = 0, b = 0, cnt = 0;
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    if (x >= ring && x < n - ring && y >= ring && y < n - ring) continue;
    const o = (y * n + x) * ch; r += data[o]; g += data[o + 1]; b += data[o + 2]; cnt++;
  }
  const hex = (v) => Math.round(v / cnt).toString(16).padStart(2, "0");
  return `#${hex(r)}${hex(g)}${hex(b)}`.toUpperCase();
}
/** The colour of a printed picture's edge (its outer 3%), for the "auto" border. */
async function edgeColour(sharp, jpeg) {
  const n = 64;
  const { data, info } = await sharp(jpeg).resize(n, n, { fit: "fill" }).removeAlpha().raw().toBuffer({ resolveWithObject: true });
  return ringMean(data, n, info.channels, 2);
}

/** Pure: a name for a colour on the sheet's footer. */
function colourName(c) { return c === WHITE ? "white" : c === "#000000" ? "black" : c === AUTO ? "picture-coloured" : c; }

function drawSheet(doc, F, { order, page, sheets, placed, images, date, geo, border, edges, labels }) {
  doc.addPage({ size: "LETTER", margin: 0 });
  const num = order.number || "";
  const left = labels ? `Little Hive House · ${num}` : `Little Hive House · Order ${num}${order.name ? ` · ${String(order.name).slice(0, 40)}` : ""}`;
  const right = `Sheet ${page + 1} of ${sheets} · ${date} · glossy photo paper · 100% (Actual size)`;
  const L = geo.left;
  doc.font(F.body).fontSize(7.5).fillColor("#2B2118");
  doc.text(left, L, 18, { width: 250, lineBreak: false, ellipsis: true });
  doc.text(right, PAGE_PT.w / 2, 18, { width: PAGE_PT.w / 2 - L, align: "right", lineBreak: false });
  const slots = tilePositions(geo.cut, geo.image);
  const base = borderColour(border), used = new Set();
  for (const t of placed) {
    const img = images.get(t.key);
    const a = slots[t.slot].art;
    let c = t.border || base;
    used.add(c);
    const edge = edges && edges.get(t.key);
    if (c === AUTO) c = edge || WHITE;
    if (c !== WHITE) { const r = borderRect(slots[t.slot], geo, !!labels); doc.rect(r.x, r.y, r.w, r.h).fill(c); }
    if (img) doc.image(img, a.x, a.y, { width: a.size, height: a.size });
    if (needsMarks(c, edge)) for (const m of cornerMarks(slots[t.slot])) doc.moveTo(m[0], m[1]).lineTo(m[2], m[3]).lineWidth(MARK_W).strokeColor(markColour(c)).stroke();
  }
  // the punch's cut guides, on top of everything so they show on any colour
  for (const t of placed) {
    const g = cutGuide(slots[t.slot], geo);
    doc.save().rect(g.clip.x, g.clip.y, g.clip.w, g.clip.h).clip();
    doc.polygon(...g.poly).lineWidth(GUIDE_W).strokeColor(GUIDE_COLOUR).stroke();
    doc.restore();
  }
  // "Print together": the order each piece belongs to, small, in the white space under the piece (outside the cut)
  if (labels) {
    doc.font(F.body).fontSize(5.5).fillColor("#6B5A48");
    for (const t of placed) {
      if (!t.label) continue;
      const sl = slots[t.slot];
      doc.text(t.label, sl.x, sl.y + sl.size + geo.gapPt / 2 - 4, { width: sl.size, align: "center", lineBreak: false });
    }
  }
  doc.font(F.body).fontSize(6.5).fillColor("#8A7A66");
  doc.text(`${placed.length} of ${geo.perPage} magnets · each picture ${geo.image.toFixed(2)} in with ${used.size === 1 ? colourName([...used][0]) : "coloured"} paper around it for the edge · centre the picture in the punch`,
    L, PAGE_PT.h - 26, { width: PAGE_PT.w - 2 * L, align: "center", lineBreak: false });
}

function drawNotesPage(doc, F, warnings) {
  doc.addPage({ size: "LETTER", margins: { top: 54, bottom: 54, left: 54, right: 54 } });
  doc.font(F.head).fontSize(22).fillColor("#2B2118").text("Before you print");
  doc.moveDown(0.3);
  doc.font(F.body).fontSize(11).fillColor("#6B5A48").text("These things need a look. This page is for you, not for the parcel.");
  doc.moveDown(0.8);
  doc.font(F.body).fontSize(11).fillColor("#2B2118");
  warnings.forEach((w) => { doc.text(`•  ${w}`, { indent: 0, paragraphGap: 6 }); });
}

function drawSlip(doc, F, { order, frames, skipped, date }) {
  const M = 54, W = PAGE_PT.w - 2 * M;
  doc.addPage({ size: "LETTER", margins: { top: M, bottom: M, left: M, right: M } });
  const num = order.number || "";
  doc.font(F.head).fontSize(26).fillColor("#2B2118").text("Packing slip", M, M, { width: W / 2, lineBreak: false });
  doc.font(F.body).fontSize(11).fillColor("#2B2118").text(`Order ${num}`, M + W / 2, M + 6, { width: W / 2, align: "right", lineBreak: false });
  doc.fontSize(10).fillColor("#6B5A48").text(date, M + W / 2, M + 22, { width: W / 2, align: "right", lineBreak: false });
  doc.fontSize(10).fillColor("#6B5A48").text("Little Hive House · Handmade fridge magnets · littlehivehouse.com", M, M + 34, { width: W, lineBreak: false });
  let y = M + 56;
  doc.moveTo(M, y).lineTo(M + W, y).lineWidth(1).strokeColor("#F2A81D").stroke();
  y += 18;
  // ship to + questions
  const colW = W / 2 - 10;
  doc.font(F.caps).fontSize(8.5).fillColor("#8A7A66").text("SHIP TO", M, y, { width: colW, characterSpacing: 1.2 });
  doc.text("QUESTIONS?", M + W / 2 + 10, y, { width: colW, characterSpacing: 1.2 });
  y += 14;
  const lines = addressLines(order.shipping);
  doc.font(F.body).fontSize(11.5).fillColor("#2B2118");
  const addrText = lines.length ? lines.join("\n") : "(no address on the order)";
  const addrH = doc.heightOfString(addrText, { width: colW });
  doc.text(addrText, M, y, { width: colW });
  doc.fontSize(10.5).text("support@littlehivehouse.com\nReply to your order email any time.", M + W / 2 + 10, y, { width: colW });
  y += Math.max(addrH, 30) + 22;
  // items
  doc.font(F.caps).fontSize(8.5).fillColor("#8A7A66").text("QTY", M, y, { width: 40, characterSpacing: 1.2 });
  doc.text("ITEM", M + 48, y, { width: W - 48, characterSpacing: 1.2 });
  y += 14;
  doc.moveTo(M, y).lineTo(M + W, y).lineWidth(0.6).strokeColor("#E8DCC8").stroke();
  y += 8;
  const rows = slipRows(order, frames);
  for (const r of rows) {
    if (y > PAGE_PT.h - M - 80) { doc.addPage({ size: "LETTER", margins: { top: M, bottom: M, left: M, right: M } }); y = M; }
    doc.rect(M + 2, y + 2, 9, 9).lineWidth(0.8).strokeColor("#B8A890").stroke();   // tick box
    doc.font(F.body).fontSize(11.5).fillColor("#2B2118").text(String(r.qty), M + 18, y, { width: 26, lineBreak: false });
    doc.text(r.title, M + 48, y, { width: W - 48 });
    y = doc.y;
    doc.fontSize(9.5).fillColor("#6B5A48").text(r.sub, M + 48, y, { width: W - 48 });
    y = doc.y + 2;
    for (const l of r.lines) {
      if (y > PAGE_PT.h - M - 40) { doc.addPage({ size: "LETTER", margins: { top: M, bottom: M, left: M, right: M } }); y = M; }
      doc.fontSize(9.5).fillColor("#2B2118").text(l, M + 60, y, { width: W - 60 });
      y = doc.y + 1;
    }
    y += 8;
    doc.moveTo(M, y).lineTo(M + W, y).lineWidth(0.4).strokeColor("#EFE6D6").stroke();
    y += 8;
  }
  doc.font(F.body).fontSize(10.5).fillColor("#2B2118").text(`${plural(magnetCount(order), "magnet")} in this order.`, M, y, { width: W });
  y = doc.y + 10;
  const special = skipped.filter((s) => s.kind === "package" || s.kind === "custom");
  if (special.length) {
    doc.fontSize(9.5).fillColor("#6B5A48").text(`Not on the print sheets (artwork made by hand): ${special.map((s) => `${s.title}${s.size ? ` (${s.size} magnets)` : ""}`).join(", ")}.`, M, y, { width: W });
    y = doc.y + 10;
  }
  if (order.giftMessage) {
    const msg = String(order.giftMessage).trim();
    doc.font(F.body).fontSize(12);
    const h = doc.heightOfString(msg, { width: W - 40 }) + 40;
    if (y + h > PAGE_PT.h - M) { doc.addPage({ size: "LETTER", margins: { top: M, bottom: M, left: M, right: M } }); y = M; }
    doc.roundedRect(M, y, W, h, 8).fillColor("#FFF6E5").fill();
    doc.font(F.caps).fontSize(8.5).fillColor("#8A7A66").text("GIFT MESSAGE", M + 20, y + 12, { width: W - 40, characterSpacing: 1.2 });
    doc.font(F.body).fontSize(12).fillColor("#2B2118").text(msg, M + 20, y + 26, { width: W - 40 });
    y += h + 12;
  }
  if (order.notes) {
    doc.font(F.caps).fontSize(8.5).fillColor("#8A7A66").text("NOTE FROM THE CUSTOMER", M, y, { width: W, characterSpacing: 1.2 });
    y += 13;
    doc.font(F.body).fontSize(10.5).fillColor("#2B2118").text(String(order.notes).trim(), M, y, { width: W });
    y = doc.y + 12;
  }
  if (y > PAGE_PT.h - M - 50) { doc.addPage({ size: "LETTER", margins: { top: M, bottom: M, left: M, right: M } }); y = M; }
  doc.moveTo(M, y).lineTo(M + W, y).lineWidth(1).strokeColor("#F2A81D").stroke();
  y += 14;
  doc.font(F.head).fontSize(14).fillColor("#2B2118").text("Thank you for shopping small!", M, y, { width: W });
  doc.font(F.body).fontSize(10.5).fillColor("#6B5A48").text("Thank you for supporting our little family business. Every magnet in this package was printed, pressed and packed " +
    "by hand, at home, one small batch at a time. Love how they turned out? A review or a photo of your fridge helps a small shop more than you know.", M, doc.y + 2, { width: W });
}

function plural(n, word) { return `${n} ${word}${n === 1 ? "" : "s"}`; }

function newDoc(title, subject) {
  const PDFDocument = loadPdfkit();
  const doc = new PDFDocument({ size: "LETTER", margin: 0, autoFirstPage: false, pdfVersion: "1.5", compress: true,
    info: { Title: title, Author: "Little Hive House", Subject: subject } });
  const chunks = [];
  const done = new Promise((resolve, reject) => {
    doc.on("data", (c) => chunks.push(c));
    doc.on("end", () => resolve(Buffer.concat(chunks)));
    doc.on("error", reject);
  });
  const state = { pages: 0 };
  doc.on("pageAdded", () => { state.pages++; });     // counts the slip's overflow pages too
  return { doc, done, state, F: registerFonts(doc) };
}

/** Two PDFs: {pdf: the magnets only (or null when nothing prints), slip: notes + packing slip, pages, slipPages}. */
async function assemblePdf({ order, plan, images, warnings, frames, geo, border, edges }) {
  const date = fmtDate(order.paidAt || order.createdAt);
  if (plan.truncated) warnings.push(`This order has ${plan.total} magnets to print but the sheets stop at ${MAX_TILES}. Print the rest from the admin ZIP.`);
  let pdf = null, pages = 0;
  if (plan.sheets) {
    const s = newDoc(`Magnets · Order ${order.number || ""}`, `Fridge magnets, ${geo.perPage} per sheet, ${geo.cut.toFixed(2)} in pieces at 600 dpi`);
    // embed each unique artwork once (openImage), then place it as many times as needed
    const embedded = new Map();
    for (const [key, jpeg] of images) { try { embedded.set(key, s.doc.openImage(jpeg)); } catch (e) { warnings.push(`A tile could not be embedded (${e.message}).`); } }
    const placed = placeTiles(plan.tiles, geo.perPage);
    for (let p = 0; p < plan.sheets; p++) {
      drawSheet(s.doc, s.F, { order, page: p, sheets: plan.sheets, placed: placed.filter((t) => t.page === p), images: embedded, date, geo, border, edges });
    }
    s.doc.end();
    pdf = await s.done;
    pages = s.state.pages;
  }
  const k = newDoc(`Packing slip · Order ${order.number || ""}`, "Packing slip (plain paper)");
  if (warnings.length) drawNotesPage(k.doc, k.F, warnings);
  drawSlip(k.doc, k.F, { order, frames, skipped: plan.skipped, date });
  k.doc.end();
  const slip = await k.done;
  return { pdf, pages, slip, slipPages: k.state.pages };
}

/* ---------- building ---------- */
/** Settings › Printing (settings/store): {cut, enhance}. */
async function printSettings() {
  try {
    const snap = await deps.db().collection("settings").doc("store").get();
    const s = snap.exists ? snap.data() : {};
    return { cut: cutSize(s.printCutIn), image: imageSize(s.printImageIn), visible: visibleSize(s.printVisibleIn), enhance: s.printEnhance === undefined ? true : Number(s.printEnhance) !== 0,
      border: borderColour(s.printBorderColor, Number(s.printBorderBlack) === 1 ? "#000000" : WHITE),
      photoBorder: borderColour(s.printPhotoBorderColor, PHOTO_BORDER) };
  } catch (err) {
    console.warn("[printsheet] settings could not be read; using the defaults", err && err.message);
    return { cut: CUT_IN, image: IMAGE_IN, visible: VISIBLE_IN, enhance: true, border: WHITE, photoBorder: PHOTO_BORDER };
  }
}

function makeContext(order, opts) {
  const warnings = [];
  const ctx = {
    site: siteUrl(), fetchImpl: opts.fetchImpl, warnings,
    warn(msg) { if (warnings.length < 40) warnings.push(msg); console.warn("[printsheet]", msg); },
    packs: (order.items || []).filter((it) => it && it.kind === "photos").length,
    readPhoto: opts.readPhoto || (async (p) => {
      const bucket = opts.bucket || deps.bucket();
      const [buf] = await bucket.file(p).download();
      return buf;
    }),
    frames: null,
    geo: geometry(opts.cut, opts.image, opts.visible),
    enhance: opts.enhance !== false,
    border: borderColour(opts.border),
  };
  return ctx;
}

/**
 * Renders both PDFs. Returns {pdf (magnets, null when nothing prints), slip, pages, slipPages, sheets, tiles, cut,
 * enhance, warnings}. Options (tests / callers): cut (inches), enhance (default true), fetchImpl, bucket, readPhoto(path).
 */
async function buildPrintSheetDetailed(orderId, order, opts = {}) {
  order = order || {};
  const plan = planTiles(order, opts.photoBorder);
  const ctx = makeContext(order, opts);
  plan.sheets = pageCount(plan.tiles.length, ctx.geo.perPage);
  ctx.frames = ctx.packs ? await loadFrames(ctx) : { none: NONE_FRAME };
  const uniq = new Map();
  for (const t of plan.tiles) if (!uniq.has(t.key)) uniq.set(t.key, t);
  const images = new Map();
  await pool(Array.from(uniq.values()), CONCURRENCY, async (t) => {
    images.set(t.key, await renderTile(t, ctx));
  });
  // "auto" borders: the colour of each picture's own edge
  let edges = null;
  {   // every picture's edge colour: for the "auto" border, and to know where the corner marks are needed
    edges = new Map();
    const sharp = loadSharp();
    for (const [key, jpeg] of images) { try { edges.set(key, await edgeColour(sharp, jpeg)); } catch (e) { /* white */ } }
  }
  const out = await assemblePdf({ order, plan, images, warnings: ctx.warnings, frames: ctx.frames, geo: ctx.geo, border: ctx.border, edges });
  return { ...out, sheets: plan.sheets, perPage: ctx.geo.perPage, tiles: plan.tiles.length, cut: ctx.geo.cut, image: ctx.geo.image, enhance: ctx.enhance, border: ctx.border, warnings: ctx.warnings.slice(0, 10) };
}

/**
 * "Print together": one magnets PDF for several orders (shared sheets, order numbers under the pieces) and one PDF with
 * every order's packing slip. entries [{id, order}]; opts {logos, logoStyle, cut, image, enhance, border, fetchImpl, ...}.
 */
async function buildBatchDetailed(entries, opts = {}) {
  const all = { items: [] };
  entries.forEach((e) => (e.order.items || []).forEach((it) => all.items.push(it)));
  const ctx = makeContext(all, opts);
  const plan = planBatch(entries, { logos: opts.logos, logoStyle: opts.logoStyle, extras: opts.extras, perPage: ctx.geo.perPage, photoBorder: opts.photoBorder });
  ctx.frames = ctx.packs ? await loadFrames(ctx) : { none: NONE_FRAME };
  const uniq = new Map();
  for (const t of plan.tiles) if (!uniq.has(t.key)) uniq.set(t.key, t);
  const images = new Map();
  await pool(Array.from(uniq.values()), CONCURRENCY, async (t) => {
    images.set(t.key, await renderTile(t, ctx));
  });
  let edges = null;
  {   // every picture's edge colour: for the "auto" border, and to know where the corner marks are needed
    edges = new Map();
    const sharp = loadSharp();
    for (const [key, jpeg] of images) { try { edges.set(key, await edgeColour(sharp, jpeg)); } catch (e) { /* white */ } }
  }
  const warnings = ctx.warnings;
  if (plan.truncated) warnings.push(`These orders have ${plan.total} magnets but the sheets stop at ${MAX_TILES}. Print the rest in a second batch.`);
  const date = fmtDate(nowIso());
  let pdf = null, pages = 0;
  if (plan.sheets) {
    const s = newDoc(`Magnets · ${plan.numbers.join(", ")}`, `Fridge magnets for ${plan.numbers.length} orders, ${ctx.geo.perPage} per sheet`);
    const embedded = new Map();
    for (const [key, jpeg] of images) { try { embedded.set(key, s.doc.openImage(jpeg)); } catch (e) { warnings.push(`A tile could not be embedded (${e.message}).`); } }
    const placed = placeTiles(plan.tiles, ctx.geo.perPage);
    for (let p = 0; p < plan.sheets; p++) {
      const on = placed.filter((t) => t.page === p);
      const nums = [...new Set(on.map((t) => t.order).filter(Boolean))];
      const logos = on.filter((t) => t.label === "Logo").length;
      const extra = on.filter((t) => t.label === "Extra").length;
      const parts = [nums.length ? `${nums.length === 1 ? "Order" : "Orders"} ${nums.join(", ")}` : "", extra ? plural(extra, "extra magnet") : "", logos ? plural(logos, "logo magnet") : ""].filter(Boolean);
      const head = parts.join(" + ");
      drawSheet(s.doc, s.F, { order: { number: head }, page: p, sheets: plan.sheets, placed: on, images: embedded, date, geo: ctx.geo, border: ctx.border, edges, labels: true });
    }
    s.doc.end();
    pdf = await s.done;
    pages = s.state.pages;
  }
  let slip = null, slipPages = 0;
  if (entries.length) {
    const k = newDoc(`Packing slips · ${plan.numbers.join(", ")}`, "Packing slips (plain paper)");
    if (warnings.length) drawNotesPage(k.doc, k.F, warnings);
    for (const e of entries) drawSlip(k.doc, k.F, { order: e.order, frames: ctx.frames, skipped: planTiles(e.order).skipped, date: fmtDate(e.order.paidAt || e.order.createdAt) });
    k.doc.end();
    slip = await k.done;
    slipPages = k.state.pages;
  }
  return { pdf, slip, pages, slipPages, sheets: plan.sheets, perPage: ctx.geo.perPage, tiles: plan.tiles.length, spaces: plan.spaces, logos: plan.logos, extras: plan.extras, extraSheets: plan.extraSheets || [],
    numbers: plan.numbers, warnings: warnings.slice(0, 10) };
}
let batchBuilder = buildBatchDetailed;
/** Tests swap the batch renderer too. */
function setBatchBuilder(fn) { batchBuilder = fn || buildBatchDetailed; }

/**
 * Builds and saves a "Print together" batch at orders/_batches/<stamp>/ (kept like the orders' own sheets) and returns
 * short-lived links: {url (magnets, null when nothing prints), slipUrl, sheets, perPage, tiles, spaces, logos, warnings}.
 */
async function generateBatch(entries, { by = "admin", logos = 0, logoStyle = "cream", extras = [] } = {}) {
  const settings = await printSettings();
  const out = await batchBuilder(entries, { logos, logoStyle, extras, cut: settings.cut, image: settings.image, visible: settings.visible, enhance: settings.enhance, border: settings.border, photoBorder: settings.photoBorder });
  const bucket = deps.bucket();
  const stamp = `${nowIso().replace(/[-:.TZ]/g, "").slice(0, 14)}-${crypto.randomBytes(3).toString("hex")}`;
  const dir = `orders/_batches/${stamp}`;
  const label = { number: out.numbers && out.numbers.length ? out.numbers.join("-") : "extra-magnets" };
  let url = null, slipUrl = null;
  if (out.pdf) {
    await savePdf(bucket, `${dir}/print-sheet.pdf`, out.pdf, label, stamp, by, "sheet");
    url = (await downloadUrl(`${dir}/print-sheet.pdf`, `LHH-print-together-${stamp.slice(0, 8)}.pdf`)).url;
  }
  if (out.slip) {
    await savePdf(bucket, `${dir}/packing-slips.pdf`, out.slip, label, stamp, by, "slip");
    slipUrl = (await downloadUrl(`${dir}/packing-slips.pdf`, `LHH-packing-slips-${stamp.slice(0, 8)}.pdf`)).url;
  }
  const paper = await require("./papersheet").forBatch(entries, dir, by);   // bookmarks, stickers and cards of these orders, shared too
  console.log(`[printsheet] batch ${stamp}: ${(out.numbers || []).length} orders, ${out.tiles} tiles, ${out.sheets} sheets`);
  return { url, slipUrl, paper, sheets: out.sheets, perPage: out.perPage || PER_PAGE, tiles: out.tiles, spaces: out.spaces, logos: out.logos, extras: out.extras || 0, extraSheets: out.extraSheets || [], warnings: out.warnings || [] };
}

/** buildPrintSheet(orderId, order) -> Buffer (the magnets PDF). */
async function buildPrintSheet(orderId, order, opts) { return (await buildPrintSheetDetailed(orderId, order, opts)).pdf; }

let builder = buildPrintSheetDetailed;
/** Tests swap the renderer (sharp/pdfkit are not installed there). */
function setBuilder(fn) { builder = fn || buildPrintSheetDetailed; }

async function savePdf(bucket, p, buf, order, orderId, by, which) {
  await bucket.file(p).save(buf, {
    contentType: "application/pdf", resumable: false,
    metadata: { cacheControl: "private, max-age=0", contentDisposition: `inline; filename="${fileName(order, which)}"`, metadata: { orderId, number: order.number || "", by } },
  });
}

/**
 * Builds the PDFs, saves them at orders/<orderId>/print-sheet.pdf (magnets) and packing-slip.pdf, and writes
 * order.printSheet {path, slipPath, pages, slipPages, sheets, tiles, cut, image, enhance, bytes, slipBytes, at, by, warnings}.
 * Throws on failure (callers that must not block an order use tryGenerate). Returns {pdf, slip, meta}.
 */
async function generateForOrder(ref, orderId, order, { by = "system" } = {}) {
  const t0 = Date.now();
  // the gift magnets, chosen once and saved on the order (never blocks the sheet)
  order = await require("./gifts").ensure(ref, orderId, order);
  const settings = await printSettings();
  const out = await builder(orderId, order, { cut: settings.cut, image: settings.image, visible: settings.visible, enhance: settings.enhance, border: settings.border, photoBorder: settings.photoBorder });
  const bucket = deps.bucket();
  const p = out.pdf ? storagePath(orderId) : null, sp = storagePath(orderId, "slip");
  if (out.pdf) await savePdf(bucket, p, out.pdf, order, orderId, by, "sheet");
  if (out.slip) await savePdf(bucket, sp, out.slip, order, orderId, by, "slip");
  const meta = { path: p, slipPath: out.slip ? sp : null, pages: out.pages, slipPages: out.slipPages || 0, sheets: out.sheets, perPage: out.perPage || PER_PAGE, tiles: out.tiles,
    cut: out.cut || settings.cut, image: out.image || settings.image, visible: settings.visible, enhance: out.enhance !== undefined ? out.enhance : settings.enhance, border: out.border || settings.border || WHITE, borders: order.printBorders || null,
    bytes: out.pdf ? out.pdf.length : 0, slipBytes: out.slip ? out.slip.length : 0, at: nowIso(), by, warnings: out.warnings || [], ms: Date.now() - t0, v: SHEET_V };
  if (ref) await ref.update({ printSheet: meta, updatedAt: nowIso() }).catch((err) => console.warn("[printsheet] could not save printSheet on the order", err && err.message));
  console.log(`[printsheet] ${order.number || orderId}: ${out.tiles} tiles, ${out.pages} pages + slip, ${((meta.bytes + meta.slipBytes) / 1048576).toFixed(1)} MB in ${meta.ms} ms`);
  return { pdf: out.pdf, slip: out.slip, meta };
}

/** Same, but never throws: null when the sheet could not be made (the order itself is never blocked). */
async function tryGenerate(ref, orderId, order, opts) {
  try { return await generateForOrder(ref, orderId, order, opts); } catch (err) {
    console.error(`[printsheet] could not build the print sheet for ${order && order.number ? order.number : orderId}:`, err && err.message);
    if (ref) await ref.update({ printSheet: { path: null, error: String((err && err.message) || err).slice(0, 300), at: nowIso() } }).catch(() => {});
    return null;
  }
}

/* ---------- download links ---------- */
/** Permanent Firebase download-token URL (same mechanism as the customer photos), the fallback when signing fails. */
async function tokenUrl(bucket, file, p) {
  const [meta] = await file.getMetadata();
  const existing = meta && meta.metadata && meta.metadata.firebaseStorageDownloadTokens;
  const tok = existing ? String(existing).split(",")[0] : crypto.randomUUID();
  if (!existing) await file.setMetadata({ metadata: { firebaseStorageDownloadTokens: tok } });
  return `https://firebasestorage.googleapis.com/v0/b/${bucket.name}/o/${encodeURIComponent(p)}?alt=media&token=${tok}`;
}

/** A short-lived (1 h) signed URL for the PDF; falls back to a download-token URL when the runtime can't sign. */
async function downloadUrl(p, filename) {
  const bucket = deps.bucket();
  const file = bucket.file(p);
  const expiresAt = new Date(Date.now() + URL_TTL_MS).toISOString();
  try {
    if (typeof file.getSignedUrl !== "function") throw new Error("getSignedUrl unavailable");
    const [url] = await file.getSignedUrl({ version: "v4", action: "read", expires: Date.now() + URL_TTL_MS, responseDisposition: `inline; filename="${filename || "print-sheet.pdf"}"` });
    return { url, expiresAt, signed: true };
  } catch (err) {
    console.warn("[printsheet] signed URL failed, using a download token:", err && err.message);
    try { return { url: await tokenUrl(bucket, file, p), expiresAt: null, signed: false }; } catch (e) {
      throw new AppError("unavailable", `The print sheet is saved but a download link could not be made (${e.message}).`);
    }
  }
}

/* tests: one customer photo through the real renderer */
function renderOneForTest(tile, o) {
  const ctx = { geo: o.geo, enhance: !!o.enhance, readPhoto: o.readPhoto, frames: { none: NONE_FRAME }, packs: 1, warnings: [], warn(m) { this.warnings.push(m); } };
  return renderPhoto({ n: 1, pack: 1, frame: "none", ...tile }, ctx);
}

module.exports = {
  cornerMarks, markColour, needsMarks, MARK_ARM, cutGuide, PUNCH_IN,
  _renderOne: renderOneForTest, _toPrintVisible: toPrintVisible,
  DPI, COLS, ROWS, PER_PAGE, FACE_IN, FACE_PX, VISIBLE_IN, VISIBLE_MIN, VISIBLE_MAX, visibleSize, SHEET_V, PHOTO_BORDER, fillFor, CUT_IN, CUT_MIN, CUT_MAX, IMAGE_IN, IMAGE_MIN, IMAGE_MAX, PAGE_PT, SCALE, MAX_TILES, ALIASES, ENHANCE,
  pageCount, geometry, cutSize, imageSize, tilePositions, borderRect, borderColour, itemBorder, colourName, ringMean, WHITE, AUTO, fillIndexes, windowPx, planTiles, placeTiles, frameId, fileName, storagePath, enhanceParams, printSettings,
  addressLines, magnetCount, slipRows, fmtDate, overlaySvg, placeholderSvg, ensureFontconfig,
  buildPrintSheet, buildPrintSheetDetailed, generateForOrder, tryGenerate, setBuilder, downloadUrl, tokenUrl,
  LOGO_STYLES, MAX_BATCH_ORDERS, MAX_LOGOS, MAX_EXTRAS, cleanExtras, logoTile, planBatch, buildBatchDetailed, generateBatch, setBatchBuilder,
  _internal: { renderDesign, renderPhoto, makeContext, loadFrames, assemblePdf, enhancePhoto, loadSharp, loadPdfkit },   // for diagnostics / visual checks
};
