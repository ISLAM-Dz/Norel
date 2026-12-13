/* NOREL — main.js: config binding, scroll reveal, accordion, sub-navigation scroll spy */
(function () {
  "use strict";
  var cfg = window.NOREL_CONFIG || {};

  /* ----- Contact + social binding (single source of truth: config.js) ----- */
  var email = cfg.email || "";
  var subject = encodeURIComponent(cfg.emailSubject || "Renovation Inquiry — NOREL");
  document.querySelectorAll("[data-mailto]").forEach(function (a) {
    a.setAttribute("href", "mailto:" + email + "?subject=" + subject);
  });
  document.querySelectorAll("[data-email-text]").forEach(function (el) { el.textContent = email; });
  document.querySelectorAll("[data-social]").forEach(function (el) {
    var url = cfg.social && cfg.social[el.getAttribute("data-social")];
    if (!url) return;                                   // no URL configured → stays plain placeholder text
    var a = document.createElement("a");
    a.className = "social"; a.href = url; a.target = "_blank"; a.rel = "noopener noreferrer";
    a.textContent = el.textContent;
    el.replaceWith(a);
  });

  /* ----- Scroll reveal ----- */
  var items = document.querySelectorAll("[data-reveal]");
  if (!("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
      });
    }, { threshold: 0.08, rootMargin: "0px 0px -4% 0px" });
    items.forEach(function (el) { io.observe(el); });
  }

  /* ----- Accessible accordion (button + region, animated, single-open) ----- */
  document.querySelectorAll("[data-accordion]").forEach(function (acc) {
    var btns = Array.prototype.slice.call(acc.querySelectorAll(".acc-btn"));
    function set(btn, open) {
      var panel = document.getElementById(btn.getAttribute("aria-controls"));
      btn.setAttribute("aria-expanded", String(open));
      panel.classList.toggle("is-open", open);
      if (open) panel.removeAttribute("inert"); else panel.setAttribute("inert", "");
    }
    btns.forEach(function (btn, i) {
      set(btn, false);
      btn.addEventListener("click", function () {
        var willOpen = btn.getAttribute("aria-expanded") !== "true";
        btns.forEach(function (b) { if (b !== btn) set(b, false); });
        set(btn, willOpen);
      });
      btn.addEventListener("keydown", function (e) {      // arrow-key movement between headings
        var k = e.key, n = btns.length, t = null;
        if (k === "ArrowDown") t = btns[(i + 1) % n];
        else if (k === "ArrowUp") t = btns[(i - 1 + n) % n];
        else if (k === "Home") t = btns[0];
        else if (k === "End") t = btns[n - 1];
        if (t) { e.preventDefault(); t.focus(); }
      });
    });
    var d = acc.getAttribute("data-default-open");
    if (d !== null && btns[+d]) set(btns[+d], true);
  });

  /* ----- Sub-navigation scroll spy (services / approach) ----- */
  var subnav = document.querySelector(".subnav");
  if (subnav && "IntersectionObserver" in window) {
    var links = Array.prototype.slice.call(subnav.querySelectorAll('a[href^="#"]'));
    var map = {};
    links.forEach(function (a) { var t = document.getElementById(a.getAttribute("href").slice(1)); if (t) map[t.id] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (l) { l.classList.remove("is-active"); l.removeAttribute("aria-current"); });
        var a = map[en.target.id];
        if (a) {
          a.classList.add("is-active"); a.setAttribute("aria-current", "true");
          var list = a.parentElement.parentElement;
          if (list && list.scrollWidth > list.clientWidth) list.scrollTo({ left: a.offsetLeft - 24, behavior: "smooth" });
        }
      });
    }, { rootMargin: "-35% 0px -55% 0px" });
    Object.keys(map).forEach(function (id) { spy.observe(document.getElementById(id)); });
  }
})();
