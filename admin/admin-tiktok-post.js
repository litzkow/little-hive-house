/* Little Hive House admin: TikTok automático (functions/tiktok-post.js), 8 Dec 2026. Every video that went out on
   Instagram or Facebook also goes to @littlehivehouse on TikTok, once. Here: the setup, one step at a time (the owners
   create their own TikTok for Developers app and paste its client key and secret), the connection, the mode (drafts
   until TikTok audits the app, public after), and the line of videos with what to do on each one.
   TikTok sends the owner back to admin/tiktok-post-callback.html, which opens #ttpost?code=…&state=… here.
   The screen picks its own language (T(en, pt)), translate="no". Nothing here answers comments or messages. */
(function () {
  'use strict';
  var A = window.LHHAdmin, h = A.h, V = A.VIEWS, ACT = A.ACT;
  var esc = h.esc, icon = h.icon;
  function T(en, pt) { return h.LANG() === 'pt' ? pt : en; }
  var REDIRECT = 'https://littlehivehouse.com/admin/tiktok-post-callback.html';
  var st = { data: null, loading: false, err: '', finishing: false, busy: '', step: null, guide: false, tab: 'line', keep: false };

  (function css() {
    var s = document.createElement('style');
    s.textContent = '.tp .tp-step{border:1.5px solid var(--line);border-radius:14px;padding:14px 16px;margin-top:10px}' +
      '.tp .tp-step h3{margin:2px 0 8px;font-size:17px}.tp .tp-step ol{margin:6px 0;padding-left:20px;display:grid;gap:6px}' +
      '.tp .tp-nav{display:flex;gap:8px;justify-content:space-between;align-items:center;margin-top:12px;flex-wrap:wrap}' +
      '.tp .tp-dots{display:flex;gap:4px}.tp .tp-dots i{width:8px;height:8px;border-radius:50%;background:var(--line)}.tp .tp-dots i.on{background:var(--honey)}.tp .tp-dots i.ok{background:var(--ok)}' +
      '.tp code.tp-copy{display:block;word-break:break-all;background:var(--sunk);padding:8px 10px;border-radius:8px;margin:6px 0;font-size:13px}' +
      '.tp .tp-mode{display:grid;gap:8px;margin:8px 0}.tp .tp-mode label{display:flex;gap:8px;align-items:flex-start;border:1.5px solid var(--line);border-radius:12px;padding:10px}' +
      '.tp .tp-mode label.on{border-color:var(--honey);background:var(--honey-wash)}.tp .tp-mode label.off{opacity:.55}.tp .tp-mode small{display:block;color:var(--muted)}' +
      '.tp .tp-row{display:grid;grid-template-columns:56px 1fr;gap:10px;padding:12px 0;border-top:1px solid var(--line)}' +
      '.tp .tp-row img,.tp .tp-row .tp-ph{width:56px;height:76px;object-fit:cover;border-radius:8px;background:var(--sunk)}' +
      '.tp .tp-row .pill{display:inline-block;font-size:12px;padding:2px 9px;border-radius:999px;background:var(--sunk);color:var(--muted);font-weight:600}' +
      '.tp .pill.ok{background:var(--ok-soft);color:var(--ok)}.tp .pill.warn{background:var(--honey-wash);color:var(--ink);border:1px solid var(--honey)}.tp .pill.err{background:#fde8e4;color:#a33}' +
      '.tp .tp-acts{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}.tp details.tp-cap{margin-top:6px}.tp details.tp-cap pre{white-space:pre-wrap;font:inherit;font-size:13px;background:var(--sunk);padding:8px;border-radius:8px;margin:6px 0}' +
      '.tp .tp-sw{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:6px 0}.tp .tp-big{font-size:15px}';
    document.head.appendChild(s);
  })();

  function errText(e) {
    var msg = String((e && e.message) || '').replace(/^Firebase:\s*/, '');
    var m = /^TikTok:\s*([\s\S]*)$/.exec(msg);
    if (m) return T('TikTok refused: ', 'O TikTok recusou: ') + m[1];
    var map = [[/client key and secret aren't saved/, 'A Client key e a Client secret ainda não foram coladas (passo 7).'],
      [/doesn't look like the client key/, 'Isso não parece a Client key. No developers.tiktok.com, abra o app e copie “Client key” de novo.'],
      [/doesn't look like the client secret/, 'Isso não parece a Client secret. No app, toque no olho ao lado de “Client secret”, copie e cole de novo.'],
      [/doesn't match|took too long|didn't send the authorization/, 'A autorização do TikTok não bateu ou demorou demais. Toque em “Conectar TikTok” de novo.'],
      [/isn't connected|expired/, 'O TikTok não está conectado. Toque em “Conectar TikTok”.'], [/Connect TikTok first/, 'Conecte o TikTok primeiro.'],
      [/audit first/, 'Posts públicos só depois da auditoria do TikTok. Até lá, os vídeos vão como rascunho.'],
      [/may already be there|Check TikTok first/, 'Confira no TikTok primeiro: este vídeo pode já estar lá.'], [/already on TikTok, or on its way|already on its way/, 'Este vídeo já está no TikTok, ou a caminho.'],
      [/already went to TikTok/, 'Ele já foi para o TikTok.'], [/being sent right now/, 'Ele está sendo enviado agora; espere um minuto.'],
      [/same Instagram\/Facebook post/, 'É o mesmo post do Instagram/Facebook de um vídeo que já está no TikTok.'], [/no file/, 'Este vídeo não tem arquivo: mande o vídeo em Conteúdo primeiro.'],
      [/Tap “Try again” first/, 'Toque em “Tentar de novo” primeiro.'], [/can't be undone/, 'Isso não dá para desfazer aqui.'], [/Nothing to retry/, 'Nada para tentar de novo.'],
      [/isn't in Content anymore/, 'Este vídeo não está mais em Conteúdo.']];
    for (var i = 0; i < map.length; i++) if (map[i][0].test(msg)) return T(msg, map[i][1]);
    var f = h.friendlyError(e), I = window.LHHI18N;
    return (h.LANG() === 'pt' && I && I.tr ? I.tr(f) : null) || f;
  }
  function rerender() { st.keep = true; if (A.parseHash().view === 'ttpost') h.route(); }
  function load(action, extra, okMsg) {
    st.busy = action || 'status';
    var p = h.call('adminTikTokPost', Object.assign({ action: action || 'status' }, extra || {}));
    return p.then(function (d) { st.data = d; st.err = ''; if (okMsg) h.toast(okMsg); return d; })
      .catch(function (e) { if (!st.data) st.err = errText(e); else h.toast(errText(e), true); })
      .then(function (d) { st.busy = ''; rerender(); return d; });
  }
  function copyBtn(text, label) { return '<button class="btn btn-ghost btn-sm" data-act="tpCopy" data-copy="' + esc(text) + '">' + esc(label || T('Copy', 'Copiar')) + '</button>'; }
  function ext(url, label) { return '<a href="' + esc(url) + '" target="_blank" rel="noopener">' + esc(label) + ' ' + icon('external') + '</a>'; }

  /* ---------- the setup, one step at a time ---------- */
  var DESC = 'Hive Admin is the back office of Little Hive House, our handmade fridge magnet shop. It sends the videos we already published on Instagram and Facebook to our own TikTok account (@littlehivehouse), so we don’t have to upload each one twice.';
  function steps(d) {
    var k = d.keys || {};
    return [
      { t: T('Sign in to TikTok for Developers', 'Entre no TikTok for Developers'), html: '<ol><li>' +
        T('Best on the Mac (the site is made for computers). Open ', 'Melhor no Mac (o site é feito para computador). Abra ') + ext('https://developers.tiktok.com/', 'developers.tiktok.com') + '.</li><li>' +
        T('Tap <b>Log in</b> at the top and sign in with the shop’s email (the same as the TikTok account @littlehivehouse is fine).', 'Toque em <b>Log in</b>, lá em cima, e entre com o e-mail da loja (pode ser o mesmo da conta @littlehivehouse do TikTok).') + '</li><li>' +
        T('If it asks, accept the developer terms. Nothing is paid.', 'Se pedir, aceite os termos de desenvolvedor. Não se paga nada.') + '</li></ol>' },
      { t: T('Create the app', 'Crie o app'), html: '<ol><li>' +
        T('Tap your picture (top right) › <b>Manage apps</b> › <b>Connect an app</b>. If it asks who owns it, choose yourself/individual.', 'Toque na sua foto (canto de cima) › <b>Manage apps</b> › <b>Connect an app</b>. Se perguntar de quem é, escolha você/individual.') + '</li><li>' +
        T('App name: ', 'Nome do app: ') + '<b>Hive Admin Posts</b>. ' + T('App icon: the shop’s logo, square (1024×1024).', 'Ícone: o logo da loja, quadrado (1024×1024).') + ' ' + T('Category: <b>Business</b>.', 'Categoria: <b>Business</b>.') + '</li><li>' +
        T('Description (copy and paste):', 'Descrição (copie e cole):') + '<code class="tp-copy">' + esc(DESC) + '</code>' + copyBtn(DESC) + '</li><li>' +
        T('Terms of Service URL and Privacy Policy URL:', 'Terms of Service URL e Privacy Policy URL:') + '<code class="tp-copy">https://littlehivehouse.com/terms.html</code><code class="tp-copy">https://littlehivehouse.com/privacy.html</code></li><li>' +
        T('Platforms: tick <b>Web</b>; Website URL: ', 'Platforms: marque <b>Web</b>; Website URL: ') + '<b>https://littlehivehouse.com</b>. ' + T('Tap <b>Save</b>.', 'Toque em <b>Save</b>.') + '</li></ol>' },
      { t: T('Add the products', 'Adicione os produtos'), html: '<p>' + T('On the app’s page, under <b>Products</b>, tap <b>Add products</b> and add these three:', 'Na página do app, em <b>Products</b>, toque em <b>Add products</b> e adicione estes três:') + '</p><ol><li><b>Login Kit</b> ' +
        T('(to connect the account)', '(para conectar a conta)') + '</li><li><b>Content Posting API</b> ' + T('(to send the videos). Inside it, turn on <b>Direct Post</b>.', '(para mandar os vídeos). Dentro dele, ligue <b>Direct Post</b>.') + '</li><li><b>Display API</b> ' +
        T('(so the app sees the videos already on TikTok and never repeats one posted by hand).', '(para o app ver os vídeos que já estão no TikTok e nunca repetir um postado à mão).') + '</li></ol><p class="small muted">' +
        T('TikTok may show a field about verifying a domain or URL prefix: not needed, the videos are sent as files.', 'O TikTok pode mostrar um campo de verificar domínio ou URL prefix: não precisa, os vídeos vão como arquivo.') + '</p>' },
      { t: T('Paste the return address', 'Cole o endereço de retorno'), html: '<ol><li>' + T('In <b>Login Kit</b>, find <b>Redirect URI</b> (Web).', 'Em <b>Login Kit</b>, ache <b>Redirect URI</b> (Web).') + '</li><li>' +
        T('Paste exactly this and save:', 'Cole exatamente isto e salve:') + '<code class="tp-copy">' + esc(d.redirectUri || REDIRECT) + '</code>' + copyBtn(d.redirectUri || REDIRECT) + '</li></ol>' },
      { t: T('Check the permissions (scopes)', 'Confira as permissões (scopes)'), html: '<p>' + T('Under <b>Scopes</b> these four must be listed (tap <b>Add scopes</b> if one is missing):', 'Em <b>Scopes</b> estes quatro precisam aparecer (toque em <b>Add scopes</b> se faltar algum):') +
        '</p><ol><li><b>user.info.basic</b></li><li><b>video.upload</b> ' + T('(drafts in the TikTok app)', '(rascunhos no app do TikTok)') + '</li><li><b>video.publish</b> ' + T('(direct posts)', '(posts diretos)') + '</li><li><b>video.list</b> ' + T('(sees the videos already there)', '(vê os vídeos que já estão lá)') + '</li></ol>' },
      { t: T('Sandbox: use it now, before TikTok’s review', 'Sandbox: use já, antes da revisão do TikTok'), html: '<ol><li>' +
        T('At the top of the app’s page, switch from <b>Production</b> to <b>Sandbox</b> and tap <b>Create Sandbox</b> (name: Hive Admin).', 'No alto da página do app, troque de <b>Production</b> para <b>Sandbox</b> e toque em <b>Create Sandbox</b> (nome: Hive Admin).') + '</li><li>' +
        T('Check that the Sandbox has the same products, Redirect URI and scopes (steps 3 to 5); add them if not.', 'Confira se o Sandbox tem os mesmos produtos, Redirect URI e scopes (passos 3 a 5); se não, adicione.') + '</li><li>' +
        T('In the Sandbox, under <b>Target users</b>, tap <b>Add account</b> and sign in with <b>@littlehivehouse</b>. Only target users can use a Sandbox app; that’s all we need.', 'No Sandbox, em <b>Target users</b>, toque em <b>Add account</b> e entre com <b>@littlehivehouse</b>. Só esses usuários podem usar um app em Sandbox; é tudo o que precisamos.') + '</li></ol><p class="small muted">' +
        T('The names of the buttons may change a little; the idea is the same.', 'Os nomes dos botões podem mudar um pouco; a ideia é a mesma.') + '</p>' },
      { t: T('Paste the Client key and Client secret', 'Cole a Client key e a Client secret'), done: !!k.saved, html: (k.saved
        ? '<p class="tt-done">' + icon('check') + ' ' + T('Saved', 'Guardadas') + (k.keyEnd ? ' <span class="muted small">(…' + esc(k.keyEnd) + (k.sandbox ? ', Sandbox' : '') + ')</span>' : '') + ' · <button class="linkish small" data-act="tpNewKeys">' + T('Paste new ones', 'Colar outras') + '</button></p>'
        : '<ol><li>' + T('In the Sandbox (later, after the review: in Production), at the top of the app’s page, copy <b>Client key</b> and paste it below.', 'No Sandbox (depois da revisão: em Production), no alto da página do app, copie a <b>Client key</b> e cole abaixo.') + '</li><li>' +
          T('Tap the eye next to <b>Client secret</b>, copy it and paste it below. It stays on the shop’s server; don’t send it in chats or emails.', 'Toque no olho ao lado de <b>Client secret</b>, copie e cole abaixo. Ela fica no servidor da loja; não mande em chat nem e-mail.') + '</li></ol>' +
          '<form data-form="tpKeys" class="tt-secret"><input class="input" name="clientKey" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Client key">' +
          '<input class="input" name="clientSecret" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Client secret">' +
          '<button class="btn btn-honey"' + (st.busy === 'saveKeys' ? ' disabled' : '') + '>' + (st.busy === 'saveKeys' ? T('Saving…', 'Guardando…') : T('Save', 'Guardar')) + '</button></form>') },
      { t: T('Connect the TikTok account', 'Conecte a conta do TikTok'), done: !!d.connected, html: d.connected
        ? '<p class="tt-done">' + icon('check') + ' ' + T('Connected to ', 'Conectado a ') + '<b>@' + esc((d.account && d.account.username) || 'littlehivehouse') + '</b></p>'
        : '<p>' + T('You go to TikTok, sign in with <b>@littlehivehouse</b>, tap <b>Authorize</b> (or Continue) and come back here by yourself.', 'Você vai para o TikTok, entra com <b>@littlehivehouse</b>, toca em <b>Authorize</b> (ou Continuar) e volta para cá sozinho.') + '</p>' +
          '<p><button class="btn btn-honey" data-act="tpConnect"' + (k.saved ? '' : ' disabled') + '>' + icon('external') + T('Connect TikTok', 'Conectar TikTok') + '</button></p>' +
          '<p class="small muted">' + T('If TikTok says a scope isn’t allowed, check step 3 (Display API) or ', 'Se o TikTok disser que um scope não é permitido, confira o passo 3 (Display API) ou ') + '<button class="linkish small" data-act="tpNoList">' + T('connect without the video list', 'conecte sem a lista de vídeos') + '</button>.</p>' },
      { t: T('Later: TikTok’s review (leave the Sandbox)', 'Depois: a revisão do TikTok (sair do Sandbox)'), html: '<ol><li>' +
        T('With everything working, record the iPhone screen: Hive Admin › TikTok auto-posting › a video › <b>Post now</b> › the draft arriving in the TikTok app.', 'Com tudo funcionando, grave a tela do iPhone: Hive Admin › TikTok automático › um vídeo › <b>Postar agora</b> › o rascunho chegando no app do TikTok.') + '</li><li>' +
        T('On developers.tiktok.com, switch back to <b>Production</b>, check the app details, and in <b>App review</b> explain each product and scope in a sentence (use the description of step 2) and upload the recording. Tap <b>Submit for review</b>.', 'No developers.tiktok.com, volte para <b>Production</b>, confira os dados do app e, em <b>App review</b>, explique cada produto e scope em uma frase (use a descrição do passo 2) e envie a gravação. Toque em <b>Submit for review</b>.') + '</li><li>' +
        T('When TikTok approves (it emails you, usually in a few days), paste the <b>Production</b> Client key and secret here (step 7) and connect again (step 8).', 'Quando o TikTok aprovar (chega um e-mail, costuma levar alguns dias), cole aqui a Client key e a secret de <b>Production</b> (passo 7) e conecte de novo (passo 8).') + '</li></ol>' },
      { t: T('Optional: the audit for public posts', 'Opcional: a auditoria para posts públicos'), html: '<ol><li>' +
        T('In <b>Content Posting API</b>, use <b>Apply for audit</b> (Direct Post) and answer the form with the same description.', 'Em <b>Content Posting API</b>, use <b>Apply for audit</b> (Direct Post) e responda o formulário com a mesma descrição.') + '</li><li>' +
        T('Honestly: TikTok’s rules say tools that only post to your own account are usually not approved. If they say no, nothing changes: the videos keep arriving as drafts, one tap to post.', 'Sendo honesto: as regras do TikTok dizem que ferramentas que só postam na própria conta costumam não ser aprovadas. Se disserem não, nada muda: os vídeos continuam chegando como rascunho, um toque para postar.') + '</li><li>' +
        T('If approved: below, tick <b>TikTok approved the audit</b> and choose <b>Public</b>.', 'Se aprovarem: aqui embaixo, marque <b>O TikTok aprovou a auditoria</b> e escolha <b>Público</b>.') + '</li></ol>' }
    ];
  }
  function guide(d) {
    var list = steps(d), n = list.length;
    // where the owner is: from the start, at "connect" once the keys are in, at the review steps once connected
    if (st.step === null) st.step = !(d.keys && d.keys.saved) ? 0 : !d.connected ? 7 : 8;
    var i2 = Math.max(0, Math.min(n - 1, st.step)), s = list[i2];
    var dots = list.map(function (x, k) { return '<i class="' + (k === i2 ? 'on' : x.done ? 'ok' : '') + '"></i>'; }).join('');
    return '<div class="tp-step"><p class="eyebrow">' + T('Step ', 'Passo ') + (i2 + 1) + T(' of ', ' de ') + n + '</p><h3>' + esc(s.t) + '</h3>' + s.html +
      '<div class="tp-nav"><button class="btn btn-ghost btn-sm" data-act="tpStep" data-d="-1"' + (i2 ? '' : ' disabled') + '>‹ ' + T('Back', 'Voltar') + '</button><span class="tp-dots">' + dots + '</span>' +
      (i2 < n - 1 ? '<button class="btn btn-honey btn-sm" data-act="tpStep" data-d="1">' + (s.done === false ? T('Skip for now', 'Pular por agora') : T('Done, next', 'Feito, próximo')) + ' ›</button>' : '<span></span>') + '</div></div>';
  }

  /* ---------- connected: the switch, the mode, the line ---------- */
  // labels are made at render time, so switching the language shows them right away
  var MODE = function () { return {
    draft: [T('Drafts in the TikTok app', 'Rascunho no app do TikTok'), T('Each video arrives in TikTok as a draft (a notification in the app). Open it, paste the caption (copy it here) and tap Post. Works now, before TikTok’s audit.', 'Cada vídeo chega no TikTok como rascunho (um aviso no app). Abra, cole a legenda (copie aqui) e toque em Postar. Funciona já, antes da auditoria do TikTok.')],
    private: [T('Private post (test)', 'Post privado (teste)'), T('Posted straight away as “Only me”. Before the audit TikTok only allows this on a private account; then change it to Everyone in the TikTok app.', 'Posta direto como “Só eu”. Antes da auditoria o TikTok só deixa isso numa conta privada; depois mude para Todos no app do TikTok.')],
    public: [T('Public post', 'Post público'), T('Posted straight away, for everyone, with its caption. Only after TikTok approves the audit.', 'Posta direto, para todos, com a legenda. Só depois que o TikTok aprovar a auditoria.')]
  }; };
  function settingsCard(d) {
    var s = d.settings || {}, a = d.account || {}, g = d.gate || {}, M = MODE();
    var who = '<p class="tt-done">' + icon('check') + ' ' + T('Connected to ', 'Conectado a ') + '<b>@' + esc(a.username || 'littlehivehouse') + '</b>' + (d.keys && d.keys.sandbox ? ' <span class="muted small">(Sandbox)</span>' : '') +
      ' · <button class="linkish small" data-act="tpConnect">' + T('Reconnect', 'Reconectar') + '</button> · <button class="linkish small" data-act="tpDisconnect">' + T('Disconnect', 'Desconectar') + '</button></p>';
    var onOff = s.on
      ? '<div class="tp-sw"><span class="pill ok tp-big">● ' + T('On', 'Ligado') + '</span><button class="btn btn-ghost btn-sm" data-act="tpOn" data-on="0">' + T('Pause', 'Pausar') + '</button></div>' +
        '<p class="small">' + (d.next ? T('Next: ', 'Próximo: ') + '<b>' + esc(d.next.title || T('a video', 'um vídeo')) + '</b>. ' : T('Nothing waiting to go. ', 'Nada esperando para ir. ')) +
        (g.ok ? T('Checks every 30 minutes.', 'Confere a cada 30 minutos.') : g.why === 'limit' ? T('Today’s limit reached; more tomorrow.', 'O limite de hoje já foi; amanhã tem mais.') : g.why === 'gap' ? T('3 hours between videos.', '3 horas entre um vídeo e outro.') : T('Sends between 10 am and 8 pm (New York).', 'Manda entre 10h e 20h (Nova York).')) + '</p>'
      : '<div class="tp-sw"><span class="pill tp-big">' + T('Off', 'Desligado') + '</span><button class="btn btn-honey btn-sm" data-act="tpOn" data-on="1">' + T('Turn on', 'Ligar') + '</button></div>' +
        '<p class="small muted">' + (s.since ? T('Paused. Nothing goes to TikTok until you turn it on again.', 'Pausado. Nada vai para o TikTok até ligar de novo.')
          : T('When you turn it on, the videos that go out from then on go by themselves. The older ones stay in the line for you to say: already on TikTok, or post it.', 'Quando ligar, os vídeos que saírem dali em diante vão sozinhos. Os mais antigos ficam na fila para vocês dizerem: já está no TikTok, ou postar.')) + '</p>';
    var modes = ['draft', 'private', 'public'].map(function (m) {
      var dis = m === 'public' && !s.audited, on = (s.mode || 'draft') === m;
      return '<label class="' + (on ? 'on' : '') + (dis ? ' off' : '') + '"><input type="radio" name="tpMode" value="' + m + '"' + (on ? ' checked' : '') + (dis ? ' disabled' : '') + ' data-tp-mode>' +
        '<span><b>' + esc(M[m][0]) + (m === 'draft' ? ' · ' + T('recommended', 'recomendado') : '') + '</b><small>' + esc(M[m][1]) + '</small></span></label>';
    }).join('');
    var now = d.mode !== (s.mode || 'draft') ? '<p class="small ct-warn">' + T('Public needs the audit: they go as drafts for now.', 'Público precisa da auditoria: por enquanto vão como rascunho.') + '</p>' : '';
    return '<section class="card"><div class="card-head"><h2>' + T('TikTok automático', 'TikTok automático') + '</h2></div>' + who + onOff +
      '<h3 class="small" style="margin:14px 0 4px">' + T('How they go', 'Como vão') + ' · <span class="pill warn">' + esc(M[d.mode] ? M[d.mode][0] : '') + '</span></h3><div class="tp-mode">' + modes + '</div>' + now +
      '<div class="tp-sw small"><label><input type="checkbox" data-tp-audited' + (s.audited ? ' checked' : '') + '> ' + T('TikTok approved the audit', 'O TikTok aprovou a auditoria') + '</label></div>' +
      '<div class="tp-sw small">' + T('Videos a day: ', 'Vídeos por dia: ') + [1, 2, 3].map(function (n) { return '<button class="btn btn-sm ' + (Number(s.perDay || 1) === n ? 'btn-honey' : 'btn-ghost') + '" data-act="tpPerDay" data-n="' + n + '">' + n + '</button>'; }).join('') + '</div>' +
      '<p><button class="linkish small" data-act="tpGuide">' + (st.guide ? T('Hide the step by step', 'Esconder o passo a passo') : T('Step by step (TikTok review, audit)', 'Passo a passo (revisão do TikTok, auditoria)')) + '</button></p>' + (st.guide ? guide(d) : '') + '</section>';
  }

  var STATE = function () { return {
    pending: [T('Goes by itself', 'Vai sozinho'), ''], approved: [T('OK’d, goes in its turn', 'Aprovado, vai na vez dele'), ''], review: [T('Already on TikTok?', 'Já está no TikTok?'), 'warn'],
    waiting: [T('Not out on Instagram yet', 'Ainda não saiu no Instagram'), ''], nofile: [T('No video file', 'Sem arquivo do vídeo'), 'warn'],
    posting: [T('Sending…', 'Enviando…'), 'warn'], processing: [T('TikTok is processing', 'O TikTok está processando'), 'warn'], inbox: [T('Draft in TikTok: post it', 'Rascunho no TikTok: poste'), 'warn'],
    posted: [T('On TikTok', 'No TikTok'), 'ok'], manual: [T('Already on TikTok (by hand)', 'Já estava no TikTok (à mão)'), 'ok'], found: [T('Found on TikTok', 'Achado no TikTok'), 'ok'],
    failed: [T('Didn’t go', 'Não foi'), 'err'], skipped: [T('Skipped', 'Pulado'), ''], dupe: [T('Same post as another', 'Mesmo post de outro'), '']
  }; };
  var ERR = function () { return {
    no_file: T('The video has no file: send it in Content.', 'O vídeo não tem arquivo: mande em Conteúdo.'), download: T('Instagram’s copy couldn’t be read; it tries again later.', 'Não deu para ler a cópia do Instagram; tenta de novo mais tarde.'),
    too_big: T('The video is too big.', 'O vídeo é grande demais.'), too_long: T('Longer than this account may post.', 'Mais longo do que esta conta pode postar.'),
    privacy: T('TikTok didn’t allow that privacy.', 'O TikTok não deixou essa privacidade.'), upload: T('The upload stopped in the middle.', 'O envio parou no meio.'),
    token: T('Connect TikTok again.', 'Conecte o TikTok de novo.'), spam_risk_too_many_posts: T('TikTok says the account posted too much today.', 'O TikTok diz que a conta postou demais hoje.'),
    unaudited_client_can_only_post_to_private_accounts: T('Before the audit TikTok only posts directly to a private account: use Drafts.', 'Antes da auditoria o TikTok só posta direto em conta privada: use Rascunho.'),
    reached_active_user_cap: T('The app reached TikTok’s daily limit.', 'O app chegou ao limite diário do TikTok.')
  }; };
  function when(iso) { if (!iso) return ''; var d = new Date(iso); return d.toLocaleDateString(h.LANG() === 'pt' ? 'pt-BR' : 'en-US', { day: 'numeric', month: 'short' }); }
  function btn(act, it, label, main, extra) { return '<button class="btn btn-sm ' + (main ? 'btn-honey' : 'btn-ghost') + '" data-act="' + act + '" data-id="' + esc(it.id) + '"' + (extra || '') + '>' + label + '</button>'; }
  function row(q) {
    var s = STATE()[q.state] || [q.state, ''], acts = [], E = ERR();
    var note = '';
    if (q.state === 'review') note = q.dupTitle ? T('Looks like “' + q.dupTitle + '”, already on TikTok. Check before posting.', 'Parece “' + q.dupTitle + '”, que já está no TikTok. Confira antes de postar.')
      : q.story ? T('A Story: it only goes if you say so.', 'É um Story: só vai se vocês mandarem.') : T('Older than the automation: is it already on TikTok?', 'Mais antigo que o automático: já está no TikTok?');
    if (q.state === 'inbox') note = T('Open TikTok, tap the notification of the draft, paste the caption (button below) and tap Post. Then tap “I posted it”.', 'Abra o TikTok, toque no aviso do rascunho, cole a legenda (botão abaixo) e toque em Postar. Depois toque em “Postei”.');
    if (q.state === 'failed') note = (E[q.errCode] || q.err || '') + (q.safeRetry ? (q.attempts < 3 ? ' ' + T('It tries again by itself later.', 'Ele tenta de novo sozinho mais tarde.') : '') : ' ' + T('It may have reached TikTok: check the TikTok app before trying again.', 'Pode ter chegado ao TikTok: confira no app do TikTok antes de tentar de novo.'));
    if (q.state === 'posting' && q.err) note = q.err;
    if (q.state === 'nofile') note = T('Send the video in Content (Shared) to post it.', 'Mande o vídeo em Conteúdo (Compartilhados) para postar.');
    if (q.state === 'found' || q.state === 'manual' || q.state === 'posted') { if (q.link) acts.push('<a class="btn btn-ghost btn-sm" href="' + esc(q.link) + '" target="_blank" rel="noopener">' + T('See on TikTok', 'Ver no TikTok') + ' ' + icon('external') + '</a>'); }
    if (q.state === 'pending' || q.state === 'approved') acts.push(btn('tpPostNow', q, T('Post now', 'Postar agora'), q.state === 'approved'));
    if (q.state === 'review') acts.push(btn('tpApprove', q, T('Post it', 'Postar'), true));
    if (q.state === 'failed') acts.push(btn('tpRetry', q, T('Try again', 'Tentar de novo'), true, q.safeRetry ? '' : ' data-unsafe="1"'));
    if (q.state === 'inbox') { acts.push(btn('tpCopyCap', q, T('Copy caption', 'Copiar legenda'), true)); acts.push(btn('tpMark', q, T('I posted it', 'Postei'))); }
    if (['pending', 'approved', 'review', 'failed', 'nofile'].indexOf(q.state) >= 0) acts.push(btn('tpMark', q, T('Already on TikTok', 'Já está no TikTok')));
    if (['pending', 'approved', 'review', 'failed', 'nofile'].indexOf(q.state) >= 0) acts.push(btn('tpSkip', q, T('Skip', 'Pular')));
    if (['manual', 'skipped', 'found', 'dupe', 'approved'].indexOf(q.state) >= 0) acts.push(btn('tpUndo', q, T('Undo', 'Desfazer')));
    var canEdit = ['pending', 'approved', 'review', 'failed', 'nofile'].indexOf(q.state) >= 0;
    var cap = '<details class="tp-cap"><summary class="small">' + T('TikTok caption', 'Legenda do TikTok') + (q.edited ? ' · ' + T('edited', 'editada') : '') + '</summary><pre>' + esc(q.caption) + '</pre>' +
      '<div class="tp-acts">' + btn('tpCopyCap', q, T('Copy', 'Copiar')) + (canEdit ? btn('tpEditCap', q, T('Edit', 'Editar')) : '') + '</div></details>';
    var links = [q.igLink ? ext(q.igLink, 'Instagram') : '', q.fbLink ? ext(q.fbLink, 'Facebook') : ''].filter(Boolean).join(' · ');
    return '<div class="tp-row" id="tp-' + esc(q.id) + '">' + (q.preview ? '<img src="' + esc(q.preview) + '" alt="" loading="lazy" referrerpolicy="no-referrer">' : '<span class="tp-ph"></span>') +
      '<div><b>' + esc(q.title || T('Video', 'Vídeo')) + '</b><div class="small muted">' + (q.wentOut ? T('Out ', 'Saiu ') + esc(when(q.wentOut)) : '') + (links ? ' · ' + links : '') + '</div>' +
      '<span class="pill ' + s[1] + '">' + esc(s[0]) + '</span>' + (note ? '<p class="small" style="margin:6px 0 0">' + esc(note) + '</p>' : '') + cap +
      (acts.length ? '<div class="tp-acts">' + acts.join('') + '</div>' : '') + '</div></div>';
  }
  var TABS = { line: ['pending', 'approved', 'review', 'failed', 'nofile', 'waiting', 'posting', 'processing', 'inbox'], done: ['posted', 'manual', 'found'], skipped: ['skipped', 'dupe'] };
  function queueCard(d) {
    var q = d.queue || [];
    var by = function (t) { return q.filter(function (x) { return TABS[t].indexOf(x.state) >= 0; }); };
    var tabs = [['line', T('In line', 'Na fila')], ['done', T('On TikTok', 'No TikTok')], ['skipped', T('Skipped', 'Pulados')]];
    var seg = '<div class="seg" role="tablist">' + tabs.map(function (t) { var n = by(t[0]).length; return '<button data-act="tpTab" data-tab="' + t[0] + '"' + (st.tab === t[0] ? ' aria-pressed="true"' : '') + '>' + esc(t[1]) + (n ? ' <span class="count">' + n + '</span>' : '') + '</button>'; }).join('') + '</div>';
    var list = by(st.tab);
    // what needs the owners first: drafts to post, failures, older ones to check
    var order = ['inbox', 'failed', 'review', 'posting', 'processing', 'approved', 'pending', 'nofile', 'waiting'];
    if (st.tab === 'line') list.sort(function (a, b) { return order.indexOf(a.state) - order.indexOf(b.state) || String(a.wentOut).localeCompare(String(b.wentOut)); });
    return '<section class="card"><div class="card-head"><div><h2>' + T('Videos', 'Vídeos') + '</h2><p class="sub">' +
      T('Every video that went out on Instagram or Facebook. Oldest first, never the same one twice.', 'Todos os vídeos que saíram no Instagram ou no Facebook. Os mais antigos primeiro, nunca o mesmo duas vezes.') + '</p></div>' +
      '<button class="btn btn-ghost btn-sm" data-act="tpCheck"' + (st.busy === 'check' ? ' disabled' : '') + '>' + icon('refresh') + T('Check TikTok', 'Conferir TikTok') + '</button></div>' + seg +
      (list.length ? list.map(row).join('') : '<p class="muted small" style="margin-top:12px">' + T('Nothing here.', 'Nada aqui.') + '</p>') + '</section>';
  }

  V.ttpost = function (r) {
    var code = r.q.get('code'), state = r.q.get('state'), error = r.q.get('error');
    if ((code || error) && !st.finishing) {
      st.finishing = true;
      if (history.replaceState) history.replaceState(null, '', '#ttpost');
      if (error || !code) { h.toast(T('TikTok wasn’t connected: ', 'O TikTok não foi conectado: ') + (r.q.get('error_description') || error || 'no code'), true); st.finishing = false; }
      else {
        h.call('adminTikTokPost', { action: 'finish', code: code, state: state }).then(function (d) { st.data = d; st.step = null; h.toast(T('TikTok connected.', 'TikTok conectado.')); })
          .catch(function (e) { h.toast(errText(e), true); })
          .then(function () { st.finishing = false; rerender(); });
      }
    }
    if (!st.data && !st.err && !st.busy) load('status');
    var d = st.data, keep = st.keep; st.keep = false;
    var body = st.err ? '<p class="err">' + esc(st.err) + '</p>'
      : !d || st.finishing ? '<div class="loading"><span>' + (st.finishing ? T('Connecting to TikTok…', 'Conectando ao TikTok…') : T('Loading…', 'Carregando…')) + '</span></div>'
      : !d.connected ? '<section class="card"><div class="card-head"><div><h2>' + T('Set up, once', 'Configurar, uma vez só') + '</h2><p class="sub">' +
          T('About 15 minutes on the Mac. One step at a time; come back to this page whenever you want.', 'Uns 15 minutos no Mac. Um passo de cada vez; dá para voltar a esta página quando quiser.') + '</p></div></div>' + guide(d) + '</section>' + (d.queue && d.queue.length ? queueCard(d) : '')
      : settingsCard(d) + queueCard(d);
    var html = '<div translate="no" class="tp tt-page"><div class="page-head"><div><p class="eyebrow">Marketing</p><h1>' + T('TikTok auto-posting', 'TikTok automático') + '</h1>' +
      '<p class="sub">' + T('Every video that goes out on Instagram or Facebook also goes to @littlehivehouse on TikTok, once. Comments and messages are never answered by it.', 'Todo vídeo que sai no Instagram ou no Facebook também vai para o @littlehivehouse no TikTok, uma vez só. Ele nunca responde comentários nem mensagens.') + '</p>' +
      '<p class="small"><a href="#content">‹ ' + T('Content', 'Conteúdo') + '</a></p></div></div>' + body + '</div>';
    return { title: T('TikTok auto-posting', 'TikTok automático'), html: html, keepScroll: keep };
  };

  /* ---------- actions ---------- */
  function item(id) { return ((st.data && st.data.queue) || []).find(function (q) { return q.id === id; }); }
  ACT.tpCopy = function (el) { h.copyText(el.getAttribute('data-copy') || ''); };
  ACT.tpCopyCap = function (el) { var q = item(el.getAttribute('data-id')); if (q) h.copyText(q.caption); };
  ACT.tpStep = function (el) { st.step = Math.max(0, (st.step || 0) + Number(el.getAttribute('data-d'))); rerender(); };
  ACT.tpGuide = function () { st.guide = !st.guide; if (st.guide) st.step = 8; rerender(); };
  ACT.tpTab = function (el) { st.tab = el.getAttribute('data-tab'); rerender(); };
  ACT.tpNewKeys = function () { if (st.data && st.data.keys) { st.data.keys.saved = false; rerender(); } };
  ACT.tpConnect = function (el) {
    el.disabled = true;
    h.call('adminTikTokPost', { action: 'start' }).then(function (res) { location.href = res.url; })
      .catch(function (e) { el.disabled = false; h.toast(errText(e), true); });
  };
  ACT.tpNoList = function () { load('settings', { withList: false }, T('It connects without the video list. Tap “Connect TikTok”.', 'Vai conectar sem a lista de vídeos. Toque em “Conectar TikTok”.')); };
  ACT.tpDisconnect = function () {
    h.dialog({ title: T('Disconnect TikTok?', 'Desconectar o TikTok?'), html: '<p>' + T('Nothing goes to TikTok until you connect again.', 'Nada vai para o TikTok até conectar de novo.') + '</p>', ok: T('Disconnect', 'Desconectar'), cancel: T('Cancel', 'Cancelar'), danger: true })
      .then(function (ok) { if (ok) load('disconnect'); });
  };
  ACT.tpOn = function (el) {
    var on = el.getAttribute('data-on') === '1';
    if (!on) return load('settings', { on: false }, T('Paused.', 'Pausado.'));
    var mode = MODE()[(st.data && st.data.mode) || 'draft'][0];
    h.dialog({ title: T('Turn on TikTok auto-posting?', 'Ligar o TikTok automático?'), html: '<p>' + T('From now on, each video that goes out on Instagram or Facebook goes to TikTok (' + esc(mode) + '), at most ' + ((st.data && st.data.settings && st.data.settings.perDay) || 1) + ' a day.', 'Daqui em diante, cada vídeo que sair no Instagram ou no Facebook vai para o TikTok (' + esc(mode) + '), no máximo ' + ((st.data && st.data.settings && st.data.settings.perDay) || 1) + ' por dia.') +
      '</p><p>' + T('The older ones wait in the line: mark the ones already on TikTok.', 'Os mais antigos esperam na fila: marque os que já estão no TikTok.') + '</p>', ok: T('Turn on', 'Ligar'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) { if (ok) load('settings', { on: true }, T('On.', 'Ligado.')); });
  };
  ACT.tpPerDay = function (el) { load('settings', { perDay: Number(el.getAttribute('data-n')) }, T('Saved.', 'Guardado.')); };
  ACT.tpCheck = function () { load('check', {}, T('Checked with TikTok.', 'Conferido com o TikTok.')).then(function (d) { if (d && d.listErr) h.toast(T('TikTok’s video list didn’t open: ', 'A lista de vídeos do TikTok não abriu: ') + d.listErr, true); }); };
  ACT.tpApprove = function (el) {
    var q = item(el.getAttribute('data-id')); if (!q) return;
    h.dialog({ title: T('Post it on TikTok?', 'Postar no TikTok?'), html: '<p>' + T('Only if “' + esc(q.title) + '” is not on TikTok yet. It goes in its turn (oldest first).', 'Só se “' + esc(q.title) + '” ainda não estiver no TikTok. Ele vai na vez dele (os mais antigos primeiro).') + '</p>', ok: T('Not there yet: post it', 'Não está lá: postar'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) { if (ok) load('approve', { id: q.id }, T('It goes in its turn.', 'Vai na vez dele.')); });
  };
  ACT.tpPostNow = function (el) {
    var q = item(el.getAttribute('data-id')); if (!q) return;
    var mode = MODE()[st.data.mode][0];
    h.dialog({ title: T('Send it now?', 'Mandar agora?'), html: '<p>' + T('“' + esc(q.title) + '” goes to TikTok now (' + esc(mode) + '), outside the daily schedule. It takes a minute or two.', '“' + esc(q.title) + '” vai para o TikTok agora (' + esc(mode) + '), fora do horário do dia. Leva um ou dois minutos.') + '</p>', ok: T('Send now', 'Mandar agora'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) {
        if (!ok) return;
        h.toast(T('Sending to TikTok… keep this screen open.', 'Mandando para o TikTok… deixe esta tela aberta.'));
        load('postNow', { id: q.id }).then(function (d) {
          var r = d && d.result; if (!r) return;
          h.toast(r.state === 'inbox' ? T('It’s in the TikTok app as a draft.', 'Está no app do TikTok como rascunho.') : r.state === 'posted' ? T('It’s on TikTok.', 'Está no TikTok.') : r.state === 'failed' ? T('It didn’t go. See the note.', 'Não foi. Veja o aviso.') : T('TikTok is processing it.', 'O TikTok está processando.'), r.state === 'failed');
        });
      });
  };
  ACT.tpRetry = function (el) {
    var id = el.getAttribute('data-id');
    if (!el.getAttribute('data-unsafe')) return load('retry', { id: id }, T('It goes in its turn.', 'Vai na vez dele.'));
    h.dialog({ title: T('Is it on TikTok?', 'Ele está no TikTok?'), html: '<p>' + T('The upload may have reached TikTok. Open the TikTok app (profile and drafts) and check. Only if it is not there, send it again.', 'O envio pode ter chegado ao TikTok. Abra o app do TikTok (perfil e rascunhos) e confira. Só se não estiver lá, mande de novo.') + '</p>', ok: T('It’s not there: send again', 'Não está: mandar de novo'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) { if (ok) load('retry', { id: id, confirm: true }, T('It goes in its turn.', 'Vai na vez dele.')); });
  };
  ACT.tpMark = function (el) { load('mark', { id: el.getAttribute('data-id') }, T('Marked as on TikTok. It never goes again.', 'Marcado como no TikTok. Ele nunca vai de novo.')); };
  ACT.tpSkip = function (el) { load('skip', { id: el.getAttribute('data-id') }, T('Skipped.', 'Pulado.')); };
  ACT.tpUndo = function (el) { load('undo', { id: el.getAttribute('data-id') }, T('Back in the line, waiting for your OK.', 'De volta à fila, esperando o seu OK.')); };
  ACT.tpEditCap = function (el) {
    var q = item(el.getAttribute('data-id')); if (!q) return;
    h.dialog({ title: T('TikTok caption', 'Legenda do TikTok'), html: '<p class="small muted">' + T('In English, up to 2200 characters, hashtags welcome. Only for TikTok; Instagram stays as it is.', 'Em inglês, até 2200 caracteres, hashtags à vontade. Só para o TikTok; o Instagram fica como está.') + '</p>' +
      '<textarea class="input" id="tp-cap" rows="8" maxlength="2200" style="width:100%">' + esc(q.caption) + '</textarea>', ok: T('Save', 'Guardar'), cancel: T('Cancel', 'Cancelar') })
      .then(function (ok) { if (ok && draft.trim()) load('caption', { id: q.id, caption: draft }, T('Caption saved.', 'Legenda guardada.')); });
    // the dialog is gone once it closes, so the text is kept as it is typed
    var draft = q.caption, ta = document.getElementById('tp-cap');
    if (ta) ta.addEventListener('input', function () { draft = ta.value; });
  };
  document.addEventListener('change', function (ev) {
    var el = ev.target;
    if (!el || !el.matches) return;
    if (el.matches('[data-tp-mode]')) load('settings', { mode: el.value }, T('Saved.', 'Guardado.'));
    if (el.matches('[data-tp-audited]')) load('settings', el.checked ? { audited: true } : { audited: false, mode: (st.data && st.data.settings && st.data.settings.mode) === 'public' ? 'draft' : undefined }, T('Saved.', 'Guardado.'));
  });
  document.addEventListener('submit', function (ev) {
    var f = ev.target;
    if (!f || f.getAttribute('data-form') !== 'tpKeys') return;
    ev.preventDefault();
    var k = (f.querySelector('[name=clientKey]') || {}).value || '', s = (f.querySelector('[name=clientSecret]') || {}).value || '';
    if (!k.trim() || !s.trim()) { h.toast(T('Paste both: the Client key and the Client secret.', 'Cole as duas: a Client key e a Client secret.'), true); return; }
    st.step = 7;
    load('saveKeys', { clientKey: k, clientSecret: s }, T('Saved.', 'Guardadas.'));
  }, true);
})();
