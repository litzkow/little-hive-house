/* bookmarks.html: themes, both sides of a bookmark, and Add to cart (30 Dec 2026). Prices and sets: functions/catalog.json "paper". */
(function () {
  var L = window.LHH, dlg = document.getElementById('paper-dlg'), sides = document.getElementById('paper-sides');
  /* the pictures at the top speak the page's language too */
  if (/^(pt|es|fr|fil|vi|zh|ko|ru|ar)$/.test(window.LHH_LANG || '')) document.querySelectorAll('.paper-hero-art img').forEach(function (i) { i.src = i.getAttribute('src').replace('.webp', '-' + window.LHH_LANG + '.webp'); });
  function theme(k) {
    document.querySelectorAll('[data-paper-theme]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-paper-theme') === k)); });
    document.querySelectorAll('.paper-grid > .paper').forEach(function (li) { li.hidden = !!k && li.getAttribute('data-theme') !== k; });
  }
  function view(ids) {
    sides.textContent = '';
    ids.forEach(function (id) {
      (ids.length > 1 ? [''] : ['', '_v']).forEach(function (v) {
        var img = document.createElement('img'); img.src = 'assets/art/_paper/' + id + v + '.webp'; img.width = 400; img.height = 1400; img.alt = '';
        sides.appendChild(img);
      });
    });
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target : null; if (!t) return;
    var b = t.closest('[data-paper-add]');
    if (b) {
      var id = b.getAttribute('data-paper-add'), set = Number(b.getAttribute('data-set')) || 0, kind = b.getAttribute('data-kind'), art = b.parentNode.querySelector('img');
      L.addLine({ id: id, kind: 'paper', type: b.getAttribute('data-type'), typeName: kind, name: b.getAttribute('data-name'), detail: kind + ' · ' + b.getAttribute('data-size'),
        price: Number(b.getAttribute('data-price')), qty: 1, set: set || undefined, thumb: art ? art.getAttribute('src') : undefined });
      return;
    }
    if ((b = t.closest('[data-paper-theme]'))) return theme(b.getAttribute('data-paper-theme'));
    if ((b = t.closest('[data-paper-view]'))) return view(b.getAttribute('data-paper-view').split(' '));
    if (t === dlg || t.closest('[data-paper-close]')) dlg.close();
  });
})();
