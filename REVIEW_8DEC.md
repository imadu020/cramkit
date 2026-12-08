# CramKit — Deep Review, 8 Dec 2026 (Masterpiece Programme #27)

Method: three independent Phase 1 passes — (A) code + live inventory audit, (B) stranger walk + "Your Own Result" test (Playwright/Chromium, desktop 1280×900 + mobile 390×844, driving a byte-identical local copy of the live site because sandbox Chromium cannot tunnel to the public URL; engine also driven directly in Node), (C) web-grounded competitor comparison (Quizlet, Anki/AnkiWeb, Knowt, RemNote, Brainscape, Gizmo — live pages/pricing checked 8 Dec 2026). Live site == repo byte-identical at review start. Baseline tests: 24/24 pass.

## Inventory (as found)

- 5 pages: `/` (the whole app), `/guide/`, `/about/`, `/privacy/`, `404.html`. Sitemap: 4 URLs.
- Engine (`assets/js/engine.js`, pure functions): `parseNotes()` — 4 formats (Q/A inline + split-line, cloze `[brackets]` + `____ :: answer`, definition `Term: def` / `—` / `–` / ` - `, term-block); `makeQuiz()` — seeded MCQ only, distractors from the deck's own backs; Leitner SRS — 5 boxes, `INTERVALS = [0,1,2,4,7]` days.
- App (`assets/js/app.js`): deck build from textarea, deck switcher, inline card edit/delete, manual add-card, study (sequential + shuffle), quiz with saved score history, review queue with binary grading, JSON export/import, print Q/A sheet. Decks only in `localStorage` (`ck-decks-v1`). All 21 controls wired — no dead buttons.
- Ads (`assets/js/ads.js`): slots page-top 728×90, in-content 300×250, page-bottom native — **all keys empty** (Adsterra registration still owed, CHAIN_OWED #7; nothing invented). Smartlink hook `noteGenuineDownload()` exists, fires only from the genuine Export-deck download, once per session, inert while the Smartlink URL is empty. Empty slots remove themselves.
- Identity: `#AD1457` raspberry on white. **No motion system at all** — zero transitions/animations/easing tokens in CSS; no `prefers-reduced-motion` handling.

## Stranger walk

A first-time student can go landing → paste → deck → study → quiz → review unaided on desktop and mobile; zero JS errors; the next action is obvious at every step; the sample-notes button honestly only fills the box. Frictions found: study-mode Prev/Next are silent no-ops at both ends (no finished state); empty-deck study opens a blank area with no message; mobile nav links 24px, footer links 18–19px, logo 42px, deck select 42px (primary action buttons are ≥44px and fine).

## Your Own Result test

Clean note set (10 notes, all 4 formats, unique MARKER tokens in every definition, 2 subjects): **perfect score** — card count/pairing/kinds exact in engine and UI; no sample content mixed in; quiz keys correct for 4 seeds, distractors only from his own cards, wrong-answer path truthful (9/10 when played wrong); shuffle complete and lossless; Leitner arithmetic independently recomputed and matched to the hour in localStorage (known×5 → boxes [2,3,4,5,5], dues +1/+2/+4/+7/+7 days from 2026-12-08); reload persistence exact; JSON export contains exactly his set; import round-trip exact; print sheet exact. Browser layer: 56 pass / 1 fail (tap targets). Engine layer: 62 pass / 8 fail — all 8 from Finding 1.

### Release-blocking failures

1. **Hyphenated terms lose their cards.** The definition regex excludes `-` from the term, so `X-ray: …`, `well-known — …` etc. never match any definition format. Test set B (same 10 notes, hyphenated terms) produced **5 cards instead of 10** — every hyphenated-term definition dropped. The build message counts them as skipped but doesn't say which lines or why; the guide never warns.
2. **The site lies about missed-card scheduling.** Guide: missed cards "drop back to Box 1 and return tomorrow"; end-of-review alert: missed cards "come back tomorrow". Engine: Box 1 interval is **0 days** — a missed card is due immediately (verified in localStorage). Copy and engine contradict; one side must change.

### Other truthfulness defects

3. **Duplicate terms silently deleted.** A second definition of the same term (case-insensitive) is dropped by de-dupe and is *not* counted in the skipped total — the build message never mentions the loss.
4. **Parser mangles:** a colon inside prose splits at the first colon (`Meeting at 10:30 in the morning: bring notes` → front "Meeting at 10", back "30 in the morning: bring notes"); any short-line + long-line pair becomes a term-block card (a letter opening "Dear Sir," becomes a flashcard).
5. **Multi-cloze lines keep only the first blank** — the second `[answer]` stays visible in the front and its answer is lost.
6. Undocumented parser limits: terms must be 2–60 chars.

### Gap vs the brief's expectation

7. **There is no exam-date plan.** No date input, countdown, or intensity setting exists anywhere; the "study plan" is the Leitner due-queue alone, while the homepage promises "a study plan".

## Competitor comparison (summary)

Full table in the Phase 1C report. CramKit already **wins** the trust/simplicity axis against the whole field: it is the only tool where a stranger with no account, on a borrowed computer, goes notes → deck → quiz → SRS in under a minute with nothing uploaded and no cap (Quizlet caps Learn/Test even on Plus $35.99/yr; Knowt is account + ads + metered AI; Gizmo rations with hearts; Anki is install + manual cards + steep curve; Brainscape free makes your cards public). Print Q/A sheet is a genuine differentiator rivals barely offer.

Ranked in-model gaps (expectation / fit / size):
1. More question types — typed answer, true/false, fill-blank (H / perfect / S–M)
2. Progress feedback — per-deck mastery %, due-tomorrow forecast, session-end summary (H / perfect / S)
3. Graded review — add a "Hard" grade to binary Leitner (H / perfect / S–M)
4. Exam-date plan — date → daily new-card target + on-track indicator (M–H / perfect / S–M)
5. Text-to-speech read-aloud via on-device SpeechSynthesis (M–H / perfect / S)
6. CSV/TSV import/export interop (M–H / perfect / S)
7. Match-style timed game (M / perfect / S–M)
8. Study controls — reverse cards, star weak cards, study-starred (M / perfect / S)
9. Smarter parsing + file drop + preview-before-save (M / perfect / M)
10. FSRS scheduling (M / perfect / M–L) — after #3
11. Images on cards (M / good with quota caveats / M)
12. PWA + backup nudge (M / perfect / S)
13. Anki .apkg import (M / strained / L)

Out of model (NOT gaps): accounts/sync, server AI generation/tutors, public deck libraries/classes/live multiplayer, native apps. Anti-pattern explicitly not copied: Gizmo hearts / Quizlet round caps — rationing a willing student contradicts CramKit's "No credits. Ever." pitch.

## SEO as found

Unique honest titles/descriptions on all pages; canonicals self-referencing; OG/Twitter complete except no `twitter:image` and no `og:image` dimensions/alt. JSON-LD is the **identical generic WebSite block on every page including the 404**; `build.py`'s `head()` has an unused `ld_extra` parameter. Sitemap has no `lastmod`. Dead `<span class="sponsored-slot"></span>` in every page footer (referenced by nothing).

## Phase 2 build list (from this review)

Engine: hyphenated terms parse in all definition formats; de-dupe counted + disclosed; time-colon guard; multi-cloze → one card per blank; quiz gains true/false + typed-answer types; new pure `planFor()` (exam date → daily target + due forecast); tests extended for all of it.
App: build message discloses skipped + duplicate counts; study finished state + empty-deck message; exam-date planner UI wired to `planFor()`; mastery % + due-tomorrow in the deck summary; quiz-type selector; missed-card copy corrected in guide + review alert (engine behaviour — due again same day — is the truth the copy must state).
Design/motion: one motion system (single easing token, transform/opacity only, card-flip animation), `prefers-reduced-motion` honoured, stacked-deck flashcard presentation in brand `#AD1457`.
Mobile: all tap targets ≥44px (nav, footer, logo, deck select), inputs ≥16px.
SEO: per-page JSON-LD via `ld_extra` (WebApplication + FAQ on home, HowTo/FAQ on guide, none on 404), `twitter:image`, og:image dimensions/alt, sitemap `lastmod`, dead footer span removed.
Ads: keys remain empty (registration owed — console chain); slots get format-height CSS reserves so a future fill causes no layout shift; Smartlink wiring untouched.

## Phase 2 — built and verified (8 Dec 2026)

**Engine (`engine.js`, tests 24 → 56, all passing):** hyphenated terms now parse in all definition formats (earliest-separator scan; only a *spaced* hyphen is a separator candidate); de-dupe drops are counted and returned as `duplicates`; time-colon guard (a colon with digits on both sides is never a separator — the "Meeting at 10:30" line now splits sanely at its later colon or not at all); multi-cloze lines yield one card per bracket; `makeQuiz` gains true/false and typed-answer types (seeded, deterministic; default MCQ output verified byte-identical to the pre-change engine across 2 decks × 5 seeds); new pure `planFor(deck, examDate, now)`; `checkTyped` normalises case/whitespace/trailing punctuation.

**App/pages:** build message discloses cards made + lines skipped + duplicate terms dropped; missed-card copy corrected in the guide and the end-of-review alert (Box 1 = due again the same day — the guide's interval list is now complete); study mode has a finished state and an empty-deck message, Prev on card 1 explains itself; **exam-date planner shipped** (date persisted per deck; plan line rendered only from `planFor`); deck summary gains Mastery % (boxes 4–5 share, definition in tooltip) + due-tomorrow count; quiz-type chips (MCQ / True-or-false / Type the answer) with an honest fallback note when none is selected.

**Interface/animation:** the study flashcard is now a real 3D flip (350ms, single `--ease: cubic-bezier(.2,.7,.2,1)` token driving all transitions, transform/opacity only) with a stacked-deck presentation in brand tints; `prefers-reduced-motion` disables transitions, animations and smooth scrolling. Hero still opens with the working deck-maker.

**Mobile (release-blocking section):** verified in headless Chromium at 390×844 — nav links, footer links and deck select all ≥44px, textarea at 16px (no iOS zoom), zero horizontal overflow; desktop probe at 1280×900 likewise clean, zero page errors.

**SEO:** per-page JSON-LD (home: WebSite + WebApplication; guide: WebSite + FAQPage built only from the guide's own content; 404: none), `twitter:image` + og:image dimensions/alt added, sitemap `<lastmod>` = build date, dead footer `sponsored-slot` span removed.

**Ads:** keys still empty (Adsterra registration owed — CHAIN_OWED #7; nothing invented). Slot reserves now apply via `[data-ad-slot]:has(>script/iframe)` min-heights (90/250/250px): with keys empty the loader removes slots so no gap appears; once a key lands, the reserve holds from script injection through iframe load, so a filled ad causes no layout shift. Smartlink hook untouched (inert until the real Smartlink URL is pasted in the console chain).

**Coordinator verification (independent of the build workers):** engine suite 56/56; `python3 build.py` regenerates cleanly; Playwright probe of the new build **17/17 pass** — hyphenated set B builds 10/10 cards; plan line for an exam 6 days out reads exactly "Exam in 6 days · 10 new cards … about 2 new cards a day" (matches independent arithmetic); a 30-question mixed quiz (10 MCQ + 10 T/F + 10 typed, all from the marker deck) answered truthfully scores **30/30**; duplicates disclosed ("1 duplicate term dropped"); multi-cloze yields 2 cards; study finished state appears; guide copy truthful; mobile targets/overflow as above.

**Honest deferrals (ranked, from the competitor gaps not closed):** graded "Hard" review grade + FSRS (needs the grade signal first); CSV/TSV interop; Match timed game; reverse/starred study controls; TTS read-aloud (SpeechSynthesis — S-sized, next in line); parser preview-before-save + file drop; images on cards (needs IndexedDB for quota safety); PWA/backup nudge. Out of model, not deferred-but-refused: accounts/sync, server AI, public deck libraries. **Owner-browser-owed:** rendered-eye verdict; Adsterra registration + Smartlink URL, GSC/Bing/GA4 (CHAIN_OWED #4–7) — all console-chain items, unchanged by this pass.
