/* Home page only (16 Dec 2026): the magnets at the top can be picked up and moved, the line that turns a photo into a
   magnet, and the sections that come in gently while scrolling. Everything works without this file too: the magnets are
   plain links, the line stays in the middle, and nothing is hidden. */
(function () {
  "use strict";
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var html = document.documentElement;

  // ---------- the fridge at the top: drag a magnet, or click it to open its page
  (function () {
    var door = document.querySelector(".hx-door");
    if (!door) return;
    var top = 20;
    door.querySelectorAll("li").forEach(function (li) {
      var a = li.querySelector("a"), x = 0, y = 0, sx, sy, ox, oy, on = false, moved = false;
      a.addEventListener("pointerdown", function (e) {
        if (e.button) return;
        on = true; moved = false; sx = e.clientX; sy = e.clientY; ox = x; oy = y;
      });
      a.addEventListener("pointermove", function (e) {
        if (!on) return;
        var dx = e.clientX - sx, dy = e.clientY - sy;
        if (!moved) {
          if (Math.abs(dx) + Math.abs(dy) < 7) return;
          moved = true; li.style.zIndex = ++top; li.classList.add("held");
          try { a.setPointerCapture(e.pointerId); } catch (err) {}
        }
        // a magnet never leaves the picture
        var h = door.closest(".hx").getBoundingClientRect(), r = li.getBoundingClientRect();
        var bx = r.left - x, by = r.top - y;
        x = Math.max(h.left + 6 - bx, Math.min(h.right - 6 - r.width - bx, ox + dx));
        y = Math.max(h.top + 6 - by, Math.min(h.bottom - 6 - r.height - by, oy + dy));
        li.style.setProperty("--mx", x + "px"); li.style.setProperty("--my", y + "px");
      });
      function drop() { on = false; li.classList.remove("held"); }
      a.addEventListener("pointerup", drop);
      a.addEventListener("pointercancel", drop);
      a.addEventListener("click", function (e) { if (moved) { e.preventDefault(); moved = false; } });
      a.addEventListener("dragstart", function (e) { e.preventDefault(); });
    });
  })();

  // ---------- "Your photos, on the fridge": the photo on one side of the line, the magnet on the other
  (function () {
    var st = document.getElementById("st");
    if (!st) return;
    var range = st.querySelector("input"), imgs = st.querySelectorAll("img"), mag = st.querySelector(".st-mag"), go = document.getElementById("st-go");
    var chips = document.querySelectorAll(".st-chip"), now = chips[0], touched = false, raf = 0;
    function set(p) { p = Math.max(0, Math.min(100, p)); st.style.setProperty("--p", p + "%"); range.value = p; st.classList.toggle("no-l", p < 22); st.classList.toggle("no-r", p > 78); }
    // both pictures sit in exactly the same place, so the line turns one into the other
    function place() {
      var im = imgs[0], w = im.naturalWidth, h = im.naturalHeight, W = st.clientWidth, H = st.clientHeight;
      if (!w || !W) return;
      var fx = +now.getAttribute("data-x"), fy = +now.getAttribute("data-y");
      var s = Math.max(W / 2 / (fx * w), W / 2 / ((1 - fx) * w), H / 2 / (fy * h), H / 2 / ((1 - fy) * h));
      var l = W / 2 - fx * w * s, t = H / 2 - fy * h * s, side = Math.round(Math.min(W * .78, H * .74));
      mag.style.width = mag.style.height = side + "px";
      [[imgs[0], 0, 0], [imgs[1], (W - side) / 2, (H - side) / 2]].forEach(function (q) {
        q[0].style.cssText = "width:" + w * s + "px;height:" + h * s + "px;left:" + (l - q[1]) + "px;top:" + (t - q[2]) + "px;object-fit:fill;max-width:none";
      });
      st.classList.add("ready");
    }
    function sway(from, to, ms) {
      cancelAnimationFrame(raf);
      if (calm) { set(to); return; }
      var t0 = performance.now();
      (function step(t) {
        var k = Math.min(1, (t - t0) / ms), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
        set(from + (to - from) * e);
        if (k < 1 && !touched) raf = requestAnimationFrame(step);
      })(t0);
    }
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
        go.href = c.getAttribute("data-href");
        var pre = new Image();
        pre.onload = function () { imgs[1].src = imgs[0].src = pre.src; place(); touched = false; sway(96, 42, 1500); };
        pre.src = c.getAttribute("data-photo");
      });
    });
    set(50);
    if (window.IntersectionObserver && !calm) {
      var io = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { io.disconnect(); if (!touched) sway(98, 46, 1900); }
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
