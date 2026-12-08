"use strict";
/* The TikTok buyer's page (littlehivehouse.com/tiktok: tiktok.html + assets/tiktok.js, 8 Dec 2026, the owners' choice).
   TikTok gives the buyer no way to send a photo or words with an order, so the photo packs and the Personalize and
   business magnets sold on TikTok Shop come into the Hive Admin waiting (tiktok-orders.js: item.waiting "photos" |
   "design", order.tiktokCustom {key, waiting}). After buying, the customer opens the page, types their TikTok order
   number and the ZIP code it ships to (strangers don't have both), or opens the link the owners paste in TikTok's chat
   (it carries the order's own key instead of the ZIP), and:
   - a photo pack: sends the photos with the site's photo builder (frames, captions, drag / zoom / arrows), uploaded to
     uploads/<their uid>/... like a site order's (assets/checkout.js); kept as the site keeps them (pricing.cleanPhoto),
     framed so no face is cut (autocrop.js) when they didn't place a photo themselves;
   - a Personalize / business pack: picks the design (one of that listing's, or another of the same kind) and writes
     the words in the site's design studio; kept as a site order's design (pricing.cleanDesign: style + design).
   Each pack is sent once; the owners get a phone notification (push.js "admin_tiktok_custom") and, when nothing is
   left to wait for, the print sheet is made as for a site order. Photos and words can't change here after that, nor
   once the order is shipped: the customer writes to the shop in TikTok's chat.

   tiktokOrderFind({order, zip} | {order, key}) -> {order, key, number, name, open, reason, items: [{index, kind, title,
     listing, set, magnets, max, done}]}
   tiktokOrderSend({order, key | zip, index, photos: [{path, frame, caption, capStyle?, crop?, w?, h?}], notes?}
     | {..., design: {slug, text, colors?, icon?, url?, logo?, photo?, stock?}}) -> {ok, left} */

const crypto = require("crypto");
const { fail, nowIso } = require("./config");
const deps = require("./deps");
const U = require("./util");
const P = require("./pricing");

const NOT_FOUND = "We couldn't find that order. Please check the TikTok order number and the ZIP code. New orders reach us about an hour after you buy, so if you just ordered, please try again a little later.";
const LOCKED = "This order is already on its way, so it can't be changed here. Please send us a message on TikTok and we'll help.";
const ALREADY = "We already have this one, thank you! If you need to change something, send us a message on TikTok.";
const OPEN = new Set(["paid", "in_production"]);
const PHOTO_PATH = /^uploads\/([^/]+)\/([A-Za-z0-9_-]{1,64})\/(\d{1,3})\.(jpe?g|png|heic|heif|webp)$/i;
const LISTINGS = () => require("./etsy-listings.json").listings;

/** "576 461 413 038 785 752" or "#576461413038785752" -> the digits; "" when it isn't a TikTok order number. */
function cleanOrderId(v) {
  const s = String(v == null ? "" : v).replace(/[\s#.-]/g, "");
  return /^\d{6,24}$/.test(s) ? s : "";
}
const zip5 = (v) => (String(v == null ? "" : v).match(/\d{5}/) || [""])[0];
function sameKey(a, b) {
  const x = Buffer.from(String(a || "")), y = Buffer.from(String(b || ""));
  return x.length > 0 && x.length === y.length && crypto.timingSafeEqual(x, y);
}
/** The design set a listing's designs come from (assets/designs/<set>.json): biz-pizza -> pizza, p-family -> p-family. */
const setOf = (id) => String(id || "").replace(/^biz-/, "");
const isBiz = (id) => /^biz-/.test(String(id || ""));

/** The order the caller may fill: its TikTok number with the ZIP it ships to, or with the key of the owners' link. */
async function findOrder(data) {
  const id = cleanOrderId(data && data.order);
  if (!id) fail("invalid-argument", "Please type the TikTok order number: a long number, like 576461413038785752.");
  const snap = await deps.db().collection("orders").doc(`tiktok-${id}`).get();
  const o = snap.exists ? snap.data() : null;
  const tc = (o && o.tiktokCustom) || {};
  const byKey = !!(data && data.key) && sameKey(data.key, tc.key);
  const zip = zip5(data && data.zip);
  const byZip = !!zip && zip === zip5(o && o.shipping && o.shipping.address && o.shipping.address.postal_code);
  if (!o || o.source !== "tiktok" || !(byKey || byZip)) fail("not-found", NOT_FOUND);
  return { ref: snap.ref || deps.db().collection("orders").doc(`tiktok-${id}`), id: `tiktok-${id}`, tiktokId: id, order: o };
}

/** What the page shows: each pack of the order that the customer fills here, and whether it's done. */
function view(tiktokId, o) {
  const L = LISTINGS();
  const items = [];
  (o.items || []).forEach((it, index) => {
    if (!it || !it.tiktok || !it.tiktok.listing) return;
    const l = L.find((x) => x.id === it.tiktok.listing) || { id: it.tiktok.listing, name: "" };
    const qty = Math.max(1, Number(it.qty) || 1);
    const photos = it.kind === "photos";
    const size = Number(photos ? it.packSize : it.size) || 0;
    items.push({
      index, kind: photos ? "photos" : "design", listing: l.id, set: photos ? "" : setOf(l.id), business: isBiz(l.id),
      title: photos ? `${l.name || "Photo magnets"}` : `${isBiz(l.id) ? "Business magnets" : "Personalized magnets"}: ${l.name}`,
      packSize: size, qty, magnets: size * qty, max: photos ? size * qty : 0, done: !it.waiting,
    });
  });
  const open = OPEN.has(o.status);
  return {
    order: tiktokId, key: (o.tiktokCustom && o.tiktokCustom.key) || "", number: o.number || "",
    name: String((o.shipping && o.shipping.name) || o.name || "").trim().split(/\s+/)[0].slice(0, 30),
    open, reason: open ? "" : LOCKED, items,
  };
}

async function tiktokOrderFind(data, auth, rawRequest) {
  await U.rateLimit("tiktokOrderFind", U.clientIp(rawRequest) || (auth && auth.uid) || "", 30, 900);
  const { tiktokId, order } = await findOrder(data);
  return view(tiktokId, order);
}

/* ---------- what the customer sends ---------- */
/** The photos of a pack, kept as a site order keeps them; every one uploaded by this customer and really there. */
async function cleanPhotos(raw, max, auth) {
  const list = Array.isArray(raw) ? raw : [];
  if (!list.length) fail("invalid-argument", "Please add at least one photo.");
  if (list.length > max) fail("invalid-argument", `This pack holds ${max} photos, but ${list.length} were added.`);
  const frames = P.loadCatalog().frames || {};
  const photos = list.map((p, n) => {
    const out = P.cleanPhoto(p, n, frames);
    const m = PHOTO_PATH.exec(out.path);
    if (!m || m[1] !== auth.uid) fail("invalid-argument", `Photo ${n + 1} didn't upload correctly. Please remove it and add it again.`);
    return out;
  });
  await mustExist(photos.map((p) => p.path), (n) => `Photo ${n} didn't finish uploading. Please try again.`);
  return photos;
}

/** The design made in the studio, as a site order keeps it; only a design of the same kind (business or personal). */
async function cleanDesignFor(raw, listingId, auth) {
  if (!raw || typeof raw !== "object") fail("invalid-argument", "Please pick a design first.");
  const design = P.cleanDesign(raw);
  const biz = isBiz(listingId);
  const ok = LISTINGS().some((l) => l.kind === "custom" && isBiz(l.id) === biz && (l.designs || []).includes(design.slug));
  if (!ok) fail("invalid-argument", "That design isn't one of this product's. Please pick it again.");
  const files = [];
  for (const k of ["logo", "photo"]) {
    if (!design[k]) continue;
    if (String(design[k]).split("/")[1] !== auth.uid) delete design[k];   // only their own upload
    else files.push(design[k]);
  }
  await mustExist(files, () => "Your file didn't finish uploading. Please try again.");
  return design;
}

async function mustExist(paths, msg) {
  if (!paths.length) return;
  let bucket;
  try { bucket = deps.bucket(); } catch (err) { return; }
  const there = await Promise.all(paths.map((p) => bucket.file(p).exists().then((r) => r[0]).catch(() => true)));
  const miss = there.findIndex((x) => !x);
  if (miss >= 0) fail("failed-precondition", msg(miss + 1));
}

async function tiktokOrderSend(data, auth, rawRequest) {
  U.requireAuth(auth);
  await U.rateLimit("tiktokOrderSend", U.clientIp(rawRequest) || auth.uid, 30, 3600);
  const { ref, id, tiktokId, order } = await findOrder(data);
  const index = Number(data && data.index);
  const first = Number.isInteger(index) ? (order.items || [])[index] : null;
  if (!first || !first.tiktok || !first.tiktok.listing) fail("invalid-argument", "That isn't in this order. Please open the page again.");
  if (!first.waiting) fail("failed-precondition", ALREADY);
  if (!OPEN.has(order.status)) fail("failed-precondition", LOCKED);
  // checked before the order is touched: the photos / the design and its files
  const photos = first.kind === "photos" ? await cleanPhotos(data.photos, (Number(first.packSize) || 0) * Math.max(1, Number(first.qty) || 1), auth) : null;
  const design = first.kind === "package" ? await cleanDesignFor(data.design, first.tiktok.listing, auth) : null;
  if (!photos && !design) fail("invalid-argument", "That isn't in this order. Please open the page again.");

  const db = deps.db();
  let after = null, left = 0;
  const at = nowIso();
  await db.runTransaction(async (tx) => {
    const snap = await tx.get(ref);
    const o = snap.exists ? snap.data() : null;
    const it = o && (o.items || [])[index];
    if (!it || !it.tiktok || !it.tiktok.listing) fail("invalid-argument", "That isn't in this order. Please open the page again.");
    if (!it.waiting) fail("failed-precondition", ALREADY);
    if (!OPEN.has(o.status)) fail("failed-precondition", LOCKED);
    const items = JSON.parse(JSON.stringify(o.items));
    const next = { ...items[index], tiktok: { ...items[index].tiktok, sentAt: at } };
    delete next.waiting;
    if (photos) { next.photos = photos; next.notes = U.text(data.notes, 1000); }
    else { next.style = design.slug; next.design = design; }
    items[index] = next;
    left = items.filter((x) => x && x.waiting).length;
    const what = photos ? `${photos.length} ${photos.length === 1 ? "photo" : "photos"} for the ${next.packSize}-pack` : `the design and words for ${next.title}`;
    const update = {
      items, updatedAt: at,
      tiktokCustom: { ...(o.tiktokCustom || {}), waiting: left, sentAt: at },
      timeline: (o.timeline || []).concat([{ at, status: "customer_sent", text: `The customer sent ${photos ? "their photos" : "their design"} on littlehivehouse.com/tiktok.` }]),
      adminNotes: (o.adminNotes || []).concat([{ at, by: "customer", text: `The customer sent ${what} on littlehivehouse.com/tiktok.${left ? ` Still waiting for ${left} more.` : " Ready to make."}` }]),
    };
    tx.update(ref, update);
    after = { ...o, ...update };
  });

  // as after a site checkout: photos they didn't place themselves are framed so no face is cut, then, with nothing
  // left to wait for, the print sheet is made (neither blocks the customer)
  if (photos) after = await require("./autocrop").tryOrder(ref, after);
  if (!left) { try { await require("./printsheet").tryGenerate(ref, id, after); } catch (err) { console.warn("[tiktokCustom] print sheet", id, err && err.message); } }
  const it = after.items[index];
  await require("./push").notifyAdmins("admin_tiktok_custom", { order: { id, ...after },
    sent: { kind: photos ? "photos" : "design", index, left, magnets: (Number(photos ? it.packSize : it.size) || 0) * Math.max(1, Number(it.qty) || 1) } });
  return { ok: true, left, order: tiktokId };
}

module.exports = { tiktokOrderFind, tiktokOrderSend, _internal: { cleanOrderId, zip5, view, setOf } };
