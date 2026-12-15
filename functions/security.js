"use strict";
/* Security in the Hive Admin (Configurações › Segurança), Dec 15 2026: what Amazon's data protection policy asks of the
   shop, kept going without anybody having to remember.
     · every 14 days daily() sums up the access records (audit.js) in securityReviews/{day} and tells the owners' phones;
       one of them reads it and taps "Revisei". Until then it reminds every 3 days.
     · the scans (tools/security, GitHub Actions) leave their result in securityScans/{kind}; each problem keeps the day
       it was first seen, because critical ones must be fixed in 7 days and high ones in 30.
   Everything here is for the owners only. No customer data. */

const { fail, nowIso } = require("./config");
const deps = require("./deps");
const U = require("./util");

const DAY = 864e5;
const EVERY_DAYS = 14;
const REMIND_DAYS = 3;
const FIX_DAYS = { critical: 7, high: 30 };
const SCAN_EVERY_DAYS = { code: 30, deps: 30, site: 30 };
const PENTEST_DAYS = 365;
const MAX_ROWS = 5000;

const SENSITIVE = { adminLabelPdf: "labels", adminBuyLabel: "labels", adminPhotoUrls: "photos", adminReturnPhotos: "photos", adminRefund: "refunds", adminDeleteOrder: "deleted", claimAdmin: "grants" };

/** Pure: what happened between two dates, from the audit records. `known` = networks seen before, per owner. */
function summarize(rows, known = {}) {
  const out = { total: rows.length, people: [], denied: { total: 0, byNet: [] }, errors: 0, sensitive: { labels: 0, photos: 0, refunds: 0, deleted: 0, grants: 0 }, newNets: [], flags: [] };
  const people = {}, nets = {}, seen = {};
  for (const r of rows) {
    if (r.denied) { out.denied.total++; nets[r.net || "?"] = (nets[r.net || "?"] || 0) + 1; continue; }
    if (!r.ok && r.code === "internal") out.errors++;
    const who = r.who || "?";
    const p = people[who] = people[who] || { who, calls: 0, days: {}, last: "" };
    p.calls++; p.days[String(r.at).slice(0, 10)] = 1; if (r.at > p.last) p.last = r.at;
    if (r.ok && SENSITIVE[r.fn]) out.sensitive[SENSITIVE[r.fn]]++;
    if (r.net) {
      const s = seen[who] = seen[who] || {};
      if (!s[r.net] && !((known[who] || []).includes(r.net))) out.newNets.push({ who, net: r.net, at: r.at });
      s[r.net] = 1;
    }
  }
  out.people = Object.values(people).map((p) => ({ who: p.who, calls: p.calls, days: Object.keys(p.days).length, last: p.last })).sort((a, b) => b.calls - a.calls);
  out.denied.byNet = Object.entries(nets).map(([net, n]) => ({ net, n })).sort((a, b) => b.n - a.n).slice(0, 5);
  out.nets = Object.fromEntries(Object.entries(seen).map(([w, s]) => [w, Object.keys(s)]));
  const flag = (level, en, pt) => out.flags.push({ level, en, pt });
  if (out.denied.total >= 20) flag("high", `${out.denied.total} refused tries to use the admin`, `${out.denied.total} tentativas recusadas de entrar no painel`);
  else if (out.denied.total) flag("info", `${out.denied.total} refused tries (a few are normal, e.g. an expired sign-in)`, `${out.denied.total} tentativas recusadas (poucas é normal, como um login vencido)`);
  if (out.sensitive.deleted) flag("info", `${out.sensitive.deleted} orders deleted`, `${out.sensitive.deleted} pedidos apagados`);
  if (out.errors >= 10) flag("info", `${out.errors} unexpected errors`, `${out.errors} erros inesperados`);
  return out;
}

/** Pure: what a scan still has open, with how many days are left to fix each serious one. */
function scanView(kind, s, now = Date.now()) {
  if (!s) return { kind, at: null, late: true, open: [], overdue: 0 };
  const open = (s.findings || []).filter((f) => FIX_DAYS[f.severity]).map((f) => {
    const due = Date.parse(f.firstSeen || s.at) + FIX_DAYS[f.severity] * DAY;
    return { id: f.id, severity: f.severity, title: U.text(f.title, 200), firstSeen: f.firstSeen || s.at, daysLeft: Math.floor((due - now) / DAY) };
  }).sort((a, b) => a.daysLeft - b.daysLeft);
  return { kind, at: s.at, late: now - Date.parse(s.at) > SCAN_EVERY_DAYS[kind] * DAY, counts: s.counts || {}, open, overdue: open.filter((f) => f.daysLeft < 0).length };
}

async function rowsBetween(from, to) {
  const snap = await deps.db().collection("auditLog").where("at", ">=", from).limit(MAX_ROWS).get();
  return snap.docs.map((d) => d.data()).filter((r) => r.at < to);
}
async function scans(now) {
  const db = deps.db();
  return Promise.all(Object.keys(SCAN_EVERY_DAYS).map(async (k) => {
    const s = await db.collection("securityScans").doc(k).get();
    return scanView(k, s.exists ? s.data() : null, now);
  }));
}
async function reviews() {
  const snap = await deps.db().collection("securityReviews").orderBy("at", "desc").limit(60).get();
  return snap.docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => String(b.at).localeCompare(String(a.at)));
}

async function createReview(now, last) {
  const db = deps.db();
  const to = new Date(now).toISOString();
  const from = (last && last.to) || new Date(now - EVERY_DAYS * DAY).toISOString();
  const stateRef = db.collection("security").doc("state");
  const st = (await stateRef.get()).data() || {};
  const [rows, sc] = await Promise.all([rowsBetween(from, to), scans(now)]);
  const { nets, ...sum } = summarize(rows, st.nets || {});
  // the first summary ever has nothing to compare the networks with
  if (!last) sum.newNets = [];
  const doc = { at: to, from, to, status: "open", truncated: rows.length >= MAX_ROWS, summary: sum, scans: sc.map((s) => ({ kind: s.kind, at: s.at, open: s.open.length, overdue: s.overdue })), remindedAt: to };
  await db.collection("securityReviews").doc(to.slice(0, 10)).set(doc);
  const merged = { ...(st.nets || {}) };
  for (const [w, list] of Object.entries(nets)) merged[w] = [...new Set([...(merged[w] || []), ...list])].slice(-200);
  await stateRef.set({ nets: merged }, { merge: true });
  return { id: to.slice(0, 10), ...doc };
}

const push = (data) => require("./push").notifyAdmins("admin_security", data);

/** Every morning (index.js pushWatch): a new summary when 14 days went by, a reminder when nobody read the last one,
    and a warning when a serious problem found by a scan is about to miss its deadline. */
async function daily({ now = Date.now() } = {}) {
  const list = await reviews();
  const last = list[0] || null;
  const out = { created: null, reminded: null, overdue: 0 };
  if (!last || now - Date.parse(last.to) >= EVERY_DAYS * DAY - 6 * 36e5) {       // 6 h of slack: the hour changes a bit every day
    const r = await createReview(now, last);
    out.created = r.id;
    await push({ event: "review", flags: r.summary.flags.filter((f) => f.level === "high").length });
  } else if (last.status === "open" && now - Date.parse(last.remindedAt || last.at) >= REMIND_DAYS * DAY - 6 * 36e5) {
    await deps.db().collection("securityReviews").doc(last.id).set({ remindedAt: new Date(now).toISOString() }, { merge: true });
    out.reminded = last.id;
    await push({ event: "remind" });
  }
  const urgent = (await scans(now)).flatMap((s) => s.open).filter((f) => f.daysLeft <= 2);
  out.overdue = urgent.length;
  if (urgent.length) await push({ event: "deadline", count: urgent.length });
  return out;
}

/** adminSecurity({action: "view" | "confirm" | "pentest", ...}) */
async function adminSecurity(data, auth) {
  U.requireAdmin(auth);
  const action = U.text(data && data.action, 20) || "view";
  const db = deps.db();
  if (action === "confirm") {
    const id = U.text(data.id, 10, { required: true, field: "the review" });
    if (!/^\d{4}-\d{2}-\d{2}$/.test(id)) fail("invalid-argument", "That review is not valid.");
    const ref = db.collection("securityReviews").doc(id);
    const snap = await ref.get();
    if (!snap.exists) fail("not-found", "We couldn't find that review.");
    if (snap.data().status !== "reviewed") {
      await ref.set({ status: "reviewed", reviewedAt: nowIso(), reviewedBy: U.who(auth), note: U.text(data.note, 1000), problem: data.problem === true }, { merge: true });
    }
  } else if (action === "pentest") {
    // a penetration test that was really done: when, who did it, where the report is
    const at = U.text(data.date, 10, { required: true, field: "the date" });
    if (!/^\d{4}-\d{2}-\d{2}$/.test(at) || Number.isNaN(Date.parse(at)) || Date.parse(at) > Date.now() + DAY) fail("invalid-argument", "That date is not valid.");
    await db.collection("security").doc("state").set({ pentest: { at, by: U.text(data.by, 120, { required: true, field: "who did it" }), note: U.text(data.note, 500), savedBy: U.who(auth), savedAt: nowIso() } }, { merge: true });
  } else if (action !== "view") fail("invalid-argument", "Unknown action.");
  const now = Date.now();
  const [list, sc, st] = await Promise.all([reviews(), scans(now), db.collection("security").doc("state").get()]);
  const p = ((st.exists && st.data()) || {}).pentest || null;
  const last = list[0] || null;
  return {
    reviews: list.slice(0, 30), scans: sc, every: EVERY_DAYS,
    nextReview: last ? new Date(Date.parse(last.to) + EVERY_DAYS * DAY).toISOString() : null,
    pentest: p ? { at: p.at, by: p.by, note: p.note || "", late: now - Date.parse(p.at) > PENTEST_DAYS * DAY } : null,
  };
}

module.exports = { adminSecurity, daily, _internal: { summarize, scanView, EVERY_DAYS, REMIND_DAYS, FIX_DAYS } };
