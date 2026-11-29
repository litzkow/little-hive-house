// Every morning (push.js watchPush): a phone of the owners left the notification list, keeps failing, or an admin has
// no phone receiving at all. Which phone, what happened and what to do. For the owners only, in Portuguese.
"use strict";
const F = require("../format");
const Lay = require("../layout");

module.exports = function adminPushWatch(data, { L }) {
  const list = (Array.isArray(data.problems) ? data.problems : []).filter((p) => p && typeof p === "object");
  const n = list.length;
  const working = (Array.isArray(data.working) ? data.working : []).map((w) => F.line(w, 120)).filter(Boolean);
  const title = n === 1 ? "Um aparelho parou de receber as notificações" : n ? `${n} aparelhos pararam de receber as notificações` : "Notificações em dia";
  return {
    subject: n ? `🔕 ${title}` : "🐝 Notificações em dia",
    preheader: n ? F.line(`${list[0].who}: ${list[0].what}`, 160) : "Todos os aparelhos continuam recebendo.",
    audience: "admin",
    blocks: [
      Lay.hero({ eyebrow: "Vigilância diária das notificações", title, lead: n ? ["Os e-mails continuam chegando normalmente. Só a notificação no celular deixou de chegar nestes aparelhos:"] : null }),
      n ? Lay.steps(list.map((p) => ({ title: F.line(p.who, 140) || "Aparelho", body: [F.line(p.what, 300), p.error ? ` Erro: ${F.line(p.error, 200)}.` : ""].join("") }))) : null,
      n ? Lay.h2("O que fazer") : null,
      n ? Lay.p([F.line(list[0].fix, 600)]) : null,
      working.length ? Lay.facts([["Ainda recebem", working.join(" · ")]]) : Lay.p(["Nenhum aparelho está recebendo notificações agora."], { small: true }),
      Lay.buttons([{ href: `${L.adminHome}#settings`, label: "Abrir Configurações no Hive Admin" }]),
      Lay.p(["Este aviso se repete no máximo a cada 3 dias enquanto o problema continuar. O histórico de cada aparelho fica em Configurações › Notificações."], { muted: true, small: true }),
    ].filter(Boolean),
  };
};
