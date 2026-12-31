/* make.html (30 Dec 2026): the customer's own bookmark, sticker or card. The art is the shop's, without its words
   (tools/papel/bases.py); they write a name or a phrase, add a photo, pick the lettering and its color, and see it right away.
   On Add to cart the piece is drawn at print size and goes up as uploads/<uid>/<id>/1.png (a card's inside page: 2.png). */
(function () {
  var root = document.querySelector('[data-make]'); if (!root) return;
  var J = JSON.parse(document.getElementById('mk-data').textContent), $ = function (q) { return root.querySelector(q); }, $$ = function (q) { return [].slice.call(root.querySelectorAll(q)); };
  var cv = $('canvas'), cx = cv.getContext('2d'), DIM = { bookmark: [600, 2100, 900, 3150], card: [1000, 1400, 1500, 2100], sticker: [1000, 1000, 900, 900] };
  var FONT = { play: ['italic', 'mk-play', 'Georgia, serif'], cav: ['normal', 'mk-cav', 'cursive'], dm: ['normal', 'mk-dm', 'Georgia, serif'], jos: ['normal', 'mk-jos', 'sans-serif'] };
  var q = new URLSearchParams(location.search), st = { k: J[q.get('type')] ? q.get('type') : 'bookmark', d: new Map(), font: 'play', color: '', side: 'front', sz: 'sticker-big', many: new Map([['bookmark', 1], ['sticker', 6], ['card', 1]]), mode: 'art', g: '', shown: 0, photo: null, z: 1, x: 0, y: 0, auto: true }, imgs = {};
  function list(k) { return J[k || st.k].filter(function (b) { return !!b.f === (st.mode === 'photo'); }); }
  function first() { Object.keys(J).forEach(function (k) { if (!st.d.get(k) || !!st.d.get(k).f !== (st.mode === 'photo')) st.d.set(k, list(k)[0]); }); }
  var want = (J[st.k] || []).filter(function (b) { return b.s === q.get('design'); })[0]; if ((want && want.f) || q.get('start') === 'photo') st.mode = 'photo';
  first(); if (want) st.d.set(st.k, want);
  /* opened inside Hive Admin, to make a personalized piece of an Etsy order: the picture goes back to the order, not to the cart */
  var OWN = q.get('order') === '1' && window.parent !== window;
  if (OWN) { document.body.classList.add('mk-embed'); if (J_SIZE(q.get('size'))) st.sz = q.get('size'); $('[name="words"]').value = (q.get('words') || '').slice(0, 90); $('[name="inside"]').value = (q.get('inside') || '').slice(0, 300); $('[data-mk-buy]').textContent = q.get('ok') === 'pt' ? 'Pôr no pedido' : 'Put it in the order'; }
  function J_SIZE(k) { return ['sticker', 'sticker-big', 'sticker-xl'].indexOf(k) >= 0; }
  function msg(id) { return $('[data-msg="' + id + '"]').textContent; }
  function load(src) { return imgs[src] || (imgs[src] = new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { delete imgs[src]; no(new Error('no image')); }; i.src = src; })); }
  function base() { return st.d.get(st.k); }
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
  /* where their photo goes, until they choose one: a dashed box, a camera and "Your photo here", never someone else's picture */
  function empty(g, f) {
    var m = Math.min(f[2], f[3]), x = f[0] + f[2] / 2, y = f[1] + f[3] / 2 - m * .06, z = m / 300, pad = m * .035;
    g.save(); g.beginPath(); if (f[4] && g.roundRect) g.roundRect(f[0], f[1], f[2], f[3], f[4]); else g.rect(f[0], f[1], f[2], f[3]); g.clip();
    g.fillStyle = '#e9dcc2'; g.fillRect(f[0], f[1], f[2], f[3]); g.strokeStyle = '#6a5845'; g.lineWidth = 7 * z; g.lineJoin = 'round'; g.setLineDash([26 * z, 18 * z]);
    g.beginPath(); if (f[4] && g.roundRect) g.roundRect(f[0] + pad, f[1] + pad, f[2] - 2 * pad, f[3] - 2 * pad, f[4]); else g.rect(f[0] + pad, f[1] + pad, f[2] - 2 * pad, f[3] - 2 * pad); g.stroke(); g.setLineDash([]);
    g.translate(x, y); g.scale(z * .8, z * .8); g.fillStyle = '#fffcf4'; g.lineWidth = 9; g.beginPath(); [[-70, -34], [-36, -34], [-20, -58], [20, -58], [36, -34], [70, -34], [70, 54], [-70, 54]].forEach(function (p, n) { if (n) g.lineTo(p[0], p[1]); else g.moveTo(p[0], p[1]); }); g.closePath(); g.fill(); g.stroke();
    g.beginPath(); g.arc(0, 8, 27, 0, 7); g.stroke(); g.restore();
    var t = msg('yours'), s = m * .095; g.fillStyle = '#3d3128'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = '700 ' + s + 'px Figtree, "Noto Sans", sans-serif'; var w = g.measureText(t).width; if (w > f[2] * .84) { s *= f[2] * .84 / w; g.font = '700 ' + s + 'px Figtree, "Noto Sans", sans-serif'; }
    g.fillText(t, x, y + m * .26);
  }
  function paint(g, W, side, ghost) {
    var D = DIM[st.k], b = base(), z = W / D[0]; g.setTransform(z, 0, 0, z, 0, 0); g.imageSmoothingQuality = 'high';
    if (side === 'inside') { g.fillStyle = '#fff'; g.fillRect(0, 0, D[0], D[1]); words(g, [500, 560, 760, 820], val('inside'), '', '#3d3128', 62); return Promise.resolve(); }
    return Promise.all([load(encodeURI('assets/art/_paper/base/' + st.k + '-' + b.s + '.webp')), b.f ? st.photo : null]).then(function (r) {
      g.setTransform(z, 0, 0, z, 0, 0); g.drawImage(r[0], 0, 0, D[0], D[1] + 3);
      if (b.f && !r[1]) empty(g, b.f);
      else if (b.f) {
        var f = b.f, i = r[1], s = Math.max(f[2] / i.width, f[3] / i.height) * st.z, iw = i.width * s, ih = i.height * s, mx = (iw - f[2]) / 2, my = (ih - f[3]) / 2;
        if (st.auto) st.y = my * .6;   /* faces are near the top; it stays there until they move it */
        st.x = Math.max(-mx, Math.min(mx, st.x)); st.y = Math.max(-my, Math.min(my, st.y));
        g.save(); g.beginPath(); if (f[4] && g.roundRect) g.roundRect(f[0], f[1], f[2], f[3], f[4]); else g.rect(f[0], f[1], f[2], f[3]); g.clip();
        g.drawImage(i, f[0] + f[2] / 2 - iw / 2 + st.x, f[1] + f[3] / 2 - ih / 2 + st.y, iw, ih); g.restore();
        if (b.k) { g.beginPath(); if (f[4] && g.roundRect) g.roundRect(f[0], f[1], f[2], f[3], f[4]); else g.rect(f[0], f[1], f[2], f[3]); g.lineWidth = 6; g.strokeStyle = b.k; g.stroke(); }
      }
      if (ghost && !val('words') && !val('line')) { g.globalAlpha = .5; words(g, b.t, msg('here'), '', st.color || b.c, st.k === 'bookmark' ? 84 : 100); g.globalAlpha = 1; return; }   /* where their words go: only on the screen, never in the file */
      words(g, b.t, val('words'), val('line'), st.color || b.c, st.k === 'bookmark' ? 120 : st.k === 'card' ? 140 : 230);
    });
  }
  var turn = 0;
  function draw() {
    var D = DIM[st.k], v = $('.mk-view').getBoundingClientRect(), z = Math.min((v.width - (st.k === 'card' ? 112 : 28)) / D[0], (v.height - (st.k === 'sticker' ? 88 : 28)) / D[1]), dpr = Math.min(2, window.devicePixelRatio || 1), t = ++turn;
    var off = document.createElement('canvas'); off.width = Math.round(D[0] * z * dpr); off.height = Math.round(D[1] * z * dpr); if (off.width < 2) return;
    paint(off.getContext('2d'), off.width, st.side, true).then(function () { if (t !== turn) return; cv.width = off.width; cv.height = off.height; cv.style.width = off.width / dpr + 'px'; cv.style.height = off.height / dpr + 'px'; cx.drawImage(off, 0, 0); });
  }
  function press(list, on) { list.forEach(function (b) { b.setAttribute('aria-pressed', String(on(b))); }); }
  var PAGE = { bookmark: 14, sticker: 18, card: 15 };
  function shelf() {
    var box = $('.mk-art'), ch = $('.mk-chips'), all = list(), gs = []; box.textContent = ''; ch.textContent = ''; box.className = 'mk-art k-' + st.k;
    all.forEach(function (b) { if (gs.indexOf(b.g) < 0) gs.push(b.g); });
    if (gs.indexOf(st.g) < 0) st.g = '';
    ch.hidden = gs.length < 2; if (!ch.hidden) [''].concat(gs).forEach(function (n) { var e = document.createElement('button'); e.type = 'button'; e.className = 'chip'; e.setAttribute('data-g', n); e.setAttribute('aria-pressed', String(n === st.g)); e.textContent = n || 'All'; ch.appendChild(e); });
    var L = all.filter(function (b) { return !st.g || b.g === st.g; }), now = base(), n = Math.max(st.shown, PAGE[st.k]);
    if (L.indexOf(now) >= n) L = [now].concat(L.filter(function (b) { return b !== now; }));   /* the one they chose is always in sight */
    L.slice(0, n).forEach(function (b, i) { var e = document.createElement('button'), m = document.createElement('img'); e.type = 'button'; e.setAttribute('aria-label', String(i + 1)); m.src = encodeURI('assets/art/_paper/base/' + st.k + '-' + b.s + '-s.webp'); m.alt = ''; m.loading = 'lazy'; e.appendChild(m); e.lhhB = b; box.appendChild(e); });
    var left = L.length - n; $('[data-mk-more]').hidden = left <= 0;
  }
  function price() { return J_PRICE[st.k === 'sticker' ? st.sz : st.k]; }
  var J_PRICE = JSON.parse(root.getAttribute('data-price'));
  function steps() { var P = price(); return P.packs || [[1, P.price]].concat(P.deals); }
  function cost(n) { return (steps().filter(function (p) { return p[0] === n; })[0] || [0, 0])[1]; }
  function usd(n) { return '$' + n.toFixed(2).replace(/\.00$/, ''); }
  function each(n) { return usd(Math.floor(cost(n) / n * 100 + 1e-6) / 100); }
  /* every quantity with its price, all in sight */
  function amounts() {
    var box = $('.mk-many'); box.textContent = '';
    steps().forEach(function (p) {
      var b = document.createElement('button'), n = document.createElement('b'), t = document.createElement('span'), e = document.createElement('small'); b.type = 'button'; b.className = 'mk-b'; b.setAttribute('data-many', p[0]);
      n.textContent = p[0]; t.textContent = usd(p[1]); b.appendChild(n); b.appendChild(t); if (p[0] > 1) { var v = document.createElement('span'), w = document.createElement('span'); v.textContent = each(p[0]) + ' '; w.textContent = 'each'; e.appendChild(v); e.appendChild(w); b.appendChild(e); } box.appendChild(b);
    });
  }
  function sync() {
    var b = base(), P = price(), n = st.many.get(st.k);
    press($$('[data-kind-tab]'), function (x) { return x.getAttribute('data-kind-tab') === st.k; }); press($$('.mk-art button'), function (x) { return x.lhhB === b; }); press($$('[data-mode]'), function (x) { return x.getAttribute('data-mode') === st.mode; });
    press($$('[data-font]'), function (x) { return x.getAttribute('data-font') === st.font; }); press($$('[data-color]'), function (x) { return x.getAttribute('data-color') === st.color; });
    press($$('[data-side]'), function (x) { return x.getAttribute('data-side') === st.side; }); press($$('[data-sz]'), function (x) { return x.getAttribute('data-sz') === st.sz; });
    $('[data-for="photo"]').hidden = !b.f; $('[data-for="tools"]').hidden = !b.f || !st.photo; $('[data-file-label]').textContent = st.photo ? 'Change the photo' : 'Choose your photo'; $('[data-art-legend]').textContent = b.f ? '2. Pick the layout' : '2. Pick the art';
    $('[data-for="inside"]').hidden = st.k !== 'card'; $('.mk-side').hidden = st.k !== 'card'; $('[data-for="size"]').hidden = st.k !== 'sticker';
    amounts(); press($$('[data-many]'), function (x) { return Number(x.getAttribute('data-many')) === n; });
    $('.mk-view').classList.toggle('side', st.k === 'card'); $('.mk-size').textContent = P.size;
    $('[data-mk-price]').textContent = usd(cost(n)); $('[data-mk-each]').textContent = n > 1 ? each(n) + ' each' : '';
    cv.classList.toggle('drag', !!(b.f && st.photo && st.side === 'front')); cv.classList.toggle('ask', !!(b.f && !st.photo && st.side === 'front')); draw();
  }
  function say(t, err) { var m = $('.mk-msg'); m.textContent = t || ''; m.classList.toggle('err', !!err); }
  root.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('button'); if (!t) return;
    if (t.hasAttribute('data-kind-tab')) { var nk = t.getAttribute('data-kind-tab'); if (!st.many.has(nk)) return; st.k = nk; st.side = 'front'; st.color = ''; st.g = ''; st.shown = 0; shelf(); }
    else if (t.hasAttribute('data-mode')) { st.mode = t.getAttribute('data-mode'); st.side = 'front'; st.color = ''; st.g = ''; st.shown = 0; first(); shelf(); }
    else if (t.hasAttribute('data-g')) { st.g = t.getAttribute('data-g'); st.shown = 0; shelf(); }
    else if (t.hasAttribute('data-mk-more')) { st.shown = Math.max(st.shown, PAGE[st.k]) + 30; shelf(); }
    else if (t.lhhB) { st.d.set(st.k, t.lhhB); st.side = 'front'; st.color = ''; }
    else if (t.hasAttribute('data-font')) st.font = t.getAttribute('data-font');
    else if (t.hasAttribute('data-color')) st.color = t.getAttribute('data-color');
    else if (t.hasAttribute('data-side')) st.side = t.getAttribute('data-side');
    else if (t.hasAttribute('data-sz')) st.sz = t.getAttribute('data-sz');
    else if (t.hasAttribute('data-many')) st.many.set(st.k, Number(t.getAttribute('data-many')));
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
  cv.addEventListener('click', function () { if (cv.classList.contains('ask')) $('[name="photo"]').click(); });
  cv.addEventListener('pointerdown', function (e) { if (!cv.classList.contains('drag')) return; grab = [e.clientX, e.clientY, st.x, st.y]; cv.setPointerCapture(e.pointerId); e.preventDefault(); });
  cv.addEventListener('pointermove', function (e) { if (!grab) return; st.auto = false; var k = DIM[st.k][0] / cv.getBoundingClientRect().width; st.x = grab[2] + (e.clientX - grab[0]) * k; st.y = grab[3] + (e.clientY - grab[1]) * k; draw(); });
  ['pointerup', 'pointercancel'].forEach(function (n) { cv.addEventListener(n, function () { grab = null; }); });
  ['contextmenu', 'dragstart'].forEach(function (n) { cv.addEventListener(n, function (e) { e.preventDefault(); }); });
  function file(side, w) { var D = DIM[st.k], c = document.createElement('canvas'); c.width = w || (st.k === 'sticker' && st.sz === 'sticker-xl' ? 1200 : D[2]); c.height = Math.round(c.width * D[1] / D[0]); return paint(c.getContext('2d'), c.width, side).then(function () { return c; }); }
  function png(c) { return new Promise(function (ok, no) { c.toBlob(function (b) { if (b) ok(b); else no(new Error('no-encode')); }, 'image/png'); }); }
  var busy = false;
  function buy(btn) {
    if (busy) return; var b = base(), a = val('words'), l = val('line'), ins = st.k === 'card' ? val('inside') : '', S = window.LHHStore, P = price(), N = st.many.get(st.k), pay = cost(N);
    if (b.f && !st.photo) return say(msg('photo'), true);
    if (!b.f && !a && !l) { say(msg('words'), true); return $('[name="words"]').focus(); }
    busy = true; btn.disabled = true; say(msg('wait'));
    if (OWN) {
      var made = { lhhMade: true, base: b.s, words: [a, l].filter(Boolean).join(' · ').replace(/\n/g, ' ') };
      document.fonts.ready.then(function () { return file('front'); }).then(png).then(function (x) { made.front = x; return ins ? file('inside').then(png) : null; })
        .then(function (x) { made.inside = x; window.parent.postMessage(made, location.origin); }, function () { say(msg('failed'), true); }).then(function () { busy = false; btn.disabled = false; });
      return;
    }
    var id = 'p' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), type = st.k === 'sticker' ? st.sz : st.k, out = {};
    function up(blob, n) { return S.ensureUser().then(function (u) { var path = 'uploads/' + u.uid + '/' + id + '/' + n + '.png'; return S.upload(path, blob, { contentType: 'image/png', customMetadata: { paper: type } }, function () {}).then(function () { return path; }); }); }
    document.fonts.ready.then(function () { return S.ready(); }).then(function () { return file('front'); }).then(png).then(function (x) { return up(x, 1); }).then(function (p) { out.file = p; return ins ? file('inside').then(png).then(function (x) { return up(x, 2); }) : null; })
      .then(function (p) { if (p) out.inside = p; return file('front', 120); }).then(function (c) {
        var w = [a, l].filter(Boolean).join(' · ').replace(/\n/g, ' ');
        var line = { id: 'custom/' + type + '~' + id, kind: 'paper', type: type, typeName: P.name, name: P.packs ? N + ' ' + P.own : P.own, detail: P.name + ' · ' + P.size, price: P.packs ? pay : P.price, qty: P.packs ? 1 : N, count: P.packs ? N : undefined, file: out.file, base: b.s, words: (w + (ins ? ' | ' + ins.replace(/\n/g, ' ') : '')).slice(0, 400), thumb: c.toDataURL('image/jpeg', .8) };
        if (out.inside) line.inside = out.inside;
        window.LHH.addLine(line, true); say(''); window.LHH.openCart();
        if (window.lhhTrack) window.lhhTrack('add_to_cart', { currency: 'USD', value: pay, items: [{ item_id: 'custom/' + type, item_name: P.own, price: P.packs ? pay : P.price, quantity: P.packs ? 1 : N }] });
      }, function () { say(msg('failed'), true); }).then(function () { busy = false; btn.disabled = false; });
  }
  shelf(); sync();
  var rs; window.addEventListener('resize', function () { clearTimeout(rs); rs = setTimeout(draw, 80); });
  if (document.fonts) { Object.keys(FONT).forEach(function (k) { document.fonts.load(FONT[k][0] + ' 400 40px ' + FONT[k][1]).then(draw, function () {}); }); }
})();
