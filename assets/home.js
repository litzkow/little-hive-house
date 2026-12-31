/* Home page only (16 Dec 2026): the magnets at the top can be picked up and moved, the line that turns a photo into a
   magnet, and the sections that come in gently while scrolling. Everything works without this file too: the magnets are
   plain links, the line stays in the middle, and nothing is hidden. */
(function () {
  "use strict";
  if (/^(pt|es|fr|fil|vi|zh|ko|ru|ar)$/.test(window.LHH_LANG || "")) document.querySelectorAll("[data-hero]").forEach(function (i) { var h = i.getAttribute("data-hero"); if (/^assets\/[a-z0-9_\/-]+$/.test(h)) i.src = encodeURI(h + "-" + window.LHH_LANG + ".webp"); });
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var html = document.documentElement;

  // ---------- the fridge at the top: move the magnets anywhere on the door, or tap one to open its page (16 Dec 2026)
  //  - with a finger: hold a magnet for a moment (it lifts) and take it in any direction, or just pull it sideways;
  //    a quick swipe up or down is the page scrolling and never moves anything
  //  - a magnet stays where it is put, always on the door: not on the words, the wall, the round corner or the handle
  //  - a while after the last touch, or when the fridge leaves the screen, they all slide back to their places
  (function () {
    var door = document.querySelector(".hx-door");
    if (!door) return;
    var HOLD = 140, TIDY = 8000, top = 20, tidy = 0, held = null, all = [];

    /* where the door is in each picture, in parts of its width and height (kitchen-tall / kitchen-wide.webp) */
    function zone() {   /* the table (30 Dec 2026): anywhere on it, never on the words */
      var W = door.clientWidth, H = door.clientHeight, tall = W < H, hero = door.closest(".hx").getBoundingClientRect(), d = door.getBoundingClientRect();
      var z = tall ? { l: .02 * W, r: .98 * W, t: .56 * H, b: .99 * H }
                   : { l: .575 * W, r: .99 * W, t: hero.top - d.top + 30, b: .985 * H };
      if (document.documentElement.dir === "rtl") {
        var l = z.l; z.l = W - z.r; z.r = W - l; z.rtl = true;
        if (z.round) z.round[0] = W - z.round[0];
        if (z.knob) z.knob = [W - z.knob[2], z.knob[1], W - z.knob[0], z.knob[3]];
      }
      return z;
    }
    function between(v, a, b) { return Math.max(a, Math.min(b, v)); }

    function Magnet(li) {
      var a = li.querySelector("a"), me = { x: 0, y: 0 }, sx, sy, ox, oy, off = 0, moved = false;
      function put(x, y) { me.x = x; me.y = y; li.style.setProperty("--mx", x + "px"); li.style.setProperty("--my", y + "px"); }
      function glide(x, y, done) {
        clearTimeout(off); li.classList.add("back"); put(x, y);
        off = setTimeout(function () { li.classList.remove("back"); if (done) done(); }, calm ? 0 : 620);
      }
      /* the nearest place on the door */
      function fit(x, y) {
        var z = zone(), w = li.offsetWidth, h = li.offsetHeight, L = li.offsetLeft, T = li.offsetTop, l = z.l, r = z.r;
        y = between(T + y, z.t, z.b - h);
        if (z.round && y < z.round[1]) {   // the round corner at the top of the phone's fridge
          var k = (z.round[1] - y) / (z.round[1] - z.t);
          if (z.rtl) l += (z.round[0] - l) * k; else r -= (r - z.round[0]) * k;
        }
        return [between(L + x, l, r - w) - L, y - T];
      }
      /* let go over the handle: it slides to the nearest free spot */
      function settle() {
        var z = zone(), k = z.knob, w = li.offsetWidth, h = li.offsetHeight, X = li.offsetLeft + me.x, Y = li.offsetTop + me.y;
        if (!k || X >= k[2] || X + w <= k[0] || Y >= k[3] || Y + h <= k[1]) return;
        var up = Y + h - k[1], side = z.rtl ? X + w - k[0] : k[2] - X;
        var p = side < up ? fit(me.x + (z.rtl ? -side : side), me.y) : fit(me.x, me.y - up);
        glide(p[0], p[1]);
      }
      me.home = function (wait) {
        if (!me.x && !me.y) return;
        setTimeout(function () { if (held !== me) glide(0, 0, function () { li.style.zIndex = ""; }); }, wait);
      };
      me.reset = function () { clearTimeout(off); li.classList.remove("back", "held"); li.style.zIndex = ""; put(0, 0); };
      function start(cx, cy) { sx = cx; sy = cy; moved = false; }
      function lift() {
        if (held) return;
        clearTimeout(tidy); clearTimeout(off);
        if (li.classList.contains("back")) {   // caught on its way: it stays under the finger
          var m = new DOMMatrix(getComputedStyle(li).transform); li.classList.remove("back"); put(m.m41, m.m42);
        }
        held = me; ox = me.x; oy = me.y; li.style.zIndex = ++top; li.classList.add("held");
      }
      function drag(cx, cy) { var p = fit(ox + cx - sx, oy + cy - sy); moved = true; put(p[0], p[1]); }
      function drop() {
        if (held !== me) return;
        held = null; li.classList.remove("held"); settle(); later();
      }

      // ----- a finger (touch events: only they can tell the page not to scroll once the magnet is lifted)
      var hold = 0, dead = false;
      a.addEventListener("touchstart", function (e) {
        clearTimeout(hold);
        if (e.touches.length > 1) { dead = true; drop(); return; }
        dead = false; start(e.touches[0].clientX, e.touches[0].clientY);
        hold = setTimeout(lift, HOLD);
      }, { passive: true });
      a.addEventListener("touchmove", function (e) {
        if (dead) return;
        var t = e.touches[0], dx = Math.abs(t.clientX - sx), dy = Math.abs(t.clientY - sy);
        if (held !== me) {
          if (dx < 7 && dy < 7) return;                                     // a tap shakes a little
          clearTimeout(hold);
          if (dy >= dx) { dead = true; return; }                            // a quick swipe: the page scrolls
          lift();
        } else if (!moved && dx < 4 && dy < 4) { e.preventDefault(); return; }
        if (!e.cancelable) { dead = true; drop(); return; }                 // the page is already scrolling
        e.preventDefault(); drag(t.clientX, t.clientY);
      }, { passive: false });
      a.addEventListener("touchend", function (e) {
        clearTimeout(hold);
        if (held === me && moved) e.preventDefault();                       // moved, not tapped: don't open the page
        drop();
      }, { passive: false });
      a.addEventListener("touchcancel", function () { clearTimeout(hold); dead = true; drop(); });
      a.addEventListener("contextmenu", function (e) { if (held === me || e.pointerType === "touch") e.preventDefault(); });

      // ----- a mouse or a pen
      var on = false;
      a.addEventListener("pointerdown", function (e) { if (e.pointerType === "touch" || e.button) return;
        on = true; start(e.clientX, e.clientY);
        try { a.setPointerCapture(e.pointerId); } catch (err) {}            // a fast mouse doesn't leave the magnet behind
      });
      a.addEventListener("pointermove", function (e) {
        if (!on) return;
        if (held !== me) {
          if (Math.abs(e.clientX - sx) + Math.abs(e.clientY - sy) < 6) return;
          lift();
        }
        drag(e.clientX, e.clientY);
      });
      function up() { if (on) { on = false; drop(); } }
      a.addEventListener("pointerup", up);
      a.addEventListener("pointercancel", up);
      a.addEventListener("click", function (e) { if (moved) { e.preventDefault(); moved = false; } });
      a.addEventListener("dragstart", function (e) { e.preventDefault(); });
      return me;
    }

    function clean() { if (!held) all.forEach(function (m, i) { m.home(i * 50); }); }
    function later() { clearTimeout(tidy); tidy = setTimeout(clean, TIDY); }
    door.querySelectorAll("li").forEach(function (li) { all.push(Magnet(li)); });
    if (window.IntersectionObserver) new IntersectionObserver(function (es) { if (!es[0].isIntersecting) { clearTimeout(tidy); if (!held) all.forEach(function (m) { m.reset(); }); } }).observe(door);
    var width = innerWidth;   // turned or folded phone: another picture, so back to the places (not when Safari's bar hides)
    addEventListener("resize", function () { if (innerWidth !== width) { width = innerWidth; held = null; all.forEach(function (m) { m.reset(); }); } });
  })();

  // ---------- "Your photos, on the fridge": the photo on one side of the line, the magnet on the other
  (function () {
    var st = document.getElementById("st");
    if (!st) return;
    var range = st.querySelector("input"), imgs = st.querySelectorAll(".st-before img, .st-mag img"), mag = st.querySelector(".st-mag"), hand = st.querySelector(".st-hand img"), go = document.getElementById("st-go");
    var chips = document.querySelectorAll(".st-chip"), now = chips[0], touched = false, raf = 0;
    // the button opens the photo page with the frame of that occasion: addresses written here, never read from the page
    var FRAMES = {
      instant: "photo-magnets.html?frame=instant#custom", wedding: "photo-magnets.html?frame=wedding#custom",
      white: "photo-magnets.html?frame=white#custom", postcard: "photo-magnets.html?frame=postcard#custom"
    };
    function set(p) { p = Math.max(0, Math.min(100, p)); st.style.setProperty("--p", p + "%"); range.value = p; st.classList.toggle("no-l", p < 22); st.classList.toggle("no-r", p > 78); real(p <= 14); }
    // once the line has passed, the camera steps back: the magnet goes down to its real size, 2 x 2 inches
    var step = 0;
    function real(on) {
      clearTimeout(step);
      if (!on) { st.classList.remove("real"); return; }
      step = setTimeout(function () { st.classList.add("real"); }, 450);
    }
    // both pictures sit in exactly the same place, so the line turns one into the other
    function place() {
      var im = imgs[0], w = im.naturalWidth, h = im.naturalHeight, W = st.clientWidth, H = st.clientHeight;
      if (!w || !W) return;
      // the square of the photo that becomes the magnet (left, top, side): it never cuts a head
      var b = now.getAttribute("data-box").split(",").map(Number), s = Math.max(W / w, H / h), side = b[2] * s;
      // the magnet goes as close to the middle as the photo allows, and the photo always fills the picture
      function fit(size, from, len) { return Math.max(size - (len - from) * s, Math.min(from * s, (size - side) / 2)); }
      var mx = fit(W, b[0], w), my = fit(H, b[1], h);
      // the real size: in the picture with the hand (1536 x 1024), 2 inches are 350 px, right beside the first finger
      var q = Math.max(W / 1536, H / 1024), hx = Math.max(W - 1536 * q, Math.min(0, W * .4 - 752 * q)), hy = (H - 1024 * q) / 2;
      var cx = 752 * q + hx, cy = 590 * q + hy, v = st.style;
      hand.style.width = 1536 * q + "px"; hand.style.height = 1024 * q + "px"; hand.style.left = hx + "px"; hand.style.top = hy + "px";
      v.setProperty("--real", (350 * q / side).toFixed(4)); v.setProperty("--zoom", (side / (350 * q)).toFixed(4));
      v.setProperty("--ox", 752 * q + "px"); v.setProperty("--oy", 590 * q + "px");
      v.setProperty("--dx", mx + side / 2 - cx + "px"); v.setProperty("--dy", my + side / 2 - cy + "px");
      mag.style.cssText = "position:absolute;left:" + mx + "px;top:" + my + "px;width:" + side + "px;height:" + side + "px";
      [[imgs[0], mx, my], [imgs[1], 0, 0]].forEach(function (q) {
        q[0].style.cssText = "width:" + w * s + "px;height:" + h * s + "px;left:" + (q[1] - b[0] * s) + "px;top:" + (q[2] - b[1] * s) + "px;object-fit:fill;max-width:none";
      });
      st.classList.add("ready");
    }
    function glide(from, to, ms, then) {
      cancelAnimationFrame(raf); clearTimeout(rest);
      if (calm) { set(to); return; }
      var t0 = performance.now();
      (function next(t) {
        if (touched) return;
        var k = Math.min(1, Math.max(0, (t - t0) / ms)), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
        set(from + (to - from) * e);
        if (k < 1) raf = requestAnimationFrame(next); else if (then) rest = setTimeout(then, 1300);
      })(t0);
    }
    var rest = 0;
    // half photo, half magnet for a moment, then the whole magnet at its real size
    function sway() { glide(98, 45, 1700, function () { glide(45, 7, 1300); }); }
    imgs[0].addEventListener("load", place);
    if (imgs[0].complete) place();
    if (window.ResizeObserver) new ResizeObserver(place).observe(st); else addEventListener("resize", place);
    range.addEventListener("input", function () { touched = true; set(+range.value); });
    // with a mouse the line just follows it
    st.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse") return;
      touched = true;
      var r = st.getBoundingClientRect(); set((e.clientX - r.left) / r.width * 100);
    });
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        now = c;
        chips.forEach(function (o) { o.setAttribute("aria-pressed", o === c ? "true" : "false"); });
        go.href = FRAMES[c.getAttribute("data-frame")] || FRAMES.instant;
        var pre = new Image();
        pre.onload = function () { imgs[1].src = imgs[0].src = pre.src; place(); touched = false; sway(); };
        pre.src = c.getAttribute("data-photo");
      });
    });
    set(50);
    if (window.IntersectionObserver && !calm) {
      var io = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { io.disconnect(); if (!touched) sway(); }
      }, { threshold: .55 });
      io.observe(st);
    }
  })();

  // ---------- sections come in gently (only what is still below the screen, so nothing blinks)
  if (window.IntersectionObserver && !calm) {
    var els = document.querySelectorAll(".door-grid > li, .story-copy, .st, .section-head, .lit-cols > li, .products.lit > li, .gift-pics > li, main .band, .about-seal > *");
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        io2.unobserve(e.target);
        e.target.classList.add("rv-in");
        setTimeout(function () { e.target.classList.remove("rv", "rv-in"); e.target.style.removeProperty("--d"); }, 1100);
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) {
      if (el.getBoundingClientRect().top < innerHeight) return;
      var i = el.parentNode.tagName === "UL" ? Array.prototype.indexOf.call(el.parentNode.children, el) : 0;
      el.style.setProperty("--d", (i % 4) * 70 + "ms");
      el.classList.add("rv"); io2.observe(el);
    });
  }
})();
