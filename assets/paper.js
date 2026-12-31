/* bookmarks.html, stickers.html, cards.html and the mixed row of the home page (30 Dec 2026): themes, search, the
   language of the pieces, a bigger look, and Add to cart. Prices and sets: functions/catalog.json "paper". */
(function () {
  var L = window.LHH, main = document.querySelector('[data-paper]'), kind = main && main.getAttribute('data-paper'), LG = /^(pt|es|fr|fil|vi|zh|ko|ru|ar)$/;
  function art(id) { var m = /^(?:sticker|card)\/([a-z0-9-]+\/[a-z0-9-]+)$/.exec(id); return 'assets/art/' + (m ? m[1] : '_paper/' + id) + '.webp'; }
  /* a folded card: the front, the two pages inside, the back */
  L.cardSides = function (id) { var s = id.slice(5), b = s.replace(/-(pt|es|fr|fil|vi|zh|ko|ru|ar)$/, ''); return [id, 'card-left/' + b, 'card-in/' + s, 'card-back/' + b]; };
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-paper-add]');
    if (!b) return;
    var id = b.getAttribute('data-paper-add'), set = Number(b.getAttribute('data-set')) || 0, k = b.getAttribute('data-kind'), i = b.parentNode.querySelector('img');
    L.addLine({ id: id, kind: 'paper', type: b.getAttribute('data-type'), typeName: k, name: b.getAttribute('data-name'), detail: k + ' · ' + b.getAttribute('data-size'),
      price: Number(b.getAttribute('data-price')), qty: 1, set: set || undefined, thumb: i ? i.getAttribute('src').replace(/^.*?assets\//, 'assets/') : undefined });
  });
  /* one piece in a language: its picture, its name and what goes to the cart (English when it isn't drawn in it) */
  function put(li, title, lang) {
    var base = li.getAttribute('data-base'), id = base + (lang ? '-' + lang : ''), h = li.querySelector('h3'), b = li.querySelector('[data-paper-add],[data-pick]'), at = b.hasAttribute('data-pick') ? 'data-pick' : 'data-paper-add', v = li.querySelector('[data-paper-view]');
    if (!li.lhhEn) li.lhhEn = h.textContent;
    title = title || li.lhhEn;
    if (b.getAttribute(at) === id) return;
    li.querySelector('img').src = art(id); h.textContent = title; b.setAttribute(at, id); b.setAttribute('data-name', title); if (v) v.setAttribute('data-paper-view', id);
  }
  /* bookmarks.html and cards.html: how many they have in the cart, and the next price */
  var strip = document.querySelector('[data-strip]');
  if (strip) (function () {
    var k = strip.getAttribute('data-strip'), D = JSON.parse(strip.getAttribute('data-steps'));
    function tell() {
      var n = 0; L.cart().forEach(function (l) { if (l.kind === 'paper' && l.type === k && !l.set) n += l.qty; });
      var next = D.filter(function (d) { return d[0] > n; })[0];
      strip.hidden = !n; document.body.classList.toggle('has-steps', n > 0); if (!n) return;
      strip.querySelector('[data-strip-n]').textContent = n + ' in your cart'; strip.querySelector('[data-strip-next]').textContent = next ? 'Add ' + (next[0] - n) + ' more: ' + next[0] + ' for $' + next[1] : '';
    }
    document.addEventListener('lhh:cart', function () { setTimeout(tell, 0); }); tell();
  })();
  if (!main) {   /* the home page speaks the site's language */
    var g = window.LHH_LANG || 'en';
    if (LG.test(g)) document.querySelectorAll('[data-langs]').forEach(function (li) { var t = JSON.parse(li.getAttribute('data-langs')); if (t[g]) put(li, t[g], g); });
    return;
  }
  var dlg = document.getElementById('paper-dlg'), sides = document.getElementById('paper-sides'), all = [].slice.call(document.querySelectorAll('.paper-grid > .paper'));
  var q = document.getElementById('paper-q'), more = document.getElementById('paper-more'), none = document.getElementById('paper-none'), cats = [].slice.call(document.querySelectorAll('[data-cat]')), theme = '', STEP = 36, shown = STEP, data = null, cur = 'en';
  function apply() {
    var term = q.value.trim().toLowerCase(), n = 0;
    all.forEach(function (li) {
      var ok = (!theme || li.getAttribute('data-theme') === theme) && (!term || li.getAttribute('data-search').indexOf(term) >= 0);
      if (ok) n++;
      li.hidden = !ok || n > shown;
    });
    more.parentNode.hidden = n <= shown; none.hidden = n > 0;
    if (cats.length) rows(term);
  }
  /* cards.html: with no theme and no search, one row of each occasion, to slide sideways; else a plain grid of what fits */
  function rows(term) {
    var open = !theme && !term;
    cats.forEach(function (c) {
      var ls = [].slice.call(c.querySelectorAll('.paper'));
      if (open) ls.forEach(function (li, n) { li.hidden = n >= 8; });
      c.hidden = !ls.some(function (li) { return !li.hidden; });
      c.querySelector('.cat-all').hidden = !open || ls.length <= 8;
      c.querySelector('.paper-grid').classList.toggle('side', open);
    });
    if (open) more.parentNode.hidden = true;
  }
  function speak() {
    document.querySelectorAll('.paper-hero-art img').forEach(function (i, n) {
      if (!i.lhhId) i.lhhId = i.getAttribute('src').replace(/^.*?assets\/art\/(_paper\/)?/, '').replace('.webp', '');
      var base = i.lhhId.replace(/^(bookmark|card|sticker)\//, ''), has = data && data.t[base] && data.t[base][cur];
      i.src = 'assets/art/' + (/^(bookmark|card|sticker)\//.test(i.lhhId) ? '_paper/' : '') + i.lhhId + (has ? '-' + cur : '') + '.webp';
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
  function view(ids) {
    if (kind === 'card' && ids.length === 1) ids = L.cardSides(ids[0]);
    sides.textContent = ''; sides.className = 'paper-sides ps-' + kind + (ids[1] && /^card-left/.test(ids[1]) ? ' ps-open' : ids.length > 1 ? ' ps-many' : '');
    ids.forEach(function (id) {
      (kind === 'bookmark' && ids.length === 1 ? ['', '_v'] : ['']).forEach(function (v) {
        var s = document.createElement('span'), i = document.createElement('img'); i.src = art(id).replace('.webp', v + '.webp'); i.alt = ''; if (/^card/.test(id)) i.className = 'full'; s.appendChild(i); sides.appendChild(s);
      });
    });
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  document.addEventListener('click', function (e) {
    var t = e.target, b; if (!t.closest) return;
    if ((b = t.closest('[data-paper-theme]'))) {
      theme = b.getAttribute('data-paper-theme'); shown = STEP;
      document.querySelectorAll('[data-paper-theme]').forEach(function (x) { if (!x.hasAttribute('data-to')) x.setAttribute('aria-pressed', String(x.getAttribute('data-paper-theme') === theme)); });
      apply();
      if (b.hasAttribute('data-to')) b.closest('[data-cat]').scrollIntoView();
      return;
    }
    if ((b = t.closest('[data-paper-view]'))) return view(b.getAttribute('data-paper-view').split(' '));
    if (t === dlg || t.closest('[data-paper-close]')) dlg.close();
  });
  /* stickers.html: a pack of 6 or 12 they pick themselves, in the tray at the bottom of the screen; full, it goes to the cart */
  var tray = document.querySelector('[data-tray]');
  if (tray) (function () {
    var KEY = 'lhh-pack', T = JSON.parse(tray.getAttribute('data-tray')), row = tray.querySelector('.tray-row'), go = tray.querySelector('[data-tray-go]'), left = tray.querySelector('[data-tray-left]'), size = 6, got = [];
    try { var o = JSON.parse(localStorage.getItem(KEY)); if (o && T[o.n] && Array.isArray(o.s)) { size = o.n; got = o.s.slice(0, size); } } catch (e) {}
    function show() {
      row.textContent = '';
      for (var n = 0; n < size; n++) {
        var x = document.createElement(got[n] ? 'button' : 'span'); x.className = 'slot';
        if (got[n]) { x.type = 'button'; x.setAttribute('data-unpick', n); x.setAttribute('aria-label', 'Take it out'); var i = document.createElement('img'); i.src = art(got[n]); i.alt = ''; x.appendChild(i); }
        row.appendChild(x);
      }
      var miss = size - got.length;
      go.disabled = miss > 0; left.textContent = miss ? (miss === 1 ? '1 to go' : miss + ' to go') : 'Your pack is ready';
      tray.querySelector('[data-tray-price]').textContent = '$' + T[size]; tray.classList.toggle('n12', size > 6); tray.classList.toggle('n20', size === 20); tray.hidden = !got.length;
      document.body.classList.toggle('has-tray', got.length > 0);
      document.querySelectorAll('[data-pack-size]').forEach(function (b) { b.setAttribute('aria-pressed', String(Number(b.getAttribute('data-pack-size')) === size)); });
      try { localStorage.setItem(KEY, JSON.stringify({ n: size, s: got })); } catch (e) {}
    }
    document.addEventListener('click', function (e) {
      var t = e.target.closest && e.target.closest('[data-pick],[data-unpick],[data-pack-size],[data-tray-go]'); if (!t) return;
      if (t.hasAttribute('data-pack-size')) { size = Number(t.getAttribute('data-pack-size')); got = got.slice(0, size); }
      else if (t.hasAttribute('data-unpick')) got.splice(Number(t.getAttribute('data-unpick')), 1);
      else if (t.hasAttribute('data-pick')) {
        if (got.length >= size) { tray.classList.remove('nudge'); void tray.offsetWidth; tray.classList.add('nudge'); return; }
        got.push(t.getAttribute('data-pick'));
      } else {
        if (got.length !== size) return;
        L.addLine({ id: 'sticker-pack/' + size + '~' + Date.now().toString(36), kind: 'paper', type: 'sticker', typeName: 'Sticker', name: 'Your own pack, ' + size + ' stickers', detail: 'Sticker · 2 × 2 in', price: T[size], qty: 1, set: size, ids: got.slice(), thumb: art(got[0]) }, true);
        got = []; show(); L.openCart(); return;
      }
      show();
    });
    show();
  })();
  more.addEventListener('click', function () { shown += STEP; apply(); });
  q.addEventListener('input', function () { shown = STEP; apply(); });
  document.addEventListener('lhh-mlang', language);
  var first = document.querySelector('[data-paper-theme="' + (new URLSearchParams(location.search).get('theme') || '').replace(/[^a-z-]/g, '') + '"]');
  if (first && first.getAttribute('data-paper-theme')) { first.click(); setTimeout(function () { first.parentNode.scrollLeft = first.offsetLeft - first.parentNode.offsetLeft - 60; document.getElementById('all').scrollIntoView(); }, 350); } else apply();
  if (!theme && (cats.length || document.querySelector('[data-when]'))) apply();   /* site.js may have changed the order */
  language();
})();
