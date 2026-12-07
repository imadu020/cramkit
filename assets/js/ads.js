/* CramKit ads — fleet pattern. ALL KEYS ARE EMPTY PLACEHOLDERS until the site is
   registered with Adsterra in the launch chain (see CHAIN_OWED.md). No key is
   invented. Empty slots remove themselves, so nothing renders until real keys land. */
var ADS_CONFIG = {
  slots: {
    "page-top":    { key: "", format: "728x90" },
    "in-content":  { key: "", format: "300x250" },
    "page-bottom": { key: "", format: "native" }
  },
  smartlink: "" /* paste the real Adsterra Smartlink (direct link) URL here when issued */
};

/* Download-click hook (owner pattern): on a GENUINE download click, open the
   Smartlink once per session in a new tab. The download itself is never blocked,
   delayed or replaced. INERT while ADS_CONFIG.smartlink is empty. */
function noteGenuineDownload() {
  try {
    if (!ADS_CONFIG.smartlink) return;
    if (sessionStorage.getItem("ck-smartlink-opened")) return;
    sessionStorage.setItem("ck-smartlink-opened", "1");
    window.open(ADS_CONFIG.smartlink, "_blank", "noopener");
  } catch (e) { /* an ad must never break a download */ }
}
window.noteGenuineDownload = noteGenuineDownload;

/* Slot loader: only acts on slots with a real key; empty slots self-remove. */
(function () {
  function init() {
    document.querySelectorAll("[data-ad-slot]").forEach(function (el) {
      var cfg = ADS_CONFIG.slots[el.getAttribute("data-ad-slot")];
      if (!cfg || !cfg.key) { el.remove(); return; }
      var s = document.createElement("script");
      s.async = true;
      s.src = "https://www.highperformanceformat.com/" + cfg.key + "/invoke.js";
      el.appendChild(s);
      setTimeout(function () {
        if (!el.querySelector("iframe") && el.children.length <= 1) el.remove();
      }, 18000);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
