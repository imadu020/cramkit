# Launch chain owed — CramKit (built 8 Dec 2026, LIVE 8 Dec 2026)

Live URL confirmed: https://cramkit.pages.dev (BASE in build.py, no change needed).
DONE 8 Dec 2026: GitHub repo pushed (main @ 90c2403, ls-remote verified), Cloudflare Pages
live (homepage byte-identical to local, /guide/ + sitemap.xml + IndexNow key file all 200),
IndexNow submitted (HTTP 202 Accepted, 4 sitemap URLs). Still owed: GSC, Bing, GA4, Adsterra,
WebMint hub card, growth launch (items 4–9 below).
Origin: App-Gap Mission pick #1 — see ~/workspace/product-hunt-launch/APP_GAP_PICK.md and
~/workspace/research_notes/app-gap-mission-20261208/report.md.
All steps need the owner's signed-in Chrome / fleet accounts, per the standard fleet chain.
Nothing here blocks the build; the site is complete and verified locally (engine tests green — see tests/).

1. ~~**GitHub repo** `imadu020/cramkit` — create in the cloud browser (the fleet PAT cannot create
   repos), then push this repo (branch `main`).~~ DONE 8 Dec 2026 — pushed main @ 90c2403, ls-remote verified.
2. ~~**Cloudflare Pages** project `cramkit` (production branch `main`, framework None, build command
   EMPTY, output `/`) → confirms the live URL https://cramkit.pages.dev. If the name is taken and a
   suffixed URL is issued, update `BASE` in build.py, rebuild, re-push before continuing.~~
   DONE 8 Dec 2026 — live at https://cramkit.pages.dev (unsuffixed, BASE unchanged), homepage/guide/sitemap verified.
3. ~~**IndexNow** — ping all sitemap URLs once live (key `bc14565c4bbdc78905aa59b4a6c2a00d`, key file
   already at repo root).~~ DONE 8 Dec 2026 — POST to api.indexnow.org returned HTTP 202 Accepted (4 URLs).
4. **GSC** — create property, verify, submit sitemap. (Add the verification meta to `head()` in
   build.py when issued, as with sibling sites.)
5. **Bing** — add + verify, submit sitemap. (Add the msvalidate meta to `head()` when issued.)
6. **GA4** — create a property in account "Imad's Websites" (417567704), then add the gtag block to
   `head()` in build.py (marked in code), rebuild, push.
7. **Adsterra** — register the site under its real live domain (adult OFF; NO popunder/social bar)
   and collect:
   - 728×90 banner invoke key → `page-top` slot
   - 300×250 banner invoke key → `in-content` slot
   - Native banner invoke key + container id → `page-bottom` slot
   - Smartlink (direct link) URL → paste into the ONE constant `ADS_CONFIG.smartlink` in
     `assets/js/ads.js` (activates the once-per-session hook on the genuine deck-export download)
   All keys go into `ADS_CONFIG.slots` in `assets/js/ads.js`. Until then the config ships EMPTY —
   no keys are invented, and empty slots remove themselves.
8. **WebMint hub card** — add CramKit to the hub in its colour #AD1457 + sibling directory entries
   on the education-adjacent fleet sites.
9. **Growth launch** — the pack in `launch/` (Product Hunt listing, community drafts, marketing
   plan) is executed by the growth lane, Tue–Thu cadence, one launch per day fleet-wide.
