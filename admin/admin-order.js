/* Little Hive House admin: one order. Fulfil (production → ship → delivered), refunds, status, emails, notes,
   the customer's photos drawn inside their frames, the print-ready PDF the server makes (adminPrintSheet), the packing
   slip, and under "More" the old photo ZIP + tools/print_sheet.py command. */
(function () {
  'use strict';
  var A = window.LHHAdmin, S = A.S, R = A.R, h = A.h, ACT = A.ACT;
  /* email preview: the links (tracking, buttons) open in the browser, like in the customer's email app, not inside the little window */
  function linksOut(html) {
    var base = '<base target="_blank">';
    return /<head[^>]*>/i.test(html) ? html.replace(/<head[^>]*>/i, function (m) { return m + base; }) : base + html;
  }
  var esc = h.esc, money = h.money, icon = h.icon;
  function T(en, pt) { return h.LANG && h.LANG() === 'pt' ? pt : en; }
  var current = null;   /* the order on screen */

  function rerender() { var y = window.scrollY; h.route(); window.scrollTo(0, y); }
  function run(btn, name, data, okMsg) {
    h.busy(btn, true);
    return h.call(name, data)
      .then(function (res) { return h.refreshOrder(data.orderId).then(function () { return res; }); })
      .then(function (res) { h.updateBadges(); h.toast(okMsg); rerender(); return res; })
      .catch(function (e) { h.busy(btn, false); h.toast(h.friendlyError(e), true); throw e; });
  }

  /* ---------------------------------------------------------------- frames + photos */
  /* charge on ship: the card is only held until the order ships (or "Charge now") */
  function held(o) { return !!(o.payment && o.payment.state === 'authorized'); }
  function holdEnds(o) { return R.toMs(o.payment && o.payment.captureBefore); }
  function holdText(o) {
    var t = holdEnds(o);
    if (!t) return 'Card held, not charged yet.';
    var hrs = (t - Date.now()) / 3600000;
    var left = hrs <= 0 ? 'ended' : hrs < 20 ? 'ends in ' + Math.max(1, Math.round(hrs)) + ' hours' : 'ends in ' + h.plural(Math.round(hrs / 24), 'day');
    return 'Card held, not charged yet. The hold ' + left + ' (' + h.fmtDT(t) + ').';
  }
  function holdBox(o) {
    if (!held(o)) return '';
    var urgent = holdEnds(o) && holdEnds(o) - Date.now() < 48 * 3600000;
    return '<div class="callout' + (urgent ? '' : ' calm') + '">' + icon('info') + '<div><p class="small"><b>' + esc(holdText(o)) + '</b> Marking it shipped charges ' + money(R.pricing(o).total) +
      '. Shipping later than that? Charge it now.</p><div class="row gap-top"><button class="btn btn-sm' + (urgent ? ' btn-honey' : ' btn-ghost') + '" data-act="capture">Charge now</button></div></div></div>';
  }
  function frameOf(id) {
    id = h.FRAME_ALIASES[id] || id || 'none';
    return (S.frames && S.frames[id]) || (S.frames && S.frames.none) || { id: 'none', name: 'No border', window: [0, 0, 600, 600], caption: null };
  }
  /* the caption in the lettering the customer picked (frames.json caption.styles), or the frame's default */
  function capOf(f, key) {
    var c = f.caption; if (!c) return null;
    var st = key && c.styles && c.styles[key]; if (!st) return c;
    var o = {}, k; for (k in c) o[k] = c[k]; for (k in st) o[k] = st[k];
    return o;
  }
  function capText(f, s, key) {
    var c = capOf(f, key);
    if (!c || !s) return '';
    s = String(s).trim().slice(0, c.max || 40);
    return c.upper ? s.toUpperCase() : s;
  }
  function textEl(c, s, y, size, ls, fam, style, weight, color, rot, fit) {
    return '<text x="' + (c.x + (ls ? ls / 2 : 0)) + '" y="' + y + '" text-anchor="middle" font-family="' + esc(fam) + '" font-style="' + esc(style || 'normal') +
      '" font-weight="' + esc(weight || 400) + '" font-size="' + size + '" fill="' + esc(color) + '"' + (ls ? ' letter-spacing="' + ls + '"' : '') +
      (rot ? ' transform="rotate(' + rot + ' ' + c.x + ' ' + y + ')"' : '') + (fit ? ' data-fit="' + c.size + ' ' + c.min + ' ' + c.w + '"' : '') + '>' + esc(s) + '</text>';
  }
  /* same drawing as the shop's photo builder (assets/custom.js) and tools/print_sheet.py: photo in the window, frame on top, caption last */
  /* where the customer moved / zoomed the photo (functions/crop.js region): the part of the photo that shows */
  function cropBox(p, w) {
    var W = R.num(p.w), H = R.num(p.h), c = p.crop || { x: 0.5, y: 0.5, z: 1 };
    var cl = function (v, lo, hi) { return Math.min(hi, Math.max(lo, v)); };
    var sc = Math.max(w[2] / W, w[3] / H) * cl(R.num(c.z) || 1, 1, 4);
    var rw = Math.min(W, w[2] / sc), rh = Math.min(H, w[3] / sc);
    return [cl(R.num(c.x) * W - rw / 2, 0, W - rw), cl(R.num(c.y) * H - rh / 2, 0, H - rh), rw, rh, W, H];
  }
  function magnetSVG(url, f, caption, p) {
    var key = p && p.capStyle, w = f.window, c = capOf(f, key), s = capText(f, caption, key);
    var out = '<svg viewBox="0 0 600 600" data-frame="' + esc(f.id) + '" aria-hidden="true" focusable="false">';
    if (f.id !== 'none') out += '<rect width="600" height="600" fill="#FFFFFF"/>';
    if (url && p && R.num(p.w) > 0 && R.num(p.h) > 0) {
      var b = cropBox(p, w);
      out += '<svg x="' + w[0] + '" y="' + w[1] + '" width="' + w[2] + '" height="' + w[3] + '" viewBox="' + b.slice(0, 4).join(' ') + '" preserveAspectRatio="none">' +
        '<image href="' + esc(url) + '" x="0" y="0" width="' + b[4] + '" height="' + b[5] + '" preserveAspectRatio="none"/></svg>';
    } else {
      out += url ? '<image href="' + esc(url) + '" x="' + w[0] + '" y="' + w[1] + '" width="' + w[2] + '" height="' + w[3] + '" preserveAspectRatio="xMidYMid slice"/>'
                 : '<rect x="' + w[0] + '" y="' + w[1] + '" width="' + w[2] + '" height="' + w[3] + '" fill="#EDE3D1"/>';
    }
    if (f.id !== 'none') out += '<image href="' + h.FRAMES_URL + esc(f.id) + '.svg" x="0" y="0" width="600" height="600"/>';
    if (c && s) {
      if (c.kicker) { var k = c.kicker; out += textEl({ x: c.x }, k.text, k.y, k.size, k.ls || 0, k.family, k.style, k.weight, k.color, 0, false); }
      out += textEl(c, s, c.y, c.size, c.ls, c.family, c.style, c.weight, c.color, c.rot, true);
    }
    return out + '</svg>';
  }
  function fitCaptions(root) {
    $$('text[data-fit]', root).forEach(function (t) {
      var fit = String(t.getAttribute('data-fit')).split(' ').map(Number);
      if (fit.length < 3 || !fit[0]) return;
      var c = { size: fit[0], min: fit[1], w: fit[2] }, size = c.size;
      t.setAttribute('font-size', size);
      for (var i = 0; i < 4; i++) {
        var L; try { L = t.getComputedTextLength(); } catch (e) { return; }
        if (!L || L <= c.w) break;
        size = Math.max(c.min, Math.floor(size * c.w / L));
        t.setAttribute('font-size', size);
        if (size === c.min) break;
      }
    });
  }
  /* framing (functions/autocrop.js, admin.js adminPhotoFraming): the automatic one, the customer's own, or the owners'
     own ("Adjust it myself", 4 Dec 2026: move and zoom the photo here); the other ones stay kept, so any can come back */
  function framingBox(ph, pack, j) {
    var ac = ph && ph.autoCrop && typeof ph.autoCrop === 'object' ? ph.autoCrop : null;
    var manual = !!(ac && ac.manual), undone = !!(ac && ac.undone);
    var link = function (act, text) { return '<button type="button" class="linkish" data-framing="' + act + '">' + text + '</button>'; };
    var out = '<span class="framing' + (undone ? ' undone' : '') + '" data-pack="' + pack + '" data-j="' + j + '">';
    if (manual) {
      out += '<span class="tag">Your framing</span>' + link('customer', 'Use customer’s') + (ac.auto ? link('auto', 'Use automatic') : '');
    } else if (ac) {
      out += '<span class="tag">' + (undone ? 'Customer’s framing' : 'Framed automatically') + '</span>' +
        link('peek', undone ? 'See automatic' : 'See customer’s') + (undone && !ac.auto ? '' : link(undone ? 'auto' : 'customer', undone ? 'Use automatic' : 'Use customer’s'));
    }
    return out + link('adjust', 'Adjust it myself') + '</span>';
  }
  /* the same change adminPhotoFraming makes on the server, on the order already on screen */
  function applyFraming(ph, use, crop) {
    var ac = ph.autoCrop && typeof ph.autoCrop === 'object' ? ph.autoCrop : null;
    var set = function (c) { if (c) ph.crop = c; else delete ph.crop; };
    if (use === 'manual') {
      ph.autoCrop = { from: ac ? (ac.from || null) : (ph.crop || null), auto: ac ? (ac.undone ? (ac.auto || null) : (ph.crop || null)) : null, undone: true, manual: true };
      set(crop);
    } else if (use === 'customer') {
      ph.autoCrop = { from: ac.from || null, auto: ac.undone ? (ac.auto || null) : (ph.crop || null), undone: true };
      set(ac.from);
    } else { set(ac.auto); ph.autoCrop = { from: ac.from || null }; }
  }
  function photoAt(o, pack, j) { var it = photoItems(o)[pack]; return it && it.photos ? it.photos[j] : null; }
  function drawMag(m, p) {
    var badge = m.querySelector('.n');
    m.innerHTML = magnetSVG(m.__url || '', frameOf(p.frame), p.caption, p);
    if (badge) m.appendChild(badge);
    fitCaptions(m);
  }
  function framingSaved(o, m, box, ph, pack, j, use) {
    if (o.printSheet) { o.printSheet.v = 0; o.printSheet.stale = 'framing'; }
    m.classList.remove('peek'); drawMag(m, ph);
    box.outerHTML = framingBox(ph, pack, j);
    var st = document.getElementById('sheet-status'); if (st) st.innerHTML = sheetStatus(o);
    h.toast(use === 'manual' ? 'Your framing is saved. The print sheet will be made again.'
      : use === 'customer' ? 'Back to the customer’s framing. The print sheet will be made again.' : 'Automatic framing back. The print sheet will be made again.');
  }
  /* "Adjust it myself": drag to move, slider (or two fingers) to zoom, on the magnet as it prints */
  function photoSize(p, url) {
    if (R.num(p.w) > 0 && R.num(p.h) > 0) return Promise.resolve([R.num(p.w), R.num(p.h)]);
    return new Promise(function (resolve, reject) {
      var im = new Image();
      im.onload = function () { resolve([im.naturalWidth, im.naturalHeight]); };
      im.onerror = function () { reject(new Error('The photo didn’t load.')); };
      im.src = url;
    });
  }
  function adjustPhoto(o, pack, j, m, box) {
    var p = photoAt(o, pack, j), url = m.__url;
    if (!p) return;
    if (!url) { h.toast('The photo is still loading. Try again in a moment.', true); return; }
    photoSize(p, url).then(function (wh) {
      var f = frameOf(p.frame), win = f.window;
      var work = Object.assign({}, p, { w: wh[0], h: wh[1], crop: Object.assign({ x: 0.5, y: 0.5, z: 1 }, p.crop || {}) });
      h.dialog({ title: 'Adjust the photo', ok: 'Save my framing', cancel: 'Cancel',
        html: '<p class="small muted">Drag the photo to move it. Zoom with the slider or with two fingers. This is how it prints.</p>' +
          '<div class="mag" id="adj-mag" style="position:relative;width:min(320px,72vw);aspect-ratio:1/1;margin:8px auto;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none">' +
          '<div id="adj-art" style="width:100%;height:100%"></div><div id="adj-touch" style="position:absolute;inset:0;touch-action:none"></div></div>' +
          '<div class="row" style="justify-content:center;gap:6px;margin-bottom:8px;touch-action:manipulation">' +
          '<button type="button" class="btn btn-ghost btn-sm" style="touch-action:manipulation" data-nudge="0,-1" aria-label="Move up">↑</button><button type="button" class="btn btn-ghost btn-sm" style="touch-action:manipulation" data-nudge="0,1" aria-label="Move down">↓</button>' +
          '<button type="button" class="btn btn-ghost btn-sm" style="touch-action:manipulation" data-nudge="-1,0" aria-label="Move left">←</button><button type="button" class="btn btn-ghost btn-sm" style="touch-action:manipulation" data-nudge="1,0" aria-label="Move right">→</button></div>' +
          '<label class="field"><span>Zoom</span><input type="range" id="adj-z" min="1" max="4" step="0.01" value="' + work.crop.z + '"></label>' +
          '<div class="row" style="gap:8px;margin-bottom:8px"><button type="button" class="btn btn-ghost btn-sm" id="adj-centre">Centre it</button></div>'
      }).then(function (ok) {
        if (!ok) return;
        var c = { x: work.crop.x, y: work.crop.y, z: work.crop.z };
        h.call('adminPhotoFraming', { orderId: o.id, pack: pack, photo: j, use: 'manual', crop: c }).then(function (res) {
          var ph = photoAt(o, pack, j);
          applyFraming(ph, 'manual', res && 'crop' in res ? res.crop : c);
          if (!(R.num(ph.w) > 0)) { ph.w = wh[0]; ph.h = wh[1]; }   /* only on screen, so the order page shows the framing */
          framingSaved(o, m, box, ph, pack, j, 'manual');
        }).catch(function (e) { h.toast('Couldn’t save the framing: ' + h.friendlyError(e), true); });
      });
      /* the photo is drawn in #adj-art; the fingers go on #adj-touch, which is never redrawn (iPhone stops a drag when
         the element under the finger is replaced, 4 Dec 2026: only the zoom worked there) */
      var el = document.getElementById('adj-mag'), art = document.getElementById('adj-art'), pad = document.getElementById('adj-touch'), zoom = document.getElementById('adj-z');
      if (!el || !art || !pad) return;
      var tidy = function () {   /* keep the centre where the photo still covers the window (cropBox slides it back) */
        var b = cropBox(work, win);
        work.crop.x = (b[0] + b[2] / 2) / wh[0]; work.crop.y = (b[1] + b[3] / 2) / wh[1];
      };
      var draw = function () { art.innerHTML = magnetSVG(url, f, p.caption, work); fitCaptions(art); };
      var move = function (dx, dy) {
        var b = cropBox(work, win), k = 600 / (el.clientWidth || 300);
        work.crop.x -= dx * k * (b[2] / win[2]) / wh[0];
        work.crop.y -= dy * k * (b[3] / win[3]) / wh[1];
        tidy(); draw();
      };
      var setZoom = function (z) { work.crop.z = Math.min(4, Math.max(1, z)); zoom.value = work.crop.z; tidy(); draw(); };
      var pts = {}, last = null, pinch = null;
      var dist = function () { var k = Object.keys(pts); if (k.length < 2) return 0; var a = pts[k[0]], c = pts[k[1]]; return Math.hypot(a.x - c.x, a.y - c.y); };
      pad.addEventListener('pointerdown', function (e) {
        e.preventDefault(); try { pad.setPointerCapture(e.pointerId); } catch (x) { /* ignore */ }
        pts[e.pointerId] = { x: e.clientX, y: e.clientY };
        if (Object.keys(pts).length === 2) pinch = { d: dist(), z: work.crop.z };
        last = { x: e.clientX, y: e.clientY };
      });
      pad.addEventListener('pointermove', function (e) {
        if (!pts[e.pointerId]) return;
        pts[e.pointerId] = { x: e.clientX, y: e.clientY };
        if (pinch && Object.keys(pts).length >= 2) { var d = dist(); if (pinch.d > 0 && d > 0) setZoom(pinch.z * d / pinch.d); return; }
        if (last) { move(e.clientX - last.x, e.clientY - last.y); last = { x: e.clientX, y: e.clientY }; }
      });
      var up = function (e) { delete pts[e.pointerId]; if (Object.keys(pts).length < 2) pinch = null; var k = Object.keys(pts); last = k.length ? pts[k[0]] : null; };
      pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up);
      /* the arrows: a small step (a 25th of the magnet) each tap, for fine tuning */
      Array.prototype.forEach.call(el.parentNode.querySelectorAll('[data-nudge]'), function (b) {
        b.addEventListener('click', function () {
          var d = b.getAttribute('data-nudge').split(',').map(Number), step = (el.clientWidth || 300) / 25;
          move(d[0] * step, d[1] * step);
        });
      });
      zoom.addEventListener('input', function () { setZoom(Number(zoom.value)); });
      document.getElementById('adj-centre').addEventListener('click', function () { work.crop = { x: 0.5, y: 0.5, z: 1 }; zoom.value = 1; draw(); });
      tidy(); draw();
    }).catch(function (e) { h.toast(h.friendlyError(e), true); });
  }
  var framingBound = false;
  function bindFraming() {
    if (framingBound) return; framingBound = true;
    document.addEventListener('click', function (ev) {
      var btn = ev.target && ev.target.closest && ev.target.closest('[data-framing]');
      if (!btn || !current) return;
      var box = btn.closest('.framing'), o = current, pack = Number(box.getAttribute('data-pack')), j = Number(box.getAttribute('data-j'));
      var p = photoAt(o, pack, j), fig = box.closest('figure'), m = fig && fig.querySelector('.mag');
      if (!p || !m) return;
      var what = btn.getAttribute('data-framing');
      if (what === 'adjust') { adjustPhoto(o, pack, j, m, box); return; }
      var ac = p.autoCrop;
      if (!ac) return;
      if (what === 'peek') {
        var peeking = m.classList.toggle('peek');
        var other = ac.undone ? ac.auto : ac.from;
        var shown = peeking ? Object.assign({}, p, { crop: other || undefined }) : p;
        drawMag(m, shown);
        btn.textContent = peeking ? (ac.undone ? 'Back to customer’s' : 'Back to automatic') : (ac.undone ? 'See automatic' : 'See customer’s');
        return;
      }
      h.busy(btn, true, 'Saving…');
      h.call('adminPhotoFraming', { orderId: o.id, pack: pack, photo: j, use: what }).then(function (res) {
        var ph = photoAt(o, pack, j);
        applyFraming(ph, what);
        if (res && 'crop' in res) { if (res.crop) ph.crop = res.crop; else delete ph.crop; }
        framingSaved(o, m, box, ph, pack, j, what);
      }).catch(function (e) { h.busy(btn, false); h.toast('Couldn’t change the framing: ' + h.friendlyError(e), true); });
    });
  }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function photoItems(o) { return (o.items || []).filter(function (it) { return it.kind === 'photos'; }); }
  function normUrls(res) {
    var map = {}, list = [], thumbs = {}, tlist = [];
    /* adminPhotoUrls answers {packs: [{photos: [{n, path, frame, caption, url}]}]}; older shapes kept just in case */
    if (res && Array.isArray(res.packs)) { res = res.packs.reduce(function (a, pk) { return a.concat(pk.photos || []); }, []); }
    var d = res && (res.urls || res.photos || res.files || res);
    var take = function (x, key) {
      if (!x) return;
      var u = typeof x === 'string' ? x : (x.url || x.signedUrl || x.downloadUrl || x.href);
      if (!u) return;
      var p = typeof x === 'object' ? (x.path || x.name) : key;
      var t = (typeof x === 'object' && x.thumb) || u;   /* the small copy (800 px): full-size phone photos froze the page on iPhone */
      if (p) { map[p] = u; thumbs[p] = t; }
      list.push(u); tlist.push(t);
    };
    if (Array.isArray(d)) d.forEach(function (x) { take(x); });
    else if (d && typeof d === 'object') Object.keys(d).forEach(function (k) { take(d[k], k); });
    return { map: map, list: list, thumbs: thumbs, tlist: tlist };
  }
  function getUrls(o) {
    if (S.photoUrls[o.id] && Date.now() - S.photoUrls[o.id].at < 50 * 60 * 1000) return Promise.resolve(S.photoUrls[o.id]);
    return h.call('adminPhotoUrls', { orderId: o.id }).then(function (res) {
      var u = normUrls(res); u.at = Date.now(); S.photoUrls[o.id] = u; return u;
    });
  }
  function urlFor(u, p, globalIndex) { return (p.path && u.map[p.path]) || u.list[globalIndex] || ''; }
  /* the running number of a photo across all the order's photo packs (as data-gi on the order page) */
  function globalIndex(o, pack, j) { var n = 0, ps = photoItems(o); for (var k = 0; k < pack; k++) n += (ps[k].photos || []).length; return n + j; }
  function thumbFor(u, p, globalIndex) { return (p.path && u.thumbs && u.thumbs[p.path]) || (u.tlist && u.tlist[globalIndex]) || urlFor(u, p, globalIndex); }
  function repeats(size, n, i) { if (!n || !size || size <= n) return 1; return Math.floor(size / n) + (i < size % n ? 1 : 0); }
  /* the studio designs: drawn with the site's own code (assets/designer.js), with the customer's logo and photo */
  var STORAGE_SDK = 'https://www.gstatic.com/firebasejs/10.14.1/firebase-storage-compat.js', storageP = null;
  function storage() {
    if (!storageP) storageP = new Promise(function (res, rej) {
      if (window.firebase && firebase.storage) return res(firebase.storage());
      var sc = document.createElement('script'); sc.src = STORAGE_SDK;
      sc.onload = function () { res(firebase.storage()); }; sc.onerror = function () { storageP = null; rej(new Error('sdk')); };
      document.head.appendChild(sc);
    });
    return storageP;
  }
  function fileUrl(path) { return storage().then(function (s) { return s.ref(path).getDownloadURL(); }); }
  var autoMade = {};
  function fillDesigns() {
    var D = window.LHHDesigner; if (!D) return;
    document.querySelectorAll('[data-dz-item]').forEach(function (box) {
      var dg; try { dg = JSON.parse(box.getAttribute('data-dz-item')); } catch (e) { return; }
      var d = D.get(dg.slug); if (!d) return;
      var ch = { colors: dg.colors, text: dg.text, icon: dg.icon, url: dg.url, font: dg.font || '', photo: dg.stock ? '/assets/stock/' + dg.stock + '.webp' : '' };
      var jobs = [];
      if (dg.logo) jobs.push(fileUrl(dg.logo).then(function (u) { ch.logo = u; }, function () {}));
      if (dg.photo) jobs.push(fileUrl(dg.photo).then(function (u) { ch.photo = u; }, function () {}));
      D.paint(box, d, ch);
      Promise.all(jobs).then(function () { if (jobs.length) D.paint(box, d, ch); });
      var li = box.closest('.dz-order');
      var o = current, AD = window.LHHAdminDesign;
      var i = Number((li.querySelector('[data-dz-make]') || {}).getAttribute ? li.querySelector('[data-dz-make]').getAttribute('data-dz-make') : -1);
      var it = o && (o.items || [])[i];
      var note = li.querySelector('[data-dz-face]');
      var makeNow = function (btn) {
        if (!AD || !o) return;
        if (btn) h.busy(btn, true, T('Making…', 'Gerando…'));
        if (note) note.textContent = T('Making the print file…', 'Gerando o arquivo de impressão…');
        return AD.make(o, i, (current.items[i] || it).design, false).then(function () {
          if (btn) h.busy(btn, false);
          h.toast(T('Print file ready. It is on the print sheet now.', 'Arquivo de impressão pronto. Já está na folha de impressão.'));
          rerender();
        }, function (e) {
          if (btn) h.busy(btn, false);
          if (note) note.textContent = T('The print file could not be made here: ', 'Não deu para gerar o arquivo aqui: ') + (h.friendlyError ? h.friendlyError(e) : e.message);
        });
      };
      /* made by itself the first time the order is opened (paid orders only) */
      if (it && !it.printFace && !it.digital && o.status !== 'pending' && AD && !autoMade[o.id + ':' + i]) { autoMade[o.id + ':' + i] = 1; makeNow(null); }
      li.addEventListener('click', function (e) {
        if (e.target.closest('[data-dz-edit]')) { e.preventDefault(); if (AD) AD.edit(current, i); return; }
        if (e.target.closest('[data-dz-make]')) { e.preventDefault(); makeNow(e.target.closest('[data-dz-make]')); return; }
        var f = e.target.closest('[data-dz-file]');
        if (f) { e.preventDefault(); fileUrl(f.getAttribute('data-dz-file')).then(function (u) { window.open(u, '_blank'); }); return; }
        if (e.target.closest('[data-dz-big]')) {
          e.preventDefault();
          var w = window.open('', '_blank'); if (!w) return;
          w.document.write('<!doctype html><html><head><meta charset="utf-8"><title>' + D.esc(d.title) + '</title><link rel="stylesheet" href="' + FONTS_CSS + '"><style>body{margin:0;display:grid;place-items:center;min-height:100vh;background:#ddd}</style></head><body><div id="m" style="width:600px;height:600px;background:#fff">' + D.render(d, ch) + '</div></body></html>');
          w.document.close();
          setTimeout(function () { try { D.fit(w.document.getElementById('m')); } catch (x) { /* ignore */ } }, 900);
        }
      });
    });
  }
  var FONTS_CSS = 'https://fonts.googleapis.com/css2?family=Anton&family=Bebas+Neue&family=Cinzel:wght@500;600&family=DM+Serif+Display&family=Josefin+Sans:wght@600;700;800&family=Jost:wght@400;500;600;700&family=Playfair+Display:ital,wght@1,700&family=Caveat:wght@600&family=Dancing+Script:wght@600&family=Cormorant+Garamond:ital,wght@1,600&display=swap';

  function fillPhotos() {
    var o = current; if (!o || !photoItems(o).length) return;
    var box = document.getElementById('photos-status');
    getUrls(o).then(function (u) {
      if (current !== o) return;
      $$('.mag[data-gi]').forEach(function (m) {
        var gi = Number(m.getAttribute('data-gi')), it = photoItems(o)[Number(m.getAttribute('data-pack'))];
        var p = it.photos[Number(m.getAttribute('data-j'))], url = urlFor(u, p, gi), small = thumbFor(u, p, gi);
        var badge = m.querySelector('.n');
        m.__url = small;
        m.innerHTML = small ? magnetSVG(small, frameOf(p.frame), p.caption, p) : '<div class="missing">Photo file not found</div>';
        if (badge) m.appendChild(badge);
        var cap = m.parentNode && m.parentNode.querySelector('figcaption');
        if (url && cap && !cap.querySelector('.orig')) {
          var a = document.createElement('a');
          a.className = 'orig small'; a.href = url; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Original photo';
          cap.appendChild(a);
        }
      });
      $$('.bp-thumb[data-pack]').forEach(function (t) {
        var it = photoItems(o)[Number(t.getAttribute('data-pack'))], p = it && it.photos[Number(t.getAttribute('data-j'))];
        var gi = p ? globalIndex(o, Number(t.getAttribute('data-pack')), Number(t.getAttribute('data-j'))) : -1;
        var small = p ? thumbFor(u, p, gi) : '';
        if (small) t.style.backgroundImage = 'url("' + small.replace(/"/g, '%22') + '")';
      });
      paintThumbs();
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { fitCaptions(document.getElementById('main')); });
      if (box) box.hidden = true;
    }).catch(function (e) {
      if (box) { box.hidden = false; box.className = 'err small'; box.textContent = 'Couldn’t load the photos: ' + h.friendlyError(e); }
    });
  }

  /* ---------------------------------------------------------------- the photo ZIP (photos + the frame list for print_sheet.py) */
  function folderOf(o) { return String(o.number || o.id).replace(/[^\w-]+/g, '-'); }
  function extOf(s) { var m = /\.(jpe?g|png|webp|heic|heif|gif)(?:$|[?#])/i.exec(String(s || '')); return m ? m[1].toLowerCase().replace('jpeg', 'jpg') : 'jpg'; }
  function pad(n) { return n < 10 ? '0' + n : String(n); }
  function photoPlan(o, u) {
    var packs = photoItems(o), entries = [], gi = 0;
    packs.forEach(function (it, pi) {
      (it.photos || []).forEach(function (p, j) {
        var url = urlFor(u, p, gi++);
        entries.push({ pack: pi, file: (packs.length > 1 ? 'pack' + (pi + 1) + '-' : '') + pad(j + 1) + '.' + extOf(p.path || url), url: url,
                       frame: frameOf(p.frame).id, caption: capText(frameOf(p.frame), p.caption, p.capStyle) ? String(p.caption).trim() : '', capStyle: p.capStyle || null });
      });
    });
    var json = { order: o.number || o.id, count: 0, photos: [] };
    packs.forEach(function (it, pi) {
      var es = entries.filter(function (e) { return e.pack === pi; });
      var size = R.num(it.packSize) * (it.qty == null ? 1 : R.num(it.qty)) || es.length;
      for (var k = 0; k < size && es.length; k++) { var e = es[k % es.length]; json.photos.push({ file: e.file, frame: e.frame, caption: e.caption }); }
    });
    json.count = json.photos.length;
    return { entries: entries, json: json };
  }
  function designArgs(o) {
    var out = [];
    (o.items || []).forEach(function (it) {
      if (it.kind !== 'design' || !it.id) return;
      for (var i = 0; i < Math.min(200, R.num(it.qty || 1)); i++) out.push(it.id);
    });
    return out;
  }
  function printCommand(o) {
    var f = folderOf(o), parts = ['python3 tools/print_sheet.py -o ~/Desktop/' + f + '.pdf'];
    if (photoItems(o).length) parts.push('--order ~/Downloads/' + f + '/' + f + '.json');
    var d = designArgs(o);
    for (var i = 0; i < d.length; i += 3) parts.push(d.slice(i, i + 3).join(' '));
    if (!photoItems(o).length && !d.length) {
      /* a package or custom quote: one artwork printed for every magnet */
      parts.push('--copies ' + Math.max(1, R.magnetsOf(o)) + ' ~/Downloads/' + f + '-art.png@none');
    }
    return parts.join(' \\\n  ');
  }
  ACT.zipPhotos = function (btn) {
    var o = current; if (!o) return;
    h.busy(btn, true, 'Preparing…');
    var folder = folderOf(o);
    getUrls(o).then(function (u) {
      var plan = photoPlan(o, u), n = 0;
      return Promise.all(plan.entries.map(function (e) {
        return fetch(e.url).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.arrayBuffer(); })
          .then(function (b) { n++; btn.textContent = 'Downloading ' + n + '/' + plan.entries.length + '…'; return { e: e, b: b }; });
      })).then(function (got) {
        var files = got.map(function (g) { return { name: folder + '/' + g.e.file, data: new Uint8Array(g.b) }; });
        files.push({ name: folder + '/' + folder + '.json', data: JSON.stringify(plan.json, null, 2) + '\n' });
        files.push({ name: folder + '/HOW-TO-PRINT.txt', data: readme(o) });
        h.downloadBlob(new Blob([A.h.Z.zip(files)], { type: 'application/zip' }), folder + '-photos.zip');
        h.busy(btn, false);
        h.toast('Saved ' + folder + '-photos.zip (' + h.plural(plan.entries.length, 'photo') + ')');
      }, function () {
        /* the browser couldn't read the files (usually Storage CORS): offer them one by one */
        h.busy(btn, false);
        return h.dialog({
          title: 'Download the photos one by one',
          html: '<p class="muted small">Your browser couldn’t bundle the photos into a ZIP (the photo storage doesn’t allow it yet — see SETUP.md, “Storage CORS”). ' +
            'Open each photo and save it with the name shown, into a folder called <b>' + esc(folder) + '</b> in Downloads.</p>' +
            '<ol class="small" style="max-height:40vh;overflow:auto;margin:0;padding-left:22px">' + plan.entries.map(function (e) {
              return '<li><a href="' + esc(e.url) + '" target="_blank" rel="noopener" download="' + esc(e.file) + '">' + esc(e.file) + '</a> <span class="muted">· ' + esc(frameOf(e.frame).name) + '</span></li>';
            }).join('') + '</ol>',
          ok: 'Save the frame list (.json)', cancel: 'Close'
        }).then(function (ok) {
          if (ok) h.downloadBlob(new Blob([JSON.stringify(plan.json, null, 2) + '\n'], { type: 'application/json' }), folder + '.json');
        });
      });
    }).catch(function (e) { h.busy(btn, false); h.toast('Couldn’t get the photos: ' + h.friendlyError(e), true); });
  };
  function readme(o) {
    var f = folderOf(o);
    return 'Order ' + (o.number || o.id) + ' - ' + R.magnetsOf(o) + ' magnets\r\n\r\n' +
      '1. Unzip this file into your Downloads folder, so you have Downloads/' + f + '/' + f + '.json\r\n' +
      '2. Open Terminal in the little-hive-house folder and run:\r\n\r\n   ' + printCommand(o).replace(/\n/g, '\r\n   ') + '\r\n\r\n' +
      '3. Open ~/Desktop/' + f + '.pdf and print on US Letter at 100% ("Actual size", not "Fit to page").\r\n' +
      '   12 magnets per sheet. Cut on the crop marks: each tile is 2.5 in (2 in face + the wrap).\r\n\r\n' +
      f + '.json lists every magnet in print order with its frame and caption. Packs with fewer photos than magnets\r\n' +
      'repeat the photos in order to fill the pack (as promised on the shop).\r\n';
  }

  /* ---------------------------------------------------------------- packing slip */
  function addressLines(sh) {
    sh = sh || {}; var a = sh.address || {};
    return [sh.name, a.line1, a.line2, [a.city, [a.state, a.postal_code].filter(Boolean).join(' ')].filter(Boolean).join(', '),
      a.country && a.country !== 'US' ? a.country : ''].filter(Boolean);
  }
  ACT.slip = function () {
    var o = current; if (!o) return;
    var rows = (o.items || []).map(function (it) {
      if (it.kind === 'design') return [R.num(it.qty || 1), esc(it.title || it.id), esc(h.colName(R.collectionOf(it))) + ' · 2 × 2 in magnet'];
      if (it.kind === 'paper') return [R.num(it.qty || 1), esc(it.title || it.id), esc(it.typeName + ' · ' + it.size) + (it.set ? ' · set of ' + it.set.length : '')];
      if (it.kind === 'photos') {
        var ph = it.photos || [], size = R.num(it.packSize) * R.num(it.qty || 1);
        return [R.num(it.qty || 1), 'Photo magnets, ' + R.num(it.packSize) + '-pack', '<ol class="slip-photos">' + ph.map(function (p, j) {
          var f = frameOf(p.frame), c = capText(f, p.caption, p.capStyle), rep = repeats(size, ph.length, j);
          return '<li>' + esc(f.name) + (c ? ' · “' + esc(c) + '”' : '') + (rep > 1 ? ' <b>×' + rep + '</b>' : '') + '</li>';
        }).join('') + '</ol>'];
      }
      if (it.kind === 'package') return [R.num(it.qty || 1), esc(it.title || it.id), it.addresses ? R.num(it.addresses) + ' addresses to mail' : R.num(it.size) + ' custom magnets' + (it.style ? ' · style ' + esc(it.style) : '')];
      return [1, esc(it.title || 'Custom order'), 'Made to order'];
    });
    var sh = addressLines(o.shipping);
    $('#slip').innerHTML =
      '<header><div class="brandline"><img src="../assets/favicon.svg" alt=""><div><b>Little Hive House</b>Handmade fridge magnets · littlehivehouse.com</div></div>' +
      '<div><h1>Packing slip</h1><div class="meta">Order <b>' + esc(o.number || o.id) + '</b><br>' + esc(h.fmtDate(R.orderDate(o), { year: true })) + '</div></div></header>' +
      '<div class="addrs"><div><h2>Ship to</h2>' + sh.map(esc).join('<br>') + '</div><div><h2>Questions?</h2>support@littlehivehouse.com<br>Reply to your order email any time.</div></div>' +
      '<table><thead><tr><th></th><th>Qty</th><th>Item</th></tr></thead><tbody>' + rows.map(function (r) {
        return '<tr><td class="box"><span></span></td><td class="q">' + r[0] + '</td><td><b>' + r[1] + '</b><div class="sub">' + r[2] + '</div></td></tr>';
      }).join('') + '</tbody></table>' +
      '<p style="margin-top:10px">' + h.plural(R.magnetsOf(o), 'magnet') + ' in this order.</p>' +
      (o.giftMessage ? '<div class="gift" translate="no">' + esc(o.giftMessage) + '</div>' : '') +
      '<div class="thanks"><b>Thank you for shopping small!</b>Made by hand with love by our little family. Tag us when your fridge looks sweet.</div>';
    document.body.classList.add('printing-slip');
    var done = function () { document.body.classList.remove('printing-slip'); window.removeEventListener('afterprint', done); };
    window.addEventListener('afterprint', done);
    setTimeout(function () { window.print(); setTimeout(done, 1500); }, 50);
  };
  function $(sel) { return document.querySelector(sel); }

  /* ---------------------------------------------------------------- cards */
  function trackingLink(f) {
    if (f.url) return f.url;
    var base = A.h.TRACK_URL[f.carrier];
    return base && f.tracking ? base + encodeURIComponent(String(f.tracking).replace(/\s+/g, '')) : '';
  }
  function trackBox(o) {
    var f = o.fulfillment || {}, link = trackingLink(f);
    return '<div class="track">' + icon('truck') + '<div class="trk-text"><b>' + esc(h.carrierName(f.carrier) || 'Shipped') + '</b>' + (f.tracking ? '<span class="trk-num" translate="no">' + esc(f.tracking) + '</span>' : '') +
      '<span class="trk-meta"><span>Shipped ' + esc(h.fmtDT(f.shippedAt)) + '</span>' + (f.labelCost != null && f.labelCost !== '' ? '<span> · label ' + money(f.labelCost) + '</span>' : '') +
      (R.toMs(f.deliveredAt) ? '<span> · delivered ' + esc(h.fmtDT(f.deliveredAt)) + '</span>' : '') + '</span></div>' +
      (link ? '<a class="btn btn-ghost btn-sm" href="' + esc(link) + '" target="_blank" rel="noopener">Track ' + icon('external') + '</a>' : '') + '</div>';
  }
  /* automatic tracking (functions/tracking.js fills these every 2 hours) */
  var LIVE = { pre_transit: ['Label created', 'chip'], in_transit: ['In transit', 'chip shipped'], out_for_delivery: ['Out for delivery', 'chip to_fulfil'],
    delivered: ['Delivered', 'chip delivered'], exception: ['Needs attention', 'chip refunded'] };
  var AUTO_CARRIERS = { usps: 1, ups: 1, fedex: 1, dhl: 1 };
  function liveBox(o) {
    var f = o.fulfillment || {}, ev = (f.events || []).filter(function (e) { return e && (e.text || e.at); });
    var st = LIVE[f.trackingStatus];
    var html = '';
    if (st || f.lastCheckedAt) {
      html += '<div class="live"><div class="row wrap">' + (st ? '<span class="' + st[1] + '">' + esc(st[0]) + '</span>' : '') +
        (f.trackingDetail ? '<span class="small">' + esc(f.trackingDetail) + '</span>' : '') + '</div>' +
        '<p class="tiny muted">' + (f.lastCheckedAt ? 'Checked automatically ' + esc(h.ago(f.lastCheckedAt)) : '') +
        (f.estimatedDelivery && f.trackingStatus !== 'delivered' ? ' · carrier expects ' + esc(h.fmtDate(f.estimatedDelivery)) : '') + '</p></div>';
    }
    if (f.trackingStoppedAt) {
      html += '<div class="callout">' + icon('info') + '<p class="small"><b>Automatic checks stopped</b> ' + esc(h.fmtDate(f.trackingStoppedAt)) + ': ' + esc(f.trackingStopReason || '') + '. Check the tracking link and mark it delivered, or contact the customer.</p></div>';
    } else if (!f.lastCheckedAt && R.stage(o) === 'shipped') {
      html += '<p class="tiny muted gap-top">' + (AUTO_CARRIERS[f.carrier] && f.tracking
        ? 'Automatic tracking checks every 2 hours and emails the customer “out for delivery” and “delivered” for you (USPS needs the USPS keys, UPS/FedEx/DHL the Shippo key; see SETUP).'
        : 'This carrier isn’t tracked automatically: mark it delivered when it arrives.') + '</p>';
    }
    if (ev.length) {
      html += '<details class="panel scans"><summary>Tracking history (' + ev.length + ')</summary><ol class="timeline">' + ev.map(function (e) {
        return '<li>' + esc(e.text || '') + (e.location ? ' <span class="muted">· ' + esc(e.location) + '</span>' : '') + '<time>' + esc(h.fmtDT(e.at)) + '</time></li>';
      }).join('') + '</ol></details>';
    }
    return html;
  }
  /* the label is bought on Pirate Ship (free, USPS discount rates): copy the address, open it, then type the tracking below */
  function pirateBox(o) {
    var lines = addressLines(o.shipping);
    return '<div class="pirate"><p class="small"><b>1.</b> Weigh the closed package. <b>2.</b> Copy the address and buy the USPS Ground Advantage label on Pirate Ship. <b>3.</b> Print it, then type the tracking below.</p>' +
      (lines.length ? '<div class="addr" translate="no">' + lines.map(esc).join('<br>') + '</div>' : '<p class="err small">This order has no shipping address.</p>') +
      '<div class="row wrap" style="gap:8px">' +
      (lines.length ? '<button class="btn btn-ghost btn-sm" type="button" data-act="copy" data-copy="' + esc(lines.join('\n')) + '">' + icon('copy') + 'Copy address</button>' : '') +
      '<a class="btn btn-ghost btn-sm" href="https://ship.pirateship.com/ship" target="_blank" rel="noopener">' + icon('external') + 'Open Pirate Ship</a></div></div>';
  }
  /* small paper orders (cards, bookmarks, stickers) go as a letter, no tracking: the postage is bought with the same
     "Buy label" button (functions/labels.js letterQuote). With a stamp of your own, mark it here (30 Dec 2026). */
  function isLetter(o) { return !!(o.pricing && o.pricing.letter); }
  function letterBox(o) {
    if (!isLetter(o)) return '';
    return '<p class="callout calm small">' + icon('info') + '<span><b>' + T('This one goes as a letter.', 'Este vai como carta.') + '</b> ' + T('Buy the postage below and print it like the other labels. It has the address already.', 'Compre o selo abaixo e imprima como as outras etiquetas. Já sai com o endereço.') + '</span></p>' +
      '<details class="panel"><summary>' + T('Used a stamp of your own?', 'Usou um selo seu?') + '</summary><div class="row between wrap" style="gap:8px"><span class="small muted">' + T('No label: just mark it as mailed.', 'Sem etiqueta: é só marcar que foi para o correio.') + '</span>' +
      '<button class="btn btn-ghost btn-sm" type="button" data-act="letterSent">' + icon('truck') + T('It is in the mail', 'Já coloquei no correio') + '</button></div></details>';
  }
  ACT.letterSent = function (el) {
    var o = current; if (!o) return;
    run(el, 'adminShip', { orderId: o.id, carrier: 'usps', tracking: '', labelCost: 1.11 }, T('Marked as mailed. The customer got the email.', 'Marcado como enviado. O cliente recebeu o e-mail.')).catch(function () {});
  };
  /* a personalized paper piece of an Etsy order: make.html opens here, with the buyer's words already in; what it draws goes up and into the order */
  ACT.paperMake = function (el) {
    var o = current, i = R.num(el.getAttribute('data-i')), it = o && (o.items || [])[i]; if (!it) return;
    var kind = /^sticker/.test(it.type) ? 'sticker' : it.type, box = document.createElement('div'), fr = document.createElement('iframe'), x = document.createElement('button'), busy = false;
    var p = new URLSearchParams({ order: '1', type: kind, design: it.base || '', size: it.type, words: it.words || '', inside: it.insideWords || '', ok: T('en', 'pt') });
    box.className = 'paper-make'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', T('Make this piece', 'Fazer esta peça'));
    fr.src = '/make.html?' + p.toString(); fr.title = T('Make this piece', 'Fazer esta peça');
    x.type = 'button'; x.className = 'btn btn-ghost btn-sm'; x.textContent = T('Close', 'Fechar');
    box.appendChild(x); box.appendChild(fr); document.body.appendChild(box); x.focus();
    function close() { window.removeEventListener('message', got); document.removeEventListener('keydown', esc1); box.remove(); if (el.isConnected) el.focus(); }
    function esc1(e) { if (e.key === 'Escape') close(); }
    function got(e) {
      if (e.origin !== location.origin || e.source !== fr.contentWindow || !e.data || e.data.lhhMade !== true || busy || !(e.data.front instanceof Blob)) return;
      busy = true; h.toast(T('Saving the piece…', 'Salvando a peça…'));
      var d = e.data, id = 'e' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), uid = firebase.auth().currentUser.uid;
      storage().then(function (s) {
        var up = function (b, n) { var path = 'uploads/' + uid + '/' + id + '/' + n + '.png'; return s.ref(path).put(b, { contentType: 'image/png' }).then(function () { return path; }); };
        return up(d.front, 1).then(function (f) { return (d.inside instanceof Blob ? up(d.inside, 2) : Promise.resolve('')).then(function (n) { return h.call('adminPaperMade', { orderId: o.id, index: i, file: f, inside: n, base: String(d.base || ''), words: String(d.words || '') }); }); });
      }).then(function () { return h.refreshOrder(o.id); }).then(function () { close(); h.toast(T('The piece is in the order.', 'A peça está no pedido.')); rerender(); }).catch(function (err) { busy = false; h.toast(h.friendlyError(err), true); });
    }
    window.addEventListener('message', got); document.addEventListener('keydown', esc1);
  };
  /* USPS label bought right here (functions/labels.js, Shippo): price first, then buy; tracking, charge and email follow */
  function labelBox(o) {
    var L = (o.fulfillment || {}).label;
    return '<div class="labelbuy">' +
      (L && L.test ? '<p class="small muted">Test label made ' + esc(h.ago(L.at)) + ' (a sample, it can’t be mailed). <a href="' + esc(L.url) + '" target="_blank" rel="noopener">Open it</a></p>' : '') +
      '<div class="row between wrap"><div class="stack" style="gap:2px;min-width:0;flex:1"><b>' + (o.source === 'amazon' ? 'Amazon label (USPS)' : 'USPS label') + '</b><span class="small muted">' +
        (o.source === 'amazon' ? 'Buy it and print it here, like the other orders.' : 'Buy it and print it here. The tracking, the charge and the customer’s email happen by themselves.') + '</span></div>' +
      '<button class="btn btn-honey" type="button" data-act="labelQuote">' + icon('truck') + 'Buy label</button></div>' +
      '<div id="label-quote" hidden></div><p class="err" id="label-err" hidden></p></div>';
  }
  /* TikTok orders: the label must come from TikTok (TikTok Shipping); TikTok then tells the buyer */
  function tiktokBox(o) {
    return '<div class="labelbuy"><div class="row between wrap"><div class="stack" style="gap:2px;min-width:0;flex:1"><b>TikTok label</b><span class="small muted">TikTok makes the label (it pays the postage from the sale). Print it, stick it on and drop the package at the post office or the carrier on the label. The tracking goes to the order by itself.</span></div>' +
      '<button class="btn btn-honey" type="button" data-act="ttLabel">' + icon('truck') + 'Get TikTok label</button></div><p class="err" id="tt-label-err" hidden></p></div>';
  }
  /* Amazon orders: the label is bought in Seller Central (Buy Shipping); Amazon gets the tracking and the order turns shipped here by itself */
  function amazonBox(o) {
    var az = o.amazon || {};
    return '<p class="small muted gap-top">Ship by ' + esc(az.shipBy ? h.fmtDate(az.shipBy) : 'the date in Seller Central') + '. The label is paid from the Amazon sales balance, and Amazon tells the buyer. ' +
      (az.url ? 'Or buy it in the Amazon app: <a href="' + esc(az.url) + '" target="_blank" rel="noopener">Open in Amazon</a> (it turns shipped here by itself within 15 minutes).' : '') + '</p>';
  }
  function labelPrint(o) {
    if (o.source === 'amazon') {
      var AL = (o.fulfillment || {}).label;
      if (!AL || AL.by !== 'amazon') return '';
      if (!AL.path) return '<p class="tiny muted gap-top">The Amazon label was deleted 30 days after it was bought (Amazon’s rule). Reprint it in the Amazon app if needed.</p>';
      return '<div class="row between wrap gap-top"><span class="small muted">Amazon label bought ' + esc(h.ago(AL.at)) + (AL.cost != null ? ' · ' + money(AL.cost) : '') + (AL.oz ? ' · ' + esc(String(AL.oz)) + ' oz' : '') + '</span>' +
        '<div class="row wrap" style="gap:8px"><button class="btn btn-honey btn-sm" type="button" data-act="labelPdf" data-half="top">' + icon('print') + 'Print · top half</button>' +
        '<button class="btn btn-ghost btn-sm" type="button" data-act="labelPdf" data-half="bottom">' + icon('print') + 'Print · bottom half</button></div></div>' +
        '<p class="tiny muted">For the half-sheet labels (2 per sheet): pick the half that is still free. Paper type Plain paper, 100% (Actual size).</p>';
    }
    if (o.source === 'tiktok') return '<div class="row between wrap gap-top"><span class="small muted">TikTok label</span><button class="btn btn-ghost btn-sm" type="button" data-act="ttLabel">' + icon('print') + 'Print the label again</button></div>';
    var L = (o.fulfillment || {}).label;
    if (!L || L.test || !L.url) return '';
    return '<div class="row between wrap gap-top"><span class="small muted">USPS label bought ' + esc(h.ago(L.at)) + (L.cost != null ? ' · ' + money(L.cost) : '') + (L.oz ? ' · ' + esc(String(L.oz)) + ' oz' : '') + '</span>' +
      '<div class="row wrap" style="gap:8px"><button class="btn btn-honey btn-sm" type="button" data-act="labelPdf" data-half="top">' + icon('print') + 'Print · top half</button>' +
      '<button class="btn btn-ghost btn-sm" type="button" data-act="labelPdf" data-half="bottom">' + icon('print') + 'Print · bottom half</button></div></div>' +
      '<p class="tiny muted">For the half-sheet labels (2 per sheet): pick the half that is still free. Paper type Plain paper, 100% (Actual size).</p>';
  }
  function shipForm(o, again) {
    var f = o.fulfillment || {};
    var carrier = again ? f.carrier || 'usps' : 'usps';
    return '<form class="stack" id="ship-form" novalidate>' +
      '<div class="grid-2"><label class="field"><span>Carrier</span><select class="input" name="carrier">' + A.h.CARRIERS.map(function (c) {
        return '<option value="' + c[0] + '"' + (c[0] === carrier ? ' selected' : '') + '>' + c[1] + '</option>';
      }).join('') + '</select></label>' +
      '<label class="field"><span>Label cost</span><span class="input-money"><input class="input" name="labelCost" type="number" inputmode="decimal" min="0" step="0.01" value="' +
        esc(again && f.labelCost != null ? f.labelCost : S.settings.defaultLabelCost.toFixed(2)) + '"></span></label></div>' +
      '<label class="field"><span>Tracking number</span><input class="input" name="tracking" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="9400 1000 0000 0000 0000 00" value="' + esc(again ? f.tracking || '' : '') + '"></label>' +
      '<label class="field" id="ship-url"' + (carrier === 'other' ? '' : ' hidden') + '><span>Tracking link</span><input class="input" name="url" type="url" placeholder="https://" value="' + esc(again ? f.url || '' : '') + '"></label>' +
      '<p class="err" id="ship-err" hidden></p>' +
      '<div class="row between"><span class="small muted">' + (again ? 'Saving sends the shipped email again with the new tracking.' : (held(o) ? 'Their card is charged ' + money(R.pricing(o).total) + ' and they get the “Your order shipped” email with tracking.' : 'The customer gets the “Your order shipped” email with tracking.')) + '</span>' +
      '<button class="btn btn-honey" type="submit">' + icon('truck') + (again ? 'Update tracking' : 'Mark as shipped') + '</button></div></form>';
  }
  /* TikTok packs waiting for the customer's photos or words (functions/tiktok-custom.js, 8 Dec 2026): TikTok can't take
     them with the order, so the customer sends them on littlehivehouse.com/tiktok. The owners paste the customer's link
     in TikTok's chat: it opens their order straight away (its key stands in for the ZIP code). */
  function waitingItems(o) { return (o.items || []).filter(function (it) { return it && it.waiting; }); }
  function customerLink(o) {
    var tc = o.tiktokCustom || {}, tk = o.tiktok || {};
    return tc.key && tk.orderId ? 'https://littlehivehouse.com/tiktok.html?o=' + encodeURIComponent(tk.orderId) + '&k=' + encodeURIComponent(tc.key) : 'https://littlehivehouse.com/tiktok';
  }
  function waitCard(o) {
    var list = waitingItems(o), link = customerLink(o);
    var photos = list.some(function (it) { return it.waiting === 'photos'; }), words = list.some(function (it) { return it.waiting !== 'photos'; });
    var what = photos && words ? 'your photos, and pick your design and words' : photos ? 'your photos' : 'your design and words';
    // the message for the customer is in English, like everything the customers see
    var msg = 'Hi! Thank you for your order from Little Hive House. To make your magnets, please open this link and send us ' + what + ': ' + link + ' We make and ship them right after.';
    var li = list.map(function (it) {
      var n = (it.kind === 'photos' ? R.num(it.packSize) : R.num(it.size)) * Math.max(1, R.num(it.qty) || 1);
      return '<li><b>' + esc(it.title || '') + '</b> · ' + T(n + ' magnets', n + ' ímãs') + ' · ' +
        (it.waiting === 'photos' ? T('their photos', 'as fotos dele') : T('their design and words', 'o design e os textos dele')) + '</li>';
    }).join('');
    return '<section class="card tint"><div class="card-head"><div><h2>⏳ ' + T('Waiting for the customer', 'Esperando o cliente') + '</h2><p class="sub">' +
      T('Paid on TikTok. TikTok can’t take photos or words, so the customer sends them on littlehivehouse.com/tiktok. Nothing to print until they do.',
        'Pago no TikTok. O TikTok não aceita fotos nem textos, então o cliente manda pelo littlehivehouse.com/tiktok. Nada para imprimir até ele mandar.') + '</p></div></div>' +
      '<p class="small">' + T('Still to come:', 'Ainda falta:') + '</p><ul class="small">' + li + '</ul>' +
      '<p class="small gap-top">' + T('Send the customer this link in the TikTok chat. It opens their order without asking for the ZIP code:', 'Mande este link ao cliente no chat do TikTok. Ele abre o pedido sem pedir o ZIP code:') + '</p>' +
      '<code class="code" translate="no">' + esc(link) + '<button class="icon-btn" type="button" data-act="copy" data-copy="' + esc(link) + '" aria-label="' + esc(T('Copy the link', 'Copiar o link')) + '">' + icon('copy') + '</button></code>' +
      '<div class="row wrap gap-top" style="gap:8px"><button class="btn btn-honey" type="button" data-act="copy" data-copy="' + esc(link) + '">' + icon('copy') + T('Copy the customer’s link', 'Copiar o link do cliente') + '</button>' +
      '<button class="btn btn-ghost btn-sm" type="button" data-act="copy" data-copy="' + esc(msg) + '">' + icon('copy') + T('Copy a message with the link (English)', 'Copiar uma mensagem com o link (em inglês)') + '</button>' +
      (o.tiktok && o.tiktok.url ? '<a class="btn btn-ghost btn-sm" href="' + esc(o.tiktok.url) + '" target="_blank" rel="noopener">TikTok ' + icon('external') + '</a>' : '') + '</div>' +
      '<p class="tiny muted gap-top">' + T('Your phones get a notification as soon as they send it. Then this order looks like a normal photo or personalized order, ready to make.',
        'O celular de vocês recebe uma notificação assim que o cliente mandar. Aí este pedido fica igual a um pedido normal com foto ou personalizado, pronto para fazer.') + '</p></section>';
  }
  function fulfilCard(o) {
    var st = R.stage(o), f = o.fulfillment || {};
    var head = function (t, sub) { return '<div class="card-head"><div><h2>' + t + '</h2>' + (sub ? '<p class="sub">' + sub + '</p>' : '') + '</div></div>'; };
    if (waitingItems(o).length && (st === 'to_fulfil' || st === 'in_production')) return waitCard(o);
    if (st === 'pending' && R.isPaymentLink(o)) {
      var pl = o.stripe && o.stripe.paymentLinkUrl;
      return '<section class="card tint">' + head('Waiting for payment', 'Payment link created ' + esc(h.ago(o.createdAt)) + (o.email ? ' and emailed to ' + esc(o.email) : '') + '.') +
        (pl ? '<code class="code">' + esc(pl) + '<button class="icon-btn" type="button" data-act="copy" data-copy="' + esc(pl) + '" aria-label="Copy link">' + icon('copy') + '</button></code>' : '') +
        '<p class="small muted gap-top">When they pay, this becomes a normal order with their shipping address.</p></section>';
    }
    if (st === 'pending') {
      return '<section class="card tint">' + head('Not paid', 'Checkout started ' + esc(h.ago(o.createdAt)) + ' but the payment never went through.') +
        '<p class="small">Nothing to make. If they write to you, you can send them a <a href="#links' + h.qs({ email: o.email, title: 'Order ' + h.orderNo(o), amount: R.pricing(o).total }) + '">payment link</a>.</p>' +
        (o.email ? '<div class="row gap-top"><a class="btn btn-ghost btn-sm" href="mailto:' + esc(o.email) + '">' + icon('mail') + 'Email ' + esc(o.email) + '</a></div>' : '') + '</section>';
    }
    if (st === 'canceled' && o.payment && o.payment.state === 'expired') {
      return '<section class="card tint">' + head('Card hold ended', 'It wasn’t shipped or charged in time, so nothing was charged and the order was canceled.') +
        '<p class="small">Still want to make it? Send ' + esc(h.custName(o)) + ' a <a href="#links' + h.qs({ email: o.email, title: 'Order ' + h.orderNo(o), amount: R.pricing(o).total }) + '">payment link</a> for ' + money(R.pricing(o).total) + '. When they pay, it becomes a new order.</p></section>';
    }
    if (st === 'canceled') return '<section class="card">' + head('Canceled', o.payment && o.payment.state === 'released' && !R.marketOf(o) ? 'Canceled before it was charged: the card hold was released, nothing was charged.' : 'This order was canceled. Nothing to make or ship.') + '</section>';
    if (st === 'refunded') return '<section class="card">' + head('Fully refunded', 'Nothing left to do.') + (R.wasShipped(o) ? trackBox(o) : '') + '</section>';
    if (st === 'to_fulfil') {
      return '<section class="card tint"><div class="card-head"><div><h2>Make &amp; ship</h2><p class="sub">Paid ' + esc(h.ago(R.orderDate(o))) + ' · ' + h.plural(R.magnetsOf(o), 'magnet') + '</p></div>' +
        '<button class="btn btn-sm" data-act="startProd">Start production</button></div>' + holdBox(o) +
        (o.source === 'tiktok' ? tiktokBox(o) + '</section>' : o.source === 'amazon' ? labelBox(o) + amazonBox(o) + '</section>' :
        letterBox(o) + labelBox(o) + '<details class="panel" open><summary>Bought the label somewhere else? Type the tracking</summary><div>' + pirateBox(o) + shipForm(o) + '</div></details></section>');
    }
    if (st === 'in_production') {
      var since = (o.timeline || []).filter(function (t) { return t.status === 'in_production'; }).pop();
      if (o.source === 'tiktok') return '<section class="card tint">' + head('Ship it', 'In production' + (since ? ' since ' + esc(h.fmtDate(since.at)) : '') + '. Close the parcel, then get the TikTok label.') + tiktokBox(o) + '</section>';
      if (o.source === 'amazon') return '<section class="card tint">' + head('Ship it', 'In production' + (since ? ' since ' + esc(h.fmtDate(since.at)) : '') + '. Close the parcel, then buy the label.') + labelBox(o) + amazonBox(o) + '</section>';
      return '<section class="card tint">' + head('Ship it', 'In production' + (since ? ' since ' + esc(h.fmtDate(since.at)) : '') + '. Close the parcel, then buy the label.') + holdBox(o) + letterBox(o) + labelBox(o) +
        '<details class="panel" open><summary>Bought the label somewhere else? Type the tracking</summary><div>' + pirateBox(o) + shipForm(o) + '</div></details></section>';
    }
    if (st === 'shipped') {
      return '<section class="card">' + head('On its way', R.toMs(f.shippedAt) ? 'Shipped ' + esc(h.ago(f.shippedAt)) : '') + trackBox(o) + labelPrint(o) + liveBox(o) +
        '<div class="row between gap-top"><span class="small muted">' + (f.lastCheckedAt ? 'Delivered already? You can mark it yourself: the customer gets a short note asking for a review.' : 'When tracking says delivered, mark it: the customer gets a short note asking for a review.') + '</span>' +
        '<button class="btn btn-honey btn-sm" data-act="delivered">' + icon('check') + 'Mark delivered</button></div>' +
        '<details class="panel"><summary>Fix the tracking number</summary><div>' + shipForm(o, true) + '</div></details></section>';
    }
    return '<section class="card">' + head('Delivered', R.toMs(f.deliveredAt) ? esc(h.fmtDT(f.deliveredAt)) : '') + trackBox(o) + liveBox(o) + '</section>';
  }
  function thumb(it) {
    if (it.kind === 'design' && it.id) return '<img class="thumb" src="' + h.ART_URL + esc(it.id) + '.webp" alt="" loading="lazy" width="64" height="64" data-fallback>';
    if (it.kind === 'paper' && !it.custom) return '<img class="thumb thumb-paper" src="/assets/art/' + esc(String(it.set ? it.set[0] : it.id).replace(/^(?:(?:sticker|card)\/(?=[a-z0-9-]+\/)|)/, function (m) { return m ? '' : '_paper/'; })) + '.webp" alt="" loading="lazy" width="64" height="64" style="object-fit:contain" data-fallback>';
    return '<span class="thumb">' + icon(it.kind === 'photos' ? 'image' : it.kind === 'package' ? 'orders' : 'hex') + '</span>';
  }
  function itemsCard(o) {
    var p = R.pricing(o), pr = o.pricing || {}, gi = 0, packs = photoItems(o), pi = -1;
    var lis = (o.items || []).map(function (it, idx) {
      var qty = it.qty == null ? 1 : R.num(it.qty);
      if (it.kind === 'design') {
        return '<li>' + thumb(it) + '<div><h3>' + esc(it.title || it.id) + '</h3><p class="d">' + esc(h.colName(R.collectionOf(it))) + ' · <span class="faint">' + esc(it.id || '') + '</span></p></div>' +
          '<div class="p"><b>' + qty + ' × ' + money(it.unit) + '</b><span>' + money(R.itemPrice(it)) + '</span></div></li>';
      }
      if (it.kind === 'paper') {
        var pt = { bookmark: 'Marca-página', card: 'Cartão', sticker: 'Adesivo', 'sticker-big': 'Adesivo grande', 'sticker-xl': 'Adesivo extra grande', 'sticker-round': 'Adesivo redondo', 'sticker-wide': 'Adesivo retangular' }[it.type] || it.typeName;
        return '<li>' + thumb(it) + '<div><h3>' + esc(it.title || it.id) + '</h3><p class="d">' + esc(T(it.typeName, pt)) + ' · ' + esc(it.size || '') + (it.set ? ' · ' + T('set of ', 'jogo de ') + it.set.length : '') +
          (it.words ? ' · “' + esc(it.words) + '”' : '') + '</p>' + (it.set && o.source === 'etsy' ? '<p class="d small">' + it.set.map(function (x) { return esc(String(x).split('/').pop().replace(/-/g, ' ')); }).join(', ') + '</p>' : '') +
          (it.insideWords ? '<p class="d small">' + T('Inside: ', 'Dentro: ') + '“' + esc(it.insideWords) + '”</p>' : '') + (it.custom && o.source === 'etsy' ? (it.notes ? '<p class="quote small">' + esc(it.notes) + '</p>' : '') +
            '<p><button class="btn ' + (it.file ? 'btn-ghost' : 'btn-honey') + ' btn-sm" type="button" data-act="paperMake" data-i="' + idx + '">' + icon(it.file ? 'check' : 'image') + (it.file ? T('Made. Change it', 'Peça pronta. Mudar') : T('Make this piece', 'Fazer esta peça')) + '</button></p>' : '') +
          '</div><div class="p"><b>' + qty + ' × ' + money(it.unit) + '</b><span>' + money(R.itemPrice(it)) + '</span></div></li>';
      }
      if (it.kind === 'photos') {
        pi++;
        var photos = it.photos || [], size = R.num(it.packSize) * qty;
        var grid = photos.map(function (ph, j) {
          var f = frameOf(ph.frame), c = capText(f, ph.caption, ph.capStyle), rep = repeats(size, photos.length, j);
          var html = '<figure class="photo"><div class="mag" data-gi="' + (gi++) + '" data-pack="' + pi + '" data-j="' + j + '">' + magnetSVG('', f, ph.caption, ph) +
            '<span class="n">' + (j + 1) + (rep > 1 ? ' ×' + rep : '') + '</span></div>' +
            '<figcaption><b>' + esc(f.name) + '</b>' + (c ? '“' + esc(c) + '”' : (f.caption ? '<span class="faint">No caption</span>' : '')) + framingBox(ph, pi, j) + '</figcaption></figure>';
          return html;
        }).join('');
        var fillNote = it.waiting ? '⏳ ' + T('Waiting for the customer’s photos (TikTok).', 'Esperando as fotos do cliente (TikTok).')
          : photos.length && size > photos.length ? h.plural(photos.length, 'photo') + ' for ' + size + ' magnets: they repeat in order to fill the pack.' : h.plural(photos.length, 'photo') + '.';
        return '<li>' + thumb(it) + '<div><h3>Photo magnets · ' + R.num(it.packSize) + '-pack' + (qty > 1 ? ' × ' + qty : '') + '</h3><p class="d">' + esc(fillNote) + '</p></div>' +
          '<div class="p"><b>' + money(R.itemPrice(it)) + '</b></div>' +
          '<div class="pack"><div class="pack-head"><span class="small muted">' + (packs.length > 1 ? 'Pack ' + (pi + 1) + ' · ' : '') + 'Each photo with the frame the customer picked</span>' +
          '</div>' +
          (it.notes ? '<p class="quote small" style="margin-bottom:12px">' + esc(it.notes) + '</p>' : '') +
          '<div class="photos">' + grid + '</div></div></li>';
      }
      if (it.kind === 'package') {
        var styleImg = it.style && it.style !== 'own' && it.style !== 'qr' ? (/^sc:/.test(it.style) ? '/assets/showcase/' + it.style.slice(3) + '.webp' : '/assets/occasions/' + it.style + '.webp') : '';
        var pd = it.addresses ? T('Mailing service · ' + R.num(it.addresses) + ' addresses · ask the customer for the list', 'Serviço de envio · ' + R.num(it.addresses) + ' endereços · pedir a lista ao cliente')
          : T('Big-order package · ' + R.num(it.size) + ' magnets · artwork by email', 'Pacote grande · ' + R.num(it.size) + ' ímãs · arte por e-mail') + (it.style ? ' · ' + (it.style === 'own' ? T('their own logo or design (by email)', 'logo ou arte do cliente (por e-mail)') : T('style', 'estilo') + ': ' + esc(it.style.replace(/^sc:/, ''))) : '');
        var qrBox = '';
        if (it.qr && it.qr.url) {   /* from the QR magnet maker: what the customer typed, and the code ready to download */
          var svg = window.LHHQR ? window.LHHQR.svg(it.qr.url, 120, '#000', '#fff') : '';
          qrBox = '<div class="qr-order" style="display:flex;gap:14px;align-items:center;margin-top:10px">' + svg +
            '<div class="small"><b>' + esc(it.qr.name || '') + '</b><br>' + esc(it.qr.top || '') + ' · ' + esc(it.qr.cta || '') + (it.qr.stars ? ' ★★★★★' : '') +
            '<br><a href="' + esc(it.qr.url) + '" target="_blank" rel="noopener">' + esc(it.qr.url) + '</a><br>' + T('Colors', 'Cores') + ': ' + esc(it.qr.pal || '') +
            (svg ? '<br><a download="qr-' + esc(String(it.qr.name || 'magnet').replace(/[^\w-]+/g, '-')) + '.svg" href="data:image/svg+xml;charset=utf-8,' + encodeURIComponent(window.LHHQR.svg(it.qr.url, 1200, '#000', '#fff')) + '">' + T('Download the QR', 'Baixar o QR') + '</a>' : '') +
            '</div></div>';
          pd = T('QR magnets · ' + R.num(it.size) + ' magnets', 'Ímãs com QR · ' + R.num(it.size) + ' ímãs');
        }
        var dzBox = '';
        if (it.design && it.design.slug && window.LHHDesigner && window.LHHDesigner.get(it.design.slug)) {   /* made in the design studio */
          var dg = it.design, dd = window.LHHDesigner.get(dg.slug), tx = dg.text || {};
          var words = Object.keys(tx).map(function (k) { return '<b>' + esc(k) + ':</b> ' + esc(tx[k]); }).join('<br>');
          dzBox = '<div class="dz-order" style="display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;margin-top:10px">' +
            '<div class="dz-admin" data-dz-item="' + esc(JSON.stringify(dg)) + '" style="width:220px;border-radius:10px;overflow:hidden;box-shadow:0 4px 14px rgba(0,0,0,.18)"></div>' +
            '<div class="small" style="min-width:200px;flex:1"><b>' + T('Design studio', 'Estúdio de designs') + ':</b> ' + esc(dd.title) +
            (dg.colors ? '<br>' + T('Their colors', 'Cores do cliente') + ': ' + ['bg', 'ink', 'ac'].map(function (k) { return '<span style="display:inline-block;width:14px;height:14px;border-radius:3px;vertical-align:-2px;background:' + esc(dg.colors[k]) + '"></span> ' + esc(dg.colors[k]); }).join(' ') : '') +
            (words ? '<br>' + T('Words they changed', 'Textos que mudaram') + ':<br>' + words : '') +
            (dg.icon ? '<br>' + T('Drawing', 'Desenho') + ': ' + esc(dg.icon) : '') +
            (dg.url ? '<br>QR: <a href="' + esc(dg.url) + '" target="_blank" rel="noopener">' + esc(dg.url) + '</a>' : '') +
            (dg.logo ? '<br><a href="#" data-dz-file="' + esc(dg.logo) + '">' + T('Download their logo', 'Baixar o logo do cliente') + '</a>' : '') +
            (dg.photo ? '<br><a href="#" data-dz-file="' + esc(dg.photo) + '">' + T('Download their photo', 'Baixar a foto do cliente') + '</a>' : '') +
            (it.file ? '<br><a href="#" data-dz-file="' + esc(it.file) + '">' + T('The file the customer got', 'O arquivo que o cliente recebeu') + '</a>' : '') +
            (dg.stock ? '<br><a href="/assets/stock/' + esc(dg.stock) + '.webp" target="_blank" rel="noopener">' + T('Our stock photo', 'Foto do nosso banco') + ': ' + esc(dg.stock) + '</a>' : '') +
            '<br><a href="#" data-dz-big>' + T('Open full size (600 px)', 'Abrir em tamanho real (600 px)') + '</a>' +
            (it.digital ? '' : '<p class="small" data-dz-face="' + idx + '" style="margin-top:8px">' + (it.printFace ? '✓ ' + T('Print file ready', 'Arquivo de impressão pronto') + (it.printFaceAt ? ' · ' + esc(h.fmtDate(it.printFaceAt)) : '') : T('Print file: not made yet', 'Arquivo de impressão: ainda não feito')) + '</p>' +
            '<div class="row" style="gap:8px;flex-wrap:wrap;margin-top:6px"><button type="button" class="btn btn-honey btn-sm" data-dz-edit="' + idx + '">' + T('Edit design', 'Editar design') + '</button>' +
            '<button type="button" class="btn btn-ghost btn-sm" data-dz-make="' + idx + '">' + (it.printFace ? T('Make the print file again', 'Gerar o arquivo de novo') : T('Make the print file', 'Gerar o arquivo de impressão')) + '</button></div>') + '</div></div>';
          pd = it.digital ? T('Design file only (digital, no magnet) · already emailed to the customer', 'Só o arquivo do design (digital, sem ímã) · já foi por e-mail para o cliente')
            : T('Design studio · ' + R.num(it.size) + ' magnets', 'Estúdio de designs · ' + R.num(it.size) + ' ímãs') + (it.file ? T(' · the digital file went free by email', ' · o arquivo digital foi de brinde por e-mail') : '');
        }
        if (it.waiting) pd = '⏳ ' + T('Waiting for the customer to pick the design and write the words (TikTok) · ' + R.num(it.size) + ' magnets', 'Esperando o cliente escolher o design e escrever os textos (TikTok) · ' + R.num(it.size) + ' ímãs');
        return '<li>' + (styleImg && it.style !== 'qr' ? '<span class="thumb"><img src="' + styleImg + '" alt="" width="56" height="56" style="width:100%;height:100%;object-fit:cover;border-radius:inherit"></span>' : thumb(it)) +
          '<div><h3>' + esc(it.title || it.id) + '</h3><p class="d">' + pd + '</p>' + qrBox + dzBox + '</div>' +
          '<div class="p"><b>' + qty + ' × ' + money(it.price) + '</b><span>' + money(R.itemPrice(it)) + '</span></div></li>';
      }
      return '<li>' + thumb(it) + '<div><h3>' + esc(it.title || 'Custom order') + '</h3><p class="d">Custom quote</p></div><div class="p"><b>' + money(R.itemPrice(it)) + '</b></div></li>';
    }).join('');
    var rows = [['Subtotal', money(p.subtotal)]];
    if (R.num(pr.bundleDiscount)) rows.push(['Bundle discount (3 for $12)', '−' + money(pr.bundleDiscount)]);
    if (R.num(pr.volumeDiscount)) rows.push(['Volume discount' + (pr.volumePct ? ' (' + pr.volumePct + '%)' : ''), '−' + money(pr.volumeDiscount)]);
    if (pr.sale && R.num(pr.sale.amount)) rows.push([esc(pr.sale.name || 'Sale') + ' (' + (pr.sale.kind === 'free' ? pr.sale.free + ' free' : pr.sale.pct + '%') + ')', '−' + money(pr.sale.amount)]);
    if (pr.promo && R.num(pr.promo.amount)) rows.push(['Code ' + (pr.promo.code || ''), '−' + money(pr.promo.amount)]);
    rows.push(['Shipping', p.shipping ? money(p.shipping) : 'Free']);
    if (p.tax) rows.push(['Sales tax' + (p.taxState ? ' (' + esc(p.taxState) + ')' : '') + ' <span class="muted small">· ' + (R.marketOf(o) ? 'paid to the state by ' + R.marketOf(o) : 'owed to the state') + '</span>', money(p.tax)]);
    var refunded = R.refundedTotal(o);
    return '<section class="card"><div class="card-head"><h2>Items</h2><span class="sub">' + h.plural(R.magnetsOf(o), 'magnet') + '</span></div>' +
      '<p class="small" id="photos-status" hidden></p><ul class="items">' + lis + '</ul>' +
      '<table class="totals">' + rows.map(function (r) { return '<tr><td>' + (/^Sales tax/.test(r[0]) ? r[0] : esc(r[0])) + '</td><td>' + r[1] + '</td></tr>'; }).join('') +
      '<tr class="total"><td>Total paid</td><td>' + money(p.total) + '</td></tr>' +
      (refunded ? '<tr class="ref"><td>Refunded</td><td>−' + money(refunded) + '</td></tr><tr><td><b>Net</b></td><td><b>' + money(p.total - refunded) + '</b></td></tr>' : '') + '</table></section>';
  }
  /* the print-ready PDFs the server makes when the order is paid (functions/printsheet.js): the magnets, 9 per sheet
     (glossy paper), and the packing slip (plain paper) */
  function printableMagnets(o) {
    return (o.items || []).reduce(function (n, it) {
      var qty = it.qty == null ? 1 : R.num(it.qty);
      if (it.kind === 'design') return n + Math.max(1, qty);
      if (it.kind === 'photos') return n + (R.num(it.packSize) * Math.max(1, qty) || (it.photos || []).length);
      if (studioItem(it)) return n + R.num(it.size) * Math.max(1, qty);
      return n;
    }, 0);
  }
  /* a design made in the studio (Personalize, business, Faith...): printed from its print file, so it gets a border too */
  function studioItem(it) {
    return !!(it && it.kind === 'package' && !it.digital && (typeof it.printFace === 'string' || (it.design && it.design.slug)));
  }
  function sheetStatus(o) {
    var ps = o.printSheet;
    if (!ps) return '<span class="small muted">Not made yet: the button makes it (about a minute for big orders).</span>';
    if (!ps.path && !ps.slipPath) return '<span class="small neg">Could not be made automatically' + (ps.error ? ': ' + esc(ps.error) : '') + '. Tap the button to try again, or use the ZIP under More.</span>';
    if (ps.stale === 'extras') return '<span class="small muted">The extra magnets changed: tapping a button makes the sheets again with them.</span>';
    if (ps.stale === 'gifts') return '<span class="small muted">' + esc(T('The gift magnet changed: tapping a button makes the sheets again with it.', 'O ímã de presente mudou: ao tocar no botão, a folha sai de novo com ele.')) + '</span>';
    if (ps.stale === 'framing') return '<span class="small muted">A photo’s framing changed: tapping a button makes the sheets again.</span>';
    if (ps.v !== 7) return '<span class="small muted">Made with an older layout. Tapping a button makes the new one (white border around each picture).</span>';
    var w = Array.isArray(ps.warnings) ? ps.warnings.length : 0;
    return '<span class="small muted">Made ' + esc(h.ago(ps.at)) + ' · ' + h.plural(R.num(ps.sheets), 'sheet') + ' of ' + (R.num(ps.perPage) || 9) +
      '</span>' + (ps.image ? '<span class="small muted"> · pictures ' + Number(ps.image).toFixed(2) + ' in</span>' : '') +
      (ps.visible ? '<span class="small muted"> · photo front ' + Number(ps.visible).toFixed(2) + ' in</span>' : '') +
      (ps.enhance === false ? '<span class="small muted"> · photos as uploaded</span>' : ps.enhance ? '<span class="small muted"> · photos touched up</span>' : '') +
      (w ? '<span class="small neg"> · ' + h.plural(w, 'thing') + ' to check on the “Before you print” page</span>' : '');
  }
  function printCard(o) {
    var mags = R.magnetsOf(o), tiles = printableMagnets(o), sheets = Math.ceil(tiles / R.perSheet(S.settings && S.settings.printCutIn)), hasPhotos = photoItems(o).length > 0;
    var designs = designArgs(o).length, special = (o.items || []).filter(function (it) { return it.kind === 'package' || it.kind === 'custom'; });
    var pc = function (kinds) { return (o.items || []).reduce(function (n, it) { return n + (it && it.kind === 'paper' && kinds.indexOf(it.type) >= 0 ? Math.max(1, R.num(it.qty) || 1) * (it.set ? it.set.length : it.count || 1) : 0); }, 0); };
    var rounds = (o.items || []).reduce(function (n, it) { return n + (it && it.kind === 'paper' ? Math.max(1, R.num(it.qty) || 1) * (Array.isArray(it.sizes) ? it.sizes.filter(function (z) { return z === 2.5; }).length : it.type === 'sticker-round' ? (it.set ? it.set.length : it.count || 1) : 0) : 0); }, 0);
    var marks = pc(['bookmark']), sticks = pc(['sticker', 'sticker-big', 'sticker-xl', 'sticker-round', 'sticker-wide']) - rounds, cards = pc(['card']), paper = marks + sticks + rounds + cards;
    var cmd = printCommand(o);
    var steps = [];
    if (marks) steps.push(T('<b>Bookmarks PDF</b> (' + marks + ') on card stock: paper type <b>Matte Photo Paper</b>, <b>100%</b>. Both sides by hand: <b>Pages From 1 to 1</b>, wait 5 minutes, turn the sheet like a book page (blank side facing you, the same top edge going in first), then <b>From 2 to 2</b>; the next sheet is 3 and 4. Let the ink dry a day, cut on the marks, laminate (matte side on the back) and trim with a 3 mm border.',
      '<b>PDF dos marca-páginas</b> (' + marks + ') no papel duro: <b>Matte Photo Paper</b>, <b>100%</b>. Frente e verso à mão: em <b>Pages</b>, <b>From 1 to 1</b>; espere 5 minutos, vire a folha como página de livro (o lado branco virado para você, a mesma ponta entrando primeiro) e imprima <b>From 2 to 2</b>. A folha seguinte é 3 e 4. Deixe a tinta secar um dia, corte nas marcas, plastifique (lado fosco no verso) e apare deixando 3 mm de borda.'));
    if (sticks) steps.push(T('<b>Stickers PDF</b> (' + sticks + ') on the sticker paper: 2-Sided off, <b>100%</b>. Cut straight on the marks.', '<b>PDF dos adesivos</b> (' + sticks + ') no papel adesivo: 2-Sided desligado, <b>100%</b>. Corte reto nas marcas.'));
    if (rounds) steps.push(T('<b>Round stickers PDF</b> (' + rounds + ', 9 a sheet) on the 2.5 in round sheet (Premium Label Supply, 9 per sheet): one sheet at a time, 2-Sided off, <b>100%</b>, never “Fit to page”. They come cut: only part the sheet with scissors, leaving the backing on, and send them like that.', '<b>PDF dos adesivos redondos</b> (' + rounds + ', 9 por folha) na folha redonda de 2,5 pol. (Premium Label Supply, 9 por folha): uma folha por vez, 2-Sided desligado, <b>100%</b>, nunca “Fit to page”. Eles já vêm cortados: só separe a folha com a tesoura, deixando o papel de trás, e mande assim.'));
    if (cards) steps.push(T('<b>Cards PDF</b> (' + cards + ', one a sheet) on card stock: <b>Matte Photo Paper</b>, <b>100%</b>. Both sides by hand: <b>Pages From 1 to 1</b>, wait 5 minutes, turn the sheet like a book page (blank side facing you, the same top edge going in first), then <b>From 2 to 2</b>; the next sheet is 3 and 4. Let the ink dry a day, cut on the marks (10 × 7 in), fold on the dotted line, add a white envelope.', '<b>PDF dos cartões</b> (' + cards + ', um por folha) no papel duro: <b>Matte Photo Paper</b>, <b>100%</b>. Frente e verso à mão: em <b>Pages</b>, <b>From 1 to 1</b>; espere 5 minutos, vire a folha como página de livro (o lado branco virado para você, a mesma ponta entrando primeiro) e imprima <b>From 2 to 2</b>. A folha seguinte é 3 e 4. Deixe a tinta secar um dia, corte nas marcas (10 × 7 pol.), dobre na linha pontilhada e junte um envelope branco.'));
    steps.push('<b>Magnets PDF</b> on glossy photo paper, US Letter. In the printer app pick the paper type <b>Glossy photo paper</b>, quality <b>Best</b>, size <b>100% / “Actual size”</b> (never “Fit to page”), no borderless. ' +
      'Each picture has white paper around it for the edge: centre the picture in the punch.' +
      (tiles ? ' ' + h.plural(tiles, 'magnet') + ' on ' + h.plural(sheets, 'sheet') + '.' : ' Nothing to print from this order: the artwork is made by hand.'));
    if (special.length) steps.push('<b>Design the custom artwork.</b> ' + special.map(function (it) { return esc(it.title || 'Custom order'); }).join(', ') +
      ' — made from the details the customer emails you. Print it with the Terminal tool under More (<code>--copies</code> prints one artwork per magnet).');
    steps.push('<b>Pack it.</b> In the printed kraft envelope: every magnet on the sheet (the gift magnets too), a business card and a thank-you card; close it with the round sticker and put it in the bubble mailer (<a href="#testprint">Test print › Package extras</a>). No need to print a receipt: the customer already has it by email.');
    if (o.giftMessage) steps.push('<b>Gift message.</b> Write it on the back of the thank-you card: <i translate="no">“' + esc(o.giftMessage) + '”</i>. Or print the packing slip, it has the message.');
    var more = '<details class="panel" id="print-more"><summary>More: the photos as a ZIP and the Terminal tool</summary><div class="stack">' +
      '<p class="small muted">The old way, if the PDF ever fails or you want to edit a photo first.</p>' +
      (hasPhotos ? '<p class="small"><button class="btn btn-ghost btn-sm" data-act="zipPhotos">' + icon('download') + 'Download the photos (.zip)</button> ' +
        '<span class="muted">Every photo plus <code>' + esc(folderOf(o)) + '.json</code>, the frame and caption for each magnet. Unzip it in <b>Downloads</b>.</span></p>' : '') +
      '<p class="small">Then, in Terminal, in the <b>little-hive-house</b> folder:</p><code class="code">' + esc(cmd) +
      '<button class="icon-btn" type="button" data-act="copy" data-copy="' + esc(cmd.replace(/ \\\n {2}/g, ' ')) + '" aria-label="Copy command">' + icon('copy') + '</button></code>' +
      '<span class="small muted">It saves <b>' + esc(folderOf(o)) + '.pdf</b> on your Desktop.' + (!hasPhotos && !designs ? ' Change <code>--copies</code> if the order mixes designs.' : '') + '</span></div></details>';
    /* other orders waiting: together they use less paper (31 Dec 2026) */
    var A = window.LHHAdmin, mates = A.toPrint ? A.toPrint().filter(function (x) { return x.id !== o.id; }) : [], together = '';
    if (mates.length && (tiles || paper) && ['paid', 'in_production', 'partially_refunded'].indexOf(o.status) >= 0) {
      var tx = A.printPieces(mates.concat([o]));
      together = '<div class="print-with" translate="no"><p><b>' + (mates.length === 1 ? T('1 more order is waiting', 'Tem mais 1 pedido esperando') : T(mates.length + ' more orders are waiting', 'Tem mais ' + mates.length + ' pedidos esperando')) + '</b><span class="small muted">' + T('Together: ', 'Juntos: ') + esc(tx.text) + '</span></p>' +
        '<button class="btn btn-honey" type="button" data-act="printWith" data-order="' + esc(o.id) + '">' + icon('print') + T('Print together', 'Imprimir junto') + '</button></div>';
    }
    return '<section class="card tint"><div class="card-head"><div><h2>Print this order</h2><p class="sub">' + h.plural(mags, 'magnet') + (tiles !== mags ? ' · ' + tiles + ' on the sheets' : '') + '</p></div>' +
      '<button class="btn btn-ghost btn-sm" data-act="slip">' + icon('print') + 'Packing slip</button></div>' +
      together + '<div class="row wrap" style="gap:10px;margin-bottom:8px">' +
      (tiles ? '<button class="btn ' + (together ? 'btn-ghost' : 'btn-honey') + '" data-act="printSheet" data-which="sheet">' + icon('print') + 'Magnets PDF (glossy)</button>' : '') +
      [[marks, 'bookmark', T('Bookmarks PDF', 'PDF dos marca-páginas')], [sticks, 'sticker', T('Stickers PDF', 'PDF dos adesivos')], [rounds, 'round', T('Round stickers PDF', 'PDF dos redondos')], [cards, 'card', T('Cards PDF', 'PDF dos cartões')]].map(function (x) {
        return x[0] ? '<button class="btn ' + (together ? 'btn-ghost' : 'btn-honey') + '" data-act="printSheet" data-which="paper" data-paper="' + x[1] + '">' + icon('print') + esc(x[2]) + '</button>' : ''; }).join('') +
      '<button class="btn ' + (tiles || paper ? 'btn-ghost' : 'btn-honey') + '" data-act="printSheet" data-which="slip">' + icon('print') + 'Packing slip PDF</button>' +
      '<button class="btn btn-ghost btn-sm" data-act="printSheet" data-rebuild="1" title="Make the PDFs again from the photos and designs">' + icon('refresh') + 'Rebuild</button>' +
      (o.status !== 'pending' ? '<button class="btn btn-ghost btn-sm" data-act="printPlus" data-order="' + esc(o.id) + '" title="Put other designs or logo magnets on this order’s sheets">' + icon('plus') + 'Add magnets to the sheet</button>' : '') +
      (o.status !== 'pending' && photoItems(o).length ? '<button class="btn btn-ghost btn-sm" data-act="reprint" title="A PDF with only the photos you pick, to make them again">' + icon('refresh') + 'Print photos again</button>' : '') + '</div>' +
      '<p class="sheet-status" id="sheet-status" style="margin:0 0 14px">' + sheetStatus(o) + '</p>' + giftsPanel(o) + extrasPanel(o) + (tiles ? bordersPanel(o) : '') +
      '<ol class="steps-n">' + steps.map(function (s) { return '<li><div>' + s + '</div></li>'; }).join('') + '</ol>' + more + '</section>';
  }
  /* Opens the PDF in a new tab. The tab is opened right away (synchronously, in the tap) so iPhone Safari doesn't block it,
     then pointed at the signed link when the server answers. */
  /* "Extra magnets on the sheet" (2 Dec 2026): the shop designs put on this order's sheets as gifts, for printing only.
     Each one can be made more, fewer, removed or given its own border colour; every change is saved straight away. */
  function savedExtras(o) {
    return (Array.isArray(o.printExtras) ? o.printExtras : []).filter(function (x) { return x && x.id; })
      .map(function (x) { return { id: x.id, title: String(x.title || x.id), coll: String(x.coll || ''), qty: Math.max(1, R.num(x.qty) || 1), border: x.border === 'auto' ? 'auto' : h.normColour(x.border) }; });
  }
  /* the gift magnets (5 Dec 2026, functions/gifts.js): chosen when the sheet is first made, printed after the
     order's magnets; a customer who comes back gets designs they haven't had */
  function giftsPanel(o) {
    var list = (Array.isArray(o.printGifts) ? o.printGifts : []).filter(function (g) { return g && g.id; });
    if (!list.length) {
      // not chosen yet: the server chooses now, so the owner sees it (and can change it) before printing (29 Dec 2026)
      if (Array.isArray(o.printGifts) || ['paid', 'in_production'].indexOf(o.status) < 0) return '';
      setTimeout(function () { giftLook(o); }, 0);
      return '<div id="gift-panel" hidden></div>';
    }
    return '<div class="panel ex-panel" id="gift-panel"><div class="ex-head"><b>Gift magnets</b> <span class="small muted">' + h.plural(list.length, 'magnet') + ' · at the end of the sheet, only on the print sheets</span></div>' +
      list.map(function (g, i) {
        return '<div class="ex-item"><div class="pb-row"><img src="../assets/art/' + esc(g.id) + '.webp" alt="" width="44" height="44" loading="lazy">' +
          '<span class="pb-name"><b>' + esc(String(g.title || g.id)) + '</b><span class="tiny muted">Gift</span></span>' +
          '<button type="button" class="btn btn-ghost btn-sm" data-act="giftSwap" data-i="' + i + '">' + esc(T('Choose another', 'Escolher outro')) + '</button></div></div>';
      }).join('') + '</div>';
  }
  var giftUsed = {}, giftAsked = {};
  function giftLook(o) {
    if (giftAsked[o.id]) return;
    giftAsked[o.id] = 1;
    h.call('adminGiftSwap', { orderId: o.id, look: true }).then(function (res) {
      o.printGifts = res.printGifts || [];
      if (!current || current.id !== o.id) return;
      current.printGifts = o.printGifts;
      var p = document.getElementById('gift-panel'); if (p) p.outerHTML = giftsPanel(current);
    }).catch(function () { delete giftAsked[o.id]; /* the sheet chooses it later, as before */ });
  }
  /* "Swap" (6 Dec 2026): pick another of the 100 gift designs for that spot; the sheet is made again */
  var giftList = null;
  function giftDesigns() {
    if (giftList) return Promise.resolve(giftList);
    return fetch('gift-designs.json?v=1').then(function (r) { if (!r.ok) throw new Error('list'); return r.json(); })
      .then(function (l) { giftList = l; return l; });
  }
  var giftPick = '';
  document.addEventListener('change', function (ev) {
    var t = ev.target;
    if (t && t.name === 'giftpick') giftPick = t.value;
  });
  ACT.giftSwap = function (b) {
    var o = current; if (!o) return;
    var i = Number(b.getAttribute('data-i')), list = (o.printGifts || []).slice();
    if (!list[i]) return;
    var taken = {};
    list.forEach(function (g, k) { if (g && k !== i) taken[g.id] = 1; });
    h.busy(b, true, T('Opening…', 'Abrindo…'));
    Promise.all([giftDesigns(), h.call('adminGiftSwap', { orderId: o.id, look: true }).then(function (r) { giftUsed = r.used || {}; }).catch(function () { giftUsed = {}; })]).then(function (r) {
      h.busy(b, false);
      giftPick = '';
      var times = function (d) { return giftUsed['_gift/' + d.slug] || 0; };
      // the ones that never went out come first
      var all = r[0].slice().sort(function (x, y) { return times(x) - times(y); });
      var grid = '<p class="small muted">' + esc(T('Tap the one you want instead of “' + list[i].title + '”.', 'Toque no que você quer no lugar de “' + list[i].title + '”.')) + '</p>' +
        '<div class="gift-grid">' + all.filter(function (d) { return !taken['_gift/' + d.slug] && '_gift/' + d.slug !== list[i].id; }).map(function (d) {
          return '<label class="gift-opt" title="' + esc(d.title) + '"><input type="radio" name="giftpick" value="' + esc(d.slug) + '">' +
            '<img src="../assets/art/_gift/' + esc(d.slug) + '.webp" alt="' + esc(d.title) + '" width="96" height="96" loading="lazy">' +
            (times(d) ? '<span class="gift-used">' + esc(T('Sent ', 'Já saiu ') + times(d) + '×') + '</span>' : '') + '</label>';
        }).join('') + '</div>';
      return h.dialog({ title: T('Choose the gift magnet', 'Escolher o ímã de presente'), html: grid, ok: T('Use this one', 'Usar este'), cancel: T('Cancel', 'Cancelar') });
    }).then(function (ok) {
      if (!ok || !giftPick) return;
      return h.call('adminGiftSwap', { orderId: o.id, index: i, slug: giftPick }).then(function (res) {
        o.printGifts = res.printGifts;
        if (o.printSheet) { o.printSheet.v = 0; o.printSheet.stale = 'gifts'; }
        var p = document.getElementById('gift-panel'); if (p) p.outerHTML = giftsPanel(o);
        var st = document.getElementById('sheet-status'); if (st) st.innerHTML = sheetStatus(o);
        h.toast(T('Swapped. The sheet will be made again with it.', 'Trocado. A folha vai sair de novo com ele.'));
      });
    }).catch(function (e) { h.busy(b, false); h.toast(h.friendlyError(e), true); });
  };
  function extrasPanel(o) {
    var list = savedExtras(o);
    if (!list.length) return '';
    var n = list.reduce(function (a, x) { return a + x.qty; }, 0);
    return '<div class="panel ex-panel" id="ex-panel"><div class="ex-head"><b>Extra magnets on the sheet</b> <span class="small muted">' + h.plural(n, 'magnet') + ' · only on the print sheets</span></div>' +
      list.map(function (x, i) {
        return '<div class="ex-item"><div class="pb-row"><img src="../assets/art/' + esc(x.id) + '.webp" alt="" width="44" height="44" loading="lazy">' +
          '<span class="pb-name"><b>' + esc(x.title) + '</b><span class="tiny muted">' + esc(x.coll) + '</span></span>' +
          '<span class="stepper"><button type="button" class="btn btn-ghost btn-sm" data-act="exQty" data-i="' + i + '" data-d="-1" aria-label="One less">−</button><output>' + x.qty + '</output>' +
          '<button type="button" class="btn btn-ghost btn-sm" data-act="exQty" data-i="' + i + '" data-d="1" aria-label="One more">+</button></span>' +
          '<button type="button" class="icon-btn" data-act="exDel" data-i="' + i + '" aria-label="Remove" title="Remove">' + icon('trash') + '</button></div>' +
          '<div class="pb-border"><span class="tiny muted">Border colour</span>' + h.borderPicker(x.border || '', { def: 'Same as the order', small: true, attrs: ' data-exb="' + i + '"' }) + '</div></div>';
      }).join('') + '</div>';
  }
  /* saves go one at a time, newest last (2 Dec 2026: two quick taps could arrive out of order and the older list won) */
  var exTimer = 0, exPending = null, exBusy = null;
  function flushExtras() {
    clearTimeout(exTimer);
    if (exBusy) return exBusy.then(flushExtras);
    if (!exPending) return Promise.resolve();
    var job = exPending; exPending = null;
    exBusy = h.call('adminPrintExtras', { orderId: job.o.id, seq: job.seq, extras: job.list.map(function (x) { return x.border ? { id: x.id, qty: x.qty, border: x.border } : { id: x.id, qty: x.qty }; }) })
      .then(function () { if (!exPending) h.toast(T('Saved', 'Salvo')); })
      .catch(function (e) { h.toast(h.friendlyError(e), true); return h.refreshOrder(job.o.id).then(rerender); })
      .then(function () { exBusy = null; });
    return exBusy.then(flushExtras);
  }
  function saveExtras(o, list, redraw) {
    o.printExtras = list;
    if (o.printSheet) { o.printSheet.v = 0; o.printSheet.stale = 'extras'; }
    var st = document.getElementById('sheet-status');
    if (st) st.innerHTML = sheetStatus(o);
    if (redraw) { var p = document.getElementById('ex-panel'); if (p) p.outerHTML = extrasPanel(o) || ''; }
    exPending = { o: o, list: list.slice(), seq: Date.now() };
    clearTimeout(exTimer);
    exTimer = setTimeout(flushExtras, 400);
  }
  ACT.exQty = function (b) {
    var o = current; if (!o) return;
    var list = savedExtras(o), x = list[Number(b.getAttribute('data-i'))];
    if (!x) return;
    x.qty = Math.min(90, x.qty + Number(b.getAttribute('data-d')));
    if (x.qty < 1) list.splice(list.indexOf(x), 1);
    saveExtras(o, list, true);
  };
  ACT.exDel = function (b) {
    var o = current; if (!o) return;
    var list = savedExtras(o);
    list.splice(Number(b.getAttribute('data-i')), 1);
    saveExtras(o, list, true);
  };
  document.addEventListener('bpick', function (ev) {
    var box = ev.target && ev.target.closest && ev.target.closest('[data-exb]'), o = current;
    if (!box || !o) return;
    var list = savedExtras(o), x = list[Number(box.getAttribute('data-exb'))];
    if (!x) return;
    x.border = ev.detail || '';
    saveExtras(o, list, false);
  });
  /* "Print photos again" (2 Dec 2026): pick some of the customer's photos and get a PDF with only those, once each,
     with one border colour (black to start). The order's own sheets and its extra magnets are not touched. */
  ACT.reprint = function (btn) {
    var o = current; if (!o) return;
    var all = [], gi = 0;
    (o.items || []).forEach(function (it, i) {
      if (!it || it.kind !== 'photos') return;
      (it.photos || []).forEach(function (p, j) { if (p && p.path) all.push({ key: i + ':' + j, p: p, gi: gi }); gi++; });
    });
    var pick = {};
    h.dialog({ title: 'Print photos again', ok: 'Make the PDF', html:
      '<p class="small muted">Tap the photos to make again. Each one comes out once.</p>' +
      '<div class="rp-grid" id="rp-grid">' + all.map(function (x, n) {
        return '<button type="button" class="rp-ph" data-k="' + esc(x.key) + '" aria-pressed="false"><span class="rp-n">' + (n + 1) + '</span><span class="rp-ok">' + icon('check') + '</span></button>';
      }).join('') + '</div>' +
      '<p class="small"><b id="rp-count">0 photos</b></p>' +
      '<div class="pb-border" style="padding-left:0;border:0"><span class="tiny muted">Border colour</span>' + h.borderPicker('#000000', { small: true, id: 'rp-border' }) + '</div>' })
      .then(function (ok) {
        var keys = Object.keys(pick).filter(function (k) { return pick[k]; });
        if (!ok) return;
        if (!keys.length) { h.toast('Pick at least one photo.', true); return; }
        var border = h.bpickValue(document.getElementById('rp-border')) || '#000000';
        h.busy(btn, true, 'Making the PDF…');
        h.call('adminPrintBatch', { orderIds: [o.id], reprint: { photos: keys, border: border } }).then(function (res) {
          h.busy(btn, false);
          var a = function (url, label) { return url ? '<a class="btn btn-honey" href="' + esc(url) + '" target="_blank" rel="noopener">' + icon('external') + label + '</a>' : ''; };
          h.dialog({ title: 'PDF ready', ok: false, cancel: 'Close', html: '<p class="small muted">' + h.plural(R.num(res.tiles), 'magnet') + ' · ' + h.plural(R.num(res.sheets), 'sheet') + '. The link works for about an hour.</p><p class="row">' + a(res.url, 'Magnets PDF') + '</p>' });
        }).catch(function (e) { h.busy(btn, false); h.toast('Couldn’t make the PDF: ' + h.friendlyError(e), true); });
      });
    var d = document.querySelector('dialog.modal:last-of-type');
    if (!d) return;
    var grid = d.querySelector('#rp-grid'), count = d.querySelector('#rp-count');
    grid.addEventListener('click', function (ev) {
      var b = ev.target.closest('.rp-ph'); if (!b) return;
      var k = b.getAttribute('data-k'); pick[k] = !pick[k];
      b.setAttribute('aria-pressed', pick[k] ? 'true' : 'false');
      var n = Object.keys(pick).filter(function (x) { return pick[x]; }).length;
      count.textContent = h.plural(n, 'photo');
    });
    getUrls(o).then(function (u) {
      all.forEach(function (x) {
        var b = grid.querySelector('[data-k="' + x.key + '"]'), src = thumbFor(u, x.p, x.gi);
        if (b && src) b.style.backgroundImage = 'url("' + src.replace(/"/g, '%22') + '")';
      });
    }).catch(function () { /* the numbers stay */ });
  };
  /* the border around each picture on the magnets PDF (functions/printsheet.js): one for all, and/or one per item */
  function bordersPanel(o) {
    var pb = o.printBorders || {}, items = pb.items || {}, per = pb.photos || {}, set = Object.keys(items).length + Object.keys(per).length, pack = -1;
    var rows = (o.items || []).map(function (it, i) {
      if (!it || (it.kind !== 'design' && it.kind !== 'photos' && !studioItem(it))) return '';
      var name = it.kind === 'photos' ? 'Photo magnets, ' + (it.packSize || (it.photos || []).length) + '-pack' : (it.title || it.id || 'Design') + (it.kind === 'package' && R.num(it.size) > 1 ? ' (' + R.num(it.size) + ' magnets)' : '');
      var row = '<div class="tp-item"><div class="small"><b>' + esc(name) + '</b>' + (it.qty > 1 ? ' ×' + esc(it.qty) : '') + '</div>' +
        h.borderPicker(items[i] || '', { def: it.kind === 'photos' ? 'Photo default (Settings)' : 'Same as above', small: true, attrs: ' data-item="' + i + '"' }) + '</div>';
      if (it.kind !== 'photos' || !Array.isArray(it.photos) || !it.photos.length) return row;
      pack += 1;
      // a colour for each photo magnet (16 Nov 2026)
      var mine = it.photos.filter(function (p, j) { return per[i + ':' + j]; }).length;
      return row + '<div class="bp-photos"><p class="small muted" style="margin:6px 0 2px">Each photo' + (mine ? ' (' + mine + ' changed)' : '') + ':</p>' + it.photos.map(function (p, j) {
        var k = i + ':' + j, c = per[k] || '';
        return '<div class="bp-photo"><span class="bp-thumb" data-pack="' + pack + '" data-j="' + j + '"><span class="n">' + (j + 1) + '</span></span>' +
          h.borderPicker(c, { def: 'Same as the pack', small: true, attrs: ' data-photo="' + k + '"' }) + '</div>';
      }).join('') + '</div>';
    }).join('');
    return '<details class="panel" id="border-panel"' + (pb.all || set ? ' open' : '') + '><summary>Border colours' + (pb.all || set ? ' (changed for this order)' : '') + '</summary><div class="stack">' +
      '<div class="field"><span>All the magnets in this order</span>' + h.borderPicker(pb.all || '', { def: 'Settings default', id: 'ord-border-all' }) + '</div>' +
      '<p class="small muted" style="margin:0">Or a different one for some items:</p>' + rows +
      '<div class="row end"><button class="btn btn-honey" data-act="printSheet" data-which="sheet" data-borders="1">' + icon('print') + 'Make the magnets PDF with these borders</button></div></div></details>';
  }
  /* the border each photo will get, shown around its little picture in "Border colours" */
  function paintThumbs() {
    var all = h.bpickValue(document.getElementById('ord-border-all')), def = (S.settings && S.settings.printPhotoBorderColor) || '#000000';
    $$('#border-panel .bp-photo').forEach(function (row) {
      var t = row.querySelector('.bp-thumb'), own = h.bpickValue(row.querySelector('.bpick'));
      var item = row.parentNode.previousElementSibling && row.parentNode.previousElementSibling.querySelector('.bpick[data-item]');
      var c = own || h.bpickValue(item) || all || def;
      if (t) t.style.borderColor = c === 'auto' ? '#B9A88F' : c;
    });
  }
  document.addEventListener('bpick', function (e) { if (e.target && e.target.closest && e.target.closest('#border-panel')) paintThumbs(); });
  function collectBorders() {
    var items = {};
    Array.prototype.forEach.call(document.querySelectorAll('#border-panel .bpick[data-item]'), function (bp) { var v = h.bpickValue(bp); if (v) items[bp.getAttribute('data-item')] = v; });
    var photos = {};
    Array.prototype.forEach.call(document.querySelectorAll('#border-panel .bpick[data-photo]'), function (bp) { var v = h.bpickValue(bp); if (v) photos[bp.getAttribute('data-photo')] = v; });
    return { all: h.bpickValue(document.getElementById('ord-border-all')) || null, items: items, photos: photos };
  }
  ACT.printSheet = function (btn) {
    var o = current; if (!o) return;
    var borders = btn.getAttribute('data-borders') === '1' ? collectBorders() : null;
    var rebuild = btn.getAttribute('data-rebuild') === '1' || !!borders, which = btn.getAttribute('data-which') === 'paper' ? 'paper' : btn.getAttribute('data-which') === 'slip' || !printableMagnets(o) ? 'slip' : 'sheet';
    var openLink = function (url) { return '<a class="btn btn-honey" href="' + esc(url) + '" target="_blank" rel="noopener">' + icon('external') + 'Open the PDF</a>'; };
    var go = function (openTab) {
      var tab = null;
      if (openTab) {
        try { tab = window.open('about:blank', '_blank'); } catch (e) { tab = null; }
        if (tab && tab.document) { try { tab.document.title = 'Print sheet…'; tab.document.body.innerHTML = '<p style="font:16px -apple-system,system-ui,sans-serif;padding:24px">Getting the print sheet… this can take a minute for big orders.</p>'; } catch (e) { /* ignore */ } }
      }
      h.busy(btn, true, rebuild ? 'Rebuilding…' : 'Opening…');
      var args = { orderId: o.id, rebuild: rebuild, which: which };
      if (borders) args.borders = borders;
      if (which === 'paper') args.paper = btn.getAttribute('data-paper');
      // any extra-magnet change still being saved goes first, so the PDF has it
      flushExtras().then(function () { return h.call('adminPrintSheet', args); }).then(function (res) {
        h.busy(btn, false);
        if (!res || !res.url) throw new Error('No link came back.');
        if (tab && !tab.closed) tab.location.href = res.url;
        else h.dialog({ title: which === 'paper' ? T('Ready to print', 'Pronto para imprimir') : rebuild ? 'Print sheets made again' : which === 'slip' ? 'Packing slip ready' : 'Magnets ready', html: '<p class="small muted">' + (which === 'paper' ? T('Print at 100%, on the paper of the step below.', 'Imprima em 100%, no papel que está no passo a passo.') : rebuild ? 'The magnets PDF (' + h.plural(R.num(res.printSheet && res.printSheet.sheets), 'sheet') + ' of ' + (R.num(res.printSheet && res.printSheet.perPage) || 9) + ') and the packing slip are ready. Here is the magnets one.' : which === 'slip' ? 'Print it on plain paper.' : h.plural(R.num(res.printSheet && res.printSheet.sheets), 'sheet') + ' of ' + (R.num(res.printSheet && res.printSheet.perPage) || 9) + ' magnets. Print on glossy photo paper at 100%.') + ' The link works for about an hour.</p><p>' + openLink(res.url) + '</p>', ok: false, cancel: 'Close' });
        return h.refreshOrder(o.id).then(function () {
          var st = document.getElementById('sheet-status'), fresh = h.findOrder(o.id);
          if (st && fresh) { current = fresh; st.innerHTML = sheetStatus(fresh); }
          if (res.rebuilt) h.toast('Print sheet made: ' + h.plural(R.num(res.printSheet && res.printSheet.sheets), 'sheet'));
        });
      }).catch(function (e) {
        h.busy(btn, false);
        if (tab && !tab.closed) { try { tab.close(); } catch (x) { /* ignore */ } }
        h.toast('Couldn’t get the print sheet: ' + h.friendlyError(e), true);
      });
    };
    if (!rebuild || borders) return go(true);
    h.dialog({ title: 'Rebuild the print sheets?', html: '<p>Both PDFs are made again from the customer’s photos and the designs, with the punch size and photo touch-up in Settings › Printing (about a minute for big orders).</p>', ok: 'Rebuild' })
      .then(function (ok) { if (ok) go(false); });
  };
  function customerCard(o) {
    var lines = addressLines(o.shipping), ph = o.shipping && o.shipping.phone;
    var others = S.orders.filter(function (x) { return R.isSale(x) && R.customerKey(x) === R.customerKey(o); });
    var spent = others.reduce(function (a, x) { return a + R.pricing(x).total - R.refundedTotal(x); }, 0);
    var addr = lines.join('\n');
    return '<section class="card"><div class="card-head"><h2>Customer</h2>' + (others.length > 1 ? '<span class="badge">Repeat customer</span>' : '') + '</div>' +
      '<div class="sect"><b>' + esc(h.custName(o)) + '</b>' + (o.email ? '<br><a href="mailto:' + esc(o.email) + '">' + esc(o.email) + '</a>' : '') + (ph ? '<br><a href="tel:' + esc(ph) + '">' + esc(ph) + '</a>' : '') +
      '<p class="small muted" style="margin-top:6px"><a href="#orders?tab=all&q=' + encodeURIComponent(o.email || '') + '">' + h.plural(others.length, 'order') + '</a> · ' + money(spent) + ' spent' + (o.uid ? ' · has an account' : ' · guest checkout') + '</p></div>' +
      '<div class="sect"><div class="row between"><h3>Ship to</h3>' + (lines.length ? '<button class="btn btn-ghost btn-sm" data-act="copy" data-copy="' + esc(addr) + '">' + icon('copy') + 'Copy</button>' : '') + '</div>' +
      (o.source === 'amazon' ? (lines.length ? '<address class="addr">' + esc(addr) + '</address>' : '') + '<p class="small muted">The full address stays in Amazon: the label is bought there.</p>'
        : lines.length ? '<address class="addr">' + esc(addr) + '</address>' : '<p class="muted">No address yet (not paid).</p>') + '</div>' +
      (o.giftMessage ? '<div class="sect"><h3>Gift message</h3><p class="quote" translate="no">' + esc(o.giftMessage) + '</p></div>' : '') +
      (o.notes ? '<div class="sect"><h3>Note from the customer</h3><p class="quote" translate="no">' + esc(o.notes) + '</p></div>' : '') +
      (window.LHHAdsOrigin && o.source !== 'etsy' && o.source !== 'tiktok' && o.source !== 'amazon' && o.status !== 'pending' ? '<div class="sect"><h3>Where they came from</h3><p translate="no"><a href="#ads">' + esc(window.LHHAdsOrigin(o.ref)) + '</a></p></div>' : '') + '</section>';
  }
  function paymentCard(o) {
    if (o.source === 'tiktok') {   /* paid on TikTok Shop (functions/tiktok-orders.js): TikTok keeps the money and talks to the buyer */
      var pt = R.pricing(o), tk = o.tiktok || {};
      return '<section class="card"><div class="card-head"><h2>Payment</h2>' + (tk.url ? '<a class="btn btn-ghost btn-sm" href="' + esc(tk.url) + '" target="_blank" rel="noopener">TikTok ' + icon('external') + '</a>' : '') + '</div>' +
        '<dl class="kv"><dt>Paid on TikTok</dt><dd>' + money(pt.total) + '</dd><dt>TikTok order</dt><dd translate="no">' + esc(tk.orderId || '') + '</dd></dl>' +
        '<p class="small muted">Refunds, messages and returns for this order are done in TikTok Shop (Seller Center). The label comes from TikTok too.</p></section>';
    }
    if (o.source === 'amazon') {   /* paid on Amazon (functions/amazon-orders.js): Amazon keeps the money and talks to the buyer */
      var pa = R.pricing(o), az = o.amazon || {};
      return '<section class="card"><div class="card-head"><h2>Payment</h2>' + (az.url ? '<a class="btn btn-ghost btn-sm" href="' + esc(az.url) + '" target="_blank" rel="noopener">Amazon ' + icon('external') + '</a>' : '') + '</div>' +
        '<dl class="kv"><dt>Paid on Amazon</dt><dd>' + money(pa.total) + '</dd><dt>Amazon order</dt><dd translate="no">' + esc(az.orderId || '') + '</dd>' +
        (az.prime ? '<dt>Prime</dt><dd>Yes</dd>' : '') + '</dl>' +
        '<p class="small muted">Refunds, messages and returns for this order are done in Seller Central. The buyer’s name and address stay in Amazon.</p></section>';
    }
    if (o.source === 'etsy') {   /* paid on Etsy (functions/etsy-orders.js): Etsy keeps the money and talks to the buyer */
      var pe = R.pricing(o);
      return '<section class="card"><div class="card-head"><h2>Payment</h2>' + (o.etsy && o.etsy.url ? '<a class="btn btn-ghost btn-sm" href="' + esc(o.etsy.url) + '" target="_blank" rel="noopener">Etsy ' + icon('external') + '</a>' : '') + '</div>' +
        '<dl class="kv"><dt>Paid on Etsy</dt><dd>' + money(pe.total) + '</dd><dt>Etsy order</dt><dd translate="no">' + esc((o.etsy && o.etsy.receiptId) || '') + '</dd></dl>' +
        '<p class="small muted">Refunds, messages and reviews for this order are done in Etsy. When you ship it here, the tracking number goes to Etsy.</p></section>';
    }
    var p = R.pricing(o), fee = R.stripeFee(o, S.settings), refunded = R.refundedTotal(o), left = R.refundable(o);
    var st = o.stripe || {};
    var link = st.paymentIntent ? 'https://dashboard.stripe.com/payments/' + encodeURIComponent(st.paymentIntent) : '';
    var refunds = R.refundsOf(o);
    var html = '<section class="card"><div class="card-head"><h2>Payment</h2>' + (link ? '<a class="btn btn-ghost btn-sm" href="' + esc(link) + '" target="_blank" rel="noopener">Stripe ' + icon('external') + '</a>' : '') + '</div>' +
      '<dl class="kv">' + (held(o) ? '<dt>Held</dt><dd>' + money(p.total) + ' <span class="muted small">· not charged yet</span></dd>'
        : o.payment && (o.payment.state === 'released' || o.payment.state === 'expired') ? '<dt>Charged</dt><dd>$0.00 <span class="muted small">· ' + (o.payment.state === 'released' ? 'hold released' : 'hold ended') + '</span></dd>'
        : '<dt>Paid</dt><dd>' + money(p.total) + (R.toMs(o.paidAt) ? ' <span class="muted small">· ' + esc(h.fmtDT(o.payment && o.payment.capturedAt || o.paidAt)) + '</span>' : '') + '</dd>') +
      (o.status !== 'pending' && !(o.payment && /released|expired/.test(o.payment.state)) ? '<dt>Stripe fee</dt><dd>' + money(fee.amount) + (fee.estimated ? ' <span class="muted small">(estimate)</span>' : '') + '</dd>' : '') +
      (refunded ? '<dt>Refunded</dt><dd class="neg">−' + money(refunded) + '</dd>' : '') +
      (o.pricing && o.pricing.promo && o.pricing.promo.code ? '<dt>Code</dt><dd><span class="badge quiet">' + esc(o.pricing.promo.code) + '</span></dd>' : '') +
      (o.dispute || st.dispute ? '<dt>Dispute</dt><dd class="neg"><b>Customer opened a dispute.</b> Answer it in Stripe.</dd>' : '') + '</dl>';
    if (refunds.length) {
      html += '<div class="sect"><h3>Refunds</h3><ul class="notes">' + refunds.map(function (r) {
        return '<li><b class="neg">−' + money(r.amount) + '</b> · ' + esc(R.REASON_LABEL[r.reason] || r.reason) + (r.note ? '<br>' + esc(r.note) : '') +
          '<small>' + esc(h.fmtDT(r.at)) + (r.by ? ' · ' + esc(r.by) : '') + '</small></li>';
      }).join('') + '</ul></div>';
    }
    if (held(o)) {
      html += '<p class="small muted gap-top">' + esc(holdText(o)) + '</p><div class="row gap-top"><button class="btn btn-ghost btn-sm" data-act="capture">Charge now</button></div>';
    }
    if (left > 0 && R.isSale(o) && held(o)) {
      html += '<details class="panel" id="refund-panel"><summary>Cancel order…</summary><div><form class="stack" id="refund-form" novalidate>' +
        '<p class="small">Not charged yet: canceling releases the hold on their card, so they are never charged. They get an email.</p>' +
        '<input type="hidden" name="amount" value="' + left.toFixed(2) + '">' +
        '<label class="field"><span>Reason</span><select class="input" name="reason"><option value="">Choose a reason…</option>' +
        R.REASONS.map(function (r) { return '<option value="' + r[0] + '">' + esc(r[1]) + '</option>'; }).join('') + '</select></label>' +
        '<label class="field"><span>Note <span class="hint">(goes in their email)</span></span><textarea class="input" name="note" rows="2"></textarea></label>' +
        '<p class="err" id="refund-err" hidden></p>' +
        '<button class="btn btn-danger" type="submit">Review cancel</button></form></div></details>';
    } else if (left > 0 && R.isSale(o)) {
      html += '<details class="panel" id="refund-panel"><summary>Refund…</summary><div><form class="stack" id="refund-form" novalidate>' +
        '<div class="seg" role="group" aria-label="Refund type"><button type="button" aria-pressed="true" data-act="refundMode" data-mode="full">Full · ' + money(left) + '</button>' +
        '<button type="button" aria-pressed="false" data-act="refundMode" data-mode="partial">Partial</button></div>' +
        '<label class="field"><span>Amount</span><span class="input-money"><input class="input" name="amount" type="number" inputmode="decimal" min="0.01" step="0.01" max="' + left.toFixed(2) + '" value="' + left.toFixed(2) + '" readonly></span>' +
        '<span class="hint">Up to ' + money(left) + (refunded ? ' (' + money(refunded) + ' already refunded)' : '') + '</span></label>' +
        '<label class="field"><span>Reason</span><select class="input" name="reason"><option value="">Choose a reason…</option>' +
        R.REASONS.map(function (r) { return '<option value="' + r[0] + '">' + esc(r[1]) + '</option>'; }).join('') + '</select><span class="hint">Used in Reports to see what goes wrong most.</span></label>' +
        '<label class="field"><span>Note <span class="hint">(only you see this)</span></span><textarea class="input" name="note" rows="2" placeholder="e.g. 2 magnets arrived cracked, sent photos"></textarea></label>' +
        '<p class="err" id="refund-err" hidden></p>' +
        '<button class="btn btn-danger" type="submit">' + icon('refund') + 'Review refund</button></form></div></details>';
    }
    return html + '</section>';
  }
  function statusCard(o) {
    return '<section class="card"><details class="panel" style="border:0;margin:0;padding:0"><summary>Change status by hand</summary><div><form class="stack" id="status-form">' +
      '<p class="small muted">For fixing mistakes. It doesn’t move money or email anyone: use Ship, Mark delivered or Refund for that.</p>' +
      '<label class="field"><span>New status</span><select class="input" name="status">' + A.h.STATUSES.filter(function (s) { return s[0] !== o.status; }).map(function (s) {
        return '<option value="' + s[0] + '">' + esc(s[1]) + '</option>';
      }).join('') + '</select><span class="hint">Refunded / partly refunded come from the Refund button. To cancel a paid order, refund it first.</span></label>' +
      '<label class="field"><span>Why? <span class="hint">(saved in the timeline)</span></span><input class="input" name="note" placeholder="e.g. Customer picked it up in person"></label>' +
      '<button class="btn btn-ghost" type="submit">Update status</button></form></div></details></section>';
  }
  function emailWhen(v) {
    if (!v) return '';
    if (Array.isArray(v)) {
      if (!v.length) return '';
      var last = v[v.length - 1], t = last && typeof last === 'object' && last.at ? last.at : last;
      return 'Sent ' + (v.length > 1 ? v.length + ' times, last ' : '') + (R.toMs(t) ? h.fmtDT(t) : '');
    }
    if (v === true) return 'Sent';
    if (typeof v === 'object' && v.at) return 'Sent ' + h.fmtDT(v.at);
    return R.toMs(v) ? 'Sent ' + h.fmtDT(v) : 'Sent';
  }
  function emailsCard(o) {
    if (o.source === 'etsy' || o.source === 'tiktok' || o.source === 'amazon') return '';   /* Etsy, TikTok and Amazon email their buyers themselves */
    var e = o.emails || {}, st = R.stage(o);
    var allowed = { confirmation: R.isSale(o), shipped: R.wasShipped(o), outForDelivery: !!e.outForDelivery, delivered: st === 'delivered', refund: R.refundedTotal(o) > 0 };
    if (o.status === 'pending') {
      var plink = o.stripe && o.stripe.paymentLinkUrl;
      if (!plink || !o.email) return '';
      return '<section class="card"><div class="card-head"><h2>Emails to the customer</h2></div><ul class="emails"><li><button type="button" class="mail-row" data-act="mailPreview" data-kind="payment_link" data-label="Payment link"><b>Payment link <span class="mail-eye">' + icon('external') + '</span></b><small>Sent when you created the link</small></button>' +
        '<button class="btn btn-ghost btn-sm" data-act="resend" data-kind="payment_link" data-label="Payment link">Resend</button></li></ul></section>';
    }
    return '<section class="card"><div class="card-head"><h2>Emails to the customer</h2></div><ul class="emails">' + A.h.EMAIL_KINDS.map(function (k) {
      var when = emailWhen(e[k[0]]);
      return '<li><button type="button" class="mail-row" data-act="mailPreview" data-kind="' + k[1] + '" data-label="' + esc(k[2]) + '"><b>' + esc(k[2]) + ' <span class="mail-eye">' + icon('external') + '</span></b><small>' + esc(when || (allowed[k[0]] ? 'Not sent' : k[3])) + '</small></button>' +
        (allowed[k[0]] && o.email ? '<button class="btn btn-ghost btn-sm" data-act="resend" data-kind="' + k[1] + '" data-label="' + esc(k[2]) + '">Resend</button>' : '') + '</li>';
    }).join('') + '</ul><p class="tiny muted gap-top">Tap an email to see it as the customer does.</p></section>';
  }
  function notesCard(o) {
    var notes = (o.adminNotes || []).slice().sort(function (a, b) { return R.toMs(b.at) - R.toMs(a.at); });
    return '<section class="card"><div class="card-head"><h2>Notes</h2><span class="sub">Only you two see these</span></div>' +
      (notes.length ? '<ul class="notes">' + notes.map(function (n) { return '<li>' + esc(n.text) + '<small>' + esc(h.fmtDT(n.at)) + (n.by ? ' · ' + esc(n.by) : '') + '</small></li>'; }).join('') + '</ul>' : '') +
      '<form class="stack" id="note-form"><label class="field"><span class="sr">New note</span><textarea class="input" name="text" rows="2" placeholder="e.g. Reprinted photo 3, the first was too dark"></textarea></label>' +
      '<div class="row end"><button class="btn btn-ghost btn-sm" type="submit">Add note</button></div></form></section>';
  }
  function timelineCard(o) {
    var ev = (o.timeline || []).map(function (t) { return { at: R.toMs(t.at), text: t.text || A.h.STAGE_LABEL[t.status] || t.status, status: t.status }; });
    if (!ev.length) {
      if (R.toMs(o.createdAt)) ev.push({ at: R.toMs(o.createdAt), text: 'Checkout started' });
      if (R.toMs(o.paidAt)) ev.push({ at: R.toMs(o.paidAt), text: 'Paid ' + money(R.pricing(o).total) });
    }
    (o.adminNotes || []).forEach(function (n) { ev.push({ at: R.toMs(n.at), text: 'Note: ' + n.text, note: true }); });
    ev.sort(function (a, b) { return b.at - a.at; });
    return '<section class="card"><div class="card-head"><h2>Timeline</h2></div><ol class="timeline">' + ev.map(function (e) {
      return '<li' + (e.note ? ' class="note"' : '') + '>' + esc(e.text) + '<time>' + esc(h.fmtDT(e.at)) + '</time></li>';
    }).join('') + '</ol></section>';
  }

  /* test orders (free with a coupon, Stripe test mode, unpaid, or never charged) can be deleted: functions/admin.js deletable */
  function deletable(o) {
    var total = R.pricing(o).total, pay = o.payment || {};
    var test = /^cs_test_/.test((o.stripe && o.stripe.sessionId) || '') || (o.stripe && o.stripe.livemode === false);
    if (test) return true;
    if (pay.state === 'authorized') return false;
    if (total <= 0) return true;
    if (o.status === 'pending' && !R.toMs(o.paidAt)) return true;
    return pay.state === 'released' || pay.state === 'expired';
  }
  function deleteCard(o) {
    if (!deletable(o) || (o.status === 'canceled' && R.marketOf(o))) return '';
    return '<section class="card"><div class="card-head"><h2>Test order?</h2></div><p class="small muted">This order was never charged' +
      (R.pricing(o).total <= 0 ? ' (it was free)' : '') + ', so you can delete it. It disappears from orders and reports for good.</p>' +
      '<div class="row end gap-top"><button class="btn btn-danger btn-sm" data-act="deleteOrder">' + icon('trash') + 'Delete this order</button></div></section>';
  }
  ACT.deleteOrder = function (btn) {
    var o = current; if (!o) return;
    h.dialog({ title: 'Delete ' + h.orderNo(o) + '?', danger: true, ok: 'Delete',
      html: '<p>The order and its print files are removed for good. Use this only for tests.</p>' }).then(function (ok) {
      if (!ok) return;
      h.busy(btn, true, 'Deleting…');
      return h.call('adminDeleteOrder', { orderId: o.id, confirm: 'DELETE' }).then(function () {
        S.orders = S.orders.filter(function (x) { return x.id !== o.id; });
        h.toast(h.orderNo(o) + ' deleted.');
        location.hash = '#orders';
      });
    }).catch(function (e) { h.busy(btn, false); h.toast(h.friendlyError(e), true); });
  };

  /* ---------------------------------------------------------------- the view */
  A.VIEWS.order = function (r) {
    var o = h.findOrder(r.arg);
    if (!o) {
      current = null;
      if (r.arg && !A.VIEWS.order.tried) {
        A.VIEWS.order.tried = r.arg;
        h.refreshOrder(r.arg).then(function (x) { if (x) h.route(); else h.route(); }).catch(function () { h.route(); });
        return { title: 'Order', html: '<div class="loading"><span>Looking for that order…</span></div>' };
      }
      A.VIEWS.order.tried = null;
      return { title: 'Order not found', html: '<a class="back" href="#orders">' + icon('back') + 'Orders</a><div class="empty">' + icon('orders') + '<b>Order not found</b>It may have been removed, or the link is wrong.</div>' };
    }
    A.VIEWS.order.tried = null;
    current = o;
    bindFraming();
    var p = R.pricing(o), link = o.stripe && o.stripe.paymentIntent;
    var html = '<a class="back" href="#orders">' + icon('back') + 'Orders</a>' +
      '<div class="ohead"><h1>' + esc(h.orderNo(o)) + '</h1>' + h.chip(o) + '</div>' +
      '<div class="ometa"><span>' + (R.toMs(o.paidAt) ? 'Paid' : 'Started') + ' <b>' + esc(h.fmtDT(o.paidAt || o.createdAt)) + '</b></span><span>Total <b>' + money(p.total) + '</b></span>' +
      '<span><b>' + h.plural(R.magnetsOf(o), 'magnet') + '</b></span>' + (o.uid ? '' : '<span>Guest</span>') + '</div>' +
      '<div class="cols"><div>' + fulfilCard(o) + itemsCard(o) + (R.isSale(o) && R.stage(o) !== 'refunded' && R.stage(o) !== 'canceled' ? printCard(o) : '') + timelineCard(o) + '</div>' +
      '<div>' + customerCard(o) + paymentCard(o) + emailsCard(o) + notesCard(o) + statusCard(o) + deleteCard(o) + '</div></div>';
    return { title: h.orderNo(o), html: html, after: function () { bindOrder(o); fillPhotos(); fillDesigns(); needDesigns(o); } };
  };

  /* the designs live in sets loaded when needed (assets/designs/<set>.json): load the ones this order uses, then draw again */
  function needDesigns(o) {
    var D = window.LHHDesigner; if (!D || !D.need) return;
    var miss = (o.items || []).filter(function (it) { return it.design && it.design.slug && !D.get(it.design.slug); });
    if (!miss.length) return;
    Promise.all(miss.map(function (it) { return D.need(it.design.slug).catch(function () { return null; }); })).then(function (r) {
      if (r.some(Boolean) && current === o) h.route();
    });
  }

  function bindOrder(o) {
    var sf = document.getElementById('ship-form');
    if (sf) {
      sf.carrier.addEventListener('change', function () { document.getElementById('ship-url').hidden = sf.carrier.value !== 'other'; });
      sf.addEventListener('submit', function (ev) {
        ev.preventDefault();
        var err = document.getElementById('ship-err'), tracking = sf.tracking.value.trim(), url = sf.url.value.trim(), cost = sf.labelCost.value;
        err.hidden = true;
        if (!tracking && sf.carrier.value !== 'other') { err.textContent = 'Type the tracking number from the label.'; err.hidden = false; sf.tracking.focus(); return; }
        if (sf.carrier.value === 'other' && url && !/^https?:\/\//i.test(url)) { err.textContent = 'The tracking link should start with https://'; err.hidden = false; return; }
        if (cost === '' || isNaN(Number(cost)) || Number(cost) < 0) { err.textContent = 'Type what the label cost (0 if it was free).'; err.hidden = false; return; }
        var data = { orderId: o.id, carrier: sf.carrier.value, tracking: tracking, labelCost: Math.round(Number(cost) * 100) / 100 };
        if (sf.carrier.value === 'other') data.url = url;
        run(sf.querySelector('button[type=submit]'), 'adminShip', data, held(o) ? 'Card charged ' + money(R.pricing(o).total) + ' and marked shipped. The customer got the tracking email.' : 'Marked shipped. The customer got the tracking email.').catch(function () {});
      });
    }
    var rf = document.getElementById('refund-form');
    if (rf) {
      rf.addEventListener('submit', function (ev) {
        ev.preventDefault();
        var err = document.getElementById('refund-err'), left = R.refundable(o);
        var amount = Math.round(Number(rf.amount.value) * 100) / 100;
        err.hidden = true;
        if (!(amount > 0)) { err.textContent = 'Type how much to refund.'; err.hidden = false; return; }
        if (amount > left + 0.001) { err.textContent = 'That’s more than what’s left to refund (' + money(left) + ').'; err.hidden = false; return; }
        if (!rf.reason.value) { err.textContent = 'Pick a reason.'; err.hidden = false; rf.reason.focus(); return; }
        var full = Math.abs(amount - left) < 0.005;
        if (held(o)) {
          h.dialog({ title: 'Cancel this order?', danger: true, ok: 'Yes, cancel and release the hold',
            html: '<p>' + esc(h.orderNo(o)) + ' for <b>' + esc(h.custName(o)) + '</b>. Their card was never charged: the ' + money(amount) + ' hold is released and they get an email. This can’t be undone.</p>'
          }).then(function (ok) {
            if (!ok) return;
            run(rf.querySelector('button[type=submit]'), 'adminRefund', { orderId: o.id, amount: amount, reason: rf.reason.value, note: rf.note.value.trim() }, 'Order canceled. Nothing was charged; the customer was emailed.').catch(function () {});
          });
          return;
        }
        h.dialog({
          title: full ? 'Refund the whole order?' : 'Refund part of the order?', danger: true, ok: 'Yes, refund ' + money(amount),
          html: '<p class="big">' + money(amount) + '</p><p>to <b>' + esc(h.custName(o)) + '</b> (' + esc(o.email || '') + ') for ' + esc(h.orderNo(o)) + '. Reason: <b>' + esc(R.REASON_LABEL[rf.reason.value]) + '</b>.</p>' +
            '<p class="small muted">The money goes back to their card through Stripe (5–10 business days) and they get a refund email. Stripe keeps its fee. This can’t be undone.</p>'
        }).then(function (ok) {
          if (!ok) return;
          run(rf.querySelector('button[type=submit]'), 'adminRefund', { orderId: o.id, amount: amount, reason: rf.reason.value, note: rf.note.value.trim() },
            'Refunded ' + money(amount) + '. The customer was emailed.').catch(function () {});
        });
      });
    }
    var nf = document.getElementById('note-form');
    if (nf) nf.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var text = nf.text.value.trim(); if (!text) { nf.text.focus(); return; }
      run(nf.querySelector('button[type=submit]'), 'adminAddNote', { orderId: o.id, text: text }, 'Note saved').catch(function () {});
    });
    var stf = document.getElementById('status-form');
    if (stf) stf.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (stf.status.value === o.status) { h.toast('That’s already the status.'); return; }
      var label = (A.h.STATUSES.find(function (s) { return s[0] === stf.status.value; }) || [0, stf.status.value])[1];
      h.dialog({ title: 'Change the status?', html: '<p>Set ' + esc(h.orderNo(o)) + ' to <b>' + esc(label) + '</b>. No email is sent and no money moves.</p>', ok: 'Change status' }).then(function (ok) {
        if (ok) run(stf.querySelector('button[type=submit]'), 'adminSetStatus', { orderId: o.id, status: stf.status.value, note: stf.note.value.trim() }, 'Status updated').catch(function () {});
      });
    });
  }
  var labelPkg = {};   // order id -> 'envelope' | 'box', what the owners picked on this screen
  ACT.labelPkg = function (el) {
    var o = current; if (!o) return;
    labelPkg[o.id] = el.getAttribute('data-pkg');
    ACT.labelQuote(el);
  };
  ACT.labelQuote = function (el) {
    var o = current; if (!o) return;
    var box = document.getElementById('label-quote'), err = document.getElementById('label-err'), ozEl = document.getElementById('label-oz');
    var data = { orderId: o.id };
    if (ozEl && ozEl.value !== '') data.oz = Number(ozEl.value);
    if (labelPkg[o.id]) data.pkg = labelPkg[o.id];
    err.hidden = true;
    h.busy(el, true);
    h.call('adminLabelQuote', data).then(function (q) {
      h.busy(el, false);
      var r = q.rate, n = R.magnetsOf(o);
      var pkgBtn = function (k, label) {
        return '<button class="btn btn-sm ' + (q.pkg === k ? 'btn-honey' : 'btn-ghost') + '" type="button" data-act="labelPkg" data-pkg="' + k + '" aria-pressed="' + (q.pkg === k) + '">' + label + '</button>';
      };
      box.innerHTML = '<div class="labelq">' +
        (q.test ? '<p class="callout calm small">' + icon('info') + '<span>Test key: this makes a sample label, the order stays as it is.</span></p>' : '') +
        '<div><p class="small"><b>Package</b></p><div class="row wrap" style="gap:8px">' + (isLetter(o) ? pkgBtn('letter', T('Letter', 'Carta')) : '') + pkgBtn('envelope', 'Kraft envelope') + pkgBtn('box', 'Box in a bubble mailer') + '</div></div>' +
        '<div class="row wrap" style="align-items:flex-end;gap:10px"><label class="field" style="flex:1;min-width:140px"><span>What the scale shows <span class="hint">(ounces, exactly)</span></span>' +
        '<input class="input" id="label-oz" type="number" inputmode="decimal" min="0.1" step="0.1" placeholder="' + esc(String(q.suggestedOz)) + '" value="' + (q.scaleOz != null ? esc(String(q.scaleOz)) : '') + '"></label>' +
        '<button class="btn btn-ghost btn-sm" type="button" data-act="labelQuote">New price</button></div>' +
        '<p class="small">' + (q.scaleOz != null ? '<span>Scale: ' + esc(String(q.scaleOz)) + ' oz.</span> ' : q.letter ? T('No need to weigh: the estimate is ', 'Não precisa pesar: a estimativa é ') + esc(String(q.suggestedOz)) + ' oz' + (q.stiff ? T(', and a laminated bookmark pays the stiff-letter price', ', e marca-página plastificado paga o preço de carta dura') : '') + '. ' : '<span>Not weighed yet: the app’s guess for ' + h.plural(n, 'magnet') + ' with the extras is ' + esc(String(q.suggestedOz)) + ' oz.</span> ') +
          '<b>The label goes out at ' + esc(String(q.oz)) + ' oz</b>, <span>the most it can say for this same price, with room for the label and the tape. Never underpaid.</span></p>' +
        '<div class="row between wrap gap-top"><div><b class="big">' + money(r.amount) + '</b> <span class="small muted">' + esc(r.service) + (r.days ? ' · <span>about ' + h.plural(r.days, 'day') + '</span>' : '') + '</span></div>' +
        '<button class="btn btn-honey" type="button" data-act="labelBuy" data-rate="' + esc(r.rateId) + '" data-amount="' + esc(String(r.amount)) + '" data-oz="' + esc(String(q.oz)) + '" data-pkg="' + esc(q.pkg || '') + '">' + icon('truck') + 'Buy and ship · ' + money(r.amount) + '</button></div>' +
        '<p class="tiny muted">' + (q.amazon ? 'Paid from the Amazon sales balance. Amazon gets the tracking and tells the buyer; the order turns shipped here.' :
          held(o) ? 'Buying it charges their card ' + money(R.pricing(o).total) + ', marks the order shipped and emails them the tracking.' : 'Buying it marks the order shipped and emails them the tracking.') + '</p></div>';
      box.hidden = false;
    }).catch(function (e) { h.busy(el, false); err.textContent = noRole(e) || h.friendlyError(e); err.hidden = false; });
  };
  /* Amazon answers 403 until it gives the app the "Direct to Consumer Shipping" permission (asked for on Dec 5 2026) */
  function noRole(e) {
    return /AMAZON_NO_SHIPPING_ROLE/.test(String((e && e.message) || '')) ? 'Amazon hasn’t given the Hive Admin the permission to buy labels yet. Meanwhile, buy it in the Amazon app (Open in Amazon, below).' : '';
  }
  ACT.labelBuy = function (el) {
    var o = current; if (!o) return;
    var err = document.getElementById('label-err');
    err.hidden = true;
    h.busy(el, true);
    h.call('adminBuyLabel', { orderId: o.id, rateId: el.getAttribute('data-rate'), amount: Number(el.getAttribute('data-amount')), oz: Number(el.getAttribute('data-oz')), pkg: el.getAttribute('data-pkg') || '' })
      .then(function (res) { return h.refreshOrder(o.id).then(function () { return res; }); })
      .then(function (res) {
        h.updateBadges();
        if (res.amazon) h.toast('Amazon label bought and marked shipped. Print the label.');
        else if (res.test) h.toast('Test label made. Open it from the order.');
        else if (res.letter && res.shipped) h.toast(T('Postage bought and marked as mailed. Print the label.', 'Selo comprado e pedido marcado como enviado. Imprima a etiqueta.'));
        else if (res.shipped) h.toast(held(o) ? 'Label bought, card charged and marked shipped. Print the label.' : 'Label bought and marked shipped. Print the label.');
        else h.toast('Label bought, but marking it shipped failed: ' + (res.shipError || '') + ' Use the tracking form with ' + res.label.tracking + '.', true);
        rerender();
      })
      .catch(function (e) { h.busy(el, false); err.textContent = noRole(e) || h.friendlyError(e); err.hidden = false; });
  };
  ACT.ttLabel = function (el) {
    var o = current; if (!o) return;
    var err = document.getElementById('tt-label-err');
    if (err) err.hidden = true;
    h.busy(el, true);
    h.call('adminTikTok', { action: 'label', orderId: o.id }).then(function (res) {
      h.busy(el, false);
      h.dialog({ title: 'TikTok label', ok: false, cancel: 'Close',
        html: '<p class="small muted">' + (res.tracking ? 'Tracking ' + esc(res.tracking) + (res.carrier && res.carrier !== 'other' ? ' (' + esc(res.carrier.toUpperCase()) + ')' : '') + '. ' : '') +
          'Print at 100% (Actual size). The link works for a short while; tap “Print the label again” later for a new one.</p>' +
          (res.url ? '<p><a class="btn btn-honey" href="' + esc(res.url) + '" target="_blank" rel="noopener">' + icon('external') + 'Open the label</a></p>' : '<p class="err">TikTok didn’t send the label yet. Try again in a minute.</p>') });
    }).catch(function (e) { h.busy(el, false); var m = h.friendlyError(e); if (err) { err.textContent = m; err.hidden = false; } else h.toast(m, true); });
  };
  ACT.labelPdf = function (el) {
    var o = current; if (!o) return;
    var half = el.getAttribute('data-half') === 'bottom' ? 'bottom' : 'top';
    h.busy(el, true);
    h.call('adminLabelPdf', { orderId: o.id, half: half }).then(function (res) {
      h.busy(el, false);
      h.dialog({ title: half === 'bottom' ? 'Label for the bottom half' : 'Label for the top half', ok: false, cancel: 'Close',
        html: '<p class="small muted">' + (half === 'bottom' ? 'It prints on the bottom sticker of the sheet.' : 'It prints on the top sticker of the sheet.') + ' Paper type Plain paper, 100% (Actual size). The link works for about an hour.</p>' +
          '<p><a class="btn btn-honey" href="' + esc(res.url) + '" target="_blank" rel="noopener">' + icon('external') + 'Open the label</a></p>' });
    }).catch(function (e) { h.busy(el, false); h.toast(h.friendlyError(e), true); });
  };
  ACT.mailPreview = function (el) {
    var o = current; if (!o) return;
    var label = el.getAttribute('data-label') || 'Email';
    el.setAttribute('aria-busy', 'true');
    h.call('adminPreviewEmail', { orderId: o.id, kind: el.getAttribute('data-kind') }).then(function (res) {
      el.removeAttribute('aria-busy');
      h.dialog({ title: label, ok: false, cancel: 'Close', wide: true,
        html: (res.sample ? '<p class="small muted">No refund on this order yet: this is how one would look.</p>' : '') +
          '<p class="small"><span class="muted">Subject:</span> <b translate="no">' + esc(res.subject) + '</b></p>' +
          '<iframe class="mail-preview" title="Email preview" sandbox="allow-popups allow-popups-to-escape-sandbox" translate="no" srcdoc="' + esc(linksOut(res.html || ('<pre>' + esc(res.text) + '</pre>'))) + '"></iframe>' });
    }).catch(function (e) { el.removeAttribute('aria-busy'); h.toast(h.friendlyError(e), true); });
  };
  ACT.capture = function (el) {
    var o = current;
    if (!o) return;
    h.dialog({ title: 'Charge the card now?', ok: 'Charge ' + money(R.pricing(o).total),
      html: '<p>' + esc(h.orderNo(o)) + ': charge <b>' + money(R.pricing(o).total) + '</b> to ' + esc(h.custName(o)) + '’s card now, before shipping. Use it for orders that will take longer than the hold (big orders: right after they approve the proof).</p>'
    }).then(function (ok) {
      if (!ok) return;
      run(el, 'adminCapture', { orderId: o.id }, 'Card charged ' + money(R.pricing(o).total) + '.').catch(function () {});
    });
  };
  ACT.refundMode = function (el) {
    var f = document.getElementById('refund-form'), full = el.getAttribute('data-mode') === 'full';
    Array.prototype.forEach.call(el.parentNode.children, function (b) { b.setAttribute('aria-pressed', String(b === el)); });
    f.amount.readOnly = full;
    if (full) f.amount.value = R.refundable(current).toFixed(2); else { f.amount.value = ''; f.amount.focus(); }
  };
  ACT.startProd = function (el) {
    run(el, 'adminSetStatus', { orderId: current.id, status: 'in_production', note: 'Started production' }, 'Moved to In production').catch(function () {});
  };
  ACT.delivered = function (el) {
    var o = current;
    h.dialog({ title: 'Mark as delivered?', html: '<p>' + esc(h.custName(o)) + ' gets a short “delivered” email that asks for a review.</p>', ok: 'Mark delivered' }).then(function (ok) {
      if (ok) run(el, 'adminMarkDelivered', { orderId: o.id }, 'Marked delivered').catch(function () {});
    });
  };
  ACT.resend = function (el) {
    var o = current, kind = el.getAttribute('data-kind');
    h.dialog({ title: 'Send it again?', html: '<p>Send the <b>' + esc(el.getAttribute('data-label')) + '</b> email to ' + esc(o.email) + ' again.</p>', ok: 'Send email' }).then(function (ok) {
      if (ok) run(el, 'adminResendEmail', { orderId: o.id, kind: kind }, 'Email sent to ' + o.email).catch(function () {});
    });
  };

  /* exported for tests */
  A.order = { magnetSVG: magnetSVG, photoPlan: photoPlan, printCommand: printCommand, normUrls: normUrls, frameOf: frameOf, framingBox: framingBox, applyFraming: applyFraming, adjustPhoto: adjustPhoto, _setCurrent: function (o) { current = o; } };
})();
