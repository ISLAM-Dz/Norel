/* NOREL — sliders.js: independent before/after comparison sliders
   Markup contract: .compare[data-compare] > img.compare__before + img.compare__after (clipped) + handle.
   Each instance keeps its own state; nothing is shared between sliders. */
(function () {
  "use strict";

  function init(root) {
    var pos = 50, dragging = false, startX = 0, startY = 0, startPos = 50, pointerType = "mouse", moved = false, intent = false;

    function clamp(v) { return Math.max(0, Math.min(100, v)); }
    function render() {
      root.style.setProperty("--pos", pos + "%");
      root.setAttribute("aria-valuenow", String(Math.round(pos)));
      root.setAttribute("aria-valuetext", "Before image " + Math.round(pos) + "% visible, after image " + Math.round(100 - pos) + "% visible");
    }
    function set(v) { pos = clamp(v); render(); root.classList.add("has-interacted"); }
    function pctFromX(clientX) {
      var r = root.getBoundingClientRect();
      return r.width ? ((clientX - r.left) / r.width) * 100 : pos;
    }

    root.addEventListener("pointerdown", function (e) {
      if (e.button !== undefined && e.button !== 0) return;
      pointerType = e.pointerType; startX = e.clientX; startY = e.clientY; startPos = pos; moved = false; intent = false;
      if (pointerType === "mouse") {                    // mouse: jump to pointer, then drag
        dragging = true; root.setPointerCapture(e.pointerId); root.classList.add("is-dragging");
        set(pctFromX(e.clientX)); e.preventDefault(); root.focus({ preventScroll: true });
      } else { dragging = true; root.setPointerCapture(e.pointerId); }   // touch/pen: wait for horizontal intent
    });
    root.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      if (pointerType === "mouse") { set(pctFromX(e.clientX)); return; }
      var dx = e.clientX - startX, dy = e.clientY - startY;
      if (!intent) {
        if (Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(dy)) { intent = true; root.classList.add("is-dragging"); }
        else return;
      }
      moved = true;
      var w = root.getBoundingClientRect().width || 1;
      set(startPos + (dx / w) * 100);                     // finger-relative: no jump on touch
    });
    function end(e) {
      if (!dragging) return;
      dragging = false; root.classList.remove("is-dragging");
      if (pointerType !== "mouse" && !moved && e && e.type === "pointerup" &&
          Math.abs(e.clientX - startX) < 6 && Math.abs(e.clientY - startY) < 6) {
        set(pctFromX(e.clientX));                         // a simple tap moves the divider
      }
      try { root.releasePointerCapture(e.pointerId); } catch (_) {}
    }
    root.addEventListener("pointerup", end);
    root.addEventListener("pointercancel", end);
    root.addEventListener("lostpointercapture", function () { dragging = false; root.classList.remove("is-dragging"); });
    root.addEventListener("dragstart", function (e) { e.preventDefault(); });

    root.addEventListener("keydown", function (e) {
      var step = e.shiftKey ? 10 : 5, handled = true;
      switch (e.key) {
        case "ArrowLeft": case "ArrowDown": set(pos - step); break;
        case "ArrowRight": case "ArrowUp": set(pos + step); break;
        case "PageDown": set(pos - 10); break;
        case "PageUp": set(pos + 10); break;
        case "Home": set(0); break;
        case "End": set(100); break;
        default: handled = false;
      }
      if (handled) e.preventDefault();
    });

    render();
  }

  document.querySelectorAll("[data-compare]").forEach(init);
})();
