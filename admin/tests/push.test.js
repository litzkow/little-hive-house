/* Run: node --test admin/tests/ — the phone notifications in the app (admin-more.js pushSelfCheck, sw.js): a phone that
   already allowed notifications checks in with the server every time the app opens, and subscribes again by itself
   when the browser lost its subscription or it was made with an old key. */
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ADMIN = path.join(__dirname, '..');
const KEY = Buffer.from([4, ...Array(64).fill(7)]).toString('base64url');
const OLDKEY = Buffer.from([4, ...Array(64).fill(9)]).toString('base64url');

function load({ permission = 'granted', existing = null, subscribeFails = false, server = {}, had = false } = {}) {
  const calls = [], toasts = [], listeners = {}, store = new Map(had ? [['lhh-push-on', '1']] : []);
  const body = { children: [], appendChild(el) { this.children.push(el); el.isConnected = true; } };
  const byId = {};
  const mkSub = (endpoint, key) => ({ endpoint, options: { applicationServerKey: Uint8Array.from(Buffer.from(key, 'base64url')).buffer },
    toJSON() { return { endpoint, keys: { p256dh: 'B'.repeat(87), auth: 'a'.repeat(22) } }; }, unsubscribe: async function () { pm.current = null; this.gone = true; return true; } });
  const pm = {
    current: existing ? mkSub(existing.endpoint, existing.key || KEY) : null, made: 0,
    async getSubscription() { return this.current; },
    async subscribe(o) { if (subscribeFails) { const e = new Error('needs a tap'); e.name = 'NotAllowedError'; throw e; } this.made++; this.current = mkSub(`https://web.push.apple.com/new${this.made}`, Buffer.from(o.applicationServerKey).toString('base64url')); return this.current; },
  };
  const document = {
    hidden: false, body,
    addEventListener: (t, fn) => { (listeners[t] = listeners[t] || []).push(fn); },
    getElementById: (id) => byId[id] || null,
    createElement: () => { const el = { set id(v) { byId[v] = el; this._id = v; }, get id() { return this._id; }, setAttribute() {}, remove() { delete byId[el._id]; el.isConnected = false; }, innerHTML: '' }; return el; },
    querySelector: () => null, querySelectorAll: () => [],
  };
  const S = { admin: true, user: { displayName: 'Karina Barretto', email: 'k@x.com' }, settings: {} };
  const h = new Proxy({
    esc: (s) => String(s == null ? '' : s), icon: () => '', toast: (m) => toasts.push(m), friendlyError: (e) => e.message, busy() {}, ago: () => 'agora',
    call: async (name, data) => {
      calls.push({ name, ...data });
      if (data.action === 'key') return { publicKey: KEY };
      if (data.action === 'check') return { subscribed: true, prefs: { orders: true }, restored: !!server.restored, why: server.why || '' };
      if (data.action === 'log') return { phones: [], events: [] };
      return { ok: true, prefs: {} };
    },
  }, { get: (t, k) => (k in t ? t[k] : () => '') });
  const win = {
    LHHAdmin: { S, R: {}, h, ACT: {}, VIEWS: {}, parseHash: () => ({ view: 'home' }) },
    crypto: { getRandomValues: (b) => { for (let i = 0; i < b.length; i++) b[i] = i * 7; return b; } },
    matchMedia: () => ({ matches: true }), PushManager: function () {},
  };
  const ctx = {
    window: win, document, console, setTimeout, clearTimeout, Promise, Uint8Array, Date, Object, Array, String, Number, JSON, Math, RegExp, Error, encodeURIComponent,
    atob: (s) => Buffer.from(s, 'base64').toString('binary'),
    localStorage: { getItem: (k) => (store.has(k) ? store.get(k) : null), setItem: (k, v) => store.set(k, String(v)), removeItem: (k) => store.delete(k) },
    navigator: { userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X)', platform: 'iPhone', maxTouchPoints: 5, standalone: true,
      serviceWorker: { ready: Promise.resolve({ pushManager: pm }), addEventListener: (t, fn) => { (listeners['sw:' + t] = listeners['sw:' + t] || []).push(fn); } } },
    Notification: { permission },
    location: { hash: '', href: 'https://littlehivehouse.com/admin/' },
  };
  ctx.window.Notification = ctx.Notification; ctx.window.navigator = ctx.navigator;
  ctx.self = ctx.window;
  vm.createContext(ctx);
  // the views check 'serviceWorker' in navigator / 'PushManager' in window / 'Notification' in window
  vm.runInContext(fs.readFileSync(path.join(ADMIN, 'admin-more.js'), 'utf8').replace("'PushManager' in window", "'PushManager' in window || true"), ctx, { filename: 'admin-more.js' });
  return { A: win.LHHAdmin, calls, toasts, pm, store, byId, listeners };
}

test('opening the app: the server still has this phone, nothing changes and nothing pops up', async () => {
  const t = load({ existing: { endpoint: 'https://web.push.apple.com/abc' } });
  const r = await t.A.pushSelfCheck('open');
  assert.equal(r.restored, false);
  const check = t.calls.find((c) => c.action === 'check');
  assert.equal(check.subscription.endpoint, 'https://web.push.apple.com/abc');
  assert.equal(check.device, 'iPhone');
  assert.match(check.deviceId, /^[A-Za-z0-9_-]{8,64}$/);
  assert.equal(check.name, 'Karina');
  assert.equal(check.prefs, undefined, 'a check never overwrites the choices');
  assert.equal(t.pm.made, 0);
  assert.equal(t.toasts.length, 0);
  // the same id every time (kept on the phone)
  await t.A.pushSelfCheck('open');
  assert.equal(t.calls.filter((c) => c.action === 'check')[1].deviceId, check.deviceId);
});

test('the browser lost the subscription: it subscribes again by itself and says so', async () => {
  const t = load({ existing: null });
  const r = await t.A.pushSelfCheck('open');
  assert.ok(r);
  assert.equal(t.pm.made, 1);
  assert.equal(t.calls.find((c) => c.action === 'check').subscription.endpoint, 'https://web.push.apple.com/new1');
  assert.match(t.toasts[0], /turned back on/);
  assert.equal(t.store.get('lhh-push-on'), '1');
});

test('the server lost it (Apple dropped it): the check puts it back and the app says so', async () => {
  const t = load({ existing: { endpoint: 'https://web.push.apple.com/abc' }, server: { restored: true } });
  await t.A.pushSelfCheck('open');
  assert.equal(t.pm.made, 0);
  assert.match(t.toasts[0], /turned back on/);
});

test('a subscription made with an old key is replaced with one for the current key', async () => {
  const t = load({ existing: { endpoint: 'https://web.push.apple.com/old', key: OLDKEY } });
  await t.A.pushSelfCheck('open');
  assert.equal(t.pm.made, 1);
  assert.equal(t.calls.find((c) => c.action === 'check').subscription.endpoint, 'https://web.push.apple.com/new1');
});

test('the phone wants a tap to subscribe again: a bar on top offers it; no permission asked by itself', async () => {
  const t = load({ existing: null, subscribeFails: true, had: true });
  const r = await t.A.pushSelfCheck('open');
  assert.equal(r, null);
  assert.ok(t.byId['push-banner'], 'the bar is shown');
  assert.match(t.byId['push-banner'].innerHTML, /data-act="notifOn"/);
  assert.equal(t.calls.filter((c) => c.action === 'check').length, 0);
});

test('never allowed on this phone: nothing happens; allowed before and now blocked: the bar explains the iPhone setting', async () => {
  let t = load({ permission: 'default' });
  assert.equal(await t.A.pushSelfCheck('open'), null);
  assert.equal(t.calls.length, 0);
  assert.equal(t.byId['push-banner'], undefined);
  t = load({ permission: 'denied', had: true });
  await t.A.pushSelfCheck('open');
  assert.match(t.byId['push-banner'].innerHTML, /Settings › Notifications › Hive Admin/);
});

test('coming back to the app checks again only after 30 minutes', async () => {
  const t = load({ existing: { endpoint: 'https://web.push.apple.com/abc' } });
  await t.A.pushSelfCheck('open');
  await t.A.pushSelfCheck('back');
  assert.equal(t.calls.filter((c) => c.action === 'check').length, 1);
});

test('admin.js runs the check when the app opens; sw.js keeps the daily check silent and passes subscription changes on', async () => {
  assert.match(fs.readFileSync(path.join(ADMIN, 'admin.js'), 'utf8'), /pushSelfCheck\('open'\)/);
  const handlers = {}, shown = [], posted = [];
  const self = {
    location: new URL('https://littlehivehouse.com/admin/sw.js'), registration: { scope: 'https://littlehivehouse.com/admin/', showNotification: async (title, opts) => { shown.push({ title, opts }); } },
    addEventListener: (t, fn) => { handlers[t] = fn; }, skipWaiting: async () => {}, clients: { claim: async () => {}, matchAll: async () => [{ postMessage: (m) => posted.push(m) }] },
  };
  const ctx = { self, caches: {}, fetch: async () => ({}), URL, Promise, Date, module: undefined };
  vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(path.join(ADMIN, 'sw.js'), 'utf8'), ctx);
  let done;
  handlers.push({ data: { json: () => ({ title: '🐝 Notificações em dia', body: 'ok', tag: 'push-check', silent: true }) }, waitUntil: (p) => { done = p; } });
  await done;
  assert.equal(shown[0].opts.silent, true);
  assert.equal(shown[0].opts.renotify, false);
  handlers.pushsubscriptionchange({ waitUntil: (p) => { done = p; } });
  await done;
  assert.deepEqual(JSON.parse(JSON.stringify(posted)), [{ type: 'hive-push-changed' }]);
});
