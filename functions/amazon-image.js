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

/** GET ?d=<collection>/<design>: the JPEG, kept by caches for a year (a new art version changes ?v=). */
async function handle(req, res) {
  if (req.method !== "GET" && req.method !== "HEAD") { res.status(405).send("GET only"); return; }
  const buf = await draw(String((req.query && req.query.d) || ""));
  if (!buf) { res.status(404).send("Not found"); return; }
  res.set("Content-Type", "image/jpeg");
  res.set("Cache-Control", "public, max-age=31536000, immutable");
  res.status(200).send(buf);
}

module.exports = { draw, handle, setFetch, _internal: { SLUG, S, SIDE } };
