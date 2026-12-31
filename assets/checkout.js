/* Little Hive House: checkout from the cart drawer. Needs site.js and store.js first.
   While the store isn't connected the button keeps saying "Checkout opens soon".
   With photo packs in the cart: sign in anonymously (unless signed in), upload every photo to
   Storage under uploads/{uid}/{packId}/{n}.{ext} with a progress bar, then createCheckout → Stripe. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var S = window.LHHStore, L = window.LHH;
  var btn = $('checkout');
  if (!btn || !L) return;

  /* back from Stripe without paying */
  var qs = new URLSearchParams(location.search);
  if (qs.get('checkout') === 'canceled') {
    var u = new URL(location.href); u.searchParams.delete('checkout'); history.replaceState(null, '', u);
    setTimeout(function () { L.toast('Checkout canceled. Your cart is saved.'); if (L.cart().length) L.openCart(); }, 300);
  }
  if (!S || !S.configured) return;

  var LABEL = 'Checkout';
  btn.disabled = false; btn.textContent = LABEL;
  $('co').hidden = false; $('co-secure').hidden = false;
  var errEl = $('co-error'), prog = $('co-progress'), bar = $('co-bar'), fill = $('co-bar-fill'), plabel = $('co-progress-label');
  var busy = false;

  function setError(msg) { errEl.textContent = msg || ''; errEl.hidden = !msg; }
  function guard(e) { e.preventDefault(); e.returnValue = ''; }
  function progress(done, total, finished, count) {
    var pct = total ? Math.min(100, Math.round(done / total * 100)) : 0;
    prog.hidden = false;
    fill.style.width = pct + '%';
    bar.setAttribute('aria-valuenow', pct);
    plabel.textContent = finished >= count ? 'All ' + count + ' photos uploaded' : 'Uploading your ' + (count === 1 ? 'photo' : count + ' photos') + ' · ' + pct + '%';
    btn.textContent = finished >= count ? 'Opening secure checkout…' : 'Please keep this page open…';
  }

  /* ---------- photos ---------- */
  var EXT = { 'image/jpeg': 'jpg', 'image/jpg': 'jpg', 'image/png': 'png', 'image/heic': 'heic', 'image/heif': 'heic', 'image/webp': 'webp' };
  var MAX_SIDE = 4000;   /* plenty for a 2 in magnet at 300 dpi, even zoomed in */
  var BIG_FILE = 20 * 1024 * 1024;
  function viaImg(blob) {
    return new Promise(function (res, rej) {
      var u = URL.createObjectURL(blob), im = new Image();
      im.onload = function () { res({ src: im, w: im.naturalWidth, h: im.naturalHeight, done: function () { URL.revokeObjectURL(u); } }); };
      im.onerror = function () { URL.revokeObjectURL(u); rej(new Error('no-decode')); };
      im.src = u;
    });
  }
  function decode(blob) {
    if (!window.createImageBitmap) return viaImg(blob);
    return createImageBitmap(blob, { imageOrientation: 'from-image' })
      .catch(function () { return createImageBitmap(blob); })
      .then(function (bmp) { return { src: bmp, w: bmp.width, h: bmp.height, done: function () { if (bmp.close) bmp.close(); } }; })
      .catch(function () { return viaImg(blob); });
  }
  function toJpeg(blob) {
    return decode(blob).then(function (d) {
      var k = Math.min(1, MAX_SIDE / Math.max(d.w, d.h));
      var c = document.createElement('canvas'); c.width = Math.round(d.w * k); c.height = Math.round(d.h * k);
      var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
      g.drawImage(d.src, 0, 0, c.width, c.height); d.done();
      return new Promise(function (res, rej) { c.toBlob(function (b) { if (b) res(b); else rej(new Error('no-encode')); }, 'image/jpeg', 0.92); });
    });
  }
  /* → {blob, ext, type}: JPG, PNG and WebP go up as they are. HEIC becomes a JPG (the print server can't read HEIC);
     if this browser can't open it either, it goes up as it is and the owners get a note on the print sheet.
     Anything else (GIF, BMP, AVIF...) becomes a JPG. */
  function prepare(ph) {
    var got = ph.blob ? Promise.resolve(ph.blob)
      : ph.url && /^blob:/.test(ph.url) ? fetch(ph.url).then(function (r) { if (!r.ok) throw new Error('gone'); return r.blob(); })
      : Promise.reject(new Error('gone'));
    return got.catch(function () { var e = new Error('photos missing'); e.code = 'photos/missing'; throw e; }).then(function (b) {
      var type = (b.type || '').toLowerCase();
      if (!type && /\.(heic|heif)$/i.test(ph.file || '')) type = 'image/heic';
      if (type === 'image/heic' || type === 'image/heif') {
        return toJpeg(b).then(function (j) { return { blob: j, ext: 'jpg', type: 'image/jpeg' }; },
          function () { return { blob: b, ext: 'heic', type: 'image/heic' }; });
      }
      /* the store takes files up to 25 MB (storage.rules): a bigger photo (a 48 MP iPhone shot, a huge PNG) goes up as a
         4000 px JPG, still far more than a 2 in magnet needs, instead of failing at the last step */
      if (EXT[type] && b.size <= BIG_FILE) return { blob: b, ext: EXT[type], type: type === 'image/jpg' ? 'image/jpeg' : type };
      return toJpeg(b).then(function (j) { return { blob: j, ext: 'jpg', type: 'image/jpeg' }; }, function () {
        var e = new Error('photo unreadable'); e.code = 'photos/unreadable'; e.file = ph.file; throw e;
      });
    });
  }
  /* the TikTok page (assets/tiktok.js) uploads its photo packs the same way */
  L.photoFile = prepare;
  function packId(line) { return String(line.id || 'pack').toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 48) || 'pack'; }

  function uploadAll(packs, user) {
    var jobs = [];
    packs.forEach(function (line) {
      var fresh = line.uploaded && line.uploaded.uid === user.uid && line.photos.every(function (p) { return p.path; });
      if (fresh) return;
      line.uploaded = null;
      /* a photo that already went up in an earlier try (same customer) is not sent again */
      line.photos.forEach(function (ph, i) { if (ph.path && ph.pathUid === user.uid) return; ph.path = null; jobs.push({ line: line, ph: ph, n: i + 1 }); });
    });
    if (!jobs.length) {
      packs.forEach(function (line) { if (!line.uploaded) line.uploaded = { uid: user.uid, at: Date.now() }; });
      L.save();
      return Promise.resolve();
    }
    if (!jobs.length) return Promise.resolve();
    progress(0, 1, 0, jobs.length);
    btn.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    /* one photo at a time: converting several big photos at once runs a phone out of memory */
    return jobs.reduce(function (chain, j) { return chain.then(function () { return prepare(j.ph).then(function (p) { j.file = p; }); }); }, Promise.resolve()).then(function () {
      window.addEventListener('beforeunload', guard);
      var total = jobs.reduce(function (a, j) { return a + j.file.blob.size; }, 0);
      var sent = jobs.map(function () { return 0; });
      var finished = 0, next = 0, failed = null;
      function tick() { if (!failed) progress(sent.reduce(function (a, b) { return a + b; }, 0), total, finished, jobs.length); }
      /* Google's storage sometimes answers one upload with a passing error (storage/unknown, seen from Instagram's
         browser on an iPhone, Nov 2026): each photo tries up to 3 times, waiting a little longer each time, before the
         customer sees an error; the ones already up are kept for the next try. */
      var PASSING = /storage\/(unknown|retry-limit-exceeded|server-file-wrong-size|internal-error)/;
      function send(j, k, path, attempt) {
        return S.upload(path, j.file.blob, { contentType: j.file.type, customMetadata: { frame: j.ph.frame || 'none' } }, function (b) { if (!failed) { sent[k] = b; tick(); } })
          .catch(function (e) {
            if (failed || attempt >= 3 || !PASSING.test(String(e && e.code))) {
              if (e) { e.photo = j.n; e.photoSize = j.file.blob.size; e.attempts = attempt; }
              throw e;
            }
            sent[k] = 0; tick();
            return new Promise(function (r) { setTimeout(r, attempt * 1500); }).then(function () { return send(j, k, path, attempt + 1); });
          });
      }
      function worker() {
        if (failed || next >= jobs.length) return Promise.resolve();
        var k = next++, j = jobs[k];
        var path = 'uploads/' + user.uid + '/' + packId(j.line) + '/' + j.n + '.' + j.file.ext;
        return send(j, k, path, 1).then(function () {
          j.ph.path = path; j.ph.pathUid = user.uid; sent[k] = j.file.blob.size; finished++; tick();
          L.save();   /* the photos already up survive a reload too */
          return worker();
        }, function (e) { if (!failed) failed = e; throw e; });
      }
      /* two at a time: steadier than three on a phone connection, and as fast on the uplink */
      return Promise.all([worker(), worker()].map(function (w) { return w.catch(function (e) { return e; }); })).then(function () { if (failed) throw failed; });
    }).then(function () {
      packs.forEach(function (line) { line.uploaded = { uid: user.uid, at: Date.now() }; });
      L.save();   /* uploaded packs now survive a canceled checkout */
    }).then(function () { window.removeEventListener('beforeunload', guard); },
      function (e) { window.removeEventListener('beforeunload', guard); throw e; });
  }

  /* ---------- the createCheckout payload (contract: see STORE_SPEC "createCheckout") ---------- */
  function payloadCart() {
    return L.cart().map(function (l) {
      if (l.kind === 'design') return { kind: 'design', id: l.id, qty: l.qty };
      if (l.kind === 'paper') return l.file ? { kind: 'paper', id: l.id.replace(/~.*$/, ''), qty: l.qty, file: l.file, words: l.words || '', base: l.base || '', inside: l.inside || '', count: l.count || 0 } : { kind: 'paper', id: l.id.replace(/~.*$/, ''), qty: l.qty, set: l.ids, sizes: l.allSizes };
      if (l.kind === 'package') {
        var pk = { kind: 'package', id: l.id, qty: l.qty };
        if (l.style) pk.style = l.style;
        if (l.qr) pk.qr = l.qr;   /* the QR magnet maker: link, name and message for the proof */
        if (l.design) pk.design = l.design;   /* the design studio: colors, words, logo and photo for the proof */
        if (l.file) pk.file = l.file;         /* the design drawn in high resolution: emailed to the customer */
        return pk;
      }
      if (l.kind === 'custom') {
        return { kind: 'photos', packSize: l.count, qty: l.qty, notes: l.notes || '',
                 photos: l.photos.map(function (p) { return { path: p.path, frame: p.frame || 'none', caption: p.caption || '', crop: p.crop || null, w: p.w || 0, h: p.h || 0, capStyle: p.capStyle || null }; }) };
      }
      return null;
    }).filter(Boolean);
  }

  /* ---------- adding to an order that's already placed (functions/addon.js) ----------
     orders.js stores lhh-addon = {who: {number, email} | {id}, number, until, sale} when the customer taps "Add more
     magnets". While it's set, the cart pays through addOnCheckout: the new magnets join that order at its prices. */
  var ADDON_KEY = 'lhh-addon';
  function addOn() {
    try {
      var a = JSON.parse(localStorage.getItem(ADDON_KEY) || 'null');
      if (a && a.who && (!a.until || Date.parse(a.until) > Date.now())) return a;
      if (a) localStorage.removeItem(ADDON_KEY);
    } catch (e) {}
    return null;
  }
  var addBox = document.createElement('div');
  addBox.className = 'addon-box'; addBox.hidden = true;
  btn.parentNode.insertBefore(addBox, btn);
  var quoteSeq = 0;
  function addOnView() {
    var a = addOn();
    if (!a) { addBox.hidden = true; btn.textContent = LABEL; return; }
    addBox.hidden = false;
    btn.textContent = 'Add to order ' + a.number;
    addBox.replaceChildren();
    var t = document.createElement('p'); t.className = 'addon-title';
    t.textContent = 'Adding to your order ' + a.number;
    var d = document.createElement('p'); d.className = 'addon-text';
    d.textContent = (a.sale ? 'Your ' + a.sale + ' prices are kept for these magnets. ' : '') + 'They ship together with your order, with no extra shipping.';
    /* how it's paid (3 Dec 2026): a held card moves to the new total; an order already charged pays only the new magnets */
    var pay = document.createElement('p'); pay.className = 'addon-text';
    var q = document.createElement('p'); q.className = 'addon-quote'; q.setAttribute('aria-live', 'polite');
    var x = document.createElement('button'); x.type = 'button'; x.className = 'linklike addon-cancel'; x.textContent = 'Make a separate order instead';
    x.addEventListener('click', function () { try { localStorage.removeItem(ADDON_KEY); sessionStorage.setItem('lhh-addon-no', a.number); } catch (e) {} addOnView(); });
    addBox.append(t, d, pay, q, x);
    var cart = payloadCart();
    if (!cart.length) return;
    var seq = ++quoteSeq;
    q.textContent = 'Checking your price…';
    S.ready().then(function () { return S.call('addOnQuote', Object.assign({ cart: cart }, a.who)); }).then(function (r) {
      if (seq !== quoteSeq) return;
      pay.textContent = r.paid ? 'You pay only for these magnets now. The rest of your order is already paid.' : 'Your card is only charged when it ships.';
      q.textContent = 'These magnets: $' + Number(r.goods).toFixed(2) + (r.saved > 0 ? ' (you save $' + Number(r.saved).toFixed(2) + ')' : '') + ' + sales tax where it applies.';
    }).catch(function (e) { if (seq === quoteSeq) q.textContent = S.message(e); });
  }
  document.addEventListener('lhh:cart', function () { setTimeout(addOnView, 0); });
  addOnView();
  /* signed in (Safari keeps them signed in): if the owners opened one of their orders for adding, the cart offers it by
     itself, no link or email needed. "Make a separate order instead" turns it off for this visit. */
  S.ready().then(function (r) {
    if (!S.isMember(r.user) || addOn()) return null;
    return S.call('addOnMine', {}).then(function (res) {
      var o = res && res.order;
      var no = null; try { no = sessionStorage.getItem('lhh-addon-no'); } catch (e) {}
      if (!o || no === o.number) return;
      try { localStorage.setItem(ADDON_KEY, JSON.stringify({ who: { id: o.id }, number: o.number, until: o.until, sale: o.sale && o.sale.name ? o.sale.name : '', auto: true })); } catch (e) {}
      addOnView();
    });
  }).catch(function () {});

  function startAddOn(a, cart) {
    var packs = cart.filter(function (l) { return l.kind === 'custom' && Array.isArray(l.photos) && l.photos.length; });
    busy = true; setError(''); btn.disabled = true; btn.setAttribute('aria-busy', 'true'); btn.textContent = 'One moment…';
    S.ready()
      .then(function () { return packs.length ? Promise.resolve(L.photosReady).then(function () { return S.ensureUser(); }) : S.user(); })
      .then(function (u) { return packs.length ? uploadAll(packs, u) : null; })
      .then(function () {
        btn.textContent = 'Opening secure checkout…';
        return S.call('addOnCheckout', Object.assign({ cart: payloadCart(), lang: window.LHH_LANG || 'en' }, a.who));
      })
      .then(function (r) {
        if (!r || !r.url) { var e = new Error('no url'); e.code = 'internal'; throw e; }
        location.assign(r.url);
        setTimeout(reset, 8000);
      })
      .catch(function (e) {
        reset(); prog.hidden = true;
        setError(S.message(e, 'checkout'));
        errEl.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      });
  }

  function start() {
    if (busy) return;
    var a0 = addOn();
    if (a0 && L.cart().length) return startAddOn(a0, L.cart());
    var cart = L.cart();
    if (!cart.length) return;
    busy = true; setError(''); btn.disabled = true; btn.setAttribute('aria-busy', 'true'); btn.textContent = 'One moment…';
    if (window.lhhTrack) window.lhhTrack('begin_checkout', { currency: 'USD', value: cart.reduce(function (t, l) { return t + (Number(l.price) || 0) * (Number(l.qty) || 1); }, 0),
      items: cart.map(function (l) { return { item_id: l.id, item_name: l.name, price: Number(l.price) || 0, quantity: Number(l.qty) || 1 }; }) });
    var packs = cart.filter(function (l) { return l.kind === 'custom' && Array.isArray(l.photos) && l.photos.length; });
    var who = null;
    S.ready()
      .then(function () { return packs.length ? Promise.resolve(L.photosReady).then(function () { return S.ensureUser(); }) : S.user(); })
      .then(function (u) { who = u; return packs.length ? uploadAll(packs, u) : null; })
      .then(function () {
        btn.textContent = 'Opening secure checkout…';
        var data = { cart: payloadCart(), giftMessage: $('co-gift').value.trim(), notes: $('co-notes').value.trim(), marketing: $('co-mkt').checked };
        if (S.isMember(who) && who.email) data.email = who.email;
        var ref = S.referral && S.referral();   /* which ad or site brought them (Hive Admin › Ads) */
        if (ref) data.ref = ref;
        /* Meta's cookies, so the sale is matched to the ad (none when the browser asks for no tracking) */
        var ck = function (n) { var m = document.cookie.match(new RegExp('(?:^|; )' + n + '=([^;]*)')); return m ? decodeURIComponent(m[1]) : ''; };
        data.fb = navigator.globalPrivacyControl ? { gpc: true } : { fbp: ck('_fbp'), fbc: ck('_fbc') };
        return S.call('createCheckout', data);
      })
      .then(function (r) {
        if (!r || !r.url) { var e = new Error('no url'); e.code = 'internal'; throw e; }
        location.assign(r.url);
        /* keep the button busy until the browser leaves; re-enable if the visitor comes straight back */
        setTimeout(reset, 8000);
      })
      .catch(function (e) {
        if (window.console) console.warn('checkout failed', e && e.code, e && e.message);
        var code = String((e && e.code) || '');
        if (L.report && !/resource-exhausted/.test(code)) {
          var cd = (e && e.customData) || {}, detail = '';
          if (e && e.photo) detail += ' [photo ' + e.photo + ', ' + Math.round((e.photoSize || 0) / 1024) + ' KB, try ' + e.attempts + ']';
          if (e && e.status_) detail += ' [status ' + e.status_ + ']';
          if (cd.serverResponse) detail += ' [server: ' + String(cd.serverResponse).replace(/\s+/g, ' ').slice(0, 220) + ']';
          L.report(/^storage\//.test(code) ? 'upload_failed' : 'checkout_failed',
            { msg: String((e && e.message) || '') + detail, code: code, photos: packs.reduce(function (n, l) { return n + l.photos.length; }, 0) });
        }
        reset();
        prog.hidden = true;
        setError(S.message(e, 'checkout'));
        errEl.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      });
  }
  function reset() { busy = false; btn.disabled = false; btn.removeAttribute('aria-busy'); btn.textContent = LABEL; addOnView(); }
  btn.addEventListener('click', start);
  window.addEventListener('pageshow', function (e) { if (e.persisted) { reset(); prog.hidden = true; } });

  /* signed-in customers who already said yes to emails don't need the box */
  var asked = false;
  document.addEventListener('click', function (e) {
    if (asked || !(e.target.closest && e.target.closest('[data-open-cart]'))) return;
    asked = true;
    S.ready().then(function (r) {
      if (!S.isMember(r.user)) return;
      return S.getProfile().then(function (p) { if (p.marketing) $('co-mkt').closest('label').hidden = true; });
    }).catch(function () {});
  });
})();
