# CramKit

Paste your notes → flashcards, auto-quizzes and a spaced-repetition plan.
Free, unlimited, no sign-up, nothing uploaded. Colour #AD1457 on white.

- Build: `python3 build.py` (regenerates index/guide/about/privacy/404/sitemap/robots + IndexNow key file)
- Tests: `node tests/run_tests.mjs` (engine: note parser, quiz generator, Leitner SRS)
- Engine: `assets/js/engine.js` (pure functions, browser + Node)
- App: `assets/js/app.js` (decks in localStorage only)
- Ads: `assets/js/ads.js` — placeholder keys, itemised in CHAIN_OWED.md (never invent keys)
- Launch pack: `launch/` (Product Hunt, community drafts, marketing plan) — prepared, not posted
- Why this site exists: ~/workspace/product-hunt-launch/APP_GAP_PICK.md

## Question pages (17 Dec 2026, fleet push slot 29)
- Daily-load calculator: https://cramkit.pages.dev/how-many-flashcards-per-day/ — simulates the real Leitner boxes (1/2/4/7-day returns, misses same day) from deck size, new cards/day, recall and pace; peak reviews + minutes, copy/print plan.
- Evidence page: https://cramkit.pages.dev/does-spaced-repetition-work/
