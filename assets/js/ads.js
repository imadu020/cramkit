/* CramKit — ad loader (fleet pattern).
   Adsterra website 6270521 (registered 11 Dec 2026, Approved) — the site's
   own invoke keys are pasted into ADS_CONFIG below exactly like sibling sites.
   page-top = 728x90 banner · in-content = 300x250 · page-bottom = Native banner.
   No popunder, no social bar — ever. Empty slots remove themselves. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'876f1ed25b8eb78e772cf191407795ea','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/876f1ed25b8eb78e772cf191407795ea/invoke.js\"></script>",
    "in-content": "<script>atOptions={'key':'764bca19e6fe261b0fec62f96db074ed','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/764bca19e6fe261b0fec62f96db074ed/invoke.js\"></script>",
    "page-bottom": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/795763ad7d9663178c39e2bc0456357e/invoke.js\"></script><div id=\"container-795763ad7d9663178c39e2bc0456357e\"></div>"
  },
  /* Smartlink (placement 32792823) — genuine-download hook ONLY (see
     noteGenuineDownload below); deliberately NOT rendered as a footer link. */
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
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-ad-slot")];
    if (!code) return false;
    var box = document.createElement("div");
    box.innerHTML = code;
    while (box.firstChild) slot.appendChild(box.firstChild);
    /* Adsterra codes are script tags — re-run them so they execute */
    slot.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    /* If nothing ever renders (blocked/empty fill), drop the reserved space */
    setTimeout(function () {
      var rendered = slot.querySelector("iframe") ||
        Array.prototype.some.call(slot.children, function (el) {
          return el.tagName !== "SCRIPT" && (el.children.length || el.textContent.trim());
        });
      if (!rendered) slot.remove();
    }, 18000);
    return true;
  }
  function run() {
    document.querySelectorAll("[data-ad-slot]").forEach(function (slot) {
      if (!fill(slot)) slot.remove();
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
