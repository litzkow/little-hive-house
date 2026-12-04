/* Little Hive House admin: Amazon (functions/amazon.js). The app "Hive Admin" in Amazon's Solution Provider Portal links
   the Amazon Handmade store to the Hive Admin: its keys are pasted here once, checked with Amazon and kept on the shop's
   server, never shown again. The screen picks its own language (T(en, pt)), translate="no". */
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
  var st = { data: null, loading: false, err: '', busy: false, form: {} };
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
      '<p class="small muted">' + T('Seller ID ', 'ID de vendedor ') + esc(d.sellerId || '') + '</p>' +
      '<p class="small">' + T('Next: the collections go up as Amazon Handmade listings from here, with Amazon prices (the site’s plus about 20%, for Amazon’s 15% fee).',
        'Próximo passo: as coleções entram como anúncios do Amazon Handmade daqui, com preço da Amazon (o do site mais uns 20%, por causa da comissão de 15%).') + '</p>' +
      '<p><button class="linkish small" data-act="amazonDisconnect">' + T('Disconnect', 'Desconectar') + '</button></p></section>';
  }
  V.amazon = function () {
    if (!st.data && !st.err) load();
    var d = st.data;
    var body = st.err ? '<p class="err">' + esc(st.err) + '</p>'
      : !d ? '<div class="loading"><span>' + T('Loading…', 'Carregando…') + '</span></div>'
      : d.connected ? connected(d) : connectForm();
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
  ACT.amazonDisconnect = function () {
    h.dialog({ title: T('Disconnect Amazon?', 'Desconectar a Amazon?'), html: '<p>' + T('The keys are erased from the shop’s server.', 'As chaves são apagadas do servidor da loja.') + '</p>', ok: T('Disconnect', 'Desconectar'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) { if (!ok) return; return h.call('adminAmazon', { action: 'disconnect' }).then(function (d) { st.data = d; h.route(); }); })
      .catch(function (e) { h.toast(errText(e), true); });
  };
})();
