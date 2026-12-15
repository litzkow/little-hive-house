/* Little Hive House admin: Security (functions/security.js adminSecurity). Every 2 weeks, who used the Hive Admin and
   anything odd, with a "Revisei" button; what the automatic scans found and by when it must be fixed; the yearly
   penetration test. Amazon's data protection policy asks for all three. Picks its own language, translate="no". */
(function () {
  'use strict';
  var A = window.LHHAdmin, h = A.h, V = A.VIEWS, ACT = A.ACT;
  var esc = h.esc;
  function T(en, pt) { return h.LANG() === 'pt' ? pt : en; }
  var st = { data: null, err: null, loading: false, busy: false };

  function load(action, args) {
    st.busy = true;
    return h.call('adminSecurity', Object.assign({ action: action || 'view' }, args || {})).then(function (d) { st.data = d; st.err = null; return true; })
      .catch(function (e) { st.err = h.friendlyError(e); if (action && action !== 'view') h.toast(st.err, true); return false; })
      .then(function (ok) { st.busy = false; st.loading = false; if (A.parseHash().view === 'security') { var y = scrollY; h.route(); scrollTo(0, y); } return ok; });
  }
  var day = function (iso) { return iso ? h.fmtDate(/^\d{4}-\d{2}-\d{2}$/.test(iso) ? iso + 'T12:00:00' : iso) : '—'; };
  function plural(n, en1, en2, pt1, pt2) { return n + ' ' + (n === 1 ? T(en1, pt1) : T(en2, pt2)); }

  var KIND = { code: ['Code', 'Código da loja'], deps: ['Third-party parts', 'Peças de terceiros'], site: ['Site, from outside', 'Site, visto de fora'] };

  function facts(s) {
    var x = s.sensitive || {}, li = [];
    (s.people || []).forEach(function (p) { li.push('<b>' + esc(p.who) + '</b>: ' + plural(p.calls, 'action', 'actions', 'ação', 'ações') + T(' on ', ' em ') + plural(p.days, 'day', 'days', 'dia', 'dias')); });
    if (!(s.people || []).length) li.push(T('Nobody used the admin.', 'Ninguém usou o painel.'));
    li.push(T('Shipping labels opened or bought: ', 'Etiquetas abertas ou compradas: ') + '<b>' + (x.labels || 0) + '</b>');
    if (x.refunds) li.push(T('Refunds: ', 'Reembolsos: ') + '<b>' + x.refunds + '</b>');
    if (x.deleted) li.push(T('Orders deleted: ', 'Pedidos apagados: ') + '<b>' + x.deleted + '</b>');
    if (x.grants) li.push(T('Owner access turned on: ', 'Acesso de dono ativado: ') + '<b>' + x.grants + '</b>');
    li.push(T('Refused tries: ', 'Tentativas recusadas: ') + '<b>' + ((s.denied && s.denied.total) || 0) + '</b>');
    if ((s.newNets || []).length) li.push(T('New internet networks: ', 'Redes de internet novas: ') + '<b>' + s.newNets.length + '</b> <span class="muted">(' + T('normal when you travel or use mobile data', 'normal ao viajar ou usar o 5G') + ')</span>');
    return '<ul class="sec-list">' + li.map(function (t) { return '<li>' + t + '</li>'; }).join('') + '</ul>' +
      (s.flags || []).filter(function (f) { return f.level === 'high'; }).map(function (f) { return '<p class="err">' + esc(T(f.en, f.pt)) + '</p>'; }).join('');
  }

  function openReview(r) {
    var b = st.busy ? ' disabled' : '';
    return '<section class="card sec-open"><div class="card-head"><div><h2>' + T('To review', 'Para revisar') + '</h2><p class="sub">' + esc(day(r.from)) + ' – ' + esc(day(r.to)) + '</p></div>' +
      '<span class="sp-pill sec-wait">' + T('Waiting for you', 'Esperando você') + '</span></div>' + facts(r.summary || {}) +
      '<p class="small">' + T('Does everything look like the two of you?', 'Tudo aí parece ter sido feito por vocês dois?') + '</p>' +
      '<div class="row"><button class="btn btn-honey" data-act="secOk" data-id="' + esc(r.id) + '"' + b + '>' + T('Reviewed, all good', 'Revisei, tudo certo') + '</button>' +
      '<button class="btn btn-ghost" data-act="secOdd" data-id="' + esc(r.id) + '"' + b + '>' + T('Something looks odd', 'Algo está estranho') + '</button></div></section>';
  }

  function scanRow(s) {
    var k = KIND[s.kind] || [s.kind, s.kind], cls, txt;
    if (!s.at) { cls = 'low'; txt = T('Not run yet', 'Ainda não rodou'); }
    else if (s.overdue) { cls = 'out'; txt = T('Overdue', 'Atrasado'); }
    else if (s.open.length) { cls = 'low'; txt = plural(s.open.length, 'to fix', 'to fix', 'para corrigir', 'para corrigir'); }
    else if (s.late) { cls = 'low'; txt = T('Needs a new check', 'Precisa checar de novo'); }
    else { cls = 'ok'; txt = T('All good', 'Tudo certo'); }
    return '<li class="sp-' + cls + '"><span><b>' + esc(T(k[0], k[1])) + '</b><small>' + (s.at ? T('checked ', 'checado em ') + esc(day(s.at)) : T('runs by itself twice a month', 'roda sozinho 2 vezes por mês')) + '</small>' +
      s.open.map(function (f) {
        return '<small class="sec-find">' + esc(f.title) + ' · ' + (f.daysLeft < 0 ? T('deadline passed', 'prazo vencido') : T('fix within ', 'corrigir em até ') + plural(f.daysLeft, 'day', 'days', 'dia', 'dias')) + '</small>';
      }).join('') + '</span><span class="sp-pill">' + esc(txt) + '</span></li>';
  }

  V.security = function () {
    if (!st.data && !st.loading && !st.err) { st.loading = true; load('view'); }
    var d = st.data, title = T('Security', 'Segurança');
    var head = '<div class="page-head"><div><p class="eyebrow">' + T('Shop', 'Loja') + '</p><h1>' + title + '</h1>' +
      '<p class="sub">' + T('Every 2 weeks, a summary of who used this app. Read it and tap Reviewed. It takes a minute, and Amazon asks for it.', 'A cada 2 semanas, um resumo de quem usou este app. Leiam e toquem em Revisei. Leva 1 minuto, e a Amazon exige.') + '</p></div></div>';
    if (!d) return { title: title, html: '<div translate="no">' + head + (st.err ? '<p class="err">' + esc(st.err) + '</p>' : '<div class="loading"><span>' + T('Loading…', 'Carregando…') + '</span></div>') + '</div>' };
    var open = d.reviews.filter(function (r) { return r.status === 'open'; }), done = d.reviews.filter(function (r) { return r.status !== 'open'; });
    var top = open.length ? open.map(openReview).join('')
      : '<section class="card"><h2>' + T('Nothing to review', 'Nada para revisar') + '</h2><p class="small muted">' +
        (d.nextReview ? T('Next summary: ', 'Próximo resumo: ') + esc(day(d.nextReview)).replace(/\.$/, '') + '. ' : T('The first summary comes tomorrow morning. ', 'O primeiro resumo sai amanhã de manhã. ')) +
        T('You get a notification.', 'Vocês recebem um aviso no celular.') + '</p></section>';
    var scans = '<section class="card gap-top"><h2>' + T('Automatic checks', 'Checagens automáticas') + '</h2>' +
      '<p class="small muted">' + T('Critical problems must be fixed in 7 days, high ones in 30.', 'Falha crítica precisa ser corrigida em 7 dias, e alta em 30.') + '</p><ul class="sp-buys sec-scans">' + d.scans.map(scanRow).join('') + '</ul></section>';
    var p = d.pentest;
    var pen = '<section class="card gap-top"><div class="card-head"><div><h2>' + T('Yearly penetration test', 'Teste de invasão do ano') + '</h2><p class="sub">' +
      (p ? T('Done on ', 'Feito em ') + esc(day(p.at)) + ' · ' + esc(p.by) + (p.late ? ' · ' + T('time to do it again', 'hora de fazer de novo') : '') : T('Not done yet', 'Ainda não foi feito')) + '</p></div>' +
      '<button class="btn btn-ghost btn-sm" data-act="secPen">' + T('Log a test', 'Registrar teste') + '</button></div></section>';
    var hist = done.length ? '<section class="card gap-top"><h2>' + T('Past reviews', 'Revisões feitas') + '</h2><ul class="sp-buys">' + done.map(function (r) {
      return '<li><span><b>' + esc(day(r.from)) + ' – ' + esc(day(r.to)) + '</b><small>' + T('reviewed on ', 'revisado em ') + esc(day(r.reviewedAt)) + ' · ' + esc(r.reviewedBy || '') + (r.note ? ' · “' + esc(r.note) + '”' : '') + '</small></span>' +
        (r.problem ? '<span class="sp-pill sec-wait">' + T('Odd', 'Estranho') + '</span>' : '') + '</li>';
    }).join('') + '</ul></section>' : '';
    return { title: title, html: '<div translate="no">' + head + top + scans + pen + hist + '</div>' };
  };

  ACT.secOk = function (el) { if (!st.busy) load('confirm', { id: el.getAttribute('data-id') }).then(function (ok) { if (ok) h.toast(T('Saved. See you in 2 weeks.', 'Guardado. Até daqui a 2 semanas.')); }); };
  function ask(title, inner, okText) {
    return new Promise(function (resolve) {
      var d = document.createElement('dialog'); d.className = 'modal'; d.setAttribute('translate', 'no');
      d.innerHTML = '<form method="dialog" class="in"><h2>' + esc(title) + '</h2>' + inner + '<div class="row end"><button class="btn btn-ghost" value="cancel" formnovalidate>' + T('Cancel', 'Cancelar') + '</button><button class="btn btn-honey" value="ok">' + esc(okText) + '</button></div></form>';
      document.body.appendChild(d);
      d.addEventListener('close', function () {
        var out = null;
        if (d.returnValue === 'ok') { out = {}; Array.prototype.forEach.call(d.querySelectorAll('[name]'), function (x) { out[x.name] = x.value.trim(); }); }
        d.remove(); resolve(out);
      });
      if (d.showModal) d.showModal(); else d.setAttribute('open', '');
    });
  }
  ACT.secOdd = function (el) {
    var id = el.getAttribute('data-id');
    ask(T('What looks odd?', 'O que está estranho?'), '<label class="field"><span>' + T('In your words', 'Com as suas palavras') + '</span><textarea class="input" name="note" rows="3" maxlength="1000" required></textarea></label>' +
      '<p class="small">' + T('If somebody else got in, change your Google password now and tell Claude: Amazon must be told within 24 hours.', 'Se alguém entrou no lugar de vocês, troquem já a senha do Google e avisem o Claude: a Amazon precisa ser avisada em até 24 horas.') + '</p>', T('Save', 'Salvar'))
      .then(function (v) { if (v) load('confirm', { id: id, note: v.note, problem: true }); });
  };
  ACT.secPen = function () {
    ask(T('Log a penetration test', 'Registrar teste de invasão'), '<p class="small">' + T('Only a test that was really done, with a report.', 'Só um teste que foi feito de verdade, com relatório.') + '</p>' +
      '<label class="field"><span>' + T('Date', 'Data') + '</span><input class="input" type="date" name="date" required></label>' +
      '<label class="field"><span>' + T('Who did it', 'Quem fez') + '</span><input class="input" name="by" maxlength="120" required></label>' +
      '<label class="field"><span>' + T('Where the report is (optional)', 'Onde está o relatório (opcional)') + '</span><input class="input" name="note" maxlength="500"></label>', T('Save', 'Salvar'))
      .then(function (v) { if (v) load('pentest', v); });
  };
})();
