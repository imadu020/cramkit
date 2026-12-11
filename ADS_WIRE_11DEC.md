# Adsterra wiring — 11 Dec 2026

Adsterra website **6270521** (cramkit.pages.dev, Approved). Keys wired
into `assets/js/ads.js` `ADS_CONFIG`:

- `page-top` → Banner 728×90, placement 32792825, bauval.org
- `in-content` → Banner 300×250, placement 32792824, bauval.org
- `page-bottom` → Native Banner, placement 32792822, bauval.org
- Smartlink, placement 32792823 → `ADS_CONFIG.smartlink`, genuine-download
  hook ONLY: the existing `noteGenuineDownload()` fires from the real
  deck-export (JSON) download in `assets/js/app.js`, once per session, new
  tab, download never blocked. Deliberately NOT a footer "Sponsored" link
  (build.py does not render one).

Actual slots in the pages/build.py are page-top + in-content + page-bottom
(index has all three; guide has in-content), so each placement maps 1:1 —
no slot carries two codes. The old placeholder loader built
highperformanceformat.com URLs from bare keys; it was replaced with the
fleet pattern (full bauval.org code strings in `ADS_CONFIG`, scripts
re-run on injection), adapted to CramKit's `data-ad-slot` attribute and
appending code as direct slot children so the existing CSS space reserves
(`[data-ad-slot]:has(>script)` min-heights) hold — no layout shift.
Unfilled slots still remove themselves (immediately if empty, after 18s
if nothing renders).

NO Popunder, NO Social Bar (fleet rule). Site rebuilt with
`python3 build.py`; the only page change is the sitemap lastmod date stamp.

Tests: `node tests/run_tests.mjs` — 56 passed, 0 failed.
`node --check assets/js/ads.js` clean.
