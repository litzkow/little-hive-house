"use strict";
/* Access records of the Hive Admin (Dec 15 2026, Amazon's data protection policy: 12 months of logs, reviewed every 2
   weeks). index.js calls record() after every admin callable (admin* and claimAdmin), allowed or refused:
     · always one structured line in Google Cloud Logging (kept 13 months once tools/security/logs-12-months.sh ran);
     · and a document in auditLog/ (server writes, admins read, deleted by itself after KEEP_DAYS), which is what
       security.js sums up every 2 weeks. The screens that only refresh numbers (QUIET) stay out of it.
   Who, what, which order, when, did it work, from which network. Never the request itself, never customer data. */

const crypto = require("crypto");
const deps = require("./deps");
const { nowIso } = require("./config");

const KEEP_DAYS = 400;
const WAIT_MS = 1500;                     // the record never holds an owner's tap for longer than this
const DENIED_PER_HOUR = 20;               // refused tries kept per network and hour (all of them are in Cloud Logging)
const QUIET = new Set(["adminAnalytics", "adminAnalyticsLive", "adminPayouts", "adminPush:check", "adminPush:log"]);
const DENIED = new Set(["permission-denied", "unauthenticated"]);

const clip = (v, n) => String(v == null ? "" : v).replace(/[\u0000-\u001f]+/g, " ").trim().slice(0, n);
const idLike = (v, n = 64) => (/^[A-Za-z0-9_.:-]+$/.test(String(v || "")) ? String(v).slice(0, n) : "");

/** The last hop's network, never the full address: 203.0.113.x, 2001:db8:1. */
function network(raw) {
  const xf = raw && raw.headers && raw.headers["x-forwarded-for"];
  const list = String(Array.isArray(xf) ? xf.join(",") : xf || "").split(",").map((s) => s.trim()).filter(Boolean);
  const ip = list.length ? list[list.length - 1] : clip(raw && raw.ip, 60);   // Google adds the real one at the end
  const v4 = ip.match(/(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.\d{1,3}$/);
  if (v4) return `${v4[1]}.${v4[2]}.${v4[3]}.x`;
  if (/^[0-9a-f:]+$/i.test(ip) && ip.includes(":")) return ip.split(":").slice(0, 3).join(":");
  return "";
}

/** Pure: the record of one call. */
function entry({ fn, data, auth, raw, error, ms }) {
  const t = (auth && auth.token) || {};
  const d = data && typeof data === "object" ? data : {};
  const code = error ? clip(error.code || "internal", 40) : "ok";
  return {
    at: nowIso(), fn, action: idLike(d.action, 40), order: idLike(d.orderId),
    who: t.admin === true || fn === "claimAdmin" ? clip(t.email, 120).toLowerCase() : "", uid: idLike(auth && auth.uid),
    admin: t.admin === true, ok: !error, code, denied: !!error && DENIED.has(code), net: network(raw), ms: Math.max(0, Math.round(ms || 0)),
  };
}

const isAudited = (fn) => fn === "claimAdmin" || /^admin[A-Z]/.test(fn);

async function store(e) {
  const db = deps.db();
  if (e.denied) {
    // a flood of refused tries must not fill the database: the first ones of the hour are enough
    const hour = e.at.slice(0, 13);
    const ref = db.collection("auditDenied").doc(crypto.createHash("sha256").update(`${hour}:${e.net || "?"}`).digest("hex").slice(0, 32));
    let n = 0;
    await db.runTransaction(async (tx) => {
      const s = await tx.get(ref);
      n = ((s.exists && s.data().n) || 0) + 1;
      if (n <= DENIED_PER_HOUR + 1) tx.set(ref, { n, hour, net: e.net, expireAt: new Date(Date.now() + 2 * 864e5) });
    });
    if (n > DENIED_PER_HOUR) return false;
  }
  await db.collection("auditLog").add({ ...e, expireAt: new Date(Date.now() + KEEP_DAYS * 864e5) });
  return true;
}

/** Writes the record. Never throws and never waits more than WAIT_MS. */
async function record(info) {
  try {
    if (!isAudited(info.fn)) return null;
    const e = entry(info);
    console.log(JSON.stringify({ severity: e.denied ? "WARNING" : "NOTICE", message: `[audit] ${e.fn}${e.action ? `:${e.action}` : ""} ${e.code}`, audit: e }));
    if (e.ok && (QUIET.has(e.fn) || QUIET.has(`${e.fn}:${e.action}`))) return e;
    if (!deps.available()) return e;
    let timer;
    await Promise.race([store(e), new Promise((res) => { timer = setTimeout(res, WAIT_MS); })]).finally(() => clearTimeout(timer));
    return e;
  } catch (err) {
    console.warn("[audit] not saved", info && info.fn, err && err.message);
    return null;
  }
}

module.exports = { record, entry, network, isAudited, QUIET, KEEP_DAYS, DENIED_PER_HOUR };
