"use strict";
/* Amazon watch (8 Dec 2026, Thiago: "esse tipo de coisa eu não tenho como ficar vendo toda hora, você consegue
   controlar isso?"). Every few hours it reads every listing of the shop on Amazon (Listings Items API, search, with
   their issues) and tells the owners on the phone, once, about each NEW problem: a listing Amazon removed or
   blocked (a trademark, intellectual property, a missing detail...). Amazon's own "we are reviewing this listing, up
   to 48 hours" is not a problem. What it saw is kept in amazon/watch, so the same problem is never told twice. */
const { nowIso } = require("./config");
const deps = require("./deps");
const A = () => require("./amazon")._internal;

const PAGE = 20;            // Amazon's most per page
const MAX_PAGES = 200;      // 4,000 listings: far more than the shop has
let pause = (ms) => new Promise((r) => setTimeout(r, ms));

const isReview = (x) => /reviewing this listing|allow up to 48 hours/i.test(String(x && x.message));
/** A listing's problems worth telling: errors and enforcements, never the 48-hour review. Pure. */
function problemsOf(item) {
  return ((item && item.issues) || [])
    .filter((x) => !isReview(x) && (String(x.severity || "").toUpperCase() === "ERROR" || (x.enforcements && (x.enforcements.actions || []).length)))
    .map((x) => ({ code: String(x.code || ""), text: String(x.message || "").replace(/https?:\/\/\S+/g, "").replace(/\s+/g, " ").trim().slice(0, 200) }));
}
/** The reason in Portuguese, short, for the phone. Pure. */
function reasonPt(p) {
  const t = p.text;
  const brand = /\(([^)]{2,40})\)/.exec(t);
  if (/trademark|intellectual property|infring/i.test(t)) return `marca registrada${brand ? ` (${brand[1]})` : ""}`;
  if (/missing|required|invalid/i.test(t)) return "falta ou está errada uma informação";
  if (/restricted|prohibited|not allowed|policy/i.test(t)) return "regra da Amazon";
  return t.slice(0, 80);
}

async function scan({ now = () => Date.now() } = {}) {
  const st = await A().status();
  if (!st.connected) return { skipped: "not connected" };
  const found = {};
  let token = null, pages = 0, items = 0;
  do {
    const r = await A().call("GET", `/listings/2021-08-01/items/${encodeURIComponent(st.sellerId)}`, {
      // only the listings with an error: Amazon's search stops at 1000 results and the shop has more (8 Dec 2026)
      query: { marketplaceIds: A().US, includedData: "summaries,issues", pageSize: PAGE, issueLocale: "en_US", withIssueSeverity: "ERROR", ...(token ? { pageToken: token } : {}) },
    });
    for (const it of (r && r.items) || []) {
      items++;
      const p = problemsOf(it);
      if (p.length) found[it.sku] = { title: String(((it.summaries || [])[0] || {}).itemName || "").slice(0, 90), problems: p };
    }
    token = r && r.pagination && r.pagination.nextToken;
    pages++;
    if (token) await pause(300);   // under Amazon's 5 a second
  } while (token && pages < MAX_PAGES);

  const ref = deps.db().collection("amazon").doc("watch");
  const snap = await ref.get();
  const before = (snap.exists && snap.data() && snap.data().problems) || {};
  const fresh = Object.keys(found).filter((sku) => {
    const was = before[sku];
    return !was || found[sku].problems.some((p) => !(was.problems || []).some((q) => q.code === p.code && q.text === p.text));
  });
  await ref.set({ problems: found, items, checkedAt: nowIso(), fresh: fresh.length }, { merge: false });
  if (fresh.length) {
    const what = (sku) => `${found[sku].title || sku} (${sku}): ${reasonPt(found[sku].problems[0])}`;
    const text = fresh.length === 1
      ? `A Amazon travou ou tirou 1 anúncio. ${what(fresh[0])}.`
      : `A Amazon travou ou tirou ${fresh.length} anúncios. ${what(fresh[0])}; e mais ${fresh.length - 1}.`;
    await require("./push").notifyAdmins("admin_amazon", { text, tag: `amazon-watch-${now()}` }).catch(() => {});
  }
  return { items, problems: Object.keys(found).length, fresh: fresh.length };
}

module.exports = { scan, _internal: { problemsOf, reasonPt, isReview, setPause: (fn) => { pause = fn || ((ms) => new Promise((r) => setTimeout(r, ms))); } } };
