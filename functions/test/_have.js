"use strict";
/* Is this site file there? (8 Dec 2026) The heavy image folders live in Cloudflare R2, not in the repo: a file not on
   disk counts when tools/r2/manifest.json.gz (what is in R2) lists it. Takes an absolute path inside the repo. */
const fs = require("fs");
const path = require("path");
const zlib = require("zlib");
const ROOT = path.join(__dirname, "..", "..");
let manifest = null;
function have(abs) {
  if (fs.existsSync(abs)) return true;
  if (!manifest) {
    const f = path.join(ROOT, "tools", "r2", "manifest.json.gz");
    manifest = fs.existsSync(f) ? JSON.parse(zlib.gunzipSync(fs.readFileSync(f))) : {};
  }
  return Object.prototype.hasOwnProperty.call(manifest, path.relative(ROOT, abs).split(path.sep).join("/"));
}
module.exports = { have };
