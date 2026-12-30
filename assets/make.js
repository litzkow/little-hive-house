/* make.html (30 Dec 2026): the customer's own bookmark, sticker or card. The art is the shop's, without its words
   (tools/papel/bases.py); they write a name or a phrase, add a photo, pick the lettering and its color, and see it right away.
   On Add to cart the piece is drawn at print size and goes up as uploads/<uid>/<id>/1.png (a card's inside page: 2.png). */
(function () {
  var root = document.querySelector('[data-make]'); if (!root) return;
  var J = JSON.parse(document.getElementById('mk-data').textContent), $ = function (q) { return root.querySelector(q); }, $$ = function (q) { return [].slice.call(root.querySelectorAll(q)); };
  var cv = $('canvas'), cx = cv.getContext('2d'), DIM = { bookmark: [600, 2100, 900, 3150], card: [1000, 1400, 1500, 2100], sticker: [1000, 1000, 900, 900] };
  var FONT = { play: ['italic', 'mk-play', 'Georgia, serif'], cav: ['normal', 'mk-cav', 'cursive'], dm: ['normal', 'mk-dm', 'Georgia, serif'], jos: ['normal', 'mk-jos', 'sans-serif'] };
  var q = new URLSearchParams(location.search), st = { k: J[q.get('type')] ? q.get('type') : 'bookmark', d: {}, font: 'play', color: '', side: 'front', big: false, many: 6, photo: null, z: 1, x: 0, y: 0, auto: true }, imgs = {};
  Object.keys(J).forEach(function (k) { st.d[k] = J[k][0]; });
  var want = (J[st.k] || []).filter(function (b) { return b.s === q.get('design'); })[0]; if (want) st.d[st.k] = want;
  function msg(id) { return $('[data-msg="' + id + '"]').textContent; }
  function load(src) { return imgs[src] || (imgs[src] = new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { delete imgs[src]; no(new Error('no image')); }; i.src = src; })); }
  function base() { return st.d[st.k]; }
  function css(size) { var f = FONT[st.font]; return f[0] + ' 400 ' + size + 'px ' + f[1] + ', "Playfair Display", "Noto Serif", ' + f[2]; }
  /* the words in the box: the split into lines that lets them be the biggest */
  function fit(g, text, w, h, max) {
    g.font = css(100);
    var wide = function (t) { return g.measureText(t).width / 100; }, LH = 1.12, best = null;
    function tryIt(L) { var s = Math.min(max, w / Math.max.apply(null, L.map(wide).concat(.01)), h / (L.length * LH)); if (!best || s > best.s * (L.length > best.L.length ? 1.12 : 1)) best = { L: L, s: s }; }
    if (/\n/.test(text)) {   /* they broke the lines themselves: each paragraph wraps, at the biggest size where it all fits */
      for (var z = max; z > 8; z *= .95) {
        var P = [];
        text.split('\n').forEach(function (t) { var c = ''; t.trim().split(/\s+/).forEach(function (x) { if (c && wide(c + ' ' + x) * z > w) { P.push(c); c = x; } else c = c ? c + ' ' + x : x; }); P.push(c); });
        if (P.length * z * LH <= h && Math.max.apply(null, P.map(wide)) * z <= w) break;
      }
      return { L: P, s: z };
    }
    var W = text.split(/\s+/).filter(Boolean); if (!W.length) return null;
    for (var n = 1; n <= Math.min(9, W.length); n++) {
      var goal = W.map(wide).reduce(function (a, b) { return a + b + .25; }, 0) / n, L = [], cur = '';
      W.forEach(function (x) { if (cur && wide(cur + ' ' + x) > goal * 1.08 && L.length < n - 1) { L.push(cur); cur = x; } else cur = cur ? cur + ' ' + x : x; }); L.push(cur); tryIt(L);
    }
    return best;
  }
  function words(g, box, a, b, color, max) {
    var w = box[2], h = box[3], hb = b ? Math.min(h * .26, max * .5) : 0, A = a ? fit(g, a, w, h - hb, max) : null, B = b ? fit(g, b, w, A ? hb : h, A ? Math.min(A.s * .5, max * .36) : max * .5) : null;
    var tall = (A ? A.L.length * A.s * 1.12 : 0) + (B ? B.L.length * B.s * 1.2 + (A ? A.s * .16 : 0) : 0), y = box[1] - tall / 2;
    g.fillStyle = color; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.direction = /[\u0590-\u08ff]/.test(a + b) ? 'rtl' : 'ltr';
    [[A, 1.12, 0], [B, 1.2, A ? A.s * .16 : 0]].forEach(function (p) { if (!p[0]) return; y += p[2]; g.font = css(p[0].s); p[0].L.forEach(function (t) { g.fillText(t, box[0], y + p[0].s * .86); y += p[0].s * p[1]; }); });
  }
  function val(n) { return $('[name="' + n + '"]').value.replace(/[ \t]+/g, ' ').trim(); }
  function paint(g, W, side) {
    var D = DIM[st.k], b = base(), z = W / D[0]; g.setTransform(z, 0, 0, z, 0, 0); g.imageSmoothingQuality = 'high';
    if (side === 'inside') { g.fillStyle = '#fff'; g.fillRect(0, 0, D[0], D[1]); words(g, [500, 560, 760, 820], val('inside'), '', '#3d3128', 62); return Promise.resolve(); }
    return Promise.all([load('assets/art/_paper/base/' + st.k + '-' + b.s + '.webp'), b.f ? (st.photo ? Promise.resolve(st.photo) : load('assets/stock/dog-2.webp')) : null]).then(function (r) {
      g.setTransform(z, 0, 0, z, 0, 0); g.drawImage(r[0], 0, 0, D[0], D[1] + 3);
      if (b.f) {
        var f = b.f, i = r[1], s = Math.max(f[2] / i.width, f[3] / i.height) * st.z, iw = i.width * s, ih = i.height * s, mx = (iw - f[2]) / 2, my = (ih - f[3]) / 2;
        if (st.auto) st.y = my * .6;   /* faces are near the top; it stays there until they move it */
        st.x = Math.max(-mx, Math.min(mx, st.x)); st.y = Math.max(-my, Math.min(my, st.y));
        g.save(); g.beginPath(); if (f[4] && g.roundRect) g.roundRect(f[0], f[1], f[2], f[3], f[4]); else g.rect(f[0], f[1], f[2], f[3]); g.clip();
        g.drawImage(i, f[0] + f[2] / 2 - iw / 2 + st.x, f[1] + f[3] / 2 - ih / 2 + st.y, iw, ih); g.restore();
        if (b.k) { g.beginPath(); if (f[4] && g.roundRect) g.roundRect(f[0], f[1], f[2], f[3], f[4]); else g.rect(f[0], f[1], f[2], f[3]); g.lineWidth = 6; g.strokeStyle = b.k; g.stroke(); }
      }
      words(g, b.t, val('words'), val('line'), st.color || b.c, st.k === 'bookmark' ? 120 : st.k === 'card' ? 140 : 230);
    });
  }
  var turn = 0;
  function draw() {
    var D = DIM[st.k], v = $('.mk-view').getBoundingClientRect(), z = Math.min((v.width - (st.k === 'card' ? 112 : 28)) / D[0], (v.height - (st.k === 'sticker' ? 88 : 28)) / D[1]), dpr = Math.min(2, window.devicePixelRatio || 1), t = ++turn;
    var off = document.createElement('canvas'); off.width = Math.round(D[0] * z * dpr); off.height = Math.round(D[1] * z * dpr); if (off.width < 2) return;
    paint(off.getContext('2d'), off.width, st.side).then(function () { if (t !== turn) return; cv.width = off.width; cv.height = off.height; cv.style.width = off.width / dpr + 'px'; cv.style.height = off.height / dpr + 'px'; cx.drawImage(off, 0, 0); });
  }
  function press(list, on) { list.forEach(function (b) { b.setAttribute('aria-pressed', String(on(b))); }); }
  function shelf() {
    var box = $('.mk-art'); box.textContent = ''; box.className = 'mk-art k-' + st.k;
    J[st.k].forEach(function (b, n) { var e = document.createElement('button'), i = document.createElement('img'); e.type = 'button'; e.setAttribute('aria-label', String(n + 1)); i.src = 'assets/art/_paper/base/' + st.k + '-' + b.s + '-s.webp'; i.alt = ''; i.loading = 'lazy'; e.appendChild(i); e.lhhB = b; box.appendChild(e); });
  }
  function price() { return J_PRICE[st.k === 'sticker' && st.big ? 'sticker-big' : st.k]; }
  var J_PRICE = JSON.parse(root.getAttribute('data-price'));
  function cost(n) { return (price().packs.filter(function (p) { return p[0] === n; })[0] || [0, 0])[1]; }
  function sync() {
    var b = base(), P = price();
    press($$('[data-kind-tab]'), function (x) { return x.getAttribute('data-kind-tab') === st.k; }); press($$('.mk-art button'), function (x) { return x.lhhB === b; });
    press($$('[data-font]'), function (x) { return x.getAttribute('data-font') === st.font; }); press($$('[data-color]'), function (x) { return x.getAttribute('data-color') === st.color; });
    press($$('[data-side]'), function (x) { return x.getAttribute('data-side') === st.side; }); press($$('[data-big]'), function (x) { return (x.getAttribute('data-big') === '1') === st.big; });
    $('[data-for="photo"]').hidden = !b.f; $('[data-for="tools"]').hidden = !b.f || !st.photo; $('[data-for="inside"]').hidden = st.k !== 'card'; $('.mk-side').hidden = st.k !== 'card'; $('[data-for="size"]').hidden = $('[data-for="many"]').hidden = st.k !== 'sticker';
    $$('[data-many]').forEach(function (x) { var n = Number(x.getAttribute('data-many')); if (P.packs) x.textContent = n + ' · $' + cost(n); x.setAttribute('aria-pressed', String(n === st.many)); });
    $('.mk-view').classList.toggle('side', st.k === 'card'); $('.mk-size').textContent = P.size; var pk = !!P.packs, now = pk ? cost(st.many) : P.price;
    $('[data-mk-price]').textContent = '$' + now.toFixed(2).replace(/\.00$/, ''); $('[data-mk-each]').hidden = pk;
    $('[data-mk-deals]').innerHTML = pk ? '' : '<b class="deal">' + P.n + ' for $' + P.deal + '</b>';
    cv.classList.toggle('drag', !!(b.f && st.photo && st.side === 'front')); draw();
  }
  function say(t, err) { var m = $('.mk-msg'); m.textContent = t || ''; m.classList.toggle('err', !!err); }
  root.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('button'); if (!t) return;
    if (t.hasAttribute('data-kind-tab')) { st.k = t.getAttribute('data-kind-tab'); st.side = 'front'; st.color = ''; shelf(); }
    else if (t.lhhB) { st.d[st.k] = t.lhhB; st.side = 'front'; st.color = ''; }
    else if (t.hasAttribute('data-font')) st.font = t.getAttribute('data-font');
    else if (t.hasAttribute('data-color')) st.color = t.getAttribute('data-color');
    else if (t.hasAttribute('data-side')) st.side = t.getAttribute('data-side');
    else if (t.hasAttribute('data-big')) st.big = t.getAttribute('data-big') === '1';
    else if (t.hasAttribute('data-many')) st.many = Number(t.getAttribute('data-many'));
    else if (t.hasAttribute('data-move')) { var m = t.getAttribute('data-move').split(','); st.auto = false; st.x += Number(m[0]) * 18; st.y += Number(m[1]) * 18; }
    else if (t.hasAttribute('data-mk-buy')) return buy(t);
    else return;
    say(''); sync();
  });
  root.addEventListener('input', function (e) {
    var n = e.target.name;
    if (n === 'zoom') { st.z = Number(e.target.value); return draw(); }
    if (n === 'inside' && st.side !== 'inside') { st.side = 'inside'; return sync(); }
    if ((n === 'words' || n === 'line') && st.side !== 'front') { st.side = 'front'; return sync(); }
    if (n !== 'photo') draw();
  });
  $('[name="photo"]').addEventListener('change', function (e) {
    var f = e.target.files[0]; e.target.value = ''; if (!f) return;
    var u = URL.createObjectURL(f), i = new Image();
    i.onload = function () {   /* kept at up to 2600 px: more than the biggest piece prints */
      var s = Math.min(1, 2600 / Math.max(i.naturalWidth, i.naturalHeight)), c = document.createElement('canvas'); c.width = Math.round(i.naturalWidth * s); c.height = Math.round(i.naturalHeight * s);
      c.getContext('2d').drawImage(i, 0, 0, c.width, c.height); URL.revokeObjectURL(u); st.photo = c; st.auto = true; st.z = 1; st.x = st.y = 0; $('[name="zoom"]').value = 1;
      var fp = base().f; say(fp && Math.min(i.naturalWidth / fp[2], i.naturalHeight / fp[3]) < (st.k === 'card' ? .8 : .7) ? msg('small') : ''); st.side = 'front'; sync();
    };
    i.onerror = function () { URL.revokeObjectURL(u); say(msg('unreadable'), true); };
    i.src = u;
  });
  var grab = null;
  cv.addEventListener('pointerdown', function (e) { if (!cv.classList.contains('drag')) return; grab = [e.clientX, e.clientY, st.x, st.y]; cv.setPointerCapture(e.pointerId); e.preventDefault(); });
  cv.addEventListener('pointermove', function (e) { if (!grab) return; st.auto = false; var k = DIM[st.k][0] / cv.getBoundingClientRect().width; st.x = grab[2] + (e.clientX - grab[0]) * k; st.y = grab[3] + (e.clientY - grab[1]) * k; draw(); });
  ['pointerup', 'pointercancel'].forEach(function (n) { cv.addEventListener(n, function () { grab = null; }); });
  ['contextmenu', 'dragstart'].forEach(function (n) { cv.addEventListener(n, function (e) { e.preventDefault(); }); });
  function file(side, w) { var D = DIM[st.k], c = document.createElement('canvas'); c.width = w || D[2]; c.height = Math.round(c.width * D[1] / D[0]); return paint(c.getContext('2d'), c.width, side).then(function () { return c; }); }
  function png(c) { return new Promise(function (ok, no) { c.toBlob(function (b) { if (b) ok(b); else no(new Error('no-encode')); }, 'image/png'); }); }
  var busy = false;
  function buy(btn) {
    if (busy) return; var b = base(), a = val('words'), l = val('line'), ins = st.k === 'card' ? val('inside') : '', S = window.LHHStore, P = price();
    if (b.f && !st.photo) return say(msg('photo'), true);
    if (!b.f && !a && !l) { say(msg('words'), true); return $('[name="words"]').focus(); }
    busy = true; btn.disabled = true; say(msg('wait'));
    var id = 'p' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), type = st.k === 'sticker' && st.big ? 'sticker-big' : st.k, out = {};
    function up(blob, n) { return S.ensureUser().then(function (u) { var path = 'uploads/' + u.uid + '/' + id + '/' + n + '.png'; return S.upload(path, blob, { contentType: 'image/png', customMetadata: { paper: type } }, function () {}).then(function () { return path; }); }); }
    document.fonts.ready.then(function () { return S.ready(); }).then(function () { return file('front'); }).then(png).then(function (x) { return up(x, 1); }).then(function (p) { out.file = p; return ins ? file('inside').then(png).then(function (x) { return up(x, 2); }) : null; })
      .then(function (p) { if (p) out.inside = p; return file('front', 120); }).then(function (c) {
        var w = [a, l].filter(Boolean).join(' · ').replace(/\n/g, ' ');
        var line = { id: 'custom/' + type + '~' + id, kind: 'paper', type: type, typeName: P.name, name: P.packs ? st.many + ' ' + P.own : P.own, detail: P.name + ' · ' + P.size, price: P.packs ? cost(st.many) : P.price, qty: 1, count: P.packs ? st.many : undefined, file: out.file, base: b.s, words: (w + (ins ? ' | ' + ins.replace(/\n/g, ' ') : '')).slice(0, 400), thumb: c.toDataURL('image/jpeg', .8) };
        if (out.inside) line.inside = out.inside;
        window.LHH.addLine(line, true); say(''); window.LHH.openCart();
        if (window.lhhTrack) window.lhhTrack('add_to_cart', { currency: 'USD', value: P.packs ? cost(st.many) : P.price, items: [{ item_id: 'custom/' + type, item_name: P.own, price: P.packs ? cost(st.many) : P.price, quantity: 1 }] });
      }, function () { say(msg('failed'), true); }).then(function () { busy = false; btn.disabled = false; });
  }
  shelf(); sync();
  var rs; window.addEventListener('resize', function () { clearTimeout(rs); rs = setTimeout(draw, 80); });
  if (document.fonts) { Object.keys(FONT).forEach(function (k) { document.fonts.load(FONT[k][0] + ' 400 40px ' + FONT[k][1]).then(draw, function () {}); }); }
})();
