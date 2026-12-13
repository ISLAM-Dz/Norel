/* NOREL — work.js: category filtering (Work page + Home selected projects) */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var LAYOUTS = ["a", "b", "c"];

  function initGroup(group) {
    var scope = document.querySelector(group.getAttribute("data-target"));
    if (!scope) return;
    var pills = Array.prototype.slice.call(group.querySelectorAll("[data-filter]"));
    var items = Array.prototype.slice.call(scope.querySelectorAll("[data-category]"));
    var countEl = document.querySelector(group.getAttribute("data-count") || "[data-none]");
    var emptyEl = scope.querySelector("[data-empty]");
    var assignLayouts = scope.hasAttribute("data-assign-layout");
    var current = "all", timer = null;

    function matches(item, f) { return f === "all" || item.getAttribute("data-category") === f; }

    function finalize(f) {
      var n = 0;
      items.forEach(function (it) {
        var show = matches(it, f);
        it.hidden = !show;
        it.classList.remove("is-filtering");
        if (show) { if (assignLayouts) it.setAttribute("data-layout", LAYOUTS[n % LAYOUTS.length]); n++; }
      });
      scope.classList.toggle("is-filtered", f !== "all" && scope.hasAttribute("data-collapse-on-filter"));
      if (countEl) countEl.innerHTML = "Showing <strong>" + n + "</strong> Concept Transformation" + (n === 1 ? "" : "s");
      if (emptyEl) emptyEl.style.display = n ? "none" : "block";
      return n;
    }

    function apply(f, animate) {
      current = f;
      pills.forEach(function (p) { p.setAttribute("aria-pressed", String(p.getAttribute("data-filter") === f)); });
      clearTimeout(timer);
      if (!animate || reduce) { finalize(f); return; }
      items.forEach(function (it) { if (!it.hidden) it.classList.add("is-filtering"); });   // fade out
      timer = setTimeout(function () {
        finalize(f);
        items.forEach(function (it) { if (!it.hidden) it.classList.add("is-filtering"); });
        requestAnimationFrame(function () { requestAnimationFrame(function () {
          items.forEach(function (it) { it.classList.remove("is-filtering"); });          // fade in
        }); });
      }, 230);
    }

    pills.forEach(function (p) {
      p.addEventListener("click", function () {
        var f = p.getAttribute("data-filter");
        if (f !== current) apply(f, true);
      });
    });

    // Deep links: if a hash points at a project hidden by the active filter, reset to ALL and bring it into view.
    function revealHash() {
      if (!location.hash || location.hash.length < 2) return;
      var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (!el || !scope.contains(el)) return;
      if (el.hidden) {
        apply("all", false);
        requestAnimationFrame(function () { el.scrollIntoView({ block: "start", behavior: "instant" }); });
      }
    }
    window.addEventListener("hashchange", revealHash);

    apply("all", false);
    revealHash();
    group._apply = apply;
  }

  document.querySelectorAll("[data-filter-group]").forEach(initGroup);
})();
