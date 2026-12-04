"use strict";
/* Amazon (amazon.js): the app's keys are checked with Amazon before they are kept; requests carry a fresh token. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth } = require("./fakes");
const deps = require("../deps");

const ADMIN = { uid: "u", token: { admin: true, email: "thiago@lhh.com" } };
function setup(handler) {
  process.env.ADMIN_EMAILS = "thiago@lhh.com";
  const db = new FakeDB(); deps.set({ db, auth: new FakeAuth() });
  const M = require("../amazon");
  const calls = [];
  M._internal.setTransport(async (url, init) => { calls.push({ url, init }); return handler(url, init); }, () => 1e12);
  return { db, M, calls };
}
const ok = (j, status = 200) => ({ ok: status < 400, status, json: async () => j });
const KEYS = { clientId: "amzn1.application-oa2-client.abc", clientSecret: "x".repeat(40), refreshToken: "Atzr|" + "y".repeat(60) };

test("connect: keys checked (token, then the shop's marketplaces), kept, and the page never gets them back", async () => {
  const { db, M, calls } = setup((url) => {
    if (url.startsWith("https://api.amazon.com/auth/o2/token")) return ok({ access_token: "Atza|tok", expires_in: 3600 });
    if (url.includes("/sellers/v1/marketplaceParticipations")) return ok({ payload: [{ marketplace: { id: "ATVPDKIKX0DER", countryCode: "US" }, participation: { isParticipating: true }, storeName: "Little Hive House" }] });
    throw new Error("unexpected " + url);
  });
  const s = await M.adminAmazon({ action: "connect", ...KEYS }, ADMIN);
  assert.equal(s.connected, true); assert.equal(s.store, "Little Hive House");
  assert.ok(!JSON.stringify(s).includes("Atzr|") && !JSON.stringify(s).includes("xxxxxxxx"));
  assert.equal(db.get("amazon/auth").refreshToken, KEYS.refreshToken);
  assert.equal(calls[1].init.headers["x-amz-access-token"], "Atza|tok");
});

test("connect: wrong keys are refused and nothing is kept", async () => {
  const { db, M } = setup((url) => (url.includes("auth/o2/token") ? ok({ error: "invalid_client", error_description: "Client authentication failed" }, 401) : ok({})));
  await assert.rejects(M.adminAmazon({ action: "connect", ...KEYS }, ADMIN), /Client authentication failed/);
  assert.equal(db.get("amazon/auth"), undefined);
  await assert.rejects(M.adminAmazon({ action: "connect", ...KEYS, refreshToken: "nope" }, ADMIN), /refresh token/);
  // copied on a phone: spaces and line breaks don't matter
  const ok2 = setup((url) => (url.includes("auth/o2/token") ? ok({ access_token: "Atza|t" }) : ok({ payload: [] })));
  await ok2.M.adminAmazon({ action: "connect", ...KEYS, refreshToken: " " + KEYS.refreshToken.slice(0, 20) + "\n" + KEYS.refreshToken.slice(20) + " \u200B" }, ADMIN);
  assert.equal(ok2.db.get("amazon/auth").refreshToken, KEYS.refreshToken);
  await assert.rejects(M.adminAmazon({ action: "status" }, { uid: "x", token: {} }));
});
