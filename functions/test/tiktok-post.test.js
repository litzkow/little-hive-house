"use strict";
/* TikTok automático (tiktok-post.js), 8 Dec 2026: the Instagram caption adapted for TikTok, never the same video twice
   (records, ids, captions, the account's own videos, hand-ticked ones), what goes next (oldest first, older videos wait
   for an OK, a few a day), connecting (Login Kit), and the posting flow (draft and direct) over a fake TikTok. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth, FakeBucket } = require("./fakes");
const deps = require("../deps");

const ADMIN = { uid: "u-thiago", token: { admin: true, email: "thiago@lhh.com" } };
const MB = 1024 * 1024;
const T0 = Date.parse("2026-12-08T19:00:00Z");           // 2 pm in New York
const H = 3600000;
const KEY = "awtestclientkey123", SECRET = "s3cr3t_client_secret_value_0123";

const TP = require("../tiktok-post");
const I = TP._internal;

function setup({ now = T0 } = {}) {
  Object.assign(process.env, { ADMIN_EMAILS: "thiago@lhh.com", SITE_URL: "https://littlehivehouse.com" });
  const db = new FakeDB(), bucket = new FakeBucket();
  deps.set({ db, auth: new FakeAuth(), bucket });
  const pushes = [];
  require("../push").setSender(async (sub, payload) => { pushes.push(JSON.parse(payload)); return { statusCode: 201 }; });
  db.docs.set("adminPush/a", { endpoint: "https://push/thiago", keys: { p256dh: "k", auth: "a" }, uid: "u-thiago" });
  const clock = { t: now };
  const tt = { calls: [], puts: [], status: [], list: [], init: 0, failPut: null, failInit: null, creator: null, igBytes: null, tokens: 0 };
  const res = (status, j) => ({ ok: status >= 200 && status < 300, status, json: async () => j, arrayBuffer: async () => new ArrayBuffer(0) });
  const ok = (data) => res(200, { data, error: { code: "ok", message: "", log_id: "l" } });
  TP.setTransport(async (url, opts = {}) => {
    const u = new URL(String(url));
    const m = opts.method || "GET";
    let body = opts.body;
    if (typeof body === "string" && /json/.test((opts.headers || {})["Content-Type"] || "")) body = JSON.parse(body);
    tt.calls.push({ m, path: u.pathname, u, body, headers: opts.headers || {} });
    if (u.host === "scontent.cdninstagram.com") {
      if (!tt.igBytes) return res(403, {});
      return { ok: true, status: 200, json: async () => ({}), arrayBuffer: async () => tt.igBytes.buffer.slice(tt.igBytes.byteOffset, tt.igBytes.byteOffset + tt.igBytes.length) };
    }
    if (u.host === "upload.tiktok.test") {
      const range = opts.headers["Content-Range"];
      tt.puts.push({ range, len: opts.body.length, type: opts.headers["Content-Type"] });
      if (tt.failPut && tt.failPut(tt.puts.length)) return res(500, {});
      const [, , end, total] = /bytes (\d+)-(\d+)\/(\d+)/.exec(range);
      return res(Number(end) + 1 === Number(total) ? 201 : 206, {});
    }
    if (u.pathname === "/v2/oauth/token/") {
      const f = Object.fromEntries(new URLSearchParams(body));
      tt.tokens += 1;
      tt.lastToken = f;
      if (f.client_secret !== SECRET) return res(400, { error: "invalid_client", error_description: "Client secret is wrong" });
      const n = f.grant_type === "authorization_code" ? 1 : 2;
      return res(200, { access_token: `act.${n}`, expires_in: 86400, open_id: "open1", refresh_expires_in: 31536000, refresh_token: `rft.${n}`,
        scope: f.grant_type === "authorization_code" ? tt.grant || "user.info.basic,video.upload,video.publish,video.list" : undefined, token_type: "Bearer" });
    }
    if (u.pathname === "/v2/oauth/revoke/") return res(200, {});
    if (u.pathname === "/v2/post/publish/creator_info/query/") {
      return ok(tt.creator || { creator_username: "littlehivehouse", creator_nickname: "Little Hive House", creator_avatar_url: "https://p16/a.jpg",
        privacy_level_options: ["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "SELF_ONLY"], comment_disabled: false, duet_disabled: false, stitch_disabled: true, max_video_post_duration_sec: 600 });
    }
    if (u.pathname === "/v2/user/info/") return ok({ user: { display_name: "Little Hive House", avatar_url: "https://p16/a.jpg" } });
    if (u.pathname === "/v2/video/list/" && tt.listFail) return res(500, { error: { code: "internal_error", message: "try later" } });
    if (u.pathname === "/v2/video/list/") return ok({ videos: tt.list, has_more: false, cursor: 0 });
    if (u.pathname === "/v2/post/publish/inbox/video/init/" || u.pathname === "/v2/post/publish/video/init/") {
      tt.init += 1;
      if (tt.failInit) return res(400, { error: { code: tt.failInit, message: "nope", log_id: "x" } });
      return ok({ publish_id: `v_pub~${tt.init}`, upload_url: `https://upload.tiktok.test/video/?upload_id=${tt.init}` });
    }
    if (u.pathname === "/v2/post/publish/status/fetch/") return ok(tt.status.length ? tt.status.shift() : { status: "PROCESSING_UPLOAD" });
    return res(404, { error: { code: "not_found", message: `fake: no route ${m} ${u.pathname}` } });
  }, () => clock.t, async () => {}, { tries: 2, ms: 0 });
  return { db, bucket, pushes, clock, tt };
}

/** Saved keys + a live connection (as after "Connect TikTok"). */
function connect(db, { scopes = ["user.info.basic", "video.upload", "video.publish", "video.list"], on = true, since = new Date(T0 - 10 * 86400000).toISOString(), mode = "draft", audited = false, perDay = 1 } = {}) {
  db.docs.set("tiktokpost/auth", { clientKey: KEY, clientSecret: SECRET, access: "act.1", refresh: "rft.1", accessExpiresAt: T0 + 20 * H,
    refreshExpiresAt: T0 + 300 * 86400000, scopes, username: "littlehivehouse" });
  db.docs.set("tiktokpost/settings", { on, mode, audited, perDay, since, yourBrand: true, withList: true });
}
/** A video that went out on Instagram `hoursAgo` ago, with its original in Storage. */
function video(db, bucket, id, { hoursAgo = 5, caption = `Painted ${id} magnets, made by hand in our studio #fridgemagnets #reels`, size = 3 * MB, igId = `ig${id}`, extra = {} } = {}) {
  const path = `content/${id}/1765000000000-${id}.mov`;
  if (size) bucket.files.set(path, { data: Buffer.alloc(size, 7), contentType: "video/quicktime" });
  db.docs.set(`content/${id}`, { title: `Video ${id}`, kind: "video", status: "posted", caption, igId, nets: { instagram: true },
    posted: { instagram: new Date(T0 - hoursAgo * H).toISOString() }, files: size ? [{ path, name: `${id}.mov`, type: "video/quicktime", dur: 20 }] : [], ...extra });
}

/* ---------- the caption ---------- */
test("caption: Instagram's, adapted for TikTok (own tags kept, Instagram-only ones out, @ of others as a name, Reel → video)", () => {
  const ig = "New Painted Places magnets are here! 🎨 Watch the full Reel, filmed with @maria.silva. Thanks @littlehivehouse fans\n" +
    "Write to hello@littlehivehouse.com · instagram.com/reel/abc\n.\n.\n.\n#reels #fridgemagnets #Handmade #handmade #explorepage #giftideas";
  const out = I.adaptCaption(ig);
  assert.equal(out, "New Painted Places magnets are here! 🎨 Watch the full video, filmed with maria.silva. Thanks @littlehivehouse fans\n" +
    "Write to hello@littlehivehouse.com · instagram.com/reel/abc\n\n#fridgemagnets #Handmade #giftideas");
  // no hashtags at all: three of the shop's
  assert.equal(I.adaptCaption("Packing orders today"), "Packing orders today\n\n#fridgemagnets #handmade #smallbusiness");
  // at most 8 hashtags, counting the ones inside the text
  const many = I.adaptCaption("Our #handmade magnets\n" + Array.from({ length: 20 }, (_, k) => `#tag${k}`).join(" "));
  assert.equal((many.match(/#\w+/g) || []).length, 8);
  // TikTok's 2200 characters, the hashtags kept at the end
  const long = I.adaptCaption("word ".repeat(800) + "\n#magnets #gifts");
  assert.ok(long.length <= 2200);
  assert.match(long, /…\n\n#magnets #gifts$/);
});

test("capKey: the start of a caption without hashtags, @, accents or punctuation; too short gives nothing", () => {
  assert.equal(I.capKey("Ímãs NOVOS: Painted Places!! #reels @x"), I.capKey("imas novos painted places"));
  assert.equal(I.capKey("Hi! #x"), "");
});

/* ---------- what goes next ---------- */
test("the line: older videos wait for an OK, new ones go oldest first after 30 minutes, no file / Stories / ticked ones never by themselves", () => {
  const since = new Date(T0 - 48 * H).toISOString();
  const s = { since, perDay: 1 };
  const v = (id, hoursAgo, extra = {}) => ({ id, kind: "video", caption: `caption of ${id} long enough`, files: [{ path: `content/${id}/a.mov`, type: "video/quicktime" }],
    posted: { instagram: new Date(T0 - hoursAgo * H).toISOString() }, ...extra });
  const items = [v("old", 100), v("b", 10), v("a", 20), v("fresh", 0.2), v("nofile", 15, { files: [] }), v("story", 30, { sched: { format: "story" } }),
    v("ticked", 40, { posted: { instagram: new Date(T0 - 40 * H).toISOString(), tiktok: "x" } }), { id: "photo", kind: "photo", posted: { instagram: "2026-12-07T00:00:00Z" } }];
  assert.equal(I.queueState(items[0], null, s), "review");
  assert.equal(I.queueState(items[1], null, s), "pending");
  assert.equal(I.queueState(items[4], null, s), "nofile");
  assert.equal(I.queueState(items[5], null, s), "review");
  assert.equal(I.queueState(items[6], null, s), "manual");
  assert.equal(I.pickNext(items, {}, s, T0).id, "a");                          // oldest of the new ones
  assert.equal(I.pickNext(items, { a: { state: "inbox" } }, s, T0).id, "b");
  assert.equal(I.pickNext(items, { a: { state: "inbox" }, b: { state: "skipped" } }, s, T0), null);   // "fresh" settles 30 min first
  assert.equal(I.pickNext(items, { old: { state: "approved" } }, s, T0).id, "old");                   // an OK'd older one, oldest first
  // the automation never turned on: nothing is "new"
  assert.equal(I.pickNext(items, {}, { since: "" }, T0), null);
  // a failed send: again only when it surely didn't reach TikTok, 2 hours later, 3 times at most
  const f = (o) => ({ a: { state: "failed", lastTry: new Date(T0 - 3 * H).toISOString(), attempts: 1, safeRetry: true, ...o }, b: { state: "skipped" } });
  assert.equal(I.pickNext(items, f({}), s, T0).id, "a");
  assert.equal(I.pickNext(items, f({ safeRetry: false }), s, T0), null);
  assert.equal(I.pickNext(items, f({ attempts: 3 }), s, T0), null);
  assert.equal(I.pickNext(items, f({ lastTry: new Date(T0 - H).toISOString() }), s, T0), null);
});

test("spacing: 10 am to 8 pm in New York, the day's limit, 3 hours apart", () => {
  const s = { perDay: 2 };
  assert.deepEqual(I.canPostNow(s, {}, T0), { ok: true, today: 0 });
  assert.equal(I.canPostNow(s, {}, Date.parse("2026-12-08T13:00:00Z")).why, "hours");      // 8 am
  assert.equal(I.canPostNow(s, {}, Date.parse("2026-12-09T01:30:00Z")).why, "hours");      // 8:30 pm
  const sent = (h) => ({ sentAt: new Date(T0 - h * H).toISOString() });
  assert.equal(I.canPostNow(s, { a: sent(1) }, T0).why, "gap");
  assert.equal(I.canPostNow(s, { a: sent(3.5) }, T0).ok, true);
  assert.equal(I.canPostNow(s, { a: sent(3.5), b: sent(4) }, T0).why, "limit");
  assert.equal(I.canPostNow(s, { a: sent(30), b: sent(31) }, T0).ok, true);               // yesterday's don't count
});

test("never twice: the same Instagram post, a caption already on TikTok, a ticked card, the account's own videos", () => {
  const it = { id: "x", kind: "video", caption: "Painted Places magnets, made by hand in our studio", igId: "17", posted: { instagram: "2026-12-08T10:00:00Z" } };
  assert.equal(I.blockedBy(it, [it], {}, []), null);
  assert.deepEqual(I.blockedBy({ ...it, posted: { ...it.posted, tiktok: "t" } }, [it], {}, null), { state: "manual", note: "card" });
  // another record (a copy of the post made by the Meta sync) with the same Instagram id is on TikTok
  assert.equal(I.blockedBy(it, [it], { y: { state: "posted", ids: ["ig:17"] } }, null).state, "dupe");
  assert.equal(I.blockedBy(it, [it], { y: { state: "skipped", ids: ["ig:17"] } }, null), null);
  // a card ticked "Posted on TikTok" with the same id
  assert.equal(I.blockedBy(it, [it, { id: "z", igId: "17", posted: { tiktok: "t" } }], {}, null).state, "dupe");
  // the same start of caption: waits for the owners
  const r = I.blockedBy(it, [it], { y: { state: "inbox", key: I.capKey(it.caption) } }, null);
  assert.deepEqual([r.state, r.dupOf], ["review", "y"]);
  // already on the account (posted by hand), with TikTok's own link
  const f = I.blockedBy(it, [it], {}, [{ id: "73", key: I.capKey("Painted Places magnets, made by hand in our studio #handmade"), link: "https://www.tiktok.com/@littlehivehouse/video/73", t: 1765000000 }]);
  assert.equal(f.state, "found");
  assert.equal(f.link, "https://www.tiktok.com/@littlehivehouse/video/73");
  // "post it" from the owners skips the caption checks, never the ids
  assert.equal(I.blockedBy(it, [it], { y: { state: "inbox", key: I.capKey(it.caption) } }, null, { force: true }), null);
  assert.equal(I.blockedBy(it, [it], { y: { state: "posted", ids: ["ig:17"] } }, null, { force: true }).state, "dupe");
});

test("chunks: up to 64 MB in one piece; bigger in 32 MB pieces, the last one carrying the rest; over 4 GB refused", () => {
  assert.deepEqual(I.chunkPlan(3 * MB), { chunk: 3 * MB, count: 1 });
  assert.deepEqual(I.chunkPlan(64 * MB), { chunk: 64 * MB, count: 1 });
  const p = I.chunkPlan(100 * MB);
  assert.deepEqual(p, { chunk: 32 * MB, count: 3 });
  assert.deepEqual(I.chunkRange(p, 100 * MB, 2), [64 * MB, 100 * MB - 1]);
  assert.throws(() => I.chunkPlan(4097 * MB), /4 GB/);
  assert.equal(I.effectiveMode({ mode: "public", audited: false }), "draft");
  assert.equal(I.effectiveMode({ mode: "public", audited: true }), "public");
  assert.equal(I.effectiveMode({}), "draft");
});

/* ---------- connecting ---------- */
test("admins only; the client key and secret are checked, kept on the server and never sent back", async () => {
  const { db } = setup();
  await assert.rejects(TP.adminTikTokPost({ action: "status" }, { uid: "u", token: {} }), /admins/);
  await assert.rejects(TP.adminTikTokPost({ action: "saveKeys", clientKey: "x", clientSecret: SECRET }, ADMIN), /client key/);
  await assert.rejects(TP.adminTikTokPost({ action: "saveKeys", clientKey: KEY, clientSecret: "short" }, ADMIN), /client secret/);
  const s = await TP.adminTikTokPost({ action: "saveKeys", clientKey: ` ${KEY}\n`, clientSecret: SECRET }, ADMIN);
  assert.equal(s.keys.saved, true);
  assert.equal(s.connected, false);
  assert.equal(s.mode, "draft");
  assert.equal(s.redirectUri, "https://littlehivehouse.com/admin/tiktok-post-callback.html");
  assert.equal(JSON.stringify(s).includes(SECRET), false);
  assert.equal(db.get("tiktokpost/auth").clientSecret, SECRET);
});

test("connect: Login Kit link (key, scopes, redirect, state); the code becomes tokens; the account's @ is read; refresh when old", async () => {
  const { db, tt, clock } = setup();
  await assert.rejects(TP.adminTikTokPost({ action: "start" }, ADMIN), /client key and secret/);
  await TP.adminTikTokPost({ action: "saveKeys", clientKey: KEY, clientSecret: SECRET }, ADMIN);
  const { url } = await TP.adminTikTokPost({ action: "start" }, ADMIN);
  const u = new URL(url);
  assert.equal(u.origin + u.pathname, "https://www.tiktok.com/v2/auth/authorize/");
  assert.equal(u.searchParams.get("client_key"), KEY);
  assert.equal(u.searchParams.get("scope"), "user.info.basic,video.upload,video.publish,video.list");
  assert.equal(u.searchParams.get("response_type"), "code");
  assert.equal(u.searchParams.get("redirect_uri"), "https://littlehivehouse.com/admin/tiktok-post-callback.html");
  const state = u.searchParams.get("state");
  await assert.rejects(TP.adminTikTokPost({ action: "finish", code: "c1", state: "other" }, ADMIN), /doesn't match/);
  const s = await TP.adminTikTokPost({ action: "finish", code: "c1*!", state }, ADMIN);
  assert.deepEqual([tt.lastToken.grant_type, tt.lastToken.code, tt.lastToken.redirect_uri, tt.lastToken.client_key], ["authorization_code", "c1*!", "https://littlehivehouse.com/admin/tiktok-post-callback.html", KEY]);
  assert.equal(s.connected, true);
  assert.equal(s.account.username, "littlehivehouse");
  assert.deepEqual(s.scopes, ["user.info.basic", "video.upload", "video.publish", "video.list"]);
  assert.equal(db.get("tiktokpost/auth").access, "act.1");
  assert.equal(db.get("tiktokpost/oauth"), undefined);
  assert.equal(JSON.stringify(s).includes("act.1") || JSON.stringify(s).includes("rft.1"), false);
  // a day later the access token is refreshed (the refresh token kept)
  clock.t += 25 * H;
  assert.equal(await I.accessToken(), "act.2");
  assert.equal(tt.lastToken.grant_type, "refresh_token");
  assert.equal(db.get("tiktokpost/auth").refresh, "rft.2");
  // turning on: needs the connection, remembers since when (older videos wait for an OK); public needs the audit
  await assert.rejects(TP.adminTikTokPost({ action: "settings", mode: "public" }, ADMIN), /audit/);
  const on = await TP.adminTikTokPost({ action: "settings", on: true, perDay: 9 }, ADMIN);
  assert.equal(on.settings.on, true);
  assert.equal(on.settings.perDay, 3);
  assert.equal(on.settings.since, new Date(clock.t).toISOString());
  const pub = await TP.adminTikTokPost({ action: "settings", mode: "public", audited: true }, ADMIN);
  assert.equal(pub.mode, "public");
  // disconnecting forgets the tokens, keeps the app's keys, and stops the robot
  const off = await TP.adminTikTokPost({ action: "disconnect" }, ADMIN);
  assert.equal(off.connected, false);
  assert.equal(off.keys.saved, true);
  assert.equal(off.settings.on, false);
});

/* ---------- posting ---------- */
test("draft mode: the robot sends the oldest new video to the TikTok inbox in one piece, once; the owners get a push; then the next day the next one", async () => {
  const { db, bucket, tt, pushes, clock } = setup();
  connect(db);
  video(db, bucket, "v1", { hoursAgo: 30 });
  video(db, bucket, "v2", { hoursAgo: 5 });
  tt.status.push({ status: "SEND_TO_USER_INBOX" });
  let r = await TP.run();
  assert.equal(r.sent.id, "v1");
  assert.equal(r.sent.state, "inbox");
  const init = tt.calls.find((c) => c.path === "/v2/post/publish/inbox/video/init/");
  assert.deepEqual(init.body, { source_info: { source: "FILE_UPLOAD", video_size: 3 * MB, chunk_size: 3 * MB, total_chunk_count: 1 } });
  assert.equal(init.headers.Authorization, "Bearer act.1");
  assert.deepEqual(tt.puts, [{ range: `bytes 0-${3 * MB - 1}/${3 * MB}`, len: 3 * MB, type: "video/quicktime" }]);
  const rec = db.get("tiktokpostVideos/v1");
  assert.equal(rec.state, "inbox");
  assert.equal(rec.publishId, "v_pub~1");
  assert.equal(rec.sentCaption, "Painted v1 magnets, made by hand in our studio #fridgemagnets");   // #reels is Instagram's
  assert.equal(db.get("content/v1").tiktokAuto.state, "inbox");
  assert.equal(db.get("content/v1").posted.tiktok, undefined);             // a draft isn't out yet
  assert.equal(pushes.length, 1);
  assert.match(pushes[0].body, /Video v1.*rascunho/);
  assert.equal(pushes[0].url, "/admin/#ttpost");
  // the same day: the limit (1 a day)
  clock.t += 4 * H;
  r = await TP.run();
  assert.equal(r.why, "limit");
  assert.equal(tt.init, 1);
  // the next day: v2 (v1 is never sent again), and the owners posted v1's draft (TikTok says so)
  clock.t = T0 + 24 * H;
  tt.status.push({ status: "PUBLISH_COMPLETE", publicaly_available_post_id: [7311] }, { status: "SEND_TO_USER_INBOX" });
  r = await TP.run();
  assert.equal(r.polled, 1);
  assert.equal(db.get("tiktokpostVideos/v1").state, "posted");
  assert.equal(db.get("tiktokpostVideos/v1").link, "https://www.tiktok.com/@littlehivehouse/video/7311");
  assert.ok(db.get("content/v1").posted.tiktok);
  assert.equal(r.sent.id, "v2");
  assert.equal(tt.init, 2);
  clock.t = T0 + 48 * H;
  r = await TP.run();
  assert.equal(r.why, "nothing");
  assert.equal(tt.init, 2);
});

test("direct public post (after the audit): creator info first, the adapted caption and privacy, a 70 MB file in 32 MB pieces", async () => {
  const { db, bucket, tt, pushes } = setup();
  connect(db, { mode: "public", audited: true });
  video(db, bucket, "big", { size: 70 * MB, caption: "Our new Reel! Magnets for every city you love ❤️\n.\n#reels #magnets #citylove" });
  tt.status.push({ status: "PROCESSING_UPLOAD" }, { status: "PUBLISH_COMPLETE", publicaly_available_post_id: [99] });
  const r = await TP.run();
  assert.equal(r.sent.state, "posted");
  const calls = tt.calls.map((c) => c.path);
  assert.ok(calls.indexOf("/v2/post/publish/creator_info/query/") < calls.indexOf("/v2/post/publish/video/init/"));
  const init = tt.calls.find((c) => c.path === "/v2/post/publish/video/init/");
  assert.deepEqual(init.body.post_info, { title: "Our new video! Magnets for every city you love ❤️\n\n#magnets #citylove", privacy_level: "PUBLIC_TO_EVERYONE",
    disable_comment: false, disable_duet: false, disable_stitch: true, brand_content_toggle: false, brand_organic_toggle: true });
  assert.deepEqual(init.body.source_info, { source: "FILE_UPLOAD", video_size: 70 * MB, chunk_size: 32 * MB, total_chunk_count: 2 });
  assert.deepEqual(tt.puts.map((p) => p.range), [`bytes 0-${32 * MB - 1}/${70 * MB}`, `bytes ${32 * MB}-${70 * MB - 1}/${70 * MB}`]);
  assert.equal(db.get("content/big").tiktokAuto.link, "https://www.tiktok.com/@littlehivehouse/video/99");
  assert.match(pushes[0].body, /Saiu no TikTok/);
});

test("private mode: SELF_ONLY; a video longer than the account may post fails before anything is sent (safe to retry)", async () => {
  const { db, bucket, tt } = setup();
  connect(db, { mode: "private" });
  video(db, bucket, "p1");
  tt.creator = { creator_username: "littlehivehouse", privacy_level_options: ["SELF_ONLY"], max_video_post_duration_sec: 10 };
  const r = await TP.run();
  assert.equal(r.sent.state, "failed");
  assert.equal(r.sent.errCode, "too_long");
  assert.equal(r.sent.safeRetry, true);
  assert.equal(tt.init, 0);
  tt.creator = null;
  await TP.adminTikTokPost({ action: "retry", id: "p1" }, ADMIN);
  tt.status.push({ status: "PUBLISH_COMPLETE" });
  const n = await TP.adminTikTokPost({ action: "postNow", id: "p1" }, ADMIN);
  assert.equal(n.result.state, "posted");
  assert.equal(tt.calls.find((c) => c.path === "/v2/post/publish/video/init/").body.post_info.privacy_level, "SELF_ONLY");
});

test("a send that may have reached TikTok is never retried by itself; one that surely didn't is, later", async () => {
  const { db, bucket, tt, pushes, clock } = setup();
  connect(db, { perDay: 3 });
  video(db, bucket, "v1", { size: 70 * MB, hoursAgo: 30 });
  // the last piece went and the answer was lost
  tt.failPut = (n) => n === 2;
  let r = await TP.run();
  assert.equal(r.sent.state, "failed");
  assert.equal(r.sent.safeRetry, false);
  assert.match(pushes[0].body, /Confira no TikTok/);
  clock.t += 4 * H;
  tt.failPut = null;
  r = await TP.run();
  assert.equal(r.why, "nothing");
  assert.equal(tt.init, 1);
  await assert.rejects(TP.adminTikTokPost({ action: "retry", id: "v1" }, ADMIN), /Check TikTok first/);
  await assert.rejects(TP.adminTikTokPost({ action: "postNow", id: "v1" }, ADMIN), /Try again/);
  // TikTok refused the start (nothing uploaded): safe; again after 2 hours
  video(db, bucket, "v2", { hoursAgo: 20 });
  tt.failInit = "spam_risk_too_many_posts";
  clock.t = Date.parse("2026-12-09T16:00:00Z");              // 11 am the next day
  r = await TP.run();
  assert.equal(r.sent.id, "v2");
  assert.equal(r.sent.safeRetry, true);
  assert.equal(r.sent.errCode, "spam_risk_too_many_posts");
  tt.failInit = null;
  tt.status.push({ status: "SEND_TO_USER_INBOX" });
  clock.t += 3.5 * H;
  r = await TP.run();
  assert.equal(r.sent.id, "v2");
  assert.equal(r.sent.state, "inbox");
  assert.equal(db.get("tiktokpostVideos/v2").attempts, 2);
  // the owners checked TikTok: v1 isn't there; "Try again" with their confirmation
  await TP.adminTikTokPost({ action: "retry", id: "v1", confirm: true }, ADMIN);
  assert.equal(db.get("tiktokpostVideos/v1").state, "approved");
});

test("hand-posted videos: found in the account's own TikTok videos, ticked on the card, or marked here; and a second copy of a post", async () => {
  const { db, bucket, tt, clock } = setup();
  connect(db, { perDay: 3 });
  video(db, bucket, "hand", { hoursAgo: 40, caption: "Gift wrapping our magnets for the holidays 🎁 #giftideas" });
  tt.list = [{ id: "7300", video_description: "Gift wrapping our magnets for the holidays 🎁 #christmas", share_url: "https://www.tiktok.com/@littlehivehouse/video/7300", create_time: 1765100000 }];
  video(db, bucket, "ticked", { hoursAgo: 30, extra: { posted: { instagram: new Date(T0 - 30 * H).toISOString(), tiktok: "2026-12-07T12:00:00Z" } } });
  // the Meta sync made two cards of one Instagram post: only one goes
  video(db, bucket, "copyA", { hoursAgo: 20, igId: "same" });
  video(db, bucket, "copyB", { hoursAgo: 19, igId: "same" });
  tt.status.push({ status: "SEND_TO_USER_INBOX" });
  let r = await TP.run();
  assert.equal(db.get("tiktokpostVideos/hand").state, "found");
  assert.equal(db.get("content/hand").posted.tiktok, new Date(1765100000 * 1000).toISOString());
  assert.equal(r.sent.id, "copyA");                         // "ticked" is never in the line
  clock.t += 4 * H;
  r = await TP.run();
  assert.equal(db.get("tiktokpostVideos/copyB").state, "dupe");
  assert.equal(tt.init, 1);
  // "Already on TikTok" by hand, and undo
  video(db, bucket, "m", { hoursAgo: 10 });
  let s = await TP.adminTikTokPost({ action: "mark", id: "m" }, ADMIN);
  assert.equal(s.queue.find((q) => q.id === "m").state, "manual");
  assert.ok(db.get("content/m").posted.tiktok);
  s = await TP.adminTikTokPost({ action: "undo", id: "m" }, ADMIN);
  assert.equal(s.queue.find((q) => q.id === "m").state, "review");
  assert.equal(db.get("content/m").posted.tiktok, undefined);
  // the draft the owners posted with its caption shows on the account: done
  tt.list.push({ id: "7400", video_description: db.get("tiktokpostVideos/copyA").sentCaption, share_url: "https://www.tiktok.com/@littlehivehouse/video/7400", create_time: Math.floor(clock.t / 1000) });
  s = await TP.adminTikTokPost({ action: "check" }, ADMIN);
  assert.equal(s.queue.find((q) => q.id === "copyA").state, "posted");
  assert.equal(s.queue.find((q) => q.id === "copyA").link, "https://www.tiktok.com/@littlehivehouse/video/7400");
});

test("older videos wait for the owners: “Post it” (then oldest first), “Skip”; the caption can be changed before it goes", async () => {
  const { db, bucket, tt } = setup();
  connect(db, { since: new Date(T0 - 2 * H).toISOString() });
  video(db, bucket, "older", { hoursAgo: 50 });
  video(db, bucket, "older2", { hoursAgo: 60 });
  let s = await TP.adminTikTokPost({ action: "status" }, ADMIN);
  assert.deepEqual(s.queue.map((q) => [q.id, q.state]), [["older", "review"], ["older2", "review"]]);
  assert.equal(s.next, null);
  let r = await TP.run();
  assert.equal(r.why, "nothing");
  await TP.adminTikTokPost({ action: "skip", id: "older2" }, ADMIN);
  await TP.adminTikTokPost({ action: "approve", id: "older" }, ADMIN);
  s = await TP.adminTikTokPost({ action: "caption", id: "older", caption: "Our studio, start to finish ✨ #handmade #fridgemagnets" }, ADMIN);
  assert.equal(s.queue.find((q) => q.id === "older").caption, "Our studio, start to finish ✨ #handmade #fridgemagnets");
  assert.equal(s.next.id, "older");
  tt.status.push({ status: "SEND_TO_USER_INBOX" });
  r = await TP.run();
  assert.equal(r.sent.id, "older");
  assert.equal(db.get("tiktokpostVideos/older").sentCaption, "Our studio, start to finish ✨ #handmade #fridgemagnets");
  assert.equal(db.get("tiktokpostVideos/older2").state, "skipped");
  await assert.rejects(TP.adminTikTokPost({ action: "approve", id: "older" }, ADMIN), /already/);
  await assert.rejects(TP.adminTikTokPost({ action: "postNow", id: "older" }, ADMIN), /already on its way|already/);
});

test("the robot: nothing when off, paused, not connected, outside the hours; the account's list unreadable stops it; Instagram's file when there's no original", async () => {
  const { db, bucket, tt, clock } = setup();
  assert.equal((await TP.run()).why, "not connected");
  connect(db, { on: false });
  video(db, bucket, "ig", { size: 0, extra: { mediaUrl: "https://scontent.cdninstagram.com/v/reel.mp4?oe=1" } });
  assert.equal((await TP.run()).why, "off");
  db.docs.set("tiktokpost/settings", { ...db.get("tiktokpost/settings"), on: true });
  clock.t = Date.parse("2026-12-08T12:00:00Z");                     // 7 am
  assert.equal((await TP.run()).why, "hours");
  clock.t = T0;
  // the account's own videos can't be read: nothing goes (that's how a hand-posted one is found)
  tt.listFail = true;
  await assert.rejects(TP.run(), /TikTok/);
  assert.equal(tt.init, 0);
  tt.listFail = false;
  db.docs.set("tiktokpost/settings", { ...db.get("tiktokpost/settings"), lockUntil: "" });   // a crashed run's lock lasts 9 minutes
  // no original in Storage: Instagram's own file of the Reel
  tt.igBytes = Buffer.alloc(2 * MB, 1);
  tt.status.push({ status: "SEND_TO_USER_INBOX" });
  const r = await TP.run();
  assert.equal(r.sent.state, "inbox");
  assert.deepEqual(tt.puts.map((p) => [p.range, p.type]), [[`bytes 0-${2 * MB - 1}/${2 * MB}`, "video/mp4"]]);
  assert.equal(db.get("tiktokpost/settings").lockUntil, "");
});

test("Content: with TikTok automático on, no “post it by hand” reminder, and the page knows", async () => {
  const { db, pushes } = setup();
  const C = require("../content");
  db.docs.set("settings/content", { seeded: "x", fix1: "x", fix2: "x" });
  db.docs.set("tiktokpost/settings", { on: true });
  db.docs.set("ads/auth", { meta: { token: "EAAB" + "x".repeat(60), adAccountId: "act_1", pageId: "999", igUserId: "1784" } });
  const saved = globalThis.fetch;
  globalThis.fetch = async (url) => {
    const u = new URL(url), path = u.pathname.replace(/^\/v\d+\.\d+\//, "");
    const ok = (j) => ({ ok: true, status: 200, json: async () => j });
    if (path === "1784/media") return ok({ data: [{ id: "2001", caption: "The gift that won't end up in a drawer", media_type: "VIDEO", media_product_type: "REELS",
      permalink: "https://instagram.com/reel/a", timestamp: new Date(Date.now() - 3600000).toISOString(), media_url: "https://cdn/a.mp4" }] });
    if (path === "999") return ok({ access_token: "PAGE" + "y".repeat(40) });
    if (["999/scheduled_posts", "999/posts", "999/videos"].includes(path)) return ok({ data: [] });
    throw new Error("unexpected " + url);
  };
  try {
    const v = await C.adminContent({ action: "sync" }, ADMIN);
    assert.equal(v.tiktokAuto, true);
    assert.ok(v.items.find((i) => i.igId === "2001"));
    assert.equal(pushes.filter((p) => /Falta o TikTok/.test(p.body)).length, 0);
  } finally { globalThis.fetch = saved; }
});
