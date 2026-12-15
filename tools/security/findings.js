"use strict";
/* Reads what the scanners wrote and answers one question: is there anything serious? (Dec 15 2026)
     node tools/security/findings.js <out.json> --semgrep f.json --audit f.json --sarif dir --zap f.json --outside f.json
   Writes {code|deps|site: {counts, findings}} to out.json (only the kinds that ran) and exits 1 when there is a critical
   or high problem that is not in accepted.json, so the release stops. The log says what and where, never a secret. */
const fs = require("fs");
const path = require("path");

const SERIOUS = new Set(["critical", "high"]);
const read = (f) => JSON.parse(fs.readFileSync(f, "utf8"));
const short = (s, n = 180) => String(s || "").replace(/\s+/g, " ").trim().slice(0, n);

/** Semgrep: an ERROR its authors are sure of is high; the rest is for reading, it doesn't stop a release. */
function semgrep(d) {
  return (d.results || []).map((r) => {
    const x = r.extra || {}, conf = String((x.metadata || {}).confidence || "").toUpperCase();
    const sure = conf === "HIGH" || conf === "MEDIUM", rule = String(r.check_id).split(".").pop();
    return { id: `semgrep:${rule}:${r.path}`, severity: x.severity === "ERROR" && sure ? "high" : x.severity === "WARNING" && sure ? "moderate" : "low", title: short(`${rule} (${r.path}:${(r.start || {}).line})`) };
  });
}
/** npm audit: its own four levels. */
function audit(d) {
  if (!d.vulnerabilities) throw new Error(`npm audit didn't answer: ${short(JSON.stringify(d), 300)}`);
  return Object.values(d.vulnerabilities).map((v) => ({ id: `npm:${v.name}`, severity: v.severity === "info" ? "low" : v.severity, title: short(`${v.name} ${v.range || ""}${v.fixAvailable ? " (tem correção)" : ""}`) }));
}
/** CodeQL (SARIF): security-severity 9+ critical, 7+ high, 4+ moderate (GitHub's own scale). */
function sarif(d) {
  const out = [];
  for (const run of d.runs || []) {
    const rules = {};
    for (const t of [run.tool.driver, ...(run.tool.extensions || [])]) for (const r of t.rules || []) rules[r.id] = r;
    for (const r of run.results || []) {
      const rule = rules[r.ruleId] || {}, n = Number((rule.properties || {})["security-severity"]);
      if (!Number.isFinite(n)) continue;                                  // quality hints, not security
      const loc = (((r.locations || [])[0] || {}).physicalLocation) || {}, file = (loc.artifactLocation || {}).uri || "?";
      out.push({ id: `codeql:${r.ruleId}:${file}`, severity: n >= 9 ? "critical" : n >= 7 ? "high" : n >= 4 ? "moderate" : "low", title: short(`${r.ruleId} (${file}:${(loc.region || {}).startLine || "?"})`) });
    }
  }
  return out;
}
/** OWASP ZAP baseline. */
function zap(d) {
  return (d.site || []).flatMap((s) => (s.alerts || []).map((a) => ({ id: `zap:${a.pluginid}`, severity: ["low", "low", "moderate", "high"][Number(a.riskcode)] || "low", title: short(`${a.name} (${a.count}x)`) })));
}

function collect(args) {
  const kinds = {};
  const add = (k, list) => { kinds[k] = (kinds[k] || []).concat(list); };
  for (let i = 0; i < args.length; i += 2) {
    const [flag, f] = [args[i], args[i + 1]];
    if (flag === "--semgrep") add("code", semgrep(read(f)));
    else if (flag === "--sarif") {
      const files = fs.readdirSync(f).filter((x) => x.endsWith(".sarif"));
      if (!files.length) throw new Error("CodeQL left no result");
      for (const x of files) add("code", sarif(read(path.join(f, x))));
    } else if (flag === "--audit") add("deps", audit(read(f)));
    else if (flag === "--zap") add("site", zap(read(f)));
    else if (flag === "--outside") add("site", read(f).findings);
    else throw new Error(`unknown option ${flag}`);
  }
  return kinds;
}

/** accepted.json: {id, why, until}: read by a person, with a reason and an end date. After it, it stops releases again. */
function judge(kinds, accepted, today = new Date().toISOString().slice(0, 10)) {
  const ok = new Map(accepted.filter((a) => a.id && a.why && a.until >= today).map((a) => [a.id, a]));
  const out = {}; let blocked = [];
  for (const [k, all] of Object.entries(kinds)) {
    const list = [...new Map(all.map((f) => [f.id, f])).values()].filter((f) => !ok.has(f.id));
    const counts = { critical: 0, high: 0, moderate: 0, low: 0 };
    list.forEach((f) => { counts[f.severity] = (counts[f.severity] || 0) + 1; });
    const serious = list.filter((f) => SERIOUS.has(f.severity));
    out[k] = { counts, findings: serious, accepted: all.filter((f) => ok.has(f.id)).length };
    blocked = blocked.concat(serious);
  }
  return { out, blocked };
}

if (require.main === module) {
  const [outFile, ...args] = process.argv.slice(2);
  const accepted = read(path.join(__dirname, "accepted.json"));
  const { out, blocked } = judge(collect(args), accepted);
  fs.writeFileSync(outFile, JSON.stringify(out, null, 2));
  for (const [k, v] of Object.entries(out)) console.log(`${k}: ${JSON.stringify(v.counts)}${v.accepted ? `, ${v.accepted} accepted` : ""}`);
  for (const f of blocked) console.log(`::error title=${f.severity}::${f.title}`);
  if (blocked.length) { console.log(`${blocked.length} serious problem(s): fix them (critical in 7 days, high in 30) before publishing.`); process.exit(1); }
  console.log("Nothing critical or high.");
}
module.exports = { semgrep, audit, sarif, zap, collect, judge };
