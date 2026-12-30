"use strict";
/* Anúncios (Hive Admin › Anúncios): the paid ads of every sales channel in one place, run by a small robot.
   The owners approve one number, the most the shop may spend on ads in a month (the "teto"). Inside it the robot
   works alone; above it, it only proposes and waits for "Aprovar".

   Channels:
     meta    Instagram + Facebook through the Marketing API, with a system-user token the owners paste once in the app
             (ads/auth, a doc the apps can't read: firestore.rules has no rule for it). The robot boosts the shop's best
             recent Instagram posts ($1–2 a day each, link to the site with utm_medium=paid and utm_content=<post id>),
             pauses the ones that spend without selling, gives more to the ones that sell and never passes the teto.
     etsy    Etsy doesn't let apps run Etsy Ads. The robot reads what Etsy charged for ads (payment ledger) and the Etsy
             sales (receipts) with the shop's Etsy connection (functions/etsy.js) and advises: turn on, raise, stop.
     tiktok  TikTok Promote ($3 a day, 1 to 7 days, only in the TikTok app: no API, and the Ads Manager starts at $20 a day).
             The channel's daily is an average: daily x days of the month is TikTok's money for the month. The robot says
             how many $3 days are left; "Iniciei um Promote" logs the days ahead (adsManual) so the cap counts them.
     google / amazon   not automated yet; spend paid by hand can be logged ("Registrar gasto").
   Sales that came from an ad: the site's purchases in Google Analytics with medium "paid" (functions/analytics.js).

   Firestore: ads/config (teto, budgets, rules), ads/auth (Meta token), ads/state (boosted posts, last run, advice),
   adsDaily/{YYYY-MM-DD} (spend and sales per channel), adsLog/{id} (what the robot did and why),
   adsProposals/{id} (waiting for approval), adsManual/{id} (spend logged by hand).
   settings/store.adSpendByDay {day: dollars} is what Reports count as the "Anúncios" cost.

   adminAds({action}) for the page; run() every morning (index.js adsDaily) and on "Rodar agora". */

const crypto = require("crypto");
const { fail, env, siteUrl, nowIso } = require("./config");
const deps = require("./deps");
const U = require("./util");

const TZ = "America/New_York";
const DAY = 86400000;
const CHANNELS = ["meta", "etsy", "google", "tiktok", "amazon"];
const r2 = (n) => Math.round((Number(n) || 0) * 100) / 100;
const num = (v) => (Number.isFinite(Number(v)) ? Number(v) : 0);
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

/** What a new shop starts with: $200 a month, about $4 a day on Instagram/Facebook and $2 a day on Etsy. */
const DEFAULTS = {
  monthCap: 200,
  auto: true,
  channels: { meta: { on: true, daily: 4 }, etsy: { on: true, daily: 2 }, google: { on: false, daily: 0 }, tiktok: { on: false, daily: 0 }, amazon: { on: false, daily: 0 } },
  rules: { perPost: 2, maxPosts: 3, maxPerPost: 5, stopAfter: 8, growRoas: 3, postDays: 90, holiday: true, rotateDays: 4 },
};
/* Platform floors the app enforces (Meta and Etsy: $1 a day). TikTok's is an average ($1 a day = $30 a month), spent in
   Promote runs of at least PROMOTE_MIN a day. */
const MIN_DAILY = { meta: 1, etsy: 1, google: 1, tiktok: 1, amazon: 1 };
const PROMOTE_MIN = 3;

const db = () => deps.db();
const doc = (id) => db().collection("ads").doc(id);
async function read(id) { const s = await doc(id).get(); return s.exists ? s.data() : null; }

/* ---------- days in the shop's time zone ---------- */
const fmtDay = new Intl.DateTimeFormat("en-CA", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit" });
function dayKey(ms) { return fmtDay.format(new Date(ms == null ? Date.now() : ms)); }
function monthOf(day) { return String(day).slice(0, 7); }
function daysInMonth(month) { const [y, m] = month.split("-").map(Number); return new Date(Date.UTC(y, m, 0)).getUTCDate(); }
function dayOfMonth(day) { return Number(String(day).slice(8, 10)); }
/** epoch seconds of midnight (New York) of a YYYY-MM-DD; an hour off around the clock change is fine here */
function dayStartSec(day) {
  const guess = Date.parse(`${day}T05:00:00Z`);
  const shown = new Intl.DateTimeFormat("en-US", { timeZone: TZ, hour: "numeric", hourCycle: "h23" }).format(new Date(guess));
  return Math.floor((guess - Number(shown) * 3600000) / 1000);
}
function addDays(day, n) { return dayKey(Date.parse(`${day}T12:00:00Z`) + n * DAY); }

/* ---------- config ---------- */
function cleanConfig(c) {
  c = c || {};
  const out = { monthCap: r2(clamp(num(c.monthCap != null ? c.monthCap : DEFAULTS.monthCap), 0, 100000)), auto: c.auto !== false, channels: {}, rules: {} };
  CHANNELS.forEach((k) => {
    const d = DEFAULTS.channels[k], x = (c.channels && c.channels[k]) || {};
    const daily = r2(clamp(num(x.daily != null ? x.daily : d.daily), 0, 10000));
    out.channels[k] = { on: x.on != null ? !!x.on : d.on, daily };
    // a last day for the channel (Dec 5 2026: Etsy Ads until the Christmas shipping deadline, then paused in the Etsy app)
    if (/^\d{4}-\d{2}-\d{2}$/.test(String(x.until || ""))) out.channels[k].until = String(x.until);
    // and a first day (Dec 5 2026: Amazon Sponsored Products from Jan 1, so December's money stays with Meta)
    if (/^\d{4}-\d{2}-\d{2}$/.test(String(x.from || ""))) out.channels[k].from = String(x.from);
  });
  const R = DEFAULTS.rules, x = c.rules || {};
  out.rules = {
    perPost: r2(clamp(num(x.perPost != null ? x.perPost : R.perPost), 1, 100)),
    maxPosts: Math.round(clamp(num(x.maxPosts != null ? x.maxPosts : R.maxPosts), 1, 20)),
    maxPerPost: r2(clamp(num(x.maxPerPost != null ? x.maxPerPost : R.maxPerPost), 1, 500)),
    stopAfter: r2(clamp(num(x.stopAfter != null ? x.stopAfter : R.stopAfter), 1, 1000)),
    growRoas: r2(clamp(num(x.growRoas != null ? x.growRoas : R.growRoas), 1, 50)),
    postDays: Math.round(clamp(num(x.postDays != null ? x.postDays : R.postDays), 7, 365)),
    holiday: x.holiday !== false,
    // rotation (3 Dec 2026): each post stays this many days, then gives its place to another (twice as long if it sold)
    rotateDays: Math.round(clamp(num(x.rotateDays != null ? x.rotateDays : R.rotateDays), 1, 30)),
  };
  if (out.rules.maxPerPost < out.rules.perPost) out.rules.maxPerPost = out.rules.perPost;
  ["capAt", "capBy"].forEach((k) => { if (c[k]) out[k] = String(c[k]); });
  return out;
}
async function config() { return cleanConfig(await read("config")); }
/** The days of budget the plan uses in a month: what each channel that's on would spend every day. */
function plannedDaily(cfg, today) {
  const live = (c) => c.on && (!today || ((!c.from || c.from <= today) && (!c.until || c.until >= today)));
  return r2(CHANNELS.reduce((t, k) => t + (live(cfg.channels[k]) ? cfg.channels[k].daily : 0), 0));
}
/** What the plan still spends from `today` to the month's end, each channel only on its days (from/until). */
function plannedLeft(cfg, today) {
  const month = monthOf(today), end = `${month}-${String(daysInMonth(month)).padStart(2, "0")}`;
  return r2(CHANNELS.reduce((t, k) => {
    const c = cfg.channels[k];
    if (!c.on) return t;
    const a = c.from && c.from > today ? c.from : today, b = c.until && c.until < end ? c.until : end;
    return b < a ? t : t + c.daily * (Math.round((Date.parse(`${b}T12:00:00Z`) - Date.parse(`${a}T12:00:00Z`)) / DAY) + 1);
  }, 0));
}

/* ---------- Meta (Instagram + Facebook) ---------- */
const META_VERSION = () => env("META_API_VERSION") || "v26.0";
function metaError(j, res) {
  const e = (j && j.error) || {};
  return String(e.error_user_msg || e.message || `Meta answered ${res && res.status}`).slice(0, 300);
}
/** One Graph API call. GET params go in the query, POST params in the form body (objects as JSON). */
async function graph(meta, method, path, params = {}, host = "graph.facebook.com") {
  if (!meta || !meta.token) fail("failed-precondition", "Instagram/Facebook isn't connected yet. Tap “Connect Meta” first.");
  const p = { ...params, access_token: meta.token };
  if (meta.appSecret) p.appsecret_proof = crypto.createHmac("sha256", meta.appSecret).update(meta.token).digest("hex");
  const enc = Object.entries(p).filter(([, v]) => v !== undefined && v !== null)
    .map(([k, v]) => [k, typeof v === "object" ? JSON.stringify(v) : String(v)]);
  let url = `https://${host}/${META_VERSION()}/${String(path).replace(/^\//, "")}`, body;
  if (method === "GET") url += `?${new URLSearchParams(enc).toString()}`;
  else body = new URLSearchParams(enc);
  let res, j = null;
  for (let attempt = 1; ; attempt++) {
    res = await globalThis.fetch(url, { method, body });
    try { j = await res.json(); } catch (e) { j = null; }
    const code = j && j.error && j.error.code;
    // 4, 17, 80004: too many calls (the free API tier is slow on purpose); wait and try again a little
    if ((res.status === 429 || code === 4 || code === 17 || code === 80004) && attempt < 3) { await new Promise((r) => setTimeout(r, PAUSE_MS * attempt)); continue; }
    // ad set changes: one every 30 seconds (#613); wait it out once
    if (code === 613 && attempt < 2) { await new Promise((r) => setTimeout(r, PAUSE_MS * 8)); continue; }
    break;
  }
  if (!res.ok || (j && j.error)) {
    const err = new Error(`Meta: ${metaError(j, res)}`);
    err.meta = (j && j.error) || {};
    throw err;
  }
  return j || {};
}
let PAUSE_MS = 4000;

const actId = (id) => (String(id || "").startsWith("act_") ? String(id) : `act_${String(id || "").replace(/\D/g, "")}`);
const cents = (dollars) => String(Math.round(num(dollars) * 100));

/** Pastes of the token: find the ad account, the Facebook Page and its Instagram account, and check they answer. */
async function connectMeta(data, auth) {
  const token = U.text(data.token, 1000, { required: true, field: "the Meta token" }).replace(/\s+/g, "");
  if (token.length < 30) fail("invalid-argument", "That doesn't look like a Meta token. Copy the whole token (it is long) and paste it again.");
  // a new token pasted without the app secret keeps the one already saved (the secret doesn't change with the token)
  const before = ((await doc("auth").get()).data() || {}).meta || {};
  const meta = { token, appSecret: U.text(data.appSecret, 100) || before.appSecret || "" };
  let me;
  try { me = await graph(meta, "GET", "me", { fields: "id,name" }); } catch (e) { fail("failed-precondition", `Meta didn't accept the token. ${e.message}`); }
  let accounts = [];
  try { accounts = ((await graph(meta, "GET", "me/adaccounts", { fields: "id,name,account_status,currency", limit: 50 })).data) || []; } catch (e) { accounts = []; }
  const wanted = U.text(data.adAccountId, 40).replace(/\D/g, "");
  const acct = wanted ? (accounts.find((a) => String(a.id).replace(/\D/g, "") === wanted) || { id: actId(wanted) }) : accounts[0];
  if (!acct) fail("failed-precondition", "The token works, but it can't see any ad account. In Meta Business settings, give the system user access to the Little Hive House ad account and generate the token again.");
  let detail = acct;
  try { detail = await graph(meta, "GET", actId(acct.id), { fields: "id,name,account_status,currency" }); } catch (e) { fail("failed-precondition", `The token can't open the ad account ${acct.id}. ${e.message}`); }
  if (detail.currency && detail.currency !== "USD") fail("failed-precondition", `The ad account is in ${detail.currency}; the app counts in US dollars. Use a USD ad account.`);
  let pages = [];
  try { pages = ((await graph(meta, "GET", "me/accounts", { fields: "id,name,instagram_business_account{id,username}", limit: 50 })).data) || []; } catch (e) { pages = []; }
  const page = pages.find((p) => /little\s*hive/i.test(p.name || "")) || pages.find((p) => p.instagram_business_account) || pages[0] || null;
  let ig = page && page.instagram_business_account ? page.instagram_business_account : null;
  if (!ig) {
    try { ig = (((await graph(meta, "GET", `${actId(acct.id)}/connected_instagram_accounts`, { fields: "id,username" })).data) || [])[0] || null; } catch (e) { ig = null; }
  }
  const out = {
    token, appSecret: meta.appSecret, userId: me.id || "", userName: me.name || "",
    adAccountId: actId(detail.id || acct.id), accountName: detail.name || acct.name || "", accountStatus: num(detail.account_status) || 1, currency: detail.currency || "USD",
    pageId: page ? String(page.id) : "", pageName: page ? page.name || "" : "", igUserId: ig ? String(ig.id) : "", igUsername: ig ? ig.username || "" : "",
    connectedAt: nowIso(), by: U.who(auth),
  };
  await doc("auth").set({ meta: out }, { merge: true });
  await log("meta", "connect", `Conectado ao Meta: conta de anúncios ${out.accountName || out.adAccountId}${out.igUsername ? `, Instagram @${out.igUsername}` : ""}.`,
    `Connected to Meta: ad account ${out.accountName || out.adAccountId}${out.igUsername ? `, Instagram @${out.igUsername}` : ""}.`);
  return out;
}
const metaPublic = (m) => (m ? { connected: true, accountName: m.accountName, adAccountId: m.adAccountId, accountStatus: m.accountStatus, pageName: m.pageName, pageId: m.pageId,
  igUsername: m.igUsername, igReady: !!(m.igUserId && m.pageId), tokenEnd: String(m.token || "").slice(-4), connectedAt: m.connectedAt } : { connected: false });

/** The shop's recent Instagram posts, best first (likes + 3 x comments), with whether Meta lets them be boosted. */
async function recentPosts(meta, rules, { insights = true } = {}) {
  if (!meta.igUserId) return [];
  const j = await graph(meta, "GET", `${meta.igUserId}/media`, {
    fields: "id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count,thumbnail_url,media_url,boost_eligibility_info", limit: 40,
  });
  const since = Date.now() - (rules ? rules.postDays : 90) * DAY;
  const list = ((j && j.data) || []).filter((m) => Date.parse(m.timestamp || 0) >= since).map((m) => {
    const elig = m.boost_eligibility_info || {};
    return {
      id: String(m.id), caption: String(m.caption || "").slice(0, 140), type: m.media_product_type === "REELS" ? "reel" : String(m.media_type || "").toLowerCase(),
      permalink: m.permalink || "", at: m.timestamp || "", likes: num(m.like_count), comments: num(m.comments_count),
      thumb: m.thumbnail_url || (m.media_type === "VIDEO" ? "" : m.media_url) || "", score: num(m.like_count) + 3 * num(m.comments_count),
      eligible: elig.eligible_to_boost !== false, why: elig.eligible_to_boost === false ? String(elig.boost_ineligible_reason || "") : "",
    };
  });
  // what Instagram says people did with each post: sends and saves weigh the most (they show someone wants it), then
  // watch time and likes. One call per post, only for the newest 15; a post without numbers keeps likes + comments.
  if (insights) {
    for (const p of list.filter((x) => x.eligible).slice(0, 15)) {
      try {
        const metric = p.type === "reel" ? "reach,shares,saved,views,ig_reels_avg_watch_time" : "reach,shares,saved,views";
        const j = await graph(meta, "GET", `${p.id}/insights`, { metric });
        const m = {}; ((j && j.data) || []).forEach((x) => { m[x.name] = num((x.values && x.values[0] && x.values[0].value) != null ? x.values[0].value : x.total_value && x.total_value.value); });
        p.reach = m.reach || 0; p.shares = m.shares || 0; p.saves = m.saved || 0; p.views = m.views || 0; p.watch = r2((m.ig_reels_avg_watch_time || 0) / 1000);
        p.score = 5 * p.shares + 4 * p.saves + 3 * p.comments + p.likes + Math.min(10, p.watch) + p.reach / 100;
      } catch (e) { /* no numbers for this one: likes + comments stay */ }
    }
  }
  // Reels first (they reach people who don't follow yet, for less), then sends, saves, watch time, likes and comments
  return list.sort((a, b) => (b.type === "reel") - (a.type === "reel") || b.score - a.score || String(b.at).localeCompare(String(a.at)));
}
const MIN_AGE = DAY;          // a post is boosted after a day out: by then its likes show whether people like it
const REST = 8 * DAY;         // a post that had its turn rests this long before it can come back
/** A post whose date passed (a sale, a holiday, a deadline) or that is about the owners, not the magnets: never boosted
   two days after it came out (a sale post runs only while the sale does). */
const DATED = /black friday|cyber monday|today only|ends (?:at )?(?:midnight|tonight)|last day|thanksgiving|fall isn|halloween|spooky|national \w+ day/i;
const NOT_PRODUCT = /meet the makers|who we are|hi, we.?re|thankful for every/i;
function stalePost(p, now = Date.now()) {
  const c = String((p && p.caption) || "");
  if (NOT_PRODUCT.test(c)) return true;
  if (!DATED.test(c)) return false;
  // a deadline the post names ("December 8 is the last day...") lasts until that day ends (4 Dec 2026)
  const at = Date.parse((p && p.at) || 0), until = namedDay(c, at);
  if (until) return now >= until;
  return now - at >= 2 * DAY;
}
const MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"];
/** The end (in Georgia) of the first date a caption names after it came out ("December 8", "Dec 8th"), or 0. */
function namedDay(caption, at) {
  const m = String(caption).match(/\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?\b/i);
  if (!m || !(at > 0)) return 0;
  const mo = MONTHS.findIndex((x) => x.startsWith(m[1].toLowerCase())), day = +m[2];
  if (mo < 0 || day < 1 || day > 31) return 0;
  const y = new Date(at).getUTCFullYear();
  for (const yy of [y, y + 1]) {
    const end = Date.UTC(yy, mo, day + 1, 5);    // midnight in Georgia (EST) after that day
    if (end > at) return end;
  }
  return 0;
}

function landing(mediaId, page = "") {
  const q = new URLSearchParams({ utm_source: "instagram", utm_medium: "paid", utm_campaign: "hive-boost", utm_content: String(mediaId) });
  return `${siteUrl()}/${page}?${q.toString()}`;
}
/** A post for buyers of many (businesses, weddings, graduations, parties) sends the ad to that page, not the home page. */
const BULK_PAGE = { business: "business.html", wedding: "weddings.html", graduation: "graduation.html", party: "parties.html" };
/** The page an ad opens (3 Dec 2026, "each ad opens the page of what it shows"): buyers of many go to their page; a post
   about photo magnets to the photo maker; about Personalize to Personalize; about a collection (by its name in the
   caption: Christmas, Brasil, Bee Kind...) to that collection; anything else to the home page. */
const pageFor = (caption) => {
  const c = String(caption || ""), t = themesOf(c);
  const k = ["business", "wedding", "graduation", "party"].find((x) => t.includes(x));
  if (k) return BULK_PAGE[k];
  if (/personali[sz]e|your name|your pet's name|make it yours/i.test(c)) return "personalize.html";
  if (/camera roll|your (own )?(photos?|pictures?|memories)|photo magnets?|from your phone/i.test(c)) return "photo-magnets.html";
  const col = collectionIn(c);
  return col ? `collections/${col}.html` : "";
};
let COLS = null;
/** The collection a caption names ("Our Christmas magnets...", "The Brasil collection..."), from the catalog. */
function collectionIn(caption) {
  if (!COLS) {
    COLS = [];
    try {
      const seen = {};
      Object.entries(require("./catalog.json").designs || {}).forEach(([id, d]) => {
        const slug = id.split("/")[0];
        if (seen[slug] || !d.collectionName) return;
        seen[slug] = 1;
        COLS.push({ slug, name: String(d.collectionName) });
      });
      COLS.push({ slug: "christmas", name: "Santa" }, { slug: "christmas", name: "stocking" }, { slug: "fall", name: "pumpkin" }, { slug: "brasil", name: "Brazil" },
        { slug: "kitchen-words", name: "coffee" }, { slug: "kitchen-words", name: "espresso" });
      COLS.sort((a, b) => b.name.length - a.name.length);   // "Fairy Tales & Myths" before "Myths"
    } catch (e) { COLS = []; }
  }
  const low = caption.toLowerCase();
  const hit = COLS.find((x) => new RegExp(`(^|[^a-z])${x.name.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}([^a-z]|$)`).test(low));
  return hit ? hit.slug : "";
}
/** The one campaign every boosted post lives in (made the first time). */
async function campaign(meta, state) {
  if (state.metaCampaignId) return state.metaCampaignId;
  const c = await graph(meta, "POST", `${meta.adAccountId}/campaigns`, {
    name: "Little Hive House · Posts impulsionados (Hive Admin)", objective: "OUTCOME_TRAFFIC", status: "ACTIVE",
    special_ad_categories: [], is_adset_budget_sharing_enabled: false,
  });
  state.metaCampaignId = String(c.id);
  return state.metaCampaignId;
}
/** Meta says the least it takes ("…at least $2.00…"): that amount, or null. */
function minFromError(e) {
  const m = /(?:at least|minimum[^$]*)\s*\$?\s*(\d+(?:\.\d+)?)/i.exec((e && e.message) || "");
  return m ? Number(m[1]) : null;
}
/** The one ad set every boosted Reel lives in (made the first time): one daily budget for all of them, and Meta gives
   it to the ad that works. US, 18–65, Meta's automatic audience; optimized for landing page views (people who wait for
   the shop to open), not for clicks, which find people who click and leave. */
/** Who sees the ads (the owners' rule: only the US, and people likely to buy a fridge magnet).
   Hard limits, that Meta never passes: people who LIVE in the US (visitors out, the shop only ships here), 25 to 65.
   Then, by what the boosted posts show, the groups below: interests, shopping behaviour and life moments of people who
   buy that kind of magnet. Meta's automatic audience starts with them and goes further only where it finds buyers.
   "gift" goes with every post: people who buy gifts, handmade and on Etsy, and who click "Shop now" (Engaged Shoppers).
   Each name is Meta's exact one (checked against Meta's search, 19 Nov 2026); a name Meta no longer has just stays out. */
const AUDIENCE_V = 3;
const THEMES = {
  gift: { pt: "Presentes e feito à mão", interests: ["Gift", "Gift shop", "Etsy", "Handmade", "Handicraft"], behaviors: ["Engaged Shoppers"] },
  photo: { pt: "Fotos, família e casamentos", words: /photo|picture|memor|family|baby|grand|wedding|bride|anniversar|graduat|custom|personali|your own|keepsake|packing|order/,
    interests: ["Photography", "Family", "Parenting", "Motherhood", "Scrapbooking", "Shutterfly", "Weddings", "Bride", "Graduation"],
    life_events: ["Newlywed (1 year)", "Newly engaged (1 year)", "Anniversary within 30 days", "Upcoming birthday"],
    family_statuses: ["Parents (up to 12 months)", "Parents with toddlers (01-02 years)", "Parents with preschoolers (03-05 years)"] },
  places: { pt: "Viagens e lugares", words: /travel|trip|vacation|city|cities|places|souvenir|new york|paris|london|tokyo|rome|beach|national park|road ?trip|usa|world/,
    interests: ["Travel", "Tourism", "Vacations", "Road trip", "National park", "Lonely Planet", "TripAdvisor", "Airbnb", "Collecting"],
    behaviors: ["Frequent Travelers", "Returned from travels 1 week ago", "Frequent international travelers"] },
  season: { pt: "Datas e estações", words: /christmas|holiday|santa|xmas|fall|autumn|pumpkin|halloween|spooky|thanksgiving|sweater|cozy|summer|valentine|easter|mother'?s day|father'?s day/,
    interests: ["Christmas Day", "Christmas tree", "Halloween", "Thanksgiving", "Summer", "Baking", "Interior design"] },
  home: { pt: "Casa, cozinha e frases", words: /kitchen|home|cook|bak|bee|honey|quote|words|note|bumper|fridge|cozy/,
    interests: ["Interior design", "Kitchen", "Cooking", "Baking", "Home improvement", "Beekeeping", "Honey", "Gardening", "Inspirational quotes"] },
  pets: { pt: "Bichos de estimação", words: /\bdogs?\b|\bcats?\b|puppy|kitten|\bpets?\b|furry|paw/, interests: ["Pets", "Dogs", "Cats", "Pet adoption"] },
  heritage: { pt: "Culturas (Brasil, México, Itália…)", words: /brasil|brazil|m[eé]xic|ireland|irish|italia|italy|puerto|pilipinas|philippin|filipin|india|korea|japan|greece|greek|france|french|heritage|americana/,
    interests: ["Brazil", "Brazilian cuisine", "Mexican cuisine", "Mexico", "Ireland", "Italian cuisine", "Italy", "Puerto Rico", "Philippines", "Indian cuisine",
      "Korean cuisine", "K-pop", "Korean drama", "Japanese cuisine", "Japan", "Greek cuisine", "Greece", "French cuisine", "Paris"] },
  // buyers of many: the posts made for them (business.html, weddings.html, graduation.html, parties.html)
  business: { pt: "Empresas e pequenos negócios", words: /\blogo\b|business|company|clients?\b|realtor|real estate|restaurant|caf[eé]\b|salon|dentist|brand|corporate|bulk|promo|small shop/,
    interests: ["Small business", "Entrepreneurship", "Real estate", "Restaurant", "Marketing", "Local business"], behaviors: ["Small business owners"] },
  wedding: { pt: "Noivos e casamentos", words: /wedding|save the date|bride|groom|engag|newlywed|bridal/,
    interests: ["Weddings", "Bride", "Wedding planning", "Wedding dress", "Engagement"],
    life_events: ["Newly engaged (3 months)", "Newly engaged (6 months)", "Newly engaged (1 year)", "Newlywed (3 months)"] },
  graduation: { pt: "Formaturas e faculdade", words: /graduat|class of|college|campus|sorority|fraternit|alumni|welcome week|dorm|grad party|senior/,
    interests: ["Graduation", "College", "University", "Sorority", "Fraternity", "Student"],
    family_statuses: ["Parents with teenagers (13-17 years)", "Parents with adult children (18-26 years)"] },
  party: { pt: "Festas e eventos", words: /party|parties|shower|quincea|quince|sweet 16|birthday|reunion|celebrat|event/,
    interests: ["Party", "Event planning", "Baby shower", "Birthday", "Quinceañera", "Family reunion"] },
  art: { pt: "Arte, livros e céu", words: /art|master|van gogh|monet|museum|story|book|fairy|myth|horror|night sky|stars|zodiac|moon|constellat|flower/,
    interests: ["Fine art", "Vincent van Gogh", "Claude Monet", "Impressionism", "Books", "Reading", "Fairy tale", "Mythology", "Astronomy", "Astrology", "Gardening"] },
};
/** The groups a post belongs to, from its caption (and hashtags). With none, photo and home (the most bought). */
function themesOf(text) {
  const t = String(text || "").toLowerCase();
  const out = Object.keys(THEMES).filter((k) => THEMES[k].words && THEMES[k].words.test(t));
  return out.length ? out : ["photo", "home"];
}
/** Meta's ids for the names, looked up once and kept (state.audIds: name -> {id, kind} or null when Meta has no such name). */
async function audienceIds(meta, state, names) {
  state.audIds = state.audIds || {};
  const want = names.filter((n) => !(n.name in state.audIds));
  const lists = {};
  for (const n of want) {
    let hit = null;
    try {
      if (n.kind === "interests") {
        const j = await graph(meta, "GET", "search", { type: "adinterest", q: n.name, limit: 10 });
        hit = ((j && j.data) || []).find((x) => String(x.name).trim().toLowerCase() === n.name.toLowerCase());
      } else {
        if (!lists[n.kind]) lists[n.kind] = ((await graph(meta, "GET", "search", { type: "adTargetingCategory", class: n.kind, limit: 1000 })).data || []);
        hit = lists[n.kind].find((x) => String(x.name).trim().toLowerCase() === n.name.toLowerCase());
      }
    } catch (e) { continue; }   // a failure is not "Meta has no such name": tried again next time
    state.audIds[n.name] = hit ? { id: String(hit.id), kind: n.kind } : null;
  }
}
async function audience(meta, state, themes) {
  themes = [...new Set(["gift", ...(themes && themes.length ? themes : ["photo", "home"])])];
  const names = [];
  for (const k of themes) for (const kind of ["interests", "behaviors", "life_events", "family_statuses"]) for (const name of THEMES[k][kind] || []) names.push({ name, kind });
  await audienceIds(meta, state, names);
  const spec = {};
  for (const n of names) {
    const hit = state.audIds[n.name];
    if (!hit) continue;
    spec[hit.kind] = spec[hit.kind] || [];
    if (!spec[hit.kind].some((x) => x.id === hit.id)) spec[hit.kind].push({ id: hit.id, name: n.name });
  }
  state.audience = themes;
  const t = { geo_locations: { countries: ["US"], location_types: ["home"] }, age_min: 25, age_max: 65, targeting_automation: { advantage_audience: 1 } };
  if (Object.keys(spec).length) t.flexible_spec = [spec];   // one group: any of these (OR)
  return t;
}
/** Meta keeps retired interests in its search; when it refuses one it names the replacement. This swaps them (or drops
   one with no replacement), remembers it for next time, and returns the cleaned targeting, or null when it wasn't that. */
function retireInterests(T, message, state) {
  const pairs = [...String(message || "").matchAll(/\{[^{}]*"deprecated_interest_id":"(\d+)"[^{}]*\}/g)].map((m) => [m[0], m[1],
    (m[0].match(/"alternative_interest_id":"(\d+)"/) || [])[1], (m[0].match(/"alternative_interest_name":"([^"]+)"/) || [])[1]]);
  if (!pairs.length) return null;
  const spec = (T.flexible_spec || [])[0] || {};
  let list = spec.interests || [];
  for (const [, dep, altId, altName] of pairs) {
    const old = list.find((i) => i.id === dep);
    list = list.filter((i) => i.id !== dep);
    if (altId && !list.some((i) => i.id === altId)) list.push({ id: altId, name: altName });
    state.audIds = state.audIds || {};
    if (old) state.audIds[old.name] = altId ? { id: altId, kind: "interests" } : null;
  }
  spec.interests = list;
  return T;
}
/** Sends a targeting (new ad set body or an update), swapping retired interests once if Meta refuses them. */
async function withTargeting(state, T, send) {
  for (let i = 0; ; i++) {                 // Meta names a few at a time: swap and try again, up to 6 rounds
    try { return await send(T); } catch (e) {
      if (i >= 5 || !retireInterests(T, e.message, state)) throw e;
    }
  }
}
/** The groups for the boosted posts together (they share one ad set). */
const boostedThemes = (state) => [...new Set(Object.values(state.boosts || {}).filter((b) => b.status === "active" && b.shared).flatMap((b) => themesOf(b.caption)))].sort();
async function sharedAdset(meta, state, daily, post) {
  if (state.adsetId) return state.adsetId;
  const cid = await campaign(meta, state);
  const T = await audience(meta, state, state.planThemes || themesOf(post && post.caption));
  state.targetV = AUDIENCE_V; state.targetKey = state.audience.join(",");
  const body = (d) => ({ name: "Reels · Hive Admin", campaign_id: cid, daily_budget: cents(d), billing_event: "IMPRESSIONS",
    optimization_goal: "LANDING_PAGE_VIEWS", bid_strategy: "LOWEST_COST_WITHOUT_CAP", destination_type: "WEBSITE", targeting: T, status: "ACTIVE" });
  let a;
  const make = (d) => withTargeting(state, T, () => graph(meta, "POST", `${meta.adAccountId}/adsets`, body(d)));
  try { a = await make(daily); } catch (e) {
    const min = minFromError(e);
    if (!min || min <= daily || min > daily * 3) throw e;
    daily = min;
    a = await make(daily);
  }
  state.adsetId = String(a.id); state.adsetDaily = daily; state.adsetStatus = "ACTIVE";
  return state.adsetId;
}
/** Boosts one Instagram post: one more ad in the shared ad set (the Pixel follows what it brings). */
async function boost(meta, state, post, daily) {
  const adsetId = await sharedAdset(meta, state, Math.max(1, num(daily) || 1), post);
  const creative = await graph(meta, "POST", `${meta.adAccountId}/adcreatives`, {
    name: `Instagram ${post.id}`, object_id: meta.pageId, instagram_user_id: meta.igUserId, source_instagram_media_id: post.id,
    call_to_action: { type: "SHOP_NOW", value: { link: landing(post.id, pageFor(post.caption)) } },
  });
  const ad = await graph(meta, "POST", `${meta.adAccountId}/ads`, { name: `Post ${post.id} · ${String(post.caption || "").slice(0, 40) || "Instagram"}`, adset_id: adsetId,
    creative: { creative_id: creative.id }, status: "ACTIVE",
    tracking_specs: meta.pixelId ? [{ "action.type": ["offsite_conversion"], fb_pixel: [meta.pixelId] }] : undefined });
  return { adsetId, adId: String(ad.id), creativeId: String(creative.id), shared: true, daily: 0 };
}
/** On or off: an ad in the shared ad set, or (boosts made before it) the post's own ad set. */
const setStatus = (meta, b, status) => graph(meta, "POST", b.shared ? b.adId : b.adsetId, { status });
/** The shared ad set's budget for today (0 = paused). */
async function setBudget(meta, state, daily) {
  if (!state.adsetId) return;
  if (!(daily >= 1)) {
    if (state.adsetStatus !== "PAUSED") { await graph(meta, "POST", state.adsetId, { status: "PAUSED" }); state.adsetStatus = "PAUSED"; }
    return;
  }
  if (state.adsetDaily === daily && state.adsetStatus === "ACTIVE") return;
  try { await graph(meta, "POST", state.adsetId, { daily_budget: cents(daily), status: "ACTIVE" }); } catch (e) {
    const min = minFromError(e);
    if (!min || min > daily * 3) throw e;
    daily = min;
    await graph(meta, "POST", state.adsetId, { daily_budget: cents(daily), status: "ACTIVE" });
  }
  state.adsetDaily = daily; state.adsetStatus = "ACTIVE";
}

/* ---------- reading spend and sales ---------- */
/** Meta: the account's spend, clicks and impressions per day from `since` to today. */
async function metaDays(meta, since, until) {
  const j = await graph(meta, "GET", `${meta.adAccountId}/insights`, {
    level: "account", fields: "spend,impressions,inline_link_clicks", time_range: { since, until }, time_increment: 1, limit: 100,
  });
  const out = {};
  ((j && j.data) || []).forEach((r) => { out[r.date_start] = { spend: r2(r.spend), clicks: num(r.inline_link_clicks), impressions: num(r.impressions) }; });
  return out;
}
/** Meta: each boosted ad's spend and clicks since it started. */
async function metaAdStats(meta, b) {
  const j = await graph(meta, "GET", `${b.adId}/insights`, { fields: "spend,inline_link_clicks,impressions,frequency,actions", date_preset: "maximum" });
  const r = ((j && j.data) || [])[0] || {};
  const act = (re) => ((r.actions || []).filter((a) => re.test(a.action_type)).map((a) => num(a.value)).sort((x, y) => y - x)[0]) || 0;
  return { spend: r2(r.spend), clicks: num(r.inline_link_clicks), impressions: num(r.impressions), frequency: r2(r.frequency),
    carts: act(/(^|\.)add_to_cart$/), buys: act(/(^|\.)purchase$/) };
}

/** Etsy: ad fees from the payment ledger and the shop's sales, per day. */
const ETSY_AD = /prolist|promoted|etsy[\s_-]*ads?\b|offsite|advertis/i;
function etsyMoney(m) { if (m == null) return 0; if (typeof m === "number") return m / 100; return num(m.amount) / (num(m.divisor) || 100); }
async function etsyDays(since) {
  const E = require("./etsy")._internal;
  const a = await E.readAuth();
  if (!a || !a.shopId) return null;
  const min = dayStartSec(since), max = Math.floor(Date.now() / 1000);
  const out = {};
  const day = (ts) => { const k = dayKey(num(ts) * 1000); return (out[k] = out[k] || { spend: 0, orders: 0, revenue: 0 }); };
  for (let offset = 0; offset < 2000; offset += 100) {
    const j = await E.call("GET", `/shops/${a.shopId}/payment-account/ledger-entries?min_created=${min}&max_created=${max}&limit=100&offset=${offset}`);
    const list = (j && j.results) || [];
    list.forEach((e) => {
      const amount = num(e.amount) / 100;
      if (!ETSY_AD.test(`${e.ledger_type || ""} ${e.description || ""}`)) return;
      day(e.created_timestamp || e.create_date).spend -= amount;   // fees are negative in the ledger
    });
    if (list.length < 100) break;
  }
  for (let offset = 0; offset < 2000; offset += 100) {
    const j = await E.call("GET", `/shops/${a.shopId}/receipts?min_created=${min}&max_created=${max}&limit=100&offset=${offset}`);
    const list = (j && j.results) || [];
    list.filter((r) => r.was_paid !== false && !/cancel/i.test(String(r.status || ""))).forEach((r) => {
      const d = day(r.created_timestamp || r.create_timestamp);
      d.orders += 1; d.revenue += etsyMoney(r.grandtotal);
    });
    if (list.length < 100) break;
  }
  Object.values(out).forEach((d) => { d.spend = r2(Math.max(0, d.spend)); d.revenue = r2(d.revenue); });
  return out;
}

/** The site: purchases per day, and the ones whose visit came from a paid link (utm_medium=paid). */
async function siteDays(since) {
  const A = require("./analytics");
  const rep = await A.ga("runReport", {
    dateRanges: [{ startDate: since, endDate: "today" }],
    dimensions: [{ name: "date" }, { name: "sessionSource" }, { name: "sessionMedium" }, { name: "sessionManualAdContent" }],
    metrics: [{ name: "purchaseRevenue" }, { name: "ecommercePurchases" }], limit: 2000,
  });
  const days = {}, byPost = {};
  A.rows(rep).forEach((r) => {
    if (!r.ecommercePurchases && !r.purchaseRevenue) return;
    const k = `${r.date.slice(0, 4)}-${r.date.slice(4, 6)}-${r.date.slice(6, 8)}`;
    const d = (days[k] = days[k] || { orders: 0, revenue: 0, adOrders: 0, adRevenue: 0, meta: { orders: 0, revenue: 0 } });
    d.orders += r.ecommercePurchases; d.revenue += r.purchaseRevenue;
    const paid = /^(paid|cpc|ppc|paidsocial|paid_social|ads?)$/i.test(r.sessionMedium || "");
    if (!paid) return;
    d.adOrders += r.ecommercePurchases; d.adRevenue += r.purchaseRevenue;
    if (/instagram|facebook|^fb$|^ig$|meta/i.test(r.sessionSource || "")) {
      d.meta.orders += r.ecommercePurchases; d.meta.revenue += r.purchaseRevenue;
      const post = String(r.sessionManualAdContent || "");
      if (/^\d{5,}$/.test(post)) { const p = (byPost[post] = byPost[post] || { orders: 0, revenue: 0 }); p.orders += r.ecommercePurchases; p.revenue += r.purchaseRevenue; }
    }
  });
  Object.values(days).forEach((d) => { ["revenue", "adRevenue"].forEach((k) => { d[k] = r2(d[k]); }); d.meta.revenue = r2(d.meta.revenue); });
  Object.values(byPost).forEach((p) => { p.revenue = r2(p.revenue); });
  return { days, byPost };
}
/** Site sales with a post id over the last `days` days (for each boosted post's return). */
async function siteByPost(days) {
  const s = await siteDays(addDays(dayKey(), -(days - 1)));
  return s.byPost;
}

/* ---------- each sale and where it came from (orders.ref, saved at checkout from assets/store.js) ---------- */
const SALE = new Set(["paid", "in_production", "shipped", "delivered", "refunded", "partially_refunded"]);
const PAID_MEDIUM = /^(paid|cpc|ppc|paidsocial|paid_social|ads?)$/i;
/** Pure: what brought an order. kind: ad | social | search | email | site | direct; channel: meta | google | tiktok | etsy | other. */
function originOf(ref) {
  const r = ref || {}, src = String(r.source || "").toLowerCase(), med = String(r.medium || "").toLowerCase();
  const channel = /instagram|facebook|^fb$|^ig$|meta|messenger/.test(src) ? "meta" : /google|gclid/.test(src) ? "google" : /tiktok/.test(src) ? "tiktok"
    : /etsy/.test(src) ? "etsy" : /pinterest/.test(src) ? "pinterest" : src ? "other" : "";
  if (!src && !med) return { kind: "direct", channel: "" };
  if (PAID_MEDIUM.test(med)) return { kind: "ad", channel: channel || "other", post: /^\d{5,}$/.test(String(r.content || "")) ? String(r.content) : "", campaign: r.campaign || "", source: src };
  if (/mail/.test(med) || /mail|newsletter|resend/.test(src)) return { kind: "email", channel: "email", source: src };
  if (/google|bing|duckduckgo|yahoo|search/.test(src) && !/ads/.test(src)) return { kind: "search", channel: channel || "other", source: src };
  if (channel === "meta" || channel === "tiktok" || channel === "pinterest" || med === "social") return { kind: "social", channel, source: src };
  return { kind: "site", channel: channel || "other", source: src };
}
const orderTotal = (o) => r2(num(o.pricing && o.pricing.total) - num(o.pricing && o.pricing.tax));
const orderDay = (o) => dayKey(Date.parse(o.paidAt || o.createdAt || 0) || 0);
/** The site's sales since `since` (YYYY-MM-DD): per day (from the orders themselves) and each one with its origin. */
async function orderSales(since) {
  const q = await db().collection("orders").where("createdAt", ">=", new Date(dayStartSec(addDays(since, -1)) * 1000).toISOString()).get();
  const days = {}, byPost = {}, list = [];
  q.docs.forEach((d) => {
    const o = d.data();
    if (!SALE.has(o.status)) return;
    const k = orderDay(o);
    if (k < since) return;
    const total = orderTotal(o), org = originOf(o.ref);
    list.push({ id: d.id, number: o.number || "", day: k, at: o.paidAt || o.createdAt, total, origin: org, ref: o.ref || null, source: o.source || "site" });
    if (org.kind !== "ad") return;
    const x = (days[k] = days[k] || { adOrders: 0, adRevenue: 0, meta: { orders: 0, revenue: 0 } });
    x.adOrders += 1; x.adRevenue = r2(x.adRevenue + total);
    if (org.channel === "meta") { x.meta.orders += 1; x.meta.revenue = r2(x.meta.revenue + total); }
    if (org.post) { const p = (byPost[org.post] = byPost[org.post] || { orders: 0, revenue: 0 }); p.orders += 1; p.revenue = r2(p.revenue + total); }
  });
  return { days, byPost, list: list.sort((a, b) => String(b.at).localeCompare(String(a.at))) };
}

/* ---------- the log, proposals and notifications ---------- */
async function log(channel, kind, pt, en, extra) {
  await db().collection("adsLog").add({ at: nowIso(), channel, kind, pt, en: en || pt, ...(extra || {}) });
}
async function notify(text, tag) {
  try { await require("./push").notifyAdmins("admin_ads", { text, tag }); } catch (e) { console.warn("[ads] push", e && e.message); }
}

/* ---------- the robot ---------- */
/** The calendar (rules.holiday). With a small monthly cap, spreading it evenly means a dollar or two a day that never
   gets going, so the month's money is split by weight: more on the days people buy, nothing when a sale can't arrive.
     Nov 24–25 (Thanksgiving week) 1.5 · Thanksgiving 1 · Black Friday 4 (the shop's best offer) · Nov 28–29 2 ·
     Cyber Monday 3 · Dec 1 1.5 · Dec 2–11 2 (last weeks to buy for Christmas) · Dec 12–14 3 (last weekend) ·
     Dec 15–31 0 (the post office can't deliver by Christmas) · any other day 1.
   The ad set is never paused between weights (no relearning), only from Dec 15 to the new year. */
function season(day) {
  const md = String(day).slice(5);
  if (md === "11-27") return { factor: 4, why: "peak" };
  if (md === "11-30") return { factor: 3, why: "peak" };
  if (md === "11-28" || md === "11-29") return { factor: 2, why: "peak" };
  if (md === "11-24" || md === "11-25" || md === "12-01") return { factor: 1.5, why: "peak" };
  if (md === "11-26") return { factor: 1, why: "peak" };
  if (md >= "12-02" && md <= "12-11") return { factor: 2, why: "lastcall" };
  if (md >= "12-12" && md <= "12-14") return { factor: 3, why: "lastcall" };
  if (md >= "12-15" && md <= "12-31") return { factor: 0, why: "shipping" };
  return { factor: 1, why: "" };
}
/** Extra money the owners approved above the monthly cap for a stretch of days (Thiago, Nov 20 2026: $40 more for
   Black Friday through the Christmas shipping deadline). It is split over the stretch by the calendar's weights, so
   each month gets its part and each day inside it may spend its share on top of the usual. Ends on its own. */
// Dec 5 2026, Thiago: "baixa para $60, não posso gastar mais": the extra ends with November (`until`); the days after it
// keep their weight in the split, so November's part stays what it was and December gets nothing extra.
const EXTRAS = [{ from: "2026-11-27", to: "2026-12-14", until: "2026-11-30", amount: 40, by: "Thiago", at: "2026-11-20" }];
function weightOf(cfg, day) { return cfg.rules.holiday === false ? 1 : season(day).factor; }
function extraWeights(cfg, x) {
  const out = [];
  for (let d = x.from; d <= x.to; d = addDays(d, 1)) out.push([d, weightOf(cfg, d)]);
  return out;
}
/** The extra on top of the cap for a month (or one day when `day` is given). */
function extraOf(cfg, month, day) {
  let t = 0;
  EXTRAS.forEach((x) => {
    const ws = extraWeights(cfg, x), sum = ws.reduce((a, [, w]) => a + w, 0);
    if (!sum) return;
    ws.forEach(([d, w]) => { if (x.until && d > x.until) return; if (day ? d === day : monthOf(d) === month) t += (x.amount * w) / sum; });
  });
  return r2(t);
}
/** The month's cap with the approved extra. */
function capOf(cfg, month) { return cfg.monthCap > 0 ? r2(cfg.monthCap + extraOf(cfg, month)) : 0; }
/** How much Meta may spend today: the month's money left (after the other channels' days) split over the days left by
   their weight, at least Meta's $1 on a day with weight, never more than the usual daily budget times today's weight,
   and never past the cap. */
function dailyAllowed(cfg, totals, today) {
  const m0 = cfg.channels.meta;
  if (!m0.on || (m0.until && today > m0.until) || (m0.from && today < m0.from)) return 0;
  const month = monthOf(today), last = daysInMonth(month);
  const left = last - dayOfMonth(today) + 1;
  // TikTok keeps what's left of its month (its runs are logged ahead); the others keep their daily for the days left
  // a channel with a last day (`until`) keeps its daily only up to that day
  const end = addDays(today, left - 1);
  const daysOf = (c) => {
    const a = c.from && c.from > today ? c.from : today, b = c.until && c.until < end ? c.until : end;
    return b < a ? 0 : Math.round((Date.parse(`${b}T12:00:00Z`) - Date.parse(`${a}T12:00:00Z`)) / DAY) + 1;
  };
  const others = CHANNELS.filter((k) => k !== "meta" && cfg.channels[k].on).reduce((t, k) => t + (k === "tiktok"
    ? Math.max(0, cfg.channels.tiktok.daily * last - num(totals.spend && totals.spend.tiktok)) : cfg.channels[k].daily * daysOf(cfg.channels[k])), 0);
  const room = Math.max(0, capOf(cfg, month) - totals.total - others);
  const w = (d) => weightOf(cfg, d);
  const f = w(today);
  if (!f || room < MIN_DAILY.meta) return 0;
  let sum = 0;
  for (let i = 0; i < left; i++) sum += w(addDays(today, i));
  const share = Math.max(MIN_DAILY.meta, (room * f) / sum);
  return r2(Math.max(0, Math.min(cfg.channels.meta.daily * f + extraOf(cfg, month, today), share, room)));
}

/**
 * Pure: what to do today. Nothing here talks to Meta.
 *   boosts:   [{id, type, owner, spend, clicks, impressions, frequency, carts, revenue}] the active ones
 *   allowed:  today's budget for the shared ad set (all boosted posts share it)
 *   posts:    candidates, best first (Reels first; without the boosted, "never" and less-than-a-day-old ones)
 *   auto:     the robot chooses (else only the owners do; the robot only warns)
 *   nextReel: the new Reel the owners asked to boost as soon as it is out (goes first, whatever its age)
 * Returns { budget, pause: [{id, why}], warn: [{id, why}], start: [{id, next}] }.
 */
function plan({ boosts, allowed, posts, rules, capReached, auto, nextReel, now = Date.now() }) {
  const out = { budget: 0, pause: [], warn: [], start: [] };
  if (!capReached && allowed >= 1) out.budget = r2(allowed);
  let active = boosts.filter((b) => {
    if (!b.never) return true;
    out.pause.push({ id: b.id, why: "never" });   // the owners said never (e.g. it doesn't show the magnets)
    return false;
  });
  // spent enough to know and nobody even put it in the cart (or bought); or the same people saw it 4+ times
  active = active.filter((b) => {
    const why = b.spend >= rules.stopAfter && !(b.revenue > 0) && !(b.carts > 0) ? "no-sales"
      : b.frequency > 4 && b.impressions >= 500 ? "tired" : "";
    if (!why) return true;
    if (b.owner || !auto) { out.warn.push({ id: b.id, why }); return true; }
    out.pause.push({ id: b.id, why });
    return false;
  });
  if (!out.budget) return out;           // the cap or the calendar: the ad set rests, nothing new starts
  // rotation (3 Dec 2026, the owners' rule: a little of everything, in turns, never all the money on one post):
  // the post longest on the air past rotateDays (twice that if it sold) gives its place, one a day, so they change
  // in turns. Owners' choices rotate too.
  const rot = num(rules.rotateDays) * DAY;
  if (rot && auto && posts.length) {
    const due = active.filter((b) => b.startedAt && now - Date.parse(b.startedAt) >= (b.revenue > 0 ? 2 : 1) * rot)
      .sort((x, y) => Date.parse(x.startedAt) - Date.parse(y.startedAt))[0];
    if (due) { out.pause.push({ id: due.id, why: "rotate" }); active = active.filter((b) => b !== due); }
  }
  // the next ones: a subject that isn't on the air yet first (photo magnets, Christmas, collections, businesses...)
  // the post's main subject ("home" only when it's about nothing else: almost every caption says "fridge")
  const subject = (c) => { const t = themesOf(c); return t.find((x) => x !== "home") || t[0]; };
  const onAir = new Set(active.map((b) => subject(b.caption)));
  const rest = posts.slice(), queue = [];
  if (nextReel) queue.push({ ...nextReel, next: true });
  while (rest.length) {
    let i = rest.findIndex((p) => p.id !== (nextReel && nextReel.id) && !onAir.has(subject(p.caption)));
    if (i < 0) i = rest.findIndex((p) => p.id !== (nextReel && nextReel.id));
    if (i < 0) break;
    const p = rest.splice(i, 1)[0];
    onAir.add(subject(p.caption));
    queue.push(p);
  }
  // buyers of many (4 Dec 2026, the owners: "put it to businesses too"): while one of their posts is fresh, one of them
  // is always on the air, so the audience has business owners, couples and planners too. It goes first, and when there
  // is no room it takes the place of the post longest on the air that sold nothing.
  const BULK = ["business", "wedding", "graduation", "party"];
  const isBulk = (c) => themesOf(c).some((t) => BULK.includes(t));
  if (auto && rules.bulkSlot !== false && !active.some((b) => isBulk(b.caption))) {
    const i = queue.findIndex((p) => !p.next && isBulk(p.caption));
    if (i >= 0) {
      const p = queue.splice(i, 1)[0];
      if (active.length >= rules.maxPosts) {
        const out1 = active.filter((b) => !b.owner && !(b.revenue > 0)).sort((x, y) => Date.parse(x.startedAt || 0) - Date.parse(y.startedAt || 0))[0];
        if (out1) { out.pause.push({ id: out1.id, why: "bulk" }); active = active.filter((b) => b !== out1); }
      }
      if (active.length < rules.maxPosts) queue.splice(nextReel ? 1 : 0, 0, p);
    }
  }
  let count = active.length;
  for (const p of queue) {
    if (!auto && !p.next) break;
    if (count >= rules.maxPosts) {
      // a Reel waiting (or the one they asked for) takes the place of a photo, or of the weakest, that sold nothing
      const swap = p.next || p.type === "reel";
      const out1 = swap && active.filter((b) => !b.owner && !(b.revenue > 0) && (p.next || b.type !== "reel") && !(rules.bulkSlot !== false && isBulk(b.caption)))
        .sort((x, y) => (x.carts || 0) - (y.carts || 0) || x.clicks - y.clicks)[0];
      if (!out1) break;
      out.pause.push({ id: out1.id, why: p.next ? "room" : "reel" });
      active = active.filter((b) => b !== out1);
      count -= 1;
    }
    out.start.push({ id: p.id, next: !!p.next, ...(p.resume ? { resume: true } : {}) });
    count += 1;
  }
  return out;
}

/** Month to date: spend per channel (meta, etsy, logged by hand) and sales from ads. */
function monthTotals(daily, manual, month) {
  const t = { spend: { meta: 0, etsy: 0, google: 0, tiktok: 0, amazon: 0 }, total: 0, sales: { site: 0, siteOrders: 0, ads: 0, adOrders: 0, meta: 0, metaOrders: 0, etsy: 0, etsyOrders: 0 } };
  Object.entries(daily).forEach(([day, d]) => {
    if (monthOf(day) !== month) return;
    t.spend.meta += num(d.meta && d.meta.spend);
    t.spend.etsy += num(d.etsy && d.etsy.spend);
    t.sales.site += num(d.site && d.site.revenue); t.sales.siteOrders += num(d.site && d.site.orders);
    t.sales.ads += num(d.site && d.site.adRevenue); t.sales.adOrders += num(d.site && d.site.adOrders);
    t.sales.meta += num(d.site && d.site.meta && d.site.meta.revenue); t.sales.metaOrders += num(d.site && d.site.meta && d.site.meta.orders);
    t.sales.etsy += num(d.etsy && d.etsy.revenue); t.sales.etsyOrders += num(d.etsy && d.etsy.orders);
  });
  manual.forEach((m) => { if (monthOf(m.date) === month && t.spend[m.channel] != null) t.spend[m.channel] += num(m.amount); });
  Object.keys(t.spend).forEach((k) => { t.spend[k] = r2(t.spend[k]); });
  Object.keys(t.sales).forEach((k) => { t.sales[k] = r2(t.sales[k]); });
  t.total = r2(Object.values(t.spend).reduce((a, b) => a + b, 0));
  return t;
}
/** Etsy advice from the month so far (Etsy Ads can only be changed in Etsy's own app). */
function etsyAdvice(cfg, t, today = dayKey()) {
  const c = cfg.channels.etsy, spend = t.spend.etsy, sales = t.sales.etsy;
  const until = c.until ? new Date(`${c.until}T12:00:00Z`).toLocaleDateString("pt-BR", { day: "numeric", month: "numeric", timeZone: "UTC" }) : "";
  const untilEn = c.until ? new Date(`${c.until}T12:00:00Z`).toLocaleDateString("en-US", { day: "numeric", month: "short", timeZone: "UTC" }) : "";
  if (c.on && c.until && today > c.until) return { kind: "stop", pt: `O plano do Etsy Ads ia até ${until}. Pause no app do Etsy (Shop Manager › Marketing › Etsy Ads), para não passar do teto.`, en: `The Etsy Ads plan ran until ${untilEn}. Pause it in the Etsy app (Shop Manager › Marketing › Etsy Ads) so it stays within the cap.` };
  if (!c.on) return spend > 0 ? { kind: "off", pt: "Etsy Ads está desligado aqui, mas o Etsy ainda está cobrando anúncios. Desligue no app do Etsy.", en: "Etsy Ads is off here, but Etsy is still charging for ads. Turn it off in the Etsy app." } : { kind: "idle" };
  if (spend >= cfg.rules.stopAfter && sales <= 0) return { kind: "stop", pt: `O Etsy Ads gastou ${money(spend)} este mês e nenhuma venda no Etsy. Pause no app do Etsy ou baixe para $1 por dia.`, en: `Etsy Ads spent ${money(spend)} this month and there were no Etsy sales. Pause it in the Etsy app or lower it to $1 a day.` };
  if (spend >= 5 && sales / spend >= cfg.rules.growRoas) return { kind: "raise", pt: `O Etsy vendeu ${money(sales)} com ${money(spend)} de anúncio. Vale subir o Etsy Ads em $1 por dia, se couber no teto.`, en: `Etsy sold ${money(sales)} on ${money(spend)} of ads. Worth raising Etsy Ads by $1 a day if it fits the cap.` };
  if (c.until) return { kind: "ok", pt: `Deixe o Etsy Ads em ${money(c.daily)} por dia até ${until} e pause no app do Etsy depois disso.`, en: `Keep Etsy Ads at ${money(c.daily)} a day until ${untilEn}, then pause it in the Etsy app.` };
  return { kind: "ok", pt: `Deixe o Etsy Ads em ${money(c.daily)} por dia no app do Etsy.`, en: `Keep Etsy Ads at ${money(c.daily)} a day in the Etsy app.` };
}
const money = (n) => `$${(Number(n) || 0).toFixed(2)}`;

/** Pure: TikTok's month. budget = daily x days of the month; left = what's left of it and of the cap; runs of $3 a day. */
function tiktokPlan(cfg, t, today) {
  const c = cfg.channels.tiktok, month = monthOf(today);
  const budget = c.on ? r2(c.daily * daysInMonth(month)) : 0, spent = r2(num(t.spend && t.spend.tiktok));
  const cap = capOf(cfg, month);
  const left = r2(Math.max(0, Math.min(budget - spent, cap > 0 ? cap - num(t.total) : 0)));
  const out = { budget, spent, left, min: PROMOTE_MIN, days: 0 };
  if (!c.on) return { ...out, kind: "idle" };
  if (cfg.rules.holiday !== false && season(today).why === "shipping") return { ...out, kind: "rest",
    pt: "De 15/dez em diante os Correios não entregam antes do Natal: o Promote descansa até janeiro.", en: "From Dec 15 the post office can't deliver by Christmas: Promote rests until January." };
  const can = Math.min(7, Math.floor((left + 0.001) / PROMOTE_MIN));
  if (can < 1) return { ...out, kind: "used", pt: "O dinheiro do TikTok deste mês já foi usado. Volta no dia 1º.", en: "TikTok's money for this month is used. It comes back on the 1st." };
  const days = Math.min(3, can);
  return { ...out, kind: "go", days,
    pt: `Sobram ${money(left)} para o TikTok este mês: dá para ${can} dia${can === 1 ? "" : "s"} de Promote a $3. Próxima rodada: ${days} dia${days === 1 ? "" : "s"} (${money(days * PROMOTE_MIN)}) no vídeo com mais visualizações e o produto marcado. Depois toque em "Iniciei um Promote".`,
    en: `${money(left)} left for TikTok this month: room for ${can} day${can === 1 ? "" : "s"} of Promote at $3. Next run: ${days} day${days === 1 ? "" : "s"} (${money(days * PROMOTE_MIN)}) on the video with the most views and the product tagged. Then tap "I started a Promote".` };
}

/** Reads every channel, saves the days and the Reports cost, then lets the robot act. Never throws: errors go in the log. */
async function run({ by = "robot", onlyNext = false } = {}) {
  const cfg = await config();
  const auth = (await read("auth")) || {};
  const meta = auth.meta || null;
  const state = (await read("state")) || {};
  state.boosts = state.boosts || {};
  state.never = state.never || {};
  const today = dayKey(), month = monthOf(today);
  const since = [`${month}-01`, addDays(today, -3)].sort()[0];
  const errors = {};
  const days = {};
  const put = (k, part, v) => { days[k] = days[k] || {}; days[k][part] = v; };

  if (meta) {
    try { Object.entries(await metaDays(meta, since, today)).forEach(([k, v]) => put(k, "meta", v)); } catch (e) { errors.meta = e.message; }
  }
  try {
    const e = await etsyDays(since);
    if (e) Object.entries(e).forEach(([k, v]) => put(k, "etsy", v));
  } catch (e) { errors.etsy = e.message; }
  let byPost = {};
  try {
    const s = await siteDays(since);
    Object.entries(s.days).forEach(([k, v]) => put(k, "site", v));
    byPost = await siteByPost(cfg.rules.postDays);
  } catch (e) { errors.site = e.message; }
  // the orders themselves say which ad brought them: they win over Google Analytics when they count more
  try {
    const os = await orderSales(addDays(dayKey(), -(cfg.rules.postDays - 1)));
    Object.entries(os.days).forEach(([k, v]) => {
      if (k < since) return;
      const s0 = (days[k] && days[k].site) || { orders: 0, revenue: 0, adOrders: 0, adRevenue: 0, meta: { orders: 0, revenue: 0 } };
      const m0 = s0.meta || { orders: 0, revenue: 0 };
      put(k, "site", { ...s0, adOrders: Math.max(num(s0.adOrders), v.adOrders), adRevenue: Math.max(num(s0.adRevenue), v.adRevenue),
        meta: { orders: Math.max(num(m0.orders), v.meta.orders), revenue: Math.max(num(m0.revenue), v.meta.revenue) } });
    });
    Object.entries(os.byPost).forEach(([id, v]) => { const g = byPost[id] || { orders: 0, revenue: 0 }; byPost[id] = { orders: Math.max(g.orders, v.orders), revenue: Math.max(g.revenue, v.revenue) }; });
  } catch (e) { errors.orders = e.message; }

  // save the days (only the parts that were read, so a failed read keeps yesterday's numbers)
  const batchDays = Object.keys(days).sort();
  for (const k of batchDays) await db().collection("adsDaily").doc(k).set({ ...days[k], at: nowIso() }, { merge: true });

  // everything since the 1st, as saved
  const saved = {};
  (await db().collection("adsDaily").get()).docs.forEach((d) => { if (monthOf(d.id) === month) saved[d.id] = d.data(); });
  for (const k of batchDays) if (monthOf(k) === month) saved[k] = { ...(saved[k] || {}), ...days[k] };
  const manual = (await db().collection("adsManual").get()).docs.map((d) => ({ id: d.id, ...d.data() }));
  // Meta's last day passed (Dec 29 2026, Thiago: the ads stop on Jan 1): the channel goes off like with the switch on the
  // Ads page, so turning it on again there just works. The boosted posts and the ad set are paused below (allowed = 0)
  let metaEnded = false;
  if (cfg.channels.meta.on && cfg.channels.meta.until && today > cfg.channels.meta.until) {
    cfg.channels.meta.on = false; delete cfg.channels.meta.until; metaEnded = true;
    await doc("config").set(cfg);
  }
  const totals = monthTotals(saved, manual, month);
  await syncReports(manual);

  // the robot (Instagram/Facebook); Etsy only gets advice
  const cap = capOf(cfg, month);
  const capReached = cap > 0 ? totals.total >= cap - 0.01 : true;
  const allowed = dailyAllowed(cfg, totals, today);
  const did = [];
  if (meta && meta.igUserId && meta.pageId) {
    try {
      const activeIds = Object.keys(state.boosts).filter((id) => state.boosts[id].status === "active");
      const boosts = [];
      for (const id of activeIds) {
        const b = state.boosts[id];
        let st = { spend: num(b.spend), clicks: num(b.clicks), impressions: num(b.impressions), frequency: num(b.frequency), carts: num(b.carts) };
        try { st = await metaAdStats(meta, b); } catch (e) { errors.meta = errors.meta || e.message; }
        Object.assign(b, st, { revenue: num(byPost[id] && byPost[id].revenue), orders: num(byPost[id] && byPost[id].orders) });
        boosts.push({ id, spend: st.spend, clicks: st.clicks, impressions: num(st.impressions), frequency: num(st.frequency), carts: num(st.carts),
          revenue: b.revenue, owner: !!b.by && b.by !== "robot", type: b.type || "", startedAt: b.startedAt || "", caption: b.caption || "", never: !!state.never[id] });
      }
      let posts = [];
      try { posts = await recentPosts(meta, cfg.rules); } catch (e) { errors.meta = errors.meta || e.message; }
      if (posts.length) state.posts = posts.slice(0, 24);
      // never boosted first (best first), then the ones that had their turn and rested REST days (longest resting first);
      // never a post whose date passed (a sale, a holiday) or that doesn't show the magnets (the owners' "never")
      const fresh = posts.filter((p) => p.eligible && !state.never[p.id] && !state.boosts[p.id] && Date.now() - Date.parse(p.at || 0) >= MIN_AGE && !stalePost(p));
      const again = posts.filter((p) => { const b = state.boosts[p.id]; return p.eligible && !state.never[p.id] && b && b.status === "paused" && (b.why === "rotate" || b.why === "bulk") && b.shared
        && Date.now() - Date.parse(b.pausedAt || 0) >= REST && !stalePost(p); })
        .sort((x, y) => Date.parse(state.boosts[x.id].pausedAt) - Date.parse(state.boosts[y.id].pausedAt)).map((p) => ({ ...p, resume: true }));
      const candidates = fresh.concat(again);
      boosts.forEach((b) => { const p = posts.find((x) => x.id === b.id); b.type = (p && p.type) || b.type; });
      // the new Reel the owners asked for, once it is out
      const nr = state.nextReel ? posts.find((p) => p.type === "reel" && p.eligible !== false && !state.boosts[p.id] && !state.never[p.id]
        && Date.parse(p.at || 0) >= Date.parse(state.nextReel.after)) : null;
      // the run the new Reel starts boosts only the Reel; filling the rest waits for the morning
      const P = plan({ boosts, allowed, posts: candidates, rules: cfg.rules, capReached, auto: cfg.auto && !onlyNext, nextReel: nr || null });
      for (const p of P.pause) {
        const b = state.boosts[p.id];
        try {
          await setStatus(meta, b, "PAUSED");
          b.status = p.why === "no-sales" || p.why === "never" ? "stopped" : "paused"; b.why = p.why; b.pausedAt = nowIso();
          const pt = p.why === "no-sales" ? `Pausei o post ${short(b)}: gastou ${money(b.spend)} e ninguém pôs no carrinho.`
            : p.why === "tired" ? `Pausei o post ${short(b)}: as mesmas pessoas já viram mais de 4 vezes.`
            : p.why === "reel" ? `Pausei o post ${short(b)} para passar o lugar para um Reel (Reels alcançam mais gente por menos).`
            : p.why === "rotate" ? `Rodízio: o post ${short(b)} ficou ${num(cfg.rules.rotateDays)} dias no ar e deu a vez a outro. Ele volta mais tarde.`
            : p.why === "never" ? `Tirei o post ${short(b)} dos anúncios: vocês pediram para nunca impulsionar.`
            : p.why === "bulk" ? `Rodízio: o post ${short(b)} deu a vez a um post para empresas, casamentos ou festas, para o anúncio chegar a esse público também. Ele volta mais tarde.`
            : `Pausei o post ${short(b)} para abrir lugar para o Reel novo.`;
          const en = p.why === "no-sales" ? `Paused post ${short(b)}: spent ${money(b.spend)} and nobody added to cart.`
            : p.why === "tired" ? `Paused post ${short(b)}: the same people saw it more than 4 times.`
            : p.why === "reel" ? `Paused post ${short(b)} to give its place to a Reel.`
            : p.why === "rotate" ? `Rotation: post ${short(b)} was on for ${num(cfg.rules.rotateDays)} days and gave its turn to another. It comes back later.`
            : p.why === "never" ? `Took post ${short(b)} out of the ads: you asked never to boost it.`
            : p.why === "bulk" ? `Rotation: post ${short(b)} gave its turn to a post for businesses, weddings or parties, so the ads reach them too. It comes back later.`
            : `Paused post ${short(b)} to make room for the new Reel.`;
          await log("meta", "pause", pt, en, { post: p.id }); did.push(pt);
        } catch (e) { errors.meta = e.message; await log("meta", "error", `Não consegui pausar o post ${short(b)}: ${e.message}`, `Couldn't pause post ${short(b)}: ${e.message}`); }
      }
      // what the owners chose stays; the robot only says it once
      for (const w of P.warn) {
        const b = state.boosts[w.id];
        b.warn = w.why;
        if ((b.warned || {})[w.why]) continue;
        b.warned = { ...(b.warned || {}), [w.why]: nowIso() };
        const pt = w.why === "no-sales" ? `O post ${short(b)} gastou ${money(b.spend)} e ninguém pôs no carrinho. Vale trocar por outro.`
          : `O post ${short(b)} está cansando: as mesmas pessoas já viram mais de 4 vezes. Vale trocar por outro.`;
        await log("meta", "warn", pt, w.why === "no-sales" ? `Post ${short(b)} spent ${money(b.spend)} and nobody added to cart. Worth swapping.` : `Post ${short(b)} is getting tired. Worth swapping.`, { post: w.id });
        did.push(pt);
      }
      // a new ad set starts with the groups of everything it gets today (no second change the same morning)
      state.planThemes = [...new Set([...boostedThemes(state), ...P.start.flatMap((x) => themesOf(((x.next ? nr : candidates.find((p) => p.id === x.id)) || {}).caption))])].sort();
      for (const s of P.start) {
        const post = s.next ? nr : candidates.find((p) => p.id === s.id);
        if (s.resume) {
          // its turn again: the same ad, back on
          const b = state.boosts[post.id];
          try {
            await setStatus(meta, b, "ACTIVE");
            Object.assign(b, { status: "active", why: "", startedAt: nowIso(), by: "robot", turns: num(b.turns) + 1 });
            const pt = `Rodízio: o post ${short(b)} voltou para os anúncios.`;
            await log("meta", "start", pt, `Rotation: post ${short(b)} is back in the ads.`, { post: post.id }); did.push(pt);
          } catch (e) { errors.meta = e.message; }
          continue;
        }
        try {
          const made = await boost(meta, state, post, P.budget || allowed);
          state.boosts[post.id] = { id: post.id, ...made, type: post.type || "", status: "active", startedAt: nowIso(), by: s.next ? (state.nextReel.by || by) : by,
            caption: post.caption, permalink: post.permalink, thumb: post.thumb, spend: 0, clicks: 0, revenue: 0 };
          if (s.next) delete state.nextReel;
          const pt = s.next ? `O Reel novo saiu e comecei a impulsionar: ${short(state.boosts[post.id])}.` : `Comecei a impulsionar o post ${short(state.boosts[post.id])}.`;
          await log("meta", "start", pt, `Started boosting post ${short(state.boosts[post.id])}.`, { post: post.id }); did.push(pt);
        } catch (e) {
          errors.meta = e.message;
          state.failed = { ...(state.failed || {}), [post.id]: { at: nowIso(), error: e.message } };
          await log("meta", "error", `Não consegui impulsionar o post ${short(post)}: ${e.message}`, `Couldn't boost post ${short(post)}: ${e.message}`, { post: post.id });
          break;   // one failure a day is enough to look at; tomorrow tries again
        }
      }
      if (!P.budget) for (const b of Object.values(state.boosts)) {
        if (b.status !== "active" || b.shared) continue;
        try { await setStatus(meta, b, "PAUSED"); b.status = "paused"; b.why = capReached ? "cap" : "season"; b.pausedAt = nowIso(); } catch (e) { errors.meta = e.message; }
      }
      // the audience follows what is boosted: the groups of the boosted posts together
      const th = boostedThemes(state);
      if (state.adsetId && th.length && (state.targetV !== AUDIENCE_V || state.targetKey !== ["gift", ...th].filter((v, i, a) => a.indexOf(v) === i).join(","))) {
        try {
          const T = await audience(meta, state, th);
          await withTargeting(state, T, (t) => graph(meta, "POST", state.adsetId, { targeting: t }));
          state.targetV = AUDIENCE_V; state.targetKey = state.audience.join(",");
        } catch (e) { errors.meta = errors.meta || e.message; }
      }
      delete state.planThemes;
      // one budget for all the boosted posts; nothing boosted (or the cap, or the calendar) = the ad set rests
      const anyActive = Object.values(state.boosts).some((b) => b.status === "active" && b.shared);
      const before = state.adsetStatus;
      try { await setBudget(meta, state, anyActive ? P.budget : 0); } catch (e) { errors.meta = e.message; }
      if (anyActive && before === "ACTIVE" && state.adsetStatus === "PAUSED" && (metaEnded || !capReached)) {
        const why = metaEnded ? "Pausei os anúncios do Instagram e do Facebook, como vocês pediram. Para voltar, é só ligar o canal na página de anúncios." : season(today).why === "shipping" && cfg.rules.holiday !== false
          ? "Os anúncios descansam até o fim do ano: depois de 15/dez os Correios não entregam antes do Natal." : "Os anúncios descansam hoje: não sobra orçamento dentro do teto.";
        await log("meta", "pause", why, "The ads rest for now.", {}); did.push(why);
      }
    } catch (e) { errors.meta = e.message; }
  }

  // asking for more: the ads pay well and the teto will run out before the month ends
  const adSales = r2(totals.sales.ads + totals.sales.etsy), roas = totals.total > 0 ? adSales / totals.total : 0;
  if (cfg.monthCap > 0 && totals.total >= cfg.monthCap * 0.6 && roas >= cfg.rules.growRoas) {
    const pending = (await db().collection("adsProposals").where("status", "==", "pending").get()).docs;
    if (!pending.length) {
      const newCap = Math.ceil((cfg.monthCap * 1.5) / 10) * 10;
      const pt = `Os anúncios estão dando retorno: ${money(adSales)} em vendas com ${money(totals.total)} de gasto. Quer subir o teto do mês de ${money(cfg.monthCap)} para ${money(newCap)}?`;
      await db().collection("adsProposals").add({ at: nowIso(), kind: "cap", from: cfg.monthCap, to: newCap, status: "pending", pt,
        en: `The ads are paying off: ${money(adSales)} in sales on ${money(totals.total)} spent. Raise the monthly cap from ${money(cfg.monthCap)} to ${money(newCap)}?` });
      await notify(pt, "ads-proposal");
    }
  }
  // the teto was reached today: one notice
  if (capReached && cap > 0 && state.capNoticed !== month) {
    state.capNoticed = month;
    const pt = `O teto de anúncios do mês (${money(cap)}) chegou. Os anúncios do Instagram/Facebook foram pausados${cfg.channels.etsy.on ? "; pause o Etsy Ads no app do Etsy" : ""}.`;
    await log("all", "cap", pt, `The month’s ad cap (${money(cap)}) was reached. Instagram/Facebook ads were paused${cfg.channels.etsy.on ? "; pause Etsy Ads in the Etsy app" : ""}.`);
    await notify(pt, "ads-cap");
  }
  const advice = etsyAdvice(cfg, totals, today);
  if (advice.kind !== (state.etsyAdvice && state.etsyAdvice.kind) && ["stop", "raise", "off"].includes(advice.kind)) await notify(advice.pt, "ads-etsy");
  state.etsyAdvice = advice;
  if (did.length) await notify(did.length === 1 ? did[0] : `${did.length} mudanças nos anúncios. Veja em Anúncios.`, "ads-robot");

  state.lastRun = { at: nowIso(), by, errors, allowed, total: totals.total };
  await doc("state").set(state);
  return { totals, errors, did };
}
const short = (b) => {
  const c = String((b && b.caption) || "").replace(/\s+/g, " ").trim();
  return c ? `“${c.length > 32 ? c.slice(0, 31) + "…" : c}”` : (b && b.id ? `#${String(b.id).slice(-5)}` : "");
};

/** Reports: settings/store.adSpendByDay = Meta + Etsy (from adsDaily) + spend logged by hand, the last 400 days. */
async function syncReports(manual) {
  const from = addDays(dayKey(), -400);
  const q = await db().collection("adsDaily").get();
  const byDay = {};
  q.docs.forEach((d) => {
    if (d.id < from) return;
    const x = d.data(), v = num(x.meta && x.meta.spend) + num(x.etsy && x.etsy.spend);
    if (v) byDay[d.id] = r2((byDay[d.id] || 0) + v);
  });
  (manual || []).forEach((m) => { if (m.date >= from) byDay[m.date] = r2((byDay[m.date] || 0) + num(m.amount)); });
  await db().collection("settings").doc("store").set({ adSpendByDay: byDay }, { merge: true });
  // Firestore merge keeps old keys; write the whole map again when days were removed
  const s = (await db().collection("settings").doc("store").get()).data() || {};
  if (Object.keys(s.adSpendByDay || {}).some((k) => !(k in byDay))) await db().collection("settings").doc("store").update({ adSpendByDay: byDay });
  return byDay;
}

/** Every few minutes while the owners wait for a new Reel: once it's out on Instagram, the run boosts it. */
async function boostNextReel() {
  const state = (await read("state")) || {};
  if (!state.nextReel) return { waiting: false };
  const meta = ((await read("auth")) || {}).meta;
  if (!meta || !meta.igUserId) return { waiting: true };
  const cfg = await config();
  const posts = await recentPosts(meta, cfg.rules, { insights: false });   // every 5 minutes: only the list
  const after = Date.parse(state.nextReel.after);
  const out = posts.find((p) => p.type === "reel" && Date.parse(p.at || 0) >= after && !(state.boosts || {})[p.id] && !(state.never || {})[p.id]);
  if (!out) return { waiting: true };
  if (!out.eligible) return { waiting: true, notYet: out.id };
  const r = await run({ by: "robot", onlyNext: true });
  return { waiting: false, boosted: out.id, errors: r.errors };
}

/* ---------- what the page shows ---------- */
async function view() {
  const cfg = await config();
  const auth = (await read("auth")) || {};
  const state = (await read("state")) || {};
  const today = dayKey(), month = monthOf(today);
  const q = await db().collection("adsDaily").get();
  const daily = {};
  q.docs.forEach((d) => { daily[d.id] = d.data(); });
  const manual = (await db().collection("adsManual").get()).docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => String(b.date).localeCompare(String(a.date)));
  const totals = monthTotals(daily, manual, month);
  const logQ = await db().collection("adsLog").get();
  const logs = logQ.docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => String(b.at).localeCompare(String(a.at))).slice(0, 30);
  const props = (await db().collection("adsProposals").get()).docs.map((d) => ({ id: d.id, ...d.data() })).filter((p) => p.status === "pending");
  const last30 = Object.keys(daily).filter((k) => k > addDays(today, -30)).sort().map((k) => {
    const d = daily[k];
    return { day: k, spend: r2(num(d.meta && d.meta.spend) + num(d.etsy && d.etsy.spend)), sales: r2(num(d.site && d.site.adRevenue) + num(d.etsy && d.etsy.revenue)) };
  });
  const boosts = Object.values(state.boosts || {}).sort((a, b) => String(b.startedAt).localeCompare(String(a.startedAt)));
  let sales = [];
  const tiktokSales = { orders: 0, revenue: 0 };
  try {
    const caps = {}; (state.posts || []).forEach((p) => { caps[p.id] = p.caption; }); Object.values(state.boosts || {}).forEach((b) => { caps[b.id] = caps[b.id] || b.caption; });
    const list = (await orderSales(`${month}-01`)).list;
    list.filter((x) => x.source === "tiktok").forEach((x) => { tiktokSales.orders += 1; tiktokSales.revenue = r2(tiktokSales.revenue + x.total); });
    sales = list.slice(0, 60).map((x) => ({ ...x, post: x.origin.post ? { id: x.origin.post, caption: caps[x.origin.post] || "" } : null }));
  } catch (e) { sales = []; }
  let etsyConnected = false;
  try { const a = await require("./etsy")._internal.readAuth(); etsyConnected = !!(a && a.shopId); } catch (e) { etsyConnected = false; }
  return {
    config: cfg, cap: capOf(cfg, month), extra: extraOf(cfg, month), planned: plannedDaily(cfg, today), plannedLeft: plannedLeft(cfg, today), month, today, daysInMonth: daysInMonth(month), dayOfMonth: dayOfMonth(today),
    totals, meta: metaPublic(auth.meta), etsy: { connected: etsyConnected, advice: state.etsyAdvice || etsyAdvice(cfg, totals) },
    tiktok: { ...tiktokPlan(cfg, totals, today), sales: tiktokSales },
    boosts, posts: (state.posts || []).map((p) => ({ ...p, never: !!(state.never || {})[p.id], boosted: !!(state.boosts || {})[p.id] })),
    nextReel: state.nextReel || null, pixel: !!(auth.meta && auth.meta.pixelId),
    audience: (state.audience || []).map((k) => THEMES[k] && THEMES[k].pt).filter(Boolean),
    season: cfg.rules.holiday === false ? "" : season(today).why, allowed: dailyAllowed(cfg, totals, today),
    shared: state.adsetId ? { daily: num(state.adsetDaily), status: state.adsetStatus || "" } : null,
    lastRun: state.lastRun || null, log: logs, proposals: props, manual: manual.slice(0, 30), last30, minDaily: MIN_DAILY, sales,
  };
}

/* ---------- adminAds({action, ...}) ---------- */
async function adminAds(data, auth) {
  U.requireAdmin(auth);
  data = data || {};
  switch (data.action) {
    case "view":
    case undefined:
      return view();
    case "save": {
      const before = await config();
      const next = cleanConfig({ ...before, ...(data.config || {}), channels: { ...before.channels, ...((data.config || {}).channels || {}) }, rules: { ...before.rules, ...((data.config || {}).rules || {}) } });
      CHANNELS.forEach((k) => {
        const c = next.channels[k];
        if (c.on && c.daily < MIN_DAILY[k]) fail("invalid-argument", k === "tiktok" ? "TikTok needs at least $1 a day on average ($30 a month)." : `The least a day is ${money(MIN_DAILY[k])}.`);
      });
      if (next.monthCap !== before.monthCap) { next.capAt = nowIso(); next.capBy = U.who(auth); }
      await doc("config").set(next);
      if (next.monthCap !== before.monthCap) await log("all", "cap", `Teto do mês aprovado: ${money(next.monthCap)} (antes ${money(before.monthCap)}).`, `Monthly cap approved: ${money(next.monthCap)} (was ${money(before.monthCap)}).`, { by: U.who(auth) });
      return view();
    }
    case "approve":
    case "decline": {
      const id = U.text(data.id, 80, { required: true });
      const ref = db().collection("adsProposals").doc(id);
      const p = (await ref.get()).data();
      if (!p || p.status !== "pending") fail("failed-precondition", "This proposal was already answered.");
      await ref.set({ status: data.action === "approve" ? "approved" : "declined", answeredAt: nowIso(), by: U.who(auth) }, { merge: true });
      if (data.action === "approve" && p.kind === "cap") {
        const cfg = await config();
        await doc("config").set({ ...cfg, monthCap: r2(p.to), capAt: nowIso(), capBy: U.who(auth) });
        await log("all", "cap", `Teto do mês aprovado: ${money(p.to)} (antes ${money(cfg.monthCap)}).`, `Monthly cap approved: ${money(p.to)} (was ${money(cfg.monthCap)}).`, { by: U.who(auth) });
      }
      return view();
    }
    case "connectMeta":
      await connectMeta(data, auth);
      return view();
    case "disconnectMeta": {
      const a = (await read("auth")) || {};
      delete a.meta;
      await doc("auth").set(a);
      await log("meta", "connect", "Meta desconectado do app (os anúncios que já estavam rodando continuam no Meta).", "Meta disconnected (ads already running keep running in Meta).");
      return view();
    }
    case "run": {
      await U.rateLimit("adsRun", auth.uid, 6, 3600);
      await run({ by: U.who(auth) });
      return view();
    }
    case "post": {
      // the owners decide about one post: boost now, pause, never boost, or let the robot choose again
      const id = U.text(data.id, 40, { required: true }).replace(/\D/g, "");
      const what = U.text(data.what, 10);
      const cfg = await config();
      const meta = ((await read("auth")) || {}).meta;
      const state = (await read("state")) || {};
      state.boosts = state.boosts || {}; state.never = state.never || {};
      const b = state.boosts[id];
      if ((what === "never" || what === "pause" || what === "boost") && !meta) fail("failed-precondition", "Instagram/Facebook isn't connected yet.");
      if (what === "never") {
        state.never[id] = true;
        if (b && b.status === "active") { await setStatus(meta, b, "PAUSED"); b.status = "stopped"; b.why = "owner"; b.pausedAt = nowIso(); }
        await log("meta", "never", `Vocês pediram para nunca impulsionar o post ${short(b || (state.posts || []).find((p) => p.id === id) || { id })}.`, "You asked never to boost this post.", { post: id, by: U.who(auth) });
      }
      else if (what === "allow") { delete state.never[id]; }
      else if (what === "pause") {
        if (!b || b.status !== "active") fail("failed-precondition", "This post isn't being boosted.");
        await setStatus(meta, b, "PAUSED"); b.status = "paused"; b.why = "owner"; b.pausedAt = nowIso();
        await log("meta", "pause", `Post ${short(b)} pausado por vocês.`, `Post ${short(b)} paused by you.`, { post: id, by: U.who(auth) });
      } else if (what === "boost") {
        const v = await view();
        if (v.cap > 0 && v.totals.total >= v.cap - 0.01) fail("failed-precondition", `The monthly cap (${money(cfg.monthCap)}) was reached. Raise the cap first.`);
        // "instead": the one they're swapping out; else, with no room, the weakest the robot chose makes room
        const instead = U.text(data.instead || "", 40).replace(/\D/g, "");
        let out = instead && state.boosts[instead] && state.boosts[instead].status === "active" ? state.boosts[instead] : null;
        const active = Object.values(state.boosts).filter((x) => x.status === "active" && x.id !== id);
        if (!out && active.length >= cfg.rules.maxPosts) {
          out = active.filter((x) => !x.by || x.by === "robot").sort((x, y) => num(x.revenue) - num(y.revenue) || num(x.carts) - num(y.carts) || num(x.clicks) - num(y.clicks))[0];
          if (!out) fail("failed-precondition", `There are already ${cfg.rules.maxPosts} posts boosted. Pause one first.`);
        }
        if (out) {
          await setStatus(meta, out, "PAUSED"); out.status = "paused"; out.why = "owner"; out.pausedAt = nowIso();
          await log("meta", "pause", `Post ${short(out)} pausado para dar lugar a outro escolhido por vocês.`, `Post ${short(out)} paused to make room for one you chose.`, { post: out.id, by: U.who(auth) });
        }
        if (b && b.shared) { await setStatus(meta, b, "ACTIVE"); b.status = "active"; b.why = ""; b.by = U.who(auth); }
        else {
          const post = (state.posts || []).find((p) => p.id === id) || { id };
          if (b && !b.shared) { try { await setStatus(meta, b, "PAUSED"); } catch (e) { /* the old ad set; the new ad replaces it */ } }
          const made = await boost(meta, state, post, dailyAllowed(cfg, v.totals, dayKey()) || cfg.channels.meta.daily);
          state.boosts[id] = { id, ...made, type: post.type || "", status: "active", startedAt: nowIso(), by: U.who(auth), caption: post.caption || "", permalink: post.permalink || "", thumb: post.thumb || "", spend: 0, clicks: 0, revenue: 0 };
        }
        delete state.never[id];
        try { await setBudget(meta, state, dailyAllowed(cfg, v.totals, dayKey())); } catch (e) { /* the morning run sets it again */ }
        await log("meta", "start", `Post ${short(state.boosts[id])} impulsionado por vocês.`, `Post ${short(state.boosts[id])} boosted by you.`, { post: id, by: U.who(auth) });
      } else fail("invalid-argument", "Unknown choice.");
      await doc("state").set(state);
      return view();
    }
    case "nextReel": {
      // boost the next Reel that goes out, as soon as it's out (on: true), or not (on: false)
      const state = (await read("state")) || {};
      if (data.on === false) {
        delete state.nextReel;
        await log("meta", "next", "Cancelado: impulsionar o próximo Reel.", "Cancelled: boost the next Reel.", { by: U.who(auth) });
      } else {
        const after = data.after && !isNaN(Date.parse(data.after)) ? new Date(Date.parse(data.after)).toISOString() : nowIso();
        state.nextReel = { after, by: U.who(auth), at: nowIso() };
        await log("meta", "next", "O próximo Reel que sair vai ser impulsionado assim que sair.", "The next Reel will be boosted as soon as it's out.", { by: U.who(auth) });
      }
      await doc("state").set(state);
      return view();
    }
    case "manual": {
      const channel = CHANNELS.includes(data.channel) ? data.channel : fail("invalid-argument", "Pick a channel.");
      const amount = r2(num(data.amount));
      if (!(amount > 0) || amount > 10000) fail("invalid-argument", "Type how much was spent.");
      const date = /^\d{4}-\d{2}-\d{2}$/.test(String(data.date || "")) ? String(data.date) : dayKey();
      await db().collection("adsManual").add({ channel, amount, date, note: U.text(data.note, 120), at: nowIso(), by: U.who(auth) });
      await syncReports((await db().collection("adsManual").get()).docs.map((d) => d.data()));
      return view();
    }
    case "tiktokPromote": {
      // a Promote they started in the TikTok app: its days are logged ahead, so the cap and Reports count them
      const days = Math.round(num(data.days)), daily = r2(num(data.daily));
      if (!(days >= 1 && days <= 7)) fail("invalid-argument", "Promote runs 1 to 7 days.");
      if (!(daily >= PROMOTE_MIN && daily <= 1000)) fail("invalid-argument", `Promote starts at ${money(PROMOTE_MIN)} a day.`);
      const cfg = await config();
      if (!cfg.channels.tiktok.on) fail("failed-precondition", "TikTok is off here. Turn it on first.");
      const v = await view();
      const total = r2(days * daily);
      if (total > v.tiktok.left + 0.01) fail("failed-precondition", `That is ${money(total)} and only ${money(v.tiktok.left)} is left for TikTok this month.`);
      const start = /^\d{4}-\d{2}-\d{2}$/.test(String(data.date || "")) ? String(data.date) : dayKey();
      const note = U.text(data.note, 100);
      for (let i = 0; i < days; i++) {
        await db().collection("adsManual").add({ channel: "tiktok", amount: daily, date: addDays(start, i), note: `Promote ${i + 1}/${days}${note ? ` · ${note}` : ""}`, at: nowIso(), by: U.who(auth) });
      }
      await syncReports((await db().collection("adsManual").get()).docs.map((d) => d.data()));
      await log("tiktok", "start", `Promote no TikTok: ${days} dia${days === 1 ? "" : "s"} a ${money(daily)} (${money(total)})${note ? ` · ${note}` : ""}.`,
        `TikTok Promote: ${days} day${days === 1 ? "" : "s"} at ${money(daily)} (${money(total)})${note ? ` · ${note}` : ""}.`, { by: U.who(auth) });
      return view();
    }
    case "removeManual": {
      await db().collection("adsManual").doc(U.text(data.id, 80, { required: true })).delete();
      await syncReports((await db().collection("adsManual").get()).docs.map((d) => d.data()));
      return view();
    }
    default:
      fail("invalid-argument", "Unknown action.");
  }
}

module.exports = { adminAds, run, plan, stalePost, season, dailyAllowed, capOf, extraOf, EXTRAS, boostNextReel, originOf, orderSales, monthTotals, etsyAdvice, tiktokPlan, PROMOTE_MIN, cleanConfig, plannedDaily, plannedLeft, dayKey, dayStartSec, addDays, landing, minFromError, DEFAULTS,
  _internal: { graph, version: () => META_VERSION(), audience, themesOf, THEMES, AUDIENCE_V, withTargeting, pageFor, landing, boost, setStatus, recentPosts, metaDays, etsyDays, siteDays, syncReports, setPause: (ms) => { PAUSE_MS = ms; } } };
