/* NOREL — gallery.js: project detail image switcher (Alder House) */
(function () {
  "use strict";
  var root = document.querySelector("[data-project-gallery]");
  if (!root) return;
  var img = root.querySelector("[data-gallery-main]");
  var cap = root.querySelector("[data-gallery-caption]");
  var idx = root.querySelector("[data-gallery-index]");
  var thumbs = Array.prototype.slice.call(root.querySelectorAll(".thumb"));
  var total = thumbs.length;

  function show(btn) {
    thumbs.forEach(function (t) { t.setAttribute("aria-pressed", String(t === btn)); });
    var src = btn.getAttribute("data-src"), alt = btn.getAttribute("data-alt");
    var w = btn.getAttribute("data-w"), h = btn.getAttribute("data-h");
    var k = thumbs.indexOf(btn) + 1;
    img.style.opacity = "0";
    var pre = new Image();
    pre.onload = pre.onerror = function () {
      setTimeout(function () {
        img.src = src; img.alt = alt;
        if (w) img.width = +w; if (h) img.height = +h;
        img.style.opacity = "1";
      }, 160);
    };
    pre.src = src;
    if (cap) cap.textContent = btn.getAttribute("data-caption");
    if (idx) idx.textContent = (k < 10 ? "0" : "") + k + " / " + (total < 10 ? "0" : "") + total;
  }
  thumbs.forEach(function (t) { t.addEventListener("click", function () { show(t); }); });
})();
