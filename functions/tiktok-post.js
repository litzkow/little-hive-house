"use strict";
/* TikTok automático (8 Dec 2026): every video that went out on Instagram or Facebook (content.js) also goes to the
   shop's TikTok account @littlehivehouse, by itself and only once. Hive Admin › Conteúdo › TikTok automático (#ttpost).

   TikTok's Content Posting API (developers.tiktok.com). It is a separate app from the TikTok Shop one in tiktok.js: the
   owners create it on TikTok for Developers and paste its client key and client secret on the page (kept in
   tiktokpost/auth, never in code, never sent back to the app). Connecting is Login Kit (OAuth v2): TikTok sends the
   owner back to admin/tiktok-post-callback.html, which hands the code to adminTikTokPost({action: "finish"}).
   Access token 24 h (refreshed here by itself), refresh token 365 days.

   Modes (settings.mode; what is used is effectiveMode()):
     draft   the default. The video lands in the TikTok app as a draft (inbox upload, video.upload): TikTok shows a
             notification, the owner opens it, pastes the caption and taps Post. Works before TikTok audits the app.
             TikTok's inbox upload takes no caption, so the page shows it ready to copy.
     private a direct post as SELF_ONLY (only the account sees it). Apps TikTok hasn't audited can only post this way,
             and TikTok also asks the account itself to be private, so it is a test mode.
     public  a direct post everyone sees. Only after TikTok approves the audit (settings.audited); before that "public"
             falls back to draft.
   Never twice (the owners' rule):
     · one record per source video, tiktokpostVideos/{contentId}, claimed in a transaction before anything is sent;
     · the Instagram / Facebook ids and the start of the caption are compared with every other record and with the
       videos ticked "Posted on TikTok" on the Content cards; with video.list, also with the account's own TikTok videos
       (so one posted by hand is found);
     · a send that may have reached TikTok (the last piece of the file went out) is never retried by itself: the page
       asks the owners to check TikTok first;
     · videos that went out before the automation was turned on wait for the owners: "already on TikTok" or "post it".
   Spacing: at most settings.perDay (1-3) a day, 3 hours apart, between 10 am and 8 pm New York time, oldest first.
   Files go straight from Storage (content/{id}/…) in chunks (FILE_UPLOAD), or from Instagram's own file of the Reel;
   no URL prefix to verify on TikTok. Nothing here answers comments or messages.
   Firestore (server only: firestore.rules has no rule for these): tiktokpost/{auth, oauth, settings, list},
   tiktokpostVideos/{contentId}. Schedule: tiktokPostQueue (index.js), every 30 minutes. */

const crypto = require("crypto");
const { fail, siteUrl } = require("./config");
const deps = require("./deps");
const U = require("./util");

const API = "https://open.tiktokapis.com";
const AUTHORIZE = "https://www.tiktok.com/v2/auth/authorize/";
const SCOPES = ["user.info.basic", "video.upload", "video.publish"];
const LIST_SCOPE = "video.list";
const MODES = ["draft", "private", "public"];
const TZ = "America/New_York";
const MB = 1024 * 1024;
const MAX_BYTES = 4096 * MB;            // TikTok's limit for one video
const URL_MAX_BYTES = 600 * MB;         // a file read from Instagram is held in memory (Reels are far smaller)
const ONE_CHUNK = 64 * MB;              // TikTok: chunks of 5-64 MB, a file up to 64 MB may go whole
const CHUNK = 32 * MB;
const MAX_ATTEMPTS = 3;
const HOURS = [10, 20];                 // New York time
const GAP_MS = 3 * 3600000;
const SETTLE_MS = 30 * 60000;           // after it went out, so the caption and the file are final
const RETRY_MS = 2 * 3600000;
const INBOX_DAYS = 7;
let POLL_TRIES = 6, POLL_MS = 10000;

// a record in one of these states is never sent by the robot
const BLOCK = new Set(["posting", "processing", "inbox", "posted", "manual", "found", "skipped", "dupe"]);
// states that mean "this video is (or may be) on TikTok": another video that looks the same waits for the owners
const ON_TIKTOK = new Set(["posting", "processing", "inbox", "posted", "manual", "found"]);

const db = () => deps.db();
const cfg = () => db().collection("tiktokpost");
const recs = () => db().collection("tiktokpostVideos");
const contentCol = () => db().collection("content");
async function readDoc(id) { const s = await cfg().doc(id).get(); return s.exists ? s.data() : null; }

let fetcher = (...a) => globalThis.fetch(...a);
let clock = () => Date.now();
let sleep = (ms) => new Promise((r) => setTimeout(r, ms));
/** Tests swap the network, the clock and the waits. */
function setTransport(fn, now, wait, poll) {
  fetcher = fn || ((...a) => globalThis.fetch(...a));
  clock = now || (() => Date.now());
  sleep = wait || ((ms) => new Promise((r) => setTimeout(r, ms)));
  if (poll) { POLL_TRIES = poll.tries; POLL_MS = poll.ms; }
}
const iso = (t) => new Date(t === undefined ? clock() : t).toISOString();
function redirectUri() { return `${siteUrl()}/admin/tiktok-post-callback.html`; }

const fmtNY = new Intl.DateTimeFormat("en-CA", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", hourCycle: "h23" });
function nyParts(ms) {
  const p = Object.fromEntries(fmtNY.formatToParts(new Date(ms)).map((x) => [x.type, x.value]));
  return { date: `${p.year}-${p.month}-${p.day}`, hour: Number(p.hour) };
}

/* ---------- settings ---------- */
const DEFAULTS = { on: false, mode: "draft", audited: false, perDay: 1, yourBrand: true, withList: true, since: "" };
async function getSettings() { return { ...DEFAULTS, ...((await readDoc("settings")) || {}) }; }
/** What really goes out: "public" only after the audit, otherwise drafts. */
function effectiveMode(s) {
  if (s.mode === "public") return s.audited ? "public" : "draft";
  return MODES.includes(s.mode) ? s.mode : "draft";
}

/* ---------- the caption: Instagram's, adapted for TikTok (English, as the owners wrote it) ----------
   TikTok takes up to 2200 characters with hashtags and @mentions. Instagram-only hashtags (#reels, #explorepage…)
   go away, the hashtag block keeps at most 8, an @ of another Instagram account becomes the plain name (on TikTok
   it could be somebody else), "Reel" becomes "video". With no hashtag at all, three of the shop's are added. */
const IG_TAGS = new Set(["reels", "reel", "reelsinstagram", "instareels", "instareel", "instagram", "instagood", "instadaily", "explorepage",
  "explore", "explorer", "igreels", "reelitfeelit", "reelsviral", "reelsvideo", "viralreels", "trendingreels", "fbreels", "facebookreels", "facebook"]);
const OWN = "littlehivehouse";
const DEFAULT_TAGS = ["#fridgemagnets", "#handmade", "#smallbusiness"];
const MAX_TAGS = 8, MAX_CAPTION = 2200;
const TAG_RE = /#[\p{L}\p{N}_]+/gu;

function adaptCaption(text) {
  const lines = String(text || "").replace(/\r\n?/g, "\n").split("\n");
  const body = [], block = [];
  for (const line of lines) {
    const t = line.trim();
    if (t && /^(#[\p{L}\p{N}_]+[\s.,·•|]*)+$/u.test(t)) { block.push(...(t.match(TAG_RE) || [])); continue; }   // a line of hashtags
    if (t && /^[.·•_-]+$/.test(t)) continue;                                                                   // the dots that push them down
    body.push(line);
  }
  let s = body.join("\n")
    .replace(/(^|\s)#([\p{L}\p{N}_]+)/gu, (m, pre, tag) => (IG_TAGS.has(tag.toLowerCase()) ? pre : m))
    .replace(/(^|[^\w@])@([A-Za-z0-9_](?:[A-Za-z0-9._]*[A-Za-z0-9_])?)/g, (m, pre, u) => (u.toLowerCase() === OWN ? m : pre + u))
    .replace(/(?<![/\w#])reels?(?![\w/])/gi, (m, at, all) => {
      const v = m.length === 5 ? "videos" : "video";
      if (m === m.toUpperCase()) return v.toUpperCase();
      return m[0] === "R" && /(^|[.!?\n]\s*)$/.test(all.slice(0, at)) ? v[0].toUpperCase() + v.slice(1) : v;   // capital only starting a sentence
    })
    .replace(/[ \t]+\n/g, "\n").replace(/[ \t]{2,}/g, " ").replace(/\n{3,}/g, "\n\n").trim();
  const inBody = new Set((s.match(TAG_RE) || []).map((x) => x.toLowerCase()));
  const tags = [];
  for (const t of block) {
    const low = t.toLowerCase();
    if (IG_TAGS.has(low.slice(1)) || inBody.has(low) || tags.some((x) => x.toLowerCase() === low)) continue;
    if (inBody.size + tags.length >= MAX_TAGS) break;
    tags.push(t);
  }
  if (!inBody.size && !tags.length) tags.push(...DEFAULT_TAGS);
  const tail = tags.length ? `${s ? "\n\n" : ""}${tags.join(" ")}` : "";
  if (s.length + tail.length > MAX_CAPTION) {
    const room = MAX_CAPTION - tail.length - 1;
    const cut = s.slice(0, room);
    s = `${cut.slice(0, Math.max(cut.lastIndexOf(" "), room - 40)).trimEnd()}…`;
  }
  return (s + tail).slice(0, MAX_CAPTION);
}

/** The start of a caption, to recognise the same post: no hashtags, @, accents or punctuation. "" when too short. */
function capKey(text) {
  const k = String(text || "").replace(TAG_RE, " ").replace(/@[\w.]+/g, " ").toLowerCase().normalize("NFD")
    .replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, " ").trim().slice(0, 32).trim();
  return k.length >= 14 ? k : "";
}

/* ---------- which videos ---------- */
function videoFile(it) { return (it.files || []).find((f) => /^video\//.test(f.type || "") || /\.(mp4|mov|m4v)$/i.test(f.name || "")) || null; }
function hasSource(it) { return !!videoFile(it) || /^https:\/\//.test(it.mediaUrl || ""); }
const isStory = (it) => !!(it.sched && it.sched.format === "story");
/** When it first went out on Instagram or Facebook (ISO), or "". */
function wentOutAt(it) {
  const p = it.posted || {};
  const t = ["instagram", "facebook"].map((n) => Date.parse(p[n] || "")).filter((x) => x > 0);
  return t.length ? iso(Math.min(...t)) : "";
}
function idsOf(it) {
  return [it.igId && `ig:${it.igId}`, it.fbVideoId && `fbv:${it.fbVideoId}`, it.fbPendingId && `fbv:${it.fbPendingId}`, it.fbPostId && `fbp:${it.fbPostId}`].filter(Boolean);
}
function keysOf(it, rec) {
  return new Set([capKey(it.caption), capKey(adaptCaption(it.caption)), capKey(rec && rec.caption)].filter(Boolean));
}

/** Where a video stands in the TikTok line. */
function queueState(it, rec, s) {
  if (rec && rec.state && rec.state !== "pending") return rec.state;
  if (it.posted && it.posted.tiktok) return "manual";
  if (!hasSource(it)) return "nofile";
  if (isStory(it)) return "review";                      // a Story isn't sent by itself: the owners choose
  const out = wentOutAt(it);
  if (!out) return "waiting";
  if (!s.since || out < s.since) return "review";        // older than the automation: is it already on TikTok?
  return "pending";
}

function eligible(it, rec, s, now) {
  if (it.kind !== "video" || !hasSource(it)) return false;
  const out = wentOutAt(it);
  if (!out || Date.parse(out) > now - SETTLE_MS) return false;
  const st = queueState(it, rec, s);
  if (st === "pending" || st === "approved") return true;
  if (st === "failed") return !!rec.safeRetry && (rec.attempts || 0) < MAX_ATTEMPTS && now - (Date.parse(rec.lastTry || "") || 0) >= RETRY_MS;
  return false;
}

/** The next video to send: the oldest one that may go. */
function pickNext(items, records, s, now) {
  return items.filter((it) => eligible(it, records[it.id], s, now))
    .sort((a, b) => wentOutAt(a).localeCompare(wentOutAt(b)) || String(a.id).localeCompare(String(b.id)))[0] || null;
}

/** May the robot send one now? {ok, why: "hours" | "limit" | "gap"} */
function canPostNow(s, records, now) {
  const p = nyParts(now);
  if (p.hour < HOURS[0] || p.hour >= HOURS[1]) return { ok: false, why: "hours" };
  const sent = Object.values(records).map((r) => Date.parse(r.sentAt || "")).filter((t) => t > 0);
  const today = sent.filter((t) => nyParts(t).date === p.date).length;
  if (today >= Math.max(1, Number(s.perDay) || 1)) return { ok: false, why: "limit", today };
  if (sent.some((t) => now - t < GAP_MS)) return { ok: false, why: "gap", today };
  return { ok: true, today };
}

/** Why this video must not go (null when it may): it is, or may already be, on TikTok. */
function blockedBy(it, items, records, ttList, { force = false } = {}) {
  if (it.posted && it.posted.tiktok) return { state: "manual", note: "card" };
  const ids = idsOf(it);
  const others = Object.entries(records).filter(([id, r]) => id !== it.id && r && ON_TIKTOK.has(r.state));
  if (ids.length) {
    for (const [id, r] of others) if ((r.ids || []).some((x) => ids.includes(x))) return { state: "dupe", dupOf: id, note: "ids" };
    for (const o of items) if (o.id !== it.id && o.posted && o.posted.tiktok && idsOf(o).some((x) => ids.includes(x))) return { state: "dupe", dupOf: o.id, note: "ids" };
  }
  if (force) return null;                                // the owners looked and said "post it"
  const keys = keysOf(it, records[it.id]);
  if (!keys.size) return null;
  for (const [id, r] of others) if ([r.key, capKey(r.sentCaption)].some((k) => k && keys.has(k))) return { state: "review", dupOf: id, note: "caption" };
  for (const o of items) if (o.id !== it.id && o.posted && o.posted.tiktok && keys.has(capKey(o.caption))) return { state: "review", dupOf: o.id, note: "caption" };
  const v = (ttList || []).find((x) => x.key && keys.has(x.key));
  if (v) return { state: "found", link: v.link || "", ttId: v.id || "", foundAt: v.t ? iso(v.t * 1000) : "" };
  return null;
}

/** How the file is cut: TikTok takes 5-64 MB chunks; the last one carries the rest (up to 128 MB). */
function chunkPlan(size) {
  if (!(size > 0)) throw tErr("no_file", "The video file is empty.");
  if (size > MAX_BYTES) throw tErr("too_big", "The video is bigger than 4 GB.");
  if (size <= ONE_CHUNK) return { chunk: size, count: 1 };
  return { chunk: CHUNK, count: Math.floor(size / CHUNK) };
}
function chunkRange(plan, size, k) {
  const start = k * plan.chunk;
  return [start, k === plan.count - 1 ? size - 1 : start + plan.chunk - 1];
}

/* ---------- the API ---------- */
function tErr(code, message) { return Object.assign(new Error(message), { ttCode: code }); }

/** api("/v2/post/publish/…", {token, body, query, method}) -> data. TikTok answers {data, error: {code: "ok"|…}}. */
async function api(path, { token, body, query, method = "POST" } = {}) {
  const url = `${API}${path}${query ? `?${new URLSearchParams(query).toString()}` : ""}`;
  for (let attempt = 1; ; attempt++) {
    const res = await fetcher(url, { method, headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json; charset=UTF-8" },
      body: body !== undefined ? JSON.stringify(body) : undefined });
    let j = null;
    try { j = await res.json(); } catch (e) { j = null; }
    const code = j && j.error && j.error.code;
    if ((res.status === 429 || code === "rate_limit_exceeded") && attempt < 3) { await sleep(5000 * attempt); continue; }
    if (!res.ok || !j || (code && code !== "ok")) {
      throw tErr(code || `http_${res.status}`, `TikTok: ${String((j && j.error && j.error.message) || `answered ${res.status}`).slice(0, 240)}${code ? ` [${code}]` : ""}`);
    }
    return j.data || {};
  }
}

/* ---------- tokens ---------- */
async function keys() {
  const a = (await readDoc("auth")) || {};
  if (!a.clientKey || !a.clientSecret) fail("failed-precondition", "The TikTok app's client key and secret aren't saved yet. Paste them on the TikTok auto-posting page first.");
  return a;
}
async function tokenRequest(params) {
  const a = await keys();
  const body = new URLSearchParams({ client_key: a.clientKey, client_secret: a.clientSecret, ...params }).toString();
  const res = await fetcher(`${API}/v2/oauth/token/`, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded", "Cache-Control": "no-cache" }, body });
  let j = null;
  try { j = await res.json(); } catch (e) { j = null; }
  if (!res.ok || !j || !j.access_token) fail("failed-precondition", `TikTok: ${String((j && (j.error_description || j.error)) || `answered ${res.status}`).slice(0, 240)}`);
  return j;
}
function tokenRow(d) {
  const now = clock();
  return {
    access: d.access_token, refresh: d.refresh_token || "",
    accessExpiresAt: now + (Number(d.expires_in) || 86400) * 1000,
    refreshExpiresAt: now + (Number(d.refresh_expires_in) || 365 * 86400) * 1000,
    openId: d.open_id || "", scopes: String(d.scope || "").split(/[,\s]+/).filter(Boolean), tokenAt: iso(now),
  };
}
async function accessToken() {
  const a = (await readDoc("auth")) || {};
  if (!a.refresh) fail("failed-precondition", "TikTok isn't connected. Tap “Connect TikTok” on the TikTok auto-posting page.");
  if (a.access && Number(a.accessExpiresAt) > clock() + 10 * 60000) return a.access;
  if (Number(a.refreshExpiresAt) && Number(a.refreshExpiresAt) < clock()) fail("failed-precondition", "The TikTok connection expired (it lasts a year). Tap “Connect TikTok” again.");
  const d = await tokenRequest({ grant_type: "refresh_token", refresh_token: a.refresh });
  const row = tokenRow(d);
  if (!row.refresh) row.refresh = a.refresh;
  if (!row.scopes.length) row.scopes = a.scopes || [];
  await cfg().doc("auth").set(row, { merge: true });
  return row.access;
}

/* ---------- the account's own TikTok videos (video.list): finds the ones posted by hand ---------- */
async function tiktokVideos({ fresh = false } = {}) {
  const a = (await readDoc("auth")) || {};
  if (!(a.scopes || []).includes(LIST_SCOPE)) return null;
  const cached = await readDoc("list");
  if (!fresh && cached && clock() - Date.parse(cached.at || 0) < 30 * 60000) return cached.videos || [];
  const token = await accessToken();
  const videos = [];
  let cursor;
  for (let page = 0; page < 5; page++) {
    const d = await api("/v2/video/list/", { token, query: { fields: "id,title,video_description,create_time,share_url" }, body: { max_count: 20, ...(cursor ? { cursor } : {}) } });
    (d.videos || []).forEach((v) => videos.push({ id: String(v.id || ""), key: capKey(v.video_description || v.title || ""), link: v.share_url || "", t: Number(v.create_time) || 0 }));
    if (!d.has_more || !d.cursor) break;
    cursor = d.cursor;
  }
  await cfg().doc("list").set({ at: iso(), videos });
  return videos;
}

/* ---------- the file ---------- */
async function openSource(it) {
  const f = videoFile(it);
  if (f) {
    const file = deps.bucket().file(f.path);
    let meta = null;
    try { [meta] = await file.getMetadata(); } catch (e) { meta = null; }
    const size = meta ? Number(meta.size) || 0 : 0;
    if (!size) throw tErr("no_file", "The video file isn't in Content anymore.");
    const type = /^video\/(mp4|quicktime|webm)$/.test(meta.contentType || f.type || "") ? meta.contentType || f.type : "video/mp4";
    return { size, type, dur: Number(f.dur) || 0,
      // only that piece is read (Storage range read), so a big video never sits whole in memory
      read: async (s, e) => { const [b] = await file.download({ start: s, end: e }); return b.length > e - s + 1 ? b.subarray(s, e + 1) : b; } };
  }
  if (/^https:\/\//.test(it.mediaUrl || "")) {
    let res;
    try { res = await fetcher(it.mediaUrl, { method: "GET" }); } catch (e) { res = null; }
    if (!res || !res.ok) throw tErr("download", "Instagram's copy of the video couldn't be read (its link expires; it's refreshed every few minutes).");
    const buf = Buffer.from(await res.arrayBuffer());
    if (!buf.length) throw tErr("no_file", "Instagram's copy of the video is empty.");
    if (buf.length > URL_MAX_BYTES) throw tErr("too_big", "The video is too big to send from Instagram's copy. Send the file in Content.");
    return { size: buf.length, type: "video/mp4", dur: 0, read: async (s, e) => buf.subarray(s, e + 1) };
  }
  throw tErr("no_file", "This video has no file: send it in Content first.");
}

/** Sends the pieces to TikTok's upload_url. onLast() runs right before the last piece goes. */
async function upload(url, src, plan, onLast) {
  for (let k = 0; k < plan.count; k++) {
    const [start, end] = chunkRange(plan, src.size, k);
    const buf = await src.read(start, end);
    if (buf.length !== end - start + 1) throw tErr("upload", "The video file couldn't be read whole.");
    if (k === plan.count - 1 && onLast) onLast();
    // Content-Length comes from the body itself
    const res = await fetcher(url, { method: "PUT", headers: { "Content-Type": src.type, "Content-Range": `bytes ${start}-${end}/${src.size}` }, body: buf });
    if (![200, 201, 206].includes(res.status)) throw tErr("upload", `TikTok didn't take the piece ${k + 1} of ${plan.count} (HTTP ${res.status}).`);
  }
}

/* ---------- records ---------- */
async function loadItems() { const q = await contentCol().get(); return q.docs.map((d) => ({ id: d.id, ...d.data() })); }
async function loadRecords() { const q = await recs().get(); const out = {}; q.docs.forEach((d) => { out[d.id] = d.data(); }); return out; }
function base(it) { return { contentId: it.id, title: String(it.title || "").slice(0, 140), ids: idsOf(it), key: capKey(it.caption), wentOut: wentOutAt(it) }; }

/** Saves the record (with a short history) and shows it on the Content card (tiktokAuto, posted.tiktok). */
async function saveRec(id, it, patch, by) {
  const ref = recs().doc(id);
  const cur = (await ref.get()).data() || {};
  const hist = [...(cur.hist || []), { at: iso(), state: patch.state || cur.state || "", by: by || "robot", ...(patch.err ? { err: String(patch.err).slice(0, 160) } : {}) }].slice(-15);
  const next = { ...(it ? base(it) : {}), ...patch, hist, updatedAt: iso() };
  await ref.set(next, { merge: true });
  const state = patch.state || cur.state || "";
  const mirror = { tiktokAuto: { state, at: iso(), link: patch.link || cur.link || "" } };
  if (["posted", "found"].includes(state) || (state === "manual" && patch.markedHere)) mirror["posted.tiktok"] = patch.postedAt || iso();
  try { await contentCol().doc(id).update(mirror); } catch (e) { /* the post was deleted in Content */ }
  return { ...cur, ...next };
}

/** Takes the video for one send, so two runs (or a run and a tap) never send it both. */
async function claim(id, it, by) {
  const ref = recs().doc(id);
  await db().runTransaction(async (tx) => {
    const snap = await tx.get(ref);
    const r = snap.exists ? snap.data() : {};
    if (BLOCK.has(r.state)) fail("failed-precondition", "This video is already on its way to TikTok, or there.");
    if (r.state === "failed" && !r.safeRetry) fail("failed-precondition", "This video may already be on TikTok. Check TikTok first, then tap “Try again”.");
    tx.set(ref, { ...base(it), state: "posting", stage: "claimed", lastTry: iso(), attempts: (Number(r.attempts) || 0) + 1, by, err: "", errCode: "", updatedAt: iso() }, { merge: true });
  });
}

/* ---------- the phones ---------- */
const PT = {
  no_file: "o vídeo não tem arquivo (mande em Conteúdo)", download: "não deu para ler o vídeo do Instagram", too_big: "o vídeo é grande demais",
  too_long: "o vídeo é mais longo do que o TikTok aceita nesta conta", privacy: "o TikTok não deixou postar com essa privacidade",
  upload: "o envio do arquivo parou no meio", token: "a conexão com o TikTok precisa ser refeita",
  spam_risk_too_many_posts: "o TikTok diz que a conta postou demais hoje", spam_risk_user_banned_from_posting: "o TikTok bloqueou postagens desta conta",
  reached_active_user_cap: "o app chegou ao limite diário do TikTok", unaudited_client_can_only_post_to_private_accounts: "antes da auditoria o TikTok só deixa postar direto em conta privada (use o modo rascunho)",
  url_ownership_unverified: "o TikTok não reconhece o endereço do vídeo", privacy_level_option_mismatch: "a privacidade escolhida não existe nesta conta",
  access_token_invalid: "a conexão com o TikTok precisa ser refeita", scope_not_authorized: "falta uma permissão: conecte o TikTok de novo",
  rate_limit_exceeded: "o TikTok pediu para esperar um pouco",
};
function ptReason(code) { return PT[code] || (String(code || "").startsWith("failed:") ? `o TikTok recusou o vídeo (${String(code).slice(7)})` : "o TikTok recusou"); }
async function notify(text, tag) {
  try { await require("./push").notifyAdmins("admin_tiktok_post", { text, tag }); } catch (e) { /* never blocks */ }
}

/* ---------- one send ---------- */
async function postOne(id, { by = "robot", force = false } = {}) {
  const items = await loadItems();
  const it = items.find((x) => x.id === id);
  if (!it) fail("not-found", "This video isn't in Content anymore.");
  if (it.kind !== "video") fail("failed-precondition", "Only videos go to TikTok.");
  const records = await loadRecords();
  const s = await getSettings();
  const rec0 = records[id] || {};
  force = force || !!rec0.force;
  // the account's own videos: if they can't be read now, nothing is sent (it is how a hand-posted one is found)
  const list = !force && s.withList ? await tiktokVideos() : null;
  const block = blockedBy(it, items, records, list, { force });
  if (block) {
    if (BLOCK.has(rec0.state)) return { state: rec0.state, blocked: true };
    await saveRec(id, it, { ...block, ...(block.state === "found" ? { postedAt: block.foundAt || iso() } : {}) }, by);
    return { state: block.state, blocked: true };
  }
  await claim(id, it, by);
  const title = it.title || "o vídeo";
  let stage = "claimed", lastSent = false;
  try {
    const token = await accessToken();
    const mode = effectiveMode(s);
    const src = await openSource(it);
    const plan = chunkPlan(src.size);
    const caption = String(rec0.caption || adaptCaption(it.caption)).slice(0, MAX_CAPTION);
    const sourceInfo = { source: "FILE_UPLOAD", video_size: src.size, chunk_size: plan.chunk, total_chunk_count: plan.count };
    let path = "/v2/post/publish/inbox/video/init/", body = { source_info: sourceInfo };
    if (mode !== "draft") {
      // TikTok asks every direct post to check the account first: can it post, which privacy, how long
      const info = await api("/v2/post/publish/creator_info/query/", { token, body: {} });
      const privacy = mode === "public" ? "PUBLIC_TO_EVERYONE" : "SELF_ONLY";
      if (!(info.privacy_level_options || []).includes(privacy)) throw tErr("privacy", `TikTok doesn't offer ${privacy} for this account now.`);
      const max = Number(info.max_video_post_duration_sec) || 0;
      if (max && src.dur && src.dur > max) throw tErr("too_long", `The video is ${src.dur}s; this account can post up to ${max}s.`);
      path = "/v2/post/publish/video/init/";
      body = { post_info: { title: caption, privacy_level: privacy, disable_comment: !!info.comment_disabled, disable_duet: !!info.duet_disabled,
        disable_stitch: !!info.stitch_disabled, brand_content_toggle: false, brand_organic_toggle: !!s.yourBrand }, source_info: sourceInfo };
    }
    stage = "init";
    await recs().doc(id).set({ stage, sentAt: iso(), mode, caption: rec0.caption || "", sentCaption: caption }, { merge: true });
    const d = await api(path, { token, body });
    if (!d.publish_id || !d.upload_url) throw tErr("tiktok", "TikTok didn't give a place to send the file.");
    stage = "upload";
    await recs().doc(id).set({ stage, publishId: String(d.publish_id) }, { merge: true });
    await upload(d.upload_url, src, plan, () => { lastSent = true; });
    stage = "sent";
    await saveRec(id, it, { state: "processing", stage, uploadedAt: iso() }, by);
    return await pollOne(id, { tries: POLL_TRIES });
  } catch (e) {
    // nothing can go out on TikTok before the whole file was sent: only then is a retry safe
    const safe = stage === "claimed" || stage === "init" || (stage === "upload" && !lastSent);
    const code = e.ttCode || (e.code === "failed-precondition" ? "token" : "error");
    const err = String(e.message || e).slice(0, 300);
    await saveRec(id, it, { state: "failed", stage, safeRetry: safe, errCode: code, err }, by);
    await notify(`⚠️ TikTok: “${title}” não foi (${ptReason(code)}).${safe ? "" : " Confira no TikTok se ele apareceu antes de tentar de novo."} Toque para ver.`, `ttpost-${id}`);
    return { state: "failed", safeRetry: safe, errCode: code, err };
  }
}

/** Asks TikTok how a sent video is doing (status/fetch), up to `tries` times. */
async function pollOne(id, { tries = 1 } = {}) {
  const items = await loadItems();
  const it = items.find((x) => x.id === id) || null;
  const title = (it && it.title) || "o vídeo";
  let r = (await recs().doc(id).get()).data() || {};
  if (!r.publishId) return { state: r.state };
  const token = await accessToken();
  for (let k = 0; k < tries; k++) {
    const d = await api("/v2/post/publish/status/fetch/", { token, body: { publish_id: r.publishId } });
    const st = String(d.status || "");
    if (st === "PUBLISH_COMPLETE") {
      const pid = (d.publicaly_available_post_id || d.publicly_available_post_id || [])[0];
      const a = (await readDoc("auth")) || {};
      const link = pid ? `https://www.tiktok.com/@${a.username || OWN}/video/${pid}` : r.link || "";
      const wasInbox = r.state === "inbox";
      r = await saveRec(id, it, { state: "posted", stage: "done", link, postId: pid ? String(pid) : "", postedAt: iso(), lastPollAt: iso() });
      if (!wasInbox) {
        await notify(r.mode === "private"
          ? `🎵 “${title}” foi para o TikTok como privado (só a conta vê). Para mostrar a todos: TikTok › Perfil › o vídeo › ••• › Privacidade › Todos.`
          : `🎵 Saiu no TikTok: “${title}”.`, `ttpost-${id}`);
      }
      return { state: "posted", link };
    }
    if (st === "SEND_TO_USER_INBOX") {
      const first = r.state !== "inbox";
      r = await saveRec(id, it, { state: "inbox", stage: "inbox", inboxAt: r.inboxAt || iso(), lastPollAt: iso() });
      if (first) await notify(`🎵 “${title}” chegou no TikTok como rascunho. Abra o TikTok, toque no aviso e em Postar; a legenda fica pronta para copiar aqui.`, `ttpost-${id}`);
      return { state: "inbox" };
    }
    if (st === "FAILED") {
      const reason = String(d.fail_reason || "unknown");
      // TikTok says it failed: nothing went out, so it may be sent again (up to 3 times)
      r = await saveRec(id, it, { state: "failed", stage: "tiktok", safeRetry: true, errCode: `failed:${reason}`, err: `TikTok: ${reason}`, lastPollAt: iso() });
      await notify(`⚠️ TikTok: “${title}” não foi (${ptReason(`failed:${reason}`)}). Toque para ver.`, `ttpost-${id}`);
      return { state: "failed", err: reason };
    }
    if (r.state !== "processing" && r.state !== "inbox") r = await saveRec(id, it, { state: "processing", lastPollAt: iso() });
    else await recs().doc(id).set({ lastPollAt: iso() }, { merge: true });
    if (k < tries - 1) await sleep(POLL_MS);
  }
  return { state: r.state };
}

/** The sent ones still on their way: processing, stuck after a send, or drafts the owners haven't posted yet. */
async function pollPending({ max = 6 } = {}) {
  const records = await loadRecords();
  const now = clock();
  const due = Object.entries(records).filter(([, r]) => r.publishId && (
    r.state === "processing"
    || (r.state === "posting" && now - Date.parse(r.lastTry || 0) > 20 * 60000)
    || (r.state === "inbox" && now - Date.parse(r.inboxAt || r.sentAt || 0) < INBOX_DAYS * 86400000 && now - Date.parse(r.lastPollAt || 0) > 3600000)));
  let n = 0;
  for (const [id] of due.slice(0, max)) {
    try { await pollOne(id); n += 1; } catch (e) { console.warn("[tiktokPost] poll", id, e.message); }
  }
  return n;
}

/** A draft the owners posted with its caption shows in the account's own videos: it is done. */
async function settleDrafts(records, list) {
  if (!list || !list.length) return 0;
  let n = 0;
  for (const [id, r] of Object.entries(records)) {
    if (r.state !== "inbox") continue;
    const k = [capKey(r.sentCaption), r.key].filter(Boolean);
    const v = list.find((x) => x.key && k.includes(x.key) && (!x.t || x.t * 1000 >= Date.parse(r.sentAt || 0) - 3600000));
    if (!v) continue;
    records[id] = await saveRec(id, null, { state: "posted", stage: "done", link: v.link || "", postId: v.id || "", postedAt: v.t ? iso(v.t * 1000) : iso() });
    n += 1;
  }
  return n;
}

/* ---------- the robot (every 30 minutes) ---------- */
async function run() {
  const out = { polled: 0, sent: null, why: "" };
  const a = await readDoc("auth");
  if (!a || !a.refresh) return { ...out, why: "not connected" };
  try { out.polled = await pollPending(); } catch (e) { console.warn("[tiktokPost] poll", e.message); }
  const s = await getSettings();
  if (!s.on) return { ...out, why: "off" };
  const now = clock();
  let records = await loadRecords();
  const gate = canPostNow(s, records, now);
  if (!gate.ok) return { ...out, why: gate.why };
  // one robot at a time (a slow run and the next one never send two)
  const lockRef = cfg().doc("settings");
  let locked = false;
  await db().runTransaction(async (tx) => {
    const cur = (await tx.get(lockRef)).data() || {};
    if (cur.lockUntil && Date.parse(cur.lockUntil) > now) return;
    locked = true;
    tx.set(lockRef, { lockUntil: iso(now + 9 * 60000) }, { merge: true });
  });
  if (!locked) return { ...out, why: "busy" };
  try {
    const items = await loadItems();
    const list = s.withList ? await tiktokVideos() : null;
    await settleDrafts(records, list);
    for (let k = 0; k < 6; k++) {
      const it = pickNext(items, records, s, now);
      if (!it) { out.why = out.why || "nothing"; break; }
      const block = blockedBy(it, items, records, list, { force: !!(records[it.id] && records[it.id].force) });
      if (block) {
        records[it.id] = await saveRec(it.id, it, { ...block, ...(block.state === "found" ? { postedAt: block.foundAt || iso() } : {}) });
        if (block.state === "review") await notify(`🎵 “${it.title || "Um vídeo"}” parece já estar no TikTok. Confira e toque em “Já está no TikTok” ou “Postar”.`, `ttpost-${it.id}`);
        continue;
      }
      out.sent = { id: it.id, ...(await postOne(it.id, { by: "robot" })) };
      break;
    }
  } finally {
    await lockRef.set({ lockUntil: "" }, { merge: true });
  }
  return out;
}

/* ---------- what the page shows ---------- */
function row(it, rec, s, items) {
  rec = rec || {};
  const dup = rec.dupOf ? items.find((x) => x.id === rec.dupOf) : null;
  return {
    id: it.id, title: it.title || "", preview: it.preview || "", igLink: it.igLink || "", fbLink: it.fbLink || "", wentOut: wentOutAt(it),
    state: queueState(it, rec, s), note: rec.note || "", dupOf: rec.dupOf || "", dupTitle: dup ? dup.title || "" : "",
    err: rec.err || "", errCode: rec.errCode || "", safeRetry: !!rec.safeRetry, attempts: Number(rec.attempts) || 0,
    caption: rec.sentCaption || rec.caption || adaptCaption(it.caption), edited: !!rec.caption, link: rec.link || "",
    sentAt: rec.sentAt || "", mode: rec.mode || "", story: isStory(it), hasFile: hasSource(it), at: rec.updatedAt || "",
  };
}
async function status() {
  const a = (await readDoc("auth")) || {};
  const s = await getSettings();
  const items = await loadItems();
  const records = await loadRecords();
  const now = clock();
  const videos = items.filter((it) => it.kind === "video" && (wentOutAt(it) || records[it.id]));
  const queue = videos.map((it) => row(it, records[it.id], s, items)).sort((x, y) => String(y.wentOut).localeCompare(String(x.wentOut)));
  const counts = {};
  queue.forEach((q) => { counts[q.state] = (counts[q.state] || 0) + 1; });
  const next = pickNext(items, records, s, now);
  const { lockUntil, ...shown } = s;
  return {
    keys: { saved: !!(a.clientKey && a.clientSecret), keyEnd: String(a.clientKey || "").slice(-4), sandbox: /^sb/i.test(a.clientKey || "") },
    connected: !!a.refresh, account: { name: a.nickname || "", username: a.username || "", avatar: a.avatar || "" },
    scopes: a.scopes || [], connectedAt: a.connectedAt || "", refreshEnds: a.refreshExpiresAt ? iso(Number(a.refreshExpiresAt)) : "",
    redirectUri: redirectUri(), settings: shown, mode: effectiveMode(s), gate: canPostNow(s, records, now),
    next: next ? { id: next.id, title: next.title || "" } : null, counts, queue: queue.slice(0, 80),
  };
}

/** Who the account is (shown on the page; the link of a posted video uses the @). */
async function profile(token, scopes) {
  const out = {};
  if (scopes.includes("video.publish")) {
    try {
      const c = await api("/v2/post/publish/creator_info/query/", { token, body: {} });
      Object.assign(out, { username: c.creator_username || "", nickname: c.creator_nickname || "", avatar: c.creator_avatar_url || "" });
    } catch (e) { /* the user info below is enough */ }
  }
  if (!out.nickname) {
    try {
      const u = await api("/v2/user/info/", { token, method: "GET", query: { fields: "open_id,avatar_url,display_name" } });
      const user = u.user || {};
      Object.assign(out, { nickname: user.display_name || "", avatar: out.avatar || user.avatar_url || "" });
    } catch (e) { /* not needed to post */ }
  }
  return out;
}

/** adminTikTokPost({action: "status" | "saveKeys" | "start" | "finish" | "disconnect" | "settings" | "approve" | "skip" |
    "mark" | "undo" | "caption" | "postNow" | "retry" | "check", ...}) */
async function adminTikTokPost(data, auth) {
  U.requireAdmin(auth);
  data = data || {};
  const by = U.who(auth);
  const id = data.id ? U.text(data.id, 40) : "";
  const one = async () => {
    if (!id) fail("invalid-argument", "Which video?");
    const s = await contentCol().doc(id).get();
    if (!s.exists) fail("not-found", "This video isn't in Content anymore.");
    const it = { id, ...s.data() };
    if (it.kind !== "video") fail("failed-precondition", "Only videos go to TikTok.");
    const r = (await recs().doc(id).get()).data() || null;
    return { it, rec: r, st: queueState(it, r, await getSettings()) };
  };
  switch (data.action) {
    case "status":
    case undefined:
      return status();
    case "saveKeys": {
      const key = U.text(data.clientKey, 80, { required: true, field: "the client key" }).replace(/\s+/g, "");
      const secret = U.text(data.clientSecret, 200, { required: true, field: "the client secret" }).replace(/\s+/g, "");
      if (!/^[A-Za-z0-9]{8,64}$/.test(key)) fail("invalid-argument", "That doesn't look like the client key. On developers.tiktok.com open the app, copy “Client key” and paste it again.");
      if (!/^[A-Za-z0-9_-]{16,128}$/.test(secret)) fail("invalid-argument", "That doesn't look like the client secret. On developers.tiktok.com open the app, tap the eye next to “Client secret”, copy it and paste it again.");
      const cur = (await readDoc("auth")) || {};
      // other keys = another app: the old connection belongs to the old app
      const changed = cur.clientKey && cur.clientKey !== key;
      await cfg().doc("auth").set({ clientKey: key, clientSecret: secret, keysAt: iso(), keysBy: by,
        ...(changed ? { access: "", refresh: "", accessExpiresAt: 0, refreshExpiresAt: 0, scopes: [] } : {}) }, { merge: true });
      return status();
    }
    case "start": {
      const a = await keys();
      const s = await getSettings();
      const state = crypto.randomBytes(16).toString("hex");
      await cfg().doc("oauth").set({ state, by, at: iso() });
      const scope = [...SCOPES, ...(s.withList ? [LIST_SCOPE] : [])].join(",");
      return { url: `${AUTHORIZE}?${new URLSearchParams({ client_key: a.clientKey, scope, response_type: "code", redirect_uri: redirectUri(), state }).toString()}` };
    }
    case "finish": {
      const o = await readDoc("oauth");
      const code = U.text(data.code, 1000), state = U.text(data.state, 128);
      if (!code) fail("invalid-argument", "TikTok didn't send the authorization back. Tap “Connect TikTok” again.");
      if (!o || !o.state || o.state !== state) fail("failed-precondition", "This TikTok authorization doesn't match. Tap “Connect TikTok” again.");
      if (clock() - Date.parse(o.at) > 30 * 60000) fail("failed-precondition", "The TikTok authorization took too long. Tap “Connect TikTok” again.");
      const d = await tokenRequest({ code, grant_type: "authorization_code", redirect_uri: redirectUri() });
      const row0 = tokenRow(d);
      await cfg().doc("auth").set({ ...row0, connectedAt: iso(), by }, { merge: true });
      await cfg().doc("oauth").delete();
      await cfg().doc("list").delete();
      const p = await profile(row0.access, row0.scopes);
      await cfg().doc("auth").set(p, { merge: true });
      return status();
    }
    case "disconnect": {
      const a = (await readDoc("auth")) || {};
      if (a.access && a.clientKey) {
        try {
          await fetcher(`${API}/v2/oauth/revoke/`, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
            body: new URLSearchParams({ client_key: a.clientKey, client_secret: a.clientSecret, token: a.access }).toString() });
        } catch (e) { /* the tokens are forgotten here anyway */ }
      }
      // the client key and secret stay (they belong to the app, not to the connection)
      await cfg().doc("auth").set({ clientKey: a.clientKey || "", clientSecret: a.clientSecret || "", keysAt: a.keysAt || "" });
      await cfg().doc("settings").set({ on: false }, { merge: true });
      return status();
    }
    case "settings": {
      const cur = await getSettings();
      const a = (await readDoc("auth")) || {};
      const next = {};
      if (data.mode !== undefined) { if (!MODES.includes(data.mode)) fail("invalid-argument", "Unknown mode."); next.mode = data.mode; }
      if (data.audited !== undefined) next.audited = !!data.audited;
      if ((next.mode || cur.mode) === "public" && !(next.audited !== undefined ? next.audited : cur.audited)) {
        fail("failed-precondition", "Public posts need TikTok's audit first. Until then the videos go as drafts.");
      }
      if (data.perDay !== undefined) next.perDay = Math.min(3, Math.max(1, Math.round(Number(data.perDay) || 1)));
      if (data.yourBrand !== undefined) next.yourBrand = !!data.yourBrand;
      if (data.withList !== undefined) next.withList = !!data.withList;
      if (data.on !== undefined) {
        if (data.on && !a.refresh) fail("failed-precondition", "Connect TikTok first.");
        next.on = !!data.on;
        // from this moment on, new videos go by themselves; the older ones wait for the owners' OK
        if (next.on && !cur.since) next.since = iso();
      }
      await cfg().doc("settings").set({ ...next, updatedAt: iso(), updatedBy: by }, { merge: true });
      return status();
    }
    case "approve": {
      // "Post it": the owners checked it isn't on TikTok; it goes when its turn comes (oldest first)
      const { it, rec, st } = await one();
      if (BLOCK.has(st) && st !== "skipped" && st !== "dupe") fail("failed-precondition", "This video is already on TikTok, or on its way.");
      if (st === "dupe") fail("failed-precondition", "This is the same Instagram/Facebook post as one already on TikTok.");
      if (st === "failed" && rec && !rec.safeRetry && !data.confirm) fail("failed-precondition", "Check TikTok first: this video may already be there.");
      await saveRec(id, it, { state: "approved", force: true, approvedBy: by, approvedAt: iso(), err: "", errCode: "", attempts: 0 }, by);
      return status();
    }
    case "retry": {
      const { it, rec, st } = await one();
      if (st !== "failed") fail("failed-precondition", "Nothing to retry.");
      if (!rec.safeRetry && !data.confirm) fail("failed-precondition", "Check TikTok first: this video may already be there.");
      await saveRec(id, it, { state: "approved", force: !!rec.force || !rec.safeRetry, err: "", errCode: "", attempts: 0, publishId: "", stage: "" }, by);
      return status();
    }
    case "skip": {
      const { it, st } = await one();
      if (["posting", "processing", "inbox", "posted"].includes(st)) fail("failed-precondition", "It already went to TikTok.");
      await saveRec(id, it, { state: "skipped", force: false }, by);
      return status();
    }
    case "mark": {
      // "Already on TikTok" (posted by hand), or the draft the owners posted in the TikTok app
      const { it, st } = await one();
      if (st === "posting" || st === "processing") fail("failed-precondition", "It is being sent right now; wait a minute.");
      await saveRec(id, it, st === "inbox" ? { state: "posted", postedAt: iso() } : { state: "manual", markedHere: true, force: false }, by);
      return status();
    }
    case "undo": {
      // a mistaken "already on TikTok" / "skip": back to the line (it waits for an OK like the older ones)
      const { rec, st } = await one();
      if (!["manual", "skipped", "found", "review", "dupe", "approved"].includes(st)) fail("failed-precondition", "That can't be undone here.");
      const ref = contentCol().doc(id);
      const cur = (await ref.get()).data() || {};
      const upd = { tiktokAuto: null };
      if ((rec && rec.markedHere) || st === "found") { const p = { ...(cur.posted || {}) }; delete p.tiktok; upd.posted = p; }
      await ref.update(upd);
      await recs().doc(id).set({ state: "review", force: false, markedHere: false, note: "", dupOf: "", hist: [...((rec && rec.hist) || []), { at: iso(), state: "undo", by }].slice(-15), updatedAt: iso() }, { merge: true });
      return status();
    }
    case "caption": {
      const { it, st } = await one();
      if (["posting", "processing", "posted"].includes(st)) fail("failed-precondition", "It already went to TikTok.");
      const caption = U.text(data.caption, MAX_CAPTION);
      const r = (await recs().doc(id).get()).data();
      await recs().doc(id).set({ ...base(it), caption, ...(r && r.state ? {} : { state: "pending" }), updatedAt: iso() }, { merge: true });
      return status();
    }
    case "postNow": {
      await U.rateLimit("tiktokPostNow", auth.uid, 10, 3600);
      const { st } = await one();
      if (st === "nofile") fail("failed-precondition", "This video has no file: send it in Content first.");
      if (st === "failed") fail("failed-precondition", "Tap “Try again” first.");
      // "Post now" on an older video is the owners' OK that it isn't on TikTok yet
      const r = await postOne(id, { by, force: st === "review" || st === "approved" });
      return { ...(await status()), result: r };
    }
    case "check": {
      await U.rateLimit("tiktokPostCheck", auth.uid, 30, 3600);
      try { await pollPending({ max: 10 }); } catch (e) { console.warn("[tiktokPost] check", e.message); }
      let listErr = "";
      try { await settleDrafts(await loadRecords(), await tiktokVideos({ fresh: true })); } catch (e) { listErr = String(e.message || e).slice(0, 200); }
      return { ...(await status()), listErr };
    }
    default:
      fail("invalid-argument", "Unknown action.");
  }
}

module.exports = { adminTikTokPost, run, setTransport,
  _internal: { adaptCaption, capKey, queueState, pickNext, canPostNow, blockedBy, chunkPlan, chunkRange, effectiveMode, wentOutAt, postOne, pollOne,
    pollPending, settleDrafts, accessToken, redirectUri, tiktokVideos, SCOPES, LIST_SCOPE } };
