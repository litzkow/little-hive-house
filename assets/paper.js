/* bookmarks.html, stickers.html, cards.html and the mixed row of the home page (30 Dec 2026): themes, search, the
   language of the pieces, a bigger look, and Add to cart. Prices and sets: functions/catalog.json "paper". */
(function () {
  var L = window.LHH, main = document.querySelector('[data-paper]'), kind = main && main.getAttribute('data-paper'), LG = /^(pt|es|fr|fil|vi|zh|ko|ru|ar)$/;
  /* the round stickers go on sale by themselves on 11 Jan 2027, midnight in Georgia (functions/pricing.js has the same date) */
  var ROUND_FROM = 1799643600000, ROUND = Date.now() >= ROUND_FROM;
  if (ROUND) { document.querySelectorAll('[data-round]').forEach(function (x) { x.hidden = false; }); document.querySelectorAll('[data-no-round]').forEach(function (x) { x.hidden = true; }); }
  function art(id) { var m = /^(?:sticker|card)\/([a-z0-9-]+\/[a-z0-9-]+)$/.exec(id); return encodeURI('assets/art/' + (m ? m[1] : '_paper/' + id) + '.webp'); }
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
  var q = document.getElementById('paper-q'), more = document.getElementById('paper-more'), none = document.getElementById('paper-none'), cats = [].slice.call(document.querySelectorAll('[data-cat]')), theme = '', shape = kind === 'sticker' ? 'square' : '', STEP = 36, shown = STEP, data = null, cur = 'en';
  /* the round and the rectangle ones first, then the cute drawings, which come round too */
  function form(s) {
    shape = s; theme = ''; shown = STEP; main.setAttribute('data-shape', s);
    document.querySelectorAll('[data-paper-theme]').forEach(function (x) { x.setAttribute('aria-pressed', String(!x.getAttribute('data-paper-theme'))); });
    document.querySelector('.paper-chips').hidden = s !== 'square'; document.querySelector('[data-sizes]').hidden = s !== 'square';
    var own = all.filter(function (li) { return li.getAttribute('data-shapes') === s; }), rest = all.filter(function (li) { return own.indexOf(li) < 0; }), g = all[0].parentNode;
    all = s === 'square' ? order.slice() : own.concat(rest); all.forEach(function (li) { g.appendChild(li); }); apply();
  }
  var order = all.slice();
  function apply() {
    var term = q.value.trim().toLowerCase(), n = 0;
    all.forEach(function (li) {
      var ok = (!shape || (' ' + li.getAttribute('data-shapes') + ' ').indexOf(' ' + shape + ' ') >= 0) && (!theme || li.getAttribute('data-theme') === theme) && (!term || li.getAttribute('data-search').indexOf(term) >= 0);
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
    sides.textContent = ''; sides.className = 'paper-sides ps-' + kind + (shape === 'round' ? ' ps-round' : '') + (ids[1] && /^card-left/.test(ids[1]) ? ' ps-open' : ids.length > 1 ? ' ps-many' : '');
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
  /* stickers.html: a pack of 6, 12 or 20 they pick themselves, each sticker in its size (2, 3 or 4 inches), in the tray at the
     bottom of the screen; full, it goes to the cart. Each one costs what it costs in a pack of that many (functions/pricing.js mixedPack). */
  var tray = document.querySelector('[data-tray]');
  if (tray) (function () {
    var KEY = 'lhh-pack', T = JSON.parse(tray.getAttribute('data-tray')), $ = function (q) { return tray.querySelector(q); }, row = $('.tray-row'), go = $('[data-tray-go]'), left = $('[data-tray-left]');
    var size = 6, got = [], sizes = [], next = 3, open = -1, SZ = [2, 2.5, 3, 3.2, 4], TYPE = { 2: 'sticker', 2.5: 'sticker-round', 3: 'sticker-big', 3.2: 'sticker-wide', 4: 'sticker-xl' }, NAME = { 2: 'Sticker', 2.5: 'Round sticker', 3: 'Large sticker', 3.2: 'Rectangle sticker', 4: 'Extra large sticker' };
    var FULL = { 2: '2 × 2 in', 2.5: '2.5 in round', 3: '3 × 3 in', 3.2: '3 × 2 in', 4: '4 × 4 in' }, MIX = { 2: '2 in', 2.5: '2.5 in round', 3: '3 in', 3.2: '3 × 2 in', 4: '4 in' }, last = 3;
    /* the sizes one sticker comes in: same as functions/pricing.js sizesFor() */
    function may(id) { return /^sticker\/round-/.test(id) ? (ROUND ? [2.5] : []) : /^sticker\/wide-/.test(id) ? [3.2] : /^sticker\/cute-/.test(id) && ROUND ? [2, 3, 4, 2.5] : [2, 3, 4]; }
    function shapeOf(z) { return z === 2.5 ? 'round' : z === 3.2 ? 'wide' : 'square'; }
    try {
      var o = JSON.parse(localStorage.getItem(KEY));
      if (o && T[2][o.n] && Array.isArray(o.s) && o.s.every(function (x) { return /^sticker\/[a-z0-9\/-]+$/.test(x); })) { size = o.n; got = o.s.slice(0, size); sizes = got.map(function (x, i) { var z = o.z && o.z[i], m = may(x); return m.indexOf(z) >= 0 ? z : m[0]; }); if (T[o.x]) next = o.x; }
    } catch (e) {}
    function each(z) { return Math.round(T[z][size] * 100 / size); }   /* in cents */
    function usd(c) { return '$' + (c / 100).toFixed(2).replace(/\.00$/, ''); }
    function press(at, v) { document.querySelectorAll('[' + at + ']').forEach(function (b) { b.setAttribute('aria-pressed', String(Number(b.getAttribute(at)) === v)); }); }
    function show() {
      if (open >= got.length) open = -1;
      row.textContent = '';
      for (var n = 0; n < size; n++) {
        var x = document.createElement(got[n] ? 'button' : 'span'); x.className = 'slot';
        if (got[n]) {
          x.type = 'button'; x.setAttribute('data-slot', n); x.setAttribute('aria-label', 'Change this sticker'); x.setAttribute('aria-expanded', String(open === n)); x.className += ' s' + String(sizes[n]).replace('.', '-');
          var i = document.createElement('img'), t = document.createElement('small'); i.src = art(got[n]); i.alt = ''; t.textContent = shapeOf(sizes[n]) === 'square' ? $('[data-slot-size="' + sizes[n] + '"]').textContent.replace(/[^\d.,]/g, '') : ''; t.hidden = !t.textContent; t.setAttribute('aria-hidden', 'true'); x.appendChild(i); x.appendChild(t);
        }
        row.appendChild(x);
      }
      var miss = size - got.length, sum = sizes.reduce(function (a, z) { return a + each(z); }, 0) + miss * each(next);
      go.disabled = miss > 0; left.textContent = miss ? (miss === 1 ? '1 to go' : miss + ' to go') : 'Your pack is ready';
      $('[data-tray-price]').textContent = usd(sum); tray.classList.toggle('n12', size > 6); tray.classList.toggle('n20', size === 20); tray.hidden = !got.length;
      $('.tray-edit').hidden = open < 0; $('.tray-buy').hidden = open >= 0; if (open >= 0) { var ok = may(got[open]); press('data-slot-size', sizes[open]); tray.querySelectorAll('[data-slot-size]').forEach(function (b) { b.hidden = ok.length < 2 || ok.indexOf(Number(b.getAttribute('data-slot-size'))) < 0; }); }
      document.body.classList.toggle('has-tray', got.length > 0);
      press('data-pack-size', size); press('data-size', next); document.querySelectorAll('[data-shape-b]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-shape-b') === shapeOf(next))); });
      document.querySelectorAll('[data-pack-price]').forEach(function (b) { b.textContent = usd(T[next][b.getAttribute('data-pack-price')] * 100); });
      document.querySelectorAll('[data-size-each]').forEach(function (b) { b.textContent = usd(each(b.getAttribute('data-size-each'))); });
      try { localStorage.setItem(KEY, JSON.stringify({ n: size, s: got, z: sizes, x: next })); } catch (e) {}
    }
    document.addEventListener('click', function (e) {
      var t = e.target.closest && e.target.closest('[data-pick],[data-slot],[data-slot-size],[data-slot-ok],[data-unpick],[data-pack-size],[data-size],[data-shape-b],[data-tray-go]'); if (!t || t.hasAttribute('data-paper-add')) return;
      if (t.hasAttribute('data-pack-size')) { size = Number(t.getAttribute('data-pack-size')); got = got.slice(0, size); sizes = sizes.slice(0, size); }
      else if (t.hasAttribute('data-size')) next = last = Number(t.getAttribute('data-size'));
      else if (t.hasAttribute('data-shape-b')) { var s = t.getAttribute('data-shape-b'); next = s === 'round' ? 2.5 : s === 'wide' ? 3.2 : last; form(s); }
      else if (t.hasAttribute('data-slot')) { var k = Number(t.getAttribute('data-slot')); open = open === k ? -1 : k; }
      else if (t.hasAttribute('data-slot-size')) { sizes[open] = Number(t.getAttribute('data-slot-size')); }
      else if (t.hasAttribute('data-slot-ok')) open = -1;
      else if (t.hasAttribute('data-unpick')) { got.splice(open, 1); sizes.splice(open, 1); open = -1; }
      else if (t.hasAttribute('data-pick')) {
        open = -1;
        if (got.length >= size) { show(); tray.classList.remove('nudge'); void tray.offsetWidth; tray.classList.add('nudge'); return; }
        got.push(t.getAttribute('data-pick')); sizes.push(next);
      } else {
        if (got.length !== size) return;
        var mix = sizes.some(function (z) { return z !== sizes[0]; }), z0 = mix ? 2 : sizes[0];
        var what = mix ? SZ.map(function (z) { var n = sizes.filter(function (y) { return y === z; }).length; return n ? MIX[z] + ' (' + n + ')' : ''; }).filter(Boolean).join(' · ') : FULL[z0];
        L.addLine({ id: 'sticker-pack/' + size + '~' + Date.now().toString(36), kind: 'paper', type: TYPE[z0], typeName: NAME[z0], name: 'Your own pack, ' + size + ' stickers', detail: NAME[z0] + ' · ' + what,
          price: sizes.reduce(function (a, z) { return a + each(z); }, 0) / 100, qty: 1, set: size, ids: got.slice(), allSizes: sizes.slice(), sizes: mix ? sizes.slice() : undefined, thumb: art(got[0]) }, true);
        got = []; sizes = []; open = -1; show(); L.openCart(); return;
      }
      show();
    });
    var ask = new URLSearchParams(location.search).get('shape'); next = ask === 'round' && ROUND ? 2.5 : ask === 'wide' ? 3.2 : SZ.indexOf(next) % 2 ? 3 : next; last = shapeOf(next) === 'square' ? next : 3;
    show(); if (next !== last) form(shapeOf(next));
  })();
  more.addEventListener('click', function () { shown += STEP; apply(); });
  q.addEventListener('input', function () { shown = STEP; apply(); });
  document.addEventListener('lhh-mlang', language);
  var first = document.querySelector('[data-paper-theme="' + (new URLSearchParams(location.search).get('theme') || '').replace(/[^a-z-]/g, '') + '"]');
  if (first && first.getAttribute('data-paper-theme')) { first.click(); setTimeout(function () { first.parentNode.scrollLeft = first.offsetLeft - first.parentNode.offsetLeft - 60; document.getElementById('all').scrollIntoView(); }, 350); } else apply();
  if (!theme && (cats.length || document.querySelector('[data-when]'))) apply();   /* site.js may have changed the order */
  language();
})();
