/* bookmarks.html, stickers.html, cards.html and the mixed row of the home page (30 Dec 2026): themes, search, the
   language of the pieces, a bigger look, and Add to cart. Prices and sets: functions/catalog.json "paper". */
(function () {
  var L = window.LHH, main = document.querySelector('[data-paper]'), kind = main && main.getAttribute('data-paper'), LG = /^(pt|es|fr|fil|vi|zh|ko|ru|ar)$/;
  function art(id) { var m = /^(?:sticker|card)\/([a-z0-9-]+\/[a-z0-9-]+)$/.exec(id); return 'assets/art/' + (m ? m[1] : '_paper/' + id) + '.webp'; }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-paper-add]');
    if (!b) return;
    var id = b.getAttribute('data-paper-add'), set = Number(b.getAttribute('data-set')) || 0, k = b.getAttribute('data-kind'), i = b.parentNode.querySelector('img');
    L.addLine({ id: id, kind: 'paper', type: b.getAttribute('data-type'), typeName: k, name: b.getAttribute('data-name'), detail: k + ' · ' + b.getAttribute('data-size'),
      price: Number(b.getAttribute('data-price')), qty: 1, set: set || undefined, thumb: i ? i.getAttribute('src').replace(/^.*?assets\//, 'assets/') : undefined });
  });
  /* one piece in a language: its picture, its name and what goes to the cart (English when it isn't drawn in it) */
  function put(li, title, lang) {
    var base = li.getAttribute('data-base'), id = base + (lang ? '-' + lang : ''), h = li.querySelector('h3'), b = li.querySelector('[data-paper-add]'), v = li.querySelector('[data-paper-view]');
    if (!li.lhhEn) li.lhhEn = h.textContent;
    title = title || li.lhhEn;
    if (b.getAttribute('data-paper-add') === id) return;
    li.querySelector('img').src = art(id); h.textContent = title; b.setAttribute('data-paper-add', id); b.setAttribute('data-name', title); if (v) v.setAttribute('data-paper-view', id);
  }
  if (!main) {   /* the home page speaks the site's language */
    var g = window.LHH_LANG || 'en';
    if (LG.test(g)) document.querySelectorAll('[data-langs]').forEach(function (li) { var t = JSON.parse(li.getAttribute('data-langs')); if (t[g]) put(li, t[g], g); });
    return;
  }
  var dlg = document.getElementById('paper-dlg'), sides = document.getElementById('paper-sides'), all = [].slice.call(document.querySelectorAll('.paper-grid > .paper'));
  var q = document.getElementById('paper-q'), more = document.getElementById('paper-more'), none = document.getElementById('paper-none'), theme = '', STEP = 36, shown = STEP, data = null, cur = 'en';
  function apply() {
    var term = q.value.trim().toLowerCase(), n = 0;
    all.forEach(function (li) {
      var ok = (!theme || li.getAttribute('data-theme') === theme) && (!term || li.getAttribute('data-search').indexOf(term) >= 0);
      if (ok) n++;
      li.hidden = !ok || n > shown;
    });
    more.parentNode.hidden = n <= shown; none.hidden = n > 0;
  }
  function speak() {
    document.querySelectorAll('.paper-hero-art img').forEach(function (i, n) {
      if (!i.lhhId) i.lhhId = i.getAttribute('src').replace(/^.*?assets\/art\/(_paper\/)?/, '').replace('.webp', '');
      var base = i.lhhId.replace(/^(bookmark|card)\//, ''), has = data && data.t[base] && data.t[base][cur];
      i.src = 'assets/art/' + (/^(bookmark|card)\//.test(i.lhhId) ? '_paper/' : '') + i.lhhId + (has ? '-' + cur : '') + '.webp';
    });
    all.forEach(function (li) { var t = data && data.t[li.getAttribute('data-base').slice(kind.length + 1)]; t = t && t[cur]; put(li, t, t ? cur : ''); });
    document.querySelectorAll('[data-set-base]').forEach(function (li) {
      var id = li.getAttribute('data-set-base'), v = li.querySelector('[data-paper-view]');
      if (!li.lhhSet) li.lhhSet = v.getAttribute('data-paper-view').split(' ');
      var own = data && data.s[id + '-' + cur], ps = own || li.lhhSet;
      li.querySelector('[data-paper-add]').setAttribute('data-paper-add', own ? id + '-' + cur : id); v.setAttribute('data-paper-view', ps.join(' '));
      li.querySelectorAll('img').forEach(function (i, n) { i.src = art(ps[n]); });
    });
  }
  function language() {
    var s = document.querySelector('[data-mlang-select]'), l = s && LG.test(s.value) ? s.value : 'en';
    if (l === cur) return;
    cur = l;
    if (data || l === 'en') return speak();
    fetch('assets/paper-' + kind + '.json').then(function (r) { return r.json(); }).then(function (d) { data = d; speak(); }).catch(function () { cur = 'en'; });
  }
  /* the line printed inside a card, in the language of the card shown */
  function inside(id) {
    var li = document.querySelector('.paper-grid [data-paper-view="' + id + '"]').closest('[data-in]'), l = id.slice(li.getAttribute('data-base').length);
    return 'card-in/' + li.getAttribute('data-in') + l;
  }
  function view(ids) {
    sides.textContent = ''; sides.className = 'paper-sides ps-' + kind + (ids.length > 1 && kind !== 'card' || ids.length > 2 ? ' ps-many' : kind === 'card' ? ' ps-in' : '');
    if (kind === 'card') ids = ids.length > 1 ? ids : [ids[0], inside(ids[0])];
    ids.forEach(function (id) {
      (kind === 'bookmark' && ids.length === 1 ? ['', '_v'] : ['']).forEach(function (v) {
        var s = document.createElement('span'), i = document.createElement('img'); i.src = art(id).replace('.webp', v + '.webp'); i.alt = ''; if (/^card(-in)?\/[^/]+$/.test(id)) i.className = 'full'; s.appendChild(i); sides.appendChild(s);
      });
    });
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  document.addEventListener('click', function (e) {
    var t = e.target, b; if (!t.closest) return;
    if ((b = t.closest('[data-paper-theme]'))) {
      theme = b.getAttribute('data-paper-theme'); shown = STEP;
      document.querySelectorAll('[data-paper-theme]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      return apply();
    }
    if ((b = t.closest('[data-paper-view]'))) return view(b.getAttribute('data-paper-view').split(' '));
    if (t === dlg || t.closest('[data-paper-close]')) dlg.close();
  });
  more.addEventListener('click', function () { shown += STEP; apply(); });
  q.addEventListener('input', function () { shown = STEP; apply(); });
  document.addEventListener('lhh-mlang', language);
  apply(); language();
})();
