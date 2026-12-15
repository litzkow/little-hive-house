"use strict";
/* Looks at the shop the way a stranger would, twice a month (Dec 15 2026): only reads, signs in as nobody, changes
   nothing. Each check that fails is a finding. Usage: node tools/security/outside.js out.json */
const fs = require("fs");
const tls = require("tls");
const path = require("path");

const SITE = "littlehivehouse.com", PROJECT = "little-hive-house", REGION = "us-east1", BUCKET = "little-hive-house.firebasestorage.app";
// what nobody outside may read
const PRIVATE = ["orders", "users", "subscribers", "messages", "quotes", "returns", "settings", "meta", "amazon", "etsy", "tiktok", "ads", "adminPush", "auditLog", "securityReviews", "securityScans", "clientErrors", "rateLimits"];
const FILES = ["/.env", "/functions/.env", "/.git/config", "/functions/index.js", "/firestore.rules", "/package.json", "/.github/workflows/firebase.yml"];
// three are enough to know the door is shut: each try is in the owners' access records
const DOORS = ["adminRefund", "adminLabelPdf", "adminSecurity"];

const get = (url, o = {}) => fetch(url, { redirect: "manual", signal: AbortSignal.timeout(20000), headers: { "user-agent": "LittleHiveHouse-security-check" }, ...o });
const tlsTry = (o) => new Promise((res) => {
  let s; const end = (v) => { try { s.destroy(); } catch (e) { /* closed */ } res(v); };
  try { s = tls.connect({ host: SITE, port: 443, servername: SITE, timeout: 15000, ...o }, () => end({ ok: true, proto: s.getProtocol(), cert: s.getPeerCertificate() })); } catch (e) { return res({ ok: false, why: e.message }); }
  s.on("error", (e) => end({ ok: false, why: e.message })); s.on("timeout", () => end({ ok: false, why: "timeout" }));
});

/** Each: [id, severity, what's wrong (Portuguese, the owners read it), async () => true when fine]. */
function checks() {
  const list = [
    ["https-redirect", "high", "O site abre sem cadeado (http) em vez de ir para https", async () => { const r = await get(`http://${SITE}/`); return [301, 302, 307, 308].includes(r.status) && /^https:/.test(r.headers.get("location") || ""); }],
    ["tls-modern", "high", "A conexão segura do site está fora do padrão (TLS 1.2 ou mais novo)", async () => { const r = await tlsTry({}); return r.ok && /TLSv1\.[23]/.test(r.proto); }],
    ["tls-cert", "high", "O certificado do site vence em menos de 10 dias", async () => { const r = await tlsTry({}); return r.ok && Date.parse(r.cert.valid_to) - Date.now() > 10 * 864e5; }],
    ["storage-list", "critical", "Os arquivos dos clientes podem ser listados por qualquer pessoa", async () => { const r = await get(`https://firebasestorage.googleapis.com/v0/b/${BUCKET}/o?maxResults=1`); return r.status === 403 || r.status === 401; }],
  ];
  for (const c of PRIVATE) list.push([`db-${c}`, "critical", `Dados internos (${c}) podem ser lidos por qualquer pessoa`, async () => { const r = await get(`https://firestore.googleapis.com/v1/projects/${PROJECT}/databases/(default)/documents/${c}?pageSize=1`); return r.status === 403 || r.status === 401; }]);
  for (const f of FILES) list.push([`file-${f}`, /env|git\/config/.test(f) ? "critical" : "moderate", `O arquivo interno ${f} está aberto no site`, async () => { const r = await get(`https://${SITE}${f}`); return r.status >= 300; }]);
  for (const d of DOORS) list.push([`door-${d}`, "critical", `A função de dono ${d} responde sem login`, async () => {
    const r = await get(`https://${REGION}-${PROJECT}.cloudfunctions.net/${d}`, { method: "POST", headers: { "content-type": "application/json" }, body: '{"data":{}}' });
    return r.status === 401 || r.status === 403 || (r.status === 404 && d === "adminSecurity");       // not published yet
  }]);
  return list;
}

async function run(list = checks()) {
  const findings = [], log = [];
  for (const [id, severity, title, fn] of list) {
    let ok = null, why = "";
    for (let i = 0; i < 3 && ok === null; i++) { try { ok = !!(await fn()); } catch (e) { why = (e.cause && e.cause.code) || e.name; await new Promise((r) => setTimeout(r, 1500 * (i + 1))); } }
    log.push([id, ok === null ? `no answer (${why})` : ok ? "ok" : "PROBLEM"]);
    if (ok === false) findings.push({ id: `outside:${id}`, severity, title });
  }
  return { findings, log, unanswered: log.filter((l) => /^no answer/.test(l[1])).length };
}

if (require.main === module) run().then((r) => {
  r.log.forEach((l) => console.log(l.join(": ")));
  fs.writeFileSync(path.resolve(process.argv[2] || "outside.json"), JSON.stringify(r, null, 2));
  // a check without an answer is not a pass
  if (r.unanswered) { console.error(`${r.unanswered} check(s) got no answer, run it again`); process.exit(2); }
});
module.exports = { checks, run };
