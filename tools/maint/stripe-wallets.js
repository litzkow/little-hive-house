"use strict";
/* Apple Pay, Google Pay and Link on the store's Stripe Checkout (3 Dec 2026). Shows how each payment method is set in
   the account's payment method configuration(s); with VALUE=on, turns Apple Pay, Google Pay and Link on where they are
   off (the owners asked for it). STRIPE_SECRET_KEY from GitHub secrets, never printed. Run by maint.yml (stripe-wallets). */
const key = (process.env.STRIPE_SECRET_KEY || "").trim();
if (!key) { console.log("STRIPE_SECRET_KEY is not set."); process.exit(1); }
async function stripe(method, p, params) {
  const body = params ? new URLSearchParams(params).toString() : undefined;
  const res = await fetch(`https://api.stripe.com/v1${p}`, { method, body, headers: { Authorization: `Bearer ${key}`, ...(body ? { "Content-Type": "application/x-www-form-urlencoded" } : {}) } });
  const json = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`${res.status} ${(json.error && json.error.message) || ""}`);
  return json;
}
const WANT = ["card", "apple_pay", "google_pay", "link"];
(async () => {
  console.log("mode:", key.includes("_live_") ? "live" : "test");
  const list = await stripe("GET", "/payment_method_configurations?limit=20");
  for (const c of list.data) {
    const show = (m) => c[m] ? `${m}: available=${c[m].available} pref=${c[m].display_preference && c[m].display_preference.preference} value=${c[m].display_preference && c[m].display_preference.value}` : `${m}: -`;
    console.log(`config ${c.id} name="${c.name}" default=${c.is_default} active=${c.active} parent=${c.parent || "-"}`);
    WANT.concat(["cashapp", "amazon_pay", "klarna", "affirm"]).forEach((m) => console.log("   " + show(m)));
    if (process.env.VALUE === "on" && c.is_default && c.active) {
      const p = {};
      ["apple_pay", "google_pay", "link"].forEach((m) => { if (c[m] && c[m].display_preference && c[m].display_preference.value !== "on") p[`${m}[display_preference][preference]`] = "on"; });
      if (Object.keys(p).length) { await stripe("POST", `/payment_method_configurations/${c.id}`, p); console.log("   turned on:", Object.keys(p).map((k) => k.split("[")[0]).join(", ")); }
      else console.log("   all three already on");
    }
  }
  const doms = await stripe("GET", "/payment_method_domains?limit=20");
  doms.data.forEach((d) => console.log(`domain ${d.domain_name} enabled=${d.enabled} apple_pay=${d.apple_pay && d.apple_pay.status} google_pay=${d.google_pay && d.google_pay.status} link=${d.link && d.link.status}`));
})().catch((e) => { console.error(e.message); process.exit(1); });
