"use strict";
/* Amazon labels bought from the Hive Admin (Dec 5 2026), the same way as the site's USPS labels (labels.js): on the order,
   "Buy label", the package and the weight, the price, buy, print on the top or the bottom half of a label sheet.
   Through Amazon's Shipping API v2 (Buy Shipping): the price is paid from the Amazon sales balance, Amazon gets the
   tracking and tells the buyer by itself, and the order keeps Amazon's shipping protection.
   For an Amazon order the buyer's address is NOT sent nor read: Amazon fills it in itself (channelType AMAZON; "the shipTo
   address is not required and will be ignored"). The only buyer data the shop ever holds is on the label picture, which
   is deleted 30 days after it was bought (cleanup, run once a day), as Amazon's data protection policy asks.
   Needs the app's "Direct to Consumer Shipping (Restricted)" role: until Amazon grants it, every call answers 403 and the
   owners see how to buy the label in the Amazon app instead. */

const { fail, nowIso } = require("./config");
const deps = require("./deps");

const BUSINESS = { "x-amzn-shipping-business-id": "AmazonShipping_US" };
const KEEP_DAYS = 30;
const A = () => require("./amazon")._internal;
const r2 = (n) => Math.round(Number(n || 0) * 100) / 100;

/** Pure: the shop's return address (Settings › Shipping › Ship from, as labels.js reads it) in Amazon's format. */
function shipFrom(f) {
  return { name: f.name || "Little Hive House", ...(f.company ? { companyName: f.company } : {}), addressLine1: f.street1, ...(f.street2 ? { addressLine2: f.street2 } : {}),
    city: f.city, stateOrRegion: f.state, postalCode: f.zip, countryCode: "US", phoneNumber: f.phone, ...(f.email ? { email: f.email } : {}) };
}

/** Pure: the getRates request for an Amazon order, its package (inches) and weight (oz). No buyer address. */
function ratesRequest(order, from, dims, oz) {
  const az = order.amazon || {};
  const items = (order.items || []).filter((it) => it.amazon && it.amazon.itemId).map((it) => ({
    itemIdentifier: String(it.amazon.itemId), quantity: Math.max(1, Number(it.qty) || 1),
    itemValue: { value: r2((Number(it.unit) || 0) * (Math.max(1, Number(it.qty) || 1)) || Number(it.price) || 0), unit: "USD" },
    description: String(it.title || "Fridge magnet").slice(0, 100),
  }));
  if (!az.orderId) fail("failed-precondition", "This isn't an Amazon order.");
  if (!items.length) fail("failed-precondition", "This Amazon order has no Amazon item ids: open it in the Amazon app to buy the label.");
  const value = r2(items.reduce((t, it) => t + it.itemValue.value, 0));
  return {
    shipFrom: shipFrom(from),
    packages: [{
      dimensions: { length: Number(dims.length), width: Number(dims.width), height: Number(dims.height), unit: "INCH" },
      weight: { value: Number(oz), unit: "OUNCE" },
      insuredValue: { value, unit: "USD" },
      packageClientReferenceId: String(order.number || az.orderId).slice(0, 40),
      items,
    }],
    channelDetails: { channelType: "AMAZON", amazonOrderDetails: { orderId: String(az.orderId) } },
  };
}

/** Pure: USPS Ground Advantage (or the cheapest USPS) among Amazon's rates; null when there is none to buy here. */
function pickRate(rates) {
  const ok = (rates || []).filter((r) => r && r.rateId && /usps/i.test(`${r.carrierName || ""} ${r.carrierId || ""}`) && !r.requiresAdditionalInputs && pngSpec(r));
  if (!ok.length) return null;
  const ga = ok.filter((r) => /ground\s*advantage/i.test(r.serviceName || ""));
  return (ga.length ? ga : ok).slice().sort((a, b) => Number(a.totalCharge && a.totalCharge.value) - Number(b.totalCharge && b.totalCharge.value))[0];
}

/** Pure: the PNG 4x6 label this rate offers (the half-sheet printing turns a PNG on its side), with its best DPI. */
function pngSpec(rate) {
  for (const s of (rate && rate.supportedDocumentSpecifications) || []) {
    if (String(s.format).toUpperCase() !== "PNG") continue;
    const z = s.size || {}, a = Number(z.width), b = Number(z.length);
    if (!((a === 4 && b === 6) || (a === 6 && b === 4))) continue;
    const dpis = [].concat(...((s.printOptions || []).map((p) => p.supportedDPIs || [])));
    const layouts = [].concat(...((s.printOptions || []).map((p) => p.supportedPageLayouts || [])));
    return { format: "PNG", size: { width: a, length: b, unit: z.unit || "INCH" }, dpi: dpis.includes(300) ? 300 : dpis.includes(203) ? 203 : (dpis[0] || 300),
      pageLayout: layouts.includes("DEFAULT") || !layouts.length ? "DEFAULT" : layouts[0], needFileJoining: false, requestedDocumentTypes: ["LABEL"] };
  }
  return null;
}

/** Pure: a rate as the order screen shows it (same shape as labels.js rateView). */
function rateView(r) {
  const end = r.promise && r.promise.deliveryWindow && r.promise.deliveryWindow.end;
  const days = end ? Math.max(1, Math.round((Date.parse(end) - Date.now()) / 864e5)) : null;
  return { rateId: String(r.rateId), amount: r2(r.totalCharge && r.totalCharge.value), currency: (r.totalCharge && r.totalCharge.unit) || "USD",
    service: `${r.carrierName || "USPS"} ${r.serviceName || ""}`.trim(), days };
}

async function rates(order, from, dims, oz) {
  const d = await A().call("POST", "/shipping/v2/shipments/rates", { json: ratesRequest(order, from, dims, oz), headers: BUSINESS });
  const p = (d && d.payload) || {};
  return { requestToken: p.requestToken || "", rates: p.rates || [], ineligible: p.ineligibleRates || [] };
}

/** The price for {order, ref} at the weight bands from `oz` up: the heaviest band that still costs the same (labels.js
    rule). The request token and the rate are kept on the order for the purchase (Amazon's tokens last a few minutes). */
async function quote({ ref, order }, from, parcel, oz, bands) {
  const dims = { length: parcel.length, width: parcel.width, height: parcel.height };
  const higher = bands.filter((b) => b > oz);
  const [first, ...more] = await Promise.all([rates(order, from, dims, oz), ...higher.map((w) => rates(order, from, dims, w).catch(() => null))]);
  const rate = pickRate(first.rates);
  if (!rate) {
    const why = (first.ineligible || []).map((x) => (x && x.ineligibilityReasons || []).map((y) => y && y.message).join(" ")).filter(Boolean)[0];
    fail("aborted", `Amazon gave no USPS price for this order${why ? `: ${why}` : "."} Buy it in the Amazon app (Buy shipping).`);
  }
  let best = { oz, rate, token: first.requestToken };
  higher.forEach((w, i) => {
    const q = more[i], r = q && pickRate(q.rates);
    if (r && r.serviceId === rate.serviceId && Number(r.totalCharge.value) <= Number(rate.totalCharge.value) + 0.001) best = { oz: w, rate: r, token: q.requestToken };
  });
  await ref.update({ "amazon.labelQuote": { requestToken: best.token, rateId: String(best.rate.rateId), spec: pngSpec(best.rate), oz: best.oz,
    amount: r2(best.rate.totalCharge.value), at: nowIso() } });
  return { oz: best.oz, rate: rateView(best.rate) };
}

/** Buys the quoted label: keeps the picture (private, deleted after 30 days) and marks the order shipped here. Amazon
    marks it shipped on its side and tells the buyer by itself. */
async function buy({ ref, id, order }, rateId, who) {
  const q = (order.amazon || {}).labelQuote;
  if (!q || q.rateId !== String(rateId) || !q.requestToken) fail("failed-precondition", "That price is old. Tap “New price” and buy again.");
  if (Date.now() - Date.parse(q.at) > 9 * 60 * 1000) fail("failed-precondition", "That price expired (Amazon keeps it a few minutes). Tap “New price” and buy again.");
  const d = await A().call("POST", "/shipping/v2/shipments", { json: { requestToken: q.requestToken, rateId: q.rateId, requestedDocumentSpecification: q.spec }, headers: BUSINESS });
  const p = (d && d.payload) || {};
  const pkg = (p.packageDocumentDetails || [])[0] || {};
  const doc = (pkg.packageDocuments || []).find((x) => String(x.type).toUpperCase() === "LABEL") || (pkg.packageDocuments || [])[0];
  if (!p.shipmentId || !doc || !doc.contents) fail("aborted", "Amazon didn't send the label. Look in the Amazon app (Manage orders) before buying again.");
  const path = `labels/amazon-${id}.png`;
  await deps.bucket().file(path).save(Buffer.from(doc.contents, "base64"), { contentType: "image/png", resumable: false, metadata: { cacheControl: "private, max-age=0" } });
  const at = nowIso();
  const label = { by: "amazon", path, url: "", tracking: String(pkg.trackingId || ""), shipmentId: String(p.shipmentId), cost: q.amount, fee: 0, oz: q.oz, at, boughtBy: who, test: false };
  const shipped = { status: "shipped", "amazon.status": "Shipped", "amazon.labelQuote": null, updatedAt: at,
    fulfillment: { ...(order.fulfillment || {}), carrier: "usps", tracking: label.tracking, url: "", shippedAt: at, labelCost: q.amount, label,
      labels: ((order.fulfillment && order.fulfillment.labels) || []).concat([label]) },
    timeline: (order.timeline || []).concat([{ at, status: "shipped", text: "Label bought on Amazon from the Hive Admin. Amazon tells the buyer." }]) };
  await ref.update(shipped);
  return { label, shipped: true };
}

/** Pure: the Amazon labels to forget: bought more than 30 days ago and still kept. */
function expired(orders, now = Date.now()) {
  return orders.filter((o) => { const L = o.fulfillment && o.fulfillment.label; return L && L.by === "amazon" && L.path && now - Date.parse(L.at) > KEEP_DAYS * 864e5; });
}

/** Once a day: deletes the Amazon label pictures (and their half-sheet PDFs) older than 30 days. */
async function cleanup() {
  const db = deps.db(), bucket = deps.bucket();
  const snap = await db.collection("orders").where("source", "==", "amazon").get();
  const all = snap.docs.map((d) => ({ id: d.id, ref: d.ref, ...d.data() }));
  let n = 0;
  for (const o of expired(all)) {
    const L = o.fulfillment.label;
    for (const p of [L.path, `labels/${o.id}-top-v2.pdf`, `labels/${o.id}-bottom-v2.pdf`]) await bucket.file(p).delete().catch(() => {});
    const keep = { ...L, path: "", deletedAt: nowIso() };
    await o.ref.update({ "fulfillment.label": keep, "fulfillment.labels": ((o.fulfillment.labels) || []).map((x) => (x && x.path === L.path ? keep : x)) });
    n++;
  }
  return n;
}

module.exports = { quote, buy, cleanup, _internal: { shipFrom, ratesRequest, pickRate, pngSpec, rateView, expired, KEEP_DAYS } };
