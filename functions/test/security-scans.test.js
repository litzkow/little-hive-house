"use strict";
/* tools/security: what stops a release, and the first day of each problem is never lost. */
const test = require("node:test");
const assert = require("node:assert/strict");
const F = require("../../tools/security/findings");
const { merge } = require("../../tools/security/save");
const O = require("../../tools/security/outside");

const sg = (sev, conf, rule = "x.y.rule") => ({ check_id: rule, path: "functions/a.js", start: { line: 3 }, extra: { severity: sev, metadata: { confidence: conf } } });
test("serious: a sure Semgrep ERROR, npm high or critical, CodeQL 7+, ZAP high", () => {
  assert.deepEqual(F.semgrep({ results: [sg("ERROR", "HIGH"), sg("ERROR", "LOW"), sg("WARNING", "HIGH")] }).map((x) => x.severity), ["high", "low", "moderate"]);
  assert.deepEqual(F.audit({ vulnerabilities: { a: { name: "a", severity: "critical", range: "<2", fixAvailable: true } } }), [{ id: "npm:a", severity: "critical", title: "a <2 (tem correção)" }]);
  assert.throws(() => F.audit({ message: "offline" }), /didn't answer/);
  const rule = (id, n) => ({ id, properties: n == null ? {} : { "security-severity": String(n) } });
  const res = (id) => ({ ruleId: id, locations: [{ physicalLocation: { artifactLocation: { uri: "admin/a.js" }, region: { startLine: 9 } } }] });
  assert.deepEqual(F.sarif({ runs: [{ tool: { driver: { rules: [rule("js/xss", 7.8)] }, extensions: [{ rules: [rule("js/sqli", 9.1), rule("js/style")] }] }, results: ["js/xss", "js/sqli", "js/style"].map(res) }] }).map((x) => x.severity), ["high", "critical"]);
  assert.equal(F.zap({ site: [{ alerts: [{ pluginid: "1", riskcode: "3", name: "n", count: 1 }] }] })[0].severity, "high");
});
test("an accepted problem needs a reason and a date, and comes back after it", () => {
  const k = { code: [{ id: "a", severity: "high", title: "t" }, { id: "a", severity: "high", title: "t" }, { id: "b", severity: "low", title: "u" }] };
  assert.equal(F.judge(k, [], "2026-12-15").blocked.length, 1);
  assert.equal(F.judge(k, [{ id: "a", why: "not used", until: "2027-03-01" }], "2026-12-15").blocked.length, 0);
  assert.equal(F.judge(k, [{ id: "a", why: "not used", until: "2027-03-01" }], "2027-03-02").blocked.length, 1);
  assert.equal(F.judge(k, [{ id: "a", until: "2027-03-01" }], "2026-12-15").blocked.length, 1);
});
test("the first day a problem was seen stays", () => {
  const m = merge({ at: "2026-12-01", findings: [{ id: "a", firstSeen: "2026-11-15" }] }, { counts: {}, findings: [{ id: "a" }, { id: "n" }] }, "2026-12-15");
  assert.deepEqual(m.findings.map((f) => f.firstSeen), ["2026-11-15", "2026-12-15"]);
});
test("from outside: a check that fails is a finding, one without an answer is not a pass", async () => {
  const st = global.setTimeout; global.setTimeout = (f) => st(f, 0);
  try {
    const r = await O.run([["ok", "high", "A", async () => true], ["bad", "critical", "B", async () => false], ["mute", "high", "C", async () => { throw new Error("x"); }]]);
    assert.deepEqual(r.findings, [{ id: "outside:bad", severity: "critical", title: "B" }]); assert.equal(r.unanswered, 1);
  } finally { global.setTimeout = st; }
  const ids = O.checks().map((c) => c[0]); assert.equal(new Set(ids).size, ids.length); assert.ok(ids.includes("db-orders") && ids.includes("db-amazon"));
});
