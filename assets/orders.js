/* Little Hive House: order pages. Needs site.js and store.js first.
   orders.html (my orders), order.html?id= (detail), track.html (guest tracking), thank-you.html (after Stripe).
   Also exposes window.LHHOrders.card(order) for the account page. Everything is built with textContent (no HTML injection). */
(function () {
  var S = window.LHHStore, L = window.LHH;
  var $ = function (id) { return document.getElementById(id); };
  var main = document.querySelector('[data-page]');
  var PAGE = main ? main.getAttribute('data-page') : '';
  var BASE = S.base;
  var SUPPORT = S.support;
  var COLS = window.LHH_COLS || {};   /* collection slug → name (written by tools/store_pages.py) */
  function colName(c) { return COLS[c] || c || ''; }
  function frameName(id) { return !id || id === 'none' ? 'No border' : String(id).replace(/-/g, ' ').replace(/^./, function (c) { return c.toUpperCase(); }); }

  /* ---------- tiny DOM helper ---------- */
  function h(tag, attrs) {
    var el = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (attrs[k] == null || attrs[k] === false) continue;
      if (k === 'text') el.textContent = attrs[k];
      else if (k === 'class') el.className = attrs[k];
      else if (k.slice(0, 2) === 'on') el.addEventListener(k.slice(2), attrs[k]);
      else el.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    }
    (function add(list) {
      for (var i = 0; i < list.length; i++) {
        var c = list[i];
        if (c == null || c === false) continue;
        if (Array.isArray(c)) add(c); else el.append(c);
      }
    })(Array.prototype.slice.call(arguments, 2));
    return el;
  }
  function svg(markup) { var t = document.createElement('span'); t.className = 'othumb-art'; t.innerHTML = markup; return t; }
  var money = function (n) { n = Number(n) || 0; return (n < 0 ? '−' : '') + '$' + Math.abs(n).toFixed(2); };
  function day(v, opts) { var d = S.toDate(v); return d ? d.toLocaleDateString((window.LHH_LOCALE || 'en-US'), opts || { month: 'short', day: 'numeric', year: 'numeric' }) : ''; }
  function dayShort(v) { return day(v, { month: 'short', day: 'numeric' }); }

  /* ---------- statuses ---------- */
  var STATUS = {
    pending: ['Awaiting payment', 'wait'], paid: ['Order received', 'new'], in_production: ['Being made', 'make'],
    shipped: ['On its way', 'ship'], delivered: ['Delivered', 'done'], canceled: ['Canceled', 'off'],
    refunded: ['Refunded', 'off'], partially_refunded: ['Partly refunded', 'part']
  };
  function chip(status) { var s = STATUS[status] || [status || 'Unknown', 'wait']; return h('span', { class: 'ost ost-' + s[1], text: s[0] }); }
  var STEPS = [['paid', 'Order received'], ['in_production', 'Being made'], ['shipped', 'Shipped'], ['delivered', 'Delivered']];
  function stepOf(o) {
    var f = o.fulfillment || {};
    if (o.status === 'delivered' || f.deliveredAt) return 3;
    if (o.status === 'shipped' || f.shippedAt) return 2;
    if (o.status === 'in_production' || (o.timeline || []).some(function (t) { return t.status === 'in_production'; })) return 1;
    return 0;
  }
  function stepDate(o, k) {
    var f = o.fulfillment || {};
    var hit = (o.timeline || []).filter(function (t) { return t.status === STEPS[k][0]; })[0];
    if (hit) return hit.at;
    return [o.paidAt || o.createdAt, null, f.shippedAt, f.deliveredAt][k];
  }

  /* ---------- items ---------- */
  var PHOTO_ART = '<svg viewBox="0 0 60 60" aria-hidden="true"><rect width="60" height="60" fill="#C9DDE8"/><circle cx="42" cy="18" r="7" fill="#5C8FB0" opacity=".7"/><path d="M0 50 L18 30 L30 42 L40 34 L60 52 L60 60 L0 60 Z" fill="#5C8FB0"/></svg>';
  var HIVE_ART = '<svg viewBox="0 0 60 60" aria-hidden="true"><rect width="60" height="60" fill="#F9D88A"/><g fill="#F2A81D" stroke="#2B2118" stroke-width="1.6"><path d="M30 10l8.7 5v10L30 30l-8.7-5V15z"/><path d="M20.5 26l8.7 5v10l-8.7 5-8.7-5V31z" fill="#FFF6E5"/><path d="M39.5 26l8.7 5v10l-8.7 5-8.7-5V31z"/></g></svg>';
  function magnets(it) {
    var q = it.qty || 1;
    if (it.kind === 'photos') return (it.packSize || 0) * q;
    if (it.kind === 'package') return (it.size || 0) * q;
    if (it.kind === 'design') return q;
    return 0;
  }
  function itemInfo(it) {
    var q = it.qty || 1;
    if (it.kind === 'design') {
      return { title: (it.title || it.id) + ' magnet', detail: [colName(it.collection), '2 × 2 in'].filter(Boolean).join(' · '),
               qty: q, amount: (it.unit != null ? it.unit : 5) * q, art: 'img', src: BASE + 'assets/art/' + it.id + '.webp' };
    }
    if (it.kind === 'paper') {
      return { title: it.title, detail: [it.typeName, it.size, it.set ? 'Set of ' + it.set.length : ''].filter(Boolean).join(' · '), qty: q, amount: (it.unit || 0) * q,
               art: it.custom ? HIVE_ART : 'img', src: it.custom ? '' : BASE + 'assets/art/' + String(it.set ? it.set[0] : it.id).replace(/^(?:(?:sticker|card)\/(?=[a-z0-9-]+\/)|)/, function (m) { return m ? '' : '_paper/'; }) + '.webp' };
    }
    if (it.kind === 'photos') {
      var n = it.photoCount || (it.photos || it.frames || []).length;
      return { title: 'Custom photo magnets', detail: it.packSize + ' magnets' + (n ? ' · ' + n + ' photo' + (n > 1 ? 's' : '') : ''), qty: q,
               amount: (it.price || 0) * q, art: PHOTO_ART };
    }
    if (it.kind === 'package') {
      return { title: it.title || 'Big order package', detail: 'Custom design, with a proof before we print', qty: q, amount: (it.price || 0) * q, art: HIVE_ART };
    }
    return { title: it.title || 'Custom order', detail: 'Made for you', qty: 1, amount: it.amount || it.price || 0, art: HIVE_ART };
  }
  function thumb(it, cls) {
    var i = itemInfo(it);
    if (i.art === 'img') {
      var img = h('img', { src: i.src, alt: '', width: 120, height: 120, loading: 'lazy', decoding: 'async' });
      img.addEventListener('error', function () { img.replaceWith(svg(HIVE_ART)); });
      return h('span', { class: cls || 'othumb' }, img);
    }
    return h('span', { class: cls || 'othumb' }, svg(i.art));
  }
  function itemsList(o) {
    return h('ul', { class: 'oitems' }, (o.items || []).map(function (it) {
      var i = itemInfo(it);
      return h('li', { class: 'oitem' },
        thumb(it),
        h('div', { class: 'oitem-main' }, h('strong', { text: i.title }), h('span', { text: i.detail + (i.qty > 1 ? ' · Qty ' + i.qty : '') }),
          it.kind === 'photos' && (it.photos || it.frames) ? h('span', { class: 'oitem-sub', text: framesSummary(it.photos || it.frames) }) : null),
        h('span', { class: 'oitem-amt', text: money(i.amount) }));
    }));
  }
  function framesSummary(photos) {
    var names = [];
    photos.forEach(function (p) { var n = p.frameName || frameName(p.frame); if (n && names.indexOf(n) < 0) names.push(n); });
    if (!names.length) return '';
    return names.length === 1 ? 'Frame: ' + names[0] : names.length + ' different frames';
  }
  function count(o) { var n = (o.items || []).reduce(function (a, it) { return a + magnets(it); }, 0); return n ? n + (n === 1 ? ' magnet' : ' magnets') : ''; }

  /* ---------- list card (orders.html + account page) ---------- */
  function card(o) {
    var thumbs = (o.items || []).slice(0, 3).map(function (it) { return thumb(it, 'othumb sm'); });
    var photos = o.photoSwap === 'open';   /* photos can still be swapped or removed: say so, and open them */
    return h('li', null, h('a', { class: 'ocard', href: BASE + 'order.html?id=' + encodeURIComponent(o.id) + (photos ? '#photos' : '') },
      h('span', { class: 'ocard-thumbs', 'aria-hidden': 'true' }, thumbs),
      h('span', { class: 'ocard-main' },
        h('strong', { text: 'Order ' + (o.number || '') }),
        h('span', { text: [day(o.paidAt || o.createdAt), count(o)].filter(Boolean).join(' · ') }),
        photos ? h('span', { class: 'ocard-note', text: 'You can still change or remove photos' }) : null),
      h('span', { class: 'ocard-side' }, chip(o.status), h('strong', { class: 'ocard-total', text: money((o.pricing || {}).total) })),
      h('span', { class: 'ocard-go', 'aria-hidden': 'true', text: '›' })));
  }

  /* ---------- detail ---------- */
  function carrierName(c, f) { if (f && f.carrierName && f.carrierName !== 'Other') return f.carrierName; return { usps: 'USPS', ups: 'UPS', fedex: 'FedEx', dhl: 'DHL' }[String(c || '').toLowerCase()] || (c && c !== 'other' ? c : 'the carrier'); }
  /* automatic carrier tracking (trackShipments fills fulfillment.trackingStatus + events every 2 hours) */
  var LIVE = { pre_transit: ['Label created', 'wait'], in_transit: ['In transit', 'ship'], out_for_delivery: ['Out for delivery today', 'ofd'],
               delivered: ['Delivered', 'done'], exception: ['Delivery update', 'alert'] };
  function whenShort(v) { var d = S.toDate(v); return d ? d.toLocaleString((window.LHH_LOCALE || 'en-US'), { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }) : ''; }
  function liveTracking(o) {
    var f = o.fulfillment || {}, ev = (f.events || []).filter(function (e) { return e && (e.text || e.at); });
    var st = LIVE[f.trackingStatus];
    if (!st && !ev.length) return null;
    var box = h('div', { class: 'olive' });
    if (st) {
      box.append(h('p', { class: 'olive-status' }, h('span', { class: 'olive-dot is-' + st[1], 'aria-hidden': 'true' }), h('strong', { text: st[0] }),
        f.trackingDetail && o.status !== 'delivered' ? h('span', { class: 'olive-detail', text: f.trackingDetail }) : null));
    }
    var eta = f.estimatedDelivery && f.trackingStatus !== 'delivered' ? day(f.estimatedDelivery, { weekday: 'long', month: 'long', day: 'numeric' }) : '';
    var note = [eta ? 'Expected ' + eta : '', f.lastCheckedAt && o.status === 'shipped' ? 'Updated automatically, last checked ' + whenShort(f.lastCheckedAt) : ''].filter(Boolean).join(' · ');
    if (note) box.append(h('p', { class: 'olive-note', text: note }));
    if (ev.length) {
      var list = h('ol', { class: 'ohist oscans' }, ev.map(function (e) {
        var d = S.toDate(e.at);
        return h('li', null, h('time', { datetime: d ? d.toISOString() : null, text: d ? whenShort(d) : '' }),
          h('span', { text: e.text || '' }), e.location ? h('small', { class: 'muted', text: e.location }) : null);
      }));
      box.append(h('details', { class: 'oscans-wrap' }, h('summary', { text: 'Tracking history (' + ev.length + (ev.length === 1 ? ' scan)' : ' scans)') }), list));
    }
    return box;
  }
  function progressPanel(o) {
    var st = o.status, f = o.fulfillment || {};
    var panel = h('section', { class: 'panel oprog', 'aria-labelledby': 'oprog-h' });
    var ofd = st === 'shipped' && f.trackingStatus === 'out_for_delivery';
    var head = { paid: 'We have your order', in_production: 'We’re making your magnets', shipped: ofd ? 'Out for delivery today!' : 'Your order is on its way',
                 delivered: 'Delivered', canceled: 'This order was canceled', refunded: 'This order was refunded',
                 partially_refunded: 'Part of this order was refunded', pending: 'Waiting for payment' }[st] || 'Order status';
    var letter = !!(o.pricing && o.pricing.letter) && (st === 'paid' || st === 'in_production' || st === 'shipped');
    var lead = letter ? (st === 'shipped' ? 'It’s in the mail. Letter mail usually takes 3 to 7 business days and has no tracking.' : 'We’re making it by hand. We email you when it’s in the mail. Letter mail has no tracking.') : {
      paid: 'We’ll start printing soon. Most orders ship within 1 to 2 business days, and we email you the tracking link when it ships.',
      in_production: 'Your magnets are being printed, pressed and packed by hand. We email you the tracking link when it ships.',
      shipped: ofd ? carrierName(f.carrier, f) + ' has your package out for delivery. Keep an eye on the porch!'
        : 'Your package is with ' + carrierName(f.carrier, f) + '.' + (f.shippedAt ? ' It shipped on ' + day(f.shippedAt, { month: 'long', day: 'numeric' }) + '.' : '') +
          (f.lastCheckedAt ? ' We’ll email you when it’s out for delivery and when it arrives.' : ''),
      delivered: (f.deliveredAt ? 'Delivered on ' + day(f.deliveredAt, { month: 'long', day: 'numeric' }) + '. ' : '') + 'We hope you love them!',
      canceled: 'Nothing was charged, or the full amount was refunded. Questions? We’re happy to help.',
      refunded: 'We refunded ' + money(o.refundedTotal || (o.pricing || {}).total) + '. Refunds take 5 to 10 business days to show on your statement.',
      partially_refunded: 'We refunded ' + money(o.refundedTotal) + '. Refunds take 5 to 10 business days to show on your statement.',
      pending: 'We haven’t received the payment for this order yet.'
    }[st] || '';
    panel.append(h('h2', { id: 'oprog-h', text: head }), lead ? h('p', { class: 'oprog-lead', text: lead }) : null);
    if (st !== 'canceled' && st !== 'pending' && st !== 'refunded') {
      var cur = stepOf(o);
      panel.append(h('ol', { class: 'ostep', 'aria-label': 'Order progress' }, STEPS.map(function (s, k) {
        var d = k <= cur ? dayShort(stepDate(o, k)) : '';
        var doneK = k < cur || (k === 3 && cur === 3);   /* delivered: the last step is done, not "in progress" */
        return h('li', { class: doneK ? 'is-done' : k === cur ? 'is-current' : '', 'aria-current': k === cur ? 'step' : null },
          h('span', { class: 'ostep-hex', 'aria-hidden': 'true' }),
          h('strong', { text: s[1] }),
          h('small', { text: d || (k > cur ? 'Coming up' : '') }),
          h('span', { class: 'visually-hidden', text: doneK ? ' (done)' : k === cur ? ' (current step)' : ' (not yet)' }));
      })));
    }
    if (f.tracking || f.url) {
      var box = h('div', { class: 'otrack' },
        h('div', null, h('span', { class: 'otrack-label', text: carrierName(f.carrier, f) + ' tracking number' }), h('strong', { class: 'otrack-num', text: f.tracking || '' })));
      if (f.url && /^https:\/\//.test(f.url)) box.append(h('a', { class: 'btn btn-honey btn-small', href: f.url, target: '_blank', rel: 'noopener' }, 'Track package', h('span', { class: 'visually-hidden', text: ' (opens ' + carrierName(f.carrier, f) + ' in a new tab)' })));
      panel.append(box);
      var live = liveTracking(o); if (live) panel.append(live);
    }
    return panel;
  }
  function summary(o) {
    var p = o.pricing || {};
    var rows = [['Subtotal', money(p.subtotal)]];
    if (p.bundleDiscount) rows.push(['3 designs for $12', money(-p.bundleDiscount), 'disc']);
    if (p.volumeDiscount) rows.push(['Big order' + (p.volumePct ? ', ' + p.volumePct + '% off' : ''), money(-p.volumeDiscount), 'disc']);
    if (p.sale && p.sale.amount) rows.push([(p.sale.name || 'Sale') + ', ' + (p.sale.kind === 'free' ? (p.sale.free === 1 ? '1 design free' : p.sale.free + ' designs free') : p.sale.pct + '% off'), money(-p.sale.amount), 'disc']);
    if (p.promo && p.promo.amount) rows.push(['Code ' + (p.promo.code || ''), money(-p.promo.amount), 'disc']);
    if (p.removed) rows.push(['Photos you removed', money(-p.removed), 'disc']);
    rows.push(['Shipping', p.shipping ? money(p.shipping) : 'Free']);
    if (p.tax) rows.push(['Sales tax', money(p.tax)]);
    var dl = h('dl', { class: 'osum' }, rows.map(function (r) { return h('div', { class: r[2] || null }, h('dt', { text: r[0] }), h('dd', { text: r[1] })); }),
      h('div', { class: 'grand' }, h('dt', { text: 'Total' }), h('dd', { text: money(p.total) })));
    if (o.refundedTotal) dl.append(h('div', { class: 'disc' }, h('dt', { text: 'Refunded' }), h('dd', { text: money(-o.refundedTotal) })));
    return h('section', { class: 'panel', 'aria-labelledby': 'osum-h' }, h('h2', { id: 'osum-h', text: 'Summary' }), dl);
  }
  function shipTo(o) {
    var s = o.shipping || {}, a = s.address || o.shipTo || {};   /* shipTo: the public view only has city / state */
    var lines = [s.name, a.line1, a.line2, [a.city, [a.state, a.postal_code].filter(Boolean).join(' ')].filter(Boolean).join(', '), a.country && a.country !== 'US' ? a.country : '']
      .filter(Boolean);
    if (!lines.length && !o.giftMessage) return null;
    return h('section', { class: 'panel', 'aria-labelledby': 'oship-h' },
      h('h2', { id: 'oship-h', text: 'Shipping to' }),
      lines.length ? h('address', { class: 'oaddr' }, lines.map(function (l, i) { return [i ? h('br') : null, l]; })) : null,
      o.giftMessage ? h('div', { class: 'ogift' }, h('span', { class: 'otrack-label', text: 'Gift message' }), h('p', { text: '“' + o.giftMessage + '”' })) : null);
  }
  function history_(o) {
    var t = (o.timeline || []).slice().sort(function (a, b) { return (S.toDate(b.at) || 0) - (S.toDate(a.at) || 0); });
    if (!t.length) return null;
    return h('section', { class: 'panel', 'aria-labelledby': 'ohist-h' }, h('h2', { id: 'ohist-h', text: 'Order history' }),
      h('ol', { class: 'ohist' }, t.map(function (e) {
        var d = S.toDate(e.at);
        return h('li', null, h('time', { datetime: d ? d.toISOString() : null, text: d ? d.toLocaleString((window.LHH_LOCALE || 'en-US'), { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }) : '' }),
          h('span', { text: e.text || (STATUS[e.status] || [e.status])[0] }));
      })));
  }
  function buyAgain(o) {
    var added = 0, photos = false;
    (o.items || []).forEach(function (it) {
      if (it.kind === 'design') { L.addLine({ id: it.id, kind: 'design', name: (it.title || it.id) + ' magnet', detail: '2 × 2 in' + (it.collection ? ' · ' + colName(it.collection) : ''), price: 5, qty: it.qty || 1 }, true); added++; }
      else if (it.kind === 'package') { L.addLine({ id: it.id, kind: 'package', name: String(it.title || 'Big order package').replace(/, \d+ magnets$/, ''), count: it.size, price: it.price, qty: it.qty || 1, detail: it.size + ' magnets · we plan the design with you by email after checkout' }, true); added++; }
      else if (it.kind === 'photos') photos = true;
    });
    if (added) L.openCart();
    if (photos) L.toast(added ? 'Added to your cart. For photo magnets, add your photos again on the photo page.' : 'Photo magnets need your photos again. Opening the photo page…');
    if (photos && !added) setTimeout(function () { location.href = BASE + 'photo-magnets.html'; }, 1400);
  }
  function actions(o, mode) {
    var box = h('section', { class: 'panel oacts', 'aria-label': 'Order actions' });
    var canBuy = (o.items || []).some(function (it) { return it.kind === 'design' || it.kind === 'package' || it.kind === 'photos'; });
    if (canBuy) box.append(h('button', { type: 'button', class: 'btn btn-small', onclick: function () { buyAgain(o); } }, 'Buy again'));
    var reviewable = mode === 'account' && (o.status === 'delivered' || (o.status === 'partially_refunded' && (o.fulfillment || {}).deliveredAt)) &&
      (o.items || []).some(function (it) { return it.kind === 'design' || it.kind === 'package' || it.kind === 'photos'; });
    if (reviewable) box.append(h('button', { type: 'button', class: 'btn btn-ghost btn-small', onclick: function () { var r = $('oreview'); r.hidden = false; r.scrollIntoView({ behavior: 'smooth', block: 'start' }); var f = r.querySelector('input'); if (f) setTimeout(function () { f.focus({ preventScroll: true }); }, 350); } }, 'Leave a review'));
    box.append(h('a', { class: 'btn btn-ghost btn-small', href: BASE + 'contact.html?order=' + encodeURIComponent(o.number || '') + '&topic=order' }, 'Need help?'));
    return box;
  }
  function reviews(o) {
    var items = (o.items || []).filter(function (it) { return it.kind === 'design' || it.kind === 'package' || it.kind === 'photos'; });
    var sec = h('section', { class: 'panel', id: 'oreview', hidden: true, 'aria-labelledby': 'orev-h' },
      h('h2', { id: 'orev-h', text: 'How did we do?' }),
      h('p', { class: 'muted', text: 'Your review helps other shoppers and helps us make better magnets. We read every one.' }));
    items.forEach(function (it, n) {
      var i = itemInfo(it), id = 'rv' + n;
      var stars = h('fieldset', { class: 'stars' }, h('legend', { class: 'visually-hidden', text: 'Rating for ' + i.title }));
      [5, 4, 3, 2, 1].forEach(function (v) {
        stars.append(h('input', { type: 'radio', name: id, id: id + '-' + v, value: v }),
          h('label', { for: id + '-' + v, title: v + ' star' + (v > 1 ? 's' : '') }, h('span', { class: 'visually-hidden', text: v + ' star' + (v > 1 ? 's' : '') })));
      });
      var ta = h('textarea', { id: id + '-t', rows: 3, maxlength: 1000, placeholder: 'What did you like? How does it look on your fridge?' });
      var msg = h('p', { class: 'msg', role: 'status', hidden: true });
      var form = h('form', { class: 'rvform', novalidate: true },
        h('div', { class: 'rvhead' }, thumb(it, 'othumb sm'), h('strong', { text: i.title })),
        stars, h('label', { class: 'visually-hidden', for: id + '-t', text: 'Your review of ' + i.title }), ta,
        h('button', { type: 'submit', class: 'btn btn-small' }, 'Send review'), msg);
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var r = form.querySelector('input:checked');
        if (!r) { msg.className = 'msg err'; msg.textContent = 'Please choose 1 to 5 stars.'; msg.hidden = false; return; }
        var b = form.querySelector('button'); b.disabled = true; b.textContent = 'Sending…';
        S.call('submitReview', { orderId: o.id, designId: it.kind === 'photos' ? 'photo-magnets' : it.id, rating: Number(r.value), text: ta.value.trim() })
          .then(function () { form.replaceChildren(h('div', { class: 'rvhead' }, thumb(it, 'othumb sm'), h('strong', { text: i.title })), h('p', { class: 'msg ok', text: 'Thank you! Your review will appear on the site after a quick check.' })); })
          .catch(function (er) { b.disabled = false; b.textContent = 'Send review'; msg.className = 'msg err'; msg.textContent = S.message(er); msg.hidden = false; });
      });
      sec.append(form);
    });
    return sec;
  }

  /* ---------- swap a photo (functions/photoswap.js) ----------
     While the order is still "Order received", the customer can put a different photo in any spot of their photo
     pack (say they sent the same photo twice). Same price, same frame and caption; the owners are told right away. */
  var SWAP_EXT = { 'image/jpeg': 'jpg', 'image/jpg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' };
  function swapDecode(blob) {
    if (window.createImageBitmap) {
      return createImageBitmap(blob, { imageOrientation: 'from-image' }).catch(function () { return createImageBitmap(blob); })
        .then(function (b) { return { src: b, w: b.width, h: b.height, done: function () { if (b.close) b.close(); } }; })
        .catch(function () { return swapImg(blob); });
    }
    return swapImg(blob);
  }
  function swapImg(blob) {
    return new Promise(function (res, rej) {
      var u = URL.createObjectURL(blob), im = new Image();
      im.onload = function () { res({ src: im, w: im.naturalWidth, h: im.naturalHeight, done: function () { URL.revokeObjectURL(u); } }); };
      im.onerror = function () { URL.revokeObjectURL(u); rej(Object.assign(new Error('unreadable'), { code: 'photos/unreadable' })); };
      im.src = u;
    });
  }
  /* → {blob, ext, type, w, h}: JPG, PNG and WebP up to 20 MB go up as they are; HEIC and anything bigger become a
     4000 px JPG (the same rules as the checkout, assets/checkout.js) */
  function swapPrepare(file) {
    var type = String(file.type || '').toLowerCase();
    return swapDecode(file).then(function (d) {
      var w = d.w, hh = d.h;
      if (SWAP_EXT[type] && file.size <= 20 * 1024 * 1024) { d.done(); return { blob: file, ext: SWAP_EXT[type], type: type === 'image/jpg' ? 'image/jpeg' : type, w: w, h: hh }; }
      var k = Math.min(1, 4000 / Math.max(w, hh));
      var c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(hh * k);
      var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.drawImage(d.src, 0, 0, c.width, c.height); d.done();
      return new Promise(function (res, rej) { c.toBlob(function (b) { if (b) res({ blob: b, ext: 'jpg', type: 'image/jpeg', w: w, h: hh }); else rej(Object.assign(new Error('unreadable'), { code: 'photos/unreadable' })); }, 'image/jpeg', 0.92); });
    });
  }
  function photoSwap(o, who, opts) {
    if (!who || o.photoSwap !== 'open') return null;
    opts = opts || {};
    var body = h('div', { class: 'oswap-body' });
    var msg = h('p', { class: 'msg', role: 'status', hidden: true });
    function say(t, ok) { msg.textContent = t || ''; msg.className = 'msg ' + (ok ? 'ok' : 'err'); msg.hidden = !t; }
    var open = h('button', { type: 'button', class: 'btn btn-ghost btn-small' }, 'Change or remove a photo');
    var panel = h('section', { class: 'panel oswap', id: 'oswap', 'aria-labelledby': 'oswap-h' },
      h('h2', { id: 'oswap-h', text: 'Need to change a photo?' }),
      h('p', { class: 'muted', text: 'Sent the same photo twice, or picked the wrong one? Until we start making your order, you can swap any photo (same price) or remove it (you pay less).' }),
      open, body, msg);
    var busy = false, picked = null;
    function errText(er) {
      var c = String((er && er.code) || '').replace(/^functions\//, '');
      if (c === 'photos/unreadable') return 'We couldn’t open that photo. Please try a JPG or PNG.';
      if (/^storage\//.test(c)) return 'The photo didn’t upload. Please check your connection and try again.';
      return S.message(er);
    }
    function load(note) {
      open.disabled = true; open.textContent = 'Loading your photos…'; if (!note) say('');
      S.call('orderPhotos', who).then(function (r) {
        open.hidden = true;
        if (!r || !r.editable) { body.replaceChildren(); say((r && r.reason) || 'These photos can’t be changed anymore.'); return; }
        var many = r.packs.length > 1;
        body.replaceChildren(h('p', { class: 'small', text: 'Tap the photo you want to change or remove.' }));
        r.packs.forEach(function (pk, k) {
          if (many) body.append(h('h3', { class: 'oswap-pack', text: 'Pack ' + (k + 1) }));
          var bar = h('div', { class: 'oswap-bar', hidden: true });
          body.append(h('ul', { class: 'oswap-grid' }, pk.photos.map(function (ph) { return tile(pk, ph, bar); })), bar);
        });
        if (note) say(note, true);
      }).catch(function (er) { open.hidden = false; open.disabled = false; open.textContent = 'Change or remove a photo'; say(errText(er)); });
    }
    /* the choices for the photo that was tapped, under its pack */
    function choose(pk, ph, li, bar, input) {
      if (busy) return;
      if (picked) picked.classList.remove('is-picked');
      picked = li; li.classList.add('is-picked'); say('');
      var swapBtn = h('button', { type: 'button', class: 'btn btn-small' }, 'Swap it');
      var remBtn = pk.removable ? h('button', { type: 'button', class: 'btn btn-ghost btn-small' }, 'Remove it') : null;
      var cancel = h('button', { type: 'button', class: 'btn btn-ghost btn-small' }, 'Cancel');
      swapBtn.addEventListener('click', function () { input.click(); });
      cancel.addEventListener('click', function () { bar.hidden = true; li.classList.remove('is-picked'); picked = null; });
      if (remBtn) remBtn.addEventListener('click', function () {
        var yes = h('button', { type: 'button', class: 'btn btn-small' }, 'Yes, remove it');
        var no = h('button', { type: 'button', class: 'btn btn-ghost btn-small' }, 'Keep it');
        no.addEventListener('click', function () { choose(pk, ph, li, bar, input); });
        yes.addEventListener('click', function () { remove(pk, ph, li, bar); });
        bar.replaceChildren(h('strong', { class: 'oswap-t', text: 'Remove photo ' + ph.n + '?' }),
          h('p', { class: 'oswap-q', text: 'You’ll get ' + (pk.packSize - 1) + ' magnets and pay ' + money(pk.removeSaves) + ' less.' }), h('div', { class: 'row' }, yes, no));
      });
      bar.replaceChildren(h('strong', { class: 'oswap-t', text: 'Photo ' + ph.n }),
        h('p', { class: 'oswap-q', text: pk.removable ? 'Swap it for another photo (same price), or remove it (' + money(pk.removeSaves) + ' less).' : (pk.removeNote || 'Swap it for another photo. The price stays the same.') }),
        h('div', { class: 'row' }, swapBtn, remBtn, cancel));
      bar.hidden = false;
      bar.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
    function remove(pk, ph, li, bar) {
      busy = true; li.classList.add('is-busy'); bar.hidden = true; say('Removing photo ' + ph.n + '…', true);
      S.call('removeOrderPhoto', Object.assign({ index: pk.index, n: ph.n }, who)).then(function (r) {
        busy = false; picked = null;
        var t = 'Done! Photo ' + ph.n + ' was removed. You now have ' + r.packSize + ' magnets and your new total is ' + money(r.total) + '.';
        if (r.refunded) t = 'Done! Photo ' + ph.n + ' was removed. You now have ' + r.packSize + ' magnets and we refunded ' + money(r.refunded) + ' to your card.';
        if (opts.refresh) opts.refresh(t); else load(t);
      }).catch(function (er) { busy = false; li.classList.remove('is-busy'); say(errText(er)); });
    }
    function tile(pk, ph, bar) {
      var input = h('input', { type: 'file', accept: 'image/*', hidden: true });
      var img = ph.thumb ? h('img', { src: ph.thumb, alt: 'Photo ' + ph.n, loading: 'lazy' }) : svg(PHOTO_ART);
      var num = h('span', { class: 'oswap-n', text: String(ph.n) });
      var btn = h('button', { type: 'button', class: 'oswap-tile', 'aria-label': 'Photo ' + ph.n + ': change or remove' }, img, num);
      var li = h('li', null, btn, input);
      btn.addEventListener('click', function () { choose(pk, ph, li, bar, input); });
      input.addEventListener('change', function () {
        var file = input.files && input.files[0]; input.value = '';
        if (!file || busy) return;
        busy = true; bar.hidden = true; li.classList.remove('is-picked'); li.classList.add('is-busy'); say('Uploading the new photo…', true);
        var prepared;
        swapPrepare(file).then(function (p) { prepared = p; return S.ensureUser(); }).then(function (u) {
          var path = 'uploads/' + u.uid + '/swap-' + Date.now().toString(36) + '/' + ph.n + '.' + prepared.ext;
          return S.upload(path, prepared.blob, { contentType: prepared.type, customMetadata: { swap: String(ph.n) } }).then(function () { return path; });
        }).then(function (path) {
          say('Saving…', true);
          return S.call('swapOrderPhoto', Object.assign({ index: pk.index, n: ph.n, path: path, w: prepared.w, h: prepared.h }, who));
        }).then(function (r) {
          var local = URL.createObjectURL(prepared.blob);
          var fresh = h('img', { src: (r && r.photo && r.photo.thumb) || local, alt: 'Photo ' + ph.n });
          fresh.addEventListener('error', function () { if (fresh.src !== local) fresh.src = local; });
          btn.replaceChildren(fresh, num);
          li.classList.add('is-new');
          say('Done! The photo was changed. We’ll print the new one.', true);
        }).catch(function (er) { say(errText(er)); })
          .then(function () { busy = false; picked = null; li.classList.remove('is-busy'); });
      });
      return li;
    }
    open.addEventListener('click', function () { load(); });
    if (opts.note) setTimeout(function () { load(opts.note); panel.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 0);
    else if (opts.autoOpen) setTimeout(function () { load(); }, 0);
    return panel;
  }

  /* where "Choose magnets" goes: ?add=<collection> on the link the owners send (read before the page tidies the address) */
  var ADD_TO = (function () { var a = new URLSearchParams(location.search).get('add'); return a && /^[a-z0-9-]{2,40}$/.test(a) ? 'collections/' + a + '.html' : 'collections/index.html'; })();
  /* the owners let this order take more magnets (functions/addon.js): a button that starts "adding" in the cart */
  function addOnPanel(o, who) {
    if (o.status !== 'paid') return null;
    var panel = h('section', { class: 'panel oaddon', hidden: true, 'aria-labelledby': 'oaddon-h' });
    S.call('addOnStatus', who).then(function (r) {
      if (!r || !r.allowed) return;
      var until = day(r.until, { month: 'long', day: 'numeric' });
      var sale = r.sale && r.sale.name ? r.sale.name : '';
      panel.append(h('h2', { id: 'oaddon-h', text: 'Add more magnets to this order' }),
        h('p', { class: 'muted', text: (sale ? 'Good news: you can still add magnets at the ' + sale + ' prices from when you ordered' : 'You can still add magnets to this order') +
          (until ? ', until ' + until : '') + '. They ship together, with no extra shipping, and your card is only charged when the order ships.' }),
        h('div', { class: 'oactions' },
          h('button', { type: 'button', class: 'btn btn-honey btn-small', onclick: function () {
            try { localStorage.setItem('lhh-addon', JSON.stringify({ who: who, number: r.number || o.number, until: r.until, sale: sale })); } catch (e) {}
            location.href = BASE + ADD_TO;
          } }, 'Choose magnets')));
      panel.hidden = false;
    }).catch(function () {});
    return panel;
  }

  function detail(o, mode, who, opts) {
    var wrap = h('div', { class: 'odetail' });
    var mainCol = h('div', { class: 'ocol' }, progressPanel(o),
      h('section', { class: 'panel', 'aria-labelledby': 'oitems-h' }, h('h2', { id: 'oitems-h', text: 'Items' }), itemsList(o)));
    var sw = photoSwap(o, who, opts); if (sw) mainCol.append(sw);
    var ad = addOnPanel(o, who); if (ad) mainCol.insertBefore(ad, mainCol.children[1] || null);
    if (mode === 'account') mainCol.append(reviews(o));
    var side = h('div', { class: 'ocol side' }, summary(o), shipTo(o), actions(o, mode));
    wrap.append(mainCol, side);
    /* history: under the items on wide screens, after the summary on phones (see .odetail in site.css) */
    var hist = history_(o); if (hist) wrap.append(h('div', { class: 'ocol hist' }, hist));
    return wrap;
  }
  function headline(o) {
    var t = $('page-title'); if (t) t.textContent = 'Order ' + (o.number || '');
    var meta = $('order-meta');
    if (meta) { meta.replaceChildren(chip(o.status), h('span', { text: 'Placed ' + day(o.paidAt || o.createdAt, { month: 'long', day: 'numeric', year: 'numeric' }) })); meta.hidden = false; }
    var c = $('crumb-order'); if (c) c.textContent = o.number || 'Order';
    document.title = 'Order ' + (o.number || '') + ' · Little Hive House';
  }

  /* ---------- page states ---------- */
  function show(id) {
    ['st-loading', 'st-soon', 'st-signin', 'st-error', 'st-content'].forEach(function (k) { var el = $(k); if (el) el.hidden = k !== id; });
  }
  function fail(msg) { var el = $('st-error-msg'); if (el) el.textContent = msg; show('st-error'); }

  function pageOrders() {
    S.ready().then(function (r) {
      if (!S.isMember(r.user)) return show('st-signin');
      return S.myOrders().then(function (list) {
        var box = $('st-content'); box.replaceChildren();
        if (!list.length) {
          box.append(h('div', { class: 'panel empty-panel' }, h('h2', { text: 'No orders yet' }),
            h('p', { text: 'When you place an order while signed in, it shows up here with its tracking.' }),
            h('div', { class: 'row' }, h('a', { class: 'btn', href: BASE + 'shop.html' }, 'Shop all designs'), h('a', { class: 'btn btn-ghost', href: BASE + 'track.html' }, 'Track a guest order'))));
        } else box.append(h('ul', { class: 'olist' }, list.map(card)));
        show('st-content');
      });
    }).catch(function (e) { fail(S.message(e)); });
  }
  function pageOrder() {
    var id = new URLSearchParams(location.search).get('id');
    if (!id) return fail('This link is missing the order. Open it from your orders list.');
    S.ready().then(function (r) {
      if (!S.isMember(r.user)) { var a = $('signin-link'); if (a) a.href = BASE + 'account.html?next=' + encodeURIComponent('order.html?id=' + id); return show('st-signin'); }
      /* #photos (the link on the orders list and in the emails) opens the photo panel right away */
      function render(o, note) {
        if (!o || o.status === 'pending') return fail('We couldn’t find this order in your account. If you ordered as a guest, track it with your order number and email.');
        headline(o);
        $('st-content').replaceChildren(detail(o, 'account', { id: id }, { note: note, autoOpen: location.hash === '#photos',
          refresh: function (t) { S.getOrder(id).then(function (x) { render(x, t); }); } }));
        show('st-content');
      }
      return S.getOrder(id).then(function (o) { render(o); });
    }).catch(function (e) { fail(S.message(e, 'order')); });
  }
  function pageTrack() {
    var form = $('track-form'), msg = $('track-msg'), out = $('track-result');
    var q = new URLSearchParams(location.search);
    /* thank-you page links use ?n=&e=, the order emails ?number=&email= */
    var qn = q.get('n') || q.get('number'), qe = q.get('e') || q.get('email');
    if (qn) form.elements.number.value = qn;
    if (qe) form.elements.email.value = qe;
    function say(t) { msg.textContent = t || ''; msg.hidden = !t; }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var num = form.elements.number.value.trim().toUpperCase().replace(/\s+/g, ''), email = form.elements.email.value.trim();
      if (/^\d+$/.test(num)) num = 'LHH-' + num;
      if (!/^LHH-?\d{3,}$/.test(num)) { say('Order numbers look like LHH-1042. You’ll find yours in your confirmation email.'); form.elements.number.focus(); return; }
      num = num.replace(/^LHH-?/, 'LHH-');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { say('Please enter the email you used for the order.'); form.elements.email.focus(); return; }
      say('');
      var b = form.querySelector('button[type="submit"]'); b.disabled = true; b.textContent = 'Looking…';
      var photosLink = location.hash === '#photos';
      function render(o, note) {
        out.replaceChildren(h('div', { class: 'otrack-head' }, h('h2', { text: 'Order ' + (o.number || num) }), chip(o.status),
          h('span', { class: 'muted', text: 'Placed ' + day(o.paidAt || o.createdAt, { month: 'long', day: 'numeric', year: 'numeric' }) })),
          detail(o, 'track', { number: o.number || num, email: email }, { note: note, autoOpen: photosLink && !note,
            refresh: function (t) { S.call('trackOrder', { number: num, email: email }).then(function (x) { if (x) render(x, t); }); } }));
      }
      S.call('trackOrder', { number: num, email: email }).then(function (o) {
        b.disabled = false; b.textContent = 'Track order';
        if (!o) throw Object.assign(new Error('nf'), { code: 'not-found-plain' });
        render(o);
        out.hidden = false;
        if (history.replaceState) history.replaceState(null, '', location.pathname);   /* keep the email out of the address bar */
        out.querySelector('h2').setAttribute('tabindex', '-1'); out.querySelector('h2').focus();
      }).catch(function (er) {
        b.disabled = false; b.textContent = 'Track order';
        var c = String(er.code || '').replace(/^functions\//, '');
        say(c === 'not-found' || c === 'not-found-plain' || c === 'invalid-argument'
          ? 'We couldn’t find an order with that number and email. Check your confirmation email for both, or contact us and we’ll look it up.'
          : S.message(er));
        out.hidden = true;
      });
    });
  }
  function autoTrack() {
    var form = $('track-form');
    if (form && form.elements.number.value && form.elements.email.value && form.requestSubmit) form.requestSubmit();
  }
  function pageThanks() {
    var q = new URLSearchParams(location.search), orderId = q.get('order'), session = q.get('session');
    if (orderId) L.clear();   /* paid: the cart has become an order */
    if (!orderId || !session) { show('st-content'); return; }
    var tries = 0;
    function load() {
      return S.call('orderBySession', { orderId: orderId, sessionId: session }).then(function (o) {
        if (o && o.status === 'pending' && tries++ < 6) return new Promise(function (r) { setTimeout(r, 2500); }).then(load);
        return o;
      });
    }
    S.ready().then(load).then(function (o) {
      if (!o) { show('st-content'); return; }
      var first = o.firstName || String((o.shipping && o.shipping.name) || o.name || '').trim().split(/\s+/)[0];
      $('page-title').textContent = first ? 'Thank you, ' + first + '!' : 'Thank you!';
      var lede = $('thanks-lede');
      lede.textContent = o.status === 'pending' || !o.number
        ? 'Your payment went through and we’re finishing up your order. A confirmation email with your order number is on its way.'
        : 'Order ' + o.number + ' is confirmed. We emailed you a receipt, so keep it handy for tracking.';
      var hasPkg = (o.items || []).some(function (it) { return it.kind === 'package'; });
      if (hasPkg) $('thanks-pkg').hidden = false;
      var box = $('thanks-order');
      box.replaceChildren(h('section', { class: 'panel', 'aria-labelledby': 'oitems-h' },
        h('h2', { id: 'oitems-h', text: o.number ? 'Order ' + o.number : 'Your order' }), itemsList(o)), summary(o));
      box.hidden = false;
      S.onUser(function (u) {
        var cta = $('thanks-account');
        if (S.isMember(u)) { cta.hidden = true; var mine = $('thanks-mine'); if (mine && o.id) { mine.href = BASE + 'order.html?id=' + encodeURIComponent(o.id); } return; }
        cta.hidden = false;
        var mineBtn = $('thanks-mine'); if (mineBtn) mineBtn.hidden = true;   /* guests have no orders list */
        var a = $('thanks-create'); if (a && o.email) a.href = BASE + 'account.html?tab=create&email=' + encodeURIComponent(o.email);
        var t = $('thanks-track'); if (t && o.number) t.href = BASE + 'track.html?n=' + encodeURIComponent(o.number) + (o.email ? '&e=' + encodeURIComponent(o.email) : '');
      });
      show('st-content');
      reviewOptin(o);
      if (window.lhhTrack && o.number && o.status !== 'pending') {
        var pr = o.pricing || {};
        window.lhhTrack('purchase', { transaction_id: String(o.number), currency: 'USD', value: Number(pr.total) || 0, shipping: Number(pr.shipping) || 0, tax: Number(pr.tax) || 0,
          items: (o.items || []).map(function (it) { return { item_id: it.id || it.kind, item_name: it.title || it.kind, item_category: it.collection || '', quantity: Number(it.qty) || 1 }; }) });
      }
    }).catch(function () { show('st-content'); });
  }
  /* Google Customer Reviews: Google asks the buyer (if they agree in its pop-up) to rate the shop after the delivery date */
  var GCR_MERCHANT = 5898784901;
  function reviewOptin(o) {
    var r = o && o.reviewOptin;
    if (!r || !r.email || !GCR_MERCHANT || window.__lhhOptin) return;
    window.__lhhOptin = true;
    window.renderOptIn = function () {
      window.gapi.load('surveyoptin', function () {
        window.gapi.surveyoptin.render({ merchant_id: GCR_MERCHANT, order_id: String(o.number || o.id || ''), email: r.email,
          delivery_country: r.country || 'US', estimated_delivery_date: r.estimatedDelivery, opt_in_style: 'CENTER_DIALOG' });
      });
    };
    var sc = document.createElement('script');
    sc.src = 'https://apis.google.com/js/platform.js?onload=renderOptIn';
    sc.async = true; sc.defer = true;
    document.head.appendChild(sc);
  }

  window.LHHOrders = { card: card, chip: chip };

  if (!PAGE || ['orders', 'order', 'track', 'thanks'].indexOf(PAGE) < 0) return;
  if (!S.configured) { if (PAGE === 'thanks') { if (new URLSearchParams(location.search).get('order')) L.clear(); show('st-content'); } else show('st-soon'); return; }
  if (PAGE === 'orders') pageOrders();
  else if (PAGE === 'order') pageOrder();
  else if (PAGE === 'track') { show('st-content'); pageTrack(); S.ready().then(autoTrack).catch(function () {}); }
  else if (PAGE === 'thanks') pageThanks();
})();
