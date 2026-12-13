/* NOREL — testimonials.js: accessible, swipeable Client Stories carousel (illustrative content) */
(function () {
  "use strict";
  var root = document.querySelector("[data-carousel]");
  if (!root) return;

  var viewport = root.querySelector(".carousel__viewport");
  var track = root.querySelector(".carousel__track");
  var slides = Array.prototype.slice.call(root.querySelectorAll(".slide"));
  var dots = Array.prototype.slice.call(root.querySelectorAll(".dot"));
  var prev = root.querySelector("[data-prev]");
  var next = root.querySelector("[data-next]");
  var count = root.querySelector("[data-count]");
  var n = slides.length, i = 0;

  function pad(v) { return (v < 10 ? "0" : "") + v; }

  function go(idx) {
    i = (idx + n) % n;
    track.style.transform = "translateX(" + (-i * 100) + "%)";
    slides.forEach(function (s, k) {
      var active = k === i;
      s.classList.toggle("is-active", active);
      s.setAttribute("aria-hidden", String(!active));
      if (active) s.removeAttribute("inert"); else s.setAttribute("inert", "");
    });
    dots.forEach(function (d, k) {
      if (k === i) d.setAttribute("aria-current", "true"); else d.removeAttribute("aria-current");
    });
    if (count) count.textContent = pad(i + 1) + " / " + pad(n);
  }

  prev && prev.addEventListener("click", function () { go(i - 1); });
  next && next.addEventListener("click", function () { go(i + 1); });
  dots.forEach(function (d, k) { d.addEventListener("click", function () { go(k); }); });

  root.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") { e.preventDefault(); go(i - 1); }
    else if (e.key === "ArrowRight") { e.preventDefault(); go(i + 1); }
  });

  /* Swipe / drag (touch-action: pan-y keeps vertical scroll natural) */
  var down = false, sx = 0, sy = 0, dx = 0, intent = false;
  viewport.addEventListener("pointerdown", function (e) {
    if (e.pointerType === "mouse" && e.button !== 0) return;
    down = true; intent = false; sx = e.clientX; sy = e.clientY; dx = 0;
  });
  viewport.addEventListener("pointermove", function (e) {
    if (!down) return;
    var mx = e.clientX - sx, my = e.clientY - sy;
    if (!intent) {
      if (Math.abs(mx) > 8 && Math.abs(mx) > Math.abs(my)) { intent = true; root.classList.add("is-dragging"); viewport.setPointerCapture(e.pointerId); }
      else return;
    }
    dx = mx;
    var w = viewport.getBoundingClientRect().width || 1;
    track.style.transform = "translateX(calc(" + (-i * 100) + "% + " + dx + "px))";
  });
  function release() {
    if (!down) return;
    down = false;
    root.classList.remove("is-dragging");
    if (intent) {
      var w = viewport.getBoundingClientRect().width || 1;
      if (Math.abs(dx) > Math.min(80, w * 0.15)) go(dx < 0 ? i + 1 : i - 1); else go(i);
    }
    intent = false;
  }
  viewport.addEventListener("pointerup", release);
  viewport.addEventListener("pointercancel", release);

  go(0);
})();
