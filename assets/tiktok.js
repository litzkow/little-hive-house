/* Little Hive House: the TikTok buyer's page (tiktok.html; functions/tiktok-custom.js, 8 Dec 2026).
   TikTok can't take a photo or words with an order, so the buyer of a photo pack or a Personalize / business pack on
   TikTok Shop finishes it here:
   1. finds the order: the TikTok order number and the ZIP code it ships to, or the owners' link from TikTok's chat
      (?o=<order>&k=<key>); the order is remembered in this browser for a month, so coming back opens it again;
   2. for each pack, sends the photos with the site's photo builder (assets/custom.js, its fixed-pack mode: frames,
      captions, drag, zoom, arrows), uploaded like a site order's (assets/checkout.js LHH.photoFile), or picks the
      design and writes the words in the site's design studio (assets/studio.js, its TikTok mode).
   Then the owners make it. Simple steps and big buttons: many buyers are not used to websites. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var S = window.LHHStore, L = window.LHH;
  var form = $('tt-find');
  if (!form) return;
  var KEY = 'lhh-tt-order', MONTH = 30 * 864e5;
  var cur = null;          /* what tiktokOrderFind answered: {order, key, number, name, open, reason, items} */
  var working = null;      /* the pack being filled: one of cur.items */

  if (!S || !S.configured) { $('st-soon').hidden = false; return; }
  $('st-content').hidden = false;

  function remember(v) { try { if (v) localStorage.setItem(KEY, JSON.stringify({ order: v.order, key: v.key, at: Date.now() })); else localStorage.removeItem(KEY); } catch (e) { /* private mode */ } }
  function remembered() {
    try { var v = JSON.parse(localStorage.getItem(KEY) || 'null'); return v && v.order && v.key && Date.now() - (v.at || 0) < MONTH ? v : null; } catch (e) { return null; }
  }
  function err(el, text) { el.textContent = text || ''; el.hidden = !text; }
  function friendly(e) {
    var code = String((e && e.code) || '');
    if (code === 'photos/missing') return 'Your photos are no longer on this page. Please add them again.';
    return S.message(e);
  }
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') n.textContent = attrs[k]; else n.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }
  function into(node) { try { var y = node.getBoundingClientRect().top + window.pageYOffset - 90; window.scrollTo({ top: Math.max(0, y), behavior: 'smooth' }); } catch (e) { /* old browser */ } }

  /* ---------- 1. find the order ---------- */
  function find(q, quiet) {
    var btn = $('tt-find-btn');
    err($('tt-msg'), '');
    btn.disabled = true; btn.textContent = 'Looking for your order…';
    return S.call('tiktokOrderFind', q).then(function (v) {
      cur = v; remember(v);
      try { var u = new URL(location.href); u.searchParams.set('o', v.order); u.searchParams.set('k', v.key); history.replaceState(null, '', u); } catch (e) { /* old browser */ }
      render();
    }, function (e) {
      if (quiet) {   /* a link or a remembered order that doesn't open: the form, as if new */
        remember(null); form.hidden = false;
        if (quiet === 'link') err($('tt-msg'), 'We couldn’t open your order from that link. Please type your TikTok order number and ZIP code.');
        return;
      }
      err($('tt-msg'), friendly(e));
    }).then(function () { btn.disabled = false; btn.textContent = 'Find my order'; });
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var order = $('tt-num').value.replace(/\D/g, ''), zip = $('tt-zip').value.trim();
    if (order.length < 6) { err($('tt-msg'), 'Please type the TikTok order number: the long number next to Order ID in the TikTok app.'); $('tt-num').focus(); return; }
    if (!/^\d{5}/.test(zip.replace(/\s/g, ''))) { err($('tt-msg'), 'Please type the 5-digit ZIP code your order ships to.'); $('tt-zip').focus(); return; }
    find({ order: order, zip: zip });
  });
  $('tt-again').addEventListener('click', function () {
    cur = null; working = null; remember(null);
    try { var u = new URL(location.href); u.searchParams.delete('o'); u.searchParams.delete('k'); history.replaceState(null, '', u); } catch (e) { /* old browser */ }
    ['tt-order', 'tt-photos', 'tt-design', 'tt-done'].forEach(function (k) { $(k).hidden = true; });
    form.hidden = false; $('tt-num').value = ''; $('tt-zip').value = ''; $('tt-num').focus();
  });

  /* ---------- the order: what is still to send ---------- */
  function render() {
    form.hidden = true;
    $('tt-order').hidden = false;
    var left = cur.items.filter(function (it) { return !it.done; });
    $('tt-hello').textContent = cur.name ? 'Hi, ' + cur.name + '!' + (cur.number ? ' Order ' + cur.number : '') : cur.number ? 'Order ' + cur.number : 'Your order';
    $('tt-lede').textContent = !cur.items.length ? 'This order has nothing to send: we are already making it. Thank you!'
      : left.length ? (left.length === 1 ? 'One thing to send, and we make your magnets.' : left.length + ' things to send, and we make your magnets.')
        : 'We have everything for this order. Thank you!';
    var ul = $('tt-items'); ul.replaceChildren();
    cur.items.forEach(function (it) {
      var what = it.magnets + (it.magnets === 1 ? ' magnet' : ' magnets');
      var act = it.done ? el('span', { class: 'tt-ok', text: '✓ Received, thank you' })
        : cur.open ? el('button', { type: 'button', class: 'btn btn-honey', 'data-i': String(it.index), text: it.kind === 'photos' ? 'Send your photos' : 'Pick your design' }) : null;
      if (act && act.tagName === 'BUTTON') act.addEventListener('click', function () { open(it); });
      ul.appendChild(el('li', { class: it.done ? 'done' : '' }, [el('div', null, [el('strong', { text: it.title }), el('span', { text: what })]), act]));
    });
    err($('tt-closed'), cur.open ? '' : cur.reason);
    $('tt-done').hidden = !(cur.items.length && !left.length);
    if (working && !left.some(function (it) { return it.index === working.index; })) close();
    /* one thing to send: open it straight away */
    if (cur.open && left.length === 1 && !working) open(left[0], true);
  }
  function close() { working = null; $('tt-photos').hidden = true; $('tt-design').hidden = true; }
  function open(it, quiet) {
    working = it;
    $('tt-photos').hidden = it.kind !== 'photos';
    $('tt-design').hidden = it.kind === 'photos';
    if (it.kind === 'photos') {
      $('tt-photos-title').textContent = 'Send your photos';
      $('tt-photos-lede').textContent = 'Your pack has ' + it.max + ' magnets. Add up to ' + it.max + ' photos (fewer is fine: we repeat your favorites to fill the pack), then tap each photo to move it, zoom it and pick a frame.';
      if (window.LHHPhotoBuilder) window.LHHPhotoBuilder.setPack(it.max, cur.order + '-' + it.index);
      err($('tt-send-msg'), '');
      if (!quiet) into($('tt-photos'));
    } else {
      $('tt-design-title').textContent = 'Pick your design';
      var sel = document.querySelector('[data-dz-pack]');
      if (sel) {
        sel.replaceChildren(el('option', { value: (it.business ? 'business-' : 'personal-') + it.packSize, 'data-size': String(it.packSize), 'data-price': '0', 'data-title': it.title, text: String(it.packSize) }));
        sel.value = sel.options[0].value;
      }
      if (window.LHHStudio && window.LHHStudio.openSet) window.LHHStudio.openSet(it.set);
      if (!quiet) into($('tt-design'));
    }
  }
  /* after a pack went through: the order again from the server, with a thank-you */
  function sent(text) {
    if (L && L.toast) L.toast(text);
    working = null; close();
    return S.call('tiktokOrderFind', { order: cur.order, key: cur.key }).then(function (v) { cur = v; render(); into($('tt-order')); }, function () { render(); });
  }

  /* ---------- 2a. the photos (assets/custom.js hands the pack over) ---------- */
  function progress(done, total, label) {
    var pct = total ? Math.min(100, Math.round(done / total * 100)) : 0;
    $('tt-progress').hidden = false;
    $('tt-bar-fill').style.width = pct + '%';
    $('tt-progress').querySelector('[role=progressbar]').setAttribute('aria-valuenow', pct);
    $('tt-progress-label').textContent = label || 'Sending your photos · ' + pct + '%';
  }
  function guard(e) { e.preventDefault(); e.returnValue = ''; }
  var PASSING = /storage\/(unknown|retry-limit-exceeded|server-file-wrong-size|internal-error)/;
  function put(path, file, onBytes, attempt) {
    return S.upload(path, file.blob, { contentType: file.type, customMetadata: { tiktok: cur.order } }, onBytes).catch(function (e) {
      if (attempt >= 3 || !PASSING.test(String(e && e.code))) throw e;
      return new Promise(function (r) { setTimeout(r, attempt * 1500); }).then(function () { return put(path, file, onBytes, attempt + 1); });
    });
  }
  window.LHHPhotoSubmit = function (pack) {
    var it = working, btn = $('add-custom');
    if (!it || !cur || !pack || !pack.photos.length) return Promise.resolve(false);
    err($('tt-send-msg'), '');
    btn.textContent = 'Please keep this page open…';
    window.addEventListener('beforeunload', guard);
    var folder = 'tt-' + cur.order + '-' + it.index, out = [];
    return S.ensureUser().then(function (u) {
      progress(0, 1, 'Getting your photos ready…');
      /* one photo at a time: converting several big photos at once runs a phone out of memory */
      var files = [];
      return pack.photos.reduce(function (chain, ph) {
        return chain.then(function () { return L.photoFile(ph).then(function (f) { files.push(f); }); });
      }, Promise.resolve()).then(function () {
        var total = files.reduce(function (a, f) { return a + f.blob.size; }, 0), sentB = files.map(function () { return 0; });
        var tick = function () { progress(sentB.reduce(function (a, b) { return a + b; }, 0), total); };
        return files.reduce(function (chain, f, i) {
          return chain.then(function () {
            var ph = pack.photos[i], path = 'uploads/' + u.uid + '/' + folder + '/' + (i + 1) + '.' + f.ext;
            return put(path, f, function (b) { sentB[i] = b; tick(); }, 1).then(function () {
              sentB[i] = f.blob.size; tick();
              out.push({ path: path, frame: ph.frame, caption: ph.caption, capStyle: ph.capStyle || undefined, crop: ph.crop || undefined, w: ph.w, h: ph.h });
            });
          });
        }, Promise.resolve());
      });
    }).then(function () {
      progress(1, 1, 'Almost done…');
      return S.call('tiktokOrderSend', { order: cur.order, key: cur.key, index: it.index, photos: out, notes: pack.notes || '' });
    }).then(function () {
      window.removeEventListener('beforeunload', guard);
      $('tt-progress').hidden = true; btn.textContent = 'Send my photos';
      sent('Thank you! We got your photos.');
      return true;
    }, function (e) {
      window.removeEventListener('beforeunload', guard);
      $('tt-progress').hidden = true; btn.textContent = 'Send my photos';
      err($('tt-send-msg'), friendly(e));
      if (L && L.report) L.report('tiktok_send_failed', { msg: String((e && (e.code || e.message)) || e).slice(0, 160), photos: pack.photos.length });
      return false;
    });
  };

  /* ---------- 2b. the design (assets/studio.js hands it over, its logo / photo already uploaded) ---------- */
  if (window.LHHStudio) window.LHHStudio.onBuy = function (line, msg) {
    var it = working;
    if (!it || !cur) return Promise.resolve(false);
    if (msg) { msg.classList.remove('err'); msg.textContent = 'Sending your design…'; }
    return S.ensureUser().then(function () {
      return S.call('tiktokOrderSend', { order: cur.order, key: cur.key, index: it.index, design: line.design });
    }).then(function () { sent('Thank you! We got your design.'); return true; }, function (e) {
      if (msg) { msg.textContent = friendly(e); msg.classList.add('err'); }
      return false;
    });
  };

  /* no saving the designs or the previews (long press, right click, dragging them out) */
  ['contextmenu', 'dragstart'].forEach(function (ev) {
    document.addEventListener(ev, function (e) { if (e.target && e.target.closest && e.target.closest('.tt-work, .dz')) e.preventDefault(); });
  });

  /* ---------- start: the owners' link, or the order this browser remembers ---------- */
  var qs = new URLSearchParams(location.search), qo = qs.get('o'), qk = qs.get('k'), mem = remembered();
  if (qo) $('tt-num').value = qo;
  if (qo && qk) { form.hidden = true; find({ order: qo, key: qk }, 'link'); }
  else if (mem && (!qo || qo === mem.order)) { form.hidden = true; find({ order: mem.order, key: mem.key }, true); }
})();
