/* Little Hive House: the site's heavy images, kept in Cloudflare R2 (bucket lhh-assets), Dec 2026.
   The worker runs on littlehivehouse.com only for the image folders (routes in Cloudflare: assets/print, assets/art,
   assets/feed, assets/occasions, assets/email, etsy, tiktok), so every address stays the same and Amazon, Etsy,
   TikTok and Meta keep their links.
   - In R2: served from there.
   - Not yet: copied once from the repo (public, raw.githubusercontent.com) into R2, then served. So new images the
     tools commit show up by themselves, with no upload step and no keys.
   - Changed in the repo: every few hours a copy is checked against the repo (a cheap "has it changed?" request) and
     replaced if it did.
   - Anything that fails: the site itself (GitHub Pages), as before.
   Binding: BUCKET = lhh-assets. Source in the repo: tools/r2/worker.js (pasted into the Cloudflare dashboard). */
const RAW = "https://raw.githubusercontent.com/litzkow/little-hive-house/main/";
const CHECK_EVERY = 6 * 3600;    // seconds between "has it changed?" checks of one file
const TYPES = {
  webp: "image/webp", jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", gif: "image/gif", svg: "image/svg+xml",
  pdf: "application/pdf", json: "application/json", mp4: "video/mp4", webm: "video/webm", txt: "text/plain; charset=utf-8",
  html: "text/html; charset=utf-8", css: "text/css", js: "text/javascript", csv: "text/csv", xml: "application/xml",
};
const typeOf = (key) => TYPES[(key.split(".").pop() || "").toLowerCase()] || "application/octet-stream";
const rawUrl = (key) => RAW + key.split("/").map(encodeURIComponent).join("/");

async function pull(env, key, etag) {
  const res = await fetch(rawUrl(key), { headers: etag ? { "if-none-match": etag } : {} });
  if (res.status === 304 || !res.ok) return null;
  const body = await res.arrayBuffer();
  return env.BUCKET.put(key, body, {
    httpMetadata: { contentType: typeOf(key), cacheControl: "public, max-age=3600" },
    customMetadata: { rawEtag: res.headers.get("etag") || "" },
  });
}

function serve(obj, req) {
  const h = new Headers();
  obj.writeHttpMetadata(h);
  h.set("etag", obj.httpEtag);
  h.set("access-control-allow-origin", "*");
  h.set("x-lhh-from", "r2");
  if (!h.get("content-type")) h.set("content-type", "application/octet-stream");
  return new Response(req.method === "HEAD" ? null : obj.body, { headers: h });
}

async function checkLater(env, key, obj) {
  // at most one check per file every CHECK_EVERY seconds (remembered in the edge cache)
  const mark = new Request("https://lhh-check.invalid/" + encodeURIComponent(key));
  if (await caches.default.match(mark)) return;
  await caches.default.put(mark, new Response("1", { headers: { "cache-control": `max-age=${CHECK_EVERY}` } }));
  await pull(env, key, obj.customMetadata && obj.customMetadata.rawEtag);
}

export default {
  async fetch(req, env, ctx) {
    if (req.method !== "GET" && req.method !== "HEAD") return fetch(req);
    try {
      const key = decodeURIComponent(new URL(req.url).pathname.replace(/^\/+/, ""));
      if (!key || key.includes("..")) return fetch(req);
      if (key.startsWith("m/")) { const page = key.endsWith(".html") ? await env.BUCKET.get(key) : null; return page ? serve(page, req) : fetch(req); }
      let obj = await env.BUCKET.get(key);
      if (obj) {
        ctx.waitUntil(checkLater(env, key, obj).catch(() => {}));
        return serve(obj, req);
      }
      if (await pull(env, key)) {
        obj = await env.BUCKET.get(key);
        if (obj) return serve(obj, req);
      }
    } catch (e) {
      // fall through to the site
    }
    return fetch(req);
  },
};
