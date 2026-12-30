/* Little Hive House admin: the numbers. Pure functions only (no DOM, no Firebase) so they can be tested with
   `node --test admin/tests/`. Every money value is in US dollars (numbers like 24.95), like the orders.

   How the reports count things (written for the owners):
   - A sale is any order that was paid: paid, in production, shipped, delivered, refunded or partly refunded
     (and canceled orders that had been paid). "Checkout started" orders that were never paid are not sales.
   - An order belongs to the month it was paid. A refund belongs to the month the money went back, so a
     September order refunded in October lowers October.
   - Gross sales = the price of everything sold, before discounts and shipping.
   - Net sales = what customers paid (gross - discounts + shipping charged) minus refunds.
   - Card and store fees: the real fee saved on the order when Stripe sent it, otherwise an estimate (total x Stripe % +
     fixed fee from Settings). Etsy, Amazon and TikTok Shop orders: that shop's own fees (stripeFee below).
   - Shipping labels: the label cost typed when shipping, or the default label cost for shipped orders without one.
   - Product costs: magnet cost x magnets + packaging cost per order.
   - Ads: what Instagram/Facebook and Etsy charged for ads, plus spend logged by hand (Anúncios page, settings adSpendByDay).
   - Profit = net sales - (Stripe fees + labels + product costs + monthly fixed costs + ads).
   - Margin = profit / net sales. ROI = profit / costs. */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.LHHReports = api;
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var DEFAULT_SETTINGS = { magnetUnitCost: 0.55, packagingCost: 0.60, defaultLabelCost: 4.50, stripePct: 2.9, stripeFixed: 0.30, monthlyFixedCosts: 0, startupInvestment: 1112.92, stripeTaxPct: 0.5, incomeTaxPct: 25, printCutIn: 2.45, printImageIn: 2.02, printVisibleIn: 1.9, printEnhance: 1, autoNewsletter: 1, packageBaseOz: 2.5, magnetOz: 0.45 };
  var SALE_STATUSES = ['paid', 'in_production', 'shipped', 'delivered', 'refunded', 'partially_refunded'];
  var REASONS = [
    ['not_delivered', 'Never arrived'],
    ['damaged', 'Arrived damaged'],
    ['wrong_item', 'Wrong item sent'],
    ['print_quality', 'Print quality issue'],
    ['late', 'Arrived too late'],
    ['changed_mind', 'Changed their mind'],
    ['duplicate', 'Duplicate order'],
    ['other', 'Other']
  ];
  var REASON_LABEL = {};
  REASONS.forEach(function (r) { REASON_LABEL[r[0]] = r[1]; });
  var HOUR = 3600 * 1000, DAY = 24 * HOUR;

  /* ---------- small helpers ---------- */
  function num(v) { v = Number(v); return isFinite(v) ? v : 0; }
  function round2(v) { return Math.round((v + Number.EPSILON) * 100) / 100; }
  /* Firestore Timestamp, {seconds}, Date, ISO string, ms or s number -> milliseconds (or 0) */
  function toMs(v) {
    if (v == null || v === '') return 0;
    if (typeof v === 'number') return v > 1e11 ? v : v * 1000;
    if (v instanceof Date) return v.getTime();
    if (typeof v.toMillis === 'function') return v.toMillis();
    if (typeof v.toDate === 'function') return v.toDate().getTime();
    if (typeof v.seconds === 'number') return v.seconds * 1000 + Math.round(num(v.nanoseconds) / 1e6);
    if (typeof v._seconds === 'number') return v._seconds * 1000;
    if (typeof v === 'string') { var t = Date.parse(v); return isNaN(t) ? 0 : t; }
    return 0;
  }
  function settingsWithDefaults(s) {
    var out = {};
    for (var k in DEFAULT_SETTINGS) out[k] = (s && s[k] != null && s[k] !== '' && isFinite(Number(s[k]))) ? Number(s[k]) : DEFAULT_SETTINGS[k];
    // the default border of the print sheets: a colour, or 'auto' (the picture's own edge colour)
    var b = s && typeof s.printBorderColor === 'string' ? s.printBorderColor : '';
    out.googleReviewUrl = s && typeof s.googleReviewUrl === 'string' ? s.googleReviewUrl : '';
    // purchases logged in Materiais (functions/supplies.js) add to the money put into the shop
    out.purchasesTotal = s && isFinite(Number(s.purchasesTotal)) ? Number(s.purchasesTotal) : 0;
    // ad spend per day (functions/ads.js): {"2026-11-20": 3.5}
    out.adSpendByDay = {};
    var ad = s && s.adSpendByDay && typeof s.adSpendByDay === 'object' ? s.adSpendByDay : {};
    Object.keys(ad).forEach(function (k) { if (/^\d{4}-\d{2}-\d{2}$/.test(k) && isFinite(Number(ad[k]))) out.adSpendByDay[k] = Number(ad[k]); });
    // where USPS labels come from (functions/labels.js)
    var a = s && s.shipFrom && typeof s.shipFrom === 'object' ? s.shipFrom : {};
    out.shipFrom = { name: a.name || '', company: a.company || '', street1: a.street1 || '', street2: a.street2 || '', city: a.city || '', state: a.state || '', zip: a.zip || '', phone: a.phone || '' };
    out.printBorderColor = b === 'auto' || /^#[0-9A-Fa-f]{6}$/.test(b) ? b.toUpperCase().replace('AUTO', 'auto') : (s && Number(s.printBorderBlack) === 1 ? '#000000' : '#FFFFFF');
    var pbc = s && typeof s.printPhotoBorderColor === 'string' ? s.printPhotoBorderColor : '';
    out.printPhotoBorderColor = pbc === 'auto' || /^#[0-9A-Fa-f]{6}$/.test(pbc) ? (pbc === 'auto' ? 'auto' : pbc.toUpperCase()) : '#000000';
    return out;
  }
  /* magnets per printed sheet for a punch size: same as functions/printsheet.js geometry() (3 x 3 up to 2.55 in, 2 x 3 above) */
  function perSheet(cut) {
    var c = Number(cut) || 2.45, g = 0.12;
    var cols = Math.max(1, Math.min(3, Math.floor((7.9 + g) / (c + g)))), rows = Math.max(1, Math.min(3, Math.floor((10.1 + g) / (c + g))));
    return cols * rows;
  }
  function monthKey(ms) { var d = new Date(ms); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0'); }
  function monthRange(key) {
    var p = key.split('-'), y = Number(p[0]), m = Number(p[1]) - 1;
    return { from: new Date(y, m, 1).getTime(), to: new Date(y, m + 1, 1).getTime() };
  }
  function shiftMonth(key, n) {
    var p = key.split('-'), d = new Date(Number(p[0]), Number(p[1]) - 1 + n, 1);
    return monthKey(d.getTime());
  }
  function monthLabel(key, long) {
    var p = key.split('-'), d = new Date(Number(p[0]), Number(p[1]) - 1, 1);
    var loc = typeof window !== 'undefined' && window.LHHI18N ? window.LHHI18N.locale() : 'en-US';
    if (loc !== 'en-US') return long ? d.toLocaleString(loc, { month: 'long', year: 'numeric' }) : d.toLocaleString(loc, { month: 'short' }).replace('.', '') + " '" + String(d.getFullYear()).slice(2);
    return d.toLocaleString(loc, long ? { month: 'long', year: 'numeric' } : { month: 'short', year: '2-digit' }).replace(' ', long ? ' ' : " '");
  }
  function monthsBetween(from, to) {   /* calendar months touched by [from, to) */
    var a = new Date(from), b = new Date(to - 1);
    return (b.getFullYear() - a.getFullYear()) * 12 + b.getMonth() - a.getMonth() + 1;
  }
  function startOfDay(ms) { var d = new Date(ms); d.setHours(0, 0, 0, 0); return d.getTime(); }

  /* ---------- one order ---------- */
  function orderDate(o) { return toMs(o.paidAt) || toMs(o.createdAt); }
  function isSale(o) {
    if (!o) return false;
    /* charge on ship: a card hold that was released or ran out was never charged, so it is not a sale */
    if (o.payment && (o.payment.state === 'released' || o.payment.state === 'expired')) return false;
    if (SALE_STATUSES.indexOf(o.status) >= 0) return true;
    return o.status === 'canceled' && !!toMs(o.paidAt);
  }
  function isPaymentLink(o) { return o.source === 'payment_link' || (o.items || []).some(function (it) { return it.kind === 'custom'; }); }
  /* a checkout started more than an hour ago and never paid (payment links you sent are not "abandoned") */
  function isAbandoned(o, now) {
    return o.status === 'pending' && !isPaymentLink(o) && toMs(o.createdAt) > 0 && (now || Date.now()) - toMs(o.createdAt) > HOUR;
  }
  function qtyOf(it) { return it.qty == null ? 1 : num(it.qty); }
  function itemMagnets(it) {
    if (it.kind === 'design') return qtyOf(it);
    if (it.kind === 'paper') return 0;   /* bookmarks, stickers and cards are not magnets */
    if (it.kind === 'photos') return num(it.packSize) * qtyOf(it);
    if (it.kind === 'package') return num(it.size) * qtyOf(it);
    return num(it.magnets) * qtyOf(it);   /* custom quotes: only if the quote says how many */
  }
  function itemPrice(it) {
    if (it.kind === 'design' || it.kind === 'paper') return num(it.unit) * qtyOf(it);
    if (it.kind === 'photos' || it.kind === 'package') return num(it.price) * qtyOf(it);
    if (it.kind === 'custom') return num(it.amount);
    return num(it.price || it.amount) * qtyOf(it);
  }
  function magnetsOf(o) { return (o.items || []).reduce(function (a, it) { return a + itemMagnets(it); }, 0); }
  function pricing(o) {
    var p = o.pricing || {};
    var subtotal = p.subtotal != null ? num(p.subtotal) : (o.items || []).reduce(function (a, it) { return a + itemPrice(it); }, 0);
    /* photos the customer took out before it shipped (functions/photoswap.js): never sold, so out of the subtotal */
    if (num(p.removed) > 0) subtotal = round2(subtotal - num(p.removed));
    var promo = p.promo && p.promo.amount ? num(p.promo.amount) : 0;
    var discounts = num(p.bundleDiscount) + num(p.volumeDiscount) + promo + (p.sale ? num(p.sale.amount) : 0);
    var shipping = num(p.shipping);
    var tax = num(p.tax);   /* sales tax the customer paid on top: owed to the state, never part of sales or profit */
    var total = p.total != null ? num(p.total) : round2(subtotal - discounts + shipping + tax);
    return { subtotal: subtotal, discounts: discounts, promo: promo, shipping: shipping, tax: tax, total: total,
             taxState: tax > 0 ? String(p.taxState || (o.shipping && o.shipping.address && o.shipping.address.state) || '?').toUpperCase() : '' };
  }
  /* Etsy, Amazon and TikTok Shop collect and pay the sales tax on their own sales: it is never the shop's to file */
  var MARKETS = { etsy: 'Etsy', amazon: 'Amazon', tiktok: 'TikTok' };
  function marketOf(o) { return (o && MARKETS[o.source]) || ''; }
  /* the tax goes on the return of the month the card was charged (cash basis, same as functions/salestax.js); 0 = not charged yet */
  function taxDate(o) {
    var pay = o.payment || {};
    if (pay.capturedAt) return toMs(pay.capturedAt);
    return pay.state === 'authorized' ? 0 : orderDate(o);
  }
  function refundsOf(o) {
    /* failed or canceled Stripe refunds never reached the customer */
    var list = Array.isArray(o.refunds) ? o.refunds.filter(function (r) { return r && num(r.amount) > 0 && (!r.status || r.status === 'succeeded' || r.status === 'pending'); }) : [];
    var listed = list.reduce(function (a, r) { return a + num(r.amount); }, 0);
    var total = num(o.refundedTotal);
    var out = list.map(function (r) { return { amount: num(r.amount), reason: r.reason || 'other', note: r.note || '', at: toMs(r.at) || orderDate(o), by: r.by || '' }; });
    /* refunds made in the Stripe dashboard may only show up in refundedTotal */
    if (total - listed > 0.004) out.push({ amount: round2(total - listed), reason: 'other', note: '', at: toMs(o.updatedAt) || orderDate(o), by: 'stripe' });
    /* a refund gives back sales tax in proportion: that part lowers the tax owed, not the shop's sales */
    var p = pricing(o), share = p.total > 0 ? Math.min(1, p.tax / p.total) : 0;
    out.forEach(function (r) { r.tax = round2(r.amount * share); });
    return out;
  }
  function refundedTotal(o) { return round2(refundsOf(o).reduce(function (a, r) { return a + r.amount; }, 0)); }
  function refundable(o) { return Math.max(0, round2(pricing(o).total - refundedTotal(o))); }
  function stripeFee(o, s) {
    var f = o.stripe && o.stripe.fee;
    if (f != null && f !== '' && isFinite(Number(f))) return { amount: num(f), estimated: false };
    s = settingsWithDefaults(s);
    var t = pricing(o).total;
    // TikTok Shop keeps its referral fee (8% of what the buyer paid, tax out; it includes the card fee) instead of Stripe
    if (o.source === 'tiktok') return { amount: t > 0 ? round2(t * 0.08) : 0, estimated: true };
    // Etsy: 6.5% of the items and shipping, 3% + $0.25 of everything the buyer paid (tax too), and $0.20 for each unit
    // sold (the listing renews). Checked against Etsy's own statement: right to the cent on every sale so far.
    if (o.source === 'etsy') {
      var pe = pricing(o), units = (o.items || []).reduce(function (a, it) { return a + qtyOf(it); }, 0);
      return { amount: t > 0 ? round2(round2((pe.subtotal - pe.discounts + pe.shipping) * 0.065) + round2(t * 0.03 + 0.25) + units * 0.2) : 0, estimated: true };
    }
    // Amazon Handmade keeps 15% of the sale (item and shipping), at least $1 a magnet; no card fee on top
    if (o.source === 'amazon') return { amount: t > 0 ? round2(Math.max(t * 0.15, magnetsOf(o) * 1)) : 0, estimated: true };
    return { amount: t > 0 ? round2(t * s.stripePct / 100 + s.stripeFixed) : 0, estimated: true };
  }
  /* From the sale to the bank, since the shop opened. shops = functions/payouts.js (null while it loads). Amazon doesn't
     let the app read its deposits: what should come from it is worked out from the orders (its 15% and the labels,
     which it takes from the sales balance), and is kept out of the sure totals. */
  function moneyFlow(orders, settings, shops) {
    var sold = { site: 0, etsy: 0, amazon: 0, tiktok: 0 }, n = { site: 0, etsy: 0, amazon: 0, tiktok: 0 }, held = 0, amazon = 0;
    (orders || []).filter(isSale).forEach(function (o) {
      var k = marketOf(o) ? o.source : 'site', p = pricing(o);
      var net = p.subtotal - p.discounts + p.shipping - refundsOf(o).reduce(function (a, r) { return a + r.amount - r.tax; }, 0);
      sold[k] += net; n[k] += 1;
      if (o.payment && o.payment.state === 'authorized') held += p.total;
      if (k === 'amazon') amazon += net - stripeFee(o, settings).amount - labelCost(o, settings).amount;
    });
    var out = { sold: 0, deposited: 0, waiting: 0, held: round2(held), amazonEstimate: round2(Math.max(0, amazon)), missing: false, rows: [] };
    ['site', 'etsy', 'tiktok', 'amazon'].forEach(function (k) {
      var s = shops && shops[k];
      var ok = k !== 'amazon' && s && !s.error;
      out.sold += sold[k];
      if (ok) { out.deposited += num(s.deposited); out.waiting += num(s.waiting); }
      else if (k !== 'amazon' && s && s.error) out.missing = true;
      out.rows.push({ key: k, orders: n[k], sold: round2(sold[k]), known: !!ok, error: !!(s && s.error), deposited: ok ? num(s.deposited) : 0, count: ok ? num(s.count) : 0,
        last: ok ? s.last || '' : '', waiting: ok ? num(s.waiting) : 0, ads: ok ? num(s.ads) : 0, listings: ok ? num(s.listings) : 0 });
    });
    ['sold', 'deposited', 'waiting'].forEach(function (k) { out[k] = round2(out[k]); });
    return out;
  }
  function wasShipped(o) {
    var f = o.fulfillment || {};
    return !!(toMs(f.shippedAt) || f.tracking || o.status === 'shipped' || o.status === 'delivered' || toMs(f.deliveredAt));
  }
  function labelCost(o, s) {
    var f = o.fulfillment || {};
    if (f.labelCost != null && f.labelCost !== '' && isFinite(Number(f.labelCost))) return { amount: num(f.labelCost), estimated: false };
    if (wasShipped(o)) return { amount: settingsWithDefaults(s).defaultLabelCost, estimated: true };
    return { amount: 0, estimated: false };
  }
  function hadStatus(o, st) { return (o.timeline || []).some(function (t) { return t && t.status === st; }); }
  /* Where the order is in the work: to_fulfil, in_production, shipped, delivered, refunded, canceled, pending */
  function stage(o) {
    var f = o.fulfillment || {};
    if (o.status === 'pending') return 'pending';
    if (o.status === 'canceled') return 'canceled';
    if (o.status === 'refunded') return 'refunded';
    if (o.status === 'delivered' || toMs(f.deliveredAt)) return 'delivered';
    if (o.status === 'shipped' || toMs(f.shippedAt) || f.tracking) return 'shipped';
    if (o.status === 'in_production' || (o.status === 'partially_refunded' && hadStatus(o, 'in_production'))) return 'in_production';
    return 'to_fulfil';
  }
  function matchesTab(o, tab, now) {
    var st = stage(o);
    switch (tab) {
      case 'to_fulfil': return st === 'to_fulfil';
      case 'in_production': return st === 'in_production';
      case 'shipped': return st === 'shipped';
      case 'delivered': return st === 'delivered';
      case 'refunded': return isSale(o) && refundedTotal(o) > 0;
      case 'abandoned': return isAbandoned(o, now);
      case 'all': return o.status !== 'pending';
      default: return true;
    }
  }
  function customerKey(o) {
    // Amazon keeps its buyers' names and emails: each Amazon order counts as its own customer
    if (o.source === 'amazon') return 'amazon:' + String((o.amazon && o.amazon.orderId) || o.id || '').toLowerCase();
    return String(o.email || (o.shipping && o.shipping.name) || o.uid || '').trim().toLowerCase();
  }

  /* ---------- a period ---------- */
  function emptyMetrics() {
    return { orders: 0, magnets: 0, grossSales: 0, discounts: 0, shippingCharged: 0, refunds: 0, refundCount: 0, netSales: 0,
             stripeFees: 0, feesEstimated: 0, labels: 0, labelsEstimated: 0, productCosts: 0, fixedCosts: 0, adSpend: 0, costs: 0,
             profit: 0, margin: null, roi: null, aov: 0, customers: 0, returningCustomers: 0, repeatRate: null, totalCollected: 0,
             salesTax: 0, marketTax: 0, taxRefunded: 0, taxOwed: 0, taxByState: {}, stripeTaxFees: 0, incomeTaxPct: 0, incomeTaxReserve: 0, profitAfterTax: 0 };
  }
  /* range = {from, to} in ms (to exclusive); opts.months = how many months of fixed costs to count (default 1) */
  function summarize(orders, settings, range, opts) {
    var s = settingsWithDefaults(settings);
    opts = opts || {};
    var m = emptyMetrics();
    var inRange = function (t) { return t >= range.from && t < range.to; };
    var sales = (orders || []).filter(isSale);
    var firstSeen = {};   /* customer -> earliest sale date ever */
    sales.forEach(function (o) {
      var k = customerKey(o), t = orderDate(o);
      if (k && (!firstSeen[k] || t < firstSeen[k])) firstSeen[k] = t;
    });
    var perCustomer = {};
    sales.forEach(function (o) {
      var t = orderDate(o);
      if (inRange(t)) {
        var p = pricing(o), fee = stripeFee(o, s), lab = labelCost(o, s), mags = magnetsOf(o);
        m.orders += 1;
        m.magnets += mags;
        m.grossSales += p.subtotal;
        m.discounts += p.discounts;
        m.shippingCharged += p.shipping;
        m.totalCollected += p.total;
        if (p.tax > 0 && !marketOf(o)) m.stripeTaxFees += p.total * s.stripeTaxPct / 100;
        m.stripeFees += fee.amount;
        if (fee.estimated && fee.amount) m.feesEstimated += 1;
        m.labels += lab.amount;
        if (lab.estimated) m.labelsEstimated += 1;
        m.productCosts += mags * s.magnetUnitCost + s.packagingCost;
        var k = customerKey(o);
        if (k) perCustomer[k] = (perCustomer[k] || 0) + 1;
      }
      var own = pricing(o), td = taxDate(o);
      if (own.tax > 0 && td && inRange(td)) {
        if (marketOf(o)) m.marketTax += own.tax;
        else { m.salesTax += own.tax; m.taxByState[own.taxState] = (m.taxByState[own.taxState] || 0) + own.tax; }
      }
      refundsOf(o).forEach(function (r) {
        if (!inRange(r.at)) return;
        m.refunds += r.amount - r.tax; m.refundCount += 1;
        if (r.tax && !marketOf(o)) { m.taxRefunded += r.tax; var st = pricing(o).taxState; m.taxByState[st] = (m.taxByState[st] || 0) - r.tax; }
      });
    });
    Object.keys(perCustomer).forEach(function (k) {
      m.customers += 1;
      if (perCustomer[k] > 1 || firstSeen[k] < range.from) m.returningCustomers += 1;
    });
    /* fixed costs count from the shop's first sale on, so months before opening don't show a loss */
    var first = sales.reduce(function (a, o) { var t = orderDate(o); return t && (!a || t < a) ? t : a; }, 0);
    var months = opts.months == null ? 1 : opts.months;
    if (!first || range.to <= first) months = 0;
    else if (first > range.from) months = Math.max(1, Math.min(months, monthsBetween(first, range.to)));
    m.fixedCosts = s.monthlyFixedCosts * months;
    /* ads count on the day they were paid (a day belongs to the range when its noon does) */
    Object.keys(s.adSpendByDay).forEach(function (k) { var p = k.split('-'); if (inRange(new Date(+p[0], +p[1] - 1, +p[2], 12).getTime())) m.adSpend += s.adSpendByDay[k]; });
    ['grossSales', 'discounts', 'shippingCharged', 'refunds', 'stripeFees', 'labels', 'productCosts', 'fixedCosts', 'adSpend', 'totalCollected',
     'salesTax', 'marketTax', 'taxRefunded', 'stripeTaxFees'].forEach(function (k) { m[k] = round2(m[k]); });
    Object.keys(m.taxByState).forEach(function (k) { m.taxByState[k] = round2(m.taxByState[k]); });
    m.netSales = round2(m.grossSales - m.discounts + m.shippingCharged - m.refunds);
    m.costs = round2(m.stripeFees + m.stripeTaxFees + m.labels + m.productCosts + m.fixedCosts + m.adSpend);
    m.profit = round2(m.netSales - m.costs);
    taxLines(m, s.incomeTaxPct);
    m.margin = m.netSales > 0 ? round2(m.profit / m.netSales * 100) : null;
    m.roi = m.costs > 0 ? round2(m.profit / m.costs * 100) : null;
    m.aov = m.orders ? round2(m.totalCollected / m.orders) : 0;
    m.repeatRate = m.customers ? round2(m.returningCustomers / m.customers * 100) : null;
    return m;
  }
  /* sales tax owed to the state, and how much profit to set aside for income tax */
  function taxLines(m, pct) {
    m.taxOwed = round2(m.salesTax - m.taxRefunded);
    m.incomeTaxPct = num(pct);
    m.incomeTaxReserve = m.profit > 0 ? round2(m.profit * m.incomeTaxPct / 100) : 0;
    m.profitAfterTax = round2(m.profit - m.incomeTaxReserve);
    return m;
  }
  function monthMetrics(orders, settings, key) {
    var m = summarize(orders, settings, monthRange(key));
    m.key = key;
    m.label = monthLabel(key);
    return m;
  }
  /* the n months ending with endKey, oldest first */
  function monthly(orders, settings, endKey, n) {
    n = n || 12;
    var out = [];
    for (var i = n - 1; i >= 0; i--) out.push(monthMetrics(orders, settings, shiftMonth(endKey, -i)));
    return out;
  }
  function totalsOf(rows) {
    var t = emptyMetrics();
    ['orders', 'magnets', 'grossSales', 'discounts', 'shippingCharged', 'refunds', 'refundCount', 'stripeFees', 'feesEstimated', 'labels',
     'labelsEstimated', 'productCosts', 'fixedCosts', 'adSpend', 'totalCollected', 'salesTax', 'marketTax', 'taxRefunded', 'stripeTaxFees'].forEach(function (k) {
      t[k] = round2(rows.reduce(function (a, r) { return a + num(r[k]); }, 0));
    });
    rows.forEach(function (r) { Object.keys(r.taxByState || {}).forEach(function (k) { t.taxByState[k] = round2((t.taxByState[k] || 0) + r.taxByState[k]); }); });
    t.netSales = round2(t.grossSales - t.discounts + t.shippingCharged - t.refunds);
    t.costs = round2(t.stripeFees + t.stripeTaxFees + t.labels + t.productCosts + t.fixedCosts + t.adSpend);
    t.profit = round2(t.netSales - t.costs);
    taxLines(t, rows.length ? rows[rows.length - 1].incomeTaxPct : 0);   /* reserve on the whole period's profit */
    t.margin = t.netSales > 0 ? round2(t.profit / t.netSales * 100) : null;
    t.roi = t.costs > 0 ? round2(t.profit / t.costs * 100) : null;
    t.aov = t.orders ? round2(t.totalCollected / t.orders) : 0;
    return t;
  }

  function refundsByReason(orders, range) {
    var by = {};
    (orders || []).filter(isSale).forEach(function (o) {
      refundsOf(o).forEach(function (r) {
        if (r.at < range.from || r.at >= range.to) return;
        var k = REASON_LABEL[r.reason] ? r.reason : 'other';
        by[k] = by[k] || { reason: k, label: REASON_LABEL[k], count: 0, amount: 0 };
        by[k].count += 1;
        by[k].amount = round2(by[k].amount + r.amount);
      });
    });
    return Object.keys(by).map(function (k) { return by[k]; }).sort(function (a, b) { return b.amount - a.amount || b.count - a.count; });
  }

  function collectionOf(it) {
    if (it.id && String(it.id).indexOf('/') > 0) return String(it.id).split('/')[0];
    return it.collection || 'other';
  }
  function topItems(orders, range, n) {
    n = n || 10;
    var designs = {}, cols = {};
    var add = function (map, key, title, extra, qty, revenue) {
      var r = map[key] || (map[key] = Object.assign({ key: key, title: title, qty: 0, revenue: 0, orders: 0 }, extra));
      r.qty += qty; r.revenue = round2(r.revenue + revenue); r.orders += 1;
    };
    (orders || []).filter(isSale).forEach(function (o) {
      var t = orderDate(o);
      if (t < range.from || t >= range.to) return;
      (o.items || []).forEach(function (it) {
        if (it.kind === 'design') {
          var c = collectionOf(it);
          add(designs, it.id || it.title, it.title || it.id, { collection: c, id: it.id }, qtyOf(it), itemPrice(it));
          add(cols, c, it.collection || c, {}, qtyOf(it), itemPrice(it));
        } else if (it.kind === 'paper') {
          add(cols, '_paper', 'Bookmarks, stickers and cards', { special: true }, qtyOf(it), itemPrice(it));
        } else if (it.kind === 'photos') {
          add(cols, '_photos', 'Photo magnets', { special: true }, itemMagnets(it), itemPrice(it));
        } else if (it.kind === 'package') {
          add(cols, '_packages', 'Big-order packages', { special: true }, itemMagnets(it), itemPrice(it));
        } else if (it.kind === 'custom') {
          add(cols, '_custom', 'Custom quotes', { special: true }, itemMagnets(it), itemPrice(it));
        }
      });
    });
    var sort = function (a, b) { return b.qty - a.qty || b.revenue - a.revenue || String(a.title).localeCompare(String(b.title)); };
    var list = function (m) { return Object.keys(m).map(function (k) { return m[k]; }).sort(sort).slice(0, n); };
    return { designs: list(designs), collections: list(cols) };
  }

  /* ---------- home ---------- */
  function salesBetween(orders, from, to) {
    var r = { total: 0, orders: 0 };
    (orders || []).filter(isSale).forEach(function (o) {
      var t = orderDate(o);
      if (t >= from && t < to) { r.total += pricing(o).total; r.orders += 1; }
    });
    r.total = round2(r.total);
    return r;
  }
  function refundsBetween(orders, from, to) {
    var r = { total: 0, count: 0 };
    (orders || []).filter(isSale).forEach(function (o) {
      refundsOf(o).forEach(function (x) { if (x.at >= from && x.at < to) { r.total += x.amount; r.count += 1; } });
    });
    r.total = round2(r.total);
    return r;
  }
  /* sales per day for the `days` days ending today (oldest first) */
  function dailySales(orders, now, days) {
    var end = startOfDay(now) + DAY, out = [];
    for (var i = days - 1; i >= 0; i--) {
      var from = new Date(startOfDay(now)); from.setDate(from.getDate() - i);
      var f = from.getTime(), to = new Date(f); to.setDate(to.getDate() + 1);
      var s = salesBetween(orders, f, Math.min(to.getTime(), end));
      out.push({ day: f, total: s.total, orders: s.orders });
    }
    return out;
  }
  function home(orders, now) {
    now = now || Date.now();
    var today = startOfDay(now);
    var d7 = new Date(today); d7.setDate(d7.getDate() - 6);
    var d30 = new Date(today); d30.setDate(d30.getDate() - 29);
    var end = now + 1;
    var stages = { to_fulfil: 0, in_production: 0 };
    (orders || []).forEach(function (o) { var st = stage(o); if (st in stages) stages[st] += 1; });
    var mk = monthRange(monthKey(now));
    return {
      today: salesBetween(orders, today, end),
      week: salesBetween(orders, d7.getTime(), end),
      month30: salesBetween(orders, d30.getTime(), end),
      toFulfil: stages.to_fulfil + stages.in_production,
      newToFulfil: stages.to_fulfil,
      inProduction: stages.in_production,
      refundsThisMonth: refundsBetween(orders, mk.from, mk.to),
      daily: dailySales(orders, now, 30)
    };
  }

  /* ---------- customers ---------- */
  function customers(orders) {
    var by = {};
    (orders || []).filter(isSale).forEach(function (o) {
      var k = customerKey(o); if (!k) return;
      var c = by[k] || (by[k] = { key: k, email: o.email || '', name: '', orders: 0, spent: 0, refunded: 0, first: 0, last: 0, lastOrderId: '', lastNumber: '', city: '' });
      var t = orderDate(o);
      c.orders += 1;
      c.spent = round2(c.spent + pricing(o).total - refundedTotal(o));
      c.refunded = round2(c.refunded + refundedTotal(o));
      if (!c.first || t < c.first) c.first = t;
      if (t >= c.last) {
        c.last = t; c.lastOrderId = o.id || ''; c.lastNumber = o.number || '';
        c.name = o.name || (o.shipping && o.shipping.name) || c.name;
        var a = o.shipping && o.shipping.address;
        if (a) c.city = [a.city, a.state].filter(Boolean).join(', ');
      }
    });
    return Object.keys(by).map(function (k) { var c = by[k]; c.repeat = c.orders > 1; return c; })
      .sort(function (a, b) { return b.last - a.last; });
  }

  /* ---------- CSV ---------- */
  function csvCell(v) {
    if (v == null) return '';
    var s = String(v);
    if (/^[=+\-@\t\r]/.test(s) && !/^-?\d+(\.\d+)?$/.test(s)) s = "'" + s;   /* keep spreadsheets from running formulas */
    return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  }
  function toCSV(rows, columns) {
    var head = columns.map(function (c) { return csvCell(c[0]); }).join(',');
    var body = rows.map(function (r) { return columns.map(function (c) { return csvCell(typeof c[1] === 'function' ? c[1](r) : r[c[1]]); }).join(','); });
    return [head].concat(body).join('\r\n') + '\r\n';
  }


  /* ---------- growth plan (admin-plan.js) ----------
     What one sale of each product leaves, worked out like the cart does (bundle, volume discount, free shipping at $35)
     with the costs in Settings: magnets + packaging, the usual label (the store pays it; shipping charged counts as income)
     and the Stripe fee on the total. catalog = functions/catalog.json ({rules, packs}); PLAN_CATALOG when it can't load. */
  var PLAN_CATALOG = {
    rules: { designPrice: 5, bundle: { size: 3, price: 12 }, volume: [{ min: 100, pct: 25 }, { min: 50, pct: 20 }, { min: 20, pct: 10 }], shipping: 5.49, freeShippingAt: 35 },
    packs: { 4: { size: 4, price: 14 }, 9: { size: 9, price: 25 }, 16: { size: 16, price: 40 }, 25: { size: 25, price: 62 }, 50: { size: 50, price: 120 } }
  };
  function planProducts(settings, catalog) {
    var s = settingsWithDefaults(settings);
    var c = catalog && catalog.rules && catalog.packs ? catalog : PLAN_CATALOG, r = c.rules;
    var cents = function (d) { return Math.round(num(d) * 100); };
    var vol = (r.volume || []).map(function (v) { return [num(v.min), num(v.pct)]; }).sort(function (a, b) { return b[0] - a[0]; });
    var list = [{ key: 'design1', kind: 'design', n: 1, sub: cents(r.designPrice), bundle: 0 }];
    if (r.bundle && r.bundle.size > 1) list.push({ key: 'design' + r.bundle.size, kind: 'design', n: num(r.bundle.size), sub: cents(r.designPrice) * r.bundle.size, bundle: cents(r.designPrice) * r.bundle.size - cents(r.bundle.price) });
    Object.keys(c.packs).map(function (k) { return c.packs[k]; }).sort(function (a, b) { return a.size - b.size; }).forEach(function (pk) {
      list.push({ key: 'pack' + pk.size, kind: 'photos', n: num(pk.size), sub: cents(pk.price), bundle: 0 });
    });
    return list.map(function (x) {
      var tier = vol.find(function (v) { return x.n >= v[0]; }), pct = tier ? tier[1] : 0;
      var goods = x.sub - x.bundle - Math.round((x.sub - x.bundle) * pct / 100);
      var ship = goods >= cents(r.freeShippingAt) ? 0 : cents(r.shipping);
      var total = goods + ship;
      var make = x.n * s.magnetUnitCost + s.packagingCost, label = s.defaultLabelCost;
      var fee = total / 100 * s.stripePct / 100 + s.stripeFixed;
      var left = total / 100 - make - label - fee;
      return { key: x.key, kind: x.kind, n: x.n, list: x.sub / 100, price: goods / 100, volPct: pct, shipCharged: ship / 100, total: total / 100,
               make: round2(make), label: round2(label), fee: round2(fee), left: round2(left), perMagnet: round2(left / x.n) };
    });
  }
  /* the shop so far: profit since the first sale and what is still missing to pay back what was put in */
  function planSoFar(orders, settings, now) {
    var s = settingsWithDefaults(settings);
    var m = summarize(orders, s, { from: 0, to: (now || Date.now()) + 1 }, { months: 1200 });
    var invested = Math.round(((s.startupInvestment || 0) + (s.purchasesTotal || 0)) * 100) / 100;
    return { invested: invested, profit: m.profit, magnets: m.magnets, orders: m.orders, netSales: m.netSales,
             perMagnet: m.magnets ? round2(m.profit / m.magnets) : null, left: round2(Math.max(0, invested - m.profit)),
             paidPct: invested > 0 ? Math.max(0, Math.min(100, round2(m.profit / invested * 100))) : 100 };
  }
  /* sales of one product needed to make `goal` dollars of profit (Infinity when the product loses money) */
  function salesFor(goal, product) { return product.left > 0 ? Math.ceil(goal / product.left - 1e-9) : Infinity; }

  return {
    DEFAULT_SETTINGS: DEFAULT_SETTINGS, REASONS: REASONS, REASON_LABEL: REASON_LABEL, HOUR: HOUR, DAY: DAY,
    num: num, round2: round2, toMs: toMs, settingsWithDefaults: settingsWithDefaults, perSheet: perSheet,
    monthKey: monthKey, monthRange: monthRange, shiftMonth: shiftMonth, monthLabel: monthLabel, startOfDay: startOfDay,
    orderDate: orderDate, isSale: isSale, isAbandoned: isAbandoned, isPaymentLink: isPaymentLink, itemMagnets: itemMagnets, itemPrice: itemPrice, magnetsOf: magnetsOf,
    pricing: pricing, marketOf: marketOf, taxDate: taxDate, refundsOf: refundsOf, refundedTotal: refundedTotal, refundable: refundable, stripeFee: stripeFee, moneyFlow: moneyFlow, labelCost: labelCost,
    wasShipped: wasShipped, stage: stage, matchesTab: matchesTab, customerKey: customerKey, collectionOf: collectionOf,
    summarize: summarize, taxLines: taxLines, monthMetrics: monthMetrics, monthly: monthly, totalsOf: totalsOf, refundsByReason: refundsByReason, topItems: topItems,
    salesBetween: salesBetween, refundsBetween: refundsBetween, dailySales: dailySales, home: home, customers: customers,
    csvCell: csvCell, toCSV: toCSV, PLAN_CATALOG: PLAN_CATALOG, planProducts: planProducts, planSoFar: planSoFar, salesFor: salesFor
  };
});
