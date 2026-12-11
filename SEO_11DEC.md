# CramKit — Enhancement + SEO/Query Pass, 11 Dec 2026

Live: https://cramkit.pages.dev/ (verified 200 before starting). Branch: main.
Ads: `assets/js/ads.js` byte-untouched (Adsterra website 6270521, wired earlier
11 Dec). Standard slots only: 728 page-top / 300 in-content / Native page-bottom;
Smartlink only on genuine downloads (JSON export already; CSV/TSV exports use the
same once-per-session genuine-download hook). No Popunder/Social Bar. Guide page
gained the standard page-bottom Native slot (it previously had in-content only).
Halal screen: study tool, no screened content. Honesty: no invented counts,
ratings or testimonials; "#1 on Google" is the aim, never promised.

**GSC/Bing query data: PARKED** (websites login unavailable). This pass used
keyword/competitor research instead — stated honestly, no query data invented.

## Deep review (start state)

4 indexable pages only (`/`, `/guide/`, `/about/`, `/privacy/`) — the whole tool
lived on one URL, so every search intent competed for the homepage. 8 Dec
deep-review rebuild was sound (56/56 engine tests at start); its ranked
deferrals were the enhancement backlog: CSV/TSV interop, Match game,
reverse/starred study, TTS read-aloud, file drop + preview-before-save.

Competitor evidence (web search, 11 Dec): ranking free flashcard makers
(technsols, StudyBonk, Magic Codex, Space Repeat, Galaxy of Tools, ToolKnit,
onlineflashcardmaker, Klappa) converge on: front|back + tab/CSV import, CSV
export, match game, reverse cards, printable cut-out/double-sided cards,
keyboard controls, Quizlet-export paste, "Quizlet alternative no login" pages.
CramKit lacked all of the import/export/match/reverse set — closed below.
Out of model (not copied): accounts/sync, server AI generation, public deck
libraries, FSRS (Leitner stays; TSV export to Anki is the honest upgrade path),
.apkg creation, image cards (IndexedDB quota work — deferred).

## Enhancement shipped

Engine (`assets/js/engine.js`, tests 56 → 71, all passing):
- `front | back` and tab-separated lines in `parseNotes` (Quizlet export paste).
- `parseDelimited()` CSV/TSV/pipe with quoted fields + header skip;
  `toCSV()` (front,back) and `toTSV()` (Anki/Quizlet-importable) with
  round-trip tests; `makeMatch()` seeded pair tiles.

App (`assets/js/app.js`):
- Live "≈ N cards detected" preview while typing/pasting; drop .txt/.csv/.tsv
  onto the notes box; Import accepts JSON/CSV/TSV/TXT with honest skipped counts.
- Export CSV + Export for Anki/Quizlet (TSV) buttons (genuine downloads).
- Print cut-out fold-over cards alongside the Q/A sheet (print CSS isolates
  the chosen layout; ads never print).
- ★ star weak cards + Study ★ starred; Reverse cards toggle; 🔊 read-aloud
  (on-device SpeechSynthesis, honest alert if unsupported); keyboard
  Space/←/→ in study mode; timed Match game (6 pairs, tries + clock).

Design: hard #AD1457 identity kept, white canvas, tool-card grid, FAQ
accordions, match tiles, mobile nav stacking fix (screenshot-verified).

## SEO/query pass

Queries targeted (intent → page; each page embeds the FULL working tool —
genuine utility, never a doorway):
- "free flashcard maker online / make flashcards from notes no sign up" → `/flashcard-maker/`
- "quiz maker from notes / make a quiz from your notes free" → `/quiz-maker-from-notes/`
- "spaced repetition flashcards online free / Leitner system" → `/spaced-repetition-flashcards/`
- "printable flashcards maker free" → `/printable-flashcards/`
- "import flashcards csv / Quizlet export to flashcards / export to Anki" → `/import-flashcards-csv/`
- "flashcard match game free" → `/flashcard-match-game/`
- "how many flashcards a day / exam study planner" → `/exam-study-planner/` (+ working calculator)
- "free Quizlet alternative no login" → `/quizlet-alternative/` (honest table, trademark disclaimer, what you lose stated)

On-page: query-led titles, meta descriptions 138–160 chars on tool pages,
single H1 each, self-canonicals, OG/Twitter complete, WebApplication +
FAQPage JSON-LD per tool page (FAQ text identical to visible FAQ), homepage
FAQ section + schema, guide expanded to 6 formats + FAQ, internal linking
(nav, tool grid on every page, footer study-tools line, in-content cross-links;
link audit: 0 broken), sitemap exact (12 URLs, lastmod 2026-12-11), robots
unchanged-correct. Homepage title now leads with "Free Flashcard Maker".

## Verification (agent-claimed, awaiting Imad's rendered-eye verdict)

- Engine: `node tests/run_tests.mjs` — 71 passed, 0 failed.
- YOUR OWN RESULT (headless Chromium, local copy, ads stripped in copy only):
  7 marker notes across definition/pipe/tab/Q-A/cloze/hyphenated/dash formats →
  preview "≈ 7 cards detected", build "Made 7 cards", fronts/backs exact, no
  sample mixing; star → study-starred shows exactly that card; reverse flips
  front to the back text; quiz with all 3 types = 21 questions from own deck;
  Match = 12 tiles, correct pair locks (2 matched); CSV header `front,back`
  contains marker, TSV = 7 lines, print sheet + 7 cut-out cards contain own
  text; no horizontal overflow at 1280px. Exam calculator: 120 cards / 14 days
  / 2 spare → "10 new cards a day for 12 days" (hand-checked).
- Mobile 390×844 screenshot of /flashcard-maker/: hero + tool clean after nav fix.

## Deferrals

FSRS scheduling; graded "Hard" review; image cards; .apkg import/export;
double-sided mirrored print layout; PWA/offline; GSC query-led iteration once
the websites login returns; owner-browser rendered-eye verdict.

## Top how-to queries for the tutorial-video lane

1. How to make flashcards from your notes for free (no sign up)
2. How to turn your notes into a quiz online free
3. How to import a Quizlet set into a free flashcard maker
4. How to export flashcards to Anki (TSV) / import CSV flashcards
5. How many flashcards a day before your exam — spaced repetition plan

Commit / live verification / IndexNow: see below (filled at ship time).

## Ship record

- Commit `bd2acdf` pushed to origin/main (ls-remote verified
  bd2acdf668ca9329bc574f2a9a6a57c705c5b395).
- Live verification: all 12 sitemap URLs + sitemap.xml returned 200 with new
  content (homepage title "Free Flashcard Maker — … | CramKit").
- IndexNow: POST api.indexnow.org with all 12 URLs → HTTP 200.
