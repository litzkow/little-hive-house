"use strict";
/* 30 dez 2026: testa o selo de carta (EasyPost) sem gastar nada. Usa endereços públicos de exemplo, nunca os de clientes.
   Só compra com a chave de TESTE (EZTK...); com a de verdade, mostra só os preços. maint.yml task letter-probe. */
const fs = require("node:fs");
const key = (process.env.EASYPOST_API_KEY || "").trim(), test = /^EZTK/.test(key);
const say = (s) => console.log(`::notice title=letter-probe::${String(s).replace(/\n/g, " ").slice(0, 900)}`);
const from = { name: "Little Hive House", street1: "417 Montgomery St", city: "San Francisco", state: "CA", zip: "94104", country: "US", phone: "4151234567" };
const to = { name: "Sample Customer", street1: "179 N Harbor Dr", city: "Redondo Beach", state: "CA", zip: "90277", country: "US" };
async function call(path, body) {
  const r = await fetch(`https://api.easypost.com/v2${path}`, { method: "POST", headers: { Authorization: `Basic ${Buffer.from(`${key}:`).toString("base64")}`, "Content-Type": "application/json" }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`${path.split("/")[1]} ${r.status}: ${JSON.stringify(j.error || {}).slice(0, 500)}`);
  return j;
}
(async () => {
  if (!key) throw new Error("falta a chave EASYPOST_API_KEY");
  say(`chave: ${test ? "de teste" : /^EZAK/.test(key) ? "de verdade" : "formato desconhecido"}`);
  let first = null;
  for (const [oz, hard] of [[1, false], [2, false], [3, false], [3.5, false], [1, true], [2, true], [3, true], [3.5, true]]) {
    const s = await call("/shipments", { shipment: { from_address: from, to_address: to, parcel: { predefined_package: "Letter", weight: oz }, options: { label_format: "PNG", ...(hard ? { machinable: false } : {}) } } });
    const r = (s.rates || []).find((x) => /usps/i.test(x.carrier) && x.service === "First");
    say(`${oz} oz${hard ? " duro" : ""}: ${r ? `$${r.rate}` : "sem preço de carta"} | outros: ${(s.rates || []).filter((x) => x !== r).map((x) => `${x.carrier} ${x.service} ${x.rate}`).join(", ") || "nenhum"} | avisos: ${(s.messages || []).map((m) => m.message).join("; ") || "nenhum"}`);
    if (r && oz === 2 && !hard) first = [s.id, r.id];
  }
  if (test && first) {
    const b = await call(`/shipments/${first[0]}/buy`, { rate: { id: first[1] } }), p = b.postage_label || {}, url = p.label_png_url || p.label_url;
    say(`compra de teste: ok, $${b.selected_rate && b.selected_rate.rate}, tamanho ${p.label_size}, rastreio ${b.tracking_code ? "tem" : "não tem"}`);
    const png = Buffer.from(await (await fetch(url)).arrayBuffer()); fs.writeFileSync("letter-label.png", png);
    // endereços de exemplo: a etiqueta vai no registro para ser conferida
    for (let i = 0, b64 = png.toString("base64"); i < b64.length; i += 4000) console.log(`PNG64:${b64.slice(i, i + 4000)}`);
    say(`imagem: ${png.readUInt32BE(16)} x ${png.readUInt32BE(20)}`);
  }
})().catch((e) => { console.log(`::error title=letter-probe::${e.message}`); process.exit(1); });
