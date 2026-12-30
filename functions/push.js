"use strict";
/* Phone notifications for the owners (Web Push to the installed Hive Admin app).

   - The VAPID key pair is made once, on first use, with node crypto and kept in meta/vapid. Firestore rules deny every
     client access to meta/*, so the private key never leaves the server (it is not in the repo or in any chat).
   - Each phone that turned notifications on is a doc in adminPush/{sha256(endpoint)} (also server-only) with the
     admin's uid/email and which kinds they want (prefs).
   - mail.send() calls notifyAdmins(kind, data) for every admin_* email, so every alert the shop gets by email also
     arrives as a notification. Never throws: a failed push must not break an order.
   - Sending uses the `web-push` package (VAPID JWT + aes128gcm payload encryption); tests inject a fake sender.
   - Apple (and the other push services) can drop a subscription on their own: an iOS update, Safari data cleared, the
     app unused for a long time. Then a send answers 404/410 and the phone is taken off the list. So:
       · adminPushDevices/{deviceKey} remembers every phone that ever turned notifications on (who, which phone, its
         current subscription, its choices), even after the subscription is gone;
       · adminPushLog keeps one line per removal / restore / replacement (which phone, when, why, the error);
       · every time the app opens on a phone that already allowed notifications it calls {action: "check"}: a missing or
         changed subscription is put back by itself (admin-more.js pushSelfCheck);
       · watchPush() runs every morning: a phone that left the list, keeps failing, or an admin with no phone at all
         gets one email (and a notification to the phones that still work) saying which phone and what to do. */

const crypto = require("crypto");
const deps = require("./deps");
const { nowIso, mailAdmin, fail } = require("./config");
const U = require("./util");

/* email kind -> preference key the owner can switch off in Settings */
const KIND_PREF = {
  admin_new_order: "orders", admin_contact: "messages", admin_suggestion: "messages", admin_quote: "quotes", admin_dispute: "disputes",
  admin_delivery_check: "delivery", admin_delivered: "delivery", admin_tracking: "delivery", admin_site_problem: "orders", admin_payment_hold: "payments", admin_sales_tax: "taxes", admin_newsletter: "messages", admin_return: "orders", admin_supplies: "orders", admin_ads: "orders", admin_social: "messages", admin_photo_swap: "orders", admin_tiktok_custom: "orders", admin_content: "messages", admin_tiktok_post: "messages", admin_amazon: "orders", admin_etsy: "orders", admin_push_watch: null, admin_security: null, push_test: null, push_check: null,
};
const PREFS = ["orders", "payments", "messages", "quotes", "disputes", "delivery", "taxes"];
const COLL = "adminPush";
const DEVICES = "adminPushDevices";
const LOG = "adminPushLog";

let injectedSender = null;
/** Tests: setSender(async (subscription, payloadString, options) => {...}) ; null restores web-push. */
function setSender(fn) { injectedSender = fn; }
function sender() {
  if (injectedSender) return injectedSender;
  const wp = require("web-push");
  return (sub, payload, opts) => wp.sendNotification(sub, payload, opts);
}

const b64u = (buf) => Buffer.from(buf).toString("base64").replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const unb64u = (s) => Buffer.from(String(s).replace(/-/g, "+").replace(/_/g, "/"), "base64");

/** A fresh P-256 VAPID pair in the format web-push and PushManager.subscribe use (base64url, public key uncompressed). */
function generateVapidKeys() {
  const { publicKey, privateKey } = crypto.generateKeyPairSync("ec", { namedCurve: "prime256v1" });
  const pub = publicKey.export({ format: "jwk" });
  const priv = privateKey.export({ format: "jwk" });
  return { publicKey: b64u(Buffer.concat([Buffer.from([4]), unb64u(pub.x), unb64u(pub.y)])), privateKey: priv.d };
}

let cachedKeys = null;
async function vapidKeys() {
  if (cachedKeys) return cachedKeys;
  const ref = deps.db().collection("meta").doc("vapid");
  const snap = await ref.get();
  if (snap.exists && snap.data().publicKey && snap.data().privateKey) return (cachedKeys = snap.data());
  const keys = { ...generateVapidKeys(), createdAt: nowIso() };
  try {
    await ref.create(keys);
    cachedKeys = keys;
  } catch (err) {                       // another instance made them first: use theirs
    const again = await ref.get();
    cachedKeys = again.data();
  }
  return cachedKeys;
}
function resetCache() { cachedKeys = null; }

const money = (n) => `$${Number(n || 0).toFixed(2)}`;
const clip = (s, n) => { const t = String(s || "").replace(/\s+/g, " ").trim(); return t.length > n ? t.slice(0, n - 1) + "…" : t; };
const firstName = (s) => clip(String(s || "").split(/\s+/)[0], 30);

function magnetsOf(items) {
  return (items || []).reduce((n, it) => {
    const q = Number(it.qty) || 1;
    if (it.kind === "design") return n + q;
    if (it.kind === "photos") return n + (Number(it.packSize) || (it.photos || []).length || 0) * q;
    if (it.kind === "package") return n + (Number(it.count || it.size) || 0) * q;
    if (it.kind === "custom") return n + (Number(it.magnets) || 0);
    return n;
  }, 0);
}
const orderUrl = (id) => (id ? `/admin/#order/${encodeURIComponent(id)}` : "/admin/");

/** A carrier scan (English) in a few Portuguese words for the owners; falls back to the status. */
function trackingPt(text, status) {
  const t = String(text || "").toLowerCase();
  if (/out for delivery|with delivery courier|on vehicle for delivery/.test(t) || status === "out_for_delivery") return "Saiu para entrega hoje";
  if (/accept|picked up|in possession|drop(ped)? off|tendered/.test(t)) return "Postado: os Correios (USPS) receberam";
  if (/late|delay/.test(t)) return "Está atrasado";
  if (/arrived at (the )?(post office|unit|delivery)|available for pick ?up|at local post office/.test(t)) return "Chegou na agência que vai entregar";
  if (/arriv/.test(t)) return "Chegou num centro de distribuição";
  if (/depart|left /.test(t)) return "Saiu de um centro de distribuição";
  if (/processed|processing|sort/.test(t)) return "Passou pela triagem";
  if (/in transit|on its way|en route|moving/.test(t)) return "A caminho";
  return status === "pre_transit" ? "Etiqueta criada" : "A caminho";
}

/** The notification text (Portuguese: it is for the owners) for an admin email kind, or null for kinds we don't push. */
function message(kind, data) {
  const d = data || {};
  const o = d.order || {};
  const id = o.id || d.orderId || null;
  const num = o.number || "";
  switch (kind) {
    case "admin_new_order": {
      const m = magnetsOf(o.items);
      const total = o.pricing && o.pricing.total;
      return { title: `🛒 Novo pedido ${num}`.trim(), body: [money(total), m ? `${m} ${m === 1 ? "ímã" : "ímãs"}` : "", clip(o.name, 40)].filter(Boolean).join(" · "),
        url: orderUrl(id), tag: `order-${id || num}`, urgency: "high" };
    }
    case "admin_photo_swap": {
      const sw = d.swap || {};
      if (sw.removed) {
        const off = sw.held ? `${money(sw.saved)} a menos na cobrança` : sw.refundFailed ? `devolva ${money(sw.saved)} pelo botão Reembolsar` : `${money(sw.saved)} devolvidos ao cartão`;
        return { title: `➖ Foto tirada ${num}`.trim(), body: [clip(o.name, 40), `tirou a foto ${sw.n || ""}`.trim(), `agora ${sw.newSize} ímãs`, off].filter(Boolean).join(" · "),
          url: orderUrl(id), tag: `swap-${id || num}-${Date.now()}`, urgency: "high" };
      }
      return { title: `🔄 Foto trocada ${num}`.trim(), body: [clip(o.name, 40), `trocou a foto ${sw.n || ""}`.trim(), sw.rebuilt ? "a folha de impressão já foi refeita" : "refaça a folha de impressão"].filter(Boolean).join(" · "),
        url: orderUrl(id), tag: `swap-${id || num}-${sw.n || ""}`, urgency: "high" };
    }
    case "admin_tiktok_custom": {
      // a TikTok buyer sent the photos / design of their pack on littlehivehouse.com/tiktok (tiktok-custom.js)
      const s = d.sent || {};
      const m = Number(s.magnets) || 0;
      return { title: `${s.kind === "photos" ? "📸 TikTok: chegaram as fotos" : "✏️ TikTok: chegou o design"} ${num}`.trim(),
        body: [clip(o.name, 40), m ? `${m} ${m === 1 ? "ímã" : "ímãs"}` : "", s.left ? `falta ${s.left === 1 ? "mais 1 item" : `mais ${s.left} itens`} do cliente` : "pronto para fazer"].filter(Boolean).join(" · "),
        url: orderUrl(id), tag: `tiktok-custom-${id || num}-${s.index == null ? "" : s.index}`, urgency: "high" };
    }
    case "admin_newsletter":
      return d.mode === "blocked"
        ? { title: "📬 E-mail automático não saiu", body: "Falta o endereço postal da loja (obrigatório nos e-mails de propaganda).", url: "/admin/#newsletter", tag: "newsletter-blocked", urgency: "normal" }
        : { title: "📬 E-mail automático enviado", body: `Foi para ${d.sent || 0} inscritos: ${clip(d.subject, 70)}. Nada a fazer.`, url: "/admin/#newsletter", tag: `newsletter-${Date.now()}`, urgency: "low" };
    case "admin_site_problem": {
      const p = d.problem || d;
      return { title: `⚠️ ${clip(p.title || "Problema no site", 60)}`, body: [p.count > 1 ? `${p.count} vezes` : "", clip(p.msg, 110), clip(p.page, 40)].filter(Boolean).join(" · "),
        url: "/admin/", tag: `site-${p.kind || "problem"}`, urgency: "high" };
    }
    case "admin_contact": {
      const c = d.contact || d;
      return { title: "💬 Mensagem de cliente", body: `${firstName(c.name) || "Alguém"}: ${clip(c.message, 120)}`, url: "/admin/#messages", tag: `msg-${d.messageId || Date.now()}`, urgency: "normal" };
    }
    case "admin_suggestion": {
      const s = d.suggestion || d;
      return { title: "💡 Um cliente mandou uma sugestão", body: `${firstName(s.name) || "Alguém"}: ${clip(s.idea, 120)}`, url: "/admin/#messages?tab=suggestions", tag: `idea-${d.suggestionId || Date.now()}`, urgency: "normal" };
    }
    case "admin_quote": {
      const q = d.quote || d;
      const what = [clip(q.occasion || q.package, 30), q.quantity ? `${q.quantity} ímãs` : ""].filter(Boolean).join(", ");
      return { title: "💍 Pedido de orçamento", body: `${firstName(q.name) || "Um cliente"}${what ? ` · ${what}` : ""}`, url: "/admin/#messages", tag: `quote-${d.quoteId || Date.now()}`, urgency: "normal" };
    }
    case "admin_dispute": {
      const dp = d.dispute || {};
      const due = dp.evidenceDueBy ? new Date(dp.evidenceDueBy).toLocaleDateString("pt-BR", { day: "numeric", month: "short", timeZone: "America/New_York" }) : "";
      return { title: "⚠️ Contestação de pagamento", body: `${num || "Um pedido"} · ${money(dp.amount)}${due ? ` · responda no Stripe até ${due}` : " · responda no Stripe"}`,
        url: orderUrl(id), tag: `dispute-${dp.id || num}`, urgency: "high" };
    }
    case "admin_social":
      return { title: clip(d.title || "📣 Instagram & Facebook", 60), body: clip(d.body, 160), url: "/admin/#messages?tab=social", tag: d.tag || `social-${Date.now()}`, urgency: "normal" };
    case "admin_delivered": {
      const m = magnetsOf(o.items);
      return { title: `✅ Entregue ${num}`.trim(), body: [clip(o.name, 40), m ? `${m} ${m === 1 ? "ímã" : "ímãs"}` : "", "o cliente recebeu o e-mail pedindo avaliação"].filter(Boolean).join(" · "),
        url: orderUrl(id), tag: `delivered-${id || num}`, urgency: "low" };
    }
    case "admin_tracking": {
      const u = d.update || {};
      const eta = u.estimatedDelivery && Number.isFinite(Date.parse(u.estimatedDelivery))
        ? new Date(u.estimatedDelivery).toLocaleDateString("pt-BR", { weekday: "short", day: "numeric", month: "short", timeZone: "America/New_York" }).replace(/\./g, "")
        : "";
      const who = firstName(o.name);
      return { title: `📦 ${num || "Pedido"}${who ? ` · ${who}` : ""}`, body: [trackingPt(u.text, u.status), clip(u.location, 40), eta ? `previsão: ${eta}` : ""].filter(Boolean).join(" · "),
        url: orderUrl(id), tag: `track-${id || num}`, urgency: u.status === "out_for_delivery" ? "high" : "low" };
    }
    case "admin_delivery_check": {
      const n = (d.orders || []).length;
      if (!n) return null;
      const one = n === 1 ? d.orders[0] : null;
      return { title: "📦 Conferir entrega", body: one ? `${one.number}: ${clip(one.issue || `enviado há ${one.days} dias e ainda sem entrega confirmada`, 110)}` : `${n} pedidos enviados ainda sem entrega confirmada`,
        url: one ? orderUrl(one.id) : "/admin/#orders?tab=shipped", tag: "delivery-check", urgency: "normal" };
    }
    case "admin_payment_hold": {
      if (d.mode === "expired") {
        return { title: "❌ Reserva do cartão venceu", body: `${num}: não dá mais para cobrar. Mande um link de pagamento ao cliente.`, url: orderUrl(id), tag: `hold-${id}`, urgency: "high" };
      }
      const h = Math.max(1, Math.round(Number(d.hoursLeft) || 0));
      const left = h >= 36 ? `${Math.round(h / 24)} dias` : h >= 20 ? "1 dia" : `${h} horas`;
      return { title: "⏳ Reserva do cartão vencendo", body: `${num}: vence em ${left}. Envie o pedido ou toque em "Charge now".`, url: orderUrl(id), tag: `hold-${id}`, urgency: "high" };
    }
    case "admin_sales_tax": {
      const p = d.period || {}, s = d.summary || {};
      const zero = !(Number(s.gaSales) > 0) && !(Number(s.gaTax) > 0);
      return { title: `🧾 Sales tax de ${p.label || "o mês passado"}`, body: zero ? `Declarar zerado até ${p.dueLabel || "dia 20"} (sem vendas na Georgia).` : `Declarar ${money(s.gaTax)} até ${p.dueLabel || "dia 20"}. Pague com a conta do banco, não com o cartão (cobra taxa). Passo a passo no e-mail.`,
        url: "/admin/#reports", tag: `sales-tax-${p.year}-${p.month}`, urgency: "normal" };
    }
    case "admin_return": {
      const r = d.ret || {};
      const n = Number(r.magnets) || 0, what = `${n} ${n === 1 ? "ímã" : "ímãs"}`;
      return r.kind === "changed_mind"
        ? { title: "↩️ Devolução iniciada", body: `${r.number || ""} · ${firstName(r.name) || "Cliente"} vai devolver ${what}. O reembolso sai sozinho quando chegar.`, url: "/admin/#returns", tag: `return-${r.id || Date.now()}`, urgency: "normal" }
        : { title: "⚠️ Cliente relatou um problema", body: `${r.number || ""} · ${what} · ${clip(r.reasonLabel, 40)}. Veja as fotos e aprove.`, url: "/admin/#returns", tag: `return-${r.id || Date.now()}`, urgency: "high" };
    }
    case "admin_supplies": {
      const it = d.items || [];
      if (!it.length) return null;
      const names = it.map((x) => x.name).slice(0, 3).join(", ");
      return { title: it.some((x) => x.status === "out") ? "🛒 Material acabando" : "🛒 Hora de comprar material", body: `${names}${it.length > 3 ? ` e mais ${it.length - 3}` : ""}. Veja em Materiais.`,
        url: "/admin/#supplies", tag: "supplies", urgency: "normal" };
    }
    case "admin_ads": {
      if (!d.text) return null;
      return { title: "📣 Anúncios", body: clip(d.text, 170), url: "/admin/#ads", tag: d.tag || "ads", urgency: "normal" };
    }
    case "admin_content": {
      if (!d.text) return null;
      return { title: "🎬 Conteúdo", body: clip(d.text, 170), url: "/admin/#content", tag: d.tag || "content", urgency: "normal" };
    }
    // TikTok automático (tiktok-post.js): a video went to TikTok, landed as a draft, or didn't go
    case "admin_tiktok_post": {
      if (!d.text) return null;
      return { title: "🎵 TikTok", body: clip(d.text, 170), url: "/admin/#ttpost", tag: d.tag || "ttpost", urgency: "normal" };
    }
    case "admin_amazon": {
      if (!d.text) return null;
      return { title: "📦 Amazon", body: clip(d.text, 170), url: "/admin/#amazon", tag: d.tag || "amazon", urgency: "normal" };
    }
    case "admin_etsy": {
      if (!d.text) return null;
      return { title: "🧡 Etsy", body: clip(d.text, 170), url: "/admin/#etsy", tag: d.tag || "etsy", urgency: "normal" };
    }
    case "admin_push_watch": {
      const p = d.problems || [];
      if (!p.length) return null;
      const one = p.length === 1 ? p[0] : null;
      return { title: "🔕 Notificações: um aparelho parou", body: one ? clip(`${one.who}: ${one.what}`, 170) : `${p.length} aparelhos com problema. Veja o e-mail.`, url: "/admin/#settings", tag: "push-watch", urgency: "high" };
    }
    case "admin_security": {
      const t = { review: ["🔐 Resumo de segurança pronto", d.flags ? "Tem algo para olhar com atenção. Abra e toque em Revisei." : "Quem usou o Hive Admin nas últimas 2 semanas. Dê uma olhada e toque em Revisei."],
        remind: ["🔐 Falta revisar a segurança", "O resumo das últimas 2 semanas ainda não foi visto. Leva 1 minuto."],
        deadline: ["🔐 Falha de segurança com prazo", `${Number(d.count) || 1} ${Number(d.count) > 1 ? "falhas precisam" : "falha precisa"} de correção já. Chame o Claude.`] }[d.event];
      if (!t) return null;
      return { title: t[0], body: t[1], url: "/admin/#security", tag: "security", urgency: d.event === "deadline" ? "high" : "normal" };
    }
    case "push_check":
      return { title: "🐝 Notificações em dia", body: "Conferência automática: este aparelho continua recebendo os avisos da loja.", url: "/admin/#settings", tag: "push-check", urgency: "low", silent: true };
    case "push_test":
      return { title: "🐝 Notificações ativadas", body: "É assim que os avisos da Little Hive House vão chegar neste aparelho.", url: "/admin/#settings", tag: "push-test", urgency: "normal" };
    default:
      return null;
  }
}

function wants(doc, kind) {
  const key = KIND_PREF[kind];
  if (key === undefined) return false;
  if (key === null) return true;
  return !(doc.prefs && doc.prefs[key] === false);
}

/* ---------- the phones: registry and log ---------- */
const DEVICE_ID_RE = /^[A-Za-z0-9_-]{8,64}$/;
const deviceKeyOf = (data, subDocId) => (data && DEVICE_ID_RE.test(String(data.deviceId || "")) ? String(data.deviceId) : `sub-${subDocId}`);
const REASONS = {
  "gone-404": "a Apple (ou o navegador) disse que esta inscrição não existe mais (404)",
  "gone-410": "a Apple (ou o navegador) cancelou esta inscrição (410)",
  failures: "20 envios seguidos falharam",
  replaced: "o aparelho fez uma inscrição nova e a antiga saiu",
  "turned-off": "desligado em Configurações neste aparelho",
};
/** One line in adminPushLog. Never throws. */
async function logEvent(event, fields) {
  try {
    await deps.db().collection(LOG).add({ at: nowIso(), event, ...fields });
  } catch (e) { console.warn("[push] log failed", e && e.message); }
}
function describe(data, subDocId) {
  const s = data || {};
  return { subId: subDocId, deviceKey: deviceKeyOf(s, subDocId), device: s.device || "", name: s.name || "", email: s.email || "", uid: s.uid || "", host: s.host || "",
    createdAt: s.createdAt || "", lastSentAt: s.lastSentAt || "", lastSeenAt: s.lastSeenAt || "", failures: Number(s.failures) || 0 };
}
/** Puts the phone in the registry as receiving, with its current subscription doc. */
async function register(subDocId, data, extra) {
  const key = deviceKeyOf(data, subDocId);
  const ref = deps.db().collection(DEVICES).doc(key);
  const cur = (await ref.get()).data() || {};
  await ref.set({ deviceKey: key, deviceId: data.deviceId || "", uid: data.uid || cur.uid || "", email: data.email || cur.email || "", name: data.name || cur.name || "",
    device: data.device || cur.device || "", subId: subDocId, active: true, optedOut: false, prefs: data.prefs || cur.prefs || null,
    since: cur.active && cur.subId === subDocId ? cur.since || nowIso() : nowIso(), lastSeenAt: data.lastSeenAt || cur.lastSeenAt || "",
    removedAt: null, removedReason: null, removedCode: null, removedError: null, alertedAt: null, failAlertedAt: null, ...(extra || {}) }, { merge: true });
  return key;
}
/** Takes a subscription off the list, writing why in the log and in the registry. Never throws. */
async function dropSub(snap, { reason, code, error, keepActive = false, by } = {}) {
  try {
    const s = snap.data() || {};
    await snap.ref.delete();
    const info = describe(s, snap.id);
    await logEvent(reason === "replaced" ? "replaced" : reason === "turned-off" ? "turned-off" : "removed",
      { ...info, reason, why: REASONS[reason] || reason, code: code || null, error: error ? String(error).slice(0, 300) : s.lastError || null, by: by || "server" });
    if (keepActive) return;
    const ref = deps.db().collection(DEVICES).doc(info.deviceKey);
    const cur = (await ref.get()).data() || {};
    if (cur.subId && cur.subId !== snap.id) return;          // the phone already has a newer subscription
    await ref.set({ deviceKey: info.deviceKey, deviceId: s.deviceId || "", uid: info.uid, email: info.email, name: info.name, device: info.device,
      prefs: s.prefs || cur.prefs || null, subId: null, active: false, optedOut: reason === "turned-off", removedAt: nowIso(), removedReason: reason,
      removedCode: code || null, removedError: error ? String(error).slice(0, 300) : s.lastError || null, alertedAt: null, since: cur.since || s.createdAt || "" }, { merge: true });
  } catch (e) { console.warn("[push] drop failed", e && e.message); }
}

/** Sends one payload to one stored subscription doc. Returns "sent" | "gone" | "failed". */
async function deliver(snap, msg, keys) {
  const s = snap.data();
  const sub = { endpoint: s.endpoint, keys: { p256dh: s.keys && s.keys.p256dh, auth: s.keys && s.keys.auth } };
  const payload = JSON.stringify({ title: msg.title, body: msg.body, url: msg.url, tag: msg.tag, ...(msg.silent ? { silent: true } : {}) });
  try {
    await sender()(sub, payload, {
      TTL: 24 * 3600, urgency: msg.urgency || "normal",
      vapidDetails: { subject: `mailto:${mailAdmin() || "support@littlehivehouse.com"}`, publicKey: keys.publicKey, privateKey: keys.privateKey },
    });
    await snap.ref.update({ lastSentAt: nowIso(), failures: 0, lastError: null }).catch(() => {});
    return "sent";
  } catch (err) {
    const code = err && (err.statusCode || err.status);
    const text = String((err && (err.body || err.message)) || err).slice(0, 300);
    if (code === 404 || code === 410) {             // the phone unsubscribed, the app was removed, or Apple dropped it
      await dropSub(snap, { reason: `gone-${code}`, code, error: text });
      return "gone";
    }
    console.warn("[push] send failed", code || "", err && err.message);
    const failures = (Number(s.failures) || 0) + 1;
    if (failures >= 20) await dropSub(snap, { reason: "failures", code: code || null, error: text });
    else await snap.ref.update({ failures, lastError: text.slice(0, 200), lastFailAt: nowIso() }).catch(() => {});
    return "failed";
  }
}

/** Pushes an admin alert to every subscribed phone that wants this kind. Never throws. Returns {sent, gone, failed}. */
/* 9 Dec 2026 (Thiago): no phone notification for each USPS scan nor for "delivered": too confusing. Only the
   warning about a package with a problem (late, stuck, returned) stays. Tracking still shows on the order. */
const MUTED = new Set(["admin_tracking", "admin_delivered"]);

async function notifyAdmins(kind, data, { only, exceptUid } = {}) {
  const out = { sent: 0, gone: 0, failed: 0 };
  if (MUTED.has(kind)) return out;
  try {
    const msg = message(kind, data);
    if (!msg) return out;
    const q = await deps.db().collection(COLL).get();
    const targets = q.docs.filter((d) => (only ? d.id === only : true) && !(exceptUid && d.data().uid === exceptUid) && wants(d.data(), kind));
    if (!targets.length) return out;
    const keys = await vapidKeys();
    const results = await Promise.all(targets.map((d) => deliver(d, msg, keys)));
    results.forEach((r) => { out[r] += 1; });
  } catch (err) {
    console.warn("[push] notifyAdmins failed", kind, err && err.message);
  }
  return out;
}

/* ---------- the callable the admin app uses: adminPush({action, ...}) ---------- */
const subId = (endpoint) => crypto.createHash("sha256").update(String(endpoint)).digest("hex").slice(0, 40);

function cleanSubscription(s) {
  const sub = s && typeof s === "object" ? s : {};
  const endpoint = U.text(sub.endpoint, 1000, { required: true, field: "the subscription" });
  let host = "";
  try { const u = new URL(endpoint); if (u.protocol !== "https:") throw new Error("not https"); host = u.hostname; } catch (e) { fail("invalid-argument", "That notification subscription is not valid."); }
  const keys = sub.keys && typeof sub.keys === "object" ? sub.keys : {};
  const p256dh = U.text(keys.p256dh, 200), auth = U.text(keys.auth, 100);
  if (!/^[A-Za-z0-9_-]{40,}$/.test(p256dh) || !/^[A-Za-z0-9_-]{10,}$/.test(auth)) fail("invalid-argument", "That notification subscription is missing its keys.");
  return { endpoint, host, keys: { p256dh, auth } };
}
function cleanPrefs(p) {
  const out = {};
  for (const k of PREFS) out[k] = !(p && typeof p === "object" && p[k] === false);
  return out;
}

const cleanDeviceId = (v) => (DEVICE_ID_RE.test(String(v || "")) ? String(v) : "");
const whoName = (auth, data) => U.text(String((data && data.name) || (auth.token && auth.token.name) || "").trim().split(/\s+/)[0], 40);

/** Saves this phone's subscription (new or the same one again) and puts the phone in the registry as receiving.
    Another subscription of the same phone (same deviceId) is replaced. Returns {prefs, restored, why}. */
async function saveSub(data, auth, { check = false } = {}) {
  const db = deps.db();
  const sub = cleanSubscription(data && data.subscription);
  const deviceId = cleanDeviceId(data && data.deviceId);
  const id = subId(sub.endpoint);
  const ref = db.collection(COLL).doc(id);
  const snap = await ref.get();
  const cur = snap.exists ? snap.data() : null;
  const at = nowIso();
  const devKey = deviceKeyOf({ deviceId }, id);
  const dev = (await db.collection(DEVICES).doc(devKey).get()).data() || null;
  // the choices: what they sent, else this subscription's, else what this phone had before Apple dropped it
  const prefs = cleanPrefs(data && data.prefs !== undefined ? data.prefs : cur ? cur.prefs : dev ? dev.prefs : null);
  const doc = { ...sub, prefs, uid: auth.uid, email: String(auth.token.email || "").toLowerCase(), name: whoName(auth, data) || (cur && cur.name) || "",
    device: U.text(data && data.device, 80) || (cur && cur.device) || "", deviceId: deviceId || (cur && cur.deviceId) || "",
    appVersion: U.text(data && data.appVersion, 20), createdAt: cur ? cur.createdAt || at : at, updatedAt: at, lastSeenAt: at };
  if (!cur) doc.failures = 0;
  await ref.set(doc, { merge: true });
  // the same phone's older subscriptions go away (the phone made a new one)
  if (doc.deviceId) {
    const olds = await db.collection(COLL).where("deviceId", "==", doc.deviceId).get();
    for (const o of olds.docs) if (o.id !== id) await dropSub(o, { reason: "replaced", keepActive: true, by: doc.email });
  }
  // a subscription from before deviceIds existed lives in the registry under sub-{id}: move it to the phone's key
  if (doc.deviceId && devKey !== `sub-${id}`) {
    const legacy = db.collection(DEVICES).doc(`sub-${id}`);
    if ((await legacy.get()).exists) await legacy.delete();
  }
  await register(id, doc);
  // the same person's same kind of phone that left the list before (e.g. Safari data cleared, so it came back with a new
  // deviceId) is this phone again: it stops counting as missing
  const gone = await db.collection(DEVICES).where("email", "==", doc.email).get();
  for (const g of gone.docs) {
    const x = g.data();
    if (g.id !== deviceKeyOf(doc, id) && !x.active && (x.device || "") === doc.device) await g.ref.delete();
  }
  let restored = false, why = "";
  if (check && !cur) {
    restored = true;
    why = dev && dev.removedReason ? REASONS[dev.removedReason] || dev.removedReason : "este aparelho não estava na lista";
    await logEvent("restored", { ...describe(doc, id), reason: dev && dev.removedReason ? dev.removedReason : "missing", why: `reinscrito sozinho ao abrir o app (${why})`, by: doc.email });
  } else if (check && cur && cur.keys && (cur.keys.p256dh !== sub.keys.p256dh || cur.keys.auth !== sub.keys.auth)) {
    await logEvent("restored", { ...describe(doc, id), reason: "keys-changed", why: "as chaves da inscrição mudaram; atualizadas ao abrir o app", by: doc.email });
  }
  return { prefs, restored, why };
}

async function adminPush(data, auth) {
  U.requireAdmin(auth);
  const action = U.text(data && data.action, 20);
  const db = deps.db();
  if (action === "key") return { publicKey: (await vapidKeys()).publicKey, prefs: PREFS };

  const endpoint = data && (data.endpoint || (data.subscription && data.subscription.endpoint));
  if (action === "status") {
    if (!endpoint) return { subscribed: false, prefs: cleanPrefs(null) };
    const snap = await db.collection(COLL).doc(subId(endpoint)).get();
    return snap.exists ? { subscribed: true, prefs: cleanPrefs(snap.data().prefs) } : { subscribed: false, prefs: cleanPrefs(null) };
  }
  if (action === "subscribe") {
    const r = await saveSub(data, auth);
    return { ok: true, subscribed: true, prefs: r.prefs };
  }
  if (action === "check") {
    // the app opened on a phone that already allowed notifications: make sure the server still has this subscription
    const r = await saveSub({ ...data, prefs: undefined }, auth, { check: true });
    return { ok: true, subscribed: true, prefs: r.prefs, restored: r.restored, why: r.why };
  }
  if (action === "unsubscribe") {
    if (endpoint) {
      const snap = await db.collection(COLL).doc(subId(endpoint)).get();
      if (snap.exists) await dropSub(snap, { reason: "turned-off", by: String(auth.token.email || "").toLowerCase() });
    }
    return { ok: true, subscribed: false };
  }
  if (action === "test") {
    if (!endpoint) fail("invalid-argument", "Turn notifications on first.");
    const id = subId(endpoint);
    const r = await notifyAdmins("push_test", {}, { only: id });
    if (!r.sent) fail("unavailable", r.gone ? "This phone is no longer subscribed. Turn notifications on again." : "The test notification could not be sent. Try again in a minute.");
    return { ok: true };
  }
  if (action === "log") {
    // Settings: the phones and the last things that happened to them
    const [devs, log] = await Promise.all([db.collection(DEVICES).get(), db.collection(LOG).orderBy("at", "desc").limit(200).get()]);
    const phones = devs.docs.map((d) => { const x = d.data(); return { key: d.id, device: x.device || "", name: x.name || "", email: x.email || "", active: !!x.active, optedOut: !!x.optedOut,
      removedAt: x.removedAt || null, removedReason: x.removedReason || null, why: x.removedReason ? REASONS[x.removedReason] || x.removedReason : "", lastSeenAt: x.lastSeenAt || null }; })
      .sort((a, b) => Number(b.active) - Number(a.active) || String(a.email).localeCompare(String(b.email)));
    const events = log.docs.map((d) => d.data()).sort((a, b) => String(b.at).localeCompare(String(a.at))).slice(0, 20)
      .map((e) => ({ at: e.at, event: e.event, device: e.device || "", name: e.name || "", email: e.email || "", why: e.why || "", code: e.code || null, error: e.error ? String(e.error).slice(0, 140) : "" }));
    return { phones, events };
  }
  fail("invalid-argument", "Unknown action.");
}

/* ---------- every morning: is every admin's phone still on the list? ---------- */
const DAY = 86400000;
const PROBE_AFTER = 3 * DAY;       // a phone that got nothing for 3 days gets one quiet check notification
const REALERT_AFTER = 3 * DAY;     // the same problem is repeated at most every 3 days
const KEEP_LOG = 180 * DAY;
const ago = (iso, now) => (iso ? now - Date.parse(iso) : Infinity);
const fmtDay = (iso) => (iso ? new Date(iso).toLocaleString("pt-BR", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit", timeZone: "America/New_York" }) : "");
function whoOf(x) {
  const dev = x.device || "aparelho";
  const person = x.name || (x.email ? x.email.split("@")[0] : "");
  return person ? `${dev} de ${person}${x.email ? ` (${x.email})` : ""}` : dev;
}
const FIX_OPEN = "Abra o Hive Admin nesse aparelho (pelo ícone na tela de início): ele se inscreve de novo sozinho e avisa na tela. Se não voltar em 1 minuto, vá em Configurações › Notificações e toque em Ligar notificações. Se lá disser que estão bloqueadas, abra os Ajustes do iPhone › Notificações › Hive Admin › Permitir notificações.";

async function watchPush({ now = Date.now() } = {}) {
  const db = deps.db();
  const out = { probed: 0, problems: [], phones: 0, removedLog: 0 };
  // 1. every subscription is in the registry (the ones from before the registry existed too)
  let subs = (await db.collection(COLL).get()).docs;
  const devSnap = await db.collection(DEVICES).get();
  const devs = new Map(devSnap.docs.map((d) => [d.id, d.data()]));
  for (const s of subs) {
    const key = deviceKeyOf(s.data(), s.id);
    const dv = devs.get(key);
    if (!dv || !dv.active || dv.subId !== s.id) { await register(s.id, s.data()); devs.set(key, (await db.collection(DEVICES).doc(key).get()).data()); }
  }
  // 2. a quiet check to the phones that got nothing for a while: a dead subscription only shows itself when we send
  const toProbe = subs.filter((s) => ago(s.data().lastSentAt, now) > PROBE_AFTER && ago(s.data().createdAt, now) > DAY);
  if (toProbe.length) {
    const keys = await vapidKeys();
    const msg = message("push_check", {});
    for (const s of toProbe) { await deliver(s, msg, keys); out.probed += 1; }
    subs = (await db.collection(COLL).get()).docs;
  }
  // 3. what is wrong
  const fresh = new Map((await db.collection(DEVICES).get()).docs.map((d) => [d.id, d.data()]));
  const alerts = [];
  for (const [key, d] of fresh) {
    if (d.active || d.optedOut) continue;
    if (ago(d.alertedAt, now) < REALERT_AFTER) continue;
    alerts.push({ key, field: "alertedAt", who: whoOf(d), email: d.email || "", what: `saiu da lista${d.removedAt ? ` em ${fmtDay(d.removedAt)}` : ""}: ${REASONS[d.removedReason] || d.removedReason || "motivo não registrado"}.`,
      error: d.removedError || "", fix: FIX_OPEN });
  }
  for (const s of subs) {
    const x = s.data();
    if (!(Number(x.failures) > 0) || ago(x.lastSentAt, now) < DAY) continue;
    const key = deviceKeyOf(x, s.id), d = fresh.get(key) || {};
    if (ago(d.failAlertedAt, now) < REALERT_AFTER) continue;
    alerts.push({ key, field: "failAlertedAt", who: whoOf(x), email: x.email || "", what: `parou de receber: ${x.failures} ${x.failures === 1 ? "envio falhou" : "envios seguidos falharam"}${x.lastFailAt ? `, o último em ${fmtDay(x.lastFailAt)}` : ""}.`,
      error: x.lastError || "", fix: FIX_OPEN });
  }
  // an admin with no phone receiving at all (also covers phones removed before this registry existed)
  const receiving = new Set(subs.map((s) => String(s.data().email || "").toLowerCase()).filter(Boolean));
  const known = new Set([...fresh.values()].map((d) => String(d.email || "").toLowerCase()).filter(Boolean));
  const watch = (await db.collection("meta").doc("pushWatch").get()).data() || {};
  const noneAlerted = { ...(watch.noneAlerted || {}) };
  for (const email of new Set([...require("./config").adminEmails(), ...known])) {
    if (receiving.has(email)) { delete noneAlerted[email]; continue; }
    // already explained (now or in an earlier email) by the phone of hers/his that left the list
    // or she/he turned it off on purpose
    if ([...fresh.values()].some((d) => String(d.email || "").toLowerCase() === email && !d.active)) continue;
    if (ago(noneAlerted[email], now) < REALERT_AFTER) continue;
    alerts.push({ none: email, who: email, email, what: "nenhum aparelho desta pessoa está recebendo notificações.", error: "", fix: `No celular dessa pessoa: ${FIX_OPEN}` });
  }
  out.phones = subs.length;
  out.problems = alerts.map((a) => ({ who: a.who, what: a.what, error: a.error, fix: a.fix }));
  // 4. one email (the phones that still work get it as a notification too, through mail.send)
  if (alerts.length) {
    const working = subs.map((s) => whoOf(s.data()));
    let sent = false;
    try {
      const r = await require("./mail").send({ to: mailAdmin(), kind: "admin_push_watch", data: { problems: out.problems, working, checkedAt: new Date(now).toISOString() } });
      sent = !r || !r.skipped || r.reason === "no key";
    } catch (e) { console.warn("[push] watch mail failed", e && e.message); }
    if (sent) {
      const stamp = new Date(now).toISOString();
      for (const a of alerts) {
        if (a.key) await db.collection(DEVICES).doc(a.key).set({ [a.field]: stamp }, { merge: true });
        if (a.none) noneAlerted[a.none] = stamp;
      }
    }
  }
  await db.collection("meta").doc("pushWatch").set({ lastRun: new Date(now).toISOString(), phones: subs.length, problems: alerts.length, probed: out.probed, noneAlerted }, { merge: true });
  // 5. the log keeps 180 days
  const old = await db.collection(LOG).where("at", "<=", new Date(now - KEEP_LOG).toISOString()).get();
  for (const d of old.docs) { await d.ref.delete(); out.removedLog += 1; }
  return out;
}

module.exports = { MUTED, notifyAdmins, message, trackingPt, adminPush, watchPush, REASONS, setSender, generateVapidKeys, vapidKeys, resetCache, subId, KIND_PREF, PREFS, magnetsOf };
