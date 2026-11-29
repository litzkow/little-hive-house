"use strict";
/* The owners' phones keep getting notifications (push.js): a phone Apple dropped is logged and remembered, the app puts
   it back by itself when it opens (action "check"), the morning watch emails which phone stopped and what to do, and a
   new order from every channel (site, Etsy, TikTok Shop, Amazon later through order-alert.js) sends email AND push. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");
const push = require("../push");

const KARINA = { uid: "u-karina", token: { admin: true, email: "karina@lhh.com", name: "Karina B" } };
const THIAGO = { uid: "u-thiago", token: { admin: true, email: "thiago@lhh.com", name: "Thiago L" } };
const DAY = 86400000;
const sub = (name) => ({ endpoint: `https://web.push.apple.com/${name}`, keys: { p256dh: "B".repeat(87), auth: "a".repeat(22) } });

function setup({ resend = true } = {}) {
  Object.assign(process.env, { ADMIN_EMAILS: "thiago@lhh.com,karina@lhh.com", MAIL_ADMIN: "support@littlehivehouse.com", SITE_URL: "https://littlehivehouse.com", MAIL_FROM: "Little Hive House <hello@littlehivehouse.com>" });
  if (resend) process.env.RESEND_API_KEY = "re_x"; else delete process.env.RESEND_API_KEY;
  const db = new FakeDB();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket() });
  push.resetCache();
  const pushed = [], emails = [], dead = new Set(), failing = new Set();
  push.setSender(async (s, payload) => {
    if ([...dead].some((d) => s.endpoint.endsWith(d))) { const e = new Error("Received unexpected response code"); e.statusCode = 410; throw e; }
    if ([...failing].some((d) => s.endpoint.endsWith(d))) { const e = new Error("socket hang up"); e.statusCode = 500; throw e; }
    pushed.push({ to: s.endpoint.split("/").pop(), ...JSON.parse(payload) });
  });
  globalThis.fetch = async (url, init = {}) => {
    const u = new URL(url);
    if (u.host === "api.resend.com") { emails.push(JSON.parse(init.body)); return { ok: true, status: 200, json: async () => ({ id: `em_${emails.length}` }) }; }
    return { ok: false, status: 404, json: async () => ({}) };
  };
  const log = () => [...db.docs].filter(([p]) => p.startsWith("adminPushLog/")).map(([, d]) => d).sort((a, b) => String(a.at).localeCompare(String(b.at)));
  const devices = () => [...db.docs].filter(([p]) => p.startsWith("adminPushDevices/")).map(([, d]) => d);
  const subs = () => [...db.docs].filter(([p]) => p.startsWith("adminPush/")).map(([, d]) => d);
  return { db, pushed, emails, dead, failing, log, devices, subs };
}
const on = (who, name, extra = {}) => push.adminPush({ action: "subscribe", subscription: sub(name), device: "iPhone", deviceId: `dev-${name}-0001`, ...extra }, who);
const mail = () => require("../mail");

test("Apple drops a phone (410): it leaves the list with a log line and the registry remembers who, when and why", async () => {
  const c = setup();
  await on(KARINA, "karina", { prefs: { quotes: false } });
  await on(THIAGO, "thiago");
  c.dead.add("karina");
  await mail().send({ to: "support@littlehivehouse.com", kind: "admin_contact", data: { contact: { name: "Jo", message: "hi" } } });
  assert.equal(c.subs().length, 1, "Karina's subscription is gone");
  assert.deepEqual(c.pushed.map((p) => p.to), ["thiago"]);
  const line = c.log().find((l) => l.event === "removed");
  assert.equal(line.reason, "gone-410");
  assert.equal(line.code, 410);
  assert.equal(line.email, "karina@lhh.com");
  assert.equal(line.device, "iPhone");
  assert.match(line.why, /cancelou/);
  assert.match(line.error, /unexpected response/);
  const dev = c.devices().find((d) => d.email === "karina@lhh.com");
  assert.equal(dev.active, false);
  assert.equal(dev.removedReason, "gone-410");
  assert.equal(dev.prefs.quotes, false, "her choices are kept for when she comes back");
});

test("20 failures in a row also leave the list, logged as failures", async () => {
  const c = setup();
  await on(KARINA, "karina");
  c.db.docs.set(`adminPush/${push.subId(sub("karina").endpoint)}`, { ...c.subs()[0], failures: 19 });
  c.failing.add("karina");
  await mail().send({ to: "support@littlehivehouse.com", kind: "admin_contact", data: { contact: { name: "Jo", message: "hi" } } });
  assert.equal(c.subs().length, 0);
  assert.equal(c.log().find((l) => l.event === "removed").reason, "failures");
});

test("check: the app opening puts a dropped phone back by itself, with its old choices, and logs it", async () => {
  const c = setup();
  await on(KARINA, "karina", { prefs: { quotes: false } });
  c.dead.add("karina");
  await push.notifyAdmins("admin_contact", { contact: { name: "Jo", message: "hi" } });
  assert.equal(c.subs().length, 0);
  // the phone made a new subscription (Apple gave it a new endpoint) and the app checks in
  c.dead.clear();
  const r = await push.adminPush({ action: "check", subscription: sub("karina-new"), device: "iPhone", deviceId: "dev-karina-0001" }, KARINA);
  assert.equal(r.restored, true);
  assert.match(r.why, /cancelou/);
  assert.equal(r.prefs.quotes, false);
  assert.equal(c.subs().length, 1);
  assert.equal(c.subs()[0].name, "Karina", "first name from the account");
  assert.equal(c.log().filter((l) => l.event === "restored").length, 1);
  const dev = c.devices().find((d) => d.email === "karina@lhh.com");
  assert.equal(dev.active, true);
  assert.equal(dev.removedReason, null);
  // the same subscription checking in again changes nothing and logs nothing
  const again = await push.adminPush({ action: "check", subscription: sub("karina-new"), device: "iPhone", deviceId: "dev-karina-0001" }, KARINA);
  assert.equal(again.restored, false);
  assert.equal(c.log().filter((l) => l.event === "restored").length, 1);
  // she gets the next order
  await mail().send({ to: "support@littlehivehouse.com", kind: "admin_new_order", data: { order: { id: "o1", number: "LHH-1010", name: "Ana", pricing: { total: 12 }, items: [] } } });
  assert.deepEqual(c.pushed.map((p) => p.to), ["karina-new"]);
});

test("check: a phone that still has its subscription but the endpoint changed replaces the old one (no duplicates)", async () => {
  const c = setup();
  await on(THIAGO, "thiago");
  await push.adminPush({ action: "check", subscription: sub("thiago-2"), device: "iPhone", deviceId: "dev-thiago-0001" }, THIAGO);
  assert.equal(c.subs().length, 1);
  assert.ok(c.subs()[0].endpoint.endsWith("thiago-2"));
  assert.equal(c.log().find((l) => l.event === "replaced").reason, "replaced");
  assert.equal(c.devices().length, 1);
  // a phone whose Safari data was cleared comes back with a new deviceId: the old entry stops counting as missing
  c.dead.add("thiago-2");
  await push.notifyAdmins("admin_contact", { contact: { name: "Jo", message: "hi" } });
  c.dead.clear();
  await push.adminPush({ action: "check", subscription: sub("thiago-3"), device: "iPhone", deviceId: "dev-thiago-new1" }, THIAGO);
  assert.deepEqual(c.devices().map((d) => d.active), [true]);
});

test("watch: a phone that left the list gets one email (and a push to the phone that still works), not every day", async () => {
  const c = setup();
  await on(KARINA, "karina");
  await on(THIAGO, "thiago");
  c.dead.add("karina");
  await push.notifyAdmins("admin_contact", { contact: { name: "Jo", message: "hi" } });
  c.pushed.length = 0;
  const now = Date.now();
  const r = await push.watchPush({ now });
  assert.equal(r.problems.length, 1);
  assert.match(r.problems[0].who, /iPhone de Karina \(karina@lhh\.com\)/);
  assert.match(r.problems[0].what, /saiu da lista/);
  assert.match(r.problems[0].fix, /Abra o Hive Admin/);
  assert.equal(c.emails.length, 1);
  assert.match(c.emails[0].subject, /Um aparelho parou de receber/);
  assert.match(c.emails[0].text, /Karina/);
  assert.match(c.emails[0].text, /Abra o Hive Admin nesse aparelho/);
  assert.match(c.emails[0].text, /Ainda recebem: iPhone de Thiago/);
  assert.deepEqual(c.pushed.map((p) => [p.to, p.title]), [["thiago", "🔕 Notificações: um aparelho parou"]]);
  // next morning: same problem, no new email
  await push.watchPush({ now: now + DAY });
  assert.equal(c.emails.length, 1);
  // 3 days later, still broken: reminded once more
  await push.watchPush({ now: now + 3 * DAY + 60000 });
  assert.equal(c.emails.length, 2);
  // she opens the app: fixed, nothing more to say
  await push.adminPush({ action: "check", subscription: sub("karina-back"), device: "iPhone", deviceId: "dev-karina-0001" }, KARINA);
  const r2 = await push.watchPush({ now: now + 7 * DAY });
  assert.equal(r2.problems.length, 0);
  assert.equal(c.emails.length, 2);
});

test("watch: a quiet phone gets a silent check; if Apple dropped it, the same morning says so", async () => {
  const c = setup();
  await on(KARINA, "karina");
  await on(THIAGO, "thiago");
  const old = new Date(Date.now() - 5 * DAY).toISOString();
  for (const [p, d] of [...c.db.docs]) if (p.startsWith("adminPush/")) c.db.docs.set(p, { ...d, createdAt: old, lastSentAt: old });
  c.dead.add("karina");
  const r = await push.watchPush();
  assert.equal(r.probed, 2);
  const check = c.pushed.find((p) => p.to === "thiago" && p.tag === "push-check");
  assert.equal(check.silent, true, "the check makes no sound");
  assert.equal(r.problems.length, 1);
  assert.match(r.problems[0].who, /Karina/);
  // the phone that just got the check is not checked again tomorrow
  c.pushed.length = 0;
  await push.watchPush({ now: Date.now() + DAY });
  assert.equal(c.pushed.filter((p) => p.tag === "push-check").length, 0);
});

test("watch: a phone that keeps failing, and an admin with no phone at all, are reported; turning off on purpose is not", async () => {
  const c = setup();
  await on(THIAGO, "thiago");
  c.failing.add("thiago");
  await push.notifyAdmins("admin_contact", { contact: { name: "Jo", message: "hi" } });
  const s = c.subs()[0];
  c.db.docs.set(`adminPush/${push.subId(s.endpoint)}`, { ...s, lastSentAt: new Date(Date.now() - 2 * DAY).toISOString() });
  const r = await push.watchPush();
  const texts = r.problems.map((p) => `${p.who}: ${p.what}`);
  assert.ok(texts.some((t) => /Thiago/.test(t) && /parou de receber: 1 envio falhou/.test(t)), texts.join(" | "));
  assert.ok(texts.some((t) => /^karina@lhh\.com: nenhum aparelho/.test(t)), "Karina never turned it on here");
  assert.equal(c.emails.length, 1);
  // Karina turns it on and then off on purpose: no alert about her
  await on(KARINA, "karina");
  await push.adminPush({ action: "unsubscribe", endpoint: sub("karina").endpoint }, KARINA);
  assert.equal(c.log().find((l) => l.event === "turned-off").email, "karina@lhh.com");
  const r2 = await push.watchPush({ now: Date.now() + 4 * DAY });
  assert.ok(!r2.problems.some((p) => /karina/.test(p.who)), "turned off on purpose: no alert about her");
});

test("watch: without the email key the push still goes out and it tries again later; the log keeps 180 days", async () => {
  const c = setup({ resend: false });
  await on(THIAGO, "thiago");
  await on(KARINA, "karina");
  c.dead.add("karina");
  await push.notifyAdmins("admin_contact", { contact: { name: "Jo", message: "hi" } });
  c.pushed.length = 0;
  c.db.docs.set("adminPushLog/old", { at: new Date(Date.now() - 200 * DAY).toISOString(), event: "removed" });
  const r = await push.watchPush();
  assert.equal(c.emails.length, 0);
  assert.equal(c.pushed[0].title, "🔕 Notificações: um aparelho parou");
  assert.equal(r.removedLog, 1);
  assert.equal(c.db.get("adminPushLog/old"), undefined);
});

test("Settings: the phones and the last changes, newest first", async () => {
  const c = setup();
  await on(KARINA, "karina");
  c.dead.add("karina");
  await push.notifyAdmins("admin_contact", { contact: { name: "Jo", message: "hi" } });
  const r = await push.adminPush({ action: "log" }, THIAGO);
  assert.equal(r.phones.length, 1);
  assert.equal(r.phones[0].active, false);
  assert.match(r.phones[0].why, /cancelou/);
  assert.equal(r.events[0].event, "removed");
  await assert.rejects(push.adminPush({ action: "log" }, { uid: "x", token: { email: "x@y.com" } }), /admin/i);
});

test("every channel: a new Etsy, TikTok Shop (and Amazon later) order sends the email AND the notification", async () => {
  const c = setup();
  await on(THIAGO, "thiago");
  const order = { number: "LHH-1050", name: "Jane Doe", source: "etsy", status: "paid", pricing: { total: 11.75 }, items: [{ kind: "design", id: "x", qty: 2 }], shipping: { address: { city: "Austin" } } };
  for (const source of ["etsy", "tiktok", "amazon"]) {
    c.pushed.length = 0; c.emails.length = 0;
    await require("../order-alert").newOrderAlert(`${source}-1`, { ...order, source }, source);
    assert.equal(c.emails.length, 1, `${source}: email`);
    assert.match(c.emails[0].subject, /LHH-1050/);
    assert.equal(c.pushed.length, 1, `${source}: push`);
    assert.equal(c.pushed[0].title, "🛒 Novo pedido LHH-1050");
    assert.equal(c.pushed[0].url, `/admin/#order/${source}-1`);
  }
  // the email service down: the phone still hears about it
  c.pushed.length = 0;
  globalThis.fetch = async () => { throw new Error("network down"); };
  await require("../order-alert").newOrderAlert("etsy-2", { ...order, number: "LHH-1051" }, "etsy");
  assert.equal(c.pushed[0].title, "🛒 Novo pedido LHH-1051");
  // the Etsy and TikTok importers go through order-alert.js
  const fs = require("fs"), path = require("path");
  for (const f of ["etsy-orders.js", "tiktok-orders.js"]) assert.match(fs.readFileSync(path.join(__dirname, "..", f), "utf8"), /order-alert"\)\.newOrderAlert\(/, f);
});
