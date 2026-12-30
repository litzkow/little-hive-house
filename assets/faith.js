/* faith.html (30 Dec 2026): one painting as a magnet or a sticker; the cards and the bookmarks have their own art,
   the ten traditions, the holy days coming up, search and the language of the pieces. The cart: site.js and paper.js. */
(function () {
  var grid = document.getElementById('faith-grid'); if (!grid) return;
  var all = [].slice.call(grid.children), takes = [].slice.call(document.querySelectorAll('[data-take]')), q = document.getElementById('faith-q'), more = document.getElementById('faith-more'), none = document.getElementById('faith-none');
  var dlg = document.getElementById('paper-dlg'), sides = document.getElementById('paper-sides'), LG = /^(pt|es|fr|fil|vi|zh|ko|ru|ar)$/, STEP = 36;
  var take = takes[0], faith = '', shown = STEP, data = null, cur = 'en';
  var a = function (e, n) { return e.getAttribute(n); };
  function money(p) { return '$' + (p % 1 ? p.toFixed(2) : p); }
  function pieceId(li) { var b = a(li, 'data-base'); return b + (data && data[b] && data[b][cur] ? '-' + cur : ''); }
  /* only the traditions that have something of this kind */
  function chips() {
    var k = a(take, 'data-take'), of = k === 'bookmark' || k === 'card' ? k : 'art', gone = false;
    document.querySelectorAll('[data-faith]').forEach(function (c) {
      var f = a(c, 'data-faith'); c.hidden = !!f && !all.some(function (li) { return a(li, 'data-of') === of && a(li, 'data-theme') === f; });
      if (c.hidden && f === faith) gone = true;
    });
    if (gone) pick(''); else draw();
  }
  function draw() {
    var k = a(take, 'data-take'), own = k === 'bookmark' || k === 'card', n = 0, term = q.value.trim().toLowerCase(), p = Number(a(take, 'data-price'));
    grid.className = 'products paper-grid ' + (k === 'bookmark' ? 'grid-bookmark' : k === 'card' ? 'grid-card' : 'grid-sticker');
    all.forEach(function (li) {
      var ok = a(li, 'data-of') === (own ? k : 'art') && (!faith || a(li, 'data-theme') === faith) && (!term || a(li, 'data-search').indexOf(term) >= 0);
      if (ok) n++;
      li.hidden = !ok || n > shown;
      if (!ok) return;
      var id = pieceId(li), b = li.querySelector('.btn'), h = li.querySelector('h3'), img = li.querySelector('img');
      if (!li.lhhEn) li.lhhEn = h.textContent;
      var name = data && data[a(li, 'data-base')] && data[a(li, 'data-base')][cur] || li.lhhEn, src = 'assets/art/' + (own ? '_paper/' : '') + id + '.webp';
      if (a(img, 'src') !== src) img.src = src;
      h.textContent = name; b.setAttribute('data-name', name);
      if (own) { b.setAttribute('data-paper-add', id); return; }
      li.querySelector('.price').textContent = money(p);
      if (k === 'magnet') { b.removeAttribute('data-paper-add'); b.setAttribute('data-add', id); }
      else {
        b.removeAttribute('data-add'); b.setAttribute('data-paper-add', k + '/' + id); b.setAttribute('data-type', k);
        ['kind', 'size', 'price'].forEach(function (x) { b.setAttribute('data-' + x, a(take, 'data-' + x)); });
      }
    });
    more.parentNode.hidden = n <= shown; none.hidden = n > 0;
  }
  function press(list, on) { list.forEach(function (x) { x.setAttribute('aria-pressed', String(x === on)); }); }
  function pick(f) { faith = f; shown = STEP; press([].slice.call(document.querySelectorAll('[data-faith]')), document.querySelector('[data-faith="' + f + '"]')); draw(); }
  function look(li) {
    var k = a(take, 'data-take'), id = pieceId(li);
    var pics = k === 'bookmark' ? ['_paper/' + id, '_paper/' + id + '_v'] : k === 'card' ? window.LHH.cardSides(id).map(function (x) { return '_paper/' + x; }) : [id];
    sides.textContent = ''; sides.className = 'paper-sides ps-' + (k === 'magnet' ? 'sticker' : k) + (k === 'card' ? ' ps-open' : '');
    pics.forEach(function (x) { var s = document.createElement('span'), m = document.createElement('img'); m.src = 'assets/art/' + x + '.webp'; m.alt = ''; if (k === 'card') m.className = 'full'; s.appendChild(m); sides.appendChild(s); });
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  document.addEventListener('click', function (e) {
    var t = e.target, b; if (!t.closest) return;
    if ((b = t.closest('[data-take]'))) { take = b; shown = STEP; press(takes, b); return chips(); }
    if ((b = t.closest('[data-faith]'))) return pick(a(b, 'data-faith'));
    if ((b = t.closest('[data-faith-view]'))) return look(b.closest('li'));
    if ((b = t.closest('[data-goto]'))) {   /* a holy day: its tradition, with its painting first */
      e.preventDefault(); q.value = ''; if (/bookmark|card/.test(a(take, 'data-take'))) { take = takes[0]; press(takes, take); chips(); }
      var li = grid.querySelector('[data-base="' + a(b, 'data-goto') + '"]');
      grid.insertBefore(li, grid.firstChild); all.splice(all.indexOf(li), 1); all.unshift(li); pick(a(b, 'data-f'));
      return document.querySelector('.takes').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    }
    if (t === dlg || t.closest('[data-paper-close]')) dlg.close();
  });
  more.addEventListener('click', function () { shown += STEP; draw(); });
  q.addEventListener('input', function () { shown = STEP; draw(); });
  /* the next holy days, from today on this phone or computer */
  function days() {
    var now = new Date(), today = new Date(now.getFullYear(), now.getMonth(), now.getDate()), row = document.querySelector('.day-row'), g = window.LHH_LANG || 'en', list = [];
    [].slice.call(row.children).forEach(function (li) {
      var p = a(li, 'data-day').split('-').map(Number), d = p.length === 3 ? new Date(p[0], p[1] - 1, p[2]) : new Date(today.getFullYear(), p[0] - 1, p[1]);
      if (p.length === 2 && d < today) d = new Date(today.getFullYear() + 1, p[0] - 1, p[1]);
      if (d >= today) list.push([d, li]);
    });
    list.sort(function (x, y) { return x[0] - y[0]; }).slice(0, 6).forEach(function (x) {
      var tm = x[1].querySelector('time');
      if (+x[0] === +today) { tm.textContent = 'Today'; x[1].className = 'today'; }
      else tm.textContent = x[0].toLocaleDateString(g === 'fil' ? 'fil-PH' : g === 'ar' ? 'ar-u-nu-latn' : g, { month: 'long', day: 'numeric' });
      x[1].hidden = false; row.appendChild(x[1]);
    });
    document.getElementById('days').hidden = !list.length;
  }
  function language() {
    var s = document.querySelector('[data-mlang-select]'), l = s && LG.test(s.value) ? s.value : 'en';
    if (l === cur) return;
    cur = l;
    if (data || l === 'en') return draw();
    fetch('assets/paper-faith.json').then(function (r) { return r.json(); }).then(function (d) { data = d; draw(); }).catch(function () { cur = 'en'; });
  }
  document.addEventListener('lhh-mlang', language);
  var want = new URLSearchParams(location.search).get('faith');
  days(); if (want && document.querySelector('[data-faith="' + want.replace(/[^a-z-]/g, '') + '"]')) pick(want); else draw(); language();
})();
