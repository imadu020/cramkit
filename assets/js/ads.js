/* CramKit — ad loader (fleet pattern, fixed 16 Dec 2026).
   Existing Adsterra units only: page-top = 728x90 leader (below hero,
   desktop only), in-content = Native banner (below the tool / result),
   page-bottom = 300x250 banner (page end). One Native per page.
   No popunder, no social bar. Smartlink: genuine-download hook only. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'876f1ed25b8eb78e772cf191407795ea','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/876f1ed25b8eb78e772cf191407795ea/invoke.js\"></script>",
    "in-content": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/795763ad7d9663178c39e2bc0456357e/invoke.js\"></script><div id=\"container-795763ad7d9663178c39e2bc0456357e\"></div>",
    "page-bottom": "<script>atOptions={'key':'764bca19e6fe261b0fec62f96db074ed','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/764bca19e6fe261b0fec62f96db074ed/invoke.js\"></script>",
  },
  smartlink: "https://araplhn.org/4/63141a7425d1cb7c44ec010cd27f0e98"
};

/* Download-click hook (owner pattern): on a GENUINE download click — the
   deck-export JSON download in app.js — open the Smartlink once per session
   in a new tab. The download itself is never blocked, delayed or replaced.
   Activated 11 Dec 2026 by the real Smartlink URL above. */
function noteGenuineDownload() {
  try {
    if (!window.ADS_CONFIG.smartlink) return;
    if (sessionStorage.getItem("ck-smartlink-opened")) return;
    sessionStorage.setItem("ck-smartlink-opened", "1");
    window.open(window.ADS_CONFIG.smartlink, "_blank", "noopener");
  } catch (e) { /* an ad must never break a download */ }
}
window.noteGenuineDownload = noteGenuineDownload;

/* Slot loader: only acts on slots with a real code; empty slots self-remove.
   Code nodes are appended as DIRECT children of the slot so the CSS space
   reserves ([data-ad-slot]:has(>script) min-heights) hold from injection
   through iframe load — no layout shift. */

/* Loader (16 Dec 2026 fix, fleet pattern from image-tools):
   - Slots load ONE AT A TIME. Banner units share the global `atOptions`;
     injecting them together let a later unit's config overwrite an earlier
     one before its script ran, so at most one banner could show.
   - The "Advertisement" label appears only when an ad actually fills
     (CSS hides .ad-label until the slot gains .filled).
   - A slot whose ad never fills removes itself after 20s (the old 4.5s
     window deleted slow-filling ads on mobile connections).
   - A slot hidden at this viewport (728px leader on phones, side rail
     below its breakpoint) is not loaded at all — no invisible impressions.
   - One Native container per page: a duplicate container id is skipped. */
(function () {
  var cfg = window.ADS_CONFIG;
  if (!cfg || !cfg.slots) return;
  function run() {
    var queue = Array.prototype.slice.call(
      document.querySelectorAll(".ad-slot[data-slot], .ad-slot[data-ad-slot]"));
    var seenContainers = {};
    function slotName(el) {
      return el.getAttribute("data-slot") || el.getAttribute("data-ad-slot");
    }
    function filled(el) {
      var ok = false;
      el.querySelectorAll("iframe").forEach(function (f) {
        if (f.offsetHeight > 0) ok = true;
      });
      if (ok) return true;
      el.querySelectorAll("[id^='container-']").forEach(function (c) {
        if (c.childElementCount > 0 && c.offsetHeight > 0) ok = true;
      });
      if (ok) return true;
      return el.querySelectorAll("*").length > (el._adBaseline || 0) + 2;
    }
    function watch(el) {
      var tries = 0;
      var t = setInterval(function () {
        tries++;
        if (filled(el)) {
          el.classList.add("filled");
          clearInterval(t);
        } else if (tries >= 40) { /* 20s */
          clearInterval(t);
          el.remove();
        }
      }, 500);
    }
    function loadNext() {
      var el = queue.shift();
      if (!el) return;
      var code = cfg.slots[slotName(el)];
      if (!code) {
        var rail = el.closest ? el.closest(".ad-rail") : null;
        if (rail) rail.remove(); else el.remove();
        loadNext();
        return;
      }
      if (getComputedStyle(el).display === "none" || el.getClientRects().length === 0) {
        loadNext();
        return;
      }
      var cid = code.match(/container-([0-9a-f]{32})/);
      if (cid && seenContainers[cid[1]]) { el.remove(); loadNext(); return; }
      if (cid) seenContainers[cid[1]] = true;
      var label = document.createElement("div");
      label.className = "ad-label";
      label.textContent = "Advertisement";
      var body = document.createElement("div");
      body.className = "ad-body";
      body.innerHTML = code;
      el.appendChild(label);
      el.appendChild(body);
      el._adBaseline = el.querySelectorAll("*").length;
      watch(el);
      var scripts = Array.prototype.slice.call(body.querySelectorAll("script"));
      (function runScript() {
        var old = scripts.shift();
        if (!old) { loadNext(); return; }
        var s = document.createElement("script");
        for (var i = 0; i < old.attributes.length; i++) {
          s.setAttribute(old.attributes[i].name, old.attributes[i].value);
        }
        if (old.textContent) s.textContent = old.textContent;
        var advanced = false;
        function advance() { if (!advanced) { advanced = true; runScript(); } }
        if (s.src) {
          s.onload = advance;
          s.onerror = advance;
          setTimeout(advance, 4000);
        }
        old.replaceWith(s);
        if (!s.src) advance();
      })();
    }
    loadNext();
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
