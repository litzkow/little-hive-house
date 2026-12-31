"use strict";
/* 4 Dec 2026: what Amazon asks for a fridge magnet listing (product type DECORATIVE_MAGNET, Handmade): the required
   attributes of the product type and the shop's marketplaces. Read only; nothing about customers. maint.yml task
   amazon-probe. */
const { Firestore } = require("@google-cloud/firestore");
const https = require("https");
require("../../functions/deps").set({ db: new Firestore({ projectId: process.env.PROJECT || "little-hive-house", ignoreUndefinedProperties: true }) });
const say = (s) => console.log(`::warning title=amazon::${String(s).replace(/\n/g, " ").slice(0, 950)}`);
const get = (url) => new Promise((ok, no) => https.get(url, (r) => { let b = ""; r.on("data", (c) => (b += c)); r.on("end", () => ok(b)); }).on("error", no));
(async () => {
  const M = require("../../functions/amazon")._internal;
  const st = await M.status();
  say(`conectado: ${st.connected} · loja: ${st.store || "-"} · ${(st.marketplaces || []).map((m) => `${m.country}${m.active ? "" : "(inativo)"}`).join(", ")}`);
  if (!st.connected) return;
  // 31 dez 2026: os produtos de papel (só leitura): o tipo que a Amazon sugere, o que ela exige e se a loja pode vender
  if (true) {
    for (const t of ["BOOKMARK", "GREETING_CARD", "STICKER_DECAL", "STICKER", "DECORATIVE_LABEL"]) {
      try {
        const d = await M.call("GET", `/definitions/2020-09-01/productTypes/${t}`, { query: { marketplaceIds: M.US, requirements: "LISTING", locale: "en_US", sellerId: st.sellerId } });
        const sc = JSON.parse(await get(d.schema.link.resource)), pr = sc.properties || {};
        say(`${t}: existe · obrigatórios: ${(sc.required || []).join(", ")}`);
        say(`${t}: feito à mão/personalizar: ${Object.keys(pr).filter((k) => /handmade|guild|custom/i.test(k)).join(", ") || "nada"} · temas: ${JSON.stringify(pr.variation_theme || {}).match(/"enum":\[[^\]]*\]/) || "-"}`.slice(0, 900));
      } catch (e) { say(`${t}: ERRO ${e.message}`); }
    }
    for (const w of ["bookmark", "greeting card", "vinyl sticker pack"]) {
      try {
        const r = await M.call("GET", "/definitions/2020-09-01/productTypes", { query: { marketplaceIds: M.US, itemName: w } });
        say(`sugestão para "${w}": ${(r.productTypes || []).map((x) => x.name).join(", ")}`);
      } catch (e) { say(`sugestão ${w}: ERRO ${e.message}`); }
    }
    for (const [n, kw] of [["marca-página", "bookmark"], ["cartão", "greeting card"], ["adesivo", "sticker"]]) {
      try {
        const c = await M.call("GET", "/catalog/2022-04-01/items", { query: { marketplaceIds: M.US, keywords: `${kw} handmade`, includedData: "summaries,productTypes", pageSize: "10" } });
        say(`${n}, tipos usados na Amazon: ${(c.items || []).map((x) => ((x.productTypes || [])[0] || {}).productType).join(", ")}`);
        const asin = ((c.items || [])[0] || {}).asin;
        if (asin) { const q = await M.call("GET", "/listings/2021-08-01/restrictions", { query: { asin, sellerId: st.sellerId, marketplaceIds: M.US, conditionType: "new_new" } }); say(`${n}, restrições na categoria (amostra): ${JSON.stringify(q.restrictions || []).slice(0, 500)}`); }
      } catch (e) { say(`${n}: ERRO ${e.message}`); }
    }
    return;
  }
  const d = await M.call("GET", "/definitions/2020-09-01/productTypes/DECORATIVE_MAGNET", { query: { marketplaceIds: M.US, requirements: "LISTING", locale: "en_US", sellerId: st.sellerId } });
  say(`tipo: ${d.productType} versão ${d.productTypeVersion && d.productTypeVersion.version} · propriedades: ${Object.keys(d.propertyGroups || {}).join(", ")}`);
  const schema = JSON.parse(await get(d.schema.link.resource));
  require("fs").writeFileSync("/tmp/amazon-schema.json", JSON.stringify(schema));
  // the whole schema in the log, packed (the artifact can't be downloaded from where it's read): SCHEMA|<n>|<base64>
  const packed = require("zlib").gzipSync(JSON.stringify(schema)).toString("base64");
  for (let i = 0, n = 0; i < packed.length; i += 4000, n++) console.log(`SCHEMA|${n}|${packed.slice(i, i + 4000)}`);
  say(`obrigatórios: ${(schema.required || []).join(", ")}`);
  const props = schema.properties || {};
  for (const k of ["item_type_keyword", "handmade_classification", "variation_theme", "supplier_declared_has_product_identifier_exemption", "recommended_browse_nodes", "fulfillment_availability", "merchant_shipping_group"]) {
    if (props[k]) say(`${k}: ${JSON.stringify(props[k]).slice(0, 800)}`);
  }
  say(`com 'handmade': ${Object.keys(props).filter((k) => /handmade|guild|custom/i.test(k)).join(", ")}`);
})().catch((e) => { say(`ERRO ${e.message}`); process.exit(1); });
