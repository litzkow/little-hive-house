"use strict";
/* Access records (audit.js) and the 2-week review (security.js): what Amazon's data protection policy asks. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB } = require("./fakes");
const deps = require("../deps");
const audit = require("../audit");
const sec = require("../security");
const push = require("../push");

const DAY = 864e5;
const ADMIN = { uid: "a1", token: { email: "Owner@lhh.com", admin: true } };
const raw = (ip) => ({ headers: { "x-forwarded-for": `1.2.3.4, ${ip}` } });
const docs = (db, c) => [...db.docs.entries()].filter(([k]) => k.startsWith(`${c}/`)).map(([, v]) => v);
function setup() {
  const db = new FakeDB(); deps.set({ db });
  const pushes = []; const orig = push.notifyAdmins;
  push.notifyAdmins = async (kind, data) => { pushes.push({ kind, ...data }); return { sent: 1 }; };
  return { db, pushes, done: () => { push.notifyAdmins = orig; deps.reset(); } };
}
const quietly = async (fn) => { const l = console.log, lines = []; console.log = (x) => lines.push(String(x)); try { return [await fn(), lines]; } finally { console.log = l; } };

test("a record says who, what, which order, when and from which network, and never the request or customer data", async () => {
  const { db, done } = setup();
  const data = { orderId: "o123", action: "view", note: "Maria Silva, 10 Main St", email: "maria@x.com", shipping: { name: "Maria Silva" } };
  const [e, lines] = await quietly(() => audit.record({ fn: "adminAddNote", data, auth: ADMIN, raw: raw("203.0.113.77"), ms: 12 }));
  assert.equal(e.who, "owner@lhh.com"); assert.equal(e.order, "o123"); assert.equal(e.net, "203.0.113.x"); assert.equal(e.ok, true);
  const all = JSON.stringify(docs(db, "auditLog")) + lines.join();
  assert.equal(docs(db, "auditLog").length, 1);
  assert.doesNotMatch(all, /Maria|maria|Main St|203\.0\.113\.77/);
  const line = JSON.parse(lines[0]);
  assert.equal(line.severity, "NOTICE"); assert.equal(line.audit.fn, "adminAddNote");
  done();
});

test("kept at least 12 months; customers' functions and the screens that only refresh leave no document", async () => {
  const { db, done } = setup();
  assert.ok(audit.KEEP_DAYS >= 366);
  await quietly(async () => {
    await audit.record({ fn: "createCheckout", data: {}, auth: null });
    await audit.record({ fn: "adminAnalyticsLive", data: {}, auth: ADMIN });
  });
  assert.equal(docs(db, "auditLog").length, 0);
  // but somebody refused on those screens does
  await quietly(() => audit.record({ fn: "adminAnalyticsLive", data: {}, auth: null, raw: raw("198.51.100.4"), error: { code: "unauthenticated" } }));
  const d = docs(db, "auditLog");
  assert.equal(d.length, 1); assert.equal(d[0].denied, true); assert.equal(d[0].who, "");
  done();
});

test("a flood of refused tries stops filling the database, each one is still in the server log", async () => {
  const { db, done } = setup();
  const [, lines] = await quietly(async () => { for (let i = 0; i < 60; i++) await audit.record({ fn: "adminRefund", data: {}, auth: null, raw: raw("198.51.100.4"), error: { code: "unauthenticated" } }); });
  assert.ok(docs(db, "auditLog").length <= audit.DENIED_PER_HOUR * 2);       // the hour may turn in the middle
  assert.equal(lines.length, 60); assert.equal(JSON.parse(lines[0]).severity, "WARNING");
  done();
});

test("a database problem never breaks what the owner was doing", async () => {
  deps.set({ db: { collection() { throw new Error("down"); } } });
  const w = console.warn; console.warn = () => {};
  const [r] = await quietly(() => audit.record({ fn: "adminShip", data: {}, auth: ADMIN }));
  console.warn = w; deps.reset();
  assert.equal(r, null);
});

test("a spoofed first address doesn't count: the network is the one Google adds at the end", () => {
  assert.equal(audit.network({ headers: { "x-forwarded-for": "9.9.9.9, 203.0.113.5" } }), "203.0.113.x");
  assert.equal(audit.network({ headers: { "x-forwarded-for": "2001:db8:1:2:3:4:5:6" } }), "2001:db8:1");
  assert.equal(audit.network(null), "");
});

test("every 14 days a summary and a notification; a reminder after 3 days; nothing once it was reviewed", async () => {
  const { db, pushes, done } = setup();
  const t0 = Date.parse("2026-12-16T13:20:00Z");
  const add = (at, x) => db.collection("auditLog").add({ at, fn: "adminShip", who: "owner@lhh.com", ok: true, code: "ok", denied: false, net: "203.0.113.x", ...x });
  await add("2026-12-10T10:00:00.000Z", {}); await add("2026-12-11T10:00:00.000Z", { fn: "adminLabelPdf" });
  await add("2026-12-12T10:00:00.000Z", { ok: false, denied: true, who: "", net: "198.51.100.x", code: "unauthenticated" });
  assert.equal((await sec.daily({ now: t0 })).created, "2026-12-16");
  const r = db.get("securityReviews/2026-12-16");
  assert.equal(r.summary.people[0].calls, 2); assert.equal(r.summary.people[0].days, 2);
  assert.equal(r.summary.sensitive.labels, 1); assert.equal(r.summary.denied.total, 1); assert.equal(r.summary.newNets.length, 0);
  assert.deepEqual(await sec.daily({ now: t0 + DAY }), { created: null, reminded: null, overdue: 0 });
  assert.equal((await sec.daily({ now: t0 + 3 * DAY })).reminded, "2026-12-16");
  assert.equal((await sec.daily({ now: t0 + 4 * DAY })).reminded, null);
  const v = await sec.adminSecurity({ action: "confirm", id: "2026-12-16", note: "ok" }, ADMIN);
  assert.equal(v.reviews[0].status, "reviewed"); assert.equal(v.reviews[0].reviewedBy, "Owner@lhh.com");
  assert.equal((await sec.daily({ now: t0 + 8 * DAY })).reminded, null);
  await add("2026-12-20T10:00:00.000Z", { net: "192.0.2.x" });
  assert.equal((await sec.daily({ now: t0 + 14 * DAY - 60000 })).created, "2026-12-30");     // a minute early still counts
  assert.deepEqual(db.get("securityReviews/2026-12-30").summary.newNets.map((x) => x.net), ["192.0.2.x"]);
  assert.deepEqual(pushes.map((p) => p.event), ["review", "remind", "review"]);
  done();
});

test("deadlines: critical 7 days, high 30, counted from the first day it was seen", async () => {
  const { db, pushes, done } = setup();
  const now = Date.parse("2026-12-20T12:00:00Z"), at = "2026-12-20T00:00:00.000Z";
  const s = sec._internal.scanView("deps", { at, findings: [
    { id: "h", severity: "high", title: "H", firstSeen: "2026-11-25T12:00:00.000Z" }, { id: "c", severity: "critical", title: "C", firstSeen: "2026-12-10T12:00:00.000Z" },
    { id: "m", severity: "moderate", title: "M" }] }, now);
  assert.deepEqual(s.open.map((f) => [f.id, f.daysLeft]), [["c", -3], ["h", 5]]); assert.equal(s.overdue, 1); assert.equal(s.late, false);
  assert.equal(sec._internal.scanView("code", { at: "2026-11-01T00:00:00Z" }, now).late, true);
  await db.collection("securityReviews").doc("2026-12-19").set({ at, from: at, to: at, status: "reviewed" });
  await db.collection("securityScans").doc("deps").set({ at, findings: [{ id: "c", severity: "critical", title: "C", firstSeen: "2026-12-15T12:00:00.000Z" }] });
  await sec.daily({ now: now });
  assert.deepEqual(pushes.map((p) => p.event), ["deadline"]);
  done();
});

test("only owners: the page, the confirmation and the test record", async () => {
  const { done } = setup();
  for (const a of [null, { uid: "x", token: { email: "x@y.com" } }]) await assert.rejects(sec.adminSecurity({ action: "view" }, a), (e) => /unauthenticated|permission-denied/.test(e.code));
  await assert.rejects(sec.adminSecurity({ action: "confirm", id: "../x" }, ADMIN), (e) => e.code === "invalid-argument");
  await assert.rejects(sec.adminSecurity({ action: "confirm", id: "2020-01-01" }, ADMIN), (e) => e.code === "not-found");
  await assert.rejects(sec.adminSecurity({ action: "pentest", date: "2099-01-01", by: "x" }, ADMIN), (e) => e.code === "invalid-argument");
  const v = await sec.adminSecurity({ action: "pentest", date: "2026-12-01", by: "Security firm" }, ADMIN);
  assert.equal(v.pentest.by, "Security firm"); assert.equal(v.scans.length, 3); assert.equal(v.scans[0].late, true);
  done();
});

test("the owners' notification exists for each event", () => {
  for (const event of ["review", "remind", "deadline"]) { const m = push.message("admin_security", { event }); assert.ok(m.title && m.body && m.url === "/admin/#security", event); }
});
