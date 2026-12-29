"use strict";
/* Amazon listings (amazon-listings.js, amazon-image.js): one parent per collection and one child per design with the
   Etsy/TikTok SKUs, the site's price plus ~20%, titles of 75 characters at most, no Etsy words in the text, Faith in
   three languages; "check" sends everything in VALIDATION_PREVIEW (nothing created) and groups Amazon's issues;
   the main photo is the design alone on white, 2000 px, only for designs on sale. */
const test = require("node:test");
const assert = require("node:assert/strict");
const { FakeDB, FakeAuth } = require("./fakes");
const deps = require("../deps");

const LISTINGS = require("../etsy-listings.json").listings.filter((l) => l.kind === "design");
const ON = LISTINGS.filter((l) => !require("../store-off").isOff(l));   // 9 Dec 2026: the old places are off every store
const byId = (id) => LISTINGS.find((l) => l.id === id);

test("price: the site's $5 is $5.99 on Amazon; always ends in .99 and is at least 20% more", () => {
  const { price } = require("../amazon-listings")._internal;
  assert.equal(price(5), 5.99);
  for (const p of [4, 5, 6, 12, 20]) {
    const a = price(p);
    assert.ok(a >= p * 1.2 - 0.01, `${p} -> ${a}`);
    assert.equal(Math.round(a * 100) % 100, 99);
  }
});

test("rows: every design with the Etsy/TikTok SKU number; Faith only in English, Spanish and Portuguese", () => {
  const { rows } = require("../amazon-listings")._internal;
  const places = rows(byId("places"));
  assert.equal(places.length, 56);
  assert.deepEqual(places[0], { n: 1, slug: "places/grand-canyon-classic", name: "Grand Canyon", style: "01 Grand Canyon" });
  const faith = byId("faith-christian");
  const fr = rows(faith);
  const langs = faith.variations[1].options.length;
  assert.equal(fr.length, faith.variations[0].options.length * 3);
  assert.deepEqual([...new Set(fr.map((r) => r.lang))].sort(), ["English", "Portuguese", "Spanish"]);
  for (const r of fr) {
    const i = faith.variations[0].options.findIndex((o) => o.replace(/\s*·\s*$/, "").trim() === r.style.split(", ")[0]);
    const j = faith.variations[1].options.findIndex((o) => o.replace(/\s*·\s*$/, "").trim() === r.lang);
    assert.equal(r.n, i * langs + j + 1);
    assert.equal(r.slug, faith.designs[r.n - 1]);
  }
  // styles are unique inside a collection (Amazon tells the children apart by them)
  for (const l of LISTINGS) { const s = rows(l).map((r) => r.style); assert.equal(new Set(s).size, s.length, l.id); }
});

test("titles: 75 characters at most, the whole name first, what buyers type, Amazon's own rules", () => {
  const { rows, childTitle, parentTitle, titleName, addsUp, TRADEMARKS } = require("../amazon-listings")._internal;
  const T = require("../amazon-titles.json");
  for (const l of ON) {
    assert.ok(parentTitle(l).length <= 75, parentTitle(l));
    assert.ok(T.first[l.id] && T.more[l.id].length === 3, `${l.id} has no words in amazon-titles.json`);
    for (const r of rows(l)) {
      const t = childTitle(l, r);
      assert.ok(t.length <= 75 && t.startsWith(titleName(l, r)), t);
      assert.match(t, / Magnet/, t);
      assert.doesNotMatch(t, /[!?¡¿$_{}^¬¦]|Fridge Fridge|\bClassic, |undefined/, t);
      assert.ok(addsUp(t), `a word more than twice: ${t}`);
      assert.doesNotMatch(t, TRADEMARKS, t);
    }
  }
  const title = (id, name) => { const l = byId(id); return childTitle(l, rows(l).find((r) => r.name === name)); };
  assert.match(title("india", "Dosa"), /^Dosa Fridge Magnet, South Indian Food, Indian Gift/);
  assert.match(title("fairy-tales", "Little Red Riding"), /^Little Red Riding Hood Fridge Magnet, Fairy Tale Gift/);
  assert.match(title("places-painted", "Savannah"), /^Savannah Georgia Fridge Magnet, Travel Souvenir/);
  const f = rows(byId("faith-christian")).find((r) => r.lang === "Spanish");
  assert.equal(childTitle(byId("faith-christian"), f).slice(0, 54), "El Señor es mi pastor Fridge Magnet, Spanish Christian");
});

test("trademarks: also the ones hidden in the part of the name the menu cut; plain 'contigo' stays", () => {
  const { rows, trademarkSkus } = require("../amazon-listings")._internal;
  const oz = byId("storybook-classics"), ft = byId("fairy-tales");
  assert.deepEqual(rows(oz).filter((r) => /wonderful|anne of green/i.test(r.name)), []);
  assert.ok(trademarkSkus(oz).includes("storybook-classics-15"));
  assert.ok(trademarkSkus(ft).includes("fairy-tales-40"));
  assert.equal(rows(byId("faith-islamic")).length, 45);
});

test("the kit is on every single magnet: in the bullets and in the photo right after the main one", () => {
  const { bullets, bodies } = require("../amazon-listings")._internal;
  for (const l of ON) {
    const b = bullets(l)[4];
    assert.match(b, /set of 3, 7, 10 or 20 magnets/);
    assert.doesNotMatch(b, /free|\$|shipping/i);   // Amazon refuses prices and shipping in the text
    for (const x of bodies(l)) assert.match(x.body.attributes.other_product_image_locator_1[0].media_location, new RegExp(`/assets/feed/amazon/set-${l.id}\\.jpg`));
  }
});

test("text: no Etsy menus, messages, USPS or mockup words; five bullets; search words under 250 bytes", () => {
  const { description, bullets, keywords } = require("../amazon-listings")._internal;
  for (const l of LISTINGS) {
    const d = description(l);
    assert.doesNotMatch(d, /menu|Send us a message|USPS|SHIPPING|mockup|ships in|free|hand-painted/i, l.id);
    assert.match(d, /WHAT YOU GET/);
    assert.equal(bullets(l).length, 5);
    assert.ok(Buffer.byteLength(keywords(l)) < 250);
  }
});

test("bodies: parent first, children point to it, the offer and the photos", () => {
  process.env.SITE_URL = "https://littlehivehouse.com";
  const { bodies } = require("../amazon-listings")._internal;
  const all = bodies(byId("places"));
  assert.equal(all.length, 57);
  assert.equal(all[0].sku, "places");
  const p = all[0].body.attributes, c = all[1].body.attributes;
  assert.equal(p.parentage_level[0].value, "parent");
  assert.equal(p.purchasable_offer, undefined);
  assert.equal(all[1].sku, "places-1");
  assert.equal(c.child_parent_sku_relationship[0].parent_sku, "places");
  assert.equal(c.style[0].value, "01 Grand Canyon");
  assert.equal(c.purchasable_offer[0].our_price[0].schedule[0].value_with_tax, 5.99);
  assert.equal(c.fulfillment_availability[0].quantity, 99);
  assert.equal(c.supplier_declared_has_product_identifier_exemption[0].value, true);
  assert.match(c.main_product_image_locator[0].media_location, /cloudfunctions\.net\/amazonImage\?d=places%2Fgrand-canyon-classic/);
  assert.match(c.other_product_image_locator_2[0].media_location, /\/tiktok\/img\/places\/2\.jpg/);
  assert.equal(all[0].body.productType, "DECORATIVE_MAGNET");
});

function setup(answer) {
  process.env.ADMIN_EMAILS = "thiago@lhh.com";
  const db = new FakeDB(); deps.set({ db, auth: new FakeAuth() });
  db.docs.set("amazon/auth", { refreshToken: "Atzr|x", clientId: "c", clientSecret: "s", access: "Atza|t", accessExpiresAt: 2e12, sellerId: "AOOYLNV4NSVZU" });
  const M = require("../amazon");
  const L = require("../amazon-listings");
  L.setPause(async () => {});
  const calls = [];
  M._internal.setTransport(async (url, init) => { calls.push({ url, init }); return answer(url, init, calls.length); }, () => 1e12);
  return { db, M, calls };
}
const ok = (j, status = 200) => ({ ok: status < 400, status, json: async () => j });
const ADMIN = { uid: "u", token: { admin: true, email: "thiago@lhh.com" } };

test("check: every listing in VALIDATION_PREVIEW, parent first; the same issue on many designs is shown once", async () => {
  const { db, M, calls } = setup((url, init) => {
    const sku = decodeURIComponent(new URL(url).pathname.split("/").pop());
    return ok({ sku, status: sku === "birth-flowers" ? "VALID" : "INVALID", issues: sku === "birth-flowers" ? [] : [{ code: "90220", message: "Brand not approved", severity: "ERROR", attributeNames: ["brand"] }] });
  });
  const r = await M.adminAmazon({ action: "check", id: "birth-flowers" }, ADMIN);
  const n = byId("birth-flowers").designs.length;   // 12 until the painted ones came (8 Dec 2026)
  assert.equal(calls.length, n + 1);
  assert.match(calls[0].url, /\/listings\/2021-08-01\/items\/AOOYLNV4NSVZU\/birth-flowers\?/);
  assert.match(calls[0].url, /mode=VALIDATION_PREVIEW/);
  assert.equal(calls[0].init.method, "PUT");
  assert.equal(r.issues.length, 1);
  assert.equal(r.issues[0].count, n);
  assert.equal(r.checked, "issues");
  const row = db.get("amazon/listings")["birth-flowers"];
  assert.equal(row.checked, "issues"); assert.equal(row.state, undefined);
  // publish: no preview mode, and it's remembered as sent
  const s = setup(() => ok({ status: "ACCEPTED", issues: [] }));
  const p = await s.M.adminAmazon({ action: "publish", id: "birth-flowers" }, ADMIN);
  assert.doesNotMatch(s.calls[0].url, /VALIDATION_PREVIEW/);
  assert.equal(p.state, "sent");
  // an Amazon error on one listing is an issue, not the end of the collection
  const e = setup((url, init, n) => (n === 2 ? ok({ errors: [{ code: "InvalidInput", message: "bad style" }] }, 400) : ok({ status: "VALID", issues: [] })));
  const er = await e.M.adminAmazon({ action: "check", id: "birth-flowers" }, ADMIN);
  assert.equal(e.calls.length, n + 1);
  assert.equal(er.issues[0].message, "bad style");
  await assert.rejects(M.adminAmazon({ action: "check", id: "nope" }, ADMIN), /Unknown collection/);
});

test("listings: each collection with its designs, Amazon's price and where it is", async () => {
  const { db, M } = setup(() => ok({}));
  db.docs.set("amazon/listings", { "places-painted": { state: "sent", sentAt: "2026-12-04" } });
  const s = await M.adminAmazon({ action: "listings" }, ADMIN);
  assert.equal(s.price, 5.99);
  assert.equal(s.collections.length, ON.length);
  assert.equal(s.collections.find((c) => c.id === "places-painted").state, "sent");
  assert.equal(s.collections.find((c) => c.id === "places"), undefined, "the old places are off every store");
  assert.equal(s.collections.find((c) => c.id === "faith-jewish").designs, 45);
});

test("main photo: unknown or odd names get nothing, without even a download", async () => {
  const I = require("../amazon-image");
  let asked = 0;
  I.setFetch(async () => { asked++; return null; });
  assert.equal(await I.draw("../etc/passwd"), null);
  assert.equal(await I.draw("places/not-a-design"), null);
  assert.equal(await I.draw(""), null);
  assert.equal(asked, 0);
  const res = { s: 0, status(n) { this.s = n; return this; }, set() {}, send() {} };
  await I.handle({ method: "POST", query: {} }, res);
  assert.equal(res.s, 405);
  await I.handle({ method: "GET", query: { d: "places/nope" } }, res);
  assert.equal(res.s, 404);
});

let hasSharp = true;
try { require.resolve("sharp"); } catch (e) { hasSharp = false; }
// the deploy machine has no sharp (functions install it in the cloud): the drawing itself is checked where it exists
test("main photo: the design alone on white, 2000 px", { skip: !hasSharp && "sharp isn't installed here" }, async () => {
  process.env.SITE_URL = "https://littlehivehouse.com";
  const sharp = require("sharp");
  const art = await sharp({ create: { width: 1200, height: 1200, channels: 3, background: "#1f6b3a" } }).jpeg().toBuffer();
  const I = require("../amazon-image");
  const asked = [];
  I.setFetch(async (u) => { asked.push(u); return u.includes("/assets/print/brasil/saudade-classic.jpg") ? art : null; });
  const slug = byId("brasil").designs[0];
  const buf = await I.draw(slug);
  assert.ok(buf, slug);
  const meta = await sharp(buf).metadata();
  assert.equal(meta.width, 2000); assert.equal(meta.format, "jpeg");
  const { data } = await sharp(buf).extract({ left: 0, top: 0, width: 10, height: 10 }).raw().toBuffer({ resolveWithObject: true });
  assert.ok(data.every((v) => v >= 250), "corner is white");
  const mid = await sharp(buf).extract({ left: 1000, top: 1000, width: 1, height: 1 }).raw().toBuffer();
  assert.ok(mid[1] > mid[0] && mid[1] > mid[2], "the art is in the middle");
  const res = { s: 0, h: {}, status(n) { this.s = n; return this; }, set(k, v) { this.h[k] = v; }, send(b) { this.b = b; } };
  await I.handle({ method: "GET", query: { d: slug } }, res);
  assert.equal(res.s, 200); assert.equal(res.h["Content-Type"], "image/jpeg");
});

test("main photo of a design Amazon took for a graphic: a magnet on a table, still pure white around (8 Dec 2026)", { skip: !hasSharp && "sharp isn't installed here" }, async () => {
  process.env.SITE_URL = "https://littlehivehouse.com";
  const sharp = require("sharp");
  const { PRODUCT_LOOK, childBody, rows } = require("../amazon-listings")._internal;
  const india = byId("india"), r2 = rows(india).find((r) => r.n === 2);
  assert.ok(PRODUCT_LOOK.has(r2.slug), r2.slug);
  assert.match(childBody(india, r2).attributes.main_product_image_locator[0].media_location, /&look=product$/);
  assert.doesNotMatch(childBody(india, rows(india)[0]).attributes.main_product_image_locator[0].media_location, /look=/);
  const art = await sharp({ create: { width: 1200, height: 1200, channels: 3, background: "#1f6b3a" } }).jpeg().toBuffer();
  const I = require("../amazon-image");
  I.setFetch(async (u) => (u.includes(`/assets/print/${r2.slug}.jpg`) ? art : null));
  assert.equal(await I.drawProduct("india/chai"), null);   // only the designs on the list
  const buf = await I.drawProduct(r2.slug);
  const { data, info } = await sharp(buf).raw().toBuffer({ resolveWithObject: true });
  assert.equal(info.width, 2000);
  for (let i = 0; i < 2000; i += 4) for (const [x, y] of [[i, 0], [i, 1999], [0, i], [1999, i]]) {
    const o = (y * 2000 + x) * 3; assert.ok(data[o] === 255 && data[o + 1] === 255 && data[o + 2] === 255, `edge ${x},${y}`);
  }
  const mid = (1000 * 2000 + 1000) * 3;
  assert.ok(data[mid + 1] > data[mid] && data[mid + 1] > data[mid + 2], "the art is in the middle");
});

test("queue: one tap lines up the collections; the job works through them in its time and says when it's done", async () => {
  let n = 0;
  const { db, M } = setup(() => ok({ status: "VALID", issues: [] }));
  const pushed = [];
  require("../push").setSender(async (sub, payload) => { pushed.push(JSON.parse(payload)); return { statusCode: 201 }; });
  db.docs.set("amazon/listings", { "places-painted": { state: "live", sentAt: "x" } });
  const q = await M.adminAmazon({ action: "queue", mode: "publish" }, ADMIN);
  assert.equal(q.total, ON.length - 1);   // places-painted is already on sale (and the old places are off)
  const L = require("../amazon-listings");
  // a short budget: the first collection is cut in the middle, and the queue keeps where it stopped (8 Dec 2026)
  let t = 0;
  const r1 = await L.work({ budgetMs: 30, now: () => (t += 5) });
  assert.equal(r1.left, ON.length - 1);
  const q1 = db.get("amazon/queue");
  assert.ok(q1.pos > 0 && q1.carry && q1.carry.sent === q1.pos, JSON.stringify({ pos: q1.pos, sent: q1.carry && q1.carry.sent }));
  const r2 = await L.work({ budgetMs: 1e9 });
  assert.equal(r2.left, 0);
  assert.equal(db.get("amazon/queue"), undefined);
  assert.equal((await L.status()).queue, null);
  const rows = db.get("amazon/listings");
  assert.equal(rows.brasil.state, "sent");
  assert.equal(rows["places-painted"].state, "live");
  assert.equal(rows.places, undefined, "the old places are never sent again");
  await assert.rejects(M.adminAmazon({ action: "queue", mode: "nope" }, ADMIN), /Unknown mode/);
  n++;
});

test("phrase collections: Spanish and Portuguese beside each English design, English SKUs unchanged (6 Dec 2026)", () => {
  const { rows, childTitle, childKeywords, AMAZON, translatedName } = require("../amazon-listings")._internal;
  const cat = require("../catalog.json").designs;
  assert.equal(translatedName("Calabaza y canela & TODO LO BUENO · Español", "Español"), "Calabaza y canela & Todo Lo Bueno");
  let added = 0;
  for (const id of AMAZON.phraseCollections) {
    const l = byId(id);
    const r = rows(l);
    const en = r.filter((x) => !x.lang);
    // the English listings keep their numbers and designs: fall-1 is still fall's first design
    // (minus the trademarked ones, 8 Dec 2026: they never go to Amazon, and the others keep their numbers)
    const out = new Set(require("../amazon-listings")._internal.trademarkSkus(l));
    const keep = l.designs.map((_, i) => i + 1).filter((n) => !out.has(`${id}-${n}`));
    assert.deepEqual(en.map((x) => x.n), keep, id);
    assert.deepEqual(en.map((x) => x.slug), keep.map((n) => l.designs[n - 1]), id);
    for (const x of r.filter((y) => y.lang)) {
      added++;
      const [num, code] = String(x.n).split("-");
      assert.ok(["es", "pt"].includes(code), x.n);
      assert.equal(x.slug, `${l.designs[Number(num) - 1]}-${code}`);
      assert.ok(cat[x.slug], x.slug);
      assert.ok(/, (Spanish|Portuguese)$/.test(x.style), x.style);
      assert.ok(!/\p{Lu}{2,}/u.test(x.name), x.name);
      const t = childTitle(l, x);
      assert.ok(t.length <= 75 && t.includes(x.lang), t);
      const kw = childKeywords(l, x);
      assert.ok(Buffer.byteLength(kw) <= 249 && kw.includes(x.lang.toLowerCase()), kw);
    }
  }
  assert.ok(added > 600, `${added}`);
  // other collections stay as they were
  assert.equal(rows(byId("places")).length, 56);
});

test("trademarks: no design, title, text or search word with a trademarked name goes to Amazon (8 Dec 2026)", () => {
  const { rows, childTitle, childKeywords, TRADEMARKS, trademarkSkus, description, bullets, keywords, untrademarked } = require("../amazon-listings")._internal;
  let blocked = 0;
  for (const l of LISTINGS) {
    for (const r of rows(l)) {
      assert.ok(!TRADEMARKS.test(childTitle(l, r)), childTitle(l, r));
      assert.ok(!TRADEMARKS.test(childKeywords(l, r)), childKeywords(l, r));
    }
    assert.ok(!TRADEMARKS.test(description(l)), l.id);
    assert.ok(!bullets(l).some((b) => TRADEMARKS.test(b)), l.id);
    assert.ok(!TRADEMARKS.test(keywords(l)), l.id);
    blocked += trademarkSkus(l).length;
  }
  // Winnie-the-Pooh is design 26 of Storybook Classics: its SKU is deleted, the others keep their numbers
  assert.ok(trademarkSkus(byId("storybook-classics")).includes("storybook-classics-26"));
  assert.ok(rows(byId("storybook-classics")).some((r) => r.n === 27 || r.n === 28));
  assert.ok(blocked > 10);
  // 8 Dec 2026: a translation can hit a brand ("Contigo me derrito"); the English one stays, numbers never shift
  const kw = trademarkSkus(byId("kitchen-words"));
  assert.ok(kw.includes("kitchen-words-39-es") && !kw.includes("kitchen-words-39"), kw.join(" "));
  assert.ok(rows(byId("kitchen-words")).some((r) => r.n === 39) && !rows(byId("kitchen-words")).some((r) => r.n === "39-es"));
  assert.ok(trademarkSkus(byId("summer")).includes("summer-34"));
  assert.equal(untrademarked("Painted classics from Alice to Dracula. Each one handmade.", "Lead."), "Each one handmade.");
});
