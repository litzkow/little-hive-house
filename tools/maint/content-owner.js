"use strict";
/* Conteúdo: tudo nos Compartilhados fica em nome do Thiago. VALUE "owner" = troca o autor "Claude" pelo do Thiago (copiado de
   um envio dele); VALUE "export:<id>,<id>" = copia os arquivos desses posts para /tmp/content-out (o job põe no ramo content-out);
   VALUE "delete:<id>,<id>" = apaga esses posts e os arquivos (só posts que nunca saíram no Meta). */
const fs = require("fs");
const { Firestore } = require("@google-cloud/firestore");
const { Storage } = require("@google-cloud/storage");
const PROJECT = process.env.PROJECT || "little-hive-house";
const db = new Firestore({ projectId: PROJECT, ignoreUndefinedProperties: true });
const bucket = new Storage({ projectId: PROJECT }).bucket(`${PROJECT}.firebasestorage.app`);
const say = (s) => console.log(`::warning title=conteudo::${String(s).replace(/%/g, "%25").replace(/\n/g, " | ").slice(0, 1800)}`);
const isMe = (by, name) => /claude/i.test(`${by || ""} ${name || ""}`);
(async () => {
  const v = process.env.VALUE || "owner";
  const all = (await db.collection("content").get()).docs;
  if (v === "owner") {
    let owner = null;
    for (const d of all) { const it = d.data(); for (const f of [it, ...(it.files || [])]) if (!owner && f.by && /thiago/i.test(`${f.byName} ${f.by}`)) owner = { by: f.by, byName: f.byName }; }
    if (!owner) throw new Error("não achei envio do Thiago");
    let n = 0;
    for (const d of all) {
      const it = d.data(); const patch = {};
      if (isMe(it.by, it.byName)) Object.assign(patch, owner);
      if ((it.files || []).some((f) => isMe(f.by, f.byName))) patch.files = it.files.map((f) => (isMe(f.by, f.byName) ? { ...f, ...owner } : f));
      if (isMe(it.updatedBy)) patch.updatedBy = owner.by;
      if (Object.keys(patch).length) { await d.ref.set(patch, { merge: true }); n++; say(`${it.title}: agora em nome de ${owner.byName}`); }
    }
    say(`${n} posts passados para ${owner.byName}`);
  } else if (v === "list") {
    /* tudo que está no Conteúdo, uma linha por post: id, status, tipo, data/hora, arquivos, autor, título, nota e começo da legenda */
    const rows = all.map((d) => ({ id: d.id, ...d.data() }))
      .sort((a, b) => String(b.at || "").localeCompare(String(a.at || "")));
    for (const it of rows) {
      const f = (it.files || []).map((x) => (/^video\//.test(x.type || "") ? "V" : "F") + (x.dur ? x.dur + "s" : "")).join("+") || "-";
      say(`${it.id} | ${it.status} | ${it.kind} | ${it.date || "-"} ${it.time || ""} | ${f} | ${it.byName || it.by || "-"} | at ${String(it.at || "").slice(0, 16)} | ${it.title} | nota: ${String(it.notes || "").slice(0, 300)} | leg: ${String(it.caption || "").slice(0, 160)}`);
    }
    say(`${rows.length} posts`);
  } else if (v.startsWith("fix:")) {
    /* VALUE "fix:<base64 JSON [{id, unschedule, notes, products}]>": tira da agenda (volta a pronto, com a nota) e/ou
       escolhe os produtos marcados no post (item.products, como o planner do app: social.js marca esses). */
    const list = JSON.parse(Buffer.from(v.slice(4), "base64").toString("utf8"));
    const byId = new Map(all.map((d) => [d.id, d]));
    for (const x of list) {
      const d = byId.get(x.id);
      if (!d) { say(`${x.id}: não existe`); continue; }
      const it = d.data(), patch = { updatedAt: new Date().toISOString() };
      if (x.unschedule) {
        if (it.sched && ["processing", "done"].includes(it.sched.state)) { say(`${it.title}: já saiu ou está saindo, não deu para tirar`); continue; }
        Object.assign(patch, { sched: null, status: "ready", date: null, time: null });
      }
      if (x.notes) patch.notes = x.notes;
      if (Array.isArray(x.products)) patch.products = x.products.map((rid) => ({ rid }));
      await d.ref.update(patch);
      say(`${it.title}: ${x.unschedule ? "tirado da agenda" : ""}${x.products ? ` produtos: ${x.products.join(", ")}` : ""}`);
    }
  } else if (v === "captions") {
    /* os agendados: legenda inteira (em base64, para não quebrar no log) e os produtos escolhidos no post */
    for (const d of all) {
      const it = d.data();
      if (it.status !== "scheduled" || !it.sched || it.sched.state !== "waiting") continue;
      say(`CAP ${d.id} ${it.date} ${it.time} ${(it.products || []).length} ${Buffer.from(String(it.caption || "")).toString("base64")}`);
    }
  } else if (v.startsWith("schedule:") || v.startsWith("schedule-dry:")) {
    /* agenda vários posts de uma vez, como o botão Agendar do app (functions/content.js "schedule"): na hora, o
       contentPublish publica no Instagram e no Facebook. VALUE "schedule:<base64 JSON [{id, date, time, at, notes}]>"
       (at = a hora em UTC, já calculada). "schedule-dry:" só mostra o que faria. Só posts prontos e sem agendamento. */
    const dry = v.startsWith("schedule-dry:");
    const list = JSON.parse(Buffer.from(v.slice(v.indexOf(":") + 1), "base64").toString("utf8"));
    const byId = new Map(all.map((d) => [d.id, d]));
    const opts = { shareToFeed: true, trial: "", audioName: "", collaborators: [], tags: [], firstComment: "", commentsOff: false, fbCaption: "", fbTitle: "" };
    let n = 0;
    for (const x of list) {
      const d = byId.get(x.id);
      if (!d) { say(`${x.id}: não existe`); continue; }
      const it = d.data();
      if (it.status !== "ready" || (it.sched && ["waiting", "processing", "done"].includes(it.sched.state))) { say(`${it.title}: pulado (status ${it.status}${it.sched ? ", " + it.sched.state : ""})`); continue; }
      if (!(Date.parse(x.at) > Date.now() + 10 * 60000)) { say(`${it.title}: pulado (horário já passou)`); continue; }
      const media = (it.files || []).filter((f) => /^(image|video)\//.test(f.type || ""));
      const vids = media.filter((f) => /^video\//.test(f.type)), imgs = media.filter((f) => /^image\//.test(f.type));
      let files, format;
      if (vids.length === 1 && !imgs.length) { files = vids; format = "reel"; }
      else if (!vids.length && imgs.length) { files = imgs.slice(0, 10); format = "post"; }
      else { say(`${it.title}: pulado (mistura de ${vids.length} vídeos e ${imgs.length} fotos, precisa escolher)`); continue; }
      files = files.map((f) => ({ path: f.path, type: f.type, name: f.name || "", alt: "" }));
      const nets = { instagram: true, facebook: true };
      say(`${dry ? "[teste] " : ""}${it.title}: ${format} com ${files.length} arquivo(s) [${files.map((f) => f.name || f.path.split("/").pop()).join(", ")}] · ${x.date} ${x.time} (NY) · Instagram e Facebook`);
      if (dry) continue;
      await d.ref.update({ status: "scheduled", date: x.date, time: x.time, nets: { ...(it.nets || {}), ...nets }, cover: null, ...(x.notes ? { notes: x.notes } : {}),
        sched: { at: x.at, nets, format, files, path: files[0].path, type: files[0].type, cover: null, offsetMs: null, opts,
          state: "waiting", err: "", done: {}, ig: {}, fb: {}, warns: [], igCreation: "", by: "Thiago" },
        updatedAt: new Date().toISOString() });
      n++;
    }
    say(`${dry ? "teste: " : ""}${n} posts agendados`);
  } else if (v.startsWith("export:")) {
    const ids = v.slice(7).split(","); fs.mkdirSync("/tmp/content-out", { recursive: true }); const man = [];
    for (const d of all.filter((x) => ids.includes(x.id))) {
      const it = d.data(); const files = [];
      for (const [i, f] of (it.files || []).entries()) { const out = `${d.id}-${i}-${f.name}`; await bucket.file(f.path).download({ destination: `/tmp/content-out/${out}` }); files.push(out); }
      man.push({ id: d.id, title: it.title, kind: it.kind, caption: it.caption, notes: it.notes, files });
    }
    fs.writeFileSync("/tmp/content-out/manifest.json", JSON.stringify(man, null, 1)); say(`${man.length} posts exportados`);
  } else if (v.startsWith("notes:")) {
    const map = JSON.parse(Buffer.from(v.slice(6), "base64").toString("utf8"));
    for (const d of all.filter((x) => map[x.id])) { await d.ref.set({ notes: map[d.id] }, { merge: true }); say(`${d.data().title}: ${map[d.id]}`); }
  } else if (v.startsWith("order:")) {
    /* posting order: [{id, notes}], the first one goes on top of Compartilhados (the list is sorted by when it was sent) */
    const list = JSON.parse(Buffer.from(v.slice(6), "base64").toString("utf8")); const base = Date.now();
    for (const [i, o] of list.entries()) {
      const d = all.find((x) => x.id === o.id); if (!d) { say(`${o.id}: não achei`); continue; }
      const it = d.data(); const at = new Date(base - i * 60000).toISOString();
      const files = (it.files || []).map((f, j, arr) => (j === arr.length - 1 ? { ...f, at } : f));
      await d.ref.set({ at, lastFileAt: at, files, ...(o.notes ? { notes: o.notes } : {}) }, { merge: true });
      say(`${i + 1}. ${it.title}${o.notes ? " · " + o.notes : ""}`);
    }
  } else if (v.startsWith("delete:")) {
    const ids = v.slice(7).split(",");
    for (const d of all.filter((x) => ids.includes(x.id))) {
      const it = d.data();
      if (it.status === "posted" || it.status === "scheduled" || Object.keys(it.posted || {}).length) { say(`${it.title}: já saiu ou está agendado, não apaguei`); continue; }
      for (const f of it.files || []) { try { await bucket.file(f.path).delete(); } catch (e) {} }
      await d.ref.delete(); say(`${it.title}: apagado`);
    }
  }
})().catch((e) => { say(`erro: ${e.message}`); process.exit(1); });
