/* Little Hive House admin: Amazon (functions/amazon.js). The app "Hive Admin" in Amazon's Solution Provider Portal links
   the Amazon Handmade store to the Hive Admin: its keys are pasted here once, checked with Amazon and kept on the shop's
   server, never shown again. Then the collections (functions/amazon-listings.js): checked with Amazon in test mode and
   published, both in the background (one tap, a notification when done). The screen picks its own language (T(en, pt)),
   translate="no". */
(function () {
  'use strict';
  var A = window.LHHAdmin, h = A.h, V = A.VIEWS, ACT = A.ACT;
  var esc = h.esc, icon = h.icon;
  function T(en, pt) { return h.LANG() === 'pt' ? pt : en; }
  function errText(e) {
    var msg = String((e && e.message) || '').replace(/^Firebase:\s*/, '');
    var m = /^Amazon:\s*([\s\S]*)$/.exec(msg);
    if (m) return T('Amazon refused: ', 'A Amazon recusou: ') + m[1];
    if (/Client identifier/.test(msg)) return T(msg, 'Isso não é o Client identifier do app (começa com amzn1.application-oa2-client.).');
    if (/Client secret/.test(msg)) return T(msg, 'Cole também o Client secret do app.');
    if (/refresh token/.test(msg)) return T(msg, 'Isso não é o refresh token do “Authorize app” (começa com Atzr|).');
    return h.friendlyError(e);
  }
  var st = { data: null, loading: false, err: '', busy: false, form: {}, list: null, loadingList: false, queuing: false, open: {} };
  function load() {
    if (st.loading) return;
    st.loading = true;
    h.call('adminAmazon', { action: 'status' }).then(function (d) { st.data = d; st.err = ''; })
      .catch(function (e) { st.err = errText(e); })
      .then(function () { st.loading = false; if (A.parseHash().view === 'amazon') h.route(); });
  }
  function connectForm() {
    return '<section class="card"><div class="card-head"><h2>' + T('Connect Amazon', 'Conectar a Amazon') + '</h2></div>' +
      '<ol class="steps small">' +
      '<li>' + T('Open <b>solutionproviderportal.amazon.com</b> and sign in.', 'Abra <b>solutionproviderportal.amazon.com</b> e entre.') + '</li>' +
      '<li>' + T('Next to the app <b>Hive Admin</b>, under <b>LWA credentials</b>, tap <b>View</b>. Copy the <b>Client identifier</b> and the <b>Client secret</b> into the boxes below.',
        'Ao lado do app <b>Hive Admin</b>, em <b>LWA credentials</b>, toque em <b>View</b>. Copie o <b>Client identifier</b> e o <b>Client secret</b> para as caixas abaixo.') + '</li>' +
      '<li>' + T('In the arrow next to <b>Edit App</b>, choose <b>Authorize app</b> › <b>Authorize app</b>. Copy the <b>Refresh token</b> (starts with Atzr|) into the last box.',
        'Na setinha ao lado de <b>Edit App</b>, escolha <b>Authorize app</b> › <b>Authorize app</b>. Copie o <b>Refresh token</b> (começa com Atzr|) para a última caixa.') + '</li>' +
      '<li>' + T('Tap Connect. The keys stay on the shop’s server and are never shown again; don’t send them in chats or emails.',
        'Toque em Conectar. As chaves ficam no servidor da loja e não aparecem de novo; não mande em chat nem e-mail.') + '</li></ol>' +
      '<form id="az-form" class="stack" autocomplete="off">' +
      '<label class="field"><span>Client identifier</span><input class="input" name="clientId" autocomplete="off" autocapitalize="off" spellcheck="false" value="' + esc(st.form.clientId || '') + '"></label>' +
      '<label class="field"><span>Client secret</span><input class="input" name="clientSecret" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" value="' + esc(st.form.clientSecret || '') + '"></label>' +
      '<label class="field"><span>Refresh token</span><textarea class="input" name="refreshToken" rows="3" autocomplete="off" autocapitalize="off" spellcheck="false">' + esc(st.form.refreshToken || '') + '</textarea></label>' +
      '<p><button class="btn btn-honey" type="button" data-act="amazonConnect"' + (st.busy ? ' disabled' : '') + '>' + (st.busy ? T('Checking with Amazon…', 'Conferindo com a Amazon…') : T('Connect', 'Conectar')) + '</button></p>' +
      '</form></section>';
  }
  function connected(d) {
    return '<section class="card"><div class="card-head"><h2>' + T('Connection', 'Conexão') + '</h2></div>' +
      '<p class="ok">' + icon('check') + ' ' + T('Connected to ', 'Conectado à loja ') + '<b>' + esc(d.store || 'Little Hive House') + '</b> (amazon.com)</p>' +
      links(d) +
      '<p class="small muted">' + T('Seller ID ', 'ID de vendedor ') + esc(d.sellerId || '') + ' · <button class="linkish small" data-act="amazonDisconnect">' + T('Disconnect', 'Desconectar') + '</button></p></section>';
  }
  /* the shop's own places on Amazon: Seller Central (the same account as the Amazon Seller app) and the shop as buyers see it */
  function links(d) {
    var sc = 'https://sellercentral.amazon.com';
    var a = function (href, en, pt) { return '<a class="btn btn-ghost btn-sm" href="' + href + '" target="_blank" rel="noopener">' + T(en, pt) + ' ' + icon('external') + '</a>'; };
    return '<p class="tt-links">' +
      a(sc + '/home', 'Open Seller Central', 'Abrir a Seller Central') +
      a(sc + '/orders-v3', 'Orders', 'Pedidos') +
      a(sc + '/myinventory/inventory', 'Listings', 'Anúncios') +
      a(sc + '/sbr/ref=xx_shipset_dnav_xx#shipping_templates', 'Shipping rates', 'Frete') +
      a(sc + '/payments/dashboard/index.html', 'Payments', 'Pagamentos') +
      a('https://www.amazon.com/sp?seller=' + encodeURIComponent(d.sellerId || ''), 'See the shop on Amazon', 'Ver a loja na Amazon') + '</p>' +
      '<p class="tiny muted">' + T('Seller Central opens with the shop’s Amazon account, the same as the Amazon Seller app (App Store / Google Play).',
        'A Seller Central abre com a conta da loja na Amazon, a mesma do app Amazon Seller (App Store / Google Play).') + '</p>';
  }

  /* ---------- the collections on Amazon ---------- */
  function loadList(refresh) {
    if (st.loadingList) return;
    st.loadingList = true;
    h.call('adminAmazon', { action: 'listings', refresh: !!refresh }).then(function (d) { st.list = d; })
      .catch(function (e) { h.toast(errText(e), true); if (!st.list) st.list = { collections: [] }; })
      .then(function () { st.loadingList = false; if (A.parseHash().view === 'amazon') h.route(); });
  }
  var STATE = {
    live: ['On sale', 'À venda', 'ok'],
    sent: ['Amazon is setting it up', 'Em preparo na Amazon', 'warn'],
    update: ['New designs to send', 'Designs novos para enviar', 'warn'],
    issues: ['Needs a fix', 'Precisa de ajuste', 'err'],
    checkedOk: ['Ready to publish', 'Pronto para publicar', 'ok'],
    checkedBad: ['Needs a fix', 'Precisa de ajuste', 'err'],
    '': ['Not checked', 'Não conferido', '']
  };
  function stateOf(c) {
    if (c.state === 'live' || c.state === 'sent' || c.state === 'issues' || c.state === 'update') return c.state;
    if (c.checked === 'ok') return 'checkedOk';
    if (c.checked === 'issues') return 'checkedBad';
    return '';
  }
  function issuesHtml(c) {
    if (!(c.issues || []).length || !st.open[c.id]) return '';
    return '<ul class="az-issues small">' + c.issues.map(function (x) {
      return '<li class="' + (x.severity === 'ERROR' ? 'az-err' : 'muted') + '">' + (x.severity === 'ERROR' ? T('Error', 'Erro') : T('Warning', 'Aviso')) +
        (x.count > 1 ? ' (' + x.count + T(' listings', ' anúncios') + ')' : '') + ': ' + esc(x.message) + '</li>';
    }).join('') + '</ul>';
  }
  function queueHtml(q) {
    var what = q.mode === 'check' ? T('Checking', 'Conferindo') : T('Publishing', 'Publicando');
    return '<div class="az-queue"><p><b>' + what + ' ' + (q.done || 0) + T(' of ', ' de ') + q.total + T(' collections…', ' coleções…') + '</b></p>' +
      '<p class="small muted">' + T('It runs on the shop’s server: you can close the app. It starts within 10 minutes and you get a notification when it’s done.',
        'Roda no servidor da loja: pode fechar o app. Começa em até 10 minutos e chega um aviso no celular quando terminar.') + '</p>' +
      '<p><button class="btn btn-sm" data-act="amazonReload">' + icon('refresh') + T('Update', 'Atualizar') + '</button></p></div>';
  }
  function listings() {
    var d = st.list;
    if (!d) {
      loadList(false);
      return '<section class="card"><div class="card-head"><h2>' + T('Collections', 'Coleções') + '</h2></div><div class="loading"><span>' + T('Loading…', 'Carregando…') + '</span></div></section>';
    }
    var cols = d.collections || [];
    var designs = cols.reduce(function (a, c) { return a + (c.designs || 0); }, 0);
    var counts = { live: 0, sent: 0, bad: 0, ok: 0, none: 0 };
    cols.forEach(function (c) {
      var s = stateOf(c);
      if (s === 'live') counts.live++; else if (s === 'sent') counts.sent++; else if (s === 'issues' || s === 'checkedBad') counts.bad++; else if (s === 'checkedOk') counts.ok++; else counts.none++;
    });
    var toPublish = cols.filter(function (c) { var s = stateOf(c); return s !== 'live' && s !== 'sent'; }).length;
    var price = d.price ? '$' + Number(d.price).toFixed(2) : '';
    var actions = d.queue ? queueHtml(d.queue)
      : '<div class="az-acts">' +
        '<button class="btn" data-act="amazonQueue" data-mode="check"' + (st.queuing ? ' disabled' : '') + '>' + icon('check') + T('Check everything with Amazon', 'Conferir tudo com a Amazon') + '</button>' +
        (toPublish ? '<button class="btn btn-honey" data-act="amazonQueue" data-mode="publish"' + (st.queuing ? ' disabled' : '') + '>' + icon('shop') + T('Publish the ' + toPublish + ' collections', 'Publicar as ' + toPublish + ' coleções') + '</button>' : '') +
        '<button class="btn" data-act="amazonCleanTm"' + (st.cleaning ? ' disabled' : '') + '>' + icon('trash') + (st.cleaning ? T('Removing…', 'Tirando…') : T('Remove trademarked names from Amazon', 'Tirar da Amazon os nomes de marca')) + '</button>' +
        '</div><p class="tiny muted">' + T('Checking is a test: Amazon reads every listing and says what it would refuse, nothing is created. Publishing puts them on sale.',
          'Conferir é um teste: a Amazon lê cada anúncio e diz o que recusaria, nada é criado. Publicar põe à venda.') + '</p>';
    var list = cols.map(function (c) {
      var k = stateOf(c), s = STATE[k];
      var pill = k === 'live' && c.asin
        ? '<a class="pill ok" href="https://www.amazon.com/dp/' + esc(c.asin) + '" target="_blank" rel="noopener">' + esc(T(s[0], s[1])) + ' ' + icon('external') + '</a>'
        : (c.issues || []).length
          ? '<button class="pill ' + s[2] + '" data-act="amazonIssues" data-id="' + esc(c.id) + '">' + esc(T(s[0], s[1])) + ' ' + (st.open[c.id] ? '▴' : '▾') + '</button>'
          : '<span class="pill ' + s[2] + '">' + esc(T(s[0], s[1])) + '</span>';
      return '<li class="et-row az-row"><div><b>' + esc(c.name) + '</b><span class="small muted"> · ' + c.designs + ' designs</span>' +
        (c.error ? '<div class="small err">' + esc(errText({ message: c.error })) + '</div>' : '') + issuesHtml(c) + '</div>' + pill + '</li>';
    }).join('');
    var pl = function (n, en1, enN, pt1, ptN) { return n ? n + ' ' + (n === 1 ? T(en1, pt1) : T(enN, ptN)) : ''; };
    var sum = [pl(counts.live, 'on sale', 'on sale', 'à venda', 'à venda'), pl(counts.sent, 'being set up', 'being set up', 'em preparo', 'em preparo'),
      pl(counts.ok, 'ready', 'ready', 'pronta', 'prontas'), pl(counts.bad, 'needs a fix', 'need a fix', 'precisa de ajuste', 'precisam de ajuste'),
      pl(counts.none, 'not checked', 'not checked', 'sem conferir', 'sem conferir')]
      .filter(Boolean).join(' · ');
    return '<section class="card"><div class="card-head"><div><h2>' + T('Collections', 'Coleções') + '</h2><p class="sub">' +
      T(cols.length + ' collections, ' + designs + ' designs, ' + price + ' each on Amazon (the site’s $' + d.sitePrice + ' plus about 20%, for Amazon’s 15% fee). Each collection is one listing with its designs as options; Faith in English, Spanish and Portuguese.',
        cols.length + ' coleções, ' + designs + ' designs, ' + price + ' cada na Amazon (os $' + d.sitePrice + ' do site mais uns 20%, por causa da comissão de 15% da Amazon). Cada coleção é um anúncio com os designs como opções; Faith em inglês, espanhol e português.') +
      '</p></div></div>' +
      (sum ? '<p class="small"><b>' + esc(sum) + '</b></p>' : '') + actions + '<ul class="et-list">' + list + '</ul></section>';
  }
  V.amazon = function () {
    if (!st.data && !st.err) load();
    var d = st.data;
    var body = st.err ? '<p class="err">' + esc(st.err) + '</p>'
      : !d ? '<div class="loading"><span>' + T('Loading…', 'Carregando…') + '</span></div>'
      : d.connected ? connected(d) + listings() : connectForm();
    var html = '<div translate="no" class="az-page"><div class="page-head"><div><p class="eyebrow">' + T('Sales channels', 'Canais de venda') + '</p><h1>Amazon</h1>' +
      '<p class="sub">' + T('The Little Hive House store on Amazon Handmade, run from here.', 'A loja Little Hive House no Amazon Handmade, cuidada daqui.') + '</p></div></div>' + body + '</div>';
    return { title: 'Amazon', html: html };
  };
  ACT.amazonConnect = function () {
    var f = document.getElementById('az-form'); if (!f) return;
    var v = { clientId: f.clientId.value, clientSecret: f.clientSecret.value, refreshToken: f.refreshToken.value };
    st.form = v;   /* a refusal keeps what was pasted, to fix only the wrong box */
    st.busy = true; st.err = ''; h.route();
    h.call('adminAmazon', { action: 'connect', clientId: v.clientId, clientSecret: v.clientSecret, refreshToken: v.refreshToken })
      .then(function (d) { st.data = d; st.form = {}; h.toast(T('Amazon connected.', 'Amazon conectada.')); })
      .catch(function (e) { h.toast(errText(e), true); })
      .then(function () { st.busy = false; h.route(); });
  };
  ACT.amazonReload = function () { loadList(true); h.route(); };
  ACT.amazonIssues = function (el) { var id = el.getAttribute('data-id'); st.open[id] = !st.open[id]; h.route(); };
  // 8 Dec 2026: deletes at once every Amazon listing whose name is also a trademark (Winnie-the-Pooh, Contigo...)
  ACT.amazonCleanTm = function () {
    st.cleaning = true; h.route();
    h.call('adminAmazon', { action: 'cleanTrademarks' }).then(function (r) {
      h.toast(T(r.removed + ' removed from Amazon (' + r.skus + ' checked).', r.removed + ' tirados da Amazon (' + r.skus + ' conferidos).'));
    }).catch(function (e) { h.toast(errText(e), true); })
      .then(function () { st.cleaning = false; h.route(); });
  };
  ACT.amazonQueue = function (el) {
    var mode = el.getAttribute('data-mode');
    var go = function () {
      st.queuing = true; h.route();
      h.call('adminAmazon', { action: 'queue', mode: mode }).then(function (q) {
        if (st.list) st.list.queue = q;
        h.toast(mode === 'check' ? T('Check started. You get a notification when it’s done.', 'Conferência começou. Chega um aviso quando terminar.')
          : T('Publishing started. You get a notification when it’s done.', 'Publicação começou. Chega um aviso quando terminar.'));
      }).catch(function (e) { h.toast(errText(e), true); })
        .then(function () { st.queuing = false; h.route(); });
    };
    if (mode !== 'publish') { go(); return; }
    var n = (st.list && st.list.collections || []).filter(function (c) { return c.state !== 'live' && c.state !== 'sent'; }).length;
    h.dialog({ title: T('Publish on Amazon?', 'Publicar na Amazon?'),
      html: '<p>' + T(n + ' collections go on sale on amazon.com at $' + Number(st.list.price).toFixed(2) + ' a magnet. Amazon takes a few hours to show them.',
        n + ' coleções vão à venda na amazon.com a $' + Number(st.list.price).toFixed(2) + ' o ímã. A Amazon leva algumas horas para mostrar.') + '</p>',
      ok: T('Publish', 'Publicar'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) { if (ok) go(); });
  };
  ACT.amazonDisconnect = function () {
    h.dialog({ title: T('Disconnect Amazon?', 'Desconectar a Amazon?'), html: '<p>' + T('The keys are erased from the shop’s server.', 'As chaves são apagadas do servidor da loja.') + '</p>', ok: T('Disconnect', 'Desconectar'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) { if (!ok) return; return h.call('adminAmazon', { action: 'disconnect' }).then(function (d) { st.data = d; h.route(); }); })
      .catch(function (e) { h.toast(errText(e), true); });
  };
})();
