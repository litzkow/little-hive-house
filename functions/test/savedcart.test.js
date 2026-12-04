"use strict";
/* "Email me this cart" (savedcart.js): designs and plain packs are kept and emailed once; photo magnets aren't; the link
   gives the lines back; too many asks are refused; the news box subscribes. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket, fakeNet } = require("./fakes");
const deps = require("../deps");

function setup() {
  Object.assign(process.env, { RESEND_API_KEY: "re_x", ADMIN_EMAILS: "owner@lhh.com", SITE_URL: "https://littlehivehouse.com",
    MAIL_ADMIN: "support@littlehivehouse.com", UNSUBSCRIBE_SECRET: "s3cret", MAIL_POSTAL_ADDRESS: "PO Box 1, Carrollton, GA 30117" });
  const db = new FakeDB(), net = fakeNet();
  deps.set({ db, auth: new FakeAuth(), bucket: new FakeBucket(), getDownloadURL: async () => null });
  globalThis.fetch = net.fetch;
  return { db, net, S: require("../savedcart") };
}
const RAW = { headers: { "x-forwarded-for": "1.2.3.4" } };

test("saves designs and plain packs, emails the link once, and the link gives them back", async () => {
  const { db, net, S } = setup();
  const lines = [{ kind: "design", id: "places/new-york", qty: 2 }, { kind: "custom", id: "c1", photos: [{ n: 1 }] }, { kind: "design", id: "nope/x" }];
  assert.deepEqual(await S.saveCart({ email: "Ana@Example.com", lines, lang: "pt" }, null, RAW), { ok: true });
  const saved = [...db.docs.entries()].find(([k]) => k.startsWith("savedCarts/"));
  assert.ok(saved);
  assert.deepEqual(saved[1].lines, [{ kind: "design", id: "places/new-york", qty: 2 }]);
  assert.equal(saved[1].photos, 1);
  assert.equal(net.emails.length, 1);
  const e = net.emails[0];
  assert.match(JSON.stringify(e.to), /ana@example.com/);
  assert.match(e.subject, /Seu carrinho/);
  const id = saved[0].split("/")[1];
  assert.match(e.html, new RegExp(`\\?cart=${id}`));
  assert.ok(!db.docs.has("subscribers/ana@example.com"), "no news unless ticked");
  const back = await S.loadCart({ id });
  assert.deepEqual(back.lines.map((l) => [l.kind, l.id, l.qty, l.price]), [["design", "places/new-york", 2, 5]]);
});

test("nothing keepable is refused; expired links and odd ids too; the news box subscribes", async () => {
  const { db, net, S } = setup();
  await assert.rejects(S.saveCart({ email: "bo@example.com", lines: [{ kind: "custom", photos: [{}] }] }, null, RAW), /nothing in your cart/);
  await assert.rejects(S.loadCart({ id: "../x" }), /doesn't look right/);
  db.docs.set("savedCarts/abcdefghijklmnop", { lines: [{ kind: "design", id: "places/new-york", qty: 1 }], expiresAt: "2020-01-01T00:00:00Z" });
  await assert.rejects(S.loadCart({ id: "abcdefghijklmnop" }), /expired/);
  await S.saveCart({ email: "cy@example.com", lines: [{ kind: "design", id: "places/new-york" }], news: true }, null, RAW);
  assert.equal(db.get("subscribers/cy@example.com").source, "saved-cart");
  assert.ok(net.emails.some((m) => /cart/i.test(m.subject)));
});

test("three emails a day to one address at most", async () => {
  const { S } = setup();
  const l = [{ kind: "design", id: "places/new-york" }];
  for (let i = 0; i < 3; i++) await S.saveCart({ email: "di@example.com", lines: l }, null, { headers: { "x-forwarded-for": `9.9.9.${i}` } });
  await assert.rejects(S.saveCart({ email: "di@example.com", lines: l }, null, { headers: { "x-forwarded-for": "9.9.9.9" } }));
});
