/* NOREL — navigation.js: sticky header, mobile menu, page transitions, hash handling */
(function () {
  "use strict";
  var header = document.querySelector(".site-header");
  var openBtn = document.getElementById("menu-open");
  var closeBtn = document.getElementById("menu-close");
  var menu = document.getElementById("mobile-menu");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ----- Header: solid once scrolled (matters for transparent-over-hero) ----- */
  function onScroll() {
    if (!header) return;
    header.classList.toggle("is-solid", window.scrollY > 40);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ----- Mobile menu ----- */
  if (openBtn && closeBtn && menu) {
    var outside = [document.getElementById("main"), header, document.querySelector(".site-footer")].filter(Boolean);
    var isOpen = false;

    function focusables() {
      return Array.prototype.slice.call(menu.querySelectorAll('a[href], button:not([disabled])'));
    }
    function setOpen(next, returnFocus) {
      isOpen = next;
      menu.classList.toggle("is-open", next);
      document.body.classList.toggle("is-menu-open", next);
      openBtn.setAttribute("aria-expanded", String(next));
      outside.forEach(function (el) { if (next) el.setAttribute("inert", ""); else el.removeAttribute("inert"); });
      if (next) {
        menu.removeAttribute("aria-hidden");
        closeBtn.focus({ preventScroll: true });
      } else {
        menu.setAttribute("aria-hidden", "true");
        if (returnFocus !== false) openBtn.focus({ preventScroll: true });
      }
    }
    menu.setAttribute("aria-hidden", "true");
    openBtn.addEventListener("click", function () { setOpen(true); });
    closeBtn.addEventListener("click", function () { setOpen(false); });
    document.addEventListener("keydown", function (e) {
      if (!isOpen) return;
      if (e.key === "Escape") { e.preventDefault(); setOpen(false); return; }
      if (e.key === "Tab") {                       // focus trap
        var f = focusables(); if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    menu.addEventListener("click", function (e) {
      var a = e.target.closest("a");
      if (a) setOpen(false, false);                // close after choosing a destination
    });
    window.addEventListener("resize", function () { if (isOpen && window.innerWidth > 900) setOpen(false, false); });
  }

  /* ----- Subtle page transitions between pages ----- */
  window.addEventListener("pageshow", function () { document.body.classList.remove("is-leaving"); });
  document.addEventListener("click", function (e) {
    if (reduce || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest("a[href]");
    if (!a || a.target === "_blank" || a.hasAttribute("download")) return;
    var url;
    try { url = new URL(a.href, location.href); } catch (_) { return; }
    if (url.origin !== location.origin || !/\.html?$|\/$/.test(url.pathname)) return;
    if (url.pathname === location.pathname && url.search === location.search) return;   // same page / hash jump
    e.preventDefault();
    document.body.classList.add("is-leaving");
    setTimeout(function () { location.href = url.href; }, 170);
  });

  /* ----- After images/fonts settle, re-align to a hash target so lazy content can't push it off-screen ----- */
  window.addEventListener("load", function () {
    if (!location.hash || location.hash.length < 2) return;
    var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (el && el.offsetParent !== null) el.scrollIntoView({ block: "start", behavior: "instant" });
  });
})();
