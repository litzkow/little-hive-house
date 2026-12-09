"use strict";
/* The main photo of a design on Amazon: the magnet alone on pure white, filling about 85% of a 2000 px square, with
   a soft shadow under it so it reads as a real magnet (Amazon's rules for a main image: white background, the product
   only, at least 1000 px for zoom). Drawn from the design's 1200 px print file on the site (assets/print), or its 600 px
   website art when there's no print file. Square corners, like the magnets. Served by amazonImage (index.js) for
   Amazon to download when a listing is sent. */

const { siteUrl } = require("./config");

const S = 2000, SIDE = 1700;

let fetchBytes = async (url) => {
  const res = await globalThis.fetch(url);
  if (!res.ok) return null;
  return Buffer.from(await res.arrayBuffer());
};
/** Tests swap the download. */
function setFetch(fn) { fetchBytes = fn; }

/** "places/atlanta": a collection and a design, letters, numbers and dashes only. */
const SLUG = /^[a-z0-9-]{1,60}\/[a-z0-9-]{1,80}$/;

async function draw(slug) {
  if (!SLUG.test(String(slug || ""))) return null;
  // every design on Amazon: the listings' own, plus the Spanish and Portuguese versions of the phrase collections
  const { rows } = require("./amazon-listings")._internal;
  const known = new Set(require("./etsy-listings.json").listings.filter((l) => l.kind === "design").flatMap((l) => [...(l.designs || []), ...rows(l).map((r) => r.slug)]));
  if (!known.has(slug)) return null;
  const art = (await fetchBytes(`${siteUrl()}/assets/print/${slug}.jpg`)) || (await fetchBytes(`${siteUrl()}/assets/art/${slug}.webp`));
  if (!art) return null;
  const sharp = require("sharp");
  const face = await sharp(art).resize(SIDE, SIDE, { fit: "cover" }).flatten({ background: "#ffffff" }).png().toBuffer();
  const off = Math.round((S - SIDE) / 2);
  return sharp(await backdrop())
    .composite([{ input: face, left: off, top: off }])
    .jpeg({ quality: 90 }).toBuffer();
}

/* A design Amazon took for "text, logo or graphic" (india-2, 8 Dec 2026): the art filling the photo reads as a poster.
   This look shows it as a thing on a table: smaller, turned a little, with the magnet's edge and a longer shadow. */
async function drawProduct(slug) {
  if (!SLUG.test(String(slug || ""))) return null;
  const { PRODUCT_LOOK } = require("./amazon-listings")._internal;
  if (!PRODUCT_LOOK.has(slug)) return null;
  const art = (await fetchBytes(`${siteUrl()}/assets/print/${slug}.jpg`)) || (await fetchBytes(`${siteUrl()}/assets/art/${slug}.webp`));
  if (!art) return null;
  const sharp = require("sharp");
  const side = 1250, edge = 14, pad = 120, box = side + 2 * pad;
  const face = await sharp(art).resize(side, side, { fit: "cover" }).flatten({ background: "#ffffff" }).png().toBuffer();
  const slab = (r, g, b, a) => sharp({ create: { width: side, height: side, channels: 4, background: { r, g, b, alpha: a } } }).png().toBuffer();
  // shadow, then the dark edge just under the face, then the face; all turned together
  const shadow = await sharp({ create: { width: box, height: box, channels: 4, background: { r: 255, g: 255, b: 255, alpha: 0 } } })
    .composite([{ input: await slab(0, 0, 0, 0.3), left: pad + 22, top: pad + 46 }]).png().toBuffer()
    .then((b) => sharp(b).blur(48).png().toBuffer());   // sharp blurs before it composites: two steps
  const piece = await sharp(shadow).composite([
    { input: await slab(40, 40, 40, 1), left: pad + 3, top: pad + edge },
    { input: face, left: pad, top: pad },
  ]).png().toBuffer();
  const turned = await sharp(piece).rotate(-5, { background: { r: 255, g: 255, b: 255, alpha: 0 } }).png().toBuffer();
  const { width, height } = await sharp(turned).metadata();
  return sharp({ create: { width: S, height: S, channels: 3, background: "#ffffff" } })
    .composite([{ input: turned, left: Math.round((S - width) / 2), top: Math.round((S - height) / 2) }])
    .jpeg({ quality: 90 }).toBuffer();
}

/** The white square with the magnet's soft shadow: the same for every design, so it's drawn once per server. */
let backdropBuf = null;
async function backdrop() {
  if (backdropBuf) return backdropBuf;
  const sharp = require("sharp");
  const off = Math.round((S - SIDE) / 2);
  // a dark square, blurred, a little lower than the magnet
  const shadow = await sharp({ create: { width: S, height: S, channels: 4, background: { r: 255, g: 255, b: 255, alpha: 0 } } })
    .composite([{ input: await sharp({ create: { width: SIDE, height: SIDE, channels: 4, background: { r: 0, g: 0, b: 0, alpha: 0.28 } } }).png().toBuffer(), left: off + 6, top: off + 22 }])
    .png().toBuffer();
  const blurred = await sharp(shadow).blur(18).png().toBuffer();
  backdropBuf = await sharp({ create: { width: S, height: S, channels: 3, background: "#ffffff" } })
    .composite([{ input: blurred, left: 0, top: 0 }]).png().toBuffer();
  return backdropBuf;
}

/* A kit's main photo (6 Dec 2026): n magnets of the collection laid out on white, each with its soft shadow, so the
   set reads as n real magnets. The first n designs of the collection (English), in rows as square as they go. */
const KIT_SIZES = new Set([3, 7, 10, 20]);
/** Magnets laid out on white, each with its soft shadow, in rows as square as they go. `tiles`: for each magnet, the
    site paths to try in order (the first that loads). Fetched all at once: Amazon gives up on a slow photo. */
async function drawTiles(tiles, { margin = 150, gapRatio = 0.1, border = 0 } = {}) {
  const n = tiles.length;
  if (!n) return null;
  const sharp = require("sharp");
  const cols = Math.ceil(Math.sqrt(n)), rows = Math.ceil(n / cols);
  const gap = Math.round(1700 / cols * gapRatio);
  const cell = Math.min(1100, Math.floor(Math.min((S - 2 * margin - gap * (cols - 1)) / cols, (S - 2 * margin - gap * (rows - 1)) / rows)));
  const top = Math.round((S - (rows * cell + (rows - 1) * gap)) / 2);
  const shadow = await sharp({ create: { width: cell + 80, height: cell + 80, channels: 4, background: { r: 255, g: 255, b: 255, alpha: 0 } } })
    .composite([{ input: await sharp({ create: { width: cell, height: cell, channels: 4, background: { r: 0, g: 0, b: 0, alpha: 0.26 } } }).png().toBuffer(), left: 40, top: 40 }])
    .png().toBuffer()
    // sharp blurs before it composites, so the blur is its own step (before 8 Dec 2026 the shadow came out as a hard grey edge)
    .then((b) => sharp(b).blur(Math.max(4, Math.round(cell / 40))).png().toBuffer());
  const cache = new Map();
  const get = (u) => { if (!cache.has(u)) cache.set(u, fetchBytes(`${siteUrl()}${u}`)); return cache.get(u); };
  const arts = await Promise.all(tiles.map(async (urls) => { for (const u of urls) { const b = await get(u); if (b) return b; } return null; }));
  const layers = [];
  for (let i = 0; i < n; i++) {
    const r = Math.floor(i / cols), inRow = r === rows - 1 ? n - r * cols : cols;
    const left0 = Math.round((S - (inRow * cell + (inRow - 1) * gap)) / 2);
    const x = left0 + (i - r * cols) * (cell + gap), y = top + r * (cell + gap);
    if (!arts[i]) continue;
    // border: the printed black edge of a photo magnet, so a light photo never runs into the white background
    const bw = Math.round(cell * border), inner = cell - 2 * bw;
    let src = arts[i];
    if (tiles[i].crop) {   // a sample photo with a mat: only the photo inside it
      const { width: w, height: h } = await sharp(src).metadata(), cx = Math.round(w * tiles[i].crop), cy = Math.round(h * tiles[i].crop);
      src = await sharp(src).extract({ left: cx, top: cy, width: w - 2 * cx, height: h - 2 * cy }).png().toBuffer();
    }
    const art = await sharp(src).resize(inner, inner, { fit: "cover" }).flatten({ background: "#ffffff" }).png().toBuffer();
    const face = bw ? await sharp({ create: { width: cell, height: cell, channels: 3, background: "#151515" } }).composite([{ input: art, left: bw, top: bw }]).png().toBuffer() : art;
    layers.push({ input: shadow, left: x - 40 + 3, top: y - 40 + Math.round(cell / 60) }, { input: face, left: x, top: y });
  }
  if (!layers.length) return null;
  return sharp({ create: { width: S, height: S, channels: 3, background: "#ffffff" } }).composite(layers).jpeg({ quality: 88 }).toBuffer();
}

/* A kit's main photo (6 Dec 2026): n magnets of the collection on white, the first n designs (English). */
async function drawKit(collection, n) {
  n = Number(n);
  if (!KIT_SIZES.has(n) || !/^[a-z0-9-]{1,60}$/.test(String(collection || ""))) return null;
  const { kitDesigns } = require("./amazon-kits")._internal;
  // never a design with a trademarked name in the photo (8 Dec 2026, the Winnie-the-Pooh takedown)
  const { TRADEMARKS } = require("./amazon-listings")._internal;
  const cat = require("./catalog.json").designs;
  const slugs = kitDesigns(collection).filter((s) => !TRADEMARKS.test((cat[s] || {}).title || s)).slice(0, n);
  if (slugs.length < Math.min(n, 3)) return null;
  // the 600 px website art is plenty for tiles this size
  // 8 Dec 2026 (Thiago): bigger magnets, less white around them; how many is said in the second photo (how-<n>)
  return drawTiles(slugs.map((s) => [`/assets/art/${s}.webp`, `/assets/print/${s}.jpg`]), { margin: 90, gapRatio: 0.05 });
}

/* The main photo of a photo, Personalize or business pack (6 Dec 2026): the pack's magnets on white (photo packs:
   sample photos; the others: the listing's first design, the same on every magnet, as the packs are). */
async function drawSet(id, n) {
  if (!/^[a-z0-9-]{1,60}$/.test(String(id || ""))) return null;
  const { setTiles } = require("./amazon-kits")._internal;
  const tiles = setTiles(String(id), Number(n));
  if (!tiles) return null;
  // photo packs: Amazon refused photos that fill the picture ("non-pure white background") and captions ("text"),
  // 8 Dec 2026: at most 9 caption-free photos (setTiles), with a wide white margin
  const { familyOf, setListing } = require("./amazon-kits")._internal;
  // 8 Dec 2026: still "non-pure white": two sample photos had a cream mat that ran into the white, now cut away
  // (setTiles crop); no frame or border, the photo to the edge, as the magnets are sold (Thiago)
  return familyOf(setListing(String(id))) === "photo" ? drawTiles(tiles.slice(0, 9), { margin: 300 }) : drawTiles(tiles);
}

/* A kit's or pack's picture takes up to 20 magnets fetched from the site: Amazon gave up waiting for the first one
   ("Media Download Timed Out", 8 Dec 2026). So each is kept in Storage once drawn (amazon-image/<kit|set>-<id>-<n>-v<v>.jpg)
   and the publishing script asks for every picture first, so Amazon only ever gets the kept one. */
async function kept(q) {
  // a single design's picture too: Amazon also timed out on some of those (8 Dec 2026)
  const look = q.look === "product" && q.d ? "p" : "";
  const kind = q.kit ? "kit" : q.set ? "set" : "d" + look, id = String(q.kit || q.set || q.d || ""), n = q.d ? 1 : Number(q.n);
  if (!(q.d ? SLUG.test(id) : /^[a-z0-9-]{1,60}$/.test(id)) || !(n > 0 && n < 1000)) return null;
  const v = String(q.v || "1").replace(/[^0-9a-z]/gi, "").slice(0, 10) || "1";
  let file = null;
  try { file = require("./deps").bucket().file(`amazon-image/${kind}-${id.replace(/\//g, "~")}-${n}-v${v}.jpg`); } catch (e) { file = null; }
  if (file) {
    try { const [there] = await file.exists(); if (there) return (await file.download())[0]; } catch (e) { /* draw it */ }
  }
  const buf = kind === "kit" ? await drawKit(id, n) : kind === "set" ? await drawSet(id, n) : look ? await drawProduct(id) : await draw(id);
  if (buf && file) await file.save(buf, { contentType: "image/jpeg", resumable: false }).catch((e) => console.warn("[amazonImage] keep", e.message));
  return buf;
}

/** GET ?d=<collection>/<design>: the JPEG, kept by caches for a year (a new art version changes ?v=). */
async function handle(req, res) {
  if (req.method !== "GET" && req.method !== "HEAD") { res.status(405).send("GET only"); return; }
  const q = req.query || {};
  const buf = await kept(q);
  if (!buf) { res.status(404).send("Not found"); return; }
  res.set("Content-Type", "image/jpeg");
  res.set("Cache-Control", "public, max-age=31536000, immutable");
  res.status(200).send(buf);
}

module.exports = { draw, drawProduct, drawKit, drawSet, drawTiles, handle, setFetch, _internal: { SLUG, S, SIDE } };
