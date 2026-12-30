"use strict";
/* 29 dez 2026: por que o site e o Etsy não vendem: visitas, origem, carrinho e pedidos por canal. Só leitura, sem dados
   de clientes, e criptografado (os registros do repositório são públicos). Só neste ramo. */
process.env.SITE_URL = process.env.SITE_URL || "https://littlehivehouse.com";
const { Firestore } = require("@google-cloud/firestore"), crypto = require("crypto"), zlib = require("zlib");
const db = new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true });
require("../../functions/deps").set({ db });
const PUB = `-----BEGIN PUBLIC KEY-----
MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEA8SlMtvw2KtFz+fOAUIkU
IPadCV+jqDZpQ6KwSty1g/pWGIOxqVDrTfdXLWHqkWT0wQJnDrtc6Yke1MrQDx5a
5thqnfC9nQeJ9/uM5U/Tr5uqVBG/lxJH2xQrG2EgwZ6FOJpWGOGWuY6Qz7zq5e0l
ioW1jjcC4oVXxshx8jsWW+DhiqGMsRPvhFAKK6v4QS6Cfiw12V2oAMN43dTQnS5O
CZZdf5qzc0hv10HFBVkpH9jv9pDw88TS60b/wE7XCAggcJcLzPSg0wyRDHQiCb4b
Wkf4+WP8zSacEJHC0p/z++lMgOPZ/FobLhkOrXIwbLcvGii2EoEJByT4x09CaRDv
57e28xFQCuadj8itcbxejCprwaOomwNqwHbGe15rDIE4dd+AGyCCjNOxCvXLRx8P
85Le9I/jsYa2IgvFGKqaE/qTxciNHxvme+a5K8NeEnjeYTmE85Y+ULcoXi1CbQX5
ubVFXYwPEkLYZbE6YS5XaG+t1ebQ6FG2vLZAOvK82O0zAgMBAAE=
-----END PUBLIC KEY-----`;
(async () => {
  const out = { err: [] };
  const t = async (k, f) => { try { out[k] = await f(); } catch (e) { out.err.push(k + ": " + e.message); } };
  await t("ga", async () => Object.fromEntries((await db.collection("analyticsCache").get()).docs.map((d) => [d.id, d.data()])));
  await t("orders", async () => (await db.collection("orders").get()).docs.map((d) => { const o = d.data(), p = o.pricing || {};
    return { n: o.number, src: o.source || "site", st: o.status, at: String((o.createdAt && o.createdAt.toDate ? o.createdAt.toDate().toISOString() : o.createdAt) || "").slice(0, 16), total: p.total, ship: p.shipping, disc: p.discount, test: !!o.test,
      items: (o.items || []).map((i) => i.kind + ":" + (i.id || "") + "x" + (i.qty || 1)), attr: o.attribution || o.utm || o.ref || null }; }));
  await t("market", async () => (await db.collection("marketStats").get()).docs.map((d) => ({ id: d.id, ...d.data() })));
  await t("ads", async () => (await db.collection("adsDaily").get()).docs.map((d) => ({ id: d.id, ...d.data() })));
  await t("adsManual", async () => (await db.collection("adsManual").get()).docs.map((d) => d.data()));
  await t("cfg", async () => ({ c: (await db.collection("ads").doc("config").get()).data(), b: Object.values((((await db.collection("ads").doc("state").get()).data()) || {}).boosts || {}).filter((x) => x.status === "active").map((x) => ({ id: x.id, by: x.by, spend: x.spend, at: x.startedAt, end: x.endsAt })), el: ((await db.collection("etsy").doc("listings").get()).data()) }));
  await t("etsy", async () => { const E = require("../../functions/etsy")._internal, a = await E.readAuth(), l = [];
    for (let off = 0; off < 1000; off += 100) { const j = await E.call("GET", `/shops/${a.shopId}/listings/active?limit=100&offset=${off}`); const r = (j && j.results) || [];
      r.forEach((x) => l.push({ t: x.title, v: x.views, f: x.num_favorers, p: x.price && x.price.amount / x.price.divisor, c: x.original_creation_timestamp, tags: x.tags, sec: x.shop_section_id, tax: x.taxonomy_id })); if (r.length < 100) break; }
    const s = await E.call("GET", `/shops/${a.shopId}`); return { l, shop: { sales: s.transaction_sold_count, fav: s.num_favorers, reviews: s.review_count, avg: s.review_average, made: s.created_timestamp, vac: s.is_vacation } }; });
  const key = crypto.randomBytes(32), iv = crypto.randomBytes(12), c = crypto.createCipheriv("aes-256-gcm", key, iv);
  const body = Buffer.concat([c.update(zlib.gzipSync(JSON.stringify(out))), c.final()]);
  const head = crypto.publicEncrypt({ key: PUB, oaepHash: "sha256" }, Buffer.concat([key, iv, c.getAuthTag()]));
  console.log("DIAG|H|" + head.toString("base64"));
  const b = body.toString("base64"); for (let i = 0, n = 0; i < b.length; i += 4000, n++) console.log("DIAG|" + n + "|" + b.slice(i, i + 4000));
})().catch((e) => { console.error(e.message); process.exit(1); });
